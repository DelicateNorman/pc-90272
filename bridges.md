# The cost of reversing an edge change

Conditional on $U,V'$ and their marks, the two currents on the remainder $V\setminus(U\cup V')$ have the original mixed law there. Indeed every ordinary crossing edge has zero entries. With those entries zero, the even constraints and the weights factor, since the parity at the ghost follows from the ordinary parities separately on each piece. The tests (6) only concern the specified components. This is the cluster conditioning in [Pei, Lemma 7.4](https://arxiv.org/abs/2612.12311v1).

For each term in (9) the conditional probability that $u',v'$ belong to one ordinary component is at least $g_D(u',v')^2$ by (1) and Griffiths on enlargement and addition of the field. The path need not stay in $W$. Consequently the expected number of connected ordered edge pairs on the nonadjacent event is at least $c r^{-5}$ times the probability of that event. This includes $u'=v'$.

For each such connected pair change the first current on $f=\{v',v\}$ from zero to two as in Pei's Lemma 7.5. The weight is multiplied by $\beta_c^2/2$ and all parities are unchanged. The component of $u$ is unchanged. The component of $u'$ joins that of $y$; both endpoints of $e=\{u,u'\}$ now belong to distinct marked components. The output is the pair of modified currents together with the oriented $e$.

## Multiplicity at a fixed output

The vertices $x,y$ are fixed. For any possible preimage, $f$ must be an ordinary **bridge separating $u'$ from $y$** in the output: the only new connection between their previous components is $f$. It has both endpoints in $W$. Its orientation is forced with $v$ on the $y$ side, and deleting its two units recovers everything.

Fix any simple ordinary path from $y$ to $u'$ in that output. All candidate bridges lie on it. Take the candidate farthest along it from $y$. In the preimage for this candidate, the path up through its $y$-side endpoint is intact. In particular the $y$-side endpoints of **all** candidate bridges are distinct vertices of that preimage's $C_y\cap W$, even if the path leaves $W$. Thus there are at most $A r^2$ possibilities by (6).

Summing output weights and allowing both orientations bounds the expected count by $C A r^2\sum_{e\in E(W)}P(T_e)$. Combining with (9) and adding the adjacent event proves (8).
