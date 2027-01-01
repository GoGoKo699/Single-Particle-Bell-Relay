# Relaying a Bell pair that carries one particle

How many pure single-particle Bell pairs must each edge supply to deliver one exact pair at the ends of a line? Local operations conserve particle number. The links share a consistent phase convention and no independent phase standard is available.

At 90% success, the minimum width grows **linearly with the number of links L**. The total number of supplied pairs therefore grows quadratically. The exact finite success probability is determined by the even–odd imbalance of terminal charge conditioned on all relay totals.

The protocol erases microscopic labels coherently and filters neighboring charge values. The delivered pair retains coherence between different local particle numbers.

## A sharp link budget for any success target

The exact long-chain success curve is the overlap between a wrapped Gaussian and its unit translate, fixing the leading width for any target probability.

[Read the argument](science/width-curve.md) · [Check the example](verification/check_width_curve.py)

Run `python3 verification/check_width_curve.py` from the repository root.

## Read and reproduce

- [Model and theorem](science/results.md) · [Linear width from two independent bounds](science/distance.md)
- [Learning guide and 30 milestones](learning/README.md) · [Bibliography and comparisons](references/README.md) · [Reader map](llms.txt)
- Run `python3 verification/check.py` from the repository root. [Requirements and expected output](verification/README.md)

## Exact pairs between two leaves

Optimal success on G(n, 2/n) is Θ(n⁻²ᐟ³). On a triangle the protocol delivers 8/32, although feasible records weigh 10/32.

Adaptive local measurements and a one-leaf filter turn those alternatives into a usable Bell pair. See also [Photon-Entanglement-Percolation](https://github.com/GoGoKo699/Photon-Entanglement-Percolation). Relay totals turn graph orientations into coherent alternatives.

[Result and argument](science/leaf-routing.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
