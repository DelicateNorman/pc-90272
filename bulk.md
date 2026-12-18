# An integrated correlation lower bound

We need a power lower bound without presupposing the existence of an exponent. Write $a_j=G(je_1)$ and $\chi(s)=\sum_{x\in\Lambda_s}G(x)$. For large integers $s$, [Duminil-Copin and Panis, Theorem 1.3, (1.13)](https://arxiv.org/abs/2404.05700v2) at $\beta_c$ in dimension three gives
$$
 a_s\ge \frac{c}{\chi(4s)+s\sum_{j=0}^{4s}(j+2)a_j}. \tag{11}
$$
The sharp length there is infinite at criticality. We use their theorem, not the conditional exponent statement in Theorem 1.5. Their susceptibility threshold agrees with the onset of spontaneous magnetization by sharpness ([Duminil-Copin and Tassion, Theorem 2.1](https://arxiv.org/abs/1502.03050v3)) and the standard equivalence of the critical points stated around (1.3) of Duminil-Copin and Panis. In (11) a fixed normalization of the bond parameter only changes the constant.

By the Messager–Miracle-Solé comparisons (footnote 1 there), $a_j$ is nonincreasing and $a_{\|x\|_1}\le G(x)\le a_{|x|}$. Thus
$$
 \sum_{j=0}^{4s}(j+1)^2 a_j\le C\chi(4s),\qquad
 a_s\le C\chi(s)/s^3 .
$$
For the first inequality sum over shells $|x|=\lfloor j/3\rfloor$, each used at most three times, and for the second use the inner cube of radius $\lfloor s/3\rfloor$. Also $\chi(4s)\le C\chi(s)$: the outer terms are bounded by $a_s$ each.

Set $Q=\chi(4s)$. By (3), $1\le Q\le C s^2$. In the weighted sum of (11) the terms with $j\le\sqrt Q$ contribute at most $C\sqrt Q$ by (3). The remainder is at most
$$
 \frac{C}{\sqrt Q}\sum_{j=0}^{4s}(j+1)^2a_j\le C\sqrt Q .
$$
Consequently the denominator is at most $C s\sqrt Q$. With the bound on $a_s$ this gives $\chi(s)^{3/2}\ge c s^2$, or
$$
 \chi(s)\ge c s^{4/3}. \tag{12}
$$
Adjust the constant for small $s$ using $G(0)=1$.

For any cube $A$ of radius $s$, summing from each site of its middle half to the translated cube of radius $\lfloor s/2\rfloor$ (diagonal alone for $s=1$) yields
$$
 T_A:=\sum_{x,y\in A} G(x-y)\ge c |A|s^{4/3}.
$$
This is an infinite-volume sum. It is not used as a lower bound on the free finite-volume sum.
