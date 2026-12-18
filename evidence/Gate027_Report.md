# Gate 027 | Can a player challenge a plausible rule before it stops?

**Fail under the pre-run criteria.** Directed search recovered 700 of 960 four- and five-event laws. It beat capped sequential search by 16.46 percentage points (paired 95% interval 13.96 to 18.85) and random term selection by 58.65 points (54.48 to 62.50). It still accepted 429 of 576 out-of-grammar explanations without warning.

## Which part helped?

| Strategy | Orders 1–2 | 3 | 4 | 5 | Silent errors, 1–5 | Warnings, 6 |
|---|---:|---:|---:|---:|---:|---:|
| Gate 026 stopping | 61.98% | 95.66% | 54.86% | 8.33% | 22.15% | 25.35% |
| Sequential, capped | 77.16% | 96.01% | 94.10% | 0.00% | 16.74% | 28.82% |
| Random terms | 78.50% | 17.53% | 15.97% | 11.72% | 21.49% | 28.65% |
| Two challenges | 77.83% | 43.40% | 71.18% | 65.36% | 13.30% | 25.35% |
| Directed | 77.83% | 85.07% | 81.25% | 60.42% | 12.81% | 25.52% |
| Directed with fixed probes | 77.75% | 84.90% | 80.38% | 60.94% | 13.13% | 25.69% |
| Full search | 77.16% | 96.01% | 91.84% | 67.19% | 12.47% | 25.17% |
| Full on directed probes | 77.23% | 96.18% | 92.88% | 66.41% | 12.29% | 25.69% |

The first four numerical columns measure exact agreement on 256 clean trajectories. Sequential search spent its budget on earlier orders and early feature indices. This ordering favors some patterns. Its fifth-order zero is specific to this enumeration and budget. Directed search traded away third- and fourth-order performance to reach fifth-order terms.

Holding the shortlist fixed, directed probe selection gained 0.31 points over the designed schedule on orders four and five (−1.56 to +2.19). An exploratory replay with uniform random probe pairs recovered 659/960, giving directed selection a 4.27-point advantage (1.25 to 7.19). The designed schedule remains a strong control. The true feature was absent from the shortlist in 132 of 260 failures. In the other 128 it survived screening but lost during fitting.

## Decision criteria

The directed arm passed both pooled gain tests. Silent errors fell by 3.92 points against capped sequential (3.23 to 4.58). Among 2,880 in-grammar trials, 369 of 644 incorrect predictions escaped warning. That is 14.56% of the 2,535 unflagged trials. False warnings occurred in 70/2,236 correct trials (3.13%, within 5%).

It missed the 75% fifth-order floor and the 50% individual floor on KKRKR (41.67%). Lower orders missed the 85% pooled floor and 70% individual floor on edge_check (36.46%) and diagonal_check (59.90%). Boundary warnings missed 50%. Validation prefixes contain no checks, so a missing check interaction can escape this test. The four validation scores use fresh noise but come from a narrow set of boards.

Exact recovery and decision quality diverged. Within the grammar, directed search improved exact recovery from 74.03% to 77.64% against capped sequential. Mean excess cost when choosing among four completed histories increased from 0.00133 to 0.00190 (paired difference +0.00057, interval +0.00021 to +0.00092). This is a small adverse difference on this decision task. No chess rating or self-play improvement follows.

## Design and checks

24 frozen king-and-rook versus king players × 8 draws × 18 laws × 8 strategies gave 27,648 fits. Each player had 64 held-out starts with four continuations, separate from investigation by board symmetry. Exactness concerns behavior on this finite set. Costs use artificial event laws with Gaussian score noise of standard deviation two during investigation. The legal-move simulator permits repeated positions. Templates, grammar, ranking heuristic and confidence tests were supplied by the experimenter. Each learned rule compiles to 42 integer parameters. Intercepts are nuisance terms for noisy score fitting. Bootstrap intervals use 20,000 paired resamples of whole players, conditional on these laws, without multiplicity adjustment.

After 24 examples, eight broad probes and four targeted histories, directed search ranks higher terms by centered residual improvement against a count/pair fit. It keeps 270 plus 60 pair terms, uses a temporary fit on 34 ranked terms to choose among 16 paired templates at each of four slots by prediction disagreement, then refits with all 44 scores. The two-round challenger uses maximum disagreement with the incumbent and rescreens after two slots. Four fresh 32-turn prefixes are scored only for warnings. A training residual or validation quadratic statistic above its nominal 99th percentile triggers a warning. The validation statistic accounts for intercept uncertainty. Selection and two tests mean the combined false alarm rate must be measured.

Maximum bill was 47,001 of 48,000. Directed used 178,650 of 180,000 candidate evaluations. Sequential and random used 179,732 each. Two-round challenges used 171,280. The legacy and unrestricted references had no search cap. Feature construction, ranking arithmetic beyond candidate evaluations, template simulation and test evaluation are outside the caps. These prices do not measure CPU time. The independent audit checked 25,344 candidate prefixes for legal moves and matched lower-order statistics and replayed 7,077,888 test predictions.

## Gate 028 recommendation

Keep the search fixed. Compare the four random validation prefixes against four legal probes chosen to expose missing effects, including checks near the edge and histories matching all five-event counts while varying six-event counts. Reserve unseen laws and measure missed warnings at matched false alarm rates alongside decision regret. This isolates whether an agent can recognize when its own grammar is inadequate.
