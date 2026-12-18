# Gate 001 | Discovering rules from controlled exploration

**PASS on the prespecified sparse Boolean task.** The active learner recovered all 128 primary functions from 256 observations each. It then compiled them with the unchanged Gate 000 compiler. Every primary network matched the environment on every input. The first network failed on none of its 3,840 unseen states, and the same was true of the other 127.

## What the agent could observe

A query sets 12 binary switches and returns one bit. The agent chooses any state, with no transition dynamics. Its only world-specific evidence comes from these answers. It knows a six-variable limit and a Boolean grammar. It receives neither the family nor a list of relevant variables. The experiment uses a Python callback boundary in one process, with learner source available for inspection. Oracle and sampling seeds are separate. Each world uses the same budget in both arms, 6.25% of 4,096 states. Paired learners see different states. Scoring the full domain makes exact recovery comparable.

For example, in parity_000 the agent emitted x3 XOR x4 XOR x5 XOR x7 XOR x10 XOR x11 (zero-based). Across the whole environment, flipping any combination of the other six switches leaves the answer unchanged. That invariance is the substantive discovery. Equivalent formulas count as identical behavior.

## Locked primary results

| Family | Active exact | Uniform exact | Active unseen errors | Uniform unseen errors |
|---|---:|---:|---:|---:|
| Six-bit parity | 32/32 | 14/32 | 0 | 1,344 |
| Five-bit majority | 32/32 | 30/32 | 0 | 256 |
| Four-way selector | 32/32 | 17/32 | 0 | 1,024 |
| Random function of six bits | 32/32 | 22/32 | 0 | 1,152 |
| Total | 128/128 | 83/128 | 0/491,520 | 3,776/491,520 |

The locally locked requirement was at least 29/32 exact in each primary family. Active won 45 paired cases, tied 83 and lost zero. Uniform accuracy was 99.23% on unseen inputs, yet only 64.84% of its complete functions were exact. All 192 active networks, including the stress tests, matched their inferred expressions in 786,432 raw float32 comparisons. No random-label world was recovered. A clean local rerun reproduced results, traces and logs byte for byte.

## Why exploration helped

Active sampling searches for states agreeing on known relevant bits but returning opposite answers. Bisecting their differences yields a one-bit intervention that changes the label. The agent repeats this process and then queries missing combinations of the identified bits. Uniform sampling simply draws 256 distinct states.

Both arms subsequently search up to 2,510 subsets of at most six variables for the smallest label-consistent projection. If none exists they minimize observed mistakes within that limit. They build the reduced truth table, fill ties and missing values with the overall observed majority (zero on ties), and simplify a recursive Boolean expression. This is an explicit symbolic learner with a strong sparsity assumption. It can represent a lookup table over the relevant bits. It need not uncover the designer’s original algorithm.

Both arms identified every primary support correctly. In all 45 uniform failures, some relevant input combinations were absent. Active probing covered the reduced space. With six relevant bits, one unseen pattern represents 64 full states. The observed advantage concerns coverage under this particular learner. The budget counts queries only. It does not equate compute or demonstrate a runtime advantage over symbolic evaluation.

## Boundary tests

| Family | Active exact | Uniform exact | Active unseen errors out of 61,440 |
|---|---:|---:|---:|
| Rare six-bit conjunction | 12/16 | 14/16 | 256 |
| Eight-bit parity | 0/16 | 0/16 | 31,715 |
| Scrambled 4×4 knight fork | 0/16 | 0/16 | 2,809 |
| Independent random labels | 0/16 | 0/16 | 30,949 |

All four active rare-event failures fit every observed answer. One run saw no positives at all. The knight detector found only 59 of 1,556 unseen positives (3.79% recall) despite 95.43% accuracy. Its 12-bit coordinate representation exceeds the six-bit limit. The fork task tests geometry, with no strategic choice or self-play. Compiling a mistaken expression faithfully preserves its mistakes.

## Follow-up diagnostic outside the locked test

After scoring, a linear solver over binary arithmetic processed the same parity query logs, without new labels. It solved all 16 eight-bit worlds in each arm and all 32 six-bit worlds in each arm. This parity-specific analysis is exploratory. It demonstrates that the original failures on eight-bit parity arose from the hypothesis restriction even though sufficient evidence was present.

## Decision

Proceed to a blind test of representation selection. Give a learner sparse Boolean, affine and spatial rule families under one budget, without disclosing which applies. Compare with each individual learner and charge for candidate search. Require a predicted rule or abstention before revealing exhaustive scores. Include unfamiliar coordinate layouts, rare positives and random controls. Keep the neural compiler fixed so mistakes remain attributable. The present gate establishes bounded black-box rule recovery and translation. It does not establish autonomous improvement of a pretrained agent.
