# Passing to the pinned response

For our $A\subseteq\Lambda_n$ in volume $\Lambda_{2n}$, the [finite comparison in our proposal](https://github.com/DelicateNorman/ising-pinned-response/blob/724dbcfa7701cc247d4d9c8c3687ec7018685a27/comparison.md) gives
$$
 \operatorname{Var}_{+}(S_A)\le\operatorname{Var}_\tau(S_A)
 \le\operatorname{Var}_0(S_A)\le T_A. \tag{13}
$$
The upper comparisons use Ding–Song–Sun and Griffiths. We recall the lower comparison on the next page.

The plus **raw** pair dominates $G(x-y)$. Indeed, in a larger free box condition outside $\Lambda_{2n}$. The induced fields are bounded in magnitude by the exterior plus fields, so the raw comparison on the next page applies to each conditional law. Average and let the outer box grow. In contrast each plus **mean** in $A$ is at most $m_n$ by the translated radius-$n$ box bound. Thus
$$
 \operatorname{Var}_\tau(S_A)\ge T_A-|A|^2m_n^2
 \ge T_A(1-C s^{5/3}m_n^2).
$$
When the factor is positive use (13) to compare with the free variance; otherwise the claimed ratio bound is trivial. This proves the mesoscopic statement, since $s^{5/3}D_n^{-1/22}=o(1)$ in the given range.

Take $s=\lfloor c_0\min(n,m_n^{-6/5})\rfloor$ with a fixed small $c_0>0$ so the loss is at most half whenever $s\ge1$. Then $\operatorname{Var}_\tau(S_A)\ge c |A|s^{4/3}$. Pack at least $c(n/s)^3$ disjoint translates in $\Lambda_n$ by fitting $\lfloor (2n+1)/(2s+1)\rfloor$ along each axis. The spins with any fixed exterior are positively associated, so all cross covariances, including those with the uncovered sites, are nonnegative. This gives the claimed bound per site. If the floor is zero the desired right hand side is bounded and each single-site variance is at least $1-\tanh^2(6\beta_c)$ by conditioning on all neighbors.

Finally $m_n^{-8/5}\ge cD_n^{2/55}$ by (10) and induction, while $n^{4/3}$ also dominates this power. Summing (3) bounds the free variance per site by $Cn^2$. No bound in the opposite direction of the same order is being assumed.
