# Gate 005 | Can a learned rule be extended to predict unseen exceptions?

**PASS within the supplied binary arithmetic framework.** The agent exactly repaired 272 of 288 primary shifts, each with at least one correctly predicted exception it never queried. Those repaired functions were absent from the 63,538-entry Gate 003 catalog. The agent chose variables and derived relationships within an affine rule language supplied by the experimenter. This establishes expansion beyond a fixed catalog. It leaves open whether a learner can invent a new language of relationships.

## One recorded repair

In coupled_3 the old classifier first disagreed with its environment on query 2. Over all 256 queries, four states contradicted it: 443, 446, 507 and 1467. The learned correction included the feature x₀ XOR x₂ = 1, with bit zero the least significant. Viewed from 443, the other examples toggle the pair of bits 0 and 2 together, bit 6 alone or bit 10 alone. The learner combined these changes to predict four never-queried states: 510, 1470, 1531 and 1534. All four were exceptions. The revised network was correct on every state. The parity relation is one condition in the full correction, not a stand-alone predictor.

## Experiment

The starting points are the 96 distinct clean conjunction networks learned and verified by Gate 004's Local strategy. Every family restarts from those same networks, making paired comparisons possible. The 768 trials are not independent prior models. Each trial changes a deterministic 12-bit environment or leaves it unchanged. No corrected labels or family identifiers are supplied before exploration. The learner can inspect all predictions of its existing network for free. The prior training cost and local computation are outside the new query budget.

Active exploration rotates between the old positive region, adjacent negatives and more distant states. After the first error it tests one-bit interventions, then two-bit interventions around that example, skipping pairs of independently successful single changes. Remaining queries are uniform. Passive sampling uses 256 uniform states. Within each arm every repair method sees the same log. Scoring covers all 3,840 unqueried states and verifies the observed states separately. An exact repair earns generalization credit only if at least one exception remained unseen. The first observed exception never earns credit.

The learner takes the observed error states, chooses an anchor and computes their binary differences from the anchor. Gaussian elimination yields parity constraints describing the smallest affine set containing those errors. A proposed set contradicted by observed unchanged states falls back to observed corrections. Otherwise the new classifier flips the old output on that set. The system composes the prior expression with the inferred correction and compiles a fresh network. It does not edit individual weights in place or accumulate changes across trials.

## Primary results

| Shift, 96 trials each | First exception found | Exact with unseen credit | Unseen corrected | Unseen missed | False changes |
|---|---:|---:|---:|---:|---:|
| Remove an eight-state region | 96 | 96 | 356 | 0 | 0 |
| Add eight nearby states | 93 | 93 | 366 | 24 | 0 |
| Nearby addition requiring a linked pair of bits | 89 | 83 | 330 | 80 | 0 |
| Total | 278 | 272 | 1,052 | 104 | 0 |

The active strategy repaired 94.44% of all primary trials and 97.84% of trials where it encountered a change. Ten failures never reached discovery. Six more discovered an exception but did not recover the full relationship. Recall was 91.00% (1,052/1,156) on unseen exceptions. Precision was 100% on the primary suite. The primary shifts were deliberately expressible in the supplied language. The stress suite tests mismatches.

| Method on identical active observations | Exact with unseen credit | True new corrections | False changes |
|---|---:|---:|---:|
| Remember observed exceptions | 0 | 0 | 0 |
| Extend one bit from an observed exception | 0 | 814 | 1,211 |
| Smallest subcube treating bits independently | 189 | 728 | 0 |
| Derived binary relationships | 272 | 1,052 | 0 |

Independent-bit rules tied the affine method in the first two families. The entire 83-world gain came from the paired-bit family, where the independent-bit method had zero exact repairs. Local correction respects all observed answers but overgeneralizes. The contrast isolates the value of the linked feature on this suite.

## Exploration controls

The passive affine arm found an error in 118 of 288 primary trials. It correctly inferred three unseen exceptions and had zero exact repairs with unseen credit. In a separate post-run check, the learner kept the exact same active search through its first error, then spent its remaining calls uniformly. It retained all 278 discoveries but inferred only eight additional exceptions and earned zero exact repairs. This comparison varies the post-discovery sampling policy. The two policies leave different unseen states, so whole-domain exact repair is the most direct comparison.

## Limits

| Stress condition | Found a change / 96 | Exact with unseen credit | False changes |
|---|---:|---:|---:|
| Distant addition | 24 | 21 | 0 |
| Three coupled bits | 86 | 7 | 0 |
| One missing corner in a removal region | 96 | 0 | 47 |
| Eight unstructured changes | 40 | 0 | 1 |
| Unchanged controls | 0 | No exceptions to predict | 0 |

All 96 clean networks retained exact behavior. Distance hindered discovery. Three-bit relationships were expressible but rarely identified by single and paired interventions. The missing-corner test broke affine closure. In 49 trials the agent found evidence against its own proposal and fell back to memorization. In 47 it wrongly changed one correct answer. The simple local method achieved 17 exact generalizing repairs on this family. The primary winner was not universally preferable.

## Verification and decision

All locally locked requirements passed: at least 60% exact primary generalization, 70% unseen recall, 95% precision, 20 percentage points of improvement over independent bits on coupled worlds, preserved controls, catalog novelty and exact compilation. The original protocol and source hashes are included. This is a local design lock without external preregistration. An independent implementation enumerated XOR combinations and checked all 1,536 observation logs. All 768 active network files reproduced their selected rules across 3,145,728 state evaluations. A clean rerun reproduced the results, logs and weight files byte for byte. Compilation faithfully preserves wrong hypotheses too.

The next experiment should test the assumption that combinations of valid changes remain valid. Reserve a fixed part of the query budget for attempts to falsify newly generated corrections before committing them. Compare retention and false changes against the frozen Gate 005 learner on fresh ordinary, missing-corner and higher-order worlds. Continue to withhold states from verification for genuine prediction tests.
