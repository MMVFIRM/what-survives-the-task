# What survives the task?

**Learning rules, testing them and choosing how to learn**

Richard A. Aragon   ·   MMV Firm   ·   18 December 2026

Imagine studying every game Magnus Carlsen has played. At each position I choose a move, then uncover his. After a thousand disagreements I know where our choices differ. Which differences cost me games?

Now take away Carlsen’s games. I can still test a move on the board, search for the reply that breaks it and try again. If I discover a better continuation, can I make it part of how I play? Take away the board, too. In an unfamiliar game, will I at least know which question to ask first?

## Abstract

We study what a learner can retain when answers, demonstrations or entire maps become unavailable. In a noisy rule discovery task, a compiler reproduced the learned hypotheses exactly, including four accepted errors. In three finite games a learner with extensive environmental access forced wins from 85.24% of winnable held-out starts against 36.44% for a frozen teacher. No individual game clearly required both demonstration and subsequent exploration for the gain.

With all previous maps erased, six diagnostic moves let a learner select an exploration strategy. On four withheld puzzle families it used 13.98% fewer probes than the same choices reassigned across tasks. A hand-written rule inferred from its behavior then edged it out on fresh trials. Together with a faster symbolic implementation in the first study, this suggests evaluating the machinery used to discover a rule separately from the form in which it is deployed.

# 1   Framework and study map

We apply three tests. Can the learner identify a distinction that changes the outcome? Can it execute what it discovered reliably? Does carrying that knowledge forward lower the cost of reaching a fixed standard on another task?

| Study | What survives | What changes or disappears |
|---|---|---|
| Representation and falsification | A projection or feature set | Output tables or matched histories |
| Noisy rule learning (U001) | Candidate maps and rules | Labels, mappings or exceptions |
| Strategic play (U002) | Examples and verified positions | Access to the teacher |
| Learning to investigate (L000–001) | A ranking or strategy selector | Every previous map |

> Table 1. These are four connected investigations using separate implementations. Carlsen motivates the question. No human games, ratings or opponents enter the experiments.

---

## 1.1   When does a representation suffice?

Let H be a finite history set, y(h) the outcome and F(h) the features retained. A representation suffices if some function g satisfies

= y(h) = g(F(h))   for every h in H.                                      (1)

This holds precisely when equal representations imply equal outcomes. The forward implication follows by substitution. Conversely, assign each feature value the common outcome of its histories. The resulting function may still be expensive to store or exceed the learner’s grammar.

Two histories with the same F and different true outcomes refute every predictor based on F alone. Under noise we must test the observed difference statistically. A test that finds no difference may simply lack power.

## 1.2   Two ways to be wrong

For a recovered rule r and a compiler C, let N denote the network produced by C(r). For a finite input set X, we can evaluate two separate error counts.

= Translation errors = Σₓ I[N(x) ≠ r(x)]       Discovery errors = Σₓ I[r(x) ≠ y(x)]      (2)

Here I is one when its condition holds and zero otherwise. A compiler can have zero translation errors and preserve every discovery error. We also measure the cost of acquiring the rule and the consequences of acting on it.

# 2   Representation reuse and falsification

## 2.1   Checking an old projection against a new law

Let y(x) = T(Px) for an n-bit vector x, a rank-r projection P and a table T on r bits. Arithmetic is modulo two. Shifts v with Pv = 0 preserve the output. This kernel can persist when the table changes.

Suppose T has no nonzero translation that preserves every entry. Then the invisible shifts determine the kernel exactly. Counting possible kernels and tables gives the following worst-case lower bound for exact identification by noiseless binary queries, with Nᵣ the number of such tables [G005-R16, Proposition 6].

= Discovery ≥ r(n − r) + log₂ Nᵣ                  Candidate check ≤ 2ʳ + L |A|          (3)

Acquire a table on a section with one representative per projected input. Require that no nonzero translation preserves this table. Choose anchors A that separate it from every nonzero translation. With a valid rank bound r, test L independent uniform kernel shifts at all anchors. A wrong candidate passes with probability at most 2⁻ᴸ per candidate. An extra dimension can defeat the check by affecting only an omitted address.

---

## 2.2   What the old table could not tell us

In the projection study (G005-R16), the agent kept the input projection and discarded the old answers. It recovered 324 of 324 supported laws exactly and saved 48.01% of queries against matched reconstruction. When the projection recurred with a new random table, it saved 72.06%. At 1,024 dimensions and rank six, cold acquisition excluding fixed checks averaged 6,650 queries against a counting bound of about 6,172. Warm acquisition and certification averaged 105.

## 2.3   A working rule and a winning plan

W000 compiled supplied expressions into 138 feedforward networks. A separate runtime used only weights, biases, matrix operations and ReLU. It made zero raw output errors over 368,666 rule–input comparisons. For binary inputs a conjunction, for example, is ReLU(x + y − 1). Larger expressions can be built compositionally. The result concerns the tested finite expressions and numerical implementation.

Execution fidelity answers only the translation question. On an 8 × 8 king-and-rook board (W010), the policy chose a fastest mating first move on 70.96% of withheld starts. It forced mate from zero of 10,632. A succession of locally plausible moves may allow the defender to revisit a position forever. This is why the games in Part 4 score complete strategies.

## 2.4   How to refute every rule that shares a blind spot

In W031 two legal histories returned to the same board and agreed on all 3,941 modeled statistics. One contained 12 pairs of king moves eight turns apart, the other six. A hidden cost assigned 62 and 44. Equation (1) rules out any exact predictor using those statistics alone.

Each comparison bought four scores with independent Gaussian noise of standard deviation two. On 40 withheld cost formulas, choosing the pair with greatest disagreement among four proposed extensions yielded 68.13% expected detection with a two-sided 5% test. Random choice reached 36.16% and a pooled ridge model 65.48%. The advantage over ridge was 2.65 percentage points (99% interval 1.41 to 3.96).

On 80 fresh projection laws, ridge reached 64.74% and disagreement 62.10%. A single pair chosen on the first panel and fixed before the second reached 66.89%. Proposing a revealing test and recognizing the strength of its evidence are distinct skills. Better forecasts of the direction of an effect even lowered detection by 0.43 points when used to choose the statistical test instead of always testing both directions.

> The primary calculation integrates the final score noise and resamples 24 players within cohorts. The result concerns synthetic history costs. Appendix A summarizes the other development studies.

We next put these operations together. A learner receives a noisy response, decides whether an old explanation still applies, challenges it and compiles the accepted rule. We charge it for each step.

---

# 3   Compiling rules under noise

Can a single learner retain a representation, challenge it, extend it and compile the result at a net saving? U001 combined a new acquisition procedure with the original W000 compiler. Twenty-four paired lifetimes each contained a recurring stream and a fresh-map stream. Each stream supplied 20 supported tasks and two outside the grammar, with announced boundaries and fixed event order. Nine learners received the same task designs.

## 3.1   A hidden interaction among twelve switches

Twelve binary switches control one output. Four specify an address. Each remaining active switch adds an unknown four-bit mask by XOR. A table maps the resulting address to a bit. In exception tasks, activating a particular pair adds a further mask. Each query independently flips the answer with probability 0.02. The learner can set any input and purchase up to 640 observations per task.

The learner estimates the 16-entry table by repeated measurement, tries up to four stored rules and nearby column edits, and chooses probes that distinguish candidates. If a linear proposal fails, it can reconstruct columns individually. An inconsistency in the combined shift can trigger a search over 28 switch pairs. It checks the fitted rule on acquired labels and 24 sampled states. Accepted rules compile into dense ReLU networks. After freezing, the evaluator checks all 4,096 inputs. One error or an abstention fails exact recovery.

## 3.2   What retention saved

| Recurring tasks | Exact / 480 | Observations | Mean cost |
|---|---|---|---|
| Complete compiled learner | 474 | 118,440 | 248.99 |
| Cold compiled learner | 478 | 120,812 | 253.15 |
| Retained symbolic equivalent | 474 | 118,440 | 248.12 |
| Observation replay | 474 | 115,275 | 242.05 |
| Bank without local search | 474 | 115,331 | 241.89 |
| Linear grammar only | 406 | 112,054 | 235.54 |

> Table 2. Totals cover supported tasks. Mean cost per task charges CPU milliseconds, one unit per observation and 0.001 per retained KiB. It excludes environment creation, exhaustive evaluation, logs and serialization. Retained payload excludes container overhead.

The integrated learner saved 1.96% of observations (paired 99% interval 1.41% to 2.57%), missing the 10% requirement. Its exact recovery difference against cold compilation was −0.83 points (−1.875 to 0). The cost advantage was 1.64%. On fresh maps it used 13.12% more observations and cost 13.49% more.

Observation replay kept up to four histories of denoised observations. The bank without local search tried retained maps but omitted their one-column variants. Both achieved the same exact recovery as the complete learner while buying fewer observations.

---

## 3.3   Why the simpler controls cost less

Local search saved 3,837 observations on one-column changes compared with the bank that skipped it. Across all recurring tasks, however, it spent 20,838 observations testing reuse against 8,733 for that bank and 8,559 for replay. The 12,105 extra reuse probes relative to the bank exceeded the 8,996 observations saved elsewhere. The bank saved 3,109 observations overall and replay saved 3,165.

A larger memory helped with delayed returns. The primary four-entry bank never retrieved a complete old network. In a follow-up with 24 new seeds, twenty entries allowed 71 correct retrievals on 72 delayed returns, plus one stale retrieval on an exception. An additional check prevented that error at a cost. Even the larger unchecked bank saved only 5.17% of observations against its cold control.

## 3.4   What the compiler preserved

In the first recurring lifetime, the learner spent 235 observations on the initial map. When only the table changed, it spent 200. A one-column change cost 186. On the fourth task, switches 5 and 7 jointly added mask 2. The learner discovered the pair and compiled a 4,507-parameter network in 307 observations. All 4,096 outputs were correct.

Across the recurring stream, the learner accepted four incorrect linear explanations. They agreed with 87.50% to 93.75% of the input space. A further two abstentions account for the remaining failures. The integrated learner recovered 68 of 72 exceptional rules, exactly the net gain of 68 functions over the linear-only control.

Across compiled arms an independent symbolic evaluator agreed with the network in 22,990,848 comparisons, including those for incorrect rules. This is a direct example of equation (2). The compiler made a hypothesis executable without supplying additional evidence for it.

On unsupported tasks across both conditions the learner abstained on all 48 random tables and 45 of 48 double interactions. It accepted three incorrect double interactions. No unsupported task was recovered exactly. The procedure could often decline to answer without identifying what it was missing.

## 3.5   The cost of executing the same belief

The symbolic implementation used the same observations and achieved the same recovery. It took 0.018 ms per deployment against 0.137 ms for the dense ReLU network. The rounded values imply a 7.6-fold difference. The unrounded timings give a ratio of 7.72. The stored symbolic rules averaged 44.4 bytes, the neural payload 53.87 KiB. These measurements describe the tested implementations and exclude container overhead.

U001 establishes that the learner can discover an exception and install it in weights. Its cost comparison favors keeping the accepted rule in symbolic form on this workload. The next question is whether a learned correction can change what an agent actually accomplishes.

> U001 used 20,000 paired percentile bootstrap draws over whole lifetimes. Intervals condition on the generator, task order and cost environment. The original replay covered 9,504 task records and 2,835,731 noisy calls. It was an internal implementation check.

---

# 4   Surpassing a fallible teacher

U002 replaced the binary switches with three games. Could a student who lost teacher access force more wins than its demonstrator?

## 4.1   What information the learner received

White plays king and rook against a lone king on a 5 × 5 board. Rook capture, stalemate and indefinite evasion count as failure to force mate. In three-pile Nim a move reduces one pile. In two-pile Wythoff a move can also reduce both piles equally. The last move wins. Piles are capped at 11 and 28 respectively.

Each game used 24 seeds. Board symmetries or pile permutations defined classes. We withheld 12% of nonterminal first-player classes from demonstrations and training queries. Those positions could appear as successors, so the learner might know how to continue from them.

The teacher chose a fastest win where possible. With probability 0.10 per class we substituted a uniformly random legal move, possibly the same one. We froze that policy. The learner saw one action at 20% of eligible first-player roots and kept the examples.

| Game | Demonstrations | Rows opened | Mean successors exposed |
|---|---|---|---|
| King and rook | 157 | 1,888 | 12,541 |
| Nim | 64 | 614 | 8,616 |
| Wythoff | 76 | 734 | 26,086 |

> Table 3. The final learner could reset to either side and open 90% of eligible nonterminal rows, including demonstrations. Each row revealed all legal successors and immediate terminal outcomes. Equal row counts need not imply equal computation.

The learner received a larger interaction budget than the frozen teacher, who never updated. This comparison tests whether environmental verification can overcome teacher error. It cannot establish equal-budget efficiency.

## 4.2   From observations to verified routes

The learner interleaved disagreement probes and exploratory play. It could establish a win through one winning move on its turn but had to cover every legal reply on the opponent’s turn. Unresolved rows provided no proof. Two ensembles of 12 randomized trees of depth at most ten ranked successor positions from imitation and resolved outcomes. ReLU networks encoded tree paths and exact state matches. Proofs took priority. At play, every policy saw legal moves and immediate terminal outcomes. The evaluator froze all learning and search.

Starting with terminal wins, add learner positions when the prescribed move enters the winning set and opponent positions when every reply does. Iterate to convergence. Allowing any winning learner move gives the objectively winnable set. Score each policy on its winnable held-out starts, averaging by seed and then equally by game.

---

## 4.3   The overall gain and its controls

| Forced wins (%) | Chess | Nim | Wythoff | Mean |
|---|---|---|---|---|
| Initial policy | 5.80 | 4.07 | 14.65 | 8.17 |
| Demonstrator | 43.81 | 28.77 | 36.75 | 36.44 |
| Frozen imitation | 15.81 | 76.32 | 97.39 | 63.17 |
| Final learner | 98.40 | 71.69 | 85.62 | 85.24 |
| Targeted exploration without teacher | 97.66 | 31.41 | 34.06 | 54.38 |
| Demonstrations and uniform exploration | 89.02 | 70.09 | 82.45 | 80.52 |
| Uniform exploration without teacher | 84.66 | 23.34 | 24.32 | 44.11 |
| Proofs alone on final evidence | 96.26 | 21.85 | 35.06 | 51.06 |
| Trees alone on final evidence | 46.85 | 71.29 | 85.04 | 67.73 |

> Table 4. Primary study. These are guarantees against all defenses, not head-to-head games. Percentages average seed-level fractions. Differences use unrounded values.

| Prespecified contrast | Difference (points) | Paired 99% interval |
|---|---|---|
| Teacher over initial | +28.27 | +23.33 to +33.17 |
| Final over imitation | +22.06 | +17.24 to +26.20 |
| Final over teacher | +48.80 | +41.61 to +55.45 |
| Final over teacher-free targeted exploration | +30.86 | +25.17 to +36.50 |
| Final over demonstrations with uniform collection | +4.72 | −2.17 to +11.44 |

> Table 5. Original intervals from 20,000 paired seed bootstrap draws. The first three lower bounds had to exceed zero, the mean teacher margin had to reach five points and every game needed a positive mean teacher margin. All conditions held. The separate targeting test failed.

At 35%, 60% and 90% coverage the mean score was 51.82%, 69.65% and 85.24%. The first checkpoint fell below imitation. The final learner beat the teacher on all 24 seed averages. Neither observation establishes monotonic improvement or accelerating learning.

That final advantage could come from imitating useful actions, discovering new routes, or storing positions whose outcomes have been proved. The component comparisons in Table 4 point in different directions. On the chessboard, proofs alone nearly solved the task. In both heap games, imitation already exceeded the final policy.

---

## 4.4   A slower route can still force a win

The teacher chose a fastest winning first move on 91.63% of held-out chess starts. The learner did so on 71.34%. Across 2,568 seed–start pairs, the teacher nevertheless forced only 1,125 wins against the learner’s 2,527. These are different objectives. A slower move can preserve a win. A later error can surrender it entirely.

![Illustrative held-out chess position](U002_Position.png)

> Figure 1. Selected position, seed 5, class 134. White has Ka1 (king on a1) and Re3, with the black king on d4. The teacher’s Re4 permits immediate capture. The learner’s Re1 forces mate in at most 25 plies. The fastest route takes 15. Neither imitation nor teacher-free exploration secured this example.

## 4.5   A teacher without injected mistakes

The primary construction permits an opponent to exploit isolated random errors. After seeing the results we ran 24 fresh seeds per game. This teacher learned optimal moves from 40% of eligible first-player roots using the same feature family as imitation. Its errors arose from model fitting.

| Follow-up forced wins (%) | Chess | Nim | Wythoff | Mean |
|---|---|---|---|---|
| Trained demonstrator | 24.53 | 99.48 | 99.59 | 74.54 |
| Imitation | 14.60 | 92.89 | 98.28 | 68.59 |
| Final learner | 99.84 | 84.79 | 83.24 | 89.29 |
| Without explicit disagreement probes | 99.81 | 82.21 | 83.75 | 88.59 |

> Table 6. The new teacher was weaker in chess and stronger in both heap games. The learner beat it only in chess. Removing explicit probes retained policy-guided exploration. Their mean contribution was 0.70 points (descriptive 99% interval −2.45 to +4.16).

Averaging across games would obscure the reversal in the two heap games. In Wythoff the trained teacher forced wins from 197 seed–start pairs the learner missed. The learner won none that this teacher missed.

---

## 4.6   Did the two learning stages help each other?

The overall learner beat both imitation and teacher-free exploration. That comparison invites an inference that demonstrations gave exploration a better starting point in each game. We tested this interpretation after the original studies using the saved seed-level records.

![Per-game differences between the final learner and two controls](contrasts.png)

> Figure 2. Final policy minus each control in percentage points. Horizontal lines show descriptive 99% paired percentile intervals from 20,000 seed resamples per study. Positive values favor the final policy. The two comparisons account for different stages and are not additive.

In the primary chess study, exploration added 82.59 points over imitation. Demonstrations added only 0.74 points relative to teacher-free exploration (−0.04 to +1.95). In Nim and Wythoff, demonstrations contributed 40.28 and 51.55 points respectively, while the final policy trailed imitation by 4.62 and 11.78 points. The trained-teacher follow-up reproduced the direction of all six differences. In neither study did any game have positive lower bounds on both comparisons.

## 4.7   An exploratory interaction estimate

The primary design also crossed demonstrator access with targeted versus uniform acquisition. Targeting added 4.72 points with demonstrations and 10.27 points without them. The paired difference of those effects was −5.56 points (99% interval −13.88 to +2.16). Thus we found no clear positive interaction on the percentage-point scale. Ceiling effects can limit improvement in a nearly solved game.

This contrast addresses the choice of collection strategy. It cannot tell us whether all additional interaction is useful. Frozen imitation spends less on exploration, and the final learner changes both its evidence and its decision rule.

The result limits the Carlsen analogy. One game supplied most of the benefit of continued investigation, while other games supplied most of the benefit of seeing a teacher. A learner that reliably combines both advantages within the same game remains to be demonstrated.

---

## 4.8   Taking the policy to a larger board

The larger tests allowed no further learning, demonstrations or lookup by training-state identity. Chess used a 6 × 6 board. Heap starts required at least one pile above the old limit, with new caps of 16 and 40. The initial study generated a fresh teacher by the same procedure at each larger size.

| Larger environments (%) | Chess | Nim | Wythoff | Mean |
|---|---|---|---|---|
| Teacher at new size | 28.57 | 9.12 | 16.74 | 18.14 |
| Frozen imitation | 7.69 | 44.12 | 74.99 | 42.27 |
| Final learner | 12.49 | 42.56 | 62.38 | 39.15 |

> Table 7. The final learner trailed imitation by 3.12 points (99% interval −7.21 to +0.54). The follow-up transferred the same trained teacher directly. It scored 56.80%, imitation 47.94% and the final learner 42.53%.

Chess performance fell from 98.40% to 12.49%. Changing the board and disabling exact memory occurred together. On the original board, removing the proof bank while retaining the trees reduced performance to 46.85%. That comparison demonstrates substantial dependence on stored solutions, but it cannot allocate the entire transfer loss between memory and geometry.

# 5   Learning how to investigate

A student may lose the use of a familiar opening but retain the habit of testing a forcing reply. To measure that possibility we now allow new observations and charge for each one. We ask how quickly the learner can solve the next task after its previous answers have been erased.

## 5.1   A fixed standard of competence

Picture a building with numbered rooms, three switches per room and one exit. Each switch sends the investigator to a destination that may be the same room. The investigator can reset to any room and pay for one switch trial. To finish, it must give someone in every room a guaranteed route to the exit using only observed moves. We then discard the map and move the investigator to a new building.

Let Q(T, m) count the probes to solve task T after m practice worlds. A task with n states requires at least n − 1 observed actions, one per non-goal state. Define C(m) as the mean of Q(T, m)/(n − 1) across the same targets, weighting each family equally. The relative saving from a to b prior worlds is

= S(a, b) = 1 − C(b) / C(a)                                                        (4)

Positive savings mean fewer probes to a complete solution. Failed probes and diagnostic observations count. Training is priced separately. We compare early and late checkpoints because an early improvement alone can give a favorable overall slope.

---

## 5.2   One learned preference across worlds (L000)

In 48 streams the learner practiced on 256 maps drawn from shortcut rings, trees with blocked moves, unions of random matchings and cycles with two random permutations. Each world received scrambled state and action names. The planner probed unsolved states until every state had a verified path.

Ridge regression with penalty 50 ranked moves from 12 features including incoming edges, reversals and blocked moves. Between worlds, only regression statistics survived. We assigned utility 1 for reaching a solved state, 0 for closing a cycle through the origin and 0.45 otherwise. Evaluation counted all probes.

Six frozen rankings faced eight instances per family per stream. Tests used three-disk Hanoi, adjacent swaps of four tokens and binary shift registers with a reversal action. We scored random directed graphs separately. Goals were reachable. Relabelings may share the same underlying graph.

After 256 practice worlds the learner saved 9.67% against reset (99% paired interval 8.27% to 11.11%). It improved in 47 of 48 streams. Shuffling utility labels within each practice world while keeping the purchased observations reduced the benefit. The learned ranking saved 3.95% against this control (2.01% to 5.96%).

Static Return favors moves that could undo a known step from a solved state. It beat the learned ranking in every stream. The learner used 13.68% more probes than Static Return, and on random graphs it used 8.69% more than reset.

The first practice world worsened performance. Despite a negative overall slope, the saving from four to 256 worlds was just 0.90% (99% interval −3.63% to +5.13%). Continued improvement failed the prespecified test.

![One learned ranking across environments](Learning_Gate000.png)

> Figure 3. Left, mean normalized cost over three structured families with one standard error over 48 streams. The dashed line is Static Return. Right, separate families in the exploratory extension on 48 fresh streams. The previous map is erased before every new task.

---

## 5.3   When the average stops moving

| Fresh streams, 16 to 1,024 worlds | Saving | Descriptive 99% interval |
|---|---|---|
| Hanoi | −5.22% | −9.15 to −1.91% |
| Token swaps | −7.49% | −13.25 to −2.87% |
| Shift registers | +10.36% | +6.76 to +13.88% |
| Equal-family mean | +0.12% | −3.64 to +3.34% |

> Table 8. Savings compare mean normalized costs at the two checkpoints. The combined percentage is a ratio of means. Negative entries mean more probes were needed.

A disk move can be undone. A register shift can discard a bit. Could a short experiment distinguish these situations before the agent chooses how to explore?

## 5.4   Six moves to choose a method (L001)

We retained the route criterion and changed the object of learning. Instead of updating one preference over moves, the agent learned to predict the cost of three ways to acquire a map.

| Strategy | How it ranks untried actions |
|---|---|
| Return | Favors moves likely to undo a step from a solved state |
| Spread | Prefers states with fewer previous probes |
| Avoid loops | Penalizes actions observed to leave the state unchanged |

> Table 9. The strategies are supplied. After the first six paid moves the learner commits to one method and keeps the observed edges.

We added two generators with random or concentrated extra destinations on a directed cycle. Each of 48 new streams contained 1,024 maps. We assigned one strategy at random per map. The agent observed its cost alone, without a label naming the best strategy.

The diagnostic selector tried three out-and-back pairs. It repeated the first action from its destination if eligible, otherwise falling back to coverage. Eight counts described self-loops, repeated destinations, prior starts revisited, entries to solved states, attempted and successful reversals, and reverse edges with matching or arbitrary actions.

A 32-tree regression forest predicted total normalized cost from these counts and the strategy code. Diagnostic selector E chose the lowest prediction. Passive selector D learned from six ordinary coverage probes. Their comparison includes the effects of different openings during both training and evaluation.

The earlier panel used fresh instances of the L000 puzzles. Four withheld generators formed the new panel. They reverse a token prefix, reflect states modulo the map size, move on a directed grid with a reset, or double a state modulo the map size with bit and reset options. Each stream supplied 12 instances per family. Random graphs remained a separate stress test. The selector saw neither the family name nor the target size. Counterfactual costs were computed only for evaluation.

---

## 5.5   How much did the observations change the choice?

Reassigning choices within stream and panel preserves strategy frequencies while breaking their association with the observed world.

![Diagnostic selection and allocation](Learning_Gate001.png)

> Figure 4. Left, mean probes per non-goal state over 48 streams. Right, strategy choices on 576 tasks per family.

| Normalized probes | Earlier | New | Random |
|---|---|---|---|
| A · Reset | 1.912 | 1.817 | 1.732 |
| B · Single ranking, retrained | 1.746 | 1.763 | 1.841 |
| C · Fixed Return/Spread | 1.564 | 1.560 | 1.559 |
| D · Passive learned choice | 1.763 | 1.713 | 1.621 |
| E · Diagnostic learned choice | 1.534 | 1.428 | 1.593 |
| E choices reassigned | 1.661 | 1.660 | 1.593 |
| H · Immediate Adaptive | 1.475 | 1.482 | 1.574 |
| K · Cheapest constant after diagnosis | 1.583 | 1.644 | 1.559 |
| Hindsight best after six probes | 1.463 | 1.352 | 1.347 |

> Table 10. K is the cheapest constant after six probes. Return won on Earlier, Avoid loops on New and Spread on Random. Hindsight uses offline outcomes to pick a winner per task.

Fixed Return/Spread (C) uses Return after two or more successful reversals, else Spread. Immediate Adaptive (H) starts with Return. After at least two comparable same-action pairs, H uses Spread when fewer than half reverse.

= H − E = (K − E) − (K − H)                                                    (5)

Rounded to three decimals, the net saving is 0.049 − 0.108 = −0.059 on Earlier and 0.217 − 0.162 = +0.055 on New. K − H includes differences in opening and strategy. It cannot isolate the price of diagnosis.

---

## 5.6   Matching strategies and recovering their cost

The accounting in equation (5) is descriptive. The opening can itself reveal useful routes. The reassignment control instead keeps the opening fixed and averages over every permutation of the learned choices.

E tied for the cheapest of its three options on 77.31% of earlier tasks and 77.69% of new tasks. It beat every constant choice after the same six probes, the strategy with lowest mean practice cost and the reassigned control on both panels. Passive selection failed that test. On random graphs, E’s advantage over reassignment was 0.002% (99% interval −0.75% to +0.71%).

| E’s saving over each alternative | Earlier, 99% interval | New, 99% interval |
|---|---|---|
| Reassigned choices | 7.66% [6.88, 8.40] | 13.98% [13.25, 14.70] |
| K · Cheapest constant after diagnosis | 3.11% [2.10, 4.10] | 13.17% [12.57, 13.74] |
| C · Fixed Return/Spread | 1.89% [1.04, 2.73] | 8.51% [7.43, 9.57] |
| D · Passive selection | 13.00% [11.91, 14.06] | 16.66% [15.36, 17.93] |
| H · Immediate Adaptive | −3.98% [−5.06, −2.91] | 3.68% [2.31, 5.01] |

> Table 11. The practical criterion required a positive lower bound against A, B, C, all three immediate strategies and H, plus at least 3% mean savings over the best of those controls in each panel. Only the new panel cleared that requirement.

## 5.7   Does the improvement persist?

The primary study required positive lower bounds for improvement from 16 to 1,024 and from 256 to 1,024 practice worlds on both panels. It passed, with the last comparison on the earlier puzzles only 0.0015 percentage points above zero at the lower bound. We repeated the study on 48 fresh streams with new sampling, assignment, model and bootstrap seeds.

| Saving at 1,024 practice worlds | Earlier, 99% interval | New, 99% interval |
|---|---|---|
| Primary vs 16 | 11.37% [8.98, 13.53] | 14.82% [13.26, 16.33] |
| Primary vs 256 | 0.86% [0.002, 1.71] | 1.02% [0.23, 1.95] |
| Repeat vs 16 | 13.00% [10.65, 14.95] | 14.45% [13.19, 15.79] |
| Repeat vs 256 | 0.87% [−0.14, 2.08] | 0.82% [0.10, 1.84] |
| Combined vs 256 | 0.86% [0.21, 1.59] | 0.92% [0.37, 1.57] |

> Table 12. Combining streams is exploratory. The fresh earlier panel missed the late criterion despite a similar estimate. The evidence is consistent with small late improvements. A declining cost curve does not establish acceleration.

The repeat missed the late threshold on earlier puzzles. The evidence for matching strategies to tasks is stronger than the evidence for continued improvement.

---

# 6   Synthesis, economics and limits

## 6.1   Discovery and deployment are separate decisions

Two comparisons bring the studies together. In the noisy switch task we know the learned symbolic rule exactly. On the navigation tasks we can see only the forest’s behavior. Could a small rule reproduce much of that behavior on new instances?

After examining the primary choices, we wrote a rule that changed the fallback used by Fixed Return/Spread. We froze it before the repeat. We call it Distilled Return/Avoid-Loops.

**If at least two paired moves successfully reverse, choose Return. Otherwise choose Avoid loops.**

On the fresh streams this rule agreed with E on 88.54% of earlier tasks and 94.66% of new tasks. E spent 0.83% more probes on the earlier panel (99% interval 0.26% to 1.42%) and 0.78% more on the new one (0.42% to 1.15%). Its advantage over reassigned choices persisted at 7.50% and 13.77%, respectively.

The two studies provide different kinds of evidence. In U001 the symbolic and neural implementations agreed on the same evidence, with neural deployment taking about 7.7 times as long. In L001 the forest and the short rule sometimes disagreed. The rule used about 0.8% fewer probes on both structured panels. That result measures interaction cost, not wall-clock speed. A human proposed the rule. The forest neither stated it nor proved it equivalent.

The practical lesson is to separate the work of finding or certifying a rule from the work of executing it. A costly learner can reveal a useful regularity even when a simpler implementation is preferable. U001 gives no reason to credit the compiler with discovering the rule. L001 gives no estimate of how long a human would have needed to propose the shortcut unaided.

## 6.2   When is reuse worth attempting?

Let p be the probability of a match, S the saving on a hit after verification and M the extra cost of an unsuccessful attempt including fallback. With stable conditional costs, expected savings per attempt are

= pS − (1 − p)M                    Break-even probability = M / (S + M)

The projection study’s measured costs implied a 2.28% break-even recurrence rate and 1.74% overhead on new geometries. Those numbers belong to a noiseless query setting. In U001 the four-entry bank paid to test many near matches under noise. Its 1.96% saving is a different estimate under different costs.

---

## 6.3   How many future tasks would repay training?

Training E consumed about 43,247 probes per stream. On the four new puzzle families it spent 33.50 raw probes per task versus 34.85 for Immediate Adaptive (H). If training were dedicated to this purpose and the difference persisted, recovering the investment would require about 31,900 comparable future tasks. On the earlier families E used 36.95 probes against 35.56, leaving no positive payback against H.

Training might instead consist of work the system must already complete. Then the relevant charge is the extra cost of learning during that work, relative to an alternative that also solves those tasks. The estimates above exclude compute costs and cannot determine that incremental price. U001 shows why those charges matter when observations are inexpensive.

In the repeat, Distilled Return/Avoid-Loops cost less than E on both structured panels. At those rates the forest cannot recover its cost against that substitute.

## 6.4   Relation to prior work

Angluin formalized learning through queries [1]. Seung, Opper and Sompolinsky used disagreement to choose examples [2]. In the matched-history study, every model built on the old representation must agree on a matched pair. Competing extensions can disagree about which pair will reveal the shared omission. The choice of experimental contrast and the statistical test applied to its outcome can be evaluated separately.

Towell and Shavlik encoded prior knowledge in neural networks [3]. Our compilation experiments emphasize faithful finite execution and a comparison with symbolic storage. Ross and colleagues examined sequential dependence in imitation [4]. Hester and colleagues combined demonstrations with later experience [5]. Silver and colleagues demonstrated self-play in full games [6]. U002 uses much smaller systems to separate teacher access, environmental evidence and stored proofs.

Rice framed algorithm selection as a problem of mapping features of an instance to a suitable algorithm [7]. Konyushkova and colleagues learned to predict the benefit of acquiring an example [8]. Liu and colleagues separated exploration from exploitation in meta-reinforcement learning [9]. The relevant precedent for L001 combines these questions. Which features are worth acquiring before selecting a method, and how much of the apparent advantage survives when the learner pays for them?

## 6.5   What the experiments cannot establish

The studies use separate systems. No agent carried learned weights from the switch task into chess or from chess into navigation. We supplied the feature languages, repertoire and principal diagnostic procedures. Choosing an effective strategy within that repertoire demonstrates conditional selection. It leaves strategy invention open.

The games give the learner more opportunities to explore than the teacher. The map experiments supply state identifiers, unrestricted resets and deterministic replies. A verified path need not be short. Different generators can share useful structure. Fresh seeds test sensitivity to sampling within one implementation. They do not support generalization to all domains or external replication.

---

# 7   Conclusion and decisive next tests

## 7.1   Can imitation and exploration help in the same game?

Select a game in which neither stage approaches the ceiling in separate pilot runs. Reserve disjoint positions and a larger board before fitting. Cross demonstration access with independent investigation in a two-by-two design, keeping the learner, memory allowance and total information budget fixed. Allocate two blocks of equal size. Replace withheld demonstrations with an equal number of ordinary transition observations, and replace directed investigation with uniform observations from the same legal pool. Charge every label, reset and successor under a published price schedule. Give a retrainable teacher the same total budget.

Let V be the forced-win fraction and let the two indices mark demonstration and directed investigation. Require the combined arm to beat each single-stage arm and the updated teacher on the same game. Require a positive interaction V₁₁ − V₁₀ − V₀₁ + V₀₀ as well. Predefine a meaningful margin and paired lower confidence bounds. Report performance separately with exact memory disabled. If only the pooled average improves, the proposed within-game synergy fails.

## 7.2   Can the learner construct an investigative method?

Allow one agent to compose and revise short probe procedures from state comparisons, actions, counters and branches. Give controls the original three methods, the hand-written rules and a matched search over randomly generated procedures. Charge synthesis, validation, discarded trials and use. Before evaluation, freeze each procedure and reserve whole generators with new transition rules.

Require a lower total cost at equal route completion than every control on both held-out panels. Verify that at least one generated action sequence differs from every supplied method on a reachable history. Remove the new procedure and require the advantage to shrink. Failure of either check would leave selection or extra search as an adequate explanation.

## 7.3   What survives

Return to the student studying Magnus Carlsen. A stored move can settle one position. A learned question can change how the student approaches the next one. The value of that question becomes visible when familiar answers disappear and each new observation costs something.

We found that independent evidence can carry a learner past a fallible teacher, and that experience can teach it which method to try in an unfamiliar world. In the switch study, the same rule ran faster in symbolic form. In navigation, the forest helped us identify a two-branch rule that used fewer probes on fresh tasks. Together they suggest a design principle. Invest in the machinery needed to discover and check a rule, then test whether a simpler form can deliver the same competence at lower cost.

---

# Appendix A   Development evidence

The earlier studies informed the main comparisons. They share software, players or tasks and do not supply independent replications. The table groups results by the question that motivated the next experiment. The accompanying records retain the original gate decisions, including failures.

| Study range | Question | Representative finding |
|---|---|---|
| G000–002 | Behavioral equivalence | 15/18 visible rules preserved initially |
| G003 | Coordinate alignment | 98.81% aligned accuracy vs 70% mixed |
| G004–R7 | History-guided queries | 17.07% fewer queries overall in R7 |
| G005–R8 | Sequential discovery | R8 saved 29.39% with joint acquisition |
| G005-R9–R14 | Selection and repair | R14 saved 2.38% vs a stronger fixed margin |
| G005-R15 | Differential reuse | 33.23% saved locally, 8.46% extra overall |
| W001–002 | Representation choice | First passing rule also solved 144/144 |
| W003–005 | Missing exceptions | Expanded grammar repaired 272/288 shifts |
| W006–007 | Retention | 33.5% fewer observations vs reset on related tasks |
| W008–009 | Collection strategy | Uniform play also solved the small endgame |
| W011–014 | Cycles and corrections | Move ordering failed to preserve every win |
| W015–018 | Verified routes | Archived wins could become slower |
| W019–021 | Hidden penalties | Directed play exposed 384/384 check penalties |
| W022–025 | Matching histories | W025 recovered 530/576 three-event laws |
| W026–027 | Stopping decisions | Directed search recovered 700/960 higher orders |
| W028–030 | Trusting a forecast | W030 trailed a two-sided test, 29.29% vs 30.78% |

> Table A1. G denotes Geometric Rule Theory and W denotes weight space programming. G003 used balanced accuracy. The four main anchors are discussed in Part 2. Gate identifiers index the accompanying research records.

## Statistical reporting

The gates use different estimands and sampling units. U001 resamples whole lifetimes, U002 resamples paired seeds and L000–001 resample whole training streams. Primary intervals in these studies use 20,000 percentile bootstrap draws. L001’s pooled sensitivity analysis and the additional two-choice comparison use 100,000. All L-series savings compare means before rounding. The intervals condition on the given task generators. There is no claim of simultaneous coverage over this research program.

The initial geometric program included 34 archived gates or revisions. Four met every frozen criterion. Development results were selected for their relevance to the later designs. We make no joint significance claim across this sequence.

---

# References

[1] Angluin, D. (1988). Queries and concept learning. Machine Learning, 2, 319–342. doi.org/10.1023/A:1022821128753

[2] Seung, H. S., Opper, M., and Sompolinsky, H. (1992). Query by committee. Proceedings of the Fifth Annual Workshop on Computational Learning Theory, 287–294. doi.org/10.1145/130385.130417

[3] Towell, G. G., and Shavlik, J. W. (1994). Knowledge-based artificial neural networks. Artificial Intelligence, 70, 119–165. doi.org/10.1016/0004-3702(94)90105-8

[4] Ross, S., Gordon, G., and Bagnell, D. (2011). A reduction of imitation learning and structured prediction to no-regret online learning. Proceedings of AISTATS, PMLR 15, 627–635. proceedings.mlr.press/v15/ross11a.html

[5] Hester, T., et al. (2018). Deep Q-learning from demonstrations. Proceedings of the AAAI Conference on Artificial Intelligence, 32(1). doi.org/10.1609/aaai.v32i1.11757

[6] Silver, D., et al. (2018). A general reinforcement learning algorithm that masters chess, shogi, and Go through self-play. Science, 362, 1140–1144. doi.org/10.1126/science.aar6404

[7] Rice, J. R. (1976). The algorithm selection problem. Advances in Computers, 15, 65–118. doi.org/10.1016/S0065-2458(08)60520-3

[8] Konyushkova, K., Sznitman, R., and Fua, P. (2017). Learning active learning from data. Advances in Neural Information Processing Systems, 30. proceedings.neurips.cc/paper/2017/hash/8ca8da41fe1ebc8d3ca31dc14f5fc56c-Abstract.html

[9] Liu, E. Z., Raghunathan, A., Liang, P., and Finn, C. (2021). Decoupling exploration and exploitation for meta-reinforcement learning without sacrifices. Proceedings of ICML, PMLR 139, 6925–6935. proceedings.mlr.press/v139/liu21s.html

# Data, Code, and Reproducibility

The companion archive What_Survives_the_Task_Bundle.zip contains the editable paper, figures, study reports, source records and scripts for the quantitative checks. Its README maps the tables to the underlying records. The included SHA-256 manifest allows readers to check the extracted files before recomputing results. The archive accompanies this manuscript. No public repository or DOI is claimed.

The bundle includes the geometric manuscript with Proposition 6 and its evidence summaries, the three focal weight programming packages, both unification packages and both navigation studies. Earlier supporting studies are documented through historical reports. The synthesis checks saved outcomes and does not claim a fresh rerun of every historical experiment.

Protocols were recorded locally. The interaction analysis, combined-stream intervals and accounting in equation (5) are exploratory. AI assistance supported code, analysis and writing. Author approval and public redistribution permissions remain unconfirmed.
