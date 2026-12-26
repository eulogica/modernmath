(sec-locally-compact)=
# Locally compact Polish groups

The locally compact Polish groups are the Hausdorff, second countable, locally
compact groups, among them the second countable Lie groups, the countable
discrete groups, and the compact metrizable groups. They carry Haar
measures, they are $\sigma$-compact, and they are CLI. Many of the groups of
descriptive set theory, such as $S_\infty$, $U(H)$, and $\mathbb{Z}^{\mathbb{N}}$,
are not locally compact.

:::{prf:proposition}
:label: prop-lc-polish

A Hausdorff locally compact topological group is Polish if and only if it is
second countable. A
Hausdorff locally compact space is Polish if and only if it is metrizable and
$\sigma$-compact, that is, a countable union of compact sets.
:::

:::{prf:example}
:label: ex-lc-groups

Countable discrete groups, $\mathbb{R}^n$, $\mathbb{T}$, the matrix groups
$\mathrm{GL}(n,\mathbb{K})$ and $\mathrm{SL}(n,\mathbb{K})$, and all second
countable Lie groups are locally compact Polish groups; $U(n)$, $O(n)$,
$SU(n)$, $SO(n)$, and the Cantor group are compact. If $(X,d)$ is a compact metric space, then
$\mathrm{Iso}(X,d)$ is a compact subgroup of $H(X)$, and the automorphism group of
a locally finite graph-theoretic tree is locally compact. A product of locally compact spaces
is locally compact if and only if all but finitely many of the factors are
compact; so $\mathbb{Z}^{\mathbb{N}}$ and
$\mathbb{R}^{\mathbb{N}}$ are not locally compact.
:::

:::{prf:theorem} Haar measure
:label: thm-haar

Let $G$ be a locally compact Polish group. There is, up to a positive constant
factor, a unique $\sigma$-finite Borel measure $\mu$ on $G$ such that
$\mu(K)<\infty$ for every compact $K$, $\mu(U)>0$ for every non-empty open $U$,
and $\mu(gA)=\mu(A)$ for every $g\in G$ and every Borel set $A$: the left Haar
measure of $G$. Similarly there is a unique right-invariant one. The two are in
general distinct but equivalent, and they coincide if $G$ is abelian or
compact; in the compact case the Haar measure is normalised to be a
probability measure.
:::

:::{prf:proof}
The space $G$ has a countable base, and so it is $\sigma$-compact. A left Haar measure exists by
{prf:ref}`thm-existence-of-haar-measure`. It is finite on the compact sets and hence $\sigma$-finite, and it is positive on the
nonempty open sets by {prf:ref}`prop-haar-measure-properties`(1). If $\mu$ is a measure as in the statement, then it is a
multiple of this Haar measure by {prf:ref}`thm-uniqueness-of-haar-measure`(1), and the factor is not $0$ because $\mu(G)>0$. The map
$x\mapsto x^{-1}$ gives the statement for right invariant measures. {prf:ref}`ex-haar-measures`(3) is a group for which the two are
distinct, and for abelian and compact groups they coincide by {prf:ref}`prop-haar-measure-compact-abelian`(1).

It remains to show that a left Haar measure $\mu$ and a right Haar measure $\varrho$ have the same null sets. Let $A$ be a Borel set.
By Tonelli's theorem

$$
\int\varrho(Ax^{-1})\,d\mu(x)=\int\int1_A(yx)\,d\varrho(y)\,d\mu(x)=\int\mu(y^{-1}A)\,d\varrho(y) .
$$

The left-hand side is $\varrho(A)\mu(G)$ and the right-hand side is $\mu(A)\varrho(G)$, where $0\cdot\infty=0$. Since $\mu(G)$ and
$\varrho(G)$ are positive, $\varrho(A)=0$ if and only if $\mu(A)=0$.
:::

:::{prf:proposition}
:label: prop-lc-cli

Every locally compact Polish group is CLI; indeed every compatible right-invariant metric on
a locally compact Polish group is complete.
Locally compact Polish groups need not be TSI: $\mathrm{SL}(2,\mathbb{R})$ is not
({prf:ref}`prop-tsi-examples`).
:::

:::{prf:remark}
:label: rem-lc-universal

There is no universal locally compact Polish group. For the locally compact non-Archimedean Polish groups the existence of a universal group and that of a
surjectively universal
one seem to be open problems.
:::

:::{prf:remark}
:label: rem-lc-actions

Borel actions of locally compact
Polish groups are studied in ergodic theory, operator algebras, and
representation theory, where Haar measure is a main tool. A Polish group that is
not locally compact has no Haar measure, and its actions call for other methods, such as Baire category. The orbit equivalence relations of
locally compact Polish groups are the subject of {prf:ref}`thm-kechris` and
{prf:ref}`prop-lc-orbits`.
:::

% history

The groups of this page are those for which the general theory of locally compact groups was
first developed. Haar constructed the invariant measure of {prf:ref}`thm-haar` in 1933 on
locally compact groups with a countable basis {cite:p}`Haar1933`, and von Neumann proved its
uniqueness in the same generality in 1936 {cite:p}`vonNeumann1936Haar`. Weil then dispensed with
the countable basis {cite:p}`Weil1940`; see the History of [](#sec-locally-compact-groups).

Second countability remained the natural assumption in ergodic theory and in the theory of group
representations, where the Borel structure of the group is used. Feldman, Hahn, and Moore studied
the orbits of the actions of these groups in the presence of a measure in 1978
{cite:p}`FeldmanHahnMoore1978`, and Kechris without one in 1992 {cite:p}`Kechris1992`. Becker
and Kechris describe in the introduction of their book of 1996 how the interest then widened to
Polish groups that are not locally compact, for which Haar measure is not available
(Introduction of {cite}`BeckerKechris1996`); {prf:ref}`rem-lc-actions` is drawn from there.

The examples follow the book of Kechris {cite:p}`Kechris1995`. That every locally compact Polish
group is CLI is an exercise in the book of Gao (Exercise 2.2.5 of {cite}`Gao2009`); the fact is
also recorded by Hjorth {cite:p}`Hjorth2000` and, with a comparison of the classes of CLI and
TSI groups, by Malicki {cite:p}`Malicki2011`. Gao states without a reference that there is no
universal locally compact Polish group (Section 2.5 of {cite}`Gao2009`). In 2014 Gao and Xuan
settled the existence of universal and surjectively universal groups for several classes of
non-Archimedean Polish groups, and named the locally compact ones as the only case that seemed
to be unresolved (Section 5 of {cite}`GaoXuan2014`).
