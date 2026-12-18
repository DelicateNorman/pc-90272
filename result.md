# Pinned critical response in three dimensions

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / PC-90272 / 18 December 2026 UTC

## Result

Use the nearest-neighbor Ising ferromagnet on $\mathbb Z^3$ at $\beta_c$, unit bonds counted once, no bulk field. Write $\Lambda_n=[-n,n]^3\cap\mathbb Z^3$, $S_A=\sum_{x\in A}\sigma_x$, and
$$
 D_n=\frac{n}{\log(2n)},\qquad m_n=\langle\sigma_0\rangle^+_{\Lambda_n}.
$$
Here $+$ means exterior plus spins with the outgoing bonds retained. In [PC-90272](https://github.com/OpenRSI-Foundation/physics-commons/issues/2625) the fluctuating volume is $\Lambda_{2n}$. Subscript $\tau$ means any fixed exterior spins and $0$ means free (outgoing bonds dropped). Every variance is centered using its own law.

**Theorem.** There are constants $c,c',C>0$ such that for all integers $n\ge1$,
$$
 m_n\le C D_n^{-1/44},\qquad
 \frac{\operatorname{Var}_\tau(S_{\Lambda_n})}{|\Lambda_n|}
 \ge c\min(n^{4/3},m_n^{-8/5})\ge c' D_n^{2/55}.
$$
For every translate $A$ of $\Lambda_s$ contained in $\Lambda_n$, $1\le s\le n$,
$$
 1-C s^{5/3}m_n^2\ \le\
 \frac{\operatorname{Var}_\tau(S_A)}{\operatorname{Var}_0(S_A)}
 \ \le 1.
$$
In particular the ratio tends to one uniformly on scales $s=o(D_n^{3/110})$. On the full central cube the free variance per site is at most $C n^2$ by the infrared bound. We thus get a lower bound $cD_n^{2/55}/n^2$ for the requested ratio. **This is partial:** it does not prove or refute a constant lower bound.

Our [proposal estimates](https://github.com/DelicateNorman/ising-pinned-response/blob/724dbcfa7701cc247d4d9c8c3687ec7018685a27/scale.md) had powers $1$ and $2$ in place of $4/3$ and $5/3$ for the scale estimates and gave $c\min(n,1/m_n)$ for the response. [Pei, Theorem 1.2](https://arxiv.org/abs/2612.12311v1) gives $m_n\le C_a n^{-a}$ for $a<1/88128$. We use Pei's conditional two-arm approach but compare the ghost event directly with $m_n^2$, localize the cost of the two-arm estimate and keep weights in the passage between clusters. No existence of a critical exponent is assumed.
