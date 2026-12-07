(sec-convex-subgroups)=
# Convex subgroups and Hahn's embedding theorem

The convex subgroups of an ordered group form a chain, and consecutive members
of the chain differ by Archimedean pieces. For a finitely generated
bi-orderable group, the top piece gives a homomorphism onto $\mathbb{Z}$, so
bi-orderable groups are locally indicable. For an abelian ordered group the
pieces, together with the chain, determine the group up to the embedding of
Hahn's theorem.

:::{prf:definition} Convex subgroup
:label: def-convex-subgroup

Let $<$ be an order of a group $G$, a bi-order in this section and a left
order in [](#sec-dynamical-realisation). A subset $C\subseteq G$ is
*convex* if $g<f<h$ with $g,h\in C$ implies $f\in C$. If $C\subseteq D$
are convex subgroups, $(C,D)$ is a *convex jump* if no convex subgroup
lies strictly between them (Section 2.2 of {cite}`ClayRolfsen2016`; Section 3.1 of {cite}`Glass1999`).
:::

:::{prf:proposition}
:label: prop-convex-chain

Let $<$ be an order of a group $G$.

1. The convex subgroups of $G$ are totally ordered by inclusion
   (Problem 2.9 of {cite}`ClayRolfsen2016`).
1. Every union and every intersection of convex subgroups is a convex
   subgroup (Problem 2.17 of {cite}`ClayRolfsen2016`; Lemma 3.1.1 of {cite}`Glass1999`).
1. If $C$ is a convex subgroup, $g\in G$ and $g^n\in C$ for some $n\neq0$,
   then $g\in C$ (Problem 2.10 of {cite}`ClayRolfsen2016`).
:::

:::{prf:proposition}
:label: prop-convex-quotient

If $C$ is a convex normal subgroup of a bi-ordered group $G$, then the
quotient $G/C$ is bi-ordered by $gC<hC$ if $gC\neq hC$ and $g<h$, and a
subgroup $H$ with $C\subseteq H\subseteq G$ is convex in $G$ if and only if
$H/C$ is convex in $G/C$ (Problem 2.14 of {cite}`ClayRolfsen2016`).
:::

:::{prf:proposition}
:label: prop-archimedean-no-convex

A bi-order is Archimedean if and only if its only convex subgroups are $\{1\}$
and the whole group. Clay and Rolfsen state the first implication as an
exercise (Problem 2.11 of {cite}`ClayRolfsen2016`).
:::

:::{prf:proof}
If the order is Archimedean and $C\neq\{1\}$ is a convex subgroup, choose
$g>1$ in $C$; every $h>1$ satisfies $1<h<g^n$ for some $n$, so $h\in C$. If it
is not Archimedean, choose $g,h>1$ with $g^n\leq h$ for all $n$; then
$\{f : g^{-k}<f<g^k \text{ for some } k\}$ is a subgroup, because the order is
invariant on both sides, it is convex, contains $g$ and does not contain $h$,
as in the argument of (Section 2.3 of {cite}`ClayRolfsen2016`).
:::

:::{prf:definition} Locally indicable group
:label: def-locally-indicable

A group is *indicable* if it has $\mathbb{Z}$ as a quotient, and
*locally indicable* if each of its non-trivial finitely generated
subgroups is indicable (Section 1.7 of {cite}`ClayRolfsen2016`). Clay and Rolfsen
attribute the notion to Higman, who introduced it to study zero divisors and
units in group rings (Section 1.7 of {cite}`ClayRolfsen2016`).
:::

:::{prf:theorem}
:label: thm-levi-indicable

If $G$ is a non-trivial finitely generated bi-orderable group, then there is a
surjective homomorphism $G\to\mathbb{Z}$ (Theorem 2.19 of {cite}`ClayRolfsen2016`).
Clay and Rolfsen and Fuchs attribute the theorem to Levi
(Chapter III, Proposition 11 of {cite}`Fuchs1963`).
:::

:::{prf:proof}
Choose positive generators $g_1<\dots<g_n$ and let $C$ be the union of the
convex subgroups not containing $g_n$. Every convex subgroup properly
containing $C$ contains $g_n$, hence all the generators, and is $G$; as
conjugates of convex subgroups are convex, $C$ is normal. By
{prf:ref}`prop-convex-quotient`, $G/C$ is bi-ordered and has no
convex subgroups other than the trivial ones, so it is Archimedean by
{prf:ref}`prop-archimedean-no-convex`. By Hölder's
{prf:ref}`thm-holder`, $G/C$ is a non-trivial finitely generated
torsion-free abelian group, which maps onto $\mathbb{Z}$
(Section 2.3 of {cite}`ClayRolfsen2016`).
:::

:::{prf:corollary}
:label: cor-bi-locally-indicable

Every bi-orderable group is locally indicable
(Corollary 2.20 of {cite}`ClayRolfsen2016`). The converse fails: the Klein bottle
group of {prf:ref}`ex-klein-bottle` is locally indicable but not
bi-orderable (Section 2.3 of {cite}`ClayRolfsen2016`).
:::

:::{prf:definition} Values and the skeleton
:label: def-skeleton

Let $G$ be an abelian ordered group. A *value* of an element $g\neq0$ is
a convex subgroup maximal among those not containing $g$
(Section 3.1 of {cite}`Glass1999`). The values of $G$ form a chain $\Gamma(G)$, the
*spine* of $G$; each value $V$ has a cover $V^*$, the least convex
subgroup containing it properly, and $V^*/V$ is an Archimedean ordered group,
order-isomorphic to a subgroup $R_V$ of $\mathbb{R}$, the *rib* at $V$.
The spine and the ribs form the *skeleton* of $G$
(Section 4.5 of {cite}`Glass1999`).
:::

:::{prf:definition} Hahn groups
:label: def-hahn-group

Let $\Gamma$ be a totally ordered set and $R_\gamma$ ($\gamma\in\Gamma$)
subgroups of $\mathbb{R}$. The *Hahn group* $V(\Gamma,R_\gamma)$ is the
group of functions $g\colon\Gamma\to\mathbb{R}$ with $g(\gamma)\in R_\gamma$
for all $\gamma$, whose support $\{\gamma : g(\gamma)\neq0\}$ is inversely
well-ordered, under pointwise addition, with $g>0$ if $g(\alpha)>0$ at the
largest element $\alpha$ of its support; it is an abelian ordered group
(Section 4.5 of {cite}`Glass1999`).
:::

:::{prf:theorem} Hahn's embedding theorem
:label: thm-hahn

Every abelian ordered group $G$ with spine $\Gamma(G)$ and ribs $R_\gamma$
embeds, as an ordered group, in the Hahn group
$V(\Gamma(G),\widehat{R}_\gamma)$, where $\widehat{R}_\gamma$ is the rational
vector subspace of $\mathbb{R}$ generated by $R_\gamma$
(Theorem 4.C of {cite}`Glass1999`). For ordered vector spaces over $\mathbb{Q}$
this is the theorem of Hahn, in the form given by Fuchs
(Chapter IV, Theorem 16 of {cite}`Fuchs1963`).
:::

:::{prf:example}
:label: ex-hahn-ribs

The ribs cannot be replaced by the $R_\gamma$ themselves. If $p_1<p_2<\cdots$
are the primes and $G\subseteq\mathbb{Q}\oplus\mathbb{Q}$, ordered
lexicographically with the second coordinate first, is the subgroup generated
by the elements $(n/p_n,1/p_n)$, then the only proper non-trivial convex
subgroup of $G$ is $C=\{(n,0) : n\in\mathbb{Z}\}$, and $G$ does not embed in
$\mathbb{Z}\oplus\mathbb{Q}$, ordered in the same way
(Example 4.5.2 of {cite}`Glass1999`). The ribs of $G$ are $C\cong\mathbb{Z}$ and
$G/C$, which the projection to the second coordinate maps isomorphically onto
the group of rational numbers with square-free denominators. Glass writes
$G/C=\mathbb{Q}$, but the conclusion is the same: the Hahn group with these
ribs is contained in $\mathbb{Z}\oplus\mathbb{Q}$, so $G$ does not embed in it
either.
:::
