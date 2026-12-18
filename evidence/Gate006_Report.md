# Gate 006 | Can a learner afford to keep what it learns?

**Functional pass across 12 rounds.** Targeted verification cut cumulative errors by 84.6% relative to the starting networks and retained 8,018 of 8,030 previously corrected state-round cases. Pruning reduced average final neural payload by 33.8% with identical outputs. The symbolic implementation delivered the same decisions as both neural versions and had the best cost-adjusted score. For this workload, retain the symbolic rules and compile only where a deployment requirement justifies it.

## Main scorecard

Each of 24 streams ran for 12 rounds. Each row covers 1,179,648 state-round decisions, including queried states. Final sizes and times are means over 24 endpoints. Lower loss is better.

| Method | Cumulative errors | Final errors | Mean final KiB | Final ms / 4,096 states | Mean loss |
|---|---:|---:|---:|---:|---:|
| Frozen prior | 9,504 | 866 | 0.55 | 0.096 | 33.04 |
| Latest-label table | 3,288 | 225 | 4.00 | 0.003 | 11.67 |
| Adam with replay | 4,539 | 361 | 20.30 | 1.129 | 17.14 |
| Compiled, refit on all answers | 1,591 | 150 | 20.54 | 2.538 | 6.31 |
| Compiled, random verification | 1,591 | 150 | 20.54 | 2.560 | 6.31 |
| Compiled, targeted verification | 1,460 | 122 | 21.68 | 2.629 | 5.90 |
| Targeted, pruned | 1,460 | 122 | 14.34 | 1.778 | 5.72 |
| Targeted, symbolic | 1,460 | 122 | 0.69 | 0.488 | 5.13 |

The last three arms share one stream of accepted changes. Agreement is an implementation check. They are not three independent learning successes. The targeted learner beat the frozen and Adam baselines on all 24 streams. Against unverified compilation it won 12, tied nine and lost three. It beat the table on 23 and tied one. Only four targeted networks ended perfectly correct. Short-horizon accumulation is established here. Indefinite convergence remains open.

## What was learned and what was retained?

A previously repaired state enters retention accounting after an update changes an incorrect answer to a correct one. It stays eligible in later rounds until its required answer changes. A persistent loss counts in each affected round. A reversal ends that retention obligation. Measurements are correlated within a stream.

| Method | Retained / eligible | New stable-state regressions | Newly changed cases corrected / opportunities | Unqueried subset corrected / opportunities |
|---|---:|---:|---:|---:|
| Latest-label table | 6,175 / 6,175 | 0 | 672 / 1,777 | 0 / 1,105 |
| Adam with replay | 6,010 / 7,040 | 961 | 672 / 1,742 | 152 / 1,098 |
| Unverified compilation | 8,082 / 8,116 | 75 | 1,301 / 1,849 | 478 / 1,026 |
| Targeted verification | 8,018 / 8,030 | 14 | 1,282 / 1,845 | 197 / 760 |

Retention and acquisition tell different stories. A lookup table retained every recorded repair but could not extrapolate. Targeted verification made fewer regressions and corrected fewer unseen changes than unverified compilation. It spent queries on the proposed changes themselves, leaving a different set of unqueried states. The unseen fractions cannot isolate learner quality. Even including queried cases the targeted learner corrected only 69.5% of newly changed states where the incoming prediction was wrong.

## What caused the gain?

The full targeted package reduced errors by 131 (8.2%) versus unverified compilation. It selected 329 directed probes and vetoed 34 proposals. On each identical incoming model and targeted log, refitting on all observations instead of checking the frozen proposal would have produced 1,465 errors versus 1,460. This one-step comparison does not propagate alternate updates.

A separate post-scoring experiment propagated the refits for all 12 rounds while keeping the targeted sampling policy. It produced 1,484 errors, 24 more than verification. The difference came from one stream, with 23 ties. Random verification tied unverified compilation. These results favor directed queries. Evidence for a distinct benefit from vetoing updates is weak.

## Stream design and budget

The first 24 Gate 005 prior networks each began a fresh stream. Each event toggled a subset of the current ground truth, permitting overlap. The order was near, interior, coupled, incomplete corner, near, idle, incomplete corner, coupled, reverse round 1, interior, reverse round 5, idle. Each idle round still allowed learning from environmental queries. Aggregate targeted errors by round were 40, 47, 75, 105, 147, 72, 105, 162, 170, 199, 216 and 122. The final decline partly reflects an extra round of repair without a new shift.

Each adaptive learner used 256 distinct labels per round. Its own previous predictions directed the first 208 via the frozen Gate 005 explorer. The last 48 were uniform for the table, Adam, unverified and random-check arms. Targeted verification spent up to 48 on half the proposed unseen flips, rounded up, filling the balance uniformly. A contradiction triggered memorization of observed discrepancies. The unverified arm still enforces consistency on its fitting data. Learners never received event descriptions, trigger states or evaluation labels. Seeds were paired, but different histories produced different samples. The full input space was known and cheap to enumerate.

The gradient comparison is a single 12–64–64–1 ReLU classifier predicting the residual against the frozen base. It takes 48 Adam steps at 0.003 per round using 64 current and 64 replay samples per step. Replay contains the latest label per previously observed state. This is one practical baseline, not a general ranking of optimization methods. The shared collector computes an unused candidate for the table and Adam arms. Their search timings include this overhead. Candidate and veto fields for non-verifying arms are diagnostics only.

## Architecture and costs

The frozen compiler translates each accepted correction into a ReLU module. A fixed parity computation combines the base with accumulated toggles. No opaque pretrained weights are overwritten. Pruning cancels duplicate toggles and combines explicit point corrections by symmetric difference. The pruned implementation recomputes its reduced bank each round. Average final module count fell from 12.46 to 6.63. Dense weight multiplications per state, including the final parity sum, fell from 5,169 to 3,453. These estimates omit nonlinearities.

The locked loss per round equals full-domain errors plus deployment KiB divided by 16 plus full-domain inference milliseconds divided by 10. The frozen reference averaged 33.04 versus 5.90 targeted. The exchange rates are illustrative. Under tenfold cost penalties the symbolic, pruned and table losses were 5.65, 11.62 and 13.92. At fiftyfold they were 7.99, 37.84 and 23.93. Symbolic rules remained the cheapest way to serve the verified policy in these tests.

Bytes count dense float32 parameters and parity coefficients for neural networks, compact JSON for symbolic rules, and a byte per state for the table. These are deployment payloads, excluding framework overhead, replay, working buffers and the training history required for future pruning. Batched inference is the median of five warmed single-threaded NumPy calls on all 4,096 inputs. The table uses direct integer indexing. This is implementation-specific. Average targeted search took 3.29 ms per round. Applying the update took 0.29 ms unpruned, 1.55 ms pruned and 0.05 ms for symbolic serialization. No claim about edge-device latency follows.

## Decision and reproducibility

The local protocol required at least 25% fewer errors than frozen, at least 95% retention, higher cost-adjusted utility and exact neural equivalence. All passed. The separate verification package and 10% pruning criteria passed as defined. Neither criterion establishes a general advantage over symbolic execution.

A clean rerun reproduced all non-timing score fields, query transcripts and saved payloads byte for byte. A separate replay decoded corrections, retrained the gradient arm, checked 2,304 decisions at the arm-round level and verified 168 final artifacts. The lock is local and precedes scoring. The replay, score summaries and propagated-refit comparison are supplementary.

For Gate 007, randomize stream order, match active and symbolic budgets, and test whether accumulated rules reduce the probes needed to learn related future shifts. Include unrelated shifts as a control. Charge for search, updates and retained memory, and report the fraction of streams meeting a target error rate before a fixed deadline.
