(sec-automatic-continuity)=
# Baire category and automatic continuity

Polish groups are Baire spaces, and in a Baire group a large set has a large
set of quotients: by Pettis's theorem, $A^{-1}A$ contains a neighbourhood of
the identity when $A$ is non-meagre and has the Baire property. This makes
every Borel homomorphism between Polish groups continuous, every continuous
surjective homomorphism open, and the Polish group topology of a group, when
there is one, determined by its Borel sets.

:::{prf:proposition}
:label: prop-baire-groups

For a topological group $G$ the following are equivalent.

1. $G$ is a Baire space.
1. $G$ is not meagre in itself.
1. Some non-meagre subset of $G$ has the Baire property.

Every Polish group is a Baire space, by the Baire category theorem
({prf:ref}`thm-baire-category`).
:::

:::{prf:theorem} Pettis's theorem
:label: thm-pettis

Let $G$ be a topological group and $A\subseteq G$ a non-meagre set with the
Baire property. Then $A^{-1}A=\{a^{-1}b : a,b\in A\}$ contains an open
neighbourhood of $1_G$.
:::

:::{prf:proof}
Let $U$ be a non-empty open set with $A\mathbin{\triangle}U$ meagre, and choose
$g\in G$ and an open neighbourhood $V$ of $1_G$ with $gVV^{-1}\subseteq U$.
For $h\in V$ the set $U\cap Uh$ contains $gV$ and differs from $A\cap Ah$ by a
meagre set, so $A\cap Ah$ is non-empty since $G$ is Baire
({prf:ref}`prop-baire-groups`); that is, $h\in A^{-1}A$.
:::

:::{prf:corollary}
:label: cor-baire-subgroups

A subgroup of a Baire topological group that has the Baire property and is
not meagre is clopen. Every proper subspace of a Banach space that
has the Baire property is meagre.
:::

:::{prf:theorem}
:label: thm-automatic-continuity

Let $\varphi\colon G\to H$ be a homomorphism of Polish groups. If $\varphi$ is
Baire measurable ({prf:ref}`def-baire-property`), in particular if it is Borel
({prf:ref}`prop-baire-property` (1)), then $\varphi$ is continuous.
If moreover $\varphi(G)$ is not meagre in $H$, then $\varphi$ is open.
:::

:::{prf:proof}
It suffices to prove continuity at $1_G$. Let $U$ be an open neighbourhood of
$1_H$ and $V$ one with $V^{-1}V\subseteq U$. If $\{h_n\}$ is dense in $H$, the
sets $\varphi^{-1}(h_nV)$ cover $G$. The Polish group $G$ is not meagre in itself
({prf:ref}`prop-baire-groups`), and a countable union of meagre sets is meagre
({prf:ref}`prop-meagre` (1)), so one of these sets, $A$, is non-meagre. It has the
Baire property, because $\varphi$ is Baire measurable and the sets $h_nV$ are open. By
{prf:ref}`thm-pettis`, $A^{-1}A$ contains an open
neighbourhood of $1_G$, and
$A^{-1}A\subseteq\varphi^{-1}(V^{-1}V)\subseteq\varphi^{-1}(U)$.

Now let $\varphi(G)$ be non-meagre in $H$. We show first that $\varphi(U)$ is a
neighbourhood of $1_H$ for every open neighbourhood $U$ of $1_G$. Let $V$ be an open
neighbourhood of $1_G$ with $V^{-1}V\subseteq U$. If $\{g_n\}$ is dense in $G$, the sets
$g_nV$ cover $G$, so the sets $\varphi(g_n)\varphi(V)$ cover $\varphi(G)$, and one of them
is non-meagre. Translations of $H$ are homeomorphisms, so $\varphi(V)$ is non-meagre
({prf:ref}`prop-meagre`). The open subset $V$ of the Polish space $G$ is a Polish space
({prf:ref}`thm-gdelta-polish`), and $\varphi$ is continuous by the first part, so
$\varphi(V)$ is analytic ({prf:ref}`def-analytic`) and has the Baire property
({prf:ref}`def-baire-property`). By {prf:ref}`thm-pettis`, the set
$\varphi(V)^{-1}\varphi(V)=\varphi(V^{-1}V)$, which is contained in $\varphi(U)$, contains
an open neighbourhood of $1_H$.

Finally, let $W\subseteq G$ be open and $g\in W$. Then $g^{-1}W$ is an open neighbourhood
of $1_G$, so $\varphi(W)=\varphi(g)\varphi(g^{-1}W)$ is a neighbourhood of $\varphi(g)$.
Hence $\varphi(W)$ is open.
:::

:::{prf:corollary}
:label: cor-open-mapping

A continuous surjective homomorphism $\varphi\colon G\to H$ of Polish groups is
open, and the induced map $G/\ker\varphi\to H$ is an isomorphism of topological
groups.
:::

:::{prf:corollary}
:label: cor-unique-topology

A Borel measurable algebraic isomorphism between Polish groups is an
isomorphism of topological groups. Consequently, if a group admits two Polish
topologies making it a topological group, and these topologies have the same
Borel sets, then they are equal.
:::

:::{prf:proposition}
:label: prop-separate-continuity

Let $G$ be a group with a metrizable topology that is Baire, in which inversion
is continuous and multiplication is separately continuous. Then $G$ is a
topological group. If the topology is
Polish, the hypothesis that inversion is continuous can be dropped.
:::

% history

Banach studied groups with a complete separable metric in 1931. There a pointwise limit of
continuous homomorphisms is shown to be continuous, and a continuous homomorphism onto such a
group to be open, as in {prf:ref}`cor-open-mapping` {cite:p}`Banach1931`; Freudenthal found the
second theorem independently, with another proof {cite:p}`Freudenthal1936`. The analogous
theorem on linear maps of complete linear metric spaces is in Banach's book of 1932 (p. 38 of
{cite}`Banach1932`). That a non-meagre subgroup with the Baire property is open and closed, the
first part of {prf:ref}`cor-baire-subgroups`, is credited to Banach by Pettis
{cite:p}`Pettis1950`.

The measure-theoretic counterpart of {prf:ref}`thm-pettis` is older: Steinhaus proved in 1920
that the distances between the points of two measurable sets of positive measure contain a whole
interval {cite:p}`Steinhaus1920`. Pettis proved {prf:ref}`thm-pettis` in 1950, as an extension
of Banach's theorem on subgroups to arbitrary non-meagre sets with the Baire property in an
arbitrary topological group. The proof given here is the one of that paper. Pettis derived from
it that a homomorphism is continuous, with a non-meagre domain, exactly when the preimages of
the nonempty open sets that meet the range contain non-meagre sets with the Baire property, and
dually a characterisation of open homomorphisms {cite:p}`Pettis1950`. The continuity of
homomorphisms under which the preimages of open sets have the Baire property, for a non-meagre
domain and a separable range, had been obtained by McShane shortly before {cite:p}`McShane1950`;
this contains the first part of {prf:ref}`thm-automatic-continuity`.

Montgomery showed in 1936 that in a group with a complete separable metric in which the
multiplication is continuous in each variable, the multiplication is continuous in both
variables together, and the inversion is continuous {cite:p}`Montgomery1936`.
{prf:ref}`prop-separate-continuity` contains this result.

The text follows Kechris {cite:p}`Kechris1995` and Gao {cite:p}`Gao2009`, where
{prf:ref}`thm-pettis` already bears the name of Pettis. For the theorem, for automatic
continuity, and for the uniqueness of the Polish topology see also Becker and Kechris
{cite:p}`BeckerKechris1996`.
