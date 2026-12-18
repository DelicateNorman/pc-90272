# A free pair lower bound with room to reflect

Use the sup norm. Let $G(z)$ be the infinite-volume free critical spin pair at displacement $z$. From here on $g_U$ with a vertex set as subscript denotes the free pair on that set, while $g_h$ denotes the pair with field $h$ on the specified volume. We use
$$
 g_U(a,b)\le G(a-b)\le C(1+|a-b|)^{-1} \tag{3}
$$
for the free pair in any finite $U$ by Griffiths and the infrared bound [Duminil-Copin and Panis, (1.6)](https://arxiv.org/abs/2404.05700v2). We also need the following lower bound for a **finite** volume:
$$
 g_W(x,y)\ge c r^{-2}\quad(x,y\in z+\Lambda_r,\ W=z+\Lambda_{200r}). \tag{4}
$$

**Folding.** Reflect the lattice across a coordinate plane (integer or half-integer level) or a plane $v_i-v_j=b$ with integer $b$. On a finite reflection-invariant induced graph the pair from $x$ to a point on its side is at least the pair from $x$ to that point's reflection. Here and below the graph has free boundary. For a proof, write $s_v=(\sigma_v+\sigma_{Rv})/2$ and $t_v=(\sigma_v-\sigma_{Rv})/2$ on one open side. Condition on the set where $t_v\ne0$, and on all the sum variables and fixed-plane spins. The remaining signs of $t$ form a zero-field ferromagnet: paired bonds give $2\beta_c(s_us_v+t_ut_v)$, fixed-plane bonds involve only sums, and any direct crossing bond joins a reflected pair, so is constant given the set. For a difference plane no bond jumps across the fixed plane. The pair difference is therefore $2\langle t_x t_v\rangle\ge0$ (zero if $x$ is fixed). To fold in a nonsymmetric region, first enlarge to its union with its reflection, taking induced edges. The old correlation cannot decrease.

Translate $x$ to zero. By the [finite-set criterion after Theorem 2.1 of Duminil-Copin and Tassion](https://arxiv.org/abs/1502.03050v3), the free pair from zero summed over outgoing bonds of $\Lambda_{8r}$, times $\tanh\beta_c$, is at least one. Strict failure would persist above criticality. Some boundary point thus gives at least $c/r^2$. By symmetry its first coordinate can be $8r$. Fold the other two coordinates to zero at their midpoints.

By initial choice of axes take the target $y-x=(a,b,c)$ nonnegative. Fold $(8r,0,0)$ to $(8r-b,b,0)$ across $v_1-v_2=8r-b$, then to $(8r-b-c,b,c)$ across $v_1-v_3=8r-b-c$. Fold the first coordinate to $a$ at the midpoint. All folds are toward zero since $a+b+c\le6r$; omit identities. Each of at most five enlargements adds at most $16r$ to the sup radius about $x$. This fits in $W$, proving (4).
