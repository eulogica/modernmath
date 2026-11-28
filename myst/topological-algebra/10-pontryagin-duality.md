(sec-pontryagin-duality)=
# Pontryagin duality

The continuous characters of an abelian topological group, with the
compact-open topology, form its dual group. For locally compact abelian groups
the dual is again locally compact, compact groups and discrete groups are dual
to each other, and the Pontryagin–van Kampen duality theorem says that every
locally compact abelian group is canonically isomorphic to the dual of its
dual. In this entry $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, written additively.

:::{prf:definition} Dual group
:label: def-dual-group

Let $G$ be an abelian topological group. A *character* of $G$ is a
homomorphism $G\to\mathbb{T}$. The *dual group* $\widehat G$ of $G$ is the
group of continuous characters, with the compact-open topology: the sets
$W(K,U)=\{\chi\in\widehat G:\chi(K)\subseteq U\}$, for $K\subseteq G$ compact
and $U$ a neighbourhood of $0$ in $\mathbb{T}$, form a basis of
neighbourhoods of $0$ (Section 13.1 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
The group of all characters of an abelian group, with the topology of
pointwise convergence, is a closed subgroup of the compact group
$\mathbb{T}^G$ (Example 8.1.2 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:proposition}
:label: prop-dual-group-properties

Let $G$ be an abelian topological group. Then $\widehat G$ is a topological
group (Theorem 13.1.2(c) of {cite}`AussenhoferDikranjanGiordanoBruno2022`). If $G$
is compact, $\widehat G$ is discrete; if $G$ is discrete, $\widehat G$ is
compact (Proposition 13.1.1 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). If
$G$ is locally compact, so is $\widehat G$; if moreover $G$ is metrizable,
$\widehat G$ is $\sigma$-compact, and if $G$ is $\sigma$-compact, $\widehat G$
is metrizable (Corollary 13.1.3 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:example}
:label: ex-dual-groups

Every continuous endomorphism of $\mathbb{T}$ is $x\mapsto kx$ for some
$k\in\mathbb{Z}$ (Lemma 13.2.1 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
The dual of $\mathbb{Z}$ is $\mathbb{T}$, the dual of $\mathbb{T}$ is
$\mathbb{Z}$, and the dual of $\mathbb{R}$ is $\mathbb{R}$, through the
characters $x\mapsto rx+\mathbb{Z}$, $r\in\mathbb{R}$; for a prime $p$, the
dual of the Prüfer group $\mathbb{Z}(p^\infty)$ is $\mathbb{J}_p$ and the dual
of $\mathbb{J}_p$ is $\mathbb{Z}(p^\infty)$
(Example 13.2.4 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:theorem}
:label: thm-characters-separate-points

The continuous characters of a locally compact abelian group separate its
points (Theorem 11.6.3 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:theorem} Pontryagin–van Kampen duality
:label: thm-pontryagin-van-kampen

Let $G$ be a locally compact abelian group. The map
$\omega_G\colon G\to\widehat{\widehat G}$, $\omega_G(x)(\chi)=\chi(x)$, is a
topological isomorphism
(Theorem 13.4.17 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:proof}
The map $\omega_G$ is a continuous homomorphism, injective by
{prf:ref}`thm-characters-separate-points`
(Proposition 13.4.1 and Remark 13.4.2 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
It is a topological isomorphism when $G$ is compact or discrete
(Theorem 13.4.7 of {cite}`AussenhoferDikranjanGiordanoBruno2022`) and when $G$ is
$\mathbb{R}$, by {prf:ref}`ex-dual-groups`, and hence for the elementary
locally compact abelian groups
(Theorem 13.4.8 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). A compactly
generated $G$ has a compact subgroup with elementary quotient, and the duality
functor is exact, so $\omega_G$ is a continuous isomorphism, open by the open
mapping theorem ({prf:ref}`thm-open-mapping-locally-compact`) since $G$ is
$\sigma$-compact. In general $G$ has a compactly generated open subgroup, with
discrete quotient; the same exact sequences show that $\omega_G$ is a
continuous isomorphism, and its openness is checked on that open subgroup
(proof of Theorem 13.4.17 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:corollary}
:label: cor-compact-discrete-duality

A locally compact abelian group is compact (respectively, discrete) if and
only if its dual group is discrete (respectively, compact)
(Corollary 13.4.18 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). By a theorem
of Roeder, the Pontryagin–van Kampen duality is the only functorial duality
of the category of locally compact abelian groups, in the sense made precise
by Außenhofer, Dikranjan and Giordano Bruno
(Theorem 13.4.19 and Section 16.2.1 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::
