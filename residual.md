# Conditioning on just one component

For a deterministic nonempty $U\subseteq V$, let $J_U$ mean that $U$ is exactly one ordinary component and it is marked. It need not be the only marked component. When $P(J_U)>0$, the remaining currents on $V\setminus U$ given $J_U$ have the original mixed law on the induced graph with **restricted** field. All ordinary edges out of $U$ carry zero. Parities at ordinary vertices and weights then factor; the parity at the ghost follows on each side. Connectedness and marking of $U$ concern only its own side. This is the one-component version of [Pei, Lemma 7.4](https://arxiv.org/abs/2612.12311v1).

Write $a(v)$ for the spin mean with this restricted field on $V\setminus U$, $\gamma_U(v)$ for the probability of a mark there. By (2)
$$
 \gamma_U(v)\le a(v)^2\le2\gamma_U(v).
$$
If $x\in R(U)$ and $y\in B\setminus U$, cut in $W$ from $y$ at $W\setminus U$. Using (4) and Simon–Lieb ([van Engelenburg et al., Proposition 2.13](https://arxiv.org/abs/2510.23423v2)),
$$
 c r^{-2}\le g_W(y,x)\le
 \beta_c\sum_{(u,v)}g_{W\setminus U}(y,v)g_W(u,x)
$$
over the columns of $K$. The pairs on this line have free boundary. By Griffiths, for the spin law on $V\setminus U$ with restricted field,
$$
 a(v)=\langle(\sigma_v\sigma_y)\sigma_y\rangle
 \ge\langle\sigma_v\sigma_y\rangle a(y)
 \ge g_{W\setminus U}(v,y)a(y).
$$
This includes $v=y$ and needs no division by a mean. See [Pei, Lemma 2.1](https://arxiv.org/abs/2612.12311v1). Set $b_{(u,v)}=a(v)$. Multiply the cut bound by $a(y)$ and use (3) to obtain $c r^{-2}a(y)\le C(Kb)_x$. Squaring, summing over the rows and using (B), we find
$$
 |R(U)|\,\gamma_U(y)
 \le C r^4 H^2\sum_{(u,v)}\gamma_U(v). \tag{C}
$$
Each term on the right is precisely the conditional probability of $T_{\{u,v\}}$ given $J_U$. The left bounds the conditional count of retained $x\in U$ paired with a marked $y$ outside.
