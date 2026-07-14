# Research: Computational inference of emotional/psychological state from text + behavioral telemetry

> Compiled 2026-07-14 by a research agent, for the Gwelh-di-nees tarot-board engine.
> Purpose: ground the "emotional" and "behavioral telemetry" signal layers of the archetype signatures.

## Section 1 — Emotion taxonomies (intermediate annotation layer)

### GoEmotions (Google Research, Demszky et al. 2020)
- 58k manually annotated Reddit comments, multi-label. Largest fine-grained emotion dataset.
- **The 27 emotions:** admiration, amusement, anger, annoyance, approval, caring, confusion, curiosity, desire, disappointment, disapproval, disgust, embarrassment, excitement, fear, gratitude, grief, joy, love, nervousness, optimism, pride, realization, relief, remorse, sadness, surprise — plus **neutral**.
- Grouping: 12 positive, 11 negative, 4 ambiguous, 1 neutral. Rollups published: 27 → Ekman-6 → sentiment-3.
- **Fit: strong.** Conversational-register data; multi-label; labels (confusion, curiosity, annoyance, disappointment, approval, realization, gratitude) map unusually well onto developer↔assistant dialogue. Caveat: adjacent labels (annoyance/anger, nervousness/fear) are the confusion pairs for humans and models alike.

### NRC Emotion Lexicon / EmoLex (Mohammad & Turney)
- ~14k word→emotion associations, Plutchik's 8 primaries + positive/negative.
- Companion **NRC-VAD lexicon**: ~20k terms scored continuously on Valence / Arousal / Dominance.
- **Fit: low as engine, useful as cheap deterministic baseline.** Bag-of-words; misfires on jargon ("kill the process", "fatal error", "crash"). Never use raw lexicon counts on developer text without domain filtering.

### Plutchik's Wheel
- 8 primaries in 4 opposing pairs: joy↔sadness, trust↔disgust, fear↔anger, anticipation↔surprise. 3 intensity levels each (annoyance→anger→rage); adjacent primaries form dyads (joy+trust=love, anticipation+joy=optimism).
- **Fit: theory scaffold, not annotation schema.** The intensity axis and opposition structure are conceptually useful (maps nicely to card intensity + inter-card suppression).

### LIWC (LIWC-22)
- ~100+ validated word categories, linguistic style + psychology. Proprietary.
- Real utility = the **style-marker literature**: elevated first-person-singular pronoun rate and negative-emotion word rate are established distress/depression correlates. Replicable as engineered features without licensing LIWC.

### Dimensional models (Russell circumplex, PAD/VAD)
- **Valence × Arousal** distinguishes stressed-frustrated (neg valence, high arousal) from flat-burned-out (neg valence, low arousal) — critical distinction for our card mapping (e.g., Tower/Devil vs. Hanged Man/Moon).
- Dominance explains much less variance; often dropped.
- **Fit: high — recommended aggregation layer.** Dimensional scores average and trend over a month far more meaningfully than categorical votes.

**Cross-taxonomy design note:** recommended intermediate layer = {GoEmotions-27 categorical (with rollups)} + {valence, arousal continuous}, both emitted by the LLM per human message; lexicon baseline only as drift/sanity check.

## Section 2 — Digital phenotyping (behavioral telemetry → mood)

Passive behavioral signals show **real but modest** correlations with mood — good for aggregate/relative change over weeks, NOT point-in-time individual diagnosis. Matches monthly-aggregation design.

- **Circadian/timing disruption — strongest signal class.** Phase delays → depressive episodes; phase advances → manic/hypomanic (episode-prediction AUC 0.80 depression, 0.95–0.98 mania from sleep+circadian features; npj Digital Medicine, Lim et al.). Regularity of rhythm matters more than volume. Our proxies: session time-of-day, regularity of daily onset/offset, weekend/weekday rhythm, late-night session rate.
- **Activity/mobility:** StudentLife (Dartmouth) — sensed activity/mobility/sleep correlated with PHQ-9, stress, loneliness. Location variance/entropy vs depression r ≈ −0.43 to −0.46 (Saeb et al. JMIR 2015). Conceptual analog: breadth/variety of project activity.
- **Session rhythm:** reduced daytime usage + shift toward night associates with higher depression scores. Analogs: sessions/day, day-night ratio, usage gaps.
- **Keystroke dynamics & latency — closest analog to retry-loop telemetry.** BiAffect (Zulueta et al.): content-free typing metadata predicted mood severity (depression R² = 0.63, mania R² = 0.34). Backspace/correction rates associate with mood symptoms (JMIR 2024). Our retry loops, error frequency, rephrase behavior, response latency have published precedent as psychomotor/cognitive-load proxies.
- **Sleep:** inferable from overnight session gaps; core feature in nearly all mood models.

**Caveats to encode:** group-level correlations are modest (r 0.3–0.5); **per-user baselines beat cross-person models** — detect deviation from own history, not absolute levels. Field has reproducibility gaps. Timing signals confounded by deadlines/workload — late-night crunch ≠ insomnia-driven distress; control for workload context.

## Section 3 — Affect detection in DEVELOPER contexts

- **Murgia et al.** (Apache issue comments): developers detectably express gratitude, joy, sadness. More context → more human rater disagreement (emotion labeling in SE is genuinely ambiguous).
- **Graziotin et al.** (developer (un)happiness program): 42 consequences of unhappiness, 32 of happiness; biggest effects on productivity & quality via cognition, creativity, flow. Unhappiness → low motivation, withdrawal, delays, lower quality. **Gives us the validated construct vocabulary: flow, motivation, cognitive performance, withdrawal.**
- **Mäntylä et al. (MSR 2016):** mined VAD across ~700k Jira issues. Priority increase → higher arousal; longer resolution time → rising assignee arousal; resolution → valence spike. **Direct precedent for fusing text-affect with workflow metadata**; arousal-rising-with-unresolved-time is our best-supported distress marker (retry loops, long stuck sessions).
- **LLM-era findings:** "Emotional Strain and Frustration in LLM Interactions in SE" (EASE 2025); Copilot frustration studies (arXiv 2504.06808). Frustration drivers: can't build mental model, new tools, oversized tasks, bad estimates. Highly on-point for AI-assistant conversation logs.
- **SE sentiment tool pitfalls:** general tools misclassify jargon as negative ("kill", "crash", "fatal", "abort" are neutral in code). Tools disagree with humans AND each other (κ between tools only ~0.45–0.59); tool choice can flip study conclusions. Lin et al. ICSE 2018 (negative-results paper): no tool reliably separates negative from neutral on SE data even after retraining on 40k labeled sentences. Human gold-standard κ itself only ≈ 0.74.
- **Implication:** use an LLM with explicit domain instructions (code negativity ≠ emotional negativity); treat negative/frustration as the hardest, most error-prone class.

## Section 4 — LLMs as emotion annotators: best practices & failure modes

**Strengths:** GPT-4-class annotation preferred over human annotations 62% of the time (GoEmotions subset: 66.4%) — arXiv 2408.17026. Matches human reliability on sentiment/coarse emotion presence.

**Failure modes:**
1. **Intensity and sarcasm poorly captured** — trust categorical presence over magnitude; corroborate intensity with telemetry.
2. **Overconfident single labels** — LLMs capture labels, not human-like uncertainty distributions. Require multi-label + confidence.
3. **Lexical transparency bias:** explicit emotion words annotated reliably; implicit emotion ("well that didn't work either", terse replies, repeated rephrasing) **systematically under-detected**. Telemetry channel exists precisely to cover this blind spot.
4. **Zero-shot underperforms** — use few-shot with developer-context examples + reason-then-label.
5. **Cultural/demographic bias** from training distribution; validate against the experiencer (the user can contest readings).

**Best-practice checklist:** few-shot domain examples; chain-of-thought; multi-label + confidence; emit categorical AND valence/arousal; aggregate monthly before trusting (noise smooths out); fuse with telemetry; per-user baselines; workload controls; guard against negative-class overconfidence.

**Ethics/validity posture:** all of this is modest-confidence reflective signal for self-reflection — explicitly NOT clinical or evaluative judgment. Enforce in output layer.

## Top-level synthesis for the engine

1. Intermediate layer = GoEmotions-27 (+ rollups) categorical + valence/arousal continuous, per human-typed message.
2. Two fused channels: LLM-read text (strong on explicit affect) + behavioral telemetry (covers implicit affect blind spot).
3. Frame monthly output around validated constructs: (un)happiness, frustration, flow, withdrawal — with valence×arousal separating stressed-frustrated from flat-burned-out.
4. Fusion precedent: Mäntylä (text VAD + workflow metadata → burnout early warning).
5. Per-user baselines + monthly aggregation + workload controls; never diagnostic.

## Key sources
- GoEmotions: arXiv 2005.00547; research.google blog
- NRC EmoLex / NRC-VAD: saifmohammad.com
- Circumplex: PMC2367156; PAD model overviews
- Wearable circadian mood prediction: Nature npj Digital Medicine (Lim et al.)
- StudentLife: studentlife.cs.dartmouth.edu
- Saeb et al. JMIR 2015 (phone sensors & depression)
- BiAffect keystrokes: PMC6076371; JMIR 2024 backspace study; Sci Reports 2022 meta-analysis
- Murgia et al. (Empirical SE); Graziotin arXiv 1703.04993, 1904.08239
- Mäntylä MSR 2016 (VAD burnout mining)
- EASE 2025 LLM frustration; arXiv 2504.06808 Copilot frustration
- Lin et al. ICSE 2018; Novielli et al. EMSE replication
- LLM annotation: arXiv 2408.17026, Nature Sci Rep 2025, arXiv 2503.16883, PMC12826563, arXiv 2604.27345, arXiv 2505.24493
