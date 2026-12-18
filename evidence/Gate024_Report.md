# Gate 024 | What does the agent need to learn a three-event rule?

**Both primary tests failed.** Under matched interaction budgets, requiring histories to have identical event totals had no demonstrated advantage. The conditional learner recovered 66 of 576 three-event laws exactly. Searching all triple candidates every time recovered 324. The locked target was 432.

![Gate 024 primary results](Gate024.png)

## A. Which experiments helped?

| Acquisition strategy | Exact two-event recovery | Difference vs diversity, percentage points (95% interval) |
|---|---:|---:|
| Random redistribution | 96.48% | +0.13 [−1.04, 1.30] |
| Unrestricted diversity | 96.35% | Reference |
| Matched, maximize contrast | 95.18% | −1.17 [−3.26, 0.91] |
| Matched, maximize diversity | 96.22% | −0.13 [−1.43, 1.04] |
| Hypothesis disagreement | 96.74% | +0.39 [−1.04, 1.82] |

Each comparison used 768 trials and a common pair-capable fitter. Both matched strategies needed positive lower bounds over unrestricted diversity. Neither achieved one. The results leave room for small differences. All strategies shared a rich library of legal excursions. Random here means randomly arranging that inventory, so this does not establish that undirected chess play suffices.

For each player and draw, all methods received the same 24 scored games, five broad probes and 16 additional scored trajectories. In each block of four trajectories we redistributed 32 reversible two-White-turn excursions. We fixed the starting board, terminal suffixes, lengths, combined event counts and exact inventory. The matched designs also required identical six-channel counts within pairs. Each strategy chose among 32 possible arrangements per block. Random used the first draw. Diversity maximized a log determinant over count and interaction features. Matched contrast maximized a log determinant of within-pair differences. Disagreement maximized prediction variance across eight plausible pair models fitted on the first 29 histories. The strategies could change event order and the distribution of counts across individual games. These were the experimental variables.

Interaction bills matched exactly per trial and averaged 38,367 credits (range 34,213 to 41,736, ceiling 48,000). Costs were ten per played ply, one per inspected legal transition and 1,000 per new terminal score. The initial games, prior legal graph, optimization on event arrays, fitting and final evaluation were outside this budget. These prices measure environmental interaction, not CPU parity.

## B. When did the learner expand?

The primary analysis used unrestricted diversity, specified before scoring. K and R describe the moving White piece on successive White turns. Each hidden cost was one per White turn plus two for every occurrence of its three-turn pattern. Scores were 100 minus cost with independent Gaussian noise of standard deviation two.

| Pattern | Misfit alerts | Triple commitments | Exact recovery |
|---|---:|---:|---:|
| King, king, rook | 42/192 | 42 | 32 (16.67%) |
| Rook, king, rook | 37/192 | 35 | 18 (9.38%) |
| King, rook, king | 30/192 | 30 | 16 (8.33%) |

The best original or pair fit triggered a search for three-event terms when its residual sum of squares exceeded four times the 99th percentile of a chi-square variable with 44 degrees of freedom. This nominal threshold is conservative for the minimum over many models. It triggered only 109 times in 576 triple trials. The conditional learner gained 11.46 percentage points over pair-only [8.68, 14.41]. It failed the 75% pooled and 50% individual requirements. Always searching triples also fell short at 56.25%. It is therefore unlikely that lowering the trigger alone would meet the recovery target with this search and data.

On the seven simpler laws the conditional player committed to triples twice in 1,344 trials (0.15%). Accuracy fell by 0.15 percentage points from the pair-only baseline, within the two-point limit. On the four-event KKRR boundary, it escalated 84 times in 192 trials and never recovered the rule exactly. A misfit alarm is not a certificate that one extra order suffices.

The base bank contains 131 count rules. Pair search adds up to one of 60 simultaneous or temporal terms. Triple search can substitute one of 125 consecutive three-channel products. Both use integer multipliers one to three. Penalized squared error charges 4.8 per nonzero base coefficient, 24 for a pair or 36 for a triple. All use identical refitting rights. A triple compiles into a ReLU of three selected binary event indicators minus two, summed over consecutive White turns. The agent decides whether to invoke a human-supplied operator and which coefficients to store. It did not invent a mathematical grammar.

## Why the data matter

Every returning excursion moves the same White piece out and back. This forces the extra 16-turn prefixes to consist of two-turn blocks. Alternating triples cannot occur wholly within those prefixes. Even KKR can often be approximated by counting transitions from king to rook. Earlier demonstrations, probes and suffixes can still distinguish these laws. In a noiseless post-run analysis no triple was exactly mimicked on the whole acquisition set, yet the best lower-order fit on diversity histories had average root mean square error only 1.05 to 1.26 across the three laws, below the score noise standard deviation of two.

## Exploratory intervention

After the primary result, we tried legally interleaving excursions on alternating histories of the diversity arm. The middle two White moves were reordered when both affected moves and Black replies stayed legal and all six event totals were preserved in that game. Starts, lengths, Black moves, score noise, models and held-out tests were fixed. The revised generator made 4.45 swaps per 16-history batch on average. Additional legal checks cost 434 credits on average and the largest total bill was 42,301. This is an exploratory counterfactual using the same observations and noise draws under simulated payoffs, not an independent replication.

| Search | Original | Interleaved |
|---|---:|---:|
| Conditional | 66/576 (11.46%) | 100/576 (17.36%) |
| Always search triples | 324/576 (56.25%) | 401/576 (69.62%) |

The follow-up suggests both a data problem and a conservative decision to expand. Neither method passed the original pooled threshold.

## Evidence and limits

There were 24 upstream players and eight fresh draws per law. Exact means zero errors in clean costs for all 256 trajectories drawn from 64 start codes per player. Starting symmetry classes were reserved from acquisition. Intervals used 20,000 paired resamples of whole players. Independent code checked 46,080 stored acquisition prefixes and 8,110,080 cost predictions across 31,680 strategy rows. These are shared histories and repeated evaluations, not independent games. Both colors are controlled in legal simulated excursions, ignoring repetition and clocks. No online playing strength or proof of general self-modification is claimed.

## Gate 025 proposal

Design legal histories that preserve every event total and every pair statistic used by the existing bank while separating triple counts. First measure feasibility and search cost. Then compare a paired score test with the residual trigger and an always-search control under a combined budget. If exact matches are too rare, report that failure separately from identification performance.
