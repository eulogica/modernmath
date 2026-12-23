(sec-weak-topologies)=
# Weak and weak\* topologies

The closed unit ball of an infinite-dimensional normed space is not compact
({prf:ref}`thm-riesz-compact-ball`). Weak topologies are the remedy: they have fewer open sets
and so more compact sets, and the unit ball of a dual space is compact for the weak\* topology.
This section collects their basic properties; reflexivity and separability are taken up in
[](#sec-reflexivity) and [](#sec-separability). The weak-star derived sets, the transfinite
iterates of the weak-star sequential closure, are the subject of[](#sec-wsd-derived-sets).

:::{prf:definition} Weak topology
:label: def-weak-topology

The *weak topology* $\sigma(X,X^*)$ of a normed space $X$ is the coarsest
topology on $X$ for which every $f\in X^*$ is continuous. A neighbourhood base
of $x_0$ consists of the sets $\{x:|f_i(x-x_0)|<\varepsilon,\ i=1,\dots,k\}$
with $f_1,\dots,f_k\in X^*$ and $\varepsilon>0$. A sequence $(x_n)$ converges weakly
to $x$, written $x_n\rightharpoonup x$, if and only if $f(x_n)\to f(x)$ for every
$f\in X^*$.
:::

:::{prf:definition} Weak* topology
:label: def-weak-star-topology

The *weak\* topology* $\sigma(X^*,X)$ on the dual $X^*$ of a normed space
$X$ is the coarsest topology for which the evaluations $f\mapsto f(x)$, $x\in
X$, are continuous; a net $(f_\lambda)$ converges weak\* to $f$ if and only if
$f_\lambda(x)\to f(x)$ for every $x\in X$. Since $X\subseteq X^{**}$, it is coarser than the
weak topology $\sigma(X^*,X^{**})$, and strictly so unless $X$ is reflexive.
:::

:::{prf:proposition}
:label: prop-weak-convergence

Let $X$ be a Banach space. The weak topology of $X$ and the weak\* topology of
$X^*$ are Hausdorff. If $x_n\rightharpoonup x$ in $X$, then $(x_n)$ is
bounded and $\|x\|\leq\liminf_n\|x_n\|$; if moreover $f_n\to f$ in norm in
$X^*$, then $f_n(x_n)\to f(x)$. Likewise, a weak\* convergent sequence
$f_n\to f$ in $X^*$ is bounded and $\|f\|\leq\liminf_n\|f_n\|$. In general one
cannot conclude that $f_n(x_n)\to f(x)$ when both sequences converge only
weakly.
:::

:::{prf:proof}
Boundedness follows from {prf:ref}`cor-weakly-bounded`. Passing to the limit
in $|f(x_n)|\leq\|f\|\,\|x_n\|$ and taking the supremum over $\|f\|\leq1$
gives $\|x\|\leq\liminf\|x_n\|$ by {prf:ref}`cor-norming-functionals`, and
$|f_n(x_n)-f(x)|\leq\|f_n-f\|\,\|x_n\|+|f(x_n-x)|$.
:::

:::{prf:proposition}
:label: prop-weak-infinite-dimension

On a finite-dimensional space the weak and norm topologies coincide. If $X$ is
infinite-dimensional, every weak neighbourhood of a point contains a line
through it; the weak closure of the unit sphere is the closed unit ball, the open
unit ball is not weakly open, and the weak topology is not metrizable.
:::

:::{prf:proposition} Weakly continuous functionals
:label: prop-weak-continuous-functionals

The linear functionals on a normed space $X$ that are continuous for
$\sigma(X,X^*)$ are exactly the elements of $X^*$. The linear functionals on
$X^*$ that are continuous for $\sigma(X^*,X)$ are exactly the evaluations at
points of $X$; consequently a weak\* closed hyperplane in $X^*$ has the form
$\{f:f(x_0)=\alpha\}$ with $x_0\in X$.
:::

:::{prf:theorem} Mazur's theorem
:label: thm-mazur

A convex subset of a normed space is weakly closed if and only if it is norm
closed. Consequently, if $x_n\rightharpoonup x$, then some sequence of convex
combinations of the $x_n$ converges to $x$ in norm, and every norm-closed ball
of $X^*$ is weak\* closed.
:::

:::{prf:proof}
If $C$ is norm closed and convex and $x_0\notin C$, the second geometric form of
the Hahn–Banach theorem ({prf:ref}`thm-separation`) gives $f\in X^*$ and
$\alpha$ with $\operatorname{Re}f(x_0)<\alpha<\operatorname{Re}f(y)$ for all
$y\in C$; so $\{x:\operatorname{Re}f(x)<\alpha\}$ is a weak neighbourhood of
$x_0$ disjoint from $C$. For the
second statement apply this to the norm closure of the convex hull of
$\{x_n\}$. A closed ball of $X^*$ is an
intersection of the weak\* closed sets $\{f:|f(x)|\leq r\}$, $\|x\|\leq1$.
:::

:::{prf:proposition} Continuity of operators
:label: prop-weak-continuity-operators

Let $X$ and $Y$ be Banach spaces. A linear map $T\colon X\to Y$ is bounded if and
only if it is continuous for the weak topologies. The adjoint of $T\in B(X,Y)$ is
continuous for the weak\* topologies, and conversely every linear map $Y^*\to
X^*$ that is continuous for the weak\* topologies is the adjoint of some
$T\in B(X,Y)$.
:::

:::{prf:theorem} Banach–Alaoglu theorem
:label: thm-banach-alaoglu

The closed unit ball of the dual of a Banach space is weak\* compact.
:::

:::{prf:proof}
Let $D=\prod_{x\in X}\{z\in\mathbb{F}:|z|\leq\|x\|\}$, which is compact by
Tychonoff's theorem. The map $f\mapsto(f(x))_{x\in X}$ is a homeomorphism of
the unit ball of $X^*$ with its weak\* topology onto its image in $D$, and the
image, the set of linear elements of $D$, is closed.
:::

:::{prf:theorem} Goldstine's theorem
:label: thm-goldstine

For a Banach space $X$, the image of the closed unit ball of $X$ in $X^{**}$ is
weak\* dense in the closed unit ball of $X^{**}$; in particular $X$ is weak\*
dense in $X^{**}$.
:::

:::{prf:proof}
Let $A$ be the weak\* closure of the unit ball of $X$ in $X^{**}$; it is convex
and contained in the unit ball of $X^{**}$, which is weak\* closed by
{prf:ref}`thm-mazur`. If $\Phi$ is in that ball but not in $A$, separation
in the locally convex space $(X^{**},\sigma(X^{**},X^*))$
({prf:ref}`thm-separation`), whose continuous functionals are given by $X^*$
({prf:ref}`prop-weak-continuous-functionals`), yields $f\in X^*$ with
$\|f\|=\sup_{a\in A}\operatorname{Re}a(f)<\operatorname{Re}\Phi(f)\leq\|f\|$,
which is absurd.
:::

:::{prf:theorem} Krein–Šmulian theorem
:label: thm-krein-smulian

Let $X$ be a Banach space and $K\subseteq X^*$ convex. Then $K$ is weak\* closed
if and only if $K\cap rB_{X^*}$ is weak\* closed for every $r>0$. In particular a
subspace of $X^*$ is weak\* closed if and only if its intersection with the
closed unit ball is weak\* closed, and an element of $X^{**}$ belongs to $X$ if
and only if it is weak\* continuous on the unit ball of $X^*$. If $X$ is separable, a convex subset of $X^*$
is weak\* closed as soon as it is weak\* sequentially closed.
:::

:::{prf:proposition} Weak* closed subspaces
:label: prop-weak-star-closed-subspaces

Let $X$ be a Banach space and $Z\subseteq X^*$. The annihilator $Y^\perp$ of
any $Y\subseteq X$ is weak\* closed, and $(Z_\perp)^\perp$ is the weak\* closed
linear span of $Z$. Consequently every weak\* closed subspace $N$ of $X^*$ is
isometrically isomorphic to the dual of $X/N_\perp$, through
{prf:ref}`prop-subspace-quotient-duals`.
:::

(sec-wsd-derived-sets)=
## Weak-star derived sets

The weak-star closure of a subset of a dual Banach space is in general not reached by taking
limits of weak-star convergent sequences once, because the set of such limits need not be
weak-star sequentially closed. The transfinite iterates of the operation, the *weak-star derived
sets*, measure how far a subspace of a dual space is from being weak-star closed. In the dual of
a separable nonquasireflexive Banach space every countable successor order occurs for total
subspaces; these subspaces are the input of the Borel classification of operator ranges
([](#sec-operator-ranges)). The results of this subsection show that a first derived set need
not be norm closed, characterise the adjoint ranges, and construct subspaces with proper
norm-dense derived sets at every countable limit order. They also give convex sets of every
countable limit order.

:::{prf:definition} Weak-star derived sets
:label: def-wsd-derived-sets

Let $V$ be a Banach space, not necessarily separable, with closed dual unit ball
$B_{V^*}$, and let $A\subseteq V^*$. The *weak-star derived sets* of $A$ are

$$
 A_{(0)}=A,\qquad
 A_{(\gamma+1)}=\bigcup_{m\ge1}
       \overline{A_{(\gamma)}\cap mB_{V^*}}^{\,\text{weak}^*},\qquad
 A_{(\lambda)}=\bigcup_{\gamma<\lambda}A_{(\gamma)}
$$

for ordinals $\gamma$ and nonzero limit ordinals $\lambda$. The *derived order*
of a convex set $A$ is the least $\gamma$ with $A_{(\gamma)}=\overline A^{\,\text{weak}^*}$.
On a separable predual $A_{(1)}$ is the set of weak-star limits of sequences in $A$,
because bounded subsets of $V^*$ are weak-star metrizable and weak-star convergent
sequences are bounded by the uniform boundedness principle; thus the derived sets
are the iterated weak-star sequential closures. A Banach space $V$ is
*quasireflexive* if $V^{**}/V$ is finite-dimensional.
:::

(sec-wsd-sequential-closures-need-not-be-norm-closed)=
### Sequential closures need not be norm closed

Each bounded piece $\overline{M\cap kB_{X^*}}^{\,w^*}$ of the first derived set of a
subspace $M$ is weak-star compact, hence norm closed, but their union need not be.
The next example exhibits this together with totality, second derived set equal
to the whole dual, and persistence after taking the norm closure.
Recall that a sequence $(g_j)$ in $\ell^\infty=(\ell^1)^*$ is weak-star
convergent if and only if it is bounded and converges coordinatewise: the
finitely supported vectors are dense in $\ell^1$, so a bounded coordinatewise
convergent sequence converges weak-star, and a weak-star convergent sequence
is bounded by the uniform boundedness principle and converges at every
$e_m\in\ell^1$.  We write $e_m$ for the unit vectors of both $\ell^1$ and
$\ell^\infty$, and $\mathbf 1_S$ for the indicator function of $S\subseteq\mathbb N$.

:::{prf:proposition} Derived sets that are not norm closed
:label: prop-wsd-not-closed

There is a total linear subspace $M\subseteq\ell^\infty=(\ell^1)^*$ such
that $M_{(1)}$ is not norm closed while $M_{(2)}=\ell^\infty$.  The same
holds for the norm closure $\overline M$ of $M$ in place of $M$.
:::

:::{prf:proof}
Partition $\mathbb N$ into distinct points $p_1,p_2,\dots$ and pairwise disjoint
infinite sets $B_1,B_2,\dots$, so that $\mathbb N$ is the disjoint union of
$\{p_n:n\ge1\}$ and of the $B_n$, and enumerate each $B_n$ increasingly as
$B_n=\{b_{n,1}<b_{n,2}<\cdots\}$.  For $n,k\ge1$ put

$$
 v_{n,k}=\frac1n\,e_{p_n}+n\cdot\mathbf 1_{\{b_{n,m}:m\ge k\}}\in\ell^\infty,
 \qquad
 M=\operatorname{span}\{v_{n,k}:n,k\ge1\}.
$$

*Step 1: $M_{(2)}=\ell^\infty$ and $M$ is total.*  Fix $n$.  We have
$\|v_{n,k}\|_\infty=n$ for all $k$, and $v_{n,k}\to\frac1ne_{p_n}$
coordinatewise as $k\to\infty$: the coordinate $p_n$ is constantly
$\frac1n$, the coordinate $b_{n,m}$ equals $n$ for $k\le m$ and $0$ for
$k>m$, and all other coordinates vanish.  Hence
$h_n:=\frac1ne_{p_n}\in M_{(1)}$, and so $e_{p_n}\in M_{(1)}$.  Moreover
$v_{n,k}-v_{n,k+1}=n\,e_{b_{n,k}}\in M$, so $e_{b_{n,k}}\in M\subseteq M_{(1)}$
for all $n,k$.  Since $M_{(1)}$ is a linear subspace, it contains every
finitely supported vector.  Every $g\in\ell^\infty$ is the coordinatewise
limit of the bounded sequence of its truncations
$g\cdot\mathbf 1_{\{1,\dots,j\}}$, $j\ge1$, which are finitely supported;
hence $M_{(2)}=(M_{(1)})_{(1)}=\ell^\infty$.  If $x\in\ell^1$ is annihilated
by $M$, then it is annihilated by every weak-star limit of a sequence in $M$,
i.e. by $M_{(1)}$, and in particular $x_m=e_m(x)=0$ for every $m$; so $M$
is total.

*Step 2: a uniform estimate on $\overline M$.*  Let
$g=\sum_{(n,k)\in F}c_{n,k}v_{n,k}\in M$ with $F$ finite, and let
$C=\|g\|_\infty$.  Fix $n$ and let $F_n=\{k:(n,k)\in F\}$.  The vectors
$v_{n',k}$ with $n'\ne n$ vanish on $\{p_n\}\cup B_n$, so on $B_n$ the
vector $g$ equals $n\sum_{k\in F_n}c_{n,k}\mathbf 1_{\{b_{n,m}:m\ge k\}}$,
and its value at $b_{n,m}$ for $m\ge\max F_n$ is $n\sum_{k\in F_n}c_{n,k}$.
Hence $|\sum_{k\in F_n}c_{n,k}|\le C/n$, and

$$
 |g(p_n)|=\frac1n\Bigl|\sum_{k\in F_n}c_{n,k}\Bigr|\le\frac{C}{n^2}
 \qquad(n\ge1)
$$

(if $F_n=\emptyset$ then $g(p_n)=0$).  Thus every $g\in M$ satisfies
$|g(p_n)|\le\|g\|_\infty/n^2$ for all $n$.  If $g\in\overline M$ and
$g_i\in M$ converge to $g$ in norm, then $|g(p_n)|=\lim_i|g_i(p_n)|\le
\lim_i\|g_i\|_\infty/n^2=\|g\|_\infty/n^2$.  So

$$
 |g(p_n)|\le\frac{\|g\|_\infty}{n^2}\qquad\text{for all }g\in\overline M
 \text{ and }n\ge1.
$$ (eq-wsd-estimate)

*Step 3: a limit point of $M_{(1)}$ outside $(\overline M)_{(1)}$.*  Let
$f=\sum_nh_n=\sum_n\frac1ne_{p_n}\in\ell^\infty$, so that $f(p_n)=\frac1n$
and $f$ vanishes on every $B_n$.  The finite sums $\sum_{n\le N}h_n$ belong
to the linear space $M_{(1)}$ by Step 1, and
$\|f-\sum_{n\le N}h_n\|_\infty=\sup_{n>N}\frac1n=\frac1{N+1}\to0$; so $f$
belongs to the norm closure of $M_{(1)}$, and hence to the norm closure of
$(\overline M)_{(1)}$, since $M_{(1)}\subseteq(\overline M)_{(1)}$.  On the
other hand, suppose that
$g_j\in\overline M$ converge to $f$ weak-star.  Then $(g_j)$ is bounded, say
$\|g_j\|_\infty\le C$, and converges coordinatewise to $f$, so by
{eq}`eq-wsd-estimate`, $\frac1n=|f(p_n)|=\lim_j|g_j(p_n)|\le C/n^2$ for every
$n$, i.e. $n\le C$ for every $n$, which is absurd.  Hence
$f\notin(\overline M)_{(1)}$, and neither $M_{(1)}$ nor
$(\overline M)_{(1)}$ is norm closed.  Finally
$(\overline M)_{(2)}\supseteq M_{(2)}=\ell^\infty$,
and $\overline M$ is total because $M$ is.
:::

(sec-wsd-norming-subspaces)=
### Norming subspaces

:::{prf:definition} Norming and total subspaces
:label: def-wsd-norming

Let $X$ be a Banach space, let $B_X$ and $B^*$ be the closed unit balls of $X$
and $X^*$, respectively, and let $M$ be a linear subspace of $X^*$. Then
$M$ is *norming* if there is $c>0$ such that
$\sup\{|f(x)|:f\in M,\ \|f\|\le1\}\ge c\|x\|$ for every $x\in X$, and $M$
is *total* if $f(x)=0$ for all $f\in M$ implies $x=0$.  We write
$M_\perp=\{z\in X^{**}:z(f)=0\ \text{for all}\ f\in M\}$; note that
$X\cap M_\perp=\{0\}$ if and only if $M$ is total, where $X$ is identified
with its canonical image in $X^{**}$.
:::

:::{prf:lemma} Norming subspaces
:label: lem-wsd-norming

Let $X$ be a separable Banach space and $M$ a linear subspace of $X^*$.

- (a) $M_{(1)}=\bigcup_{k\ge1}\overline{M\cap kB^*}^{\,\text{weak}^*}=\bigcup_{k\ge1}k\cdot\overline{M\cap B^*}^{\,\text{weak}^*}$,
  and each $\overline{M\cap kB^*}^{\,\text{weak}^*}$ is weak-star compact, hence norm
  closed.
- (b) $M$ is norming if and only if $M_{(1)}=X^*$.
-  If $M$ is total, then $M$ is
  norming if and only if $X+M_\perp$ is closed in $X^{**}$.
:::

:::{prf:proof}
(a) If $f\in M_{(1)}$, say $f=\lim_nf_n$ weak-star with $f_n\in M$, then
$(f_n)$ is bounded by the uniform boundedness principle, so $f_n\in M\cap kB^*$
for some $k$ and $f\in\overline{M\cap kB^*}^{\,\text{weak}^*}$.  Conversely, since $X$ is
separable, $kB^*$ is weak-star compact and metrizable, so every point of
$\overline{M\cap kB^*}^{\,\text{weak}^*}\subseteq kB^*$ is the weak-star limit of a
sequence in $M\cap kB^*$, hence belongs to $M_{(1)}$.  A weak-star compact
subset of $X^*$ is weak-star closed, since the weak-star topology is
Hausdorff, and therefore norm closed because the norm topology is finer.
Finally $\overline{M\cap kB^*}^{\,\text{weak}^*}=k\cdot\overline{M\cap B^*}^{\,\text{weak}^*}$
because multiplication by $k$ is a weak-star homeomorphism of $X^*$ mapping
$M\cap B^*$ onto $M\cap kB^*$.

(b) Suppose that $M$ is norming with constant $c$.  For $x\in X$ let
$\hat x\in X^{**}$ be evaluation at $x$.  The polar
$(M\cap B^*)^\circ=\{x\in X:|f(x)|\le1\ \text{for all}\ f\in M\cap B^*\}$ is
contained in $\frac1cB_X$, hence its polar in $X^*$ contains
$(\frac1cB_X)^\circ=cB^*$; by the bipolar theorem for the dual pair
$(X,X^*)$, the polar of $(M\cap B^*)^\circ$ is the weak-star closed
absolutely convex hull of $M\cap B^*$, which is $\overline{M\cap B^*}^{\,\text{weak}^*}$.
Thus $cB^*\subseteq\overline{M\cap B^*}^{\,\text{weak}^*}\subseteq M_{(1)}$ by (a), and
$X^*=\bigcup_{k\ge1}kcB^*\subseteq M_{(1)}$.  Conversely suppose that
$M_{(1)}=X^*$.  By (a), $X^*$ is the countable union of the norm closed
sets $K_k=\overline{M\cap kB^*}^{\,\text{weak}^*}$, so by the Baire category theorem some
$K_k$ contains a ball $f_0+\varepsilon B^*$.  Since $K_k$ is symmetric and
convex, it contains $\varepsilon B^*$: for $g\in\varepsilon B^*$,
$g=\frac12(f_0+g)+\frac12(-f_0+g)$.  Then for every $x\in X$,

$$
 \varepsilon\|x\|=\sup_{g\in\varepsilon B^*}|g(x)|
 \le\sup_{g\in K_k}|g(x)|=\sup_{g\in M\cap kB^*}|g(x)|
 =k\sup\{|f(x)|:f\in M,\ \|f\|\le1\},
$$

where the middle equality holds because evaluation at $x$ is weak-star
continuous.  Hence $M$ is norming with constant $\varepsilon/k$.

(c) Let $W$ be the norm closure of $M$ in $X^*$, so that $M_\perp=W_\perp$.
The restriction map $X^{**}\to W^*$, $z\mapsto z|_W$, is surjective by the
Hahn–Banach theorem, has kernel $W_\perp$, and induces an isometric
isomorphism $X^{**}/W_\perp\to W^*$.  Hence the quotient map
$q:X^{**}\to X^{**}/M_\perp$ satisfies, for $x\in X$,

$$
 \|q(\hat x)\|=\|\hat x|_W\|_{W^*}=\sup\{|f(x)|:f\in W,\ \|f\|\le1\}
 =\sup\{|f(x)|:f\in M,\ \|f\|\le1\}=:|x|_M,
$$

the last equality because $M$ is dense in $W$.  Now $M$ is total if and
only if $q|_X$ is injective, and $M$ is norming if and only if
$|x|_M\ge c\|x\|$ for some $c>0$, i.e. if and only if $q|_X$ is an
isomorphic embedding of $X$ into $X^{**}/M_\perp$.  If $M$ is total, the
injective operator $q|_X$ is an isomorphic embedding if and only if its
range $q(X)$ is closed (open mapping theorem), and $q(X)$ is closed if and
only if $q^{-1}(q(X))=X+M_\perp$ is closed in $X^{**}$, because $q$ is a
quotient map.
:::

(sec-wsd-limit-derived)=
### Adjoint ranges

:::{prf:proposition} Characterisation of adjoint ranges
:label: prop-wsd-adjoint-range-recognition

Let $E$ be a real Banach space and $R\subseteq E^*$ a linear subspace.
The following conditions are equivalent:

- (i) $R=S^*(F^*)$ for a bounded linear operator $S:E\to F$ and a
  real Banach space $F$.
- (ii) $R=\operatorname{span}K$ for a nonempty weak-star compact, convex,
  symmetric set $K\subseteq E^*$.

Moreover, finite sums and finite intersections of adjoint ranges in
$E^*$ are adjoint ranges.
:::

:::{prf:proof}
If (i) holds, take $K=S^*(B_{F^*})$ and use the Banach–Alaoglu theorem and
the
weak-star continuity of $S^*$. Conversely, given $K$ as in (ii), put
$p(x)=\sup_{f\in K}|f(x)|$. Uniform boundedness makes $p$ a continuous
seminorm on $E$. Let $F$ be the completion of the normed space
$E/\ker p$ with its norm induced by $p$, and let $S:E\to F$ be the
canonical map. A functional belongs to $S^*(B_{F^*})$ exactly when
$|f(x)|\le p(x)$ for every $x\in E$: such a functional descends to
$E/\ker p$ and extends continuously to its completion. The bipolar
theorem identifies this set with $K$. Hence $S^*(F^*)=\operatorname{span}K$.
For two sets $K_1,K_2$ as in (ii), $K_1+K_2$ and $K_1\cap K_2$ have
the same compactness, convexity, and symmetry properties, and their
spans are respectively $R_1+R_2$ and $R_1\cap R_2$. For the intersection,
write a vector of $R_1\cap R_2$ as an element of both $nK_1$ and $mK_2$
and rescale by $\max(n,m)$. Induction gives the finite assertions.
:::

(sec-wsd-the-convex-limit-order-question)=
### The convex limit-order question

Two questions are considered here. The first is whether a convex set can have nonzero countable
limit derived order. The second is whether, for each nonquasireflexive Banach space that
contains an infinite-dimensional subspace with separable dual, there is a linear subspace of the
dual whose limit derivative is proper and norm dense. The results below answer the first
question ({prf:ref}`cor-wsd-convex-limit-orders`), and the second question for spaces containing
a closed nonquasireflexive subspace with separable dual ({prf:ref}`cor-wsd-silber-limit`). They
do not settle the second question in general ({prf:ref}`rem-wsd-silber-remaining-case`).

:::{prf:lemma} A direct-sum construction at a limit ordinal
:label: lem-wsd-derived-direct-sum

Let $\lambda$ be a nonzero countable limit ordinal, let $(X_n)$ be
Banach spaces, and put either $X=(\bigoplus_n X_n)_{\ell^p}$ with
$1<p<\infty$, or $X=(\bigoplus_n X_n)_{c_0}$.
Suppose that $A_n$ is a linear subspace of $X_n^*$ and that
$\alpha_n<\beta_n<\lambda$ satisfy

$$
 \sup_n\alpha_n=\lambda,\qquad
 (A_n)_{(\alpha_n)}\ne X_n^*,\qquad
 (A_n)_{(\beta_n)}=X_n^*.
$$

Here $A_{(1)}$ is the set of limits of bounded weak-star convergent
nets in $A$, successor derivatives are iterated, and limit derivatives
are unions. Then there is a norm-closed linear subspace $A\subseteq X^*$
such that

$$
 A_{(\lambda)}\subsetneq X^*,\qquad
 \overline{A_{(\lambda)}}^{\|\cdot\|}=X^*,\qquad
 A_{(\lambda+1)}=X^*.
$$
:::

:::{prf:proof}
Identify $X^*$ with $(\bigoplus_n X_n^*)_{\ell^q}$, where
$1/p+1/q=1$, or with $(\bigoplus_n X_n^*)_{\ell^1}$, respectively,
and first set
$A_0=\bigoplus_n^{\rm alg} A_n$. Write $j_n:X_n^*\to X^*$ and
$p_n:X^*\to X_n^*$ for the coordinate injection and projection.
Both are bounded and weak-star continuous. Transfinite induction gives

$$
 j_n((A_n)_{(\gamma)})\subseteq (A_0)_{(\gamma)},\qquad
 p_n((A_0)_{(\gamma)})\subseteq (A_n)_{(\gamma)}
 \quad(\gamma<\omega_1).
$$

At a limit stage these assertions follow directly from the union
definition. Derivatives of linear subspaces remain linear, so every
finite-support element of $X^*$ lies in some $(A_0)_{(\gamma)}$ with
$\gamma<\lambda$: take the maximum of the finitely many corresponding
$\beta_n$. Consequently $(A_0)_{(\lambda)}$ is norm dense in $X^*$.

Choose $f_n\in X_n^*\setminus (A_n)_{(\alpha_n)}$ of norm $1$ and set
$f=(2^{-n}f_n)_n\in X^*$. For every $\gamma<\lambda$ there is an $n$
with $\gamma\le\alpha_n$. If $f\in (A_0)_{(\gamma)}$, then
$2^{-n}f_n\in (A_n)_{(\gamma)}\subseteq (A_n)_{(\alpha_n)}$, a contradiction.
Thus $f\notin (A_0)_{(\lambda)}$. Norm density shows that each element
of $X^*$ is the norm limit of a bounded sequence in
$(A_0)_{(\lambda)}$, so $(A_0)_{(\lambda+1)}=X^*$.

Finally put $A=\overline{A_0}^{\|\cdot\|}$. For every linear subspace
$B$ of a dual Banach space,
$(\overline B^{\|\cdot\|})_{(1)}=B_{(1)}$: a bounded weak-star net in
the norm closure can be approximated in norm with errors tending to
zero by a bounded net in $B$, using the product of its index set with
$\mathbb N$. Hence the positive derivatives of $A$ and $A_0$ coincide
by induction. At a nonzero limit the zeroth stage causes no difficulty
because $A\subseteq (A_0)_{(1)}$. This proves the assertion.
:::

:::{prf:lemma} Passing to a containing Banach space
:label: lem-wsd-derived-restriction

Let $W$ be a closed linear subspace of a Banach space $V$, and let
$q:V^*\to W^*$ be restriction. For every linear subspace $D\subseteq W^*$
and every ordinal $\gamma$,

$$
 (q^{-1}D)_{(\gamma)}=q^{-1}(D_{(\gamma)}).
$$

In particular, properness and norm density of a derivative in $W^*$
pass to the corresponding derivative in $V^*$.
:::

:::{prf:proof}
One inclusion at the first stage follows from bounded weak-star
continuity of $q$. For the other, let $qv^*$ be the weak-star limit of
a bounded net $(b_i)$ in $D$. By the Hahn–Banach theorem choose bounded lifts
$v_i^*$ with $qv_i^*=b_i$. The Banach–Alaoglu theorem gives a weak-star convergent
subnet, with limit $v_0^*$ satisfying $qv_0^*=qv^*$. Translating the
subnet by $v^*-v_0^*\in\ker q$ gives a bounded net in $q^{-1}D$
converging to $v^*$. This proves the first-stage equality. Successor
induction and commutation of preimages with unions prove all stages.
Surjectivity of $q$ transfers properness. For norm density, if
$b\in D_{(\gamma)}$ approximates $qv^*$ within $\varepsilon$, extend
$qv^*-b$ to $h\in V^*$ with $\|h\|<\varepsilon$; then
$v^*-h\in q^{-1}(D_{(\gamma)})$.
:::

The finite-support argument also works for every $\ell^p$-sum with
$1<p<\infty$. It does not give the analogous assertion for an $\ell^1$-sum:
in that case finite-support vectors need not be norm dense in the dual.
The coordinate inputs need only have a proper derivative and then reach
the full dual below $\lambda$; no proper norm-dense coordinate stage
is required.

Let $J$ be the James space ({prf:ref}`ex-james-space`), and let
$E_{\mathrm J,\mathbb R}=(\bigoplus_nJ_{\mathbb R})_{\ell^2}$ be the $\ell^2$-sum of
countably many copies of the real James space, with complexification
$E_{\mathrm J,\mathbb C}$. We write $E_{\mathrm J}=E_{\mathrm J,\mathbb K}$ over the field
under consideration. It has separable bidual, is nonquasireflexive, and is
isomorphic to $(\bigoplus_n E_{\mathrm J})_{\ell^2}$, by flattening the double sum.

:::{prf:lemma} A shrinking auxiliary decomposition
:label: lem-wsd-silber-shrinking-system

Let $X$ be a nonquasireflexive Banach space with separable dual, over
$\mathbb R$ or $\mathbb C$. There is a closed subspace $W\subseteq X$ with a
fundamental minimal system

$$
 \mathcal W=\{u_i:i\ge1\}\cup\{x_j^k:j,k\ge1\}
$$

such that the vectors and their biorthogonal functionals
$\widetilde u_i,\widetilde x_j^k$ are uniformly bounded, the row partial
sums $\sum_{j=1}^m x_j^k$ are uniformly bounded in $k,m$, and the system
can be grouped into a shrinking finite-dimensional decomposition of $W$.
In particular,

$$
 \overline{\operatorname{span}\{\widetilde u_i,\widetilde x_j^k:
             i,j,k\ge1\}}^{\,\|\cdot\|}=W^*.
$$
:::

:::{prf:proof}
There is a known auxiliary construction for a nonquasireflexive Banach space with an
infinite-dimensional subspace that has separable dual. It supplies the
bounded minimal system, bounded row partial sums, and a finite-dimensional
decomposition. We specify the choice that makes the whole decomposition
shrinking.

In that construction, an infinite-dimensional subspace $Y\subseteq X$
with separable dual is chosen, together with a sequence $(s_i)\subseteq X^*$
whose restrictions are norm dense in $Y^*$. Take $Y=X$ and choose $(s_i)$
norm dense in $X^*$. The induction constructs increasing
finite-dimensional subspaces $G_i\subseteq X^*$ containing $s_i$, and
places every subsequent block of the minimal system in $G_i^\perp$.
Thus $s_i|_W$ is supported on finitely many blocks and belongs to the
span of the coordinate biorthogonal functionals. By the Hahn–Banach theorem, the
restrictions $(s_i|_W)$ are norm dense in $W^*$.

If $P_n$ are the partial-sum projections of the decomposition, then
$\sup_n\|P_n\|<\infty$, and $P_n^*v^*=v^*$ eventually for each
finite-support functional $v^*$. Density therefore gives
$P_n^*w^*\to w^*$ in norm for every $w^*\in W^*$, which is the shrinking
property. These choices and the auxiliary construction apply over
either scalar field.
:::

:::{prf:definition} Recursive trees
:label: def-wsd-silber-trees

Let $W$ and $\mathcal W$ be as in {prf:ref}`lem-wsd-silber-shrinking-system`, and
choose weak-star cluster points

$$
 f_k\in W^{**}\quad\text{of}\quad
 \left(\sum_{j=1}^m x_j^k\right)_{m\ge1}.
$$

The row bounds and biorthogonality give

$$
 \sup_k\|f_k\|<\infty,\qquad
 f_k(\widetilde u_i)=0,\qquad
 f_k(\widetilde x_j^l)=\delta_{kl}.
$$ (eq-wsd-silber-row-pairings)

Let $B\subseteq\mathbb N$ be infinite with infinite complement, and let $g=z+af_k$, where
$a\ne0$, $k\notin B$, and either $z=u_i$ or $z=x_j^l$ with $l\notin B\cup\{k\}$. Define
$\Omega(\alpha,B,g)\subseteq W^{**}$ by recursion. At zero put $\Omega(0,B,g)=\{g\}$. For
$\alpha>0$, partition $B=B_0\sqcup B_1\sqcup\cdots$ into infinite sets, enumerate
$B_0=\{p(n):n\ge1\}$, and choose positive summable coefficients $(b_n)$. If $\alpha$ is a
successor, put $\alpha_n=\alpha-1$; if it is a limit, choose $(\alpha_n)$ increasing and cofinal
in $\alpha$. Set

$$
 \Omega(\alpha,B,g)=\{g\}\cup
 \bigcup_{n\ge1}
 \Omega(\alpha_n,B_n,x_n^k+b_nf_{p(n)}),
 \qquad
 K(\alpha,B,g)=\Omega(\alpha,B,g)^\perp\subseteq W^*.
$$

All these annihilators are norm closed. For $d\in\mathbb K$ put

$$
 Q_d(\alpha,B,g)=K(\alpha,B,g)\cap
 \left(d\widetilde z+
 \operatorname{span}\{\widetilde x_s^t:s\ge1,\ t\in B\cup\{k\}\}\right).
$$

The elements of $Q_d$ have finite support. Every element of the tree
other than its root has the form $x_s^t+cf_l$, with
$t\in B\cup\{k\}$ and $l\in B$.
:::

:::{prf:lemma} The recursive annihilator estimates
:label: lem-wsd-silber-forest-estimates

With the notation of {prf:ref}`def-wsd-silber-trees`,

$$
 K(\alpha,B,g)_{(\alpha)}\subseteq\ker g.
$$

Moreover, if

$$
 v^*\in d\widetilde z+
 \operatorname{span}\{\widetilde x_s^t:s\ge1,\ t\in B\cup\{k\}\},
$$

then

$$
 v^*\in Q_d(\alpha,B,g)_{(\alpha+1)}.
$$

If also $g(v^*)=0$, then $v^*\in Q_d(\alpha,B,g)_{(\alpha)}$.
:::

:::{prf:proof}

For the first assertion, induct on $\alpha$ and, for a fixed $\alpha$,
on the derivative stage $\beta\le\alpha$. Suppose $\beta<\alpha$ and
$(v_m^*)$ is a bounded sequence in $K(\alpha,B,g)_{(\beta)}$ converging
weak-star to $v^*$. Choose $n_0$ so that $\beta\le\alpha_n$ for
$n\ge n_0$. The induction hypothesis applied to the descendant trees
gives

$$
 v_m^*(x_n^k)+b_nf_{p(n)}(v_m^*)=0
 \quad(n\ge n_0),
 \qquad
 |v_m^*(x_n^k)|\le Cb_n,
$$

with $C$ independent of $m,n$. The same bound holds for $v^*$.
The summability of $(b_n)$ shows that the finite row sums approximate
$f_k(v_m^*)$ uniformly in $m$, and also approximate $f_k(v^*)$:
the evaluation of a row cluster point is the sum of the corresponding
absolutely convergent scalar series. Weak-star convergence on each
finite row sum therefore implies
$f_k(v_m^*)\to f_k(v^*)$. Since $z\in W$ and $g(v_m^*)=0$ by the
induction on $\beta$, it follows that $g(v^*)=0$. Limit stages follow
by taking unions, and the zero stage follows from the definition of $K$.

For the remaining assertions, first prove the assertion with
$g(v^*)=0$ by induction on $\alpha$. The case $\alpha=0$ is immediate.
For $\alpha>0$, a finite-support functional of the specified form can
be written

$$
 v^*=d\widetilde z+
       \sum_{n=1}^m(c_n\widetilde x_n^k+w_n^*),
 \qquad
 w_n^*\in\operatorname{span}
       \{\widetilde x_s^t:s\ge1,\ t\in B_n\cup\{p(n)\}\}.
$$

Here unused terms can be set to zero, and
$g(v^*)=0$ is equivalent to $d+a\sum_{n=1}^m c_n=0$.
The induction hypothesis places the $n$th summand in

$$
 Q_{c_n}(\alpha_n,B_n,x_n^k+b_nf_{p(n)})_{(\alpha_n+1)}
 \subseteq
 Q_{c_n}(\alpha_n,B_n,x_n^k+b_nf_{p(n)})_{(\alpha)}.
$$

Disjointness of the row sets and
{eq}`eq-wsd-silber-row-pairings` give the initial inclusion

$$
 d\widetilde z+
 \sum_{n=1}^m Q_{c_n}(\alpha_n,B_n,x_n^k+b_nf_{p(n)})
 \subseteq Q_d(\alpha,B,g).
$$

Indeed, each descendant tree annihilates all the other summands,
and the root annihilates the sum because
$d+a\sum_n c_n=0$. Derivatives respect translation and finite
Minkowski sums in the inclusion direction, by simultaneous bounded
weak-star approximation and induction. This proves
$v^*\in Q_d(\alpha,B,g)_{(\alpha)}$.

For arbitrary $v^*$ of the stated form, set

$$
 v_m^*=v^*-\frac{g(v^*)}{a}\widetilde x_m^k.
$$

These functionals have the same coefficient $d$ at $\widetilde z$,
belong to $\ker g$, and form a bounded sequence converging weak-star
to $v^*$. Here $(\widetilde x_m^k)$ is weak-star null by uniform
boundedness, biorthogonality, and density of the span of $\mathcal W$.
The assertion already proved puts each $v_m^*$ in
$Q_d(\alpha,B,g)_{(\alpha)}$, proving the assertion at $\alpha+1$.
This also completes the simultaneous induction used for the descendant
trees.
:::

:::{prf:theorem} Proper norm-dense limit derivatives with separable dual
:label: thm-wsd-silber-separable-dual

Let $X$ be a nonquasireflexive Banach space with separable dual.
For every nonzero countable limit ordinal $\lambda$, there is a
norm-closed total linear subspace $A\subseteq X^*$ such that

$$
 A_{(\lambda)}\subsetneq X^*,\qquad
 \overline{A_{(\lambda)}}^{\,\|\cdot\|}=X^*,\qquad
 A_{(\lambda+1)}=X^*.
$$

This holds over both $\mathbb R$ and $\mathbb C$.
:::

:::{prf:proof}
Take $W\subseteq X$ from {prf:ref}`lem-wsd-silber-shrinking-system`.
Partition $\mathbb N=A_0\sqcup A_1\sqcup\cdots$ into infinite sets and
enumerate $A_0=\{q(i):i\ge1\}$. Choose a strictly increasing cofinal
sequence $\theta_i<\lambda$ and positive summable numbers $a_i$.
With the preceding recursive construction, set

$$
 g_i=u_i+a_if_{q(i)},\qquad
 K_i=K(\theta_i,A_i,g_i),\qquad K=\bigcap_{i\ge1}K_i.
$$

Thus $K$ is a norm-closed linear subspace of $W^*$.

For each $i$, consider the coordinate functionals in

$$
 \{\widetilde u_i\}\cup
 \{\widetilde x_s^t:s\ge1,\ t\in A_i\cup\{q(i)\}\}.
$$

These sets partition the biorthogonal system. If $v^*$ is one of
these functionals and $d=v^*(u_i)$, then
{prf:ref}`lem-wsd-silber-forest-estimates` gives

$$
 v^*\in Q_d(\theta_i,A_i,g_i)_{(\theta_i+1)}.
$$

Every element of $Q_d(\theta_i,A_i,g_i)$ belongs to $K$.
Membership in $K_i$ is its definition; membership in $K_j$ for
$j\ne i$ follows because the finite support of this functional and
all the predual coordinates and row indices of the $j$th tree lie
in disjoint components. Equation {eq}`eq-wsd-silber-row-pairings`
makes each pairing zero. Hence

$$
 v^*\in K_{(\theta_i+1)}\subseteq K_{(\lambda)}.
$$

The last inclusion uses $\theta_i+1<\lambda$. Each finite collection
of coordinates enters a common stage below $\lambda$, and derivatives
of linear subspaces are linear. The shrinking property therefore gives

$$
 \overline{K_{(\lambda)}}^{\,\|\cdot\|}=W^*.
$$

To prove properness, use the norm-convergent series

$$
 y^*=\sum_{i\ge1}2^{-i}\widetilde u_i.
$$

Uniform boundedness of the biorthogonal functionals and
{eq}`eq-wsd-silber-row-pairings` give
$y^*(u_i)=2^{-i}$ and $f_k(y^*)=0$ for every $i,k$.
For $\beta<\lambda$, choose $i$ with $\beta\le\theta_i$.
Then

$$
 K_{(\beta)}\subseteq (K_i)_{(\beta)}
 \subseteq (K_i)_{(\theta_i)}\subseteq\ker g_i,
 \qquad g_i(y^*)=2^{-i}\ne0.
$$

Thus $y^*$ lies outside every $K_{(\beta)}$, $\beta<\lambda$,
and consequently outside $K_{(\lambda)}$.

Norm density supplies bounded norm-approximating sequences, so
$K_{(\lambda+1)}=W^*$. It also implies that the weak-star closure
of $K$ is all of $W^*$, and hence that $K$ is total.
Finally, let $r:X^*\to W^*$ be restriction and put $A=r^{-1}(K)$.
{prf:ref}`lem-wsd-derived-restriction` transfers every derivative,
properness, and norm density to $X^*$. The resulting subspace is
norm closed and total.
:::

:::{prf:corollary} Preduals containing a nonquasireflexive subspace with separable dual
:label: cor-wsd-silber-limit

Let $V$ be a Banach space containing a closed nonquasireflexive
subspace with separable dual. For every nonzero countable limit
ordinal $\lambda$, there is a norm-closed total linear subspace
$A\subseteq V^*$ such that

$$
 A_{(\lambda)}\subsetneq V^*,\qquad
 \overline{A_{(\lambda)}}^{\,\|\cdot\|}=V^*,\qquad
 A_{(\lambda+1)}=V^*.
$$

In particular, this applies whenever $V$ contains $c_0$ or
$E_{\mathrm J}$. For separable $V$ the derivatives are iterated
weak-star sequential closures; in general they are the bounded-net
derivatives defined above.
:::

:::{prf:proof}
Apply {prf:ref}`thm-wsd-silber-separable-dual` on the specified closed
subspace and then {prf:ref}`lem-wsd-derived-restriction`.
Both $c_0$ and $E_{\mathrm J}$ are nonquasireflexive and have
separable dual.
:::

:::{prf:corollary} Asplund preduals
:label: cor-wsd-silber-asplund

The conclusion of {prf:ref}`cor-wsd-silber-limit` holds for every
nonquasireflexive Asplund Banach space $V$, over $\mathbb R$ or $\mathbb C$.
:::

:::{prf:proof}
Every nonquasireflexive
Banach space contains a basic sequence whose closed linear span is
nonquasireflexive. This span is separable, and the Asplund property
makes its dual separable. {prf:ref}`cor-wsd-silber-limit` applies.

For complex $V$, one may apply the real theorem to the underlying
real space and take the closed complex span of the resulting
separable subspace. It remains nonquasireflexive: a closed subspace
of a quasireflexive space is quasireflexive, because its canonical
bidual quotient embeds in that of the containing space. The closed
complex span is separable and again has separable dual.
:::

:::{prf:remark} The remaining geometric hypothesis
:label: rem-wsd-silber-remaining-case

The second question of [](#sec-wsd-the-convex-limit-order-question) assumes only that the
predual is nonquasireflexive and contains an infinite-dimensional subspace with separable dual.
This does not imply the hypothesis of {prf:ref}`cor-wsd-silber-limit`. For example,
$V=\ell^1\oplus\ell^2$ satisfies the assumptions of the question, but every closed subspace of
$V$ with separable dual is reflexive.

Indeed, $V$ is weakly sequentially complete, and this property passes
to closed subspaces. If $Z^*$ is separable, a diagonal argument on
a norm-dense sequence of functionals gives a weakly Cauchy subsequence
of every bounded sequence in $Z$. Weak sequential completeness
supplies its weak limit. The unit ball is therefore weakly
sequentially compact, hence weakly compact by Eberlein–Šmulian,
so $Z$ is reflexive. Thus $\ell^1\oplus\ell^2$ remains outside
the present argument. The shrinking decomposition above uses a
nonquasireflexive subspace with separable dual, rather than only
an infinite-dimensional one.
:::

:::{prf:corollary} A weakly sequentially complete limit-profile domain
:label: cor-wsd-silber-hilbert-sum

Put $E_2=(\bigoplus_{n\ge1}\ell^1)_{\ell^2}$.
For every nonzero countable limit ordinal $\lambda$ and every Banach
space $V$ containing a closed subspace isomorphic to $E_2$, there is
a norm-closed total linear subspace $A\subseteq V^*$ such that

$$
 A_{(\lambda)}\subsetneq V^*,\qquad
 \overline{A_{(\lambda)}}^{\,\|\cdot\|}=V^*,\qquad
 A_{(\lambda+1)}=V^*.
$$

The space $E_2$ contains neither $c_0$ nor a nonquasireflexive
closed subspace with separable dual.
:::

:::{prf:proof}
Choose $\alpha_n<\beta_n<\lambda$ with $\sup_n\alpha_n=\lambda$
and $\beta_n=\alpha_n+1$. Since $\ell^1$ is separable and nonquasireflexive, every countable successor
order occurs for total subspaces of its dual. Hence there are total subspaces
$A_n\subseteq(\ell^1)^*$ satisfying
$(A_n)_{(\alpha_n)}\ne(\ell^1)^*=(A_n)_{(\beta_n)}$.
{prf:ref}`lem-wsd-derived-direct-sum`, with outer exponent two, gives
the required subspace of $E_2^*$. {prf:ref}`lem-wsd-derived-restriction`
passes the assertion to $V$.

Each $\ell^1$ is weakly sequentially complete, and so is their
$\ell^2$ sum. Indeed, a bounded weakly Cauchy sequence has a weak
limit in each coordinate. The uniform finite-coordinate norm
bounds put the resulting vector in $E_2$, and the $\ell^2$ tail
estimate in the dual proves weak convergence to it.
Consequently $E_2$ contains no $c_0$.
Every closed subspace $W\subseteq E_2$ with separable dual is
reflexive: a diagonal argument gives a weakly Cauchy subsequence
of every bounded sequence in $W$, weak sequential completeness
gives its weak limit, and Eberlein–Šmulian applies.
Thus this example is not covered by finding a nonquasireflexive
separable-dual subspace inside the domain.
:::

:::{prf:lemma} Simultaneous compact restrictions
:label: lem-wsd-compact-restrictions

Let $E$ be a Banach space over $\mathbb R$ or $\mathbb C$, and let
$(M_n)_{n\ge1}$ be an increasing sequence of total nonnorming
linear subspaces of $E^*$.  There is a normalised basic sequence
$(x_j)_{j\ge1}$ in $E$, with closed linear span $W$, such that

$$
 \{f|_W:f\in M_n,\ \|f\|\le1\}
$$

is relatively norm compact in $W^*$ for every $n$.
:::

:::{prf:proof}
For $x\in E$ set

$$
 |x|_n=\sup\{|f(x)|:f\in M_n,\ \|f\|\le1\}.
$$

Totality makes $|\cdot|_n$ a norm, and
$|x|_n\le|x|_{n+1}\le\|x\|$.  Let $E_n$ be its completion and
let $N_n:E\to E_n$ be the canonical bounded injection.
Nonnorming means that $N_n$ is not bounded below.  It is not
bounded below on any closed subspace of finite codimension either.
Indeed, if it were bounded below on such a subspace $H$, then
$N_n(H)$ would be closed.  Adding the image of a finite-dimensional
complement of $H$ would make $N_n(E)$ closed.  Injectivity and the
open mapping theorem would then make $N_n$ bounded below on $E$.

We construct the basic sequence with

$$
 \|x_j\|=1,\qquad |x_j|_j\le2^{-j}.
$$

After choosing $x_1,\dots,x_j$, choose a finite subset
$F_j\subseteq B_{E^*}$ which $2$-norms their span:

$$
 \|x\|\le2\max_{f\in F_j}|f(x)|
 \qquad(x\in\operatorname{span}\{x_1,\dots,x_j\}).
$$

Such a set exists by compactness of the finite-dimensional unit
sphere and Hahn–Banach.  Choose $x_{j+1}$ in the common kernel
of all the functionals in $F_1\cup\cdots\cup F_j$, with the
required norm and $|\cdot|_{j+1}$ bound; the preceding
finite-codimensional observation permits this.  If $m\ge j$,
the norming property gives

$$
 \left\|\sum_{i\le j}a_ix_i\right\|
 \le2\left\|\sum_{i\le m}a_ix_i\right\|.
$$

Thus $(x_j)$ is basic, its initial-segment projections $P_j$
have norm at most two, and its coefficient functionals have
norm at most four.

For fixed $n$ and $j\ge n$,
$\|N_nx_j\|=|x_j|_n\le|x_j|_j\le2^{-j}$.  Therefore, for $m\ge n$,

$$
 \|N_n|_W-N_nP_m\|
 \le4\sum_{j>m}2^{-j}.
$$

Each $N_n|_W$ is a norm limit of finite-rank operators and hence
compact.  If $f\in M_n$ and $\|f\|\le1$, then
$|f(x)|\le|x|_n$, so $f$ extends to an element of $B_{E_n^*}$.
Its restriction to $W$ lies in
$(N_n|_W)^*(B_{E_n^*})$.  Compactness of the adjoint proves the
assertion.
:::

:::{prf:theorem} Necessary geometry at every positive stage
:label: thm-wsd-all-positive-derived-necessity

Let $E$ be a Banach space over $\mathbb R$ or $\mathbb C$ and let
$A\subseteq E^*$ be linear.  If $A_{(\alpha)}$ is proper and
norm dense in $E^*$ for a positive countable ordinal $\alpha$,
then $E$ is nonquasireflexive and contains an infinite-dimensional
closed subspace with separable dual.  When $E$ is nonseparable,
the derivatives are formed using bounded weak-star convergent nets.
:::

:::{prf:proof}
The weak-star closure of $A$ contains every derivative of $A$.
Consequently the norm density of $A_{(\alpha)}$ makes $A$,
and all its derivatives, total.  We shall use the implication

$$
 M\text{ norming}\quad\Longrightarrow\quad M_{(1)}=E^*
$$

for the bounded-net derivative.  The bipolar argument in the
proof of {prf:ref}`lem-wsd-norming`(b) proves this implication without
a separability assumption: if $M$ is norming with constant $c>0$,
then $cB_{E^*}\subseteq\overline{M\cap B_{E^*}}^{\,\text{weak}^*}$.

Suppose first that $\alpha=\lambda$ is a nonzero limit.
Choose an increasing sequence $(\gamma_n)$ cofinal in $\lambda$
and put $M_n=A_{(\gamma_n)}$.  Each $M_n$ is nonnorming, since
otherwise $A_{(\gamma_n+1)}=E^*$, contrary to
$\gamma_n+1<\lambda$ and the properness of $A_{(\lambda)}$.
Apply {prf:ref}`lem-wsd-compact-restrictions` and let $W$ be the
resulting infinite-dimensional basic-sequence span.
For each $n$, the restriction space $M_n|_W$ is norm separable:
it is contained in a countable union of norm-compact closures
of restrictions of bounded pieces.  Since

$$
 A_{(\lambda)}|_W=\bigcup_nM_n|_W,
$$

this restriction space is also norm separable.  It is norm dense
in $W^*$: extend an arbitrary element of $W^*$ to $E^*$ by the
Hahn–Banach theorem and approximate the extension by elements of
$A_{(\lambda)}$.  Thus $W^*$ is separable.

Suppose next that $\alpha=\beta+1$ and put $M=A_{(\beta)}$.
Again $M$ is total and nonnorming.  Apply
{prf:ref}`lem-wsd-compact-restrictions` to the constant sequence
$M_n=M$.  For each positive integer $m$, let

$$
 K_m=\overline{\{f|_W:f\in M\cap mB_{E^*}\}}^{\,\|\cdot\|}.
$$

This is norm compact and hence weak-star closed in $W^*$.
Every element of $M_{(1)}$ is the weak-star limit of a bounded
net in some $M\cap mB_{E^*}$, so

$$
 M_{(1)}|_W\subseteq\bigcup_{m\ge1}K_m.
$$

Its norm density in $W^*$ now proves separability of $W^*$.

Finally, a total subspace of the dual of a quasireflexive Banach
space is norming.  To see this directly, let
$Z=\overline A^{\,\|\cdot\|}$ and
$Z_\perp=\{z\in E^{**}:z|_Z=0\}$.  Totality gives
$E\cap Z_\perp=\{0\}$.  If $E^{**}/E$ is finite dimensional,
then $Z_\perp$ is finite dimensional and $E+Z_\perp$ is closed.
The quotient map $E^{**}\to E^{**}/Z_\perp$, restricted to $E$,
is therefore an injective operator with closed range and hence
is bounded below.  Its quotient norm is
$\sup\{|f(x)|:f\in Z,\ \|f\|\le1\}$, by the Hahn–Banach theorem.
This equals the corresponding supremum over $A\cap B_{E^*}$
by norm density and rescaling.  Thus $A$ would be norming, and
$A_{(1)}=E^*$ would contradict the asserted properness.
:::

:::{prf:corollary} Schur preduals
:label: cor-wsd-schur-no-dense-derivative

If $E$ has the Schur property, no linear subspace of $E^*$
has a proper norm-dense derivative at a positive countable stage.
In particular this holds for $E=\ell^1$.
:::

:::{prf:proof}
Otherwise {prf:ref}`thm-wsd-all-positive-derived-necessity` gives
an infinite-dimensional closed subspace $W\subseteq E$ with
separable dual.  Every bounded sequence in $W$ has a weakly
Cauchy subsequence, by diagonalization over a countable
norm-dense set in $W^*$.  A weakly Cauchy sequence in a Schur
space is norm Cauchy: otherwise differences of suitably chosen
pairs of its terms form a weakly null sequence bounded away
from zero in norm.  Completeness now makes $B_W$ norm
sequentially compact, which is impossible in infinite dimension.
:::

{prf:ref}`thm-wsd-all-positive-derived-necessity` does not supply
the nonquasireflexive separable-dual subspace required by
{prf:ref}`cor-wsd-silber-limit`.  In
$E=\ell^1\oplus\ell^2$ the subspace it supplies may be reflexive,
as explained in {prf:ref}`rem-wsd-silber-remaining-case`.
Corollaries {prf:ref}`cor-wsd-silber-limit` and
{prf:ref}`cor-wsd-silber-hilbert-sum` give two families of positive
limit examples. By {prf:ref}`cor-wsd-schur-no-dense-derivative`, no such example
has the predual $\ell^1$. The operators of {prf:ref}`thm-toi-all-additive-universal`,
which are defined on $\ell^1$ and whose ranges realise every additive class
$\boldsymbol\Sigma^0_{1+\alpha+1}$, are therefore constructed in a different way.

:::{prf:lemma} Thickening a subspace
:label: lem-wsd-derived-tube

Let $A$ be a linear subspace of a dual Banach space $V^*$, and let
$\lambda$ be a nonzero limit ordinal such that
$A_{(\lambda)}$ is proper and norm dense in $V^*$.
For every $r>0$, the open absolutely convex set

$$
 U=A+r\mathring B_{V^*}
$$

has weak-star derived order exactly $\lambda$; that is,
$U_{(\lambda)}=V^*$ and $U_{(\gamma)}\ne V^*$ for all $\gamma<\lambda$.
The same conclusion holds for the norm-closed absolutely convex set

$$
 C=\{x^*\in V^*: \operatorname{dist}(x^*,A)\le r\}.
$$
:::

:::{prf:proof}
Write $B$ for the closed unit ball of $V^*$. For every linear subspace
$L\subseteq V^*$ and every $s>0$, weak-star compactness of $sB$ gives

$$
 (L+sB)_{(1)}\subseteq L_{(1)}+sB.
$$

Indeed, a bounded weak-star convergent net $u_i=a_i+b_i$, with
$a_i\in L$ and $b_i\in sB$, has a subnet for which $b_i$ converges
weak-star to $b\in sB$. The corresponding $a_i$ are bounded and
converge weak-star to the difference of the two limits.
Conversely, keeping a fixed $b\in s\mathring B$ while taking a bounded
weak-star limit in $L$ shows
$L_{(1)}+s\mathring B\subseteq(L+s\mathring B)_{(1)}$.
Transfinite induction, with unions at limit stages, therefore gives

$$
 A_{(\gamma)}+r\mathring B\subseteq U_{(\gamma)}
       \subseteq A_{(\gamma)}+rB
 \qquad(\gamma<\omega_1).
$$

For $\gamma<\lambda$ the subspace $A_{(\gamma)}$ is not norm dense: otherwise its first
derivative would be $V^*$, contradicting $\gamma+1<\lambda$ and $A_{(\lambda)}\ne V^*$. By the
Hahn–Banach theorem, there is a nonzero bounded linear functional on $V^*$ annihilating the norm
closure of $A_{(\gamma)}$. Its absolute value is bounded on $A_{(\gamma)}+rB$ and unbounded on
$V^*$, so $U_{(\gamma)}\ne V^*$. At stage $\lambda$, norm density gives
$A_{(\lambda)}+r\mathring B=V^*$, hence $U_{(\lambda)}=V^*$. Since
$A_{(\lambda)}\subseteq\overline{A}^{\,\text{weak}^*}$, the weak-star closure of $U$ is $V^*$.
This proves the exact-order assertion.

Finally $U\subseteq C\subseteq A+2rB$. Thus the same induction gives

$$
 A_{(\gamma)}+r\mathring B\subseteq C_{(\gamma)}
        \subseteq A_{(\gamma)}+2rB.
$$

The preceding argument proves the assertion for $C$. Distance to a
linear subspace is a continuous seminorm, so $C$ is norm closed and
absolutely convex.
:::

:::{prf:corollary} Convex sets of all countable limit orders
:label: cor-wsd-convex-limit-orders

For every nonzero countable limit ordinal $\lambda$, there are a
norm-open absolutely convex subset $U$ and a norm-closed absolutely
convex subset $C$ of $\ell^1=(c_0)^*$, each having weak-star derived
order exactly $\lambda$.
The same assertion holds in $V^*$ for every Banach space $V$
satisfying the hypothesis of {prf:ref}`cor-wsd-silber-limit` or
{prf:ref}`cor-wsd-silber-hilbert-sum`; in particular, it holds for
every nonquasireflexive Asplund space.
:::

:::{prf:proof}
Apply {prf:ref}`cor-wsd-silber-limit` or
{prf:ref}`cor-wsd-silber-hilbert-sum` to obtain $A$ and then apply
{prf:ref}`lem-wsd-derived-tube`.
:::

The construction does not settle the second question of
[](#sec-wsd-the-convex-limit-order-question) in general, as explained in
{prf:ref}`rem-wsd-silber-remaining-case`. The restriction hypothesis also has geometric content:
for a quasireflexive predual, every absolutely convex subset reaches its weak-star closure in
one step. The nonbalanced convex problem has different behaviour.

(sec-wsd-exact-envelope-chains)=
### Exact envelope chains

:::{prf:definition} Envelopes and bounded regularity
:label: def-wsd-envelope-chains

Let $V$ be a Banach space. For a norm-open set $U\subseteq V^*$, let

$$
 \widetilde U=\bigcup\{\overline{B}^{\,\text{weak}^*}: B\subseteq U
       \text{ is bounded and }\operatorname{dist}(B,V^*\setminus U)>0\}.
$$

Write $U^{\langle0\rangle}=U$,
$U^{\langle\gamma+1\rangle}=\widetilde{U^{\langle\gamma\rangle}}$,
and use unions at limit stages. This envelope operation differs
from taking the bounded weak-star derivative of a set.
For a norm-open $W\subseteq V^*$, call $B\subseteq W$
*$W$-bounded* if it is norm bounded and has positive distance
from $V^*\setminus W$.  Put
$W_n=\{w\in W:\|w\|\le n,\
\operatorname{dist}(w,V^*\setminus W)\ge1/n\}$ for $n\ge1$,
with distance to the empty set taken as $+\infty$.
The set $W$ is *boundedly regular* if every
$\widetilde W$-bounded subset is contained in some
$\overline{W_n}^{\,\text{weak}^*}$; equivalently, these closures form a
fundamental sequence of $\widetilde W$-bounded sets.
:::

:::{prf:corollary} Envelope chains of countable limit length
:label: cor-wsd-exact-envelope-chain

Suppose $A\subseteq V^*$ is linear and $A_{(\lambda)}$ is proper
and norm dense for a nonzero countable limit $\lambda$.
For $r>0$ and $U=A+r\mathring B_{V^*}$, one has

$$
 U^{\langle\gamma\rangle}
       =A_{(\gamma)}+r\mathring B_{V^*}\quad(\gamma\le\lambda).
$$

The chain is strictly increasing at every stage below $\lambda$,
and $U^{\langle\lambda\rangle}=V^*$.
Every $U^{\langle\gamma\rangle}$ with $\gamma<\lambda$ is not
boundedly regular. Over $\mathbb C$, for every such $\gamma$ there is a
holomorphic function on $U^{\langle\gamma\rangle}$, uniformly
weak-star continuous on its bounded subsets at positive distance
from the complement, that has no extension with the same property
to $U^{\langle\gamma+1\rangle}$.
:::

:::{prf:proof}
For a linear subspace $L\subseteq V^*$, the envelope of the tube
$L+r\mathring B_{V^*}$ is $L_{(1)}+r\mathring B_{V^*}$; successor
iteration and unions give the displayed equality.
For $\gamma<\lambda$, the subspace $A_{(\gamma)}$ is not norm
dense, since otherwise $A_{(\gamma+1)}=V^*$ would contradict
properness at $\lambda$. A nonzero bounded functional on $V^*$
annihilating its norm closure is bounded on the corresponding
tube. That tube is therefore proper. Norm density at $\lambda$
makes the terminal tube all of $V^*$.
If two consecutive envelope stages were equal before $\lambda$,
iteration would remain stationary, contradicting this exhaustion.

For convex open sets, bounded regularity implies
$\widetilde{\widetilde U}=\widetilde U$.
Since $\gamma+2<\lambda$ for every $\gamma<\lambda$, strictness
of the chain excludes bounded regularity at every preterminal
stage. In the complex case all these tubes are absolutely convex;
the last assertion is exactly the failure of the extension
property, which for absolutely convex open sets is equivalent to bounded
regularity.
:::

Thus the proper norm-dense limit profiles above also give exact
envelope chains. Bounded regularity is not an assumption for the
tube equality; its failure yields the stated holomorphic consequence.

:::{prf:example} First derivative and regularity of thickenings
:label: ex-wsd-first-derivative-thickenings

There is a norm-open absolutely convex set $A\subseteq\ell^1=c_0^*$
such that

$$
 A_{(1)}=\overline A^{\,\text{weak}^*}=\ell^1,
 \qquad A+r\mathring B_{\ell^1}\text{ is not boundedly regular}
 \quad(r>0).
$$
:::

:::{prf:proof}
Using coordinates
$(k,n)\in\mathbb N\times\mathbb N$ with $k,n\ge1$, set

$$
 L=\left\{x\in\ell^1(\mathbb N\times\mathbb N):
 kx(k,1)=\sum_{n\ge2}x(k,n)\text{ for every }k\right\}.
$$

Every finitely supported $x$ belongs to $L_{(1)}$: correct the
finitely many nonzero row discrepancies by placing the required
mass in coordinates tending to infinity. The corrected vectors are
uniformly bounded in $\ell^1$, belong to $L$, and converge weak-star
to $x$. Thus $L_{(1)}$ is norm dense. It is proper, because
$v(k,1)=k^{-2}$ and $v(k,n)=0$ for $n\ge2$ define a vector $v\in\ell^1$
which cannot be a bounded weak-star limit of vectors of $L$.
Indeed, for every $x\in L$ and every $m$,

$$
 \|x\|_1\ge\sum_{k=1}^m k|x(k,1)|,
$$

and a bounded sequence converging weak-star to $v$ would bound all
partial sums of $\sum_k1/k$.

Put $A=L+\mathring B_{\ell^1}$. This set is norm open and absolutely
convex. Adding a fixed vector of the open unit ball to a bounded
weak-star approximating sequence gives

$$
 A_{(1)}\supseteq L_{(1)}+\mathring B_{\ell^1}=\ell^1.
$$

On the other hand,
$A+r\mathring B_{\ell^1}=L+(1+r)\mathring B_{\ell^1}$.
The tube criterion says that this is
boundedly regular if and only if $L_{(1)}=\ell^1$, which fails.
:::

So a norm–open absolutely convex set whose first derived set is weak-star closed can have
thickenings none of which is boundedly regular. The set in the example is unbounded.

% history

Weak convergence of sequences was used by Hilbert in $\ell^2$ and by Riesz in the spaces $L^p$
and $\ell^p$ ({cite}`Hilbert1906`; {cite}`Riesz1910`; {cite}`Riesz1913`), and Banach's book of
1932 treats it in general Banach spaces, for elements and for functionals {cite:p}`Banach1932`.
Von Neumann introduced the weak topology on Hilbert space in 1929
{cite:p}`vonNeumann1929Algebra`. The weak topologies of arbitrary normed spaces were studied by
Bourbaki in 1938 and Alaoglu in 1940 ({cite}`Bourbaki1938`; {cite}`Alaoglu1940`). Mazur proved
in 1933 that closed convex sets are weakly sequentially closed, by a method that also gives
{prf:ref}`thm-mazur` {cite:p}`Mazur1933`; see Theorem 2.5.16 of {cite}`Megginson1998`.

The compactness of the dual unit ball has a sequential form for separable spaces in Banach's
book (Chapter VIII, Theorem 3 of {cite}`Banach1932`). The general theorem was proved by Alaoglu
{cite:p}`Alaoglu1940`, and Brezis names it after Banach, Alaoglu, and Bourbaki
{cite:p}`Brezis2011`. Goldstine's theorem is from 1938 {cite:p}`Goldstine1938`. Banach proved
that a subspace of the dual of a separable space is weak\* closed as soon as it is weak\*
sequentially closed (p. 124 of {cite}`Banach1932`). Krein and Šmulian proved the criterion by
balls for convex sets in 1940 {cite:p}`KreinSmulian1940`. Dieudonné gave it for subspaces in a
general study of duality in 1942 {cite:p}`Dieudonne1942Duality`, and in 1950 studied the bounded
weak\* topology, which leads to another proof {cite:p}`Dieudonne1950`. Brezis names the theorem
after all four authors.

Banach asked whether the weak\* limits of sequences in a subspace form a weak\* sequentially
closed set. Mazurkiewicz answered in the negative in 1930 {cite:p}`Mazurkiewicz1930`, and Banach
then introduced the derived sets of transfinite order. Banach also stated that in the dual of
$c_0$ there are subspaces with arbitrarily long countable chains. Sarason constructed the first
such chains, in the dual of another space {cite:p}`Sarason1968`, and McGehee proved Banach's
statement in 1968 {cite:p}`McGehee1968`. For separable spaces part (b) of
{prf:ref}`lem-wsd-norming` is due to Banach. Dixmier extended it to all Banach spaces in 1948
and proved part (c) (Théorèmes 6, 7, and 10 of {cite}`Dixmier1948`); see also the book of Petunin
and Plichko {cite:p}`PetuninPlichko1980`. Davis and Lindenstrauss showed that every
nonquasireflexive space has a total nonnorming subspace in its dual
{cite:p}`DavisLindenstrauss1972`, and Davis and Johnson found a special basic sequence in every
such space {cite:p}`DavisJohnson1973`. With its help Ostrovskii proved in 1987 that every
countable successor order occurs in the dual of a separable nonquasireflexive space
{cite:p}`Ostrovskii1987`. The survey of Ostrovskii gives this history in detail
{cite:p}`Ostrovskii2001`.

García, Kalenda, and Maestre studied the envelopes and the bounded regularity of
{prf:ref}`def-wsd-envelope-chains`, which come from the extension of holomorphic functions, and
connected them with the derived sets {cite:p}`GarciaKalendaMaestre2010`. They asked when a first
derived set can be proper and norm dense. Ostrovskii answered this in 2011 (Theorem 1 of
{cite}`Ostrovskii2011`), and Silber extended the answer to all countable successor orders in
2023, with the recursive trees of {prf:ref}`def-wsd-silber-trees` {cite:p}`Silber2023`. For
limit orders Silber left the question open (Question 1 of {cite}`Silber2023`). Whether a convex
set can have limit order was asked by Silber and by Ostrovskii (Section 3 of {cite}`Silber2021`;
Question 1.2, p. 294 of {cite}`Ostrovskii2023`).

The results of [](#sec-wsd-derived-sets) on limit orders, on derived sets that are not norm
closed, and on envelope chains are from a preprint of Lupini {cite:p}`LupiniOperatorImages2026`,
which is not refereed, and are proved here by its arguments. They answer the question on convex
sets, and the question on subspaces when the predual contains a nonquasireflexive subspace with
separable dual. The estimates of {prf:ref}`lem-wsd-silber-forest-estimates` are due to Silber.
The characterisation of adjoint ranges is also contained in a paper of Jiménez-Sevilla, Lajara,
and Ruiz-Risueño {cite:p}`JimenezSevillaLajaraRuizRisueno2026`.
{prf:ref}`ex-wsd-first-derivative-thickenings` follows from an example and a criterion of
García, Kalenda, and Maestre, and is close to their Example 4.6. It answers one direction of a
question in the first version of their paper (Question 6.4 of {cite}`GarciaKalendaMaestre2009`).
The notion of a norming subspace is used as in the paper of Banakh, Dobrowolski, and Plichko
{cite:p}`BDP2000`. The general part of the section follows the books of Brezis
{cite:p}`Brezis2011` and Davidson {cite:p}`Davidson2025`.
