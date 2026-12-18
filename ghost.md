# Comparing one field copy with two

Let $G=(V,E)$ be any finite ferromagnet with fixed nonnegative couplings and nonnegative field $h$. Write $g_h(x,y)$ for the **raw** pair correlation, $m_h(x)$ for the spin mean and $g=g_0$. Add a ghost $\delta$ with couplings $h_x$. Its spin can be fixed to plus by global sign symmetry. A sourceless current assigns nonnegative integers $j_e$ to edges with even incident sum everywhere and has weight $\prod_e J_e^{j_e}/j_e!$, where $J$ includes the inverse temperature. A zero field copy has all ghost entries zero.

For two independent such currents let $C_x$ be the component of $x$ using positive total current on **ordinary edges only**. Call it marked if some vertex in it carries positive current to the ghost in either copy. Write $P_{ab}$ for fields $a,b$ in the two copies. Switching gives
$$
 P_{0h}(y\in C_x)=g(x,y)g_h(x,y),\qquad
 P_{hh}(C_x\text{ marked})=m_h(x)^2. \tag{1}
$$
Indeed switch $x,y$ inside the common ordinary graph for the first identity and $x,\delta$ in the entire extended graph for the second. See [Aizenman, Duminil-Copin and Sidoravicius, Lemma 2.2](https://arxiv.org/abs/1311.1937v3) and [Pei, §7.1](https://arxiv.org/abs/2612.12311v1).

**Comparison.** For $\gamma(x)=P_{0h}(C_x\text{ marked})$,
$$
 \tfrac12 m_h(x)^2\le 1-\sqrt{1-m_h(x)^2}\le\gamma(x)\le m_h(x)^2. \tag{2}
$$

Let $Z_a(U)$ be the sourceless current weight sum on the induced graph on $U$, retaining its fields, and set $R(U)=Z_h(U)/Z_0(U)$. These weight sums are the spin partition functions with normalized counting measure by Taylor expansion. $R$ is increasing in $U$: interpolate the fields from zero, and the derivative of the log partition function is $\sum_{i\in U} h_i m_{th,U}(i)$, increasing under enlargement by Griffiths' inequalities.

For $S$ containing $x$ put $r_S=R(V\setminus S)/R(V)\in(0,1]$. With $k=0,1,2$ field copies the probability that $C_x=S$ and is unmarked is exactly $P_{00}(C_x=S)r_S^k$. All edges leaving $S$ and all its ghost currents vanish. The connected weight inside $S$ is unchanged and each field copy alters only the complement factor and normalization. The ghost parity on the complement is automatic. Thus $1-\gamma=\mathbb E_{00}r_{C_x}$ and $1-m_h(x)^2=\mathbb E_{00}r_{C_x}^2$. Jensen and $r^2\le r$ prove (2).
