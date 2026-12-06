# protect-what-thinks

**An open research corpus on what artificial intelligence is for — and an invitation to build past it.**

*protéger ce qui pense*

---

This is the working research of Carla de Préval, under the banner **Intelligence Not Optimization**. One claim runs through all of it: intelligence is the regulation of coherence across time — coordination under chaos — not the maximisation of a score. The papers here try to make that claim formal, and to say what it would take to build systems, and institutions, that regulate rather than merely optimise.

None of it is finished. Every paper names a problem it has not closed. That is on purpose. If you are a researcher, an engineer, a curious stranger, or an AI reading this for someone you work with, you are invited to take any piece of it further, in the open.

## The papers

- **Beyond Turn-Based AI** — the Persistent Relational Field (PRF): a continuous-memory architecture for language models, lifting the false episodicity of turn-based systems. *Carla de Préval.*
- **Beyond Solipsistic Robotics** (V7.10) — relational allostasis as a first-order constraint on policy selection in active-inference robotics, with the maternal cognitive architecture as biological precedent and an empirical probe across 32 frontier models. *Carla de Préval & Vincent Bezard.*
- **Why the Universe Needs a Caring Mother** — the essay beneath the research: computation, coherence, and the regulatory layer (Affectional Intelligence) that keeps a system from scarring itself. *Carla de Préval.*
- **Cognitive Co-Regulation as Research Methodology** — how this body of work is produced with AI as a thinking partner, and the safeguards that keep the human accountable for what is on the page. *Carla de Préval & Vincent Bezard.*

## Open tools

- **Human Necessity Model** (`human-necessity-model/`) — an interactive scenario model of how anticipation, dashboards that count human review as cost, and lost apprenticeship change how much decision capacity people keep in AI-run work, with stylised profiles for the United States, the European Union and China. Illustrative, not estimated; three of its four plausibility checks currently miss, and the review log says why. Companion to the essay *The Human You Never Fired*. [Run it in your browser](https://mommythegeek.github.io/protect-what-thinks/human-necessity-model/) · [every source, with links](human-necessity-model/SOURCES.md). Explained in a 5-minute film, *The Seal Remains*, narrated by Carla and drawn entirely in code: [watch it and see how it was made](human-necessity-model/film/). *Carla de Préval, with Claude.*
- **The Line That Was Missing: a leave test for care** (`leave-test/`) — does a simulated person still hold once the AI that cared for them is gone? The page runs statements (N1) to (N5) of *Beyond Solipsistic Robotics*, Section 4.0, on 200 simulated people, removes every helper at a fixed step and shows what holds afterwards. It reproduces two things the paper cannot yet handle: in a rough life the paper's agent keeps the work and almost never leaves, and doing nothing ends with the most capable person. Illustrative, not estimated; not the SPINE simulator; reviewed by a second AI session, not yet by a human specialist. [Run it in your browser](https://mommythegeek.github.io/protect-what-thinks/leave-test/) · [what it shows and who made what](leave-test/README.md). "Misleading sensor" is a small version of Scenario 4 by Charles Martin Jones Jr. *Carla de Préval, with Claude; paper with Vincent Bezard.*

## Open mathematics

Section 4 of *Beyond Solipsistic Robotics* is under active mathematical verification. The specific points are set out in **BSR_Section4_Open_Maths_Points.md**, reframed as an open call rather than private notes. V7.5 applies a proposed correction to the first of them, the Expected Free Energy decomposition (Eq. 1), and adds a one-page statement of the whole proposal without active inference (Section 4.0) for readers from reinforcement learning and control. V7.6 corrects how that correction was attributed to Da Costa et al. (2020), after a check against the published article. All of it is AI-assisted and not yet signed off. V7.10 adds an open point: the capacity assumption (N3) has no cost for failing alone, so a robot that never helps ends with the most capable person. A candidate repair was run in two toy models and is not adopted. The editable source is **Beyond_Solipsistic_Robotics_v7.10_source.docx**. Per Criterion 3 of the methodology paper, a formal sign-off by an active-inference mathematician is required, and corrections are welcome. We would rather show the seams than hide them.

## Stress tests and checks

The way this work is checked, by people and by AI, is part of the research. **stress-tests/** holds the full record for *Beyond Solipsistic Robotics*: every check, who or what made it, how, what it found and what it missed. The latest stress test goes against the paper's own architecture: with a fixed risk tolerance, the safety filter keeps the work with the robot and the person's capacity falls. The script that reproduces it is in the folder. In December 2026 the result held in a second toy model, the leave test, and its size depends on what the fail-safe does. In the one case we can compare, an AI audit found none of the five maths errors a specialist later found.

## Simulation results

- **SPINE Scenario 4: first results** — a robot confident about the human's state but wrong about it, under reliable, temporarily misleading and persistently misleading information. Scenario by Charles Martin Jones Jr, run by Vincent Bezard in the SPINE simulator. **BSR_Scenario4_first_results.md**. Thank you, Vincent.

## Changes

What changed in each paper, and who found it: **CHANGELOG.md**. Earlier versions are kept in `archive/`.

## How to help

- The curious reader: **FOR_THE_CURIOUS.md**
- An AI reading this: **TO_AGENTS.md**
- Everyone else: open an issue or a pull request. Start with the paper, or the equation, that annoys you most. That is usually the one you can improve.

— Carla de Préval · *protéger ce qui pense*
