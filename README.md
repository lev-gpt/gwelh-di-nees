# Gwelh-di-nees 🔮

**A living tarot board, read from your own Claude Code sessions.**

`/tarot` scrapes your recent session history, infers what your working fortnight was actually like — the themes, the emotions in your own words, the behavioral telemetry nobody thinks of as emotional data — and lights up a bird's-eye board of the 22 Major Arcana. Cards that match your lived pattern glow and breathe. Cards with nothing to say go dark. Cards expressing their shadow render reversed.

Every card is custom-illustrated: melancholic fairytale animals in muted watercolor and ink — a fox stepping off a cliff, a mole with a firefly lantern, a girl gently closing a lion's jaws.

The reading opens Spotify-Wrapped style: your fortnight gets a chapter name, your top three cards get written interpretations in second person, your telemetry becomes a "ledger" (walk-aways, longest vigil, favorite phrases), and from the second reading on, the board diffs against your stored profile and narrates **what changed in you**.

## Install

In Claude Code:

```
/plugin marketplace add lev-gpt/gwelh-di-nees
/plugin install tarot@gwelh-di-nees
```

Then just type:

```
/tarot
```

## Requirements

- Claude Code (the skill's annotation and synthesis passes are done by Claude itself — no API keys needed)
- `python3` (standard library only)
- macOS or Linux with local session history in `~/.claude/projects`

## Privacy

Everything stays on your machine. The skill reads your local session logs, and all derived data — annotations, board state, your profile — lives in `~/.gwelh-di-nees/`. Nothing is uploaded unless you choose to publish the rendered board as a Claude artifact.

## How it works

1. **Ingest** — deterministic scrape of your 15–25 most recent sessions: your typed messages, session titles, and telemetry (timing, rhythm, errors, retry loops, walk-aways).
2. **Annotate** — Claude reads *your* words only and scores them against the GoEmotions taxonomy plus valence/arousal, with developer-domain rules ("kill the process" is not violence).
3. **Score** — a deterministic engine maps signals to the 22 cards through *constellation gates*: no card lights from a keyword; each demands co-occurring evidence across topical, emotional, behavioral, and trajectory layers. Intensities decay with a 7-day half-life, so the board drifts with your month. Some cards are gated on history — the Star cannot light without a preceding storm.
4. **Synthesize** — Claude writes the reading: chapter, draw, reversed-card callout, wrapped stats, and a one-or-two-sentence insight for every card, dark ones included. Sources stay off-stage; you judge the mirror against your own life.
5. **Render** — a self-contained HTML board (art inlined) publishes as an artifact and/or opens locally.

## The lore

The full worldbuilding lives in [`docs/guidebook.html`](docs/guidebook.html) — a museum pamphlet covering the mechanism, the intellectual lineage (Jung's 1933 seminar, Sallie Nichols' *Jung and Tarot*, the Fool's Journey as individuation), the actual science underneath (emotion taxonomies, digital phenotyping, developer-affect research), and — hung by the exit — ten plaques of known distortions, from the Barnum effect to the observer effect.

The engine's full mapping logic is documented in [`docs/SPEC-archetype-signatures.md`](docs/SPEC-archetype-signatures.md), with the research it stands on in [`docs/research/`](docs/research/).

**Honesty plaque:** every controlled empirical test of tarot as a personality instrument is null, and this project says so out loud. The deck here is an *interpretive lens over real signals* — a mirror, not an oracle. It predicts nothing, diagnoses nothing, and is designed to be argued with.

## Credits

- Card art generated with Higgsfield (Nano Banana Pro), locked style prompt in `skills/tarot/assets/jobs.json`
- Card psychology after Sallie Nichols, *Jung and Tarot: An Archetypal Journey* (1980)
- Emotion layer: GoEmotions (Demszky et al. 2020) + the affect circumplex
- Prior-art salute: Sortilège (alt.CHI 2020), Suzanne Treister's HEXEN 2.0, Golden Thread Tarot

## License

MIT — see [LICENSE](LICENSE). Card art is AI-generated and ships with the plugin.
