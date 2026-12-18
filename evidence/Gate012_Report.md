# Gate 012 | How much search can a student keep?

**Useful transfer failed. Cycle weighting failed. Full-board reproduction passed.** In king-and-rook versus king, a student trained to emphasize cycles forced mate from 3.84% of withheld center starts and 4.24% of withheld ring starts using only two plies of search. The corresponding deep teachers achieved 95.92% and 57.09%. The student solved some positions that the original two-ply player never solved, but fell short of the 10% threshold in both tests.

![Results for both training splits](Gate012_Transfer.png)

## Experiment

The 12-ply player evaluates a White move and every Black reply, then has ten more plies of search available. We moved those ten plies into training targets. Five rounds of minimax produced values for positions where White is to play. The student learned a geometric approximation of those values. At deployment it needs only the student's weights, chess rules, and two plies of lookahead. The executable example uses no teacher or tablebase.

Each split uses twelve Gate 011 hybrid networks and the original starts. With the Black king on d4, e4, d5 or e5, the center test covers 10,632 starts. The other test covers 31,928 starts on the outer ring of the inner 4 by 4. That test excludes all sixteen inner squares from training. Games can move freely after the start. The benchmark was reused, so neither split is a fresh external test.

The training algorithm enumerates every allowed position, including 20,615 symmetry classes for center training and 16,609 for ring training. This is substantially more exposure than the original 1,536 sampled roots per seed. The legal graph is available. A Black reply that would cross into the withheld region stops at the preceding White position's original value. No teacher value from inside the withheld region enters those targets. This boundary convention can distort the ranking near the border. The unrestricted teacher is a reference, while the training search is necessarily modified.

We identify groups of positions that can lead back to one another under the shallow boundary-limited player and legal Black replies. If any orientation belongs to such a group, the primary fit weights its class four times as heavily. This detects possible recurring play, with no guarantee that the teacher's preferred move escapes it. Other fits weight every class equally or quadruple a random set of the same size. The refit control uses the same geometric inputs and original unsearched values. All four use twelve randomized trees of depth at most ten, with a minimum of two examples per leaf. We compile each to sparse quantized ReLU weights. An additional single unpruned tree tests an alternative fit.

## Forced wins against all legal defenses

| Player | Center | Ring |
|---|---:|---:|
| Original 12-ply hybrid | 95.92% | 57.09% |
| Original two-ply hybrid | 0% | 0% |
| Refit without search | 0% | 0% |
| Uniform imitation | 8.93% | 3.91% |
| Random weighting | 9.25% | 3.86% |
| **Cycle weighting** | **3.84%** | **4.24%** |
| Single unpruned tree | 22.67% | 3.33% |
| Exact training-region cache with original fallback | 62.55% | 7.74% |
| Full-board interpolation, unrestricted control | 95.92% | 57.09% |

The primary student's advantage over either zero baseline had 95% paired bootstrap intervals of +0.69 to +8.72 points in the center and +2.94 to +5.83 points in the ring. Only six center seeds produced any wins. The center median was 0.38%. Resampling used 20,000 paired draws of training seeds per split. Intervals describe variability across fits on the fixed board.

Against uniform imitation the primary differences were −5.09 points (−13.26 to +0.39) and +0.33 points (−1.40 to +2.09). Against random weighting they were −5.41 and +0.38 points, also inconclusive. Neither comparison passed the five-point rule. The student retained 3.97% and 7.33% of the teacher's actual winning starts, far below the strong retention goal. Only 60.66% and 44.93% of first moves were shortest-mate choices, down from 71.58% and 53.40% for the original shallow player. First-move quality alone again gave a misleading account of the reachable wins.

## Where performance broke down

In an exploratory follow-up we changed which values the two-ply player uses at the end of its search. Only the leaf's location selects the evaluator. All control values were put on the same monotone scale as the student.

| Familiar territory | Withheld territory | Center | Ring |
|---|---|---:|---:|
| Student | Student | 3.84% | 4.24% |
| Student | Original hybrid | 3.71% | 5.56% |
| Exact restricted search values | Student | 56.77% | 3.80% |
| Exact restricted search values | Original hybrid | 62.55% | 7.74% |

Restoring familiar values while keeping student predictions in the center recovered 52.93 percentage points. Errors on familiar positions can therefore destroy a winning strategy even when the game starts somewhere new. That explanation does not suffice for the ring. The experiment cannot separate boundary effects, the weaker starting teacher and differences in the test positions across splits.

## What the exact control proves

For a full-board canonical code c, a unit centered at code k outputs max(0, 1 − |c − k|). Exactly one unit fires for a legal integer code. Assigning the unrestricted ten-ply value to each of 21,959 output weights reproduces the remaining search at any White position. The implementation evaluates only the matching unit. The resulting two-ply policy matched every teacher move in 4,204,032 seed-position checks. This is exact storage of finite-domain search results. It gives no evidence of transfer to unseen codes or autonomous discovery of a chess invariant.

## Cost and integrity

Search scanned 4,469,208 edges per cached board pass instead of 26,815,248. Across 24 seeds, the student's weight arrays averaged 1.57 MB against 1.39 MB for both teacher networks together. Mean planning CPU time fell from 80.42 to 25.04 ms. Including network evaluation, the mean was 223.46 ms for the student versus 216.94 ms for the teacher. This single-pass batched measurement provides no evidence of an end-to-end speedup. It does not estimate single-position latency.

The original baselines were reproduced after correcting a floating-point operation order that altered tie breaks. All students were refit after that correction. Every student's compiled output matched its quantized tree reference on every training class. The Python move generator agreed with C++ on all legal edges and terminal flags. Forward fixed-point and reverse propagation checks matched all 216 policy win masks. Standalone sparse ReLU inference matched 480 sampled moves. Infinite evasion, stalemate and rook capture count as draws. No chess clock, full-game Elo, or human opponent was involved.

## Gate 013 proposal

Test whether preserving move order matters more than approximating absolute values. Use training-only rollouts to find positions where the student reverses the teacher's ordering of safe moves. Train on those pairwise mistakes, with a matched ordinary regression fit and a small exception cache as controls. Limit weight bytes and measure time including inference. Keep the two-ply deployment limit and require success on both splits.
