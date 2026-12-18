# Can an agent learn which strategy to use?

**Gate 001   /   Strategy selection transferred. Its economic value depended on the environment.**

Give the agent six moves in a world it has never seen. It must then choose how to investigate the rest. On four new types of puzzle, a learned selector used 13.98% fewer probes than the same mix of strategies assigned independently of the observations. It also beat the best single strategy given those six probes by 13.17%.

The same effect appeared on the earlier puzzle families. Yet a fixed rule that began solving immediately outperformed the learned agent there. Knowing which strategy to use and recovering the cost of finding out are separate achievements.

![Strategy selection and learning curves](Learning_Gate001.png)

> Figure 1. Primary results. Left, equal-weight family averages across 48 streams. Right, 576 tasks per family. The agent could see the six outcomes and the partial map. It received no label identifying the family or the best strategy.

## How to read the result

The learner favored return moves on puzzles where the same action can undo itself. On tasks where moves can erase information it usually selected a strategy that penalizes observed self-loops. This behavior emerged from the relative cost of solving practice worlds. The experimenter supplied the features, strategies and diagnostic procedure. The learner chose among those strategies autonomously.

> The practice curriculum changed after Gate 000. Control B trains the earlier learner on the new curriculum for a direct comparison.

---

# 1   The locked test

Each task begins with an unknown deterministic map, three actions per state and a designated goal. A paid probe resets to a chosen state and reveals one action’s destination. The same planner must prove a finite route to the goal from every state using observed moves alone. Every attempted move counts. Cost equals probes divided by the number of non-goal states. One is the lower bound.

## What the learner could carry forward

Each training stream supplied 1,024 maps drawn from six generators. These included rings with shortcuts, trees with blocked ports, random matchings, and three kinds of directed cycle with permutation, random or concentrated extra destinations. Practice allocated one strategy at random per map. Each selector saw only the cost of the assigned strategy on that map. A regression forest with 32 randomized trees predicted normalized cost from eight counts derived from six probes and a candidate strategy code. The lowest predicted cost won.

For evaluation we froze the model, reset all maps and permuted state and action names. Every policy saw the same goal and tie ordering on each task. Only the eight summary counts entered the selector. The simulator separately ran every candidate for counterfactual scoring. The fitting program never reads the evaluation scores.

| Agent | Decision rule |
|---|---|
| A · Reset | Random tie priorities among eligible actions |
| B · Single ranking | Gate 000 ridge learner on the new practice stream |
| C · Fixed selection | Return after two successful reversals, else spread |
| D · Passive selection | Learn from six ordinary coverage probes |
| E · Diagnostic selection | Learn from three attempted out-and-back pairs |
| Fixed hybrid | Start with return, switch by observed reversal rate |

## Strategies available to C, D and E

Return favors evidence that a move leads back to a solved state. Spread prioritizes the least explored states. Avoid loops favors coverage while penalizing actions observed to lead back to the same state. C uses the first two. The learned selectors can use all three. Constant controls force each strategy with or without a six-probe prefix.

For C and E, try the same action from the destination when legal and still useful. Otherwise continue with ordinary coverage. Every selector commits after six probes and retains those edges. The hybrid can revise its behavior during play and has no compulsory prefix.

> The eight counts cover self-loops, repeated destinations, returns to prior starts, entry into solved states, attempted and successful paired reversals, and witnessed reverse edges with matching or arbitrary action names.

---

# 2   What the controls establish

The earlier panel tests fresh Hanoi, token-swap and shift-register tasks. The new panel tests pancake prefix flips, modular reflections, a directed grid with reset and modular doubling with reset. A separate stress panel uses random directed graphs. The new generators share structural motifs with practice. All use the same interface, unrestricted resets and supplied planner.

| Mean probes per non-goal state | Earlier | New | Random |
|---|---|---|---|
| A · Reset | 1.912 | 1.817 | 1.732 |
| B · One learned ranking | 1.746 | 1.763 | 1.841 |
| C · Fixed selection | 1.564 | 1.560 | 1.559 |
| D · Passive learned selection | 1.763 | 1.713 | 1.621 |
| E · Diagnostic learned selection | 1.534 | 1.428 | 1.593 |
| Fixed hybrid, no required diagnosis | 1.475 | 1.482 | 1.574 |
| E choices reassigned independently | 1.661 | 1.660 | 1.593 |
| Best constant after E’s six moves | 1.583 | 1.644 | 1.559 |
| Best per task in hindsight after six moves | 1.463 | 1.352 | 1.347 |

> Table 1. Lower is better. Reassignment integrates all within-stream, within-panel permutations of choices. It preserves strategy frequencies and changes their alignment with the task. The hindsight row uses all outcomes and is unavailable to the agent.

| E’s saving against each control | Earlier (99% interval) | New (99% interval) |
|---|---|---|
| Reassigned choices | 7.66% [6.88, 8.40] | 13.98% [13.25, 14.70] |
| Best constant after diagnosis | 3.11% [2.10, 4.10] | 13.17% [12.57, 13.74] |
| C · Fixed selection | 1.89% [1.04, 2.73] | 8.51% [7.43, 9.57] |
| D · Passive selection | 13.00% [11.91, 14.06] | 16.66% [15.36, 17.93] |
| Fixed hybrid | −3.98% [−5.06, −2.91] | 3.68% [2.31, 5.01] |

E tied for the lowest realized cost among its three options on 77.31% of earlier tasks and 77.69% of new tasks. On random graphs its reassignment advantage was effectively zero. Diagnostic and passive training produced different observations, so E versus D measures the full procedure, including the effect of different opening moves.

> Each panel uses 12 instances per family and stream. Percentages compare unrounded means. Intervals use 20,000 paired bootstrap draws over whole streams and condition on the generators. No simultaneous coverage is claimed.

---

# 3   How much experience was useful?

Both panels required improvement from 16 to 1,024 and from 256 to 1,024 practice tasks. The primary run cleared both tests, but the lower bound on the later comparison was only 0.0015% for the earlier families. We kept that result and repeated the protocol with 48 additional streams, changing all sampling and model seeds. This tests seed sensitivity within the same generators.

| Savings at 1,024 tasks | Earlier families | New families |
|---|---|---|
| Primary vs 16 | 11.37% [8.98, 13.53] | 14.82% [13.26, 16.33] |
| Primary vs 256 | 0.86% [0.002, 1.71] | 1.02% [0.23, 1.95] |
| Repeat vs 16 | 13.00% [10.65, 14.95] | 14.45% [13.19, 15.79] |
| Repeat vs 256 | 0.87% [−0.14, 2.08] | 0.82% [0.10, 1.84] |
| Combined vs 256 | 0.86% [0.21, 1.59] | 0.92% [0.37, 1.57] |

> Table 2. Paired 99% intervals. Combined estimates are exploratory with 100,000 draws. The fresh earlier panel missed the required positive lower bound despite a similar point estimate. The evidence favors a small late gain. It does not establish sustained acceleration.

## A simpler explanation for the learned choices

The initial fixed selector used coverage when reversals were uncommon. The first run suggested an alternative. We froze the following rule before the repeat.

**If at least two paired moves successfully reverse, use Return. Otherwise use Avoid loops.**

With the same six probes, this rule matched E on 88.54% of the earlier tasks and 94.66% of the new tasks in the repeat. E used 0.83% more probes on the earlier families (99% interval 0.26% to 1.42%) and 0.78% more on the new ones (0.42% to 1.15%). These are comparisons against the simpler rule as denominator.

This was a human interpretation of the primary behavior. The model never had to state the rule. Agreement on these instances cannot establish that its internal decision procedure is identical. The initial test demonstrated learned selection. The follow-up shows how little machinery was necessary to reproduce much of its benefit.

---

# 4   Decision and stopping point

| Question | Primary | Fresh streams |
|---|---|---|
| Did diagnostic selection use context effectively? | Passed | Passed |
| Did passive selection do the same? | Failed | Failed |
| Did the diagnostic procedure beat passive selection? | Passed | Passed |
| Did the learned policy beat all practical controls? | Failed | Failed |
| Did both panels clear both experience thresholds? | Passed | Failed |

Context required a positive lower bound against reassignment, the cheapest strategy on the practice stream and every fixed strategy after the same opening. Practical superiority additionally required beating A, B, C, the three immediate strategies and the hybrid, with at least 3% mean savings over the strongest. Both panels had to pass. Only the new panel met the practical requirement against the original controls.

## Economics of diagnosis

The primary learner spent about 43,247 probes per practice stream. On the new panel it averaged 33.50 raw probes per task against 34.85 for the fixed hybrid. At this mix, dedicated training would take roughly 31,900 future tasks to repay in probe counts alone. On the earlier panel E used 36.95 probes against 35.56, so no positive payback follows. Practice as required work would change the accounting. Neither comparison includes a price for computation.

Even a perfect choice after the six diagnostic probes could save only another 4.33% of E’s raw probe count on earlier tasks and 5.19% on new tasks. That ceiling applies to this opening and menu alone. Choosing a better opening or changing strategies mid-task could change it.

## Verification and limits

Across the two studies a separate checker validated 110,592 underlying policy traces on 9,216 generated evaluation tasks, covering 4,444,706 purchases and 2,737,764 starting states including goals. It checked prefix features and solution paths, and verified that removing the final purchase broke complete coverage. Selector outcomes reuse those traces. The checks do not constitute an external replication.

**Close this benchmark. Within a fixed game interface and a supplied strategy menu, the agent learned which method to use on unfamiliar dynamics. The evidence does not support a general advantage over simple adaptive rules or indefinitely increasing learning efficiency.**

> The strongest transferable result is the association between early evidence and a useful choice. The experiment did not test invention of strategies, independent design of the diagnostic procedure, or transfer between unrelated domains.
