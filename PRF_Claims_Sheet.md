# PRF claims sheet: what the paper asserts and how to break each claim

### For reviewers, to be read before any changelog, review or process log

**Paper:** *Beyond Turn-Based AI: A Persistent Relational Field Primitive for Lifting False Episodicity*, short technical paper, proposed v7 (Carla de Préval, December 2026).
**This sheet matches:** proposed v7 with the corrections of 16 December 2026 made after the review of 11 December, on branch `prf-2026-12` of github.com/Mommythegeek/protect-what-thinks, pull request and commit named in the Drive copy's first line. Written against v6 on the main branch at commit `bcb1bf8`.
**Cycle:** December 2026, the paper's first cycle under the monthly review loop, so every claim is listed. Claims changed this month are marked **[changed in v7]**.
**Review copy:** `PRF_2026-12_review_copy.pdf` is the full paper with two parts removed: Appendix A ("Who Checked What") and the Changelog. Nothing else is removed. Sentences inside sections that say who has looked at a claim remain. They report who looked and are not evidence.

## How to use this sheet

This sheet lists the claims of the paper, the assumptions each one rests on, and the result that would show it to be wrong. It contains no history and no one's verdict.

1. Read the claim here, then the section of the review copy it points to.
2. Form your own assessment and write it down.
3. Only then open the full paper with its Appendix A and Changelog, the repository changelog, the process log, or any handoff.

For each claim, please say one of: holds as stated, holds under narrower conditions (state them), fails (give the counterexample or the source), or cannot be judged without an experiment or a specialist (say which). A rebuttal with evidence is as useful as a confirmation.

A plain-language gloss follows each claim, because the author is not a trained scientist and reads every review.

---

## A. Mathematical claims

### A1. The state stays bounded (§2.6)

**Claim.** If the drift obeys ‖f(Φ,x,a)‖ ≤ L‖Φ‖ + b and the symmetric part of the damping operator has smallest eigenvalue μ > L at all times, then ‖Φ(t)‖ ends up inside a ball of radius b/(μ − L). With additive white noise the bound holds for the second moment, not for each path.
**In plain terms.** The memory state cannot grow without limit, as long as damping is stronger than the drive.
**Assumptions.** Bounded inputs. The damping operator changes slowly compared with the state. The linear-growth bound holds for the trained network.
**What would falsify it.** An error in the Lyapunov computation. A system meeting both conditions whose state diverges. A showing that a fast, learned, state-dependent damping operator breaks the argument inside the stated conditions.
**Not checked.** Whether a trained network meets the linear-growth bound, and what L is for one.
**[corrected 16 December 2026 after review; not attacked]** "Ultimately inside a ball" is now stated precisely: the state approaches the ball of radius b/(μ − L) and enters any larger ball in finite time.

### A2. The fast dynamics are descent on a variational free energy (§2.7)

**Claim.** For a two-level Gaussian generative model under the Laplace approximation, gradient descent on the free energy gives the PRF fast dynamics, provided (i) the damping operator is a symmetric positive-definite precision matrix, (ii) the drive has the form g′(Φ)ᵀΠ_σ(σ − g(Φ)), and (iii) the allostatic reference is an inferred latent. The reading is restricted to perception and state estimation. No claim is made about action selection.
**In plain terms.** Under three conditions, the update rule is the standard predictive-coding rule, so the "active inference" label is earned for perception only.
**Assumptions.** Gaussian model at both levels. Laplace approximation. Separation of timescales between the fast state and the slow reference.
**What would falsify it.** A term that does not match when the two equations are compared. A showing that condition (ii) cannot be met by a learned drive reading a frozen transformer. A showing that the result is trivially true of any damped system and therefore earns nothing.
**Not checked.** The derivation has not been read by a specialist in variational inference. No implementation exists in which condition (ii) is enforced.
**[corrected 16 December 2026 after review; not attacked]** A further condition is stated: the precisions, including their modulation by salience and the forgetting governor, are held fixed while the fast state is differentiated. If their dependence on the state is differentiated, extra terms appear and the identification fails.

### A3. Supervision can enter as a prior without breaking A2 (§2.7)

**Claim.** The reference ν is inferred online by ν̇ = h′(ν)ᵀΠ_ψ(Φ − h(ν)) − Π_ν(ν − ν̄), while measured viability labels train only the hyperprior ν̄ = r_ω(c) offline. This is an empirical-Bayes arrangement and satisfies condition (iii) of A2.
**In plain terms.** Labels set the starting expectation. Inference does the rest.
**Assumptions.** The same timescale separation. A regressor r_ω that fits.
**What would falsify it.** A showing that fitting ν̄ on labels makes the combined procedure no longer a descent on one free energy. A showing that the update for ν is not the gradient of the stated model.
**Not checked.** Whether the combined online and offline procedure descends one objective.

### A4. Under the free-energy conditions with fixed inputs the state stays bounded, by a gradient-flow argument (§2.7)

**[corrected 16 December 2026 after review; not attacked]**
**Claim.** Versions 3 to 7 claimed that requiring the damping operator to be a precision matrix gives both the free-energy reading and the stability bound A1. That claim is withdrawn: a precision matrix has λ_min > 0, and A1 needs μ > L. The replacement is narrower. If the drive has the likelihood-gradient form g′(Φ)ᵀΠ_σ(σ − g(Φ)) and Γ = Π_ψ, with observations, reference and precisions fixed, then Φ̇ = −∇F with F = ½(σ − g(Φ))ᵀΠ_σ(σ − g(Φ)) + ½(Φ − h(ν))ᵀΠ_ψ(Φ − h(ν)). F does not increase along a trajectory and F ≥ ½λ_min(Π_ψ)‖Φ − h(ν)‖², so ‖Φ(t) − h(ν)‖² ≤ 2F(Φ(0))/λ_min(Π_ψ).
**In plain terms.** When the update really is "go downhill on one landscape" and the landscape does not move, the state cannot run away.
**Assumptions.** Fixed observations, fixed reference, fixed precisions. No noise.
**What would falsify it.** An error in the three lines above. A showing that it is vacuous because the conditions cannot be met by any useful drive.
**Not checked.** Time-varying inputs, a moving reference, noise, and the coupled retention and forgetting blocks.

### A5. Retention over records faces a three-way trade-off for order-sensitive state (§2.9)

**Claim.** Let the relational state be a product of operators, one per event, that do not all commute. Then: (1) a store whose content is unchanged by reordering events answers wrongly on some pair of histories; (2) a system reading at most k records, each built from at most m events, fails once the history exceeds km events, when the operators form a group; (3) a complete ordered log works but costs work proportional to the history at each resumption, and for non-solvable groups a single pass of a fixed-depth transformer does not suffice, assuming TC⁰ ≠ NC¹; (4) an incrementally updated state works at constant cost per event. The paper states that this separates incremental state from retrieval over records, and does not separate latent state from text.
**[changed in v7]** The paper now separates three kinds of dependence on history. *Counts*: only how many events of each kind occurred matters; an order-blind store suffices. *Recency*: the most recent event of a kind settles the state (a betrayal then a repair against a repair then a betrayal); an order-blind store fails, and a store that can fetch the latest relevant record succeeds. *Composition*: each event transforms the state and no bounded number of recent events determines it (role exchanges among five people; a permutation group). Item 1 applies to recency and composition. Items 2 and 3 apply to composition only.
**In plain terms.** If the order of events matters, a system must either pay a cost that grows with the history, lose the order, or carry a running state. When only the latest event matters, looking up the latest record is enough.
**Assumptions.** Real relationships contain order-sensitive structure. The cited complexity results (Barrington 1989; Merrill & Sabharwal 2023) apply as used.
**What would falsify it.** A counterexample to item 1 or 2. A showing that the cited results are misapplied. Evidence that real conversational histories contain too little order-sensitive structure for the argument to matter (see C2).
**Not checked.** The cited complexity results were confirmed to exist with their stated authors and venues; the proofs were not re-derived. Items 1 and 2 were reproduced on a counting toy (`prf_order_toy.py`).
**[corrected 16 December 2026 after review; not attacked]** Item 2 now states its observation model: everything used at resumption comes from stored records (any index included), each a function of at most m events; at most k records are read, each chosen from the query and the records already read; G acts faithfully on a state the query can read. Item 3 now says the log must be processed in full with depth growing with its length (sequentially, or as a balanced tree with logarithmic depth and linear total work), not that it must be replayed sequentially.

### A6. The retention update needs non-diagonal transitions only if the state depends on composition (§2.9, §3) [changed in v7]

**Claim.** If the relational state includes dependence of the composition kind, the retention block needs input-dependent, non-diagonal transitions, because selective state-space models with diagonal transitions are confined to TC⁰ and fail on composition in non-solvable permutation groups (Merrill, Petty & Sabharwal 2024; Grazzi et al. 2024). If it includes only counts and recency, a diagonal gated update suffices: x ← g(e)·x + w(e), with g = 0 and w = ±1 on a relevant event and g = 1, w = 0 otherwise, tracks every recency history exactly. Structured non-diagonal transitions (small dense blocks, or a product of a few reflections) cost linear time in the retention dimension.
**In plain terms.** The heavier machinery is justified only if relationships contain order-dependence that "what happened last" cannot resolve.
**Assumptions.** The cited results apply to the update used. Real multi-session histories contain composition-type dependence (unknown).
**What would falsify it.** A diagonal selective model that tracks long compositions in a non-solvable group at fixed precision. A showing that the structured transitions proposed cannot compose such operators, or cost more than stated. Evidence that real conversational histories contain no composition-type dependence, which would not falsify the conditional but would make the requirement idle.
**Not checked.** No learned model was trained. The toy shows only that the recency case needs no matrix (`prf_order_toy.py`: 2,000 of 2,000 histories of 40 events).
**[corrected 16 December 2026 after review; not attacked]** Scope narrowed further: the requirement applies only if the retention update is implemented as a linear-in-state selective recurrence with diagonal transitions, and only for composition in a non-solvable group. The PRF update is in general nonlinear in the state, which is another route to state tracking. "A product of a few reflections" is replaced by "a product of reflections, number not established".

### A7. Direct forgetting has a computable decay time (§2.10)

**Claim.** If a trace sits on identifiable coordinates, is released, is not re-presented, and decays on those coordinates at rate λ > 0, then its direct contribution to the output is below ε after (1/λ)·ln(L_o·L_S·‖c(t₀)‖/ε). The bound does not cover what the trace changed elsewhere in the state while it was held. The paper claims an analysable decay rate and does not claim certified erasure.
**In plain terms.** Once something is released, there is a formula for how long its direct influence lasts. Its indirect influence is not covered.
**Assumptions.** Localisation of the trace. A Lipschitz read operator, which the top-k selection breaks at ties. Lipschitz constants that are not so loose as to make the bound empty.
**What would falsify it.** An error in the bound. A showing that the bound is numerically vacuous for any realistic model. An argument that the uncovered indirect influence makes the stated bound useless for its purpose.
**Not checked.** No Lipschitz constant has been measured on any model.

### A8. Retained content survives silence through a multi-well prior (§2.11)

**[corrected 16 December 2026 after review; not attacked]**
**Claim.** With no input, retention coordinate i moves in U(x) = κ_i(1−u_i)·¼(x²−1)² + ½u_i x² + ½p_i(x − h_i)², where κ_i is set by salience, u_i is the forgetting signal, p_i the allostatic precision and h_i the reference target. Write a = κ_i(1−u_i), b = a − p_i − u_i, c = p_i h_i, so U(x) = (a/4)x⁴ − (b/2)x² − c·x + const. Then:
(a) two wells exist if and only if b > 0 and 27·a·c² < 4·b³; for h_i = 0 they sit at ±√(b/a) with barrier b²/(4a);
(b) for h_i = 0 and noise strength D much smaller than b²/(4a), the mean time for noise to flip the coordinate is about (π√2/b)·exp(b²/(4aD));
(c) the retention block is bounded for any growth constant L, provided the inflow from the forgetting block is bounded;
(d) at u_i = 1 the well is gone and the coordinate relaxes toward a point set by the reference and the drive, not toward zero; A7 then applies to the released trace's own contribution under A7's assumptions.
Versions 6 and 7 gave (a) as "pull below 0.385·κ_i" and (b) as (π√2/κ_i)·exp(κ_i/(4D)). Those are the isolated-well case b = a and overstate retention when the pull is present.
**In plain terms.** Each remembered item is a switch with two positions. Salience makes it harder to flip, forgetting and the pull toward the reference make it easier.
**Assumptions.** Independent coordinates, small noise, barriers that do not change during the escape. Capacity is about one yes-or-no choice per coordinate. Couplings between coordinates are not specified. A retention coordinate carries no link to the exchange that wrote it.
**What would falsify it.** An error in (a) to (d). A simulation contradicting (b) in its stated range. A showing that realistic couplings or time-varying barriers destroy the wells. A showing that the learned drive already provides persistence (see C4).
**Not checked.** A nonzero reference target in (b). Coupled coordinates. The joint boundedness assumed in (c). Simulation for one coordinate: with a = 1, p = 0.2, D = 0.06 the corrected formula gives 80, the simulation 94, the v6 and v7 formula 287 (`prf_pull_check.py`).

---

## B. Claims about prior work and novelty
**Not checked.** Coupled coordinates, time-varying barriers, and any learned drive. The formula in (b) was compared with a simulation at three noise levels for one coordinate (`prf_gap_toy.py`).

### B1. What is new is a pairing (§4, abstract)

**Claim.** Persistence, surprise-driven writing and regulated forgetting already exist (Titans, test-time training, Nemori, agentic context management). The paper's contribution is the combination of an allostatic regulator that jointly biases forgetting, consolidation and salience, with Kuramoto-family phase coupling between instances that exchanges timing and no state. The author has not found the two combined elsewhere.
**What would falsify it.** A prior paper or system that combines both.

### B2. Durable memory as a steady state under turnover is old, and the paper claims nothing on it (§2.8)

**Claim.** The lineage is Crick 1984, Lisman 1985, Roberson & Sweatt 1999, Bhalla & Iyengar 1999, with recent work on CaMKII and PKMζ-KIBRA and counter-evidence from Mohar et al. 2025 and Chen et al. 2014. The biology is used as motivation and is not offered as evidence for the architecture.
**What would falsify it.** A cited paper that does not say what the sentence citing it says. A missing earlier source. A place where the paper does lean on the biology as evidence.

### B3. Multi-well memory is the Hopfield line, and ordering what is given up first is the belief-revision line; the paper claims neither (§2.11, §4) [changed in v7]

**Claim.** What is specific to the PRF in A8 is who sets and lowers the barrier, not the multi-well energy. A barrier height per item that decides which items are given up first resembles the orderings studied in the logic of belief revision (Alchourrón, Gärdenfors & Makinson 1985; epistemic entrenchment, Gärdenfors 1988 and Gärdenfors & Makinson 1988). The paper calls this an analogy and not an identity: entrenchment orders sentences and is constrained by logical consequence, while the coordinates of A8 are independent. The closer relative is revision of belief bases (Hansson 1999).
**What would falsify it.** Prior work in which salience sets a barrier and a learned forgetting signal lowers it under a regulating reference. A showing that A8 is an instance of an existing base-revision operator, which would make the novelty claim smaller still.
**Not checked.** The belief-revision sources were not opened. Their content was checked at the Stanford Encyclopedia of Philosophy entry "Logic of Belief Revision".

### B4. A retained item without a link to its source is a known failure mode, and the paper makes no claim to avoid it (§2.11, §4) [new in v7]

**Claim.** Lee, Choi, Baek & Hwang (arXiv:2611.14320) report that agents with lesson-only memory regress on tasks solved without memory (regression 6.5%, against 4.5% when each lesson is linked to its source run and 9.7% for a plain rerun), while still beating no memory on average (87.0 against 79.5 over eight suites). The paper cites this as a named limit of A8 and not as evidence for or against the architecture.
**What would falsify it.** A misreading of the source's numbers. An argument that the PRF's retained content cannot be wrong, which would make the limit empty.
**Not checked.** The last fifth of the PDF (characters 100,000 to 123,813) was not read. Per-method regression rates appear in a figure that was not read.

---

## C. Empirical claims and conjectures (none has been run on a PRF)

### C1. The primary claim: the full PRF beats a test-time latent-memory model (§6)

**Claim.** On long-horizon relational coherence across 50 to 100 sessions, the full system (C8) outperforms a Titans or test-time-training baseline (C7) on pre-registered subscores, across a range of weightings.
**What would falsify it.** C8 does not beat C7. The paper states that the proposal then adds nothing beyond existing test-time memory.
**[changed in v7]** A utility-gated retrieval baseline (MemCredit-style, Guo et al., arXiv:2611.15600: 86.57% against 65.67% for BM25 on ALFWorld at a 500-token budget) is added to the retrieval conditions.
**For the reviewer.** Is this the right decisive contrast? Is the evaluation independent enough of training? Is anything in the protocol tilted toward the PRF?
**[corrected 16 December 2026 after review; not attacked]** The experiment section is an outline of a pre-registration: metric definitions, thresholds, power calculation, the C7 implementation and the analysis plan are not fixed. A C8 over C7 difference would not by itself attribute the gain to the pairing; attribution rests on the ablations with matched resources.

### C2. Order-sensitivity probe, in two families (§6, from A5 and A6) [changed in v7]

**Prediction.** On recency histories: order-blind conditions fail; retrieval with timestamps passes; a PRF with a diagonal update passes. On composition histories: retrieval conditions fail as length grows; a long-context model fails beyond what one pass can compose; a PRF passes only with a non-diagonal retention update. A second part estimates, from annotated real conversations, what share of order-dependence is of the composition kind.
**What would falsify it.** Retrieval conditions pass the composition family (A5 has no practical bite). The non-diagonal PRF fails it (A6 is not met). The diagonal PRF passes it (A6 is wrong). A negligible share of composition in real histories does not falsify the prediction and removes the reason for the non-diagonal requirement.
**Not checked.** Nothing has been run on a learned system. No annotated corpus has been identified.

### C3. Coherence peaks at an intermediate retention size (§2.8, §6)

**Conjecture.** Long-horizon coherence peaks at a retention rank that tracks the number of independent relations in the history, not the number of facts, and decays at every rank when consolidation is disabled.
**What would falsify it.** Coherence rises steadily with rank, or the baseline C7 shows the same curve.

### C4. Gap test (§6, from A8)

**Prediction.** After long silences, content under the v6 retention dynamics decays no faster than the rate in A8(b). Under a single-attractor prior it decays exponentially.
**What would falsify it.** Both retain equally well, which means the learned drive supplies the persistence.

### C5. Continuity distillation generalises beyond the teacher's window (§3, §6)

**Claim.** Training the PRF to match the output distribution of the same base model given the full history yields a state that still helps on histories several times longer than the teacher's window.
**What would falsify it.** The student matches the teacher only inside the window. It has then learned compression.

### C6. Federation exchanges no state by design, and a low-rate channel exists (§2.5, §5.4, §6) [changed in v7]

**Claim.** Instances coupled only through the Kuramoto phase term, ż_i = ω_i + Σ_j κ_ij sin(z_j − z_i), exchange one scalar each and no state by design. A sender that chooses to can still signal through the term by modulating its own frequency. The rate is bounded by coupling strength, noise and the time a bit must be held. The paper gives no bound. The claim of §5.4 survives if the rate is too low to move memory content within a session.
**In plain terms.** Instances share a rhythm and not their memories, but a rhythm can be made to carry a slow message.
**Assumptions.** The receiver has no other access to the sender.
**What would falsify it.** A demonstrated rate high enough to transfer memory content. An ablation (C12) showing the coupling does nothing useful, which would remove the reason to accept any leak.
**Not checked.** Rates for more than two nodes, for learned dynamics, or with any defence. The toy (`prf_phase_channel_toy.py`) found 400 of 400 bits decoded at 0.1 bit per time unit with κ = 0.2, frequency shift 0.15 and noise 0.05, and chance level with κ = 0.
**[corrected 16 December 2026 after review; not attacked]** No confidentiality is claimed. A private fact can be one bit, so no positive rate excludes transfer of memory content. The paper claims only that the raw state is not transmitted. A leakage figure needs a stated threat model.

---

## What the paper does not claim

- That the PRF has been built or tested.
- That any system has an inner life.
- Action selection by expected free energy.
- Certified erasure.
- That the biology proves the architecture.
- That the PRF avoids memory-induced degradation.
- That nothing can pass through the federation channel.
- That real relationships contain composition-type order-dependence.

## Questions a reviewer is especially well placed to answer

1. Is any claim above true but trivial?
2. Is any claim stated more strongly in the paper's abstract or conclusion than in its own section?
3. Which single claim, if it failed, would take the most of the paper with it?
4. Does each cited source say what the citing sentence says? Please name the ones you opened.

## New citations in v7

| Citation | Identifier | Load-bearing | How it was checked |
|---|---|---|---|
| Lee, Choi, Baek & Hwang, "Don't Just Trust Your Memory" (2026) | arXiv:2611.14320 | Yes, for B4 | PDF read to character 100,000 of 123,813 |
| Guo et al., "MemCredit" (2026) | arXiv:2611.15600 | Yes, for the C1 baseline | PDF read |
| Alchourrón, Gärdenfors & Makinson, *Journal of Symbolic Logic* 50:510-530 (1985) | none found | No | Not opened; secondary source |
| Gärdenfors, *Knowledge in Flux* (1988) | none found | No | Not opened; secondary source |
| Gärdenfors & Makinson, "Revisions of knowledge systems using epistemic entrenchment" (1988) | none found | No | Not opened; secondary source |
| Hansson, *A Textbook of Belief Dynamics* (1999) | none found | No | Not opened; secondary source |

Load-bearing citations carried over from v6 and used by claims changed this month: Merrill, Petty & Sabharwal (2024) and Grazzi et al. (2024), for A6. Both were confirmed to exist in November; neither proof was re-derived.

## Scripts a reviewer can rerun

`prf_gap_toy.py`, `prf_order_toy.py`, `prf_phase_channel_toy.py`, `prf_pull_check.py`, in the repository on branch `prf-2026-12`. Each needs only numpy and prints its own table.

## A statement outside the numbered claims that a reviewer challenged

§4 says the PRF "is one architectural implementation of an intuitionist logic of cognitive time". No syntax, semantics or consequence relation is given for that. It is listed here as open: the author has not yet decided whether it stays as written or is marked as an analogy.
