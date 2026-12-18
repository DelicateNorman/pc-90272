# How many neighboring components touch the ghost?

Now take $V=\Lambda_L$ and the mixed law $P=P_{0h}$ with $h_x=\beta_c$ times the number of exterior neighbors. Set $M=m_{\lfloor L/4\rfloor}$, and let $F=\Lambda_{\lfloor L/2\rfloor}$. By domain monotonicity of plus magnetization,
$$
 m_{2L}\le m_h(x)\le M\qquad (x\in F).
$$
Indeed center the comparison boxes at $x$, using the smaller one inside and the larger one outside $V$. This monotonicity follows by conditioning and spin FKG. For an ordinary edge $e$ let $T_e$ mean its endpoints lie in **different marked** components. We prove for $L$ large
$$
 L^{-3}\sum_{e\in E(F)}P(T_e)
 \le C M^2\sqrt{\log(2L)/L}+C L^{-10}. \tag{5}
$$

Use the conditional exploration of [Pei, Lemmas 3.1, 7.2–7.3](https://arxiv.org/abs/2612.12311v1), retaining both random size factors. Condition on both parities at all ordinary edges, all ghost currents, and all ordinary edge states outside $E(F)$. The only remaining random edges $E_*$ are those in $E(F)$ with both parities even. They open independently with probability $p=1-\cosh^{-2}\beta_c$, by the even Taylor series; every other edge in $F$ is open. Touching the ghost now means meeting a fixed target set of sites on the rim of $V$.

For a marked component $A$ let $k_A$ count edges of $E_*$ incident to it, and $o_A$ those open within it. Put $H=\sum_{e\in E(F)}1_{T_e}$. Conditional expectation satisfies
$$
 p\,\mathbb E H=\mathbb E\sum_{A}(p k_A-o_A).
$$
Indeed test each random edge for whether an endpoint can reach a target without it. If so, opening it contributes one to both sums of counts $\sum k_A,\sum o_A$. Closing it contributes one to the former plus one extra in case $T_e$, and zero to the latter. The test is independent of that edge. If the test fails there is no contribution. This proves the identity.
