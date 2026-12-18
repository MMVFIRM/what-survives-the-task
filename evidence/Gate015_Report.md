# Gate 015 | Can a player learn to reach its own competence?

**The network alone passed the ring test and failed the center test. A separate player combining learned navigation with verified routes exceeded the old ceiling in both regions.** The entry objective was easy to optimize. Winning depended on what happened after entry and whether White could handle a return to unfamiliar territory.

## Fresh-seed results

![Forced entry and forced mate by region](Gate015_Entry.png)

Each row averages 12 fresh seeds on each split. All percentages report guarantees against every legal defense. The familiar player made exactly the same move at every familiar position under all ten policies.

| Outside policy | Center entry | Center mate | Ring entry | Ring mate |
|---|---:|---:|---:|---:|
| Frozen Gate 014 player | 89.32% | 80.94% | 13.02% | 6.18% |
| Seeded random safe move | 3.93% | 2.20% | 0.70% | 0.35% |
| Distance to nearest edge | 20.50% | 15.26% | 13.42% | 6.02% |
| Entry network | 100.00% | 47.36% | 98.39% | 14.05% |
| Shuffled conversion targets | 5.70% | 3.33% | 1.75% | 0.69% |
| Conversion network | 90.99% | 81.52% | 59.74% | 26.74% |
| Verified routes plus frozen fallback | 99.89% | 99.66% | 54.39% | 46.33% |
| Verified routes plus conversion network | 99.91% | 99.88% | 80.02% | 60.02% |
| Full graph optimizing entry | 100.00% | 50.00% | 100.00% | 13.73% |
| Full graph optimizing mate | 100.00% | 100.00% | 98.96% | 96.48% |

The last two rows are evaluation references with complete outside coverage. All other navigation fits could expand only four fifths of the outside symmetry classes. The protected player follows an exact stored action at every outside position proven winning on this partial graph. On other outside positions it uses a two-ply network or the frozen fallback.

## Which test passed?

The Gate 014 ceiling fixes White's outside actions while granting perfect freedom inside familiar territory. Recomputed on fresh seeds, it was 88.94% in the center and 12.98% on the ring. Gate 015 changes the outside actions, so higher scores are possible. The ceiling is conditional on that old restriction.

Our locally locked primary criterion required the conversion network alone to exceed this ceiling by at least five percentage points in each region, with positive lower paired 95% endpoints versus the ceiling, random moves and distance. The center difference was −7.43 points [−16.66, +1.22]. The ring difference was +13.76 [+4.73, +22.18]. The overall primary test failed.

The separate protected network cleared those comparisons in both regions. It exceeded the ceiling by 10.94 points [7.37, 15.00] in the center and 47.04 [29.11, 64.40] on the ring. Ring forced wins varied from 15.45% to 94.89% across seeds. Intervals use 20,000 paired resamples of the twelve seeds in each region. They are descriptive and unadjusted for multiple comparisons.

## What did learning add beyond memory?

| Policy on starts withheld from expansion | Center mate | Ring mate |
|---|---:|---:|
| Frozen | 80.15% | 6.01% |
| Shuffled targets | 3.38% | 0.54% |
| Conversion network alone | 81.82% | 26.32% |
| Routes plus frozen fallback | 98.80% | 39.72% |
| Routes plus conversion network | 99.54% | 58.82% |

With the same stored routes, changing only the fallback to the network gained 19.10 points [16.12, 22.05] on unexpanded ring starts. The center gain was 0.74 [−0.34, 1.73]. The network alone beat shuffled targets on both sets of unexpanded starts, though this comparison cannot establish superiority over an already strong frozen player in the center.

No route fired on the first move of any unexpanded start. On average 2,127 center starts and 6,400 ring starts per seed met that criterion. They could appear as unlabelled successors. Later moves could use explored states and memory. This tests generalization to unexpanded roots within a known game. It does not establish transfer to a different game or a novel board topology.

## Why reaching the region was insufficient

The center entry network forced entry from every start, yet forced mate from just 47.36%. On the ring, the full graph entry optimizer guaranteed arrival from every start but forced mate from 13.73%. A player can enter a weak position or be pushed back out.

For the protected network only 5.01% of ring starts guaranteed a first landing from which the frozen player could finish without ever leaving familiar territory. The same player guaranteed both entry and mate from 60.02%. On about 55 percentage points of starts, White could guarantee victory even though some defensive line could force a return outside after first entry.

**One verified line.** Seed 300, White king f4, rook a1, Black king c3. This unexpanded start is a forced mate in at most 33 plies for the protected player. Against one longest defense White chooses 1. Rc1 by network. After ...Kd2 the familiar player takes over with 2. Rc7. Black immediately returns outside with ...Kd3. Stored actions guide White for moves 3 through 7. After 7...Kb2 the frozen player resumes and finishes with 17. Ra3 mate. See replay.log for every move. This illustration was selected after evaluation.

## Method, replication and cost

The original Gate 014 players were reproduced for 24 seeds. We rebuilt another 24 from fresh training roots with the same upstream pipeline. A familiar move is the Gate 012 uniform student's move with the Gate 014 priority bank of 1,024 corrections. The center holds out the four central Black king squares and scores 10,632 legal White starts. The ring holds out the entire inner 4 by 4 and scores 31,928 starts on its outer ring. The endgame has no clock or castling. Stalemate, rook capture and infinite evasion are draws.

The experiment supplied the concepts of familiarity, reachability and mate, the legal graph, geometric features and a minimax proof procedure. The player identified familiar positions it could already convert without leaving and solved the partial graph to discover forced routes. A mate proof may cross the boundary repeatedly. Unknown continuations cannot certify a win. A separate objective stops at first entry. Both produce discounted values of 0.96 raised to the proof distance in plies, with zero for unresolved states. Twelve randomized trees of depth at most ten learned each value function. Integer ReLU compilation matched quantized tree values on every fitting class. Execution checks at most two plies and never queries an external tablebase.

The fresh ring fits expanded about 34,051 outside roots and followed one frozen action per familiar root. Mean additional conversion-network storage was 1.15 MB. The protected player added about 11,845 physical route entries, or 95 kB per ring seed, for a combined 1.24 MB above the common player. Center fits used 1.14 MB combined. Training involved substantial offline enumeration. No inference speedup or autonomous invention of the objective is claimed.

An exploratory compression pass repeatedly added stored moves only where the network lacked a proof and the stored move led entirely to already proven successors. It reduced the average ring table to 4,746 entries and the center table from 8,367 to 2,939. Every legal White state's win status was preserved across all 48 players. The retained trajectories and mate lengths can differ.

| Original-seed replication | Center mate | Ring mate |
|---|---:|---:|
| Frozen | 65.04% | 4.74% |
| Gate 014 ceiling | 74.25% | 10.41% |
| Conversion network | 72.20% | 23.00% |
| Routes plus frozen fallback | 99.38% | 47.74% |
| Routes plus conversion network | 99.81% | 64.05% |

Two fixed-point procedures agreed on all 480 policies for entry and mate. The Python generator verified the legal graph. Standalone play reproduced 2,304 sampled decisions. Every policy preserved the familiar moves.

## Gate 016 proposal

Vary the fraction of outside classes exposed during training. Compare the network, certified memory and their combination on the same reserved starts across every budget. Track forced wins per observed transition and per deployed byte. This would identify how much exploration the combined result requires and whether a smaller network can preserve the learned advantage.
