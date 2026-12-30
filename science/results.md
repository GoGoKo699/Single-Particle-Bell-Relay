# The conditional parity formula

Stations are numbered 0 through L. Every edge supplies w independent copies of $`(|10\rangle+|01\rangle)/\sqrt2`$, the first mode at its left end. All inputs have the indicated relative phases in a common convention. Stations may use local number-conserving operations, auxiliary systems of definite local number, local measurements implementable with these resources and classical communication. No quantum systems travel after setup. Conservation includes discarded modes.

A success flag must certify exactly the same kind of pure pair between 0 and L after allowed corrections. Independently averaging away the two endpoint phases in the input would rule out this goal. A Bell pair of fixed-charge encoded qubits is a different target.

**Theorem.** Let $`X_i`$ be independent Bin(w,1/2) left counts on the L edges. Let R be the list of differences $`X_{i+1}-X_i`$. The optimal success probability is

```math
P_{L,w}=1-\mathbb E\left|\mathbb E[(-1)^{X_1}\mid R]\right|.
```

With w=1 only the event that all counts coincide can contribute, giving $`2^{1-L}`$. For a general width the minimum w for 90% success is Θ(L).

## Why adjacent counts pay for the pair

Relay i has initial charge $`w+X_{i+1}-X_i`$. A fixed record leaves a line of possible count vectors in direction $`(1,\ldots,1)`$. Its normalized probabilities q, indexed by leftmost count, are proportional to products of binomial coefficients. This sequence is unimodal since consecutive ratios decrease.

Retain all local auxiliaries and environments using number-conserving dilations. A pure successful pair factors from the remaining systems. Refine success by measuring each station's residual charge, subtracting known ancillary inputs. This preserves the output and fixes the interior record R. The two target alternatives must now come from consecutive left counts, with equal probability in that refined outcome. For each residual charge vector and output occupation, the corresponding effect is supported on just one initial local-charge vector. The effects drawing on that vector sum to at most its projector by completeness. This accounts for adaptive local instruments without requiring an initial destructive count measurement.

Condition on R. Denote the mass consumed from **each** end of the edge between counts j and j+1 by $`a_j`$. Then $`a_{j-1}+a_j\le q_j`$, with zeros beyond the segment. The total success $`2\sum a_j`$ cannot exceed twice the smaller parity mass. To reach it, choose a mode and work inward from both tails, matching each remaining capacity to its neighbor toward the mode. Before reaching the mode this is always possible by monotonicity. If the two requests at the mode exceed its capacity, trim exactly the excess from the two final edges. Unused mass is now all at the mode or all at its two neighbors. This proves the parity formula for this matching, including singleton lines.

## Local implementation

1. At link count j, the two ends share a uniform coherent sum over $`D_j=\binom wj`$ complementary configurations. Choose $`M\ge\max D_j`$. For outcome h from 0 through M−1 the left instrument maps configuration t in sector j to a canonical charge-j vector times $`e^{2\pi iht/M}/\sqrt M`$, indexing t from 0. Fourier orthogonality gives completeness. Each h has probability 1/M in every sector. The right end rotates its resulting known superposition to a canonical vector separately within each charge. This preserves the square-root binomial amplitudes.
2. At every relay measure total charge and then the Fourier basis of compatible canonical splits. All splits in a sector have equal modulus in each Fourier vector. Different configurations on the line have distinct terminal counts. Thus endpoints retain amplitudes $`\sqrt{q_j}`$ up to known phases removable diagonally.
3. Filter at the left end with an outcome per adjacent edge j, using diagonal entries $`\sqrt{a_j/q_j}`$ and $`\sqrt{a_j/q_{j+1}}`$ on its two sectors and zero elsewhere. The capacity inequalities leave a positive failure effect completing the instrument. On success each terminal maps those sectors to a common residual charge and one output bit, with opposite assignments at the right. The unit number difference makes these local isometries charge preserving. Each success branch contributes $`2a_j`$.

With L=2 and w=1, relay total one occurs half the time. Its two splits yield the exact pair after phase correction. The other totals have no matching edge. The theorem counts supplied links and allows unrestricted local complexity.

**Continue with [Linear width from two independent bounds](distance.md).**

[Overview](../README.md) · [Milestones](../learning/README.md) · [Sources](../references/README.md)
