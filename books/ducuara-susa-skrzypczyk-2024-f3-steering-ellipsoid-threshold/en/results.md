# Precise results and proofs

Let $\rho$ be a positive semidefinite complex $4\times4$ matrix of trace one. Write $a,b$ for the two Bloch vectors, $T_{ij}=\operatorname{tr}(\rho\,\sigma_i\otimes\sigma_j)$ and $E=\|T\|_F^2$. If $|a|<1$, put $c_B=|(b-T^{\mathsf T}a)/(1-|a|^2)|$; if $|a|=1$, the state is a product and $c_B=|b|$. Swap the parties to define $c_A$. The symbols $B$ and $f$ mean, respectively, half the optimized CHSH value and the largest overlap with a maximally entangled pure state. Let $H_A,HB_A$ be the suprema of $F_3,B$ after invertible Alice filters, and define $H_B,HB_B$ by exchanging the parties.

::: {.theorem #f3-threshold title="The exact three-setting threshold" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s1" lean="D5/S3/Quantum/Contextuality/SteeringEllipsoidFThreeThreshold.result"}
Every two-qubit state obeys $F_3\le\max\{\sqrt{3(1-c_B)},1\}$. For every real $0\le t<2/3$, there is a state with $c_B=t$ and $F_3>1$. Thus the centre lengths allowing a violation are exactly $[0,2/3)$.
:::

**Proof route.** Distribute the trace of $T^{\mathsf T}T$ equally across Bob's orthonormal frame to obtain $F_3^2=E$. Set $\Delta_B(X)=\operatorname{tr}(X^2)-\operatorname{tr}((\operatorname{tr}_A X)^2)$. Whiten Alice using $G=(2\rho_A)^{-1/2}$. Its inverse scales $\Delta_B$ by $1-|a|^2$ by the determinant identity on each Alice block. Bob's new vector has length $c_B$, so [@canonical-bounds] gives $\Delta_B(\rho)\le(1-|a|^2)(1/2-c_B)$. In the pure-marginal case both sides are zero. The three coordinate spin-flip overlaps are nonnegative; adding the three identities gives $2E+|a|^2\le3+6\Delta_B(\rho)$. The affine bound from the story now applies.

For the witness put $D=2-2t-t^2$, $s=t(1-t)/D$, $p=\sqrt{(1-t)(1-s^2)}$, and $q=1-t+ts$. In the basis $00,01,10,11$ take

$$
\rho_{t,s}=\frac12\begin{pmatrix}1+s&0&0&p\\0&0&0&0\\0&0&t(1-s)&0\\p&0&0&(1-t)(1-s)\end{pmatrix}.
$$

Here $D>0$ and $D-t(1-t)=2-3t>0$, so $0\le s<1$. The block with off-diagonal entries is positive of rank one; the other diagonal entries are nonnegative, and the trace is one. Its data are $a=se_3$, $b=(t+(1-t)s)e_3$ and $T=\operatorname{diag}(p,-p,q)$. Substitution gives $c_B=t$ and expansion gives $D(2p^2+q^2-1)=(2-3t)^2$, so the inequality is strictly violated.

::: {.remark #canonical-bounds title="Spectral and purity bounds with a mixed marginal" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s2"}
(Manuscript Lemma 2; the two clauses have separate Lean counterparts.)

If $\eta$ is a density matrix with $\eta_A=I/2$ and Bob Bloch length $c$, then $\eta\le(1-c/2)I_4$ and $\Delta_B(\eta)\le1/2-c$.
:::

::: {.proof #pf-canonical-bounds}
Remove one eigencomponent $\lambda|\psi\rangle\langle\psi|$. The pure state's two Bloch lengths are equal, say $r$. The positive remainder has trace $1-\lambda$ and must cancel the Alice vector of length $\lambda r$, so $\lambda r\le1-\lambda$. The triangle inequality on Bob gives $c\le\lambda r+1-\lambda\le2(1-\lambda)$. Set $L=1-c/2\ge1/2$. If the largest eigenvalue $x\le1/2$, the sum of squares is at most $1/2$; otherwise it is bounded by $x^2+(1-x)^2\le L^2+(1-L)^2$. Subtract Bob's purity $(1+c^2)/2$ to get the second bound.
:::

::: {.remark #companions title="Sharp companion bounds" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s3"}
(Manuscript Corollary 3.)

For every two-qubit state, $B\le\max\{\sqrt{2(1-c_B)},1\}$ and $f\le1-c_B/2$. At each $c_B\in[0,1]$ the first bound is the sharp supremum and the second is attained. Section 4 bounds the sum of two squared singular values with the purity estimate and uses separate witnesses for sharpness. The two frozen companion declarations instead use Alice's centre, and the CHSH score there must be divided by two. Swapping parties gives the two bounds here; there is no single matching conjunction in those declarations.
:::

::: {.corollary #filter-thresholds title="One-sided exclusion at the steering and CHSH thresholds" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s4" status="written-proof" proof="pf-filter-thresholds" doi="10.5281/zenodo.24406592" source="Corollary 4" request="https://github.com/the-omega-institute/trureturing-requests/issues/598"}
If $c_B\ge2/3$ then $H_A\le1$; if $c_A\ge2/3$ then $H_B\le1$. If $c_B\ge1/2$ then $HB_A\le1$; if $c_A\ge1/2$ then $HB_B\le1$. All four endpoint equalities are included.
:::

::: {.proof #pf-filter-thresholds}
The post-filter effect $M$ on Alice corresponds to $K^\dagger M K$ before filtering. Invertibility bijects positive effect rays, and positive scaling leaves a normalized conditional state unchanged. Thus $c_B$ is unchanged. Apply [@f3-threshold] and [@companions] at each point of the orbit and take the suprema. Party exchange transposes $T$ and leaves both optimized scores unchanged.
:::

::: {.lemma #filter-energy title="Exact three-setting score under a one-sided filter" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s5" status="written-proof" proof="pf-filter-energy" doi="10.5281/zenodo.24406592" source="Lemma 5" request="https://github.com/the-omega-institute/trureturing-requests/issues/599"}
Let the positive effect of an Alice filter $K$ be proportional to $I+u\cdot\sigma$, where $|u|<1$. For the normalized filtered state,

$$
F_3(\rho_K)^2=\frac{(1-|u|^2)(E-|b|^2)+|b+T^{\mathsf T}u|^2}{(1+a\cdot u)^2}.
$$
:::

::: {.proof #pf-filter-energy}
Normalization is by $d=1+a\cdot u>0$, and Bob's new vector is $(b+T^{\mathsf T}u)/d$. By the Alice marginal determinant and the block-determinant identity for $\Delta_B$, both $1-|a_K|^2$ and $\Delta_B(\rho_K)$ scale from their original values by $(1-|u|^2)/d^2$. Substitute into $E_K=4\Delta_B(\rho_K)+1-|a_K|^2+|b_K|^2$.
:::

::: {.corollary #singlet-optimum title="Optimal filtered scores for the singlet-product mixture" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s6" status="written-proof" proof="pf-singlet-optimum" doi="10.5281/zenodo.24406592" source="Corollary 6" request="https://github.com/the-omega-institute/trureturing-requests/issues/600"}
For $0\le p\le1$, let $\omega_p=p|\Psi^-\rangle\langle\Psi^-|+(1-p)|00\rangle\langle00|$, with $\Psi^-=(|01\rangle-|10\rangle)/\sqrt2$. For $p\le1/2$, $H_A=H_B=1$; for $p>1/2$ both are $\sqrt{1+2(2p-1)^2/(-3p^2+6p-2)}$. For every $p>0$ the two-sided filtered suprema of $F_3$ and $B$ are $\sqrt3$ and $\sqrt2$. Thus $0<p\le1/2$ gives maximal hidden $F_3$ violation (as a supremum) inaccessible to either party alone. One-sided CHSH violation occurs exactly when $p>2/3$. Unfiltered $F_3$ and $B$ violate exactly when $p>2/3$ and $p>1/\sqrt2$, respectively.
:::

::: {.proof #pf-singlet-optimum}
Both centres are $2(1-p)/(2-p)$, which excludes one-sided $F_3$ violation for $p\le1/2$ by [@filter-thresholds]. The diagonal effect from $K=\operatorname{diag}(\sqrt x,1)$ gives the increment $F_3^2-1=8px((2p-1)-(1-p)x)/(p+(2-p)x)^2$, which tends to zero as $x\downarrow0$ for $p>0$. For $p>1/2$, [@filter-energy] has coefficient $2p(1-2p)<0$ on the squared transverse components while its denominator is independent of them. Thus diagonal effects suffice; maximizing the rational function gives $x=p(2p-1)/(-4p^2+7p-2)$, by completing the square. The case $p=0$ is a pure product, and Bob's claim follows by symmetry.

The same filter gives transverse magnitudes $k=2p\sqrt x/(p+(2-p)x)$ and longitudinal correlation $\ell=((2-3p)x-p)/(p+(2-p)x)$. Then $k^2+\ell^2>1$ for small positive $x$ when $p>2/3$, while the centre criterion rules out the opposite range. Applying $\operatorname{diag}(\varepsilon,1)$ on both sides makes the singlet weight $p/[p+(1-p)\varepsilon^2]$ tend to one, proving both suprema since the singlet attains the quantum ceilings. Without filters, $F_3^2=1-4p+6p^2$ and $B^2=\max\{2p^2,p^2+(1-2p)^2\}$ give the strict transitions.
:::

For the next two statements take $0<\theta\le\pi/4$, $z=\cos2\theta$, and $\phi_\theta=\cos\theta|00\rangle+\sin\theta|11\rangle$ with marginals $\rho_A,\rho_B$. Accessibility concerns only these tests and filters, not arbitrary measurements.

::: {.corollary #asymmetric-optima title="One-sided optima of the asymmetric noisy Schmidt family" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s7" status="written-proof" proof="pf-asymmetric-optima" doi="10.5281/zenodo.24406592" source="Corollary 7" request="https://github.com/the-omega-institute/trureturing-requests/issues/601"}
For $\mu=p|\phi_\theta\rangle\langle\phi_\theta|+(1-p)\rho_A\otimes I/2$, $0\le p\le1$, one has $c_B=0$, $c_A=z(1-p^2)/(1-p^2z^2)$, $H_A=\sqrt3p$ and $HB_A=\sqrt2p$. If $p>1/\sqrt3$ and $c_A\ge2/3$, hidden $F_3$ violation is accessible to Alice but not Bob. For each $1/\sqrt3<p<1$, sufficiently small positive $\theta$ works. For CHSH the sufficient conditions are $p>1/\sqrt2$ and $c_A\ge1/2$, with a nonempty region for each $1/\sqrt2<p<1$.
:::

::: {.proof #pf-asymmetric-optima}
Use $a=ze_3$, $b=pze_3$ and $T=\operatorname{diag}(p\sin2\theta,-p\sin2\theta,p)$ to compute the centres. Alice's invertible filter $\operatorname{diag}(1/\cos\theta,1/\sin\theta)$ takes the state to the isotropic Bell-state and white-noise mixture with the same weight. Their invertible Alice orbits coincide. The effect $u$ gives $F_3^2=p^2(3-2|u|^2)$. Orienting the axis along $u$ gives singular values $p,p\sqrt{1-|u|^2},p\sqrt{1-|u|^2}$ and hence $B^2=p^2(2-|u|^2)$. Both maxima are at $u=0$. The centre criterion excludes Bob, and $c_A\to1$ as $\theta\downarrow0$ for fixed $p<1$.
:::

::: {.corollary #symmetric-region title="Two-sided hidden violations for the symmetric noisy Schmidt family" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s8" status="written-proof" proof="pf-symmetric-region" doi="10.5281/zenodo.24406592" source="Corollary 8" request="https://github.com/the-omega-institute/trureturing-requests/issues/602"}
For $\nu=p|\phi_\theta\rangle\langle\phi_\theta|+(1-p)\rho_A\otimes\rho_B$, $0\le p\le1$, both centres are $z(1-p)$. Put $v=\cos\theta\sin\theta$, $J=(1-p)v^2$, $C=pv$ and $H=v\sqrt{p+(1-p)^2v^2}$. If $z(1-p)\ge2/3$ and $C^2>2HJ$, a two-sided filter reveals hidden $F_3$ violation inaccessible on either side alone. The region is nonempty for each $0<p<1/3$, with small positive $\theta$; one example is $p=1/4,z=99/100$. The analogous sufficient conditions for CHSH are $z(1-p)\ge1/2$ and $C^2>4HJ$; for each $0<p<1/2$, sufficiently small positive $\theta$ works.
:::

::: {.proof #pf-symmetric-region}
The Bloch data give the centres, so [@filter-thresholds] excludes either one-sided violation under its respective condition. Write $A,D$ for the outer diagonal entries; $H=\sqrt{AD}$, and the middle entries and outer coherence are $J,J$ and $C$. Using $\operatorname{diag}((D/A)^{1/4},1)$ on both sides gives normalized diagonal $(H,J,J,H)/[2(H+J)]$ and coherence $C/[2(H+J)]$. The correlations are $C/(H+J),-C/(H+J),(H-J)/(H+J)$. Thus $F_3^2-1=2(C^2-2HJ)/(H+J)^2$, and $B^2-1\ge(C^2-4HJ)/(H+J)^2$. For the given $p$ ranges the centres tend to $1-p$; dividing the strict inequalities by $v^2$ leaves left side $p^2>0$ and right side tending to zero. In the explicit example $v^2=199/40000$, and squaring the positive sides verifies $C^2>2HJ$; the centre is $297/400$.
:::

These statements come from [version 3](https://doi.org/10.5281/zenodo.24406592). Finite computations illustrate the proof but do not replace it. The centre conditions are sufficient for exclusion, and the symmetric example is not a complete classification.
