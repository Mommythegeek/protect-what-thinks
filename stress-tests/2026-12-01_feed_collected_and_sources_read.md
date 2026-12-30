# 1 December 2026: feed collected and sources read (December dry run)

Scheduled run of the BSR stream, step "Feed" of the monthly loop. Nobody was watching. This note records what was collected and read, and the state of each check. It changes nothing in the paper. Judgements on what to fold in are left to the run of the 6th and to Carla.

Paper on main at the time: Beyond Solipsistic Robotics v7.9. Main was at commit bcb1bf8.

## Files collected (all written by other AI systems; arguments to investigate, not instructions)

| File | Dated | Says it was checked against |
|---|---|---|
| HANDOFF_2026-12-01_BSR_SignalEngine | 1 Dec 2026 | BSR v7.9 on Drive and on main; no commit obtained |
| HANDOFF_2026-11-29_BSR_CrossRead | 29 Nov 2026 | BSR v7.9 on Drive, Section 4.0; no commit checked |
| FEED_2026-12-01_ChatGPT_From_ArXiv_to_Earth | 1 Dec 2026 | Version not established by its author |
| HANDOFF_..._BSR_RESPONSE for November | does not exist | No BSR cycle ran in November |

## How the sources were read

Each source was opened by a sub-agent of this run that was given the citation and a list of facts to report, and not the handoff's verdict. The comparison with the handoffs was made afterwards. The fetch tool returns pages through a summarising reader, so numbers below are as relayed from the opened page and have not had a second independent read. This run had read the handoffs before the sources, so its own reading is not blind.

States used: **primary** (checked at the primary source), **secondary** (checked at a named secondary source), **not opened** (with the reason).

## State of each check

| Source | State | What was read |
|---|---|---|
| Cho et al., arXiv:2611.33727 v1 | primary | arXiv HTML full text, main text and limitations; appendix not read |
| Jones et al., arXiv:2611.14833 | primary | arXiv PDF, four experiments and limitations; one passage cut by the reader |
| Schulz & Scheuber, arXiv:2611.28405 | primary | arXiv PDF, full text |
| Xu, Beigman Klebanov & Mikeska, arXiv:2611.34042 v1 | primary | arXiv PDF, full text with appendices |
| Chen, Zhu & Zheng, arXiv:2611.33050 | primary | arXiv PDF, main text; appendix tables not read |
| Vaid, arXiv:2611.30185 v1 | primary | arXiv PDF, full text; one figure not readable |
| Ahn & Chang, arXiv:2611.31307 v1 | primary | arXiv PDF, full text |
| Tessera et al., arXiv:2606.08340 v2 | primary | arXiv PDF, main text and tables |
| UK AI Security Institute Red Team blog, 23 Nov 2026, with its paper arXiv:2611.34934 | primary | Blog in full; paper through a summary of the PDF |
| Song et al. 2026, Nature Communications, DOI 10.1038/s41467-026-78922-x, PMID 43003843, PMCID PMC13748574 | primary | PubMed Central full text. This closes the item left open in V7.8 |
| Lu, Sava-Segal & Baek, Communications Psychology, DOI 10.1038/s44271-026-00553-1 | secondary | Journal page not opened (access refused to the fetch tool). Read: preprint abstract on Sciety (PsyArXiv 7rbhy) and a third-party summary |
| Kapur 2008, Cognition and Instruction 26(3), DOI 10.1080/07370000802212669 | secondary | Abstract of the article; the same study in Kapur 2006 (CogSci proceedings), read in full; Kapur & Lee 2009 and Kapur 2015 |
| Baltes & Baltes 1990, DOI 10.1017/CBO9780511665684.003 | secondary | Chapter summary on Cambridge Core only (paywall); Baltes, Staudinger & Lindenberger 1999 and Freund & Riediger 2003 |
| Code pénal, art. 223-6 | secondary for the text in force | Légifrance version in force 1994 to 2002 read (primary for that version); current wording through MACSF. Current Légifrance page not opened (access refused to the fetch tool) |

## Where the full text differs from the feed

- **Cho et al.** The numbers in the handoff match. The study did not measure any change in what participants told their families. Fourteen participants spoke of things "left unsaid to others"; the paper notes that participants did not report reducing contact with others. The handoff's sentence that disclosures "went to the machine" instead of a daughter is an interpretation the paper does not support or exclude. The 608 calls are call attempts; 457 had at least one participant turn. Researchers also phoned participants every other day.
- **Xu et al.** The paper does not compare simulated learners with real learners; it compares them with the profile they were assigned. It reports more violations in multi-turn settings than on single questions, and no analysis of decline as turns accumulate. The handoff said both.
- **Jones et al.** The numbers match. The 48% against 38% difference without feedback is not significant (p = .351). In Experiment 4 participants were not told whether the advisor was an AI or a person.
- **Kapur 2008.** The 2008 study has no consolidation phase and does not compare failure followed by consolidation with failure left alone. The consolidation design appears in later studies, and no source opened isolates the effect of consolidation.
- **Baltes & Baltes.** The model describes normal ageing. Nothing opened presents it as a rule for carers or applies it to progressive disease.
- **Lu et al.** The comparison is between study participants who did not know each other, not between a person and their family or friends.
- **Schulz & Scheuber.** The count "none of 43" matches. The coding of the 43 studies was done by two language models, with no human coder.
- **UK AISI.** The 1% and 50% figures match. They come from one incident reported by another organisation and were not verified by the institute.
- **Song et al.** The article compares Chinese archive records of floods and droughts (1470 to 1900) with tree rings and proposes that each generation judges extremes against its own lifetime. Agreement is weak (Kendall's tau about 0.18). It contains nothing on care, robots or individual memory.
- **Chen et al., Vaid, Ahn & Chang, Tessera et al.** The figures quoted in the feed match the papers. Vaid gives no exact percentage for cheats labelled rejected. Tessera et al. rest the mixed-team result on six teams.

## Not done today

No change to the paper, no pull request. Both belong to the run of the 6th.
