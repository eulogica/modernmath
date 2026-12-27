(sec-projective-banach-lattices)=
# Projective and semiprojective Banach lattices

Let $J$ be a closed ideal of a Banach lattice $E$, and let $T\colon A\to E/J$ be a lattice
homomorphism. Is there a lattice homomorphism $S\colon A\to E$ such that $T$ is the composition
of $S$ and the quotient map, and how small can its norm be? A Banach lattice $A$ is
$1^+$-projective if there is always a lift $S$ whose norm is arbitrarily close to the norm of
$T$. Free Banach lattices and finite-dimensional Banach lattices have this property. For
$A=\ell^p$ with $1<p<\infty$ there is no constant $\lambda$ such that a lift with
$\|S\|\leq\lambda\|T\|$ always exists. In the definition of semiprojective Banach lattices $E$
is separable, $J$ is the closure of the union of an increasing sequence of closed ideals $I_n$,
and only a lift to one of the quotients $E/I_n$ is required. This definition is modelled on
semiprojective $C^*$-algebras.

We show that the semiprojective Banach lattices are those that have the lifting property of
$1^+$-projective Banach lattices with respect to separable Banach lattices $E$
({prf:ref}`thm-semiprojective-characterisation`). So a separable Banach lattice is
semiprojective if and only if it is $1^+$-projective
({prf:ref}`cor-separable-semiprojective`). It follows that $\ell^1$-sums of arbitrary
families of semiprojective Banach lattices are semiprojective ({prf:ref}`thm-ell-one-sums`),
while the direct sum of $\ell^1$ and $\mathbb{R}$ with the maximum norm is not
({prf:ref}`thm-maximum-sums`).

All vector spaces are real, $\mathbb{N}=\{1,2,\dots\}$, and $e_\gamma$ is the element of
$c_0(\Gamma)$ or $\ell^p(\Gamma)$ with the coordinate $1$ at $\gamma$ and $0$ elsewhere. Lattice
homomorphisms between Banach lattices are bounded ({prf:ref}`prop-positive-operators`). A
*contraction* is a linear map of norm at most $1$.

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

Let $\lambda>1$. A Banach lattice $A$ is *$\lambda$-projective* if for every lattice
quotient map $q\colon E\to F$ and every lattice homomorphism $T\colon A\to F$ there is a lattice
homomorphism $S\colon A\to E$ with $qS=T$ and $\|S\|\leq\lambda\|T\|$. A lattice homomorphism
$S\colon A\to E$ with $qS=T$ is called a *lift* of $T$ along $q$. The Banach lattice $A$ is
*$\lambda$-projective for separable Banach lattices* if this holds whenever $E$ is
separable. It is *$1^+$-projective* if it is $\lambda$-projective for every $\lambda>1$,
and *$\infty$-projective* if it is $\lambda$-projective for some $\lambda>1$. The terms
*$1^+$-projective for separable Banach lattices* and *$\infty$-projective for
separable Banach lattices* are defined in the same way. Elsewhere the $1^+$-projective Banach lattices are also called
projective.
:::

For example, $\mathbb{R}$ is $1^+$-projective. If $T\colon\mathbb{R}\to F$ is a lattice
homomorphism and $\lambda>1$, then $u=T1\geq0$, there is an $x\in E$ with $qx=u$ and
$\|x\|\leq\lambda\|u\|$, and $S1=x^+$ defines a lift. One cannot take $\lambda=1$ here, because
the infimum that defines the norm of a quotient $E/J$ need not be attained. All
finite-dimensional Banach lattices are $1^+$-projective.

:::{prf:lemma}
:label: lem-separable-quotient

1. Let $q\colon E\to F$ be a contractive lattice homomorphism between Banach lattices such
   that the image of the open unit ball of $E$ is dense in the open unit ball of $F$. Then $q$ is a
   lattice quotient map.
2. Let $q\colon E\to F$ be a lattice quotient map and $F_0$ a separable closed vector
   sublattice of $F$. There is a separable closed vector sublattice $E_0$ of $E$ such that $q$
   restricts to a lattice quotient map of $E_0$ onto $F_0$.
3. Let $\lambda>1$. A separable Banach lattice is $\lambda$-projective if and only if it is
   $\lambda$-projective for separable Banach lattices.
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

Let $A$ and $P$ be Banach lattices, let $i\colon A\to P$ and $r\colon P\to A$ be lattice
homomorphisms with $ri=\mathrm{id}_A$, and let $\lambda>1$. If $P$ is $\lambda$-projective, then
for every lattice quotient map $q\colon E\to F$ and every lattice homomorphism $T\colon A\to F$
there is a lattice homomorphism $S\colon A\to E$ with $qS=T$ and
$\|S\|\leq\lambda\|i\|\,\|r\|\,\|T\|$. If $P$ is $\lambda$-projective for separable Banach
lattices, the same is true whenever $E$ is separable.
:::

:::{prf:proof}
Let $S'\colon P\to E$ be a lift of $Tr$ with $\|S'\|\leq\lambda\|Tr\|$ and $S=S'i$.
:::

In particular, if $A$ is $\infty$-projective, then so is $A$ with any equivalent lattice norm.
This is not true for $1^+$-projective Banach lattices ({prf:ref}`cor-ell-one-maximum-sum`).

:::{prf:proposition} Projectivity of free Banach lattices
:label: prop-free-projective

1. The free Banach lattice $\mathrm{FBL}^{(1)}[\ell^1(\Gamma)]$ is $1^+$-projective for every
   non-empty set $\Gamma$.
2. Let $A$ be a Banach lattice and $\Gamma$ a dense subset of its closed unit ball. There is
   a lattice quotient map of $\mathrm{FBL}^{(1)}[\ell^1(\Gamma)]$ onto $A$.
3. If $A$ is an $\infty$-projective Banach lattice, then the lattice homomorphisms
   $A\to\mathbb{R}$ separate the points of $A$.
:::

:::{prf:proof}
Let $L=\mathrm{FBL}^{(1)}[\ell^1(\Gamma)]$ and let $j\colon\ell^1(\Gamma)\to L$ be the canonical
map. By {prf:ref}`lem-free-lattice-extension`, for every bounded linear map $v$ of
$\ell^1(\Gamma)$ into a Banach lattice there is a unique lattice homomorphism $\widehat{v}$ on
$L$ with $\widehat{v}j=v$, and $\|\widehat{v}\|=\|v\|$.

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

The free Banach lattice over a set $\Gamma$ is
$\mathrm{FBL}^{(1)}[\ell^1(\Gamma)]$, since the maps of $\Gamma$ into the closed unit ball of a
Banach lattice correspond to the contractions on $\ell^1(\Gamma)$.

:::{prf:definition}
:label: def-absolute-neighbourhood-retract

A compact Hausdorff space $K$ is an *absolute neighbourhood retract* if for every compact
Hausdorff space $L$ that contains $K$ as a subspace there are an open set $U\subseteq L$ with
$K\subseteq U$ and a continuous map $r\colon U\to K$ with $r(t)=t$ for all $t\in K$.
:::

:::{prf:theorem} Projective lattices of continuous functions
:label: thm-projective-continuous-functions

For a non-empty compact Hausdorff space $K$ the following are equivalent.

1. $C(K)$ is $1^+$-projective.
2. $C(K)$ is $\infty$-projective.
3. $K$ is an absolute neighbourhood retract.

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

If $K$ is metrisable, then we can take $P=[0,1]^{\mathbb{N}}$ in this proof. So a compact
metrisable space is an absolute neighbourhood retract if it is homeomorphic to a subspace $K$ of
$[0,1]^{\mathbb{N}}$ for which there are an open set $W\supseteq K$ of $[0,1]^{\mathbb{N}}$ and
a continuous map $r\colon W\to K$ with $r(t)=t$ for $t\in K$.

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

Let $\lambda>1$, and let $A$ be a Banach lattice that is $\lambda$-projective for separable
Banach lattices. Let $T\colon A\to c_0$ be a lattice homomorphism, and let $x_1,x_2,\dots$ be
pairwise disjoint elements of $A_+$ such that the $n$-th coordinate of $Tx_n$ is at least $1$
for every $n$. Then there are $n_1<n_2<\cdots$ with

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

(sec-semiprojective-lattices)=
## Semiprojective Banach lattices

:::{prf:definition} Semiprojective, $\ell$-open, and $\ell$-closed Banach lattices
:label: def-semiprojective-banach-lattice

Let $A$ be a Banach lattice.

1. $A$ is *semiprojective* if the following holds. Let $B$ be a separable Banach
   lattice, $I_1\subseteq I_2\subseteq\cdots$ closed ideals of $B$, $I$ the closure of
   $\bigcup_nI_n$, and $\pi_n\colon B/I_n\to B/I$ the canonical map. For every contractive lattice
   homomorphism $T\colon A\to B/I$ there is an $n\in\mathbb{N}$ such that for every $\varepsilon>0$
   there is a lattice homomorphism $S\colon A\to B/I_n$ with $\pi_nS=T$ and
   $\|S\|\leq1+\varepsilon$.
2. Let $q\colon E\to F$ be a lattice quotient map. A contractive lattice homomorphism
   $T\colon A\to F$ is *$1^+$-liftable* along $q$ if for every $\varepsilon>0$ there is a
   lattice homomorphism $S\colon A\to E$ with $qS=T$ and $\|S\|\leq1+\varepsilon$. The Banach
   lattice $A$ is *$\ell$-open* if for every lattice quotient map $q\colon E\to F$ with $E$
   separable the set of the $1^+$-liftable maps is open in the set of all contractive lattice
   homomorphisms $A\to F$, with the topology of pointwise convergence in the norm of $F$. It is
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
2. $A$ is $1^+$-projective for separable Banach lattices.
3. $A$ is $\ell$-open.
4. Let $B$, $I_n$, $I$, and $\pi_n$ be as in
   {prf:ref}`def-semiprojective-banach-lattice`(1). For every contractive lattice
   homomorphism $T\colon A\to B/I$ and every $\varepsilon>0$ there are an $n\in\mathbb{N}$ and a
   lattice homomorphism $S\colon A\to B/I_n$ with $\pi_nS=T$ and $\|S\|\leq1+\varepsilon$.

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

Let $J$ be a closed ideal of a separable Banach lattice $E$. There are lattice homomorphisms
$M_n\colon E\to E$, $n\in\mathbb{N}$, such that $|M_nx|\leq|x|$ and $x-M_nx\in J$ for all
$x\in E$, and $\|M_nx\|\to0$ for all $x\in J$.
:::

:::{prf:proof}
Suppose that $E\neq\{0\}$. By {prf:ref}`prop-principal-ideals`(4) there are $e\in E_+$
and $j\in J_+$ such that $E_e$ is dense in $E$ and $J_j$ is dense in $J$. Let $v=e+j$. Then
$E_v$ is dense in $E$. Identify $E_v$ with a space $C(K)$ such that $v$ is the constant function
$1$. Then $0\leq j\leq1$. Let $w_n=(1-nj)^+\in C(K)$, and let $M_n=M_{w_n}$ be the map of
{prf:ref}`lem-lattice-multipliers`.

If $|x|\leq dv$ with $d\geq0$, then $|x-M_nx|\leq d(1-w_n)\leq dnj$, so $x-M_nx\in J$. Since
$E_v$ is dense and $J$ is closed, $x-M_nx\in J$ for all $x\in E$. For real $t\geq0$ we have
$t(1-nt)^+\leq\frac1{4n}$, so $0\leq M_nj\leq\frac1{4n}v$. Hence $\|M_nx\|\to0$ for all
$x\in J_j$, and for all $x\in J$, because the maps $M_n$ are contractions.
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

1. Let $K$ be a non-empty compact metrisable space. Then $C(K)$ is semiprojective if and only
   if $K$ is an absolute neighbourhood retract.
2. Let $\Gamma$ be an infinite set and $1<p<\infty$. Then $c_0(\Gamma)$ and $\ell^p(\Gamma)$
   are not semiprojective.
3. If $A$ is a separable semiprojective Banach lattice, then the lattice homomorphisms
   $A\to\mathbb{R}$ separate the points of $A$. So $L^p([0,1])$ is not semiprojective for
   $1\leq p<\infty$.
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

:::{prf:theorem}
:label: thm-ell-one-sums

Let $(A_\gamma)_{\gamma\in\Gamma}$ be a non-empty family of Banach lattices and
$A=(\bigoplus_{\gamma\in\Gamma}A_\gamma)_{\ell^1}$.

1.  If $\Gamma$ is countable, every $A_\gamma$ is $1^+$-projective and
   every cone $(A_\gamma)_+$ has a quasi-interior point, then $A$ is $1^+$-projective.
2.  $A$ is semiprojective if and only if every $A_\gamma$ is semiprojective.
:::

:::{prf:proof}
Let $q\colon E\to F$ be a lattice quotient map, $T\colon A\to F$ a lattice homomorphism, and
$\lambda>1$. For (2) we suppose that $E$ is separable and that every $A_\gamma$ is
semiprojective. Let $T_\gamma$ be the restriction of $T$ to $A_\gamma$, where $A_\gamma$ is
regarded as a closed ideal of $A$. Elements of different summands are disjoint in $A$, so their
images are disjoint in $F$. We claim that the set $\Gamma_0$ of the $\gamma$ with
$T_\gamma\neq0$ is countable. This is clear in (1). In (2), choose for $\gamma\in\Gamma_0$ an
$x_\gamma\in(A_\gamma)_+$ with $\|Tx_\gamma\|=1$. For $\gamma\neq\delta$ we have
$|Tx_\gamma-Tx_\delta|=Tx_\gamma+Tx_\delta\geq Tx_\gamma$, so $\|Tx_\gamma-Tx_\delta\|\geq1$.
Since $F$ is separable, $\Gamma_0$ is countable.

For $\gamma\in\Gamma_0$ there is a lattice homomorphism $S_\gamma\colon A_\gamma\to E$ with
$qS_\gamma=T_\gamma$ and $\|S_\gamma\|\leq\lambda\|T\|$. In (2) this follows from
{prf:ref}`thm-semiprojective-characterisation`. Let $R_\gamma$ be the lattice homomorphisms
that {prf:ref}`lem-disjoint-ranges` gives for the maps $S_\gamma$ (if $\Gamma_0$ is finite, we
add maps on the lattice $\{0\}$), and let $R_\gamma=0$ for $\gamma\notin\Gamma_0$. Then
$Ra=\sum_\gamma R_\gamma a_\gamma$ defines a linear map $R\colon A\to E$ with
$\|R\|\leq\lambda\|T\|$ and $qR=T$. If $a$ has only finitely many nonzero coordinates, then
$|Ra|=\sum_\gamma|R_\gamma a_\gamma|=R|a|$ ({prf:ref}`prop-vector-lattice-rules`(5)). By
continuity this is true for all $a\in A$, so $R$ is a lattice homomorphism. This proves (1) and,
by {prf:ref}`thm-semiprojective-characterisation`, that $A$ is semiprojective in (2).

Conversely, suppose that $A$ is semiprojective. The inclusion $A_\gamma\to A$ and the projection
$A\to A_\gamma$ are contractive lattice homomorphisms, and their composition is the identity map
of $A_\gamma$. So $A_\gamma$ is semiprojective by {prf:ref}`lem-projective-retract` and
{prf:ref}`thm-semiprojective-characterisation`.
:::

The quasi-interior points cannot be omitted in (1). If $\Gamma$ is uncountable, then
$\mathbb{R}\oplus_1\mathrm{FBL}^{(1)}[\ell^1(\Gamma)]$ is not $1^+$-projective, but it is
semiprojective by (2) and {prf:ref}`prop-free-projective`(1).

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

Let $A$ and $A'$ be Banach lattices. Suppose that there are a nonzero lattice homomorphism
$\varphi\colon A\to\mathbb{R}$, a contractive lattice homomorphism $\varrho\colon A'\to c_0$, and
elements $x_1,x_2,\dots\in A'_+$ with $\|x_k\|\leq1$ such that the $k$-th coordinate of
$\varrho x_k$ is $1$ for every $k$. Then $A\oplus_\infty A'$ is not $\lambda$-projective for
separable Banach lattices if $1<\lambda<2$. It is neither semiprojective nor $\ell$-closed. More
precisely, there are $B$, $I_n$, $I$, and $\pi_n$ as in
{prf:ref}`def-semiprojective-banach-lattice`(1) and a contractive lattice homomorphism
$T\colon A\oplus_\infty A'\to B/I$ such that $\|S\|\geq2$ for every $n$ and every positive
linear map $S\colon A\oplus_\infty A'\to B/I_n$ with $\pi_nS=T$.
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

So $A\oplus_\infty A'$ is not semiprojective. Let $S\colon A\oplus_\infty A'\to B$ be a positive
linear map with $qS=T$. Its composition with the quotient map $B\to B/I_1$ is a positive linear
map whose composition with $\pi_1$ is $T$. Hence $\|S\|\geq2$, and $A\oplus_\infty A'$ is not
$\lambda$-projective for separable Banach lattices if $1<\lambda<2$.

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

If $1<\lambda\leq2$, then every $\lambda$-projective Banach lattice is $2$-projective. So it
remains to show that $\ell^1\oplus_\infty\mathbb{R}$ is not $2$-projective. Let $B'$ be the
vector lattice $c\times c_0$ with the norm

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

:::{prf:corollary} Extensions of projective Banach lattices
:label: cor-semiprojective-extensions

There are a Banach lattice $X$ that is not semiprojective and a closed ideal $J$ of $X$ with the
following properties.

1. $J$ and $X/J$ are $1^+$-projective, and $J_+$ and $(X/J)_+$ have quasi-interior points.
2. There is a contractive lattice homomorphism $X/J\to X$ whose composition with the quotient
   map $X\to X/J$ is the identity.
3. $X$ is isometrically lattice isomorphic to $J\oplus_\infty(X/J)$.
:::

:::{prf:proof}
Let $X=\ell^1\oplus_\infty\mathbb{R}$ and $J=\ell^1\times\{0\}$. Then $J$ is isometrically
lattice isomorphic to $\ell^1$ and $X/J$ to $\mathbb{R}$, and these are $1^+$-projective. They
are separable, so their positive cones have quasi-interior points
({prf:ref}`prop-principal-ideals`(4)). The map $a\mapsto(0,a)$ has the property in (2).
:::

By {prf:ref}`cor-semiprojective-extensions`, $X$ need not be semiprojective if $J$ and $X/J$ are
semiprojective, and $A\oplus_\infty A'$ need not be $1^+$-projective if $A$ and $A'$ are
$1^+$-projective and $A_+$ and $A'_+$ have quasi-interior points. By
{prf:ref}`cor-ell-one-maximum-sum` there is a $1^+$-projective Banach lattice with an equivalent
lattice norm for which it is $\infty$-projective and not $1^+$-projective. The corollary does
not decide whether every $\infty$-projective Banach lattice is lattice isomorphic to a
$1^+$-projective one.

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

De Pagter and Wickstead introduced projective Banach lattices, here called $1^+$-projective, in
a paper of 2015 (Definition 10.1 of {cite}`DePagterWickstead2015`). They proved the property for
free Banach lattices and for finite-dimensional Banach lattices (Propositions 6.8 and 10.2,
Corollaries 10.4 and 10.7, Theorem 11.1 of {cite}`DePagterWickstead2015`) and part (1) of
{prf:ref}`thm-ell-one-sums` (Theorem 11.11 and Example 11.12 of {cite}`DePagterWickstead2015`),
and showed that $K$ is an absolute neighbourhood retract if $C(K)$ is $1^+$-projective
(Proposition 11.7 of {cite}`DePagterWickstead2015`). Absolute neighbourhood retracts had been
defined by Borsuk for compact metric spaces in 1932 ({cite}`Borsuk1932`; p. 241 of {cite}`Mardesic1999`). Avilés,
Martínez-Cervantes, and Rodríguez Abellán proved the converse in 2020 (Theorem 1.4 of
{cite}`AvilesMartinezCervantesRodriguezAbellan2020`); the constant $\lambda$ in the definition
is also from their paper (Definition 1.1 of
{cite}`AvilesMartinezCervantesRodriguezAbellan2020`). They also proved a theorem on bounded
sequences $(x_n)$ with $Tx_n=e_n$ that need not be disjoint, from which it follows that $\ell^p$
is not $\infty$-projective for $1<p<\infty$ (Theorem 1.2 of
{cite}`AvilesMartinezCervantesRodriguezAbellan2020`); {prf:ref}`prop-ell-one-subsequence` is a
version for disjoint sequences with a direct proof. In connection with
{prf:ref}`ex-sublattices-not-projective`, de Pagter and Wickstead illustrate the statement on
sublattices by the space $c$ and the map into $C([0,1])$ that is discussed there (p. 140 of
{cite}`DePagterWickstead2015`).

Semiprojectivity comes from the theory of $C^*$-algebras, where Effros and Kaminker
{cite:p}`EffrosKaminker1986` and Blackadar {cite:p}`Blackadar1985` used notions of this name to
extend shape theory from spaces to $C^*$-algebras. Sørensen and Thiel characterised the compact
metrisable spaces $K$ for which the $C^*$-algebra of continuous functions is semiprojective
{cite:p}`SorensenThiel2012`. The $\ell$-open and $\ell$-closed $C^*$-algebras were defined by
Blackadar in 2016 {cite:p}`Blackadar2016`; Oyetunbi and Tikuisis proved the conjectures of
Blackadar that $\ell$-open $C^*$-algebras are $\ell$-closed and that for commutative unital
$C^*$-algebras $\ell$-openness is the same as semiprojectivity (Corollary 3.12 and Theorem 5.3
of {cite}`OyetunbiTikuisis2026`). Kania and Niwiński introduced semiprojective, $\ell$-open, and
$\ell$-closed Banach lattices in a preprint of 2026 (Definitions 2.1 and 7.1 of
{cite}`KaniaNiwinski2026`), with the examples of {prf:ref}`cor-semiprojective-examples`. The
definition for separable Banach lattices in which $n$ may depend on $\varepsilon$ is in the
first version of a preprint of Niwiński (Definition 6.2 of {cite}`Niwinski2026`); Lupini
compares it with the other one (Remark 3.2 of {cite}`LupiniSemiprojectivity2026`).

The first version of the preprint of Kania and Niwiński asked whether semiprojective Banach
lattices are the same as $\ell$-open ones (Question 5.1), whether separable semiprojective
Banach lattices are $1^+$-projective (Question 5.2, and Question 8.1 in the second version),
whether semiprojectivity passes to finite sums with the $\ell^1$-norm or the maximum norm
(Question 5.14), and whether $X$ is semiprojective if $J$ and $X/J$ are (Question 5.18); the
second version asks about countable $\ell^1$-sums (Question 8.2 of {cite}`KaniaNiwinski2026`). A
preprint of Lupini of 2026, posted on Zenodo, answers these questions
{cite:p}`LupiniSemiprojectivity2026`. {prf:ref}`thm-semiprojective-characterisation`,
{prf:ref}`cor-separable-semiprojective`, and part (2) of {prf:ref}`thm-ell-one-sums` are from it,
and so are {prf:ref}`prop-quotient-tower` and, for separable $E$,
{prf:ref}`lem-disjoint-ranges`, whose proof is close to that of Theorem 11.11 of
{cite}`DePagterWickstead2015`; for {prf:ref}`lem-lattice-multipliers` see Kalton and Saab (Lemma
2.2 of {cite}`KaltonSaab1985`). The second version of the preprint of Kania and Niwiński
contains the equivalence of (2) and (3) in {prf:ref}`thm-semiprojective-characterisation`
(Theorem 7.2 of {cite}`KaniaNiwinski2026`), the result on $\ell^1$-sums for finite families and
for summands that are $1^+$-projective for separable Banach lattices (Theorems 4.4 and 4.5 of
{cite}`KaniaNiwinski2026`), and the statement that $A\oplus_\infty A'$ in
{prf:ref}`thm-maximum-sums` is not semiprojective (Theorem 6.9 of {cite}`KaniaNiwinski2026`),
which the preprint of Lupini has for $\ell^1\oplus_\infty\mathbb{R}$ (Theorem 5.2, Proposition
5.4, and Corollary 5.5 of {cite}`LupiniSemiprojectivity2026`). In place of the construction of
{prf:ref}`prop-quotient-tower` it uses continuous functions $[0,1]\to E$ (Proposition 3.3 of
{cite}`KaniaNiwinski2026`). None of these preprints has been refereed.

{prf:ref}`cor-semiprojective-extensions` answers a question of Buskes on sums with the maximum
norm (Question 12.13 of {cite}`DePagterWickstead2015`), and {prf:ref}`cor-ell-one-maximum-sum`
gives an example that Avilés, Martínez-Cervantes, and Rodríguez Abellán had asked for Section 4,
Problem 1 of {cite}`AvilesMartinezCervantesRodriguezAbellan2020`. The preprint of Lupini leaves
the case $\lambda=2$ of the corollary open. The question whether every $\infty$-projective
Banach lattice is lattice isomorphic to a $1^+$-projective one is due to de Pagter and Wickstead
(Question 12.21 of {cite}`DePagterWickstead2015`).
