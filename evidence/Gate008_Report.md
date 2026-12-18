# Gate 008 | Stronger play, no evidence of accelerating self-play

**Playing strength passed. Recursive acceleration failed.** By generation four, all 16 league policies could force mate from every legal White-to-move position in this 4×4 endgame. A learner collecting uniformly random moves with the same proof engine reached the same result by generation four. A shorter-budget follow-up favored random collection.

![Training curves](Gate008_Curves.png)

## Primary results

The evaluator independently generated 3,496 legal positions, 443 classes under rotations and reflections, and 40 checkmates. White can force mate from all 1,312 legal White-to-move positions. Black can escape from 576 of 2,108 nonterminal Black-to-move positions. The longest optimal mate in the game takes 14 single-player moves, called plies.

| Collection and retention policy | Generation 1 | Generation 2 | Generation 4 | Generation 8 | Final shortest-mate moves | Final Black escapes preserved |
|---|---:|---:|---:|---:|---:|---:|
| Latest plus past opponents | 54.54% | 99.01% | 100% | 100% | 96.38% | 99.34% |
| Latest against latest | 54.54% | 93.35% | 99.94% | 100% | 94.35% | 99.12% |
| Random collection with proofs | 54.54% | 99.37% | 100% | 100% | 99.01% | 99.95% |
| League without symmetry sharing | 4.92% | 12.33% | 38.50% | 84.56% | 53.25% | 72.39% |
| Reset after each block | 54.54% | 72.78% | 76.17% | 74.88% | 56.07% | 70.89% |

The generation columns give the mean fraction of White starts from which the frozen policy wins against **every** legal defense. Shortest-mate moves give the fraction of starts on which the chosen first move achieves the optimal distance. Black's escape metric fixes the defending policy and allows White to play optimally. Perfect White conversion is compatible with suboptimal mate speed and imperfect defense.

The untrained player with fixed randomized tie breaks forced wins from 34 of 1,312 starts (2.59%). Final league coverage improved by 97.41 percentage points and exceeded reset by 25.12 points (95% paired seed bootstrap interval 12.81–40.74). All 16 seeds improved. The primary criteria required at least 20 and 15 points respectively, improvement in 13 seeds and no false proof or translation mismatch. All passed.

### Why acceleration failed

The final advantage over random collection was zero points (paired interval 0–0), below the required five points and positive lower bound. The league added 317.75 newly proved White positions per 512 plies in generations 1–4 and 7.75 in generations 5–8. The required 10% increase failed. The finite supply of positions makes late growth difficult once the task approaches saturation. The result does not establish a general law about self-play.

The first generation was shared in effect because no learned policy yet existed. Under the primary budget, by generation eight the league had visited 426.06 of 443 symmetry classes on average and random play had visited 437.63. This coverage difference is consistent with more diverse trajectories helping proof discovery. It does not establish causation. Removing symmetry reduced final coverage by 15.44 points (paired interval 13.10–18.10). Removing accumulation and collecting only one random block reduced it by 25.12 points.

### Fresh-seed follow-up

After seeing the primary scores, we shortened each generation from 512 to 128 plies and used 32 fresh paired seeds. That changes the update frequency as well as the total budget. Each learner ran for eight checkpoints, totaling 1,024 plies. Across those checkpoints the random collector's mean advantage was 11.18 points (95% paired seed bootstrap interval 2.20–20.27). At 512 plies it led 74.88% to 57.41%. At 1,024 it led 95.93% to 89.68%. These are exploratory results. Neither collection strategy was given the independent solution.

## What the agent learned

The behavioral input is the location of the White king, White rook and Black king plus side to move. The system is supplied the rules, symmetry transformations, and a minimax proof procedure. It has no opening book, positional heuristic or training-time tablebase. It learns a partial map of board-specific mate distances. It does not invent a new learning algorithm or discover the symmetry group.

Each played position exposes its legal successor identities, including unplayed actions. Only visited nodes are expanded, and only actually reached checkmates seed the proofs. White needs one proven continuation. Black must have every legal reply proven before the learner can declare a forced mate. An unknown continuation is not a win. The learner propagates distances through the accumulated graph until no new proof can be produced. These are upper bounds on optimal mate distance.

The compiler encodes the canonical 13-bit board. Equal-valued patterns differing in one constrained bit can merge losslessly. Each resulting pattern produces one ReLU detector, with positive weights for required ones, negative weights for required zeros, zero weights elsewhere and bias one minus the count of required ones. The linear output assigns each detector its proven distance plus one. Zero means unknown. This specialized direct compiler uses the previous inference runtime. There is no gradient fitting. It implements a compressed position map, not a general strategy evaluator.

The compiled scores feed future move selection through an inference cache. White prefers the shortest proven continuation. Black prefers any unproved reply, otherwise the longest proof. Exploration chooses a random move with probability 0.25 in training. The league samples either the latest pair or the latest against a previous snapshot with random colors. The random arm uses the same learning and scoring rules while ignoring learned values for data collection. Reset discards both its graph and policy each generation. The budget matches played moves only. Each league block also read roughly 2,800 legal successor identities and performed several graph sweeps. The final league network averaged 185.06 hidden units, compared with 750.56 without symmetry.

## One actual position

![Recorded position](Gate008_Position.png)

Seed zero, reserved start 1295. White has king d4 and rook a1 against king b2. Generation one chose Rb1, allowing Kxb1 and a draw. Generation eight chose Ra4 and forced mate in 13 plies even against a longest defense. The independent solver confirms that 13 plies is optimal.

**1. Ra4 Kb3 2. Rc4 Kb2 3. Rb4+ Ka1 4. Kc3 Ka2 5. Rd4 Ka1 6. Kb3 Kb1 7. Rd1#**

## Scope, verification and next decision

A single player move is one ply. The locked primary study used 16 paired seeds, five arms, eight generations and 512 plies per generation, totaling 327,680 played plies. Stalemate and rook capture draw. Simulated matches also stop after 40 plies. The exact evaluator treats infinite evasion as a draw. It fixes White's move at every White state and computes the least set of positions from which mate is inevitable. It separately tests Black. The fixed panel contains 128 of 248 reserved White starts. The final league won all panel games against generation zero and the preceding generation. Because White has a theoretical win from every start, these games alone cannot establish relative strength.

Reserved symmetry classes were excluded from starting positions, but trajectories could enter them. At generation eight, an average of only 10 White starts belonged to classes never visited. All were won by choosing known winning successors. This is weak evidence for generalization to genuinely new settings. No claims about regulation chess, Elo or human grandmasters follow.

A scorer seed-type error was fixed before any primary scores were produced. The original scorer and lock are retained. No training, randomization value or gate threshold changed. A clean replay matched trajectories, proof maps, weights and non-timing results. An independent restricted retrograde check reconstructed all 640 proof maps from histories. Two independent legal-move implementations agreed for every board. Compiled outputs matched all legal states at each checkpoint. The local lock is not external preregistration.

**Decision.** Advance to a harder sample-efficiency test with a random collector, a coverage-seeking collector and learned self-play under the same proof procedure. Keep the evaluator separate. Charge for unique legal edges and proof computation, and measure moves to fixed performance thresholds before saturation. Do not count strength gained from graph accumulation or supplied symmetry as evidence of recursive acceleration.
