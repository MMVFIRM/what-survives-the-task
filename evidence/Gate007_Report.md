# Gate 007 | Does earlier learning reduce the cost of learning the next rule?

**PASS for query efficiency on related binary tasks.** Retained features reduced mean observations from 91.85 to 61.11 versus the same learner reset after each task, a 33.5% saving. Against the stronger direct solver, the saving was 22.6%. The cumulative learner broke even with direct reconstruction at the fourth task on average. It spent 4.0% more than direct reconstruction when the hidden features changed every task.

![Query cost by task and condition](Gate007_Transfer.png)

## The question this test isolates

Gate 006 measured whether updates survive subsequent changes. This fresh benchmark asks whether an acquired representation reduces observations needed for a new function. It keeps the 12-bit domain and frozen compiler. The learner starts with no old features. It carries only a basis of binary vectors between tasks. No past labels, coefficients of the old output rule, oracle success signals or network weights are supplied as memory. The identity of the test condition and the true number of interactions are hidden.

The environment accepts a chosen 12-bit state and returns one bit. Every task has a fresh affine term plus one, two or three products of binary parities. A parity is the XOR of selected inputs. Each interacting pair comes from independent combinations of six hidden features. The learner knows the quadratic grammar. The world generator and learner both use a six-dimensional design limit, a favorable prior. The complete domain is small enough to score all 4,096 states after decisions are frozen.

Related tasks share a hidden space. In the switch condition a new space takes effect on task 7. Independent tasks draw a new one each time. All conditions reuse the opening task of each stream, and switch and related share the first half. Each condition has 24 streams of 12 tasks. Twelve streams increase difficulty within each six-task block and twelve shuffle the order. This design gives 24 paired streams per comparison. Treating 4,320 policy runs as independent observations would overstate precision.

## Locked results

| Policy | Related mean queries | Solved by 64 of 288 | Switch mean | Independent mean |
|---|---:|---:|---:|---:|
| Cumulative features | 61.11 | 223 | 75.66 | 82.16 |
| Previous task only | 86.52 | 48 | 87.31 | 94.91 |
| Scrambled cumulative features | 92.29 | 6 | 86.77 | 82.37 |
| Reset every task | 91.85 | 6 | 91.64 | 91.83 |
| Direct reconstruction | 79.00 | 0 | 79.00 | 79.00 |

Every policy ultimately recovered every task exactly within 160 calls. Deadline counts require the learner to have stopped with a fully correct answer by call 64. Direct reconstruction uses a fixed 79 calls and cannot meet that deadline. The primary advantage is in observations needed. All exploratory calls before a fallback count toward cost. Related cumulative runs used 17,601 calls versus 26,453 reset and 22,752 direct. The cumulative learner used fewer calls in all 24 related streams against each of these controls.

The 95% paired bootstrap interval for mean query savings per related task is 29.57–31.88 against reset and 16.95–18.77 against direct. We resampled streams within each order group 10,000 times. The intervals describe this synthetic generator. They do not imply generality beyond it. Shuffled streams averaged 59.58 queries versus 62.65 for increasing difficulty. For one, two and three products the retained means were 64.32, 62.55 and 56.47, versus reset means 89.67, 92.83 and 93.05. Position and difficulty are partially confounded on increasing sequences.

All within-stream output functions differed. One related task repeated an interaction matrix with a different affine term. It cost the retained learner 52 calls and reset 37, so that repetition did not create the savings.

## Why the cost reached 52

For a quadratic Boolean function, querying zero and 12 unit vectors gives the constant and linear part. The 66 input pairs determine all remaining coefficients. Direct reconstruction therefore costs 13 + 66 = 79. It has a deterministic guarantee within the promised class.

The adaptive learner uses mixed finite differences to identify a basis for the interaction matrix. It fits new coefficients using the basis's pivot coordinates and challenges the resulting model. A contradiction can expose another direction via 12 single-bit perturbations. If progress stalls or the basis exceeds six dimensions it falls back to full interpolation. The transition uses inferred model coefficients only. The 24 fresh random checks on an adaptive acceptance are probabilistic. Exhaustive scoring after acceptance verified all answers in this run.

By task 6 every related stream had six independent directions. New rules then took 13 initial probes, 15 pair tests and 24 verification probes, or exactly 52. This plateau follows mathematically from the representation and verification budget. It is evidence of reuse, not continued acceleration or autonomous invention of a new learning algorithm. The full-space fallback handled 59 of 288 related cases. A six-vector basis can be encoded as 12 payload bytes using one unsigned 16-bit integer per vector. This excludes Python overhead, query buffers and the deployed model.

## When prior knowledge costs more

After a switch, retained cost jumped from 52 to 91 on task 7. The second half averaged 81.09 versus 79 direct. On independent streams the retained learner used the dimensional fallback in 230 of 288 trials and eventually matched the direct solver. Its mean disadvantage versus direct was 3.16 calls, with a paired 95% interval of 2.45–3.83. A comparison against reset alone would have hidden this failure.

In an exploratory follow-up on 24 fresh shuffled streams, a policy discarded the old basis when the merged space exceeded six dimensions, retaining the current task's inferred directions. After a switch this lowered second-half cost from 81.22 to 66.31. On independent tasks it raised full-stream cost from 81.89 to 94.70. Related tasks were unchanged at 58.60. These new seeds were run after the primary result. The forgetting policy needs a way to distinguish a new stable pattern from repeated unrelated tasks.

## Compute and deployment

Local learner time per related task was about 0.160 ms retained, 0.159 ms reset and 0.099 ms direct. The direct solver was faster for the in-memory oracle. Adding a hypothetical external delay per answer gives a crossover versus direct near 3.4 microseconds per call. At 10 microseconds the estimated times are 0.771 ms retained and 0.889 ms direct. This sensitivity assumes serial calls and is hardware dependent.

Compiling the cumulative learner's final polynomial took another 1.23 ms per related task on average, with about 14,450 dense parameters. Compilation was a downstream check, excluded from acquisition timing. All policies produce the same exact polynomial and can use this same compiler. The transfer occurred in symbolic memory. The experiment does not establish speedups from retaining neural weights. All 864 cumulative models compiled exactly over 3,538,944 comparisons.

## Verification and recommendation

The local lock required 20% savings versus reset, 15% versus direct, 99% exact related recovery, at least 20 paired stream wins against reset and zero translation errors. All passed. A fresh rerun reproduced the transcripts and all non-timing results. A separate audit reconstructed targets from the generator masks, checked observations and scores, and evaluated the compiled models. The protocol is a local design lock, not an external preregistration.

Next, test whether a learner can choose between reuse, reset and direct reconstruction before seeing the answers. Use fresh mixed streams with unannounced changes and charge for the probes that detect a switch. For a chess transfer test, retain the same controls and measure the cost of learning unfamiliar positions with and without prior tactical features.
