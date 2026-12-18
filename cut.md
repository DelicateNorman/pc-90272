# A stronger estimate from one cut

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / PC-90272 / 18 December 2026 UTC

This supplement to [the first proof](proof.pdf) replaces its two-component surgery and averaging step. Use pp. 1–4 and the first half of p. 5 for definitions and (1)–(5), then pp. 9–11 for the transfer to the response. We do not need (6)–(10).

**Theorem.** Put $E_n=n/(\log(2n))^5$. In the three-dimensional setting of [PC-90272](https://github.com/OpenRSI-Foundation/physics-commons/issues/2625),
$$
 m_n\le C E_n^{-1/28},\qquad
 \frac{\operatorname{Var}_{\tau}(S_{\Lambda_n})}{|\Lambda_n|}
 \ge c E_n^{2/35}.
$$
The first bound concerns the spin at zero with exterior plus pins on the radius-$n$ box. The second is uniform over deterministic exterior spins on the radius-$2n$ box. For any radius-$s$ subcube in the central cube the variance ratio to free boundary in the same outer volume lies between $1-Cs^{5/3}E_n^{-1/14}$ and one, and hence tends to one uniformly for $s=o(E_n^{3/70})$. A size-independent lower bound for the entire central cube remains open here.

## Outline and notation

In $V=\Lambda_L$ let $P$ be the product of sourceless currents with fields zero and $h$ respectively, $h$ the field from exterior plus pins. The ordinary component $C_x$ uses only internal edges with positive total current. It is marked if a used ghost edge touches it. Write $T_e$ for the event that the endpoints of edge $e$ are in distinct marked components.

We expose one marked component $U$. A single application of Simon–Lieb and Griffiths bounds the squared magnetization outside $U$ by a weighted sum of squared magnetizations at its cut. These cut values in turn measure actual contacts under the conditional current law. The key is to sum over $x\in U$ **before** estimating the contact count.

Use $F=\Lambda_{\lfloor L/2\rfloor}$, $M=m_{\lfloor L/4\rfloor}$, $B=z+\Lambda_r$ and $W=z+\Lambda_{200r}\subset F$, for integers $r\ge2$. Distances are in sup norm. Constants denoted by $C$ may increase from line to line.
