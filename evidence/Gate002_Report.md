# Gate 002 | Can an agent select its own representation?

**PASS under the locally locked criteria.** In 144 primary worlds the agent selected an exact rule 144 times. The best single fixed expert recovered 48. A simpler policy accepting the first candidate to pass the same checks also recovered 144. This test establishes the value of trying multiple supplied representations. It leaves the value of ranking competing explanations unresolved.

## Design

The world answers a query with one bit. A frozen Gate 001 active sampler generated the first 208 distinct states. Another 48 states were drawn uniformly without replacement from those remaining. Each expert saw the same first 208 labeled states and proposed at most one formula. The selection function received only observations. It required no errors on either split and declined if no formula survived or survivors disagreed on any of the 4,096 possible inputs. Checking agreement used predictions only. The smallest remaining expression won, with a fixed tie order. No refit was performed. The separate evaluator then used the hidden world to score every state. Declines count as failures for exact recovery.

The six supplied searches were sparse Boolean projection, affine and degree-two polynomials over binary arithmetic, signed count thresholds, permuted half-string mismatch counts and squared board distances. The last includes a two-target equal-distance template with distinct targets. The agent did not design these families. Experts can discard valid alternatives internally. A decline means the procedure did not find agreement.

## Primary scorecard

| Hidden rule | Selected representation | Exact / trials |
|---|---|---:|
| Random six-bit function | Sparse Boolean | 24/24 |
| Parity of 8–12 bits | Affine | 24/24 |
| Signed count | Threshold | 24/24 |
| Permuted mismatch count | Symmetry | 24/24 |
| Pairwise polynomial | Quadratic | 24/24 |
| Board distance | Spatial | 24/24 |

All 552,960 unqueried primary states were correct. The quadratic solver also covered all affine worlds and therefore scored 48/144. Each other fixed solver scored 24/144. The selector's 66.7 percentage point margin over the best fixed solver exceeded the required 15 points. The 80% overall and 16/24 per-family floors were also met. Equal weighting of families favors broad coverage. These scores describe this designed mix, not expected performance on arbitrary tasks.

**Post-run selection check.** In 120 primary worlds only one expert survived. In the other 24 both surviving formulas made identical predictions everywhere. No primary fit was rejected by the 48 validation examples. Choosing the first survivor in expert order tied the selector. The comparison cannot establish that complexity ranking or disagreement resolution improves primary recovery.

**Cost.** Across primary worlds candidate fitting took about 5.79 seconds in total, versus 0.41 seconds for the best fixed expert, roughly 14 times as much. These single-run timings exclude querying, screening, compilation, file operations and evaluation. All experts ran on every world. Median selected network size was 1,445 dense scalar parameters. No claim of compute efficiency follows from equal query budgets.

## Stress tests

| Family | Exact | Wrong acceptance | Declined |
|---|---:|---:|---:|
| Rare conjunction | 11 | 1 | 4 |
| Grouped knight fork | 16 | 0 | 0 |
| Fully scrambled knight fork | 0 | 0 | 16 |
| Independent random labels | 0 | 0 | 16 |
| Unsupported cubic function | 0 | 0 | 16 |

The grouped fork uses three four-bit square tokens with a common hidden layout and common flips. Full scrambling destroys those group boundaries. The spatial template already encodes a possible shared radius and distinct targets. Its success is conditional on that prior. The original scrambled chess challenge remains open.

**A specific failure.** In rare_920604 the selected rule saw six positives and passed every observation. It then missed 32 positives and added 32 false positives. A post-run enumeration found exactly two signed six-variable conjunctions consistent with all observations. In integer bitmask notation they are (x & 2638) == 2624 and (x & 2762) == 2752. State 2624 separates them. The first predicts one and the second correctly predicts zero. This query was identified after scoring and the original result stands. The sparse expert returned only one candidate, so the selector never saw this ambiguity.

## Compilation and verification

The unchanged Gate 000 compiler translated all 172 accepted rules, including the mistaken one. An independent expression interpreter and reloaded float32 networks agreed on all 704,512 outputs. The audit checked 224 query logs. A clean local rerun reproduced all non-timing results and traces and all saved weights byte for byte. The design lock is local, with no external preregistration.

## Next experiment

Give each expert the ability to surface multiple plausible rules. Reserve part of the same 256-query budget for states where those rules disagree. Compare targeted probes, equal-budget random probes and first-fit acceptance on fresh ambiguity-rich worlds. Score exact recovery, incorrect commitments, declines and compute. Avoid using the diagnosed state as a new test case.
