# Averaging without a reversal count

Fix $y\in B$. Multiply (C) by $P(J_U)$ and sum over nonempty $U$ missing $y$ (terms of probability zero are omitted). In any realization each retained $x$ in a component different from that of a marked $y$ has exactly one such $U=C_x$. Each contact edge can occur from at most two components, one from each endpoint. Therefore
$$
 \sum_{x\in B}P(I_x=1,\, C_y\text{ marked},\, C_x\ne C_y)
 \le C r^4 H^2\sum_{e\in E(W)}P(T_e). \tag{D}
$$
The event on the left does not require retention of $y$. In particular it dominates the term needed for the second moment. No independence of the different $J_U$ is asserted.

Let $Y=|B|^{-1}\sum_{x\in B} I_x$. At fixed center the same-component pairs in $\mathbb E Y^2$ contribute at most $C(r^{-2}+M^2/r)$ by summing the pair upper bound on page 2, diagonal included. Sum (D) over $y$ and divide by $|B|^2$ for the rest. Finally choose the center independently and uniformly in $\Lambda_{\lfloor L/4\rfloor}$, with $200r\le L/4$. Each edge lies in at most $Cr^3$ windows $W$, canceling the remaining factor $1/|B|$. By (5),
$$
 (\mathbb E Y)^2\le C(r^{-2}+M^2/r)+
 C r^4 H^2\left(M^2\sqrt{\log(2L)/L}+L^{-10}\right).
$$

Take $r=\lfloor E_L^{1/14}\rfloor$ for all sufficiently large $L$. Then $200r\le L/4$ and $r^7\log^2(2r)\sqrt{\log(2L)/L}\le1$. Take square roots and use (A) to obtain
$$
 \tfrac12 m_{2L}^2\le C_A(1/r+M/\sqrt r)+C M^2/A.
$$
Choose $A$ large first and then apply Young's inequality to get $m_{2L}^2\le C E_L^{-1/14}+\tfrac14 M^2$. For $L=\lfloor n/2\rfloor$, both $E_L^{-1/14}$ and $E_{\lfloor n/8\rfloor}^{-1/14}$ are at most $2E_n^{-1/14}$ for large $n$. Monotonicity and induction as on p. 8 of the first proof now give $m_n^2\le C E_n^{-1/14}$. Substitution on p. 10 gives the other claims. The previous bounds also remain valid.
