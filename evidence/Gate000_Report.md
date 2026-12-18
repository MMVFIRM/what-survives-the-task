# Gate 000 | Can formal rules be compiled into neural weights?

**PASS · 138 networks · 368,666 rule–input pairs · 0 raw output errors**

A deterministic Python compiler turned supplied expressions into feedforward networks. It received only the input width and expression. All networks were saved before reference outputs were generated. A separate NumPy runtime loaded only the weights and biases and used matrix multiplication, addition and ReLU. No optimizer, training examples, learned feature extractor or symbolic rule interpreter was used at inference.

| Test | Networks | Exhaustive evaluations | Errors |
|---|---:|---:|---:|
| NOT, AND, OR, XOR, implication, majority | 6 | 26 | 0 |
| 12-bit odd parity | 1 | 4,096 | 0 |
| Unsigned 8-bit greater-than | 1 | 65,536 | 0 |
| Knight attack | 1 | 4,096 | 0 |
| Knight attacks two distinct targets | 1 | 262,144 | 0 |
| Seeded Boolean expressions on eight bits | 128 | 32,768 | 0 |
| **Total** | **138** | **368,666** | **0** |

The total counts evaluations across rules. Two generated expressions were constant and retained. These are exhaustive checks on specified domains, with no statistical extrapolation to new rules. Outputs had to equal 0 or 1 exactly, before any rounding. The local protocol is included.

## Why compilation works

For integer z and k, the indicator of z ≥ k is exactly ReLU(z − k + 1) − ReLU(z − k). Below k both units are zero. At and above k their difference is one. Taking z as an integer linear form gives a threshold gate. For binary inputs, AND uses a sum threshold equal to the number of operands, OR uses one, and NOT tests whether the negated input is at least zero. XOR expands into AND, OR and NOT. The compiler substitutes each pair’s difference into the next layer’s weights. Nonnegative inputs and previous Boolean results pass unchanged through any needed identity ReLU channels. Induction gives exact composition in exact arithmetic. The final affine layer returns a scalar.

For example, the saved AND network computes ReLU(x₁+x₂−1) − ReLU(x₁+x₂−2). On binary inputs the second term is always zero. This general construction leaves room for optimization.

## Chess audit

The fork network takes six integers in 0–7, ordered by knight file and rank, then each target’s file and rank. It has six hidden layers and 3,852 scalar parameters, including biases and zeros. Only 534 are nonzero. The expression tests coordinate differences of ±1 and ±2 in either order, plus target inequality. The evaluator instead checks squared distance 5 and distinct targets. Of 64³ ordered tuples, 1,672 were positive. Coincident squares were included. A second audit enumerated legal on-board knight offsets from each square and ordered pairs of distinct destinations. It found zero false positives and zero false negatives.

Inverting the output layer of each network caused every comparison to fail as expected. A supplementary fault test changed one first-layer coefficient in the fork network from 1 to 0 in memory. It missed 418 of the 1,672 positives with zero false positives. Even this damaged network scored 99.84% overall. Exactness and class-specific checks matter on sparse predicates.

This tests attack geometry only. A pinned knight, side to move, target values, king safety and tactical utility are outside the input representation.

## Limits and next test

Float32 cannot represent every integer. In a separate boundary probe, the rule x ≥ 16,777,217 produced [0, 0] for [16,777,216, 16,777,217] where [0, 1] was required. Check intermediate sums and bias ranges before expanding domains. Real-valued inputs can give fractional outputs. The compiler assumes valid typed expressions and does not enforce those bounds.

This establishes a constructive translation for supplied rules. A human-designed compiler determines topology and weights. No agent inferred a rule or edited a pretrained player. The 33 hidden layers for left-associated parity also illustrate that correctness alone does not establish efficiency.

For Gate 001, freeze the compiler and let an agent query a hidden environment. Keep full evaluation labels private. Require it to emit a compact expression and record queries, expression size, counterexamples and exhaustive errors on unqueried inputs. Include randomized variations to detect embedded answers. Evaluate the inferred expression separately from its compiled network to isolate discovery failures.
