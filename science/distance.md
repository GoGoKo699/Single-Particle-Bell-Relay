# Linear width from two independent bounds

## Necessity from a weighted charge

Weight each station's particle number by its position i/L. The input variance of the sum is w/(4L), since each of the wL particles moves this quantity by 1/L between its alternatives. Keep all charged apparatus, preallocating definite-number ancillas, including any unused on an adaptive branch. The unconditional distribution of this weighted sum is invariant under all allowed operations because they conserve every station's total number.

On success the pure terminal pair factors from the remaining systems and contributes variance 1/4 by itself. Total variance, including the possible variation between outcomes, gives

```math
P_{L,w}\le w/L.
```

Thus even one pair at 90% success requires at least 0.9 L copies per link.

## Sufficiency from a single shift

Let p be the full probability law of X, extended by zero to all integer vectors, and p′ its translate by the all-ones vector. On each line the alternating sum of p′ is minus that of p because a unit shift flips parity. Taking half the difference, bounding by the absolute contributions and summing over lines gives

```math
1-P_{L,w}\le\tfrac12\sum_x|p(x)-p'(x)|.
```

This total variation is at most $`\sqrt{1-B^{2L}}`$ by Cauchy–Schwarz on the sum and difference of square roots. Here B is the single-link sum of geometric means of the binomial and its translate. Write $`b_j=2^{-w}\binom wj`$ with zero extension. The exact neighboring ratio gives

```math
1-B\le\frac12\sum_{j=0}^{w+1}
\frac{(b_j-b_{j-1})^2}{b_j+b_{j-1}}
=\frac1{w+1}.
```

Indeed the squared difference of roots is at most the displayed fraction. The ratio of difference to sum is $`(w+1-2j)/(w+1)`$, and half the sum of adjacent masses is the Bin(w+1,1/2) law. Taking its second central moment proves the equality.

It follows that failure is at most $`\sqrt{2L/(w+1)}`$. A width of 200 L suffices. This conservative choice proves the claimed order, with the exact probability at smaller widths given by the [conditional matching rule](results.md). A phase-bearing terminal particle has a macroscopic weighted charge fluctuation. Each input particle supplies only a neighboring fluctuation. The matching construction converts that variance at the correct order in distance.

[Model and theorem](results.md) · [Overview](../README.md) · [Milestones](../learning/README.md) · [Sources](../references/README.md)
