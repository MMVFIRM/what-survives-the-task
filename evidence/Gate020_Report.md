# Gate 020 | When should the agent investigate?

**Pass on the locked aggregate criteria.** Across 2,304 trials, the agent investigated 748 of its 751 incorrect starting rules. It corrected 377 and damaged two correct ones. It also investigated 1,034 of the 1,553 correct starting rules. Its uncertainty was a sensitive but imprecise alarm. The measurable impact on deployed cost was small.

![Rule identification results](Gate020.png)

## Locked comparison

We reused 24 upstream players from the king-and-rook versus king series. For each we generated 1,024 familiar winning histories with the frozen White policy and random legal defense. All arms share the pool. The agent saw event counts and 24 noisy scores, then could buy up to 32 more. Each player faced six environments and 16 draws of the initial sample and noise per environment. Scores were 100 minus game cost plus independent normal noise with standard deviation two. The constant environment charged nothing. The others charged one per White move, optionally adding one for check, a diagonal king move or a turn with the defending king on an edge, or two for a rook move.

The agent starts with the most probable of 131 distinct linear rules from the Gate 019 model bank after merging algebraic aliases. An unknown intercept absorbs any constant. Likelihood uses the supplied noise level, with a log penalty of 0.6 per active coefficient. The next history maximizes variance of predicted scores across plausible rules. The agent stops at 97% leading probability, an information proxy below 0.004 nats or the cap. The proxy is half the natural logarithm of one plus variance divided by noise variance. A new rule requires 85% posterior support. The locked protocol set outcomes before acquisition. The implementation fixed the thresholds before fitting. Both are local records, without external registration.

| Strategy | Mean extra scores | Exact rules | Accuracy | Errors fixed | Correct rules broken |
|---|---:|---:|---:|---:|---:|
| Initial estimate | 0 | 1,553 | 67.40% | 0 | 0 |
| Matched random | 9.07 | 1,575 | 68.36% | 24 | 2 |
| Adaptive | 9.07 | 1,928 | 83.68% | 377 | 2 |
| Random, full budget | 32 | 1,762 | 76.48% | 213 | 4 |
| Targeted, full budget | 32 | 1,930 | 83.77% | 377 | 0 |

Matched random receives the same number of additional labels in each trial, determined by the adaptive arm. It controls where to sample. The two full-budget arms measure the consequence of stopping. The adaptive arm used 20,901 extra scores, 71.65% fewer than always spending 32. It stopped without purchase on 519 correct and three incorrect estimates. A separate calculation using just the purchased prefix reproduced all 2,304 deployment decisions. At a notional charge of 0.01 accuracy units per extra score, adaptive net accuracy was 74.61% versus 67.40% for no investigation. The stopping rule uses an uncertainty proxy. It does not optimize actual dollar cost, estimate CPU cost or discover the value of information from scratch.

## Pass criteria

| Test | Required | Observed |
|---|---:|---:|
| Accuracy advantage over matched random | Lower bound above zero | +15.32 percentage points [13.59, 17.06] |
| Initial errors investigated | At least 80% | 99.60% |
| Initially correct estimates skipped | At least 25% | 33.42% |
| Initially correct estimates damaged | At most 2% | 0.13% |
| Mean extra scores | Below 16 | 9.07 |
| Whole-board time-policy win reversals or mask differences | 0 | 0 |
| Largest average delay per update | At most one ply per split | 0.086 center, 0.729 ring |
| Relative game-cost savings against matched random | Lower bound above zero | 0.333% [0.177%, 0.510%] |

Intervals use 20,000 paired percentile bootstrap draws at the player level. The 2,304 trials share players, so they are not independent replications. The thresholds apply to aggregate behavior. In the check environment the agent identified the correct rule only 47 times in 384 trials. It bought 28.83 additional scores on average there.

## Transfer to play

We used the predetermined first replicate for each player and environment, with a fifth reserve containing the symmetry classes left over after the prior four reserves. Previously reserved positions could enter training. Each player's reserves are disjoint, but the domain and players are reused. The exposure schedule rebuilt 192 models. As in Gate 019, the linear rule weights price actions and certified continuations under eight-ply search. Familiar moves and acquired routes stay fixed. This is a supplied planner and a supplied feature set. No autonomous neural architecture design is established.

The king-and-rook evaluation covers 175,168 legal White starts. Checkmate must survive every defense. Stalemate, rook capture and infinite evasion draw. No castling or move clocks. Two fixed-point solvers agree for each unique evaluated policy. The 1,440 reported rows include shared policy evaluations. All policy win masks agree. Time is measured across all eight updates. The other four nonflat worlds receive final evaluation only.

At final exposure the time agent forced mate on 100% of held-out center and 68.22% of ring starts, the same as binary proof entry. The binary ring peak mean delay was 2.97 plies. The initial estimate and matched random each reached 0.728, compared with 0.729 adaptive and 0.744 for shortest mate. Passing this criterion cannot be credited to active investigation. On ring there were still 2,831 retained-win update events delayed at least ten plies and a worst case of 28 extra plies. The prior Gate 019 failure remains relevant.

Mean relative savings average the reduction in worst-case cost over won starts relative to each comparator, equally weighting five nonflat worlds within player. Adaptive beat matched random in 26 of 120 player-world pairs and tied in 94. Savings versus the initial estimate were 0.363% [0.206%, 0.535%]. Neither figure deducts feedback or exploration costs. Selecting the correct rule often leaves the chosen action unchanged.

## Exploratory diagnosis of the check penalty

About 94% of familiar histories contained exactly one check. Its cost can then be absorbed by the fitted intercept. To test whether the candidate pool was limiting the agent, we kept the 24 initial observations and noise draws fixed. For the remaining candidates we allowed zero to sixteen randomized White turns that preserve a certified exit after every defense, followed by the frozen policy. This acquisition change was chosen after seeing the failure.

| Check environment | Original pool | Varied play |
|---|---:|---:|
| Histories with multiple checks per 1,024 | 61.75 | 342.56 |
| Adaptive recovery | 12.24% | 94.53% |
| Matched random recovery | 3.39% | 3.91% |
| Mean extra scores for adaptive | 28.83 | 8.37 |
| Mean White turns to populate pool | 6,362 | 14,063 |

Time-only recovery also rose from 91.93% to 99.22%. Candidate generation took 2.21 times the White moves, before accounting for screening legal continuations. These exploratory trials were not deployed. They do not establish net efficiency. A fresh test should let the agent decide when to generate new histories, with explicit prices for actions, screening and scores, and compare with fixed exploration under the same combined budget.
