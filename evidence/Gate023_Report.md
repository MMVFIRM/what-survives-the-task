# Gate 023 | Can two histories expose missing information?

**Rule recovery passed. The full gate failed.** The combined learner exactly recovered 749 of 768 unfamiliar rules (97.53%), compared with 242 (31.51%) for the Gate 022 rerun. But the pair test had to beat the residual test on the same data. It detected 515 of 576 count-breaking cases (89.41%) versus 571 (99.13%). The estimated gap was −9.72 percentage points, with a paired 95% interval of −12.67 to −7.12.

![Detection and recovery](Gate023.png)

## What the comparison establishes

The 131 old rules see only six totals for White turns, rook moves, king moves, checks, diagonal king moves and turns begun with the defending king on the edge. A pair with matching totals forces every count-based deterministic predictor to return the same value, including nonlinear predictors. A difference in expected score between such histories shows that those totals are insufficient, assuming stationary feedback. Individual noisy differences are compatible with chance.

Each player generated reversible four-ply excursions from starts near the edge. Two legal paths could be reordered or substituted when they preserved totals. Each trajectory used eight excursions and the same winning suffix as its partner. We selected eight pairs before observing rewards with a greedy log-determinant design that seeks diverse differences in simultaneous, adjacent and earlier/later event products. Random pairs were sampled from the same library. There were 3,072 saved pairs across both designs, reused across laws. Independent Python replay verified every prefix move, common start, matching suffix events and equality of all six totals. These are simulator experiments controlling both colors. Repeated positions are permitted, clocks and draw claims are omitted, and the procedure does not guarantee a cooperative line in a live game.

The payoff was 100 minus game cost plus independent Gaussian noise of standard deviation two. Each player started with 24 familiar games and five additional individual probes. The matched-data methods then saw both scores for each pair. Under the equal-score null, each difference has variance eight. The sum of eight squared differences divided by eight is tested against the 99th percentile of a chi-square distribution with eight degrees of freedom. Its interpretation relies on the noise assumptions. The residual test instead measures how poorly the best penalized original rule explains all 45 scores, using Gate 022's heuristic threshold. Hybrid allows either alert. When permitted, the same search fits a single added term using the same 60 supplied pair operators and integer weights as Gate 022. Models are refitted using all available evidence. Thresholds and comparison criteria were recorded locally before scoring.

## Independent tests of detection and recovery

| Law | Pair alert | Residual alert | Hybrid exact | Gate 022 rerun exact |
|---|---:|---:|---:|---:|
| Check with defending king on edge | 80.21% | 97.40% | 96.35% | 4.69% |
| King immediately followed by rook | 88.02% | 100% | 94.27% | 61.46% |
| Diagonal move before later check | 100% | 100% | 100% | 26.56% |
| Repeated checks | 2.08% | 99.48% | 99.48% | 33.33% |

There were 192 trials per law, from 24 players with eight draws each. For repeated checks the extra cost is c(c−1)/2 for c checks. This is outside the old linear bank, yet determined by one existing count. The pair test appropriately stayed quiet in 188 of 192 trials, meeting the 5% alert ceiling. The residual test correctly recognized the functional mismatch, illustrating why different tests are useful.

On the three count-breaking laws, the pair test passed the 80% pooled and 50% individual requirements. Its false-alert rate was 5/576 (0.87%) across flat, time and rook-only controls. The residual test alerted in 45/576 (7.81%). An exploratory recalibration used the minimum unpenalized residual sum of squares and a nominal 1% chi-square threshold with a fitted intercept. This conservative test detected 98.26% of count-breaking cases and alerted on 6/576 controls (1.04%). The pair test still trailed by 8.85 points [−11.81, −6.25]. Calibration did not change the original verdict.

## How much did deliberate experiment design add?

| Acquisition and decision | Exact recovery across four laws |
|---|---:|
| Original bank, designed evidence | 0.00% |
| Gate 022 broad acquisition and challenge rerun | 31.51% |
| Random matched pairs, hybrid | 91.80% |
| Designed pairs, pair test only | 66.15% |
| Designed pairs, residual only | 97.53% |
| Designed pairs, hybrid | 97.53% |
| Designed pairs, always allow expansion | 98.18% |

The hybrid cleared 75% pooled and 50% for each law. The estimated recovery gain over Gate 022 was 66.02 points [60.68, 71.22]. That comparison changes several factors, including acquisition, amount spent, refitting and acceptance rules. It cannot isolate the value of pairing. Against random matched pairs with the same refitting procedure, deliberate pair selection added 5.73 points [3.78, 7.68]. There was no equal-cost unpaired long-excursion control. We cannot establish that matching counts is necessary.

Hybrid accepted one unnecessary expansion across 576 familiar trials (0.17%), passing the 5% ceiling. Always permitting expansion produced nine (1.56%). Its exact recovery exceeded hybrid by 0.65 points [0.13, 1.17]. Alerting was much easier than recovery on the exploratory triple law charging for a rook turn after two king turns. The pair test alerted 167/192 times. None of the methods exactly recovered it. The current grammar cannot directly express that three-event conjunction.

## Costs and scope

The design spent 38,257 incremental credits on average versus 30,558 for the four-law Gate 022 rerun. Every arm stayed at or below 48,000. Prices were ten per played ply, one per screened transition and 1,000 per acquired score after the initial 24. Both plays of each shared suffix were billed. The credit budget excludes legal graph construction, arithmetic on event patterns, design optimization, fitting CPU and evaluation. No wall-time claim follows.

Exact means all 256 noiseless held-out costs matched in one trial. The same held-out set per player covers 64 start codes with four continuations each, separated by symmetry class from acquisition starts. This measures cost prediction in a familiar winning region, not improved chess strength. The hybrid's mean excess cost of picking among four visible trajectories was 0.0000203 units, versus about 0.0027 for the broad rerun. The absolute gap is tiny and tie order favors familiar games.

We verified 3,145,728 predictions across 12,288 strategy rows by replaying saved numerical weights independently. These repeated predictions are not independent samples. Intervals use 20,000 percentile draws of whole players with all paired trials retained. Files include the local design, code, control rerun, histories, compiled weights and audits.

## Gate 024 proposal

Hold trajectory lengths, score count, event diversity, refitting and total cost constant. Compare matched excursions with unpaired trajectories selected for diversity and a random unpaired control. Keep the calibrated residual test fixed. Separately test whether the learner can use persistent unexplained paired differences to justify adding a third event to its grammar.
