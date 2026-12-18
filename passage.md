# From two marked components to a nearby contact

By (2), the last two estimates and Markov,
$$
 \tfrac12 m_{2L}^2
 \le \mathbb E I_x+\tfrac C A (1/r+M^2)
      + C(M+M^2\log(2r))/\sqrt r . \tag{7}
$$
For $x,y\in B$ we claim
$$
 P(I_x=I_y=1,\ C_x\ne C_y)
 \le C A r^7\sum_{e\in E(W)}P(T_e). \tag{8}
$$

Condition on the two distinct retained components $U=C_x,\ V'=C_y$ (the prime distinguishes this set from the volume). If they have neighboring vertices in $W$, a contact already occurs. Otherwise write $D=W\setminus(U\cup V')$. Let $(u,u')$ run over oriented edges in $W$ from $U$ to $D$, and $(v,v')$ from $V'$ to $D$. The following uses only the sets, not the conditioned law. Applying Simon–Lieb in $W$ from $y$ with separating set $W\setminus U$, then in $W\setminus U$ from $u'$ with separating set $D$, gives
$$
 c r^{-2}\le g_W(x,y)
 \le \beta_c^2 \sum_{(u,u'),(v,v')}
 g_W(x,u)\, g_D(u',v')\,g_{W\setminus U}(v,y).
$$
Indeed there is no edge directly between the two sets in $W$. The lower bound is (4); for Simon–Lieb see [van Engelenburg et al., Proposition 2.13](https://arxiv.org/abs/2510.23423v2) for a singleton target or [Pei, Lemma 2.2](https://arxiv.org/abs/2612.12311v1).

In the sum of squares of the first factor over its oriented edges each $u$ occurs at most six times, giving a bound $C\sqrt r$ by (3) and (6). The last factor has the same bound at $y$. Cauchy–Schwarz on the product index set therefore gives
$$
 \sum_{(u,u'),(v,v')}g_D(u',v')^2\ge c r^{-5}. \tag{9}
$$
Keeping these two outer weights matters: there is no uniform claim on each intermediate pair. We will count all connected pairs with their multiplicity.
