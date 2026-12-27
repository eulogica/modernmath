(sec-cli)=
# CLI groups

Every Polish group has a compatible left-invariant metric and a compatible
complete metric, but not always one metric with both properties. The groups
that have one are called CLI. For them completeness does not depend on the
choice of the left-invariant metric. The class contains the TSI, the locally
compact, and the solvable Polish groups and is closed under extensions; it
excludes $S_\infty$ and $H([0,1])$, and it has no weakly
universal element.

:::{prf:definition} CLI group
:label: def-cli

A Polish group is *CLI* if it admits a compatible complete left-invariant
metric.
:::

:::{prf:proposition}
:label: prop-cli-every-metric

Let $G$ be a Polish group and $d$ a compatible left-invariant metric on $G$.
Then $G$ is CLI if and only if $d$ is complete. A Polish group is CLI if and only if it admits a
compatible complete right-invariant metric, since $d(g^{-1},h^{-1})$ is
right-invariant when $d$ is left-invariant.
:::

:::{prf:proof}
Let $\delta$ be a compatible complete left-invariant metric. For $\varepsilon>0$
there is $\lambda>0$ such that $d(g,1_G)<\lambda$ implies
$\delta(g,1_G)<\varepsilon$. If $(g_n)$ is $d$-Cauchy, then
$d(g_m^{-1}g_n,1_G)=d(g_n,g_m)<\lambda$ for large $m,n$, so
$\delta(g_n,g_m)=\delta(g_m^{-1}g_n,1_G)<\varepsilon$: the sequence is
$\delta$-Cauchy and converges.
:::

:::{prf:example}
:label: ex-non-cli

The groups $S_\infty$ and $H([0,1])$ are not CLI. Moreover, $H([0,1])$ cannot be embedded in a
topological group that is complete for its left uniformity.
:::

:::{prf:proposition}
:label: prop-cli-classes

Every TSI Polish group is CLI, and the product of a
sequence of CLI Polish groups is CLI.
:::

:::{prf:proof}
A compatible two-sided invariant metric is left-invariant, and it is complete
by {prf:ref}`thm-klee`.
:::

:::{prf:theorem}
:label: thm-cli-extensions

Let $G$ be a Polish group and $H$ a closed normal subgroup of $G$. Then $G$ is
CLI if and only if both $H$ and $G/H$ are CLI.
:::

:::{prf:proof}
Let $d$ be a compatible left-invariant metric on $G$. Its restriction to $H$
and the induced distance between cosets are compatible left-invariant metrics
on $H$ and $G/H$, so by {prf:ref}`prop-cli-every-metric` it is enough to
show that $d$ is complete if and only if both of them are. One lifts Cauchy
sequences of cosets to Cauchy sequences in $G$, and corrects a Cauchy sequence
in $G$ by elements of $H$, using that $H$ is normal.
:::

:::{prf:corollary}
:label: cor-solvable-cli

Every solvable Polish group is CLI.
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
Baire space $\mathbb{N}^{\mathbb{N}}$. Equivalently, the orbit tree of $G$, the infinite
orbits on $\mathbb{N}$ of the pointwise stabilisers of the finite initial
segments of $\mathbb{N}$, ordered by reverse inclusion, has no infinite branch.
:::

:::{prf:theorem} Isometry groups that are not CLI
:label: thm-malicki-isometries

Let $G$ be a Polish group of isometries of a complete separable metric space
$(X,\rho)$, and $d$ a compatible left-invariant metric on $G$. Then $G$ is not
CLI if and only if there are $\varepsilon>0$, a point $x_1\in X$, and a sequence
$(g_n)$ in $G$ with $d(g_n,1_G)<2^{-n}$ such that the points
$x_{n+1}=g_n(x_n)$ satisfy $\rho(x_n,x_m)>\varepsilon$ for all $n\neq m$. By {prf:ref}`lem-isometry-embedding`, this
characterises CLI groups among all Polish groups.
:::

:::{prf:theorem} Complexity and universality
:label: thm-malicki

The set of CLI groups among the closed subgroups of $S_\infty$ is coanalytic but
not Borel in the Effros Borel space of closed subgroups of $S_\infty$. There is no weakly universal CLI group, and so no
universal and no surjectively universal CLI group.
:::

:::{figure} ../../figures/polish-classes.svg
:name: fig-polish-classes
:figclass: enc-figure
:alt: Inclusions among classes of Polish groups: abelian and compact groups are TSI; TSI, locally compact, and solvable groups are CLI. The group SL(2,R) is locally compact but not TSI, and the symmetric group S-infinity is not CLI
:width: 100%

Classes of Polish groups. An arrow from one class to another means that every group of the first class belongs to the second: abelian and compact groups are TSI ({prf:ref}`prop-tsi-examples`), TSI groups are CLI ({prf:ref}`prop-cli-classes`), and so are locally compact groups ({prf:ref}`prop-lc-cli`) and solvable groups ({prf:ref}`cor-solvable-cli`). The group $\mathrm{SL}(2,\mathbb{R})$ is locally compact but not TSI; $S_\infty$ is non-Archimedean but not CLI.
:::

% history

The group of homeomorphisms of $[0,1]$ was the first Polish group known to have no complete
left-invariant metric {cite:p}`Malicki2008Example`. Dieudonné observed in 1944 that this group
is not a subgroup of any topological group that is complete for a one-sided uniformity
{cite:p}`Dieudonne1944Completion`. Klee used the example in 1952 to show that a left-invariant
metric on a completely metrizable group need not be complete (Section 2 of {cite}`Klee1952`).

Two papers of 1998 study the actions of these groups and their structure. Becker proved for the
Polish groups with a complete left-invariant metric two dichotomy theorems on orbit equivalence
relations {cite:p}`Becker1998`. Gao proved that the automorphism group of a countable structure
is CLI if and only if the Scott sentence of the structure has no uncountable model
{cite:p}`Gao1998`. Hjorth, whose book of 2000 has a section on CLI groups, credits to the paper
of Gao the theorem on extensions, in the direction from $H$ and $G/H$ to $G$, and its
consequence for solvable groups (Section 7.5 and Exercise 7.19 of {cite}`Hjorth2000`).

The characterisation of the CLI subgroups of $S_\infty$ by the orbit tree is due to Malicki
{cite:p}`Malicki2008Example`, and so are the criterion for groups of isometries and the theorem
that the class is coanalytic and not Borel {cite:p}`Malicki2011`. As an application of the last
theorem Malicki showed that there is no weakly universal CLI group, which answered a question of
Becker in the negative.

The text follows Section 2.2 of the book of Gao {cite:p}`Gao2009` and the second paper of
Malicki. The example of $S_\infty$ is also treated by Becker and Kechris (Section 1.5 of
{cite}`BeckerKechris1996`), and the inclusion of the TSI groups among the CLI groups is recorded
by Gao and Xuan (Section 1 of {cite}`GaoXuan2014`).
