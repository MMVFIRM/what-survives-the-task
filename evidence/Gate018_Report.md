# Gate 018 | What does verified knowledge buy at equal search cost?

**Primary verdict — failed the mate-length requirement.** The player preserved all forced wins and beat both learned comparators at eight plies. It also made some established wins substantially slower. A subsequent change to route selection met the numerical threshold on these same data. It needs independent confirmation.

![Results](Gate018.png)

## Design and audit

We reused 24 frozen upstream players, 12 per split, and trained 192 new navigation models. Each player reserved a third fifth of outside symmetry classes disjoint from its previous two reserves. Previously reserved classes could enter training. The center test starts the Black king three squares from the nearest edge and the ring test two. The frozen player's mean held-out win rates were 80.61% and 6.67%. The splits share a game and earlier design decisions. A fresh reserve within each player does not give independent new games.

The graph includes 175,168 legal White starts in king and rook against king. Forced mate must survive every legal defense. Stalemate, infinite evasion and rook capture draw. There are no move clocks or castling. At every checkpoint we compared reverse propagation with forward fixed-point verification for all 2,496 primary policy evaluations, including the routes-only control. All win sets agreed. Familiar moves and stored routes are fixed. The learner can inspect legal transitions to unlabeled positions. Complete policy outcomes are reserved for scoring.

All methods process identical complete graph layers, including states already resolved. Each pair of plies reads every Black reply once and each admissible White action once, sharing transpositions. The eight-ply ring budget averaged 7,337,919 edges per player at final exposure. Equal edges do not imply equal CPU, memory, acquisition, fitting or single-position costs. The proof search could potentially skip work. These measurements apply to producing a complete policy in batches.

The raw comparator backs up scores of the compiled tree ensemble by minimax. Calibration fits a nonnegative blend of horizon-specific Black action values against observed discounted proof values, using zero for unproved replies, with terminal wins prioritized. It uses only actions from exposed outside roots. Each horizon has its own fitted readout. This is one calibration method. It does not refit the entire network at depth. Proof search instead accepts the first layer guaranteeing entry into the certified region or mate against all defenses and retains the frozen action elsewhere. Verification logic is engineered.

## Results at 80% exposure

| Plies | Verified ring | Raw ring | Calibrated ring | Verified center |
|---|---:|---:|---:|---:|
| 2 | 48.00% | 60.23% | 60.23% | 99.92% |
| 4 | 56.40% | 60.62% | 60.23% | 99.98% |
| 6 | 64.75% | 44.32% | 60.23% | 99.98% |
| 8 | 73.72% | 33.91% | 60.23% | 100.00% |

At eight plies, center scores were 89.47% raw and 99.84% calibrated. Ring gains for verification were 39.81 percentage points over raw [27.35, 51.64] and 13.48 over calibrated [8.02, 19.19]. Intervals are paired seed percentile bootstraps with 20,000 draws and no multiplicity adjustment. Compared with the best mean raw horizon, four plies, the exploratory gain was 13.09 points [7.76, 19.53]. Calibration gave 99.87% mean weight to the two-ply score at the final eight-ply ring checkpoint. Its stable performance reflects reliance on shallow scores. Raw search lost 15,885 held-out wins and gained 3,432 when going from four to six plies across 12 ring players. The underlying cause remains open.

Across eight updates the verified player lost zero whole-board wins at every depth. At eight plies raw and calibrated players recorded 215,235 and 152,705 whole-board ring loss events respectively. Repeated reversals count repeatedly. The largest mean increase in worst-case mate length on retained wins was 0.53 plies in center and **2.07 in ring**. The locked limit was one per transition, pooled within split. Four ring transitions exceeded it. During the 10% to 20% transition, 15,225 of 47,577 retained ring wins slowed down.

## Cost depends on the comparison

At eight plies on ring, total graph edges divided by net extra held-out wins over frozen were 1,722 verified, 2,158 calibrated and 4,239 raw. Two-ply raw required only 539 at lower coverage with regressions. These are pooled endpoint ratios. The numerator covers the entire board and the denominator only the reserve. Against the 34.75% routes-only player the eight-ply verified cost was 2,954 edges per net additional win. Raw eight-ply performance fell below routes alone.

From 40% to 80% exposure, the same 11 of 12 verified ring players reached the 40% target. Two required fewer sweeps, nine required the same number and one never reached it. The smallest tested graph budget among successful players averaged 3.36 million then 2.95 million edges, counting route-only deployment as zero search. Extra stored routes also reduce edges per sweep. Over the same interval, eight-ply cost per net win above routes rose from 2,653 to 2,954. The evidence supports diminishing returns and depends on the baseline. It does not establish accelerating discovery.

## Exploratory repair

The original rule values early proof entry even when the remaining certified route is long. We replaced the binary endpoint with its observed worst-case distance to mate and minimized total certified distance within the same horizon. The deployed method keeps fixed moves, horizon and edge counts unchanged. It uses additional distance information and arithmetic. Every seed, update and depth produced the same number of held-out wins as the primary proof player. There were zero whole-board losses. Peak eight-ply mean increases fell to 0.0902 in center and 0.7249 in ring. Individual slowdowns still occurred. Because the rule was chosen after seeing the failure, Gate 019 should freeze it before fresh evaluation and measure tail delays and single-position search costs.
