# Can a learner surpass its teacher?

**Unification Gate 002   /   Primary test passed. The stronger claim remains open.**

Imagine studying a stronger chess player, then losing access to their games. Could you use your own experiments to surpass them? A learner did so in a small chess endgame. The surprise was how well it played when it had never seen the teacher at all.

Across three games, the final learner forced wins from 85.24% of winnable held-out starts. Its fallible teacher scored 36.44%. Frozen imitation reached 63.17%. The learner beat the teacher in every game, yet only chess improved on imitation.

![Comparison across both studies](U002.png)

## Two different sources of improvement

In chess, removing the demonstrations cost just 0.74 percentage points. Removing the store of proven positions cost 51.55 points. In the heap games, learning from demonstrations mattered a great deal, but more exploration reduced average performance relative to imitation.

**No game clearly showed both that the demonstrations helped the final learner and that subsequent exploration improved on imitation. Pooling games obscured that distinction.**

> Scores are averages over symmetry classes of winnable starts, then seeds, then games with equal weight. A win requires success against every legal defense. These are separate comparisons against a common standard. The learner never played Magnus Carlsen or full chess.

---

# 1   Separating imitation from discovery

## How the teacher left

For each of 24 seeds per game, an exact solver supplied a fastest winning move where possible. On a 10% random draw per position class, a random legal move replaced the choice and could coincide with it. The resulting policy stayed fixed. The learner saw one action on 20% of eligible first-player starts, kept those examples and received no more teacher feedback.

We reserved 12% of nonterminal first-player classes before demonstrations. The learner could see a reserved position as a successor but could never open its move list in training. Rotations and reflections in chess and pile permutations in the heap games shared a class. At play, every policy could see legal moves and immediate terminal outcomes.

| Game | Training size | Larger test | Examples | Rows opened | Successors seen |
|---|---|---|---|---|---|
| King and rook vs king | 5 × 5 | 6 × 6 | 157 | 1,888 | 12,541 |
| Three-pile Nim | ≤11 | ≤16 | 64 | 614 | 8,616 |
| Wythoff | ≤28 | ≤40 | 76 | 734 | 26,086 |

> Rows include demonstrations. Successors are rounded means counting repeated destinations. Nim allows reducing one pile. Wythoff also allows taking equal amounts from both piles. Taking the last object wins. In chess, rook loss, stalemate and indefinite evasion all fail to secure a win.

## What the learner could do

It could reset to either side and inspect all successors of a chosen state. It combined disagreement probes with exploratory play. A proof of victory needs one winning action for the learner and coverage of every reply for the opponent. Proofs propagated only through opened rows. Unknown positions remained unresolved.

Two ensembles of 12 randomized trees each, depth capped at ten, scored positions after candidate moves using supplied features. One learned imitation, the other learned from resolved outcomes. A compiler encoded tree paths and exact state matches in ReLU weights. Proven outcomes took priority on the original board. Evaluation froze the policy without further search.

> These privileges exceed ordinary self-play. The implementation supplies symmetry, features, a proof procedure and arbitrary resets. The experiment tests their joint use. It cannot establish autonomous invention of those tools.

---

# 2   Which comparisons passed?

The final checkpoint used 90% of eligible rows. The average fell from 63.17% after imitation to 51.82% at 35% coverage, then rose to 69.65% at 60% and 85.24% at 90%. Learning was uneven even with extensive access.

| Forced wins (%) | Chess | Nim | Wythoff | Mean |
|---|---|---|---|---|
| Initial policy | 5.80 | 4.07 | 14.65 | 8.17 |
| Teacher | 43.81 | 28.77 | 36.75 | 36.44 |
| Frozen imitation | 15.81 | 76.32 | 97.39 | 63.17 |
| Final learner | 98.40 | 71.69 | 85.62 | 85.24 |
| Same learner without demonstrations | 97.66 | 31.41 | 34.06 | 54.38 |
| Demonstrations with uniform sampling | 89.02 | 70.09 | 82.45 | 80.52 |
| Uniform sampling alone | 84.66 | 23.34 | 24.32 | 44.11 |
| Uniform with extra rows for omitted examples | 99.42 | 42.80 | 55.86 | 66.03 |
| Proofs alone on final evidence | 96.26 | 21.85 | 35.06 | 51.06 |
| Trees alone on final evidence | 46.85 | 71.29 | 85.04 | 67.73 |

## Five comparisons fixed before the primary run

| Difference in percentage points | Estimate | 99% interval | Positive seeds |
|---|---|---|---|
| Teacher over initial | +28.27 | +23.33 to +33.17 | 24 / 24 |
| Final over imitation | +22.06 | +17.24 to +26.20 | 24 / 24 |
| Final over teacher | +48.80 | +41.61 to +55.45 | 24 / 24 |
| Final over teacher-free exploration | +30.86 | +25.17 to +36.50 | 24 / 24 |
| Final over uniform with demonstrations | +4.72 | −2.17 to +11.44 | 15 / 24 |

The first three lower bounds exceeded zero, the teacher margin exceeded five points and every game had a positive mean margin. Demonstrations helped overall. Targeted collection did not reliably beat uniform collection.

> Each interval uses 20,000 paired bootstrap draws over seed averages conditional on these games. Rows were matched across standard exploration arms. Successor counts and compute could differ. Protocol hashes are local records without independent timestamping.

---

# 3   What happens with a trained teacher?

The primary teacher could blunder at any point. A single such error can ruin an otherwise strong policy against perfect defense. After seeing the primary results, we fixed a second protocol and used 24 fresh seeds per game. This teacher learned from optimal moves on 40% of eligible first-player roots. Its errors arose from fitting the model. No moves were randomly replaced.

| Forced wins (%) | Chess | Nim | Wythoff | Mean |
|---|---|---|---|---|
| Trained teacher | 24.53 | 99.48 | 99.59 | 74.54 |
| Frozen imitation | 14.60 | 92.89 | 98.28 | 68.59 |
| Final learner | 99.84 | 84.79 | 83.24 | 89.29 |
| Teacher-free exploration | 98.83 | 40.62 | 30.44 | 56.63 |
| Without explicit disagreement probes | 99.80 | 82.21 | 83.75 | 88.59 |

The learner surpassed the new teacher only in chess, where this teacher was weaker. In Wythoff, the trained teacher forced wins from 197 starts that the learner missed. The learner won zero starts the teacher missed. Explicit challenges added 0.70 points overall, with a descriptive 99% interval from −2.45 to +4.16.

## Transfer to larger games

| Larger games, primary study (%) | Chess | Nim | Wythoff | Mean |
|---|---|---|---|---|
| Teacher generated at larger size | 28.57 | 9.12 | 16.74 | 18.14 |
| Frozen imitation | 7.69 | 44.12 | 74.99 | 42.27 |
| Final learner | 12.49 | 42.56 | 62.38 | 39.15 |

The larger chess board changed geometry and disabled exact state memory simultaneously. The experiment cannot separate those effects. Heap starts required a pile above the training cap. Final performance trailed imitation by 3.12 points overall (99% interval −7.21 to +0.54). Strong transfer failed.

> In the follow-up, the same trained teacher transferred directly and scored 56.80%. Imitation reached 47.94% and the final learner 42.53%. Neither study allowed learning on the larger games.

---

# 4   A move is different from a strategy

On the primary chess starts, the teacher chose an optimal first move 91.63% of the time. The final learner did so 71.34% of the time. Yet the learner forced 2,527 wins in 2,568 seed-position pairs, compared with 1,125 for the teacher. A slower route can still force mate. One exploitable mistake can erase a winning advantage.

![A held-out chess position](U002_Position.png)

> Selected illustration from seed 5, class 134. White has Ka1 and Re3 against Kd4. The fastest forced mate takes 15 plies. The learner guarantees mate within 25. Neither imitation nor teacher-free exploration secured this particular win.

## What the two unification gates support

Gate 001 recovered 474 of 480 supported functions exactly but saved only 1.96% of observations on recurring tasks. Gate 002 shows that a policy can exceed a fallible demonstrator after access ends. In both gates, a working compiled solution leaves open whether its complexity pays for itself.

**The defensible claim is that verified environmental evidence can improve a frozen policy in bounded domains. The value of demonstrations, active testing and stored proofs depends on the game.**

The independent audit checked 6,480 policy evaluations, 7,253,280 action legality checks and 365,910 proof records. Compiled outputs matched the quantized reference. These checks establish fidelity within the tested implementation. They do not measure a speed advantage or establish that compilation caused the improvement.

> The archive includes both protocols, code, per-seed records, diagnostics and audit outputs. Per-game comparisons, the selected example and the follow-up are explanatory analyses outside the five primary contrasts.
