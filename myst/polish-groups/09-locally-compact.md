(sec-locally-compact)=
# Locally compact Polish groups

The locally compact Polish groups are the Hausdorff, second countable, locally
compact groups, among them the second countable Lie groups, the countable
discrete groups and the compact metrizable groups. They carry Haar
measures, they are $\sigma$-compact, and they are CLI. Many of the groups of
descriptive set theory, such as $S_\infty$, $U(H)$ and $\mathbb{Z}^{\mathbb{N}}$,
are not locally compact, and the theory of Polish groups was developed in large
part to deal with them.

:::{prf:proposition}
:label: prop-lc-polish

A Hausdorff locally compact topological group is Polish if and only if it is
second countable (Theorem 5.3 of {cite}`Kechris1995`; Exercise 2.2.1 of {cite}`Gao2009`; Section 1.3 of {cite}`BeckerKechris1996`). A
Hausdorff locally compact space is Polish if and only if it is metrizable and
$\sigma$-compact, that is, a countable union of compact sets
(Theorem 5.3 of {cite}`Kechris1995`).
:::

:::{prf:example}
:label: ex-lc-groups

Countable discrete groups, $\mathbb{R}^n$, $\mathbb{T}$, the matrix groups
$\mathrm{GL}(n,\mathbb{K})$ and $\mathrm{SL}(n,\mathbb{K})$, and all second
countable Lie groups are locally compact Polish groups; $U(n)$, $O(n)$,
$SU(n)$, $SO(n)$ and the Cantor group are compact
(Section 9.B of {cite}`Kechris1995`). If $(X,d)$ is a compact metric space, then
$\mathrm{Iso}(X,d)$ is a compact subgroup of $H(X)$, and the automorphism group of
a locally finite graph-theoretic tree is locally compact
(Exercises 9.4 and 9.5 of {cite}`Kechris1995`). A product of locally compact spaces
is locally compact if and only if all but finitely many of the factors are
compact (Section 5 of {cite}`Kechris1995`); so $\mathbb{Z}^{\mathbb{N}}$ and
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
probability measure (Section 17.B, Example 2 of {cite}`Kechris1995`).
:::

:::{prf:proposition}
:label: prop-lc-cli

Every locally compact Polish group is CLI (Exercise 2.2.5 of {cite}`Gao2009`; Section 1 of {cite}`Malicki2011`); indeed every compatible right-invariant metric on
a locally compact Polish group is complete (Exercise 7.15 of {cite}`Hjorth2000`).
Locally compact Polish groups need not be TSI: $\mathrm{SL}(2,\mathbb{R})$ is not
({prf:ref}`prop-tsi-examples`).
:::

:::{prf:remark}
:label: rem-lc-universal

Gao records as folklore that there is no universal locally compact Polish group
(Section 2.5 of {cite}`Gao2009`). Gao and Xuan list the existence of universal and
surjectively universal locally compact non-Archimedean Polish groups as the
one problem of this kind that they found unresolved for the classes of
non-Archimedean groups they considered (Section 5 of {cite}`GaoXuan2014`).
:::

:::{prf:remark}
:label: rem-lc-actions

Becker and Kechris note that the structure of Borel actions of locally compact
Polish groups had long been studied in ergodic theory, operator algebras and
representation theory, and that the absence of Haar measure on groups that are
not locally compact calls for other methods, such as Baire category
(Introduction of {cite}`BeckerKechris1996`). The orbit equivalence relations of
locally compact Polish groups are the subject of {prf:ref}`thm-kechris` and
{prf:ref}`prop-lc-orbits`.
:::
