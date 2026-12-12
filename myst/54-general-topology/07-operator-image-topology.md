(sec-operator-image-topology)=
# Topology of operator images

An operator image is the range of an injective continuous linear map between
separable Fréchet spaces, with the topology inherited from the target. This
entry studies operator images with the tools of infinite-dimensional topology:
$Z$-sets, strong universality and absorbing spaces, as Banakh, Dobrowolski and
Plichko did in {cite}`BDP2000`. Its results are from a preprint of Lupini posted
on Zenodo {cite}`LupiniOperatorImages2026`, which has not been refereed; they are
proved here by its arguments. A noncomplete operator image is a countable union of
$Z$-sets, is strongly universal for the $\sigma$-compact spaces and is not
countable dense homogeneous; when it belongs to, and is universal for, one of the
absolute Borel classes, it is determined up to homeomorphism by that class
([](#sec-toi-smallness)). For every countable ordinal $\alpha$, some
operator image of $\ell^1$ is an absorbing space for the absolute class
$\boldsymbol\Sigma^0_{1+\alpha+1}$, while its images of balls are universal for
$\boldsymbol\Pi^0_{1+\alpha}$ ([](#sec-toi-bv-universality)). The range of a
compact operator from a Banach space is homeomorphic to the range of a nuclear
operator with the same domain into any infinite-dimensional separable Banach space
([](#sec-toi-nuclear)). The Borel
classes of operator images in their targets, and the topologies they carry as
Fréchet subspaces, are treated in [](#sec-operator-ranges).

#### Conventions.

The scalars are $\mathbb K=\mathbb R$ or $\mathbb C$.
Fréchet spaces are separable unless stated otherwise. An *operator* is a
continuous linear map; an operator between Fréchet spaces is *compact* if
it maps some neighbourhood of $0$ to a relatively compact set. $B_E$ is the closed
unit ball of a normed space $E$. A countable product of copies of $\mathbb K$
carries the product topology, which makes it a Fréchet space. The Hilbert cube
is $Q=[-1,1]^{\mathbb N}$, homeomorphic to $[0,1]^{\mathbb N}$; its
*radial interior* is $\Sigma=\{x\in Q:\sup_n|x_n|<1\}$, a $\sigma$-compact
space (Section 1 of {cite}`LupiniOperatorImages2026`). Ordinal addition is used
throughout, so that $1+\alpha=\alpha$ for $\alpha\geq\omega$. Banakh,
Dobrowolski and Plichko write $\mathcal M_\alpha$ and $\mathcal A_\alpha$ for the
classes $\boldsymbol\Pi^0_{1+\alpha}$ and $\boldsymbol\Sigma^0_{1+\alpha}$
(Section 2.1 of {cite}`LupiniOperatorImages2026`).

:::{prf:definition} Operator images, Section 2.2 of {cite}`LupiniOperatorImages2026`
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
$\boldsymbol\Sigma^0_\theta(Y)$ and $\boldsymbol\Pi^0_\theta(Y)$, respectively
(Section 22.A of {cite}`Kechris1995`). Whether a subspace of a Polish space belongs to one of
these classes depends, above the lowest levels, only on its topology.

:::{prf:lemma} Absoluteness, Lemma 2.1 of {cite}`LupiniOperatorImages2026`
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

By Lavrentiev's theorem (Theorem 3.9 of {cite}`Kechris1995`), $h$ extends to a
homeomorphism $\tilde h\colon G\to G'$ between $G_\delta$ subsets $G\supseteq Z$
of $Y$ and $G'\supseteq Z'$ of $Y'$. If $Z$ belongs to one of the classes
$\boldsymbol\Pi^0_\theta(Y)$, $\mathrm D(\boldsymbol\Pi^0_\theta)(Y)$ and
$\boldsymbol\Sigma^0_\theta(Y)$, then $Z=Z\cap G$ belongs to the same class
relative to $G$, by taking traces. The homeomorphism $\tilde h$ carries the
classes of $G$ onto those of $G'$, so $Z'=\tilde h(Z)$ belongs to the same class
relative to $G'$, and then relative to $Y'$ by the claim, under the stated
restrictions on $\theta$.
:::

:::{prf:definition} Absolute Borel classes, Section 2.1 of {cite}`LupiniOperatorImages2026`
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

Banakh, Dobrowolski and Plichko say that a space belongs to the absolute class
$\Gamma$ if every homeomorphic copy of it in every metrizable space $W$ belongs to
$\Gamma(W)$. This is the same notion: if $Z\in\Gamma(Y)$ for a Polish space
$Y\supseteq Z$ and $Z'\subseteq W$ is homeomorphic to $Z$, then $Z'$ belongs to
$\Gamma$ of the completion of the closure of $Z'$ in $W$, a Polish space, by
{prf:ref}`lem-toi-absolute`, hence to $\Gamma$ of the closure of $Z'$ by taking
traces, and hence to $\Gamma(W)$, as that closure is closed in $W$
(Section 2.1 of {cite}`LupiniOperatorImages2026`).
:::

:::{prf:lemma} Closed subspaces, Lemma 2.2 of {cite}`LupiniOperatorImages2026`
:label: lem-toi-closed-hereditary

Let $1\leq\alpha<\omega_1$, let $Y$ be a Polish space, and let
$Z\in\mathrm D(\boldsymbol\Pi^0_{1+\alpha})(Y)$. Then every subset of $Z$ that is
closed in $Z$ belongs to $\mathrm D(\boldsymbol\Pi^0_{1+\alpha})(Y)$. Consequently,
the absolute classes $\mathrm D(\boldsymbol\Pi^0_{1+\alpha})$,
$\boldsymbol\Pi^0_{1+\alpha}$ and $\boldsymbol\Sigma^0_{1+\alpha+1}$ are closed under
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

:::{prf:definition} $Z$-sets, Section 2.3 of {cite}`LupiniOperatorImages2026`
:label: def-toi-z-sets

Let $Z$ be a metrizable space, with a compatible metric, and let
$n\in\mathbb N$. A closed set $A\subseteq Z$ is a *$Z_n$-set* if every
continuous map $[0,1]^n\to Z$ is a uniform limit of continuous maps
$[0,1]^n\to Z\setminus A$, and a *$Z_\omega$-set* if it is a $Z_n$-set for
every $n$. It is a *$Z$-set* if the same holds with the Hilbert cube $Q$ in
place of $[0,1]^n$; this is the convention of {cite}`BDP2000`. A
*$Z$-embedding* is a topological embedding onto a $Z$-set. A space is a
*$\sigma Z_\omega$-space* if it is a countable union of $Z_\omega$-sets in
itself. On compact domains, uniform convergence does not depend on the compatible
metric.

The $Z$-sets are the $Z_\omega$-sets. Indeed, $[0,1]^n$ is a retract of $Q$, and a
continuous map $f\colon Q\to Z$ is the uniform limit of the maps
$f\circ\rho_n$, where $\rho_n$ replaces all coordinates after the first $n$ by
$0$; each $f\circ\rho_n$ factors through $[-1,1]^n$. If $Z$ is a convex subset of
a metrizable locally convex space, a closed set $A\subseteq Z$ is a $Z$-set if
and only if every continuous map from a compact metrizable space $K$ to $Z$ is a
uniform limit of continuous maps $K\to Z\setminus A$, which is the convention of
{cite}`BanakhCauty1997`: embed $K$ in $Q$ ({prf:ref}`thm-hilbert-cube`), and
extend the map to $Q$ by Dugundji's extension theorem {cite}`Dugundji1951`.
:::

:::{prf:definition} Universal and strongly universal spaces {(pp. 25–27 of {cite}`BanakhCauty1997`), Section 2.3 of {cite}`LupiniOperatorImages2026`}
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
notion of absorbing space of infinite-dimensional topology, which goes back to
the absorbing sets of Bestvina and Mogilski {cite}`BestvinaMogilski1986`; it is
stated here in the form of the hypotheses of the uniqueness theorem of Banakh and
Cauty: two infinite-dimensional separable metrizable locally convex spaces that are
$\mathcal C$-absorbing are homeomorphic (Théorème 1.1 of {cite}`BanakhCauty1997`).
:::

:::{prf:proposition} Smallness and strong $\sigma$-compact universality, Proposition 2.5 of {cite}`LupiniOperatorImages2026`
:label: prop-toi-operator-small-universal

Every noncomplete operator image is a $\sigma Z_\omega$-space and is strongly
universal for the class of separable $\sigma$-compact metrizable spaces. In
particular, it contains a closed copy of $\Sigma$ that is a $Z$-set.
:::

:::{prf:proof}
Let $N=TX$ be a noncomplete operator image, with $T\colon X\to Y$ injective.
That $N$ is a $\sigma Z_\omega$-space is Proposition 3.6 of {cite}`BDP2000`, with
the convention on $Z$-sets of {prf:ref}`def-toi-z-sets`.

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
metrizable locally convex space that is a countable union of $Z$-sets,
Theorem 2.1(2) of {cite}`BanakhCauty1997` shows that $N$ is strongly
$\sigma\mathcal F_{\mathrm{tb}}(N)$-universal, hence strongly universal for the
$\sigma$-compact spaces. Since $\Sigma$ is $\sigma$-compact, applying strong
universality with $P=\Sigma$, $B=\emptyset$ and a constant map $f$ gives a
$Z$-embedding of $\Sigma$ into $N$.
:::

:::{prf:corollary} Failure of countable dense homogeneity, Corollary 2.6 of {cite}`LupiniOperatorImages2026`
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
nonempty space $N$ is not a Baire space. Dobrowolski, Krupski and Marciszewski
proved that every countable dense homogeneous topological vector space is a Baire
space {cite}`DobrowolskiKrupskiMarciszewski2021`, and $N$ is a topological vector
space.
:::

:::{prf:lemma} Difference classes are not additively universal, Lemma 4.7 of {cite}`LupiniOperatorImages2026`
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

:::{prf:proposition} Universality and recognition, Proposition 4.12 of {cite}`LupiniOperatorImages2026`
:label: prop-toi-universal-recognition

Let $N$ be a noncomplete operator image, and let $\Gamma$ be one of the absolute
classes $\boldsymbol\Sigma^0_{1+\alpha}$ with $1\leq\alpha<\omega_1$ and
$\boldsymbol\Pi^0_{1+\alpha}$ with $2\leq\alpha<\omega_1$. If $N$ belongs to
$\Gamma$ and is $\Gamma$-universal, then $N$ is strongly $\Gamma$-universal and
$\Gamma$-absorbing. Consequently, two noncomplete operator images that belong to
$\Gamma$ and are $\Gamma$-universal are homeomorphic.
:::

:::{prf:proof}
In the notation of Banakh, Dobrowolski and Plichko, $\Gamma$ is the class
$\mathcal A_\alpha$ with $\alpha\geq1$ or $\mathcal M_\alpha$ with $\alpha\geq2$.
These classes satisfy the hypotheses of Corollary 2.10 of {cite}`BanakhCauty1997`
(see (p. 30 of {cite}`BanakhCauty1997`)), which states that a separable metrizable
locally convex space containing a $\Gamma$-universal $G_\delta$ subset is strongly
$\Gamma$-universal. Apply it to the locally convex space $N$, with the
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
infinite-dimensional separable metrizable locally convex space, so the theorem of
Banakh and Cauty (Théorème 1.1 of {cite}`BanakhCauty1997`) shows that two
$\Gamma$-absorbing noncomplete operator images are homeomorphic.
:::

(sec-toi-nuclear)=
## Nuclear presentations

The topology of an operator image of a compact operator does not depend on the
target: it is also the range of a nuclear operator with the same domain into any
infinite-dimensional separable Banach space.

:::{prf:definition} Nuclear operators and approximation numbers, Section 2.3, Theorem 4.15 of {cite}`LupiniOperatorImages2026`
:label: def-toi-nuclear

Let $S\colon X\to F$ be an operator between Banach spaces and $0<r\leq1$. Then $S$
is *$r$-nuclear* if there are $f_j\in X^*$ and $y_j\in F$ with
$Sx=\sum_jf_j(x)y_j$ for all $x\in X$ and
$\sum_j(\|f_j\|\|y_j\|)^r<\infty$, and *nuclear* if it is $1$-nuclear. A
nuclear operator is compact, being the norm limit of the partial sums of its
series. For $n\geq1$, the *$n$th approximation number* of $S$ is

$$
 a_n(S)=\inf\{\|S-R\|:R\colon X\to F\text{ is an operator of rank less than }n\}.
$$
:::

:::{prf:lemma} Nuclear transfer with the same domain, Lemma 2.7 of {cite}`LupiniOperatorImages2026`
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
systems exist in every separable Banach space, and are the ones used in the
proof of Proposition 2.1 of {cite}`BDP2000`. For positive numbers $b_n$ with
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

For $m\geq1$ put $K_m=\overline{T(mB_X)}$ and $C_m=K_m\cap T(X)$. The sets $K_m$
are compact, as $T$ is compact, and the sets $C_m$ are closed and totally bounded
in $T(X)$ and cover it. The restriction of $P$ to $K_m$ is a continuous injection
of a compact space, hence a homeomorphism onto $P(K_m)$, and injectivity of $P$
gives $P(C_m)=P(K_m)\cap S(X)$: if $P(k)=PTx$ with $k\in K_m$, then $k=Tx$. So the
$C_m$ and the $P(C_m)$ are homeomorphic closed totally bounded subsets of $T(X)$
and of $S(X)$ covering them, and each of $T(X)$ and $S(X)$ belongs to the class
$\sigma\mathcal F_{\mathrm{tb}}$ of the other (with the notation of the proof of
{prf:ref}`prop-toi-operator-small-universal`). Neither range is closed: if,
say, $T(X)$ were closed, $T$ would be an isomorphism of $X$ onto $T(X)$ by the
open mapping theorem ({prf:ref}`cor-open-mapping`), and $T(B_X)$ would be a
relatively compact neighbourhood of $0$ in the infinite-dimensional space
$T(X)$, which is impossible. By
{prf:ref}`prop-toi-operator-small-universal` both ranges are countable
unions of $Z$-sets, and by Corollary 2.5 of {cite}`BanakhCauty1997` two separable
metrizable locally convex spaces that are countable unions of $Z$-sets and each
belong to $\sigma\mathcal F_{\mathrm{tb}}$ of the other are homeomorphic. This
makes explicit the transfer of Proposition 2.2 of {cite}`BDP2000`, with the
nuclearity of its construction.

For a Fréchet target $Y$, Proposition 2.2 of {cite}`BDP2000` gives a compact
injective operator from $X$ into a separable Banach space with range homeomorphic
to $T(X)$, and the case just proved applies to it.
:::

:::{prf:remark} Preserving the class of the range, Remark 2.8 of {cite}`LupiniOperatorImages2026`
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

:::{prf:definition} Sequences of bounded variation, Section 4.4.1 of {cite}`LupiniOperatorImages2026`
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

:::{prf:lemma} Bounded characteristic coding, Lemma 4.16 of {cite}`LupiniOperatorImages2026`
:label: lem-toi-bv-characteristic-coding

For every countable ordinal $\alpha$ and every $0<\eta<1$ there are a separable
Banach space $E_{\alpha,\eta}$, a countable product $V_{\alpha,\eta}$ of copies of
$\mathbb K$, a compact injective operator
$T_{\alpha,\eta}\colon E_{\alpha,\eta}\to V_{\alpha,\eta}$, a functional
$e_{\alpha,\eta}\in E_{\alpha,\eta}^*$ and a vector $u_{\alpha,\eta}\in E_{\alpha,\eta}$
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
The construction, the Borel assertions and the estimate on the kernels are proved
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

over $s\geq1$, finite $I\subseteq\mathbb N$ and rational thresholds, which may be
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

:::{prf:lemma} Simultaneous compact tests for a range and its ball, Lemma 4.17 of {cite}`LupiniOperatorImages2026`
:label: lem-toi-bv-compact-tests

Let $0<\alpha<\omega_1$ and $0<\eta<1$, and let $E_\alpha$, $V_\alpha$, $T_\alpha$ and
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
$A_m\in\boldsymbol\Pi^0_{1+\alpha}(K)$ and $P\subseteq A_1$; the last condition is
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
schedules use only the ordinals $\beta_n$, chosen before $K$, $P$ and $A$.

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
$|f(t)_j|\leq c_j$, with constants that do not depend on $K$, $P$ and $A$.
:::

:::{prf:theorem} Universal additive images on $\ell^1$, Theorem 4.15 of {cite}`LupiniOperatorImages2026`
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
Let $E_\alpha$, $V_\alpha$, $T_\alpha$, $M_\alpha$ and $e_\alpha$ be the objects of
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
the points of $F$, and $\|y_j\|\leq1$; such systems in separable Banach spaces are
used in the proof of Proposition 2.1 of {cite}`BDP2000`. Put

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

Let $\alpha>0$, and let $K$, $P$ and $A$ be as in (vi), with the embedding $f$ of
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

Let $\alpha=0$. Then $T_0$ maps balls to compact sets, and the series defining $S_0$
converges uniformly on them, so the images $S_0(rB_0)$ are compact and
$S_0(\ell^1)$ is $\sigma$-compact, that is, in the absolute class
$\boldsymbol\Sigma^0_2$. By the open mapping theorem
({prf:ref}`thm-open-mapping`), an injective compact operator on an
infinite-dimensional Banach space does not have closed range, so $S_0(\ell^1)$ is
a noncomplete operator image. By
{prf:ref}`prop-toi-operator-small-universal`, it is strongly universal, and
hence universal, for the $\sigma$-compact spaces; by
Theorem 3.1(b) of {cite}`BDP2000`, it is in fact homeomorphic to $\Sigma$. As in the
proof of {prf:ref}`cor-toi-not-cdh`, it is not a Baire space, so it is not
Polish, and not a $G_\delta$ subset of $F$ ({prf:ref}`thm-gdelta-polish`); this
proves (ii). The map $b(t)=(2^{-i-3}t_i)_{i\in\mathbb N}$ is a continuous
injection of $[0,1]^{\mathbb N}$ into the unit ball of $E_0=BV$ for the norm $q$:
$q(b(t))\leq1$, and $q(b(t)-b(s))\leq2\sum_i2^{-i-3}|t_i-s_i|$. Its image under
the injective operator $S_0$ is again homeomorphic to $[0,1]^{\mathbb N}$. Hence $S_0(B_0)$, and each of its
dilates, is universal for the compact metrizable spaces, which form the absolute
class $\boldsymbol\Pi^0_1$, by {prf:ref}`thm-hilbert-cube`.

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

:::{prf:remark} A question of Banakh, Dobrowolski and Plichko, Remark 4.8 of {cite}`LupiniOperatorImages2026`
:label: rem-toi-q212

Banakh, Dobrowolski and Plichko asked whether, for every countable ordinal
$\alpha$, there is an injective operator $T\colon X\to Y$ between separable
Banach spaces such that $TX$ belongs to, and is universal for, the absolute class
$\boldsymbol\Sigma^0_{1+\alpha+1}$, and noted that the answer is positive for
$\alpha=0$ (Question 2.12 of {cite}`BDP2000`).
{prf:ref}`thm-toi-all-additive-universal`(i) answers it positively for every
$\alpha$, with the same domain $\ell^1$. The proof obtains universality from closed
embeddings of compact spaces, not from the Borel class of the range alone; by
{prf:ref}`lem-toi-not-universal`, no operator image of the absolute class
$\mathrm D(\boldsymbol\Pi^0_{1+\alpha})$ is $\boldsymbol\Sigma^0_{1+\alpha+1}$-universal.
:::

:::{prf:remark} Scope of the construction, Remark 4.18 of {cite}`LupiniOperatorImages2026`
:label: rem-toi-bv-domains-and-balls

The domain in {prf:ref}`thm-toi-all-additive-universal` is always $\ell^1$; in
particular it has the Schur property and a nonseparable dual. The assertions on
balls concern the equivalent norm produced by the construction, not the usual
ball of $\ell^1$ or the closed bounded subsets of $\ell^1$ in general. The
compact tests in (vi) give embeddings of compact triples $P\subseteq A\subseteq K$;
no approximation property relative to such triples is asserted.
:::

:::{prf:remark} Existence and classification, Remark 4.19 of {cite}`LupiniOperatorImages2026`
:label: rem-toi-bv-existence-versus-classification

{prf:ref}`thm-toi-all-additive-universal` asserts the existence of universal
operator images. It does not imply that every operator image in
$\boldsymbol\Sigma^0_{1+\alpha+1}\setminus\boldsymbol\Pi^0_{1+\alpha+1}$ is universal for
the corresponding absolute class. In particular, it does not decide whether the
class $\boldsymbol\Sigma^0_3\setminus\boldsymbol\Pi^0_3$ contains two operator images that
are not homeomorphic, as asked in Question 3.8 of {cite}`BDP2000` and
Question 1048 of {cite}`BanakhCautyZarichnyi2007`.
:::

:::{prf:corollary} Rapidly decreasing and entire-function targets, Corollary 4.20 of {cite}`LupiniOperatorImages2026`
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
Let $E_\alpha$, $V_\alpha=\mathbb K^{\{1,2,\dots\}}$ and $T_\alpha$ be as in the proof of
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

and put $Sx=(\delta_jt_j(x))_j$. The first estimates give continuity, compactness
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

:::{prf:corollary} Smooth norms on additive operator images, Corollary 4.21 of {cite}`LupiniOperatorImages2026`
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

Dantas, Hájek and Russo construct a
$C^\infty$-smooth norm, locally depending on finitely many coordinates, on the
subspace $\bigcup_{0<q<p}\ell^q$ of $\ell^p$, and show that it can be chosen
arbitrarily close to the norm of $\ell^p$ {cite}`DantasHajekRusso2024`. Its
restriction to $S_\alpha(\ell^1)$ has the required properties.
:::

:::{prf:corollary} Smooth norms with a prescribed range topology, Corollary 4.22 of {cite}`LupiniOperatorImages2026`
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
{prf:ref}`prop-toi-operator-small-universal` and
Corollary 2.5 of {cite}`BanakhCauty1997`, as in the proof of
{prf:ref}`lem-toi-nuclear-transfer`. Restricting to $N$ a norm of Dantas, Hájek and
Russo on $\bigcup_{0<q<p}\ell^q$ {cite}`DantasHajekRusso2024`, rescaled, gives $\nu$.
The last assertion follows from the compact realisations of
{prf:ref}`thm-cc-banach-classification` and
{prf:ref}`rem-toi-nuclear-complexity`; see also {prf:ref}`cor-cc-banach-list`.
:::

(sec-toi-census)=
## Counting homeomorphism types

Banakh, Dobrowolski and Plichko asked whether the Borel type of an
infinite-dimensional operator image determines its topology, and how many
homeomorphism types each exact class contains (Section 1 of {cite}`BDP2000`). They
answered the first question negatively, with two operator images of
$\boldsymbol\Pi^0_3\setminus\boldsymbol\Sigma^0_3$ that are not homeomorphic, one of them
universal for this absolute class and the other not (Theorem 3.7 of {cite}`BDP2000`).
The next proposition determines which exact classes are empty.

:::{prf:proposition} Nonempty classes, Proposition 4.1 of {cite}`LupiniOperatorImages2026`
:label: prop-toi-census

For $1\leq\alpha<\omega_1$, let $m_\alpha$, $a_\alpha$ and $d_\alpha$ be the numbers of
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
The first row is Theorem 3.1 of {cite}`BDP2000`, with the models $s=(-1,1)^{\mathbb N}$,
$\Sigma$ and $\Sigma\times s$, all of which are ranges of operators between Banach
spaces; the bound $m_2\geq2$ is Theorem 3.7 of {cite}`BDP2000`. For $\alpha\geq1$, a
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
