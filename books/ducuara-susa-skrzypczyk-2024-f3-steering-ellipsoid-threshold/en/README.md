# Two thirds: where can the three-setting test still be violated?

Imagine Alice and Bob each holding a quantum coin. Alice chooses a direction in which to measure hers. After she tells Bob the outcome, his description of his own coin can change. Plot each of his possible conditional states as a point in a ball. Together the points form his **quantum steering ellipsoid**. Call the distance of its centre from the centre of the ball $c_B$. That distance is not a radius, a volume, or Bob's state before hearing from Alice.

Now try a three-setting test. Bob chooses three perpendicular axes; Alice chooses a direction for each of his axes. Add the three pairs' correlations, take the absolute value, and divide by $\sqrt3$. The best score, when both can choose their directions, is $F_3$. A violation means strictly $F_3>1$.

**The answer has two halves.** At $c_B\ge 2/3$, no two-qubit state can violate the test. At *every* chosen length $0\le c_B<2/3$, there is a state that does. “There is one” does not mean “all of them do.” The endpoint itself is excluded. Failing to violate this test does not rule out steering under other measurements.

::: {.film src="001-steering-threshold"}
See why the slope changes sign and why a separate witness is needed.
:::

## Why exactly two thirds?

Put the nine pairs of axis correlations in a table $T$ and write $E=\sum_{ij}T_{ij}^2$. Optimizing the measurements gives $F_3^2=E$. Cauchy–Schwarz gives the upper bound $\sqrt E$. To attain it, rotate Bob's axes so that each takes an equal share of the squared correlation, then give Alice the best direction to pair with each axis.

Let $r$ be the squared length of Alice's Bloch vector, so $0\le r\le1$. The paper first evens out Alice's marginal and bounds the difference in purity between the full state and Bob's marginal. It then adds three nonnegative overlaps between the state and rotated spin-flipped copies. Out comes a line:

$$
E\le 3(1-c_B)+(3c_B-2)r.
$$

If the slope is negative, the line is highest at $r=0$; if positive, at $r=1$. Its heights there are $3(1-c_B)$ and $1$. At precisely $c_B=2/3$, the slope is zero and the whole line is at height $1$.

That line only gives an upper bound; it does not promise a state above $1$. For that, the authors supply a separate family of positive, trace-one matrices. For any chosen $t<2/3$ with $t\ge0$, set $D=2-2t-t^2>0$. The construction has $c_B=t$ and

$$
F_3^2-1=\frac{(2-3t)^2}{D}>0.
$$

For example, $t=199/300>0.66$, yet $F_3^2=21008/20999>1$. Treating the numerical estimate $0.66$ as an exact cutoff would miss real violations. See [@f3-threshold] in [Precise results](results.md).

## From measurements to filters

A local filter keeps only trials that pass a specified test. An invertible filter on Alice's side can change the observed score, but it does not change the set of Bob's possible conditional states. His ellipsoid centre stays put, so the same ceiling can exclude violations after filtering. That argument does not apply to both parties filtering together. Some states allow only one party to uncover a violation; others require both. The next chapter separates suprema from attained maxima and sufficient conditions from classifications.

::: {.slides src="f3-threshold"}
Seminar slides and speaker notes on the bound, the witness and the filtering consequences.
:::

**Source.** Haobo Ma (ChronoAI Pte Ltd, Singapore) and Wenlin Zhang (National University of Singapore; ChronoAI Pte Ltd, Singapore), [version 3](https://doi.org/10.5281/zenodo.24406592), CC BY 4.0. The QSE question is posed by Ducuara, Susa and Skrzypczyk in [arXiv:2406.03945v1, Section II, p. 3](https://arxiv.org/abs/2406.03945v1). The ellipsoid construction is due to Jevtic et al.; the companion questions are due to Milne et al. The manuscript credits Bravyi and Morelli et al. for prior spectral and purity bounds, and Mukherjee, Patro and Ganguly for an earlier derivation of the unfiltered threshold of the singlet mixture.
