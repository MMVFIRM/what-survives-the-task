# Does a complete learning cycle pay for itself?

**Unification Gate 001   /   Functional success, economic gate failed**

The agent discovered rules from noisy observations, reused structure, challenged incorrect explanations, added a missing interaction and compiled the result into executable weights. On 24 recurring lifetimes it reproduced 474 of 480 supported functions exactly. Six failures comprised two abstentions and four accepted rules that missed a nonlinear exception.

Its main economic advantage was small. The integrated learner saved 2,372 of 120,812 observations against the same compiler and acquisition engine starting from scratch. That is 1.96%, below the 10% requirement. The integrated learner used fewer observations in all 24 paired recurring lifetimes, but 13.12% more on streams of fresh maps.

![Observation ledger](U001.png)

## What the comparison establishes

Keeping useful input structure helped on small changes. Searching for a matching structure on every task spent most of that benefit. At the declared prices, total cost fell 1.64% in recurring streams and rose 13.49% in fresh streams. An otherwise identical symbolic learner acquired exactly the same evidence, achieved identical recovery and cost less. A simpler bank without differential search also beat the complete architecture.

> The main run tested 24 paired lifetime seeds, two conditions, 22 tasks per condition and nine learners. The last two tasks in each stream were outside the supported grammar. A separate follow-up used 24 fresh seeds. This study measures a bounded synthesis system with known task boundaries and direct state queries. It does not measure competitive chess strength or recursive acceleration.

---

# 1   The experimental bridge

The earlier geometric experiments asked whether structure is cheaper to check than to rediscover. Weight space programming asked whether a recovered rule can execute as a neural network. We linked these questions in one learner with a persistent bank. We implemented a new bounded solver and retained the original Gate 000 compiler and float32 runtime.

## A noisy environment with a known starting point

The learner can set any of twelve binary switches. The low four bits form an address s. Each of eight high bits can XOR an unknown four-bit column into that address. An unknown table T maps the resulting address to one output bit. In exception tasks one pair of high bits, when both active, adds another unknown XOR mask. Each observation independently flips with probability 2%. Each learner may purchase at most 640 raw observations. Clean truth is withheld during learning.

The known low-bit section and the absence of a nonzero translation symmetry in T are strong priors. They make it possible to identify a shift by comparing outputs. The learner receives a task boundary but no description of what changed. The twenty supported tasks include five newly drawn maps, three new tables, two one-column edits, two one-entry table edits, two coordinate permutations, three exact returns and three nonlinear exceptions. The fresh condition redraws every map and preserves the three exception positions. All seeds use the same event order.

## Acquisition, challenge and deployment

The learner measures the 16-entry section, using three repeats per input and four more on disagreement. It tries retained column maps and their one-column neighbors, selecting probes to split the surviving candidates. It tests a proposed linear rule against new observations. If needed it reconstructs each column from unit interventions. The all-high shift must equal the XOR of the columns under linearity. A discrepancy triggers a search over 28 conjunctions. The learner uses interventions to locate the pair, then checks the fitted rule on 24 sampled states and all acquired labels. These checks can miss exceptions.

Successful rules compile into dense ReLU networks. A verified exact match may reuse a stored network. The bank holds at most four rules and moves accepted rules to the front. Deployment uses 256 states per task. After decisions are frozen, an evaluator checks all 4,096 inputs. A single incorrect output fails exact recovery. Abstention counts as a miss and contributes chance-level balanced accuracy.

---

# 2   What integration cost

| Recurrent tasks | Exact / 480 | Labels | CPU ms | KiB | Cost |
|---|---|---|---|---|---|
| Unified compiled | 474 | 246.75 | 2.19 | 53.87 | 248.99 |
| Cold compiled | 478 | 251.69 | 1.46 | 0 | 253.15 |
| Cold symbolic | 478 | 251.69 | 0.72 | 0 | 252.41 |
| Retained symbolic twin | 474 | 246.75 | 1.37 | 0.04 | 248.12 |
| Fixed-order probes | 478 | 283.41 | 2.13 | 54.04 | 285.59 |
| Observation replay | 474 | 240.16 | 1.89 | 0.54 | 242.05 |
| Bank without local search | 474 | 240.27 | 1.56 | 53.94 | 241.89 |
| Linear grammar only | 406 | 233.45 | 2.05 | 51.48 | 235.54 |
| Continual Adam MLP | 0 | 640.00 | 15.21 | 11.50 | 655.23 |

> Table 1. Values other than exact totals are means per task. KiB counts retained array or encoded payload after the task. Cold models are discarded after deployment. The neural baseline reached 53.61% balanced accuracy. It lacked the structural priors of the other learners, so this comparison cannot establish general superiority over gradient training.

## Cost model and sensitivity

The declared cost in millisecond equivalents is CPU time plus one per observation plus 0.001 per retained KiB per task. CPU includes simulated oracle lookup, fitting, verification, maintenance, compilation and deployment. Environment creation, exhaustive evaluation, logs and file serialization are excluded. These are scenario prices. If obtaining a label has no additional cost, the integrated learner is more expensive than cold acquisition. Its recurrent crossover is about 0.159 ms per observation at the stated memory price.

The unified learner spent 0.649 ms compiling and 0.137 ms deploying on average. The symbolic twin deployed in 0.018 ms on this CPU and saved 0.869 cost units per task overall. Neither measured speed nor storage favored dense weights here. The full bank retained an average of 53.87 KiB versus 44.4 bytes of packed rules for the symbolic twin. Python container overhead and peak working memory are excluded.

> Replay retains up to four histories of denoised state-label pairs and reconstructs identifiable columns from them. The fixed-order arm uses preassigned retention probes and the first informative anchor when decoding. An additional fixed-location control appears in the follow-up.

---

# 3   Where the learning cycle broke

## A rule whose representation changed

In lifetime zero, the first task required 235 raw observations. The next task kept the same input map and changed the output table, requiring 200. The third changed a column and required 186. In task four a new interaction between switches 5 and 7, indexed from zero, added XOR mask 2. The agent challenged linearity, found the pair and compiled a 4,507-parameter network using 307 observations. The example weights in the archive reproduce all 4,096 outputs.

## A failure with high apparent accuracy

In the recurring stream the unified agent recovered 68 of 72 exception tasks. In the other four it accepted a retained linear explanation. These incorrect models predicted 87.50% to 93.75% of individual states correctly. The other two misses across all supported recurring tasks were abstentions. The linear-only arm recovered 406 tasks. Allowing an interaction supplied a net gain of 68 exact recoveries over that ablation.

Across both conditions, the unified agent abstained on all 48 random-label tasks and 45 of 48 double-interaction tasks. It incorrectly accepted three double-interaction tasks. No outside-grammar task was recovered exactly. Abstention is evidence of caution, not evidence that the learner identified the missing mechanism.

## Exploratory follow-up on 24 new seeds

| Recurrent tasks | Exact / 480 | Labels | Weight hits | Cost |
|---|---|---|---|---|
| Cold compiled | 479 | 253.15 | 0 | 254.96 |
| Four entries | 478 | 248.39 | 1 | 250.72 |
| Twenty entries | 477 | 240.06 | 72 | 242.82 |
| Four plus targeted check | 479 | 253.67 | 0 | 256.13 |
| Twenty plus targeted check | 478 | 246.67 | 71 | 249.33 |

In the primary run, no complete network was retrieved by the unified arm. In the follow-up, increasing capacity recovered 71 correct networks on 72 delayed returns, plus one stale retrieval on an exception. The extra all-high challenge removed that stale retrieval. Its verification cost reduced the savings. The twenty-entry bank still saved only 5.17% of labels against cold acquisition. The follow-up leaves the original verdict unchanged.

---

# 4   Decision and reproducibility

| Locked requirement | Observed | Decision |
|---|---|---|
| At least 95% exact | 98.75% | Pass |
| At least 90% per change type | 94.44% minimum | Pass |
| Exact loss within 2 points at lower bound | −1.875 points | Pass |
| At least 10% fewer observations | 1.96% | Fail |
| Positive net saving vs cold at lower bound | +1.09% | Pass |
| Positive net saving vs fixed at lower bound | +10.93% | Pass |
| Fresh-map overhead at most 15% | 13.49% | Pass |
| Budget and compilation audit | No violations | Pass |

Paired 99% percentile intervals from 20,000 whole-lifetime bootstrap draws were 1.41% to 2.57% for observation savings, 1.09% to 2.25% for net savings against cold compilation, and 10.93% to 14.67% against the fixed-order control. Exact recovery differed from cold by −0.83 percentage points, with an interval of −1.875 to 0. These estimates condition on the task order, compiler, generator and measured CPU environment. The stronger claim of beating every quality-matched control failed.

## Audit and interpretation

A deterministic replay checked 9,504 learner-task records and 2,835,731 noisy calls. The independent symbolic evaluator agreed with compiled outputs in all 22,990,848 comparisons across compiled arms, including incorrect rules. The audit also checked saved predictions and outcomes. This was an internal replay, not independent replication.

The primary bank still contained rules covering 5.96 of 20 historical task occurrences on average at the end, counting duplicates. This measures representational availability under ideal lookup. It is distinct from retrieving a correct network in live use. No direct task identifier or stored ground truth was supplied to the learner.

**Conclusion. The system completed the learning cycle in a bounded environment. Its structural savings depended on the kind of change, and simpler retention strategies were cheaper at the same exact recovery.**

The strongest remaining issue is deciding when to attempt reuse and how much to pay to disprove it. The experiment provides no evidence of open-ended architectural invention, accelerating self-improvement or a gain in competitive playing strength.
