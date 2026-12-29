# Stress tests and checks of *Beyond Solipsistic Robotics*

The way this paper is checked, by people and by AI, is part of the research. This folder is the record: every check we have a record of, who or what made it, how, what it found and what it missed. It is extended at every revision. The same record is printed as Appendix B of the paper.

A check counts only if the checker read the primary source or ran the computation. The "how" line says which.

Records before June 2026 are partial. Private correspondence is not published here; a reviewer's findings are summarised only where they are already acknowledged in the paper.

## Files

- `2026-11-15_BSR_v7.6_stress_test.md`: five tests run in code on Section 4. Main result: with a fixed tolerance, the safety filter keeps the work with the robot and the person's capacity falls.
- `bsr_stress_test.py`: the script that reproduces every number in that note. Run `python3 bsr_stress_test.py` (needs numpy).
- `2026-12-01_feed_collected_and_sources_read.md`: what the December feed contained, which sources were read and in what state.
- `2026-12-06_v7.10_sources_read_and_stress_test.md`: nine sources read for V7.10 and how far each was read, the computations behind the open point on (N3), one error made and caught, and a hostile reading of the proposed version.
- `bsr_n3_neglect_check.py`: (N3) with nobody helping, and the success-gated repair, in the failure model of the November test. Run `python3 bsr_n3_neglect_check.py` (needs numpy).
- `leave_test_replication.mjs`: reruns the leave test on several seeds from the page's own code. Run from the repository root: `node stress-tests/leave_test_replication.mjs leave-test/index.html 7,1,2,3,4`.
- `2026-11-15_backtest_AI_audit_vs_specialist_review.md`: how many of the specialist's five maths corrections an earlier AI audit had flagged. Answer: none.

## Log

| Date | Version | Checker | How | Found | Missed or still open |
|---|---|---|---|---|---|
| May 2026 | V6.3 | AI audit of the whole paper | Reading, no sources opened | 22 items, 9 real inconsistencies, fixed | All five errors later found in the Section 4 maths |
| 30 May 2026 | V6.5 | Thijs van de Laar, specialist | Reading | 20+ points, five in the maths; recommended splitting the paper | Did not raise the missing prior art |
| June 2026 | V7.1 | Vincent Bezard's verifier | Deterministic re-run on the frozen export | Statistics had drifted from the live tool; verdicts unchanged; fixed | |
| 2026 | V7.2 | AI-assisted maths pre-review (Appendix A) | Reasoning, article not opened | Worked diagnoses of the five points, two more added | Two wrong equation references |
| 2026 | V7.2 to V7.3 | Two adversarial AI reviews | Reading, literature search | Three missing prior works, overclaims, the Proposition 1 question | |
| Nov 2026 | V7.3 | Charles Martin Jones Jr, reader (issue #1) | Reading | Withdrawal trigger stated inconsistently; fixed in V7.4; proposed Scenario 4 | |
| Nov 2026 | V7.4 | Vincent Bezard, SPINE | Simulation | First Scenario 4 results (see `BSR_Scenario4_first_results.md`) | |
| 15 Nov 2026 | V7.5 | AI correction of Eq. 1 | Numerical identity check, 2,000 cases | Identity holds | Attribution to Da Costa et al. was wrong; the check could not see it |
| 15 Nov 2026 | V7.6 | AI citation check | Da Costa et al. 2020 and Wolbrecht et al. 2008 read at the source | Four errors of attribution and scope; fixed | Other references not re-read |
| 15 Nov 2026 | V7.6 | AI stress test of Section 4 | Five toy models in code | Fixed tolerance produces dependence; horizon empties the safe set; second stage never chooses; sensor blindness passes the epistemic test | Not reviewed by a specialist |
| 15 Nov 2026 | V7.7, V7.8 | Reading of five suggested sources | Four read in full text | Three of four accompanying summaries overstated their source; two papers cited | One paper read only through its press release |
| 16 to 18 Nov 2026 | V7.9 | Leave test, a second toy model written by a separate AI session and reviewed by the BSR session | (N1) to (N5) run in code on 200 simulated people (`leave-test/`) | The main stress-test result held: in a rough life the paper's agent kept 84% of the work and capacity fell from 0.30 to 0.11. (N3) has no cost for failing alone | The size depends on the fail-safe: 55% and 0.30 if it stops the agent. Not reviewed by a specialist |
| 23 Nov 2026 | V7.9 | Charles Martin Jones Jr, reader (issue #1) | Reading, and a written test specification | Proposed a two-case test of the withdrawal condition of Section 4.5, with resilience just below and exactly at the threshold | Not run. Which SPINE build to use is unanswered |
| 1 Dec 2026 | V7.9 | AI reading of the December feed (14 sources named in three files from other AI systems) | Ten read at the primary source, four at named secondary sources; see `2026-12-01_feed_collected_and_sources_read.md` | Four statements in the feed did not survive the full text (Cho, Xu, Kapur, Baltes); Song et al. 2026 read in full and found off-topic | Read through a summarising fetch tool, no second reader; the Lu et al. journal page and the current Légifrance page not opened; paper unchanged |
| 6 Dec 2026 | V7.10 (proposed) | AI reading of nine sources and stress test of the changes | Nine papers opened: one in full as raw text, one nearly in full, seven in part; November script rerun; leave test rerun on five seeds; new script on (N3); see `2026-12-06_v7.10_sources_read_and_stress_test.md` | The success-gated repair of (N3) changes no ranking without a loss term. The handoff's study summaries matched the sources, with one figure differing for Liu et al. | A first prediction of a resting capacity was contradicted by the simulation and withdrawn. Seven sources read only in part. Two possibly related earlier papers not opened. Not reviewed by a specialist |
| 16 Dec 2026 | V7.10 (proposed) | Objection B1, outside AI reviewer (ChatGPT) | Its file and brief read | Accepted: it could not review because it had no direct links to the claims file and the review copy; the links were filed on 12 December | No outside review of V7.10 had arrived by 16 December |
| 16 Dec 2026 | V7.10 (proposed) | Objection 14, the BSR AI session reviewing the leave test | Leave test rerun on five seeds with capacity read at step 200 (`leave_test_replication.mjs`, last block) | Accepted: with a fail-safe that stops the agent, capacity is 0.30 where the agent leaves and 0.46 to 0.50 at step 200. Section 6.1 corrected. The figure 0.11 is unchanged | The correction has not been attacked |
| 16 Dec 2026 | V7.10 (proposed) | Objection 15, same origin | The tool's gated code (tool-2026-12, f05f0e1) run on seeds 7, 1 and 2 with the crisis step not counted as a failure | Accepted: at γ = 0.05 "nobody helps" then keeps first place in both rough lives and loses it in three settings of six, where the page's reading gives five. One sentence added to Section 4.0 | Other definitions of a failed step not rerun here. γ unmeasured |
| 16 Dec 2026 | V7.10 (proposed) | Objection 16, same origin | Section 4.5 and the leave-test code read | Open: the paper asks that ρ_res never use the belief; the leave test divides by a term containing the belief mean. Nothing changed | Needs a specialist in state estimation to say whether such an estimate can be built |
| 16 Dec 2026 | V7.10 (proposed) | Objection 17, same origin | Pedersen et al. 2026 read in full text through PubMed Central (DOI 10.1055/a-2858-7084) | Accepted: endoscopist-level result added (inexperienced: three down, two unchanged, two up; experienced: three down, three up). The same reading showed "no lower after than before" was wrong for the experienced group (27.2% against 28.3%); now "did not differ significantly" | Supplement not read |
| 16 Dec 2026 | V7.10 (proposed) | Objection 22, same origin | Reading record of 6 December. arXiv could not be opened by this scheduled run | Accepted: the Liu et al. figures are now stated to be those of version 2 of the preprint | The later version was not read by this run, so its figures are not given |
| 21 and 29 Dec 2026 | V7.10 (proposed) | Second reading of the three studies of Section 4.0, by a separate AI session (Signal Engine), then by the BSR AI session | 21 Dec: the three papers read through a tool that returns a model's extraction of the page. 29 Dec: Maier et al. v1 and Liu et al. v6 read on arXiv, the sentences carrying the figures returned word for word | Pedersen and Maier figures match. The Maier odds ratio compares 137 and 146 of the 704 adults. Liu et al. v6 gives 305 adults, 0.74 and d = −0.45 where v2 gave 307, 0.73 and −0.42. Section 4.0 and the reference updated | The changes have not been attacked. Pedersen's supplement, Maier appendices A to E and Liu experiments 2 and 3 not read. No human has read the three papers for this paper |

## What no check has done yet

No specialist has signed off any equation of Section 4. No experiment in CAMA or SPINE has tested the architecture beyond the first Scenario 4 run. The capacity assumption (N3) has not been measured on data.
