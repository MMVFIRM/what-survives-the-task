# When does model disagreement improve a test for missing rules?

**A controlled study of experiment selection and confidence in a king-and-rook simulator**

## Abstract

An agent can choose an experiment that exposes a missing rule and still misjudge what the result will mean. We separate those decisions in a synthetic chess endgame. Each experiment compares two legal histories that agree on every feature available to the fitted rule. A hidden cost can distinguish them. The agent buys four noisy scores. We compare methods for choosing the histories and, separately, methods for deciding whether to test a predicted direction.

On 40 held-out cost formulas, maximizing disagreement across four representations achieved 68.13% expected detection, versus 36.16% for random choice and 65.48% for a single model with the same features. Forecasts of the noisy sign improved, yet using those features to choose the test lowered detection by 0.43 percentage points relative to a fixed two-sided test. A subsequent comparison on 80 random projection laws reversed the advantage over the single model. One fixed pair had the highest mean in both sets, with an uncertain advantage over disagreement in the second.

**The most reproducible gain came from choosing informative contrasts. These experiments do not establish a general advantage for adapting the choice by model disagreement.**

![Selection methods on two evaluation sets](Gate031.png)

> Figure 1. Both panels use the same two-sided test. The panels differ in how hidden costs are generated. The fixed pair is exploratory in the first panel. Its identity was frozen before the second.

---

# 1   What can a matched experiment establish?

Consider two play histories that end on the same board. A player can count checks and rook moves and remember short sequences, yet overlook how moves interact across a longer interval. Can it deliberately pick two histories that look identical in its representation and receive different scores? If it can, the difference is evidence about the limits of an entire class of explanations.

## A finite test of representational sufficiency

Let h be a history, F(h) its feature vector and C(h) its noiseless cost. Every rule in the current class has the form g(F(h)). Call a pair matched if F(a) = F(b). For any matched pair and any g, the two predictions must agree. Thus C(a) ≠ C(b) excludes every rule in the class. Conversely, if C is constant on every set of histories with identical F, define g on each feature value by taking the common cost. This proves factorization on that domain, though a restricted model may still fail to express g.

The asymmetry matters. One true discrepancy is sufficient to refute the representation. A finite collection of negative tests can miss a discrepancy elsewhere. In particular, none of our validation probes gives check. A hidden cost that depends only on checks and elapsed time cannot produce a clean difference in this catalogue. It remains undetectable even if its effect elsewhere is large.

## A worked example from template 196

The two White move strings below use K for king and R for rook. Both return to their common start after 32 White turns and 32 Black replies. All 3,941 modeled statistics agree. Yet there are 12 pairs of king moves eight turns apart in the first history and only six in the second. The hinge formula in Section 2 assigns costs of 62 and 44. Every model using only the old statistics must give equal predictions.

> A   KKKKRRRRRKKKKKKKRKKKKKKRRRRRKKKR

> B   KKKKKKKRRRRRKKKKRKKKRRRRRKKKKKKR

## Relation to earlier work

Model discrimination through experimental design has a long history [1]. Query by committee selects observations using disagreement between models trained on shared evidence [2]. Prior work also evaluates whether uncertainty estimates survive changes in the data distribution [3]. Our contribution is a controlled comparison in which every admissible validation pair agrees on the old representation. The committee supplies possible ways the old representation might fail. The disagreement principle itself predates this study.

> Scope. The unit of scientific interest is a controlled test of a cost representation. The task does not measure chess ratings, competitive self-play or autonomous invention of a feature language.

---

# 2   Environment and evaluation split

## What is fixed

We use 24 frozen player configurations in an eight-by-eight king-and-rook versus king simulator. White and Black make legal moves. Repeated positions are permitted. Scores use artificial history costs. Six binary channels encode elapsed White turns, rook moves, king moves, checks, diagonal king moves and the opposing king's edge status. The old feature vector contains six totals, 60 pair statistics and 125, 625 and 3,125 consecutive conjunction counts of orders three through five.

A fixed learner receives 24 demonstrations, eight broad probes, four targeted histories and eight further histories selected in pairs. It fits a base cost plus at most one interaction using the earlier directed search. The chosen rule compiles to 42 integer parameters. For each of eight fresh draws per player, all methods share the first 44 observations, fitted weights and candidate set. No rule changes after validation.

## Matched experiments

There are 207 pairs of 32-turn binary king/rook sequences. Piece toggles and alternating Black king positions realize a pair on a board and return to the initial position. We instantiate each selected pair on two boards. Each ply costs ten credits and each new score costs 1,000. The four-score stage costs 6,560. Screened transitions cost one. The maximum incremental bill was 46,713 of 48,000. Initial demonstrations, feature construction, model fitting, historical training and auditing are excluded. The comparison equalizes environmental observations, not computation time.

## Forty withheld formulas

Write a(i) = 1 for a White king move and 0 otherwise, indexed from zero. Let L(t) sum a(i)a(i+t) over valid pairs. The table gives each addition to the number of turns for t = 5 through 14. These four families never train the reliability selector.

| Family | Additional cost |
|---|---|
| Offset | 2 [L(t) − L(t+2)] |
| Shift | 2 Σ a(i) cos(2πi/t + 0.87) |
| Modulated | 3 Σ a(i)a(i+t) sin(2πi/(t+1) + 0.4) |
| Hinge | 3 max(0, L(t) − 2) |

The 40 formulas yield 7,680 evaluation trials. An additional 125 earlier laws yield 24,000 training or control trials. Withholding the formulas still permits transfer through shared primitives. The shift costs, for example, are linear combinations of supplied sine and cosine features.

---

# 3   Two comparisons on shared evidence

## Why these two questions were separated

In earlier development experiments, a learner could compile supplied rules into weights, and carefully constructed histories could expose missing interactions. The strongest direction forecasts were often brittle under changed costs. Gate 030's learned test selector recovered 29.29% of hidden laws on its family-weighted metric, below 30.78% for a fixed two-sided test. Those findings motivated this study. They use related players and code and provide no independent replication.

## A. Which experiment should the agent buy?

Four ridge models predict unexplained cost from different representations. They use 64 six-move counts, 12 king-move lag counts at offsets 5–16, 28 sine and cosine projections at periods 3–16, and 14 squared Fourier magnitudes at those periods. Each model centers its training columns, divides by their standard deviation floored at 0.25, and fits centered excess cost with squared-error penalty 44 on the squared coefficient norm. Let v(j) be the four predicted cost differences for template j.

Disagreement chooses the largest standard deviation across v(j). A pooled ridge uses the same 118 features jointly and maximizes absolute predicted contrast. Other controls sample uniformly or use the earlier selector, which weights positive residual associations with six-move and lag counts. Two secondary controls maximize the absolute committee mean or root mean square (RMS). Squared RMS equals the squared mean plus the population variance. This separates large predicted effects from disagreement about them.

## B. Which test should the agent trust?

On the earlier selector's unchanged pairs, we compare two forests of 160 randomized trees with a minimum leaf size of 50. The baseline receives 15 summaries, including sign stability over 64 resamples of the 44 rows with the fitted rule fixed. The augmented version adds the four oriented model contrasts, their mean, spread and fraction positive, and the pooled contrast. This bundle tests the value of extra predictions. It does not isolate variance as the sole mechanism.

Both predict three noisy events using squared loss. The first is agreement between predicted and observed signs. The other two are rejection by the one-sided and two-sided tests. The forest chooses the test with greater predicted rejection probability before receiving validation scores. It uses neither clean labels nor the current trial's outcome. The sign probability is evaluated separately by its mean squared error against a binary outcome, the Brier score. A lower score is better.

Each cohort of 12 players is evaluated by forests trained on 12,000 earlier-law trials from the opposite cohort, weighting eight training families equally. The two primary questions use distinct decisions. Probe selection changes the histories and holds the test fixed. Test selection changes the decision rule and holds the histories fixed.

> Reproducibility. The local protocol and code hashes precede the primary scoring run. They provide an internal record, not a public preregistration. The later stress plan has its own local hash.

---

# 4   Statistical test and primary results

Each observed score equals 100 minus cost plus independent Gaussian noise of standard deviation two. Subtract the first score from the second on each board. The two differences have variance eight and common clean contrast d for the evaluated laws. Their sum divided by four gives Z with unit variance and mean d/2. Under equality the two-sided 5% test rejects for |Z| above 1.960. For a sign s chosen beforehand, the directional test rejects for sZ above 1.645.

The primary measure integrates the last four noises exactly. With Φ denoting the standard normal distribution function, two-sided power is Φ(−1.960 − d/2) + Φ(d/2 − 1.960). Directional power is Φ(sd/2 − 1.645). Calculations use full-precision quantiles. Selection uses training evidence only. Evaluators also compare actual alarms using common noise draws across strategies.

## Locked comparisons on the four withheld families

| Comparison | Difference | 99% interval | Players positive |
|---|---|---|---|
| Disagreement − random | +31.97 pp | +30.73 to +33.11 | 24/24 |
| Disagreement − earlier selector | +24.76 pp | +23.07 to +26.26 | 24/24 |
| Disagreement − pooled ridge | +2.65 pp | +1.41 to +3.96 | 21/24 |
| Reduction in Brier loss | 0.01456 | 0.01197 to 0.01734 | 24/24 |
| Augmented selector − two-sided | −0.43 pp | −0.65 to −0.20 | 7/24 |

> Table 1. pp denotes percentage points. We average draws and laws equally within family, then families equally. Intervals use 20,000 paired percentile bootstrap draws of whole players within cohorts. Five 99% intervals implement the planned Bonferroni adjustment. They condition on the selected formulas and fitted selectors. They exclude retraining variance.

**Claim A passed. Claim B failed. The full gate required both.**

Disagreement produced 68.13% expected and 68.18% observed detection. Its observed false alarm rate was 4.62% on 2,880 representable trials. The augmented selector yielded 4.51% false alarms. Both met the 6.5% cap. The added predictions reduced Brier loss from 0.23290 to 0.21833, yet expected detection fell from 43.37% under the fixed two-sided test to 42.94%. A forecast about sign and a decision about crossing a rejection threshold concern different events.

---

# 5   How much did adaptation contribute?

## Results by family

| Cost family | Earlier | Pooled | Disagreement | RMS | Fixed pair* |
|---|---|---|---|---|---|
| Offset | 46.59% | 64.15% | 68.49% | 68.96% | 77.29% |
| Shift | 33.42% | 70.67% | 66.22% | 66.28% | 60.20% |
| Modulated | 42.96% | 61.48% | 66.82% | 68.53% | 74.70% |
| Hinge | 50.50% | 65.61% | 70.99% | 72.73% | 83.56% |
| Equal-family mean | 43.37% | 65.48% | 68.13% | 69.12% | 73.94% |

> Table 2. Expected detection on identical budgets. The fixed pair was identified during exploratory analysis after the first run. Its first-panel performance is selection-sensitive.

Moving from the earlier selector to a pooled ridge gained 22.11 points. Separating the same features into four models and maximizing disagreement added 2.65 points on average. The gain reversed for the shift family. When we also resampled the ten parameter indices jointly across families, the exploratory 99% interval for the pooled comparison widened to −0.58 to +6.14 points. The conditional result does not warrant a claim across arbitrary rule distributions.

## A direct check of tailoring

For each player and draw we reassigned the disagreement policy's selected templates across laws within the same family. Averaging over all assignments preserved how often each template was used but removed the alignment with the current law. Expected detection fell from 68.13% to 64.10%. This suggests some benefit to tailoring relative to the policy's own mix of experiments. It leaves open whether a single well-chosen template can do better.

## A stronger control

We screened simple fixed designs after seeing the primary scores. Maximizing the Euclidean norm of the twelve lag-count differences chose template 196. This rule requires the catalogue alone and achieved 73.94%. Selecting a fixed template on three formula families and evaluating on the fourth averaged 73.73%. Both analyses reused the original task distribution. We therefore froze template 196 and generated new laws before assessing it again.

---

# 6   A fresh test of the fixed design

The follow-up used 16 independent Gaussian coefficient vectors per representation and 16 for their union. We standardized the feature columns across catalogue histories with a 0.25 scale floor. We rescaled each linear cost law to an RMS clean pair difference of four across the catalogue. The 80 laws, four draws and 24 players yielded 7,680 new trials. This test favors structure expressible in the supplied features and conditions the signal scale on the available experiments.

| Projection family | Fixed pair | Earlier | Pooled | Disagreement | RMS |
|---|---|---|---|---|---|
| Six moves | 39.51% | 56.43% | 47.60% | 34.61% | 34.69% |
| Lag counts | 62.14% | 42.63% | 54.63% | 53.59% | 56.52% |
| Fourier phase | 72.08% | 36.65% | 72.16% | 71.93% | 71.37% |
| Fourier energy | 73.00% | 32.36% | 80.76% | 83.58% | 85.23% |
| Feature union | 87.73% | 39.32% | 68.52% | 66.78% | 69.53% |
| Equal-family mean | 66.89% | 41.48% | 64.74% | 62.10% | 63.47% |

> Table 3. Expected detection. The primary stress contrast is disagreement minus the previously frozen fixed pair. Other contrasts in this follow-up are exploratory.

Disagreement trailed the fixed pair by 4.80 points. The paired 95% interval from −11.00 to +1.55 includes zero. It trailed pooled ridge by 2.64 points (−4.64 to −0.72) and beat random selection by 28.48 points (+24.90 to +32.04). We resampled players within cohorts and coefficient vectors within banks independently 20,000 times. These results establish neither equivalence nor a universal winner.

Disagreement had higher mean power than the fixed design for 30 of 80 laws. The fixed design performed especially well on the union of all features. The earlier selector was strongest on the six-move projections. Both observations caution against ranking methods by one aggregate alone.

## Why a fixed pair is a serious comparator

Suppose a clean contrast equals the dot product of a feature difference vector v and independent standard Gaussian coefficients. Before seeing training evidence, d has variance ||v||². The marginal Z variance is 1 + ||v||²/4. Thus two-sided detection probability increases with the norm of v even without adaptation. This argument motivates a fixed design. It does not predict the exact stress results because we normalized each coefficient draw and used several different feature banks.

---

# 7   Interpretation and boundaries

## What the evidence supports

Matched histories offer a falsifiable test of whether a supplied representation retains every cost-relevant distinction. In this simulator, designing experiments around omitted features improved detection substantially over random selection on two sets of laws. The comparison against a pooled model was sensitive to the distribution of those laws. A simple fixed design was competitive. The study found no consistent premium for committee disagreement itself.

The added model predictions improved forecasts of which direction an observation would favor. Using the augmented selector to choose between tests did not improve detection. A useful follow-up would estimate the distribution of the cost difference, including its magnitude, and evaluate the resulting decision on a new catalogue. Such work would constitute a new claim.

## What remains outside this result

The learner was given a rule grammar, diagnostic features, a template generator and Gaussian noise scale. The hidden laws are synthetic functions of the same White move sequence. The 24 players share upstream code. Formula averages reflect design choices. A new board generator, scoring process or distribution of rules could produce a different ranking. The earlier gates informed this design. No search over those earlier choices is accounted for by the five primary intervals.

The audit covered legal transitions for 158,976 candidate histories, 190,080 primary probe comparisons and 8,110,080 held-out cost predictions. No learned rule exactly recovered all 256 test predictions in any of the 7,680 withheld-formula trials. A warning identifies a possible modeling deficiency. It does not repair the rule. This work establishes no increase in chess strength, autonomous architectural expansion or recursive self-improvement.

## References and reproducibility

> [1] A. C. Atkinson and V. V. Fedorov (1975). Optimal design: Experiments for discriminating between several models. Biometrika 62, 289–303. DOI 10.1093/biomet/62.2.289.

> [2] H. S. Seung, M. Opper and H. Sompolinsky (1992). Query by committee. Fifth Annual Workshop on Computational Learning Theory. DOI 10.1145/130385.130417.

> [3] Y. Ovadia et al. (2019). Can you trust your model’s uncertainty? Evaluating predictive uncertainty under dataset shift. Advances in Neural Information Processing Systems 32.

> The companion archive includes the study protocols, simulation and audit code, inputs, records, trial tables and figure source. This is an internal research draft. Independent reproduction, a broader literature review, authorship and disclosure details remain open before submission.
