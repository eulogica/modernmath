(sec-measurable-fundamental-domains)=
# Invariant measures and fundamental domains

A measure on a space on which a group acts is invariant if every element of the group preserves it. Examples are Lebesgue measure on
$\mathbb{R}^n$ with the translations, and the Haar measure of a group with the multiplications from the left. If the group is countable,
there is often a measurable set that meets almost every orbit in exactly one point, such as the cube $[0,1)^n$ for the translations by
integer vectors. Such a set is a fundamental domain. Integrals over the whole space become sums of integrals over the fundamental domain,
and all fundamental domains have the same measure.

This page contains, as its main results, the formula for integrals as sums over the group
({prf:ref}`thm-integrals-over-translates-of-fundamental-domain`); the theorem that the integral of an invariant function does not
depend on the fundamental domain ({prf:ref}`thm-integrals-of-invariant-functions-over-fundamental-domains`); the theorem on the measure
on the space of orbits ({prf:ref}`thm-measure-on-orbit-space`); and the existence of fundamental domains for properly discontinuous
actions ({prf:ref}`thm-fundamental-domains-of-properly-discontinuous-actions`).

It also contains the rules for invariant measures ({prf:ref}`def-measure-invariant-under-action` and
{prf:ref}`prop-rules-for-measures-invariant-under-actions` and {prf:ref}`prop-invariant-measures-of-open-sets`); the almost stabiliser
of a set ({prf:ref}`def-almost-stabiliser` and {prf:ref}`prop-almost-stabiliser`); criteria for fundamental domains
({prf:ref}`def-measurable-fundamental-domain` and {prf:ref}`prop-fundamental-domain-criteria`); the covolume
({prf:ref}`def-covolume-of-action`), its estimates by packings and coverings ({prf:ref}`prop-packing-and-covering`), and its
behaviour for subgroups ({prf:ref}`prop-covolume-of-subgroup-action`); and examples
({prf:ref}`ex-fundamental-domains-of-translations` and {prf:ref}`ex-rotations-of-finite-order`, and
{prf:ref}`ex-actions-without-fundamental-domain`).

**Conventions.** On this page $G$ is a group with the neutral element $e$ that acts on a set $X$, and $\mathcal{A}$ is a
$\sigma$-algebra on $X$ such that the map $x\mapsto gx$ is measurable for every $g\in G$. We say that $G$ acts on $(X,\mathcal{A})$ by
measurable maps. Then $gA\in\mathcal{A}$ for $g\in G$ and $A\in\mathcal{A}$, since $gA$ is the preimage of $A$ under $x\mapsto g^{-1}x$.
The letter $\mu$ denotes a measure on $\mathcal{A}$, and also its completion, whose $\sigma$-algebra is $\mathcal{A}_\mu$. In sums and
products with the value $\infty$ we put $0\cdot\infty=0$. The letter $E$ denotes a Banach space over $\mathbb{R}$ or $\mathbb{C}$.

(sec-mfd-invariant-measures)=
## Invariant measures

:::{prf:definition} Measures invariant under a group action
:label: def-measure-invariant-under-action

Let $G$ act on $(X,\mathcal{A})$ by measurable maps. The measure $\mu$ is *invariant* under $G$ if $\mu(gA)=\mu(A)$ for all $g\in G$
and $A\in\mathcal{A}$. It is *quasi-invariant* under $G$ if $\mu(gA)=0$ for all $g\in G$ and all $A\in\mathcal{A}$ with $\mu(A)=0$.
:::

:::{prf:proposition} Rules for measures invariant under a group
:label: prop-rules-for-measures-invariant-under-actions

Let $G$ act on $(X,\mathcal{A})$ by measurable maps.

1. Let $g_{*}\mu$ be the image of $\mu$ under the map $x\mapsto gx$. The measure $\mu$ is invariant if and only if $g_{*}\mu=\mu$ for
   every $g\in G$. It is enough that $\mu(gA)=\mu(A)$ for all $A\in\mathcal{A}$ and all $g$ in a set that generates $G$.
1. Let $\mu$ be invariant, let $g\in G$, and let $f\colon X\to[0,\infty]$ be measurable or $f\colon X\to E$ integrable. Then
   $\int f(gx)\,d\mu(x)=\int f\,d\mu$.
1. Let $G$ also act on a measurable space $Y$ by measurable maps, and let $\varphi\colon X\to Y$ be a measurable map with
   $\varphi(gx)=g\varphi(x)$ for all $g\in G$ and $x\in X$. If $\mu$ is invariant, then $\varphi_{*}\mu$ is invariant.
1. Let $\mu$ be quasi-invariant, and let $g\in G$. If $A\in\mathcal{A}_\mu$, then $gA\in\mathcal{A}_\mu$. If $A,B\in\mathcal{A}_\mu$
   are equal almost everywhere, then so are $gA$ and $gB$. If $\mu$ is invariant, then $\mu(gA)=\mu(A)$ for every $A\in\mathcal{A}_\mu$.
1. Let $T\colon X\to X$ be a bijection such that $T$ and $T^{-1}$ are measurable, and let $\mathbb{Z}$ act by $(n,x)\mapsto T^nx$. The
   measure $\mu$ is invariant under $\mathbb{Z}$ if and only if $\mu(T^{-1}(A))=\mu(A)$ for every $A\in\mathcal{A}$.
:::

:::{prf:proof}
(1) We have $g_{*}\mu(A)=\mu(g^{-1}A)$ for $A\in\mathcal{A}$, which gives the first claim. The set of the elements $g$ with
$\mu(gA)=\mu(A)$ for every $A\in\mathcal{A}$ is a subgroup of $G$, which gives the second one.

(2) This is the rule for integrals with respect to the image measure $g_{*}\mu=\mu$.

(3) For $B\subseteq Y$ we have $\varphi^{-1}(gB)=g\varphi^{-1}(B)$, since $\varphi(x)\in gB$ means that $\varphi(g^{-1}x)\in B$. So
$\varphi_{*}\mu(gB)=\mu(g\varphi^{-1}(B))=\varphi_{*}\mu(B)$ for every measurable $B$.

(4) Let $B\subseteq A\subseteq C$ with $B,C\in\mathcal{A}$ and $\mu(C\setminus B)=0$. Then $gB\subseteq gA\subseteq gC$, and
$gC\setminus gB=g(C\setminus B)$ is a null set. So $gA\in\mathcal{A}_\mu$, and $\mu(gA)=\mu(gB)=\mu(B)=\mu(A)$ if $\mu$ is invariant. If
$A$ and $B$ are equal almost everywhere, then the symmetric difference of $gA$ and $gB$ is the image of the symmetric difference of $A$
and $B$ under $g$, and it is a null set.

(5) The element $-1$ generates the group $\mathbb{Z}$, and it acts by $T^{-1}$. So the claim follows from (1).
:::

:::{prf:proposition} Open sets and invariant measures
:label: prop-invariant-measures-of-open-sets

Let $G$ act on a topological space $X$ by homeomorphisms such that every orbit is dense, and let $\mu$ be an invariant Borel measure on
$X$.

1. If $\mu(K)>0$ for some compact Borel set $K\subseteq X$, then $\mu(U)>0$ for every nonempty open set $U\subseteq X$.
1. If $\mu(U)<\infty$ for some nonempty open set $U\subseteq X$, then $\mu$ is locally finite.
:::

:::{prf:proof}
Let $U\subseteq X$ be a nonempty open set. By {prf:ref}`prop-minimal-action` the open sets $gU$ with $g\in G$ cover $X$, and all of
them have the measure $\mu(U)$. This proves (2). A compact set $K$ is contained in $g_1U\cup\dots\cup g_mU$ for some $g_1,\dots,g_m\in G$.
Hence $\mu(K)\leq m\,\mu(U)$, and this proves (1).
:::

:::{prf:definition} Almost stabiliser of a set
:label: def-almost-stabiliser

Let $G$ act on $(X,\mathcal{A})$ by measurable maps, let $\mu$ be quasi-invariant, and let $A\in\mathcal{A}_\mu$. The *almost
stabiliser* of $A$ is the set $G_A$ of the elements $g\in G$ such that $gA=A$ almost everywhere. The set $A$ is *almost invariant*
under $G$ if $G_A=G$.
:::

:::{prf:proposition} Rules for almost stabilisers
:label: prop-almost-stabiliser

Let $G$ act on $(X,\mathcal{A})$ by measurable maps, let $\mu$ be quasi-invariant, and let $A\in\mathcal{A}_\mu$.

1. The almost stabiliser of $A$ is a subgroup of $G$. It contains every $g\in G$ with $gA=A$. If $A=B$ almost everywhere, then $A$ and
   $B$ have the same almost stabiliser.
1. If $\mu(A)=0$ or $\mu(X\setminus A)=0$, then $A$ is almost invariant under $G$.
1. Let $G$ be countable, and let $A$ be almost invariant under $G$. Then there is a set $B\in\mathcal{A}$ with $gB=B$ for every
   $g\in G$ that is equal to $A$ almost everywhere.
:::

:::{prf:proof}
By {prf:ref}`prop-rules-for-measures-invariant-under-actions` the maps $A\mapsto gA$ respect equality almost everywhere. If $gA=A$
and $hA=A$ almost everywhere, then $ghA=gA=A$ and $g^{-1}A=g^{-1}gA=A$ almost everywhere. This proves (1), and (2) is clear, since
$\emptyset$ and $X$ are invariant. For (3) let $A'\in\mathcal{A}$ be equal to $A$ almost everywhere, and let $B=\bigcap_{g\in G}gA'$. Then
$B\in\mathcal{A}$ and $gB=B$ for every $g\in G$. Each of the countably many sets $gA'$ is equal to $A$ almost everywhere, and so is $B$.
:::

(sec-mfd-fundamental-domains)=
## Fundamental domains

:::{prf:definition} Measurable fundamental domains
:label: def-measurable-fundamental-domain

Let $G$ be countable and act on $(X,\mathcal{A})$ by measurable maps, and let $\mu$ be quasi-invariant. A set $F\in\mathcal{A}_\mu$ is a
*fundamental domain* of $G$ for $\mu$ if

1. almost every point of $X$ belongs to $gF$ for some $g\in G$;
1. $\mu(gF\cap hF)=0$ for all $g,h\in G$ with $g\neq h$.

A set $F\in\mathcal{A}$ is a *strict fundamental domain* of $G$ if for every $x\in X$ there is exactly one $g\in G$ with $gx\in F$.
This means that the sets $gF$ with $g\in G$ are pairwise disjoint and that their union is $X$.
:::

:::{prf:proposition} Criteria for fundamental domains
:label: prop-fundamental-domain-criteria

Let $G$ be countable and act on $(X,\mathcal{A})$ by measurable maps, let $\mu$ be quasi-invariant, and let $F\in\mathcal{A}_\mu$.

1. If $F$ is a strict fundamental domain, then $F$ is a fundamental domain for $\mu$.
1. If $\mu(gF\cap F)=0$ for every $g\neq e$, then $\mu(gF\cap hF)=0$ for all $g\neq h$.
1. Let $\mu$ be finite, let $\mu(gF\cap F)=0$ for every $g\neq e$, and let $\sum_{g\in G}\mu(gF)\geq\mu(X)$. Then $F$ is a fundamental
   domain for $\mu$.
1. Let $F$ be a fundamental domain for $\mu$. Then there is a set $F'\in\mathcal{A}$ with $F'\subseteq F$ and $\mu(F\setminus F')=0$
   such that the sets $gF'$ with $g\in G$ are pairwise disjoint. The set $F'$ is a fundamental domain for $\mu$.
1. If $F$ is a fundamental domain for $\mu$, then so is $hF$ for every $h\in G$, and $F$ is a fundamental domain for every
   quasi-invariant measure $\nu$ on $\mathcal{A}$ with $\nu\ll\mu$.
1. Let $G$ also act on a measurable space $Y$ by measurable maps, let $\nu$ be a quasi-invariant measure on $Y$, and let
   $\varphi\colon Y\to X$ be a quasi-measure-preserving map with $\varphi(gy)=g\varphi(y)$ for all $g\in G$ and $y\in Y$. If $F$ is a
   fundamental domain for $\mu$, then $\varphi^{-1}(F)$ is a fundamental domain for $\nu$.
:::

:::{prf:proof}
(1) This is clear from the definition.

(2) We have $gF\cap hF=g(F\cap g^{-1}hF)$, and $\mu$ is quasi-invariant.

(3) By (2) the sets $gF$ are almost disjoint. So the measure of their union is $\sum_g\mu(gF)\geq\mu(X)$. Since $\mu(X)<\infty$, the
complement of the union is a null set.

(4) There is a set $B\in\mathcal{A}$ with $B\subseteq F$ and $\mu(F\setminus B)=0$. Let $F'=B\setminus\bigcup_{g\neq e}gB$. Then
$F'\in\mathcal{A}$, and $\mu(B\setminus F')\leq\sum_{g\neq e}\mu(B\cap gB)=0$. Suppose that $x\in gF'\cap hF'$ with $g\neq h$. The point
$y=h^{-1}x$ belongs to $F'$, and $g^{-1}x$ belongs to $B$. So $y=(h^{-1}g)(g^{-1}x)$ belongs to $h^{-1}gB$ with $h^{-1}g\neq e$, which
contradicts $y\in F'$. The sets $gF$ and $gF'$ are equal almost everywhere for every $g\in G$, and $G$ is countable. So the union of the
sets $gF'$ contains almost every point of $X$.

(5) The sets $g(hF)=(gh)F$ are the sets $gF$ in another order. Null sets of $\mu$ are null sets of $\nu$, and
$\mathcal{A}_\mu\subseteq\mathcal{A}_\nu$ for the same reason.

(6) We have $g\varphi^{-1}(F)=\varphi^{-1}(gF)$, and the preimages of null sets of $\mu$ are null sets of $\nu$.
:::

:::{prf:theorem} Fundamental domains of properly discontinuous actions
:label: thm-fundamental-domains-of-properly-discontinuous-actions

Let $X$ be a topological space with a countable base, let the countable group $G$ act on $X$ by homeomorphisms, and let $X_0$ be the set
of the points of $X$ that have an open neighbourhood $U$ with $gU\cap U=\emptyset$ for every $g\neq e$.

1. The set $X_0$ is open, and $gX_0=X_0$ for every $g\in G$. There is a Borel set $F\subseteq X_0$ that is a strict fundamental domain
   for the action of $G$ on $X_0$.
1. Let $\mu$ be a quasi-invariant Borel measure on $X$ with $\mu(X\setminus X_0)=0$. Then $F$ is a fundamental domain of $G$ for $\mu$.
1. If $X$ is a locally compact Hausdorff space and the action is properly discontinuous, then $X_0$ is the set of the points $x\in X$
   such that $gx\neq x$ for every $g\neq e$.
:::

:::{prf:proof}
(1) If $U$ is as in the definition of $X_0$, then $U\subseteq X_0$. For $h\in G$ we have $g(hU)\cap hU=h(h^{-1}ghU\cap U)$, and this set
is empty if $g\neq e$. So $X_0$ is open and invariant. Since $X$ has a countable base, there are open sets $U_1,U_2,\dots$ with the union
$X_0$ such that $gU_n\cap U_n=\emptyset$ for every $n$ and every $g\neq e$. Let

$$
F=\bigcup_{n\geq1}\Big(U_n\setminus\bigcup_{m<n}\bigcup_{g\in G}gU_m\Big).
$$

This is a Borel set. Let $x\in X_0$, and let $n$ be the least number such that the orbit of $x$ meets $U_n$. If $gx\in U_n$, then
$gx\notin hU_m$ for $m<n$ and $h\in G$. So $gx\in F$. Suppose that $gx\in F$ and $hx\in F$. Each of these two points belongs to
$U_k\setminus\bigcup_{m<k}\bigcup_{g'}g'U_m$ for some $k$, and then $k$ is the least number such that the orbit of $x$ meets $U_k$, that
is, $k=n$. So $gx$ and $hx=(hg^{-1})gx$ belong to $U_n$, and hence $hg^{-1}=e$.

(2) The sets $gF$ with $g\in G$ are pairwise disjoint, and their union is $X_0$.

(3) If $x\in X_0$ and $g\neq e$, then $gx\neq x$. Conversely, let $gx\neq x$ for every $g\neq e$, and let $K$ be a compact neighbourhood
of $x$. The set $S$ of the elements $g\neq e$ with $gK\cap K\neq\emptyset$ is finite. For $g\in S$ there are disjoint open sets $V_g$ and
$W_g$ with $x\in V_g$ and $gx\in W_g$. Let $U$ be the intersection of the interior of $K$ and the finitely many sets $V_g\cap g^{-1}W_g$
with $g\in S$. This is an open neighbourhood of $x$. If $g\in S$, then $gU\subseteq W_g$ and $U\subseteq V_g$ are disjoint. If $g\neq e$
and $g\notin S$, then $gU\cap U\subseteq gK\cap K=\emptyset$.
:::

(sec-mfd-integrals)=
## Integrals over fundamental domains

:::{prf:theorem} Integrals as sums over a countable group
:label: thm-integrals-over-translates-of-fundamental-domain

Let $G$ be countable and act on $(X,\mathcal{A})$ by measurable maps, let $\mu$ be invariant, and let $F$ be a fundamental domain of $G$
for $\mu$.

1. If $f\colon X\to[0,\infty]$ is measurable, then

   $$
   \int_Xf\,d\mu=\sum_{g\in G}\int_Ff(gx)\,d\mu(x)=\int_F\sum_{g\in G}f(gx)\,d\mu(x) .
   $$

1. If $f\colon X\to E$ is integrable, then $\sum_{g\in G}f(gx)$ converges absolutely for almost every $x\in F$, and the formula in (1)
   holds, with an absolutely convergent series of integrals.
1. $\mu(A)=\sum_{g\in G}\mu(gA\cap F)$ for every $A\in\mathcal{A}_\mu$. In particular $\mu(F)>0$ if $\mu\neq0$.
1. Let $A\in\mathcal{A}_\mu$ be almost invariant under $G$. If $\mu(A\cap F)=0$, then $\mu(A)=0$. If $G$ is finite, then
   $\mu(A)=|G|\,\mu(A\cap F)$.
:::

:::{prf:proof}
(1) For almost every $x\in X$ there is exactly one $g\in G$ with $x\in gF$. So $\sum_g1_{gF}=1$ almost everywhere, and by the monotone
convergence theorem

$$
\int_Xf\,d\mu=\sum_{g\in G}\int_X1_F(g^{-1}x)f(x)\,d\mu(x)=\sum_{g\in G}\int_X1_F(x)f(gx)\,d\mu(x) .
$$

In the last step we replaced $x$ by $gx$, which is allowed, since $\mu$ is invariant. A second application of the monotone convergence
theorem gives the second equation.

(2) By (1) for the function $\|f\|$ we have $\int_F\sum_g\|f(gx)\|\,d\mu(x)=\int_X\|f\|\,d\mu<\infty$. So the series converges absolutely
for almost every $x\in F$, and it can be integrated term by term. The same computation as in (1) gives the formula.

(3) We apply (1) to $f=1_A$, for which $\int_F1_A(gx)\,d\mu(x)=\mu(F\cap g^{-1}A)$. If $\mu(F)=0$, it follows that $\mu(X)=0$.

(4) In this case $\mu(gA\cap F)=\mu(A\cap F)$ for every $g\in G$, and the claims follow from (3).
:::

:::{prf:theorem} Independence of the choice of the fundamental domain
:label: thm-integrals-of-invariant-functions-over-fundamental-domains

Let $G$ be countable and act on $(X,\mathcal{A})$ by measurable maps, let $\mu$ be invariant, and let $F$ and $F'$ be fundamental domains
of $G$ for $\mu$.

1. Let $f\colon X\to[0,\infty]$ be measurable, and let $f(gx)=f(x)$ for every $g\in G$ and almost every $x\in X$. Then
   $\int_Ff\,d\mu=\int_{F'}f\,d\mu$. If $c\in[0,\infty]$ and $f\leq c$ almost everywhere on $F$, then $f\leq c$ almost everywhere on $X$.
1. Let $f\colon X\to E$ be strongly measurable, and let $f(gx)=f(x)$ for every $g\in G$ and almost every $x\in X$. The function $f$ is
   integrable over $F$ if and only if it is integrable over $F'$. In this case $\int_Ff\,d\mu=\int_{F'}f\,d\mu$.
1. If $A\in\mathcal{A}_\mu$ is almost invariant under $G$, then $\mu(A\cap F)=\mu(A\cap F')$. In particular $\mu(F)=\mu(F')$.
:::

:::{prf:proof}
We may assume that $F$ and $F'$ belong to $\mathcal{A}$, because of {prf:ref}`prop-fundamental-domain-criteria`(4).

(1) We apply {prf:ref}`thm-integrals-over-translates-of-fundamental-domain`(1) to the function $1_Ff$ and the fundamental domain $F'$.
Since $f(gx)=f(x)$ and $\sum_g1_F(gx)=1$ for almost every $x$, we obtain

$$
\begin{gathered}
\int_Ff\,d\mu=\int_{F'}\sum_{g\in G}1_F(gx)f(gx)\,d\mu(x)\\
{}=\int_{F'}f(x)\sum_{g\in G}1_F(gx)\,d\mu(x)=\int_{F'}f\,d\mu .
\end{gathered}
$$

The set $A=\{x:f(x)>c\}$ is almost invariant under $G$. If $\mu(A\cap F)=0$, then $\mu(A)=0$ by
{prf:ref}`thm-integrals-over-translates-of-fundamental-domain`(4).

(2) The first claim follows from (1) for the function $\|f\|$. The second one follows by the same computation from
{prf:ref}`thm-integrals-over-translates-of-fundamental-domain`(2).

(3) This is (1) for $f=1_A$.
:::

:::{prf:definition} Covolume of a group action
:label: def-covolume-of-action

Let $G$ be countable and act on $(X,\mathcal{A})$ by measurable maps, and let $\mu$ be an invariant measure for which $G$ has a
fundamental domain $F$. The *covolume* of $G$ for $\mu$ is the number $\operatorname{covol}_\mu(G)=\mu(F)\in[0,\infty]$, which does
not depend on the choice of $F$ by {prf:ref}`thm-integrals-of-invariant-functions-over-fundamental-domains`.
:::

:::{prf:proposition} Packings, coverings, and multiple points
:label: prop-packing-and-covering

Let $G$ be countable and act on $(X,\mathcal{A})$ by measurable maps, let $\mu$ be an invariant measure for which $G$ has a fundamental
domain, and let $A\in\mathcal{A}_\mu$.

1. If $\mu(gA\cap hA)=0$ for all $g\neq h$, then $\mu(A)\leq\operatorname{covol}_\mu(G)$.
1. If almost every point of $X$ belongs to $gA$ for some $g\in G$, then $\mu(A)\geq\operatorname{covol}_\mu(G)$.
1. Let $m\geq1$ be an integer. If $\mu(A)>m\operatorname{covol}_\mu(G)$, then there are a point $x\in X$ and $m+1$ different elements
   $g_0,\dots,g_m$ of $G$ with $g_ix\in A$ for $i=0,\dots,m$.
:::

:::{prf:proof}
Let $F$ be a fundamental domain, and let $N(x)\in\{0,1,2,\dots,\infty\}$ be the number of the elements $g\in G$ with $gx\in A$. By
{prf:ref}`thm-integrals-over-translates-of-fundamental-domain`(1) for $f=1_A$ we have $\int_FN\,d\mu=\mu(A)$. In (1) we have $N\leq1$
almost everywhere, since a point $x$ with $gx\in A$ and $hx\in A$ belongs to $g^{-1}A\cap h^{-1}A$. In (2) we have $N\geq1$ almost
everywhere. In (3) the integral of $N$ over $F$ is larger than $m\,\mu(F)$. So $N(x)>m$ for some $x\in F$.
:::

:::{prf:theorem} The measure on the space of orbits
:label: thm-measure-on-orbit-space

Let $G$ be countable and act on $(X,\mathcal{A})$ by measurable maps, and let $\mu$ be an invariant measure for which $G$ has a
fundamental domain $F$. Let $X/G$ be the set of the orbits $Gx$, let $\pi\colon X\to X/G$ be the map $x\mapsto Gx$, and let $X/G$ carry
the $\sigma$-algebra of the sets $C$ with $\pi^{-1}(C)\in\mathcal{A}$.

1. The formula $\bar\mu(C)=\mu(\pi^{-1}(C)\cap F)$ defines a measure on $X/G$. It does not depend on $F$, and
   $\bar\mu(X/G)=\operatorname{covol}_\mu(G)$.
1. Let $f\colon X\to[0,\infty]$ be measurable. Then the function $Gx\mapsto\sum_{g\in G}f(gx)$ on $X/G$ is measurable, and

   $$
   \int_Xf\,d\mu=\int_{X/G}\sum_{g\in G}f(gx)\,d\bar\mu(Gx) .
   $$

   The measure $\bar\mu$ is the only measure on $X/G$ for which this formula holds for every $f$.
1. If $f\colon X\to E$ is integrable, then $\sum_{g\in G}f(gx)$ converges absolutely for almost every orbit $Gx$, and the formula in
   (2) holds.
1. If $\mu$ is $\sigma$-finite, then $\bar\mu$ is $\sigma$-finite.
:::

:::{prf:proof}
(1) The measure $\bar\mu$ is the image of the restriction of $\mu$ to $F$ under $\pi$. It does not depend on $F$ by
{prf:ref}`thm-integrals-of-invariant-functions-over-fundamental-domains`(3), since the sets $\pi^{-1}(C)$ are invariant.

(2) The function $x\mapsto\sum_gf(gx)$ on $X$ is measurable and constant on every orbit. So it is $\bar f\circ\pi$ for a measurable
function $\bar f\colon X/G\to[0,\infty]$, and $\int\bar f\,d\bar\mu=\int_F\bar f\circ\pi\,d\mu=\int_Xf\,d\mu$ by
{prf:ref}`thm-integrals-over-translates-of-fundamental-domain`(1). Let $\nu$ be another measure on $X/G$ for which the formula holds.
We may assume that $F\in\mathcal{A}$. The set $N$ of the points $x\in X$ with $\sum_g1_F(gx)\neq1$ is an invariant null set of $\mu$ in
$\mathcal{A}$. The formula for $f=1_N$ and $\nu$ shows that $0=\int\sum_g1_N(gx)\,d\nu(Gx)\geq\nu(\pi(N))$. Let $C\subseteq X/G$ be
measurable, and let $f$ be the indicator function of $\pi^{-1}(C)\cap F$. Outside $N$ we have $\sum_gf(gx)=1_C(Gx)$. Hence
$\nu(C)=\int f\,d\mu=\bar\mu(C)$.

(3) This follows in the same way from {prf:ref}`thm-integrals-over-translates-of-fundamental-domain`(2).

(4) There is an integrable function $w\colon X\to(0,\infty)$. By (2) the function $\bar w(Gx)=\sum_gw(gx)$ has the finite integral
$\int w\,d\mu$ for $\bar\mu$. So the sets $\{\bar w\geq\frac1n\}$ with $n\in\mathbb{N}$ have finite measure, and they cover $X/G$, since
$\bar w>0$.
:::

:::{prf:proposition} Covolume and index
:label: prop-covolume-of-subgroup-action

Let $G$ be countable and act on $(X,\mathcal{A})$ by measurable maps, let $\mu$ be quasi-invariant, and let $F$ be a fundamental domain of
$G$ for $\mu$. Let $H$ be a subgroup of $G$, and let $T\subseteq G$ contain exactly one element of every coset $Hg$ with $g\in G$. Then
$F_H=\bigcup_{t\in T}tF$ is a fundamental domain of $H$ for $\mu$. If $\mu$ is invariant, then
$\operatorname{covol}_\mu(H)=[G:H]\operatorname{covol}_\mu(G)$.
:::

:::{prf:proof}
Every $g\in G$ is $ht$ for exactly one $h\in H$ and one $t\in T$. So the sets $hF_H$ with $h\in H$ are unions of the sets $gF$ over
disjoint parts of $G$, whose union is $G$. This gives the first claim. The sets $tF$ are almost disjoint, and if $\mu$ is invariant, all
of them have the measure $\mu(F)$. Their number is $[G:H]$.
:::

(sec-mfd-examples)=
## Examples

:::{prf:example} Translations by a lattice
:label: ex-fundamental-domains-of-translations

Let $b_1,\dots,b_n$ be a basis of the vector space $\mathbb{R}^n$. The lattice $\Lambda=\mathbb{Z}b_1+\dots+\mathbb{Z}b_n$ acts on
$\mathbb{R}^n$ by translations, and Lebesgue measure $\lambda$ is invariant. The parallelepiped

$$
P=\{t_1b_1+\dots+t_nb_n:0\leq t_i<1\text{ for }i=1,\dots,n\}
$$

is a strict fundamental domain, and $\operatorname{covol}_\lambda(\Lambda)=\lambda(P)=|\det(b_1,\dots,b_n)|$ is the covolume of $\Lambda$
in the sense of {prf:ref}`def-canonical-embedding`.
:::

:::{prf:proof}
For a real number $t$ there is exactly one integer $k$ with $0\leq t+k<1$. So for every $x\in\mathbb{R}^n$ there is exactly one
$v\in\Lambda$ with $x+v\in P$. The set $P$ is the image of $[0,1)^n$ under the linear map with the matrix $(b_1,\dots,b_n)$.
:::

:::{prf:example} Rotations of finite order
:label: ex-rotations-of-finite-order

Let $\lambda$ be the measure on $\mathbb{R}/\mathbb{Z}$ that is the image of Lebesgue measure on $[0,1)$, let $u\in\mathbb{R}/\mathbb{Z}$
be an element of finite order $n$, and let $I$ be the image of an interval $[a,a+\frac1n)$ with $a\in\mathbb{R}$. The group $U$ that $u$
generates acts on $\mathbb{R}/\mathbb{Z}$ by translations, and $I$ is a strict fundamental domain of $U$. If
$A\subseteq\mathbb{R}/\mathbb{Z}$ is a measurable set with $u+A=A$ almost everywhere, then $\lambda(A)=n\,\lambda(A\cap I)$.
:::

:::{prf:proof}
The elements $v\in\mathbb{R}/\mathbb{Z}$ with $nv=0$ are the images of $0,\frac1n,\dots,\frac{n-1}n$. So $U$ is the group of these
elements, and for every $x\in\mathbb{R}/\mathbb{Z}$ there is exactly one $v\in U$ with $x+v\in I$. If $u+A=A$ almost everywhere, then $A$
is almost invariant under $U$, by {prf:ref}`prop-almost-stabiliser`. The last claim is
{prf:ref}`thm-integrals-over-translates-of-fundamental-domain`(4).
:::

:::{prf:example} Actions without a fundamental domain
:label: ex-actions-without-fundamental-domain

1. Let $\alpha$ be an irrational number, and let $\mathbb{Z}$ act on $\mathbb{R}/\mathbb{Z}$ by $(k,x)\mapsto x+k\alpha$. This action
   has no fundamental domain for the measure $\lambda$ of {prf:ref}`ex-rotations-of-finite-order`.
1. More generally, let $G$ be an infinite countable group that acts on $(X,\mathcal{A})$ by measurable maps, and let $\mu$ be an
   invariant measure with $0<\mu(X)<\infty$. Then $G$ has no fundamental domain for $\mu$.
1. Let the group $\{1,-1\}$ act on $\mathbb{R}$ by multiplication. The set $[0,\infty)$ is a fundamental domain for Lebesgue measure,
   but there is no strict fundamental domain, since $0$ is a fixed point.
:::

:::{prf:proof}
If $F$ is a fundamental domain in (2), then $\mu(X)=\sum_{g\in G}\mu(F)$ by
{prf:ref}`thm-integrals-over-translates-of-fundamental-domain`(3) for $A=X$. This sum is $0$ or $\infty$. The first example is a
special case, and the third one is clear.
:::

% history
Siegel's paper of 1943 contains the general theory for a discrete subgroup $H$ of a topological group $G$ with a countable base. A
*fundamental set* is there a Borel set whose images under $H$ are pairwise disjoint and cover $G$ (p. 674 of {cite}`Siegel1943`). Siegel
proved that such a set exists (Lemma 2, p. 678 of {cite}`Siegel1943`), and the construction in the proof of
{prf:ref}`thm-fundamental-domains-of-properly-discontinuous-actions` is the same. The paper also shows that two fundamental sets can be
divided into countably many pieces that are images of each other under $H$ (Lemma 3, p. 678 of {cite}`Siegel1943`). It deduces that they have
the same volume, and it defines the volume of a set of cosets by means of a fundamental set (p. 680 of {cite}`Siegel1943`). According to
Siegel, Minkowski had obtained a fundamental set of finite volume for the group of the integral matrices of determinant $1$ or $-1$ from
the reduction of quadratic forms (p. 675 of {cite}`Siegel1943`).

The third item of {prf:ref}`prop-packing-and-covering` goes back to a theorem of Blichfeldt on lattice points in $\mathbb{R}^n$. It
says that a bounded open set of volume $V$ has a translate that contains more than $V/W$ lattice points, where $W$ is the volume of a
fundamental parallelepiped, and where points as near as one likes to the boundary of the translate are also counted (Theorem I,
p. 228 of {cite}`Blichfeldt1914`). Cassels states the result with a number $m$, and discusses the history (Theorem I, p. 69, and the footnote
on p. 71 of {cite}`Cassels1997`). The formulation for a subgroup of a locally compact group, with $m=1$, is in the textbook of Einsiedler and Ward
(Lemma 10.51, pp. 386–387 of {cite}`EinsiedlerWard2017`). The appendix on homogeneous spaces in the book of Bekka, de la Harpe, and Valette
treats fundamental domains together with invariant measures on quotients (Appendix B, pp. 324–335 of {cite}`BekkaHarpeValette2008`).

In Fremlin's treatise the invariant measures, the formula for the integral of $x\mapsto f(gx)$, and the case that every orbit is dense are
stated for arbitrary group actions (441A, 441J, and 441X(c) of {cite}`Fremlin2003Vol4`). The text follows Mathlib in the definition of a
fundamental domain up to null sets for an arbitrary action of a countable group.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory/Group`: the files
`Defs.lean` (by Floris van Doorn and Yury Kudryashov), `Action.lean` and `AEStabilizer.lean` (by Yury
Kudryashov), `FundamentalDomain.lean` (by Yury Kudryashov, Alex Kontorovich, and Heather Macbeth), `Integral.lean` (by
Floris van Doorn), and `AddCircle.lean` (by Oliver Nash). Some of them point to Tau Ceti, to the directory
`TauCeti/MeasureTheory/Group`: the files `FundamentalDomain.lean` (by Chris Birkbeck),
`ProperlyDiscontinuous.lean`, `CountableAction.lean`, and `GeometryOfNumbers.lean` (by the contributors of
Tau Ceti). In Mathlib the group need not be countable in the definition of a fundamental domain, and most of the theorems assume that it
is.
