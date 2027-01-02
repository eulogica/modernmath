(sec-universal)=
# Universal Polish groups

The class of Polish groups has largest elements: every Polish group is a closed subgroup of the
isometry group of the Urysohn space and of the homeomorphism group of the Hilbert cube. Dually,
some Polish group maps onto every Polish group. For the classes of the later pages the answers
differ from class to class.

:::{prf:definition} Universal groups
:label: def-universal

Let $\mathcal{C}$ be a class of Polish groups and $G\in\mathcal{C}$. Then $G$ is
*universal* for $\mathcal{C}$ if every group in $\mathcal{C}$ is
isomorphic to a closed subgroup of $G$; *surjectively universal* if every
group in $\mathcal{C}$ is isomorphic to a quotient of $G$ by a closed normal
subgroup, equivalently, is the image of a continuous homomorphism from $G$;
and *weakly universal* if every group in $\mathcal{C}$ is isomorphic to a
closed subgroup of a quotient of $G$.
:::

:::{prf:lemma}
:label: lem-isometry-embedding

Every Polish group $G$ is isomorphic to a closed subgroup of $\mathrm{Iso}(X,d)$
for some complete separable metric space $(X,d)$.
:::

:::{prf:proof}
Let $(X,d)$ be the completion of $(G,d_G)$ for a compatible left-invariant
metric $d_G$. Each $g\in G$ acts on $G$ by left translation, an isometry, which
extends to an isometry $\varphi_g$ of $X$. The map $g\mapsto\varphi_g$ is a
continuous injective homomorphism with closed range, by
{prf:ref}`cor-complete-metric`, and it is an isomorphism onto its range by
{prf:ref}`thm-automatic-continuity`.
:::

:::{prf:theorem} The isometry group of the Urysohn space
:label: thm-uspenskij-urysohn

The isometry group $\mathrm{Iso}(\mathbb{U})$ of the Urysohn universal metric
space $\mathbb{U}$ is a universal Polish group.
:::

:::{prf:theorem} The homeomorphism group of the Hilbert cube
:label: thm-uspenskij-hilbert-cube

Every Polish group is isomorphic to a closed subgroup of the homeomorphism
group $H([0,1]^{\mathbb{N}})$ of the Hilbert cube.
:::

:::{prf:proof}
Let $d$ be a bounded compatible left-invariant metric on $G$, and $X$ the closed
linear span, in the Banach space of bounded continuous functions on $G$, of the
functions $h\mapsto d(g,h)$. Then $X$ is separable, and $g\mapsto T_g$, with
$T_g(f)(h)=f(g^{-1}h)$, is an isomorphism of $G$ with a closed subgroup of the
group of linear isometries of $X$. Taking adjoints, this group is in turn
isomorphic to a closed subgroup of the homeomorphism group of the unit ball of
the dual $X^*$ with the weak$^*$ topology, and Keller's theorem identifies that
ball with the Hilbert cube.
:::

:::{prf:theorem} Surjectively universal groups
:label: thm-ding

There exist surjectively universal Polish groups.
:::

:::{prf:remark}
:label: rem-universal-classes

For several classes of Polish groups the existence of universal objects has
been settled. The symmetric group $S_\infty$ is universal for the
non-Archimedean Polish groups, and there is a surjectively universal one
({prf:ref}`thm-non-archimedean-universal`). There is a surjectively
universal group for the Polish groups with a two-sided invariant metric
({prf:ref}`thm-graev`). There is no weakly universal group, so no universal
and no surjectively universal group, for the Polish groups with a complete
left-invariant metric ({prf:ref}`thm-malicki`). Universal
abelian Polish groups exist, and there is no universal
locally compact Polish group
([](#sec-abelian)).
:::

% history

The universal metric space that is now named after Urysohn was constructed in a note of 1925.
Urysohn showed there, with short indications of the proofs, that it contains every separable
metric space isometrically, that isometries of the whole space carry congruent finite subsets
onto one another, and that it is the only complete separable metric space with these properties
(pp. 803–806 of {cite}`Urysohn1925Universel`). A longer paper followed in 1927
({cite}`Urysohn1927`; see pp. 181–182 of {cite}`Uspenskij1990`).

Uspenskij proved in 1986 that every topological group with a countable basis is a subgroup of
the group of homeomorphisms of the Hilbert cube, and so found a universal group for this class
{cite:p}`Uspenskij1986`. The proof given here for {prf:ref}`thm-uspenskij-hilbert-cube` uses the
theorem of Keller of 1931 that the compact convex subsets of infinite dimension of Hilbert space
are homeomorphic to each other {cite:p}`Keller1931`. Uspenskij proved in 1990 that the isometry
group of the Urysohn space is universal too {cite:p}`Uspenskij1990`.

Kechris raised in 1994 the question whether some Polish group maps onto every Polish group
{cite:p}`Kechris1994`, and it was asked again in the book of Becker and Kechris (Open problem
1.4.2 of {cite}`BeckerKechris1996`). Shakhmatov, Pelant, and Watson gave in 1995 a positive
answer for the abelian groups and for the groups with a two-sided invariant metric
{cite:p}`ShakhmatovPelantWatson1995`. Ding and Gao introduced new metrics on free groups, which
generalise those of Graev, and with them Ding answered the question of Kechris in 2012
{cite:p}`Ding2012`. For the groups with a complete left-invariant metric Malicki had shown in
2011 that not even a weakly universal group exists {cite:p}`Malicki2011`.

The definitions and the remark on classes of groups follow Section 2.5 of the book of Gao
{cite:p}`Gao2009`, where the absence of a universal locally compact Polish group is stated
without a reference. The proof for the Hilbert cube is that of the book of Kechris (Theorem 9.18
of {cite}`Kechris1995`).
