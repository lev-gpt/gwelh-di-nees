#!/usr/bin/env python3
"""Gwelh-di-nees scorer: sessions.json + readings.json -> board-state.json.

Implements SPEC-archetype-signatures v0.1 (simplified for a 15-25 session window):
constellation gates, decay-weighted aggregation (half-life 7 days), inter-card
suppression, shadow flags, confidence, and evidence assembly.

    python3 score.py [--state ../state]
"""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

HALF_LIFE_DAYS = 7.0
PARTIAL_GATE = 0.15

CARDS = [
    ("00-fool", "0", "The Fool"), ("01-magician", "I", "The Magician"),
    ("02-high-priestess", "II", "The High Priestess"), ("03-empress", "III", "The Empress"),
    ("04-emperor", "IV", "The Emperor"), ("05-hierophant", "V", "The Hierophant"),
    ("06-lovers", "VI", "The Lovers"), ("07-chariot", "VII", "The Chariot"),
    ("08-strength", "VIII", "Strength"), ("09-hermit", "IX", "The Hermit"),
    ("10-wheel", "X", "Wheel of Fortune"), ("11-justice", "XI", "Justice"),
    ("12-hanged-man", "XII", "The Hanged Man"), ("13-death", "XIII", "Death"),
    ("14-temperance", "XIV", "Temperance"), ("15-devil", "XV", "The Devil"),
    ("16-tower", "XVI", "The Tower"), ("17-star", "XVII", "The Star"),
    ("18-moon", "XVIII", "The Moon"), ("19-sun", "XIX", "The Sun"),
    ("20-judgement", "XX", "Judgement"), ("21-world", "XXI", "The World"),
]

OFF_SWITCH = {
    "00-fool": "No new projects begun with curiosity in the window.",
    "01-magician": "No clean, low-error shipping arcs in the window.",
    "02-high-priestess": "No reflective, action-free sessions at low arousal.",
    "03-empress": "No care work — docs, tending, warmth — in the window.",
    "04-emperor": "No structure/planning work on a steady rhythm.",
    "05-hierophant": "No convention-following or teaching sessions.",
    "06-lovers": "No genuinely torn decisions carrying mixed feeling.",
    "07-chariot": "No multi-day resolved streak with drive in it.",
    "08-strength": "No patient, regulated push through mounting errors.",
    "09-hermit": "Late-night solo immersion back at your usual baseline.",
    "10-wheel": "No externally-caused inversion of your project mix.",
    "11-justice": "No consequence-owning retrospection in the window.",
    "12-hanged-man": "No externally-blocked low-arousal suspensions.",
    "13-death": "Nothing truly ended, archived, or let go.",
    "14-temperance": "No post-storm rebalancing (or no storm to recover from).",
    "15-devil": "The unresolved loop broke — or never formed.",
    "16-tower": "No sudden high-arousal collapse of a steady structure.",
    "17-star": "No storm behind you, or no hope after it.",
    "18-moon": "No low-heat confusion without a working hypothesis.",
    "19-sun": "No play, joy, or smooth delight in the window.",
    "20-judgement": "No long-horizon purpose reckoning with real gravity.",
    "21-world": "No long arc brought whole to completion.",
}


def e(r, *labels):
    em = r.get("emotions") or {}
    return max((em.get(l, 0.0) for l in labels), default=0.0)


def has(r, *topics):
    return any(t in (r.get("topical") or []) for t in topics)


def val(r):
    return r.get("valence", 0.5)


def aro(r):
    return r.get("arousal", 0.5)


def score_card(card, r, t, ctx):
    """Return (gate, support 0..1, shadow, why) for one session against one card."""
    outcome = r.get("outcome", "n/a")
    gate, support, shadow, why = 0.0, 0.0, False, ""

    if card == "00-fool":
        req = has(r, "new_start") and (e(r, "curiosity", "excitement") > 0.3)
        gate = 1.0 if req else (PARTIAL_GATE if has(r, "new_start") else 0.0)
        support = e(r, "curiosity", "excitement", "amusement") + (0.3 if has(r, "play") else 0)
        shadow = req and outcome == "abandoned" and ctx["abandon_rate"] > 0.4
        why = "a new beginning taken with appetite"
    elif card == "01-magician":
        req = has(r, "shipped") and t["error_rate"] < 0.12
        gate = 1.0 if req else (PARTIAL_GATE if has(r, "shipped") else 0.0)
        support = e(r, "pride", "approval", "admiration") + min(t["tool_calls"] / 80, 0.5)
        shadow = has(r, "shipped") and has(r, "shortcut")
        why = "clean making — conceived and shipped in one arc"
    elif card == "02-high-priestess":
        req = has(r, "reflection") and aro(r) < 0.45 and not has(r, "shipped")
        gate = 1.0 if req else (PARTIAL_GATE if has(r, "reflection") else 0.0)
        support = e(r, "realization", "curiosity") + (0.2 if t["late_night"] else 0)
        shadow = req and ctx["reflect_loop"]
        why = "asking instead of building; incubation"
    elif card == "03-empress":
        req = has(r, "tending") and e(r, "caring", "gratitude", "love") > 0.25
        gate = 1.0 if req else (PARTIAL_GATE if has(r, "tending") else 0.0)
        support = e(r, "caring", "gratitude", "love", "joy")
        why = "care work — making things grow for others"
    elif card == "04-emperor":
        req = has(r, "structure") and ctx["rhythm_regular"]
        gate = 1.0 if req else (PARTIAL_GATE if has(r, "structure") else 0.0)
        support = e(r, "approval", "pride") + 0.2
        shadow = has(r, "structure") and not has(r, "shipped") and ctx["structure_heavy"] \
            and ctx["ship_rate"] < 0.25
        why = "order raised: structure, standards, plans"
    elif card == "05-hierophant":
        req = has(r, "convention")
        gate = 1.0 if req else 0.0
        support = e(r, "approval", "admiration", "trust", "gratitude") + 0.15
        shadow = req and e(r, "confusion") > 0.4
        why = "tradition honored — guides followed, knowledge passed"
    elif card == "06-lovers":
        pos, neg = e(r, "desire", "optimism", "excitement"), e(r, "confusion", "nervousness")
        req = has(r, "decision") and pos > 0.2 and neg > 0.2
        gate = 1.0 if req else (PARTIAL_GATE if has(r, "decision") else 0.0)
        support = (pos + neg) / 2 + 0.1
        shadow = has(r, "decision") and ctx["decision_loop"]
        why = "a true fork — two futures weighed in one breath"
    elif card == "07-chariot":
        req = ctx["streak"] >= 2 and outcome == "resolved" and e(r, "excitement", "pride", "optimism") > 0.3
        gate = 1.0 if req else (PARTIAL_GATE if outcome == "resolved" and aro(r) > 0.5 else 0.0)
        support = aro(r) * val(r) + min(ctx["streak"] / 5, 0.4)
        shadow = ctx["streak"] >= 2 and ctx["valence_trend"] < -0.05
        why = "momentum — consecutive victories with drive in them"
    elif card == "08-strength":
        req = (t["error_rate"] > 0.15 or t["tool_errors"] >= 5) and e(r, "anger") < 0.25 \
              and outcome in ("resolved", "partial")
        gate = 1.0 if req else 0.0
        support = e(r, "optimism") + (1 - aro(r)) * 0.4 + min(t["tool_errors"] / 20, 0.4)
        shadow = req and e(r, "annoyance") < 0.05 and ctx["later_outburst"]
        why = "patience under provocation, resolution earned gently"
    elif card == "09-hermit":
        req = t["late_night"] and ctx["late_night_elevated"] and ctx["project_entropy"] < 0.5
        gate = 1.0 if req else (PARTIAL_GATE if t["late_night"] else 0.0)
        support = (1 - aro(r)) * 0.5 + e(r, "curiosity", "realization") + min(t["duration_min"] / 240, 0.4)
        shadow = req and val(r) < 0.4
        why = "withdrawal past your usual hours, one lamp, one path"
    elif card == "10-wheel":
        req = ctx["regime_shift"] and has(r, "external_change")
        gate = 1.0 if req else (PARTIAL_GATE if ctx["regime_shift"] else 0.0)
        support = e(r, "surprise") + 0.2
        shadow = req and e(r, "sadness", "disappointment") > 0.4
        why = "the mix of your working life inverted from outside"
    elif card == "11-justice":
        req = has(r, "retro") and e(r, "realization") > 0.2
        gate = 1.0 if req else (PARTIAL_GATE if has(r, "retro") else 0.0)
        support = e(r, "realization", "remorse", "approval")
        shadow = req and e(r, "remorse") > 0.6
        why = "the reckoning — consequences owned in your own words"
    elif card == "12-hanged-man":
        req = has(r, "stuck") and aro(r) < 0.45
        gate = 1.0 if req else (PARTIAL_GATE if has(r, "stuck") else 0.0)
        support = (1 - aro(r)) * 0.5 + e(r, "sadness", "disappointment") * 0.5 + min(t["away_summaries"] / 3, 0.3)
        shadow = req and e(r, "disappointment") > 0.5 and outcome == "abandoned"
        why = "blocked and suspended — waiting on the world"
    elif card == "13-death":
        req = has(r, "ending")
        gate = 1.0 if req else 0.0
        support = e(r, "grief", "sadness") * 0.6 + e(r, "relief") * 0.6 + 0.2
        shadow = req and ctx["revival_after_ending"]
        why = "a true ending — something archived, migrated off, let go"
    elif card == "14-temperance":
        req = has(r, "recovery") and ctx["post_storm"]
        gate = 1.0 if req else (PARTIAL_GATE if has(r, "recovery") else 0.0)
        support = e(r, "relief", "gratitude") + (1 - aro(r)) * val(r) * 0.5
        shadow = has(r, "recovery") and ctx["oscillation"]
        why = "recalibration after the storm; rhythm returning"
    elif card == "15-devil":
        req = ctx["recurrence_unresolved"] and val(r) < 0.45 and aro(r) > 0.55
        gate = 1.0 if req else (PARTIAL_GATE if ctx["recurrence_unresolved"] else 0.0)
        support = e(r, "anger", "annoyance") + min(t["duration_min"] / 300, 0.4) + (0.2 if t["late_night"] else 0)
        shadow = has(r, "names_compulsion")
        why = "the loop — the same failing thing, one more try"
    elif card == "16-tower":
        req = has(r, "crisis") and aro(r) > 0.65
        gate = 1.0 if req else (PARTIAL_GATE if has(r, "crisis") else 0.0)
        support = e(r, "surprise", "fear", "anger") + min(t["error_rate"], 0.4)
        shadow = has(r, "crisis") and not req
        why = "the lightning — a steady structure ending mid-sentence"
    elif card == "17-star":
        req = ctx["post_storm"] and e(r, "relief", "optimism", "gratitude") > 0.35 and val(r) > 0.55
        gate = 1.0 if req else 0.0
        support = e(r, "relief", "optimism", "gratitude", "joy")
        shadow = req and ctx["storm_unprocessed"]
        why = "hope with a prerequisite — replenishment after difficulty"
    elif card == "18-moon":
        req = e(r, "confusion", "nervousness", "fear") > 0.35 and val(r) < 0.5 and aro(r) < 0.6
        gate = 1.0 if req else 0.0
        support = e(r, "confusion", "nervousness", "fear") + (0.2 if t["late_night"] else 0)
        shadow = req and ctx["wrong_theories"]
        why = "the fog — confusion without a working hypothesis"
    elif card == "19-sun":
        req = e(r, "joy", "amusement", "excitement") > 0.4 and val(r) > 0.6 and t["error_rate"] < 0.15
        gate = 1.0 if req else 0.0
        support = e(r, "joy", "amusement", "excitement", "love") + (0.2 if has(r, "play") else 0)
        shadow = e(r, "joy", "amusement") > 0.4 and (t["error_rate"] > 0.25 or ctx["valence_trend"] < -0.05)
        why = "warmth — play, wins shared, delight in the work itself"
    elif card == "20-judgement":
        req = has(r, "purpose") and e(r, "realization") > 0.25
        gate = 1.0 if req else (PARTIAL_GATE if has(r, "purpose") else 0.0)
        support = e(r, "realization", "optimism") + 0.1
        shadow = has(r, "purpose") and ctx["purpose_no_action"]
        why = "the summons — a long look back and a turn"
    elif card == "21-world":
        req = has(r, "shipped") and ctx["long_arc"] and e(r, "pride", "relief", "gratitude") > 0.3
        gate = 1.0 if req else 0.0
        support = e(r, "pride", "relief", "gratitude", "joy")
        shadow = req and ctx["post_completion_flat"]
        why = "a long arc closed whole"

    return gate, min(support, 1.5), shadow, why


def build_ctx(sessions, readings):
    """Window-level trajectory context (v0.1 approximations)."""
    by_id = {r["session_id"]: r for r in readings}
    n = len(sessions)
    late = [s["telemetry"]["late_night"] for s in sessions]
    projects = [s["project"] for s in sessions]
    vals = [by_id.get(s["session_id"], {}).get("valence", 0.5) for s in sessions]
    outs = [by_id.get(s["session_id"], {}).get("outcome", "n/a") for s in sessions]
    themes = [by_id.get(s["session_id"], {}).get("theme", "") for s in sessions]

    half = max(n // 2, 1)
    p1, p2 = set(projects[:half]), set(projects[half:])
    entropy = len(set(projects)) / max(n, 1)
    trend = (sum(vals[half:]) / max(len(vals[half:]), 1)) - (sum(vals[:half]) / half)

    unresolved_themes = {}
    for th, o in zip(themes, outs):
        if th and o in ("unresolved", "abandoned"):
            unresolved_themes[th] = unresolved_themes.get(th, 0) + 1
    recurrence = any(c >= 2 for c in unresolved_themes.values())

    storm_first_half = any(
        has(by_id.get(s["session_id"], {}), "crisis") or
        (by_id.get(s["session_id"], {}).get("valence", 0.5) < 0.35 and
         by_id.get(s["session_id"], {}).get("arousal", 0.5) > 0.6)
        for s in sessions[:half]
    )

    abandon_rate = outs.count("abandoned") / max(n, 1)

    def streak_at(i):
        k = 0
        for j in range(i, -1, -1):
            if outs[j] == "resolved":
                k += 1
            else:
                break
        return k

    return {
        "base": {
            "late_night_elevated": sum(late) / max(n, 1) > 0.25,
            "project_entropy": entropy,
            "rhythm_regular": entropy < 0.6,
            "regime_shift": len(p1 & p2) / max(len(p1 | p2), 1) < 0.35,
            "valence_trend": trend,
            "recurrence_unresolved": recurrence,
            "post_storm": storm_first_half,
            "abandon_rate": abandon_rate,
            "structure_heavy": sum(1 for s in sessions if has(by_id.get(s["session_id"], {}), "structure")) > n * 0.3,
            "ship_rate": sum(1 for s in sessions if has(by_id.get(s["session_id"], {}), "shipped")) / max(n, 1),
            "reflect_loop": sum(1 for s in sessions if has(by_id.get(s["session_id"], {}), "reflection")) > n * 0.35,
            "decision_loop": False, "later_outburst": False, "revival_after_ending": False,
            "oscillation": False, "storm_unprocessed": False, "wrong_theories": False,
            "purpose_no_action": False, "long_arc": n >= 15, "post_completion_flat": False,
        },
        "streak_at": streak_at,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state", default=str(Path.home() / ".gwelh-di-nees"))
    args = ap.parse_args()
    state = Path(args.state)

    data = json.loads((state / "sessions.json").read_text())
    readings = json.loads((state / "readings.json").read_text())["readings"]
    sessions = data["sessions"]
    by_id = {r["session_id"]: r for r in readings}
    ctx_all = build_ctx(sessions, readings)

    now = datetime.now(timezone.utc)
    totals = {c[0]: 0.0 for c in CARDS}
    shadows = {c[0]: 0.0 for c in CARDS}
    evidence = {c[0]: [] for c in CARDS}
    contributors = {c[0]: set() for c in CARDS}

    for i, s in enumerate(sessions):
        r = by_id.get(s["session_id"])
        if not r:
            continue
        t = s["telemetry"]
        start = datetime.fromisoformat(s["start"])
        days_ago = max((now - start).total_seconds() / 86400, 0)
        w = 0.5 ** (days_ago / HALF_LIFE_DAYS)
        ctx = dict(ctx_all["base"])
        ctx["streak"] = ctx_all["streak_at"](i)

        for card_id, _, _ in CARDS:
            gate, support, shadow, why = score_card(card_id, r, t, ctx)
            raw = gate * (0.4 + 0.6 * min(support, 1.0))
            if raw > 0.05:
                totals[card_id] += w * raw
                contributors[card_id].add(s["session_id"])
                if gate >= 1.0:
                    for q in (r.get("evidence") or [])[:2]:
                        evidence[card_id].append({
                            "quote": q.get("quote", "")[:200],
                            "session": s.get("title") or s["session_id"][:8],
                            "date": s["start"][:10],
                            "why": why,
                        })
            if shadow:
                shadows[card_id] += w

    # suppression pairs: dim the lesser of opposing states
    for a, b in [("19-sun", "18-moon"), ("07-chariot", "12-hanged-man"), ("14-temperance", "16-tower")]:
        if totals[a] > 0 and totals[b] > 0:
            lo = a if totals[a] < totals[b] else b
            totals[lo] *= 0.8

    xmax = max(totals.values()) or 1.0
    cards_out = []
    for card_id, roman, name in CARDS:
        frac = totals[card_id] / xmax
        intensity = round(5 + 95 * (frac ** 0.7)) if frac > 0.01 else 5
        n_ev, n_src = len(evidence[card_id]), len(contributors[card_id])
        cards_out.append({
            "id": card_id, "roman": roman, "name": name,
            "intensity": intensity,
            "shadow": shadows[card_id] > 0.35 and intensity > 30,
            "confidence": round(min(1.0, n_src / 3) * min(1.0, (n_ev + 1) / 3), 2),
            "evidence": sorted(evidence[card_id], key=lambda x: x["date"], reverse=True)[:4],
            "off_switch": OFF_SWITCH[card_id],
        })

    out = {
        "generated_at": now.isoformat(),
        "window": data["window"],
        "session_count": data["session_count"],
        "cards": cards_out,
    }
    (state / "board-state.json").write_text(json.dumps(out, indent=1))
    top = sorted(cards_out, key=lambda c: -c["intensity"])[:5]
    print("wrote board-state.json — top cards: " + ", ".join(f"{c['name']} {c['intensity']}" for c in top))


if __name__ == "__main__":
    main()
