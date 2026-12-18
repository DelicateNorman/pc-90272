# Bulk averaging and the scale recursion

Suppose $200r\le L/4$ and choose $z$ uniformly from $\Lambda_{\lfloor L/4\rfloor}$ independently of the currents. Thus $W\subset F$. Put $Y=|B|^{-1}\sum_{x\in B} I_x$. At fixed $z$ the same-component contribution to the second moment is bounded by
$$
 \frac{1}{|B|^2}\sum_{x,y\in B}P(y\in C_x)
 \le C(r^{-2}+M^2/r)
$$
by the estimate before (7), including the diagonal. For different components use (8). Any edge is in at most $Cr^3$ choices of $W$ and there are at least $cL^3$ centers. With (5),
$$
 (\mathbb E Y)^2\le\mathbb E Y^2
 \le C(r^{-2}+M^2/r)+
 C A r^{10}\left(M^2\sqrt{\log(2L)/L}+L^{-10}\right).
$$
The power ten is five in (9), two for bridge multiplicity and three for averaging. No positive association of currents is needed.

Set $r=\lfloor D_L^{1/22}\rfloor$. For all sufficiently large $L$ the geometric restrictions hold, and $r^{10}D_L^{-1/2}\le1/r$. Taking a square root and averaging (7),
$$
 \tfrac12 m_{2L}^2\le
 C_A(1/r+M/\sqrt r)+
 C\big(A^{-1}+r^{-1/2}\log(2r)\big) M^2 .
$$
In particular, for **any** fixed $\epsilon>0$ we have, for sufficiently large integers $L$,
$$
 m_{2L}^2\le C_\epsilon D_L^{-1/22}+\epsilon m_{\lfloor L/4\rfloor}^2. \tag{10}
$$
First choose $A$ large, then absorb the mixed term by Young's inequality with an arbitrarily small coefficient of $M^2$, then take $L$ large. The constants in (7) outside $\mathbb E I_x$ are independent of $A$.

For arbitrary large $n$ take $L=\lfloor n/2\rfloor$, so $m_n\le m_{2L}$ and $\lfloor L/4\rfloor=\lfloor n/8\rfloor$. Both $D_L^{-1/22}$ and $D_{\lfloor n/8\rfloor}^{-1/22}$ are at most $2D_n^{-1/22}$ for large $n$ by direct comparison. Use $\epsilon=1/4$ in (10). Induction gives $m_n^2\le K D_n^{-1/22}$ with $K$ at least $4 C_{1/4}$ and large enough for the finite initial range.
