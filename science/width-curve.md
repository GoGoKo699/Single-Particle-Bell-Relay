# A sharp link budget for any success target

Keep the [phase-bearing relay](results.md). For w/L → c in (0,∞), let φ be the centered Gaussian density of variance c/4. Define g(x) = Σⱼ φ(x+2j) over integer j. Optimal success tends to

    1 − ∫₀¹ |g(x)−g(x+1)| dx.

Thus the failure is total variation between the two parity translates on a circle of length two. The [finite matching protocol](results.md) attains the curve with no additional reference. This concerns the chain with equal widths and independent inputs.

## The posterior along a line

Draw independent left counts Xᵢ as in the finite formula. Relative to this actual draw the line weights at displacement h are proportional to products of binomial masses at Xᵢ+h. Let Z be the sample mean of Xᵢ−w/2. Its limit is Gaussian of variance c/4 by the binomial central limit theorem. For fixed integer h the log weight ratio to zero is

    −(2L/w)(h² + 2hZ) + o_P(1).

For a unit increment at count w/2+y expand log((w/2−y)/(w/2+y+1)). The linear term is −(4y+2)/w and the remainder is O((1+|y|)/w²+(1+|y|³)/w³) on |y|≤w/4. Sum over the finitely many increments, reversing signs for negative h. The probability of leaving that range vanishes by binomial tails and a union bound. The expected summed remainder there is O(L w^(−3/2)) by the fourth moment bound.

For |Z| ≤ A and a large fixed H > 2A+2, the ratios at ±H are exponentially small in H² with high probability and the next outward ratios are below one half for H large enough. Log concavity bounds each entire remaining tail by a geometric sum. Take A large first. This proves tightness of the normalized displacement weights and permits passage to the bounded absolute parity bias.

## Average over the observed counts

At Z=z the limiting absolute bias is |g(z)−g(z+1)|/(g(z)+g(z+1)), periodic with period one. The density of Z modulo one is the denominator. Integrating gives the formula. Increasing c convolves both translated densities with a strictly positive heat kernel. Their difference has both signs and a nonzero first Fourier coefficient for finite c, so its L¹ norm decreases strictly. Continuity and the limits of separated point masses and uniform density give a unique c for each success in (0,1). Width is monotone since extra links can be discarded. Bracketing by fixed ratios gives the minimum width divided by L converging to that c.

For 90% success the coefficient is about 2.062. The verification script computes it by direct periodic summation and checks the equivalent Fourier expansion.

[Run the finite check](../verification/check_width_curve.py) · [Project home](../README.md)
