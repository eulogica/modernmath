(sec-hyperbolic-sets)=
# Hyperbolic sets

A hyperbolic set of a diffeomorphism is a compact invariant set over which the tangent bundle splits into two invariant parts: the iterates
of the derivative contract the first part exponentially, the iterates of its inverse contract the second one, and the constants are the same
at all points. At a point the two parts are the stable and the unstable subspace of the tangent space. For example, the matrix with the rows
$(2,1)$ and $(1,1)$ gives a diffeomorphism of the two-dimensional torus, the cat map. At every point its derivative is given by this matrix,
which multiplies the vectors of one line by $\frac{3-\sqrt5}2<1$ and those of the perpendicular line by $\frac{3+\sqrt5}2>1$. So the whole
torus is a hyperbolic set. A diffeomorphism of a compact manifold for which the whole manifold is a hyperbolic set is called an Anosov
diffeomorphism.

For a fixed point the condition says that the derivative at this point has no eigenvalue of absolute value $1$. The notion of a hyperbolic
set carries this condition over to orbits that do not return, where the derivative maps one tangent space to another and eigenvalues have no
meaning. Every tangent vector other than $0$ at a point of a hyperbolic set grows exponentially under the iterates of the derivative or
under those of its inverse. So, to first order, a small change of the point is magnified in the future or in the past.

This page contains, as its main results, the characterisation of the stable and the unstable subspaces by the growth of tangent vectors
({prf:ref}`thm-stable-and-unstable-vectors`), from which it follows that they are uniquely determined
({prf:ref}`cor-uniqueness-of-the-hyperbolic-splitting`); the theorem that a $C^1$ diffeomorphism that conjugates one map to another carries
hyperbolic sets to hyperbolic sets ({prf:ref}`thm-conjugacy-of-hyperbolic-sets`); the theorem that a periodic orbit is a hyperbolic set if
and only if the derivative along the orbit, from a point back to this point, has no eigenvalue of absolute value $1$
({prf:ref}`thm-hyperbolic-periodic-orbits`); and the theorem that a toral automorphism is an Anosov diffeomorphism if and only if its matrix
has no eigenvalue of absolute value $1$ ({prf:ref}`thm-hyperbolic-toral-automorphisms-are-anosov`).

It also contains hyperbolic linear maps ({prf:ref}`def-hyperbolic-linear-map`) with their characterisation by a splitting of the space and
by bounded orbits ({prf:ref}`thm-hyperbolic-linear-maps`); the definitions of hyperbolic splittings ({prf:ref}`def-hyperbolic-splitting`),
hyperbolic sets ({prf:ref}`def-hyperbolic-set`), and Anosov diffeomorphisms ({prf:ref}`def-anosov-diffeomorphism`); the action of the powers
of the derivative on a hyperbolic splitting ({prf:ref}`prop-powers-of-the-derivative-on-a-hyperbolic-splitting` and
{prf:ref}`prop-lower-bounds-on-a-hyperbolic-splitting`); the inverse and the powers of a diffeomorphism
({prf:ref}`prop-hyperbolic-sets-of-inverses-and-powers`, and {prf:ref}`prop-hyperbolic-sets-of-a-power` for the converse); the fact that at
the points of a hyperbolic set only the zero vector has a bounded orbit under all powers of the derivative
({prf:ref}`cor-tangent-vectors-with-bounded-orbits`); subsets and finite unions of hyperbolic sets
({prf:ref}`prop-subsets-and-unions-of-hyperbolic-sets`); a bound for derivatives on compact sets
({prf:ref}`lem-bounded-derivatives-on-compact-sets`); the fact that hyperbolic sets do not depend on the Riemannian metric
({prf:ref}`cor-hyperbolic-sets-and-the-metric`); hyperbolic periodic points ({prf:ref}`def-hyperbolic-periodic-point`); the hyperbolic sets
of linear maps ({prf:ref}`prop-hyperbolic-sets-of-linear-maps`); and examples, among them the cat map and a diffeomorphism of the circle
with two hyperbolic fixed points ({prf:ref}`ex-hyperbolic-sets`). The dependence of the stable and the unstable subspaces on the point is
the topic of [](#sec-splitting-of-a-hyperbolic-set).

**Conventions.** Smooth manifolds and their tangent bundles are those of [](#sec-smooth-manifolds) and
[](#sec-tangent-bundle-smooth-manifold), and continuously differentiable maps and their derivatives are those of
{prf:ref}`def-continuously-differentiable-manifolds`. They are used here for manifolds of dimension $0$ and for the empty manifold as well.
A *$C^1$ diffeomorphism* is a bijection $f\colon M\to N$ of smooth manifolds such that $f$ and $f^{-1}$ are continuously differentiable. If
$M=N$, then $f^n$ is a $C^1$ diffeomorphism for every $n\in\mathbb{Z}$. By the chain rule $Df^{k+n}(x)=Df^k(f^n(x))\,Df^n(x)$ for
$k,n\in\mathbb{Z}$ and $x\in M$, and in particular $Df^{-n}(f^n(x))$ is the inverse of $Df^n(x)\colon T_xM\to T_{f^n(x)}M$. A *continuous
Riemannian metric* on a smooth manifold $M$ is a Riemannian metric on the real vector bundle $TM\to M$ in the sense of
{prf:ref}`def-riemannian-metric-vector-bundle`, that is, a family of inner products on the tangent spaces that depends continuously on the
point. Its norms are denoted by $\|v\|$. The Riemannian metrics of {prf:ref}`def-riemannian-manifold` are continuous Riemannian metrics that
are moreover smooth. Every smooth manifold has a continuous Riemannian metric ({prf:ref}`thm-existence-riemannian-metric`), because it is
paracompact ({prf:ref}`prop-smooth-manifold-topology`(4)). The eigenvalues of an endomorphism of a real vector space of finite dimension are
the complex zeros of its characteristic polynomial.

(sec-hs-linear-maps)=
## Hyperbolic linear maps

The model of a hyperbolic set is the fixed point $0$ of a linear map whose eigenvalues do not lie on the unit circle.

:::{prf:definition} Hyperbolic linear map
:label: def-hyperbolic-linear-map

Let $V$ be a real vector space of finite dimension. A linear bijection $A\colon V\to V$ is *hyperbolic* if none of its eigenvalues has
absolute value $1$.
:::

A flow $(e^{tA})_{t\in\mathbb{R}}$ with a real square matrix $A$ is called hyperbolic if no eigenvalue of $A$ has the real part $0$
({prf:ref}`def-hyperbolic-matrix`). This holds if and only if the linear map $e^A$ is hyperbolic, because the eigenvalues of $e^A$ are the
numbers $e^\lambda$, where $\lambda$ runs through the eigenvalues of $A$, and $|e^\lambda|=e^{\operatorname{Re}\lambda}$.

For example, the matrix with the rows $(2,1)$ and $(1,1)$ has the eigenvalues $\frac{3+\sqrt5}2$ and $\frac{3-\sqrt5}2$, and so it gives a
hyperbolic linear map of $\mathbb{R}^2$. A rotation of the plane about $0$ is not hyperbolic, because its eigenvalues have absolute value
$1$. An invertible real square matrix $A$ is hyperbolic in the sense of {prf:ref}`def-hyperbolic-toral-automorphism` if and only if the map
$x\mapsto Ax$ is hyperbolic.

:::{prf:theorem} Characterisations of hyperbolic linear maps
:label: thm-hyperbolic-linear-maps

Let $V$ be a real normed space of finite dimension, and let $A\colon V\to V$ be a linear bijection. The following conditions are equivalent.

- (a) The map $A$ is hyperbolic.
- (b) There are linear subspaces $S$ and $U$ of $V$ with $V=S\oplus U$, $A(S)=S$, and $A(U)=U$, and numbers $C>0$ and $0<\lambda<1$ such
  that for every $n\geq0$

  $$
  \|A^nv\|\leq C\lambda^n\|v\|\ \text{ for }v\in S,\qquad\|A^{-n}v\|\leq C\lambda^n\|v\|\ \text{ for }v\in U.
  $$

- (c) If $v\in V$ and the set $\{A^nv:n\in\mathbb{Z}\}$ is bounded, then $v=0$.

In this case $S$ is the set of the vectors $v\in V$ for which $\{A^nv:n\geq0\}$ is bounded, and also the set of the $v$ with $A^nv\to0$ as
$n\to\infty$. In the same way $U$ is described by the sets $\{A^{-n}v:n\geq0\}$ and by the limits of $A^{-n}v$ as $n\to\infty$. So $S$ and
$U$ are uniquely determined. They are the *stable subspace* and the *unstable subspace* of $A$.
:::

:::{prf:proof}
Let (a) hold. We choose a basis of $V$ and apply {prf:ref}`lem-splitting-by-the-eigenvalues` to the matrix of $A$. It gives subspaces $S$
and $U$ with $V=S\oplus U$, $A(S)\subseteq S$, and $A(U)\subseteq U$ such that the eigenvalues $\mu$ of the restriction $A|_S$ satisfy
$|\mu|\leq1$ and those of $A|_U$ satisfy $|\mu|>1$. Since $A$ is injective and the dimensions are finite, $A(S)=S$ and $A(U)=U$. By (a) the
eigenvalues of $A|_S$ satisfy $|\mu|<1$. The eigenvalues of the inverse of $A|_U$ are the numbers $\mu^{-1}$ for the eigenvalues $\mu$ of
$A|_U$. So there is a number $\lambda$ with $0<\lambda<1$ that is greater than the absolute values of all eigenvalues of $A|_S$ and of
$(A|_U)^{-1}$. {prf:ref}`lem-growth-of-powers`, applied to these two maps, gives (b).

Let (b) hold, and let $v=s+u$ with $s\in S$ and $u\in U$. Suppose that $\|A^nv\|\leq B$ for every $n\geq0$. Then $\|A^nu\|\leq B+C\|s\|$.
Since $A^nu\in U$, we get

$$
\|u\|=\|A^{-n}(A^nu)\|\leq C\lambda^n\bigl(B+C\|s\|\bigr)\qquad(n\geq0),
$$

and so $u=0$ and $v\in S$. Conversely, if $v\in S$, then $A^nv\to0$ as $n\to\infty$ by (b), and if $A^nv\to0$, then the set
$\{A^nv:n\geq0\}$ is bounded. This is the description of $S$, and that of $U$ follows if we replace $A$ by $A^{-1}$ and exchange $S$ and
$U$. In particular a vector $v$ as in (c) belongs to $S\cap U=\{0\}$. So (b) implies (c) and the last claims.

If (a) does not hold, there is an eigenvalue of absolute value $1$, and by {prf:ref}`lem-existence-of-bounded-orbits`, applied to the matrix
of $A$, there is $v\neq0$ for which $\{A^nv:n\in\mathbb{Z}\}$ is bounded. It does not matter for which norm, because all norms on $V$ are
equivalent ({prf:ref}`thm-finite-dimensional-norms`). So (c) implies (a).
:::

(sec-hs-definitions)=
## Hyperbolic splittings and hyperbolic sets

At a fixed point the derivative of a diffeomorphism is a linear map of the tangent space into itself. At other points it maps one tangent
space to another, and eigenvalues have no meaning. Condition (b) of {prf:ref}`thm-hyperbolic-linear-maps`, which compares norms, still has a
meaning if the tangent spaces have norms.

:::{prf:definition} Hyperbolic splitting
:label: def-hyperbolic-splitting

Let $M$ be a smooth manifold with a continuous Riemannian metric, let $f\colon M\to M$ be a $C^1$ diffeomorphism, and let
$\Lambda\subseteq M$ be a set with $f(\Lambda)=\Lambda$. A *hyperbolic splitting* of $f$ over $\Lambda$ consists of linear subspaces $E^s_x$
and $E^u_x$ of $T_xM$ for every $x\in\Lambda$ for which there are numbers $C>0$ and $0<\lambda<1$ such that the following holds for every
$x\in\Lambda$.

- (i) $T_xM=E^s_x\oplus E^u_x$.
- (ii) $Df(x)E^s_x=E^s_{f(x)}$ and $Df(x)E^u_x=E^u_{f(x)}$.
- (iii) For every $n\geq0$

  $$
  \begin{aligned}
  \|Df^n(x)v\|&\leq C\lambda^n\|v\|&&\text{for }v\in E^s_x,\\
  \|Df^{-n}(x)v\|&\leq C\lambda^n\|v\|&&\text{for }v\in E^u_x.
  \end{aligned}
  $$

We say then that the splitting has the *constant* $C$ and the *rate* $\lambda$. The space $E^s_x$ is the *stable subspace* at $x$, and
$E^u_x$ is the *unstable subspace* at $x$. Their elements are the *stable vectors* and the *unstable vectors* at $x$.
:::

The numbers $C$ and $\lambda$ are the same for all points of $\Lambda$. Nothing is required about the way in which the subspaces depend on
the point.

:::{prf:definition} Hyperbolic set
:label: def-hyperbolic-set

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric. A *hyperbolic set* of $f$ is a
compact set $\Lambda\subseteq M$ with $f(\Lambda)=\Lambda$ over which $f$ has a hyperbolic splitting.
:::

The empty set is a hyperbolic set. If $p$ is a fixed point of $f$, then $\{p\}$ is a hyperbolic set if and only if the linear map
$Df(p)\colon T_pM\to T_pM$ satisfies condition (b) of {prf:ref}`thm-hyperbolic-linear-maps`, that is, if and only if it is hyperbolic.
{prf:ref}`thm-hyperbolic-periodic-orbits` extends this to periodic orbits.

Whether a set is hyperbolic does not depend on the metric ({prf:ref}`cor-hyperbolic-sets-and-the-metric`), and there is only one hyperbolic
splitting over it ({prf:ref}`cor-uniqueness-of-the-hyperbolic-splitting`). So we may speak of the stable and the unstable subspaces of a
hyperbolic set. It is often a part of the definition that $E^s_x$ and $E^u_x$ depend continuously on $x\in\Lambda$. This follows from the
other conditions (see {prf:ref}`thm-continuity-of-the-hyperbolic-splitting`). For flows the direction of the flow is a third part of the
splitting ({prf:ref}`def-hyperbolic-set-of-a-flow`).

:::{prf:definition} Anosov diffeomorphism
:label: def-anosov-diffeomorphism

A $C^1$ diffeomorphism $f\colon M\to M$ of a compact smooth manifold with a continuous Riemannian metric is an *Anosov diffeomorphism* if
$M$ is a hyperbolic set of $f$.
:::

By condition (ii) of {prf:ref}`def-hyperbolic-splitting` the derivative carries the splitting at a point to the splitting at the image of
the point. The same holds for all powers of the derivative.

:::{prf:proposition} Powers of the derivative
:label: prop-powers-of-the-derivative-on-a-hyperbolic-splitting

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric, and let $E^s_x$ and $E^u_x$ be a
hyperbolic splitting of $f$ over a set $\Lambda$. For all $x\in\Lambda$ and $n\in\mathbb{Z}$ we have $Df^n(x)E^s_x=E^s_{f^n(x)}$ and
$Df^n(x)E^u_x=E^u_{f^n(x)}$.
:::

:::{prf:proof}
For $n\geq0$ this follows from condition (ii) of {prf:ref}`def-hyperbolic-splitting` and the chain rule by induction on $n$. For $n>0$ and
$y=f^{-n}(x)$, which is a point of $\Lambda$, we have $Df^n(y)E^s_y=E^s_x$. The inverse of $Df^n(y)$ is $Df^{-n}(x)$, and so
$Df^{-n}(x)E^s_x=E^s_y$. The same argument applies to the unstable subspaces.
:::

Condition (iii) of {prf:ref}`def-hyperbolic-splitting` concerns the powers $Df^n(x)$ with $n\geq0$ on the stable subspaces and those with
$n\leq0$ on the unstable subspaces. For the exponents of the other sign it gives lower bounds, by which the vectors grow exponentially.

:::{prf:proposition} Lower bounds for the powers of the derivative
:label: prop-lower-bounds-on-a-hyperbolic-splitting

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric, and let $E^s_x$ and $E^u_x$ be a
hyperbolic splitting of $f$ over a set $\Lambda$, with the constant $C$ and the rate $\lambda$. For all $x\in\Lambda$ and $n\geq0$ we have

$$
\begin{aligned}
\|Df^n(x)v\|&\geq C^{-1}\lambda^{-n}\|v\|&&\text{for }v\in E^u_x,\\
\|Df^{-n}(x)v\|&\geq C^{-1}\lambda^{-n}\|v\|&&\text{for }v\in E^s_x.
\end{aligned}
$$
:::

:::{prf:proof}
Let $v\in E^u_x$ and $w=Df^n(x)v$. By {prf:ref}`prop-powers-of-the-derivative-on-a-hyperbolic-splitting` this is a vector in $E^u_{f^n(x)}$,
and $v=Df^{-n}(f^n(x))w$. So $\|v\|\leq C\lambda^n\|w\|$ by condition (iii). The second inequality is proved in the same way.
:::

:::{prf:proposition} Inverses and powers
:label: prop-hyperbolic-sets-of-inverses-and-powers

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric, and let $E^s_x$ and $E^u_x$ be a
hyperbolic splitting of $f$ over a set $\Lambda$, with the constant $C$ and the rate $\lambda$.

1. The spaces $E^u_x$ as stable and $E^s_x$ as unstable subspaces form a hyperbolic splitting of $f^{-1}$ over $\Lambda$, with the constant
   $C$ and the rate $\lambda$.
1. For every $k\geq1$ the spaces $E^s_x$ and $E^u_x$ form a hyperbolic splitting of $f^k$ over $\Lambda$, with the constant $C$ and the rate
   $\lambda^k$.

So a hyperbolic set of $f$ is a hyperbolic set of $f^{-1}$ and of $f^k$ for every $k\geq1$, and if $f$ is an Anosov diffeomorphism, so are
$f^{-1}$ and $f^k$ for every $k\geq1$.
:::

:::{prf:proof}
We have $f^{-1}(\Lambda)=\Lambda$ and $f^k(\Lambda)=\Lambda$. The invariance of the subspaces under $Df^{-1}$ and $Df^k$ is
{prf:ref}`prop-powers-of-the-derivative-on-a-hyperbolic-splitting`. In (1) the two inequalities of condition (iii) change their places. In
(2) they are the inequalities of the splitting of $f$ for the exponents $kn$, because $C\lambda^{kn}=C(\lambda^k)^n$.
:::

(sec-hs-growth)=
## Growth of tangent vectors and uniqueness

The stable and the unstable subspaces are determined by the behaviour of the norms $\|Df^n(x)v\|$ as $n\to\infty$ and as $n\to-\infty$. It
does not matter whether these norms are required to be bounded or to tend to $0$.

:::{prf:theorem} Stable and unstable vectors
:label: thm-stable-and-unstable-vectors

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric, and let $E^s_x$ and $E^u_x$ be a
hyperbolic splitting of $f$ over a set $\Lambda$. Let $x\in\Lambda$ and $v\in T_xM$.

1. The following conditions are equivalent: $v\in E^s_x$; $\|Df^n(x)v\|\to0$ as $n\to\infty$; the numbers $\|Df^n(x)v\|$ for $n\geq0$ are
   bounded.
1. The following conditions are equivalent: $v\in E^u_x$; $\|Df^{-n}(x)v\|\to0$ as $n\to\infty$; the numbers $\|Df^{-n}(x)v\|$ for $n\geq0$
   are bounded.
:::

:::{prf:proof}
Let $C$ be the constant and $\lambda$ the rate of the splitting. (1) If $v\in E^s_x$, then $\|Df^n(x)v\|\leq C\lambda^n\|v\|$ tends to $0$,
and convergent sequences are bounded. Conversely, let $\|Df^n(x)v\|\leq B$ for every $n\geq0$, and let $v=s+u$ with $s\in E^s_x$ and
$u\in E^u_x$. Then $\|Df^n(x)u\|\leq B+C\|s\|$ for every $n\geq0$. By {prf:ref}`prop-lower-bounds-on-a-hyperbolic-splitting` we get

$$
\|u\|\leq C\lambda^n\|Df^n(x)u\|\leq C\lambda^n\bigl(B+C\|s\|\bigr)\qquad(n\geq0),
$$

and so $u=0$ and $v\in E^s_x$. (2) This is (1) for the splitting of $f^{-1}$ in {prf:ref}`prop-hyperbolic-sets-of-inverses-and-powers`(1).
:::

The conditions on the numbers $\|Df^n(x)v\|$ in this theorem do not mention the splitting, and so there is only one splitting.

:::{prf:corollary} Uniqueness of the hyperbolic splitting
:label: cor-uniqueness-of-the-hyperbolic-splitting

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric. Let $E^s_x$ and $E^u_x$ be a
hyperbolic splitting of $f$ over a set $\Lambda$, and let $F^s_x$ and $F^u_x$ be a hyperbolic splitting of $f$ over a set $\Lambda'$. Then
$E^s_x=F^s_x$ and $E^u_x=F^u_x$ for every $x\in\Lambda\cap\Lambda'$. In particular there is at most one hyperbolic splitting of $f$ over
$\Lambda$.
:::

:::{prf:proof}
By {prf:ref}`thm-stable-and-unstable-vectors` both $E^s_x$ and $F^s_x$ consist of the vectors $v\in T_xM$ for which the numbers
$\|Df^n(x)v\|$ with $n\geq0$ are bounded. The unstable subspaces are described in the same way with $n\leq0$.
:::

:::{prf:corollary} Tangent vectors with bounded orbits
:label: cor-tangent-vectors-with-bounded-orbits

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric, and suppose that $f$ has a
hyperbolic splitting over a set $\Lambda$, as it has over every hyperbolic set. Let $x\in\Lambda$ and $v\in T_xM$. If the numbers
$\|Df^n(x)v\|$ for $n\in\mathbb{Z}$ are bounded, then $v=0$.
:::

:::{prf:proof}
By {prf:ref}`thm-stable-and-unstable-vectors` the vector $v$ belongs to $E^s_x\cap E^u_x=\{0\}$.
:::

By this corollary a set is not hyperbolic if it contains a point with a tangent vector $v\neq0$ whose images under all powers of the
derivative stay bounded. At the points of a hyperbolic set every tangent vector $v\neq0$ even grows exponentially, in the future or in the
past. Let the splitting have the constant $C$ and the rate $\lambda$, and let $v=s+u$ with $s\in E^s_x$ and $u\in E^u_x$. By
{prf:ref}`prop-lower-bounds-on-a-hyperbolic-splitting`

$$
\|Df^n(x)v\|\geq C^{-1}\lambda^{-n}\|u\|-C\lambda^n\|s\|\qquad(n\geq0),
$$

and the same holds for $Df^{-n}(x)v$ if $s$ and $u$ are exchanged on the right side. At least one of the vectors $s$ and $u$ is not $0$.

:::{prf:proposition} Subsets and finite unions
:label: prop-subsets-and-unions-of-hyperbolic-sets

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric.

1. Let $\Lambda$ be a hyperbolic set of $f$, and let $\Lambda'\subseteq\Lambda$ be a closed set with $f(\Lambda')=\Lambda'$. Then $\Lambda'$
   is a hyperbolic set of $f$.
1. The union of finitely many hyperbolic sets of $f$ is a hyperbolic set of $f$.
:::

:::{prf:proof}
(1) The set $\Lambda'$ is compact ({prf:ref}`prop-compact-sets`(2)), and we restrict the splitting over $\Lambda$ to the points of
$\Lambda'$.

(2) The empty set is a hyperbolic set. So it is enough to consider two hyperbolic sets $\Lambda_1$ and $\Lambda_2$, with splittings that
have the constants $C_1$ and $C_2$ and the rates $\lambda_1$ and $\lambda_2$. The set $\Lambda=\Lambda_1\cup\Lambda_2$ is compact, and
$f(\Lambda)=\Lambda$. By {prf:ref}`cor-uniqueness-of-the-hyperbolic-splitting` the two splittings agree at the points of
$\Lambda_1\cap\Lambda_2$. So together they define subspaces $E^s_x$ and $E^u_x$ for all $x\in\Lambda$. If $x\in\Lambda_i$, then
$f(x)\in\Lambda_i$, and so condition (ii) holds. Condition (iii) holds with the constant $\max(C_1,C_2)$ and the rate
$\max(\lambda_1,\lambda_2)$.
:::

(sec-hs-conjugacy)=
## Conjugacy and change of the metric

A $C^1$ diffeomorphism that conjugates $f$ to $g$ carries the tangent vectors at the points of an orbit of $f$ to tangent vectors at the
points of an orbit of $g$. On a compact set it changes their norms by bounded factors only, and such factors do not matter for exponential
estimates. The case of the identity of a manifold with two Riemannian metrics shows that the metric does not matter.

:::{prf:lemma} Derivatives on compact sets
:label: lem-bounded-derivatives-on-compact-sets

Let $M$ and $N$ be smooth manifolds with continuous Riemannian metrics, let $h\colon M\to N$ be a continuously differentiable map, and let
$K\subseteq M$ be a compact set. There is a number $A>0$ with $\|Dh(x)v\|\leq A\|v\|$ for all $x\in K$ and $v\in T_xM$.
:::

:::{prf:proof}
Let $p\in K$, and let $\varphi$ and $\psi$ be charts of $M$ at $p$ and of $N$ at $h(p)$. The maps $(x,v)\mapsto(x,v_\varphi)$ and
$(y,w)\mapsto(y,w_\psi)$ are elements of the atlases of the vector bundles $TM$ and $TN$ ({prf:ref}`thm-tangent-bundle-manifold`(2)). By
{prf:ref}`prop-riemannian-metric-comparison`(2) there are $c>0$ and open neighbourhoods of $p$ and $h(p)$ such that $|v_\varphi|\leq c\|v\|$
for the tangent vectors $v$ at points of the first one and $\|w\|\leq c\,|w_\psi|$ for the tangent vectors $w$ at points of the second one.
The coordinate expression $G=\psi\circ h\circ\varphi^{-1}$ is continuously differentiable, and $(Dh(x)v)_\psi=DG(\varphi(x))v_\varphi$.
Since $h$ and $DG$ are continuous, there are an open neighbourhood $W_p$ of $p$ and a number $A_p>0$ with $\|Dh(x)v\|\leq A_p\|v\|$ for all
$x\in W_p$ and $v\in T_xM$. Finitely many of the sets $W_p$ cover $K$, and we take for $A$ the largest of the corresponding numbers $A_p$,
or $A=1$ if $K$ is empty.
:::

:::{prf:theorem} Conjugacy
:label: thm-conjugacy-of-hyperbolic-sets

Let $f\colon M\to M$ and $g\colon N\to N$ be $C^1$ diffeomorphisms of smooth manifolds with continuous Riemannian metrics, and let
$h\colon M\to N$ be a $C^1$ diffeomorphism with $h\circ f=g\circ h$. If $\Lambda$ is a hyperbolic set of $f$ with the stable subspaces
$E^s_x$ and the unstable subspaces $E^u_x$, then $h(\Lambda)$ is a hyperbolic set of $g$, and its stable and unstable subspaces at $h(x)$
are $Dh(x)E^s_x$ and $Dh(x)E^u_x$ for every $x\in\Lambda$. Every rate of the splitting over $\Lambda$ is also a rate of the splitting over
$h(\Lambda)$.
:::

:::{prf:proof}
The set $h(\Lambda)$ is compact ({prf:ref}`prop-compact-sets`(3)), and $g(h(\Lambda))=h(f(\Lambda))=h(\Lambda)$. For $n\in\mathbb{Z}$ we
have $h\circ f^n=g^n\circ h$, and the chain rule gives

$$
Dg^n(h(x))\,Dh(x)=Dh(f^n(x))\,Df^n(x)\qquad(x\in\Lambda).
$$

Let $F^s_{h(x)}=Dh(x)E^s_x$ and $F^u_{h(x)}=Dh(x)E^u_x$ for $x\in\Lambda$. Since $Dh(x)$ is bijective, $T_{h(x)}N$ is the direct sum of
these two subspaces. The equation for $n=1$ gives $Dg(h(x))F^s_{h(x)}=Dh(f(x))E^s_{f(x)}=F^s_{g(h(x))}$, and the same for the unstable
subspaces. Let $C$ be the constant and $\lambda$ a rate of the splitting over $\Lambda$. By
{prf:ref}`lem-bounded-derivatives-on-compact-sets`, for $h$ on $\Lambda$ and for $h^{-1}$ on $h(\Lambda)$, there are $A,B>0$ with
$\|Dh(x)v\|\leq A\|v\|$ and $\|v\|\leq B\|Dh(x)v\|$ for all $x\in\Lambda$ and $v\in T_xM$. For $v\in E^s_x$, $w=Dh(x)v$, and $n\geq0$ we get

$$
\|Dg^n(h(x))w\|\leq A\|Df^n(x)v\|\leq AC\lambda^n\|v\|\leq ABC\lambda^n\|w\| .
$$

The same computation with $-n$ in place of $n$ applies to $v\in E^u_x$.
:::

:::{prf:corollary} Independence of the metric
:label: cor-hyperbolic-sets-and-the-metric

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold, and let two continuous Riemannian metrics on $M$ be given. A set
$\Lambda\subseteq M$ is a hyperbolic set of $f$ for the first metric if and only if it is one for the second metric, and then its stable and
unstable subspaces and its rates are the same for both. In particular, if $f$ is an Anosov diffeomorphism for one continuous Riemannian
metric, it is one for all of them.
:::

:::{prf:proof}
We apply {prf:ref}`thm-conjugacy-of-hyperbolic-sets` to $N=M$ with the second metric, $g=f$, and $h=\mathrm{id}_M$. This gives one
implication, with the same subspaces and with every rate for the first metric as a rate for the second one. The converse follows if the two
metrics are exchanged.
:::

The compactness of $\Lambda$ is used here, because it implies that the norms of the two metrics at the points of $\Lambda$ differ by bounded
factors. Without it the metric matters. For example, let $f(x)=2x$ for $x\in\mathbb{R}$. For the Euclidean metric the subspaces $E^s_x=0$
and $E^u_x=\mathbb{R}$ form a hyperbolic splitting of $f$ over $\mathbb{R}$. For the continuous Riemannian metric with the norms
$|v|/\sqrt{1+x^2}$ on $T_x\mathbb{R}=\mathbb{R}$ there is no hyperbolic splitting over $\mathbb{R}$. Indeed, let $x\neq0$ and
$v\in T_x\mathbb{R}$. The vector $Df^n(x)v=2^nv$ at the point $2^nx$ has the norm $2^n|v|/\sqrt{1+4^nx^2}\leq|v|/|x|$ for every
$n\in\mathbb{Z}$. So all tangent vectors at $x$ have bounded orbits, and by {prf:ref}`cor-tangent-vectors-with-bounded-orbits` this excludes
a hyperbolic splitting.

By {prf:ref}`prop-hyperbolic-sets-of-inverses-and-powers` a hyperbolic set of $f$ is a hyperbolic set of the powers $f^k$. The converse
holds for the sets that $f$ maps onto themselves.

:::{prf:proposition} Hyperbolic sets of a power
:label: prop-hyperbolic-sets-of-a-power

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric, let $k\geq1$, and let
$\Lambda\subseteq M$ be a set with $f(\Lambda)=\Lambda$. If $\Lambda$ is a hyperbolic set of $f^k$, then it is a hyperbolic set of $f$, with
the same stable and unstable subspaces.
:::

:::{prf:proof}
Let $E^s_x$ and $E^u_x$ be the hyperbolic splitting of $f^k$ over $\Lambda$, with the constant $C$ and the rate $\lambda$. By
{prf:ref}`lem-bounded-derivatives-on-compact-sets` there is $D>0$ with $\|Df^j(x)v\|\leq D\|v\|$ for $0\leq j<k$, $x\in\Lambda$, and
$v\in T_xM$. Let $x\in\Lambda$ and $v\in T_xM$. For $n=kq+j$ with $q\geq0$ and $0\leq j<k$ we have $f^{kq}(x)\in\Lambda$ and

$$
\|Df^n(x)v\|\leq D\,\|Df^{kq}(x)v\| .
$$

So the numbers $\|Df^n(x)v\|$ with $n\geq0$ are bounded if and only if the numbers $\|Df^{kq}(x)v\|$ with $q\geq0$ are, and by
{prf:ref}`thm-stable-and-unstable-vectors`, applied to $f^k$, this means that $v\in E^s_x$. The first of these conditions holds for $v$ at
the point $x$ if and only if it holds for $Df(x)v$ at the point $f(x)$. Hence $Df(x)E^s_x=E^s_{f(x)}$. If $v\in E^s_x$, then for $n=kq+j$ as
above, since $q>\frac nk-1$,

$$
\|Df^n(x)v\|\leq DC\lambda^q\|v\|\leq DC\lambda^{-1}\bigl(\lambda^{1/k}\bigr)^n\|v\| .
$$

By {prf:ref}`prop-hyperbolic-sets-of-inverses-and-powers`(1) the same argument applies to $f^{-1}$ and the spaces $E^u_x$. So $E^s_x$ and
$E^u_x$ form a hyperbolic splitting of $f$ over $\Lambda$ with the rate $\lambda^{1/k}$.
:::

(sec-hs-examples)=
## Periodic points, linear maps, and tori

The derivative along a periodic orbit, from a point of the orbit back to this point, is a linear map of one tangent space into itself. So
its eigenvalues have a meaning again.

:::{prf:definition} Hyperbolic periodic point
:label: def-hyperbolic-periodic-point

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold, and let $p\in M$ be a periodic point of $f$ with the minimal period
$n\geq1$. The point $p$ is a *hyperbolic periodic point* of $f$ if the linear map $Df^n(p)\colon T_pM\to T_pM$ is hyperbolic. For $n=1$ it
is also called a *hyperbolic fixed point*.
:::

Every other period of $p$ that is not $0$ gives the same notion. It has the form $kn$ with $k\geq1$ ({prf:ref}`thm-minimal-period`(1)). The
map $Df^{kn}(p)$ is the $k$-th power of $Df^n(p)$, and its eigenvalues are the $k$-th powers of those of $Df^n(p)$.

:::{prf:theorem} Hyperbolic periodic orbits
:label: thm-hyperbolic-periodic-orbits

Let $f\colon M\to M$ be a $C^1$ diffeomorphism of a smooth manifold with a continuous Riemannian metric, and let $p\in M$ be a periodic
point of $f$ with the minimal period $n\geq1$. The orbit $\{p,f(p),\dots,f^{n-1}(p)\}$ is a hyperbolic set of $f$ if and only if $p$ is a
hyperbolic periodic point of $f$. In this case the stable and the unstable subspaces of the orbit at $p$ are those of the linear map
$Df^n(p)$.
:::

:::{prf:proof}
Let $\Lambda$ be the orbit, and let $g=f^n$. Every point $q\in\Lambda$ is a fixed point of $g$, and we write $A_q=Dg(q)\colon T_qM\to T_qM$,
so that $Dg^k(q)=A_q^k$ for $k\in\mathbb{Z}$. By {prf:ref}`def-hyperbolic-set` the set $\{q\}$ is a hyperbolic set of $g$ if and only if
$A_q$ satisfies condition (b) of {prf:ref}`thm-hyperbolic-linear-maps` for the norm of $T_qM$, and so if and only if $A_q$ is hyperbolic.
The stable and the unstable subspaces are then those of $A_q$.

If $\Lambda$ is a hyperbolic set of $f$, then it is one of $g$ with the same subspaces
({prf:ref}`prop-hyperbolic-sets-of-inverses-and-powers`(2)), and so $\{p\}$ is a hyperbolic set of $g$
({prf:ref}`prop-subsets-and-unions-of-hyperbolic-sets`(1)). Hence $A_p$ is hyperbolic, and the subspaces at $p$ are those of $A_p$.

Conversely, let $A_p$ be hyperbolic. For $q=f^j(p)$ the equation $f^n\circ f^j=f^j\circ f^n$ and the chain rule give
$A_q\,Df^j(p)=Df^j(p)\,A_p$. So $A_q$ has the same eigenvalues as $A_p$, and it is hyperbolic. Hence all sets $\{q\}$ with $q\in\Lambda$ are
hyperbolic sets of $g$, and so is their union $\Lambda$ ({prf:ref}`prop-subsets-and-unions-of-hyperbolic-sets`(2)). Since
$f(\Lambda)=\Lambda$, the set $\Lambda$ is a hyperbolic set of $f$ by {prf:ref}`prop-hyperbolic-sets-of-a-power`.
:::

A finite set $\Lambda\subseteq M$ with $f(\Lambda)=\Lambda$ consists of periodic points. By this theorem and
{prf:ref}`prop-subsets-and-unions-of-hyperbolic-sets` it is a hyperbolic set if and only if all its points are hyperbolic periodic points.

:::{prf:proposition} Hyperbolic sets of linear maps
:label: prop-hyperbolic-sets-of-linear-maps

Let $V$ be a real vector space of finite dimension with an inner product. We regard $V$ as a smooth manifold with $T_xV=V$ for every
$x\in V$ ({prf:ref}`prop-tangent-space-identifications`(2)) and take the given inner product on every tangent space. Let $A\colon V\to V$ be
a linear bijection.

1. If $A$ is hyperbolic, then $\varnothing$ and $\{0\}$ are the only hyperbolic sets of $A$, and the stable and the unstable subspaces at
   the point $0$ are those of the linear map $A$.
1. If $A$ is not hyperbolic, then $\varnothing$ is the only hyperbolic set of $A$.
:::

:::{prf:proof}
The map $A$ is a $C^1$ diffeomorphism, and $DA^n(x)=A^n$ for all $x\in V$ and $n\in\mathbb{Z}$. (1) By
{prf:ref}`thm-hyperbolic-periodic-orbits` the set $\{0\}$ is a hyperbolic set with the subspaces of $A$. If $\Lambda$ is a hyperbolic set of
$A$ and $x\in\Lambda$, then the set $\{A^nx:n\in\mathbb{Z}\}$ is contained in the compact set $\Lambda$, and so it is bounded. Hence $x=0$
by {prf:ref}`thm-hyperbolic-linear-maps`. (2) By {prf:ref}`thm-hyperbolic-linear-maps` there is $v\neq0$ in $V$ for which the set
$\{A^nv:n\in\mathbb{Z}\}$ is bounded. At every point $x\in V$ the tangent vector $v$ has the images $DA^n(x)v=A^nv$. So $x$ does not belong
to a hyperbolic set, by {prf:ref}`cor-tangent-vectors-with-bounded-orbits`.
:::

For a hyperbolic linear map $A$ the stable and the unstable subspace of $A$ form a hyperbolic splitting over the whole space $V$. But the
orbits of the points $x\neq0$ are not bounded, and so they do not lie in compact sets. A torus is compact, and there the same linear algebra
gives diffeomorphisms for which the whole manifold is a hyperbolic set.

:::{prf:theorem} Hyperbolic toral automorphisms are Anosov diffeomorphisms
:label: thm-hyperbolic-toral-automorphisms-are-anosov

Let $d\geq1$, and let $\mathbb{T}^d$ have the smooth structure and the Riemannian metric for which the projection
$\pi\colon\mathbb{R}^d\to\mathbb{T}^d$ is a local isometry for the Euclidean metric of $\mathbb{R}^d$. Let $A\in M_d(\mathbb{Z})$ with
$\det A=1$ or $\det A=-1$, and let $T_A\colon\mathbb{T}^d\to\mathbb{T}^d$, $\pi(x)\mapsto\pi(Ax)$, be the toral automorphism of $A$. The
following conditions are equivalent.

- (a) No eigenvalue of $A$ has absolute value $1$, that is, $T_A$ is a hyperbolic toral automorphism.
- (b) The map $T_A$ is an Anosov diffeomorphism of $\mathbb{T}^d$.
- (c) The map $T_A$ has a hyperbolic set that is not empty.

In this case the stable and the unstable subspaces at the point $\pi(x)$ are the images under $D\pi(x)$ of the stable and the unstable
subspaces of the linear map $x\mapsto Ax$ of $\mathbb{R}^d$.
:::

:::{prf:proof}
By {prf:ref}`prop-properties-of-the-torus`(1) the torus is the quotient of $\mathbb{R}^d$ by the group $\mathbb{Z}^d$ of translations, which
acts by isometries, freely and properly discontinuously ({prf:ref}`ex-riemannian-manifolds`(1)). So the smooth structure and the metric
exist and are unique by {prf:ref}`prop-riemannian-covering-metric`(2). For $x\in\mathbb{R}^d$ and $k\in\mathbb{Z}^d$ we have
$\pi(x+k)=\pi(x)$, and therefore $D\pi(x+k)=D\pi(x)$. So for $u=\pi(x)$ the linear map $J_u=D\pi(x)\colon\mathbb{R}^d\to T_u\mathbb{T}^d$
depends only on $u$, and it is a bijection that preserves the norms. The map $\pi$ is a local diffeomorphism
({prf:ref}`prop-local-isometry-properties`(1)), and $T_A(\pi(x))=\pi(Ax)$ ({prf:ref}`prop-rules-for-toral-endomorphisms`(1)). So $T_A$ is
continuously differentiable, and so is its inverse, which is the toral automorphism of the matrix $A^{-1}$
({prf:ref}`prop-toral-automorphisms`). By the chain rule

$$
DT_A^n(u)\,J_u=J_{T_A^n(u)}\,A^n\qquad(u\in\mathbb{T}^d,\ n\in\mathbb{Z}).
$$

Let (a) hold, and let $S$ and $U$ be the stable and the unstable subspace of the linear map $x\mapsto Ax$. We put $E^s_u=J_uS$ and
$E^u_u=J_uU$. By the displayed equation the conditions of {prf:ref}`def-hyperbolic-splitting` for these spaces are those of
{prf:ref}`thm-hyperbolic-linear-maps`(b) for $S$ and $U$ with the Euclidean norm. So $T_A$ has a hyperbolic splitting over the compact space
$\mathbb{T}^d$, and (b) holds, with the subspaces in the last claim. Since $\mathbb{T}^d$ is not empty, (b) implies (c).

Suppose that (a) does not hold. By {prf:ref}`thm-hyperbolic-linear-maps` there is $v\neq0$ in $\mathbb{R}^d$ for which the set
$\{A^nv:n\in\mathbb{Z}\}$ is bounded. For every $u\in\mathbb{T}^d$ the tangent vector $J_uv$ is not $0$, and the norms
$\|DT_A^n(u)J_uv\|=|A^nv|$ are bounded. By {prf:ref}`cor-tangent-vectors-with-bounded-orbits` no point of the torus belongs to a hyperbolic
set, and (c) does not hold.
:::

If the conditions hold, then by {prf:ref}`prop-subsets-and-unions-of-hyperbolic-sets`(1) every closed set $\Lambda\subseteq\mathbb{T}^d$
with $T_A(\Lambda)=\Lambda$ is a hyperbolic set of $T_A$, for example the closure of the orbit $\{T_A^n(u):n\in\mathbb{Z}\}$ of a point $u$.

For $d=1$ the only matrices are $1$ and $-1$, and the conditions are not satisfied. For $d=2$ and $\det A=1$ they mean that
$|\operatorname{tr}A|\geq3$, and for $d=2$ and $\det A=-1$ that $\operatorname{tr}A\neq0$ (see
{prf:ref}`prop-automorphisms-of-the-two-dimensional-torus`). The growth of the tangent vectors has a counterpart for pairs of points:
hyperbolic toral automorphisms are expansive ({prf:ref}`thm-hyperbolic-toral-automorphisms-are-expansive`). The suspension of a hyperbolic
toral automorphism is an Anosov flow ({prf:ref}`cor-suspensions-of-toral-automorphisms`).

:::{prf:example} The cat map, isometries, and a circle map
:label: ex-hyperbolic-sets

1. Let $A$ be the matrix with the rows $(2,1)$ and $(1,1)$, so that $T_A$ is the cat map ({prf:ref}`def-cat-map`). The matrix has the
   eigenvalue $\frac{3+\sqrt5}2$ with the eigenvector $(1+\sqrt5,2)$ and the eigenvalue $\frac{3-\sqrt5}2$ with the eigenvector
   $(1-\sqrt5,2)$. So $T_A$ is an Anosov diffeomorphism, and at every point the unstable subspace is spanned by the image of the first
   vector and the stable subspace by that of the second one. The product of the eigenvalues is $1$. So the splitting has the constant $1$
   and the rate $\frac{3-\sqrt5}2$.
1. Let $M$ be a smooth manifold of dimension $m\geq1$ with a continuous Riemannian metric, and let $f\colon M\to M$ be a $C^1$
   diffeomorphism with $\|Df(x)v\|=\|v\|$ for all $x\in M$ and $v\in T_xM$. Then the empty set is the only hyperbolic set of $f$, because
   the numbers $\|Df^n(x)v\|=\|v\|$ are bounded for $n\in\mathbb{Z}$. In particular this holds for the identity of $M$, for rotations of
   spheres, and for translations of tori.
1. Let $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, and let $f\colon\mathbb{T}\to\mathbb{T}$ be the map with $f(x+\mathbb{Z})=F(x)+\mathbb{Z}$ for
   $F(x)=x+\frac1{4\pi}\sin(2\pi x)$. Since $F(x+1)=F(x)+1$ and $\frac12\leq F'(x)\leq\frac32$ for $x\in\mathbb{R}$, this is a $C^1$
   diffeomorphism. Its hyperbolic sets are the four subsets of $\{0+\mathbb{Z},\frac12+\mathbb{Z}\}$. Indeed the two points are fixed points
   with $F'(0)=\frac32$ and $F'(\frac12)=\frac12$. So each of them forms a hyperbolic set, and so do both together. At the first point the
   stable subspace is $0$, and at the second one the unstable subspace is $0$. Let $u$ be another point. We may assume that $u=x+\mathbb{Z}$
   with $0<x<\frac12$, because the map $x\mapsto1-x$ commutes with $f$. For $0<t<\frac12$ we have $t<F(t)<\frac12$. So $F^n(x)$ increases to
   $\frac12$ and $F^{-n}(x)$ decreases to $0$ as $n\to\infty$. The derivative of $F^n$ at $x$ is the product of the numbers $F'(F^k(x))$ for
   $0\leq k<n$, which tend to $\frac12$, and the derivative of $F^{-n}$ at $x$ is the product of the numbers $F'(F^{-k}(x))^{-1}$ for
   $1\leq k\leq n$, which tend to $\frac23$. So both derivatives tend to $0$ as $n\to\infty$, all tangent vectors at $u$ have bounded
   orbits, and $u$ does not belong to a hyperbolic set.
:::

% history

In a paper of 1963 on stable manifolds, Smale called a periodic point $p$ of a diffeomorphism $T$ with $T^m(p)=p$ elementary if the
derivative of $T^m$ at $p$ has no eigenvalue of absolute value $1$ (Section 4, p. 105 of {cite}`Smale1963`). In a survey of 1967 Smale used
the word hyperbolic, for linear automorphisms of vector spaces of finite dimension, for fixed points, and for periodic points, and described
the splitting of the vector space by the eigenvalues (Section 1.2, pp. 750–751 of {cite}`Smale1967`).

According to the same survey, Thom had communicated the two-dimensional toral example to Smale, who showed it to Anosov in the Soviet Union
in 1961, and by 1962 Anosov had announced the theorem that the diffeomorphisms of compact manifolds that are now called Anosov
diffeomorphisms are structurally stable (Theorem 3.3, p. 759, and p. 764 of {cite}`Smale1967`). The survey names two notes, of 1962
{cite:p}`Anosov1962` and of 1963 {cite:p}`Anosov1963`, for this theorem and a monograph of 1967 on geodesic flows {cite:p}`Anosov1967` for
the proofs. We have not seen these three works. The survey defines an Anosov diffeomorphism by a continuous splitting of the tangent bundle
that is invariant under the derivative, contracted on one summand, and expanded on the other, where contraction and expansion are given by
inequalities with two constants. It shows that on a compact manifold the choice of the Riemannian metric does not matter, and it calls it
apparent that the diffeomorphisms of the torus given by hyperbolic matrices in $GL(n,\mathbb{Z})$ are Anosov diffeomorphisms (Section 1.3,
pp. 758–760 of {cite}`Smale1967`).

The book of Arnold and Avez of 1968 calls these diffeomorphisms, for maps of class $C^2$ of compact connected manifolds,
$C$-diffeomorphisms, a terminology that it ascribes to Anosov (p. 53 and Definition 13.3, p. 55 of {cite}`ArnoldAvez1968`). The French
edition of the book {cite:p}`ArnoldAvez1967`, which we have not seen, is listed in the bibliography of Smale's survey (p. 813 of
{cite}`Smale1967`). The definition in the edition of 1968 requires that the two subspaces have positive dimensions, but not that they depend
continuously on the point, and the book notes that they are uniquely determined (Remark 13.4, p. 56 of {cite}`ArnoldAvez1968`). Godbillon's
report of November 1968 on the work of Anosov and Smale says that the notion was inspired by the geodesic flow of a Riemannian manifold of
negative curvature (Section 3, p. 28 of {cite}`Godbillon1971`). It calls an automorphism of a vector bundle with a Riemannian metric
hyperbolic if the bundle is the direct sum of two invariant subbundles, one contracted by the automorphism and one contracted by its
inverse, and it states that the two subbundles are then uniquely determined (Definitions 2 and 3, p. 25 of {cite}`Godbillon1971`).

Hyperbolic sets are defined in Smale's survey, which looks for one class of diffeomorphisms that contains its earlier examples. There they
are closed invariant sets over which the tangent bundle has a continuous invariant splitting of this kind, and the first examples are the
hyperbolic fixed points and periodic points, whose finite unions cover the case of a finite set, the Anosov diffeomorphisms, and the
invariant Cantor sets of earlier examples (Section 1.6, pp. 775–776 of {cite}`Smale1967`). A paper of Hirsch, Palis, Pugh, and Shub of 1970
recalls the notion from this survey and from a paper of Hirsch and Pugh {cite:p}`HirschPugh1970`, which we have not seen. In the form that
is recalled there, for diffeomorphisms $f$ of compact manifolds, a hyperbolic set is a compact set $\Lambda$ with $f(\Lambda)=\Lambda$ and a
continuous invariant splitting for which the derivative contracts and expands in one step for some Riemannian metric (p. 121 and Section 2,
p. 123 of {cite}`HirschPalisPughShub1970`).

The inequalities on this page, for the powers of the derivative and for those of its inverse, are among those by which Arnold and Avez
define $C$-diffeomorphisms (Definition 13.3, p. 55 of {cite}`ArnoldAvez1968`), and Godbillon's report has them for Anosov diffeomorphisms
(Definitions 2, 3, and 5, pp. 25 and 28 of {cite}`Godbillon1971`). Shub's lectures of 1978 on diffeomorphisms of compact manifolds have them
for hyperbolic sets (Definition 4.1, p. 25 of {cite}`Shub1978`). For such diffeomorphisms the lectures contain the criteria for fixed points
and for periodic orbits in {prf:ref}`thm-hyperbolic-periodic-orbits` (Examples 4.3 and 4.4, pp. 27–28 of {cite}`Shub1978`), and the
equivalence of (a) and (b) in {prf:ref}`thm-hyperbolic-toral-automorphisms-are-anosov` for matrices of determinant $1$ (Example 4.6, p. 29
of {cite}`Shub1978`).

% formalisation-note

The definitions and most of the results on hyperbolic splittings and hyperbolic sets are formalised in Tau Ceti (by the Tau Ceti
contributors), in the folder `TauCeti/Dynamics/HyperbolicSet`. There a manifold may be modelled on a normed space of any dimension, it need
not be a Hausdorff space, and a hyperbolic splitting is a structure that contains its constant and its rate; it is defined for sets
$\Lambda$ with $f(\Lambda)\subseteq\Lambda$. The file `Basic.lean` has the definitions, subsets, and the identity map, `Uniqueness.lean` has
the characterisation by the growth of tangent vectors, the uniqueness, and the splitting of the inverse, `Inverse.lean` has the powers of
the derivative and of the diffeomorphism, `Union.lean` the finite unions, `Conjugacy.lean` the images under conjugacies, `MetricChange.lean`
the independence of the metric, and `Linear.lean` the fixed point $0$ of linear maps of inner product spaces. The bound of
{prf:ref}`lem-bounded-derivatives-on-compact-sets` is in `TauCeti/Geometry/Manifold/Riemannian/DerivativeBound.lean`. For
{prf:ref}`thm-hyperbolic-linear-maps` the splitting of the space by the eigenvalues is in
`TauCeti/LinearAlgebra/Charpoly/SpectralSplit.lean`, and the growth of the powers and the vectors with bounded orbits are in the files
`SpectralPower.lean` and `BoundedOrbit.lean` of the folder `TauCeti/Analysis/Normed/Operator`; these files do not use hyperbolic splittings.
The cat map, diagonal maps, and rotations of the plane are treated in the folder `TauCeti/Examples/Dynamics/HyperbolicSet`, for sets in the
plane and not for the torus. None of the files named here contains the implication from (c) to (a) in {prf:ref}`thm-hyperbolic-linear-maps`,
the lower bounds for the powers of the derivative as a statement of their own, {prf:ref}`prop-hyperbolic-sets-of-a-power`, the criterion for
periodic orbits, or {prf:ref}`thm-hyperbolic-toral-automorphisms-are-anosov`.
