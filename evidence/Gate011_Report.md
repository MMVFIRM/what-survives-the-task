# Gate 011 | Can a learned score sustain progress to mate?

**Primary test failed. Search rescue passed. The hybrid advantage passed on the original split and remains uncertain on a second split.**

A good first move was easy to reproduce. A winning plan was much harder. The plain progress learner picked a shortest-mate first move 71.79% of the time, and its score improved against every immediate reply on 84.69% of starts. With two plies of planning it still forced zero wins. Every one of those starts allowed indefinite evasion. No capture or stalemate was reachable under that policy.

## Where the gain came from

![Forced mate across search depths and paired training seeds](Gate011_Search.png)

White has king and rook against a lone king. Black starts on d4, e4, d5 or e5. A win requires a forced mate against every legal defense from the initial state, even if Black leaves the center. Each entry averages 12 independently fitted seeds evaluated on the same 10,632 positions. A ply is one side's move. White replans after every reply.

| Player | 2 plies | 6 plies | 12 plies | 12 plies, entire board |
|---|---:|---:|---:|---:|
| Terminal outcomes only | 0% | 0% | 0% | 15.21% |
| Gate 010 frozen | 0% | 13.75% | 86.22% | 95.33% |
| Learned remaining cost | 0% | 17.97% | 90.15% | 94.44% |
| Extra weight on stalls | 0% | 19.66% | 92.36% | 96.97% |
| Equal blend of frozen and stall-weighted | 0% | 12.59% | 95.92% | 97.58% |

Immediate reversal avoidance also scored 0% in the center at two plies. Across all 175,168 White positions it raised frozen performance from 16.58% to 21.20%. The memory control only avoids restoring the last White placement when a safe alternative exists. Longer cycles remain possible.

Every center start needs 21–31 plies with optimal play. A 12-ply search therefore cannot see a forced mate from any initial position. Terminal-only planning initially relies on deterministic tie breaking. A learned estimate at the horizon helps White reach positions where mate comes into view. Even the best hybrid achieved a strict learned progress certificate on **zero** center starts. Its raw score improved against every first reply on only 65.94%. A winning plan can temporarily sacrifice that score.

## One position from Gate 010

Seed 0, White king g7 and rook a1, Black king d4. The old two-ply policy allowed a perpetual loop. With 12 plies of planning the same frozen model guarantees mate in at most 31 plies. The hybrid guarantees 27. Optimal play takes 25. One longest defense against the hybrid follows, with intermediate checks omitted.

**1. Kf6 Kc3 2. Ke5 Kb2 3. Rh1 Kc3 4. Ke4 Kc4 5. Rc1 Kb4 6. Kd5 Kb3 7. Kd4 Kb2 8. Rc4 Kb3 9. Kd3 Kb2 10. Rc3 Kb1 11. Rc2 Ka1 12. Kc4 Kb1 13. Kb3 Ka1 14. Rc1#**

## How reliable is the advantage?

The primary requirement was at least 10% forced wins at two plies and a positive lower paired 95% bootstrap endpoint versus frozen. No variant cleared it. All four learned players passed the separate 12-ply rescue threshold against their own two-ply policies. Only the hybrid cleared the five-point incremental threshold with a positive lower endpoint against frozen at the same search depth.

| Twelve-ply comparison to frozen | Mean difference in points | 95% paired interval |
|---|---:|---:|
| Remaining cost | +3.93 | −7.48 to +17.42 |
| Stall weighting | +6.14 | −6.63 to +20.35 |
| Hybrid | +9.70 | +0.37 to +21.57 |

The hybrid averaged 10,198 wins out of 10,632. It beat frozen in eight seeds, with a median paired gain of just 1.03 points. In seeds 1, 4 and 10 it gained 31.28, 58.77 and 27.63 points. Its worst seed scored 91.31% compared with 36.76% for frozen. Much of the gain came from preventing large failures. The intervals resample paired seeds 20,000 times with no multiplicity adjustment. They describe training variation on this board and split.

**Exploratory stress test.** After seeing the primary results, we trained 12 fresh seeds on outer-edge roots only and tested 31,928 starts where the defending king is exactly two squares from its nearest edge. Training replies could reach only the outer two rings. Both players scored zero at two plies. At 12 plies frozen scored 49.51% and hybrid 57.09%, a difference of +7.58 points (95% interval −4.31 to +20.39). The hybrid led in eight seeds. This supports the search effect while leaving the additional hybrid advantage uncertain. Both the training distribution and test region changed. These positions were withheld from the new learners, and some had appeared in earlier experiments.

## Learning, computation and checks

- Each primary seed reused 1,536 distinct symmetry classes of Gate 010 training roots and their complete two-ply logs. The center was absent from roots, actions and replies. Including leaves, the logs touched about 51.2% of White positions and 92.38% of White symmetry classes on average. Search can examine previously unseen states at inference.
- We supplied the geometry and cost objective. Eighteen fitted minimax updates estimated remaining move pairs with cost one per pair and a cap of 32. Each update fit 12 randomized trees of depth at most ten. The counterexample variant quadrupled weights on stalls and linked predecessors. Across seeds 126 stalls implicated 136 roots. Logged traces found zero complete cycles, so this tests stall weighting. The hybrid averages two compiled evaluations. A generic ensemble effect remains possible.
- The 12-ply planner scanned 26,815,248 legal edges per cached whole-board pass versus 4,469,208 at two plies. These totals share work across starts. The hybrid uses two networks versus one for frozen. Matched search depth does not equal matched total computation. The graph gives legal moves and terminal flags. Exact mate distances are reserved for scoring and diagnostics.
- The compiled sparse ReLU outputs matched quantized trees on 527,016 model-position checks. A clean retraining reproduced all 48 new primary tree and network files byte for byte. Separate Python and C++ move generators agreed on every legal edge. A reverse propagation verifier matched all 192 primary policy win masks, including augmented memory states. It shares the legal graph with the main evaluator. Exact verification concerns the stated endgame without clocks or castling.
- The design was locally locked. The stress test and example replay are supplementary. No Elo, human opponent or full chess performance was measured.

## Gate 012 proposal

Can the player turn the benefit of search into a cheap policy? On training-only rollouts, retain actual recurrent positions and label candidate exits using the deeper planner. Compile a two-ply student. Compare against ordinary search imitation, stall weighting and a same-size ensemble at equal interaction and inference budgets. Freeze the student before using either withheld region. Score how much of the teacher's forced-win rate survives when deep search is removed.
