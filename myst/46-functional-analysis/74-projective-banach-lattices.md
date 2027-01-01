(sec-projective-banach-lattices)=
# Projective and semiprojective Banach lattices

A Banach lattice is projective if every lattice homomorphism from it into a quotient of a Banach lattice by a closed ideal lifts to a
lattice homomorphism into that Banach lattice, with almost the same norm. More generally, let $J$ be a closed ideal of a Banach lattice $E$,
let $T\colon A\to E/J$ be a lattice homomorphism, and let $1\leq\lambda<\infty$. If there is always a lattice homomorphism $S\colon A\to E$
with $\|S\|\leq\lambda\|T\|$ such that $T$ is the composition of $S$ and the quotient map, then the Banach lattice $A$ is
$\lambda$-projective, and $\lambda$ is an admissible factor of $A$. If all $\lambda>1$ are admissible, then $A$ is $1^+$-projective, and if
some $\lambda$ is admissible, then $A$ is $\infty$-projective.

For example, free Banach lattices, finite-dimensional Banach lattices, $\ell^1$, and $C([0,1])$ are $1^+$-projective. The admissible factors
of $\ell^1\oplus\mathbb{R}$ with the norm $\max\{\|x\|,|a|\}$ are the numbers $\lambda>2$. For $\ell^p$ with $1<p<\infty$ there are no
admissible factors. In the definition of semiprojective Banach lattices $E$ is separable, $J$ is the closure of the union of an increasing
sequence of closed ideals $I_n$, and only a lift to one of the quotients $E/I_n$ is required. This definition is modelled on semiprojective
$C^*$-algebras.

This page contains, as its main results, the following theorems. The space $C(K)$ is $1^+$-projective if and only if $K$ is an absolute
neighbourhood retract ({prf:ref}`thm-projective-continuous-functions`). The semiprojective Banach lattices are those that have the lifting
property of $1^+$-projective Banach lattices with respect to separable Banach lattices $E$ ({prf:ref}`thm-semiprojective-characterisation`),
so a separable Banach lattice is semiprojective if and only if it is $1^+$-projective ({prf:ref}`cor-separable-semiprojective`). The
$\ell^1$-sums of arbitrary families of semiprojective Banach lattices are semiprojective ({prf:ref}`thm-ell-one-sums`), while the direct sum
of $\ell^1$ and $\mathbb{R}$ with the maximum norm is not ({prf:ref}`thm-maximum-sums` and {prf:ref}`cor-ell-one-maximum-sum`). Every
separable Banach lattice is the inductive limit of a sequence of free Banach lattices with finitely many generators and injective maps
({prf:ref}`thm-free-inductive-limits`).

It also contains general facts about lifts. They can be tested on separable Banach lattices ({prf:ref}`lem-separable-quotient`) and on one
quotient map of a free Banach lattice ({prf:ref}`prop-free-projective` and {prf:ref}`prop-free-quotient-section`), they pass to retracts
({prf:ref}`lem-projective-retract`), the factor $1$ is never admissible ({prf:ref}`prop-factor-one`), and disjoint families in
$\infty$-projective Banach lattices are countable ({prf:ref}`prop-projective-disjoint-families`). There are two lemmas on absolute
neighbourhood retracts ({prf:ref}`lem-metrizable-retracts` and {prf:ref}`lem-cube-retract`) and criteria and examples for Banach lattices
that are not $\infty$-projective ({prf:ref}`ex-convergent-sequences-not-projective`, {prf:ref}`prop-ell-one-subsequence`,
{prf:ref}`cor-sequence-lattices-not-projective`, and {prf:ref}`ex-sublattices-not-projective`). The projective distortion $d(X)$ measures
how far the norm of $X$ is from an equivalent $1^+$-projective norm ({prf:ref}`def-projective-distortion` and
{prf:ref}`prop-projective-distortion`), and it is finite if $X$ is $\infty$-projective and has an order unit
({prf:ref}`prop-projective-order-unit`).

The tools for the theorems on semiprojective Banach lattices are cut-off maps for closed ideals ({prf:ref}`lem-lattice-multipliers` and
{prf:ref}`lem-ideal-cutoffs` and {prf:ref}`cor-decreasing-cutoffs`) and a representation of quotient maps by increasing sequences of ideals
({prf:ref}`prop-quotient-tower`); {prf:ref}`cor-semiprojective-examples` treats classical Banach lattices. The tools for sums are disjoint
lifts ({prf:ref}`lem-disjoint-representatives`, {prf:ref}`lem-disjoint-ranges`, and {prf:ref}`lem-ell-one-lift`). The admissible factors of
an $\ell^1$-sum are those that all summands have in common ({prf:ref}`prop-ell-one-fixed-factor`), and {prf:ref}`cor-ell-one-index-set`
treats $\ell^1(\Gamma)$. For the maximum norm there are the exact set of the admissible factors of $\ell^1\oplus_\infty\mathbb{R}$
({prf:ref}`prop-maximum-sum-endpoint`), a free Banach lattice over a Banach space with the same factors
({prf:ref}`ex-free-lattice-maximum-sum`), and a result on extensions ({prf:ref}`cor-semiprojective-extensions`). The page ends with three
lemmas on maps between free Banach lattices and inductive limits ({prf:ref}`lem-free-bounded-below`,
{prf:ref}`lem-inductive-limit-criterion`, and {prf:ref}`lem-finite-batches`). There are $\infty$-projective Banach lattices that are not
lattice isomorphic to any $1^+$-projective one. They are treated on [](#sec-renormings-projectivity).

**Conventions.** All vector spaces are real, $\mathbb{N}=\{1,2,\dots\}$, and $e_\gamma$ is the element of $c_0(\Gamma)$ or $\ell^p(\Gamma)$
with the coordinate $1$ at $\gamma$ and $0$ elsewhere. Lattice homomorphisms between Banach lattices are bounded
({prf:ref}`prop-positive-operators`). A *contraction* is a linear map of norm at most $1$. The free Banach lattice over a set $\Gamma$ is
$\mathrm{FBL}(\Gamma)$, with the free generators $d_\gamma$, $\gamma\in\Gamma$ ({prf:ref}`prop-free-lattice-set`).

(sec-lattice-lifting)=
## Projective Banach lattices

:::{prf:definition} Lattice quotient maps
:label: def-lattice-quotient-map

A *lattice quotient map* is a lattice homomorphism $q\colon E\to F$ between Banach lattices
that maps the open unit ball of $E$ onto the open unit ball of $F$.
:::

If $J$ is a closed ideal of $E$, then the quotient map $E\to E/J$ is a lattice quotient map, by
the definition of the quotient norm ({prf:ref}`prop-lattice-quotients`). Conversely, let
$q\colon E\to F$ be a lattice quotient map. Then $q$ is a surjective contraction, its kernel is
a closed ideal, and $q$ induces an isometric lattice isomorphism of $E/\ker q$ onto $F$. So the
following definitions could also be formulated with quotients $E/J$.

:::{prf:definition} Projective Banach lattices
:label: def-projective-banach-lattice

Let $1\leq\lambda<\infty$. A Banach lattice $A$ is *$\lambda$-projective* if for every lattice quotient map $q\colon E\to F$ and every
lattice homomorphism $T\colon A\to F$ there is a lattice homomorphism $S\colon A\to E$ with $qS=T$ and $\|S\|\leq\lambda\|T\|$. A lattice
homomorphism $S\colon A\to E$ with $qS=T$ is called a *lift* of $T$ along $q$. The Banach lattice $A$ is *$\lambda$-projective for separable
Banach lattices* if this holds whenever $E$ is separable. It is *$1^+$-projective* if it is $\lambda$-projective for every $\lambda>1$, and
*$\infty$-projective* if it is $\lambda$-projective for some $\lambda$. The terms *$1^+$-projective for separable Banach lattices* and
*$\infty$-projective for separable Banach lattices* are defined in the same way. Elsewhere the $1^+$-projective Banach lattices are also
called projective.

A number $\lambda\geq1$ is an *admissible factor* of $A$ if $A$ is $\lambda$-projective, and an *admissible factor of $A$ for separable
Banach lattices* if $A$ is $\lambda$-projective for separable Banach lattices. With $\lambda$ every larger number is an admissible factor.
:::

For example, $\mathbb{R}$ is $1^+$-projective. If $T\colon\mathbb{R}\to F$ is a lattice homomorphism and $\lambda>1$, then $u=T1\geq0$,
there is an $x\in E$ with $qx=u$ and $\|x\|\leq\lambda\|u\|$, and $S1=x^+$ defines a lift. One cannot take $\lambda=1$ here, because the
infimum that defines the norm of a quotient $E/J$ need not be attained. By {prf:ref}`prop-factor-one` the number $1$ is an admissible factor
only of the Banach lattice $\{0\}$. All finite-dimensional Banach lattices are $1^+$-projective
([](#sec-projectivity-constants-finite-sums)).

:::{prf:lemma}
:label: lem-separable-quotient

1. Let $q\colon E\to F$ be a contractive lattice homomorphism between Banach lattices such that the image of the open unit ball of $E$ is
   dense in the open unit ball of $F$. Then $q$ is a lattice quotient map.
1. Let $q\colon E\to F$ be a lattice quotient map and $F_0$ a separable closed vector sublattice of $F$. There is a separable closed vector
   sublattice $E_0$ of $E$ such that $q$ restricts to a lattice quotient map of $E_0$ onto $F_0$.
1. Let $1\leq\lambda<\infty$. A separable Banach lattice is $\lambda$-projective if and only if it is $\lambda$-projective for separable
   Banach lattices.
:::

:::{prf:proof}
(1) Let $y\in F$ with $\|y\|<1$, and choose $\delta$ with $0<\delta<1$ and $\|y\|<1-\delta$. By
induction there are $z_n\in E$ with $\|z_n\|<(1-\delta)\delta^n$ and
$\|y-q(z_0+\dots+z_n)\|<(1-\delta)\delta^{n+1}$ for $n\geq0$. Then $x=\sum_nz_n$ satisfies
$\|x\|<1$ and $qx=y$.

(2) Let $D$ be a countable dense subset of the open unit ball of $F_0$. For $d\in D$ choose
$x_d\in E$ with $\|x_d\|<1$ and $qx_d=d$. Let $E_0$ be the closed vector sublattice of $E$
generated by these elements. It is separable, and $q(E_0)\subseteq F_0$. So (1) applies to the
restriction of $q$.

(3) Let $A$ be separable and $\lambda$-projective for separable Banach lattices. Let
$q\colon E\to F$ be a lattice quotient map and $T\colon A\to F$ a lattice homomorphism. The
closure $F_0$ of $T(A)$ is a separable closed vector sublattice of $F$. Let $E_0$ be as in (2).
Then $T$ has a lift $A\to E_0$ of norm at most $\lambda\|T\|$.
:::

:::{prf:lemma}
:label: lem-projective-retract

Let $A$ and $P$ be Banach lattices, let $i\colon A\to P$ and $r\colon P\to A$ be lattice homomorphisms with $ri=\mathrm{id}_A$, and let
$1\leq\lambda<\infty$. If $P$ is $\lambda$-projective, then for every lattice quotient map $q\colon E\to F$ and every lattice homomorphism
$T\colon A\to F$ there is a lattice homomorphism $S\colon A\to E$ with $qS=T$ and $\|S\|\leq\lambda\|i\|\,\|r\|\,\|T\|$. If $P$ is
$\lambda$-projective for separable Banach lattices, the same is true whenever $E$ is separable.
:::

:::{prf:proof}
Let $S'\colon P\to E$ be a lift of $Tr$ with $\|S'\|\leq\lambda\|Tr\|$ and $S=S'i$.
:::

In particular, if $A$ is $\infty$-projective, then so is $A$ with any equivalent lattice norm.
This is not true for $1^+$-projective Banach lattices ({prf:ref}`cor-ell-one-maximum-sum`).

:::{prf:proposition} The factor one
:label: prop-factor-one

Let $X\neq\{0\}$ be a Banach lattice, and let $c(X)$ be the vector lattice of the sequences $u=(u_k)_{k\in\mathbb{N}}$ in $X$ that converge
in norm, with the coordinatewise order and the norm

$$
 \|u\|=\sup_{k\in\mathbb{N}}\|u_k\|+\sum_{k=1}^\infty2^{-k}\|u_k\| .
$$

1. $c(X)$ is a Banach lattice, and $q(u)=\lim_ku_k$ defines a lattice quotient map $q\colon c(X)\to X$. If $q(u)\neq0$, then
   $\|u\|>\|q(u)\|$. If $X$ is separable, then so is $c(X)$.
1. $X$ is not $1$-projective. If $X$ is separable, then $X$ is not $1$-projective for separable Banach lattices.
:::

:::{prf:proof}
(1) The lattice operations of $X$ are continuous ({prf:ref}`prop-lattice-norm`(1)), so $c(X)$ is a vector sublattice of
$\ell^\infty(\mathbb{N},X)$ and $q$ is a lattice homomorphism. Since $X$ is complete, $c(X)$ is closed in $\ell^\infty(\mathbb{N},X)$. The
norm $\|\cdot\|$ of $c(X)$ is a lattice norm, and it lies between $\sup_k\|u_k\|$ and $2\sup_k\|u_k\|$. So $c(X)$ is a Banach lattice, and
$\|q(u)\|\leq\sup_k\|u_k\|\leq\|u\|$. Let $x\in X$ with $\|x\|<1$, and choose $N\in\mathbb{N}$ with $(1+2^{-N})\|x\|<1$. The sequence $u$
with $u_k=0$ for $k\leq N$ and $u_k=x$ for $k>N$ satisfies $q(u)=x$ and $\|u\|=(1+2^{-N})\|x\|<1$. So $q$ is a lattice quotient map. If
$q(u)\neq0$, then $u_k\neq0$ for some $k$, so $\|u\|>\sup_k\|u_k\|\geq\|q(u)\|$. If $D$ is a countable dense subset of $X$, then the
sequences in $D$ that are constant from some index on form a countable dense subset of $c(X)$.

(2) Let $S\colon X\to c(X)$ be a lift of the identity map of $X$ along $q$. For $x\neq0$ we have $\|Sx\|>\|q(Sx)\|=\|x\|$. So $\|S\|>1$,
while the identity map of $X$ has norm $1$.
:::

:::{prf:proposition} Projectivity of free Banach lattices
:label: prop-free-projective

1. The free Banach lattice $\mathrm{FBL}(\Gamma)$, and with it the isometrically lattice isomorphic Banach lattice
   $\mathrm{FBL}^{(1)}[\ell^1(\Gamma)]$, is $1^+$-projective for every set $\Gamma$.
1. Let $A$ be a Banach lattice and $\Gamma$ a dense subset of its closed unit ball. There is a lattice quotient map of
   $\mathrm{FBL}(\Gamma)$ onto $A$.
1. If $A$ is an $\infty$-projective Banach lattice, then the lattice homomorphisms $A\to\mathbb{R}$ separate the points of $A$.
:::

:::{prf:proof}
By {prf:ref}`prop-free-lattice-set`(1) we can replace $\mathrm{FBL}(\Gamma)$ by $L=\mathrm{FBL}^{(1)}[\ell^1(\Gamma)]$. If $\Gamma$ is
empty, then $L=\{0\}$, and (1) is clear. Let $\Gamma\neq\emptyset$, and let $j\colon\ell^1(\Gamma)\to L$ be the canonical map. By
{prf:ref}`lem-free-lattice-extension`, for every bounded linear map $v$ of $\ell^1(\Gamma)$ into a Banach lattice there is a unique lattice
homomorphism $\widehat{v}$ on $L$ with $\widehat{v}j=v$, and $\|\widehat{v}\|=\|v\|$.

(1) Let $q\colon E\to F$ be a lattice quotient map, $T\colon L\to F$ a lattice homomorphism, and
$\lambda>1$. For $\gamma\in\Gamma$ there is an $x_\gamma\in E$ with $qx_\gamma=Tje_\gamma$ and
$\|x_\gamma\|\leq\lambda\|T\|$. The linear map $v\colon\ell^1(\Gamma)\to E$ with
$v(a)=\sum_\gamma a_\gamma x_\gamma$ has norm at most $\lambda\|T\|$, and $q\widehat{v}j=qv=Tj$.
So $q\widehat{v}=T$ and $\|\widehat{v}\|\leq\lambda\|T\|$.

(2) Let $v\colon\ell^1(\Gamma)\to A$ be the contraction with $ve_\gamma=\gamma$. The elements
$t\gamma=\widehat{v}(tje_\gamma)$ with $\gamma\in\Gamma$ and $0<t<1$ are dense in the open unit
ball of $A$. So $\widehat{v}$ is a lattice quotient map by
{prf:ref}`lem-separable-quotient`(1).

(3) Let $q\colon L\to A$ be as in (2), and let $S$ be a lattice homomorphism with
$qS=\mathrm{id}_A$. By {prf:ref}`thm-free-p-convex` we can regard $L$ as a vector lattice of
functions on a set, with the pointwise operations. If $x\in A$ and $x\neq0$, then $Sx\neq0$, so
$Sx$ has a nonzero value at some point. The composition of $S$ and the evaluation at this point
is a lattice homomorphism $A\to\mathbb{R}$ that does not vanish at $x$.
:::

The norm of a section of a quotient map of $\mathrm{FBL}(\mathbb{N})$ is an exact measure for lifts of a separable Banach lattice, if the
images of the free generators lie in the open unit ball.

:::{prf:proposition} Sections of free quotient maps
:label: prop-free-quotient-section

Let $X\neq\{0\}$ be a separable Banach lattice, let $a_1,a_2,\dots$ be a dense sequence in the open unit ball of $X$, and let
$q\colon\mathrm{FBL}(\mathbb{N})\to X$ be the lattice homomorphism with $qd_l=a_l$ for $l\in\mathbb{N}$.

1. $q$ is a lattice quotient map.
1. For $1\leq\lambda<\infty$ the following are equivalent.

   1. $X$ is $\lambda$-projective.
   1. $X$ is $\lambda$-projective for separable Banach lattices.
   1. There is a lattice homomorphism $S\colon X\to\mathrm{FBL}(\mathbb{N})$ with $qS=\mathrm{id}_X$ and $\|S\|\leq\lambda$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-free-lattice-set`(4) the map $q$ exists, and $\|q\|=\sup_l\|a_l\|\leq1$. For $0<t<1$ the elements $td_l$ have norm
$t<1$, and the elements $ta_l=q(td_l)$ with $l\in\mathbb{N}$ and $0<t<1$ are dense in the open unit ball of $X$. So $q$ is a lattice
quotient map by {prf:ref}`lem-separable-quotient`(1).

(2) Clearly (a) implies (b). Suppose (b). By {prf:ref}`prop-free-lattice-truncations`(5) the Banach lattice $\mathrm{FBL}(\mathbb{N})$ is
separable, so the identity map of $X$ has a lift $S$ along $q$ with $\|S\|\leq\lambda$. Suppose (c). Let $p\colon E\to F$ be a lattice
quotient map and $T\colon X\to F$ a lattice homomorphism. If $T=0$, then $0$ is a lift of $T$. Otherwise we can suppose that $\|T\|=1$. Then
$\|Ta_l\|\leq\|a_l\|<1$, so there is an $x_l\in E$ with $\|x_l\|<1$ and $px_l=Ta_l$. By {prf:ref}`prop-free-lattice-set`(4) there is a
contractive lattice homomorphism $R\colon\mathrm{FBL}(\mathbb{N})\to E$ with $Rd_l=x_l$ for all $l$. The lattice homomorphisms $pR$ and $Tq$
agree at the free generators, so $pR=Tq$. Hence $pRS=TqS=T$ and $\|RS\|\leq\lambda$.
:::

:::{prf:proposition} Disjoint families
:label: prop-projective-disjoint-families

Let $A$ be an $\infty$-projective Banach lattice and $(x_i)_{i\in I}$ a family of nonzero elements of $A$ with $x_i\perp x_k$ for $i\neq k$.
Then $I$ is countable.
:::

:::{prf:proof}
By {prf:ref}`prop-free-projective`(2) there are a set $\Gamma$ and a lattice quotient map $q\colon\mathrm{FBL}(\Gamma)\to A$. Since $A$ is
$\infty$-projective, there is a lattice homomorphism $S\colon A\to\mathrm{FBL}(\Gamma)$ with $qS=\mathrm{id}_A$. It is injective. So the
elements $Sx_i$ are nonzero and pairwise disjoint, and $I$ is countable by {prf:ref}`prop-free-disjoint-families`.
:::

:::{prf:definition} Absolute neighbourhood retracts
:label: def-absolute-neighbourhood-retract

A compact Hausdorff space $K$ is an *absolute neighbourhood retract* if for every compact
Hausdorff space $L$ that contains $K$ as a subspace there are an open set $U\subseteq L$ with
$K\subseteq U$ and a continuous map $r\colon U\to K$ with $r(t)=t$ for all $t\in K$.
:::

For metrisable spaces it is enough to know one neighbourhood in one cube.

:::{prf:lemma} Metrisable absolute neighbourhood retracts
:label: lem-metrizable-retracts

For a non-empty compact metrisable space $K$ the following are equivalent.

1. $K$ is an absolute neighbourhood retract.
1. For every compact metrisable space $L$ that contains $K$ as a subspace there are an open set $U\subseteq L$ with $K\subseteq U$ and a
   continuous map $r\colon U\to K$ with $r(t)=t$ for all $t\in K$.
1. There are a subspace $K'$ of $[0,1]^{\mathbb{N}}$ that is homeomorphic to $K$, an open set $W\subseteq[0,1]^{\mathbb{N}}$ with
   $K'\subseteq W$, and a continuous map $r\colon W\to K'$ with $r(t)=t$ for all $t\in K'$.
:::

:::{prf:proof}
Clearly (1) implies (2). Suppose (2). By {prf:ref}`thm-hilbert-cube` there is a subspace $K'$ of $[0,1]^{\mathbb{N}}$ that is homeomorphic
to $K$. The space $[0,1]^{\mathbb{N}}$ is compact and metrisable, so (3) follows from (2) for a space $L$ that is homeomorphic to
$[0,1]^{\mathbb{N}}$.

Suppose (3), and let $e\colon K\to K'$ be a homeomorphism. Let $L$ be a compact Hausdorff space that contains $K$ as a subspace. Then $K$ is
closed in $L$, and $L$ is normal. By Tietze's extension theorem for each coordinate there is a continuous map $\Phi\colon
L\to[0,1]^{\mathbb{N}}$ with $\Phi(t)=e(t)$ for $t\in K$. The set $U=\Phi^{-1}(W)$ is open and contains $K$, and
$\varrho(t)=e^{-1}(r(\Phi(t)))$ defines a continuous map $\varrho\colon U\to K$ with $\varrho(t)=t$ for $t\in K$.
:::

:::{prf:theorem} Projective lattices of continuous functions
:label: thm-projective-continuous-functions

For a non-empty compact Hausdorff space $K$ the following are equivalent.

1. $C(K)$ is $1^+$-projective.
1. $C(K)$ is $\infty$-projective.
1. $K$ is an absolute neighbourhood retract.
:::

:::{prf:proof}
Clearly (1) implies (2). Suppose (2), and let $L$ be a compact Hausdorff space that contains
$K$. By Tietze's extension theorem the restriction $q\colon C(L)\to C(K)$ is a lattice quotient
map. So there is a lattice homomorphism $S\colon C(K)\to C(L)$ with $(Sf)|_K=f$ for all
$f\in C(K)$. Let $h=S1$ and $U=\{t\in L:h(t)>0\}$. Then $U$ is open and contains $K$. For
$t\in U$ the map $f\mapsto(Sf)(t)/h(t)$ is a lattice homomorphism $C(K)\to\mathbb{R}$ with the
value $1$ at the constant function $1$, so it is the evaluation at a unique point $r(t)\in K$
({prf:ref}`thm-kakutani-am`). The functions $f\circ r=(Sf)|_U/h|_U$ with $f\in C(K)$ are
continuous, so $r$ is continuous. If $t\in K$, then $f(r(t))=f(t)$ for all $f$, so $r(t)=t$.

Suppose (3). We first show the following. *Let $L$ be a compact Hausdorff space,
$L_0\subseteq L$ a closed set, and $\varphi\colon L_0\to K$ a continuous map. Then $\varphi$
extends to a continuous map $\theta\colon U\to K$ on an open set $U\supseteq L_0$.* We can
suppose that $K$ is a subspace of a product $P=[0,1]^\Gamma$. Let $r\colon W\to K$ be a
continuous map on an open set $W\subseteq P$ with $K\subseteq W$ and $r(t)=t$ for $t\in K$. By
Tietze's extension theorem for each coordinate, $\varphi$ extends to a continuous map
$\Phi\colon L\to P$. Let $U=\Phi^{-1}(W)$ and $\theta=r\circ\Phi|_U$.

Let $q\colon E\to F$ be a lattice quotient map, $T\colon C(K)\to F$ a lattice homomorphism with
$T\neq0$, and $\lambda>1$. Let $u=T1$. Then $u\geq0$ and $u\neq0$. There is an $e\in E$ with
$qe=u$ and $\|e\|\leq\lambda\|u\|\leq\lambda\|T\|$, and we can suppose that $e\geq0$, since
$q(e^+)=u$. By {prf:ref}`prop-principal-ideals` and {prf:ref}`thm-kakutani-am` we can
identify $E_e$ with $C(L)$ and $F_u$ with $C(L')$ for compact Hausdorff spaces $L$ and $L'$,
such that $e$ and $u$ are the constant functions $1$. The map $q$ maps $E_e$ onto $F_u$
({prf:ref}`prop-lattice-quotients`). By {prf:ref}`thm-kakutani-am` there are
continuous maps $\psi\colon L'\to L$ and $\varphi\colon L'\to K$ with $qf=f\circ\psi$ for
$f\in C(L)$ and $Tg=g\circ\varphi$ for $g\in C(K)$. Since every function in $C(L')$ is of the
form $f\circ\psi$, the map $\psi$ is injective. So it is a homeomorphism onto a closed set
$L_0\subseteq L$. The continuous map $\varphi\circ\psi^{-1}\colon L_0\to K$ extends to a
continuous map $\theta\colon U\to K$ on an open set $U\supseteq L_0$. Let $w\colon L\to[0,1]$ be
a continuous function with $w=1$ on $L_0$ and $w=0$ outside a closed subset of $U$. For
$g\in C(K)$ let $Sg=w\cdot(g\circ\theta)$ on $U$ and $Sg=0$ on $L\setminus U$. Then $S$ is a
lattice homomorphism of $C(K)$ into $C(L)=E_e\subseteq E$. We have
$q(Sg)=(Sg)\circ\psi=g\circ\varphi=Tg$ and $|Sg|\leq\|g\|e$. So
$\|S\|\leq\|e\|\leq\lambda\|T\|$.
:::

:::{prf:lemma} Retracts of cubes
:label: lem-cube-retract

Let $K$ be a compact Hausdorff space and $\Gamma$ a set, and let $s\colon K\to[0,1]^\Gamma$ and $r\colon[0,1]^\Gamma\to K$ be continuous
maps with $r(s(t))=t$ for all $t\in K$. Then $K$ has the Tietze extension property. If $L$ is a compact Hausdorff space that contains $K$ as
a subspace, then there is a continuous map $\varrho\colon L\to K$ with $\varrho(t)=t$ for all $t\in K$. In particular $K$ is an absolute
neighbourhood retract, and $C(K)$ is $1^+$-projective.
:::

:::{prf:proof}
The first statement follows from parts (2) and (3) of {prf:ref}`prop-tietze-extension-property`. The space $L$ is normal and $K$ is closed
in $L$, so the identity map of $K$ extends to a continuous map $\varrho\colon L\to K$. Hence we can take $U=L$ in
{prf:ref}`def-absolute-neighbourhood-retract`. The space $K$ is not empty, because $r$ is defined on a non-empty space. So $C(K)$ is
$1^+$-projective by {prf:ref}`thm-projective-continuous-functions`.
:::

:::{prf:example}
:label: ex-convergent-sequences-not-projective

By Tietze's extension theorem $[0,1]$ is an absolute neighbourhood retract, so $C([0,1])$ is
$1^+$-projective. The space $c$ of convergent sequences is isometrically lattice isomorphic to
$C(K)$, where $K=\{0\}\cup\{\frac1n:n\in\mathbb{N}\}$. It is not $\infty$-projective. Otherwise
there would be a continuous map $r\colon U\to K$ on a neighbourhood $U$ of $K$ in $[0,1]$ with
$r(t)=t$ for $t\in K$. It would be constant on an interval $[0,\delta]\subseteq U$ with
$\delta>0$, because the connected subsets of $K$ have at most one point, and this is impossible.
On the other hand, $c$ is isometrically lattice isomorphic to the quotient of $C([0,1])$ by the
closed ideal of the functions that vanish on $K$. So quotients of $1^+$-projective Banach
lattices by closed ideals need not be $\infty$-projective.
:::

:::{prf:proposition} Subsequences with a lower $\ell^1$-estimate
:label: prop-ell-one-subsequence

Let $1\leq\lambda<\infty$, and let $A$ be a Banach lattice that is $\lambda$-projective for separable Banach lattices. Let $T\colon A\to
c_0$ be a lattice homomorphism, and let $x_1,x_2,\dots$ be pairwise disjoint elements of $A_+$ such that the $n$-th coordinate of $Tx_n$ is
at least $1$ for every $n$. Then there are $n_1<n_2<\cdots$ with

$$
 \Bigl\|\sum_{i=1}^Na_ix_{n_i}\Bigr\|\geq\frac{1}{2\lambda\|T\|}\sum_{i=1}^N|a_i|\qquad(N\in\mathbb{N},\ a_1,\dots,a_N\in\mathbb{R}).
$$
:::

:::{prf:proof}
We construct a lattice quotient map
$q\colon E\to c_0$. A sequence $(n_1,k_1),\dots,(n_N,k_N)$ in $\mathbb{N}\times\mathbb{N}$ is
called *admissible* if $n_i<n_{i+1}$ and $k_i\leq n_{i+1}$ for $1\leq i<N$. For a function
$f\colon\mathbb{N}\times\mathbb{N}\to\mathbb{R}$ let $\|f\|$ be the supremum of the sums
$\sum_{i=1}^N|f(n_i,k_i)|$ over all admissible sequences. The functions with $\|f\|<\infty$ form
a Banach lattice for the pointwise order. Let $V$ be the set of the functions $f$ such that
$k\mapsto f(n,k)$ is constant for large $k$ for every $n$, and is $0$ for all but finitely many
$n$. The functions in $V$ have finite norm, because an admissible sequence contains at most one
pair $(n,k)$ for each $n$. They form a vector sublattice. Let $E$ be its closure, which is a
separable Banach lattice. Since one pair is an admissible sequence, $|f(n,k)|\leq\|f\|$. So
$qf=(\lim_kf(n,k))_n$ defines a contractive lattice homomorphism $q\colon E\to c_0$.

Let $y=(y_1,\dots,y_M,0,0,\dots)$, and let $f(n,k)=y_n$ if $n\leq M<k$, and $f(n,k)=0$
otherwise. Then $f\in V$ and $qf=y$. If $(n_i,k_i)$ with $i<N$ belongs to an admissible sequence
and $n_i\leq M<k_i$, then $n_{i+1}\geq k_i>M$. So at most one pair of an admissible sequence
contributes to the sum for $f$, and $\|f\|=\max_n|y_n|$. Hence $q$ is a lattice quotient map by
{prf:ref}`lem-separable-quotient`(1).

Let $S\colon A\to E$ be a lattice homomorphism with $qS=T$ and $\|S\|\leq\lambda\|T\|$. Then
$\lim_k(Sx_n)(n,k)\geq1$, so there is a $k(n)$ with $(Sx_n)(n,k(n))\geq\frac12$. Choose
$n_1<n_2<\cdots$ with $n_{i+1}\geq k(n_i)$. The functions $Sx_{n_i}$ are positive and pairwise
disjoint, and the sequence of the pairs $(n_i,k(n_i))$ with $i\leq N$ is admissible. So

$$
\begin{aligned}
 \lambda\|T\|\,\Bigl\|\sum_{i=1}^Na_ix_{n_i}\Bigr\|&\geq\Bigl\|\sum_{i=1}^N|a_i|Sx_{n_i}\Bigr\|\\
 &\geq\sum_{i=1}^N|a_i|\,(Sx_{n_i})(n_i,k(n_i))\geq\frac12\sum_{i=1}^N|a_i| .
\end{aligned}
$$
:::

:::{prf:corollary}
:label: cor-sequence-lattices-not-projective

Let $\Gamma$ be an infinite set and $1<p<\infty$. The Banach lattices $c_0(\Gamma)$ and
$\ell^p(\Gamma)$ are not $\infty$-projective, not even for separable Banach lattices.
:::

:::{prf:proof}
Let $\mathbb{N}\subseteq\Gamma$. Apply {prf:ref}`prop-ell-one-subsequence` to the
restriction of functions to $\mathbb{N}$, which is a lattice homomorphism into $c_0$, and to
$x_n=e_n$. The norm of a sum of $N$ different elements $e_n$ is $1$ in $c_0(\Gamma)$ and
$N^{1/p}$ in $\ell^p(\Gamma)$.
:::

:::{prf:example}
:label: ex-sublattices-not-projective

*Closed vector sublattices of $1^+$-projective Banach lattices need not be
$\infty$-projective.* For $n\in\mathbb{N}$ let $b_n\in C([0,1])$ be a function with values in
$[0,1]$ that vanishes outside $(\frac1{n+1},\frac1n)$ and has the value $1$ at some point. Then
$a\mapsto\sum_na_nb_n$ is an isometric lattice homomorphism of $c_0$ into $C([0,1])$. The space
$C([0,1])$ is $1^+$-projective, and $c_0$ is not $\infty$-projective.

The space $c$ does not give an example in $C([0,1])$. The map of $c$ into
$C([0,1])$ whose values are affine on the intervals $[\frac1{n+1},\frac1n]$ is not a lattice homomorphism, since the maximum
of two affine functions need not be affine. In fact $c$ is not lattice isomorphic to a closed
vector sublattice of $C([0,1])$. Otherwise there would be a lattice homomorphism
$S\colon c\to C([0,1])$ and a $\delta>0$ with $\|Sx\|\geq\delta\|x\|$ for all $x\in c$. Let $w$
be the image of the constant sequence $1$, and choose $t_n\in[0,1]$ with
$(Se_n)(t_n)\geq\delta$. Then $w(t_n)\geq\delta$. Let $t$ be an accumulation point of the
sequence $(t_n)$. Then $w(t)\geq\delta$, so $w>0$ on an interval $I$ that is a neighbourhood of
$t$ in $[0,1]$. Let $K$ be as in {prf:ref}`ex-convergent-sequences-not-projective`, and
identify $c$ with $C(K)$. For $s\in I$ the map $x\mapsto(Sx)(s)/w(s)$ is the evaluation at a
point $\theta(s)$ of $K$ ({prf:ref}`thm-kakutani-am`). The map $\theta\colon I\to K$ is
continuous, so it is constant. But $\theta(t_n)=\frac1n$ for all $n$ with $t_n\in I$, and there
are infinitely many such $n$.
:::

(sec-projective-distortion)=
## Equivalent norms and order units

An equivalent lattice norm on a $1^+$-projective Banach lattice need not be $1^+$-projective ({prf:ref}`cor-ell-one-maximum-sum`), but it is
$\infty$-projective. The following number measures how far a given norm is from the equivalent $1^+$-projective norms.

:::{prf:definition} Projective distortion
:label: def-projective-distortion

Let $X$ be a Banach lattice with the norm $\|\cdot\|$. An *equivalent lattice norm* on $X$ is a lattice norm $N$ on the vector lattice $X$
for which there are real numbers $0<a\leq b$ with

$$
 a\|x\|\leq N(x)\leq b\|x\|\qquad(x\in X).
$$

Then $X$ with the norm $N$ is a Banach lattice, which we denote by $(X,N)$. The *distortion* of $N$ is the least of the numbers $b/a$ for
these pairs $(a,b)$. The *projective distortion* $d(X)$ of $X$ is the infimum of the distortions of the equivalent lattice norms $N$ on $X$
for which $(X,N)$ is $1^+$-projective. If there is no such norm, then $d(X)=\infty$.
:::

If $X\neq\{0\}$, the least quotient is attained for the infimum $a$ and the supremum $b$ of the numbers $N(x)/\|x\|$ with $x\neq0$. It does
not change if $N$ is multiplied by a positive number, so one can suppose that $\|x\|\leq N(x)\leq D\|x\|$, where $D$ is the distortion. We
have $d(X)\geq1$ for every $X$, and $d(\{0\})=1$. By {prf:ref}`prop-positive-operators` all complete lattice norms on the vector lattice $X$
are equivalent to $\|\cdot\|$.

:::{prf:proposition} Rules for the projective distortion
:label: prop-projective-distortion

Let $X$ be a Banach lattice and $N$ an equivalent lattice norm on $X$ of distortion $D$.

1. If $\lambda$ is an admissible factor of $(X,N)$, then $D\lambda$ is an admissible factor of $X$.
1. Every real number $\lambda>d(X)$ is an admissible factor of $X$. So $X$ is $\infty$-projective if $d(X)<\infty$, and $X$ is
   $1^+$-projective if and only if $d(X)=1$.
1. Let $Y$ be a projection band of $X$. Every admissible factor of $(X,N)$ is an admissible factor of $Y$ with the restriction of $N$.
   Moreover $d(Y)\leq d(X)$.
1. Let $X\neq\{0\}$, and let $U$ be a lattice isomorphism of $X$ onto a Banach lattice $Y$. Then $d(Y)\leq\|U\|\,\|U^{-1}\|\,d(X)$.
1. If $X\neq\{0\}$, then $d(X)$ is the infimum of the numbers $\|U\|\,\|U^{-1}\|$ for the lattice isomorphisms $U$ of $X$ onto
   $1^+$-projective Banach lattices. It is $\infty$ if there are none.

Parts (1) and (3) are also true for the admissible factors for separable Banach lattices.
:::

:::{prf:proof}
For $X=\{0\}$ all statements are clear. Let $X\neq\{0\}$, and let $a$ and $b$ be real numbers with $a\|x\|\leq N(x)\leq b\|x\|$ for $x\in X$
and $D=b/a$.

(1) The identity maps $X\to(X,N)$ and $(X,N)\to X$ have norms at most $b$ and $a^{-1}$. So the statement follows from
{prf:ref}`lem-projective-retract` with $P=(X,N)$.

(2) Let $\lambda>d(X)$. There is an equivalent lattice norm of distortion $D'<\lambda$ for which $X$ is $1^+$-projective. So $\lambda/D'>1$
is an admissible factor for this norm, and $\lambda$ is an admissible factor of $X$ by (1). In particular $X$ is $1^+$-projective if
$d(X)=1$. Conversely, if $X$ is $1^+$-projective, then $\|\cdot\|$ is one of the norms in the definition of $d(X)$, and its distortion is
$1$.

(3) Let $P\colon X\to Y$ be the band projection. By {prf:ref}`prop-bands`(2) we have $|Px|=P|x|\leq|x|$, so $P$ is a lattice homomorphism,
and it is a contraction for every lattice norm on $X$. The band $Y$ is closed ({prf:ref}`prop-lattice-norm`(4)), so $Y$ with the restriction
of $N$ is a Banach lattice. {prf:ref}`lem-projective-retract` for the inclusion $Y\to X$ and $P$ shows that $Y$ with the restriction of $N$
has the admissible factors of $(X,N)$. If $(X,N)$ is $1^+$-projective, it follows that $Y$ with the restriction of $N$ is $1^+$-projective,
and the distortion of this restriction is at most $D$. So $d(Y)\leq d(X)$.

(4) By {prf:ref}`prop-positive-operators` the maps $U$ and $U^{-1}$ are bounded. Suppose that $(X,N)$ is $1^+$-projective, and let
$N'(y)=N(U^{-1}y)$ for $y\in Y$. This is a lattice norm, and $U$ is an isometric lattice isomorphism of $(X,N)$ onto $(Y,N')$. So $(Y,N')$
is $1^+$-projective. For $y\in Y$ we have

$$
 \frac{a}{\|U\|}\|y\|\leq a\|U^{-1}y\|\leq N'(y)\leq b\|U^{-1}y\|\leq b\|U^{-1}\|\,\|y\| .
$$

So the distortion of $N'$ is at most $\|U\|\,\|U^{-1}\|D$.

(5) Let $U$ be a lattice isomorphism of $X$ onto a $1^+$-projective Banach lattice $Y$. By (4) for $U^{-1}$ and (2) we have
$d(X)\leq\|U^{-1}\|\,\|U\|\,d(Y)=\|U\|\,\|U^{-1}\|$. Conversely, let $(X,N)$ be $1^+$-projective. The identity map $U\colon X\to(X,N)$ is a
lattice isomorphism with $\|U\|\,\|U^{-1}\|\leq ba^{-1}=D$.
:::

So $d(X)<\infty$ if and only if $X$ is lattice isomorphic to a $1^+$-projective Banach lattice. If $X$ has an order unit, this is the case
as soon as $X$ is $\infty$-projective.

:::{prf:proposition} Order units
:label: prop-projective-order-unit

Let $X\neq\{0\}$ be a Banach lattice with an order unit. The following are equivalent.

1. $X$ is $\infty$-projective.
1. $X$ is lattice isomorphic to $C(K)$ for a non-empty compact Hausdorff space $K$ that is an absolute neighbourhood retract.
1. $d(X)<\infty$.
:::

:::{prf:proof}
Suppose (1), and let $u$ be an order unit of $X$. By parts (1) and (2) of {prf:ref}`prop-principal-ideals` the norm $\|\cdot\|_u$ is
equivalent to the norm of $X$, and $X$ with $\|\cdot\|_u$ is an AM-space with unit $u$. By {prf:ref}`thm-kakutani-am` it is isometrically
lattice isomorphic to $C(K)$ for a compact Hausdorff space $K$, which is not empty since $X\neq\{0\}$. By {prf:ref}`lem-projective-retract`
$C(K)$ is $\infty$-projective, so $K$ is an absolute neighbourhood retract by {prf:ref}`thm-projective-continuous-functions`. Suppose (2).
Then $C(K)$ is $1^+$-projective by the same theorem, and (3) follows from {prf:ref}`prop-projective-distortion`(5). By
{prf:ref}`prop-projective-distortion`(2) condition (3) implies (1).
:::

(sec-semiprojective-lattices)=
## Semiprojective Banach lattices

:::{prf:definition} Semiprojective, $\ell$-open, and $\ell$-closed Banach lattices
:label: def-semiprojective-banach-lattice

Let $A$ be a Banach lattice.

1. $A$ is *semiprojective* if the following holds. Let $B$ be a separable Banach lattice, $I_1\subseteq I_2\subseteq\cdots$ closed ideals of
   $B$, $I$ the closure of $\bigcup_nI_n$, and $\pi_n\colon B/I_n\to B/I$ the canonical map. For every contractive lattice homomorphism
   $T\colon A\to B/I$ there is an $n\in\mathbb{N}$ such that for every $\varepsilon>0$ there is a lattice homomorphism $S\colon A\to B/I_n$
   with $\pi_nS=T$ and $\|S\|\leq1+\varepsilon$.
1. Let $q\colon E\to F$ be a lattice quotient map. A contractive lattice homomorphism $T\colon A\to F$ is *$1^+$-liftable* along $q$ if for
   every $\varepsilon>0$ there is a lattice homomorphism $S\colon A\to E$ with $qS=T$ and $\|S\|\leq1+\varepsilon$. The Banach lattice $A$
   is *$\ell$-open* if for every lattice quotient map $q\colon E\to F$ with $E$ separable the set of the $1^+$-liftable maps is open in the
   set of all contractive lattice homomorphisms $A\to F$, with the topology of pointwise convergence in the norm of $F$. It is
   *$\ell$-closed* if these sets are closed.
:::

In (1) the number $n$ must not depend on $\varepsilon$, and $A$ need not be separable. There are
corresponding notions for $C^*$-algebras. For a compact metrisable space $K$ the
$C^*$-algebra of the continuous complex functions on $K$ is semiprojective if and only if it is
$\ell$-open, and if and only if $K$ is an absolute neighbourhood retract of covering dimension
at most $1$. Every $\ell$-open $C^*$-algebra is
$\ell$-closed.

:::{prf:theorem} Characterisation of semiprojective Banach lattices
:label: thm-semiprojective-characterisation

For a Banach lattice $A$ the following are equivalent.

1. $A$ is semiprojective.
1. $A$ is $1^+$-projective for separable Banach lattices.
1. $A$ is $\ell$-open.
1. Let $B$, $I_n$, $I$, and $\pi_n$ be as in {prf:ref}`def-semiprojective-banach-lattice`(1). For every contractive lattice homomorphism
   $T\colon A\to B/I$ and every $\varepsilon>0$ there are an $n\in\mathbb{N}$ and a lattice homomorphism $S\colon A\to B/I_n$ with
   $\pi_nS=T$ and $\|S\|\leq1+\varepsilon$.

If these conditions hold, then $A$ is $\ell$-closed.
:::

:::{prf:proof}
Clearly (1) implies (4). Suppose (4). Let $q\colon E\to F$ be a lattice quotient map with $E$
separable, $T\colon A\to F$ a lattice homomorphism with $\|T\|=1$, and $\varepsilon>0$.
{prf:ref}`prop-quotient-tower`, which is proved below, gives $B$, $I_n$, $I$, and $\pi_n$
as in {prf:ref}`def-semiprojective-banach-lattice`(1), an isometric lattice isomorphism
$V$ of $F$ onto $B/I$, and contractive lattice homomorphisms $p_n\colon B/I_n\to E$ with
$Vqp_n=\pi_n$. By (4) there are an $n$ and a lattice homomorphism $S'\colon A\to B/I_n$ with
$\pi_nS'=VT$ and $\|S'\|\leq1+\varepsilon$. Let $S=p_nS'$. Then $VqS=\pi_nS'=VT$, so $qS=T$, and
$\|S\|\leq1+\varepsilon$. This proves (2).

Suppose (2), and let $B$, $I_n$, $I$, $\pi_n$, and $T$ be as in the definition of
semiprojectivity. For every $\varepsilon>0$ there is a lift $S'\colon A\to B$ of $T$ with
$\|S'\|\leq1+\varepsilon$. Its composition with the quotient map $B\to B/I_1$ is a lift to
$B/I_1$. So (1) holds with $n=1$. Moreover, every contractive lattice homomorphism $A\to F$ is
$1^+$-liftable along every lattice quotient map $E\to F$ with $E$ separable, so $A$ is
$\ell$-open and $\ell$-closed.

Suppose (3). Let $q\colon E\to F$ be a lattice quotient map with $E$ separable and
$T\colon A\to F$ a contractive lattice homomorphism. Let $Z$ be the set of the $t\in[0,1]$ for
which $tT$ is $1^+$-liftable along $q$. Then $0\in Z$, and $Z$ is open in $[0,1]$, because
$t\mapsto tT$ is continuous for the topology of pointwise convergence. We show that $Z$ is
closed. Let $t_i\in Z$ converge to $t\in[0,1]$. If $t=0$, then $t\in Z$. Let $t>0$ and
$\varepsilon>0$. If $t_i>0$ and $S$ is a lift of $t_iT$ with $\|S\|\leq1+\frac{\varepsilon}2$,
then $\frac{t}{t_i}S$ is a lift of $tT$ of norm at most $\frac{t}{t_i}(1+\frac{\varepsilon}2)$,
and this is less than $1+\varepsilon$ for large $i$. So $t\in Z$. Since $[0,1]$ is connected,
$1\in Z$, and $T$ is $1^+$-liftable. By multiplication with positive numbers we obtain (2).
:::

The proof that (4) implies (2) uses the following construction. A lattice quotient map $E\to F$
with $E$ separable is represented by a sequence $(I_n)$ as in
{prf:ref}`def-semiprojective-banach-lattice`(1), such that lifts to $B/I_n$ give lifts to
$E$ without an increase of the norm. One can also use a lattice of continuous functions
$[0,1]\to E$ for this purpose, but the norm of the lift to $E$ obtained in this way depends on $n$.

:::{prf:lemma}
:label: lem-lattice-multipliers

Let $E$ be a Banach lattice, $h\in E_+$ with $h\neq0$, and $H$ the closure of $E_h$. Identify
$E_h$ with a space $C(K)$ such that $h$ is the constant function $1$
({prf:ref}`prop-principal-ideals` and {prf:ref}`thm-kakutani-am`). For every
$w\in C(K)$ with $0\leq w\leq1$ the map $f\mapsto wf$ of $C(K)$ extends uniquely to a continuous
map $M_w\colon H\to H$. It is a lattice homomorphism, and $|M_wx|\leq|x|$ for all $x\in H$.
:::

:::{prf:proof}
For $f\in C(K)=E_h$ we have $|wf|=w|f|\leq|f|$, so $\|wf\|\leq\|f\|$ for the norm of $E$. Hence
$f\mapsto wf$ extends to a linear contraction $M_w$ of $H$. The lattice operations of $E$ are
continuous and $E_+$ is closed, so $M_w|x|=|M_wx|\leq|x|$ for all $x\in H$.
:::

:::{prf:lemma} Cut-off maps for an ideal
:label: lem-ideal-cutoffs

Let $J$ be a closed ideal of a separable Banach lattice $E$. There are lattice homomorphisms $M_n\colon E\to E$, $n\in\mathbb{N}$, such that
$|M_nx|\leq|x|$ and $x-M_nx\in J$ for all $x\in E$, and $\|M_nx\|\to0$ for all $x\in J$. Moreover $0\leq M_{n+1}x\leq M_nx\leq x$ for all
$x\in E_+$ and $n\in\mathbb{N}$.
:::

:::{prf:proof}
Suppose that $E\neq\{0\}$. By {prf:ref}`prop-principal-ideals`(4) there are $e\in E_+$ and $j\in J_+$ such that $E_e$ is dense in $E$ and
$J_j$ is dense in $J$. Let $v=e+j$. Then $E_v$ is dense in $E$. Identify $E_v$ with a space $C(K)$ such that $v$ is the constant function
$1$. Then $0\leq j\leq1$. Let $w_n=(1-nj)^+\in C(K)$, and let $M_n=M_{w_n}$ be the map of {prf:ref}`lem-lattice-multipliers`. Since $0\leq
w_{n+1}\leq w_n\leq1$, we have $0\leq M_{n+1}x\leq M_nx\leq x$ for all positive elements $x$ of $E_v$. These are dense in $E_+$, because
$x_k\to x\in E_+$ implies $x_k^+\to x$. So the inequalities are true for all $x\in E_+$.

If $|x|\leq dv$ with $d\geq0$, then $|x-M_nx|\leq d(1-w_n)\leq dnj$, so $x-M_nx\in J$. Since
$E_v$ is dense and $J$ is closed, $x-M_nx\in J$ for all $x\in E$. For real $t\geq0$ we have
$t(1-nt)^+\leq\frac1{4n}$, so $0\leq M_nj\leq\frac1{4n}v$. Hence $\|M_nx\|\to0$ for all
$x\in J_j$, and for all $x\in J$, because the maps $M_n$ are contractions.
:::

:::{prf:corollary} Cut-off maps and the quotient norm
:label: cor-decreasing-cutoffs

Let $q\colon E\to F$ be a lattice quotient map with $E$ separable. There are contractive lattice homomorphisms $M_n\colon E\to E$,
$n\in\mathbb{N}$, with $qM_n=q$ and $0\leq M_{n+1}x\leq M_nx\leq x$ for $x\in E_+$, such that

$$
 \|M_nj\|\to0\quad(j\in\ker q)\qquad\text{and}\qquad\|M_nx\|\to\|qx\|\quad(x\in E).
$$

Moreover $\|M_nM_{n-1}\cdots M_kx\|\to\|qx\|$ for $n\to\infty$, for every $k\in\mathbb{N}$ and $x\in E$.
:::

:::{prf:proof}
Let $J=\ker q$, and let $M_n$ be the maps of {prf:ref}`lem-ideal-cutoffs`. They are contractions, since $|M_nx|\leq|x|$, and $qM_n=q$, since
$x-M_nx\in J$. Let $C_n$ be $M_n$, or let $C_n=M_nM_{n-1}\cdots M_k$ for $n\geq k$. Then $qC_n=q$, so $\|C_nx\|\geq\|qx\|$ for $x\in E$. Let
$j\in J$. Since $M_{n-1}\cdots M_k|j|\leq|j|$, we have $|C_nj|=C_n|j|\leq M_n|j|$, so $\|C_nj\|\to0$. For $x\in E$ it follows that

$$
 \|C_nx\|\leq\|C_n(x+j)\|+\|C_nj\|\leq\|x+j\|+\|C_nj\| ,
$$

and the upper limit of $\|C_nx\|$ is at most $\|x+j\|$. The infimum of the numbers $\|x+j\|$ with $j\in J$ is $\|qx\|$, because $q$ induces
an isometry of $E/J$ onto $F$.
:::

:::{prf:proposition} Quotient maps and increasing sequences of ideals
:label: prop-quotient-tower

Let $q\colon E\to F$ be a lattice quotient map with $E$ separable. There are $B$, $I_n$, $I$, and
$\pi_n$ as in {prf:ref}`def-semiprojective-banach-lattice`(1), an isometric lattice
isomorphism $V$ of $F$ onto $B/I$, and for every $n$ a contractive lattice homomorphism
$p_n\colon B/I_n\to E$ with $Vqp_n=\pi_n$.
:::

:::{prf:proof}
Let $J=\ker q$, and let $M_k$ be the maps of {prf:ref}`lem-ideal-cutoffs`. The formula
$Dx=(M_kx)_k$ defines a contractive lattice homomorphism
$D\colon E\to\ell^\infty(\mathbb{N},E)$. The space $I$ of the sequences in $J$ that converge to
$0$ is a closed ideal of $\ell^\infty(\mathbb{N},E)$. Let $B=\{Dx+z:x\in E,\ z\in I\}$. If
$b=Dx+z$ is an element of $B$, then $q(b_k)=q(M_kx)=qx$ for all $k$. If $x\in J$, then
$M_kx\in J$ for all $k$ and $\|M_kx\|\to0$, so $Dx\in I$. Hence $V(qx)=Dx+I$ defines a lattice
homomorphism $V\colon F\to\ell^\infty(\mathbb{N},E)/I$. For $z\in I$ and $b=Dx+z$ we have
$\|b\|\geq\|q(b_1)\|=\|qx\|$, and for $y\in J$ we have $\|V(qx)\|\leq\|D(x+y)\|\leq\|x+y\|$. So
$V$ is isometric. Its range is therefore a closed vector sublattice, and $B$ is the preimage of
this range in $\ell^\infty(\mathbb{N},E)$. So $B$ is a closed vector sublattice of
$\ell^\infty(\mathbb{N},E)$ that contains $I$, and $V$ is an isometric lattice isomorphism of
$F$ onto $B/I$. Since $D(E)$ and $I$ are separable, $B$ is separable.

Let $I_n$ be the set of the $z\in I$ with $z_k=0$ for $k>n$. These are closed ideals of $B$, and
the closure of their union is $I$. The map $B\to E$, $b\mapsto b_{n+1}$, is a contractive
lattice homomorphism that vanishes on $I_n$, so it induces a contractive lattice homomorphism
$p_n\colon B/I_n\to E$. For $b=Dx+z\in B$ we have $Vqp_n(b+I_n)=V(qx)=b+I=\pi_n(b+I_n)$.
:::

:::{prf:corollary} Separable semiprojective Banach lattices
:label: cor-separable-semiprojective

A separable Banach lattice is semiprojective if and only if it is $1^+$-projective.
:::

:::{prf:proof}
This follows from {prf:ref}`thm-semiprojective-characterisation` and
{prf:ref}`lem-separable-quotient`(3).
:::

For separable Banach lattices $A$ there is another definition of semiprojectivity. The Banach
lattice $B$ is arbitrary, and $n$ may depend on $\varepsilon$. By
{prf:ref}`thm-semiprojective-characterisation`(4) and {prf:ref}`cor-separable-semiprojective`
this definition is equivalent to the one used here, since $1^+$-projective Banach lattices have
lifts to $B$ itself.

:::{prf:corollary} Semiprojectivity of classical Banach lattices
:label: cor-semiprojective-examples

1. Let $K$ be a non-empty compact metrisable space. Then $C(K)$ is semiprojective if and only if $K$ is an absolute neighbourhood retract.
1. Let $\Gamma$ be an infinite set and $1<p<\infty$. Then $c_0(\Gamma)$ and $\ell^p(\Gamma)$ are not semiprojective.
1. If $A$ is a separable semiprojective Banach lattice, then the lattice homomorphisms $A\to\mathbb{R}$ separate the points of $A$. So
   $L^p([0,1])$ is not semiprojective for $1\leq p<\infty$.
:::

:::{prf:proof}
(1) follows from {prf:ref}`cor-separable-semiprojective` and
{prf:ref}`thm-projective-continuous-functions`, since $C(K)$ is separable. (2) follows from
{prf:ref}`thm-semiprojective-characterisation` and
{prf:ref}`cor-sequence-lattices-not-projective`. The first statement of (3) follows from
{prf:ref}`cor-separable-semiprojective` and {prf:ref}`prop-free-projective`(3).

Let $\varphi\colon L^p([0,1])\to\mathbb{R}$ be a lattice homomorphism, $f\in L^p([0,1])$ with
$f\geq0$, and $n\in\mathbb{N}$. There are pairwise disjoint functions $f_1,\dots,f_n\geq0$ with
$f=f_1+\dots+f_n$ and $\|f_i\|^p=\frac1n\|f\|^p$. The numbers $\varphi(f_i)$ are pairwise
disjoint elements of $\mathbb{R}$, so at most one of them is not $0$. Hence
$\varphi(f)\leq\|\varphi\|n^{-1/p}\|f\|$ for every $n$. So $\varphi=0$.
:::

(sec-ell-one-sums)=
## Sums with the $\ell^1$-norm

:::{prf:definition} Direct sums
:label: def-lattice-direct-sums

For a family $(A_\gamma)_{\gamma\in\Gamma}$ of Banach lattices let
$(\bigoplus_{\gamma\in\Gamma}A_\gamma)_{\ell^1}$ be the Banach lattice of the families
$a=(a_\gamma)$ with $a_\gamma\in A_\gamma$ and $\|a\|=\sum_\gamma\|a_\gamma\|<\infty$, with the
coordinatewise order. For two Banach lattices $A$ and $A'$ we write $A\oplus_1A'$ for this sum,
and $A\oplus_\infty A'$ for the Banach lattice $A\times A'$ with the coordinatewise order and
the norm $\|(x,y)\|=\max\{\|x\|,\|y\|\}$.
:::

A lattice homomorphism on an $\ell^1$-sum maps elements of different summands to disjoint
elements. So one needs lifts with disjoint ranges.

:::{prf:lemma}
:label: lem-disjoint-representatives

Let $J$ be a closed ideal of a Banach lattice $E$, and let $h_1,h_2,\dots\in E_+$ satisfy
$h_i\wedge h_l\in J$ for $i\neq l$. Then there are pairwise disjoint elements $c_1,c_2,\dots$ of
$E$ with $0\leq c_i\leq h_i$ and $h_i-c_i\in J$ for all $i$.
:::

:::{prf:proof}
We can multiply the elements $h_i$ by positive numbers, so we can suppose that
$\sum_i\|h_i\|<\infty$. For $i,n\in\mathbb{N}$ let $s_{i,n}$ be the supremum of $0$ and the
elements $h_l$ with $l\leq n$ and $l\neq i$. Then $0\leq s_{i,n+1}-s_{i,n}\leq h_{n+1}$, so the
increasing sequence $(s_{i,n})_n$ converges in norm to some $s_i$, and $s_i\geq h_l$ for all
$l\neq i$. Let $c_i=(h_i-s_i)^+$. Then $0\leq c_i\leq h_i$. If $i\neq l$, then
$c_i\wedge c_l\leq(h_i-h_l)^+\wedge(h_l-h_i)^+=0$. Moreover $h_i-c_i=h_i\wedge s_i$ is the limit
of the elements $h_i\wedge s_{i,n}$ for $n\to\infty$. These belong to $J$, because
$h_i\wedge s_{i,n}$ is the supremum of $0$ and the elements $h_i\wedge h_l$ with $l\leq n$ and
$l\neq i$.
:::

It follows that every sequence $(y_i)$ of pairwise disjoint elements of $E/J$ can be lifted to a
sequence of pairwise disjoint elements of $E$. If $x_i\in E$ is mapped to $y_i$, one can apply
the lemma to $h_i=|x_i|$ and take $(x_i^+\wedge c_i)-(x_i^-\wedge c_i)$ as a lift of $y_i$.

:::{prf:lemma} Lifts with disjoint ranges
:label: lem-disjoint-ranges

Let $q\colon E\to F$ be a lattice quotient map, and let $S_i\colon A_i\to E$, $i\in\mathbb{N}$,
be lattice homomorphisms on Banach lattices $A_i$ such that $qS_ix\perp qS_ly$ for $i\neq l$,
$x\in A_i$, and $y\in A_l$. Suppose that $E$ is separable, or that $(A_i)_+$ has a quasi-interior
point for every $i$. Then there are lattice homomorphisms $R_i\colon A_i\to E$ with $qR_i=qS_i$
and $|R_ix|\leq|S_ix|$ for all $x\in A_i$, such that $R_ix\perp R_ly$ for $i\neq l$, $x\in A_i$,
and $y\in A_l$. In particular $\|R_i\|\leq\|S_i\|$.
:::

:::{prf:proof}
We first show that the closure of $S_i(A_i)$ contains an element $h_i\geq0$ such that $S_i(A_i)$
is contained in the closure $H_i$ of $E_{h_i}$. If $e_i$ is a quasi-interior point of $(A_i)_+$,
let $h_i=S_ie_i$. Then $S_i$ maps the dense subspace $(A_i)_{e_i}$ into $E_{h_i}$. If $E$ is
separable, then the closure of $S_i(A_i)$ is a separable Banach lattice, and we can take for
$h_i$ a quasi-interior point of its positive cone ({prf:ref}`prop-principal-ideals`(4)).

Since the lattice operations are continuous, $qh_i\wedge qh_l=0$ for $i\neq l$, so
$h_i\wedge h_l\in J=\ker q$. Let $c_i$ be as in {prf:ref}`lem-disjoint-representatives`. If
$h_i=0$, then $S_i=0$, and we take $R_i=0$. Let $h_i\neq0$, and identify $E_{h_i}$ with a space
$C(K_i)$ such that $h_i$ is the constant function $1$. Then $0\leq c_i\leq1$, and
$M_i=M_{c_i}\colon H_i\to H_i$ is defined in {prf:ref}`lem-lattice-multipliers`. If
$|x|\leq dh_i$ with $d\geq0$, then $|x-M_ix|\leq d(h_i-c_i)$ and $|M_ix|\leq dc_i$. By
continuity $x-M_ix\in J$ for all $x\in H_i$, and $M_i$ maps $H_i$ into the closure of $E_{c_i}$.
Let $R_i=M_iS_i$. Then $qR_i=qS_i$ and $|R_ix|\leq|S_ix|$. For $i\neq l$ the elements of
$E_{c_i}$ and $E_{c_l}$ are disjoint, and so are the elements of their closures.
:::

:::{prf:lemma} Lifts from sums with the $\ell^1$-norm
:label: lem-ell-one-lift

Let $A=(\bigoplus_{\gamma\in\Gamma}A_\gamma)_{\ell^1}$ for a non-empty family $(A_\gamma)$ of Banach lattices, let $q\colon E\to F$ be a
lattice quotient map, let $T\colon A\to F$ be a lattice homomorphism, and let $C\geq0$. Suppose that for every $\gamma\in\Gamma$ the
restriction $T_\gamma$ of $T$ to the summand $A_\gamma$ has a lift $S_\gamma\colon A_\gamma\to E$ along $q$ with $\|S_\gamma\|\leq C$.
Suppose moreover that $E$ is separable, or that $\Gamma$ is countable and every cone $(A_\gamma)_+$ has a quasi-interior point. Then $T$ has
a lift $R\colon A\to E$ along $q$ with $\|R\|\leq C$.
:::

:::{prf:proof}
Elements of different summands are disjoint in $A$, so their images are disjoint in $F$. We claim that the set $\Gamma_0$ of the $\gamma$
with $T_\gamma\neq0$ is countable. This is clear if $\Gamma$ is countable. If $E$ is separable, choose for $\gamma\in\Gamma_0$ an
$x_\gamma\in(A_\gamma)_+$ with $\|Tx_\gamma\|=1$. For $\gamma\neq\delta$ we have $|Tx_\gamma-Tx_\delta|=Tx_\gamma+Tx_\delta\geq Tx_\gamma$,
so $\|Tx_\gamma-Tx_\delta\|\geq1$. Since $F=q(E)$ is separable, $\Gamma_0$ is countable.

Let $R_\gamma$ for $\gamma\in\Gamma_0$ be the lattice homomorphisms that {prf:ref}`lem-disjoint-ranges` gives for the maps $S_\gamma$ (if
$\Gamma_0$ is finite, we add maps on the lattice $\{0\}$), and let $R_\gamma=0$ for $\gamma\notin\Gamma_0$. Then $Ra=\sum_\gamma R_\gamma
a_\gamma$ defines a linear map $R\colon A\to E$ with $\|R\|\leq C$ and $qR=T$. If $a$ has only finitely many nonzero coordinates, then
$|Ra|=\sum_\gamma|R_\gamma a_\gamma|=R|a|$ ({prf:ref}`prop-vector-lattice-rules`(5)). By continuity this is true for all $a\in A$, so $R$ is
a lattice homomorphism.
:::

:::{prf:theorem} Sums with the $\ell^1$-norm
:label: thm-ell-one-sums

Let $(A_\gamma)_{\gamma\in\Gamma}$ be a non-empty family of Banach lattices and
$A=(\bigoplus_{\gamma\in\Gamma}A_\gamma)_{\ell^1}$.

1. If $\Gamma$ is countable, every $A_\gamma$ is $1^+$-projective and every cone $(A_\gamma)_+$ has a quasi-interior point, then $A$ is
   $1^+$-projective.
1. $A$ is semiprojective if and only if every $A_\gamma$ is semiprojective.
:::

:::{prf:proof}
Let $q\colon E\to F$ be a lattice quotient map, $T\colon A\to F$ a lattice homomorphism, and $\lambda>1$. For (2) we suppose that $E$ is
separable and that every $A_\gamma$ is semiprojective. The restriction of $T$ to $A_\gamma$ has norm at most $\|T\|$, so it has a lift
$S_\gamma\colon A_\gamma\to E$ with $\|S_\gamma\|\leq\lambda\|T\|$. In (2) this follows from {prf:ref}`thm-semiprojective-characterisation`.
By {prf:ref}`lem-ell-one-lift` the map $T$ has a lift of norm at most $\lambda\|T\|$. This proves (1) and, by
{prf:ref}`thm-semiprojective-characterisation`, that $A$ is semiprojective in (2).

Conversely, suppose that $A$ is semiprojective. The inclusion $A_\gamma\to A$ and the projection
$A\to A_\gamma$ are contractive lattice homomorphisms, and their composition is the identity map
of $A_\gamma$. So $A_\gamma$ is semiprojective by {prf:ref}`lem-projective-retract` and
{prf:ref}`thm-semiprojective-characterisation`.
:::

The quasi-interior points cannot be omitted in (1). If $\Gamma$ is uncountable, then
$\mathbb{R}\oplus_1\mathrm{FBL}^{(1)}[\ell^1(\Gamma)]$ is not $1^+$-projective, but it is
semiprojective by (2) and {prf:ref}`prop-free-projective`(1).

:::{prf:proposition} Admissible factors of sums with the $\ell^1$-norm
:label: prop-ell-one-fixed-factor

Let $(A_\gamma)_{\gamma\in\Gamma}$ be a non-empty family of Banach lattices, $A=(\bigoplus_{\gamma\in\Gamma}A_\gamma)_{\ell^1}$, and
$1\leq\lambda<\infty$.

1. $\lambda$ is an admissible factor of $A$ for separable Banach lattices if and only if it is an admissible factor of every $A_\gamma$ for
   separable Banach lattices.
1. Suppose that $\Gamma$ is countable and that every cone $(A_\gamma)_+$ has a quasi-interior point. Then $\lambda$ is an admissible factor
   of $A$ if and only if it is an admissible factor of every $A_\gamma$.
1. Let $N$ be an equivalent lattice norm on $A$. Every admissible factor of $(A,N)$ is an admissible factor of every $A_\gamma$ with the
   restriction of $N$, and the same is true for the admissible factors for separable Banach lattices. Moreover $d(A_\gamma)\leq d(A)$ for
   every $\gamma$.
:::

:::{prf:proof}
The summand $A_\gamma$ is a projection band of $A$. Its disjoint complement consists of the families $a$ with $a_\gamma=0$. So (3) follows
from {prf:ref}`prop-projective-distortion`(3), and the case where $N$ is the norm of $A$ shows that the admissible factors of $A$ in (1) and
(2) are admissible factors of every $A_\gamma$. Conversely, let $\lambda$ be an admissible factor of every $A_\gamma$, in (1) for separable
Banach lattices. Let $q\colon E\to F$ be a lattice quotient map, in (1) with $E$ separable, and let $T\colon A\to F$ be a lattice
homomorphism. The restriction of $T$ to $A_\gamma$ has norm at most $\|T\|$, so it has a lift along $q$ of norm at most $\lambda\|T\|$. By
{prf:ref}`lem-ell-one-lift` the map $T$ has a lift along $q$ of norm at most $\lambda\|T\|$.
:::

If $A_\gamma$ is separable, then $(A_\gamma)_+$ has a quasi-interior point ({prf:ref}`prop-principal-ideals`(4)). So (2) applies to all
countable families of separable Banach lattices, and the set of the admissible factors of $A$ is then the intersection of the corresponding
sets for the summands. By (3) the sum $A$ is not lattice isomorphic to a $1^+$-projective Banach lattice if the numbers $d(A_\gamma)$ are
unbounded.

:::{prf:corollary}
:label: cor-ell-one-index-set

Let $\Gamma$ be a non-empty set. The Banach lattice $\ell^1(\Gamma)$ is semiprojective. It is
$1^+$-projective if $\Gamma$ is countable, and it is not $\infty$-projective if $\Gamma$ is
uncountable.
:::

:::{prf:proof}
Since $\mathbb{R}$ is $1^+$-projective, the first two statements follow from
{prf:ref}`thm-ell-one-sums`. Let $\Gamma$ be uncountable. There are an uncountable set
$\Gamma_0\subseteq\Gamma$ and infinite sets $N_\gamma\subseteq\mathbb{N}$ for
$\gamma\in\Gamma_0$ such that $N_\gamma\cap N_\delta$ is finite for $\gamma\neq\delta$. For
example, replace $\mathbb{N}$ by the countable set of the finite sequences in $\{0,1\}$ and take
the sets of the initial segments of different infinite sequences. The images $u_\gamma$ of the
characteristic functions of the sets $N_\gamma$ in $\ell^\infty/c_0$ are positive, pairwise
disjoint, and of norm $1$. So $Ta=\sum_{\gamma\in\Gamma_0}a_\gamma u_\gamma$ defines a lattice
homomorphism $T\colon\ell^1(\Gamma)\to\ell^\infty/c_0$. If $S\colon\ell^1(\Gamma)\to\ell^\infty$
were a lattice homomorphism that lifts $T$, then the elements $Se_\gamma$ with
$\gamma\in\Gamma_0$ would be nonzero, positive, and pairwise disjoint. Each of them has a nonzero
coordinate, and two of them cannot have a common one. So $\Gamma_0$ would be countable.
:::

The restriction to separable Banach lattices $B$ cannot be omitted in the definition of
semiprojectivity. Let $\Gamma$ be uncountable, let $T$ be as in the last proof, and let $I_n$ be
the closed ideal of the sequences in $\ell^\infty$ that vanish at all $k>n$. The closure of
$\bigcup_nI_n$ is $c_0$, and $\ell^\infty/I_n$ is lattice isomorphic to $\ell^\infty$. So the
argument of the last proof shows that $T$ has no lift $\ell^1(\Gamma)\to\ell^\infty/I_n$ for any
$n$. For separable $A$ the restriction makes no difference
({prf:ref}`cor-separable-semiprojective`).

(sec-maximum-sums)=
## Sums with the maximum norm and extensions

If $K$ and $L$ are compact Hausdorff spaces, then $C(K)\oplus_\infty C(L)$ is isometrically
lattice isomorphic to $C(K\sqcup L)$. If $K$ and $L$ are absolute neighbourhood retracts, then
so is their disjoint union $K\sqcup L$. So $C(K)\oplus_\infty C(L)$ is $1^+$-projective if
$C(K)$ and $C(L)$ are $1^+$-projective ({prf:ref}`thm-projective-continuous-functions`). This
is not true for arbitrary Banach lattices.

:::{prf:theorem} Sums with the maximum norm
:label: thm-maximum-sums

Let $A$ and $A'$ be Banach lattices. Suppose that there are a nonzero lattice homomorphism $\varphi\colon A\to\mathbb{R}$, a contractive
lattice homomorphism $\varrho\colon A'\to c_0$, and elements $x_1,x_2,\dots\in A'_+$ with $\|x_k\|\leq1$ such that the $k$-th coordinate of
$\varrho x_k$ is $1$ for every $k$. Then $A\oplus_\infty A'$ is not $\lambda$-projective for separable Banach lattices if $1\leq\lambda<2$.
It is neither semiprojective nor $\ell$-closed. More precisely, there are $B$, $I_n$, $I$, and $\pi_n$ as in
{prf:ref}`def-semiprojective-banach-lattice`(1) and a contractive lattice homomorphism $T\colon A\oplus_\infty A'\to B/I$ such that
$\|S\|\geq2$ for every $n$ and every positive linear map $S\colon A\oplus_\infty A'\to B/I_n$ with $\pi_nS=T$.
:::

:::{prf:proof}
We can suppose that $\|\varphi\|=1$. Let $B$ be the vector lattice $c\times c_0$ with the norm

$$
 \|(u,v)\|=\sup_{k\in\mathbb{N}}(|u_k|+|v_k|) .
$$

This is a lattice norm, and it is equivalent to the maximum norm. So $B$ is a separable Banach
lattice. Let $q\colon B\to\mathbb{R}\oplus_\infty c_0$ be the map with $q(u,v)=(\lim_ku_k,v)$.
It is a contractive lattice homomorphism with the kernel $I=c_0\times\{0\}$. We show that it is
a lattice quotient map. Let $(a,v)\in\mathbb{R}\oplus_\infty c_0$ and $r=\max\{|a|,\|v\|\}$, and
let $u_k$ be the number with the sign of $a$ and $|u_k|=\min\{|a|,r-|v_k|\}$. Then $u_k\to a$
and $\|(u,v)\|\leq r$.

For $n\in\mathbb{N}$ let $I_n=\{(u,0)\in I:u_k=0\text{ for }k>n\}$. These are closed ideals of
$B$, and the closure of their union is $I$. We identify $B/I$ with
$\mathbb{R}\oplus_\infty c_0$. Let $\pi_n\colon B/I_n\to B/I$ be the canonical map. Clearly

$$
 \|(u,v)+I_n\|\geq\sup_{k>n}(|u_k|+|v_k|)\qquad((u,v)\in B).
$$

The map $T\colon A\oplus_\infty A'\to\mathbb{R}\oplus_\infty c_0$ with
$T(x,y)=(\varphi x,\varrho y)$ is a contractive lattice homomorphism.

*Let $n\in\mathbb{N}$, and let $S\colon A\oplus_\infty A'\to B/I_n$ be a positive linear
map with $\pi_nS=T$. Then $\|S\|\geq2$.* Let $\delta>0$. There is an $x\in A_+$ with
$\|x\|\leq1$ and $\varphi x\geq1-\delta$ ({prf:ref}`prop-positive-operators`). Let
$S(x,0)=(u,v)+I_n$ and $S(0,x_k)=(u^k,v^k)+I_n$ with positive elements $(u,v)$ and $(u^k,v^k)$
of $B$. Since $\pi_nS=T$, we have $\lim_lu_l=\varphi x$ and $v^k=\varrho x_k$. The norm of
$(x,x_k)$ is at most $1$. So for $k>n$

$$
 \|S\|\geq\|S(x,x_k)\|\geq(u_k+u^k_k)+(v_k+v^k_k)\geq u_k+1 .
$$

For $k\to\infty$ we obtain $\|S\|\geq\varphi x+1\geq2-\delta$.

So $A\oplus_\infty A'$ is not semiprojective. Let $S\colon A\oplus_\infty A'\to B$ be a positive linear map with $qS=T$. Its composition
with the quotient map $B\to B/I_1$ is a positive linear map whose composition with $\pi_1$ is $T$. Hence $\|S\|\geq2$, and $A\oplus_\infty
A'$ is not $\lambda$-projective for separable Banach lattices if $1\leq\lambda<2$.

For $N\in\mathbb{N}$ let $P_N\colon c_0\to c_0$ be the map that replaces all coordinates with an
index greater than $N$ by $0$, and let $w^N\in c$ be the sequence with $w^N_k=0$ for $k\leq N$
and $w^N_k=1$ for $k>N$. The map

$$
 S_N\colon A\oplus_\infty A'\to B,\qquad S_N(x,y)=(\varphi(x)w^N,P_N\varrho y),
$$

is a contractive lattice homomorphism, and $qS_N(x,y)=(\varphi x,P_N\varrho y)$. So the maps
$qS_N$ are $1^+$-liftable along $q$. They converge pointwise to $T$, which is not
$1^+$-liftable. So $A\oplus_\infty A'$ is not $\ell$-closed.
:::

The number $2$ in this proof cannot be replaced by a larger one. If $w$ is the constant sequence
$1$, then $(x,y)\mapsto(\varphi(x)w,\varrho y)$ is a lift of $T$ to $B$ of norm at most $2$. For
$X=\ell^1\oplus_\infty\mathbb{R}$ one can also use the Banach lattice $\ell^1\times c$ with the norm
$\max\{\|x\|,\sup_k(|x_k|+|u_k|)\}$ instead of $B$. With this choice $T$ is the identity map of
$X$.

:::{prf:corollary} The sum of $\ell^1$ and $\mathbb{R}$ with the maximum norm
:label: cor-ell-one-maximum-sum

The Banach lattice $\ell^1\oplus_\infty\mathbb{R}$ is neither semiprojective nor $\ell$-closed.
It is $\lambda$-projective if and only if $\lambda>2$. The Banach lattice
$\ell^1\oplus_1\mathbb{R}$, which has an equivalent norm, is $1^+$-projective.
:::

:::{prf:proof}
The first statement follows from {prf:ref}`thm-maximum-sums` for $A=\mathbb{R}$, $A'=\ell^1$,
the identity map $\varphi$ of $\mathbb{R}$, the inclusion $\varrho$ of $\ell^1$ in $c_0$, and
$x_k=e_k$. The Banach lattice $\ell^1\oplus_1\mathbb{R}$ is isometrically lattice isomorphic to
$\ell^1$, so it is $1^+$-projective by {prf:ref}`cor-ell-one-index-set`. The identity maps
$\ell^1\oplus_\infty\mathbb{R}\to\ell^1\oplus_1\mathbb{R}$ and
$\ell^1\oplus_1\mathbb{R}\to\ell^1\oplus_\infty\mathbb{R}$ have the norms $2$ and $1$. So
$\ell^1\oplus_\infty\mathbb{R}$ is $\lambda$-projective for $\lambda>2$ by
{prf:ref}`lem-projective-retract`.

If $1\leq\lambda\leq2$, then every $\lambda$-projective Banach lattice is $2$-projective. So it remains to show that
$\ell^1\oplus_\infty\mathbb{R}$ is not $2$-projective. Let $B'$ be the vector lattice $c\times c_0$ with the norm

$$
 \|(u,v)\|'=\sup_{k\in\mathbb{N}}(|u_k|+|v_k|)+\sum_{k=1}^\infty2^{-k}|u_k| ,
$$

which is a lattice norm equivalent to the maximum norm. The map
$q\colon B'\to\mathbb{R}\oplus_\infty c_0$ with $q(u,v)=(\lim_ku_k,v)$ is a contractive lattice
homomorphism. It is a lattice quotient map. Let $(a,v)\in\mathbb{R}\oplus_\infty c_0$ and
$r=\max\{|a|,\|v\|\}$. For $N\in\mathbb{N}$ let $u_k=0$ if $k\leq N$, and let $u_k$ be the
number with the sign of $a$ and $|u_k|=\min\{|a|,r-|v_k|\}$ if $k>N$. Then $q(u,v)=(a,v)$ and
$\|(u,v)\|'\leq r+2^{-N}|a|$.

The map $T\colon\ell^1\oplus_\infty\mathbb{R}\to\mathbb{R}\oplus_\infty c_0$ with $T(x,a)=(a,x)$
is a lattice homomorphism with $\|T\|=1$. Let $S$ be a positive linear map with $qS=T$. Then
$S(0,1)=(u,0)$ with $u\geq0$ and $\lim_ku_k=1$, and $S(e_k,0)=(u^k,e_k)$ with $u^k\geq0$. Since
$(e_k,1)$ has norm $1$, we obtain

$$
 \|S\|\geq\|S(e_k,1)\|'\geq u_k+1+\sum_{l=1}^\infty2^{-l}u_l\qquad(k\in\mathbb{N}).
$$

For $k\to\infty$ it follows that $\|S\|\geq2+\sum_l2^{-l}u_l>2$.
:::

The last proof estimates the norms of the lifts of one map into $\mathbb{R}\oplus_\infty c_0$. The same weights on $\ell^1\times c$ give a
quotient map onto $\ell^1\oplus_\infty\mathbb{R}$ itself, for which the norms of all sections can be estimated, also of those that are only
linear.

:::{prf:proposition} Sections with norms close to two
:label: prop-maximum-sum-endpoint

Let $X=\ell^1\oplus_\infty\mathbb{R}$, and let $G$ be the vector lattice $\ell^1\times c$ with the coordinatewise order and the norm

$$
 \|(x,b)\|_G=\max\Bigl\{\|x\|_1,\ \sup_{k\in\mathbb{N}}(|x_k|+|b_k|)\Bigr\}+\sum_{k=1}^\infty2^{-k}|b_k| .
$$

1. $G$ is a separable Banach lattice, and $q(x,b)=(x,\lim_kb_k)$ defines a lattice quotient map $q\colon G\to X$.
1. For $N\in\{0,1,2,\dots\}$ let $w^N\in c$ be the sequence with $w^N_k=0$ for $k\leq N$ and $w^N_k=1$ for $k>N$. The map $S_N\colon X\to G$
   with $S_N(x,a)=(x,aw^N)$ is a lattice homomorphism with $qS_N=\mathrm{id}_X$ and $\|S_N\|=2+2^{-N}$.
1. Let $S\colon X\to G$ be a bounded linear map with $qS=\mathrm{id}_X$, and let $S(0,1)=(0,u)$. Then $\|S\|\geq2+\sum_k2^{-k}|u_k|>2$.

So the infimum of the norms of the lattice homomorphisms $S\colon X\to G$ with $qS=\mathrm{id}_X$ is $2$, and it is not attained. The
admissible factors of $X$ are exactly the numbers $\lambda>2$, and so are its admissible factors for separable Banach lattices.
:::

:::{prf:proof}
(1) The formula for $\|\cdot\|_G$ defines a lattice norm. For $(x,b)\in G$ let $m$ be the maximum of $\|x\|_1$ and $\sup_k|b_k|$. Then
$m\leq\|(x,b)\|_G\leq3m$, and $\ell^1\times c$ with the norm $m$ is a separable Banach lattice. So $G$ is one. The map $q$ is a lattice
homomorphism, and it is contractive, since $|\lim_kb_k|\leq\sup_k|b_k|$. Let $(x,a)\in X$ and $r=\max\{\|x\|_1,|a|\}<1$. For
$N\in\mathbb{N}$ let $b_k=0$ if $k\leq N$, and let $b_k$ be the number with the sign of $a$ and $|b_k|=\min\{|a|,r-|x_k|\}$ if $k>N$. Since
$x_k\to0$, we have $b_k\to a$, so $q(x,b)=(x,a)$. Moreover $|x_k|+|b_k|\leq r$ for all $k$, so $\|(x,b)\|_G\leq r+2^{-N}|a|$. This is less
than $1$ if $N$ is large. So $q$ is a lattice quotient map.

(2) Clearly $S_N$ is a lattice homomorphism with $qS_N=\mathrm{id}_X$. For $(x,a)\in X$ we have
$\|S_N(x,a)\|_G\leq\|x\|_1+|a|+2^{-N}|a|\leq(2+2^{-N})\max\{\|x\|_1,|a|\}$. The element $(e_{N+1},1)$ of $X$ has norm $1$, and
$\|S_N(e_{N+1},1)\|_G=2+2^{-N}$.

(3) Since $qS=\mathrm{id}_X$, we have $S(0,1)=(0,u)$ for a sequence $u\in c$ with limit $1$, and $S(e_k,0)=(e_k,u^k)$ for some $u^k\in c$.
Both $(e_k,1)$ and $(-e_k,1)$ have norm $1$ in $X$, and $S$ maps them to $(e_k,u+u^k)$ and $(-e_k,u-u^k)$. For real numbers $s,t$ we have
$|s+t|+|s-t|\geq2|s|$. Hence

$$
\begin{aligned}
 2\|S\|&\geq\|(e_k,u+u^k)\|_G+\|(-e_k,u-u^k)\|_G\\
 &\geq2+|u_k+u^k_k|+|u_k-u^k_k|+\sum_{l=1}^\infty2^{-l}\bigl(|u_l+u^k_l|+|u_l-u^k_l|\bigr)\\
 &\geq2+2|u_k|+2\sum_{l=1}^\infty2^{-l}|u_l| .
\end{aligned}
$$

For $k\to\infty$ we obtain $\|S\|\geq2+\sum_l2^{-l}|u_l|$, and the sum is positive, since $u\neq0$.

By (3) the identity map of $X$ has no lift along $q$ of norm at most $2$. So no $\lambda\leq2$ is an admissible factor of $X$ for separable
Banach lattices. By {prf:ref}`cor-ell-one-maximum-sum` all $\lambda>2$ are admissible factors of $X$.
:::

:::{prf:example} A free Banach lattice over a Banach space
:label: ex-free-lattice-maximum-sum

Free Banach lattices over sets are $1^+$-projective, but free Banach lattices over Banach spaces need not be. Let $X$ be the Banach space
$\ell^1\oplus_\infty\mathbb{R}$, and let $j\colon X\to L$ be the canonical map into $L=\mathrm{FBL}^{(1)}[X]$. *The admissible factors of
$L$ are exactly the numbers $\lambda>2$, and so are its admissible factors for separable Banach lattices.*

By {prf:ref}`lem-free-lattice-extension` there is a contractive lattice homomorphism $V\colon L\to X$ with $Vj=\mathrm{id}_X$. Let $q\colon
G\to X$ be the lattice quotient map of {prf:ref}`prop-maximum-sum-endpoint`. If $S\colon L\to G$ is a lift of $V$ along $q$, then $Sj$ is a
bounded linear map with $qSj=\mathrm{id}_X$, so $\|S\|\geq\|Sj\|>2$ by {prf:ref}`prop-maximum-sum-endpoint`(3). Hence no $\lambda\leq2$ is
an admissible factor of $L$ for separable Banach lattices.

Let $Y=\ell^1\oplus_1\mathbb{R}$. This Banach space is isometric to $\ell^1(\Gamma)$ for a countable set $\Gamma$, so
$L'=\mathrm{FBL}^{(1)}[Y]$ is $1^+$-projective by {prf:ref}`prop-free-projective`(1). The identity maps $X\to Y$ and $Y\to X$ have norms $2$
and $1$. By {prf:ref}`lem-free-lattice-extension` they extend to lattice homomorphisms $L\to L'$ and $L'\to L$ of norms at most $2$ and $1$,
and these are inverse to each other, by the uniqueness of the extensions. So every $\lambda>2$ is an admissible factor of $L$ by
{prf:ref}`lem-projective-retract`.
:::

:::{prf:corollary} Extensions of projective Banach lattices
:label: cor-semiprojective-extensions

There are a Banach lattice $X$ that is not semiprojective and a closed ideal $J$ of $X$ with the
following properties.

1. $J$ and $X/J$ are $1^+$-projective, and $J_+$ and $(X/J)_+$ have quasi-interior points.
1. There is a contractive lattice homomorphism $X/J\to X$ whose composition with the quotient map $X\to X/J$ is the identity.
1. $X$ is isometrically lattice isomorphic to $J\oplus_\infty(X/J)$.
:::

:::{prf:proof}
Let $X=\ell^1\oplus_\infty\mathbb{R}$ and $J=\ell^1\times\{0\}$. Then $J$ is isometrically
lattice isomorphic to $\ell^1$ and $X/J$ to $\mathbb{R}$, and these are $1^+$-projective. They
are separable, so their positive cones have quasi-interior points
({prf:ref}`prop-principal-ideals`(4)). The map $a\mapsto(0,a)$ has the property in (2).
:::

By {prf:ref}`cor-semiprojective-extensions`, $X$ need not be semiprojective if $J$ and $X/J$ are semiprojective, and $A\oplus_\infty A'$
need not be $1^+$-projective if $A$ and $A'$ are $1^+$-projective and $A_+$ and $A'_+$ have quasi-interior points. By
{prf:ref}`cor-ell-one-maximum-sum` there is a $1^+$-projective Banach lattice with an equivalent lattice norm for which it is
$\infty$-projective and not $1^+$-projective. There are also $\infty$-projective Banach lattices $X$ with $d(X)=\infty$, which are not
lattice isomorphic to any $1^+$-projective Banach lattice ([](#sec-renormings-projectivity)).

(sec-free-inductive-limits)=
## Inductive limits of free Banach lattices

By {prf:ref}`prop-free-quotient-section` every separable Banach lattice $X$ is a quotient of $\mathrm{FBL}(\mathbb{N})$. The cut-off maps
for the kernel of the quotient map also present $X$ as an inductive limit of free Banach lattices, without a passage to quotients.

For $n\in\mathbb{N}$ we write $\mathrm{FBL}(n)$ for $\mathrm{FBL}(\{1,\dots,n\})$. By {prf:ref}`prop-free-lattice-truncations`(2) we can
identify $\mathrm{FBL}(n)$ with the closed vector sublattice generated by $d_1,\dots,d_n$, both in $\mathrm{FBL}(m)$ for $m\geq n$ and in
$\mathrm{FBL}(\mathbb{N})$. The elements of $\mathrm{FBL}(n)$ are the continuous positively homogeneous functions on $[-1,1]^n$, and as an
element of $\mathrm{FBL}(m)$ such a function $f$ is the function $t\mapsto f(t_1,\dots,t_n)$ on $[-1,1]^m$. For $f\in\mathrm{FBL}(n)$ and
$\|f\|_\infty=\max_t|f(t)|$ we have $\|f\|_\infty\leq\|f\|\leq n\|f\|_\infty$ ({prf:ref}`prop-free-lattice-finite`).

A cut-off map followed by a truncation can have a kernel. The next lemma changes such a map slightly, so that it becomes bounded below. It
uses one more generator. On one part of the larger cube the changed map is close to the given one, and on a small copy of the original cube
it is a multiple of the identity map.

:::{prf:lemma} Approximation by maps that are bounded below
:label: lem-free-bounded-below

Let $k\leq r$ be natural numbers, $\beta\colon\mathrm{FBL}(k)\to\mathrm{FBL}(r)$ a contractive lattice homomorphism,
$B\subseteq\mathrm{FBL}(k)$ a finite set, and $\varepsilon>0$. There are a contractive lattice homomorphism
$H\colon\mathrm{FBL}(r)\to\mathrm{FBL}(r+1)$ and a number $c>0$ with

$$
 \|Hf\|\geq c\|f\|\quad(f\in\mathrm{FBL}(r))\qquad\text{and}\qquad\|Hh-\beta h\|\leq\varepsilon\quad(h\in B).
$$
:::

:::{prf:proof}
Let $\beta_i=\beta d_i$ for $i\leq k$ and $\beta_i=0$ for $k<i\leq r$. For $0<\eta,\delta<1$ let

$$
 b_i=(\beta_i-\eta|d_{r+1}|)^+-(-\beta_i-\eta|d_{r+1}|)^+\in\mathrm{FBL}(r+1)\qquad(1\leq i\leq r).
$$

For real numbers $s$ and $\sigma\geq0$ the number $(s-\sigma)^+-(-s-\sigma)^+$ has the sign of $s$ or is $0$, and its absolute value is
$(|s|-\sigma)^+$. So $|b_i|\leq|\beta_i|$ and $|b_i-\beta_i|\leq\eta|d_{r+1}|$. Since $\|(1-\delta)b_i+\delta d_i\|\leq1$, there is a
contractive lattice homomorphism $H\colon\mathrm{FBL}(r)\to\mathrm{FBL}(r+1)$ with $Hd_i=(1-\delta)b_i+\delta d_i$ for $i\leq r$
({prf:ref}`prop-free-lattice-set`(4)).

We show that

$$
 (Hf)(t)=f\bigl((Hd_1)(t),\dots,(Hd_r)(t)\bigr)\qquad(f\in\mathrm{FBL}(r),\ t\in[-1,1]^{r+1}).
$$

The numbers $(Hd_i)(t)$ belong to $[-1,1]$, because $\|Hd_i\|_\infty\leq\|Hd_i\|\leq1$. Both sides are lattice homomorphisms
$\mathrm{FBL}(r)\to\mathbb{R}$ of the variable $f$, and they agree at $d_1,\dots,d_r$. So they are equal by the uniqueness in
{prf:ref}`prop-free-lattice-set`(4). In the same way $(\beta f)(t)=f(\beta_1(t),\dots,\beta_k(t))$ for $f\in\mathrm{FBL}(k)$ and
$t\in[-1,1]^r$.

For $i\leq k$ we have $\|Hd_i-\beta_i\|_\infty\leq\|b_i-\beta_i\|+\delta\|b_i\|+\delta\|d_i\|\leq\eta+2\delta$. Let $h\in B$. The function
$h$ is uniformly continuous on $[-1,1]^k$, and $(Hh)(t)-(\beta
h)(t)=h\bigl((Hd_1)(t),\dots,(Hd_k)(t)\bigr)-h\bigl(\beta_1(t),\dots,\beta_k(t)\bigr)$ for $t\in[-1,1]^{r+1}$. So $\|Hh-\beta h\|_\infty$ is
arbitrarily small if $\eta$ and $\delta$ are small, and $\|Hh-\beta h\|\leq(r+1)\|Hh-\beta h\|_\infty$. Since $B$ is finite, we can choose
$\eta$ and $\delta$ such that $\|Hh-\beta h\|\leq\varepsilon$ for all $h\in B$.

It remains to show that $H$ is bounded below for all $\eta$ and $\delta$. Let $f\in\mathrm{FBL}(r)$ and $y\in[-1,1]^r$, and let $t=(\eta
y,1)\in[-1,1]^{r+1}$. By {prf:ref}`prop-free-lattice-set`(3) we have $|\beta_i(t)|\leq\|\beta_i\|\max_l|\eta y_l|\leq\eta=\eta|d_{r+1}(t)|$.
So $b_i(t)=0$ and $(Hd_i)(t)=\delta\eta y_i$ for $i\leq r$, and therefore $(Hf)(t)=f(\delta\eta y)=\delta\eta f(y)$. Hence

$$
 \|Hf\|\geq\|Hf\|_\infty\geq\delta\eta\|f\|_\infty\geq\frac{\delta\eta}{r}\|f\| .
$$
:::

:::{prf:lemma} A criterion for inductive limits
:label: lem-inductive-limit-criterion

Let $E_1\to E_2\to\cdots$ be a sequence of contractive lattice homomorphisms between Banach lattices, and for $m\leq n$ let $u_{nm}\colon
E_m\to E_n$ be their composition, where $u_{mm}$ is the identity map. Let $X$ be a Banach lattice, and let $Q_m\colon E_m\to X$ be lattice
homomorphisms with $Q_nu_{nm}=Q_m$ for $m\leq n$ and

$$
 \|Q_mh\|=\lim_{n\to\infty}\|u_{nm}h\|\qquad(m\in\mathbb{N},\ h\in E_m)
$$

such that the union of the sets $Q_m(E_m)$ is dense in $X$. Then $X$ with the maps $Q_m$ is the inductive limit of the sequence.
:::

:::{prf:proof}
The numbers $\|u_{nm}h\|$ decrease for $n\to\infty$, so their limit exists, it is their infimum, and it is at most $\|h\|$. Hence the maps
$Q_m$ are contractive. Let $X'$ with the maps $u_m\colon E_m\to X'$ be the inductive limit, which exists by {prf:ref}`lem-lattice-limit`.
There is a contractive lattice homomorphism $Q\colon X'\to X$ with $Qu_m=Q_m$ for all $m$. By {prf:ref}`lem-lattice-limit` we have
$\|u_mh\|=\inf_{n\geq m}\|u_{nm}h\|=\|Q_mh\|=\|Qu_mh\|$ for $h\in E_m$, and the union of the increasing sequence of the sets $u_m(E_m)$ is
dense in $X'$. So $Q$ is isometric. Its range is closed and contains all sets $Q_m(E_m)$, so $Q$ is an isometric lattice isomorphism of $X'$
onto $X$ with $Qu_m=Q_m$.
:::

:::{prf:theorem} Separable Banach lattices as limits of free Banach lattices
:label: thm-free-inductive-limits

Let $X$ be a separable Banach lattice.

1. $X$ is the inductive limit of a sequence $\mathrm{FBL}(\mathbb{N})\to\mathrm{FBL}(\mathbb{N})\to\mathrm{FBL}(\mathbb{N})\to\cdots$ of
   contractive lattice homomorphisms.
1. $X$ is the inductive limit of a sequence $\mathrm{FBL}(1)\to\mathrm{FBL}(2)\to\mathrm{FBL}(3)\to\cdots$ of contractive lattice
   homomorphisms $\varphi_n\colon\mathrm{FBL}(n)\to\mathrm{FBL}(n+1)$ for which there are numbers $c_n>0$ with $\|\varphi_nf\|\geq c_n\|f\|$
   for all $f\in\mathrm{FBL}(n)$. In particular the maps $\varphi_n$ are injective.

The Banach lattices in both sequences are separable, $1^+$-projective, and semiprojective.
:::

:::{prf:proof}
The last statement follows from {prf:ref}`prop-free-lattice-truncations`(5) and {prf:ref}`prop-free-projective`(1) and
{prf:ref}`cor-separable-semiprojective`. Let $F=\mathrm{FBL}(\mathbb{N})$. There is a lattice quotient map $q\colon F\to X$. For
$X\neq\{0\}$ this is {prf:ref}`prop-free-quotient-section`(1), and for $X=\{0\}$ we take $q=0$. Let $M_1,M_2,\dots$ be the maps of
{prf:ref}`cor-decreasing-cutoffs` for $q$.

(1) The maps $M_1,M_2,\dots$ form a sequence $F\to F\to\cdots$. Since $qM_n=q$, we can apply {prf:ref}`lem-inductive-limit-criterion` with
$Q_m=q$ for all $m$. The condition on the norms is the last statement of {prf:ref}`cor-decreasing-cutoffs`, and $q$ is surjective.

(2) For $n\in\mathbb{N}$ let $F_n=\mathrm{FBL}(n)\subseteq F$, and let $P_n\colon F\to F_n$ be the contractive lattice homomorphism with
$P_nd_i=d_i$ for $i\leq n$ and $P_nd_i=0$ for $i>n$. Then $P_nf\to f$ for every $f\in F$, by parts (1) and (3) of
{prf:ref}`prop-free-lattice-truncations`. Let $\varepsilon_1,\varepsilon_2,\dots$ be positive numbers with $\sum_n\varepsilon_n<\infty$. We
construct natural numbers $1=k_1<k_2<\cdots$ and contractive lattice homomorphisms $\alpha_n\colon F_{k_n}\to F_{k_{n+1}}$. For $m\leq n$
let $\alpha_{n,m}=\alpha_{n-1}\cdots\alpha_m\colon F_{k_m}\to F_{k_n}$, where $\alpha_{m,m}$ is the identity map. As soon as $k_m$ is
chosen, we fix a dense sequence $g_{m,1},g_{m,2},\dots$ in $F_{k_m}$.

Suppose that $k_1,\dots,k_n$ and $\alpha_1,\dots,\alpha_{n-1}$ are chosen. Let $B_n\subseteq F_{k_n}$ be the finite set of the elements
$\alpha_{n,m}d_i$ with $m\leq n$ and $i\leq k_m$ and the elements $\alpha_{n,m}g_{m,i}$ with $m\leq n$ and $i\leq n$. By
{prf:ref}`cor-decreasing-cutoffs` there is an $a\in\mathbb{N}$ with $\|M_ah\|\leq\|qh\|+\frac14\varepsilon_n$ for all $h\in B_n$, and there
is an $r>k_n$ with $\|P_rM_ah-M_ah\|\leq\frac14\varepsilon_n$ for all $h\in B_n$. The restriction $\beta\colon F_{k_n}\to F_r$ of $P_rM_a$
is a contractive lattice homomorphism. Let $H\colon F_r\to F_{r+1}$ be the map that {prf:ref}`lem-free-bounded-below` gives for $\beta$,
$B_n$, and $\frac14\varepsilon_n$, let $k_{n+1}=r+1$, and let $\alpha_n$ be the restriction of $H$ to $F_{k_n}$. For $h\in B_n$ we have
$\|\alpha_nh-M_ah\|\leq\frac12\varepsilon_n$, and $qM_ah=qh$. So

$$
 \|\alpha_nh\|\leq\|qh\|+\varepsilon_n\qquad\text{and}\qquad\|q\alpha_nh-qh\|\leq\varepsilon_n\qquad(h\in B_n).
$$

For $k_n\leq j<r$ let $\varphi_j\colon F_j\to F_{j+1}$ be the inclusion, and let $\varphi_r=H$. All these maps are contractive lattice
homomorphisms that are bounded below, and $\alpha_n=\varphi_r\varphi_{r-1}\cdots\varphi_{k_n}$. In this way we obtain $\varphi_j$ for all
$j\in\mathbb{N}$.

Let $m\in\mathbb{N}$, and let $g$ be one of the elements $g_{m,i}$ with $i\in\mathbb{N}$ or $d_i$ with $i\leq k_m$. For all large $n$ the
element $h_n=\alpha_{n,m}g$ belongs to $B_n$, and $h_{n+1}=\alpha_nh_n$. So $\|qh_{n+1}-qh_n\|\leq\varepsilon_n$, and the sequence $(qh_n)$
converges. Moreover $\|qh_{n+1}\|\leq\|h_{n+1}\|\leq\|qh_n\|+\varepsilon_n$, so $\lim_n\|h_n\|=\lim_n\|qh_n\|$. Since the maps
$q\alpha_{n,m}$ are contractive and the elements $g_{m,i}$ are dense in $F_{k_m}$, the limit

$$
 Q_mh=\lim_{n\to\infty}q\alpha_{n,m}h
$$

exists for all $h\in F_{k_m}$. The map $Q_m\colon F_{k_m}\to X$ is a contractive lattice homomorphism, since the lattice operations of $X$
are continuous, and $Q_n\alpha_{n,m}=Q_m$ for $m\leq n$. We have $\|Q_mh\|=\lim_n\|\alpha_{n,m}h\|$ for $h=g_{m,i}$, and for all $h\in
F_{k_m}$, because the absolute value of the difference of the values of either side at $h$ and $h'$ is at most $\|h-h'\|$.

If $i\leq k_m$, then $\alpha_{n,m}d_i\in B_n$ for all $n\geq m$, so $\|Q_md_i-qd_i\|\leq\sum_{n\geq m}\varepsilon_n$. For $m\to\infty$ it
follows that $qd_i$ belongs to the closure of the union of the sets $Q_m(F_{k_m})$. This union is a vector sublattice of $X$, since the sets
are increasing. So its closure contains the closed vector sublattice generated by the elements $qd_i$, and hence $q(F)=X$.

For $j\in\mathbb{N}$ let $m$ be the least number with $j\leq k_m$, and let $Q'_j=Q_m\varphi_{k_m-1}\cdots\varphi_j\colon F_j\to X$. These
maps are compatible with the maps $\varphi_j$. For $h\in F_j$ the norms of the images of $h$ in $F_l$ decrease for $l\to\infty$, and for
$l=k_n$ they converge to $\|Q'_jh\|$. So the sequence of the maps $\varphi_j$ and the maps $Q'_j$ satisfy the conditions of
{prf:ref}`lem-inductive-limit-criterion`.
:::

The maps $\varphi_n$ in part (2) are injective, but the numbers $c_n$ depend on $n$, and the canonical maps of $\mathrm{FBL}(n)$ into $X$
need not be injective. For $X=\{0\}$ they are $0$.

By {prf:ref}`prop-factor-one` and {prf:ref}`prop-free-quotient-section` the quotient map of $\mathrm{FBL}(\mathbb{N})$ in
{prf:ref}`prop-free-quotient-section` never has a contractive lattice homomorphism as a section. The next lemma gives contractive sections,
for generators whose images have norms slightly greater than $1$. For each of the given tolerances only finitely many generators are needed.

:::{prf:lemma} Finite sets of generators with small tolerances
:label: lem-finite-batches

Let $X\neq\{0\}$ be a separable $1^+$-projective Banach lattice, and let $0<\delta_m\leq1$ for $m\in\mathbb{N}$. There are pairwise disjoint
non-empty finite sets $D_1,D_2,\dots$ with union $D$ and lattice homomorphisms $S\colon X\to\mathrm{FBL}(D)$ and $p\colon\mathrm{FBL}(D)\to
X$ such that

$$
 pS=\mathrm{id}_X,\qquad\|S\|\leq1,\qquad\|pd_\gamma\|\leq1+\delta_m\quad(m\in\mathbb{N},\ \gamma\in D_m).
$$
:::

:::{prf:proof}
Let $b_1,b_2,\dots$ be a dense sequence in the open unit ball of $X$, let $F=\mathrm{FBL}(\mathbb{N})$, and let $p'\colon F\to X$ be the
lattice homomorphism with $p'd_k=b_k$. It is a lattice quotient map ({prf:ref}`prop-free-quotient-section`). Let
$L=\mathrm{FBL}(\mathbb{N}\times\mathbb{N})$ with the free generators $d_{m,k}$. There is a lattice homomorphism $p\colon L\to X$ with
$pd_{m,k}=(1+\delta_m)b_k$. For $\Lambda\subseteq\mathbb{N}\times\mathbb{N}$ let $P_\Lambda\colon L\to L$ be the truncation of
{prf:ref}`prop-free-lattice-truncations`, with $P_\Lambda d_\gamma=d_\gamma$ for $\gamma\in\Lambda$ and $P_\Lambda d_\gamma=0$ otherwise.
For $m\in\mathbb{N}$ there is an isometric lattice homomorphism $J_m\colon F\to L$ with $J_md_k=d_{m,k}$, and $pJ_m=(1+\delta_m)p'$, because
both sides agree at the free generators.

Let $x_1,x_2,\dots$ be a dense sequence in $X$. We construct numbers $K_1,K_2,\dots\in\mathbb{N}$ and lattice homomorphisms $S_m\colon X\to
L$, $m\in\mathbb{N}$, with the following properties, where

$$
 \Lambda_m=\{(i,k):i<m,\ k\leq K_i\}\cup(\{m\}\times\mathbb{N}).
$$

1. $pS_m=\mathrm{id}_X$, $\|S_m\|<1$, and $P_{\Lambda_m}S_m=S_m$.
1. $\|S_{m+1}x_j-S_mx_j\|<2^{-m}$ for $j\leq m$.

Since $X$ is $1^+$-projective, there is a lattice homomorphism $T_1\colon X\to F$ with $p'T_1=\mathrm{id}_X$ and $\|T_1\|<1+\delta_1$. Let
$S_1=(1+\delta_1)^{-1}J_1T_1$. It has the properties in (1) for $m=1$.

Suppose that $S_m$ and the numbers $K_i$ with $i<m$ are constructed. Choose $r$ with

$$
 \max\{\|S_m\|,(1+\delta_{m+1})^{-1}\}<r<1
$$

and $\varepsilon>0$ with $r(1+\varepsilon)<1$, and a lattice homomorphism $T\colon X\to F$ with $p'T=\mathrm{id}_X$ and
$\|T\|\leq1+\varepsilon$. For $n\in\mathbb{N}$ let $P_n\colon F\to F$ be the truncation to the generators $d_1,\dots,d_n$. There is an $n$
with $\|Tx_j-P_nTx_j\|\leq2^{-m-3}$ for all $j\leq m$. For $K\in\mathbb{N}$ let $\Lambda^K=\{(i,k)\in\Lambda_m:i<m\text{ or }k\leq K\}$ and
$Q_K=P_{\Lambda^K}$. If $x\in X$ and $f=S_mx$, then $Q_Kf\to f$ for $K\to\infty$. Indeed, for $\varepsilon'>0$ let
$D'\subseteq\mathbb{N}\times\mathbb{N}$ be a finite set with $\|f-P_\Lambda f\|\leq\varepsilon'$ for all $\Lambda\supseteq D'$. If $K$ is
large, then $D'\cap\Lambda_m\subseteq\Lambda^K$, and for $\Lambda=\Lambda^K\cup D'$ we have $\Lambda\cap\Lambda_m=\Lambda^K$. So $P_\Lambda
f=P_\Lambda P_{\Lambda_m}f=Q_Kf$ and $\|f-Q_Kf\|\leq\varepsilon'$.

By {prf:ref}`prop-free-lattice-set`(4) there is a lattice homomorphism $V_K\colon F\to L$ with

$$
 V_Kd_k=\begin{cases}
 Q_KS_mb_k+(1+\delta_{m+1})^{-1}J_{m+1}T(b_k-pQ_KS_mb_k)&\text{if }k\leq n,\\
 (1+\delta_{m+1})^{-1}d_{m+1,k}&\text{if }k>n.
 \end{cases}
$$

Since $pJ_{m+1}T=(1+\delta_{m+1})\mathrm{id}_X$, we have $pV_Kd_k=b_k$ for all $k$, so $pV_K=p'$. For $K\to\infty$ we have $Q_KS_mb_k\to
S_mb_k$ and $b_k-pQ_KS_mb_k\to b_k-pS_mb_k=0$, so $V_Kd_k\to S_mb_k$ for $k\leq n$. Since $\|S_mb_k\|\leq\|S_m\|<r$, it follows that
$\|V_Kd_k\|\leq r$ for all $k\in\mathbb{N}$, and hence $\|V_K\|\leq r$, if $K$ is large. Since these norms are bounded for large $K$, the
set of the $f\in F$ with $V_Kf\to S_mp'f$ for $K\to\infty$ is a closed vector sublattice of $F$. It contains $d_1,\dots,d_n$, so it contains
the range of $P_n$. For $j\leq m$ and large $K$ it follows that

$$
 \|(V_K-S_mp')Tx_j\|\leq\|(V_K-S_mp')P_nTx_j\|+2\|Tx_j-P_nTx_j\|<2^{-m} .
$$

Fix such a number $K$, and let $K_m=K$ and $S_{m+1}=V_KT$. Then $\|S_{m+1}\|\leq r(1+\varepsilon)<1$ and $pS_{m+1}=p'T=\mathrm{id}_X$. Since
$S_mp'T=S_m$, property (2) follows from the last estimate. We have $\Lambda^K\cup(\{m+1\}\times\mathbb{N})=\Lambda_{m+1}$, so all elements
$V_Kd_k$ belong to the range of $P_{\Lambda_{m+1}}$, which is a closed vector sublattice of $L$. So $P_{\Lambda_{m+1}}S_{m+1}=S_{m+1}$. This
completes the construction.

By (2) the sequence $(S_mx_j)_m$ converges for every $j$. Since the maps $S_m$ are contractive, $Sx=\lim_mS_mx$ exists for all $x\in X$. The
map $S\colon X\to L$ is a lattice homomorphism with $\|S\|\leq1$ and $pS=\mathrm{id}_X$. For $m\in\mathbb{N}$ let $D_m=\{(m,k):k\leq K_m\}$,
and let $D$ be the union of these sets. We show that $P_DSx=Sx$ for all $x\in X$. For $n\in\mathbb{N}$ let $A_n=D_1\cup\dots\cup
D_n\cup\{(i,k):i>n\}$. If $m>n$, then $\Lambda_m\subseteq A_n$, so $P_{A_n}S_m=P_{A_n}P_{\Lambda_m}S_m=S_m$. Hence $P_{A_n}Sx=Sx$. So for
$t\in[-1,1]^{\mathbb{N}\times\mathbb{N}}$ we have $(Sx)(t)=(Sx)(t_{A_n})$, where $t_\Lambda$ is the point that agrees with $t$ on $\Lambda$
and vanishes outside $\Lambda$. The sets $A_n$ are decreasing with intersection $D$, so $t_{A_n}\to t_D$ in the product topology. Since $Sx$
is continuous, it follows that $(Sx)(t)=(Sx)(t_D)=(P_DSx)(t)$.

The range of $P_D$ can be identified with $\mathrm{FBL}(D)$ ({prf:ref}`prop-free-lattice-truncations`(2)). So $S$ is a map into
$\mathrm{FBL}(D)$, and the restriction of $p$ to $\mathrm{FBL}(D)$ satisfies $\|pd_\gamma\|=(1+\delta_m)\|b_k\|\leq1+\delta_m$ for
$\gamma=(m,k)\in D_m$.
:::

% history

Projective objects were studied for lattice-ordered groups and vector lattices before Banach
lattices. Weinberg asked in 1963 which abelian lattice-ordered groups are projective
{cite:p}`Weinberg1963`, Topping studied projective vector lattices in 1965
{cite:p}`Topping1965`, and Baker characterised those with $n$ generators in 1968 as the
quotients of the free vector lattice by principal ideals {cite:p}`Baker1968`. The account of de
Pagter and Wickstead {cite:p}`DePagterWickstead2015` points out that a statement of Topping on
lifting countable disjoint families is false for vector lattices. For Banach lattices they prove
that such lifts exist, constructing them one after the other (Theorem 9.2 of
{cite}`DePagterWickstead2015`); {prf:ref}`lem-disjoint-representatives` is a form of this
result.

De Pagter and Wickstead introduced projective Banach lattices, here called $1^+$-projective, in a paper of 2015 (Definition 10.1 of
{cite}`DePagterWickstead2015`). They proved the property for free Banach lattices and for finite-dimensional Banach lattices (Propositions
6.8 and 10.2, Corollaries 10.4 and 10.7, Theorem 11.1 of {cite}`DePagterWickstead2015`) and part (1) of {prf:ref}`thm-ell-one-sums` (Theorem
11.11 and Example 11.12 of {cite}`DePagterWickstead2015`), and showed that $K$ is an absolute neighbourhood retract if $C(K)$ is
$1^+$-projective (Proposition 11.7 of {cite}`DePagterWickstead2015`). Absolute neighbourhood retracts had been defined by Borsuk for compact
metric spaces in 1932 {cite:p}`Borsuk1932`, (p. 241 of {cite}`Mardesic1999`). Avilés, Martínez-Cervantes, and Rodríguez Abellán proved the
converse in 2020 (Theorem 1.4 of {cite}`AvilesMartinezCervantesRodriguezAbellan2020`); the constant $\lambda$ in the definition is also from
their paper (Definition 1.1 of {cite}`AvilesMartinezCervantesRodriguezAbellan2020`). They also proved a theorem on bounded sequences $(x_n)$
with $Tx_n=e_n$ that need not be disjoint, from which it follows that $\ell^p$ is not $\infty$-projective for $1<p<\infty$ (Theorem 1.2 of
{cite}`AvilesMartinezCervantesRodriguezAbellan2020`); {prf:ref}`prop-ell-one-subsequence` is a version for disjoint sequences with a direct
proof. In connection with {prf:ref}`ex-sublattices-not-projective`, de Pagter and Wickstead illustrate the statement on sublattices by the
space $c$ and the map into $C([0,1])$ that is discussed there (p. 140 of {cite}`DePagterWickstead2015`).

Semiprojectivity comes from the theory of $C^*$-algebras, where Effros and Kaminker {cite:p}`EffrosKaminker1986` and Blackadar
{cite:p}`Blackadar1985` used notions of this name to extend shape theory from spaces to $C^*$-algebras. Sørensen and Thiel characterised the
compact metrisable spaces $K$ for which the $C^*$-algebra of continuous functions is semiprojective {cite:p}`SorensenThiel2012`. The
$\ell$-open and $\ell$-closed $C^*$-algebras were defined by Blackadar in 2016 {cite:p}`Blackadar2016`; Oyetunbi and Tikuisis proved the
conjectures of Blackadar that $\ell$-open $C^*$-algebras are $\ell$-closed and that for commutative unital $C^*$-algebras $\ell$-openness is
the same as semiprojectivity (Corollary 3.12 and Theorem 5.3 of {cite}`OyetunbiTikuisis2026`). Kania and Niwiński introduced semiprojective,
$\ell$-open, and $\ell$-closed Banach lattices in a preprint of 2026 (Definitions 2.1 and 7.1 of {cite}`KaniaNiwinski2026`), with the
examples of {prf:ref}`cor-semiprojective-examples`. The definition for separable Banach lattices in which $n$ may depend on $\varepsilon$ is
in the first version of a preprint of Niwiński (Definition 6.2 of {cite}`Niwinski2026`); Lupini compares it with the other one (Remark 3.3
of {cite}`LupiniSemiprojectivity2026`).

The first version of the preprint of Kania and Niwiński asked whether semiprojective Banach lattices are the same as $\ell$-open ones
(Question 5.1), whether separable semiprojective Banach lattices are $1^+$-projective (Question 5.2, and Question 8.1 in the second
version), whether semiprojectivity passes to finite sums with the $\ell^1$-norm or the maximum norm (Question 5.14), and whether $X$ is
semiprojective if $J$ and $X/J$ are (Question 5.18); the second version asks about countable $\ell^1$-sums and whether every separable
Banach lattice is the inductive limit of a sequence of separable semiprojective ones (Questions 8.2 and 8.3 of {cite}`KaniaNiwinski2026`). A
preprint of Lupini of 2026, posted on Zenodo, answers these questions {cite:p}`LupiniSemiprojectivity2026`.
{prf:ref}`thm-semiprojective-characterisation`, {prf:ref}`cor-separable-semiprojective`, and part (2) of {prf:ref}`thm-ell-one-sums` are
from it, and so are {prf:ref}`thm-free-inductive-limits`, {prf:ref}`lem-ideal-cutoffs`, {prf:ref}`prop-quotient-tower`, and, for separable
$E$, {prf:ref}`lem-disjoint-ranges`, whose proof is close to that of (Theorem 11.11 of {cite}`DePagterWickstead2015`); for
{prf:ref}`lem-lattice-multipliers` see Kalton and Saab (Lemma 2.2 of {cite}`KaltonSaab1985`). The second version of the preprint of Kania
and Niwiński contains the equivalence of (2) and (3) in {prf:ref}`thm-semiprojective-characterisation` (Theorem 7.2 of
{cite}`KaniaNiwinski2026`), the result on $\ell^1$-sums for finite families and for summands that are $1^+$-projective for separable Banach
lattices (Theorems 4.4 and 4.5 of {cite}`KaniaNiwinski2026`), and the statement that $A\oplus_\infty A'$ in {prf:ref}`thm-maximum-sums` is
not semiprojective (Theorem 6.9 of {cite}`KaniaNiwinski2026`), which the preprint of Lupini has for $\ell^1\oplus_\infty\mathbb{R}$ (Theorem
5.2, Proposition 5.4, and Corollary 5.6 of {cite}`LupiniSemiprojectivity2026`). In place of the construction of
{prf:ref}`prop-quotient-tower` it uses continuous functions $[0,1]\to E$ (Proposition 3.3 of {cite}`KaniaNiwinski2026`). None of these
preprints has been refereed.

{prf:ref}`cor-semiprojective-extensions` answers a question of Buskes on sums with the maximum norm (Question 12.13 of
{cite}`DePagterWickstead2015`), and {prf:ref}`cor-ell-one-maximum-sum` gives an example that Avilés, Martínez-Cervantes, and Rodríguez
Abellán had asked for (Section 4, Problem 1 of {cite}`AvilesMartinezCervantesRodriguezAbellan2020`). In 2022 no $\infty$-projective Banach
lattice was known that is not $1^+$-projective (p. 2073 and Remark 3.10 of {cite}`AvilesMartinezCervantesRodriguezAbellanRuedaZoca2022`).
Another example, the space $C([0,1])$ with the norm $\|f\|+\alpha|f(0)|$, was given by Avilés in a talk of 2026 on joint work with Rosendal,
Taylor, and Tradacete {cite:p}`Aviles2026`. The question whether every $\infty$-projective Banach lattice is lattice isomorphic to a
$1^+$-projective one is due to de Pagter and Wickstead (Question 12.21 of {cite}`DePagterWickstead2015`). A second preprint of Lupini of
2026 answers it in the negative (Theorem 1.1 of {cite}`LupiniRenormings2026`); see [](#sec-renormings-projectivity). It uses the number
$d(X)$ (Section 1 of {cite}`LupiniRenormings2026`) and the case of one fixed factor of the theorem on $\ell^1$-sums,
{prf:ref}`prop-ell-one-fixed-factor` (Section 7 of {cite}`LupiniRenormings2026`).

That separability of $E$ makes no difference for separable $A$ and a given $\lambda>1$ was proved by Kania and Niwiński (Proposition 3.2 of
{cite}`KaniaNiwinski2026`), and de Pagter and Wickstead had described the $1^+$-projective Banach lattices by means of projections of free
ones, and had proved {prf:ref}`prop-projective-disjoint-families` for them (Theorem 10.3 and Corollary 10.5 of
{cite}`DePagterWickstead2015`). The form of {prf:ref}`prop-free-quotient-section`, with a single section and also for $\lambda=1$, is in
three preprints of Lupini of 2026 (Lemma 3.2 of {cite}`LupiniSemiprojectivity2026`), (Lemma 2.6 of {cite}`LupiniAbsoluteSums2026`), (Lemma
2.1 of {cite}`LupiniProjectiveStructure2026`). The second of these three contains also {prf:ref}`prop-factor-one`, the criterion of
{prf:ref}`lem-metrizable-retracts`, {prf:ref}`ex-free-lattice-maximum-sum`, and {prf:ref}`lem-finite-batches` (the proof of Proposition 6.1,
the text after Theorem 10.2, Remark 3.7, and Lemma 8.2 of {cite}`LupiniAbsoluteSums2026`). {prf:ref}`prop-maximum-sum-endpoint` is in the
first and in the second one (Proposition 5.5 of {cite}`LupiniSemiprojectivity2026`), (Proposition 3.6 of {cite}`LupiniAbsoluteSums2026`).
The third one contains {prf:ref}`prop-projective-order-unit` as a step of a proof (Corollary 4.2 of {cite}`LupiniProjectiveStructure2026`);
for the free Banach lattices generated by a lattice the result was known (Corollary 3.9 of
{cite}`AvilesMartinezCervantesRodriguezAbellanRuedaZoca2022`). All preprints of Lupini that are named here are on Zenodo, and none of them
has been refereed.

% formalisation-note

The formalisation links on this page concern background notions only. The file `Mathlib/Analysis/Normed/Group/Quotient.lean` of Mathlib (by
Patrick Massot and Riccardo Brasca) defines the quotient maps of normed groups, without an order. The files
`Mathlib/Analysis/Normed/Lp/lpSpace.lean` (by Heather Macbeth and Jireh Loreaux) and `Mathlib/Analysis/Normed/Group/Constructions.lean` (by
Patrick Massot, Johannes Hölzl, and Yaël Dillies) have the norms of the direct sums of {prf:ref}`def-lattice-direct-sums`, and
`Mathlib/Topology/TietzeExtension.lean` (by Yury Kudryashov) and `Mathlib/Analysis/Complex/Tietze.lean` (by Jireh Loreaux) show that
retracts of cubes have the Tietze extension property, which is the first part of {prf:ref}`lem-cube-retract`. The file
`TauCeti/Topology/EuclideanNeighborhoodRetract.lean` of Tau Ceti (by the Tau Ceti contributors) defines neighbourhood retractions into an
arbitrary space and Euclidean neighbourhood retracts. Absolute neighbourhood retracts, projective and semiprojective Banach lattices, and
free Banach lattices are in neither library.
