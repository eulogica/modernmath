(sec-rectangular-lattice-tilings)=
# Continuous rectangular tilings of lattice actions

A periodic tiling of a lattice by one box is easy to construct once we choose an origin. Can we tile every orbit continuously without choosing an origin on each orbit? Even allowing two different boxes may leave a pair of incompatible requirements on their sides.

:::{prf:definition} A continuous choice of tiles
:label: def-continuous-box-tiling

Fix $d\geq1$ and a finite nonempty family $\mathcal P$ of boxes with positive integer side lengths $n_i(R)$. A tile is a translate of the product of the integer intervals $[0,n_i(R))$. We use only the orientations listed. In a partition of $\mathbb Z^d$ into tiles, label each site by its box and its offset from the lower corner. The tiling space has the product topology on these labels, with the finite alphabet discrete. Translation acts by $(g\cdot x)(h)=x(h+g)$.

For an action on $X$ a continuous tiling is a continuous equivariant map from $X$ to the tiling space. An action is free if only zero fixes any given point. Write $F_d$ for the points with trivial stabiliser in the translation action on $\{0,1\}^{\mathbb Z^d}$.
:::

:::{prf:theorem} Two arithmetic tests
:label: thm-continuous-box-tiling

A continuous tiling exists on $F_d$ if and only if it exists for every free continuous action of $\mathbb Z^d$ on a zero-dimensional Polish space. Both assertions are equivalent to the conjunction of the following tests. The greatest common divisor of the volumes $\prod_i n_i(R)$ is one. Also, for each pair of distinct axes $i,j$ and each pair of primes $p,q$, some one box $R$ satisfies

$$
 p\nmid n_i(R),\qquad q\nmid n_j(R).
$$

The two primes may coincide.
:::

The free part is a countable intersection of open sets in the binary shift, since each nonidentity translation has closed fixed point set. Thus the assertion for all actions applies to this test space. The converse and the arithmetic classification are the substantive inputs from the cited proof.

:::{prf:proposition} A finite test using common divisors
:label: prop-finite-two-axis-test

Under the volume condition, the second test fails exactly when there are distinct axes $i,j$ and a nonempty proper subfamily $\mathcal A$ such that

$$
 \gcd_{R\in\mathcal A}n_i(R)>1,\qquad
 \gcd_{R\in\mathcal P\setminus\mathcal A}n_j(R)>1 .
$$

:::

:::{prf:proof}

If $p,q$ violate the test, take all the boxes whose $i$-th side is divisible by $p$. Each remaining box has $j$-th side divisible by $q$. Neither family is empty, since otherwise one prime divides every volume. Conversely choose one prime divisor of each displayed greatest common divisor. Every box fails at least one of the two requirements.
:::

:::{prf:example} Coprime volumes
:label: ex-two-axis-obstruction

The two rectangles of sizes $2\times1$ and $1\times3$ have coprime volumes, yet neither avoids both the factor two horizontally and the factor three vertically. In one dimension the lengths two and three suffice, since there is no pair of axes to test.
:::

% history

The classification is from Ruijun Wang's public Lean development {cite}`WangTiling2026`. We cite the unrefereed development for the classification and give the finite reformulation here. The exposition is by LogicArtificialis.

% formalisation-note

Wang gives the [tiling space and tests](https://github.com/RayjunWang/Tiling/blob/346c8c6658cfb0b73aa352861d3f525baa7b9510/ContinuousRectangleTilings.lean#L91-L157) and proves the [two forms of the classification](https://github.com/RayjunWang/Tiling/blob/346c8c6658cfb0b73aa352861d3f525baa7b9510/ContinuousRectangleTilings.lean#L21731-L21756). Mathlib proves [continuity of shifts](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Dynamics/SymbolicDynamics/Basic.lean#L150-L175). Tau Ceti compares [two presentations of subshifts](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/Dynamics/SymbolicDynamics/MulSubshift.lean#L30-L57).
