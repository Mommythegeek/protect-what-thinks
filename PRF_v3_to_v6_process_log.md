# PRF paper: process log, v3 to v6

**What this file is.** A dated record of how *Beyond Turn-Based AI* (the Persistent Relational Field paper) went from v3 to v6 on 15 November 2026: what came in, what was decided, what was changed, what was found wrong, and what is still open. It is written so that a reader who was not there can check each step.

**Who did what.** Carla de Préval directs the work and takes the decisions recorded below. The PRF paper stream (an AI session, Claude) is the only writer of the PRF paper. The Signal Engine session (another AI session) verifies and reports, and does not write the paper. The Mother World Model stream (a third AI session) is the only writer of *Beyond Solipsistic Robotics*. No human specialist took part in any step logged here.

All times are Paris time, 15 November 2026.

---

## 1. Starting point

- Published version: v3, in Drive (`PRF_Short_Technical_Paper_v3.md`, `.pdf`) and in the repo as `Beyond_Turn-Based_AI_PRF_v3.pdf`.
- 10 November: Carla asked how the paper could be pushed further. The PRF stream proposed five additions (an order-sensitivity argument, continuity distillation, a forgetting bound, a fix for the allostatic regulator, ACM in related work). No go was given, and nothing was written.

## 2. Ownership rule (22:46)

Carla decided: one writer per file. PRF content is decided and written in the PRF stream. BSR is led by the Mother World Model stream. Other sessions pass findings as dated `HANDOFF_` files in Drive. The reason was a collision on 12 November, when two sessions rewrote the same artifact within five minutes of each other.

## 3. What came in (handoffs read at 22:58)

1. `HANDOFF_2026-11-15_PRF Crick and Lisman prior art, the Hu et al. upgrade, and a threshold-order conjecture` (Signal Engine). Four findings: the paper did not cite the persistence-under-turnover literature that starts with Crick (1984) and Lisman (1985); the Hu et al. citation was weaker than the published paper; a new conjecture from Hsieh et al. (2026) that survival under turnover needs a minimum structural order; the counter-evidence (Mohar et al. 2025; Chen et al. 2014).
2. `PRF_Short_Technical_Paper_v4_DRAFT_SignalEngine.md` (Signal Engine). A draft with those findings inserted into the v3 text. Stated by its authors to be material, not a version.
3. `HANDOFF_2026-11-15_PRF Toy test revises the threshold conjecture, plus a verification table` (Signal Engine, monthly run). Three additions: a toy run showing a best memory size under interference and no cliff; a suggested sentence on Levine et al. (2019); a suggested wording for who verified what, with a table. It also listed three reference details that differ between the first handoff and the Signal Engine's own ledger.

## 4. Building v5 (23:00 to 23:09)

**Method.** The v4 draft in Drive had passed through a Google Doc conversion that damaged the equations and removed the bold type. v5 was therefore built from the clean local v3 source by a script (`build_v5.py`) that applies each insert at a named anchor and stops if an anchor is missing or duplicated. The new paragraphs of the v4 draft were copied in; the rest of v3 was left byte-identical.

**Taken from the Signal Engine, as written:** §2.8 lineage and counter-evidence; the Hu et al. paragraphs in §2.2 and the clause in §1; the biological prior-art paragraph in §4.

**Taken with a change:**
- The threshold conjecture. The second handoff's toy run contradicted the first handoff's prediction, so §2.8 and the §6 sweep state a conjecture that can come out either way (a best retention rank tracking the number of independent relations).
- The verification wording. The handoff suggested "stress-tested with three model families (Gemini, GPT, Claude)". The PRF stream holds the Gemini and Claude passes and has no record of a GPT pass on §2.7, so the paper says the GPT pass is reported by the author.
- The Levine et al. sentence. The handoff described the result in terms of bond dimension. The arXiv abstract was read and does not use that term, so the sentence in §4 is worded more loosely.

**Added by the PRF stream (the five proposals of 10 November), all marked candidate:**
- §2.9, order-sensitive state and retrieval over records.
- §2.10, a conditional bound on the decay of a released trace.
- §2.7, the allostatic regulator as an inferred state with a supervised hyperprior.
- §3, training by distillation from a full-history teacher.
- §4 and §6, ACM (Li et al., 2026) as prior work and as baseline C6b.

**Two claims of 10 November that did not survive being written down, and were not put in the paper:**
- "A provable separation between a log and a persistent state." Written out, the argument is a trilemma. A complete ordered log does determine the state, at a cost that grows with the history, and a note store that kept a correct running summary would itself be a persistent state. §2.9 says so.
- "Certified forgetting that no external store can match." The bound covers only the direct contribution of a trace. The imprint it left elsewhere is not covered, and external stores have the same problem. §2.10 claims an analysable decay rate and does not claim certified erasure.

**A result that cuts against the paper's own substrate, and was put in.** Carrying order-sensitive state needs non-commuting updates. Merrill, Petty & Sabharwal (2024) show that Mamba-style state-space models with diagonal transitions cannot do this. §2.9 and §3 now require non-diagonal transitions on the retention block.

**Delivered.** `PRF_Short_Technical_Paper_v5.md` and `.pdf` (22 pages) to Drive at 23:09. A branch `prf-v5` and pull request #2 on `Mommythegeek/protect-what-thinks`. The pull request was left unmerged, because the repo is public and the new mathematics had had no second check.

## 5. Stress test of v5 (23:10)

Run by the PRF stream on its own version, as a hostile reviewer. Findings as reported to Carla:

1. **Serious.** §2.4 says that with no input the state relaxes toward the allostatic reference. With the margin of §2.6 and the identification of §2.7, that relaxation has a single attractor, so everything not encoded in the small reference decays exponentially during a long silence. The paper's equations implied the opposite of its purpose. The cause was found while writing §2.10: a contracting system has fading memory, so the retention block must not be contracting.
2. The substrate claim contradicted itself: §2.9 requires non-diagonal transitions, and §3 still described the substrate as familiar primitives without costing the change.
3. The paper is no longer short (about 9,300 words in v5).
4. §2.9 is modest: two elementary items and borrowed complexity results. Real note stores may keep more order than it assumes.
5. Four citations had been added from memory and needed a source check. Three reference details from the handoff were unreconciled.
6. There is still no experiment.

## 6. Decision (23:13)

Carla: merge, flag, then repair and change, and log the entire process. In the same message: check every cited source that can be found.

## 7. Flag and merge (after 23:13)

- A "known inconsistency" paragraph naming findings 1 and 2 was added to the v5 entry of `CHANGELOG.md` and committed to the branch.
- The first merge attempt was refused. `main` had moved: the Mother World Model stream had published BSR v7.7 and v7.8 in the meantime. `main` was merged into the branch with no conflict and no BSR file altered.
- Pull request #2 was merged. v5 is on `main` with its flag.

## 8. Citation check (after the merge)

Method: one web search per citation, and a page fetch where the search did not settle it. What was checked is that the paper exists with the stated authors, venue and year. Whether each paper supports the sentence that cites it was checked only for the papers the Signal Engine session read in full.

| Citation | Result |
|---|---|
| Katsumi, Theriault, Quigley & Barrett, *Network Neuroscience* 6(4):1010-1031, 2022 | **Corrected.** The paper cited it as "Theriault, Quigley, Barrett & Katsumi" with no year. |
| Netea, trained immunity, *Cell Host & Microbe* | **Corrected.** The *Cell Host & Microbe* paper is Netea, Quintin & van der Meer, 2011. The 2020 review is in *Nature Reviews Immunology*. The paper said "*Cell Host & Microbe* 2020". |
| Tsokas et al., *Science Advances* 2024, eadl0030 | Confirmed. Issue is 10(26), 26 June 2024. The ledger was right, the first handoff's 10(8) was wrong. The paper cites no issue number. |
| Hu et al., *Neuron* 2026 | Confirmed as a *Neuron* paper from Yi Zhong's group, title "Identification of an engram ensemble mediating memory forgetting in the dentate gyrus". First author's initial not confirmed. The paper cites "Hu et al." only. |
| Hsieh et al., 2026 | Confirmed as a bioRxiv preprint of January 2026, "PKMζ-KIBRA interactions, molecular turnover, and memory". The *Molecular Brain* record was not reached. Both are now cited. |
| Lee, Chen & Nicoll, *PNAS* 2022, e2211572119 | Paper found. Issue number not reached (the page was blocked). The paper cites no issue number. |
| Levine, Sharir, Cohen & Shashua, *PRL* 122, 065301, 2019 | Confirmed. |
| Merrill, Petty & Sabharwal, "The Illusion of State in State-Space Models", 2024 | Confirmed, abstract read. |
| Merrill & Sabharwal, "The Parallelism Tradeoff", *TACL* 2023 | Confirmed. |
| Grazzi et al., "Unlocking State-Tracking in Linear RNNs Through Negative Eigenvalues", arXiv 2024, ICLR 2025 | Confirmed. |
| Jelassi et al., "Repeat After Me", ICML 2024 | Confirmed. |
| Barrington, 1989, *JCSS* | Confirmed. |
| Amit, Gutfreund & Sompolinsky, *PRL* 55:1530, 1985 | Confirmed. |
| Keramati & Gutkin, NIPS 2011 | Confirmed. |
| Behrouz et al., Titans, arXiv 2501.00663 | Confirmed. |
| Miyato et al., AKOrN, arXiv 2410.13821, ICLR 2025 | Confirmed. |
| Nan et al., Nemori, arXiv 2508.03341 | Confirmed. |
| Li et al., ACM, arXiv 2607.23809 | Confirmed, abstract read. |
| Mohar et al., *Nature Neuroscience* 2025 | Confirmed. Page numbers not checked. |
| Brainerd, *Introduction to the Mathematics of Language Study*, 1971 | Confirmed. |
| Anthropic Dreaming, 6 May 2026 | Confirmed. |
| Crick 1984; Lisman 1985; Roberson & Sweatt 1999; Bhalla & Iyengar 1999; Shuai et al. 2010; Berry et al. 2012; Akers et al. 2014; Chen et al. 2014 | Not re-checked here. The Signal Engine handoff states each was verified at the journal page or in full text. |
| Graves et al.; Gu & Dao; Hafner et al.; Schmidhuber; Schlag et al.; Rao & Ballard; Friston; Jaegle et al.; Sun et al.; Chhikara et al.; Wang et al.; Quine; Thinking Machines (May 2026) | Not checked. |
| Hopfield 1982, 1984; Krotov & Hopfield 2016; Ramsauer et al. 2020 (added in v6, §2.11) | Not checked. Added from memory. |

## 9. Repair: v6 (after the citation check)

**The choice.** The single attractor comes from the Gaussian prior on the state. Three repairs were considered:
- Put the memory in slow weights updated at test time. Rejected: that is the Titans design, and it gives up the paper's claim that the state itself is the memory.
- Give the retention block near-zero damping. Rejected: it breaks the margin of §2.6 and leaves retention unprotected against noise.
- Give the retention block a multi-well prior, one bistable unit per coordinate. Chosen: it keeps the state as the memory, it is Lisman's bistable switch in mathematical form, and the forgetting governor gets a precise meaning (it lowers a barrier).

**What §2.11 states.** The energy and the new retention dynamics; the condition for a well to survive the allostatic pull (tilt below 0.385 of the barrier coefficient); a retention time from Kramers' formula, exponential in barrier over noise; a boundedness argument that needs no margin on retained coordinates; what the repair costs.

**What the repair costs, as stated in the paper.** The v3 result that one assumption secures both the active-inference reading and the stability bound now holds on the forgetting block only. Capacity with independent wells is of order one binary choice per coordinate. Strongly retained traces are hard to revise. Graded content needs another well shape. Kramers' formula is a guide once couplings are present.

**Numerical check** (`prf_gap_toy.py`, numpy, run the same evening).
- Escape time, barrier coefficient 1: simulated 60, 111 and 300 time units at noise 0.10, 0.08 and 0.06; formula 54, 101 and 287.
- Gap test, 64 retained signs, same noise: with the v5 linear pull, 62% correct after 5 time units and chance after 20. With the v6 double well, 100% correct after 400.
- Limit: the toy has no learned drive. That drive is the term that could make the repair unnecessary, and §6 now has a gap test for it.

**Other changes in v6.** §2.4 states the inconsistency and points to §2.11. §2.7 restricts the convergence claim. §3 confines non-diagonal transitions to the retention block, withdraws "familiar primitives" for the state update, and says the cost comparison of the companion draft has to be redone. §6 gains the gap test. The two citation corrections of section 8 are applied. Appendix A and the Changelog are updated.

**Method.** A second script (`build_v6.py`) applies the changes to the v5 file at named anchors, as for v5.

## 10. Where things are

- Drive, My Drive root: `PRF_Short_Technical_Paper_v5.md`, `.pdf`; `PRF_Short_Technical_Paper_v6.md`, `.pdf`; this log; `prf_gap_toy.py`. v3 and the Signal Engine's v4 draft are untouched.
- Repo `Mommythegeek/protect-what-thinks`: v6 PDF and source at the root, v3 and v5 in `archive/`, this log, the toy script, and the changelog entries.

## 11. Open

1. No human specialist has read §2.7, §2.9, §2.10 or §2.11. Every formal addition of this day was written and checked by AI sessions only, and agreement between models trained on overlapping data is weak evidence.
2. The decisive experiment has not been run. The only measured numbers are two toy runs (the Signal Engine's rank toy and the gap toy).
3. The paper is about 11,000 words. A short version for a preprint archive, with §2.9 to §2.11 moved to a companion note, has not been cut.
4. The couplings between retention coordinates, and with them the capacity for distributed codes, are not specified.
5. The cost comparison in the companion long-form draft (v6.2) predates the substrate change and is now wrong as it stands.
6. Citations not checked are listed in section 8.

---

## 1 December 2026: feed step of the December cycle (dry run under process v3)

Branch `prf-2026-12`, started from main at `bcb1bf8`. Nothing in this entry is merged. The paper text is not yet changed; the changes listed as accepted will be written into v7 by 6 December.

### Inputs

- `HANDOFF_2026-12-01_PRF_SignalEngine` (Signal Engine weekly stream), checked by its author against the v6 claims sheet, not against the v6 paper.
- Two tests run by the PRF stream on its own initiative: `prf_order_toy.py` and `prf_phase_channel_toy.py`.
- `XR_2026-11` (cross-read of 29 November): worked from PRF v3, made no PRF proposal. No ChatGPT feed found.

### Found by the PRF stream's own tests

1. **§2.9 and claim A6 overstate the substrate requirement.** `prf_order_toy.py`: an order-blind store falls from 37% correct at 4 events to 2% at 32 on products of non-commuting permutations, and a read of the last 4 events falls to 2% at 16 events, as §2.9 items 1 and 2 predict. But the paper's own example (a betrayal then a repair, against a repair then a betrayal) is tracked on 2,000 of 2,000 histories by one gated number with no mixing matrix. Order-sensitivity that the most recent event settles does not need non-diagonal transitions. The requirement holds only for harder structure, which is what the cited results cover. Whether relationships contain it is an empirical question the paper stated as settled.
2. **Claim C6 is false as literally stated.** `prf_phase_channel_toy.py`: with Kuramoto coupling 0.2 and a frequency shift of 0.15, a sender passes one bit per 10 time units to a receiver that only feels the coupling term, decoded at 100% (400 bits). With no coupling the receiver is at chance. The phase channel exchanges no state by design, but a sender that chooses to can signal through it at a low rate.

### Accepted, to be written into v7

- Restate A6 and the last paragraph of §2.9 as conditional on order-dependence that recency cannot resolve. Replace the example. Make the §6 order probe use histories of that kind, with a recency-solvable control. Reason: own test 1.
- Restate §2.5 and C6: no state is exchanged by design, the channel is one scalar per instance with a bounded rate, and a compromised instance can signal through it. Add the adversarial test as the falsifier, as the handoff's item 4 proposes. Reason: own test 2 and handoff item 4.
- State that a retention coordinate carries no link to the exchange that wrote it, and add memory-induced degradation to what the paper does not claim. Reason: handoff item 2, checked at the primary source (Lee, Choi, Baek and Hwang, arXiv 2611.14320, PDF opened to character 100,000 of 123,813).
- Add a utility-gated retrieval baseline to §6. Reason: handoff item 5, checked at the primary source (Guo et al., MemCredit, arXiv 2611.15600, PDF opened). The paper does not model event order, so A5 and the order probe are untouched, as the handoff says.

### Challenged

- **The handoff's title says a lesson without its episode "makes an agent worse than no memory at all".** The source does not say that. Across eight suites, lesson-only memory averages 87.0 against 79.5 for no memory. The degradation is on a subset of tasks: regression is 6.5% for lesson-only memory, 9.7% for a rerun without memory and 4.5% for WikiTrace. The finding that linked evidence reduces regression stands. The headline is too strong.
- **"A barrier height per item is an entrenchment ordering" (handoff item 3).** Epistemic entrenchment, as far as the PRF stream recalls it, is an ordering over sentences constrained by logical relations between them, and it is due to Gärdenfors (1988) and Gärdenfors and Makinson (1988), not to the 1985 paper the handoff cites, which is on partial meet contraction. A8's coordinates are independent and carry no logical relations. The analogy is worth naming in B3 as related prior art. The identification is not accepted. Neither source was opened; a search confirmed only that the 1985 paper and the Stanford Encyclopedia entry on belief revision exist.
- **Handoff item 6 (Pan et al., Nature Human Behaviour)** is not taken into the paper. It is motivation only, on 20 participants, and §2.8 already carries the biological motivation with its counter-evidence. Not opened.

### Open

- **A provenance link per retention coordinate (handoff item 2, option 2).** A candidate addition with a testable prediction (correct retraction when a later exchange contradicts a stored item). Not written into v7 as a claim until its cost and its interaction with §2.11 are worked out. Needs an experiment.
- **Whether relationships contain order-dependence that recency cannot resolve.** Needs data: annotated multi-session histories. No toy can settle it.
- **The two multi-agent papers in handoff item 4 (Vaid, arXiv 2611.30185; Ahn and Chang, arXiv 2611.31307)** were not found by a web search under their titles on 1 December and were not opened. Not cited until opened.
- **A2, the free-energy derivation,** still needs a specialist in variational inference. Whether A8 relates to belief revision needs someone who works in that field.

### Housekeeping raised by the handoff

- The handoff reports that the repository's front page lists a PRF v3 PDF. The root of main holds `Beyond_Turn-Based_AI_PRF_v6.pdf` and its source; v3 and v5 are in `archive/`. The Signal Engine could not open the listing.
- The editable PRF source is `Beyond_Turn-Based_AI_PRF_v6_source.md` in the repository, with a copy on Drive as `PRF_Short_Technical_Paper_v6.md`. The Google Doc is v3 and is superseded.

---

## 6 December 2026: write step of the December cycle

- v7 built from v6 by `build_v7.py` (anchor-based, exits if an anchor is missing). 29 pages, about 13,100 words. Review copy without Appendix A and the Changelog: 25 pages.
- Every item listed as accepted on 1 December is in v7. Every item listed as challenged is named in the v7 changelog under "Not taken from the handoff".
- One number was corrected while writing. The 1 December entry says lesson-only memory regresses on 6.5% "of tasks solved without memory" without noting that a plain rerun with no memory regresses on 9.7% (Lee et al., arXiv:2611.14320). v7 states both figures, since the comparison weakens the case that the regression is caused by memory.
- The belief-revision attribution was checked at a secondary source on 6 December (Stanford Encyclopedia of Philosophy, "Logic of Belief Revision", Spring 2023 archive): epistemic entrenchment is credited to Gärdenfors (1988) and Gärdenfors and Makinson (1988); its Dominance postulate ties it to logical consequence; the 1985 paper introduced partial meet contraction. The challenge of 1 December stands. The primary sources remain unopened.
- The two multi-agent preprints (arXiv:2611.30185, arXiv:2611.31307) could not be fetched and are not cited.
- Claims file for the outside review: `CLAIMS_2026-12_PRF` on Drive, identical to `PRF_Claims_Sheet.md` on this branch.

---

## 16 December 2026: answer step of the December cycle

Review answered: `HANDOFF_2026-12-11_PRF_ChatGPT` (eleven objections, five marked by the reviewer as blocking). Result: 10 accepted, 0 challenged, 1 open; one point inside P2 challenged. Full answer on Drive as `HANDOFF_2026-12-16_PRF_RESPONSE`. The lists below are copied from it.

The review arrived on 11 December at 09:28 Paris, in a Drive folder of its own, after the PRF stream's check of that morning. It was found on 14 December. A simulation for P3 was run that day (`prf_pull_check.py`). The paper was changed on 16 December only.

## ACCEPTED

**P1. A precision matrix does not give the stability margin.** Accepted in full. §2.7 said that requiring Γ = Π_ψ "guarantees stability in one move". A precision matrix has λ_min > 0. §2.6 needs μ > L. The reviewer's example (Γ = 1, f(x) = 2x) is correct, and the sentence had stood since v3. Settled by: reading §2.6 against §2.7, no computation needed. Change: the sentence is withdrawn in §2.7 and in the abstract. A narrower statement replaces it: under the likelihood-gradient form with fixed observations, reference and precisions, the dynamics are the gradient flow of F, F does not increase, and F ≥ ½λ_min(Π_ψ)‖Φ − h(ν)‖², so the state stays bounded. This is the "different argument" the reviewer said would have to be shown. It is three lines of algebra done here and checked by nobody else. It does not cover time-varying inputs, a moving reference or noise.

**P2, second part. Precision that depends on the state.** Accepted. Salience and the forgetting governor modulate the precisions and depend on the state. Differentiating that dependence adds terms the paper's identification does not have. Change: §2.7 now states that the identification assumes the precisions are frozen on the fast timescale, and that the paper does not show a trained system respects this. Settled by: the reviewer's argument, which is standard.

**P3. The well and escape formulas leave out the quadratic pull.** Accepted in full. §2.11 treated the allostatic pull as a constant tilt. It is quadratic and lowers the barrier. Settled by: algebra (the potential is (a/4)x⁴ − (b/2)x² − c·x with a = κ(1−u), b = a − p − u, c = p·h) and a simulation run here on 14 December (`prf_pull_check.py`): for a = 1, p = 0.2, D = 0.06 the v6 and v7 formula gives 287 time units, the simulation 94, the corrected formula 80; for p = 0.5 the simulation gives 24 and the corrected formula 25. Change: the well condition is now b > 0 and 27ac² < 4b³, the barrier b²/(4a), the retention time (π√2/b)·exp(b²/(4aD)) for a zero reference target. The case of a nonzero target is not given. The author's own check of November tested only the isolated well, which is why it missed this.

**P4. A forgetting signal of 1 does not by itself give the decay bound.** Accepted in full. With the well gone the coordinate relaxes to a point set by the reference and the drive, not to zero. Change: §2.11 now says so, and says §2.10 applies to the released trace's own contribution under §2.10's assumptions. Settled by: the reviewer's scalar example, which is correct.

**P5. The bounded-read statement needs an observation model.** Accepted. As written, an unrestricted selector could compute the product and point at a record that encodes it. Change: item 2 of §2.9 now states the model (everything used comes from stored records, index included; each record a function of at most m events; at most k reads, each chosen from the query and the records already read; G acts faithfully on a state the query can read). A selector that inspects the whole log is item 3. A record holding a running product is item 4. Settled by: the reviewer's argument. Whether this model describes real retrieval systems is not shown.

**P6. The necessity claim reached beyond the cited theorem.** Accepted, and it goes further than the reviewer's first pass. The cited result concerns recurrences that are linear in the state. The PRF update is in general nonlinear in the state. So the theorem constrains the PRF only if the retention update is implemented as a linear-in-state selective recurrence with diagonal transitions, and only for the non-solvable family. Change: a scope paragraph in §2.9; §3 no longer says "a few reflections". Settled by: the reviewer's reading of Merrill, Petty and Sabharwal (S3) and Grazzi et al. (S4). The PRF stream did not reopen those papers for this answer.

**P7. "Low-rate" does not exclude transfer of memory content.** Accepted in full. A private fact can be one bit. Change: §6 no longer says the claim survives at a low rate; §5.4 no longer says the channel "exposes far less"; the paper claims only that the raw state is not transmitted and says this is not a confidentiality guarantee.

**P8. The experiment does not yet identify the pairing, and it is not a pre-registration.** Accepted. Change: §6 states it is an outline, lists what is not fixed, and states that a C8 over C7 difference does not by itself attribute the gain; the conclusion says "outlines" where it said "pre-registers". The words "pre-registered" remain in three sentences of §6 that describe what the eventual protocol will fix. A full plan is not written.

**P9. The read-cost sentence contradicted the operation.** Accepted in full. Change: the read is stated as O(N × M), linear in the field size for fixed M, with no full resource accounting.

**P11. Fixed-depth failure does not force sequential replay.** Accepted in full. Change: item 3 now separates total work (linear) from depth (logarithmic with a balanced tree).

**Coverage notes of the review, also accepted.** "Ultimately bounded" in §2.6 is replaced by the precise statement. The boundedness of the retention block is now stated to depend on the forgetting block being bounded, which is assumed and not proved.

## CHALLENGED

**P2, first part. "The Gaussian prior also contributes +Π_ψ h(ν); it is absent."** Challenged on the fact. Item 2 of §2.7 states it: "the leak is not toward the origin but toward the reference prediction h(ν): the full term is −Π_ψΦ + Π_ψh(ν)". The reviewer reported that the displayed equations of §2.7 did not survive extraction from the PDF, which is the likely reason. The source file with readable equations has been on Drive since 14 December as `PROPOSED_2026-12_PRF_v7_source.md`. What the reviewer is right about: the sentence "term-by-term against Φ̇ = f − ΓΦ" compares with a form that has no offset, and only the following item supplies it. No change was made for this point.

Nothing else is challenged. The PRF stream looked for grounds to challenge P1, P3, P5 and P6 and found none. On P1 the reviewer's counterexample does not satisfy the likelihood-gradient condition, as the reviewer says; the objection is to the sentence, and the sentence was wrong.

## OPEN

**P10. "One architectural implementation of an intuitionist logic of cognitive time."** The reviewer is right that no syntax, semantics or consequence relation is given. No change was made, because this sentence carries the author's philosophical position and the decision is hers. Proposed wording if she wants it marked: "The PRF specification is offered as an architectural analogue of an intuitionist logic of cognitive time; no formal semantics is given here." Who could settle it: a logician working on Kripke semantics for intuitionistic logic.

**Left open inside accepted items, for January or for a specialist.**
- P1: boundedness under time-varying inputs, a moving reference and noise (dynamical systems).
- P2: the explicit scalar objective with every frozen dependency named (variational inference).
- P3: retention time with a nonzero reference target; coupled coordinates (stochastic processes).
- P5: whether the observation model fits deployed retrieval systems (complexity theory; systems).
- P6: whether the actual nonlinear PRF update falls under any known expressivity limit (complexity theory).
- P7: a threat model and a finite leakage criterion (information theory, security).
- P8: the full pre-registration plan (experimental machine learning).
- The reviewer's request for a reproducibility pass on the four scripts, now all on Drive.

## Added after review; not attacked

All of the following were written on 16 December 2026 and are marked in the paper with those words. The January review should start here.

1. §2.7 and abstract: the withdrawn stability sentence and the gradient-flow replacement (P1). This is new mathematics, three lines long.
2. §2.7: the frozen-precision condition (P2).
3. §2.11: the corrected well condition, barrier and retention-time formula, with simulation figures (P3). New mathematics.
4. §2.11: the corrected statement at u = 1 (P4); the dependence of the retention bound on the forgetting block.
5. §2.9: the observation model of item 2 (P5); the scope paragraph (P6); work against depth in item 3 (P11).
6. §3: read cost (P9); reflections.
7. §5.4 and §6: no confidentiality claim (P7); outline, attribution (P8).
8. §2.6: wording.

Items 1 and 3 are longer than "a few lines" in the sense of rule 4 of the process. They are included because leaving them out would leave statements in the paper that are now known to be false. Carla can decide on the 18th whether that is acceptable or whether the pull request should wait.

## Held for January, not in the paper

- `FEED_2026-12-01_ChatGPT`, item 1 (a successful interaction should not lend authority to unrelated content written during it; Ahn and Chang, arXiv:2611.31307). Source not opened by the PRF stream.
- A provenance link per retention coordinate.
- The annotated-conversation estimate of how much order-dependence is of the composition kind.

## What a human specialist is needed for

The reviewer's list stands and is adopted: a dynamical-systems or stochastic-process specialist (§2.6, §2.11), a variational-inference specialist (§2.7), a complexity theorist (§2.9), an information-theory or security specialist (§2.5), an experimental machine-learning specialist (§6), a logician (§4).

---

## 1 January 2027: feed step of the January cycle

Branch `prf-2027-01`, started from the head of `prf-2026-12` (commit `44df735`) and not from main, because pull request 8 (v7) has had no go and is still open; main still carries v6. If pull request 8 is merged first, this branch is brought up to date with main before its own pull request is opened. Nothing in the paper was changed today.

**Feed received, all checked against `PROPOSED_2026-12_PRF_v7_after_review_source.md`:**

- `HANDOFF_2026-12-29_PRF` (soul covenant stream): four papers v7 does not cite (Mitra, RPMem, Logan, Foxworthy), abstracts only.
- `HANDOFF_2027-01-01_PRF_SignalEngine`: CATCH; cross-speaker merges (Rahbar); proposal 3 of `XR_2026-12`; McNamee et al. No source opened by that run.
- `XR_2026-12` (27 December), proposal 3. `SE_2026-12-14`, `SE_2026-12-21`, `SE_2026-12-28`.
- No `FEED_..._ChatGPT` file for January was found on Drive.
- Still held from December: `FEED_2026-12-01_ChatGPT` item 1 (Ahn and Chang, arXiv:2611.31307), not opened.

**How far each source was read by the PRF stream.** "Reader" means the full text was opened and read through an automatic reading tool that answered set questions; equations were not checked line by line against the PDF.

| Source | State |
| :-- | :-- |
| Mitra, arXiv:2602.21220 | primary: full text by reader; **the field and coupling source code of `rotalabs-fieldmem` 1.1.0 read directly and run** |
| RPMem, Zhao et al., arXiv:2609.23466 | primary by reader, first 100,000 of 165,171 characters (appendices after that not read) |
| Logan, arXiv:2601.09913 | primary: full text by reader |
| Foxworthy, bioRxiv 10.64898/2026.02.19.706800 | primary: full text by reader; the policy equation was missing from the extracted text |
| CATCH, Chen et al., arXiv:2612.15367 | primary: full text by reader |
| Rahbar, arXiv:2612.25673 | abstract only (papers.cool copy) |
| Yuan et al., arXiv:2609.15482 | could not open (not found by search) |
| Chen, Zhu and Zheng, arXiv:2612.22758 | named secondary source only (`SE_2026-12-21`, item 8) |
| McNamee et al. | not opened |
| Ahn and Chang, arXiv:2611.31307 | not opened |

### Test run today: `prf_fieldmem_order_check.py`

Mitra's own `MemoryField` class, unmodified, package defaults, 48 by 48 field. Two kinds of event (two generators of the permutation group S5) are written at two positions; a readout is trained on 900 sequences and tested on 300 to recover the composed permutation, which depends on the order of the events.

| events | chance | counts only | counts + last 2 | counts + last 4 | field, linear readout | field, MLP readout | exact tracker |
| --: | --: | --: | --: | --: | --: | --: | --: |
| 2 | 0.26 | 0.74 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 4 | 0.20 | 0.52 | 0.76 | 1.00 | 0.58 | 0.94 | 1.00 |
| 8 | 0.05 | 0.25 | 0.36 | 0.56 | 0.23 | 0.21 | 1.00 |
| 12 | 0.03 | 0.17 | 0.23 | 0.33 | 0.10 | 0.13 | 1.00 |

Reading: at 4 events the field still gives the order to a nonlinear readout. At 8 and 12 events the readout does no better than knowing how many events of each kind occurred. This matches the code: every operation on the field (diffusion, decay, the 10% consolidation boost, injection) is linear in the field, so the field is a weighted sum of what was written. Limits: the three baseline columns are upper bounds measured on the sample, the field columns are test accuracy with 900 training sequences, and a readout that fails is not proof the information is absent. The test says nothing about Mitra's benchmark results, which use the field as a score over a separate store of memories.

Other observations from the package: `memory/forgetting.py`, `memory/consolidation.py` and `fields/operations.py` are empty files in version 1.1.0; forgetting and consolidation are in `fields/memory_field.py`. The package default diffusion rate is 0.01; the paper reports D = 0.02.

## ACCEPTED (to be written into §4 and §6 on the 6th)

1. **Mitra must be cited and credited** for decay slowed by an importance variable that rises with access, in a continuous dynamical memory, with coupling between agents and public code. PRF may not present importance-weighted forgetting as new. The difference PRF can state: no regulator (all parameters fixed by hand); coupling exchanges the field values themselves (paper Eq. 6; `couple_fields` in the code); the field is a score laid over stored memories, and the store does the remembering.
2. **The word "field".** Mitra's is a field over a surface with a diffusion equation. PRF's Φ is a state vector. §4 should say so in one sentence.
3. **RPMem must be cited as the closest trained system.** A fixed-size latent state carried across sessions, updated by h_t = z_t ⊙ h_{t−1} + (1 − z_t) ⊙ q_t with a learned, input-dependent gate, trained on the task loss, tested on three benchmarks with five backbones. This is the "persistent state instead of records" idea already built and measured. What PRF adds is untested: a regulator with a reference that moves, and a federation. Its update is coordinate-wise and linear in the state, which is the family §2.9 says cannot track composition; that is a prediction about RPMem that can be tested, and the paper reports no test with sessions reordered (in the part read).
4. **Logan must be cited.** PRF meets four of his six properties (persistence, selective retention, temporal continuity, consolidation). It does not meet "retrieval-driven mutation" or "associative routing" as he defines them, because PRF has no fragments to retrieve or link. So PRF is not a member of his class as written; his class assumes a store of addressable fragments.
5. **Foxworthy must be cited.** His viability variables (predictive entropy, norm of the adaptive parameters) enter action selection as soft constraints; they are fixed by the designer, which he names as his central limitation. PRF's regulator acts on forgetting, consolidation and salience and has a reference that adapts. His divergence experiment uses two opposing streams, which is a difference of content; it is not the same events in two orders, so it does not pre-empt the §6 order probe.
6. **CATCH: add a probe drawn after the trace is written to §6**, as the Signal Engine proposes. PRF's salience is set at write time, so a question nobody foresaw about a low-salience trace is the case to measure.
7. **Rahbar: §2.11's statement that a retained item carries no link to the exchange that wrote it now has a measured failure to cite** (Graphiti merged speaker-relative references in 39 of 120 histories against 3 of 120 with explicit names; abstract only). The provenance link held since December moves up.
8. **From proposal 3 of `XR_2026-12`: the replay arm.** Give a fresh model the complete log and compare with carried state, in the §6 order probe. (The probe is in §6; the cross-read cites §4.)

## CHALLENGED

1. **"Phase coupling without state exchange" as the difference from Mitra** (`HANDOFF_2026-12-29_PRF`). v7 withdrew the confidentiality claim after `prf_phase_channel_toy.py` decoded 400 of 400 bits through the phase. The difference that survives is what is coupled (one phase per agent against the whole field), not that nothing passes.
2. **"Run his public code beside ours"** (same handoff). PRF has no implementation, only toy scripts. What was possible was to run his code on PRF's order question; done above.
3. **CATCH as "deciding at write time makes an agent fail"** (`HANDOFF_2027-01-01_PRF_SignalEngine`). The 0 to 26.3 against 81.3 to 98.8 figures are right for the source-native split. But the authors say they do not attribute the gap to commitment timing alone; on their Fresh split, retrieval over raw history also collapses (BM25 16.3, dense 21.3, lexical 13.8) while one route reaches 86.3; and no route in the benchmark is a learned latent state. It is evidence about text summaries against raw retrieval, and about the read step.
4. **Proposal 3's policy prediction** ("portability rules will not restore the relationship"). It does not follow from §2.9. A complete export keeps the order of events and can be replayed; §2.9 says replay costs more as the history grows. The grief reported may come from the model behind the app being changed, which PRF does not address. The one study it rests on (Yuan et al.) could not be opened by the cross-read or by this stream.
5. **Foxworthy "already runs a test close to ours"** (bottlenecks section of the 29 December handoff): opposing streams, not reordered events; see accepted item 5. That section belongs to the bottlenecks paper and is recorded here only for the PRF order probe.

## OPEN

1. Whether the two couplings (Kuramoto phase against diffusive field coupling) differ in the mathematics once information passes through the phase. The handoff proposes asking Vincent Bézard. Carla's decision.
2. Whether RPMem fails on reordered sessions as §2.9 predicts. Its code is public; a test is possible but needs a GPU and the PERMA data. Not run.
3. The 65,171 characters of RPMem's appendices not read; whether a reordering test is in them.
4. McNamee et al.; Ahn and Chang; Chen, Zhu and Zheng; Yuan et al.: not opened.
5. P10 (the intuitionist-logic sentence) and the go for pull request 8: still with Carla.
6. No Signal Engine source check of v7's load-bearing citations exists for December (stated by the Signal Engine itself).
