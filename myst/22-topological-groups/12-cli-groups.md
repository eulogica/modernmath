(sec-cli)=
# CLI groups

Every Polish group has a compatible left-invariant metric and a compatible
complete metric, but not always one metric with both properties. The groups
that have one are called CLI. For them completeness does not depend on the
choice of the left-invariant metric. The class contains the TSI, the locally
compact and the solvable Polish groups and is closed under extensions; it
excludes $S_\infty$ and $H([0,1])$. Malicki showed that it has no weakly
universal element.

:::{prf:definition} CLI group
:label: def-cli

A Polish group is *CLI* if it admits a compatible complete left-invariant
metric (Definition 2.2.5 of {cite}`Gao2009`; Section 2 of {cite}`Malicki2011`; Definition 7.47 of {cite}`Hjorth2000`).
:::

:::{prf:proposition}
:label: prop-cli-every-metric

Let $G$ be a Polish group and $d$ a compatible left-invariant metric on $G$.
Then $G$ is CLI if and only if $d$ is complete (Proposition 2.2.6 of {cite}`Gao2009`; Section 2 of {cite}`Malicki2011`). A Polish group is CLI if and only if it admits a
compatible complete right-invariant metric, since $d(g^{-1},h^{-1})$ is
right-invariant when $d$ is left-invariant (Definition 7.47 of {cite}`Hjorth2000`).
:::

:::{prf:proof}
Let $\delta$ be a compatible complete left-invariant metric. For $\varepsilon>0$
there is $\lambda>0$ such that $d(g,1_G)<\lambda$ implies
$\delta(g,1_G)<\varepsilon$. If $(g_n)$ is $d$-Cauchy, then
$d(g_m^{-1}g_n,1_G)=d(g_n,g_m)<\lambda$ for large $m,n$, so
$\delta(g_n,g_m)=\delta(g_m^{-1}g_n,1_G)<\varepsilon$: the sequence is
$\delta$-Cauchy and converges (Proposition 2.2.6 of {cite}`Gao2009`).
:::

:::{prf:example}
:label: ex-non-cli

The groups $S_\infty$ and $H([0,1])$ are not CLI (Example 2.2.7 of {cite}`Gao2009`; Section 1.5 of {cite}`BeckerKechris1996`; Section 1 of {cite}`Malicki2011`). Klee
quotes Dieudonné's observation that $H([0,1])$ cannot be embedded in a complete
topological group (Section 2 of {cite}`Klee1952`).
:::

:::{prf:proposition}
:label: prop-cli-classes

Every TSI Polish group is CLI (Section 1 of {cite}`GaoXuan2014`), and the product of a
sequence of CLI Polish groups is CLI (Section 2.2 of {cite}`Gao2009`).
:::

:::{prf:proof}
A compatible two-sided invariant metric is left-invariant, and it is complete
by {prf:ref}`thm-klee`.
:::

:::{prf:theorem}
:label: thm-cli-extensions

Let $G$ be a Polish group and $H$ a closed normal subgroup of $G$. Then $G$ is
CLI if and only if both $H$ and $G/H$ are CLI (Theorem 2.2.11 of {cite}`Gao2009`).
Hjorth attributes this result to Gao (Exercise 7.19 of {cite}`Hjorth2000`).
:::

:::{prf:proof}
Let $d$ be a compatible left-invariant metric on $G$. Its restriction to $H$
and the induced distance between cosets are compatible left-invariant metrics
on $H$ and $G/H$, so by {prf:ref}`prop-cli-every-metric` it is enough to
show that $d$ is complete if and only if both of them are. One lifts Cauchy
sequences of cosets to Cauchy sequences in $G$, and corrects a Cauchy sequence
in $G$ by elements of $H$, using that $H$ is normal
(Theorem 2.2.11 of {cite}`Gao2009`).
:::

:::{prf:corollary}
:label: cor-solvable-cli

Every solvable Polish group is CLI (Exercise 2.2.9 of {cite}`Gao2009`; Exercise 7.19 of {cite}`Hjorth2000`).
:::

:::{prf:proof}
The closures of the terms of the derived series are closed normal subgroups
with abelian quotients, which are TSI by {prf:ref}`prop-tsi-examples`
and so CLI by {prf:ref}`prop-cli-classes`; apply
{prf:ref}`thm-cli-extensions` repeatedly.
:::

:::{prf:proposition}
:label: prop-cli-subgroups-s-infinity

A closed subgroup $G$ of $S_\infty$ is CLI if and only if it is closed in the
Baire space $\mathbb{N}^{\mathbb{N}}$ (Exercise 2.4.2 of {cite}`Gao2009`; Section 5 of {cite}`Malicki2011`). Equivalently, the orbit tree of $G$, the infinite
orbits on $\mathbb{N}$ of the pointwise stabilisers of the finite initial
segments of $\mathbb{N}$, ordered by reverse inclusion, has no infinite branch
(Section 3 and Theorem 6 of {cite}`Malicki2011`); Malicki states that this was
proved in an earlier paper of his.
:::

:::{prf:theorem} Malicki
:label: thm-malicki-isometries

Let $G$ be a Polish group of isometries of a complete separable metric space
$(X,\rho)$, and $d$ a compatible left-invariant metric on $G$. Then $G$ is not
CLI if and only if there are $\varepsilon>0$, a point $x_1\in X$ and a sequence
$(g_n)$ in $G$ with $d(g_n,1_G)<2^{-n}$ such that the points
$x_{n+1}=g_n(x_n)$ satisfy $\rho(x_n,x_m)>\varepsilon$ for all $n\neq m$
(Theorem 3 of {cite}`Malicki2011`). By {prf:ref}`lem-isometry-embedding`, this
characterises CLI groups among all Polish groups.
:::

:::{prf:theorem} Malicki
:label: thm-malicki

The set of CLI groups among the closed subgroups of $S_\infty$ is coanalytic but
not Borel in the Effros Borel space of closed subgroups of $S_\infty$
(Theorem 8 of {cite}`Malicki2011`). There is no weakly universal CLI group, and so no
universal and no surjectively universal CLI group
(Theorem 14 and Corollary 15 of {cite}`Malicki2011`). This answers a question of
Becker.
:::

:::{figure} ../../figures/polish-classes.svg
:name: fig-polish-classes
:figclass: enc-figure
:alt: Inclusions among classes of Polish groups: abelian and compact groups are TSI; TSI, locally compact and solvable groups are CLI. The group SL(2,R) is locally compact but not TSI, and the symmetric group S-infinity is not CLI
:width: 100%

Classes of Polish groups. An arrow from one class to another means that every group of the first class belongs to the second: abelian and compact groups are TSI ({prf:ref}`prop-tsi-examples`), TSI groups are CLI ({prf:ref}`prop-cli-classes`), and so are locally compact groups ({prf:ref}`prop-lc-cli`) and solvable groups ({prf:ref}`cor-solvable-cli`). The group $\mathrm{SL}(2,\mathbb{R})$ is locally compact but not TSI; $S_\infty$ is non-Archimedean but not CLI.
:::
