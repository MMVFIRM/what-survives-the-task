# Gate 013 | Does preserving move order preserve a winning strategy?

**The primary hypothesis failed.** The targeted two-ply player forced mate from 23.38% of center starts and 3.33% of ring starts. Continued value regression reached 28.67% and 2.90%. Targeting needed at least 10% forced wins and a positive lower paired confidence endpoint over regression in each test. It also missed the separate requirements for superiority over plain and shuffled ranking and for retaining half of teacher performance.

The most useful result came from explicit memory. With 1,024 corrections the original two-ply player went from 8.93% to 65.04% in the center, while the ring went from 3.91% to 4.74%. No correction could apply at a withheld start. The first move stayed identical. All additional wins therefore depended on decisions made later, after entering familiar territory.

![Gate 013 forced wins by split and seed](Gate013_Transfer.png)

## Primary evidence

| Player | Center forced wins | Ring forced wins | Training top choice, center | Training top choice, ring |
|---|---:|---:|---:|---:|
| Gate 011 deep teacher | 95.92% | 57.09% | — | — |
| Gate 012 uniform student | 8.93% | 3.91% | 88.49% | 89.45% |
| Continued squared error fit | 28.67% | 2.90% | 93.29% | 94.01% |
| Pairwise ranking | 25.20% | 3.24% | 99.14% | 99.36% |
| Shuffled priorities | 28.65% | 3.54% | 98.93% | 99.27% |
| Targeted ranking | 23.38% | 3.33% | 98.71% | 99.02% |
| Explicit corrections | 65.04% | 4.74% | 93.46% | 95.62% |

Top choice accepts any tied best action under the restricted training teacher. On withheld starts, plain ranking chose a top move of the unrestricted teacher only 44.97% of the time in the center and 38.86% on the ring. The high training percentages do not carry over. The teacher and boundary rules also differ between training and testing.

| Paired difference in percentage points, 95% interval | Center | Ring |
|---|---:|---:|
| Targeted minus regression | −5.29 [−18.18, +7.37] | +0.43 [+0.05, +0.80] |
| Targeted minus plain ranking | −1.83 [−6.22, +2.42] | +0.09 [−0.54, +0.74] |
| Memory minus original student | +56.11 [+47.42, +64.40] | +0.83 [+0.24, +1.75] |

The intervals use 20,000 paired bootstrap resamples of 12 seeds in each split. The same board and positions recur across seeds. These descriptive intervals have no adjustment for multiple tests. The center memory effect ranged from 41.13% to 100% in absolute win rate. The ring median was 3.67%.

## Which corrections mattered?

The following controls were run after the primary results. Random selection samples strict teacher disagreements, with five draws per seed. The gap is the restricted teacher's score difference between its best move and the original student's choice.

| Stored corrections | Center | Ring |
|---|---:|---:|
| 1,024 by priority | 65.04% | 4.74% |
| 1,024 by largest score gap | 65.07% | 4.73% |
| 1,024 random disagreements | 38.58% | 4.67% |
| Verified repairs alone | 60.91% | 4.77% |
| Same count by largest score gap | 60.16% | 4.66% |
| Same count chosen randomly | 20.18% | 4.24% |
| Remaining priority entries alone | 9.00% | 3.90% |

Verified repairs averaged 488.3 entries in the center experiment and 292 on the ring. On the center test they beat equal-count random memory by 40.73 points [31.71, 49.86]. Against largest gaps the difference was only 0.75 [−6.83, 9.99]. The result supports selecting consequential exceptions. It leaves the benefit of the specific verification procedure unresolved.

## What the experiment actually tests

White has king and rook against a lone king on an 8 by 8 board. Each center seed withholds the four central Black king squares and tests all 10,632 White starts there. The ring seeds withhold the entire inner 4 by 4, testing the outer ring of that region, 31,928 starts. The game can leave the region. A single defense allowing infinite evasion, stalemate or rook capture defeats the forced-win claim. There are no clocks or castling. These are reused Gate 012 splits.

Training starts from identical geometric ReLU features compiled from twelve trees. We reuse the restricted ten-ply teacher values on every allowed symmetry class. A boundary reply receives the original hybrid estimate of the parent, scaled to match the training target. Only the final linear weights change. Each numerical fit uses 60 full-batch Adam updates. Pairwise training compares a top teacher action with the student's strongest strictly lower-ranked alternative after minimizing over Black replies. Verified repairs receive the highest priority. The shuffled arm randomly reallocates the same weights. No test-region teacher values or perfect-play distances enter training.

A verified repair means the original restricted policy admits an in-region failure and one prescribed move followed by that policy proves mate against every reply without crossing the boundary. Two reachability calculations treat boundary exits pessimistically and optimistically to separate failures from unresolved positions. Verification applies to one repair in that restricted game. Symmetry, changed later choices and unrestricted play can change the outcome. We therefore score the completed player separately.

## Costs and checks

All students plan at most two plies. The explicit table adds 1,024 pairs of 32-bit codes, 8 KiB per player, to the original network. Mean network array sizes were 1.67 MB for center seeds and 1.49 MB for ring seeds. The ranking and regression players have equal inference architecture. Equal optimizer steps do not equal equal training time. Center whole-board evaluation and planning averaged 246 ms CPU for targeted ranking, 247 ms for regression and 250 ms for memory. Ring averages were 220, 218 and 221 ms. These are batched timings with weights loaded and geometry prepared. They exclude proof checking and do not establish single-move speed.

The original deep and uniform baselines matched Gate 012 in every seed. All 168 primary policy win masks agreed under forward fixed-point and reverse propagation checks. Python independently reproduced legal edges and terminal flags. Standalone sparse ReLU play matched 672 sampled actions including stored exceptions. The result applies to this finite endgame. We supplied the geometry, search procedure, loss and priority rules. The agent identified specific exceptions. It has yet to demonstrate a general chess invariant.

## Gate 014 proposal

Measure the smallest memory budget that sustains the center gain on fresh training seeds. Compare 32, 64, 128, 256, 512 and 1,024 corrections chosen by gap, verified repair and random disagreement. Then test whether one learned condition can replace multiple corrections on disjoint positions. Score the ring independently and include the number of trajectories that can avoid familiar territory forever.
