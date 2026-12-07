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

For a topological group $G$ the following are equivalent
(Proposition 2.3.1 of {cite}`Gao2009`; Proposition 9.8 of {cite}`Kechris1995`).

1. $G$ is a Baire space.
1. $G$ is not meagre in itself.
1. Some non-meagre subset of $G$ has the Baire property.

Every Polish group is a Baire space, by the Baire category theorem
({prf:ref}`thm-baire-category`) (Theorem 8.4 of {cite}`Kechris1995`).
:::

:::{prf:theorem} Pettis
:label: thm-pettis

Let $G$ be a topological group and $A\subseteq G$ a non-meagre set with the
Baire property. Then $A^{-1}A=\{a^{-1}b : a,b\in A\}$ contains an open
neighbourhood of $1_G$ (Theorem 9.9 of {cite}`Kechris1995`; Theorem 2.3.2 of {cite}`Gao2009`; Theorem 1.2.5 of {cite}`BeckerKechris1996`).
:::

:::{prf:proof}
Let $U$ be a non-empty open set with $A\mathbin{\triangle}U$ meagre, and choose
$g\in G$ and an open neighbourhood $V$ of $1_G$ with $gVV^{-1}\subseteq U$.
For $h\in V$ the set $U\cap Uh$ contains $gV$ and differs from $A\cap Ah$ by a
meagre set, so $A\cap Ah$ is non-empty since $G$ is Baire
({prf:ref}`prop-baire-groups`); that is, $h\in A^{-1}A$
(Theorem 9.9 of {cite}`Kechris1995`).
:::

:::{prf:corollary}
:label: cor-baire-subgroups

A subgroup of a Baire topological group that has the Baire property and is
not meagre is clopen (Exercise 2.3.3 of {cite}`Gao2009`; Exercise 9.11 of {cite}`Kechris1995`). Every proper subspace of a Banach space that
has the Baire property is meagre (Exercise 9.11 of {cite}`Kechris1995`).
:::

:::{prf:theorem}
:label: thm-automatic-continuity

Let $\varphi\colon G\to H$ be a homomorphism of Polish groups. If $\varphi$ is
Baire measurable, in particular if it is Borel, then $\varphi$ is continuous.
If moreover $\varphi(G)$ is not meagre in $H$, then $\varphi$ is open
(Theorem 2.3.3 of {cite}`Gao2009`; Theorem 1.2.6 of {cite}`BeckerKechris1996`; Theorem 9.10 of {cite}`Kechris1995`).
:::

:::{prf:proof}
It suffices to prove continuity at $1_G$. Let $U$ be an open neighbourhood of
$1_H$ and $V$ one with $V^{-1}V\subseteq U$. If $\{h_n\}$ is dense in $H$, the
sets $\varphi^{-1}(h_nV)$ cover $G$, so one of them, $A$, is non-meagre, and $A$
has the Baire property. By {prf:ref}`thm-pettis`, $A^{-1}A$ contains an open
neighbourhood of $1_G$, and
$A^{-1}A\subseteq\varphi^{-1}(V^{-1}V)\subseteq\varphi^{-1}(U)$
(Theorem 9.10 of {cite}`Kechris1995`).
:::

:::{prf:corollary}
:label: cor-open-mapping

A continuous surjective homomorphism $\varphi\colon G\to H$ of Polish groups is
open, and the induced map $G/\ker\varphi\to H$ is an isomorphism of topological
groups (Corollary 2.3.4 of {cite}`Gao2009`; Section 1.2 of {cite}`BeckerKechris1996`).
:::

:::{prf:corollary}
:label: cor-unique-topology

A Borel measurable algebraic isomorphism between Polish groups is an
isomorphism of topological groups. Consequently, if a group admits two Polish
topologies making it a topological group, and these topologies have the same
Borel sets, then they are equal (Section 1.2 of {cite}`BeckerKechris1996`; Exercises 2.3.5 and 2.3.7 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-separate-continuity

Let $G$ be a group with a metrizable topology that is Baire, in which inversion
is continuous and multiplication is separately continuous. Then $G$ is a
topological group (Corollary 9.15 of {cite}`Kechris1995`). If the topology is
Polish, the hypothesis that inversion is continuous can be dropped
(Remark after Corollary 9.15 of {cite}`Kechris1995`).
:::
