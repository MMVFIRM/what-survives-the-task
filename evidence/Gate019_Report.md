# Gate 019 | Can successful games reveal a missing cost?

**Identification passed. The overall gate failed.** On fresh reserved positions, the learned time rule reduced final ring cost by 14.31% and preserved every win. Its worst update still added 1.49 plies on average to previously won ring positions. The locked maximum was one. The Gate 018 shortest-route repair reached 1.51, failing independent confirmation of that limit on the new split.

![Outcomes and update delay](Gate019.png)

## What information was available?

We used 24 upstream king-and-rook versus king players, 12 per region. Each player's fourth reserve of outside symmetry classes was disjoint from its three earlier reserves. Older reserves could now train. The same frozen players and game limit independence. The Black king starts two squares from an edge on the ring test or three in the center. As before, checkmate must survive every legal defense. Stalemate, rook capture and infinite evasion draw. No clocks or castling.

Each player generated 512 successful familiar histories with random legal defense using a policy already known to win in the familiar subgraph. We reused the histories in four constructed environments. The payoff was 100 plus Gaussian noise with standard deviation 0.75, less either nothing, one unit per White move, or that same cost plus three per rook or king move. Only event counts and final payoffs entered model selection. Without a varying payoff, all of these games communicate the same binary outcome. No outside evaluation result was used to learn a cost.

The learner selected from 156 predefined linear models. It could count White turns, rook moves, king moves, checks, diagonal king moves and turns with the defending king on an edge. Alternatives combine at most two events with integer weights 1 to 5 and positive cost per turn. The intercept came from 384 histories. On 128 validation histories the learner minimized squared error plus 0.01 per active coefficient and required a 20% reduction in error over a constant. It persisted each selected vector before outside evaluation. Zero keeps the original binary rule. A nonzero vector prices moves and the certified continuation, minimizing worst-case cost over four White/Black move pairs. Familiar actions and stored routes stay fixed. Inference may inspect unlabeled positions.

This is selection and deployment of a supplied representation. The experiment supplies events, additive structure, noisy utility, search code and safety conditions. The selected weights drive a planner. It did not invent a new objective, synthesize features or rewire a neural network. Cost discovery occurs before deployment and is not triggered autonomously by a failed update.

## Identification and controls

The exact generating vector was recovered for 24/24 flat, 23/24 uniform time, 24/24 rook and 24/24 king trials. The remaining time trial recovered equal piece costs with an additional check penalty. All four worlds clear the 22/24 minimum even under exact scoring. All 96 shuffled controls abstained. The flat world also preserved binary actions. These are paired conditions on 24 players, not 96 independent samples.

## Held-out cost at 80% exposure

| Ring objective | Reference | Reference cost | Learned cost | Mean savings and paired 95% interval |
|---|---|---:|---:|---:|
| White moves | Binary proof entry | 18.8667 | 16.1678 | 2.699 [1.654, 3.828] |
| Rook surcharge | Shortest mate | 47.5025 | 47.1803 | 0.322 [0.240, 0.400] |
| King surcharge | Shortest mate | 42.8973 | 42.3218 | 0.576 [0.413, 0.784] |

Each comparison improved on all 12 ring seeds. The two surcharges improved cost by only 0.68% and 1.34%. A direct shortest-mate rule slightly beat learned time at 16.1594 moves. Reported means average over seeds after computing mean worst-case cost per won reserved start. Each interval uses 20,000 paired seed resamples without multiplicity adjustment. These are game costs. Search layers inspect identical legal transitions, with extra overhead for pricing suffixes and fitting.

## Preservation and update stability

All six policies reached 68.92% on ring and 100% in center. Their full win masks were identical at every checkpoint with zero reversals. Two fixed-point solvers on the same legal graph agreed on all 1,152 evaluations across 175,168 White starts. This gate tests how a win is executed. The fallback and proof machinery supply preservation.

A ply is a move by either side. The slowdown test pools retained reserved wins within each region at each update. The learned time policy peaked at +0.06 center and +1.49 ring. The binary ring peak was +2.49. At the last update 8,455 of 52,399 retained ring wins slowed, including 3,390 by ten plies or more. The largest individual increase over all updates was 46 plies for learned time. A lower final cost relative to a competitor can coexist with deterioration relative to the player's earlier policy.

## Diagnostic after selection

Player 306 saw only three validation histories with a second check. The erroneous check term won by 0.0026 after the complexity penalty. It changed 429 final reserved actions relative to shortest mate. To challenge the two leading explanations, we generated a pool of 4,096 additional familiar histories from different starting codes. On 500 repeated noise draws, purchasing 32 scores at the largest prediction disagreements selected the correct rule 500 times versus 372 with random sampling. This diagnostic reused one player and pool, selected after a known error. History generation also costs work. It did not alter the primary run.

## Gate 020 proposal

Freeze a test in which the agent must decide when to buy more feedback or keep a previous route. Compare random and disagreement sampling on new cost functions at equal total interaction cost. Preserve the one-ply criterion and record large individual delays. Test whether replacing a stored route can be conditioned on evidence of lower total cost for affected earlier wins.
