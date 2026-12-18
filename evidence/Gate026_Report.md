# Gate 026 | Can a player decide how complex a rule needs to be?

**Fail.** The recursive learner usually recovered three-event costs but stopped too early on 353 of 384 five-event trials. Across the 15 in-grammar laws it chose the generating order 62.40% of the time, below the 80% minimum. The main error was underestimating complexity. It chose an order above the generating order only five times in 2,880 trials.

![Recovery and premature stopping](Gate026.png)

## What was tested

Twenty-four frozen king-and-rook players faced 16 payoff laws with eight fresh draws per law. The first bank included a constant, White turn cost and a rook surcharge. The second level added simultaneous events, consecutive pairs and earlier/later pairs. Higher levels appended one observable at a time to consecutive conjunctions. The hidden three-turn patterns were KKR, RKR and KRK, four-turn patterns KKRR, KRKR and RKKR, and five-turn patterns KKRKR and RKKRK. K and R refer to White king and rook moves. Each pattern occurrence cost two on top of one per White move. KKRRKK was a sixth-order boundary excluded from in-grammar averages.

The model saw event histories and scores equal to 100 minus cost plus independent Gaussian noise with standard deviation two. It estimated a free intercept. It received no label indicating the law or its order. It began with 131 count rules. An expansion could add one interaction to a base rule or replace that interaction. Orders three through five contained 125, 625 and 3,125 possible terms. Their integer coefficients ranged from one through three. The penalized fit charged 4.8 per nonzero base weight plus 12 times the interaction order. A selected conjunction compiles into a ReLU with one channel selector per position and bias one minus the order. The supplied grammar, thresholds, probe design and five-level limit are human choices.

Each replicate had 24 demonstrations, eight broad probes and two initial pairs. A residual test asked whether even the minimum residual sum of squares exceeded the nominal 99th percentile for a fixed rule with fitted intercept. Searching many rules makes this test conservative. A second test used two noisy score differences divided by their known scale. An alert from either test opened the next level. Reaching order three or four unlocked another two pairs before deciding whether to continue. The learner could stop at 36, 40 or 44 scored histories and could retain a simpler rule than the deepest one searched. All candidate observations were simulated for paired comparison. The sequential decisions only used the purchased prefixes.

The pairs use 32 White turns with independently reversible king and rook moves and an oscillating Black king. The two paths return to the same starting position and append a shared winning suffix. Orders three, four and five preserve the supplied statistics of lower orders while differing in at least one consecutive pattern of the next order. This does not guarantee a large difference on the specific unknown law. The simulator controls both colors and permits repetition. It measures cost learning on familiar winning positions, not competitive chess strength.

## Main results

| Generating order | Recursive exact | All orders, purchased scores | All orders, all scores | Stopped below required order |
|---|---:|---:|---:|---:|
| 1 | 99.65% | 92.71% | 94.79% | 0.00% |
| 2 | 34.77% | 59.51% | 63.02% | 60.16% |
| 3 | 94.97% | 94.27% | 96.18% | 0.52% |
| 4 | 52.43% | 83.85% | 92.36% | 44.79% |
| 5 | 5.73% | 29.17% | 59.90% | 91.93% |

Exact means every cost was correct on 256 clean held-out trajectories for a player. Their 64 start codes were separated by symmetry class from acquisition starts. Test trajectories are shared across conditions. Each of the 15,360 strategy rows also measures the excess cost of choosing among four completed histories. The independent audit replayed 2,304 experimental prefixes, checked 1,152 paired histories for preservation of lower statistics and verified all 3,932,160 numerical predictions. The first attempt exposed a compiled evaluator bug which skipped simultaneous events on one-turn histories. We corrected the window guard, reran every seed and audited the resulting files.

The learner beat a fixed third-order ceiling by 33.75 percentage points on the combined fourth- and fifth-order trials [31.25, 36.35]. That baseline recovered zero of those laws. The learner trailed full search on its own purchased data by 28.23 points [25.63, 30.83] on the same trials. Intervals use 20,000 paired bootstrap resamples of players. This comparison separates an early search decision from an information shortage. Both matter.

The 75% pooled target and 50% individual floor passed only at order three. Fourth-order exact recoveries were 102, 91 and 109 of 192 for KKRR, KRKR and RKKR. Fifth-order recoveries were 1 and 21 of 192 for KKRKR and RKKRK. In 178 of the KKRKR trials, search stopped at the count bank. KKRKR was absent from the initial 36 histories in only five trials. A pattern can occur without providing strong evidence that it matters.

## Preservation, cost and the ceiling

Across the seven lower laws, 841 of 1,344 trials were exactly correct (62.57%). The floor was 85% pooled and 70% per law. Check on the edge was weakest at 12 of 192. The initial paired probes vary piece order but contain no checks, limiting the evidence for these interactions. Only three of 1,344 lower-order trials committed above level two. Low overexpansion alone is an inadequate proxy for preserved competence.

Across orders one through five the recursive, residual-only and unrestricted full-data strategies recovered 59.44%, 54.44% and 81.46% respectively. Recursive search scored an average of 162,813 candidate fits including repeated searches versus 951,353 for full search. It spent 27,955 interaction credits versus 37,920. No trial exceeded 40,358 credits against a ceiling of 48,000. As before, executed plies cost ten, screened transitions one and additional scores 1,000. Initial games, graph construction, template enumeration, fitting CPU and auditing are outside that ceiling. Candidate counts exclude dominated constant columns and are not a runtime measurement.

On the sixth-order KKRRKK law no model recovered the exact costs. Only 11 of 192 recursive runs reached the ceiling, and only two of those remained flagged as unresolved. The other 190 trials ended without an unresolved warning despite an incorrect rule. This is a direct limitation of the stopping test.

## Exploratory replay

We purchased all 44 observations up front and allowed a failure at any higher contrast level to trigger another search step, with Bonferroni correction over remaining contrast tests. The procedure reused primary draws. In-grammar accuracy rose to 65.21%. Fourth-order accuracy rose to 68.06% and fifth-order to 10.16%. The equivalent full-evidence residual-only procedure reached 61.53%, 57.47% and 6.77%. More evidence helped, but the decision to stop remained the larger obstacle. This replay does not change the locked result.

## Gate 027 recommendation

Test whether a player can challenge an apparently adequate rule before terminating. Compare stopping, a budgeted jump to a distant order, random extra probes and exhaustive search. Match interaction and model-scoring budgets where applicable. Reserve broad probes for simpler laws. Measure both correct recovery and the fraction of wrong rules accepted without warning, with genuinely out-of-grammar laws in the latter test.
