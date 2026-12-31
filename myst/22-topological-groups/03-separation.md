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
$T_1$.
Moreover $G$ is
Hausdorff if and only if $\{e_G\}$ is closed, if and only if
$\bigcap\mathcal{V}(e_G)=\{e_G\}$.
:::

:::{prf:proof}
By homogeneity it suffices to find, inside each $U\in\mathcal{V}(e_G)$, a
closed neighbourhood of $e_G$: if $VV\subseteq U$, the closure of $V$ is
contained in $VV$ by {prf:ref}`prop-closures-in-groups`. If $G$ is
$T_0$ and $N$ is the closure of $\{e_G\}$, an element $x\in N$ other than
$e_G$ would have closure $xN=N\ni e_G$, which is impossible, so $\{e_G\}$ and
therefore every singleton is closed.
:::

:::{prf:lemma} Continuous pseudonorms
:label: lem-continuous-pseudonorm

A *pseudonorm* on a group $G$ is a function $v\colon G\to\mathbb{R}$
with $v(e_G)=0$, $v(x^{-1})=v(x)$, and $v(xy)\leq v(x)+v(y)$ for all $x,y$; it
takes non-negative values, and $d_v(x,y)=v(x^{-1}y)$ is a left-invariant
pseudometric. Let $G$ be a topological
group and $U_0\supseteq U_1\supseteq\cdots$ symmetric neighbourhoods of $e_G$
with $U_{n+1}U_{n+1}\subseteq U_n$ for all $n$. Then there is a continuous
pseudonorm $v\colon G\to[0,1]$ such that
$$
\{x:v(x)<2^{-n}\}\subseteq U_n\subseteq\{x:v(x)<2^{-n+2}\}
\qquad(n\geq1),
$$
and $H=\bigcap_nU_n$ is a closed subgroup with $H=\{x:v(x)=0\}$.
:::

:::{prf:proof}
For dyadic rationals $r=2^{-l_1}+\cdots+2^{-l_n}$ with $0<l_1<\cdots<l_n$ put
$V_r=U_{l_1}\cdots U_{l_n}$, and $V_1=U_0$ and $V_r=G$ for $r>1$; these sets
increase with
$r$. Let $f(x)=\inf\{r:x\in V_r\}$ and $v(x)=\sup_{z\in G}|f(zx)-f(z)|$. Then
$v$ is a pseudonorm, $v\geq f$ gives the first inclusion, and the estimate
$f(zu)-f(z)\leq3\cdot2^{-n}$ for $u\in U_n$ gives the second; the inequality
$|v(x)-v(y)|\leq v(xy^{-1})$ and the two inclusions give continuity.
:::

:::{prf:theorem}
:label: thm-groups-completely-regular

Every Hausdorff topological group is a Tychonoff space, that is, a
completely regular $T_1$ space. Hence, by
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
$v=1$ on $F$.
:::

:::{prf:remark}
:label: rem-birkhoff-kakutani-pseudonorm

If $e_G$ has a countable basis of neighbourhoods and $G$ is Hausdorff, the
chain of {prf:ref}`lem-continuous-pseudonorm` can be taken to be a basis
with trivial intersection, and $d_v$ is then a compatible left-invariant
metric: this is the Birkhoff–Kakutani theorem
({prf:ref}`thm-birkhoff-kakutani`). Applied to all
the open neighbourhoods of $0$, the lemma shows that every Hausdorff abelian
group embeds in a product of metrizable abelian groups; this fails for
non-abelian groups.
:::

:::{prf:proposition} Hausdorff reflection
:label: prop-hausdorff-reflection

Let $G$ be a topological group, $N$ the closure of $\{e_G\}$, and
$q\colon G\to G/N$ the canonical projection. Then $N$ is a closed normal
subgroup carrying the indiscrete topology, $G/N$ is Hausdorff, every open
subset of $G$ is a union of cosets of $N$, so that the topology of $G$ is the
inverse image of that of $G/N$, and every continuous homomorphism from $G$ to
a Hausdorff group factors uniquely as $f_1\circ q$ with $f_1$ a continuous
homomorphism. The group
$G/N$ is also called the *Hausdorff group associated with* $G$. The group $G$ is connected if
and only if $G/N$ is,
and its underlying space is compact (respectively, locally compact) if and
only if that of $G/N$ is.
:::

:::{prf:example}
:label: ex-hausdorff-linear-topologies

The profinite topology of a group is Hausdorff if and only if the group is
residually finite ({prf:ref}`def-residually-finite`).
Countable Hausdorff groups are zero-dimensional and normal as topological
spaces, while uncountable Hausdorff groups need not be normal: the product
$\mathbb{Z}^{\aleph_1}$ of discrete groups is not.
:::

% history

Van Dantzig proved in 1932 that topological groups with a countable base are regular
{cite:p}`VanDantzig1932`. In 1934 Kolmogorov proved the regularity of all topological groups (§1,
p. 31 of {cite}`Kolmogorov1934`). Points are closed in the spaces of that paper, but the proof
does not use this. Weil showed in 1937 that every uniform space is completely regular, by an
extension of an unpublished argument of Pontrjagin for topological groups (notes to Section 8.1 of
{cite}`Engelking1989`; notes to Section 38, p. 317 of {cite}`Willard1970`). In the historical
comments of their book, Arhangel'skii and Tkachenko also attribute the regularity of all
topological groups to Kolmogorov, on the word of Pontrjagin, and their complete regularity
({prf:ref}`thm-groups-completely-regular`) to Pontrjagin's book ({cite}`Pontrjagin1939`; Sections
1.10 and 3.9 of {cite}`ArhangelskiiTkachenko2008`).

Metrics on groups that are invariant on both sides were studied by van Dantzig
{cite:p}`VanDantzig1932`. In 1936 Birkhoff and Kakutani showed that a Hausdorff group is
metrizable when it satisfies the first axiom of countability. Kakutani stated that the metric
can be taken to be invariant under translations on one side {cite:p}`Kakutani1936`; Birkhoff did
not mention the invariance of the metric constructed there from a chain of neighbourhoods
{cite:p}`Birkhoff1936`. Pseudonorms on groups are due to Markov, who used families of them in
1945 to describe the topologies of groups and to construct free topological groups
{cite:p}`Markoff1945`. In 1953 Kac determined the groups that embed in a product of metrizable
groups, as the abelian groups of {prf:ref}`rem-birkhoff-kakutani-pseudonorm` do
({cite}`Kac1953`; Theorem 3.4.22 of {cite}`ArhangelskiiTkachenko2008`). That the product of
uncountably many infinite cyclic groups in {prf:ref}`ex-hausdorff-linear-topologies` is not
normal was found by A. H. Stone in 1948 (Theorem 3 of {cite}`StoneAH1948`; Problem 1.7.A of
{cite}`ArhangelskiiTkachenko2008`).

The text follows the book of Außenhofer, Dikranjan, and Giordano Bruno
{cite:p}`AussenhoferDikranjanGiordanoBruno2022`, from which the construction of
{prf:ref}`lem-continuous-pseudonorm` is taken, and Chapter III of Bourbaki, where the Hausdorff
reflection is called the Hausdorff group associated with $G$ (Chapter III, §2, no. 6 of
{cite}`Bourbaki1989`).
