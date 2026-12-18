# Gate 009 | Should the player and the scientist choose different moves?

**Yes for learning per move in this endgame. Use simple coverage as the default collector.** The Scientist improved the mean forced-win score by 21.02 percentage points over conventional self-play. Choosing the least visited successor class scored 2.36 points higher than the Scientist and was cheaper. The comparison does not establish that the Scientist’s extra proof-priority calculation helps.

![Checkpoint means by moves and CPU time](Gate009_Learning.png)

## Decision against the local design lock

| Test | Criterion | Observed | Decision |
|---|---|---|---|
| Separation | At least 5 points over self-play, positive lower paired interval | +21.02 points, 95% interval +16.88 to +25.50 | Pass |
| Extra value of the Scientist | At least 3 points over each exploration control, positive lower intervals | −2.36 versus coverage, interval −6.75 to +1.70 | Fail |
| Compute advantage | Highest mean score at matched CPU budgets | Scientist 32.52%, coverage 58.57% | Fail |

The Scientist beat self-play in all 16 paired runs. It beat random collection by 23.89 points (15.62 to 32.51) and disagreement by 19.07 points (11.29 to 26.70). It won six and lost ten against coverage. All intervals use 20,000 paired bootstrap resamples of complete seeds. They describe this generator and implementation, without adjustment for multiple comparisons.

## What changed from Gate 008

The board grew from 4×4 to 5×5. The game has 17,528 legal positions, 2,220 equivalence classes under rotations and reflections, 72 checkmates and 7,040 White-to-move starts. All 7,040 are theoretically winning. Black can escape from 2,160 nonterminal Black starts. The longest optimal mate takes 20 individual moves.

The player picks the shortest proved win as White and an unproved escape or the longest defense as Black. Each strategy collected moves for the same player. Self-play followed the latest player with 25% random exploration. Random collection used uniform actions. Three other collectors used 10% random exploration. Coverage chose the least visited successor class. Disagreement favored a split vote on provability among the current graph and three random 90% subsets, breaking ties by coverage. The Scientist preferred unvisited classes, then prioritized positions needed by unresolved parents, weighting Black parents by the inverse number of missing replies. Previously visited positions also gained priority for access to unvisited children. This is a supplied exploration heuristic. The learner did not invent the objective.

Agents played both colors, with paired potential starting sequences and 16 seeds, five strategies, eight blocks and 512 individual moves per block. Differing episode lengths led to different numbers of starts. Each strategy saw all legal successors at the current board but could expand only visited boards. Only reached checkmates seeded the proofs. The next snapshot assigned a winning distance if White had one proved move or Black had only proved replies. Distances were compiled into a 16-bit ReLU position map using the Gate 008 construction adapted for the larger board. The evaluation solver was separate and supplied no training labels.

## Learning per move

The primary score is the mean fraction of all winning White starts won against every legal defense, averaged equally across the eight checkpoints within each seed. It captures early progress. The final column is a single endpoint. A strategy with a strong finish can still learn slowly.

| Collector | Mean score | At 2,048 moves | At 4,096 moves | Reached 95% by 2,048 | Reached 95% by end |
|---|---:|---:|---:|---:|---:|
| Coverage | 71.52% | 99.09% | 100% | 15/16 | 16/16 |
| Scientist | 69.16% | 93.61% | 100% | 15/16 | 16/16 |
| Disagreement | 50.09% | 64.17% | 75.19% | 4/16 | 4/16 |
| Self-play | 48.14% | 33.88% | 97.61% | 0/16 | 13/16 |
| Random | 45.27% | 29.47% | 99.63% | 0/16 | 16/16 |

The median checkpoint reaching 95% among successful runs was 2,048 moves for both coverage and Scientist, and 3,584 for self-play and random. Three self-play runs remained below threshold. The 1,536-move difference cannot be treated as an uncensored average. The Scientist achieved the best final shortest-mate first-move accuracy (98.37% versus 97.39% for coverage) and preserved 99.95% of Black escapes versus 99.86% for coverage. These small endpoint differences were secondary measures.

## What did the extra exploration buy?

| Collector | Final classes visited / 2,220 | Mean total CPU ms | Matched CPU score | Matched legal-edge score | Matched distinct-edge score |
|---|---:|---:|---:|---:|---:|
| Coverage | 2,199 | 98.43 | 58.57% | 58.44% | 6.14% |
| Scientist | 2,210 | 126.41 | 32.52% | 55.45% | 4.32% |
| Disagreement | 1,503 | 85.78 | 30.65% | 40.59% | 7.39% |
| Self-play | 1,562 | 59.54 | 42.90% | 34.97% | 11.78% |
| Random | 1,720 | 52.36 | 50.87% | 31.65% | 7.75% |

Matched scores integrate the last completed snapshot from zero to the smallest final budget for that seed across all five arms. The initial player wins 47 of 7,040 starts. The mean caps were 50.49 CPU ms, 30,902 total exposed edges and 10,426 distinct canonical edges. These metrics differ from interpolating average checkpoint curves in the figure. Costs were charged for collection, backups, compilation and cache construction, excluding shared environment setup, file I/O and independent evaluation. Single-process CPU measurements are hardware specific. A repeat gave coverage 60.76% and Scientist 34.44% on matched CPU, preserving the conclusion.

The Scientist expanded many distinct edges quickly. When each new edge was charged as a separate scarce resource, its advantage disappeared. This comparison truncates exploration-heavy policies early, often before major proof gains. It supports a narrower interpretation: broader exposure per played move was valuable. There is no demonstrated advantage per distinct relationship acquired. The disagreement committee also consumed about 265,396 graph operations by the study’s backup counter versus 144,267 for coverage. That counter covers edge scans in propagation, not all computation.

## Follow-up on 16 fresh seeds

After scoring, a second experiment compared the first four checkpoints, through 2,048 moves. The Scientist averaged 41.37%. Removing only the unresolved-parent priority term and retaining its neighborhood-access and novelty logic gave 40.81%. The difference was +0.56 points, interval −5.69 to +6.43. Coverage averaged 42.44%. Self-play with the same 10% random-action rate averaged 11.96%. This addresses the unequal exploration rates in the primary run. It does not establish that no useful proof-priority policy exists.

## Scope and checks

One fifth of symmetry classes were reserved from starts, including 1,428 winning White positions. Play could still enter them. At the final Scientist checkpoint just 3.5 winning White positions on average belonged to classes never reached. Perfect conversion demonstrates finite-board solution coverage. Generalization to unfamiliar rules, larger boards or regulation chess remains open.

The two legal-move implementations agreed on every board. Each of 640 snapshots matched its graph proof and neural translation. A separate value-iteration replay verified all 640 proof maps. A reverse traversal independently reproduced all 80 final White attack scores. Frozen 60-ply games against generation zero supplement the exact evaluation, which permits indefinite defensive evasion. No previously forced White wins were lost at the checkpoints. Training reproduced the non-timing histories and stored weights byte for byte. The local design lock is not an external preregistration.

**Recommendation for Gate 010.** Test a domain where exhaustive coverage is unaffordable. Compare coverage and targeted exploration at equal unique-edge and CPU budgets, with a fixed unseen test distribution and explicit charge for resets. Measure whether the learner can identify which newly observed relationships improve decisions when most reachable states cannot be visited.
