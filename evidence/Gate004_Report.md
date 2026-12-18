# Gate 004 | Testing predictions shared by every surviving rule

**PASS under the locked criteria.** In 32 of 150 structured worlds that entered follow-up with multiple rules, the local policy obtained an answer contradicting every rule while at least two remained. All 32 probes had an observed neighbor one bit away with the predicted label. In 21 of those cases a later exhaustive audit showed that every surviving function ignored that bit everywhere. The policy chose tests using local agreement. The global property was verified afterward.

## A recorded counterexample

In remove_8430032, eight distinct rules remained before probe 2. Every rule predicted that flipping bit 4 (counting from zero) preserved the output for every input. State 2088 had returned 0. The agent queried state 2104, changing only bit 4. All eight predicted 0. The environment returned 1. That single observation refuted the entire remaining set. It does not by itself specify the correct replacement rule.

A second case, near_8431020, had 46 survivors. Probe 11 tested 687 against observed state 685. Every rule predicted 0 at both states. The observed result at 687 was 1. This demonstrates local agreement without needing a global invariance claim.

## What was tested

All five strategies used the same 63,538 deterministic candidate functions from Gate 003. Each of 552 fresh draws exposed 208 shared uniform states followed by 48 unique probes per strategy. The agent could set any of 12 switches. It received only a binary response. No family ID or altered-state locations entered the policy. The three structured groups each changed eight of 4,096 answers in a six-condition rule. The hidden changes removed positives or added positives one or four constrained-bit flips away. The design deliberately tests local structure and its limits.

For the first 12 probes and when one candidate remained, Local sought unused states on which every survivor agreed. It alternated preferred output classes, looked near observed positives or just outside predicted positives and favored same-label neighbors. Otherwise it used Gate 003's balanced disagreement strategy. The local search policy was supplied in code. The agent inferred which states met the criteria from its observations and candidate votes. It did not invent the testing policy. The final decision rejected an empty set, deferred multiple survivors and committed a unique survivor. A rejection means no catalog rule can match all observed answers in this deterministic setting.

## Main results

Of 288 structured worlds, 61 had already eliminated the full catalog in the initial observations. The matched comparison excludes those 61. Of 227 eligible worlds, 150 began with several survivors and 77 with just one. The strict count below is included in total detections. The other detections disproved the last remaining rule.

| Follow-up policy | Detected / 227 | Strict multi-rule / 150 | Wrong commitments | Deferred |
|---|---:|---:|---:|---:|
| Gate 003 Split | 40 | 0 | 187 | 0 |
| Uniform | 28 | 12 | 105 | 94 |
| Random consensus | 39 | 4 | 188 | 0 |
| Class-balanced consensus | 109 | 28 | 118 | 0 |
| Local consensus challenge | 118 | 32 | 109 | 0 |

Local detected 52.0% versus 17.6% for Split, a 34.4 percentage point gain. Local alone detected 88 paired cases and Split alone detected 10. Split explicitly prefers disagreement until only one rule remains, which explains its zero strict count. Uniform made four fewer wrong commitments than Local by deferring 94 cases. The strategy ranking depends on the cost of deferral.

Alternating predicted classes accounted for most of the gain over random consensus. Local added nine net detections over class balancing (17 paired wins and eight losses). In this run, probing those 227 worlds took 1.68 seconds for Local, 0.45 for class balancing and 0.39 for Split. These timings exclude catalog setup, initial filtering, compilation and auditing. All arms used the same number of queries. The dense catalog matrix requires about 248 MiB.

| Location of eight changed answers | Eligible | Split | Uniform | Balanced | Local |
|---|---:|---:|---:|---:|---:|
| Removed from positive region | 87 | 19 | 6 | 86 | 83 |
| Added nearby | 76 | 12 | 11 | 19 | 34 |
| Added far away | 64 | 9 | 11 | 4 | 1 |

Local committed incorrectly on 109 structured worlds, including 63 of the 64 eligible distant cases. The strongest evidence concerns exceptions near a predicted positive region. This policy would be a poor sole safeguard when risk is concentrated far from familiar states.

## Controls and decision

On 144 clean worlds Local recovered 141 exactly, deferred three grouped board predicates and falsely rejected none. Gate 003 Split recovered 143. Of 96 isolated single-answer changes, four were detected before probing. Local and Split each caught just one of 92 remaining cases. All 24 random functions exhausted the catalog before follow-up. No follow-up strategy gets credit for those cases.

The pre-scoring local lock required ten strict falsifications, a ten-point detection advantage over Split, 90% clean recovery, zero false clean rejections, correct query counts and faithful compilation. All passed. Of the 118 new detections, 32 were strict and 86 were singleton contradictions. The stronger 21-case finding is a post-run check of the recorded neighbor pairs. It was not used to select queries.

Audit replay verified all 2,760 strategy histories and 453 distinct compiled networks against the selected functions on 1,855,488 inputs. A clean local repeat reproduced the probe logs, committed formulas, weights and all non-timing score fields. Faithful compilation also preserves incorrect decisions. The experiment tests falsification within a fixed representation family. It does not demonstrate discovery of a replacement family or a self-improving chess player.

## Next experiment

Freeze these traces as development evidence. Use fresh worlds to compare local testing with a fixed mix of global and local probes under the same 256-query ceiling. Score by exception location and cost of incorrect commitment. After a contradiction, require the learner to propose a replacement rule and predict new cases before modifying weights. Test whether it can predict other exceptions beyond the one that triggered rejection.
