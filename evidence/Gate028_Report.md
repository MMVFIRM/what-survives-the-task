# Gate 028 | Can an agent expose the limits of its own rule set?

**Fail under the original criteria.** The agent chose revealing experiments substantially more often than either matched control. Its four noisy scores rarely provided enough evidence to reject the rule set. The 50% detection target exceeded the statistical power of the chosen test even under ideal pair selection.

## What happened

The experiment used 24 frozen king-and-rook versus king players, eight fresh draws and 79 cost laws. The primary set contains all 61 six-move binary patterns absent from Gate 027. The three previously tested patterns and 15 representable controls were scored separately. There were 15,168 fits and 75,840 validation outcomes. Every strategy shared the same learned weights and score noise for each trial. Each fit was evaluated on 256 clean continuations from 64 starts separated by symmetry from investigation starts.

| Validation method | Clean difference on new laws | Raw alarm on new laws | Alarm on representable laws | New-law detection at matched 4.97% false alarms |
|---|---:|---:|---:|---:|
| Adaptive matched pairs | 52.36% | 14.10% | 5.10% | 13.81% |
| Fixed diverse pairs | 24.59% | 9.06% | 5.10% | 8.82% |
| Uniform matched pairs | 13.40% | 7.45% | 5.10% | 7.22% |
| Random histories | — | 28.30% | 13.96% | 6.81% |
| Check-rich replay | — | 9.67% | 8.51% | 5.25% |

A clean difference means at least one pair had unequal noiseless costs despite identical features through order five. Only the evaluator saw these clean costs. Unmatched histories can differ under existing rules, so this measure does not apply. Random histories caught more raw errors but frequently flagged laws the grammar could express. Those alarms may indicate a poor fit within the grammar. A matched-pair difference specifically tests the grammar.

The adaptive approach gained 38.96 percentage points in clean differences over uniform pairs (95% paired interval 37.87 to 40.10). At matched empirical false alarms it gained 6.59 points over uniform (5.93 to 7.27) and 7.01 over random (6.17 to 7.86). Thresholds were estimated on the pooled 2,880 representable controls and held fixed for 20,000 whole-player bootstrap resamples. These descriptive comparisons condition on the thresholds and laws. They do not establish calibration on a future population.

## A concrete counterexample

For player 200, draw 4, one selected pair on the KRKKKK law was

- RRKKKRKKKKRKKRKRRRKKKRKKKKRKKRKR
- RRKKKKRKKRKKKRKRRRKKKKRKKRKKKRKR

K and R indicate White king and rook moves. The sequences start and end on the same board. The first has two KRKKKK windows and the second has none. Every feature in the fitted grammar agrees, yet the clean costs are 36 and 32. The second selected pair also differs by four. Noise reduced the combined observed test statistic to 0.165, below 5.991.

## Why the gate failed

- The adaptive test raised 1,651 alarms in 11,712 new-law trials. In 6,132 trials at least one clean difference existed. Only 1,388 of those triggered an alarm. A further 263 alarms arose without a clean difference. Detection by law ranged from 3.13% to 22.92%. None reached the 25% floor.
- The nominal 5% test flagged 147 of 2,880 representable trials (5.10%), three above the cap. This small excess is consistent with sampling noise. The three previously studied laws yielded 14.93% detection. The original Gate 027 combined training and validation warning on random histories gave 24.99% on new laws and 12.22% on representable laws.
- All 94 available template pairs have absolute count differences of zero or two for each binary six-move pattern. Eight patterns never differ in this catalogue, including both constant sequences. This is a limitation of the supplied catalogue. No claim of general impossibility follows.
- Score noise has standard deviation two. A pair difference has variance eight. With two independent pairs the sum of squared differences divided by eight follows a noncentral chi-square distribution with two degrees of freedom and noncentrality at most four. At the nominal 5% cutoff the best possible expected detection for this test is 41.54%. The pre-run 50% goal was poorly chosen. The realized design predicts 14.27%, close to 14.10% observed.

## What more evidence could buy

Holding pair choices fixed, independent rescoring projects 24.26% detection with eight total scores, 40.05% with 16 and 52.49% with 32. These are analytical projections. Even with cached histories, 32 scores would cost 72,435 credits on average against the 48,000 cap. Repeated scoring alone approaches 54.74% including false alarms. More diverse probes are necessary for broader coverage.

## Scope and verification

The frozen Gate 027 search scored 178,650 candidates. The diagnostic ranks 64 supplied six-move features by negative standardized association with training residuals. It selects two diverse pairs weighted toward positive evidence for cost increases. Template construction and arithmetic are offline. The agent was given the next feature family, paired test and legal toggle construction. It chose experiments autonomously within that design. The environment allows repeated positions and scores synthetic costs. No new rules were installed.

The largest bill was 47,007. Independent replay verified 72,192 candidate histories for move legality and equality of modeled statistics within pairs, 45,504 paired test results and 3,883,008 held-out cost predictions. Exact recovery was 76.77% inside and zero on the new laws. Mean regret for choosing among four continuations was 0.00182 and 0.00405 respectively. Validation could only warn, so every strategy made identical choices. This experiment provides no evidence of improved playing strength.

## Gate 029 recommendation

Keep the four-score budget and separate two questions. First, search for higher-contrast legal pairs with an expanded generator, measuring attainable power before scoring. Second, reserve an independent evaluation set to test a directional statistic whose sign and weights are chosen from training residuals alone. Include laws outside the supplied binary-window family. Retain the Gate 028 test and a uniform control to isolate what helped.
