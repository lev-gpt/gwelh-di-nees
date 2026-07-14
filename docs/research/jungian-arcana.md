# Research: Jungian/psychological definitions of the 22 Major Arcana

> Compiled 2026-07-14 by a research agent, for the Gwelh-di-nees tarot-board engine.
> Purpose: ground each card's "core archetype" in the post-Jungian interpretive tradition (defensible psychology, not divination).

## Source base

- **Sallie Nichols, *Jung and Tarot: An Archetypal Journey* (1980; reissued 2019 as *Tarot and the Archetypal Journey*).** Primary anchor. Taught tarot symbolism at the C.G. Jung Institute, LA; Marseille deck; the 22 Trumps as images of autonomous archetypes; explicitly anti-fortune-telling. Each chapter includes how the archetype pathologizes when enacted literally.
- **Arthur Rosengarten, *Tarot and Psychology: Spectrums of Possibility* (2000).** Clinical psychologist. Each card = a "spectrum of possibility" (continuum, not fixed upright/reversed). Tarot as projective/meaning-making instrument compatible with psychotherapy.
- **Jung's own references (sparse but real):** Visions Seminar, 1 March 1933 — trumps are "sort of archetypal ideas… symbols with which one plays, as the unconscious seems to play with its contents"; compares tarot to the I Ching as an intuitive method for reading the present constellation of the unconscious; names the Devil, Hanged Man, Tower, Sun, Wheel of Fortune. CW 9i §81 — tarot "seem distantly descended from the archetypes of transformation," with an "enantiodromian" rhythm. 1950: assigned Hanni Binder to research tarot among "intuitive, synchronistic methods." Jung never produced card-by-card psychology.
- **Inna Semetsky** — academic treatments: tarot as projective technique (2006); *Re-Symbolization of the Self* (2011); analyzes Devil–Tower–Star as a psychological triad.
- Secondary cross-validation ("consensus"): kerykeion.net three-septenary model, elvitarot.com, labyrinthos.co.

**Ordering caveat:** Marseille (Nichols/Jung): Justice = VIII, Strength = XI. Rider-Waite-Smith swaps them. Store both index mappings; meanings are deck-independent.

## Per-card entries

```yaml
- card: "0 – The Fool"
  core_archetype: "Puer aeternus / Trickster / unconditioned Self-potential; numbered zero — bridges beginnings and endings"
  psychological_state: "Openness before commitment: the psyche at the threshold of a new life-cycle, acting on intuition and spontaneity rather than plan. Risk-tolerance, playfulness, beginner's mind, willingness to look foolish. The Fool prevents archetypal calcification — keeps personality from freezing into any one role."
  shadow: "Recklessness, aimlessness, chronic non-commitment; the puer who never lands — refusal of responsibility, impulsive leaps, denial of consequences."
  source: "Nichols ch.3; consensus"

- card: "I – The Magician"
  core_archetype: "Conscious will / ego-agency; Trickster-turned-Creator (Hermes/Mercurius — Fool's trickster energy made intentional and disciplined)"
  psychological_state: "Focused, directed energy: translating inner potential into outer effect — skill, initiative, self-efficacy, 'I can shape my reality.' Mediates conscious and unconscious. Agency, resourcefulness, deliberate craft."
  shadow: "Manipulation, con-artistry, illusion and self-deception; inflation of personal will; creation flipping into destruction."
  source: "Nichols ch.4; consensus"

- card: "II – The High Priestess"
  core_archetype: "Anima in high development / receptive inner wisdom; guardian of the unconscious threshold; Sophia"
  psychological_state: "Receptivity to inner knowledge: intuition, containment, patience, listening to what is not yet conscious. Holding wisdom in potential rather than acting on it; incubating rather than deciding."
  shadow: "Withdrawal into passivity; secretiveness, knowledge withheld; emotional coldness; being swallowed by the inner world (dissociation from practical life)."
  source: "Nichols ch.5; consensus"

- card: "III – The Empress"
  core_archetype: "Great Mother — nurturing/creative aspect; Eros and fertility principle"
  psychological_state: "Generativity: nurture, abundance, embodied creativity, care that makes things grow — projects, relationships, bodies. Comfort with the material world; hospitality, warmth, creative fertility."
  shadow: "The Devouring Mother: smothering, over-protection, possessive control through care; destructiveness when nurture is thwarted."
  source: "Nichols ch.6; consensus"

- card: "IV – The Emperor"
  core_archetype: "Father archetype / Logos; ordering principle of civilization; four = wholeness/stability"
  psychological_state: "Structure-building: authority, boundaries, rules, long-range planning, protection of what one has built; the move from instinctual existence to conscious, articulated order. Leadership, discipline, reliability."
  shadow: "Rigidity and authoritarianism; tyranny, domination, suppression of feeling; brittle control."
  source: "Nichols ch.7; consensus"

- card: "V – The Hierophant"
  core_archetype: "Wise Old Man in collective/institutional form; the religious instinct; persona-conferring tradition"
  psychological_state: "Meaning through tradition: lineage, moral community, teacher-student transmission; conscience formation. Seeking mentors, adherence to shared values, conventional belonging, teaching."
  shadow: "Dogmatism, fanaticism, moral absolutism; blind conformity; persona mistaken for self; empty conventionality."
  source: "Nichols ch.8; consensus"

- card: "VI – The Lovers"
  core_archetype: "First fateful conscious choice; Eros as catalyst; union of opposites in nascent form"
  psychological_state: "Value-differentiation under desire: the ego's first big decision made without external authority, where one must own what one loves and commits to. Relationship formation, values conflicts, torn loyalties, decisions of the heart."
  shadow: "Serial outward projection instead of integration (Don Juanism); indecision and value-drift; possession by desire; choices that betray one's own values."
  source: "Nichols ch.9; consensus"

- card: "VII – The Chariot"
  core_archetype: "Ego triumphant / heroic persona; the well-constructed ego at the peak of the first half of life"
  psychological_state: "Directed momentum: willpower harnessing opposing drives (two horses = physical and spiritual energies) toward a goal; competence, victory, external mastery, identity consolidation. Ambition, drive, self-control, visible success."
  shadow: "Ego inflation and hubris; persona as armor concealing the true self; compulsive motion as escape; winning as substitute for meaning."
  source: "Nichols ch.10; consensus"

- card: "VIII – Justice (Marseille; XI in RWS)"
  core_archetype: "Psychic compensation / the reality principle; inner arbiter"
  psychological_state: "Honest self-accounting: owning consequences, weighing one's own innocence and guilt simultaneously (everyone carries both); the sword as discrimination. Fairness, accountability, accepting feedback and consequences."
  shadow: "Denial and self-deception; rationalizing; scapegoating and projection of guilt; punitive perfectionism, harsh judgmentalism."
  source: "Nichols ch.11; consensus"

- card: "IX – The Hermit"
  core_archetype: "Wise Old Man in individual form; introversion as developmental necessity; the lamp = individually won insight"
  psychological_state: "Deliberate withdrawal to find meaning: the turn inward, solitude used for integration, wisdom from lived experience not texts. Retreat, reflection, mentoring from earned experience, reduced social appetite with increased depth."
  shadow: "Literal identification with the archetype (Nichols: the young person who grows the beard, founds the cult, or collapses into vegetable-like depression); escapist isolation; misanthropy; depression masked as 'depth.'"
  source: "Nichols ch.12; consensus"

- card: "X – Wheel of Fortune"
  core_archetype: "Fate / enantiodromia — the cyclical, amoral turning of psychic and outer life (named by Jung, 1933)"
  psychological_state: "Confronting what the ego does not control: reversal of fortune, life-cycle transitions, recognition of patterns larger than the ego. Adapting to upheaval, luck attribution, tolerance of uncertainty. Counsel: meet the wheel with creative imagination, not rigid 'why?' logic."
  shadow: "Fatalism and victimhood; compulsive repetition — riding the wheel up and down without insight; superstitious externalization of responsibility."
  source: "Nichols ch.13; Jung Visions Seminar 1933; consensus"

- card: "XI – Strength (Marseille; VIII in RWS)"
  core_archetype: "Integration of instinct — the mediatrix gently taming the inner beast (coexistence, not combat)"
  psychological_state: "Befriending the drives: relating to aggression, appetite, and libido with patience instead of repression or acting-out. The lion = raw instinct that is also creative power. Courage without force, emotional self-regulation, gentle firmness."
  shadow: "Suppressed instinct returning as eruption or somatization; weakness masquerading as virtue; brutality when the lion wins; muzzling the beast rather than relating to it."
  source: "Nichols ch.14; consensus"

- card: "XII – The Hanged Man"
  core_archetype: "Voluntary sacrifice / ego-suspension; initiatory reversal (cited by Jung, 1933)"
  psychological_state: "Enforced or chosen inactivity that converts to insight: life on hold — waiting, illness, depression-as-incubation — during which the dominant attitude is inverted and a new center of strength discovered. Surrender, perspective reversal, productive passivity."
  shadow: "Sterile stagnation; martyrdom and self-victimization; passive-aggressive helplessness; sacrifice performed for an audience; paralysis without transformation."
  source: "Nichols ch.15; Jung 1933; consensus"

- card: "XIII – Death"
  core_archetype: "Archetype of transformation — mortificatio/dismemberment (Edinger via Nichols; Jung CW 9i)"
  psychological_state: "Ending as precondition of renewal: mourning an outgrown identity, role, relationship, or self-image. 'Nothing in nature is lost; previous experiences, when assimilated, contribute to new life.' Letting go, chapter closure, grieving, identity molt."
  shadow: "Clinging to the dead form: resistance to change, denial of loss, frozen grief; nihilistic destructive purging; fear of change ruling behavior."
  source: "Nichols ch.16; Jung CW 9i §81; consensus"

- card: "XIV – Temperance"
  core_archetype: "Coniunctio-in-progress / the transcendent function; inner healer-guide (the alchemical angel blending opposites)"
  psychological_state: "Recalibration and synthesis after crisis: energies flowing again in a new direction, conscious and unconscious insights blending organically rather than forced. Moderation, patience, healing routines, balanced living, dialogue with oneself."
  shadow: "Imbalance and over-correction, all-or-nothing swings; lukewarm avoidance dressed as 'balance'; compartmentalization — refusing to let opposites meet."
  source: "Nichols ch.17; consensus"

- card: "XV – The Devil"
  core_archetype: "The Shadow — bondage to the repressed (Jung 1933: the hermaphroditic union of opposites 'in the shadow world' — wholeness in unredeemed form)"
  psychological_state: "Meeting one's own darkness: addiction, compulsion, toxic attachment, shame, the disowned traits projected onto others. Inner demons grow more powerful the longer ignored ('the more you ignore him, the more chained to his whims'). Compulsive patterns, secrecy, self-sabotage — and, positively worked, the courageous naming of these."
  shadow: "Continued repression and projection — moralistic disowning of one's darkness; or full possession: acting the shadow out, bondage normalized."
  source: "Nichols ch.18; Jung 1933; Semetsky (Devil–Tower–Star triad); consensus"

- card: "XVI – The Tower"
  core_archetype: "Enantiodromian collapse — destruction of the false structure; deflation of ego/persona (cited by Jung, 1933)"
  psychological_state: "Sudden dismantling of a self-limiting construction: a worldview, project, or defensive system that had become a 'mental prison built out of rigid philosophies.' Felt as catastrophe, functionally a jailbreak. Crisis, rupture, humiliation, forced awakening."
  shadow: "Pure trauma without integration — chaos, breakdown (do not romanticize collapse; cf. trauma research); or Tower-avoidance: shoring up the doomed structure at any cost."
  source: "Nichols ch.19; Jung 1933; Semetsky; consensus"

- card: "XVII – The Star"
  core_archetype: "Renewal of the Self-connection after collapse; the naked (unmasked) psyche; mandala of orientation — 'a fixed center within chaos'"
  psychological_state: "Post-crisis hope and authenticity: the Tower's humiliation transmuted into humble self-acceptance; quiet replenishment (two urns: spiritual and physical nourishment); renewed trust in a guiding center beyond the ego. Openness, vulnerability without defense, restored optimism."
  shadow: "Despair and disconnection — hope extinguished, cynicism; or ungrounded spiritual bypassing that skips the inner work the card presupposes."
  source: "Nichols ch.20; Semetsky; consensus"

- card: "XVIII – The Moon"
  core_archetype: "The collective unconscious itself; the Dark Night of the Soul; the ambivalent Moon-Goddess (a landscape with no human figures)"
  psychological_state: "Deep immersion in the non-rational: confusion, primal anxiety, dreams and regressions, archaic material surfacing; depression experienced as loss of human contact. Resolution: empathy with the creatures of the deep — integrating rather than destroying fear-images. Disorientation, projection, emotional fog, intuitions that cannot yet be verified."
  shadow: "Delusion and self-deception; engulfment by the unconscious (loss of reality-testing at the extreme); paranoia; refusing the crossing — staying in the fog."
  source: "Nichols ch.21; consensus"

- card: "XIX – The Sun"
  core_archetype: "Reborn consciousness; the divine child (twins at play) / union of opposites in innocent form (cited by Jung, 1933)"
  psychological_state: "Earned clarity and joy: recovery of childlike spontaneity on the far side of the dark passage — not naive but restored; direct illumination replacing received dogma; vitality, warmth, play as access to creativity. Openheartedness, sociability, transparent happiness."
  shadow: "Arrogance and grandiosity (solar inflation); performative positivity; naive denial of remaining shadow; burnout from relentless shine."
  source: "Nichols ch.22; Jung 1933; consensus"

- card: "XX – Judgement"
  core_archetype: "Vocation — the call of the Self; resurrection of buried psychic contents (the trumpet wakes the figure from the tomb of unconsciousness)"
  psychological_state: "Answering an inner summons: conscious response to the call to become who one is — new direction experienced as obligation as much as joy; life review and self-forgiveness; mature renewal, not rebirth into childishness. Decisive re-orientation, purpose-claiming, answering the call."
  shadow: "Refusal of the call — staying in the tomb; harsh self-judgment or judgmentalism of others; conversion-inflation (grandiose 'chosenness')."
  source: "Nichols ch.23; consensus"

- card: "XXI – The World"
  core_archetype: "The Self realized — individuation's (provisional) completion; the dancer in the mandala-wreath"
  psychological_state: "Dynamic wholeness: the center of personality shifted from ego to Self; opposites held in moving balance (the figure dances — wholeness is rhythm, not endpoint); belonging simultaneously to inner and outer worlds. Completion of major cycles, integration, ease, generative participation."
  shadow: "Fragmentation at the threshold of completion; premature closure ('faked' wholeness); stagnation after achievement — refusing the spiral's next turn back to the Fool."
  source: "Nichols ch.24; consensus; kerykeion"
```

## The Fool's Journey as individuation (three septenaries)

- **The Fool (0)** stands outside the sequence: unconditioned potential, re-enters at every stage.
- **I–VII (ego construction; "Realm of the Gods" — archetypes as external authorities):** Magician & High Priestess = conscious/unconscious polarity; Empress & Emperor = internalized mother/father, nature/structure; Hierophant & Lovers = collective values vs. first individual choice; Chariot = the triumphant, well-constructed ego. Jung's "first half of life."
- **VIII–XIV (the turn inward; "Realm of Equilibrium"):** Justice = self-accounting; Hermit = introversion, meaning-search; Wheel = ego discovers it is not master; Strength = befriending instinct; Hanged Man = ego suspension; Death = death of outdated identity; Temperance = the transcendent function knitting things back together. The midlife descent.
- **XV–XXI (deep unconscious → emergence of the Self):** Devil = shadow confrontation; Tower = destruction of the false structure; Star = reconnection with orienting center; Moon = crossing the collective unconscious; Sun = reborn consciousness; Judgement = vocation answered; World = wholeness as dynamic balance.
- **Structural notes:** it's a **spiral, not a line** — the World hands back to the Fool. Nichols also reads the three rows *vertically* (e.g. Magician–Strength–Devil = the same energy at three depths) — useful for card "families" and inter-card reinforcement logic.
- **Historical honesty:** Jung never articulated a "Fool's Journey" — it's a 20th-century construction (Eden Gray coined the phrase, 1970; Nichols 1980 is its most rigorous Jungian statement).

## Scholarly criticism and caveats (for the guidebook's honesty plaque)

1. **Jung's engagement was marginal** — one seminar passage, one CW paragraph, a letter with a factually wrong "gypsy" origin claim, and a short-lived research assignment. "Jungian tarot psychology" is a post-Jungian construction (chiefly Nichols). Don't cite Jung for per-card meanings.
2. **Historical anachronism** — tarot was a 15th-c. Italian card game (trionfi); esoteric meanings were invented in the 1780s French occult revival (Court de Gébelin's Egyptian fantasy) and elaborated by Lévi/Waite/Golden Dawn. Historian Michael Dummett is dismissive of occult readings. The images are Renaissance-Christian allegory — weakens strong "collective unconscious" claims, leaves the weaker claim (culturally powerful, psychologically resonant motifs) intact.
3. **Archetype theory itself is contested** — not empirically established in mainstream psychology; Hillman argued archetypes admit endless imaginal readings, so any card-to-archetype table is an interpretive choice, not fact.
4. **Barnum/Forer effect** — vague universal statements rated as personally accurate; projective formats especially prone. Mitigations: falsifiable behavior-anchored statements, contrastive card assignments, reported confidence, avoid universally flattering language.
5. **Cold-reading confound** — literature reviews find no predictive validity; perceived accuracy is explained by cold reading, confirmation bias, subjective validation. Rosengarten's empirical pilot was tiny/anecdotal.
6. **The defensible framing** — tarot as **projective/hermeneutic stimulus** (analogous to TAT/Rorschach) for self-reflection, with no predictive claims. Note: projective techniques themselves have contested psychometric standing.
7. **Gender essentialism critique** — Nichols' 1980 anima/animus framing reflects mid-century essentialism; treat these as energic principles (receptive/structuring), not sex-typed claims.
8. **Deck-dependence** — meanings partly artifacts of specific deck iconography; fix one canonical mapping and document it.

**Practical implication:** per-card definitions are defensible as *psychological state descriptions grounded in the post-Jungian interpretive tradition* (cite Nichols primarily) provided the system (a) makes no predictive claims, (b) presents assignments as reflective metaphors, (c) discloses the mapping is an interpretive tradition, not established science.

## Key sources
Mary K. Greer "Carl Jung and Tarot" · Seba Library & Bookey summaries of Nichols · kerykeion.net "Tarot and the Process of Individuation" · elvitarot.com · labyrinthos.co · Aeclectic review of Rosengarten · Semetsky (Monash; Academia.edu) · Bowdoin Science Journal "It's in the Cards" · ResearchGate "Tarot cards: a literature review" · Juliette Wood "Secret Traditions in the Modern Tarot" · Decker/Dummett *A Wicked Pack of Cards* · Open Culture "Carl Jung on the Power of Tarot Cards"
