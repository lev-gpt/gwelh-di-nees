# Gwelh-di-nees — Archetype Signature Spec v0.1

The mapping logic from Claude Code session history → 22 Major Arcana intensities.
Grounded in `research/jungian-arcana.md` (card psychology) and `research/emotion-signals.md` (measurement science).

**Canonical deck: Rider-Waite-Smith** (Strength = VIII, Justice = XI). Card psychology follows Nichols' post-Jungian readings, which are deck-independent.

---

## 1. Signal vocabulary

Every card signature is composed from these named signals. Nothing else may be referenced, so the engine stays auditable.

### 1a. Topical signals (LLM-extracted per session, from human messages + ai-title)

| Signal | Meaning |
|---|---|
| `T.new_start` | Greenfield work: new project, new idea, first session in a new cwd |
| `T.ending` | Deletion, deprecation, archiving, scrapping, farewell to a system/project |
| `T.decision` | Weighing options, torn between alternatives, "should I X or Y" |
| `T.shipped` | Something completed and delivered/published/deployed |
| `T.stuck` | Explicit blockage: can't proceed, waiting on something, mystery unresolved |
| `T.reflection` | Introspection, journaling, analysis-not-action, thinking out loud |
| `T.structure` | Infra, config, process, standards, planning, organizing |
| `T.convention` | Following docs/best practices, learning established tools, seeking guidance |
| `T.tending` | Care work: docs for others, review of others' work, maintenance, content for others |
| `T.retro` | Reviewing own past work/mistakes, post-mortems, accountability |
| `T.purpose` | Long-horizon self-questioning: direction, vocation, "what am I doing" |
| `T.play` | Whimsy, creative experiments, fun for its own sake |
| `T.crisis` | Sudden breakage of something that mattered; emergency response |
| `T.recovery` | Explicit rebalancing: cleanup after storm, routines, rest, consolidation |

### 1b. Emotional signals (LLM-annotated per human message; aggregated per session)

- `E.<goemotions-label>` — the 27 GoEmotions labels, multi-label with confidence (e.g. `E.curiosity`, `E.annoyance`, `E.gratitude`, `E.confusion`, `E.pride`, `E.relief`, `E.grief`, `E.excitement`, `E.realization`, `E.nervousness`, `E.optimism`, `E.joy`, `E.amusement`, `E.caring`, `E.fear`, `E.anger`, `E.sadness`, `E.disappointment`, `E.remorse`, `E.surprise` …)
- `E.valence`, `E.arousal` — continuous 0–1, per message, session-averaged AND session-peak
- Annotation rules (from research): few-shot with developer examples; technical jargon ("kill", "fatal", "crash") is NOT emotional negativity; multi-label + confidence required; trust presence over magnitude.

### 1c. Behavioral telemetry (deterministic, from JSONL — no LLM)

| Signal | Source |
|---|---|
| `B.late_night` | Session start 23:00–05:00 local |
| `B.circadian_shift` | Deviation of daily activity onset/offset vs. user's trailing baseline |
| `B.rhythm_irregularity` | Variance of daily start times (regularity matters more than volume) |
| `B.session_length` | Wall-clock + turn count |
| `B.error_rate` | `toolUseResult` errors / tool calls |
| `B.retry_loop` | Runs of similar tool calls or consecutive errors on the same target |
| `B.abandonment` | Session ends ≤N turns after unresolved error, no closing exchange |
| `B.away` | `away_summary` records (user walked off mid-session) |
| `B.interruption` | User interrupts tool use mid-flight |
| `B.rephrase` | Consecutive human messages restating the same ask |
| `B.velocity` | Successful tool calls per hour (flow proxy) |
| `B.project_entropy` | Diversity of cwd/projects per week |
| `B.regime_shift` | Week-over-week distribution shift of time across projects |
| `B.gap` | Days of total absence |
| `B.day_night_ratio` | Daytime vs. nighttime activity share |
| `B.token_intensity` | Output tokens per session (effort/scale proxy) |

**All telemetry is z-scored against the user's own trailing history** (per-user baselines beat absolute thresholds — BiAffect, StudentLife). A late-night session only counts as Hermit-signal if late nights are *elevated for this user*.

### 1d. Trajectory signals (computed across sessions)

| Signal | Meaning |
|---|---|
| `X.streak` | Consecutive days of resolved outcomes on one project |
| `X.recurrence_unresolved` | Same problem/theme returning across ≥3 sessions without resolution |
| `X.dormancy_break` | A theme/project dormant ≥14 days suddenly revived |
| `X.project_terminal` | A long-lived project's final session (no return after ending markers) |
| `X.post_storm` | Current window follows a high-Tower/Devil window (adversity antecedent) |
| `X.incubation` | Theme recurs passively (reflection-only) then converts to action |
| `X.discontinuity` | Steady structure (rhythm, project, stack) abruptly ends |
| `X.valence_trend` | Slope of session valence over the window |

---

## 2. Card signatures

Format per card — `requires`: the constellation that must co-occur (gate; without it the card idles near zero). `supports`: signals that scale intensity. `suppressors`: signals that actively dim it. `shadow`: the variant reading, flagged separately on the board (reversed rendering). Psychology per `research/jungian-arcana.md`.

### 0 · The Fool — beginnings, beginner's mind
- **requires:** `T.new_start` + (`E.curiosity` | `E.excitement`)
- **supports:** high `B.project_entropy`, `T.play`, `E.amusement`, short exploratory sessions
- **suppressors:** `X.streak` on the same project (commitment ≠ Fool)
- **shadow:** many `T.new_start` with high `B.abandonment` and no revisits — leaps without landings

### I · The Magician — directed will, craft
- **requires:** `T.shipped` + low `B.error_rate` + high `B.velocity`
- **supports:** `E.pride`, `E.approval`, multi-step orchestration completed in one arc, resolved outcomes
- **suppressors:** `B.retry_loop` (grinding is not mastery)
- **shadow:** shipped via bypass/hack language ("just force it", "skip the checks") — will over craft

### II · The High Priestess — incubation, inner knowing
- **requires:** `T.reflection` + low `E.arousal` + no action outcome
- **supports:** `E.realization`, `E.curiosity` (quiet register), `X.incubation`, moderate `B.late_night`
- **suppressors:** high `B.velocity` (doing, not incubating)
- **shadow:** reflection loops that never convert (`X.recurrence_unresolved` on reflective themes) — withdrawal from the practical

### III · The Empress — generativity, tending
- **requires:** `T.tending` + (`E.caring` | `E.gratitude` | `E.love`)
- **supports:** recurring care of the same artifacts, content made for others, warm register toward collaborators
- **suppressors:** `T.crisis` (firefighting is not gardening)
- **shadow:** over-polishing — repeated tending of finished things, inability to release

### IV · The Emperor — structure, order
- **requires:** `T.structure` + regular `B.rhythm_irregularity` (i.e., LOW irregularity)
- **supports:** `E.approval`, planning documents, config/permissions/CI work, steady daily cadence
- **suppressors:** `B.regime_shift` (order is stability)
- **shadow:** process-for-its-own-sake — `T.structure` dominating while `T.shipped` starves

### V · The Hierophant — tradition, transmission
- **requires:** `T.convention` + (`E.trust`-register: `E.approval`, `E.admiration`)
- **supports:** doc-following, best-practice seeking, teaching others, invoking official guides
- **suppressors:** `T.new_start` heavy windows (heterodoxy)
- **shadow:** cargo-culting — convention citations coinciding with `E.confusion` (following without understanding)

### VI · The Lovers — the fateful choice
- **requires:** `T.decision` + mixed-valence emotion (`E.desire`/`E.optimism` co-present with `E.confusion`/`E.nervousness`)
- **supports:** option-comparison sessions, torn language, decisions with identity stakes
- **suppressors:** instant resolution (a real Lovers choice lingers)
- **shadow:** the same choice revisited across sessions without commitment (`X.recurrence_unresolved` on a `T.decision` theme)

### VII · The Chariot — momentum, visible victory
- **requires:** `X.streak` + high `B.velocity` + (`E.excitement` | `E.pride`)
- **supports:** high `E.arousal` with positive valence, `T.shipped` clusters, consecutive productive days
- **suppressors:** `B.abandonment`, `B.away`
- **shadow:** motion as escape — streaks with declining `E.valence` (running hard, feeling worse)

### VIII · Strength — befriending the beast
- **requires:** high `B.error_rate` or `B.retry_loop` + LOW-intensity negative emotion + eventual resolution
- **supports:** patient register under provocation ("ok, let's try again"), `E.optimism` co-present with `E.annoyance`, long sessions that end resolved without venting
- **suppressors:** `E.anger` peaks (the lion won)
- **shadow:** suppression — flat affect through mounting errors, then a delayed outburst in a later session

### IX · The Hermit — the lamp, the withdrawal
- **requires:** elevated `B.late_night` (vs. own baseline) + single-project immersion + `T.reflection` or deep solo work
- **supports:** low `B.project_entropy`, weekend deep sessions, contemplative low-arousal register, reduced collaborative topics
- **suppressors:** `T.tending` (Hermit is not relational)
- **shadow:** isolation with declining `E.valence` and rising `B.rhythm_irregularity` — the withdrawal that stops feeding

### X · Wheel of Fortune — the turning
- **requires:** `B.regime_shift` + external-cause language (reorgs, mandates, market, luck)
- **supports:** `E.surprise`, sudden project-mix inversion, fate/luck attribution in user's words
- **suppressors:** self-initiated pivots (that's the Fool or Death, not the Wheel)
- **shadow:** fatalism register — powerlessness language recurring across turns of the wheel

### XI · Justice — the reckoning
- **requires:** `T.retro` + `E.realization` + consequence-owning language
- **supports:** `E.remorse` (proportionate), fixing own bugs, explicit tradeoff-weighing, accepting feedback
- **suppressors:** blame-externalizing language
- **shadow:** punitive register — self-judgment beyond proportion ("I always ruin", "I'm an idiot" recurrence)

### XII · The Hanged Man — suspension
- **requires:** `T.stuck` (external blockage) + LOW `E.arousal` (fog/waiting, not fire)
- **supports:** `B.away`, `B.gap` after unresolved sessions, projects going quiet mid-arc, acceptance register
- **suppressors:** `B.retry_loop` (grinding is the Devil, not surrender)
- **shadow:** martyrdom register — helplessness performed, stagnation without the perspective shift

### XIII · Death — the molt
- **requires:** `T.ending` + `X.project_terminal`
- **supports:** `E.grief`/`E.sadness` co-present with `E.relief`, archiving/deleting/migrating-away, farewell language
- **suppressors:** revival of the "ended" thing within the window
- **shadow:** clinging — endings declared then reversed repeatedly; the dead thing kept on life support

### XIV · Temperance — the recalibration
- **requires:** `T.recovery` + `X.post_storm` + normalized telemetry (rhythm returning to baseline)
- **supports:** `E.relief`, positive-valence LOW-arousal register (contentment), cleanup/refactor sessions, restored `B.day_night_ratio`
- **suppressors:** ongoing `T.crisis`
- **shadow:** over-correction — oscillation between extremes (crunch → total absence → crunch)

### XV · The Devil — the chains
- **requires:** `B.retry_loop` + `X.recurrence_unresolved` + sustained negative valence with HIGH arousal
- **supports:** late-night grinding on the same target, obsession language ("one more try", "can't let this go"), `E.anger`/`E.annoyance` sustained across sessions, sessions that balloon (`B.session_length` extreme, unresolved)
- **suppressors:** resolution (the chain breaks), or the user *naming* the pattern (that's shadow-work, scored positively but distinctly)
- **shadow-positive:** explicit acknowledgment of the compulsion in the user's own words — the Devil faced rather than the Devil ridden

### XVI · The Tower — the lightning
- **requires:** `T.crisis` + `E.arousal` spike + `X.discontinuity`
- **supports:** `E.surprise`+`E.fear`+`E.anger` cluster, burst `B.error_rate`, emergency-hours sessions, destroyed/lost work, forced rewrites
- **suppressors:** planned teardown (that's Death)
- **shadow:** Tower-avoidance — visible structural failure signals accumulating while the user shores up the doomed thing (rising errors + rising `T.structure` on the same artifact)

### XVII · The Star — the replenishment
- **requires:** `X.post_storm` (HARD GATE — no adversity antecedent, no Star) + positive-valence recovery emotions (`E.relief`, `E.optimism`, `E.gratitude`)
- **supports:** honest/vulnerable register after difficulty, fresh starts on the ruins of the old, `X.valence_trend` positive
- **suppressors:** cynicism register (hope extinguished is the Star's absence)
- **shadow:** bypass — sudden positivity with no processing of the storm (positive words, unchanged telemetry)

### XVIII · The Moon — the fog
- **requires:** (`E.confusion` | `E.nervousness` | `E.fear`) + negative valence with LOW-to-mid arousal + no working hypothesis
- **supports:** mystery bugs, "this makes no sense", wandering sessions (many tools, no thread), `B.late_night`, questions that circle
- **suppressors:** `E.arousal` peaks (fire is Tower/Devil; the Moon is fog), a hypothesis forming
- **shadow:** confident wrongness — strong theories asserted then invalidated, repeatedly (delusion register)

### XIX · The Sun — the warmth
- **requires:** (`E.joy` | `E.amusement` | `E.excitement`) + high valence + smooth telemetry (low errors)
- **supports:** `T.play`, humor, exclamation density, sharing wins, daytime sessions, `E.love`/`E.gratitude` toward the work itself
- **suppressors:** negative telemetry contradicting positive words (that mismatch flags shadow)
- **shadow:** performative shine — positive language over degrading telemetry (the smile over the grind)

### XX · Judgement — the summons
- **requires:** `T.purpose` + (`E.realization` + gravity register) + `X.dormancy_break` OR explicit re-orientation
- **supports:** long-horizon self-review, revisiting old work with new intent, life-direction decisions, atonement/closure language
- **suppressors:** purpose-talk recurring with zero behavioral change (that's the shadow)
- **shadow:** the refused call — `T.purpose` recurrence with no `X` follow-through across the window

### XXI · The World — the completed circle
- **requires:** `T.shipped` on a LONG arc (project active ≥3 weeks) + `X.project_terminal` in its resolved form + (`E.pride` + `E.relief` + `E.gratitude`)
- **supports:** handoffs, releases, integration across multiple projects, ease register, cycle-closing language
- **suppressors:** immediate anxious pivot to the next thing (no integration)
- **shadow:** post-summit stagnation — completion followed by `B.gap` and flat affect (refusing the spiral's turn back to the Fool)

---

## 3. Scoring math

**Per-session raw score.** For session *s* and card *c*:
`R(s,c) = gate(s,c) × Σᵢ wᵢ · zᵢ(s)` — weighted sum of the card's signals, each z-scored against the user's own history. `gate(s,c) ∈ {0, 0.15, 1}`: full constellation met → 1; partial (missing one required element) → 0.15; else 0. The gate is what makes signatures constellations rather than keyword counts.

**Decay-weighted intensity.** `I(c) = Σₛ e^(−Δdays(s)/τ) · R(s,c)` with **τ = 10 days** (half-life ≈ 7 days) — the board genuinely drifts with the month.

**Trajectory terms** are computed on sliding 7- and 28-day windows and injected as session-independent addends where a signature references `X.*`.

**Inter-card dynamics** (applied after raw intensities):
- *Suppression pairs:* Sun ⊣ Moon, Chariot ⊣ Hanged Man, Temperance ⊣ Tower (opposing states dampen each other proportionally).
- *Reinforcement:* Moon+Hermit, Devil+Tower (each boosts the other ≤15% when both above threshold).
- *Antecedent gates:* Star and Temperance require `X.post_storm`; World requires a long arc. These are hard gates, not weights.
- *Vertical families* (Nichols): (I,VIII,XV) will→instinct→compulsion; (II,IX,XVI) interiority→withdrawal→collapse; (III,X,XVII) nature→fate→renewal; (IV,XI,XVIII) order→reckoning→dissolution; (V,XII,XIX) received→suspended→direct light; (VI,XIII,XX) choice→ending→call; (VII,XIV,XXI) drive→balance→wholeness. Family co-activation is reported as an insight, not a score modifier (v0.1).

**Normalization.** Intensities map to 0–100 by percentile against the user's own historical intensity distribution per card (never absolute). Board floor: all cards render ≥5 so the board has texture; top card caps at 100.

**Confidence.** Each card carries `confidence = f(evidence_count, signal_diversity)`. Low confidence renders *dimmer*, never brighter — uncertainty must not look like significance.

**Evidence.** Every lit card stores its top-k evidence: verbatim user quotes (for E/T signals) and telemetry facts (for B/X signals). Rendered on hover. No evidence → no glow.

## 4. Anti-Barnum guardrails (binding on the renderer)

1. **Behavior-anchored statements only** — every card explanation must cite specific, dated, falsifiable evidence ("The Devil is lit because you returned to the same failing deploy 5 sessions across 3 nights"), never trait language ("you are persistent").
2. **Contrastive display** — always show what is NOT lit and why ("The Tower is dark: no discontinuity events this month"). Barnum thrives on unfalsifiable universality.
3. **Confidence shown, not hidden.**
4. **Each card lists its off-switch** — what observed change would extinguish it.
5. **Framing rule:** reflective mirror in the projective-instrument tradition (Nichols/Rosengarten/Semetsky); no prediction, no diagnosis, no clinical language. The user can contest any reading; contested readings get flagged in future scoring.

## 5. Pipeline (v0.1)

1. **Ingest** — walk `~/.claude/projects/*/`, parse JSONL; filter human messages (`origin.kind=="human"`), collect ai-titles, telemetry fields; skip `isSidechain` records.
2. **Telemetry pass** (deterministic) — compute all `B.*` per session; maintain per-user baselines.
3. **LLM pass** (incremental, per new session) — few-shot annotator emits: GoEmotions multi-label + confidence, valence/arousal, `T.*` topical flags, outcome (resolved/unresolved/abandoned), evidence quotes. Cache per sessionId; never re-score.
4. **Trajectory pass** — sliding-window `X.*` computation.
5. **Score** — per §3; emit `board-state.json` (22 intensities + confidences + evidence + shadow flags).
6. **Render** — the living board artifact reads `board-state.json`; intensity → glow/pulse animation curve; shadow flag → inverted card treatment; hover → evidence panel.
7. **Redeploy** — `/tarot` skill re-runs 1–6 incrementally and republishes the same artifact URL.
