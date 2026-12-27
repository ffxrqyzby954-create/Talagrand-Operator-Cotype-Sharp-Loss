# The sharp dimension loss in Talagrand's operator cotype comparison

Zhouding Liu · 27 December 2026 · AI-assisted preprint without independent peer review.

[Paper](Cotype.pdf) · [Source](Cotype.tex) · [Theorem metadata](result.json) · [Citation](CITATION.cff)

## Scope and prior work

[Xinglong Wu, arXiv:2609.19731](https://arxiv.org/abs/2609.19731) gave the original negative answer at q = 2 to Talagrand's operator cotype problem, with a Walsh matrix. This already rules out a universal Kwapień decomposition bound. The present paper uses Wu's construction and addresses the sharp quantitative comparison over **all** dimensions and exponents.

The questions appear in [Talagrand's book](https://doi.org/10.1007/978-3-030-82595-9), Research Problems 19.1.2 and 19.1.3. The journal starting point is [Bednorz and Latała, Annals of Mathematics 180 (2014), Problem 1.3](https://doi.org/10.4007/annals.2014.180.3.8), p. 1174.

## Main result

For real Banach spaces and second moments, the largest ratio over linear operators with domain dimension at most d satisfies

$$\sup_U \frac{C_q^r(U)}{\max\{C_q^g(U),\pi_{q,1}(U)\}}=(1+o(1))\min\{\sqrt{2\log d},d^{1/(2q)}\}.$$

The error tends to zero uniformly for all finite q at least two. The same equivalent holds if only the number of test vectors is capped. The paper gives the precise formulas for first moments and for the sum denominator too. The worst Kwapień constant is asymptotic to the square root of twice the natural logarithm of d.

Three proof steps give the leading constants. Gaussian clipping uses only the rank. Unequal selector probabilities yield an asymptotically lossless bound for the 2q norm. Disjoint row restrictions and Gaussian comparison control every q on Wu's example.

Run python3 check.py to reproduce small Walsh examples and exhaustive checks of selector and interpolation inequalities. These finite tests do not verify the limiting statements or priority.

Search terms include Talagrand 19.1.2, Kwapien 19.1.3, Kwapień decomposition, Bernoulli processes, Gaussian versus Rademacher cotype, summing norm, Walsh–Hadamard matrix, operator cotype, exact asymptotics and exponent transition.
