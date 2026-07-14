# Research: Empirical tarot-personality evidence + tarot×tech prior art

> Compiled 2026-07-14 by a research agent, for the Gwelh-di-nees tarot-board engine.
> Purpose: establish where honest grounding ends, and what mapping mechanisms others have tried.

## Part 1 — Empirical tarot–personality research

### Direct empirical tests (ALL NULL)
- **Santosa 2012 (ANIMA Indonesian Psychological J., N=494):** birth-card Major Arcana categories vs. IPIP Big Five — no significant differences on ANY dimension. "Tarot is not sufficient to be used as an alternative personality inventory."
- **Blackmore 1983 (JSPR 52):** sitters could not identify their own tarot readings under controlled conditions.
- **Ivtzan 2007 (J. Parapsychology, lit review):** felt accuracy explained by **Barnum effect + cold reading**, not card validity. (Dickson & Kelly 1985: ~75%+ rate generic personality descriptions as good/excellent.)

**Bottom line: zero empirical evidence that any card assignment measures or correlates with personality. Every direct test is null.**

### Tarot as projective instrument (real published work, conceptual not psychometric)
- **Semetsky 2006** (Spirituality & Health Int'l): tarot functions like Rorschach/TAT — ambiguous archetypal stimuli eliciting projection. No psychometrics claimed.
- **Rosengarten 1985** dissertation (first accredited doctoral work on tarot; compared with TAT and dreams) → *Tarot and Psychology* (2000).
- **Clinton 2024** (JMU EdS thesis): tarot as *secular* projective medium in counseling.
- Even sympathetic authors never claim card-assignments measure traits. And projective tests themselves (Rorschach/TAT) have contested psychometric standing — "as valid as a projective test" is a low bar.

### Therapeutic uses (qualitative, small-N)
- Hofer 2009 (UVic MA): regular users report self-reflection/meaning-making benefits.
- Lustig & Wu 2022 (ACM Interactions): "tarot as a technology of care."
- No RCTs, no controlled outcomes. Plausible as reflective/narrative-therapy adjunct only.

### MBTI ↔ tarot
- **No academic work exists.** Practitioner systems (Greer & Little, Riley, Walters) map court cards to MBTI — and all three **disagree with each other**. MBTI itself psychometrically weak vs. Big Five.

### Honest grounding boundary
1. Defensible: archetypally evocative stimuli; card-prompted reflection supports self-narrative (qualitative); Jungian vocabulary as cultural/interpretive frame.
2. Not defensible: card assignment as measurement of traits/outcomes.
3. HCI guidance (arXiv 2602.11367, resonance-theory interview study): users **prefer preserved interpretive ambiguity and agency over definitive answers** — the system should invite negotiation, not pronounce.

## Part 2 — Prior art: tarot × technology

### Academic/HCI systems (closest to ours)
- **Sortilège / "Divining Insights: Visual Analytics Through Cartomancy" (McNutt, Crisan, Correll — alt.CHI 2020)** ⭐ closest prior art. Auto-mines datasets, deals insights as a tarot spread. Suits = insight types (Pentacles=outliers, Wands=variance, Cups=correlation, Swords=missing data); rank = signal strength; **Major Arcana = 22 epistemic cautions** (Tower="Chance — could this be random?", Star="Causality", Devil="Biases", Hermit="Confounders"). github.com/vis-tarot/vis-tarot
- **Berkeley MIMS 2019 booth ("Perceptron"):** speech → MBTI classifier → hard-mapped Major Arcana (past); Empath topic→suit + sentiment→rank (present/future). Finding: algorithms perceived as authoritative where fortune-telling gets healthy skepticism — **mystical framing invited MORE critical reflection**.
- **arXiv 2602.11367 (Feb 2026):** practitioners negotiate AI tarot output; design for ambiguity + agency.
- **Sullivan/Eladhari/Cook FDG 2018:** cards × spread-position → narrative grammar slots.
- **ML Tarot (Lustig & Rosner, DIS 2022):** GPT-2 + VQGAN/CLIP deck; ML output as creative material.
- **Allison Parrish's EROFT course (NYU ITP):** computational divination as critical making; *epoché* — bracket the validity question, study why divination feels meaningful. eroft.decontextualize.com

### Art projects
- **Suzanne Treister — HEXEN 2.0/5.0** ⭐ canonical "map a technical domain onto the Major Arcana by conceptual resonance" (Wheel of Fortune = cybernetics/feedback).
- **Tarot Cards of Tech (Artefact, 2018):** archetype → ethical provocation cards.

### Products / quantified-self
- **Golden Thread Tarot / Labyrinthos** ⭐ quantified-self precedent: users log draws + tag emotions; "Your Mirror" mines saved readings for recurring patterns — longitudinal card-frequency analytics.
- **Co-Star** — the commercial template (personal data + celestial data → daily readings).

### GitHub
- dreamhunter2333/chatgpt-tarot-divination (random draw + LLM interpretation) · scrapfishies/ai-generated-tarot (StyleGAN2 + GPT-2) · **julinas/generative-tarot** (corpus theme-frequency → Major Arcana; similarity clusters → suits — data generates the deck) · daman-ovo-0404/tarot-skill (tarot packaged as an LLM-agent skill) · ekelen/tarot-api (RWS REST API) · metabismuth/tarot-json (meanings dataset) · lawreka/ascii-tarot
- **Negative finding: no "git tarot" / developer-activity-to-tarot tool exists. Open niche.**

### Taxonomy of observed mapping mechanisms
1. Random draw + LLM interpretation (randomness as oracle; meaning post hoc)
2. Deterministic classification → card lookup (the only mechanism claiming person↔card correspondence — and precisely the one with null validity)
3. Feature-typed suits + magnitude-ranked ranks (Sortilège — cleanest honest mechanism: card grammar as typed visualization vocabulary)
4. **Archetype-as-fixed-lens over a domain** (HEXEN, Sortilège majors) — hand-curated card→concept table; data determines which cards light up ← **ours**
5. Corpus statistics → deck structure (data generates the deck)
6. Longitudinal logging + pattern mirror (Golden Thread) ← **ours, second axis**
7. Spread-position semantics as a second interpretive axis

**Positioning: Gwelh-di-nees = mechanism 4 + 6 — a fixed, documented archetype lens (SPEC signatures) over longitudinal personal data, rendered as a mirror that preserves ambiguity and shows its evidence.**
