# Gate 025 | When lower-order descriptions lose information

**Pass on the locked criteria.** All 1,536 targeted pairs agreed on all six totals and 60 supplied pair statistics. Each differed in at least one consecutive triple count. Score differences triggered expansion on 576 of 576 three-event trials. The learner then recovered 530 rules exactly (92.01%). On the same histories the residual trigger and unconditional triple search recovered exactly as many. The experiments supply evidence for when the current representation is insufficient. They do not prove that the pair test itself is necessary or that the learner has found a globally minimal representation.

![Experimental results](Gate025.png)

## A concrete witness

In player 200, draw zero, pair zero, the two 14-turn words below were each played twice, followed by the same finish. K and R refer to White moves. Each piece switches between two legal squares, with the defending king alternating independently.

| First 14 White turns | K | R | KK | KR | RK | RR | K before R, all gaps | KKR | RKR | KRK |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| RRKKKKKRKRKRKR | 8 | 6 | 4 | 4 | 4 | 1 | 26 | 1 | 3 | 3 |
| RKKRKKRKKRRKKR | 8 | 6 | 4 | 4 | 4 | 1 | 26 | 4 | 0 | 2 |

Across both repetitions and the common suffix, the first history contains six fewer KKR events. At a surcharge of two per event, the true costs differ by 12. No deterministic function of the 66 saved lower-order statistics can output two different values for that identical input. A noisy score difference alone does not establish the true gap. The aggregate test uses independent noise with a known variance. The 66 features do not exhaust every imaginable second-order description, such as pairs with arbitrary fixed lags.

## Setup

We kept the Gate 024 players, six event channels, 131 count rules, 60 compositional pair terms, 125 candidate consecutive triples and fitting penalties. Each of 24 players faced eight new draws of 11 payoff laws. The seven lower laws were flat, move count, rook surcharge, edge with check, king followed by rook, repeated checks, and diagonal movement before a check. Three triple laws charged one per White turn plus two per KKR, RKR or KRK occurrence. KKRR was a fourth-order boundary. Each law gave 100 minus cost plus independent normal noise with standard deviation two.

A legal configuration allows White's king or rook to toggle independently while Black oscillates. We searched binary words of length 14 with six or eight king turns. We grouped words by counts, endpoints, adjacent king pairs and sum of king positions, which fixes order counts. Each 14-turn word repeats to form a 28-turn prefix. The generator ranked candidate differences in the eight possible three-piece words by greedy information diversity, independent of the true law and scores. So the experimenter supplied the event family to probe. The learner did not invent the triple operator, test or experimental apparatus.

Targeted, random matched and shuffled schedules share starts, lengths, finish, piece totals, feedback noise by slot and bills. Shuffling also breaks some pair statistics and therefore cannot justify the matched test. Each trial has 24 initial scored games, five individual probes and eight pairs. We charged 10 per played ply, one per screened transition and 1,000 per additional score. We billed both plays of common suffixes. The local construction charges counted geometric screening and the 16 possible White toggles in a configuration, not the CPU used to enumerate and select symbolic templates. The mean bill was 37,494 credits, ranging from 35,656 to 39,346 against 48,000. Initial demonstrations, graph construction, model fitting, template arithmetic and audits are outside this ceiling.

## Detection and recovery

For equal expected payoffs, each paired difference has variance eight. The sum of eight squared differences divided by eight was tested at 1% against a chi-square distribution with eight degrees of freedom. The residual comparison used the best unpenalized lower-order residual sum of squares at a nominal 1% threshold with 44 degrees of freedom. A positive signal permits triple fitting. Penalized selection can retain the simpler rule. The compiled triple uses three selected indicators, bias minus two, a ReLU and the fitted multiplier. Test costs are clean and exact recovery requires every one of 256 held-out trajectories per player to match. Acquisition starts exclude symmetries of evaluation starts.

| Hidden pattern | Alerts | Exact | Rate |
|---|---:|---:|---:|
| KKR | 192 | 165 | 85.94% |
| RKR | 192 | 181 | 94.27% |
| KRK | 192 | 184 | 95.83% |

Detection exceeded 80% pooled and 50% per law. Random equal-statistic pairs detected 36.46%. The targeted advantage was 63.54 percentage points [60.07, 67.01]. Across seven lower laws, 11 of 1,344 trials alerted (0.82%) and no triples were committed. Lower accuracy matched pair-only under the same exposure. Recovery exceeded 75% pooled and 50% per law. Its advantage over pair-only was 92.01 points [90.10, 93.92]. Intervals are paired 20,000-draw percentile bootstraps over players. Scores and test games are shared across multiple rows.

| Schedule and policy | Three-event recovery |
|---|---:|
| Random matched, paired trigger | 34.38% |
| Targeted, paired trigger | 92.01% |
| Targeted, residual trigger | 92.01% |
| Targeted, always search | 92.01% |
| Random matched, always search | 92.36% |
| Shuffled, always search | 92.53% |

The advantage of targeting concerns the decision to open the larger search. It did not set a higher ceiling for unconditional fitting. There was no incremental benefit over residual detection on the targeted observations. Of the 46 misses, 27 models correctly selected the triple but added an erroneous check charge. The other 19 chose RKK instead of KKR. On KKRR the test alerted 156 times in 192 trials, with 153 triple commitments and zero exact recovery. A detected discrepancy cannot certify that the next order will suffice.

## Cost of specialization and exploratory mixed design

The target prefixes produce no checks. Recovery of the seven simpler rules was only 830/1,344 (61.76%), including 5/192 for the edge-check interaction. The locked preservation test compared with the same-data pair baseline. Both struggled, so zero incremental loss does not mean high absolute competence.

After scoring, we kept four targeted pairs and replaced four with eight broad probes, four of them directed toward checks. Starting demonstrations, test histories and noise draws were reused. The paired test used four degrees of freedom. Mean credits rose to 40,656 (+8.4%), with a peak of 44,306. Triple recovery reached 549/576 (95.31%). Simpler recovery rose to 1,100/1,344 (81.85%). These are exploratory counterfactual results. A fresh comparison should vary the allocation at matched expenditure and require an absolute floor for retained competence.

## Verification and scope

Independent move generation verified 9,216 experimental prefixes across the three schedules. All 3,072 matched pairs shared every checked lower-order feature and suffix event sequence. Compiled weights passed independent checks on 5,947,392 cost predictions across 23,232 evaluation rows. These are repeated computations on shared histories, not independent games. The simulator controls both colors and permits repetition without clocks or draw claims. The work tests discovery of payoff rules and offline trajectory selection in a bounded chess environment. Live chess strength, spontaneous operator invention and universal minimum dimensionality remain open.
