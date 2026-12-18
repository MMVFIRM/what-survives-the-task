# Gate 017 | Can a player keep every win while updating?

**The verified archive preserved every win but missed the two-ply performance target.** On the harder ring test, it raised the forced-win rate from 6.58% to 42.79%. Immediate replacement reached 54.91%. The archive retained 74.91% of that improvement, short of the required 90%. Checking every legal move against the proof set produced a slightly higher 44.52% at roughly one seventy-fourth of the archive's added storage.

## Primary evidence

We rebuilt the eight-stage exploration sequence for the 24 Gate 016 players. Each player had a newly reserved fifth of outside position classes disjoint from its prior reserved fifth. The original sequence was separately replayed. The two runs share upstream players and the same endgame. Every checkpoint used the same reserved starts within its sequence. All familiar actions stayed fixed.

![Eight update checkpoints](Gate017_Updates.png)

| Update policy | Center final | Ring final | Center losses | Ring losses |
|---|---:|---:|---:|---:|
| Never update | 81.61% | 6.58% | 0 | 0 |
| Replace weights without routes | 82.72% | 26.26% | 25,058 | 24,169 |
| Replace immediately with routes | 99.62% | 54.91% | 12,857 | 14,905 |
| Verified routes with frozen fallback | 98.18% | 33.25% | 0 | 0 |
| Global validation | 99.75% | 55.26% | 9,071 | 8,736 |
| Local validation | 99.75% | 54.41% | 8,161 | 6,340 |
| Counterexample rollback | 95.60% | 38.76% | 5,175 | 1,131 |
| Verify only the newest proposal | 99.46% | 40.73% | 187 | 2,005 |
| Verify proposals from the archive | 99.82% | 42.79% | 0 | 0 |
| Check every legal move | 99.92% | 44.52% | 0 | 0 |

Final percentages are means over 12 seeds per region at 80% exploration. Losses count reserved starts that went from a forced win to no forced win at an update. They are summed over eight transitions and twelve players. A position regained and lost again counts twice. Counts do not represent games played or permanent losses. The primary safety check was stronger, examining all 175,168 legal White positions for every update.

The immediate player improved its mean ring score at all eight updates. At the last update alone it gained 3,178 reserved wins and lost 2,572. Its mean rose from 54.12% to 54.91%. Across all updates, it lost 14,905 ring wins but finished with only 21 original ring wins still missing. Endpoints conceal reversals in both directions.

## What earned an update?

A position enters the proof set when the observed graph establishes a forced mate against every legal reply, with the familiar player's moves fixed. An unobserved continuation cannot certify victory. At proven outside positions, the player takes the stored move that advances the proof. At an unproved outside position, the archive tries the most recent network proposal first. It accepts a move only when it mates immediately or every Black response reaches a proven position. It tests earlier proposals in reverse order, then falls back to the original action. The all-moves control uses the same rule on all legal moves, with deterministic ties. It needs the original player, the stored routes and a 32 KiB proof bitset.

The archive gained 18.21 center points [12.61, 24.19] and 36.21 ring points [25.09, 47.56] over the frozen baseline. Its retained gains were 101.07% and 74.91%. The entire-board comparison found zero win reversals for the archive, all-moves player and routes with frozen fallback. By contrast the newest-only rule lost 21,883 whole-board ring wins across updates. A safe new proposal does not help when a previously successful proposal disappears and the fallback is weaker.

The all-moves control beat the archive by 1.73 ring points [0.56, 3.40] while using about 110,098 extra bytes versus 8,171,466 for the archive. Both share a frozen base. These figures count deployed weight arrays, routes, proof bits and relevant validation switches. They exclude the runtime, file headers, and the offline cost of learning which states to explore. The control still relies on the graph evidence acquired during the experiment.

## Why the preservation argument works

1. Observations accumulate. A certified mate remains available when more actions are observed because all legal defensive replies were included when the move was first certified. Recomputed route choices follow a finite proof to mate.
2. For an archive or all-moves decision, a move that qualified previously remains an available proposal, or the state itself becomes certified. Any replacement at that position is also certified to win.
3. Consider a previously winning start. Until the first changed move it follows its old winning policy. Any first change leads to a proven win. If no move changes, the old policy still wins.

This reasoning depends on the finite, stationary endgame, exhaustive replies, preserved candidate availability and unchanged fallback. It protects the existence of a forced win. Mate length and move choices can change. A sampled model of an unknown opponent would need additional assumptions.

## Validation and rollback

The global and local methods test a network one batch after training, using the newly exposed roots before adding that batch's verified routes. They compare candidate and incumbent proof counts under the observed graph. Local votes group positions by Black king distance from the edge and separation between the kings. Rollback traces a counterexample to a changed action and revokes its group until no previously provable victory is lost on that graph. A previously winning but unproved position outside the observed evidence still has no such protection. These delayed policies use up to the 60% network at the final checkpoint, with current routes.

## Follow-up experiment with additional search

The original test capped all players at two plies. In an exploratory extension we allowed two, four, six or eight plies of search for a forced route into the proof set. No extra position was added to the training data. We then gave immediate replacement the same nominal search horizon, using its learned value at unresolved leaves. Both enforce frozen familiar moves and stored routes. Equal depth does not imply equal runtime.

| Plies | Verified ring wins | Immediate ring wins | Verified whole-board losses | Immediate whole-board losses |
|---:|---:|---:|---:|---:|
| 2 | 44.52% | 54.91% | 0 | 163,523 |
| 4 | 51.03% | 60.06% | 0 | 244,676 |
| 6 | 60.62% | 40.44% | 0 | 191,069 |
| 8 | 67.79% | 30.55% | 0 | 173,068 |

At four plies the verified player retained 91.96% of the original two-ply reference gain but only 83.11% against the depth-matched reference. At six plies it reached 100% in the center and 60.62% on the ring, beating the six-ply immediate player by 20.18 ring points [12.42, 28.66]. The drop in the immediate player deserves separate investigation. Its evaluator was fitted for two-ply deployment and deeper searches can use it on different leaf distributions. These comparisons do not isolate the reason or establish that more search generally hurts neural players.

The original Gate 016 sequence replay gave 49.38% archive, 50.26% all-moves and 58.82% immediate on the two-ply ring test. At six plies the verified replay player reached 63.66%. These extensions do not change the primary verdict.

## Checks and limitations

The two-ply evaluation covered 3,840 policy checkpoints including replay. We compared win masks by independent forward and reverse fixed-point algorithms on the same legal graph. The original sequence reproduced Gate 016's reserved win counts for all three reference arms. We checked 2,203 standalone moves and 18 additional proof-search moves. A win requires mate against every defense. Stalemate, rook capture and infinite evasion draw. No clocks or castling. Intervals use 20,000 paired seed resamples per region with no multiplicity adjustment. The proof procedure, representation, objective and update rules were human-designed. This is evidence about preserving forced wins in one finite game, not a guarantee for unrestricted self-modification.

## Gate 018 proposal

Lock a new test of the depth effect. Compare a player that searches only until it has a proof with depth-calibrated neural evaluation and fixed-depth minimax. Match the number of legal continuations inspected, measure cost per preserved new win, and track the positions where deeper evaluation reverses a winning choice. Keep the no-loss requirement and add a limit on mate-length regressions.
