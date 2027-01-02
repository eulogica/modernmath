(sec-borel-orbit-relations)=
# Hypersmooth relations and Borel orbit equivalence relations

Two classes of Borel equivalence relations lie beyond the countable ones. The hypersmooth
relations, increasing unions of smooth relations, are those reducible to $E_1$, and $E_1$ is not
reducible to any countable Borel equivalence relation, nor to any orbit equivalence relation of
a Polish group action. The Borel orbit equivalence relations are recognised by the Borel
complexity of their orbits or of their stabilisers; the coset relations of Polish subgroups are
the main examples.

:::{prf:proposition}
:label: prop-hypersmooth-closure

Let $E$ and $F$ be equivalence relations on standard Borel spaces $X$ and $Y$.

1. If $F$ is hypersmooth and $E\leq_BF$, then $E$ is hypersmooth.
1. If $E$ is hypersmooth, so is its restriction to every Borel subset of
   $X$, and if $E$ and $F$ are hypersmooth, so is $E\times F$.
1. $E$ is hypersmooth if and only if $E\leq_BE_1$, if and only if
   $E\sqsubseteq_BE_1$.
:::

:::{prf:remark} Increasing unions and subrelations
:label: rem-hypersmooth-increasing-unions

Hypersmooth relations are the unions of increasing sequences of smooth relations, but the union of an increasing sequence of hypersmooth
relations need not be hypersmooth. By {prf:ref}`cor-union-hyperfinite` there are equivalence relations $H_0\subseteq H_1\subseteq
H_2\subseteq\cdots$ on $2^{\mathbb{N}}$ such that every $H_r$ is Borel bireducible with $E_0$, and hence hypersmooth, while the Borel
equivalence relation $\bigcup_rH_r$ is not hypersmooth. In view of {prf:ref}`prop-hypersmooth-closure`(3), every $H_r$ is Borel reducible to
$E_1$, and their union is not.

Hypersmoothness passes to some subrelations. Let $F\subseteq G$ be Borel equivalence relations on a standard Borel space such that every
class of $G$ is the union of countably many classes of $F$. If $G$ is hypersmooth, then $F$ is hypersmooth
({prf:ref}`lem-countable-index-hypersmooth`). The condition on the classes cannot be omitted: compare
{prf:ref}`rem-countable-index-hypothesis`.
:::

:::{prf:theorem} Countable hypersmooth relations
:label: thm-hypersmooth-countable

A countable Borel equivalence relation that is hypersmooth is hyperfinite.
:::

:::{prf:theorem} $E_1$ and countable relations
:label: thm-e1-not-countable

Let $F$ be a countable Borel equivalence relation on a standard Borel space $X$
and $f\colon(2^{\mathbb{N}})^{\mathbb{N}}\to X$ a Borel map such that
$x\mathrel{E_1}y$ implies $f(x)\mathrel{F}f(y)$. Then there are
$x=(x_n)$ and $y=(y_n)$ with $x_n\neq x_m$ and $y_n\neq y_m$ for $n\neq m$,
$x_n\neq y_m$ for all $n,m$, and $f(x)=f(y)$. In particular, $E_1$ is not
Borel reducible to any countable Borel equivalence relation.
:::

:::{prf:theorem} $E_1$ and orbit equivalence relations
:label: thm-e1-orbit

Let $G$ be a Polish group and $X$ a Borel $G$-space. Then
$E_1\not\leq_BE^X_G$. There is a proof by the methods of turbulence.
:::

:::{prf:theorem} Stabilisers of Borel orbit equivalence relations
:label: thm-borel-orbit-stabilisers

Let $G$ be a Polish group and $X$ a Borel $G$-space. For $x,y\in X$ let
$G_{x,y}=\{g\in G : g\cdot x=y\}$. The following are equivalent.

1. $E^X_G$ is Borel.
1. The map $x\mapsto G_x$ from $X$ to the Effros Borel space $F(G)$ is
   Borel.
1. The map $(x,y)\mapsto G_{x,y}$ from $X\times X$ to $F(G)$ is Borel.
:::

:::{prf:theorem} Orbits of bounded Borel class
:label: thm-sami

Let $G$ be a Polish group and $X$ a Polish $G$-space. Then $E^X_G$ is Borel if
and only if there is $\alpha<\omega_1$ such that every orbit is
$\boldsymbol{\Pi}^0_\alpha$. A generalised Scott analysis gives a bound: if every orbit is
$\boldsymbol{\Pi}^0_\alpha$, then $E^X_G$ is
$\boldsymbol{\Pi}^0_{\alpha+\omega}$.
:::

:::{prf:remark}
:label: rem-borel-orbit-examples

Free Borel actions of Polish groups have Borel orbit equivalence relations
({prf:ref}`prop-orbit-er-analytic`). In particular, if $H$ is a Polish
subgroup of a Polish group $G$ ({prf:ref}`def-cc-polish-subgroup`), also called a
*Polishable* subgroup, then its coset equivalence relation on $G$ is
a Borel orbit equivalence relation. This covers the relations $E_{\ell^p}$ and
$E_{c_0}$ of {prf:ref}`def-ellp`.
:::

% history

Increasing unions of smooth relations were studied with a measure in the Russian literature, where
they are called tame, as Kechris and Louveau say (pp. 215 and 219 of {cite}`KechrisLouveau1997`).
The survey of Vershik and Fedorov on trajectory theory, in Russian from 1985 and in English from
1987, is written in terms of partitions. It calls a partition of a compact space tame if it is the
intersection of a decreasing sequence of Borel partitions, and a partition of a Lebesgue space if
it is such an intersection of measurable partitions, without a condition on the number of points
in the classes (p. 1804 of {cite}`VershikFedorov1987`). The equivalence relation of such an
intersection is the union of an increasing sequence of smooth relations.
{prf:ref}`thm-hypersmooth-countable` is contained in the characterisation of hyperfinite relations
by Dougherty, Jackson, and Kechris (Theorem 5.1 of {cite}`DJK1994`). The same paper calls
increasing unions of smooth relations hypersmooth, and it notes that all of them embed into $E_1$
(Section 8, p. 213 of {cite}`DJK1994`). The statements of {prf:ref}`prop-hypersmooth-closure` are
in the paper of Kechris and Louveau of 1997 (Section 1 of {cite}`KechrisLouveau1997`).

That $E_1$ is not reducible to a countable relation was known earlier in ergodic theory. Kechris
refers for it to the paper of Feldman, Hahn, and Moore on countable sections, which states that
$E_1$, on an infinite torus with Haar measure, has no countable section for almost all classes
(Example 6.5, pp. 214–215 of {cite}`FeldmanHahnMoore1978`), and to arguments by category found by
Jackson and by Louveau independently (p. 287 of {cite}`Kechris1992`). The same paper adds that
Feldman and Ramsay also discuss $E_1$ (p. 286 of {cite}`Kechris1992`). They wrote in 1985 that the
proof of 1978 is incomplete, as Connes had pointed out to them. They proved the statement on the
torus again, from the fact that the group of the sequences with finitely many nontrivial terms has
no quasi-invariant probability measure (Theorem A and Remark B, pp. 224–225 of
{cite}`FeldmanRamsay1985`). Kechris proved the result for Borel reductions in 1992, from a
characterisation of the locally compact groups by their actions (Theorem 1.6, p. 286, and Section
5, p. 294 of {cite}`Kechris1992`). {prf:ref}`thm-e1-not-countable` is a stronger form (Theorem
1.5, p. 221 of {cite}`KechrisLouveau1997`). Kechris and Louveau also proved
{prf:ref}`thm-e1-orbit` (Theorem 4.2, p. 239 of {cite}`KechrisLouveau1997`). The proof with
turbulence is due to Hjorth (Theorem 8.2, p. 149 of {cite}`Hjorth2000`), and it is in Gao's book
(Section 10.6 of {cite}`Gao2009`). Kechris and Louveau also raised versions of the converse, one
of which asks whether $E_1$ is the only obstacle to a Polish topology on a Borel subgroup. Solecki
answered this for abelian subgroups in 2009: the subgroup is Polishable, or $E_1$ embeds into its
coset equivalence relation {cite:p}`Solecki2009`.

{prf:ref}`thm-sami` is due to Sami, who published the main step in 1994 (Proposition 3.7, p. 342
of {cite}`Sami1994`); Becker and Kechris stated it in the form given here (Theorem 7.1.1, p. 98
of {cite}`BeckerKechris1996`). The proof by a generalised Scott analysis, with the bound, is
Hjorth's (Corollary 6.55, p. 113 of {cite}`Hjorth2000`). Becker and Kechris proved
{prf:ref}`thm-borel-orbit-stabilisers` (Theorem 7.1.2, p. 98 of {cite}`BeckerKechris1996`). The
text follows Chapter 8 of Gao's book, where the reducibility order among the coset relations of
Polishable subgroups is described as very complicated, with many open questions (Section 8.2 of
{cite}`Gao2009`).

Kechris and Louveau stated as a basic open problem whether the union of an increasing sequence of
hypersmooth relations is hypersmooth (Problem 1.2, p. 219 of {cite}`KechrisLouveau1997`). The
negative answer in {prf:ref}`rem-hypersmooth-increasing-unions` is due to Lupini (Corollary 1.2 of
{cite}`LupiniHypersmooth2026`), and the statement on subrelations in the same remark is Lemma 1.3
of the same work, a preprint of 25 December 2026 that has not been refereed.