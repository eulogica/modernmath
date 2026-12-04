(sec-separation)=
# Separation and the Hausdorff reflection

For topological groups the separation axioms collapse: a topological group is
always regular, and it is Hausdorff as soon as it is $T_0$. A continuous
pseudonorm built from a chain of neighbourhoods of the identity shows that it
is then even completely regular, and the same construction proves the
Birkhoff–Kakutani metrization theorem. Every topological group is an
extension of an indiscrete group by a Hausdorff one, its Hausdorff
reflection, which shares most of its properties.

:::{prf:proposition}
:label: prop-separation-axioms

Every topological group $G$ is a regular space, and the following are
equivalent: $G$ is $T_0$; $G$ is $T_1$; $G$ is Hausdorff; $G$ is regular and
$T_1$ (Proposition 3.1.15 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
Moreover $G$ is
Hausdorff if and only if $\{e_G\}$ is closed, if and only if
$\bigcap\mathcal{V}(e_G)=\{e_G\}$
(Corollary 3.1.16 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §1, no. 2, Proposition 2 and its Corollary of {cite}`Bourbaki1989`).
:::

:::{prf:proof}
By homogeneity it suffices to find, inside each $U\in\mathcal{V}(e_G)$, a
closed neighbourhood of $e_G$: if $VV\subseteq U$, the closure of $V$ is
contained in $VV$ by {prf:ref}`prop-closures-in-groups`. If $G$ is
$T_0$ and $N$ is the closure of $\{e_G\}$, an element $x\in N$ other than
$e_G$ would have closure $xN=N\ni e_G$, which is impossible, so $\{e_G\}$ and
therefore every singleton is closed
(Proposition 3.1.15 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:lemma} Continuous pseudonorms
:label: lem-continuous-pseudonorm

A *pseudonorm* on a group $G$ is a function $v\colon G\to\mathbb{R}$
with $v(e_G)=0$, $v(x^{-1})=v(x)$ and $v(xy)\leq v(x)+v(y)$ for all $x,y$; it
takes non-negative values, and $d_v(x,y)=v(x^{-1}y)$ is a left-invariant
pseudometric (Definition 5.2.1, Remarks 5.2.2 and
5.2.5 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). Let $G$ be a topological
group and $U_0\supseteq U_1\supseteq\cdots$ symmetric neighbourhoods of $e_G$
with $U_{n+1}U_{n+1}\subseteq U_n$ for all $n$. Then there is a continuous
pseudonorm $v\colon G\to[0,1]$ such that
$$
\{x:v(x)<2^{-n}\}\subseteq U_n\subseteq\{x:v(x)<2^{-n+2}\}
\qquad(n\geq1),
$$
and $H=\bigcap_nU_n$ is a closed subgroup with $H=\{x:v(x)=0\}$
(Lemma 5.2.13 and Corollary 5.2.15 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:proof}
For dyadic rationals $r=2^{-l_1}+\cdots+2^{-l_n}$ with $0<l_1<\cdots<l_n$ put
$V_r=U_{l_1}\cdots U_{l_n}$, and $V_1=U_0$ and $V_r=G$ for $r>1$; these sets
increase with
$r$. Let $f(x)=\inf\{r:x\in V_r\}$ and $v(x)=\sup_{z\in G}|f(zx)-f(z)|$. Then
$v$ is a pseudonorm, $v\geq f$ gives the first inclusion, and the estimate
$f(zu)-f(z)\leq3\cdot2^{-n}$ for $u\in U_n$ gives the second; the inequality
$|v(x)-v(y)|\leq v(xy^{-1})$ and the two inclusions give continuity
(Lemma 5.2.13 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:theorem}
:label: thm-groups-completely-regular

Every Hausdorff topological group is a Tychonoff space, that is, a
completely regular $T_1$ space
(Theorem 5.2.14 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). Hence, by
{prf:ref}`prop-separation-axioms`, every $T_0$ topological group is
completely regular.
:::

:::{prf:proof}
Singletons are closed because $G$ is Hausdorff, and by homogeneity it
suffices to separate $e_G$ from a closed set $F$ not containing it. Choose a
chain $U_0\supseteq U_1\supseteq\cdots$ of symmetric open neighbourhoods of
$e_G$ as in {prf:ref}`lem-continuous-pseudonorm` with $U_0\cap F=\emptyset$,
and let $v$ be the continuous pseudonorm given by the lemma. Since $v(x)<1/2$
implies $x\in U_1\subseteq U_0$, the continuous function $\min\{1,2v\}$
vanishes at $e_G$ and equals $1$ on $F$. In fact the construction of $v$ gives
$v=1$ on $F$ (Theorem 5.2.14 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:remark}
:label: rem-birkhoff-kakutani-pseudonorm

If $e_G$ has a countable basis of neighbourhoods and $G$ is Hausdorff, the
chain of {prf:ref}`lem-continuous-pseudonorm` can be taken to be a basis
with trivial intersection, and $d_v$ is then a compatible left-invariant
metric: this is the Birkhoff–Kakutani theorem
({prf:ref}`thm-birkhoff-kakutani`)
(Theorem 5.2.17 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). Applied to all
the open neighbourhoods of $0$, the lemma shows that every Hausdorff abelian
group embeds in a product of metrizable abelian groups; this fails for
non-abelian groups
(Corollary 5.2.19 and the remark after it of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:proposition} Hausdorff reflection
:label: prop-hausdorff-reflection

Let $G$ be a topological group, $N$ the closure of $\{e_G\}$ and
$q\colon G\to G/N$ the canonical projection. Then $N$ is a closed normal
subgroup carrying the indiscrete topology, $G/N$ is Hausdorff, every open
subset of $G$ is a union of cosets of $N$, so that the topology of $G$ is the
inverse image of that of $G/N$, and every continuous homomorphism from $G$ to
a Hausdorff group factors uniquely as $f_1\circ q$ with $f_1$ a continuous
homomorphism (Lemma 3.4.1 and
Proposition 3.4.2 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). Bourbaki calls
$G/N$ the *Hausdorff group associated with* $G$
(Chapter III, §2, no. 6 of {cite}`Bourbaki1989`). The group $G$ is connected if
and only if $G/N$ is (Corollary 6.1.3 of {cite}`AussenhoferDikranjanGiordanoBruno2022`),
and its underlying space is compact (respectively, locally compact) if and
only if that of $G/N$ is
(Chapter 8, introduction of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:example}
:label: ex-hausdorff-linear-topologies

The profinite topology of a group is Hausdorff if and only if the group is
residually finite
(Proposition 3.1.21 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
Countable Hausdorff groups are zero-dimensional and normal as topological
spaces, while uncountable Hausdorff groups need not be normal: the product
$\mathbb{Z}^{\aleph_1}$ of discrete groups is not
(Proposition 6.1.7, Remark 3.1.18 and
Exercise 3.5.8 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::
