# Gate 016 | Which positions should a player explore first?

**Selection passed the planned test. The learned component of selection did not show a separate advantage.** Choosing unfamiliar positions that could complete a winning route improved forced mate on reserved starts in both regions. A follow-up found almost the same effect when a simple count of remaining defensive replies determined the exploration order.

## The central result

At 40% ring exploration, random selection and access-driven selection observed almost the same number of new transitions, about 639,000 and 638,000 respectively. The first player forced mate on 18.86% of reserved starts. The second forced mate on 52.34%. The paired difference was 33.47 percentage points, with a descriptive 95% interval of 22.32 to 44.93 points. The access-driven result ranged from 15.06% to 86.77% across the 12 seeds. The effect is large on average and individual results vary widely.

![Forced mate by exploration budget](Gate016_Exploration.png)

| Outside classes explored | Center random | Center access | Ring random | Ring access |
|---:|---:|---:|---:|---:|
| 1% | 41.13% | 55.11% | 3.96% | 10.76% |
| 2% | 39.61% | 61.42% | 4.62% | 17.81% |
| 5% | 43.62% | 81.24% | 7.35% | 24.51% |
| 10% | 54.55% | 92.81% | 11.11% | 33.01% |
| 20% | 78.40% | 95.52% | 12.90% | 44.14% |
| 40% | 93.52% | 98.81% | 18.86% | 52.34% |
| 60% | 96.59% | 99.19% | 28.40% | 55.34% |
| 80% | 99.54% | 99.54% | 58.82% | 58.82% |

The percentages are means across twelve players per region. For each seed one fifth of the outside symmetry classes were never expanded, and every row uses the same reserved starts. The players use verified actions wherever the observed graph proves a win, then the learned network as fallback. At 80% every method has acquired the same evidence by design. The endpoint checks reproduce Gate 015 for all three deployment variants.

## What passed?

The primary measure averages forced-win rates over 1% through 40% exploration using trapezoids on a logarithmic budget axis. This gives similar importance to each doubling of the budget. The local protocol required the same selector to beat random by at least five points in each region and both lower interval endpoints to exceed zero.

| Selection rule | Center gain over random | Ring gain over random | Both pass |
|---|---:|---:|---|
| Tree disagreement | +4.95 [−1.14, 9.49] | +7.51 [5.18, 9.93] | No |
| Failure frequency | +9.09 [1.83, 17.26] | +6.23 [3.52, 9.47] | Yes |
| Access to proven routes | +25.18 [17.96, 33.47] | +20.39 [14.14, 27.10] | Yes |

These are percentage points. Intervals use 20,000 paired seed resamples per split with Bonferroni adjustment across six primary comparisons. Other comparisons are descriptive. An interpolated comparison over the shared range of new transition counts gave access gains of 32.04 center points and 23.10 ring points. It matches observations, not total computation.

The frozen player already achieved 80.15% on center probes and 6.01% on ring probes. The first measured access budgets reaching 90% of the improvement from frozen to the common endpoint were 40% and 60%, respectively. Random selection first reached both at 80%. This criterion concerns the gain above baseline. It is different from reaching 90% of the final score.

## What drove the result?

A White move guarantees success only if every Black reply can be handled. Consider two moves. The first has six replies already proved winning and one unresolved reply. The second has seven unresolved replies. Exploring one position could complete the first proof. It would still leave six gaps in the second.

The agent ranks candidates using observed actions and replies from unresolved roots. Failure frequency counts how often a candidate appears as an unresolved reply. Access scoring ignores actions already blocked by capture, an explored but unproved successor, or an unavailable reply. For an eligible action with c certified replies and n unresolved replies, each unresolved reply receives (1 + c) / n². Scores are aggregated by symmetry class and multiplied by 0.1 plus the current ensemble's predicted discounted value. Disagreement uses the ensemble's standard deviation. The same seeded ordering breaks ties. The ranking rules were supplied by the experimenter. The agent selected specific positions after each batch.

**Exploratory control.** Removing the prediction multiplier while leaving the gameplay network intact changed the access score by very little. The full selector minus the count-only selector averaged −0.15 points [−1.89, +1.44] in the center and +0.32 [−0.58, +1.12] on the ring. This does not establish equivalence. It leaves the extra value of prediction for selecting the next batch unproved.

The neural network had a different role at deployment. At 40% ring exploration, verified routes with the old player as fallback won 27.99%, the new network alone won 27.52%, and their combination won 52.34%. On these starts the first decision never came from a stored route. Later decisions could use the routes. The two components can help at different points in the same game.

## The cost of exploration

| Ring test at 40% | Random | Access |
|---|---:|---:|
| Selected symmetry classes | 2,140 | 2,140 |
| New distinct observed transitions | 638,852 | 638,187 |
| Cached action and reply reads for ranking | 0 | 2,600,348 |
| Candidate-tree predictions | 0 | 283,752 |
| Verified physical positions, mean | 802 | 5,491 |
| Extra weight and route payload | 0.82 MB | 1.10 MB |
| Cumulative fit CPU | 2.85 s | 3.16 s |
| Selection CPU including initial selector fit | 0.005 s | 0.395 s |

Both start with approximately 315,855 observed familiar-policy transitions on the ring, plus the frozen network and its prior training. Center players start with approximately 379,735 transitions. Budgets count outside symmetry classes only. The graph is simulated, with each distinct legal edge counted once even if queried repeatedly. These counts do not represent games played, real-world acquisition times or total end-to-end computation. The selection benefit came with more cached reads, computation and storage.

## Failure modes and limitations

At 1% center exploration even access selection fell from the frozen player's 80.15% to 55.11%. At 2% it was still only 61.42%. The newly fitted fallback replaced the old player outside familiar territory even when evidence was sparse. At 1%, keeping the old fallback with the same verified routes yielded 81.54%. The performance cost of replacing the fallback deserves a separate deployment test.

The access averages rose at every measured budget. Individual seeds still declined in 13 of 84 adjacent center comparisons and 16 of 84 ring comparisons. No monotonic improvement guarantee follows. At 80% the selector has no choice left and all methods share one fitted model per seed.

The experiment uses the Gate 015 players from seeds 200–211 and 300–311, not an independent new benchmark. The position universe, chess rules, symmetry mapping, geometric features, proof procedure and selector formulas were supplied. The graph is available in the simulator, with unexpanded decisions masked. Reserved classes can appear as unlabelled successors. The result establishes an advantage for a specified adaptive acquisition rule within this environment. It does not establish autonomous invention of the rule, general chess strength or universal sample efficiency.

## Verification and reproduction

There are 2,304 main result rows, including reused 80% endpoints, plus 504 exploratory rows. The primary fits comprise 696 distinct method/budget/seed training runs. The original evaluation conditions remain in force. A win requires checkmate against all legal replies, with infinite evasion, stalemate and rook capture drawing. The game has no clocks or castling. Every familiar move was frozen. The two-ply networks reproduced their quantized tree scores on fitting inputs. Forward and reverse fixed-point calculations agreed on mate for all evaluated policies and on entry for the combined policies. Standalone inference matched 1,137 sampled actions. The archive includes the local protocol, model files, selection histories, packed probe masks and reproduction scripts.

## Gate 017 proposal

Keep selection fixed and test when a new network should take over. Compare permanent use of the frozen player, immediate replacement, and a switch based only on evidence from the current training graph. Reserve a new set of starts and measure both the gains and the number of previously winning positions lost after each update. The objective is to preserve proven competence during learning.
