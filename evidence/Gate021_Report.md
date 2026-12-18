# Gate 021 | Can the agent change behavior to expose a missing rule?

## Identification

With a common limit on exploration, the adaptive player recovered 2,297 of 2,304 rules. It identified the check penalty in all 384 trials, up from four with familiar play alone. The separate threshold for deciding when to intervene added little. Always trying a directed experiment cost 2.8% less on average and got just two fewer trials right.

![Identification accuracy and resource use](Gate021.png)

| Strategy | Correct | Accuracy | Mean credits | Mean additional scores |
|---|---:|---:|---:|---:|
| Familiar only | 1,843 | 79.99% | 22,044 | 7.90 |
| Always vary randomly | 1,870 | 81.16% | 19,848 | 4.79 |
| Vary randomly on trigger | 1,873 | 81.29% | 19,774 | 4.86 |
| Always seek check | 2,277 | 98.83% | 9,162 | 2.21 |
| Always direct by disagreement | 2,295 | 99.61% | 6,430 | 1.55 |
| Direct on trigger | 2,297 | 99.70% | 6,615 | 1.67 |

The two primary adaptive advantages were 19.70 percentage points over familiar play [18.88, 20.53] and 18.53 over always varying randomly [18.01, 19.05]. Versus always directing exploration, the advantage was 0.09 points [0.00, 0.22]. The direct and adaptive players disagreed on only two final rules. The interval reaches zero. After deducting 0.10 times spending fraction, the two scores were 98.27% for always directed and 98.32% for adaptive.

Of 454 additional correct answers relative to familiar play, 380 came from the check world. Even a fixed preference for checks was strong. Repeated checks distinguish time from time plus a surcharge and produce longer, more varied games. Non-check accuracy rose from 95.78% to 99.64%. Only three of 384 flat trials triggered a completed exploration game. The adaptive errors were four edge cases, two diagonal and one rook. No tuning followed scoring.

## How it works

Each of 24 upstream players faced six stationary payoff laws with 16 fresh samples per law. We used the Gate 020 costs. Flat charges nothing. Time costs one per White move. Other laws add either one per check, one per diagonal king move, one per White turn with the defending king on an edge or two per rook move. Score equals 100 minus cost plus normal noise with standard deviation two. An unknown intercept is fitted. Each strategy saw the same 24 initial scored games for a trial. Starts, defensive randomness and score noise were paired by round. Paths diverge after action changes.

The player has a supplied bank of 131 linear cost vectors after removing aliases. At each round with posterior confidence below 97%, it generates up to 16 familiar games. If the top two rules differ by less than 3.5 score units even on their most separating game in that batch, the adaptive arm attempts one temporary exploration game. It favors the event with the largest absolute coefficient difference, using fixed ties. For up to 12 White moves, it samples among the best immediate event values while rejecting moves that could leave the known winning region after any defense. It then resumes its original policy. Some event counts are independent of the current move. Those guides lead to random tie selection.

The player chooses the largest posterior predictive variance across the batch and any completed extra game. It declines a score below variance 0.003. The highest probability final vector replaces the starting one only with at least 85% support. All 13,824 strategy decisions were independently recomputed from their purchased prefixes. The agent receives no law ID or true-error flag. Feature definitions, selection thresholds, cost bank, allowed interventions and chess verifier are supplied. Evidence of poor separation triggers action. The player does not infer a causal model of its own bias or invent new features.

## Resource accounting and uncertainty

All arms have 48,000 additional credits after the common 24 demonstrations (mean common cost 26,729). Each executed ply costs ten, each screened White candidate or inspected defensive reply costs one, and each additional terminal score costs 1,000. A reserved score budget prevents an intervention from consuming the price of its own evaluation. Partial games cost credits and provide no features. The maximum adaptive bill was 47,994. Legal graph construction, inference arithmetic, certification, deployment and evaluation are outside this incremental experiment budget. Credit prices are design assumptions. These are neither equal wall times nor evidence of universal hardware savings.

The locked criterion tests an aggregate result on these six familiar utility laws. Intervals are paired percentile intervals from 20,000 bootstrap resamples at the player level. Players reuse one game, and episodes within a player are dependent. The random variation arm generates one extra candidate per round. Gate 020's follow-up varied nearly the entire pool, so absolute rates across those experiments are not directly comparable. Protocol and code locks are local records.

## Deployment and verdict

**Pass on the locked criteria.** Both required accuracy intervals clear zero, check recovery exceeded 80%, non-check accuracy improved, and flat intervention frequency was 0.78%, below 10%. The budget, preservation, delay and nonnegative cost requirements also passed. The optional test of the trigger's incremental value was inconclusive.

We deployed the first replicate's persistent coefficients into the same eight-ply planner with frozen familiar actions and stored routes. All five reserves were previously used. These checks reuse Gate 020's fifth partition, models and acquisition logs. They assess performance on known benchmark positions under newly inferred costs. They provide no independent evidence of fresh board generalization.

Each unique policy was evaluated using two fixed-point calculations over 175,168 legal White starts in king and rook versus king. A win requires checkmate against every defense. Rook capture, stalemate and indefinite evasion draw. No clocks or castling. For the time law, all eight updates preserved every win and all win sets matched binary verification. Endpoint win rates were 100% center and 68.22% ring, unchanged from the reference. Maximum pooled mean increases on retained wins were 0.086 and 0.744 plies respectively. There were still 2,831 ring update events with delays of ten plies or more, and the largest was 28.

Across the final five nonflat environments, mean relative savings in worst-case game cost versus familiar-only were 0.252% [0.173%, 0.347%], using paired player resampling and equal weight per law. There were 31 improvements, 88 ties and one deterioration across 120 player-law pairs. Diagonal cost was slightly worse in aggregate. A more accurate objective estimate need not improve a finite-horizon policy. These savings exclude investigation costs and do not measure a return on credits spent.

## Next test

Freeze a comparison with always-directed exploration under unfamiliar utility combinations and changing costs. Test whether a learned decision to intervene improves game outcomes after accounting for acquisition. Include a fixed check preference and track rare large regressions. Use new upstream players or a new task for independent transfer evidence.
