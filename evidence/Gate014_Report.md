# Gate 014 | Can rules replace remembered corrections?

**Rule compression failed. Selective memory worked on one split.** The rule-only players recovered none of the average gain from storing 1,024 corrections. The largest new result was at the smallest planned budget. With 32 carefully chosen entries, the center forced-win rate rose from 8.93% to 52.64%. The same intervention raised the ring rate from 3.91% to 4.66%.

Each result averages twelve paired seeds. White has a king and rook against a lone king. White must force mate against every legal defense. Rook capture, stalemate and indefinite evasion count as draws. The game has no clocks or castling. Each center seed excludes the four central Black king squares from training and tests 10,632 White starts. Each ring seed excludes the entire inner 4 by 4 and tests its outer ring of 31,928 starts. Play can cross the boundary in either direction. Both benchmarks were used in earlier gates.

## Main results

| Two-ply player | Center | Ring |
|---|---:|---:|
| Original student | 8.93% | 3.91% |
| Proposed rules before challenge | 0.00% | 0.09% |
| Surviving rules, no memory | 8.93% | 3.91% |
| 32 priority corrections | 52.64% | 4.66% |
| 1,024 priority corrections | 65.04% | 4.74% |
| Rules plus residual memory under 8 KiB | 64.90% | 4.74% |

The locally locked pass test required at least 80% of the memory gain and a positive lower paired 95% endpoint over the original player in each split, using fewer than 8,192 supplemental bytes and no stored examples. The mean gains from rules alone were zero. The mixed system still stored an average of 949 center entries and 943 ring entries. It provides no evidence that rules can replace the bank.

## Which decisions deserve storage?

![Forced wins by correction budget](Gate014_Memory.png)

| Entries | Extra bytes | Center priority | Center gap | Center random | Ring priority | Ring gap | Ring random |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 256 | 52.64% | 14.37% | 9.17% | 4.66% | 4.58% | 4.17% |
| 64 | 512 | 56.99% | 52.85% | 9.37% | 4.66% | 4.66% | 4.18% |
| 128 | 1,024 | 57.00% | 58.21% | 13.07% | 4.66% | 4.66% | 4.22% |
| 256 | 2,048 | 58.61% | 60.36% | 18.99% | 4.77% | 4.66% | 4.33% |
| 512 | 4,096 | 62.94% | 60.90% | 24.67% | 4.77% | 4.67% | 4.41% |
| 1,024 | 8,192 | 65.04% | 65.07% | 38.20% | 4.74% | 4.73% | 4.59% |

Priority ranks verified single-move repairs first and orders entries within priority levels by the teacher's score gap. Gap alone takes the largest differences between the teacher's best move and its score for the student's move. Random uses one seeded permutation of strict disagreements per seed. Storage counts two 32-bit codes per entry beyond the shared network, with symmetry handled by the player.

On center starts, 32 priority corrections recovered 77.9% of the gain of the 1,024-entry bank using 3.125% of its storage. Their advantage over the original student was 43.71 percentage points [28.96, 57.75], and over gap alone it was 38.27 [22.87, 53.76]. By 64 entries the advantage over gap alone was 4.14 [−3.44, 13.71]. The effect depends on budget. Priority32 ranged from 0.5% to 92.4% across center seeds. Intervals use 20,000 paired bootstrap resamples of seeds, with no multiplicity correction. These describe variation on the fixed benchmark.

## What the agent learned and rejected

We supplied geometry, response counts, the existing student's move scores, a decision-tree search space and a rejection test. The learner chose combinations of conditions from candidate moves at the top 1,024 correction roots. It then compared proposed decisions with the original student's on a random 75% of the other allowed canonical roots. A path survived with at least three strict improvements and more improvements than degradations. The remaining quarter supplied a local audit. This separation concerns the supplemental rule stage only. The base player and teacher previously trained in this region. Training search caps exits at the original hybrid estimate of the preceding position.

The learner generated 352 positive decision paths across the fits. Three center paths survived. No ring path survived. In the local audit the unchallenged proposals improved 3,894 decisions while worsening 36,214 by the restricted teacher's ranking. The challenged set improved nine and worsened three. The three surviving paths corrected only 27 of the 12,288 center bank entries. Rejection protected the original policy but was too selective to preserve the benefit of memory.

Each integer threshold compiles to a difference of two ReLUs. A further ReLU implements conjunction along a decision path. An acceptance bit gates its proposed move, with fallback to the student. All candidate paths remain in the packed representation so a rejected winner cannot silently promote a different path. The supplemental rule arrays averaged 597 bytes for center and 645 for ring. Inference requires no teacher or bank. Rejected rules and training records remain available for inspection in the research package.

## Exploratory follow-ups

**Smaller budgets.** One, two, four, eight and sixteen priority entries gave 12.34%, 20.19%, 25.32%, 41.40% and 49.48% center wins. At 32, randomizing exact ties gave 52.63%. Shuffling within verification levels and ignoring score gaps gave 10.99%. This supports testing the combination of verification and ranking on fresh seeds.

**Learning when to defer.** A second tree used both the original and proposed move features. It learned from bank and challenge examples, with a separate portion of challenge roots reserved to reject poor overrides. It achieved 7.25% in the center and 3.89% on the ring. No rule-only rescue emerged.

**How much can familiar positions fix?** We froze every White move outside familiar territory and allowed any legal White move inside it. Solving this modified game exactly gave an average upper bound of 74.25% for center starts and 10.41% for ring starts. Even treating first entry into familiar territory as an immediate win, or winning by mate before entry, yielded only 74.46% and 10.48%. On most ring starts Black can keep play away from useful corrections or otherwise avoid defeat. This bound applies to familiar-only interventions with the frozen outside policy. Rules that change outside moves can exceed it.

## Integrity and next experiment

All 528 primary policies were checked by reverse propagation. The base, raw, challenged, mixed and 1,024-priority policies also matched forward fixed-point verification, as did the smaller priority prefixes including 32 and 64. The two solvers agreed on every White state for the regional upper bounds. Legal moves agreed with an independent Python generator. Standalone inference matched 585 sampled decisions. Gate 013 baseline and priority-bank counts reproduced on every seed. No training or inference time advantage is claimed.

**Gate 015 proposal.** Freeze all decisions in familiar territory. Train a separate rule that predicts which moves can force entry into it against every reply. Compare adversarial reachability, ordinary distance to the boundary and random interventions with the same budget. Score both entry and eventual mate on fresh seeds. A player can cross the boundary and still lose its advantage.
