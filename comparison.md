# Why exterior plus is the worst case

For completeness we reproduce the finite comparison from [the proposal](https://github.com/DelicateNorman/ising-pinned-response/blob/724dbcfa7701cc247d4d9c8c3687ec7018685a27/comparison.md). For fields $b,h$ with $|b_i|\le h_i$ in a finite ferromagnet with couplings $J$, we need
$$
 g_b(x,y)\le g_h(x,y),\qquad
 \operatorname{Cov}_b(\sigma_x,\sigma_y)\ge\operatorname{Cov}_h(\sigma_x,\sigma_y).
$$

For the raw inequality use the field edges to a fixed plus site, with the sign of $b_i$. The expansion of a bond of magnitude $K$ uses an open edge of weight $1-e^{-2K}$ requiring satisfaction of the signed bond, or a closed edge of weight $e^{-2K}$, apart from a common factor. The edge law is the positive FK law for the magnitudes conditioned on consistency of the open signs: on consistency every component not containing the fixed site has two spin choices. The absolute pair is at most the conditional connection probability. Consistency is decreasing, so FK positive association removes the conditioning for an upper bound. Increasing the field magnitudes to $h$ gives the raw claim. For this argument see also [Titov, §7](https://github.com/DTitovAI/physics-commons-research/blob/c4c441fea21ee02b725a182aa7d97621f8ec8af8/pc-1524-spin-glass-coalescence/proof.md).

For independent copies with field $b$, let $D$ be the set of disagreements and $U$ its complement. Its weight in ordinary spin partition functions is
$$
 W_b(D)=Z_D(2J,0)\,Z_U(2J,2b).
$$
Cross bonds cancel. Taking half the expectation of the product of the two spin differences at $x,y$ gives the covariance as the mean of
$2\,1_{\{x,y\in D\}}g_{D,2J,0}(x,y)$, increasing in $D$.

For nonnegative fields the induced spin partition function is log-supermodular in the vertex set. Indeed the log increment on adding a vertex is a fixed isolated-site term followed by an integral of raw pairs on inserting incident bonds. These pairs are nonnegative and increase with the starting set by Griffiths. Thus $W_h$ is log-supermodular (complementation preserves this property). Also $W_b/W_h$ increases in $D$: adding a vertex to $U$ first multiplies this ratio by $\cosh(2b_i)/\cosh(2h_i)\le1$, then every log derivative on inserting its bonds is nonpositive by the raw comparison. Apply FKG under $W_h$ to this ratio and the increasing integrand. This proves the covariance inequality. The exterior plus fields dominate the absolute fields from every pinning pattern, as required.
