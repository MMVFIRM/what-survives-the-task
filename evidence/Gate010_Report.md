# Gate 010 | Good first moves did not become a winning strategy

**Transfer failed. Added feature value failed. Neural translation passed.** On a full 8×8 king-and-rook endgame, the compiled relational policy chose a shortest-mate first move in 70.96% of the spatially held-out starts. Its fixed policy forced mate from zero of 10,632 such starts in every seed. All six policies failed that same full-game test. Black could always find a defense against the tested players. This does not mean that the positions were objectively drawn.

## The failure in one game

![Recorded chess line](Gate010_Cycle.png)

Seed zero, White king g7, rook a1, Black king d4. Optimal play forces mate in 25 individual moves. The learned player began with two optimal moves. One legal defensive line was **1. Kf6 Kc3 2. Ke5 Kb2 3. Rg1 Kc3 4. Rg2 Kd3 5. Kd5 Ke3 6. Ke5 Kd3**. The position after move six is identical to the one after move four. Black can repeat the defense indefinitely against this deterministic player. At the repeated position an optimal player could still force mate in 21 plies. This is one illustrative failure, not a claim that all failures have the same cause.

## Evidence from 12 paired seeds

| Frozen policy | Optimal first move in center | Forced win in center | Forced win across board | Forced win on never-exposed White classes |
|---|---:|---:|---:|---:|
| Two-ply tactics only | 17.95% | 0% | 1.10% | 1.33% |
| Exact position memory | 17.95% | 0% | 1.14% | 1.33% |
| Symmetry memory | 17.95% | 0% | 1.46% | 1.39% |
| Trees on canonical coordinates | 65.31% | 0% | 21.70% | 4.47% |
| Neural fitted value iteration | 32.91% | 0% | 4.00% | 2.15% |
| Compiled relational trees | 70.96% | 0% | 16.58% | 3.91% |

The last column counts individual White starts in classes absent even as training leaves. The broader never-exposed set varies by seed and includes the center. Scores are exact within each sampled policy. The center first-move score for the compiled policy ranged from 67.33% to 74.29%. On every center start it chose a move preserving an objective theoretical win. That criterion assumes optimal subsequent play. The forced-win test fixes the learned choices throughout the game and allows every legal Black reply.

The locally locked primary criteria required 20% mean forced wins in the center, a ten-point advantage over both memory baselines and positive lower paired confidence limits. The additional feature criterion required a five-point gain over coordinate trees with a positive lower limit. All primary differences and paired intervals were exactly zero. No choice of threshold was revised after scoring. The 5.65-point first-move advantage is secondary. Coordinate-only trees beat the relational model by 5.12 points in full-board conversion. This is not evidence for a general advantage from adding geometric features.

## What the learner saw

The solver found 175,168 legal White starts, all winnable, and 223,944 Black states. There are 216 checkmates and a maximum optimal mate distance of 32 plies including both sides. We omitted castling, move clocks and repetition counters. Stalemate, rook capture and indefinite evasion draw. A ply is one player's move.

Each seed sampled 1,536 training roots, unique up to rotation and reflection. The defending king started on the outer two rings. Every White move and Black reply was exposed at those roots. No further expansion was allowed. Even leaves could not enter the four central squares d4, e4, d5 and e5. All 1,344 symmetry classes of the 10,632 center starts remained unseen, including their White action successors. Games can leave this region after the first turn. The split tests spatial extrapolation under optimal resistance.

| Mean exposure per seed | Amount |
|---|---:|
| Expanded White roots | 1,536 of 175,168 (0.88%) |
| White and Black edge exposures, including repeats | 166,895 |
| Unique White positions including leaves | 89,690 (51.20%) |
| Unique Black positions | 27,230 |
| White symmetry classes touched | 20,286 of 21,959 (92.38%) |
| Black symmetry classes touched | 15,675 of 28,056 |

The root budget is small. The learner still saw a large fraction of board geometry through legal replies. A leaf supplied coordinates, not an optimal label. This design tests extrapolation to a strictly excluded region. It cannot support a claim of learning from less than 1% of all observed states.

## Learning and compilation

All learned arms used the same resettable transition data and 18 fitted minimax Bellman updates, initially zero, discount 0.94 per move pair. Training used terminal reward one for mate, zero for a draw, and the discounted previous estimate for other leaves. Every policy received the same runtime two-ply search with a fixed tie order and preference for immediate mate. No tablebase targets, expert games, or evaluation feedback were used for fitting. This is a new sampled model-based learning experiment. Gate 009's full proof graph was not provided.

The tree arms used 12 extremely randomized regression trees, maximum depth ten and minimum leaf size two. The relational grammar adds boundary distances, pair separations and three-piece geometry to canonical coordinates. The learner chose feature tests and combinations. These mathematical primitives were supplied. No explicit opposition or confinement rules were supplied. The conventional neural comparator used a 64-32 ReLU network with Adam, 40 full-batch steps per fitted update and the same geometric features. This is a single baseline.

The compiler rounds leaf scores to multiples of 1/4096, builds threshold indicators from pairs of ReLUs, represents paths by conjunction units, and sums reached leaf weights. The sparse network operates on engineered features. Compiled outputs exactly matched the quantized tree readout over every legal White symmetry class across 12 seeds (263,508 comparisons). Canonicalization is deterministic. The neural policy does not learn its own coordinate system. Agreement is measured against the quantized reference, not the original floating-point tree values.

## Post-run diagnostic

After the locked test, an exact player replaced selected decisions of the frozen policies to localize the failures. These are diagnostic hybrids with privileged information. No scores from these substitutions count toward the gate.

| Exact decisions substituted | Compiled policy, center wins | Coordinate policy, center wins |
|---|---:|---:|
| Only while the defender is in the four central squares | 0% | 0% |
| Everywhere outside those four squares | 11.71% | 14.81% |
| Inner two rings | 0.11% | 0.62% |
| Outer two rings | 0.15% | 1.81% |

Correcting central decisions alone was insufficient. Even with exact play outside the center, many positions remained unsolved. A single correct geometric choice does not ensure that an adversarial trajectory will progress. The hybrid results depend on the exact player's tie choices among shortest moves.

## Verification and research decision

The C++ retrograde evaluator was built after training and checks the minimax recurrence. An independent Python move generator agreed on every legal state and edge. A separate forward fixed-point calculation reproduced all 72 attack policies' full-board and center win counts. A clean repeat reproduced the logs, quantized networks, policies and all non-timing scores. A C++ helper was renamed after a compiler name collision before the first scoring run. The protocol, formulas and thresholds stayed fixed. The design lock is local.

**Recommendation for Gate 011.** Keep this spatial split and a second fresh split. Test progress over complete trajectories. Compare the frozen policy with a repetition-aware player, bounded search, and a learner that retains counterexamples to claimed progress. Count lookahead and revisits explicitly. Require a gain in forced wins against all defenses and report whether improvements survive matched computation. Use the exact solver for evaluation only. Avoid hard-coding the illustrated cycle.
