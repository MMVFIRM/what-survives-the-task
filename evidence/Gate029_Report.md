# Gate 029 | Can a predicted direction make four scores more informative?

**Fail under the locked criteria.** At the same four-score budget, directional testing almost doubled detection on six-move costs. The required gain on withheld periodic costs failed. The new method lost 4.62 percentage points there, with a paired 95% interval from −6.97 to −2.08.

## Results

| Hidden cost family | Trials | Gate 028 | Gate 029 probes, unsigned | Gate 029 directional | Correct sign when costs differ |
|---|---:|---:|---:|---:|---:|
| Six consecutive moves | 12,288 | 15.06% | 21.22% | 28.98% | 95.80% |
| King moves a fixed lag apart | 2,304 | 21.31% | 35.94% | 37.93% | 82.15% |
| Withheld periodic costs | 1,536 | 36.59% | 35.03% | 31.97% | 66.84% |
| Check-dependent controls | 384 | 5.99% | 5.99% | 6.25% | Undefined |
| Representable controls | 2,880 | 5.21% | 5.21% | 5.66% | Undefined |

Detection means flagging a discrepancy. The last row measures false alarms. All Gate 028 comparisons are fresh paired runs. The new catalogue increases the number of matched pair templates from 94 to 207. Every six-move pattern has at least one revealing pair. All selected probes match every feature in the current grammar through order five.

### What improved

On six-move costs, 3,561 of 12,288 trials raised an alarm. The gain over Gate 028 was 13.92 points (95% interval 13.18 to 14.68), over the same histories tested without direction 7.76 points (7.23 to 8.29), and over random pairs with predicted direction 21.66 points (20.81 to 22.57). At matched empirical false alarms of 4.97%, Gate 029 detected 27.93% versus 14.70% for Gate 028. The 25% floor and all three comparative criteria passed.

Selection and detection are different. The directed arm produced a real difference in 5,191 trials (42.24%), below Gate 028's 53.94%. It predicted the correct direction in 4,973 of those 5,191 trials, clearing the 65% conditional floor. Across all trials, 40.47% had a correct nonzero direction, 1.77% a wrong direction and 57.76% no difference. A policy restricted to six-move diagnostics did better within that family (31.27%) but fell to 19.66% on lag costs. Expanding the catalogue alone with Gate 028 selection raised six-move detection to 18.96%.

### Where transfer broke

The diagnostic received lag counts and six-move counts. The eight periodic formulas were withheld. They are related to lag correlations mathematically, so this tests a new scoring formula within the same underlying move data. The 20% absolute periodic floor passed. The comparison against Gate 028 failed even at matched false alarms (31.77% versus 36.26%). Holding the chosen histories fixed, committing to a direction lowered detection by 3.06 points (95% interval −4.75 to −1.37). On the same periodic trials, the original catalogue with directional selection scored 38.80%, showing that extra options can also hurt.

An exploratory Gaussian power calculation holds the selected pairs fixed. Giving the agent the true sign would raise expected detection from 31.83% to 41.75% on periodic costs. On six-move costs it would raise it only from 28.50% to 29.46%. These are analytical estimates using evaluator knowledge. The check controls expose a separate limitation. All validation histories lack checks, so none can reveal check-dependent costs. All 24 check alarms came from noise.

### Experimental design

24 frozen king-and-rook versus king players × eight new draws × 101 laws gave 19,392 learned rules. Seven validation methods share the same fit, training data and noise per trial, giving 135,744 validation results. The agent observes noisy scores of 100 minus cost with independent Gaussian errors of standard deviation two. After 44 observations the frozen Gate 027 learner supplies residuals. The diagnostic ranks 64 binary six-move counts and 12 counts of king moves separated by 5–16 turns. Positive standardized associations with excess cost are raised to the fifth power. The agent takes the template with the largest absolute weighted predicted difference and commits to its sign before observing validation scores. It uses that template on two boards.

For each pair, subtract the first score from the second. Multiply by the predicted sign and sum over two pairs. Division by four gives a standard normal statistic under equality. Reject above the one-sided 95th percentile. Unsigned methods sum squared pair differences divided by eight and use a chi-square test with two degrees of freedom. The observed control rate, 163/2,880, lies within the predeclared 3.5–6.5% band around nominal 5%. The empirical matched comparison estimates each threshold on pooled controls. Intervals are percentile bootstraps of 20,000 paired resamples of whole players, conditional on laws and thresholds. They do not adjust for multiple comparisons.

The six-move laws add twice the pattern count to elapsed turns. Lag laws add twice the count of matching king-move pairs. Withheld costs add half the squared magnitude of the king indicator's Fourier sum for periods three through ten. Check controls add the cubed check count divided by ten or the squared edge-check count. Signal magnitudes differ across families. Comparisons within families are most informative.

Preflight calculated a 66.44% mean detection rate for perfect template choice and sign on six-move laws. The best absolute count difference is three on eight patterns and two on the rest. The test used 178,650 model evaluations and 76 diagnostic associations. Maximum interaction cost was 46,564 of 48,000. Offline catalogue construction, feature arithmetic and auditing are separate. The audit checked legality using all transitions of the two-square constructions covering 158,976 histories, lower-order equality, all 135,744 test statistics and 4,964,352 held-out cost predictions.

### Interpretation and next test

Validation only raised warnings. No learned weights changed afterward. Exact cost prediction on all 256 held-out continuations was 77.43% for representable laws and zero on outside families. Mean excess cost when choosing among four complete continuations was 0.00202 on controls, 0.00443 on six-move costs, 0.01598 on lag costs and 0.03733 on periodic costs. This simulator allows repetition and synthetic costs. It measures no change in competitive chess strength.

For Gate 030, estimate sign stability by resampling only the 44 training observations. Before validation, choose a directional test for stable predictions and an unsigned test otherwise. Compare against both fixed policies on the same probes, keep the budget and add fresh withheld laws. Test whether choosing when to trust a direction preserves the six-move gain while recovering periodic performance.
