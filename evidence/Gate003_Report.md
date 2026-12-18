# Gate 003 | Designing experiments to falsify a provisional rule

**PASS within the supplied family of hypotheses.** The balanced strategy refuted all 53 initially incorrect primary choices, recovered the exact rule in 51 and declined the other two. When the true function had a single exception outside the catalog, the same strategy accepted an incorrect rule in all 24 trials.

## Experimental design

Each world answers a chosen 12-bit state with one bit. Each strategy starts with the same 208 uniformly sampled states, then uses 48 more distinct probes. This uniform prefix replaces Gate 002’s active prefix to isolate the value of follow-up choices. All strategies receive exactly 256 answers. The 144 primary draws include 48 signed six-bit conjunctions, 48 radius-two Hamming balls and 48 grouped board predicates. Multiple draws can instantiate the same function. Board predicates require two distinct targets at squared distance 2, 4 or 5 from an anchor. They do not test chess strategy.

The learner knows 63,538 distinct possible functions. It retains those matching every response. The first survivor in a fixed shuffled order is the provisional rule. A refutation requires that this rule explicitly predict the opposite of the observed answer. Each probe removes all contradicted candidates. The learner receives no information about the generator family. Exhaustive scoring is separate.

**Split** chooses a state maximizing the smaller of the two vote counts. **Dispute** picks uniformly from states where candidates disagree. **Uniform** samples any unused state. These three decline unless exactly one candidate remains. They continue random probing after reaching zero or one candidate. **First-fit** uses Uniform’s complete transcript and accepts the first consistent candidate even under ambiguity. This controls for guessing. A decline earns no recovery credit. First-fit is a rescore of Uniform, so four decisions per world use three probe streams.

## Results on the same primary worlds

| Strategy | Exact | Wrong | Declined | Exact among 64 ambiguous starts | Corrected among 53 wrong starts |
|---|---:|---:|---:|---:|---:|
| Split | 142 | 0 | 2 | 62 | 51 |
| Dispute | 142 | 0 | 2 | 62 | 51 |
| Uniform | 103 | 0 | 41 | 23 | 18 |
| First-fit | 112 | 32 | 0 | 32 | 21 |

The locked gates required 85% total recovery, a 10-point improvement on Uniform, at least 20 initially wrong cases with 80% corrected, zero incorrect primary commitments, zero random-label commitments, valid budgets and faithful compilation. Split obtained 98.61% overall, a 27.08-point improvement and 96.23% correction. Eighty starts already had a single survivor. Among the 64 ambiguous starts Split reached a unique rule within ten probes in 58 cases, Dispute in 44 and Uniform in three. These intermediate counts describe speed to agreement, with the full 48 probes still used.

**What actually helped?** Asking a question that splits the hypotheses was enough to tie the final balanced score. Balancing the split helped earlier in the run. The gate does not establish that balanced probing always outperforms simpler disagreement sampling.

## Example from the recorded run

World conjunction_7300511 had two remaining masks. The leading rule required (x & 3426) == 1282. The alternative required (x & 2530) == 258. The agent selected state 794 as its first follow-up. The leading rule predicted zero, the alternative predicted one and the world returned one. The learner discarded its leading rule and the remaining one matched all 4,096 states. Here & denotes bitwise AND.

## Stress tests and the limit of falsification

| Stress family, 24 each | Split wrong / declined | Dispute | Uniform | First-fit |
|---|---:|---:|---:|---:|
| One deterministic exception | 24 / 0 | 24 / 0 | 10 / 14 | 24 / 0 |
| Fully scrambled knight fork | 0 / 24 | 0 / 24 | 0 / 24 | 0 / 24 |
| Random labels | 0 / 24 | 0 / 24 | 0 / 24 | 0 / 24 |

No stress rule was recovered exactly. Every Split commitment on the exception worlds was wrong at exactly one state. An exception can be invisible wherever the candidate rules disagree. Even 256 distinct uniform probes cover only 6.25% of the domain. The higher abstention rate for Uniform is not evidence that it reliably detected exceptions. Unresolved candidates also cause abstention. Outside the supplied catalog, one survivor is not proof of correctness.

## Costs and scope

The dense prediction matrix alone occupied 260,251,648 bytes (248.2 MiB). Catalog setup took about 2.03 seconds. The 144 primary follow-up loops took approximately 320 ms for Split, 572 ms for Dispute and 173 ms for Uniform in this run. Those timings exclude initial filtering, setup, compilation and scoring. The comparison matches query counts only. The explicit catalog makes this an experiment in finite hypothesis selection. It does not show invention of new scientific models, open-ended self-play or improved neural playing strength.

The frozen compiler produced 203 distinct committed networks across all arms. Their 831,488 raw outputs matched the selected rules exactly, including wrong rules. A clean local rerun reproduced the transcripts, formulas, weights and non-timing score fields. The design lock was local. See audit.log for matched comparisons and checks.

## Next test

Keep the 256-query ceiling and compare disagreement-only probes with a reserved set of challenges to assumptions shared by all candidates. Include structured exceptions, single-point exceptions and clean controls. Score wrong commitments alongside abstentions. For an arbitrary isolated exception, a claim of certainty requires additional assumptions or exhaustive testing.
