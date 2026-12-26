(sec-operator-image-topology)=
# Topology of operator images

An operator image is the range of an injective continuous linear map between separable Fréchet
spaces, with the topology inherited from the target. This page studies operator images with the
tools of infinite-dimensional topology: $Z$-sets, strong universality, and absorbing spaces. A
noncomplete operator image is a countable union of $Z$-sets, is strongly universal for the
$\sigma$-compact spaces, and is not countable dense homogeneous; when it belongs to, and is
universal for, one of the absolute Borel classes, it is determined up to homeomorphism by that
class ([](#sec-toi-smallness)). For every countable ordinal $\alpha$, some operator image of
$\ell^1$ is an absorbing space for the absolute class $\boldsymbol\Sigma^0_{1+\alpha+1}$, while
its images of balls are universal for $\boldsymbol\Pi^0_{1+\alpha}$
([](#sec-toi-bv-universality)). The range of a compact operator from a Banach space is
homeomorphic to the range of a nuclear operator with the same domain into any
infinite-dimensional separable Banach space ([](#sec-toi-nuclear)). At the limit levels,
universal additive images also have domains with separable dual
([](#sec-toi-limit-universality)). Square-stable operator images are homeomorphic to pre-Hilbert
spaces, and universal additive operator images are unique together with their ambient Banach
spaces ([](#sec-toi-prehilbert)); ranges of Banach spaces in $\mathbb R^{\mathbb N}$ are covered
by compact Haar-meagre sets, and finite-dimensional subspaces avoiding a nonclosed range extend
to infinite-dimensional ones ([](#sec-toi-avoidance)). Two operator images of complexity class
$\mathrm D(\boldsymbol\Pi^0_3)$ have terminal pairs that are not homeomorphic, and an operator
image of the space of entire functions of complexity class $\boldsymbol\Pi^0_4$ is strongly
universal for the zero-dimensional spaces of that class ([](#sec-toi-terminal)). The Borel
classes of operator images in their targets, and the topologies they carry as Fréchet subspaces,
are treated in [](#sec-operator-ranges).

#### Conventions.

The scalars are $\mathbb K=\mathbb R$ or $\mathbb C$. Fréchet spaces are separable unless stated
otherwise. An *operator* is a continuous linear map; an operator between Fréchet spaces is
*compact* if it maps some neighbourhood of $0$ to a relatively compact set. $B_E$ is the closed
unit ball of a normed space $E$. A countable product of copies of $\mathbb K$ carries the
product topology, which makes it a Fréchet space. The Hilbert cube is $Q=[-1,1]^{\mathbb N}$,
homeomorphic to $[0,1]^{\mathbb N}$; its *radial interior* is $\Sigma=\{x\in Q:\sup_n|x_n|<1\}$,
a $\sigma$-compact space. Ordinal addition is used throughout, so that $1+\alpha=\alpha$ for
$\alpha\geq\omega$. The classes $\boldsymbol\Pi^0_{1+\alpha}$ and
$\boldsymbol\Sigma^0_{1+\alpha}$ are elsewhere denoted by $\mathcal M_\alpha$ and
$\mathcal A_\alpha$.

:::{prf:definition} Operator images
:label: def-toi-operator-image

Let $Y$ be a separable Fréchet space. An *operator image* in $Y$ is a
linear subspace $N=TX$ of $Y$, where $T\colon X\to Y$ is an injective operator
from a separable Fréchet space $X$, endowed with the topology inherited from
$Y$. Injectivity is no restriction: the range of an operator $T\colon X\to Y$ is
the range of the injective operator that $T$ induces on $X/\ker T$. Thus the
operator images in $Y$ are its Fréchet subspaces
({prf:ref}`def-cc-frechet-banach`), with the topology inherited from $Y$ in
place of the topology transported from $X$. An operator image is
*noncomplete* if it is not complete in the uniformity inherited from $Y$,
that is, if it is not closed in $Y$. A finite-dimensional operator image is
closed, so a noncomplete operator image is infinite-dimensional, and so is the
domain of every operator that has it as its range.
:::

(sec-toi-absolute)=
## Absolute Borel classes

For a metrizable space $Y$ and $1\leq\theta<\omega_1$ we use the classes
$\boldsymbol\Sigma^0_\theta(Y)$ and $\boldsymbol\Pi^0_\theta(Y)$
({prf:ref}`def-borel-hierarchy`) and the class
$\mathrm D(\boldsymbol\Pi^0_\theta)(Y)$ of differences of two sets of
$\boldsymbol\Pi^0_\theta(Y)$ ({prf:ref}`def-cc-complexity-class`). For a
subspace $S$ of $Y$, the sets of $\boldsymbol\Sigma^0_\theta(S)$ and
$\boldsymbol\Pi^0_\theta(S)$ are the traces on $S$ of the sets of
$\boldsymbol\Sigma^0_\theta(Y)$ and $\boldsymbol\Pi^0_\theta(Y)$, respectively. Whether a subspace of a Polish space belongs to one of
these classes depends, above the lowest levels, only on its topology.

:::{prf:lemma} Absoluteness
:label: lem-toi-absolute

Let $Y$ and $Y'$ be Polish spaces, let $Z\subseteq Y$ and $Z'\subseteq Y'$, and let
$h\colon Z\to Z'$ be a homeomorphism. Let $2\leq\theta<\omega_1$. If
$Z\in\boldsymbol\Pi^0_\theta(Y)$, then $Z'\in\boldsymbol\Pi^0_\theta(Y')$; if
$Z\in\mathrm D(\boldsymbol\Pi^0_\theta)(Y)$, then
$Z'\in\mathrm D(\boldsymbol\Pi^0_\theta)(Y')$; and if $\theta\geq3$ and
$Z\in\boldsymbol\Sigma^0_\theta(Y)$, then $Z'\in\boldsymbol\Sigma^0_\theta(Y')$.
:::

:::{prf:proof}
Let first $G'\in\boldsymbol\Pi^0_2(Y')$. We claim that
$\boldsymbol\Pi^0_\theta(G')\subseteq\boldsymbol\Pi^0_\theta(Y')$ and
$\mathrm D(\boldsymbol\Pi^0_\theta)(G')\subseteq\mathrm D(\boldsymbol\Pi^0_\theta)(Y')$ for
$\theta\geq2$, and
$\boldsymbol\Sigma^0_\theta(G')\subseteq\boldsymbol\Sigma^0_\theta(Y')$ for $\theta\geq3$.
If $B\in\boldsymbol\Pi^0_\theta(G')$, then $B=G'\cap A$ with
$A\in\boldsymbol\Pi^0_\theta(Y')$; since
$G'\in\boldsymbol\Pi^0_2(Y')\subseteq\boldsymbol\Pi^0_\theta(Y')$
({prf:ref}`prop-hierarchy-inclusions`) and $\boldsymbol\Pi^0_\theta(Y')$ is
closed under finite intersections ({prf:ref}`prop-hierarchy-closure`),
$B\in\boldsymbol\Pi^0_\theta(Y')$. A difference of two sets of
$\boldsymbol\Pi^0_\theta(G')$ is therefore a difference of two sets of
$\boldsymbol\Pi^0_\theta(Y')$. If $B\in\boldsymbol\Sigma^0_\theta(G')$ with
$\theta\geq3$, then $B=\bigcup_nB_n$ with $B_n\in\boldsymbol\Pi^0_{\eta_n}(G')$ and
$\eta_n<\theta$. Each $B_n$ belongs to
$\boldsymbol\Pi^0_{\max(\eta_n,2)}(G')$, hence to
$\boldsymbol\Pi^0_{\max(\eta_n,2)}(Y')$ by the first claim, and
$\max(\eta_n,2)<\theta$; so $B\in\boldsymbol\Sigma^0_\theta(Y')$.

By Lavrentiev's theorem, $h$ extends to a
homeomorphism $\tilde h\colon G\to G'$ between $G_\delta$ subsets $G\supseteq Z$
of $Y$ and $G'\supseteq Z'$ of $Y'$. If $Z$ belongs to one of the classes
$\boldsymbol\Pi^0_\theta(Y)$, $\mathrm D(\boldsymbol\Pi^0_\theta)(Y)$, and
$\boldsymbol\Sigma^0_\theta(Y)$, then $Z=Z\cap G$ belongs to the same class
relative to $G$, by taking traces. The homeomorphism $\tilde h$ carries the
classes of $G$ onto those of $G'$, so $Z'=\tilde h(Z)$ belongs to the same class
relative to $G'$, and then relative to $Y'$ by the claim, under the stated
restrictions on $\theta$.
:::

:::{prf:definition} Absolute Borel classes
:label: def-toi-absolute-class

Let $\Gamma$ be one of the classes $\boldsymbol\Pi^0_{1+\alpha}$ and
$\mathrm D(\boldsymbol\Pi^0_{1+\alpha})$ with $1\leq\alpha<\omega_1$, or
$\boldsymbol\Sigma^0_{1+\alpha}$ with $2\leq\alpha<\omega_1$. A separable
metrizable space $Z$ belongs to the *absolute class* $\Gamma$ if
$Z\in\Gamma(Y)$ for some Polish space $Y$ containing $Z$ as a subspace. By
{prf:ref}`lem-toi-absolute`, every homeomorphic copy $Z'$ of $Z$ in a Polish space
$Y'$ then satisfies $Z'\in\Gamma(Y')$. Moreover, the *absolute class*
$\boldsymbol\Pi^0_1$ consists of the compact metrizable spaces, and the
*absolute class* $\boldsymbol\Sigma^0_2$ of the separable $\sigma$-compact
metrizable spaces; these two classes are not described by the relative classes,
since every Polish space is closed in itself. A space of the absolute class
$\boldsymbol\Sigma^0_2$ belongs to $\boldsymbol\Sigma^0_2(Y)$ for every metrizable
space $Y$ containing it.

Elsewhere a space is said to belong to the absolute class
$\Gamma$ if every homeomorphic copy of it in every metrizable space $W$ belongs to
$\Gamma(W)$. This is the same notion: if $Z\in\Gamma(Y)$ for a Polish space
$Y\supseteq Z$ and $Z'\subseteq W$ is homeomorphic to $Z$, then $Z'$ belongs to
$\Gamma$ of the completion of the closure of $Z'$ in $W$, a Polish space, by
{prf:ref}`lem-toi-absolute`, hence to $\Gamma$ of the closure of $Z'$ by taking
traces, and hence to $\Gamma(W)$, as that closure is closed in $W$.
:::

:::{prf:lemma} Closed subspaces
:label: lem-toi-closed-hereditary

Let $1\leq\alpha<\omega_1$, let $Y$ be a Polish space, and let
$Z\in\mathrm D(\boldsymbol\Pi^0_{1+\alpha})(Y)$. Then every subset of $Z$ that is
closed in $Z$ belongs to $\mathrm D(\boldsymbol\Pi^0_{1+\alpha})(Y)$. Consequently,
the absolute classes $\mathrm D(\boldsymbol\Pi^0_{1+\alpha})$,
$\boldsymbol\Pi^0_{1+\alpha}$, and $\boldsymbol\Sigma^0_{1+\alpha+1}$ are closed under
passing to closed subspaces.
:::

:::{prf:proof}
Write $Z=A\setminus B$ with $A,B\in\boldsymbol\Pi^0_{1+\alpha}(Y)$ and let
$C\subseteq Z$ be closed in $Z$, so that $C=Z\cap\overline C$, the closure being
taken in $Y$. Then $C=(A\cap\overline C)\setminus B$, and
$A\cap\overline C\in\boldsymbol\Pi^0_{1+\alpha}(Y)$ because the closed set
$\overline C$ belongs to $\boldsymbol\Pi^0_{1+\alpha}(Y)$ and this class is closed
under finite intersections ({prf:ref}`prop-hierarchy-inclusions`
and {prf:ref}`prop-hierarchy-closure`). For the absolute classes
$\boldsymbol\Pi^0_{1+\alpha}$ and $\boldsymbol\Sigma^0_{1+\alpha+1}$ the same argument
shows that $C=Z\cap\overline C$ belongs to the class of $Y$ when $Z$ does, since
$\overline C$ belongs to both.
:::

(sec-toi-smallness)=
## Smallness and universality

:::{prf:definition} $Z$-sets
:label: def-toi-z-sets

Let $Z$ be a metrizable space, with a compatible metric, and let $n\in\mathbb N$. A closed set
$A\subseteq Z$ is a *$Z_n$-set* if every continuous map $[0,1]^n\to Z$ is a uniform limit of
continuous maps $[0,1]^n\to Z\setminus A$, and a *$Z_\omega$-set* if it is a $Z_n$-set for every
$n$. It is a *$Z$-set* if the same holds with the Hilbert cube $Q$ in place of $[0,1]^n$. A
*$Z$-embedding* is a topological embedding onto a $Z$-set. A space is a
*$\sigma Z_\omega$-space* if it is a countable union of $Z_\omega$-sets in itself. On compact
domains, uniform convergence does not depend on the compatible metric.

The $Z$-sets are the $Z_\omega$-sets. Indeed, $[0,1]^n$ is a retract of $Q$, and a
continuous map $f\colon Q\to Z$ is the uniform limit of the maps
$f\circ\rho_n$, where $\rho_n$ replaces all coordinates after the first $n$ by
$0$; each $f\circ\rho_n$ factors through $[-1,1]^n$. If $Z$ is a convex subset of
a metrizable locally convex space, a closed set $A\subseteq Z$ is a $Z$-set if
and only if every continuous map from a compact metrizable space $K$ to $Z$ is a
uniform limit of continuous maps $K\to Z\setminus A$, a condition that is also taken as the definition: embed $K$ in $Q$ ({prf:ref}`thm-hilbert-cube`), and
extend the map to $Q$ by Dugundji's extension theorem.
:::

:::{prf:definition} Universal and strongly universal spaces
:label: def-toi-universal

Let $\mathcal C$ be a class of separable metrizable spaces. A space $Z$ is
*$\mathcal C$-universal* if every member of $\mathcal C$ is homeomorphic to a
closed subspace of $Z$. It is *strongly $\mathcal C$-universal* if for every
$P\in\mathcal C$, every closed $B\subseteq P$, every continuous map
$f\colon P\to Z$ whose restriction to $B$ is a $Z$-embedding, and every open cover
$\mathcal U$ of $Z$, there is a $Z$-embedding $g\colon P\to Z$ that agrees with
$f$ on $B$ and such that $f(p)$ and $g(p)$ belong to a common member of
$\mathcal U$ for every $p\in P$. A strongly $\mathcal C$-universal space is
$\mathcal C$-universal: take $B=\emptyset$. For an absolute class $\Gamma$
({prf:ref}`def-toi-absolute-class`), *$\Gamma$-universal* and
*strongly $\Gamma$-universal* refer to the class of spaces in $\Gamma$. The
class $\sigma\mathcal C$ consists of the spaces that are countable unions of
closed subspaces belonging to $\mathcal C$.
:::

:::{prf:definition} Absorbing spaces
:label: def-toi-absorbing

Let $\mathcal C$ be a class of separable metrizable spaces that is closed under
homeomorphisms and under passing to closed subspaces. A separable metrizable space
$E$ is *$\mathcal C$-absorbing* if it is a countable union of $Z$-sets,
belongs to $\sigma\mathcal C$, and is strongly $\mathcal C$-universal. This is the
notion of absorbing space of infinite-dimensional topology, in the form of the hypotheses of the following uniqueness theorem, which is given here without proof: two infinite-dimensional separable metrizable locally convex spaces that are
$\mathcal C$-absorbing are homeomorphic.
:::

:::{prf:proposition} Smallness and strong $\sigma$-compact universality
:label: prop-toi-operator-small-universal

Every noncomplete operator image is a $\sigma Z_\omega$-space and is strongly
universal for the class of separable $\sigma$-compact metrizable spaces. In
particular, it contains a closed copy of $\Sigma$ that is a $Z$-set.
:::

:::{prf:proof}
Let $N=TX$ be a noncomplete operator image, with $T\colon X\to Y$ injective.
That $N$ is a $\sigma Z_\omega$-space, with
the $Z$-sets of {prf:ref}`def-toi-z-sets`, is used here without proof.

The spaces $X$ and $N$ are infinite-dimensional. Using the Hahn–Banach theorem,
choose inductively vectors $x_n\in X$ and continuous functionals $x_n^*$ on $X$
with $x_m^*(x_n)=\delta_{mn}$: take $x_n$ in the infinite-dimensional subspace
$\bigcap_{m<n}\ker x_m^*$ but not in the span of $x_0,\dots,x_{n-1}$, and $x_n^*$
vanishing on that span with $x_n^*(x_n)=1$. Let $p_0\leq p_1\leq\cdots$ be
seminorms defining the topology of $X$. Replacing $x_n$ by $\lambda_nx_n$ and
$x_n^*$ by $x_n^*/\lambda_n$ for suitable $\lambda_n>0$, we may assume that
$p_n(x_n)\leq2^{-n}$. For each $k$,
$\sum_{n\geq k}p_k(x_n)\leq\sum_{n\geq k}2^{-n}$, so the series
$c(t)=\sum_nt_nx_n$ converges uniformly in $t\in[0,1]^{\mathbb N}$, and
$c\colon[0,1]^{\mathbb N}\to X$ is continuous. It is injective, since
$x_m^*(c(t))=t_m$. Hence $T\circ c$ is a continuous injection of the compact space
$[0,1]^{\mathbb N}$ into $N$, so a homeomorphism onto a compact subspace of $N$. By
{prf:ref}`thm-hilbert-cube`, every compact metrizable space is homeomorphic to
a compact, hence closed and totally bounded, subspace of $N$.

Let $\mathcal F_{\mathrm{tb}}(N)$ be the class of spaces homeomorphic to closed
totally bounded subspaces of $N$, total boundedness referring to the uniformity
of $N$ as a topological vector space. Every separable $\sigma$-compact metrizable
space is a countable union of compact subspaces, and so belongs to
$\sigma\mathcal F_{\mathrm{tb}}(N)$. As $N$ is an infinite-dimensional separable
metrizable locally convex space that is a countable union of $Z$-sets, it is strongly
$\sigma\mathcal F_{\mathrm{tb}}(N)$-universal, which is given here without proof. Hence $N$ is strongly universal for the
$\sigma$-compact spaces. Since $\Sigma$ is $\sigma$-compact, applying strong
universality with $P=\Sigma$, $B=\emptyset$, and a constant map $f$ gives a
$Z$-embedding of $\Sigma$ into $N$.
:::

In particular, a nonclosed operator image is a $\sigma Z_n$-space for every
$n\in\mathbb N$, by one countable cover by sets that are $Z_n$-sets for all $n$.

:::{prf:corollary} Failure of countable dense homogeneity
:label: cor-toi-not-cdh

Every noncomplete operator image $N$ fails to be countable dense homogeneous:
there are countable dense subsets $D_0,D_1\subseteq N$ such that no homeomorphism
$h\colon N\to N$ satisfies $h(D_0)=D_1$.
:::

:::{prf:proof}
By {prf:ref}`prop-toi-operator-small-universal`, $N$ is a countable union of
$Z_\omega$-sets. Each of them has empty interior: if a $Z_0$-set $A$ contained a
nonempty open set $U$, the constant map with value a point of $U$ could not be
approximated by points outside $A$. Hence $N$ is a countable union of closed
nowhere dense sets, the intersection of their complements is empty, and the
nonempty space $N$ is not a Baire space. But every countable dense homogeneous topological vector space is a Baire
space, which is used here without proof, and $N$ is a topological vector
space.
:::

:::{prf:lemma} Difference classes are not additively universal
:label: lem-toi-not-universal

Let $1\leq\alpha<\omega_1$ and let $Z$ be a separable metrizable space in the
absolute class $\mathrm D(\boldsymbol\Pi^0_{1+\alpha})$. Then $Z$ is not
$\boldsymbol\Sigma^0_{1+\alpha+1}$-universal.
:::

:::{prf:proof}
Put $\theta=1+\alpha+1\geq3$. By {prf:ref}`thm-hierarchy-proper` there is a set
$P\in\boldsymbol\Sigma^0_\theta(2^{\mathbb N})\setminus\boldsymbol\Pi^0_\theta(2^{\mathbb N})$;
as a space, $P$ belongs to the absolute class $\boldsymbol\Sigma^0_\theta$. Fix a
Polish space $Y\supseteq Z$ with $Z\in\mathrm D(\boldsymbol\Pi^0_{1+\alpha})(Y)$.
Suppose that $Z$ is $\boldsymbol\Sigma^0_\theta$-universal, so that $P$ is
homeomorphic to a closed subspace $C$ of $Z$. By
{prf:ref}`lem-toi-closed-hereditary`,
$C\in\mathrm D(\boldsymbol\Pi^0_{1+\alpha})(Y)$. A difference $A\setminus B$ of two
sets of $\boldsymbol\Pi^0_{1+\alpha}(Y)$ is the intersection of
$A\in\boldsymbol\Pi^0_{1+\alpha}(Y)$ and $Y\setminus B\in\boldsymbol\Sigma^0_{1+\alpha}(Y)$,
both in $\boldsymbol\Pi^0_\theta(Y)$ ({prf:ref}`prop-hierarchy-inclusions`),
so $C\in\boldsymbol\Pi^0_\theta(Y)$ by {prf:ref}`prop-hierarchy-closure`. Then
{prf:ref}`lem-toi-absolute` gives $P\in\boldsymbol\Pi^0_\theta(2^{\mathbb N})$, a
contradiction.
:::

:::{prf:proposition} Universality and recognition
:label: prop-toi-universal-recognition

Let $N$ be a noncomplete operator image, and let $\Gamma$ be one of the absolute
classes $\boldsymbol\Sigma^0_{1+\alpha}$ with $1\leq\alpha<\omega_1$ and
$\boldsymbol\Pi^0_{1+\alpha}$ with $2\leq\alpha<\omega_1$. If $N$ belongs to
$\Gamma$ and is $\Gamma$-universal, then $N$ is strongly $\Gamma$-universal and
$\Gamma$-absorbing. Consequently, two noncomplete operator images that belong to
$\Gamma$ and are $\Gamma$-universal are homeomorphic.
:::

:::{prf:proof}
For each of these classes $\Gamma$, a separable metrizable
locally convex space containing a $\Gamma$-universal $G_\delta$ subset is strongly
$\Gamma$-universal; this is given here without proof. Apply it to the locally convex space $N$, with the
$G_\delta$ subset $N$ itself: $N$ is strongly $\Gamma$-universal. By
{prf:ref}`prop-toi-operator-small-universal`, $N$ is a countable union of
$Z_\omega$-sets, that is, of $Z$-sets ({prf:ref}`def-toi-z-sets`). Since
$N\in\Gamma$, the space $N$ is the union of the single closed subspace $N$ of the
class $\Gamma$. Thus $N$ is $\Gamma$-absorbing.

The class $\Gamma$ is closed under homeomorphisms, by
{prf:ref}`def-toi-absolute-class`, and under passing to closed subspaces: a
closed subspace of a $\sigma$-compact space is $\sigma$-compact; and if
$Z\in\Gamma(Y)$ for a Polish space $Y$, where $\Gamma$ is not the absolute class
$\boldsymbol\Sigma^0_2$, and $C\subseteq Z$ is closed in $Z$, then
$C=Z\cap\overline C$ belongs to $\Gamma(Y)$, since $\overline C$ does and $\Gamma(Y)$
is closed under finite intersections ({prf:ref}`prop-hierarchy-inclusions`
and {prf:ref}`prop-hierarchy-closure`; compare
{prf:ref}`lem-toi-closed-hereditary`). A noncomplete operator image is an
infinite-dimensional separable metrizable locally convex space, so the uniqueness theorem
in {prf:ref}`def-toi-absorbing` shows that two
$\Gamma$-absorbing noncomplete operator images are homeomorphic.
:::

(sec-toi-nuclear)=
## Nuclear presentations

The topology of an operator image of a compact operator does not depend on the
target: it is also the range of a nuclear operator with the same domain into any
infinite-dimensional separable Banach space.

:::{prf:definition} Nuclear operators and approximation numbers
:label: def-toi-nuclear

Let $S\colon X\to F$ be an operator between Banach spaces and $0<r\leq1$. Then $S$
is *$r$-nuclear* if there are $f_j\in X^*$ and $y_j\in F$ with
$Sx=\sum_jf_j(x)y_j$ for all $x\in X$ and
$\sum_j(\|f_j\|\|y_j\|)^r<\infty$. The $1$-nuclear operators are the nuclear operators of
{prf:ref}`def-nuclear-operator`. Every $r$-nuclear operator is nuclear, and
every nuclear operator is compact ({prf:ref}`prop-nuclear-operators`(3)). For $n\geq1$,
$a_n(S)$ is the $n$th approximation number of $S$ ({prf:ref}`def-approximation-numbers`),
that is, the distance from $S$ to the operators $X\to F$ of rank less than $n$.
:::

:::{prf:lemma} Nuclear transfer with the same domain
:label: lem-toi-nuclear-transfer

Let $T\colon X\to Y$ be a compact injective operator from an infinite-dimensional
separable Banach space $X$ into a separable Fréchet space $Y$. For every
infinite-dimensional separable Banach space $F$ and every sequence of positive
numbers $\varepsilon_n\downarrow0$, there is an injective nuclear operator
$S\colon X\to F$ with dense range such that $a_n(S)\leq\varepsilon_n$ for every
$n\geq1$ and $S(X)$ is homeomorphic to $T(X)$.
:::

:::{prf:proof}
Suppose first that $Y$ is a Banach space, and put $Y_0=\overline{T(X)}$. Choose
biorthogonal systems $(u_n,u_n^*)_{n\geq1}$ in $Y_0\times Y_0^*$ and
$(v_n,v_n^*)_{n\geq1}$ in $F\times F^*$ such that the spans of the $u_n$ and of the
$v_n$ are dense and the functionals $u_n^*$ separate the points of $Y_0$; such
systems exist in every separable Banach space. For positive numbers $b_n$ with
$\sum_nb_n\|u_n^*\|\|v_n\|<\infty$, the formula

$$
 Py=\sum_{n\geq1}b_nu_n^*(y)v_n
$$

defines a nuclear operator $P\colon Y_0\to F$. Since $Pu_n=b_nv_n$ and
$v_n^*(Py)=b_nu_n^*(y)$, the operator $P$ has dense range and is injective.
Therefore $S=PT$ is injective and nuclear, with dense range. Choosing the $b_n$
with $\|T\|\sum_{k\geq n}b_k\|u_k^*\|\|v_k\|\leq\varepsilon_n$ for every $n$, the
first $n-1$ terms of the series of $PT$ form an operator of rank less than $n$
within $\varepsilon_n$ of $S$, so $a_n(S)\leq\varepsilon_n$.

For $m\geq1$ put $K_m=\overline{T(mB_X)}$ and $C_m=K_m\cap T(X)$. The sets $K_m$ are compact, as
$T$ is compact, and the sets $C_m$ are closed and totally bounded in $T(X)$ and cover it. The
restriction of $P$ to $K_m$ is a continuous injection of a compact space, hence a homeomorphism
onto $P(K_m)$, and injectivity of $P$ gives $P(C_m)=P(K_m)\cap S(X)$: if $P(k)=PTx$ with
$k\in K_m$, then $k=Tx$. So the $C_m$ and the $P(C_m)$ are homeomorphic closed totally bounded
subsets of $T(X)$ and of $S(X)$ covering them, and each of $T(X)$ and $S(X)$ belongs to the
class $\sigma\mathcal F_{\mathrm{tb}}$ of the other (with the notation of the proof of
{prf:ref}`prop-toi-operator-small-universal`). Neither range is closed: if, say, $T(X)$ were
closed, $T$ would be an isomorphism of $X$ onto $T(X)$ by the open mapping theorem
({prf:ref}`cor-open-mapping`), and $T(B_X)$ would be a relatively compact neighbourhood of $0$
in the infinite-dimensional space $T(X)$, which is impossible. By
{prf:ref}`prop-toi-operator-small-universal` both ranges are countable unions of $Z$-sets, and
two separable metrizable locally convex spaces that are countable unions of $Z$-sets and each
belong to $\sigma\mathcal F_{\mathrm{tb}}$ of the other are homeomorphic, which is given here
without proof.

For a Fréchet target $Y$, there is a compact
injective operator from $X$ into a separable Banach space with range homeomorphic
to $T(X)$, which is used here without proof, and the case just proved applies to it.
:::

:::{prf:remark} Preserving the class of the range
:label: rem-toi-nuclear-complexity

In {prf:ref}`lem-toi-nuclear-transfer`, the range $S(X)$ belongs to one of the
classes $\boldsymbol\Pi^0_\theta(F)$ and $\mathrm D(\boldsymbol\Pi^0_\theta)(F)$ with
$\theta\geq2$, or $\boldsymbol\Sigma^0_\theta(F)$ with $\theta\geq3$, if and only if
$T(X)$ belongs to the same class of $Y$, by {prf:ref}`lem-toi-absolute`. The same
holds for $\boldsymbol\Sigma^0_2$: the range of a compact operator from a Banach space
is contained in the $\sigma$-compact union of the sets $\overline{T(mB_X)}$, and a
subset of a $\sigma$-compact subset of a metrizable space is $\boldsymbol\Sigma^0_2$ in
it if and only if it is $\sigma$-compact, as one sees by intersecting a countable
closed cover with the compact sets. As neither range is closed, the transfer
preserves the complexity class of the range ({prf:ref}`def-cc-complexity-class`)
and its Borel index ({prf:ref}`def-cc-fractional-classes`).
:::

(sec-toi-bv-universality)=
## Universal additive operator images on $\ell^1$

The operator images of this subsection have the single Banach space $\ell^1$ as
domain, and are universal for every additive absolute class
$\boldsymbol\Sigma^0_{1+\alpha+1}$; the images of the balls of a suitable
equivalent norm are universal for $\boldsymbol\Pi^0_{1+\alpha}$. They are built from
sequences of bounded variation by a transfinite induction, which controls the
isomorphisms of the kernels uniformly, as a limit step takes a countable direct
sum.

:::{prf:definition} Sequences of bounded variation
:label: def-toi-bv

For a sequence $a=(a_n)_{n\in\mathbb N}$ in $\mathbb K$ put

$$
 \operatorname{TV}(a)=\sum_{n\in\mathbb N}|a_{n+1}-a_n|,
 \qquad
 q(a)=\max\Bigl\{\sup_n|a_n|,\operatorname{TV}(a)\Bigr\},
$$

and let $BV$ be the space of sequences $a$ with $q(a)<\infty$, normed by $q$. Since
$|a_n|\leq|a_0|+\operatorname{TV}(a)$, the norm $q$ satisfies
$q(a)\leq|a_0|+\operatorname{TV}(a)\leq2q(a)$, and
$a\mapsto(a_0,a_1-a_0,a_2-a_1,\dots)$ is an isometry of $BV$, with the norm
$|a_0|+\operatorname{TV}(a)$, onto $\ell^1$; so $BV$ is a separable Banach space
isomorphic to $\ell^1$. Every $a\in BV$ is a Cauchy sequence, and
$e_0(a)=\lim_na_n$ defines a functional $e_0$ on $BV$ with $\|e_0\|\leq1$.
:::

:::{prf:lemma} Bounded characteristic coding
:label: lem-toi-bv-characteristic-coding

For every countable ordinal $\alpha$ and every $0<\eta<1$ there are a separable
Banach space $E_{\alpha,\eta}$, a countable product $V_{\alpha,\eta}$ of copies of
$\mathbb K$, a compact injective operator
$T_{\alpha,\eta}\colon E_{\alpha,\eta}\to V_{\alpha,\eta}$, a functional
$e_{\alpha,\eta}\in E_{\alpha,\eta}^*$, and a vector $u_{\alpha,\eta}\in E_{\alpha,\eta}$
such that

$$
 \|e_{\alpha,\eta}\|\leq1,\qquad
 e_{\alpha,\eta}(u_{\alpha,\eta})=1,\qquad
 \|u_{\alpha,\eta}\|\leq2,
$$

and, writing $E_\alpha,V_\alpha,T_\alpha,e_\alpha,u_\alpha$ for these objects,
$M_\alpha=T_\alpha E_\alpha$ and $l_\alpha=e_\alpha\circ T_\alpha^{-1}\colon M_\alpha\to\mathbb K$,
the following hold.

- (i) $M_\alpha$ contains every finitely supported vector of $V_\alpha$, and
  hence is dense in $V_\alpha$.
- (ii) For every $r>0$,

  $$
         T_\alpha(rB_{E_\alpha})\in\boldsymbol\Pi^0_{1+\alpha}(V_\alpha).
  $$ (eq-toi-bv-ball-invariant)
- (iii) For every open $U\subseteq\mathbb K$,

  $$
         l_\alpha^{-1}(U)\in\boldsymbol\Sigma^0_{1+\alpha+1}(M_\alpha).
  $$ (eq-toi-bv-scalar-invariant)
- (iv) If $K$ is a compact metrizable space and
  $A\in\boldsymbol\Sigma^0_{1+\alpha}(K)\cup\boldsymbol\Pi^0_{1+\alpha}(K)$, there
  is a continuous map $f\colon K\to V_\alpha$ such that

  $$
         f(K)\subseteq T_\alpha(2B_{E_\alpha}),\qquad
         l_\alpha(f(t))=\mathbf1_A(t)\quad(t\in K).
  $$ (eq-toi-bv-characteristic-invariant)
- (v) $E_\alpha$ is isomorphic to $\ell^1$, and there is an isomorphism of
  $\ker e_\alpha$ onto $\ell^1$ of distortion at most $1+\eta$, that is, of
  norm at most $1$ with inverse of norm at most $1+\eta$. There is an operator
  $i_\alpha\colon BV\to E_\alpha$ with $\|i_\alpha\|\leq2$ and
  $e_\alpha i_\alpha=e_0$ that is an isomorphism onto a subspace complemented
  by a projection of norm at most $2$.
:::

:::{prf:proof}
The construction, the Borel assertions, and the estimate on the kernels are proved
together by transfinite induction on $\alpha$, for all $0<\eta<1$ at once. For
$\alpha=0$ set

$$
 E_0=BV,\qquad V_0=\mathbb K^{\mathbb N},\qquad T_0a=a,
 \qquad u_0=(1,1,\ldots),\qquad i_0=\operatorname{id}_{BV},
$$

with $e_0$ as in {prf:ref}`def-toi-bv`. The image of the ball of radius $r$ is
the set of sequences with

$$
 |a_n|\leq r\quad(n\in\mathbb N),\qquad
 \sum_{n<s}|a_{n+1}-a_n|\leq r\quad(s\geq1),
$$

which is closed and contained in the compact set $\{a:|a_n|\leq r\text{ for all }n\}$.
This proves that $T_0$ is compact, and {eq}`eq-toi-bv-ball-invariant` for
$\alpha=0$. The function $l_0$ is the pointwise limit on $M_0=BV$ of the continuous
coordinate functions, so {eq}`eq-toi-bv-scalar-invariant` holds: for a real
part $b_n$ of these coordinates, with limit $b$, the set $\{b>r\}$ is
$\bigcup_{q>r}\bigcup_N\bigcap_{n\geq N}\{b_n\geq q\}$, the union being over
rationals $q$. If $A$ is closed in $K$, choose continuous $[0,1]$-valued functions
on $K$ decreasing to $\mathbf1_A$; if $A$ is open, choose such functions
increasing to $\mathbf1_A$. At each $t\in K$ the resulting monotone sequence in
$[0,1]$ has supremum and total variation at most one, and the map from $K$ to
$V_0$ with these coordinates is continuous; this proves
{eq}`eq-toi-bv-characteristic-invariant`, over either field, as characteristic
functions are real. For the kernel, if $a\in\ker e_0$ and $d_n=a_{n+1}-a_n$, then

$$
 a_n=-\sum_{j\geq n}d_j,\qquad
 \sup_n|a_n|\leq\sum_n|d_n|,\qquad q(a)=\sum_n|d_n|,
$$

and every $d\in\ell^1$ arises from such a sequence $a$. So $a\mapsto d$ is an
isometry of $\ker e_0$ onto $\ell^1$. Finally $E_0=BV\cong\ell^1$, and $i_0$ is the
identity.

Let $\alpha>0$. If $\alpha=\beta+1$, put $\beta_n=\beta$ for all $n\in\mathbb N$. If
$\alpha$ is a limit ordinal, fix a nondecreasing sequence $(\beta_n)_{n\in\mathbb N}$
of ordinals $\beta_n<\alpha$ that is cofinal in $\alpha$. These choices are made
before any compact space or Borel set is coded. Use the objects for $\beta_n$ with
parameter $\eta/4$; below, $E_{\beta_n}$ and the associated maps refer to that
parameter. Put

$$
 w_n=\frac{\eta\,2^{-n-2}}{16(n+1)},\qquad
 L_\alpha=\Bigl(\bigoplus_{n\in\mathbb N}E_{\beta_n}\Bigr)_{\ell^1(w)},
 \qquad \|x\|_{L_\alpha}=\sum_nw_n\|x_n\|,
$$

and define

$$
 \begin{split}
 E_\alpha&=\{x=(x_n)\in L_\alpha:
             a(x)=(e_{\beta_n}(x_n))_n\in BV\},\\
 \|x\|_{E_\alpha}&=
       q(a(x))+\sum_nw_n\|x_n\|.
 \end{split}
$$ (eq-toi-bv-graph-domain)

This is a separable Banach space: its graph $\{(a(x),x)\}$ is the closed subspace
of $BV\oplus_1L_\alpha$ given by the continuous equations $a_n=e_{\beta_n}(x_n)$.
Define

$$
 V_\alpha=\prod_{n\in\mathbb N}V_{\beta_n},\qquad
 T_\alpha x=(T_{\beta_n}x_n)_n,\qquad
 e_\alpha(x)=\lim_ne_{\beta_n}(x_n),\qquad
 u_\alpha=(u_{\beta_n})_n.
$$

The target is again a countable product of copies of $\mathbb K$. The operator
$T_\alpha$ is continuous and injective. The $n$th coordinate of the image of the
unit ball lies in $T_{\beta_n}(w_n^{-1}B_{E_{\beta_n}})$, whose closure is compact,
so $T_\alpha$ is compact. A finitely supported vector of $V_\alpha$ lifts to
finitely many coordinates in the domains of the $T_{\beta_n}$, by (i) for the
$\beta_n$, and its scalar sequence is finitely supported; hence it belongs to
$M_\alpha$, which proves (i). With $\rho=\sum_nw_n$, the weights satisfy

$$
 \rho\leq\frac\eta{16},\qquad
 2w_0+\sum_{n\geq1}(2n+8)w_n<1:
$$ (eq-toi-bv-weight-budget)

the first because $\sum_n2^{-n-2}/(n+1)\leq1$, and the second by replacing each
denominator $n+1$ by one and summing the geometric series. Consequently

$$
 \|u_\alpha\|\leq1+2\rho\leq2,\qquad
 e_\alpha(u_\alpha)=1,\qquad \|e_\alpha\|\leq1.
$$

The map $i_\alpha(a)=(a_nu_{\beta_n})_n$ has norm at most $1+2\rho\leq2$ and is a
right inverse of the contraction $x\mapsto a(x)$ from $E_\alpha$ to $BV$. Hence
$i_\alpha\circ a$ is a projection of norm at most two onto the range of
$i_\alpha$, and $e_\alpha i_\alpha=e_0$.

We prove {eq}`eq-toi-bv-ball-invariant`. For $z_n\in V_{\beta_n}$ put
$p_n(z_n)=\|T_{\beta_n}^{-1}z_n\|$ if $z_n\in M_{\beta_n}$ and $p_n(z_n)=+\infty$
otherwise. Then $\{p_n\leq r\}=T_{\beta_n}(rB_{E_{\beta_n}})$ belongs to
$\boldsymbol\Pi^0_{1+\beta_n}(V_{\beta_n})$ for $r>0$, by the induction hypothesis,
and $\{p_n\leq0\}=\{0\}$. For $M>0$ let

$$
 D_M=\Bigl\{z\in V_\alpha:\sum_nw_np_n(z_n)\leq M\Bigr\}.
$$

Its complement is the countable union, over finite sets $I\subseteq\mathbb N$ and
nonnegative rational numbers $r_n$ with $\sum_{n\in I}w_nr_n>M$, of the sets
$\bigcap_{n\in I}\{z:p_n(z_n)>r_n\}$; such a witness exists whenever the sum
exceeds $M$, also when one of its terms is infinite. If $\alpha=\beta+1$, each of
these sets is in $\boldsymbol\Sigma^0_{1+\beta}(V_\alpha)$, so
$D_M\in\boldsymbol\Pi^0_{1+\beta}(V_\alpha)$. If $\alpha$ is a limit, each of them is
in $\boldsymbol\Sigma^0_\xi(V_\alpha)$ for some $\xi<\alpha$, so their union is in
$\boldsymbol\Sigma^0_\alpha(V_\alpha)$ and $D_M\in\boldsymbol\Pi^0_\alpha(V_\alpha)$. In
both cases $D_M\in\boldsymbol\Pi^0_{1+\alpha}(V_\alpha)$.

All coordinates of a point $z\in D_M$ lie in $M_{\beta_n}$. On $D_M$ put
$a_n(z)=l_{\beta_n}(z_n)$ and

$$
 h_s(a)=\max\Bigl\{\max_{n\leq s}|a_n|,\sum_{n<s}|a_{n+1}-a_n|\Bigr\}\qquad(s\geq1),
$$

so that $q(a)=\sup_sh_s(a)$, with the value $+\infty$ allowed. By
{eq}`eq-toi-bv-scalar-invariant` for the $\beta_n$, a continuous function of
finitely many of the $a_n$ has open preimages in the largest of the corresponding
classes $\boldsymbol\Sigma^0_{1+\beta_n+1}$ relative to $D_M$: use a countable basis of
the finite product of copies of $\mathbb K$ and finite intersections. The condition

$$
 q(a(z))+\sum_nw_np_n(z_n)>M
$$

is the countable union of the conditions

$$
 h_s(a(z))>r_0,\qquad p_n(z_n)>r_n\quad(n\in I),\qquad
 r_0+\sum_{n\in I}w_nr_n>M,
$$

over $s\geq1$, finite $I\subseteq\mathbb N$, and rational thresholds, which may be
negative. Each such condition implies the strict inequality, and conversely a
large enough finite partial sum and rational thresholds close enough from below
give such a condition whenever the strict inequality holds. If
$\alpha=\beta+1$, each condition defines a set of
$\boldsymbol\Sigma^0_{1+\beta+1}=\boldsymbol\Sigma^0_{1+\alpha}$ relative to $D_M$. If
$\alpha$ is a limit, each defines a set of an additive class below $\alpha$, and
their union is in $\boldsymbol\Sigma^0_\alpha=\boldsymbol\Sigma^0_{1+\alpha}$ relative to
$D_M$. As $D_M\in\boldsymbol\Pi^0_{1+\alpha}(V_\alpha)$, the identity

$$
 T_\alpha(MB_{E_\alpha})
 =\Bigl\{z\in D_M:q((a_n(z))_n)+\sum_nw_np_n(z_n)\leq M\Bigr\}
$$ (eq-toi-bv-ball-criterion)

proves {eq}`eq-toi-bv-ball-invariant`.

For {eq}`eq-toi-bv-scalar-invariant`, the functions $a_n$ converge pointwise to
$l_\alpha$ on $M_\alpha$. For a real part $b_n$ of $a_n$, with limit $b$, and every
$r\in\mathbb R$,

$$
 \{b>r\}=
 \bigcup_{\substack{q\in\mathbb Q\\q>r}}
 \bigcup_{N\in\mathbb N}\bigcap_{n\geq N}\{b_n\geq q\}.
$$ (eq-toi-bv-scalar-limit)

If $\alpha=\beta+1$, the sets $\{b_n\geq q\}$ are in $\boldsymbol\Pi^0_{1+\beta+1}$, so
$\{b>r\}$ is in $\boldsymbol\Sigma^0_{1+\beta+2}=\boldsymbol\Sigma^0_{1+\alpha+1}$. If
$\alpha$ is a limit, their classes are below $\alpha$, the intersections over
$n\geq N$ are in $\boldsymbol\Pi^0_\alpha$, and $\{b>r\}$ is in
$\boldsymbol\Sigma^0_{\alpha+1}$. The same holds for $\{b<r\}$. For
$\mathbb K=\mathbb C$ apply this to the real and imaginary parts and use a countable
basis of open rectangles.

We prove {eq}`eq-toi-bv-characteristic-invariant`. If $\alpha=\beta+1$ and
$A\in\boldsymbol\Sigma^0_{1+\alpha}(K)$, write $A=\bigcup_nA_n$ with
$A_n\subseteq A_{n+1}$ and $A_n\in\boldsymbol\Pi^0_{1+\beta}(K)$; if
$A\in\boldsymbol\Pi^0_{1+\alpha}(K)$, write $A$ as a decreasing intersection of sets
$A_n\in\boldsymbol\Sigma^0_{1+\beta}(K)$. By the induction hypothesis choose continuous
maps $f_n\colon K\to V_{\beta_n}$ whose lifts $x_n(t)=T_{\beta_n}^{-1}f_n(t)$ satisfy

$$
 \|x_n(t)\|\leq2,\qquad e_{\beta_n}(x_n(t))=\mathbf1_{A_n}(t).
$$

Their scalar sequence is monotone in $[0,1]$, so its $q$-norm is at most one, and
$\sum_nw_n\|x_n(t)\|\leq2\rho$. Thus $x(t)=(x_n(t))_n$ has norm at most
$1+2\rho\leq2$, and $f=(f_n)_n$ is a continuous map into $T_\alpha(2B_{E_\alpha})$
with $l_\alpha f=\mathbf1_A$. If $\alpha$ is a limit and $A$ is additive, write
$A=\bigcup_{j\geq1}H_j$ with $H_j\in\boldsymbol\Pi^0_{\xi_j}(K)$ and
$1\leq\xi_j<\alpha$. Choose nondecreasing integers $k(n)\geq0$ tending to infinity
with $\max_{j\leq k(n)}\xi_j\leq1+\beta_n$, an empty union being allowed for
$k(n)=0$; this is possible because the $\beta_n$ are nondecreasing and cofinal in
$\alpha$. Then

$$
 A_n=\bigcup_{j\leq k(n)}H_j\in\boldsymbol\Pi^0_{1+\beta_n}(K)
$$

is an increasing sequence with union $A$. For a multiplicative set take
complements, obtaining a decreasing sequence of sets
$A_n\in\boldsymbol\Sigma^0_{1+\beta_n}(K)$. Apply the coding maps for the $\beta_n$
and the same estimates. Only the maps $f_n$ and $f$ into the products are
continuous; no continuity of the lifts $x_n$ is needed.

It remains to estimate the kernel. The linear map

$$
 x\longmapsto(a,b),\qquad
 a_n=e_{\beta_n}(x_n),\qquad b_n=x_n-a_nu_{\beta_n},
$$

is a bijection of $E_\alpha$ onto
$BV\oplus_1\bigl(\bigoplus_n\ker e_{\beta_n}\bigr)_{\ell^1(w)}$. For the norm
$H(a,b)=q(a)+\sum_nw_n\|b_n\|$ of this sum, the triangle inequality gives

$$
 \bigl|\|x\|_{E_\alpha}-H(a,b)\bigr|
 \leq\sum_nw_n|a_n|\|u_{\beta_n}\|
 \leq2\rho q(a)\leq2\rho H(a,b),
$$

so the distortion of the bijection is at most $(1+2\rho)/(1-2\rho)$. On
$\ker e_\alpha$ the first coordinate lies in $\ker e_0$, which is isometric to
$\ell^1$. By the induction hypothesis the kernels $\ker e_{\beta_n}$ have
isomorphisms onto $\ell^1$ of norm at most one with inverses of norm at most
$1+\eta/4$; their weighted $\ell^1$ sum, together with the isometry of $\ker e_0$
onto $\ell^1$, has the same bounds. Since $\rho\leq\eta/16$ and $0<\eta<1$,

$$
 \frac{1+2\rho}{1-2\rho}\Bigl(1+\frac\eta4\Bigr)
 \leq\Bigl(1+\frac\eta2\Bigr)\Bigl(1+\frac\eta4\Bigr)
 <1+\eta,
$$

which is the required estimate for $\ker e_\alpha$. The estimate is uniform over
the $\beta_n$, so the argument also applies at limit ordinals. Finally $E_\alpha$ is
isomorphic to the $\ell^1$ sum of $BV\cong\ell^1$ and of a uniformly controlled
sequence of copies of $\ell^1$, so $E_\alpha\cong\ell^1$.
:::

:::{prf:lemma} Simultaneous compact tests for a range and its ball
:label: lem-toi-bv-compact-tests

Let $0<\alpha<\omega_1$ and $0<\eta<1$, and let $E_\alpha$, $V_\alpha$, $T_\alpha$, and
$M_\alpha$ be as in {prf:ref}`lem-toi-bv-characteristic-coding` for these
parameters. There are an enumeration of the coordinates of $V_\alpha$ as
$\mathbb K^{\{1,2,\dots\}}$ and finite constants $c_j\geq0$ such that the following
holds. For every compact metrizable space $K$ and sets

$$
 P\in\boldsymbol\Pi^0_{1+\alpha}(K),\qquad
 A\in\boldsymbol\Sigma^0_{1+\alpha+1}(K),\qquad P\subseteq A,
$$

there is a topological embedding $f\colon K\to V_\alpha$ with

$$
 f^{-1}(M_\alpha)=A,\qquad
 f^{-1}(T_\alpha(B_{E_\alpha}))=P,\qquad
 |f(t)_j|\leq c_j\quad(t\in K,\ j\geq1).
$$ (eq-toi-bv-compact-test)

If $A=K$, the embedding can moreover be chosen with

$$
 f(K)\subseteq T_\alpha(3B_{E_\alpha}).
$$ (eq-toi-bv-compact-ball-hull)
:::

:::{prf:proof}
We use the notation of the proof of {prf:ref}`lem-toi-bv-characteristic-coding`:
the ordinals $\beta_n$, the weights $w_n$, and the objects for the $\beta_n$. Write
$A=\bigcup_{m\geq1}A_m$ with $A_m\subseteq A_{m+1}$,
$A_m\in\boldsymbol\Pi^0_{1+\alpha}(K)$, and $P\subseteq A_1$; the last condition is
arranged by adding $P$ to every term. Put $Q_m=K\setminus A_m$.

Suppose first that $\alpha=\beta+1$. Choose increasing sequences of sets
$F_{m,k}\in\boldsymbol\Pi^0_{1+\beta}(K)$ with $Q_m=\bigcup_{k\geq1}F_{m,k}$ and, for
$n\geq1$, put

$$
 g_n(t)=\max\bigl(\{m\leq n:t\in F_{m,n}\}\cup\{0\}\bigr).
$$

The sequence $(g_n(t))_n$ is nondecreasing, $0\leq g_n(t)\leq n$, and

$$
 \sup_ng_n(t)<\infty\quad\Longleftrightarrow\quad t\in A:
$$ (eq-toi-bv-bounded-test)

on $A_M$ it is bounded by $M-1$, since $Q_m\subseteq Q_M$ misses $A_M$ for $m\geq M$,
while outside $A$ every integer $m$ eventually occurs in the maximum. In
particular $g_n(t)=0$ for $t\in P$. The sets
$\{g_n\geq j\}=\bigcup_{j\leq m\leq n}F_{m,n}$ ($1\leq j\leq n$) belong to
$\boldsymbol\Pi^0_{1+\beta}(K)$. The sum of the codes of
{prf:ref}`lem-toi-bv-characteristic-coding`(iv) for these $n$ sets is a continuous
map into $V_{\beta_n}$ whose lift $r_n(t)$ satisfies

$$
 \|r_n(t)\|\leq2n,\qquad e_{\beta_n}(r_n(t))=g_n(t).
$$ (eq-toi-bv-test-lift-bound)

If $\alpha$ is a limit, choose increasing sequences of sets
$F_{m,k}\in\boldsymbol\Pi^0_{\xi_{m,k}}(K)$ with $1\leq\xi_{m,k}<\alpha$ and
$Q_m=\bigcup_kF_{m,k}$. Let $k(n)$ be the largest integer $k\leq n$ with

$$
 \xi_{m,i}\leq1+\beta_n\qquad(1\leq m\leq i\leq k),
$$ (eq-toi-bv-limit-schedule)

and $k(n)=0$ if there is none. The sequence $(k(n))_n$ is nondecreasing and tends
to infinity, as $(\beta_n)$ is nondecreasing and cofinal in $\alpha$. Put

$$
 g_n(t)=\max\bigl(\{m\leq k(n):t\in F_{m,k(n)}\}\cup\{0\}\bigr).
$$

The previous argument applies, every superlevel set of $g_n$ is a finite union of
sets of $\boldsymbol\Pi^0_{1+\beta_n}(K)$ by {eq}`eq-toi-bv-limit-schedule`, and
the codes for the $\beta_n$ give $r_n$ satisfying
{eq}`eq-toi-bv-test-lift-bound`.

Next choose decreasing sets

$$
 B_n\in\boldsymbol\Sigma^0_{1+\beta_n}(K)\quad(n\geq1),
 \qquad P=\bigcap_{n\geq1}B_n.
$$ (eq-toi-bv-decreasing-ball-test)

If $\alpha=\beta+1$, write $P$ as a countable intersection of sets of
$\boldsymbol\Sigma^0_{1+\beta}(K)$ and take finite intersections, using
{prf:ref}`prop-hierarchy-closure`. If $\alpha$ is a limit, write $P=\bigcap_{m\geq1}D_m$
with $D_m\in\boldsymbol\Sigma^0_{\zeta_m}(K)$ and $\zeta_m<\alpha$, let $h(n)$ be the
largest $h\leq n$ with $\zeta_m\leq1+\beta_n$ for all $m\leq h$, or $0$ if there is
none, and put $B_n=\bigcap_{m\leq h(n)}D_m$, the empty intersection being $K$. Both
schedules use only the ordinals $\beta_n$, chosen before $K$, $P$, and $A$.

Let $y_n(t)$ be the lift of a code for $B_n$, so that $\|y_n(t)\|\leq2$ and
$e_{\beta_n}(y_n(t))=\mathbf1_{B_n}(t)$, and put
$x_n(t)=r_n(t)+2(u_{\beta_n}-y_n(t))$ for $n\geq1$. Its norm is at most $2n+8$, and
its scalar value is

$$
 a_n(t)=g_n(t)+2(1-\mathbf1_{B_n}(t)).
$$

This sequence is nondecreasing and nonnegative; it is bounded exactly on $A$,
vanishes on $P$, and is eventually at least two at every point of $K\setminus P$.

For an injective tag in the coordinate $n=0$, embed $K$ in $[0,1]^{\mathbb N}$
({prf:ref}`thm-hilbert-cube`), with coordinates $t_i$. The map
$b(t)=(2^{-i-3}t_i)_{i\in\mathbb N}$ is an injective norm-continuous map into $BV$
with $q(b(t))\leq1$ and $e_0(b(t))=0$; the uniform summability of the tails of the
variation gives norm continuity. Set $x_0(t)=i_{\beta_0}(b(t))$, a vector of norm
at most two and scalar value zero. Define $f(t)=(T_{\beta_n}x_n(t))_{n\in\mathbb N}$.
Every coordinate of $f$ is continuous, by the coding property, and the tag makes
$f$ injective; as $K$ is compact, $f$ is an embedding. The lifts need not be
continuous in norm.

For the weights $w_n=\eta2^{-n-2}/(16(n+1))$,

$$
 \sum_{n\in\mathbb N}w_n\|x_n(t)\|
 \leq2w_0+\sum_{n\geq1}(2n+8)w_n
 <1
$$ (eq-toi-bv-nested-weight-bound)

by {eq}`eq-toi-bv-weight-budget`. The scalar sequence of $x(t)$ is
$(0,a_1(t),a_2(t),\ldots)$. It belongs to $BV$ exactly on $A$, so the description
{eq}`eq-toi-bv-graph-domain` of $E_\alpha$ gives $f^{-1}(M_\alpha)=A$. On $P$ its
$q$-norm is zero, and {eq}`eq-toi-bv-nested-weight-bound` puts $x(t)$ in
$B_{E_\alpha}$. On $A\setminus P$ its $q$-norm is at least two, so $x(t)$ is outside
that ball. This proves the second equality in {eq}`eq-toi-bv-compact-test`. If
$A=K$, take $A_m=K$ and $r_n=0$; then the $q$-norm of the scalar sequence is zero
on $P$ and two off $P$, and {eq}`eq-toi-bv-nested-weight-bound` proves
{eq}`eq-toi-bv-compact-ball-hull`.

Finally, enumerate the coordinates of $V_\alpha$. If the $j$th coordinate belongs
to the factor $V_{\beta_{n(j)}}$, let $\lambda_j$ be the norm of the corresponding
coordinate functional composed with $T_{\beta_{n(j)}}$, and put
$c_j=2(n(j)+4)\lambda_j$. The bounds $\|x_n(t)\|\leq2n+8$ and $\|x_0(t)\|\leq2$ give
$|f(t)_j|\leq c_j$, with constants that do not depend on $K$, $P$, and $A$.
:::

:::{prf:theorem} Universal additive images on $\ell^1$
:label: thm-toi-all-additive-universal

Let $\alpha$ be a countable ordinal. There is an equivalent norm
$\|\cdot\|_\alpha$ on $\ell^1$, with closed unit ball $B_\alpha$, with the
following property. For every infinite-dimensional separable Banach space $F$
over $\mathbb K$ and every sequence of positive numbers $\varepsilon_n\downarrow0$,
there is an injective operator $S_\alpha\colon\ell^1\to F$ with dense range such
that:

- (i) $S_\alpha(\ell^1)$ belongs to, and is universal for, the absolute class
  $\boldsymbol\Sigma^0_{1+\alpha+1}$, and is
  $\boldsymbol\Sigma^0_{1+\alpha+1}$-absorbing;
- (ii) $S_\alpha(\ell^1)\in
  \boldsymbol\Sigma^0_{1+\alpha+1}(F)\setminus\boldsymbol\Pi^0_{1+\alpha+1}(F)$;
- (iii) for every $r>0$, the space $S_\alpha(rB_\alpha)$ is universal for the
  absolute class $\boldsymbol\Pi^0_{1+\alpha}$, and

  $$
         S_\alpha(rB_\alpha)\in
         \boldsymbol\Pi^0_{1+\alpha}(F)\setminus\boldsymbol\Sigma^0_{1+\alpha}(F);
  $$
- (iv) $a_n(S_\alpha)\leq\varepsilon_n$ for every $n\geq1$, the approximation
  numbers being computed with the usual norm of $\ell^1$;
- (v) $S_\alpha$ has a single representation $S_\alpha x=\sum_jf_j(x)y_j$
  witnessing that it is $r$-nuclear for every $0<r\leq1$;
- (vi) if $\alpha>0$, $K$ is a compact metrizable space, and $P\subseteq A\subseteq K$
  satisfy

  $$
         P\in\boldsymbol\Pi^0_{1+\alpha}(K),\qquad
         A\in\boldsymbol\Sigma^0_{1+\alpha+1}(K),
  $$

  there is a topological embedding $\Phi\colon K\to F$ with

  $$
         \Phi^{-1}(S_\alpha(\ell^1))=A,\qquad
         \Phi^{-1}(S_\alpha(B_\alpha))=P;
  $$

  if $A=K$, one can moreover require $\Phi(K)\subseteq S_\alpha(3B_\alpha)$.
:::

:::{prf:proof}
Let $E_\alpha$, $V_\alpha$, $T_\alpha$, $M_\alpha$, and $e_\alpha$ be the objects of
{prf:ref}`lem-toi-bv-characteristic-coding` for $\eta=1/2$. By
{prf:ref}`lem-toi-bv-characteristic-coding`(v), choose an isomorphism of the usual
$\ell^1$ onto $E_\alpha$, and use it to identify $E_\alpha$ with $\ell^1$ with an
equivalent norm $\|\cdot\|_\alpha$. Put

$$
 C=\bigl\|\operatorname{id}\colon(\ell^1,\|\cdot\|_1)
                       \to(\ell^1,\|\cdot\|_\alpha)\bigr\|.
$$

Enumerate the coordinates of $V_\alpha$ by $j\geq1$, as in
{prf:ref}`lem-toi-bv-compact-tests` if $\alpha>0$, and let $L_j$ be the norm, for
$\|\cdot\|_\alpha$, of the $j$th coordinate functional $x\mapsto[T_\alpha x]_j$. If
$\alpha>0$, let $c_j$ be the constants of {prf:ref}`lem-toi-bv-compact-tests`; if
$\alpha=0$, put $c_j=1$. Choose a biorthogonal system $(y_j,\varphi_j)_{j\geq1}$ in
$F\times F^*$ such that the span of the $y_j$ is dense, the $\varphi_j$ separate
the points of $F$, and $\|y_j\|\leq1$; such systems exist in every separable Banach
space. Put

$$
 \delta_j=\frac{2^{-j^2}\min\{1,\varepsilon_j\}}
                   {(1+C)(1+L_j+c_j)},
 \qquad
 S_\alpha x=\sum_{j\geq1}\delta_j[T_\alpha x]_jy_j.
$$

For the usual norm of $\ell^1$, the $j$th functional of this series has norm at most
$C\delta_jL_j$, so

$$
 \sum_j(C\delta_jL_j\|y_j\|)^r
 \leq\sum_j2^{-rj^2}<\infty\qquad(0<r\leq1),
$$

which proves (v). The map

$$
 J\colon F\longrightarrow V_\alpha,\qquad
 J(y)=(\varphi_j(y)/\delta_j)_j
$$

is continuous and injective, and biorthogonality gives $JS_\alpha=T_\alpha$.
Consequently $S_\alpha$ is injective, and

$$
 \begin{split}
 S_\alpha(\ell^1)&=J^{-1}(M_\alpha),\\
 S_\alpha(rB_\alpha)&=
       J^{-1}(T_\alpha(rB_\alpha))\qquad(r>0);
 \end{split}
$$ (eq-toi-bv-banach-pullback)

for the reverse inclusions, if $J(y)=T_\alpha x$, then $J(y)=JS_\alpha x$ and
$y=S_\alpha x$ by injectivity of $J$. By
{prf:ref}`lem-toi-bv-characteristic-coding`(i), $S_\alpha(\ell^1)$ contains every
$y_j$, so it is dense in $F$. The first $n-1$ terms of the series form an operator
of rank less than $n$, so

$$
 a_n(S_\alpha)\leq C\sum_{j\geq n}\delta_jL_j\|y_j\|
       \leq\varepsilon_n\sum_{j\geq n}2^{-j^2}\leq\varepsilon_n,
$$

which proves (iv).

By {eq}`eq-toi-bv-banach-pullback` and {eq}`eq-toi-bv-ball-invariant`,
$S_\alpha(rB_\alpha)\in\boldsymbol\Pi^0_{1+\alpha}(F)$ for $r>0$, and taking the union
over positive integers $r$,

$$
 S_\alpha(\ell^1)\in\boldsymbol\Sigma^0_{1+\alpha+1}(F).
$$ (eq-toi-bv-additive-upper)

If $\alpha>0$, then $1+\alpha+1\geq3$, and $S_\alpha(\ell^1)$ belongs to the absolute
class $\boldsymbol\Sigma^0_{1+\alpha+1}$ ({prf:ref}`def-toi-absolute-class`).

Let $\alpha>0$, and let $K$, $P$, and $A$ be as in (vi), with the embedding $f$ of
{prf:ref}`lem-toi-bv-compact-tests`. The series
$\Phi(t)=\sum_{j\geq1}\delta_jf(t)_jy_j$ converges uniformly in norm, as
$\sum_j\delta_jc_j\|y_j\|<\infty$, so $\Phi\colon K\to F$ is continuous. Since
$J\Phi=f$, the map $\Phi$ is injective, hence an embedding, and
{eq}`eq-toi-bv-banach-pullback` gives

$$
 \Phi^{-1}(S_\alpha(\ell^1))=A,\qquad
 \Phi^{-1}(S_\alpha(B_\alpha))=P,
$$ (eq-toi-bv-banach-compact-test)

and $\Phi(K)\subseteq S_\alpha(3B_\alpha)$ when $A=K$, by
{eq}`eq-toi-bv-compact-ball-hull`. This proves (vi).

Still for $\alpha>0$, a space $Z$ of the absolute class
$\boldsymbol\Sigma^0_{1+\alpha+1}$ is homeomorphic to a subset $A$ of $Q$
({prf:ref}`thm-hilbert-cube`), and $A\in\boldsymbol\Sigma^0_{1+\alpha+1}(Q)$. Apply
(vi) with $K=Q$ and $P=\emptyset$: the set
$\Phi(A)=\Phi(Q)\cap S_\alpha(\ell^1)$ is closed in $S_\alpha(\ell^1)$ and
homeomorphic to $Z$. So $S_\alpha(\ell^1)$ is $\boldsymbol\Sigma^0_{1+\alpha+1}$-universal.
By {prf:ref}`thm-hierarchy-proper` there is
$A\in\boldsymbol\Sigma^0_{1+\alpha+1}(2^{\mathbb N})\setminus\boldsymbol\Pi^0_{1+\alpha+1}(2^{\mathbb N})$;
applying (vi) with $K=2^{\mathbb N}$ and $P=\emptyset$, if $S_\alpha(\ell^1)$ were in
$\boldsymbol\Pi^0_{1+\alpha+1}(F)$, so would be its continuous preimage $A$. This
proves (ii). Similarly, a space of the absolute class $\boldsymbol\Pi^0_{1+\alpha}$ is
homeomorphic to some $P\in\boldsymbol\Pi^0_{1+\alpha}(Q)$; applying (vi) with $K=A=Q$,
the set $\Phi(P)=\Phi(Q)\cap S_\alpha(B_\alpha)$ is closed in $S_\alpha(B_\alpha)$.
Multiplication by $r>0$ is a homeomorphism of $F$ carrying $S_\alpha(B_\alpha)$ onto
$S_\alpha(rB_\alpha)$, which proves the universality in (iii).

Let $\alpha=0$. Then $T_0$ maps balls to compact sets, and the series defining $S_0$ converges
uniformly on them, so the images $S_0(rB_0)$ are compact and $S_0(\ell^1)$ is $\sigma$-compact,
that is, in the absolute class $\boldsymbol\Sigma^0_2$. By the open mapping theorem
({prf:ref}`thm-open-mapping`), an injective compact operator on an infinite-dimensional Banach
space does not have closed range, so $S_0(\ell^1)$ is a noncomplete operator image. By
{prf:ref}`prop-toi-operator-small-universal`, it is strongly universal, and hence universal, for
the $\sigma$-compact spaces; it is in fact homeomorphic to $\Sigma$, which is given here without
proof. As in the proof of {prf:ref}`cor-toi-not-cdh`, it is not a Baire space, so it is not
Polish, and not a $G_\delta$ subset of $F$ ({prf:ref}`thm-gdelta-polish`); this proves (ii). The
map $b(t)=(2^{-i-3}t_i)_{i\in\mathbb N}$ is a continuous injection of $[0,1]^{\mathbb N}$ into
the unit ball of $E_0=BV$ for the norm $q$: $q(b(t))\leq1$, and
$q(b(t)-b(s))\leq2\sum_i2^{-i-3}|t_i-s_i|$. Its image under the injective operator $S_0$ is
again homeomorphic to $[0,1]^{\mathbb N}$. Hence $S_0(B_0)$, and each of its dilates, is
universal for the compact metrizable spaces, which form the absolute class $\boldsymbol\Pi^0_1$,
by {prf:ref}`thm-hilbert-cube`.

For every $\alpha$, the range $S_\alpha(\ell^1)$ is dense and, by (ii), not closed;
so it is a noncomplete operator image that belongs to, and is universal for, the
absolute class $\boldsymbol\Sigma^0_{1+\alpha+1}$.
{prf:ref}`prop-toi-universal-recognition` shows that it is
$\boldsymbol\Sigma^0_{1+\alpha+1}$-absorbing, which completes (i). Finally, if
$S_\alpha(rB_\alpha)$ belonged to $\boldsymbol\Sigma^0_{1+\alpha}(F)$ for some $r>0$, so
would all its dilates by positive integers, and their union $S_\alpha(\ell^1)$
would belong to
$\boldsymbol\Sigma^0_{1+\alpha}(F)\subseteq\boldsymbol\Pi^0_{1+\alpha+1}(F)$, contrary to
(ii). This proves (iii).
:::

:::{prf:remark} Universal images in all additive classes
:label: rem-toi-q212

For every countable ordinal
$\alpha$ there is thus an injective operator $T\colon X\to Y$ between separable
Banach spaces such that $TX$ belongs to, and is universal for, the absolute class
$\boldsymbol\Sigma^0_{1+\alpha+1}$:
{prf:ref}`thm-toi-all-additive-universal`(i) gives one for every
$\alpha$, with the same domain $\ell^1$; at limit levels,
{prf:ref}`thm-toi-limit-additive-universal` also gives domains with separable dual. The proof obtains universality from closed
embeddings of compact spaces, not from the Borel class of the range alone; by
{prf:ref}`lem-toi-not-universal`, no operator image of the absolute class
$\mathrm D(\boldsymbol\Pi^0_{1+\alpha})$ is $\boldsymbol\Sigma^0_{1+\alpha+1}$-universal.
:::

:::{prf:remark} Scope of the construction
:label: rem-toi-bv-domains-and-balls

The domain in {prf:ref}`thm-toi-all-additive-universal` is always $\ell^1$; in
particular it has the Schur property and a nonseparable dual. The assertions on
balls concern the equivalent norm produced by the construction, not the usual
ball of $\ell^1$ or the closed bounded subsets of $\ell^1$ in general. The
compact tests in (vi) give embeddings of compact triples $P\subseteq A\subseteq K$;
no approximation property relative to such triples is asserted.
:::

:::{prf:remark} Existence and classification
:label: rem-toi-bv-existence-versus-classification

{prf:ref}`thm-toi-all-additive-universal` asserts the existence of universal
operator images. It does not imply that every operator image in
$\boldsymbol\Sigma^0_{1+\alpha+1}\setminus\boldsymbol\Pi^0_{1+\alpha+1}$ is universal for
the corresponding absolute class. In particular, it does not decide whether the
class $\boldsymbol\Sigma^0_3\setminus\boldsymbol\Pi^0_3$ contains two operator images that
are not homeomorphic.
:::

:::{prf:remark} Universality under homomorphisms
:label: rem-toi-homomorphic-universality

Universality for continuous homomorphic preimages is a stronger requirement on the test maps. If $G$ and $F$ are
real Banach spaces, $N\subseteq F$ is a linear subspace, and $f\colon G\to F$ is a
continuous additive map, then $f$ is rationally homogeneous, hence real homogeneous by
continuity, so $f^{-1}(N)$ is a real linear subspace of $G$; it is never the cyclic
subgroup $\mathbb Zx$ of a vector $x\neq0$. So a linear range is not universal for
continuous homomorphic preimages for any class of subgroups containing these cyclic
subgroups. The embeddings of compact spaces used on this page give topological
universality, not homomorphic universality.
:::

:::{prf:corollary} Rapidly decreasing and entire-function targets
:label: cor-toi-bv-frechet-targets

Let $\mathfrak s$ be the Fréchet space of rapidly decreasing $\mathbb K$-valued
sequences, with the seminorms $p_m(a)=\sup_jj^m|a_j|$. Let $\mathcal O_{\mathbb C}$ be
the space of entire functions with the compact-open topology, and
$\mathcal O_{\mathbb R}=\{h\in\mathcal O_{\mathbb C}:h(\mathbb R)\subseteq\mathbb R\}$,
regarded as a real Fréchet space. For every countable ordinal $\alpha$, the
conclusions (i)–(iii) and (vi) of {prf:ref}`thm-toi-all-additive-universal` hold,
for a suitable equivalent norm on $\ell^1$, for an injective compact operator $S$
with dense range from $\ell^1$ into $\mathfrak s$, and for one into
$\mathcal O_{\mathbb K}$, with the Borel classes taken in the target. These operators
are nuclear: $Sx=\sum_jf_j(x)y_j$ with $(y_j)$ a bounded sequence in the target and
$\sum_j\|f_j\|<\infty$.
:::

:::{prf:proof}
Let $E_\alpha$, $V_\alpha=\mathbb K^{\{1,2,\dots\}}$, and $T_\alpha$ be as in the proof of
{prf:ref}`thm-toi-all-additive-universal`, with $E_\alpha$ identified with
$\ell^1$. Write $t_j$ for the coordinate functionals of $T_\alpha$ and $L_j$ for
their norms for the usual norm of $\ell^1$. Let $c_j$ be the constants of
{prf:ref}`lem-toi-bv-compact-tests` if $\alpha>0$, and $c_j=1$ if $\alpha=0$.

For the target $\mathcal O_{\mathbb K}$, choose $\delta_j>0$ with

$$
 \sum_j\delta_j(L_j+c_j)R^j<\infty\quad(R\geq1),
 \qquad
 \sum_j\delta_jL_j\,j!<\infty,
$$

and put $Sx(z)=\sum_{j\geq1}\delta_jt_j(x)z^{j-1}$. The first estimates give
uniform convergence on every disc, uniformly on bounded subsets of $\ell^1$, and
show that the tails tend to zero in operator norm for each seminorm of uniform
convergence on a disc; so $S$ is the limit of its finite-rank partial sums, and
compact. The functions $z^{j-1}/j!$ form a bounded family in $\mathcal O_{\mathbb K}$,
and the functionals $\delta_jj!\,t_j$ have summable norms, which proves
nuclearity. All coefficients are real when $\mathbb K=\mathbb R$. Define
$J\colon\mathcal O_{\mathbb K}\to V_\alpha$ by dividing the Taylor coefficient of
degree $j-1$ by $\delta_j$. This map is continuous and injective, and
$JS=T_\alpha$. Hence

$$
 S(E_\alpha)=J^{-1}(T_\alpha E_\alpha),\qquad
 S(rB_{E_\alpha})=J^{-1}(T_\alpha(rB_{E_\alpha}))
 \quad(r>0),
$$

which give the upper bounds on the Borel classes. Every embedding
$f\colon K\to V_\alpha$ of {prf:ref}`lem-toi-bv-compact-tests` gives a continuous
map $\Phi(t)(z)=\sum_{j\geq1}\delta_jf(t)_jz^{j-1}$, by the same estimates with the
$c_j$; since $J\Phi=f$, it is an embedding with the same preimages of the range and
of the ball. So the arguments for strictness and universality in the proof of
{prf:ref}`thm-toi-all-additive-universal` apply. The range contains all
polynomials, by {prf:ref}`lem-toi-bv-characteristic-coding`(i), and is dense.

For $\mathfrak s$, choose $\delta_j>0$ with

$$
 \sum_j\delta_j(L_j+c_j)j^m<\infty\quad(m\in\mathbb N),\qquad
 \sum_j2^j\delta_jL_j<\infty,
$$

and put $Sx=(\delta_jt_j(x))_j$. The first estimates give continuity, compactness,
and the convergence of the maps $\Phi$. The family $(2^{-j}e_j)_j$ of multiples of the unit
vectors is bounded in $\mathfrak s$, since $j^m2^{-j}$ is bounded in $j$ for each $m$,
and with the summable functionals $2^j\delta_jt_j$ it gives nuclearity. Division of the coordinates by the $\delta_j$ defines the continuous
injection $J$, and the same identities and the density of the finitely supported
sequences finish the argument.

For $\alpha=0$, the images of balls are compact, as in the proof of the theorem. All
these ranges are dense and not closed: an injective compact operator from an
infinite-dimensional Banach space has no closed range, by the open mapping
theorem ({prf:ref}`thm-open-mapping`) and since an infinite-dimensional
topological vector space has no compact neighbourhood of $0$.
{prf:ref}`prop-toi-universal-recognition` gives the conclusion on absorbing
spaces.
:::

:::{prf:corollary} Smooth norms on additive operator images
:label: cor-toi-bv-smooth-lp

Let $1\leq p<\infty$ and let $\alpha$ be a countable ordinal. Over the real field,
the operator $S_\alpha\colon\ell^1\to\ell^p$ of
{prf:ref}`thm-toi-all-additive-universal` can be chosen so that, in addition,

$$
 S_\alpha(\ell^1)\subseteq\bigcap_{q>0}\ell^q.
$$

Its range then admits a $C^\infty$-smooth norm that locally depends on finitely
many continuous linear functionals and is arbitrarily close to the norm inherited
from $\ell^p$.
:::

:::{prf:proof}
In the proof of {prf:ref}`thm-toi-all-additive-universal`, take as the
biorthogonal system the unit vectors of $\ell^p$ and their coordinate functionals.
The coefficients of that proof satisfy $\delta_jL_j\leq2^{-j^2}$, where $L_j$ is the
norm of the $j$th coordinate functional of $T_\alpha$ for $\|\cdot\|_\alpha$. Then,
for every $x\in\ell^1$ and $q>0$,

$$
 \sum_j|(S_\alpha x)_j|^q
 \leq\|x\|_\alpha^{\,q}\sum_j2^{-qj^2}<\infty.
$$

There is a
$C^\infty$-smooth norm, locally depending on finitely many coordinates, on the
subspace $\bigcup_{0<q<p}\ell^q$ of $\ell^p$, and it can be chosen
arbitrarily close to the norm of $\ell^p$; this is given here without proof. Its
restriction to $S_\alpha(\ell^1)$ has the required properties.
:::

:::{prf:corollary} Smooth norms with a prescribed range topology
:label: cor-toi-all-compact-smooth

Let $T\colon X\to Y$ be a compact injective operator from an infinite-dimensional
separable real Banach space into a separable real Fréchet space, and let
$1\leq p<\infty$. There is an injective nuclear operator $S\colon X\to\ell^p$ with
dense range $N$ homeomorphic to $T(X)$ and contained in $\bigcap_{q>0}\ell^q$. For every
$\eta>0$, $N$ admits a norm $\nu$ that is $C^\infty$-smooth away from $0$, locally
depends on finitely many continuous linear functionals, and satisfies
$\|x\|_p\leq\nu(x)\leq(1+\eta)\|x\|_p$ for $x\in N$. Consequently, every nonzero index
of $\mathcal I_{\mathrm B}$ is the Borel index of such a range in $\ell^p$.
:::

:::{prf:proof}
{prf:ref}`lem-toi-nuclear-transfer` gives an injective nuclear operator
$S_0\colon X\to\ell^p$ with dense range $N_0$ homeomorphic to $T(X)$. Let
$D\colon\ell^p\to\ell^p$ be the diagonal operator $D(x)=(2^{-n}x_n)_n$ and $S=DS_0$.
Then $S$ is injective and nuclear, and its range $N$ is dense, as $N_0$ is dense and
$D(\ell^p)$ contains the finitely supported sequences. Since
$|(Dx)_n|\leq2^{-n}\|x\|_p$, $D(\ell^p)\subseteq\bigcap_{q>0}\ell^q$. For
$K_j=\overline{S_0(jB_X)}$ and $C_j=K_j\cap N_0$, compactness and injectivity give
$D(C_j)=D(K_j)\cap N$, and $D$ restricts to homeomorphisms of the compact sets $K_j$.
So $N_0$ and $N$ are covered by corresponding closed totally bounded pieces, and, both
being noncomplete, they are homeomorphic by
{prf:ref}`prop-toi-operator-small-universal` and the criterion used in the proof of
{prf:ref}`lem-toi-nuclear-transfer`. On $\bigcup_{0<q<p}\ell^q$ there is a $C^\infty$-smooth norm that locally depends on finitely many coordinates and is arbitrarily close to
$\|\cdot\|_p$, which is used here without proof; its restriction to $N$, rescaled, gives $\nu$.
The last assertion follows from the compact realisations of
{prf:ref}`thm-cc-banach-classification` and
{prf:ref}`rem-toi-nuclear-complexity`; see also {prf:ref}`cor-cc-banach-list`.
:::

(sec-toi-limit-universality)=
## Separable-dual domains at limit levels

At the classes $\boldsymbol\Sigma^0_{1+\lambda+1}$ with $\lambda$ a nonzero limit,
universal operator images can also be obtained with domains that have separable dual,
by summing the coding blocks of the next lemma.

:::{prf:lemma} Coding blocks with separable dual
:label: lem-toi-sr-coding

For every countable successor ordinal $\beta\geq1$ there are a countable locally compact
metrizable space $K_\beta$, the real Banach space $E_\beta=C_0(K_\beta)$, which has
separable dual, a separable Banach space $Y_\beta$, an injective operator
$U_\beta\colon E_\beta\to Y_\beta$ with dense range, and a nuclear representation
$U_\beta=\sum_jf_j\otimes y_j$ with $\sum_j\|f_j\|\|y_j\|\leq1$, and an evaluation
functional $e_\beta\in E_\beta^*$ of norm one, such that $U_\beta^{-1}$ is Borel of class
at most $\beta$ and the following holds: for every compact metrizable space $K$ and every
function $h\colon K\to[0,1]$ of Borel class at most $\beta$, there is a continuous map
$f\colon K\to Y_\beta$ with

$$
 f(K)\subseteq U_\beta(B_{E_\beta}),\qquad e_\beta\bigl(U_\beta^{-1}f(t)\bigr)=h(t)
 \quad(t\in K).
$$ (eq-toi-sr-bounded-functional-coding)

Here a function is of Borel class $\beta$ if the preimages of open sets belong to
$\boldsymbol\Sigma^0_{1+\beta}$.
:::

:::{prf:proof}
We use without proof that there are
$K_\beta$, $E_\beta$, an injective compact operator $U'_\beta$ of norm at most one into
the closure $Y'_\beta$ of its range in $c_0(K_\beta)$, with inverse of Borel class $\beta$,
and the evaluation $e_\beta$, with the coding property. As
$K_\beta$ is countable, $E_\beta^*=\ell^1(K_\beta)$ is separable. Let
$P\colon Y'_\beta\to Y_\beta$ be the injective nuclear operator with dense range of the
proof of {prf:ref}`lem-toi-nuclear-transfer`, scaled so that its nuclear series has sum
at most one, and put $U_\beta=PU'_\beta$. Composing the coding maps with $P$ does not change
the preimages, so {eq}`eq-toi-sr-bounded-functional-coding` still holds. By
{prf:ref}`lem-toi-nuclear-transfer` the range of $U_\beta$ is homeomorphic to that of
$U'_\beta$, which belongs to $\boldsymbol\Pi^0_{1+\beta+1}$ by
{prf:ref}`thm-cc-oi-saint-raymond`; as $1+\beta+1\geq3$, {prf:ref}`lem-toi-absolute`
gives $U_\beta(E_\beta)\in\boldsymbol\Pi^0_{1+\beta+1}(Y_\beta)$, and
{prf:ref}`thm-cc-oi-saint-raymond` gives the class of $U_\beta^{-1}$.
:::

:::{prf:lemma} Finite-support coding below a limit
:label: lem-toi-limit-finite-support

Let $\lambda$ be a nonzero countable limit ordinal, $K$ a compact metrizable space, and
$P\in\boldsymbol\Sigma^0_{1+\lambda+1}(K)$. There are functions $h_j\colon K\to\{0,1\}$,
$j\geq1$, each of Borel class below $\lambda$, such that $P$ is the set of $t\in K$ with
$h_j(t)=1$ for only finitely many $j$.
:::

:::{prf:proof}
As $1+\lambda=\lambda$, write $P=\bigcup_{m\geq1}\bigcap_{i\geq1}A_{m,i}$ with each
$A_{m,i}$ in $\boldsymbol\Sigma^0_\xi(K)$ for some $\xi<\lambda$. For $n\geq1$ let $r_n(t)$ be
the least $m\leq n$ with $t\in\bigcap_{i\leq n}A_{m,i}$, or $n+1$ if there is none. The
sequence $(r_n(t))_n$ is nondecreasing, as an index $m<r_n(t)$ fails one of the first $n$
tests and still fails it at stage $n+1$. It is bounded if $t\in P$, since an index passing
all tests eventually bounds it; and if it is bounded, it is eventually constant, equal to
an index passing all tests, so $t\in P$. Put $h_j(t)=1$ if $r_{j+1}(t)>r_j(t)$ and
$h_j(t)=0$ otherwise. Each $h_j$ is determined by finitely many of the $A_{m,i}$, so its
level sets are finite Boolean combinations of sets of classes below $\lambda$, which lie in
an ambiguous class below $\lambda$, as $\lambda$ is a limit. The nondecreasing integer
sequence $(r_n(t))_n$ is bounded if and only if it increases at only finitely many stages.
:::

:::{prf:theorem} Universal additive images at limit levels
:label: thm-toi-limit-additive-universal

For every nonzero countable limit ordinal $\lambda$ and every infinite-dimensional separable
real Banach space $Y$, there are a separable Banach space $X$ with separable dual and an
injective nuclear operator $T\colon X\to Y$ with dense range such that $TX$ belongs to, and
is universal for, the absolute class $\boldsymbol\Sigma^0_{1+\lambda+1}$.
:::

:::{prf:proof}
Choose an increasing sequence $(\beta_n)_{n\geq1}$ of successor ordinals cofinal in
$\lambda$, let $(E_n,Y_n,U_n,e_n)$ be the objects of {prf:ref}`lem-toi-sr-coding` for
$\beta_n$, and renorm $E_n$ by the equivalent norm $q_n(x)=|e_n(x)|+2^{-n}\|x\|$. Put

$$
 X=\Bigl(\bigoplus_n(E_n,q_n)\Bigr)_{\ell^2},\qquad
 Z=\Bigl(\bigoplus_nY_n\Bigr)_{c_0},\qquad
 T((x_n)_n)=(2^{-2n}U_nx_n)_n.
$$

As $\|U_nx\|\leq\|x\|\leq2^nq_n(x)$, the $n$th coordinate operator has norm at most
$2^{-n}$, and with respect to $q_n$ the nuclear series of $2^{-2n}U_n$ has sum at most
$2^{-n}$; so $T$ is a continuous injective nuclear operator. Its range is dense, as each
$U_n$ has dense range and the finitely supported vectors are dense in $Z$, and $X^*$, the
$\ell^2$-sum of the separable duals $E_n^*$, is separable. Put $N=TX$.

For $k,M\geq1$ let $F_{k,M}$ be the image of the closed bounded set
$\{(x_n)_{n\leq k}:\sum_{n\leq k}q_n(x_n)^2\leq M^2\}$ under the injective operator
$(x_n)_{n\leq k}\mapsto(2^{-2n}U_nx_n)_{n\leq k}$, whose inverse is Borel of class at most
$\beta_k$; by {prf:ref}`thm-cc-oi-saint-raymond`, its range is in
$\boldsymbol\Pi^0_{1+\beta_k+1}$ and the image of a closed set is relatively
$\boldsymbol\Pi^0_{1+\beta_k}$ in it, so $F_{k,M}\in\boldsymbol\Pi^0_{1+\beta_k+1}$. With
$\pi_k\colon Z\to\prod_{n\leq k}Y_n$ the projection,

$$
 N=\bigcup_{M\geq1}\bigcap_{k\geq1}\pi_k^{-1}(F_{k,M}):
$$ (eq-toi-limit-diagonal-range)

membership in all the finite images determines the preimages $x_n$, by injectivity, and the
common bound on the partial sums says that $(x_n)\in X$. As $1+\beta_k+2<\lambda$, each
intersection is in $\boldsymbol\Pi^0_\lambda(Z)$, and
$N\in\boldsymbol\Sigma^0_{\lambda+1}(Z)=\boldsymbol\Sigma^0_{1+\lambda+1}(Z)$.

For universality, let $Q=[0,1]^{\mathbb N}$, $P\in\boldsymbol\Sigma^0_{1+\lambda+1}(Q)$, and
$(h_j)$ as in {prf:ref}`lem-toi-limit-finite-support`. Choose odd integers
$n_1<n_2<\cdots$ such that $h_j$ has Borel class at most $\beta_{n_j}$, and by
{eq}`eq-toi-sr-bounded-functional-coding` continuous maps $f_{n_j}\colon Q\to Y_{n_j}$
whose preimages $x_{n_j}(t)=U_{n_j}^{-1}f_{n_j}(t)$ satisfy $\|x_{n_j}(t)\|\leq1$ and
$e_{n_j}(x_{n_j}(t))=h_j(t)$. Put $x_n(t)=0$ at the other odd $n$, choose
$v_{2j}\in E_{2j}$ with $q_{2j}(v_{2j})=1$, put $x_{2j}(t)=2^{-j}t_jv_{2j}$, and let
$\Phi(t)=(2^{-2n}U_nx_n(t))_n$. Each coordinate of $\Phi$ is continuous, and the $n$th has
norm at most $2^{-n}$, so $\Phi\colon Q\to Z$ is continuous; the even coordinates separate
the points, so $\Phi$ is an embedding of the compact space $Q$. Now
$h_j(t)\leq q_{n_j}(x_{n_j}(t))\leq h_j(t)+2^{-n_j}$ and
$\sum_jq_{2j}(x_{2j}(t))^2\leq\sum_j4^{-j}$, so $\Phi(t)\in N$ if and only if
$\sum_nq_n(x_n(t))^2<\infty$, if and only if $h_j(t)=1$ for finitely many $j$, if and only if
$t\in P$. Thus $\Phi(P)=\Phi(Q)\cap N$ is closed in $N$ and homeomorphic to $P$. As every
space of the absolute class $\boldsymbol\Sigma^0_{1+\lambda+1}$ is homeomorphic to a subset of
$Q$ of this class ({prf:ref}`thm-hilbert-cube`), $N$ is universal for it.
{prf:ref}`lem-toi-nuclear-transfer` gives an injective nuclear operator from $X$ into $Y$
with dense range homeomorphic to $N$, which has the same properties.
:::

Over $\mathbb C$ the same holds with the complexified blocks of
{prf:ref}`lem-toi-sr-coding`, $e_n$ the complex evaluation, and
$q_n=|e_n|+2^{-n}\|\cdot\|$: the coding vectors lie in the real parts, and the Borel bounds
on the finite products are preserved, as the complexification is, as a real operator, the
product of two copies of the original.

:::{prf:corollary} Absorbing additive images at limit levels
:label: cor-toi-limit-additive-absorber

For every nonzero countable limit ordinal $\lambda$, the range $N_0$ constructed in the
proof of {prf:ref}`thm-toi-limit-additive-universal`, and every range homeomorphic to it,
is a $\boldsymbol\Sigma^0_{1+\lambda+1}$-absorbing space. Moreover, there is an injective
nuclear operator from a Banach space with separable dual into a separable Banach space whose
range $N$ is universal for, and belongs to, the absolute class
$\boldsymbol\Sigma^0_{1+\lambda+1}$, and is linearly homeomorphic to $N\times N$.
:::

:::{prf:proof}
The range $N_0=T_0X_0$ is not closed, as a compact operator cannot map onto an
infinite-dimensional Banach space, so {prf:ref}`prop-toi-universal-recognition`
applies. With $X_0=(\bigoplus_k(E_k,q_k))_{\ell^2}$ and $Z_0=(\bigoplus_kY_k)_{c_0}$, let
$S\colon\ell^2(\mathbb N;X_0)\to c_0(\mathbb N;Z_0)$, $S((x_m)_m)=(m^{-2}T_0x_m)_m$. It is
injective and nuclear with dense range, its domain has separable dual, and repeating the
nuclear series of $T_0$ with the coefficients $m^{-2}$ gives a nuclear series for $S$. In
the coordinates $(m,k)$ its finite products have inverses of Borel classes below $\lambda$,
so the argument of {eq}`eq-toi-limit-diagonal-range` gives
$N=S(\ell^2(\mathbb N;X_0))\in\boldsymbol\Sigma^0_{1+\lambda+1}$; its first coordinate copy of
$N_0$ is closed in $N$, so $N$ is universal. The isomorphism $A$ of
$c_0(\mathbb N;Z_0)^2$ onto $c_0(\mathbb N;Z_0)$ with $A(y,z)_{2m}=\tfrac14y_m$ and
$A(y,z)_{2m-1}=(m/(2m-1))^2z_m$ maps $N\times N$ onto $N$, interleaving the two
square-summable sequences of preimages.
:::

This argument needs universality for closed embeddings: an exact Borel class, or
completeness for continuous reductions, does not by itself give it.

:::{prf:corollary} No additive absorbers at limit classes
:label: cor-toi-no-additive-absorber

Let $\gamma$ be a nonzero countable limit ordinal. No operator image in
$\boldsymbol\Sigma^0_{1+\gamma}$ is universal for the absolute class
$\boldsymbol\Sigma^0_{1+\gamma}$, or absorbing for it.
:::

:::{prf:proof}
By {prf:ref}`cor-cc-additive-limit`, such an operator image belongs to the absolute
class $\boldsymbol\Pi^0_{1+\xi}$ for some $\xi<\gamma$, hence to $\boldsymbol\Pi^0_\gamma$, which is
closed under passing to closed subspaces ({prf:ref}`lem-toi-closed-hereditary`). By
{prf:ref}`thm-hierarchy-proper` and {prf:ref}`lem-toi-absolute`, some space of the
absolute class $\boldsymbol\Sigma^0_\gamma$ is not in the absolute class $\boldsymbol\Pi^0_\gamma$,
so it is not homeomorphic to a closed subspace of the operator image. An absorbing space is
strongly universal, hence universal.
:::

:::{prf:remark} Compactness and absorption
:label: rem-toi-compact-absorption

Compactness of the operator does not give universality, or absorption, for the Borel class
of its range: the strong universality of {prf:ref}`prop-toi-operator-small-universal`
concerns classes $\sigma\mathcal F_{\mathrm{tb}}(N)$ that depend on $N$. There are compact injective operators with dense range whose ranges have
complexity class $\boldsymbol\Pi^0_3$, one universal for this absolute class and one not,
which is given here without proof;
so even ranges of compact operators of the same complexity class need not be homeomorphic.
:::

(sec-toi-census)=
## Counting homeomorphism types

The Borel type of an infinite-dimensional operator image does not determine its topology: there
are two operator images of $\boldsymbol\Pi^0_3\setminus\boldsymbol\Sigma^0_3$ that are not
homeomorphic, one of them universal for this absolute class and the other not. This is given
here without proof. One can therefore ask how many homeomorphism types each exact class
contains. The next proposition determines which exact classes are empty.

:::{prf:proposition} Nonempty classes
:label: prop-toi-census

For $1\leq\alpha<\omega_1$, let $m_\alpha$, $a_\alpha$, and $d_\alpha$ be the numbers of
homeomorphism types of infinite-dimensional operator images of separable Fréchet
spaces in the differences of absolute classes

$$
 \boldsymbol\Pi^0_{1+\alpha}\setminus\boldsymbol\Sigma^0_{1+\alpha},\qquad
 \boldsymbol\Sigma^0_{1+\alpha}\setminus\boldsymbol\Pi^0_{1+\alpha},\qquad
 \mathrm D(\boldsymbol\Pi^0_{1+\alpha})\setminus(\boldsymbol\Pi^0_{1+\alpha}\cup\boldsymbol\Sigma^0_{1+\alpha}),
$$

respectively. With $\lambda$ a nonzero countable limit ordinal and $\beta\geq1$,

$$
\begin{array}{c|ccc}
 \alpha & m_\alpha & a_\alpha & d_\alpha\\ \hline
 1 & 1 & 1 & 1\\
 2 & \geq2 & \geq1 & \geq1\\
 \beta+2 & \geq1 & \geq1 & \geq1\\
 \lambda & \geq1 & 0 & 0\\
 \lambda+1 & 0 & \geq1 & \geq1
\end{array}
$$

For operators between Banach spaces the same table holds, except that $m_\lambda=0$.
The lower bounds are not asserted to be sharp.
:::

:::{prf:proof}
The first row, with the models $s=(-1,1)^{\mathbb N}$,
$\Sigma$, and $\Sigma\times s$, all of which are ranges of operators between Banach
spaces, and the bound $m_2\geq2$ are given here without proof. For $\alpha\geq1$, a
subspace of a Polish space belongs to one of these absolute classes exactly when it
belongs to the corresponding class of the Polish space, by
{prf:ref}`lem-toi-absolute`, except for the absolute class $\boldsymbol\Sigma^0_2$ of
$\sigma$-compact spaces, which is contained in the relative class.

If $N$ is an operator image in $\boldsymbol\Sigma^0_\lambda=\boldsymbol\Sigma^0_{1+\lambda}$,
it belongs to $\boldsymbol\Pi^0_{1+\xi}\subseteq\boldsymbol\Pi^0_\lambda$ for some
$\xi<\lambda$ ({prf:ref}`cor-cc-additive-limit`), so $a_\lambda=0$. An operator
image in $\boldsymbol\Pi^0_{1+\lambda+1}$ belongs to $\boldsymbol\Pi^0_{1+\lambda}$, which is
contained in $\boldsymbol\Sigma^0_{1+\lambda+1}$, by
{prf:ref}`thm-bdp-restrictions`(1); so $m_{\lambda+1}=0$, and, as
$\mathrm D(\boldsymbol\Pi^0_{1+\lambda})\subseteq\boldsymbol\Pi^0_{1+\lambda+1}$, also
$d_\lambda=0$. For operators from Banach spaces,
{prf:ref}`thm-bdp-restrictions`(2) excludes the exact class
$\boldsymbol\Pi^0_{1+\lambda}$, so $m_\lambda=0$.

The remaining positive entries, at $\alpha\geq2$, are complexity classes of ranges
of nuclear operators between Banach spaces given by {prf:ref}`cor-cc-banach-list`,
by the table of fractional indices ({prf:ref}`def-cc-fractional-classes`): for
$\alpha=\beta+2$ with $\beta\geq0$, the class $\boldsymbol\Pi^0_{1+\alpha}$ is
$\Gamma_{\beta+1}$; for $\alpha=\gamma+1$, the class $\boldsymbol\Sigma^0_{1+\alpha}$ is
$\Gamma_{\gamma+1/2}$ when $\gamma$ is zero or a limit and the additive component of
$\Gamma_{\gamma+1/2-\varepsilon}$ when $\gamma$ is a successor, and
$\mathrm D(\boldsymbol\Pi^0_{1+\alpha})$ is $\Gamma_{\gamma+1/2+\varepsilon}$ when $\gamma$ is
zero or a limit and $\Gamma_{\gamma+1/2}$ when $\gamma$ is a successor; all these indices
lie in $\mathcal I_{\mathrm B}$. For a limit $\lambda$, an operator image of exact class
$\boldsymbol\Pi^0_{1+\lambda}$ between Fréchet spaces is given by
{prf:ref}`thm-cc-frechet-classification`, with the index $\lambda$.
:::

This does not decide the remaining counts. In particular, constructing another range
of class $\boldsymbol\Pi^0_4\setminus\boldsymbol\Sigma^0_4$ does not show $m_3\geq2$ without a
topological invariant that separates it from the universal one.

(sec-toi-prehilbert)=
## Pairs, factors, and pre-Hilbert models

A *pre-Hilbert space* is a real or complex inner product space, not necessarily complete, with
its norm topology. It is not known whether every operator image between separable Banach spaces
is homeomorphic to a pre-Hilbert space. The results below show it under additional hypotheses,
and describe the pairs formed by a Banach space and a universal additive operator image in it.

:::{prf:proposition} Relative compact tests and uniqueness of pairs
:label: prop-toi-additive-universal-pairs

Let $\alpha$ be a countable ordinal and $\Gamma$ the absolute class
$\boldsymbol\Sigma^0_{1+\alpha+1}$. For $i=1,2$ let $F_i$ be an infinite-dimensional separable
Banach space and $N_i\subseteq F_i$ a dense noncomplete range of a compact operator from a
separable Banach space, with $N_i\in\Gamma$ and $N_i$ universal for $\Gamma$. Then:

- (i) for every compact metrizable space $K$, every $P\in\Gamma(K)$, every closed
  $B\subseteq K$, every open cover $\mathcal U$ of $F_i$, and every continuous map
  $f\colon K\to F_i$ such that $f|_B$ is a $Z$-embedding with
  $(f|_B)^{-1}(N_i)=B\cap P$, there is a $Z$-embedding $g\colon K\to F_i$ extending
  $f|_B$, with $g^{-1}(N_i)=P$, such that $f(t)$ and $g(t)$ lie in a common member of
  $\mathcal U$ for every $t\in K$;
- (ii) there is a homeomorphism $h\colon F_1\to F_2$ with $h(N_1)=N_2$; in particular
  $F_1\setminus N_1$ and $F_2\setminus N_2$ are homeomorphic.

This applies to the pairs given by {prf:ref}`thm-toi-all-additive-universal`.
:::

:::{prf:proof}
By {prf:ref}`prop-toi-universal-recognition`, $N_i$ is strongly $\Gamma$-universal and
$\Gamma$-absorbing, and as a convex subset of a normed space it is an absolute retract. The
inclusion $N_i\subseteq F_i$ is homotopy dense: by density and partitions of unity there are
continuous maps $p_n\colon F_i\to N_i$ with $\|p_n(x)-x\|<2^{-n}$, and interpolating linearly
between $p_n$ and $p_{n+1}$ on $[2^{-n-1},2^{-n}]$, using $p_1$ on $[1/2,1]$ and the
identity at time $0$, gives a homotopy that is continuous at time $0$ by the uniform
estimates and maps into $N_i$ at positive times, by linearity of $N_i$. The class $\Gamma$ is
closed under homeomorphisms, closed subspaces, and products with $[0,1]$ and $2^{\mathbb N}$,
each of its members lies in a compact metrizable space of $\Gamma$, and adding a
$\sigma$-compact subset to a subset of $\Gamma$ of a compact metrizable space stays in
$\Gamma$, also for $\alpha=0$. For classes with these properties, and as $F_i$ is a Polish absolute retract containing
all compact metrizable spaces, (i) follows from the strong
universality of $N_i$; this step is given here without proof. If $N_i=T_iE_i$ with $T_i$ compact, then $N_i$ is
contained in the union of the compact sets $\overline{T_i(mB_{E_i})}$, which belong to
$\Gamma$. Each $F_i$ is homeomorphic to $\ell^2$, and so to the pseudo-interior
$(-1,1)^{\mathbb N}$ of the Hilbert cube; transported to a common
copy of it, the pairs satisfy the hypotheses of a uniqueness theorem for absorbing pairs, used
here without proof, which
gives (ii).
:::

In (i), $K$ may be a product $L\times K_0$ of compact metrizable spaces and $P$ any set of
$\Gamma(L\times K_0)$, so the embeddings may depend continuously on a compact parameter.

:::{prf:corollary} Squares and retracts of additive universal images
:label: cor-toi-additive-pair-factors

For every pair $(F,N)$ as in {prf:ref}`prop-toi-additive-universal-pairs`, there is a
homeomorphism of $F\times F$ onto $F$ mapping $N\times N$ onto $N$, and $R\times N$ is
homeomorphic to $N$ for every retract $R$ of $N$.
:::

:::{prf:proof}
The class $\Gamma$ is closed under finite products, so $N\times N\in\Gamma$, and the closed
copy $N\times\{0\}$ makes it $\Gamma$-universal; it is a dense noncomplete range of a compact
operator in $F\times F$. {prf:ref}`prop-toi-additive-universal-pairs` applies to
$(F,N)$ and $(F\times F,N\times N)$. The space $N$ is a separable metrizable linear absolute
retract and a $\sigma Z_\omega$-space ({prf:ref}`prop-toi-operator-small-universal`)
homeomorphic to its square, so the factor theorem for such spaces, used here without proof, gives $R\times N\cong N$.
:::

:::{prf:proposition} Retracts of countable powers
:label: prop-toi-operator-power-factors

Let $N$ be a noncomplete operator image of a separable Fréchet space. Every retract $R$ of
$N^{\mathbb N}$ satisfies $R\times N^{\mathbb N}\cong N^{\mathbb N}$.
:::

:::{prf:proof}
The space $N^{\mathbb N}$ is separable, metrizable, and locally convex, hence an absolute
retract. Write $N=\bigcup_mZ_m$ with $Z_m$ a $Z_\omega$-set
({prf:ref}`prop-toi-operator-small-universal`). The closed sets
$Z_m\times N^{\mathbb N\setminus\{0\}}$ cover $N^{\mathbb N}$ and are $Z_\omega$-sets: change
the first coordinate of a map from a cube so that it misses $Z_m$. So $N^{\mathbb N}$ is a
$\sigma Z_\omega$-space, and reindexing gives $(N^{\mathbb N})^2\cong N^{\mathbb N}$. The factor
theorem for linear absolute retracts that are $\sigma Z_\omega$-spaces homeomorphic to their
square, used here without proof, gives the assertion.
:::

:::{prf:proposition} Square-stable operator images are pre-Hilbert
:label: prop-toi-square-stable-prehilbert

Let $N$ be an operator image of a separable Fréchet space. If $N$ is homeomorphic to
$N\times N$, then $N$ is homeomorphic to a pre-Hilbert space. For every operator image $N$,
the space $N^{\mathbb N}$ is homeomorphic to a pre-Hilbert space.
:::

:::{prf:proof}
If $N$ is complete, it is a separable Fréchet space, homeomorphic to a Euclidean space or
to $\ell^2$. Otherwise $N$ is a metrizable locally convex space, hence an absolute retract,
and its completion is an infinite-dimensional separable Fréchet space, which is not locally
compact; so $N$ has the strong discrete approximation property, and it is a $\sigma Z_\omega$-space
({prf:ref}`prop-toi-operator-small-universal`). Regarding $N$ as a closed convex subset
of the linear metric space $N$, the criterion for square-stable spaces, used here without proof, gives a pre-Hilbert model. If $N=TX$, then
$N^{\mathbb N}$ is the range of $T^{\mathbb N}\colon X^{\mathbb N}\to Y^{\mathbb N}$, an
operator image homeomorphic to its square by interlacing coordinates, and the first assertion
applies. For a complex model, apply this to the underlying real spaces: if $E$ is a real
pre-Hilbert model, $E\oplus iE$ is a complex one, homeomorphic to $N\times N\cong N$.
:::

This does not decide whether every operator image is homeomorphic to a pre-Hilbert space: a
counterexample would have to fail square stability, and a pre-Hilbert model of $N^{\mathbb N}$
gives none for $N$.

:::{prf:proposition} Pre-Hilbert models at the level $\boldsymbol\Pi^0_3$
:label: prop-toi-pi3-prehilbert-domain-cases

Let $T\colon X\to Y$ be an injective operator between separable Banach spaces with
$TX\in\boldsymbol\Pi^0_3(Y)$. Then $TX$ is homeomorphic to a pre-Hilbert space if
(i) $X$ has the Radon–Nikodym property, or (ii) $X$ is complemented in
$X^{**}$, or (iii) $X$ is $c_0$ or $C(K)$ for a countable compact metrizable space
$K$, or (iv) $X$ is a Banach lattice and $T$ is weakly compact.
:::

:::{prf:proof}
A closed range is homeomorphic to a Euclidean space or to $\ell^2$. Otherwise replace $Y$ by
$\overline{TX}$. If $T$ is a $G_\delta$-embedding, that is, if the images of the closed
bounded sets are $G_\delta$ sets, its
range is in $\mathrm D(\boldsymbol\Pi^0_2)$ and is homeomorphic to $\ell^2$, $\Sigma$, or
$\Sigma\times\ell^2$, which have pre-Hilbert models. If not, the range is homeomorphic to
$\Sigma^{\mathbb N}$ in each of the cases (i)– (iv). Both facts are given here without proof. The space $\Sigma^{\mathbb N}$ is homeomorphic to a
pre-Hilbert space, by {prf:ref}`prop-toi-square-stable-prehilbert` applied to an
operator image homeomorphic to $\Sigma$, such as the range $S_0(\ell^1)$ of
{prf:ref}`thm-toi-all-additive-universal`.
:::

:::{prf:proposition} A quotient estimate giving a topological splitting
:label: prop-toi-range-topological-splitting

Let $T\colon X\to Y$ be an injective operator between separable Banach spaces, $X_1$ a closed
subspace of $X$, and $q\colon X\to X/X_1$ the quotient map, and suppose that
$\|qx\|\leq C\|Tx\|$ for all $x\in X$ and some $C<\infty$. Then, with the topologies induced
by $Y$, $T(X)$ is homeomorphic to $T(X_1)\times(X/X_1)$. Consequently, if $T(X_1)$ is
homeomorphic to a pre-Hilbert space, so is $T(X)$; this holds in particular if $T|_{X_1}$ is
compact. If $T$ itself is compact, the estimate forces $X/X_1$ to be finite-dimensional.
:::

:::{prf:proof}
The estimate makes $Q\colon T(X)\to X/X_1$, $Q(Tx)=qx$, continuous and linear. By the
Bartle–Graves theorem, $q$ has a continuous right inverse
$s\colon X/X_1\to X$, not necessarily linear. The maps $y\mapsto(y-Ts(Qy),Qy)$ and
$(z,u)\mapsto z+Ts(u)$ are continuous and mutually inverse between $T(X)$ and
$T(X_1)\times(X/X_1)$. A separable Banach space is homeomorphic to a Euclidean space or to
$\ell^2$, which is used here without proof, and a product of pre-Hilbert spaces is pre-Hilbert. If
$X_1$ is finite-dimensional the assertion is immediate; if $T|_{X_1}$ is compact and $X_1$
infinite-dimensional, its range is homeomorphic to the range of a nuclear operator into
$\ell^2$ ({prf:ref}`lem-toi-nuclear-transfer`), a pre-Hilbert space. Finally, $Q$ extends to
a bounded operator on $\overline{T(X)}$, so if $T$ is compact, the quotient map $q=QT$ is
compact and surjective, and its range is finite-dimensional.
:::

The estimate is an additional hypothesis, which holds for instance for $T=A\oplus B$ on
$X_1\oplus X_2$, with $A$ compact and $B$ bounded below, into separate summands of the target.
Two direct criteria are also available. An infinite-dimensional normed space that is a
$\sigma Z_\omega$-space and is homeomorphic to its square is homeomorphic to the span of a
subset of a linearly independent compact subset of $\ell^2$; and every separable metrizable
locally convex space that is a countable union of totally bounded sets is homeomorphic to a
pre-Hilbert space, which applies to the ranges of compact operators. Both criteria are given
here without proof.

:::{prf:proposition} A test from the adjoint
:label: prop-toi-adjoint-saturation-test

Let $T\colon X\to Y$ be an operator between separable Banach spaces, $E=X/\ker T$, and
$S\colon E\to Y$ the induced injection. Put $C_T=\overline{S(B_E)}$ and
$Z_T=\bigcup_mmC_T$. Then

$$
 Z_T=\{y\in Y:\text{there is }c<\infty\text{ with }|y^*(y)|\leq c\|S^*y^*\|\text{ for all }
 y^*\in Y^*\},
$$

and $T(X)\in\mathrm D(\boldsymbol\Pi^0_2)(Y)$ if and only if $T(X)$ is a relative $G_\delta$
subset of $Z_T$.
:::

:::{prf:proof}
By the Hahn–Banach theorem, applied to the closed absolutely convex set $C_T$, $y\in C_T$ if
and only if $|y^*(y)|\leq\|S^*y^*\|$ for every $y^*$; scaling gives the formula for $Z_T$, a
countable union of closed sets. So a relative $G_\delta$ subset of $Z_T$ is in
$\mathrm D(\boldsymbol\Pi^0_2)(Y)$. Conversely, let $H=S(E)=A\cap G$ with $G$ a $G_\delta$ set
and $A=\bigcup_nF_n$, the $F_n$ closed. The closed sets $S^{-1}(F_n)$ cover $E$, so by the
Baire category theorem $x_0+\rho B_E\subseteq S^{-1}(F_n)$ for some $x_0$, $\rho>0$, and $n$,
and $Sx_0+\rho C_T\subseteq F_n$. Let
$G_m=(Y\setminus mC_T)\cup\{y:Sx_0+(\rho/m)y\in G\}$ and $\widetilde G=\bigcap_mG_m$, a
$G_\delta$ set. By linearity $H\subseteq Z_T\cap\widetilde G$; and if $y$ lies in the right
side and $y\in mC_T$, then $Sx_0+(\rho/m)y$ lies in $G$ and in $F_n\subseteq A$, hence in $H$,
and $y\in H$. So $H=Z_T\cap\widetilde G$.
:::

(sec-toi-avoidance)=
## Haar-meagre sets and spaceability

A Borel subset $A$ of an abelian Polish group $G$ is *Haar-meagre* if there are a
compact metrizable space $K$ and a continuous map $f\colon K\to G$ such that $f^{-1}(A+g)$ is
meagre in $K$ for every $g\in G$; a subset $A$ of a topological vector space is *spaceable*
if $A\cup\{0\}$ contains a closed infinite-dimensional linear subspace.

:::{prf:proposition} Ranges of Banach spaces in $\mathbb R^{\mathbb N}$
:label: prop-toi-haar-meager-obstruction

The range of every operator from a Banach space into $\mathbb R^{\mathbb N}$ is contained in a
countable union of compact Haar-meagre sets. Consequently a Borel linear subspace of
$\mathbb R^{\mathbb N}$ which cannot be
covered by countably many closed Haar-meagre sets is not such a range. Such subspaces exist,
which is given here without proof.
:::

:::{prf:proof}
If $T\colon X\to\mathbb R^{\mathbb N}$ is an operator from a Banach space, its coordinates are
bounded on $B_X$, so $K=\overline{T(B_X)}$ is compact and $T(X)\subseteq\bigcup_mmK$. Every
compact $L\subseteq\mathbb R^{\mathbb N}$ is Haar-meagre: with bounds $|z_n|\leq M_n$ on $L$,
let $f\colon2^{\mathbb N}\to\mathbb R^{\mathbb N}$, $f(x)_n=(2M_n+1)x_n$; the preimage of a
translate of $L$ has at most one point, as the two values of each coordinate are farther apart
than the diameter of the coordinate of $L$, and so is meagre.
:::

:::{prf:proposition} Extending finite-dimensional avoidance
:label: prop-toi-finite-avoidance

Let $Y$ be a separable Fréchet space, $N\subseteq Y$ a nonclosed operator image, and
$L\subseteq Y$ a finite-dimensional subspace with $L\cap N=\{0\}$. There is a closed
infinite-dimensional subspace $W\subseteq Y$ with $L\subseteq W$ and $W\cap N=\{0\}$. The
same holds if $N$ is the nonclosed span of countably many ranges of operators from Banach
spaces.
:::

:::{prf:proof}
Let $N=T(X)$ and $q\colon Y\to Y/L$ be the quotient map. If $qN$ were closed, $N+L$ would be
closed, and $(x+\ker T,l)\mapsto Tx+l$ would be a continuous bijection of
$(X/\ker T)\oplus L$ onto $N+L$, an isomorphism by the open mapping theorem
({prf:ref}`cor-open-mapping`), and $N$ would be closed. So $qN$ is a nonclosed range. We use without proof that the complement of a nonclosed
range is spaceable,
and that the same holds for a nonclosed span of countably many ranges of
operators from Banach spaces. So there is a closed infinite-dimensional
$V\subseteq Y/L$ with $V\cap qN=\{0\}$; take $W=q^{-1}(V)$. For a span $N$ of countably many
ranges, let $N_k$ be the partial sums. If $N+L$ were closed, then $N+L=N_k+L$ for some $k$,
again a fact used here without proof, hence $N=N_k$,
as $L\cap N=\{0\}$, and the argument above would make $N$ closed. So $qN$ is not closed, and
there is $V$ as before.
:::

:::{prf:example} Arbitrary families of ranges
:label: ex-toi-arbitrary-family-spaceability

Let $f$ be a discontinuous linear functional on an infinite-dimensional real Banach space $H$
and $Y=\ker f$, a dense proper hyperplane. For $y\in Y$, the map $t\mapsto ty$ from
$\mathbb R$ to $H$ is continuous, and the span of all these ranges is $Y$. A linear subspace
$L$ with $L\cap Y=\{0\}$ is mapped injectively into $\mathbb R$ by $f$, so $\dim L\leq1$, and
$H\setminus Y$ is not spaceable. So countability is needed in
{prf:ref}`prop-toi-finite-avoidance`.
:::

(sec-toi-terminal)=
## Terminal models and partial universality

The constructions below give two operator images of complexity class
$\mathrm D(\boldsymbol\Pi^0_3)$ whose first Solecki subspaces, the terminal stages, carry them
with different relative classes, and an operator image of complexity class
$\boldsymbol\Pi^0_4$ with a partial universality property. The Solecki subgroups are those of
{prf:ref}`def-cc-solecki-subgroups`.

(sec-toi-terminal-ranges)=
### Two terminal range spaces

:::{prf:definition} The rotation range
:label: def-toi-rotation-range

Fix an irrational $\theta$, let $R(z)=e^{2\pi i\theta}z$ on the circle $\mathbb T$, and put

$$
 D_{\mathbb R}f=f-f\circ R,\qquad M_{\mathbb R}=D_{\mathbb R}\bigl(C(\mathbb T,\mathbb R)\bigr),
 \qquad E_{\mathbb R}=\overline{M_{\mathbb R}}\subseteq C(\mathbb T,\mathbb R).
$$
:::

:::{prf:lemma} The rotation terminal range
:label: lem-toi-rotation-terminal

The space $M_{\mathbb R}$ is a proper dense Banach subspace of $E_{\mathbb R}$ of complexity
class $\boldsymbol\Sigma^0_2$ in $E_{\mathbb R}$.
:::

:::{prf:proof}
The kernel of $D_{\mathbb R}$ consists of the constants, so $M_{\mathbb R}$ is the range of the
induced injective operator on $C(\mathbb T,\mathbb R)/\mathbb R1$. By the Gottschalk–Hedlund
theorem ({prf:ref}`thm-gottschalk-hedlund`), as every orbit of $R$ is dense,

$$
 M_{\mathbb R}=\bigcup_{m\geq1}\Bigl\{g\in E_{\mathbb R}:
 \Bigl|\sum_{k=0}^{N-1}g(R^kw)\Bigr|\leq m\text{ for all }w\in\mathbb T,\ N\geq1\Bigr\},
$$

a countable union of closed sets. It is not closed: for integers $q_j$ with
$e^{2\pi iq_j\theta}\to1$ and $f_j(z)=\operatorname{Re}(z^{q_j})$, the distance of $f_j$ to the
constants is $1$, while $\|D_{\mathbb R}f_j\|\leq|1-e^{2\pi iq_j\theta}|\to0$, so the induced
operator is not bounded below. So $M_{\mathbb R}$ is proper and dense in $E_{\mathbb R}$, and by
{prf:ref}`lem-cc-closed-image` it is not $G_\delta$; its complexity class is therefore
$\boldsymbol\Sigma^0_2$.
:::

:::{prf:definition} The split-point test space
:label: def-toi-split-test-space

For $x=(x_n)_{n\geq1}\in c_0$, put $y_0(x)=0$, $y_n(x)=nx_n$, and
$\delta_n(x)=y_n(x)-y_{n-1}(x)$ for $n\geq1$, and let

$$
 \mathcal H=\Bigl\{x\in c_0:y_n(x)\to0,\ \sum_{n\geq1}|\delta_n(x)|<\infty\Bigr\}.
$$
:::

:::{prf:lemma} The split-point test space
:label: lem-toi-split-test-space

The space $\mathcal H$ is a dense Banach subspace of $c_0$ of complexity class
$\mathrm D(\boldsymbol\Pi^0_2)$ in $c_0$.
:::

:::{prf:proof}
The set $\mathcal B$ where $\sum_n|\delta_n(x)|<\infty$ is a countable union of closed sets,
by boundedness of the partial sums, and the condition that $0$ is a cluster point of
$(y_n(x))_n$ is $G_\delta$; on $\mathcal B$ the sequence $(y_n(x))$ converges, so $\mathcal H$
is the intersection of the two, in $\mathrm D(\boldsymbol\Pi^0_2)(c_0)$. The norm
$\|x\|_{\mathcal H}=\|x\|_\infty+\sup_n|nx_n|+\sum_n|\delta_n(x)|$ is complete, and
$x\mapsto(\delta_n(x))_n$ is an isomorphism onto the closed hyperplane
$\{a\in\ell^1:\sum_na_n=0\}$, with inverse $x_n=n^{-1}\sum_{k\leq n}a_k$; so $\mathcal H$ is a
separable Banach space continuously included in $c_0$. If $\mathcal H$ were a countable union
of closed subsets of $c_0$, the Baire category theorem in $\mathcal H$ would give a closed
$F\subseteq\mathcal H$ of $c_0$, $h\in\mathcal H$, and $r>0$ with $h+B_{\mathcal H}(r)\subseteq F$.
The sequences $x^{(N)}$ with $x^{(N)}_n=1/n$ for $n\leq N$ and $0$ otherwise have
$\|x^{(N)}\|_{\mathcal H}\leq4$, so $(r/8)x^{(N)}\in F-h$; they converge in $c_0$ to
$(r/(8n))_n\notin\mathcal H$, contrary to the closedness of $F-h$. The finitely supported
sequences lie in $\mathcal H$, which is therefore a proper dense, hence nonopen, subgroup of
$c_0$. As $\mathcal H\in\mathrm D(\boldsymbol\Pi^0_2)(c_0)\subseteq\boldsymbol\Pi^0_3(c_0)$,
{prf:ref}`thm-cc-solecki-minimality` gives $s^{\mathcal H}_1(c_0)=\mathcal H$, while
$s^{\mathcal H}_0(c_0)=c_0$; so $\mathcal H$ has Solecki rank $1$, and
{prf:ref}`thm-cc-solecki-rank-classes` gives the complexity class
$\mathrm D(\boldsymbol\Pi^0_2)$, as $\mathcal H\notin\boldsymbol\Sigma^0_2(c_0)$.
:::

:::{prf:definition} The split-point range
:label: def-toi-split-point

Choose distinct odd primes $q_n\geq7$, $n\geq1$, increasing so fast that

$$
 \frac{(2n-1)|1-e^{2\pi i/q_n}|}{1+\cos(\pi/q_n)}\leq2^{-n}.
$$ (eq-toi-split-prime-growth)

Let $G=\prod_n\mathbb Z/q_n\mathbb Z$, $\widetilde K=G\times\mathbb Z/2\mathbb Z$, and $\kappa$ the
translation of $\widetilde K$ by $((1,1,\dots),1)$, a minimal homeomorphism by the Chinese
remainder theorem. Put $\xi^+=((0,0,\dots),0)$, $\xi^-=(((q_n-1)/2)_n,0)$,

$$
 C_\varepsilon=\{F\in C(\widetilde K,\mathbb R):F(\xi^+)=F(\xi^-)\},\qquad
 D_\varepsilon F=F-F\circ\kappa,\qquad M_\varepsilon=D_\varepsilon(C_\varepsilon),
$$

and $E_\varepsilon=\overline{M_\varepsilon}\subseteq C(\widetilde K,\mathbb R)$. For
$g\in E_\varepsilon$ let $Q(g)=\sup_{w,m}|\sum_{j<m}g(\kappa^jw)|$. Let $P_N$ be the conditional
expectation onto the functions of the first $N$ prime coordinates and the colour coordinate,
and $L_N$ the inverse of $D_\varepsilon$ on the mean-zero functions of that finite quotient,
modulo constants, and put $b_N(g)=(L_NP_Ng)(\xi^+)-(L_NP_Ng)(\xi^-)$; this is defined, as every
$g\in E_\varepsilon$ has Haar mean zero, being a limit of coboundaries.
:::

:::{prf:lemma} The split-point terminal range
:label: lem-toi-split-terminal

The space $M_\varepsilon$ is a proper dense Banach subspace of $E_\varepsilon$ of complexity
class $\mathrm D(\boldsymbol\Pi^0_2)$ in $E_\varepsilon$.
:::

:::{prf:proof}
By the Gottschalk–Hedlund theorem ({prf:ref}`thm-gottschalk-hedlund`) and the
uniqueness of transfer functions modulo constants,

$$
 M_\varepsilon=\{g\in E_\varepsilon:Q(g)<\infty\text{ and }b_N(g)\to0\}:
$$ (eq-toi-split-terminal-range)

if $g=D_\varepsilon F$, the cocycle sums telescope and
$b_N(g)=(P_NF)(\xi^+)-(P_NF)(\xi^-)\to F(\xi^+)-F(\xi^-)$; conversely, bounded sums give
$g=D_\varepsilon F$ with $F$ continuous, and the vanishing limit says $F\in C_\varepsilon$. The
sets $\{Q\leq m\}$ are closed, so $\{Q<\infty\}$ is a countable union of closed sets, on which
$(b_N(g))$ converges, so that the condition that $0$ is a cluster point is $G_\delta$; thus
$M_\varepsilon\in\mathrm D(\boldsymbol\Pi^0_2)(E_\varepsilon)$. For exactness, let
$\varphi_n(z,i)=\cos(2\pi z_n/q_n)$, $\rho_n=1+\cos(\pi/q_n)$, and
$r(x)=\sum_n\rho_n^{-1}\delta_n(x)D_\varepsilon\varphi_n$ for $x\in c_0$. By
{eq}`eq-toi-split-prime-growth`, $r\colon c_0\to E_\varepsilon$ is continuous, and finitely
supported sequences are mapped into $M_\varepsilon$. Conditional expectation and the
independence of the prime coordinates give

$$
 b_N(r(x))=Nx_N,\qquad Q(r(x))=\sum_n|\delta_n(x)|,
$$ (eq-toi-split-coding)

the second with the value $+\infty$ allowed: finite partial sums have oscillation
$\sum_{n\leq N}|\delta_n(x)|$; if $Q(r(x))<\infty$, the Gottschalk–Hedlund theorem gives a
transfer function, and conditional expectation bounds these oscillations uniformly; if the
sum is finite, the transfer series converges uniformly, its oscillation is the sum by
independence, and minimality identifies it with $Q(r(x))$. So $r^{-1}(M_\varepsilon)=\mathcal H$,
and $M_\varepsilon$ is not a countable union of closed sets, by
{prf:ref}`lem-toi-split-test-space`. It is a Banach subspace for the quotient norm of
$C_\varepsilon/\mathbb R1$, the kernel of $D_\varepsilon$ on $C_\varepsilon$ being the constants by
minimality; it is dense by definition and proper by the reduction. As in the proof of
{prf:ref}`lem-toi-split-test-space`, {prf:ref}`thm-cc-solecki-minimality`
and {prf:ref}`thm-cc-solecki-rank-classes` give it Solecki rank $1$ and the complexity class
$\mathrm D(\boldsymbol\Pi^0_2)$.
:::

:::{prf:definition} One-chain suspensions
:label: def-toi-one-chain

Let $Y$ be a nonzero separable Banach space, $E\subseteq Y$ a closed subspace, and $B\subseteq E$
a proper dense Banach subspace. For $d=(d_k)\in c_0(\mathbb N;Y)$ put $S_0(d)=0$ and
$S_n(d)=\sum_{k<n}d_k$, and let

$$
 X(Y)=c_0(\mathbb N;Y),\quad
 P(E)=\{d\in X(Y):S_n(d)\text{ converges to some }g_d\in E\},\quad
 N(B)=\{d\in P(E):g_d\in B\},
$$

with the norms $\|d\|_{P(E)}=\sup_n\|S_n(d)\|$ on $P(E)$ and $\|d\|_{P(E)}+\|g_d\|_B$ on
$N(B)$. Let $\Lambda\colon P(E)\to E$, $\Lambda(d)=g_d$, and $\iota\colon E\to P(E)$,
$\iota(g)=(g,0,0,\dots)$.
:::

:::{prf:proposition} One-chain suspension
:label: prop-toi-one-chain-suspension

In {prf:ref}`def-toi-one-chain`, $s^{N(B)}_1(X(Y))=P(E)$, with the norm topology of
$P(E)$, and $N(B)=\Lambda^{-1}(B)$, $B=\iota^{-1}(N(B))$; so for every class $\Gamma$ of the
Borel hierarchy or of {prf:ref}`def-cc-complexity-class`, $N(B)\in\Gamma(P(E))$ if and
only if $B\in\Gamma(E)$, and $N(B)$ has in $P(E)$ the complexity class that $B$ has in $E$. If
the complexity class of $B$ in $E$ is
$\boldsymbol\Sigma^0_2$ or $\mathrm D(\boldsymbol\Pi^0_2)$, then $N(B)$ has Solecki rank $2$ in
$X(Y)$, and complexity class $\mathrm D(\boldsymbol\Pi^0_3)$ there.
:::

:::{prf:proof}
The partial-sum map identifies $P(E)$ with a closed subspace of the Banach space of convergent
sequences in $Y$ with limit in $E$, so its norm is complete and the inclusion into $X(Y)$ is
continuous; $d\mapsto(d,g_d)$ identifies $N(B)$ with the closed subspace
$\{(d,b):\Lambda(d)=b\}$ of $P(E)\times B$. The uniform Cauchy condition on $(S_n(d))$ and
$\operatorname{dist}(S_n(d),E)\to0$ show that $P(E)\in\boldsymbol\Pi^0_3(X(Y))$. The range
$N(B)$ is dense in $X(Y)$: keep the coordinates of $d$ below $m$, add $L$ copies of
$-S_m(d)/L$, and then zeros; the result has sum $0$, lies in $N(B)$, and tends to $d$ as $m$
and then $L$ grow. The same return ramps give
$B_{P(E)}(r)\subseteq\overline{B_{N(B)}(r)}$, the closure in $X(Y)$, for every $r>0$. Also
$N(B)$ is dense in $P(E)$: if $b_j\to g_d$ with $b_j\in B$, then
$d-\iota(g_d-b_j)\in N(B)$ tends to $d$. So for $p\in P(E)$ and $r>0$ there is $b\in N(B)$ with
$p-b\in B_{P(E)}(r)\subseteq\overline{B_{N(B)}(r)}$, and $p$ lies in
$b+\overline{B_{N(B)}(r)}$, one of the sets in the formula for $s_1$ in
{prf:ref}`def-cc-solecki-subgroups`; so $P(E)\subseteq s^{N(B)}_1(X(Y))$, and the reverse
inclusion holds by minimality ({prf:ref}`thm-cc-solecki-minimality`), the Polish topology
being the norm topology by uniqueness. The identities for $\Lambda$ and $\iota$ are immediate,
and they transfer membership and nonmembership in each Borel class.

The stage is strict: for $y\neq0$ the sequence $(y/(k+1))_k$ lies in $X(Y)\setminus P(E)$. If
the complexity class of $B$ is $\boldsymbol\Sigma^0_2$ or $\mathrm D(\boldsymbol\Pi^0_2)$, then $N(B)$
is a proper dense member of $\mathrm D(\boldsymbol\Pi^0_2)(P(E))\subseteq\boldsymbol\Pi^0_3(P(E))$,
so $s^{N(B)}_2(X(Y))=s^{N(B)}_1(P(E))=N(B)$ by {prf:ref}`thm-cc-solecki-minimality`, and
the Solecki rank is $2$. As $N(B)\in\mathrm D(\boldsymbol\Pi^0_2)(P(E))$,
{prf:ref}`thm-cc-solecki-rank-classes` makes the complexity class $\boldsymbol\Sigma^0_3$ or
$\mathrm D(\boldsymbol\Pi^0_3)$, and the latter unless $N(B)\in\boldsymbol\Sigma^0_3(X(Y))$. To exclude $\boldsymbol\Sigma^0_3$, fix $y\neq0$ and for
$a\in[0,1]^{\mathbb N}$ let $d(a)$ consist, for $n=1,2,\dots$, of $n$ increments $a_ny/n$
followed by $n$ increments $-a_ny/n$. This is continuous into $c_0(\mathbb N;Y)$, the
increments of block $n$ having norm at most $\|y\|/n$; the partial sums return to $0$ after
each block and reach $a_ny$ in it, so they converge, then to $0\in B$, if and only if
$a_n\to0$. The set of null sequences in $[0,1]^{\mathbb N}$ is $\boldsymbol\Pi^0_3$-complete: the
coding $a_{\langle n,m\rangle}=x_{n,m}/n$ reduces to it the set of arrays
$x\in2^{\mathbb N\times\mathbb N}$ with rows of finite support, which is in
$\boldsymbol\Pi^0_3\setminus\boldsymbol\Sigma^0_3$, hence
$\boldsymbol\Pi^0_3$-complete ({prf:ref}`thm-wadge-complete`). So
$N(B)\notin\boldsymbol\Sigma^0_3(X(Y))$, and its complexity class is $\mathrm D(\boldsymbol\Pi^0_3)$.
:::

Applied to the triples $(C(\mathbb T,\mathbb R),E_{\mathbb R},M_{\mathbb R})$ and
$(C(\widetilde K,\mathbb R),E_\varepsilon,M_\varepsilon)$, {prf:ref}`prop-toi-one-chain-suspension`
gives Banach subspaces $N_{\mathbb R}\subseteq P_{\mathbb R}\subseteq X_{\mathbb R}$ and
$N_\varepsilon\subseteq P_\varepsilon\subseteq X_\varepsilon$ of complexity class
$\mathrm D(\boldsymbol\Pi^0_3)$ in $X_{\mathbb R}$ and $X_\varepsilon$, of complexity classes
$\boldsymbol\Sigma^0_2$ in $P_{\mathbb R}$ and $\mathrm D(\boldsymbol\Pi^0_2)$ in $P_\varepsilon$, by
{prf:ref}`lem-toi-rotation-terminal` and {prf:ref}`lem-toi-split-terminal`.

:::{prf:proposition} Terminal models
:label: prop-toi-terminal-models

The pairs $(P_{\mathbb R},N_{\mathbb R})$ and $(P_\varepsilon,N_\varepsilon)$ are not
homeomorphic, while, with the topologies of $P_{\mathbb R}$ and $P_\varepsilon$, the spaces
$N_{\mathbb R}$ and $N_\varepsilon$ are both homeomorphic to $\Sigma\times(-1,1)^{\mathbb N}$.
Moreover, for every separable Banach space $Y\neq\{0\}$ and linear subspace $B\subseteq Y$, the
set $\mathcal N_1(B)$ of the $d\in c_0(\mathbb N;Y)$ whose partial sums converge to a point
of $B$ is homeomorphic to $\mathcal N_1(B)\times(-1,1)^{\mathbb N}$.
:::

:::{prf:proof}
The relative classes $\boldsymbol\Sigma^0_2$ and $\mathrm D(\boldsymbol\Pi^0_2)$ of $N_{\mathbb R}$ and
$N_\varepsilon$ are exact, so the pairs are not homeomorphic. The induced injective operator
$\overline D_{\mathbb R}\colon C(\mathbb T,\mathbb R)/\mathbb R1\to E_{\mathbb R}$ is not compact: for
integers $n_k$ with $|1-e^{2\pi in_k\theta}|\geq1$ and $f_k(z)=\operatorname{Re}(z^{n_k})$, the
classes of the $f_k$ have norm one, and the $n_k$th Fourier coefficient of $D_{\mathbb R}f_k$ has
modulus at least $1/2$, so no subsequence of $(D_{\mathbb R}f_k)$ converges uniformly, by the
Riemann–Lebesgue lemma. If $M_{\mathbb R}$ were a countable union of compact sets $K_j$, the
Baire category theorem would give $x$, $r>0$, and $j$ with
$\overline D_{\mathbb R}(x+rB_0)\subseteq K_j$, $B_0$ the unit ball, and $\overline D_{\mathbb R}$
would be compact. So $M_{\mathbb R}$ is not $\sigma$-compact, and neither is $N_{\mathbb R}$,
which contains the closed copy $\iota(M_{\mathbb R})=\iota(E_{\mathbb R})\cap N_{\mathbb R}$. As
$N_{\mathbb R}$ is a countable union of closed subsets of $P_{\mathbb R}$, the classification of
the infinite-dimensional operator images in $\mathrm D(\boldsymbol\Pi^0_2)$ up to homeomorphism,
used here without proof, gives $N_{\mathbb R}\cong\Sigma\times(-1,1)^{\mathbb N}$. The range
$N_\varepsilon$ is not a countable union of closed subsets of $P_\varepsilon$, hence not
$\sigma$-compact, and the two remaining cases of the same theorem give
$N_\varepsilon\cong\Sigma\times(-1,1)^{\mathbb N}$ or
$(-1,1)^{\mathbb N}\times\Sigma\times(-1,1)^{\mathbb N}$, the same space. For the last
assertion, the map $\Phi(d)=((d_{2n}+d_{2n+1})_n,(d_{2n})_n)$ is a linear homeomorphism of
$c_0(\mathbb N;Y)$ onto its square, with inverse $d_{2n}=b_n$, $d_{2n+1}=a_n-b_n$, and the
partial sums of $d$ converge if and only if those of the block sums $a$ do, with the same
limit; so $\Phi(\mathcal N_1(B))=\mathcal N_1(B)\times c_0(\mathbb N;Y)$, and
$c_0(\mathbb N;Y)$, an infinite-dimensional separable Banach space, is homeomorphic to
$(-1,1)^{\mathbb N}$.
:::

These are statements about the topologies of the terminal stages: whether $N_{\mathbb R}$ and
$N_\varepsilon$ are homeomorphic with the topologies of $X_{\mathbb R}$ and $X_\varepsilon$ is
not decided.

(sec-toi-protected-universality)=
### A protected Taylor image

Let $\mathcal O(\mathbb C)$ be the Fréchet space of entire functions, with uniform
convergence on compact sets, and for $f(z)=\sum_jx_jz^j$ let $\varepsilon_j(f)=x_j$.

:::{prf:lemma} Rigidity of images of entire functions
:label: lem-toi-entire-rigidity

Let $F$ be a separable Fréchet space and $T\colon\mathcal O(\mathbb C)\to F$ an injective
operator with $T(\mathcal O(\mathbb C))\in\mathrm D(\boldsymbol\Pi^0_2)(F)$. Then $T$ is an
isomorphism onto its range, which is closed in $F$.
:::

:::{prf:proof}
Three facts are used here without proof. The first is that the range of an injective operator
between separable Fréchet spaces is in $\mathrm D(\boldsymbol\Pi^0_2)$ if and only if the
operator is a strong $G_\delta$-embedding; so $T$ is a strong $G_\delta$-embedding. The second is
that, if $T$ were not an
isomorphism onto its range, there would be an infinite-dimensional
closed subspace $E_0$ of $\mathcal O(\mathbb C)$ on which $T_0=T|_{E_0}$ is compact. The space
$E_0$ is nuclear, hence not normable, as an infinite-dimensional nuclear Banach space would have
a compact identity. Strong $G_\delta$-embeddedness passes to $T_0$, so
$T_0(E_0)\in\mathrm D(\boldsymbol\Pi^0_2)$ by the first fact again. But, and this is the third
fact, $T_0(E_0)$ is homeomorphic to
$\Sigma^{\mathbb N}$ and universal for the absolute class $\boldsymbol\Pi^0_3$, so it contains a
closed copy of a space of the absolute class $\boldsymbol\Pi^0_3$ that is not in the absolute
class $\boldsymbol\Sigma^0_3$, which is impossible, as
$\mathrm D(\boldsymbol\Pi^0_2)\subseteq\boldsymbol\Sigma^0_3$ and the absolute class
$\boldsymbol\Sigma^0_3$ is closed under closed subspaces ({prf:ref}`lem-toi-closed-hereditary`).
So $T$ is an isomorphism onto its range, which is complete and hence closed
({prf:ref}`lem-cc-closed-image`). The cited results apply to the underlying real spaces, and the
inverse of a complex-linear bijection is complex-linear.
:::

:::{prf:definition} The protected depth-two image
:label: def-toi-protected-image

Choose pairwise distinct positive integers $N_n$ and $N_{n,k}$, $n,k\geq1$, and put
$g_n=\varepsilon_0+\tfrac1n\varepsilon_{N_n}$ and $g_{n,k}=g_n+e^{nN_{n,k}}\varepsilon_{N_{n,k}}$. Let
$U$ be the set of $j\in\mathbb N$ other than $0$, the $N_n$, and the $N_{n,k}$, let $M_2$ be the
span of the $g_{n,k}$ and of the $\varepsilon_j$ with $j\in U$, enumerate these generators as
$(f_j)_{j\in\mathbb N}$, and let

$$
 J_2\colon\mathcal O(\mathbb C)\to\mathbb C^{\mathbb N},\qquad J_2(f)=(f_j(f))_j.
$$ (eq-toi-protected-J2)
:::

:::{prf:proposition} The protected depth-two image
:label: prop-toi-protected-pi4

The operator $J_2$ is compact and injective, has dense range, and its range has complexity
class $\boldsymbol\Pi^0_4$ in $\mathbb C^{\mathbb N}$.
:::

:::{prf:proof}
The seminorms $p_m(f)=\sum_j|x_j|e^{mj}$ define the topology of $\mathcal O(\mathbb C)$, whose
dual is $\bigcup_mD_m$, with $D_m$ the space of sequences $u$ with
$\|u\|_m^*=\sup_j|u_j|e^{-mj}<\infty$. If $u_i\to u$ weak-star, the uniform boundedness
principle gives $m$ and $C$ with $\|u_i\|_m^*,\|u\|_m^*\leq C$, and then
$|(u_i)_j-u_j|e^{-(m+1)j}\leq2Ce^{-j}$ gives $\|u_i-u\|_{m+1}^*\to0$; conversely, convergence in
some $D_m$ implies weak-star convergence. Put $\beta_\varnothing(u)=u_0$, $\beta_n(u)=nu_{N_n}$,
and $\beta_{n,k}(u)=e^{-nN_{n,k}}u_{N_{n,k}}$. Every $u\in M_2$ satisfies

$$
 \beta_\varnothing(u)=\sum_n\beta_n(u),\qquad\beta_n(u)=\sum_k\beta_{n,k}(u).
$$ (eq-toi-depth-two-flow)

If $(u_i)$ satisfies both and converges weak-star to $u$, with $\|u_i\|_m^*\leq C$, then
$\sum_{n>K}|\beta_n(u_i)|\leq C\sum_{n>K,k}e^{-N_{n,k}}$ for $K>m$, uniformly in $i$, as the
$N_{n,k}$ are distinct; so the first identity passes to the limit, every element of
$(M_2)_{(1)}$ satisfies it, $\varepsilon_0$ does not, and $(M_2)_{(1)}\neq\mathcal O(\mathbb C)^*$.
On the other hand $g_{n,k}\to g_n$ in $D_{n+1}$ as $k\to\infty$, and $g_n\to\varepsilon_0$ in $D_0$;
so $g_n\in(M_2)_{(1)}$, $\varepsilon_0\in(M_2)_{(2)}$, and
$\varepsilon_{N_{n,k}}=e^{-nN_{n,k}}(g_{n,k}-g_n)$ and the $\varepsilon_j$ with $j\in U$ lie in
$(M_2)_{(1)}$. For $h\in D_m$, let $A_L=\{n:N_n\leq L\}\cup\{1,\dots,L\}$,
$S_L=h_0-\sum_{n\in A_L}nh_{N_n}$, choose $r_L\notin A_L$ with $N_{r_L}>L$ and
$r_L^{-1}|S_L|e^{-(m+1)N_{r_L}}<1/L$, and put

$$
 u_L=\sum_{n\in A_L}nh_{N_n}g_n+S_Lg_{r_L}+
 \sum_{\substack{0<j\leq L\\ j\notin\{N_n:n\geq1\}}}h_j\varepsilon_j\in(M_2)_{(1)};
$$

then $\|u_L-h\|_{m+1}^*\to0$, so $(M_2)_{(2)}=\mathcal O(\mathbb C)^*$.

The coordinates $N_{n,k}$ make the generators linearly independent. If all the generators vanish
at $f=\sum_jx_jz^j$, then letting $k\to\infty$ in $g_{n,k}(f)=0$, by the decay of the
coefficients, gives $g_n(f)=0$, so $x_0+x_{N_n}/n=0$ for all $n$, whence $x_0=0=x_{N_n}$, and
then all coefficients vanish; so $J_2$ is injective. By independence the projections of the
range on finitely many coordinates are onto, so the range is dense. As
$J_2^*((\mathbb C^{\mathbb N})^*)=M_2$, {prf:ref}`thm-cc-oi-saint-raymond` puts the range in
$\boldsymbol\Pi^0_4\setminus\boldsymbol\Pi^0_3$, so by {prf:ref}`thm-cc-solecki-minimality` its
Solecki rank is $2$. If its complexity class were not $\boldsymbol\Pi^0_4$, then by
{prf:ref}`thm-cc-solecki-rank-classes` it would belong to $\mathrm D(\boldsymbol\Pi^0_2)(H)$ for
$H=s^{J_2(\mathcal O(\mathbb C))}_1(\mathbb C^{\mathbb N})$. By
{prf:ref}`cor-cc-oi-solecki-models`, $H$ with its Polish topology is a separable Fréchet
space through which $J_2$ factors as an injective operator, so
{prf:ref}`lem-toi-entire-rigidity` would make the range closed in $H$, in which it is dense,
and then equal to $H$, contrary to its rank. Finally, each $f_j$ is a finite combination of Taylor
coefficients, so the image of the unit ball of $p_0$ is bounded in each coordinate, hence
relatively compact in $\mathbb C^{\mathbb N}$, and $J_2$ is compact.
:::

:::{prf:proposition} Zero-dimensional universality of countable powers
:label: prop-toi-zero-dimensional-power

Let $T\colon X\to Y$ be an injective operator between separable Fréchet spaces, $N=TX$, and
$2\leq\alpha<\omega_1$, and suppose that $N\notin\boldsymbol\Pi^0_{1+\xi}(Y)$ for every $\xi<\alpha$.
Then $N^{\mathbb N}\subseteq Y^{\mathbb N}$ contains a closed copy of every zero-dimensional space
of the absolute class $\boldsymbol\Pi^0_{1+\alpha}$.
:::

:::{prf:proof}
Embed such a space $P$ in $2^{\mathbb N}$ and write $P=\bigcap_nA_n$ with
$A_n\in\boldsymbol\Sigma^0_{1+\eta_n}(2^{\mathbb N})$ and $\eta_n<\alpha$. As
$N\notin\boldsymbol\Pi^0_{1+\eta_n}(Y)$, the Louveau–Saint Raymond separation theorem,
used here
without proof, gives continuous maps
$f_n\colon2^{\mathbb N}\to Y$ with $f_n(A_n)\subseteq N$ and
$f_n(2^{\mathbb N}\setminus A_n)\subseteq Y\setminus N$. For $f=(f_n)_n$,
$f^{-1}(N^{\mathbb N})=P$, and $z\mapsto(z,f(z))$ is a closed embedding of $P$ into
$2^{\mathbb N}\times N^{\mathbb N}$. The nonzero linear space $N$ contains a closed copy $C$ of
$2^{\mathbb N}$ in a line, so $C\times N^{\mathbb N}$ is closed in
$N\times N^{\mathbb N}\cong N^{\mathbb N}$.
:::

:::{prf:lemma} Strong zero-dimensional universality
:label: lem-toi-zero-dimensional-strong-universality

Let $N$ be an infinite-dimensional separable metrizable locally convex linear subspace of a
Polish linear space $Y$, let $\xi\geq3$, and let $\Gamma$ be $\boldsymbol\Sigma^0_\xi$ or
$\boldsymbol\Pi^0_\xi$. If $N$ is a Borel subset of $Y$ and is $\Gamma$-hard, then $N$ is strongly
universal for the class of zero-dimensional spaces of the absolute class $\Gamma$.
:::

:::{prf:proof}
Embed such a space as $P\in\Gamma(2^{\mathbb N})$. The theorem on injective Borel tests, used here
without proof, gives a
topological embedding $j\colon2^{\mathbb N}\to Y$ with $j^{-1}(N)=P$.
As $j(2^{\mathbb N})$ is compact, $j(P)=j(2^{\mathbb N})\cap N$ is closed in $N$ and totally
bounded, and $j|_P$ is a homeomorphism onto it; so $P\in\mathcal F_{\mathrm{tb}}(N)$. Since $N$ is
strongly universal for the class $\mathcal F_{\mathrm{tb}}(N)$, which is given here without proof, the
assertion follows.
:::

:::{prf:corollary} Strong universality of the protected image
:label: cor-toi-protected-universality

The range $N=J_2(\mathcal O(\mathbb C))$ is strongly universal for the separable
$\sigma$-compact metrizable spaces and for the zero-dimensional spaces of the absolute class
$\boldsymbol\Pi^0_4$.
:::

:::{prf:proof}
By {prf:ref}`prop-toi-protected-pi4`, $N$ is a proper dense operator image, hence
noncomplete, and {prf:ref}`prop-toi-operator-small-universal` gives strong
$\sigma$-compact universality. As $N\in\boldsymbol\Pi^0_4\setminus\boldsymbol\Sigma^0_4$, Wadge's theorem,
in the form for arbitrary Polish spaces
(see {prf:ref}`def-complete-set` and {prf:ref}`thm-wadge-complete`),
makes $N$ $\boldsymbol\Pi^0_4$-hard, and
{prf:ref}`lem-toi-zero-dimensional-strong-universality` applies.
:::

This gives neither universality for all the spaces of the absolute class $\boldsymbol\Pi^0_4$ nor
absorption for that class.

% history

The topology of infinite-dimensional linear spaces grew around the question of Fréchet and
Banach whether all infinite-dimensional separable Banach spaces are homeomorphic. Anderson
proved in 1966 that $\ell^2$ is homeomorphic to $\mathbb R^{\mathbb N}$ {cite:p}`Anderson1966`,
and Kadets published the answer to the question, which is positive, in 1967
{cite:p}`Kadets1967`. The text quotes these homeomorphisms from the book of Bessaga and
Pełczyński of 1975 (Chapter VI, Theorem 5.2 of {cite}`BessagaPelczynski1975`). For noncomplete
spaces Bestvina and Mogilski introduced in 1986 the sets that are absorbing for a class of
spaces, and proved that such sets are unique up to homeomorphism {cite:p}`BestvinaMogilski1986`.
Banakh and Cauty gave in 1997 the form of the theory for linear spaces that is used here: the
uniqueness theorem in {prf:ref}`def-toi-absorbing`, and strong universality for the totally
bounded closed subsets {cite:p}`BanakhCauty1997`. In 2000 they treated pairs of spaces
{cite:p}`BanakhCauty2000`.

The images of operators between separable Fréchet spaces were studied for their Borel classes by
Saint Raymond in 1976 {cite:p}`SaintRaymond1976`; see the History of [](#sec-operator-ranges).
Banakh, Dobrowolski, and Plichko brought the two subjects together in 2000. They asked whether
the Borel type of an infinite-dimensional operator image determines its topology, and how many
homeomorphism types each exact class contains (Section 1 of {cite}`BDP2000`). They proved that
there is one type in each of the three classes in the first row of {prf:ref}`prop-toi-census`
(Theorem 3.1 of {cite}`BDP2000`), and found two types in
$\boldsymbol\Pi^0_3\setminus\boldsymbol\Sigma^0_3$ (Theorem 3.7 of {cite}`BDP2000`). The
coverings by $Z$-sets and the transfer of compact operators in
{prf:ref}`lem-toi-nuclear-transfer` are also from that paper (Propositions 2.2 and 3.6 of
{cite}`BDP2000`). A companion paper of Banakh identifies many operator images with
$\Sigma^{\mathbb N}$ {cite:p}`Banakh2000`. A problem list of Banakh, Cauty, and Zarichnyi of 2007
took up the subject {cite:p}`BanakhCautyZarichnyi2007`.

The results of this page are due to Lupini and come from a preprint of 2026, posted on Zenodo,
which has not been refereed {cite:p}`LupiniOperatorImages2026`; they are proved here by its
arguments. {prf:ref}`thm-toi-all-additive-universal` answers a question of Banakh, Dobrowolski,
and Plichko, who knew the case $\alpha=0$ (Question 2.12 of {cite}`BDP2000`); the coding blocks
used at the limit levels are those of Saint Raymond (Théorème 21 of {cite}`SaintRaymond1976`).
The complex case at these levels is in Remark 4.11 of {cite}`LupiniOperatorImages2026`.
{prf:ref}`prop-toi-operator-small-universal` answers, for operator images, a question on
analytic noncomplete linear metric spaces (Question 1006 of {cite}`BanakhCautyZarichnyi2007`;
Theorem 5.4 of {cite}`LupiniOperatorImages2026`). Whether
$\boldsymbol\Sigma^0_3\setminus\boldsymbol\Pi^0_3$ contains two operator images that are not
homeomorphic remains open (Question 3.8 of {cite}`BDP2000`; Question 1048 of
{cite}`BanakhCautyZarichnyi2007`). For the notation see also Section 1 of
{cite}`LupiniOperatorImages2026`; the Borel classes of a subspace are described in Section 22.A
of {cite}`Kechris1995`, whose theorems on Borel sets are used in several proofs.
{prf:ref}`prop-toi-one-chain-suspension` uses a lemma from Lupini's paper on Polishable
subgroups {cite:p}`LupiniJEMS2026`.

Banakh, Dobrowolski, and Plichko also asked whether every operator image between separable Banach
spaces is homeomorphic to a pre-Hilbert space (Question 2.3 of {cite}`BDP2000`). The results of
[](#sec-toi-prehilbert) leave this open (Remark 4.28 of {cite}`LupiniOperatorImages2026`). They
rest on a criterion for spaces homeomorphic to their square in the book of Banakh, Radul, and
Zarichnyi {cite:p}`BanakhRadulZarichnyi1996`, whose electronic edition is cited here, and on the
factor theorem of Dobrowolski and Marciszewski {cite:p}`DobrowolskiMarciszewski2002`. The two
direct criteria at the end of that section are due to Cauty (Théorème 6 of {cite}`Cauty1993`)
and to Banakh and Cauty (Corollary 2.8 of {cite}`BanakhCauty1997`); the remark on compact
operators is Remark 4.31 of {cite}`LupiniOperatorImages2026`.

Several consequences use theorems of other authors. Dugundji proved the extension theorem for
maps into locally convex spaces in 1951 {cite:p}`Dugundji1951`, and Bartle and Graves the
theorem on continuous right inverses in 1952 {cite:p}`BartleGraves1952`. The Louveau–Saint
Raymond separation theorem dates from 1987 {cite:p}`LouveauSaintRaymond1987`. Kitson and Timoney
showed that the complement of a nonclosed operator range is spaceable
{cite:p}`KitsonTimoney2011`; for the terms of [](#sec-toi-avoidance) see Section 8 of
{cite}`LupiniOperatorImages2026`. Haar-meagre sets were studied by Darji in 2013
{cite:p}`Darji2013`, and Banakh and Jabłońska found the subspace mentioned after
{prf:ref}`prop-toi-haar-meager-obstruction` {cite:p}`BanakhJablonska2024`. That countable dense
homogeneous topological vector spaces are Baire spaces is a theorem of Dobrowolski, Krupski, and
Marciszewski {cite:p}`DobrowolskiKrupskiMarciszewski2021`. The smooth norms of
{prf:ref}`cor-toi-bv-smooth-lp` were constructed by Dantas, Hájek, and Russo
{cite:p}`DantasHajekRusso2024`. Universality under homomorphisms, the subject of
{prf:ref}`rem-toi-homomorphic-universality`, was studied for Polish groups by Beros
({cite}`Beros2014`; {cite}`Beros2018`).
