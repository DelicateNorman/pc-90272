# Paying for contacts and discarding large components

From any starting vertex explore its component, exhausting incident random edges, each at most once. Reveal known edges for free. The successive random answers, continued with fresh coins after stopping, are independent Bernoulli variables of parameter $p$. For a component with $k_A=k$ the first $k$ answers sum to $o_A$. By Hoeffding and a union bound over all starts and all $k\le C L^3$, except on an event of probability $O(L^{-12})$,
$$
 |pk_A-o_A|\le C\sqrt{k_A\log(2L)}
$$
simultaneously. On failure the sum of absolute differences is $O(L^3)$ since each random edge is counted at most twice.

Let $J$ count marked components with $k_A>0$ and $K=\sum_A k_A$. The sum of square roots is at most $\sqrt{JK}$. Every such component meets the inner rim of $F$ since it must reach the rim of $V$. Also $K$ is at most six times the number of marked vertices in $F$. By (2), $\mathbb E J\le C L^2 M^2$ and $\mathbb E K\le C L^3 M^2$. Cauchy–Schwarz after averaging the exploration identity proves (5).

## Local tests

Take $B=z+\Lambda_r,\ W=z+\Lambda_{200r}\subset F$, $r\ge2$. For $x\in B$ retain it if $C_x$ is marked and
$$
 |C_x\cap W|\le A r^2,\qquad
 \sum_{u\in C_x\cap W}(1+|x-u|)^{-2}\le\sqrt r, \tag{6}
$$
with $A\ge1$ a fixed large constant. Write $I_x$ for this indicator. By (1), (3) and [Ding, Song and Sun, Corollary 1.3](https://arxiv.org/abs/2107.09243v3),
$$
 P(u\in C_x)=g_V(x,u)g_h(x,u)
 \le C\big[(1+j)^{-2}+M^2/(1+j)\big],\quad j=|x-u|,\ u\in W.
$$
Here $g_h$ denotes the field pair in $V$. Thus the expected size in (6) is at most $C(r+M^2 r^2)$. For the expected weighted sum **times the mark indicator**, also bound the joint probability by $M^2$ from (2). Shell counting gives at most
$$
 C\sum_{j=1}^{202r}\big[\min(M^2,j^{-2})+M^2/j\big]
 \le C(M+M^2\log(2r)).
$$
We used $j$ shifted by one in this last sum and split at $1/M$.
