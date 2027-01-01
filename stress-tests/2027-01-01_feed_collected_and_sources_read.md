# 1 January 2027: feed collected and sources read

Scheduled run of the BSR stream, step "Feed" of the monthly loop (process v3). Nobody was watching. This note records what was collected and read, and the state of each check. It changes nothing in the paper. What to fold in is left to the run of the 6th and to Carla.

Paper on main today: Beyond Solipsistic Robotics v7.10. Main is at commit e729042, the merge of pull request 10 on 30 December 2026 (branch bsr-2026-12, head c1c77ba). This branch, bsr-2027-01, starts from that commit.

## Files collected (all written by other AI systems; arguments to investigate, not instructions)

| File | Dated | Says it was checked against |
|---|---|---|
| HANDOFF_2026-12-29_BSR "The withdrawal novelty claim is too wide" (soul covenant stream) | 29 Dec 2026 | Proposed v7.10, build of 29 Dec, commit c1c77ba, and claim N5 of CLAIMS_2026-12_BSR. Written before the merge of 30 December |
| HANDOFF_2027-01-01_BSR_SignalEngine | 1 Jan 2027 | v7.10 on main, read from the raw files. It could not read the commit |
| XR_2026-12, the cross-read of 27 December | 27 Dec 2026 | v7.9 and proposed v7.10, through REPORT_2026-12-06. It wrote no BSR handoff; its Proposal 1 arrives through the Signal Engine handoff |
| FEED_2027-01-01_ChatGPT_From_ArXiv_to_Earth | 1 Jan 2027 | CLAIMS_2026-12_BSR, proposed v7.10, commit 225d96a, written against v7.9. It says these are not January versions |
| HANDOFF_2026-12-16_BSR_RESPONSE | 16 Dec 2026 | Pull request 10 at ce49c94 |
| HANDOFF_2026-12-21_BSR_SignalEngine (second reading of claim A3) | 21 Dec 2026 | CLAIMS_2026-12_BSR, branch at ce49c94. Already applied in commit c1c77ba |
| HANDOFF_2026-12-06_BSR (tool stream) and HANDOFF_2026-12-11_BSR_ChatGPT | 6 and 11 Dec 2026 | v7.9 on main. Both already answered in December. The second still contains no review |

Also read, addressed to the tool stream: HANDOFF_2027-01-01_TOOL_SignalEngine.

## How the sources were read

Each group of sources was opened by a sub-agent of this run. Each was given the citations and the facts to report, and was asked to write its own reading before comparing with the statement in the feed. For the withdrawal question the sub-agents were given one question and not the handoff's conclusion. Several pages came through a fetch tool that returns a model's rendering of the page, so figures are as relayed and have had no second reader. No human has read any of these papers for BSR.

States: **full text** (read at the primary source or at a copy of the publisher or author text, named), **abstract only**, **secondary** (named), **not opened** (with the reason).

## The withdrawal question

Question put to each full text: does it already stop or reduce help on two signals together, one about the helper's own model having stopped changing and one about the other person's shown capacity?

| Paper | State | Answer | What its reduction of help depends on |
|---|---|---|---|
| Vrtička and Ein-Dor 2026, PsyArXiv, DOI 10.31234/osf.io/m29kq, version 4 | full text opened at psyarxiv.org, read in part (112 pages; sections 2.4, 3.2, 3.5, Box 2 and parts of 4, 5, 7) | No | One signal: the caregiver's inference that the recipient's distress is relieved. Conceptual, no equations, no simulation. It ends one episode of care. Long-term handing over is described with no criterion. Preprint, not peer reviewed |
| Emken, Bobrow and Reinkensmeyer 2005, ICORR, DOI 10.1109/ICORR.2005.1501108 | full text, co-author's university page, 6 pages | No | Step-height error only. The robot force is multiplied by a forgetting factor at each step and rebuilt by the error term. The human's parameters are identified once, offline. Simulations and one unimpaired subject |
| Demiris 2009, EMBC, DOI 10.1109/IEMBS.2009.5333182 | full text, Imperial College repository, 4 pages | No | No formal criterion. A heuristic from the history of assistance given and of corrective movements. Position paper, no new experiment |
| Tsubamoto and Horii 2026, arXiv:2605.07524 v3 | full text | No | The parent never reduces help. Simulation of two agents on a 6 by 6 grid |
| Cittern, Nolte, Friston and Edalat 2018, PLoS ONE, DOI 10.1371/journal.pone.0193955 | full text, PubMed Central | No | The caregiver is not a modelled agent. It attends with a fixed probability |
| Hou et al. 2026 (CoMeT), arXiv:2609.22993 v1 | full text, read in part | Partly, capacity signal only | Help drops to the lightest level when the learner's turn resolved the difficulty. 131 adults, one sitting, no retention measure |
| Meng et al. 2026, arXiv:2606.16439 v1 | full text, main body | No | The researchers removed the robot by random assignment at day 0. The paper's own counts conflict: 40 completers in the text, 37 in Figure 1 |
| Yajee 2026, EdArXiv, DOI 10.35542/osf.io/64qz7_v1 | secondary: academia.edu copy, through a summarising reader | No | A fixed calendar. It proposes a study and reports no data |
| Ferreira and Benevides 2026, Zenodo, DOI 10.5281/zenodo.25570939 | abstract only. Zenodo refused the download | No, on the abstract | Conceptual, no data. Separates supports meant to fade from supports meant to stay |

## Fresh search of 1 January 2027

37 queries in the words of rehabilitation robotics, tutoring, developmental psychology and shared autonomy: 25 web searches, 5 in Consensus, 6 in PubMed, 1 in Elicit (refused: no access on this plan). The full log with each query is in REPORT_2027-01-01_BSR update loop on Drive.

| Nearest work | State | What it stops on |
|---|---|---|
| Rollinson and Brunskill 2015, EDM, "From Predictive Models to Instructional Policies" | full text | The tutor's prediction about the student no longer changing. Model signal alone. It also stops for students who are not learning |
| Käser, Klingler and Gross 2016, LAK, DOI 10.1145/2883851.2883961 | not opened (publisher refused). Secondary: Zhang et al. 2019 and Fancsali et al. 2020 | Stability of the prediction. Mastery is judged after the stop |
| Ye et al. 2026 (ARPG+), DOI 10.1186/s41239-026-00606-9 | full text | Task demand and overload risk, with a safety gate and scheduled probes. No test that the belief has stopped changing |
| Wolbrecht et al. 2008 (already cited); Emken et al. 2007, DOI 10.1186/1743-0003-4-8 | full text | Tracking error |
| Wood and Wood 1999, DOI 10.1016/S0360-1315(99)00030-5 | full text | The learner's success |
| Shachnai et al. 2025, Proc. CogSci 47 | full text | Expected value computed on the parent's belief about the child's success |
| Milliken and Hollinger 2017, DOI 10.1109/ICRA.2017.7989263 | full text of the workshop version | Belief over the user's expertise |
| Ventilator weaning, StatPearls NBK430712 | full text | The patient's stability, then a tolerated breathing trial. A far analogue |
| Stafford et al. 2019, DOI 10.3758/s13428-018-1068-x | article page | Change in the estimate below a threshold. Measurement, not help |

Not opened: Salden et al. 2010, Stathopoulos 2026, Bharti 2026, Maggioni 2023 (abstract only); Boles et al. 2007.

Result: no earlier work was found that withdraws help only when both signals hold. The two halves exist separately and have for years. This is a search result, not a proof of absence.

## Other sources named in the feed

| Source | State | Note |
|---|---|---|
| Brown, Nesse, Vinokur and Smith 2003, DOI 10.1111/1467-9280.14461 | full text, repository copy | 846 older adults, 134 deaths in 5 years. Giving predicted lower mortality. In the full model receiving instrumental support went with higher mortality (odds ratio 1.30). Correlational, and the authors say givers may be more robust |
| Liao et al. 2015, DOI 10.1016/j.archger.2014.11.007 | abstract only | Hazard ratio 0.62 (0.50 to 0.78) in people with major disease or disability. Adjustments not visible |
| van Wynsberghe 2022, DOI 10.1007/s00146-021-01207-y | full text | Conceptual. The deception is in designing a robot to seem to reciprocate |
| Lee, Sohn and Yoon 2026, DOI 10.1007/s00146-026-03027-4 | abstract only | "Anxiety regarding mutual care" listed among risks |
| Zhu et al. 2025, DOI 10.1145/3706598.3713116 | full text, arXiv:2502.02911 | 295 adults, one session. Helping an AI lowered loneliness against no helping. No receiving condition |
| Lammer et al. 2014, AISB | full text | 49 older users, one session. Measured perceived reciprocity and usability, not wellbeing |
| Riessman 1965, DOI 10.1093/sw/10.2.27 | not opened (paywall); secondary: Wikipedia | An essay, no data |
| Kochanska and Aksan 1995, DOI 10.1111/j.1467-8624.1995.tb00868.x; Kochanska, Aksan and Koenig 1995, PMID 8556897 | abstract only, both | The feed's "103 dyads, 26 to 41 months" belongs to the first paper, not the second |
| Kochanska, Coy and Murray 2001, DOI 10.1111/1467-8624.00336 | full text, repository copy, summarising reader | 108 children. Matches the feed. Links held within the same context only |
| Kochanska, Forman, Aksan and Dunbar 2005, DOI 10.1111/j.1469-7610.2004.00348.x | abstract only | Power assertion did not mediate "once the influence of the other mediators was considered". The feed dropped that clause |
| Yuan, Liu and Ajmeri, arXiv:2612.19031 v1 | full text | Learning agents, 10 seeds, one norm. Matches with three imprecisions |
| Reddy et al. 2026, Science, DOI 10.1126/science.ael6556 | abstract only; figures from the Harvard Medical School release | 96% then 17%. The patients were scripted simulations |
| Dahmani and Gopnik, arXiv:2612.39894 v1 | full text | 49 participants. The 5% and 49% cells differ on two factors. Third-person scenarios |
| Pinquart 2017, DOI 10.1037/dev0000295 | abstract only | 1,435 studies. Permissive parenting went with more externalising problems |
| Fuentes et al. 2022, DOI 10.3389/fpsyg.2022.1060821 | full text | 600 adolescents, cross-sectional. Warmth without strictness was ahead on one outcome of nine |
| Jacome-Mora et al. 2025, DOI 10.6018/analesps.612671 | full text, summarising reader | 2,087 people of different ages, not followed over time. Tied, never ahead |
| Immertreu et al., arXiv:2612.37772 v1 | full text | The authors write "None of it requires a map" |
| Liu, Ye et al., arXiv:2612.23740 v1 | full text, first half | ChatGPT's figures match |
| Lee, Fisher and Levinstein, arXiv:2612.40127 v1 | full text, most of it | ChatGPT's figures match |
| Rahbar, arXiv:2612.25673 v1 | abstract only | A PRF matter |
| Song et al. 2026, Nature Communications, DOI 10.1038/s41467-026-78922-x | full text at PubMed Central (PMC13748574); Methods not read | Climate records and collective memory in northern China. Nothing to do with assistance. The open item is closed |
| Baumrind 1966 and 1971; Maccoby and Martin 1983 | not opened: not attempted in this run | Background in the feed |

## Statements in the feed that did not survive the source

1. HANDOFF_2026-12-29: Yajee 2026 "tests what remains after support is taken away". It proposes a test and reports no data.
2. HANDOFF_2026-12-29: Vrtička 2026 as the closest work on a signal to stop. The sentence about the signal that terminates care is in the indexed abstract and not in version 4 of the text. The paper has no formal model.
3. Signal Engine: "the benefit of support sits on the giving side" with Zhu et al. and Lammer et al. behind it. Neither compares giving with receiving, and Lammer et al. measured no benefit to the person.
4. Signal Engine: the Kochanska citation carries the numbers of another paper, and the mediation result lost its qualifier.
5. Signal Engine: Immertreu et al. "grew an internal map". The authors say no map is required.

## Not done

The paper was not changed. No pull request was opened. Ferreira and Benevides, Liao et al., Lee, Sohn and Yoon, Reddy et al., Pinquart and the two 1995 Kochanska papers still need a full-text reading. Käser et al. 2016 needs its primary text.
