# Does experience lower the cost of learning?

**Learning to learn   /   Gate 000   /   Early transfer observed. Progressive improvement criterion failed.**

A learner trained on 256 networks needed 9.67% fewer experiments than its untrained counterpart to find a route from every state in three unfamiliar systems. It carried no maps across tasks. The gain came from a learned preference for which move to test next.

The stronger prediction was that experience would keep reducing the cost of acquisition. From four to 256 training worlds, the primary estimate was just 0.90% with a 99% interval from −3.63% to +5.13%. A fixed rule for trying return paths used fewer probes than the trained learner in every primary stream.

![Learning curves](Learning_Gate000.png)

> Figure 1. Left, means across three withheld families with one standard error over 48 streams per study. The dashed line is the primary fixed heuristic. Right, separate families in a follow-up with new seeds. The follow-up was designed after the primary results.

## What a flat average conceals

From 16 to 1,024 worlds in the follow-up, probes fell 10.36% on shift registers but rose 5.22% on Hanoi and 7.49% on token swaps. The combined saving was 0.12%. Continued learning changed the strategy. Its value depended on which environment came next.

> This is a controlled study of one learner on hidden deterministic transition systems. The transition rules change across families. The interface, planner, goal, features and feedback format stay fixed.

---

# 1   The experiment

Imagine arriving in a building with numbered rooms, three switches in each room and one designated exit. A switch takes you to a room, sometimes the one you are in. You can reset to any room. You pay for every switch you try. Stop only when you can tell someone in every room how to reach the exit using routes you have actually observed.

The agent knows the number of states and the goal. Each paid probe reveals one transition. An identical planner tracks reachability using purchased edges. The learner chooses among untested actions in unsolved states. Each task starts from an empty map. A solution needs at least n − 1 probes, one per non-goal state. There are at most 3(n − 1) possible probes. The score divides the count by n − 1 to compare different sizes.

## Separation between practice and test

Practice draws one of four generators uniformly. A ring with extra shortcuts, a tree with blocked moves, three random matchings and a directed cycle with two permutations supply 18 to 32 states. Graphs must permit reaching the designated goal from every state. Target worlds use different transition procedures.

| Withheld family | States | Action dynamics |
|---|---|---|
| Towers of Hanoi | 27 | Legal disk move between a peg pair |
| Four-token ordering | 24 | Swap adjacent tokens |
| Binary register | 16 or 32 | Shift in a bit or reverse the bits |
| Random stress control | 18 to 32 | Random directed transitions |

The generator independently scrambles state identities and the three action names in each world. A single action permutation applies across a world. Goals and tie priorities vary. Several targets are relabelings of the same graph. The panels sample instances within families, not independent inventions of new domains.

## What persists

The agent accumulates ridge regression statistics for 12 supplied features, including known reachability, incoming edges, observed reversals and blocked moves. For each purchased move it awards 1 for entering a solved state, 0 for returning to a known predecessor or itself, and 0.45 otherwise. The next world uses the resulting linear ranking. This reward is a designed proxy for progress. Its scale and the ridge penalty of 50 are fixed.

> Neither the planner nor the feature language is learned. Only the ranking changes across worlds. During each target task the features respond to new observations, but the transferred coefficients stay frozen. No test outcome updates later snapshots.

---

# 2   The primary decision

Each of 48 streams supplied 256 practice worlds. Snapshots at six experience levels faced the same eight instances per family per stream. All arms had the same state and action labels, tie priorities, goal and terminal criterion. Average normalized costs first within family, then equally across the three primary families. Report the random control separately.

| Experience or control | Hanoi | Swaps | Register | Primary | Random |
|---|---|---|---|---|---|
| Reset, zero prior worlds | 2.046 | 1.772 | 1.907 | 1.908 | 1.726 |
| 1 world | 2.224 | 1.932 | 2.089 | 2.082 | 1.750 |
| 4 worlds | 1.715 | 1.539 | 1.964 | 1.739 | 1.730 |
| 16 worlds | 1.616 | 1.558 | 2.004 | 1.726 | 1.954 |
| 64 worlds | 1.639 | 1.665 | 1.912 | 1.739 | 1.924 |
| 256 worlds | 1.659 | 1.686 | 1.826 | 1.724 | 1.876 |
| Shuffled utility | 1.602 | 1.920 | 1.862 | 1.794 | 1.866 |
| Learn within each target only | 2.026 | 1.866 | 2.111 | 2.001 | 1.580 |
| Fewest probes first | 1.949 | 1.659 | 1.785 | 1.798 | 1.572 |
| Fixed return preference | 1.434 | 1.218 | 1.897 | 1.516 | 1.630 |

> Table 1. Mean probes per non-goal state. The fixed return rule favors testing a move back toward an already solved state, especially when the same action could reverse the previous move. It also penalizes repeated work. The shuffled arm permutes utility labels within each practice world on the learner’s actual evidence.

## Criteria recorded before scoring

| Final learner compared with | Saving | 99% paired interval | Streams cheaper |
|---|---|---|---|
| Reset | +9.67% | +8.27 to +11.11% | 47 / 48 |
| Four worlds | +0.90% | −3.63 to +5.13% | 25 / 48 |
| Shuffled utility | +3.95% | +2.01 to +5.96% | 36 / 48 |
| Learn within target | +13.87% | +12.62 to +15.19% | 48 / 48 |
| Fewest probes first | +4.13% | +2.41 to +5.91% | 38 / 48 |
| Fixed return preference | −13.68% | −15.59 to −11.65% | 0 / 48 |

The final gain exceeded 5% and was positive in all primary families. The slope across log₂(1 + experience) was −0.0333 (99% interval −0.0378 to −0.0289). The four-world comparison failed. The separate practical superiority criterion also failed.

---

# 3   What more experience changed

The exploratory follow-up used 48 fresh streams and extended practice to 1,024 worlds. The trained agent again used fewer probes than a beginner. The result at four worlds was sensitive to the sampled streams. In this run 256 worlds beat four by 5.40% (99% interval 1.13% to 9.16%). That difference is compatible with a modest early gain.

| Follow-up comparison | Saving | Descriptive 99% interval |
|---|---|---|
| 1,024 vs zero prior worlds | +9.72% | +8.39 to +11.02% |
| 1,024 vs four | +4.93% | +0.59 to +8.85% |
| 1,024 vs sixteen | +0.12% | −3.64 to +3.34% |
| 1,024 vs 256 | −0.49% | −1.38 to +0.38% |
| 256 vs four, weighted 64 times | +6.31% | +4.17 to +8.44% |
| 1,024 vs fixed return preference | −14.31% | −15.89 to −12.64% |

> Table 2. Replicating early records increases their weight against regularization without adding evidence. Fresh experience outperformed that control. The primary and follow-up estimates use ratios of means and 20,000 paired bootstrap draws of entire streams. Intervals are conditional on these generators and do not adjust for multiple exploratory contrasts.

## Did it pay for itself?

Primary training consumed 11,301 probes per stream on average. Raw target cost fell from 46.08 to 41.51 probes. Dedicated training would take about 2,473 similar future tasks to repay against reset at that rate. If those practice tasks were required work, learning already saved 772 probes versus reset during practice. The fixed return rule cost 36.52 probes on the primary targets. There is no projected target saving against that rule.

Primary simulation CPU time averaged 50 microseconds per final target and 64 for reset. These timings include trace construction and solution checks, exclude generator setup and file output and use fixed arm order. They cannot establish deployment speed.

## Stress case

On random directed graphs the 256-world learner used 8.69% more probes than reset (99% interval 2.31% to 14.76% more). Prior experience can be actively misleading. Even the positive transfer observed here should be stated with its environmental conditions.

---

# 4   Interpretation and next test

A student who has already seen many maps may learn which door is worth opening first. That is useful even when the old maps are gone. This experiment found a measurable version of that ability. The strongest evidence is the comparison with shuffled utility, since even that control learns preferences from the distribution of visited states.

The stronger hypothesis requires sustained reductions in the cost of learning. A negative overall slope is insufficient. One poor first experience and an early recovery can produce such a slope with almost no subsequent progress. The final comparison against four worlds was included to guard against precisely this ambiguity.

## A specific competing explanation

One set of weights must serve reversible puzzles and systems that discard information. Moving a disk can be undone with the same peg pair. Shifting a bit out of a register can destroy information. A policy that has learned to prioritize likely reversals might spend its probes poorly when the dynamics change. The opposite late trends motivate this hypothesis but do not identify its cause.

The next test should compare this shared ranking with a learner that uses a small paid sample to estimate reversibility before choosing a strategy. Give a fixed hand-coded selector, a learned selector and a single fixed policy the same total budget. Use the same initial probes for all arms, count them in the total and include a control with shuffled context. Withhold whole new generators. Require a late-stage gain over the strongest fixed method and report the loss on misleading environments.

## Audit and scope

The primary and extended studies evaluated 33,792 target policies across 3,072 generated instances including the stress panel. A separate Python checker validated 1,462,425 purchased transitions and replayed 845,340 starting states including goals. All policies reached their goals through observed edges. Removing the final query left at least one start unsolved in every case. This checks the saved tasks and policies, not independent implementations of the generators.

The programs, local pre-run hashes, acquisition traces and bootstrap calculations accompany the report. Local hashes are integrity checks without external registration. There was no human participant or language model being retrained. The experiment concerns a small adaptive search policy, with unrestricted resets, complete state identifiers and no penalty for route length.

**Decision. Experience transferred across unseen transition rules. Sustained improvement and practical superiority remain unestablished.**
