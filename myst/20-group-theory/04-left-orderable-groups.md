(sec-left-orderable)=
# Left-orderable and right-orderable groups

A one-sided order is invariant under multiplication on one side only. Left and right orders
correspond to each other with the same positive cone, so the classes of left- and of
right-orderable groups coincide, and the choice of a side is a convention. This encyclopaedia
uses left orders. Left-orderable groups are more flexible than bi-orderable ones: they are
closed under extensions, and they include the group of orientation-preserving homeomorphisms of
the line.

:::{prf:definition} Left and right orders
:label: def-left-order

A *left order* of a group $G$ is a strict total order $<$ of $G$ such that
$g<h$ implies $fg<fh$ for all $f,g,h\in G$, and $G$ is *left-orderable*
if it admits one. A *right order*
is a strict total order such that $g<h$ implies $gf<hf$, and a group with a
right order is a *right-ordered group*. A
bi-order is an order that is both (compare {prf:ref}`def-bi-order`).
:::

:::{prf:proposition}
:label: prop-left-right

If $<$ is a left order of $G$, then $g\prec h$ if and only if $h^{-1}<g^{-1}$
defines a right order of $G$ with the same positive cone,
$\{g : 1\prec g\}=\{g : 1<g\}$. Hence a
group is left-orderable if and only if it is right-orderable.
:::

:::{prf:proof}
If $g\prec h$, then $h^{-1}<g^{-1}$, so $f^{-1}h^{-1}<f^{-1}g^{-1}$, that is,
$gf\prec hf$. Since $1<g$ if and only if $g^{-1}<1$, the positive cones agree.
:::

:::{prf:theorem} Positive cones
:label: thm-left-cone

A group $G$ is left-orderable if and only if it has a subset $P$ such that
$PP\subseteq P$ and every $g\in G$ satisfies exactly one of $g=1$, $g\in P$,
and $g^{-1}\in P$. The left order is then $g<h$ if and only if $g^{-1}h\in P$,
and $P=\{g : 1<g\}$ is its *positive cone*. The order is a bi-order if and only if
moreover $gPg^{-1}\subseteq P$ for all $g\in G$.
:::

:::{prf:proposition}
:label: prop-left-torsion-free

Every left-orderable group is torsion-free.
:::

:::{prf:proof}
If $1<g$, then $g<g^2<g^3<\cdots$ by left invariance, so $1<g^n$ for all
$n>0$; the case $g<1$ is similar.
:::

:::{prf:proposition} Extensions
:label: prop-left-extensions

Subgroups of left-orderable groups are left-orderable, and so are direct
products of two left-orderable groups, with the lexicographic order. If $K$ is a normal subgroup of $G$ and
both $K$ and $H=G/K$ are left-ordered, then
$$P_G=P_K\cup p^{-1}(P_H),$$
where $p\colon G\to H$ is the quotient map, is the positive cone of a left
order of $G$. If $K$ and
$H$ are bi-ordered, this is a bi-order if and only if conjugation by elements
of $G$ preserves the order of $K$.
:::

:::{prf:example} The Klein bottle group
:label: ex-klein-bottle-left

In the Klein bottle group $K=\langle x,y\mid xyx^{-1}=y^{-1}\rangle$ of
{prf:ref}`ex-klein-bottle`, the subgroup $\langle y\rangle$ is normal and
infinite cyclic and so is the quotient $K/\langle y\rangle$; by
{prf:ref}`prop-left-extensions`, $K$ is left-orderable, although it is
not bi-orderable. Thus extensions of
bi-orderable groups need not be bi-orderable.
:::

:::{prf:proposition}
:label: prop-when-bi

For a left order $<$ of a group $G$ the following are equivalent:

1. $<$ is also right-invariant, that is, a bi-order;
1. $g<h$ implies $h^{-1}<g^{-1}$;
1. $g<gh$ implies $g<hg$;
1. $g_1<h_1$ and $g_2<h_2$ imply $g_1g_2<h_1h_2$.

A left order is a bi-order if and only if it is invariant under conjugation.
:::

:::{prf:example} Homeomorphisms of the line
:label: ex-homeo-line

Let $\mathrm{Homeo}_+(\mathbb{R})$ be the group of order-preserving
homeomorphisms of $\mathbb{R}$ under composition, and $x_1,x_2,\dots$ a
countable dense subset of $\mathbb{R}$. For $f\neq g$, let $m$ be the least
$i$ with $f(x_i)\neq g(x_i)$, and set $f\prec g$ if $f(x_m)<g(x_m)$. This is a
left order of $\mathrm{Homeo}_+(\mathbb{R})$.
:::

:::{prf:example}
:label: ex-psl2-tilde

The action of $\mathrm{PSL}(2,\mathbb{R})$ on the circle by Möbius
transformations lifts to a faithful action of the universal cover
$\widetilde{\mathrm{PSL}}(2,\mathbb{R})$ on $\mathbb{R}$ by
orientation-preserving homeomorphisms, so
$\widetilde{\mathrm{PSL}}(2,\mathbb{R})$ is left-orderable.
:::

:::{prf:lemma}
:label: lem-archimedean-left-bi

Every Archimedean left order is a bi-order. Hence, by Hölder's
{prf:ref}`thm-holder`, a group with an Archimedean left order is
order-isomorphic to a subgroup of $(\mathbb{R},+)$, and in particular abelian.
:::

:::{prf:proof}
Let $h>1$. If $g>1$, choose $n$ with $g<h^n$; then $g^{-1}h^n>1$, so
$g^{-1}h^ng>1$, and $g^{-1}hg>1$ because its $n$-th power is positive. If
$g<1$ and $g^{-1}hg<1$, conjugating the positive element $g^{-1}h^{-1}g$ by
$g^{-1}>1$ would make $h^{-1}$ positive. So $g^{-1}Pg\subseteq P$ for every
$g$.
:::

% history

Orders that are invariant on one side only arose from groups of order automorphisms. Cohn
studied the groups of order automorphisms of totally ordered sets in 1957 {cite:p}`Cohn1957`,
and Conrad wrote a paper on right-ordered groups in 1959, after noticing that the group of order
automorphisms of an ordered group can always be right-ordered {cite:p}`Conrad1959`. Conrad
describes a right order by its semigroup of positive elements, as in {prf:ref}`thm-left-cone`,
remarks that the same semigroup also defines a left order, and deduces that a right-ordered
group is torsion-free (Section 2 of {cite}`Conrad1959`). Conditions of the kind of
{prf:ref}`prop-when-bi`, for a one-sided order to be two-sided, are given there as well (Theorem
2.1 of {cite}`Conrad1959`). The same paper shows that every group of order-preserving
permutations of a totally ordered set can be right-ordered, and that every right-ordered group
is isomorphic to such a group (Section 5 of {cite}`Conrad1959`). Botto Mura and Rhemtulla credit
this characterisation to Cohn, to Conrad, and to Zaĭtseva (Theorem 7.1.2 of
{cite}`BottoMuraRhemtulla1977`).

Hölder described the Archimedean ordered groups in 1901 {cite:p}`Hoelder1901`. That an
Archimedean order which is invariant on one side is a bi-order,
{prf:ref}`lem-archimedean-left-bi`, is due to Conrad {cite:p}`Conrad1959`; Clay and Rolfsen
(Lemma 2.2 of {cite}`ClayRolfsen2016`), Glass (Corollary 4.1.3 of {cite}`Glass1999`), and Botto
Mura and Rhemtulla (Theorem 7.2.1 of {cite}`BottoMuraRhemtulla1977`) all give this credit. The
group $\widetilde{\mathrm{PSL}}(2,\mathbb{R})$ of {prf:ref}`ex-psl2-tilde` served Bergman in
1991 as an example of a right-orderable group that is not locally indicable
{cite:p}`Bergman1991`.

The text follows the book of Clay and Rolfsen {cite:p}`ClayRolfsen2016`, which uses left orders.
The book of Glass {cite:p}`Glass1999` uses right orders, as Conrad did. Clay and Rolfsen note
that the literature is about evenly divided between the two (Chapter 1 of
{cite}`ClayRolfsen2016`).
