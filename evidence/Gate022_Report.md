# Gate 022 | When does a player need a larger rule language?

**Fail against the locked recovery criteria.** The conditional learner recovered 241 of 768 unfamiliar rules exactly (31.38%). It needed 75% pooled and at least 50% for each law. Only the king-then-rook rule reached its individual threshold. In the same data, a learner allowed to search all supplied compositions recovered 381 (49.61%). Both methods with the original bank recovered zero. All 241 exact conditional recoveries also selected the intended expression.

![Exact recovery by rule](Gate022.png)

## What changed

The original bank uses 131 linear combinations of six event totals. It loses information about which events occur together and their ordering. All methods used a frozen Gate 021 king-and-rook player, random legal defense, the same 24 initial scored games per trial, Gaussian score noise of standard deviation two, and an unknown score offset. The four new laws charge one unit per White move plus a fee.

| Hidden fee | Alerts | Proposals | Accepted | Exact | Always expanded exact |
|---|---:|---:|---:|---:|---:|
| Two per rook turn immediately after a king turn | 160 | 159 | 147 | 97 | 142 |
| One per pair of checks in chronological order | 93 | 85 | 82 | 74 | 108 |
| One per diagonal king turn paired with a later check | 83 | 70 | 65 | 58 | 95 |
| Two per check while Black king is on an edge | 40 | 25 | 18 | 12 | 36 |
| **Total** | **376** | **339** | **312** | **241** | **381** |

Each row comprises 24 players × 8 draws. The test set for each player contains 64 starts with four trajectories per start, held out by symmetry class from discovery. The starts are within the player's familiar winning region. Test trajectories allow up to 18 exploratory turns, versus nine during conditional training. Every original-bank vector made a nonconstant error on every player and primary law. Even the smallest range of signed errors was six units. An arbitrary constant shift cannot repair those errors. This finite witness establishes that the original bank lacked exact solutions for these tests.

## What the agent could build

After ten broadly directed probes, the agent tests the original bank for residual error above 1.28 times the expected sum of squared noise for a fixed rule after intercept fitting. This is a heuristic threshold. On an alert it creates 60 pair features using the five nonconstant event channels. It can combine two simultaneous events, adjacent White turns, or two events separated by any positive number of White turns. The learner adds at most one feature with coefficient 1, 2 or 3 to an original rule. It scores residual improvements with a complexity penalty, then freezes the best proposal and its original rival.

For up to five challenges the agent generates histories favoring either proposed event or their combination. It purchases the score of the most distinguishing candidate in each round. It accepts only after at least two challenges and a cumulative squared-error improvement above four. No proposal refitting occurs after these challenges. The always-expanded comparator can use the same challenge observations for refitting. Its advantage therefore combines wider access to candidate rules and a different use of the evidence.

As an example, a recovered transition rule adds two times the sum of ReLU(king at the previous White turn + rook at the current turn − 1). For binary inputs, this activation counts the required transition. The saved 23 integers specify the old linear weights, two event selectors, bias, scale and relative-time mask. We checked direct compiled execution against symbolic evaluation on 196,608 adaptive primary trace predictions plus controls and the boundary test. Independent arithmetic replay verified the cost metrics and menu choices for all 1,572,864 predictions across arms. These are repeated predictions on shared test histories. The learner constructed expressions within a human-defined grammar. The new relationships were absent from its original bank but available through the supplied operators.

## Comparison and prices

| Method | Primary exact | Mean absolute cost error | Mean excess cost of choice | Incremental credits |
|---|---:|---:|---:|---:|
| Gate 021 always directed | 0% | 3.591 | 0.01416 | 12,296 |
| Original bank on adaptive evidence | 0% | 3.346 | 0.01005 | 30,320 |
| Conditional expansion | 31.38% | 1.676 | 0.00366 | 30,320 |
| Always expanded on adaptive evidence | 49.61% | 1.093 | 0.00252 | 30,320 |

Exact recovery means all 256 underlying costs are correct without offset adjustments. Choice selects the lowest predicted cost among four completed trajectories from the same start. Excess cost is the true cost above the best available trajectory. All four histories are visible before selection. Ties favor earlier entries, and familiar play comes first. This makes the comparison easy and limits interpretation. No online chess improvement, new win rate or adversarial preservation was tested.

The paired exact recovery advantage over either original-bank control was 31.38 percentage points [26.17, 36.72]. Conditional expansion trailed always-expanded by 18.23 points [15.63, 20.83]. Excess choice cost fell by 0.01050 units [0.00738, 0.01373] versus Gate 021. Intervals use 20,000 percentile draws of 24 whole players. All trials reuse the same endgame.

No arm exceeded the incremental cap of 48,000 credits. We charged 10 per executed ply, one per screened move or reply, and 1,000 per purchased score. The initial demonstrations, graph preparation, evaluation and fitting CPU are outside that cap. Gate 021 spent less on average. The matched-data original bank isolates whether those extra observations alone suffice.

## Failure analysis

The agent never accepted a new feature on 576 familiar-law trials, meeting the 5% false expansion ceiling. It still chose the wrong original rule five times. The always-expanded comparator chose an added term 24 times on familiar laws. For a separate boundary law charging two for a rook move after two consecutive king moves, the conditional learner accepted 41 of 192 approximations. None recovered the full law. A useful local improvement can still leave the representation incomplete.

In a post-run diagnostic we used noiseless discovery costs to ask how closely the best old rule could imitate each new one after fitting an offset. In 380 trials the best old rule was within one unit of root mean square error, half the noise standard deviation. Of those, 26 were indistinguishable on the discovery histories. The learner recovered 26 of the 380 weakly separated cases (6.84%), compared with 215 of the remaining 388 (55.41%). These groups differ in law composition, so the association does not isolate causality. The agent missed 392 novel cases before generating any proposal.

## Gate 023 recommendation

Test whether actively looking for two histories with identical old event totals but different event order or overlap exposes a missing rule. Every original vector predicts equal costs for such a pair. Repeated score differences could trigger expansion even when overall prediction error is small. Charge the full cost of finding pairs and compare against broad probes and an always-expanded learner with identical refitting rights.
