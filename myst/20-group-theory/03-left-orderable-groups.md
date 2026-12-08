(sec-left-orderable)=
# Left-orderable and right-orderable groups

A one-sided order is invariant under multiplication on one side only. Left
and right orders correspond to each other with the same positive cone, so the
classes of left- and of right-orderable groups coincide, and the choice of a
side is a convention; the literature is about evenly divided between the two
(Chapter 1 of {cite}`ClayRolfsen2016`). This encyclopaedia uses left orders, as
Clay and Rolfsen do, while Glass uses right orders
(Section 1.1 of {cite}`Glass1999`). Left-orderable groups are more flexible than
bi-orderable ones: they are closed under extensions, and they include the
group of orientation-preserving homeomorphisms of the line.

:::{prf:definition} Left and right orders
:label: def-left-order

A *left order* of a group $G$ is a strict total order $<$ of $G$ such that
$g<h$ implies $fg<fh$ for all $f,g,h\in G$, and $G$ is *left-orderable*
if it admits one (Section 1.1 of {cite}`ClayRolfsen2016`). A *right order*
is a strict total order such that $g<h$ implies $gf<hf$, and a group with a
right order is a *right-ordered group* (Section 1.1 of {cite}`Glass1999`). A
bi-order is an order that is both (compare {prf:ref}`def-bi-order`).
:::

:::{prf:proposition}
:label: prop-left-right

If $<$ is a left order of $G$, then $g\prec h$ if and only if $h^{-1}<g^{-1}$
defines a right order of $G$ with the same positive cone,
$\{g : 1\prec g\}=\{g : 1<g\}$ (Problem 1.2 of {cite}`ClayRolfsen2016`). Hence a
group is left-orderable if and only if it is right-orderable.
:::

:::{prf:proof}
If $g\prec h$, then $h^{-1}<g^{-1}$, so $f^{-1}h^{-1}<f^{-1}g^{-1}$, that is,
$gf\prec hf$. Since $1<g$ if and only if $g^{-1}<1$
(Problem 1.1 of {cite}`ClayRolfsen2016`), the positive cones agree.
:::

:::{prf:theorem} Positive cones
:label: thm-left-cone

A group $G$ is left-orderable if and only if it has a subset $P$ such that
$PP\subseteq P$ and every $g\in G$ satisfies exactly one of $g=1$, $g\in P$
and $g^{-1}\in P$. The left order is then $g<h$ if and only if $g^{-1}h\in P$,
and $P=\{g : 1<g\}$ is its *positive cone*
(Theorem 1.24 of {cite}`ClayRolfsen2016`). The order is a bi-order if and only if
moreover $gPg^{-1}\subseteq P$ for all $g\in G$
(Problem 1.26 of {cite}`ClayRolfsen2016`).
:::

:::{prf:proposition}
:label: prop-left-torsion-free

Every left-orderable group is torsion-free
(Proposition 1.3 of {cite}`ClayRolfsen2016`; Lemma 2.1.1 of {cite}`Glass1999`).
:::

:::{prf:proof}
If $1<g$, then $g<g^2<g^3<\cdots$ by left invariance, so $1<g^n$ for all
$n>0$; the case $g<1$ is similar (Proposition 1.3 of {cite}`ClayRolfsen2016`).
:::

:::{prf:proposition} Extensions
:label: prop-left-extensions

Subgroups of left-orderable groups are left-orderable, and so are direct
products of two left-orderable groups, with the lexicographic order
(Example 1.6 of {cite}`ClayRolfsen2016`). If $K$ is a normal subgroup of $G$ and
both $K$ and $H=G/K$ are left-ordered, then
$$P_G=P_K\cup p^{-1}(P_H),$$
where $p\colon G\to H$ is the quotient map, is the positive cone of a left
order of $G$ (Problem 1.8 and Example 1.28 of {cite}`ClayRolfsen2016`). If $K$ and
$H$ are bi-ordered, this is a bi-order if and only if conjugation by elements
of $G$ preserves the order of $K$ (Problem 1.23 of {cite}`ClayRolfsen2016`).
:::

:::{prf:example} The Klein bottle group
:label: ex-klein-bottle-left

In the Klein bottle group $K=\langle x,y\mid xyx^{-1}=y^{-1}\rangle$ of
{prf:ref}`ex-klein-bottle`, the subgroup $\langle y\rangle$ is normal and
infinite cyclic and so is the quotient $K/\langle y\rangle$; by
{prf:ref}`prop-left-extensions`, $K$ is left-orderable, although it is
not bi-orderable (Problem 1.10 of {cite}`ClayRolfsen2016`). Thus extensions of
bi-orderable groups need not be bi-orderable (Section 1.3 of {cite}`ClayRolfsen2016`).
:::

:::{prf:proposition}
:label: prop-when-bi

For a left order $<$ of a group $G$ the following are equivalent
(Problem 1.29 of {cite}`ClayRolfsen2016`):

1. $<$ is also right-invariant, that is, a bi-order;
1. $g<h$ implies $h^{-1}<g^{-1}$;
1. $g<gh$ implies $g<hg$;
1. $g_1<h_1$ and $g_2<h_2$ imply $g_1g_2<h_1h_2$.
A left order is a bi-order if and only if it is invariant under conjugation
(Problem 1.1 of {cite}`ClayRolfsen2016`).
:::

:::{prf:example} Homeomorphisms of the line
:label: ex-homeo-line

Let $\mathrm{Homeo}_+(\mathbb{R})$ be the group of order-preserving
homeomorphisms of $\mathbb{R}$ under composition, and $x_1,x_2,\dots$ a
countable dense subset of $\mathbb{R}$. For $f\neq g$, let $m$ be the least
$i$ with $f(x_i)\neq g(x_i)$, and set $f\prec g$ if $f(x_m)<g(x_m)$. This is a
left order of $\mathrm{Homeo}_+(\mathbb{R})$
(Example 1.11 and Problem 1.12 of {cite}`ClayRolfsen2016`).
:::

:::{prf:example}
:label: ex-psl2-tilde

The action of $\mathrm{PSL}(2,\mathbb{R})$ on the circle by Möbius
transformations lifts to a faithful action of the universal cover
$\widetilde{\mathrm{PSL}}(2,\mathbb{R})$ on $\mathbb{R}$ by
orientation-preserving homeomorphisms, so
$\widetilde{\mathrm{PSL}}(2,\mathbb{R})$ is left-orderable
(Example 1.15 of {cite}`ClayRolfsen2016`).
:::

:::{prf:lemma}
:label: lem-archimedean-left-bi

Every Archimedean left order is a bi-order
(Lemma 2.2 of {cite}`ClayRolfsen2016`). Hence, by Hölder's
{prf:ref}`thm-holder`, a group with an Archimedean left order is
order-isomorphic to a subgroup of $(\mathbb{R},+)$, and in particular abelian
(Lemma 2.4 and Theorem 2.6 of {cite}`ClayRolfsen2016`). Clay and Rolfsen cite
Conrad for this lemma (Lemma 2.2 of {cite}`ClayRolfsen2016`).
:::

:::{prf:proof}
Let $h>1$. If $g>1$, choose $n$ with $g<h^n$; then $g^{-1}h^n>1$, so
$g^{-1}h^ng>1$, and $g^{-1}hg>1$ because its $n$-th power is positive. If
$g<1$ and $g^{-1}hg<1$, conjugating the positive element $g^{-1}h^{-1}g$ by
$g^{-1}>1$ would make $h^{-1}$ positive. So $g^{-1}Pg\subseteq P$ for every
$g$ (Lemma 2.2 of {cite}`ClayRolfsen2016`).
:::
