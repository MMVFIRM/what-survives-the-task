# Gate 030 | When should the agent trust its prediction?

**Fail under the locked criteria.** The learned policy detected 29.29% of hidden rules on an equal-weight average across six families. It gained 2.44 percentage points over always following the predicted direction (paired 95% interval +1.93 to +2.92). It lost 1.49 points against always testing both directions (−1.89 to −1.09). The agent rarely exercised its option to defer.

## Same evidence, different decisions

| Cost family | Trials | One-sided | Two-sided | Learned |
|---|---:|---:|---:|---:|
| Six moves | 12,288 | 28.91% | 24.86% | 28.80% |
| Lag counts | 2,304 | 40.58% | 41.71% | 42.32% |
| Periodic | 1,536 | 33.46% | 39.65% | 36.13% |
| Reverse lag, withheld | 1,536 | 25.72% | 31.58% | 30.47% |
| Phase, withheld | 1,536 | 22.66% | 34.51% | 27.28% |
| Threshold, withheld | 1,536 | 9.77% | 12.37% | 10.74% |
| Equal-family mean | — | 26.85% | 30.78% | 29.29% |
| Withheld mean | — | 19.38% | 26.15% | 22.83% |
| Representable controls | 2,880 | 4.86% | 5.07% | 4.79% |
| Check-only blind controls | 384 | 4.95% | 5.47% | 4.95% |

The representable controls measure false alarms. The check-only controls have hidden costs, but the matched probes never give check. All their alarms come from noise. Neither control enters the primary average. Averaging by family gives the 64 six-move laws the same total weight as each eight-law withheld family.

## Which criteria failed?

The learned policy met the 90% coverage requirement and the 6.5% false alarm ceiling. It preserved six-move detection within 0.11 points of the directional test. It missed the requirement to beat both fixed tests. Against the two-sided test it lost 3.52 points on periodic costs (95% interval −4.75 to −2.21) and 3.32 on the withheld average (−3.97 to −2.65), exceeding both two-point loss limits.

Gate 029 used an unsigned test that summed two squared differences. Because this design repeats one template on two boards, pooling both estimates of the same difference before testing either sign provides another useful comparison. The earlier unsigned test averaged 28.27%, below the learned policy. The pooled two-sided test was stronger. A simple policy that chose direction whenever at least 90% of resamples agreed scored 28.75%.

## Confidence under unfamiliar rules

For the exploratory subset with at least 61 of 64 resamples agreeing and unequal clean costs, direction accuracy was 98.45% on six-move trials (2,707 qualifying cases), 92.64% on lag counts (761), 69.73% on periodic rules (512), 62.10% on reversed lag (562), 53.42% on phase (468) and 67.44% on thresholds (43). The threshold estimate is particularly uncertain. These rates describe agreement with the actual sign conditional on an informative probe. They are separate from alarm rates.

On phase trials the learned policy selected the one-sided test 882 times. Among the 835 with unequal costs, it predicted the right direction 48.14% of the time. Resampling can reproduce the same systematic mistake. On threshold trials, only 8.40% of selected probes produced any true difference, limiting what a test selector could recover.

The policy deferred on five of 24,000 trials and none of the new laws. The other choices were effectively identical to a forced choice between tests. A post-run threshold sweep raised the deferral cutoff from 7.5% to 15%. Equal-family coverage fell from 99.99% to 93.37% and detection fell from 29.29% to 28.20%. Mean simulated savings rose from 0.36 to 435 credits per trial. The sweep is exploratory. The score measures predicted alarm frequency, which can be low even when a model is correct. It has no direct training target for ignorance.

## Design and limitations

24 frozen king-and-rook versus king players, eight fresh draws each and 125 synthetic scoring laws produced 24,000 fits. All policies shared the Gate 029 probe choices. Each player had 256 clean test continuations separate from investigation starts by symmetry. The simulator permits repeated positions. The underlying learner and rule weights stay fixed during validation. The experiment measures detection of missing structure, with no update to playing strength.

The 44 training scores have independent Gaussian noise of standard deviation two. A diagnostic predicts a sign from residual associations with six-move and lag counts. We resampled the 44 rows 64 times with the fitted rule and selected template held fixed. Agreement measures stability conditional on those choices. Resampling does not simulate new experiments. A forest of 120 randomized trees with a minimum leaf size of 65 predicts the noisy alarm rates for both tests from 15 training-only features. Each fold trained on 9,696 old-law trials from the opposite 12-player cohort. Selection used no validation outcomes from the evaluated cohort. The three new families were excluded from both training sets. Training weights each trial equally, so six-move cases account for 64 of the 101 old laws. This differs from the equal-family evaluation and may affect transfer.

The policy chooses the larger estimated alarm probability and defers if both are below 7.5%. Each test uses the same four fresh validation scores, organized as two matched pairs. The predicted sign times the sum of the two score contrasts divided by four is standard normal under equality. The one-sided cutoff is 1.645. The two-sided test uses absolute value above 1.960. Decisions were evaluated by offline replay with the current trial's four outcomes hidden from the selector. All scores were generated for comparisons. Savings assume skipping validation on a deferred deployment trial. Deferrals count as misses on hidden laws.

The withheld families use lags or periods 5–12. Reverse lag subtracts twice the number of king-move pairs at the specified offset. Phase adds twice the sum of cosine weights at king moves, starting at turn index zero. Threshold adds eight once a lag count reaches four. All three modify elapsed turns. They share movement primitives with training. Generalization beyond this setting remains untested.

Intervals resample whole players 20,000 times within cohorts and hold the learned policies and law sets fixed. They exclude uncertainty from retraining or choosing new families. The observed maximum bill was 46,903 of 48,000 credits. Historical training, resampling and offline computation are separate from the interaction budget. Independent audit verified transitions covering 158,976 candidate histories, 6,144,000 test predictions and 24,000 validation rows, including test decisions and costs.

## Gate 031 recommendation

Train the selector on the consequences of trusting a wrong sign. Compare ordinary row resampling with predictions from competing representations, including reversed and phase-shifted hypotheses. Use family-balanced training and keep the pooled two-sided test as the fallback. Reserve new law families and require a gain over that fallback. Give deferral an explicit cost and value so the agent can learn whether buying four scores is worthwhile.
