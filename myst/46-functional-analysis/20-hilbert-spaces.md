(sec-hilbert-spaces)=
# Hilbert spaces

A Hilbert space is a Banach space whose norm comes from an inner product.
Closed convex sets have nearest points, closed subspaces have orthogonal
complements, every Hilbert space has an orthonormal basis, and every continuous
linear functional is an inner product with a fixed vector. Hilbert spaces are
classified up to isometry by the cardinality of an orthonormal basis; they are
the spaces on which the operators of the pages on C\*-algebras act, from
[](#sec-cstar-algebras) on.

This page sets out inner products and Hilbert spaces
({prf:ref}`def-hilbert-space`) with the Cauchy–Schwarz inequality, the
polarization identities, and the parallelogram law
({prf:ref}`prop-cauchy-schwarz`, {prf:ref}`prop-polarization`,
and {prf:ref}`prop-parallelogram-law`), which make an inner product space a normed
space ({prf:ref}`prop-inner-product-norm`) and characterise the norms
that come from inner products ({prf:ref}`thm-jordan-von-neumann` and
{prf:ref}`rem-hilbert-characterisations`); orthogonality, orthonormal families,
and unconditional sums ({prf:ref}`def-orthonormal-basis`,
{prf:ref}`lem-unconditional-cauchy`, and {prf:ref}`prop-orthogonality`)
and the Gram–Schmidt process ({prf:ref}`thm-gram-schmidt`); Hilbert sums,
the basic examples, and completions ({prf:ref}`def-hilbert-sum`,
{prf:ref}`prop-hilbert-sum`, {prf:ref}`ex-hilbert-spaces`, and
{prf:ref}`prop-hilbert-completion`); nearest points in complete convex sets
({prf:ref}`thm-closed-convex-projection`), orthogonal complements, and
orthogonal projections ({prf:ref}`prop-orthogonal-complement`,
{prf:ref}`prop-orthogonal-projection`, {prf:ref}`prop-projection-limits`,
{prf:ref}`prop-reflection`, and {prf:ref}`prop-orthogonal-decomposition` and
{prf:ref}`def-orthogonal-projection`); orthogonal families of subspaces,
orthonormal families, and orthonormal bases
({prf:ref}`prop-orthogonal-family`,
{prf:ref}`thm-orthonormal-sets`, {prf:ref}`thm-orthonormal-basis-characterisation`,
and {prf:ref}`thm-orthonormal-basis-existence`, and
{prf:ref}`cor-separable-orthonormal-basis`) and the dimension of a Hilbert
space ({prf:ref}`prop-hilbert-dimension`); the representation of
continuous linear functionals and of bounded sesquilinear forms
({prf:ref}`thm-riesz-frechet` and
{prf:ref}`prop-bounded-sesquilinear-forms`) and the Lax–Milgram theorem
({prf:ref}`thm-lax-milgram`); and the inner product on the algebraic tensor
product of two inner product spaces
({prf:ref}`prop-tensor-product-inner-product`).

Throughout, $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, a *subspace* is a
linear subspace, and $\operatorname{span}S$ is the linear span of a set $S$.
Inner products are linear in the first variable and conjugate linear in the
second ({prf:ref}`def-hilbert-space`). Operators, the spaces $B(X,Y)$ and
$B(X)$, and the dual space $X^*$ are as in {prf:ref}`def-operator-norm`,
isomorphisms and isometries as in {prf:ref}`def-equivalent-norms`, and an
*isometric isomorphism* is a linear isometry onto. For a family $(t_i)_{i\in I}$ of numbers in $[0,\infty]$,
$\sum_{i\in I}t_i$ is the supremum of the finite partial sums
$\sum_{i\in F}t_i$, $F\subseteq I$ finite. Cardinal numbers are compared using the
axiom of choice, so that $\kappa\cdot\aleph_0=\kappa$ for every infinite cardinal
$\kappa$. The algebraic tensor product $V\otimes W$ of vector spaces $V$ and $W$
over $\mathbb{F}$ ({prf:ref}`def-tensor-product-of-modules`) is spanned by the
elementary tensors $v\otimes w$, and for every
bilinear map $\beta$ from $V\times W$ to a vector space $U$ there is a unique
linear map $L\colon V\otimes W\to U$ with $L(v\otimes w)=\beta(v,w)$
({prf:ref}`thm-tensor-product-universal-property`).

(sec-inner-products)=
## Inner products and norms

:::{prf:definition} Inner products and Hilbert spaces
:label: def-hilbert-space

A *semi-inner product* on a vector space $V$ over $\mathbb{F}$ is a map
$\langle\cdot,\cdot\rangle\colon V\times V\to\mathbb{F}$, linear in the first
variable, with $\langle y,x\rangle=\overline{\langle x,y\rangle}$ and
$\langle x,x\rangle\geq0$ for all $x,y\in V$; so it is conjugate linear in the
second variable. It is an *inner product* if moreover
$\langle x,x\rangle>0$ for $x\neq0$, and an *inner product space* is a
vector space with an inner product, *real* or *complex* according as
$\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$. For a semi-inner product one writes
$\|x\|=\langle x,x\rangle^{1/2}$. An inner product space $V$ is a *Hilbert
space* if it is complete: for every sequence $(x_n)$ in $V$ with
$\|x_n-x_m\|\to0$ as $m,n\to\infty$ there is $x\in V$ with $\|x_n-x\|\to0$.
:::

:::{prf:proposition} Cauchy–Schwarz inequality
:label: prop-cauchy-schwarz

Let $\langle\cdot,\cdot\rangle$ be a semi-inner product on a vector space $V$,
for instance the inner product of an inner product space. Then
$|\langle x,y\rangle|\leq\|x\|\,\|y\|$, that is,
$|\langle x,y\rangle|^2\leq\langle x,x\rangle\langle y,y\rangle$, for all
$x,y\in V$. If $\langle\cdot,\cdot\rangle$ is an inner product, equality holds
if and only if $x$ and $y$ are linearly dependent.
:::

:::{prf:proof}
For $c\in\mathbb{F}$, expanding by sesquilinearity and using
$\langle y,x\rangle=\overline{\langle x,y\rangle}$ gives
$$
0\leq\langle x-cy,x-cy\rangle=\|x\|^2-2\operatorname{Re}\bigl(\overline{c}\,
\langle x,y\rangle\bigr)+|c|^2\|y\|^2.
$$
With $c=t\langle x,y\rangle$, $t\in\mathbb{R}$, this reads
$0\leq\|x\|^2-2t|\langle x,y\rangle|^2+t^2|\langle x,y\rangle|^2\|y\|^2$. If
$\|y\|=0$, letting $t\to\infty$ shows $\langle x,y\rangle=0$, and the inequality
holds. If $\|y\|>0$, the choice $t=\|y\|^{-2}$ gives
$|\langle x,y\rangle|^2\leq\|x\|^2\|y\|^2$. If $x=cy$, then
$|\langle x,y\rangle|=|c|\,\|y\|^2=\|x\|\,\|y\|$, because
$\|cy\|^2=\langle cy,cy\rangle=|c|^2\|y\|^2$; the case $y=cx$ is the same.
Conversely, let $\langle\cdot,\cdot\rangle$ be an inner product and
$|\langle x,y\rangle|=\|x\|\,\|y\|$. If $y=0$, then $x$ and $y$ are linearly
dependent. If $y\neq0$, then for
$c=\langle x,y\rangle/\|y\|^2$ the display gives
$\|x-cy\|^2=\|x\|^2-|\langle x,y\rangle|^2/\|y\|^2=0$, so $x=cy$.
:::

:::{prf:proposition} Polarization
:label: prop-polarization

Let $\langle\cdot,\cdot\rangle$ be a semi-inner product on a vector space $V$,
for instance the inner product of an inner product space, and let $x,y\in V$.

1. $\|x+y\|^2=\|x\|^2+2\operatorname{Re}\langle x,y\rangle+\|y\|^2$ and
   $\|x-y\|^2=\|x\|^2-2\operatorname{Re}\langle x,y\rangle+\|y\|^2$. In
   particular $\|x+y\|^2=\|x\|^2+\|y\|^2$ if $\langle x,y\rangle=0$
   (Pythagoras).
1. (Polarization identities)
   $\operatorname{Re}\langle x,y\rangle=\frac14(\|x+y\|^2-\|x-y\|^2)$. If
   $\mathbb{F}=\mathbb{R}$, then
   $\langle x,y\rangle=\frac14(\|x+y\|^2-\|x-y\|^2)
  =\frac12(\|x+y\|^2-\|x\|^2-\|y\|^2)$, and if $\mathbb{F}=\mathbb{C}$, then
   $\langle x,y\rangle=\frac14\sum_{\varepsilon\in\{\pm1,\pm i\}}
  \varepsilon\|x+\varepsilon y\|^2$.
1. If $W$ is a vector space with a semi-inner product and $T\colon V\to W$ is
   a linear map with $\|Tv\|=\|v\|$ for all $v\in V$, then
   $\langle Tx,Ty\rangle=\langle x,y\rangle$.
:::

:::{prf:proof}
(1) Expanding,
$\langle x\pm y,x\pm y\rangle=\langle x,x\rangle\pm(\langle x,y\rangle
+\langle y,x\rangle)+\langle y,y\rangle$, and
$\langle x,y\rangle+\langle y,x\rangle=2\operatorname{Re}\langle x,y\rangle$.
(2) Subtracting the two identities of (1) gives the formula for
$\operatorname{Re}\langle x,y\rangle$. If $\mathbb{F}=\mathbb{R}$, then
$\langle x,y\rangle$ is real, and the second form follows from the first
identity of (1). If $\mathbb{F}=\mathbb{C}$, then
$\operatorname{Re}\langle x,iy\rangle=\operatorname{Re}(-i\langle x,y\rangle)
=\operatorname{Im}\langle x,y\rangle$, so the formula for the real part applied
to $x$ and $iy$ gives
$\operatorname{Im}\langle x,y\rangle=\frac14(\|x+iy\|^2-\|x-iy\|^2)$. Hence
$\langle x,y\rangle=\frac14(\|x+y\|^2-\|x-y\|^2+i\|x+iy\|^2-i\|x-iy\|^2)$, which
is the stated sum.
(3) Since $T$ is linear, $\|Tx+\varepsilon Ty\|=\|T(x+\varepsilon y)\|
=\|x+\varepsilon y\|$ for every scalar $\varepsilon$, so the right-hand sides of
the identities of (2) for $Tx,Ty$ and for $x,y$ agree.
:::

:::{prf:proposition} Parallelogram law
:label: prop-parallelogram-law

Let $\langle\cdot,\cdot\rangle$ be a semi-inner product on a vector space $V$,
for instance the inner product of an inner product space. Then
$\|x+y\|^2+\|x-y\|^2=2\|x\|^2+2\|y\|^2$ for all $x,y\in V$; equivalently,
$\|\frac{a+b}{2}\|^2+\|\frac{a-b}{2}\|^2=\frac12(\|a\|^2+\|b\|^2)$ for all
$a,b\in V$.
:::

:::{prf:proof}
Adding the two identities of {prf:ref}`prop-polarization`(1) gives the
first form. Since $\|\lambda x\|^2=\langle\lambda x,\lambda x\rangle
=|\lambda|^2\|x\|^2$, the second form is the first one for $x=a/2$ and $y=b/2$.
:::

:::{prf:proposition} The norm of an inner product
:label: prop-inner-product-norm

Let $\langle\cdot,\cdot\rangle$ be a semi-inner product on a vector space $V$.

1. $\|\lambda x\|=|\lambda|\,\|x\|$ and $\|x+y\|\leq\|x\|+\|y\|$ for
   $x,y\in V$ and $\lambda\in\mathbb{F}$. Hence if $\langle\cdot,\cdot\rangle$ is
   an inner product, $\|\cdot\|$ is a norm: an inner product space is a normed
   space and a Hilbert space is a Banach space
   ({prf:ref}`def-normed-space`).
1. If $\langle\cdot,\cdot\rangle$ is an inner product, it is a continuous
   map from $V\times V$ to $\mathbb{F}$ for the norm of (1).
1. The set $N=\{x\in V:\|x\|=0\}$ equals
   $\{x\in V:\langle x,y\rangle=0\text{ for all }y\in V\}$. It is a subspace,
   and $\langle x+N,y+N\rangle=\langle x,y\rangle$ defines an inner product on
   $V/N$.
:::

:::{prf:proof}
(1) $\|\lambda x\|^2=\langle\lambda x,\lambda x\rangle=|\lambda|^2\|x\|^2$. By
{prf:ref}`prop-polarization`(1) and {prf:ref}`prop-cauchy-schwarz`,
$\|x+y\|^2=\|x\|^2+2\operatorname{Re}\langle x,y\rangle+\|y\|^2
\leq\|x\|^2+2\|x\|\,\|y\|+\|y\|^2=(\|x\|+\|y\|)^2$. For an inner product,
$\|x\|=0$ only for $x=0$, so $\|\cdot\|$ is a norm, and completeness in the sense
of {prf:ref}`def-hilbert-space` is completeness for the metric
$\|x-y\|$.
(2) $\langle x,y\rangle-\langle x',y'\rangle=\langle x-x',y\rangle
+\langle x',y-y'\rangle$, so by {prf:ref}`prop-cauchy-schwarz`
$|\langle x,y\rangle-\langle x',y'\rangle|\leq\|x-x'\|\,\|y\|
+\|x'\|\,\|y-y'\|$, which tends to $0$ as $(x',y')\to(x,y)$.
(3) If $\|x\|=0$, then $|\langle x,y\rangle|\leq\|x\|\,\|y\|=0$ for all $y$ by
{prf:ref}`prop-cauchy-schwarz`; if $\langle x,y\rangle=0$ for all $y$,
then $\|x\|^2=\langle x,x\rangle=0$. The second description shows that $N$ is a
subspace, an intersection of kernels of the linear maps
$x\mapsto\langle x,y\rangle$. If $x-x'\in N$ and $y-y'\in N$, then
$\langle x,y\rangle-\langle x',y'\rangle=\langle x-x',y\rangle
+\overline{\langle y-y',x'\rangle}=0$, so the form on $V/N$ is well defined. It
is a semi-inner product, as $\langle\cdot,\cdot\rangle$ is, and
$\langle x+N,x+N\rangle=\|x\|^2$ vanishes only for $x\in N$.
:::

:::{prf:theorem} Fréchet–von Neumann–Jordan theorem
:label: thm-jordan-von-neumann

Let $X$ be a normed space over $\mathbb{F}$ whose norm satisfies the
parallelogram law $\|x+y\|^2+\|x-y\|^2=2\|x\|^2+2\|y\|^2$ for all $x,y\in X$.
Then there is a unique inner product on $X$ with $\langle x,x\rangle=\|x\|^2$
for all $x\in X$. It is given by the polarization identities:
$\langle x,y\rangle=\frac14(\|x+y\|^2-\|x-y\|^2)$ if $\mathbb{F}=\mathbb{R}$, and
$\langle x,y\rangle=\frac14\sum_{\varepsilon\in\{\pm1,\pm i\}}
\varepsilon\|x+\varepsilon y\|^2$ if $\mathbb{F}=\mathbb{C}$. In particular $X$
is an inner product space whose norm is the given one, and a Hilbert space if
$X$ is a Banach space.
:::

:::{prf:proof}
Uniqueness holds because every inner product with $\langle x,x\rangle=\|x\|^2$
satisfies the polarization identities of {prf:ref}`prop-polarization`(2).
For existence, regard $X$ first as a real normed space and set
$\langle x,y\rangle_{\mathbb{R}}=\frac14(\|x+y\|^2-\|x-y\|^2)$. Then
$\langle y,x\rangle_{\mathbb{R}}=\langle x,y\rangle_{\mathbb{R}}$,
$\langle x,x\rangle_{\mathbb{R}}=\frac14\|2x\|^2=\|x\|^2$,
$\langle-x,y\rangle_{\mathbb{R}}=-\langle x,y\rangle_{\mathbb{R}}$, and
$\langle0,y\rangle_{\mathbb{R}}=0$. The parallelogram law for the pairs
$(u+w,v)$ and $(u-w,v)$ gives
$\|u+v+w\|^2+\|u-v+w\|^2=2\|u+w\|^2+2\|v\|^2$ and
$\|u+v-w\|^2+\|u-v-w\|^2=2\|u-w\|^2+2\|v\|^2$; subtracting,
$\langle u+v,w\rangle_{\mathbb{R}}+\langle u-v,w\rangle_{\mathbb{R}}
=2\langle u,w\rangle_{\mathbb{R}}$. For $v=u$ this gives
$\langle2u,w\rangle_{\mathbb{R}}=2\langle u,w\rangle_{\mathbb{R}}$, and for
$u=(x+y)/2$, $v=(x-y)/2$ it gives
$\langle x,w\rangle_{\mathbb{R}}+\langle y,w\rangle_{\mathbb{R}}
=\langle x+y,w\rangle_{\mathbb{R}}$. By additivity,
$\langle tx,w\rangle_{\mathbb{R}}=t\langle x,w\rangle_{\mathbb{R}}$ for
$t\in\mathbb{Z}$, and then for $t=m/n\in\mathbb{Q}$, because
$n\langle tx,w\rangle_{\mathbb{R}}=\langle mx,w\rangle_{\mathbb{R}}
=m\langle x,w\rangle_{\mathbb{R}}$. Both sides are continuous in
$t\in\mathbb{R}$, since $|\|tx+w\|-\|sx+w\||\leq|t-s|\,\|x\|$, so they agree for
all real $t$. Hence $\langle\cdot,\cdot\rangle_{\mathbb{R}}$ is a real inner
product with $\langle x,x\rangle_{\mathbb{R}}=\|x\|^2$, which proves the real
case. If $\mathbb{F}=\mathbb{C}$, set
$\langle x,y\rangle=\langle x,y\rangle_{\mathbb{R}}
+i\langle x,iy\rangle_{\mathbb{R}}$, which is the stated sum. It is additive and
real linear in $x$. Since multiplication by $i$ preserves the norm,
$\|ix+y\|=\|x-iy\|$, $\|ix-y\|=\|x+iy\|$, and $\|ix\pm iy\|=\|x\pm y\|$, so
$\langle ix,y\rangle_{\mathbb{R}}=-\langle x,iy\rangle_{\mathbb{R}}$ and
$\langle ix,iy\rangle_{\mathbb{R}}=\langle x,y\rangle_{\mathbb{R}}$. Hence
$\langle ix,y\rangle=-\langle x,iy\rangle_{\mathbb{R}}
+i\langle x,y\rangle_{\mathbb{R}}=i\langle x,y\rangle$, and $\langle x,y\rangle$
is complex linear in $x$. Moreover $\langle y,x\rangle
=\langle y,x\rangle_{\mathbb{R}}+i\langle y,ix\rangle_{\mathbb{R}}
=\langle x,y\rangle_{\mathbb{R}}+i\langle ix,y\rangle_{\mathbb{R}}
=\langle x,y\rangle_{\mathbb{R}}-i\langle x,iy\rangle_{\mathbb{R}}
=\overline{\langle x,y\rangle}$, and
$\langle x,x\rangle=\|x\|^2+\frac i4(|1+i|^2-|1-i|^2)\|x\|^2=\|x\|^2$. So
$\langle\cdot,\cdot\rangle$ is an inner product with
$\langle x,x\rangle=\|x\|^2$. Its norm is the given norm, so $X$ is a Hilbert
space when it is complete.
:::

(sec-orthogonality)=
## Orthogonality and orthonormal families

:::{prf:definition} Orthogonality, orthonormal sets, and bases
:label: def-orthonormal-basis

Vectors $x,y$ of an inner product space $V$ are *orthogonal*, $x\perp y$,
if $\langle x,y\rangle=0$; subsets $S,T$ of $V$ are orthogonal, $S\perp T$, if
$x\perp y$ for all $x\in S$ and $y\in T$; and
$S^\perp=\{x\in V:x\perp y\text{ for all }y\in S\}$ is the *orthogonal
complement* of $S$. A family $\{e_\alpha:\alpha\in A\}$ is *orthonormal*
if $\langle e_\alpha,e_\beta\rangle=\delta_{\alpha\beta}$, and an
*orthonormal basis* of a Hilbert space $H$ is an orthonormal family whose
closed linear span is $H$. A
sum $\sum_{\alpha\in A}x_\alpha$ of vectors of a normed space converges
*unconditionally* to $x$, and one writes $x=\sum_{\alpha\in A}x_\alpha$, if
the net of finite partial sums $\sum_{\alpha\in F}x_\alpha$, indexed by the
finite subsets $F$ of $A$ ordered by inclusion, converges to $x$.
:::

:::{prf:lemma} Cauchy criterion
:label: lem-unconditional-cauchy

Let $(x_\alpha)_{\alpha\in A}$ be a family in a Banach space $X$ such that for
every $\varepsilon>0$ there is a finite set $F_0\subseteq A$ with
$\|\sum_{\alpha\in F}x_\alpha\|<\varepsilon$ for every finite set
$F\subseteq A$ disjoint from $F_0$. Then $\sum_{\alpha\in A}x_\alpha$ converges
unconditionally. This holds in particular if
$\sum_{\alpha\in A}\|x_\alpha\|<\infty$.
:::

:::{prf:proof}
Write $s_F=\sum_{\alpha\in F}x_\alpha$. If $F_0$ is chosen for $\varepsilon$ and
$F,G\supseteq F_0$ are finite, then $s_G-s_F=s_{G\setminus F}-s_{F\setminus G}$
with $G\setminus F$ and $F\setminus G$ disjoint from $F_0$, so
$\|s_G-s_F\|<2\varepsilon$. Choose finite sets $F_1\subseteq F_2\subseteq\cdots$
such that $\|s_G-s_F\|<1/k$ whenever $F,G\supseteq F_k$. Then $(s_{F_k})$ is a
Cauchy sequence, with a limit $x$. If $F\supseteq F_k$ and $m\geq k$, then
$\|s_F-s_{F_m}\|<1/k$; letting $m\to\infty$ gives $\|s_F-x\|\leq1/k$, so the net
$(s_F)$ converges to $x$. If $\sum_\alpha\|x_\alpha\|<\infty$, choose a finite
$F_0$ with $\sum_{\alpha\in F_0}\|x_\alpha\|>\sum_\alpha\|x_\alpha\|-\varepsilon$;
for finite $F$ disjoint from $F_0$,
$\|s_F\|\leq\sum_{\alpha\in F}\|x_\alpha\|<\varepsilon$.
:::

:::{prf:proposition} Orthogonality
:label: prop-orthogonality

Let $V$ be an inner product space and $S,T\subseteq V$.

1. $S^\perp$ is a closed subspace of $V$, and
   $S^\perp=(\operatorname{span}S)^\perp=(\overline{\operatorname{span}S})^\perp$.
   If $S\subseteq T$, then $T^\perp\subseteq S^\perp$. Moreover
   $S\subseteq S^{\perp\perp}$ and $S^{\perp\perp\perp}=S^\perp$.
1. $S\cap S^\perp\subseteq\{0\}$ and $V^\perp=\{0\}$; so $x=y$ whenever
   $\langle x,z\rangle=\langle y,z\rangle$ for all $z\in V$. If $S$ is dense in
   $V$, then $S^\perp=\{0\}$.
1. If $x_1,\dots,x_n$ are pairwise orthogonal, then
   $\|x_1+\dots+x_n\|^2=\|x_1\|^2+\dots+\|x_n\|^2$, and if moreover they are
   nonzero, they are linearly independent. If $\{e_\alpha\}$ is an orthonormal
   family and $a_\alpha,b_\alpha$ are scalars, only finitely many of them
   nonzero, then $\langle\sum_\alpha a_\alpha e_\alpha,\sum_\alpha b_\alpha
  e_\alpha\rangle=\sum_\alpha a_\alpha\overline{b_\alpha}$; in particular
   orthonormal families are linearly independent.
:::

:::{prf:proof}
(1) $S^\perp$ is the intersection of the kernels of the maps
$x\mapsto\langle x,y\rangle$, $y\in S$, which are linear and continuous by
{prf:ref}`prop-inner-product-norm`(2); so it is a closed subspace. If
$x\perp S$, then $\langle x,\sum_kc_ky_k\rangle=\sum_k\overline{c_k}\langle
x,y_k\rangle=0$ for $y_k\in S$, and by continuity of $y\mapsto\langle x,y\rangle$
also $x\perp\overline{\operatorname{span}S}$. That $S\subseteq T$ implies
$T^\perp\subseteq S^\perp$ is immediate from the definition, and it gives the
reverse inclusions, because
$S\subseteq\operatorname{span}S\subseteq\overline{\operatorname{span}S}$. If
$y\in S$ and $x\in S^\perp$, then
$\langle y,x\rangle=\overline{\langle x,y\rangle}=0$, so $S\subseteq
S^{\perp\perp}$. Applying this to $S^\perp$ gives $S^\perp\subseteq
S^{\perp\perp\perp}$, and the reversal of inclusions applied to $S\subseteq
S^{\perp\perp}$ gives $S^{\perp\perp\perp}\subseteq S^\perp$.
(2) If $x\in S\cap S^\perp$, then $\langle x,x\rangle=0$, so $x=0$. In
particular $V^\perp=V\cap V^\perp=\{0\}$, and if $\langle x-y,z\rangle=0$ for
all $z$, then $x-y\in V^\perp$. If $S$ is dense, then
$\overline{\operatorname{span}S}=V$, and $S^\perp=V^\perp=\{0\}$ by (1).
(3) $\|\sum_kx_k\|^2=\sum_{j,k}\langle x_j,x_k\rangle=\sum_k\|x_k\|^2$. If
$\sum_kc_kx_k=0$, then $0=\langle\sum_kc_kx_k,x_j\rangle=c_j\|x_j\|^2$, so
$c_j=0$ when $x_j\neq0$. Similarly $\langle\sum_\alpha a_\alpha
e_\alpha,\sum_\beta b_\beta e_\beta\rangle=\sum_{\alpha,\beta}a_\alpha
\overline{b_\beta}\delta_{\alpha\beta}$, and the vectors of an orthonormal family
are nonzero and pairwise orthogonal.
:::

:::{prf:theorem} Gram–Schmidt process
:label: thm-gram-schmidt

Let $(x_n)_{n\in I}$ be a sequence in an inner product space $V$, indexed by
$I=\{1,\dots,N\}$ or $I=\{1,2,3,\dots\}$, and define recursively
$$
u_n=x_n-\sum_{k<n,\ u_k\neq0}\frac{\langle x_n,u_k\rangle}{\|u_k\|^2}\,u_k.
$$

1. The vectors $u_n$ are pairwise orthogonal, and
   $\operatorname{span}\{u_k:k\leq n\}=\operatorname{span}\{x_k:k\leq n\}$ for
   every $n\in I$; so $\operatorname{span}\{u_n:n\in I\}
  =\operatorname{span}\{x_n:n\in I\}$.
1. If the $x_n$ are pairwise orthogonal, then $u_n=x_n$ for all $n$.
1. The vectors $e_n=u_n/\|u_n\|$, for the $n$ with $u_n\neq0$, form an
   orthonormal family, and for every $n\in I$ the $e_k$ with $k\leq n$ span
   $\operatorname{span}\{x_k:k\leq n\}$.
1. If $(x_n)$ is linearly independent, then $u_n\neq0$ for every $n$, and
   $(e_n)_{n\in I}$ is an orthonormal family with
   $\operatorname{span}\{e_k:k\leq n\}=\operatorname{span}\{x_k:k\leq n\}$ for
   every $n\in I$.
:::

:::{prf:proof}
Write $V_n=\operatorname{span}\{x_k:k\leq n\}$ and $V_0=\{0\}$. We show by
induction on $n$ that $u_n\perp u_j$ for $j<n$ and
$\operatorname{span}\{u_k:k\leq n\}=V_n$. For $j<n$ with $u_j\neq0$, the
induction hypothesis gives
$\langle u_n,u_j\rangle=\langle x_n,u_j\rangle-\frac{\langle
x_n,u_j\rangle}{\|u_j\|^2}\langle u_j,u_j\rangle=0$, and $u_n\perp u_j$ holds
when $u_j=0$. Since $\operatorname{span}\{u_k:k<n\}=V_{n-1}$, the definition
gives $u_n\in x_n+V_{n-1}$ and $x_n\in u_n+V_{n-1}$, so
$\operatorname{span}\{u_k:k\leq n\}=V_{n-1}+\mathbb{F}u_n=V_{n-1}+\mathbb{F}x_n=V_n$.
This proves (1). (2) If the $x_k$ are pairwise orthogonal and $u_k=x_k$ for
$k<n$, then $\langle x_n,u_k\rangle=0$ for $k<n$, so $u_n=x_n$. (3) The $e_n$
are unit vectors, pairwise orthogonal by (1), and each $e_k$ is a nonzero
multiple of $u_k$, while the omitted $u_k$ are zero; so (3) follows from (1).
(4) If $u_n=0$, then $x_n\in V_{n-1}$, which contradicts linear independence;
the rest is (3).
:::

(sec-hilbert-sums)=
## Hilbert sums and completions

:::{prf:definition} Hilbert sums
:label: def-hilbert-sum

Let $(H_i)_{i\in I}$ be a family of inner product spaces over $\mathbb{F}$, for
instance of Hilbert spaces. Their *Hilbert sum*, or $\ell^2$-direct sum,
$\bigoplus_{i\in I}H_i$ is the set of families $x=(x_i)_{i\in I}$ with
$x_i\in H_i$ and $\sum_{i\in I}\|x_i\|^2<\infty$, with the coordinatewise
operations and the inner product $\langle x,y\rangle=\sum_{i\in I}\langle
x_i,y_i\rangle$ (for the convergence of this sum, see also
{prf:ref}`prop-hilbert-sum`). For two spaces one writes $H_1\oplus_2H_2$;
its norm is the norm $(\|x_1\|^2+\|x_2\|^2)^{1/2}$ of $\oplus_2$ (compare
{prf:ref}`prop-direct-sums-banach`). For a set $X$ and an inner product
space $V$, $\ell^2(X,V)$ is the Hilbert sum of copies of $V$ indexed by $X$: the
space of families $(v_x)_{x\in X}$ in $V$ with $\sum_x\|v_x\|^2<\infty$ and
$\langle v,w\rangle=\sum_x\langle v_x,w_x\rangle$. For a set $A$,
$\ell^2(A)=\ell^2(A,\mathbb{F})$, where $\mathbb{F}$ carries the inner product
$\langle a,b\rangle=a\overline{b}$; its inner product is $\langle
a,b\rangle=\sum_\alpha a_\alpha\overline{b_\alpha}$. Then
$\ell^2=\ell^2(\{1,2,3,\dots\})$ (compare {prf:ref}`ex-sequence-spaces`), and
$\mathbb{F}^n=\ell^2(\{1,\dots,n\})$, with $\langle
x,y\rangle=\sum_{k=1}^nx_k\overline{y_k}$.
:::

:::{prf:proposition} Hilbert sums
:label: prop-hilbert-sum

Let $(H_i)_{i\in I}$ be a family of inner product spaces.

1. $\bigoplus_{i\in I}H_i$ is a subspace of $\prod_{i\in I}H_i$. For $x,y$
   in it, the sum $\sum_{i\in I}\langle x_i,y_i\rangle$ converges
   unconditionally, and $\langle x,y\rangle=\sum_{i\in I}\langle x_i,y_i\rangle$
   is an inner product on $\bigoplus_{i\in I}H_i$, with
   $\|x\|=(\sum_{i\in I}\|x_i\|^2)^{1/2}$.
1. If every $H_i$ is a Hilbert space, then $\bigoplus_{i\in I}H_i$ is a
   Hilbert space.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-parallelogram-law`,
$\|x_i+y_i\|^2\leq2\|x_i\|^2+2\|y_i\|^2$, so $x+y$ lies in the Hilbert sum when
$x$ and $y$ do, and so does $\lambda x$. By
{prf:ref}`prop-cauchy-schwarz`,
$|\langle x_i,y_i\rangle|\leq\|x_i\|\,\|y_i\|\leq\frac12(\|x_i\|^2+\|y_i\|^2)$,
so $\sum_i|\langle x_i,y_i\rangle|<\infty$, and the sum converges
unconditionally by {prf:ref}`lem-unconditional-cauchy`, applied in the Banach
space $\mathbb{F}$. Limits of nets of finite sums are linear in the terms and
commute with complex conjugation, so $\langle\cdot,\cdot\rangle$ is linear in
the first variable and $\langle y,x\rangle=\overline{\langle x,y\rangle}$.
Finally $\langle x,x\rangle=\sum_i\|x_i\|^2$, which vanishes only if every
$x_i$ is $0$.
(2) Let $(x^n)$ be a Cauchy sequence in $\bigoplus_iH_i$. Since
$\|x^n_i-x^m_i\|\leq\|x^n-x^m\|$, every $(x^n_i)_n$ is Cauchy in $H_i$, with a
limit $x_i$. Given $\varepsilon>0$, choose $N$ with $\|x^n-x^m\|<\varepsilon$ for
$m,n\geq N$. For a finite $F\subseteq I$ and $n,m\geq N$,
$\sum_{i\in F}\|x^n_i-x^m_i\|^2<\varepsilon^2$; letting $m\to\infty$ and then
taking the supremum over $F$ gives $\sum_i\|x^n_i-x_i\|^2\leq\varepsilon^2$. So
$x^n-x$, and hence $x=x^n-(x^n-x)$, lies in $\bigoplus_iH_i$, and
$\|x^n-x\|\leq\varepsilon$ for $n\geq N$.
:::

:::{prf:example} Hilbert spaces
:label: ex-hilbert-spaces

1. $\mathbb{F}^n$, $\ell^2(A)$ for every set $A$, $\ell^2$, and $\ell^2(X,V)$
   for a set $X$ and a Hilbert space $V$ are Hilbert spaces
   ({prf:ref}`def-hilbert-sum`).
1. For a measure space $(\Omega,\mathcal{M},\mu)$, $L^2(\mu)$ is a Hilbert
   space with $\langle f,g\rangle=\int f\overline{g}\,d\mu$.
1. A subspace of an inner product space is an inner product space with the
   restricted inner product, and a closed subspace of a Hilbert space is a
   Hilbert space.
:::

:::{prf:proof}
(1) $\mathbb{F}$ with $\langle a,b\rangle=a\overline{b}$ is a Hilbert space, so
{prf:ref}`prop-hilbert-sum`(2) applies. (2) For $f,g\in L^2(\mu)$,
Hölder's inequality in {prf:ref}`thm-lp-spaces`, with $p=p'=2$, gives
$f\overline{g}\in L^1(\mu)$. The form is sesquilinear,
$\langle g,f\rangle=\overline{\langle f,g\rangle}$, and
$\langle f,f\rangle=\|f\|_2^2$, which vanishes only for $f=0$ in $L^2(\mu)$;
the space is complete by {prf:ref}`thm-lp-spaces`. (3) The axioms of an inner product survive
restriction, and a closed subset of a complete metric space is complete; the
metric is that of {prf:ref}`prop-inner-product-norm`(1).
:::

:::{prf:proposition} Completion
:label: prop-hilbert-completion

Let $V$ be an inner product space. There are a Hilbert space $H$ and a linear
map $j\colon V\to H$ with $\langle jx,jy\rangle=\langle x,y\rangle$ for all
$x,y\in V$ and $j(V)$ dense in $H$. In particular $j$ is an isometry.
:::

:::{prf:proof}
Let $C$ be the space of Cauchy sequences in $V$, with termwise operations. For
$a=(a_n)$ and $b=(b_n)$ in $C$, the sequences are bounded, and
$\langle a_n,b_n\rangle-\langle a_m,b_m\rangle=\langle a_n-a_m,b_n\rangle
+\langle a_m,b_n-b_m\rangle$, so by {prf:ref}`prop-cauchy-schwarz`
$|\langle a_n,b_n\rangle-\langle a_m,b_m\rangle|\leq\|a_n-a_m\|\,\|b_n\|
+\|a_m\|\,\|b_n-b_m\|$; so
$s(a,b)=\lim_n\langle a_n,b_n\rangle$ exists. It is a semi-inner product on $C$,
since these properties pass to limits. Let $N=\{a\in C:s(a,a)=0\}$ and $H=C/N$,
an inner product space by {prf:ref}`prop-inner-product-norm`(3), with
$\|a+N\|^2=\lim_n\|a_n\|^2$. Let $jx$ be the class of the constant sequence $x$;
then $j$ is linear and $\langle jx,jy\rangle=\langle x,y\rangle$. For $a\in C$,
$\|(a+N)-ja_m\|^2=\lim_n\|a_n-a_m\|^2$, which tends to $0$ as $m\to\infty$; so
$j(V)$ is dense. Let $(\xi_k)$ be a Cauchy sequence in $H$ and choose $v_k\in V$
with $\|\xi_k-jv_k\|<1/k$. Then $\|v_k-v_l\|=\|jv_k-jv_l\|
<1/k+\|\xi_k-\xi_l\|+1/l$, so $v=(v_k)$ lies in $C$, and
$\|(v+N)-jv_k\|^2=\lim_l\|v_l-v_k\|^2\to0$ as $k\to\infty$. Hence
$\|\xi_k-(v+N)\|\leq1/k+\|jv_k-(v+N)\|\to0$, and $H$ is complete.
:::

(sec-orthogonal-projections)=
## Projections and orthogonal complements

:::{prf:theorem} Projection onto a closed convex set
:label: thm-closed-convex-projection

Let $K$ be a nonempty complete convex subset of an inner product space $V$, for
instance a nonempty closed convex subset of a Hilbert space $H$.

1. For every $f\in V$ there is a unique $u\in K$ with
   $\|f-u\|=\operatorname{dist}(f,K)=\inf_{v\in K}\|f-v\|$; write $u=P_Kf$.
1. $u=P_Kf$ is characterised by $u\in K$ and
   $\operatorname{Re}\langle f-u,v-u\rangle\leq0$ for all $v\in K$.
1. $\|P_Kf_1-P_Kf_2\|\leq\|f_1-f_2\|$ for $f_1,f_2\in V$.
1. If $K=M$ is a subspace, $u=P_Mf$ is characterised by $u\in M$ and
   $f-u\perp M$, and $P_M$ is a linear operator, the *orthogonal
   projection* onto $M$ (compare {prf:ref}`def-orthogonal-projection`).
:::

:::{prf:proof}
(1) Let $d=\operatorname{dist}(f,K)$ and $v_n\in K$ with
$d_n=\|f-v_n\|\to d$. The parallelogram law
({prf:ref}`prop-parallelogram-law`) for $f-v_n$ and $f-v_m$, together
with $(v_n+v_m)/2\in K$, gives
$\|(v_n-v_m)/2\|^2=\frac12(d_n^2+d_m^2)-\|f-(v_n+v_m)/2\|^2
\leq\frac12(d_n^2+d_m^2)-d^2$, which tends to $0$. So $(v_n)$ is a Cauchy
sequence in $K$; its limit $u\in K$ satisfies $\|f-u\|=d$. If $u'\in K$ is a
second nearest point, the same inequality for $u,u'$ gives
$\|(u-u')/2\|^2\leq\frac12(d^2+d^2)-d^2=0$.
(2) Let $u$ be the nearest point and $v\in K$. For $t\in(0,1]$ the point
$(1-t)u+tv$ lies in $K$, and by {prf:ref}`prop-polarization`(1)
$\|f-u\|^2\leq\|(f-u)-t(v-u)\|^2=\|f-u\|^2-2t\operatorname{Re}\langle
f-u,v-u\rangle+t^2\|v-u\|^2$. Hence $2\operatorname{Re}\langle f-u,v-u\rangle\leq
t\|v-u\|^2$, and $t\to0$ gives the inequality. Conversely, if $u\in K$ satisfies
it, then $\|f-v\|^2=\|f-u\|^2-2\operatorname{Re}\langle
f-u,v-u\rangle+\|v-u\|^2\geq\|f-u\|^2$ for all $v\in K$.
(3) Let $u_k=P_Kf_k$. By (2),
$\operatorname{Re}\langle f_1-u_1,u_2-u_1\rangle\leq0$ and
$\operatorname{Re}\langle f_2-u_2,u_1-u_2\rangle\leq0$. Adding,
$\operatorname{Re}\langle(f_1-f_2)-(u_1-u_2),u_2-u_1\rangle\leq0$, that is,
$\|u_1-u_2\|^2\leq\operatorname{Re}\langle f_1-f_2,u_1-u_2\rangle
\leq\|f_1-f_2\|\,\|u_1-u_2\|$ by {prf:ref}`prop-cauchy-schwarz`.
(4) If $u=P_Mf$ and $w\in M$, then (2) with $v=u\pm w$ gives
$\operatorname{Re}\langle f-u,w\rangle=0$, and with $iw$ in place of $w$ also
$\operatorname{Im}\langle f-u,w\rangle=\operatorname{Re}\langle f-u,iw\rangle=0$
when $\mathbb{F}=\mathbb{C}$; so $f-u\perp M$. Conversely, if $u\in M$ and
$f-u\perp M$, then $\operatorname{Re}\langle f-u,v-u\rangle=0$ for $v\in M$, and
$u=P_Mf$ by (2). If $u=P_Mf$ and
$u'=P_Mf'$, then $u+\lambda u'\in M$ and $(f+\lambda f')-(u+\lambda u')\perp M$,
so $P_M(f+\lambda f')=u+\lambda u'$ by this characterisation; and
$\|P_Mf\|\leq\|f\|$ by (3), since $P_M0=0$. So $P_M$ is a bounded linear
operator on $V$.
:::

:::{prf:proposition} Orthogonal complements
:label: prop-orthogonal-complement

Let $M$ be a complete subspace of an inner product space $V$, for instance a
closed subspace of a Hilbert space.

1. Every $x\in V$ is $x=y+z$ for unique $y\in M$ and $z\in M^\perp$; then
   $\|x\|^2=\|y\|^2+\|z\|^2$, and $y$ is the point of $M$ nearest to $x$. So
   $M\cap M^\perp=\{0\}$ and $M+M^\perp=V$.
1. $M^{\perp\perp}=M$.
1. $M^\perp=\{0\}$ if and only if $M=V$.
1. If $H$ is a Hilbert space and $S$ is a subspace of $H$, then
   $S^{\perp\perp}=\overline{S}$; and $S$ is dense in $H$ if and only if
   $S^\perp=\{0\}$.
:::

:::{prf:proof}
(1) $M$ is nonempty, complete, and convex; let $y=P_Mx$ be the nearest point of
{prf:ref}`thm-closed-convex-projection` and $z=x-y$, which lies in
$M^\perp$ by {prf:ref}`thm-closed-convex-projection`(4). If $x=y'+z'$ is a
second such decomposition, then $y-y'=z'-z\in M\cap M^\perp=\{0\}$ by
{prf:ref}`prop-orthogonality`(2). Since $y\perp z$,
$\|x\|^2=\|y\|^2+\|z\|^2$ by {prf:ref}`prop-polarization`(1).
(2) $M\subseteq M^{\perp\perp}$ by {prf:ref}`prop-orthogonality`(1). If
$x\in M^{\perp\perp}$, write $x=y+z$ as in (1); then $z=x-y\in M^{\perp\perp}$,
since $M^{\perp\perp}$ is a subspace containing $M$, and $z\in M^\perp$, so
$z=0$ by {prf:ref}`prop-orthogonality`(2) and $x\in M$.
(3) If $M^\perp=\{0\}$, then every $x$ equals $y+0$ with $y\in M$; and
$V^\perp=\{0\}$ by {prf:ref}`prop-orthogonality`(2).
(4) $\overline{S}$ is a closed subspace of $H$, hence complete, and
$S^\perp=\overline{S}^\perp$ by {prf:ref}`prop-orthogonality`(1). By (2)
applied to $\overline{S}$, $S^{\perp\perp}=\overline{S}^{\perp\perp}=\overline{S}$,
and by (3), $\overline{S}=H$ if and only if $S^\perp=\overline{S}^\perp=\{0\}$.
:::

:::{prf:definition} Orthogonal projection
:label: def-orthogonal-projection

Let $M$ be a subspace of an inner product space $V$ such that every $x\in V$ can
be written $x=y+z$ with $y\in M$ and $z\in M^\perp$; one says that $M$
*admits an orthogonal projection*. By
{prf:ref}`prop-orthogonal-complement`(1) this holds when $M$ is complete,
in particular when $M$ is a closed subspace of a Hilbert space. Since
$M\cap M^\perp=\{0\}$ ({prf:ref}`prop-orthogonality`(2)), $y$ is
unique, and the *orthogonal projection* onto $M$ is the map
$P_M\colon V\to V$, $P_Mx=y$.
:::

:::{prf:proposition} Orthogonal projections
:label: prop-orthogonal-projection

Let $M$ be a subspace of an inner product space $V$ that admits an orthogonal
projection $P=P_M$, for instance a complete subspace.

1. $P$ is linear, and $\|x\|^2=\|Px\|^2+\|x-Px\|^2$ for $x\in V$. So
   $P\in B(V)$ with $\|P\|\leq1$, and $\|P\|=1$ if $M\neq\{0\}$.
1. $P^2=P$, $M=\operatorname{ran}P=\{x:Px=x\}$, and $\ker P=M^\perp$.
1. $\|x-Px\|=\inf_{y\in M}\|x-y\|$, and $Px$ is the only point of $M$ at
   this distance from $x$; for complete $M$, $P$ is the map $P_M$ of
   {prf:ref}`thm-closed-convex-projection`.
1. $\langle Px,y\rangle=\langle x,Py\rangle=\langle Px,Py\rangle$ for
   $x,y\in V$; in particular $\langle Px,x\rangle=\|Px\|^2$.
1. $M^\perp$ admits an orthogonal projection, and $P_{M^\perp}=I-P$.
1. Conversely, a linear map $Q\colon V\to V$ with $Q^2=Q$ and $\langle
  Qx,y\rangle=\langle x,Qy\rangle$ for all $x,y$ is the orthogonal projection
   onto its range, which admits an orthogonal projection.
1. Let $N$ be another subspace of $V$ that admits an orthogonal projection.
   If $M\subseteq N$, then $P_MP_N=P_NP_M=P_M$. Moreover $P_MP_N=0$ if and only
   if $M\perp N$.
:::

:::{prf:proof}
(1) If $x=Px+(x-Px)$ and $x'=Px'+(x'-Px')$, then
$x+\lambda x'=(Px+\lambda Px')+((x-Px)+\lambda(x'-Px'))$ is a decomposition as
in {prf:ref}`def-orthogonal-projection`, since $M$ and $M^\perp$ are
subspaces; by uniqueness $P(x+\lambda x')=Px+\lambda Px'$. As $Px\perp x-Px$,
{prf:ref}`prop-polarization`(1) gives the identity, hence
$\|Px\|\leq\|x\|$; and $Py=y$ for $y\in M$, by (2).
(2) For $y\in M$, $y=y+0$ is the decomposition, so $Py=y$; hence $P^2=P$ and
$\operatorname{ran}P=M=\{x:Px=x\}$. Also $Px=0$ if and only if $x=0+x$ with
$x\in M^\perp$.
(3) For $y\in M$, $x-y=(x-Px)+(Px-y)$ with $x-Px\perp Px-y$, so
$\|x-y\|^2=\|x-Px\|^2+\|Px-y\|^2$, which is minimal exactly for $y=Px$. For
complete $M$, this is the nearest point of
{prf:ref}`thm-closed-convex-projection`(1).
(4) $\langle Px,y\rangle=\langle Px,Py\rangle+\langle Px,y-Py\rangle
=\langle Px,Py\rangle$ and $\langle x,Py\rangle=\langle Px,Py\rangle+\langle
x-Px,Py\rangle=\langle Px,Py\rangle$, because $M\perp M^\perp$; take $y=x$.
(5) $x=(x-Px)+Px$ with $x-Px\in M^\perp$ and $Px\in M\subseteq M^{\perp\perp}$
({prf:ref}`prop-orthogonality`(1)); so $P_{M^\perp}x=x-Px$.
(6) Let $R=\operatorname{ran}Q$. For $x\in V$, $Qx\in R$, and for every $y$,
$\langle x-Qx,Qy\rangle=\langle Q(x-Qx),y\rangle=\langle Qx-Q^2x,y\rangle=0$;
so $x=Qx+(x-Qx)$ with $x-Qx\in R^\perp$, and $P_Rx=Qx$.
(7) If $M\subseteq N$, then $P_Mx\in M\subseteq N$, so $P_NP_Mx=P_Mx$ by (2);
and $x-P_Nx\in N^\perp\subseteq M^\perp$
({prf:ref}`prop-orthogonality`(1)), so $P_M(x-P_Nx)=0$ by (2), that is,
$P_MP_Nx=P_Mx$. If $M\perp N$, then $N\subseteq M^\perp=\ker P_M$, so
$P_MP_N=0$. Conversely, if $P_MP_N=0$ and $y\in N$, then
$P_My=P_MP_Ny=0$, so $y\in M^\perp$.
:::

:::{prf:proposition} Increasing sequences of subspaces
:label: prop-projection-limits

Let $M_1\subseteq M_2\subseteq\cdots$ be closed subspaces of a Hilbert space
$H$ and $M$ the closure of $\bigcup_nM_n$. Then $P_{M_n}x\to P_Mx$ for every
$x\in H$. In particular, if $\bigcup_nM_n$ is dense in $H$, then
$P_{M_n}x\to x$ for every $x\in H$.
:::

:::{prf:proof}
The union of the increasing sequence of subspaces $M_n$ is a subspace, so $M$ is
a closed subspace, and all these subspaces admit orthogonal projections. Let
$y=P_Mx$ and $\varepsilon>0$, and choose $N$ and $z\in M_N$ with
$\|y-z\|<\varepsilon$. For $n\geq N$, $x-y\in M^\perp\subseteq M_n^\perp$
({prf:ref}`prop-orthogonality`(1)), so
$P_{M_n}x=P_{M_n}y$ by {prf:ref}`prop-orthogonal-projection`(2), and
$\|P_{M_n}x-y\|=\|P_{M_n}y-y\|\leq\|z-y\|<\varepsilon$ by
{prf:ref}`prop-orthogonal-projection`(3), since $z\in M_n$. If
$\bigcup_nM_n$ is dense, then $M=H$ and $P_Mx=x$.
:::

:::{prf:proposition} Reflections
:label: prop-reflection

Let $M$ be a subspace of an inner product space $V$ that admits an orthogonal
projection, and $R_M=2P_M-I$, the *reflection* in $M$.

1. $R_M$ is an isometric isomorphism of $V$ onto $V$ with $R_M^2=I$.
1. $R_Mx=x$ if and only if $x\in M$; $R_Mx=-x$ for $x\in M^\perp$; and
   $R_{M^\perp}=-R_M$.
1. Let $\mathbb{F}=\mathbb{R}$, let $v,w\in V$ with $\|v\|=\|w\|$, and
   $L=\operatorname{span}\{v-w\}$. Then $L^\perp$ admits an orthogonal
   projection and $R_{L^\perp}v=w$.
:::

:::{prf:proof}
Write $P=P_M$. (1) $R_M$ is linear and $R_M^2=4P^2-4P+I=I$ by
{prf:ref}`prop-orthogonal-projection`(2), so $R_M$ is onto. As
$R_Mx=Px-(x-Px)$ with $Px\perp x-Px$, {prf:ref}`prop-polarization`(1)
gives $\|R_Mx\|^2=\|Px\|^2+\|x-Px\|^2=\|x\|^2$.
(2) $R_Mx=x$ if and only if $Px=x$, that is, $x\in M$; for $x\in M^\perp$,
$Px=0$; and $R_{M^\perp}=2(I-P)-I=-R_M$ by
{prf:ref}`prop-orthogonal-projection`(5).
(3) $L$ is finite-dimensional, hence complete
({prf:ref}`thm-finite-dimensional-norms`), so it admits an orthogonal
projection ({prf:ref}`prop-orthogonal-complement`(1)), and so does
$L^\perp$ by {prf:ref}`prop-orthogonal-projection`(5). If $v=w$, then
$L^\perp=V$ and $R_V=I$. Otherwise let $u=v-w$. Since $\|v\|=\|w\|$ and
$\mathbb{F}=\mathbb{R}$, $\|u\|^2=2\|v\|^2-2\langle v,w\rangle
=2\langle v,u\rangle$. The vector $\frac12u\in L$ satisfies $\langle
v-\frac12u,u\rangle=0$, so $P_Lv=\frac12u$, and by (2)
$R_{L^\perp}v=-R_Lv=v-2P_Lv=v-u=w$.
:::

:::{prf:proposition} Orthogonal decomposition
:label: prop-orthogonal-decomposition

Let $M$ be a subspace of an inner product space $V$ that admits an orthogonal
projection, for instance a complete subspace.

1. The map $x\mapsto(P_Mx,x-P_Mx)$ is an isometric isomorphism of $V$ onto
   $M\oplus_2M^\perp$, with inverse $(y,z)\mapsto y+z$, and it preserves inner
   products.
1. If $V=H$ is a Hilbert space and $M$ is closed, then $z\mapsto z+M$ is an
   isometric isomorphism of $M^\perp$ onto the quotient Banach space $H/M$ of
   {prf:ref}`prop-quotient-space`. So $H/M$ is a Hilbert space for the
   inner product $\langle x+M,y+M\rangle=\langle x-P_Mx,y-P_My\rangle$, whose
   norm is the quotient norm.
:::

:::{prf:proof}
(1) The map is linear by {prf:ref}`prop-orthogonal-projection`(1),
$(y,z)\mapsto y+z$ is inverse to it by the uniqueness of the decomposition, and
$\|P_Mx\|^2+\|x-P_Mx\|^2=\|x\|^2$ by
{prf:ref}`prop-orthogonal-projection`(1). An isometric linear map
preserves inner products ({prf:ref}`prop-polarization`(3)); the inner
product of $M\oplus_2M^\perp$ is that of {prf:ref}`prop-hilbert-sum`.
(2) For $z\in M^\perp$, $P_Mz=0$, so by
{prf:ref}`prop-orthogonal-projection`(3)
$\|z+M\|=\inf_{m\in M}\|z-m\|=\|z-P_Mz\|=\|z\|$. The map is linear, and onto
because $x+M=(x-P_Mx)+M$ with $x-P_Mx\in M^\perp$. Its inverse is
$x+M\mapsto x-P_Mx$, so the inner product of $M^\perp$ transported to $H/M$ is
the stated one; its norm is the quotient norm, and $H/M$ is complete by
{prf:ref}`prop-quotient-space`.
:::

:::{prf:proposition} Orthogonal families of subspaces
:label: prop-orthogonal-family

Let $(M_i)_{i\in I}$ be closed subspaces of a Hilbert space $H$ with $M_i\perp
M_j$ for $i\neq j$.

1. For $x_i\in M_i$, $\sum_{i\in I}x_i$ converges unconditionally if and only
   if $\sum_{i\in I}\|x_i\|^2<\infty$, and then
   $\|\sum_ix_i\|^2=\sum_i\|x_i\|^2$.
1. The map $U\colon\bigoplus_{i\in I}M_i\to H$, $U(x_i)_i=\sum_ix_i$, is a
   linear isometry that preserves inner products, and its range is the closed
   linear span of $\bigcup_iM_i$.
1. If $\bigcup_iM_i$ spans a dense subspace of $H$, then $U$ is an isometric
   isomorphism of $\bigoplus_{i\in I}M_i$ onto $H$.
:::

:::{prf:proof}
Write $s_F=\sum_{i\in F}x_i$ for finite $F\subseteq I$; by
{prf:ref}`prop-orthogonality`(3), $\|s_F\|^2=\sum_{i\in F}\|x_i\|^2$.
(1) If $\sum_i\|x_i\|^2<\infty$, choose for $\varepsilon>0$ a finite $F_0$ with
$\sum_{i\in F_0}\|x_i\|^2>\sum_i\|x_i\|^2-\varepsilon^2$; then
$\|s_F\|<\varepsilon$ for finite $F$ disjoint from $F_0$, and the sum converges
unconditionally by {prf:ref}`lem-unconditional-cauchy`. Conversely, if
$s_F\to x$, choose a finite $F_0$ with $\|s_G-x\|\leq1$ for finite $G\supseteq
F_0$. For every finite $F$, $s_{F\cup F_0}=s_F+s_{F_0\setminus F}$ with
orthogonal terms, so $\sum_{i\in F}\|x_i\|^2=\|s_F\|^2\leq\|s_{F\cup
F_0}\|^2\leq(\|x\|+1)^2$, and $\sum_i\|x_i\|^2<\infty$. In both cases
$\|x\|^2=\lim_F\|s_F\|^2=\sum_i\|x_i\|^2$, as the finite partial sums of
$(\|x_i\|^2)$ increase to their supremum.
(2) By (1), $U$ is defined and isometric, and it is linear because limits of
nets are; it preserves inner products by
{prf:ref}`prop-polarization`(3). Its range contains
$\operatorname{span}\bigcup_iM_i$ and consists of limits of elements of this
span. The $M_i$ are complete, as closed subspaces of $H$, so
$\bigoplus_iM_i$ is complete by {prf:ref}`prop-hilbert-sum`(2); its
isometric image is complete, hence closed, and equals the closed linear span.
(3) The closed linear span is then $H$.
:::

(sec-orthonormal-bases)=
## Orthonormal bases and dimension

:::{prf:theorem} Orthonormal families
:label: thm-orthonormal-sets

Let $\{e_\alpha:\alpha\in A\}$ be an orthonormal family in a Hilbert space $H$
and $M$ its closed linear span.

1. (Bessel's inequality) $\sum_\alpha|\langle x,e_\alpha\rangle|^2\leq\|x\|^2$
   for $x\in H$.
1. If $\sum_\alpha|a_\alpha|^2<\infty$, then $\sum_\alpha a_\alpha e_\alpha$
   converges unconditionally to a vector $x$ with
   $\|x\|^2=\sum_\alpha|a_\alpha|^2$ and $\langle x,e_\alpha\rangle=a_\alpha$.
1. $Px=\sum_\alpha\langle x,e_\alpha\rangle e_\alpha$ is the orthogonal
   projection onto $M$, $\ker P=M^\perp$, and $H=M+M^\perp$.
1. (Parseval's identity) $\|y\|^2=\sum_\alpha|\langle y,e_\alpha\rangle|^2$
   for $y\in M$.
:::

:::{prf:proof}
(1) For a finite $F\subseteq A$ let $y=\sum_{\alpha\in F}\langle
x,e_\alpha\rangle e_\alpha$. Then $\langle x-y,e_\beta\rangle=0$ for $\beta\in
F$, so $x-y\perp y$, and by {prf:ref}`prop-polarization`(1)
and {prf:ref}`prop-orthogonality`(3)
$\|x\|^2=\|x-y\|^2+\|y\|^2\geq\sum_{\alpha\in F}|\langle x,e_\alpha\rangle|^2$.
Take the supremum over $F$.
(2) The lines $\mathbb{F}e_\alpha$ are closed
({prf:ref}`thm-finite-dimensional-norms`) and pairwise orthogonal, and
$\|a_\alpha e_\alpha\|=|a_\alpha|$; so
{prf:ref}`prop-orthogonal-family`(1) gives the convergence and the norm.
For $F\ni\beta$, $\langle\sum_{\alpha\in F}a_\alpha e_\alpha,e_\beta\rangle
=a_\beta$, and $\langle x,e_\beta\rangle=a_\beta$ follows by continuity of the
inner product ({prf:ref}`prop-inner-product-norm`(2)).
(3) By (1) and (2), $Px$ is defined; it lies in $M$, as a limit of vectors of
$\operatorname{span}\{e_\alpha\}$, and $\langle x-Px,e_\beta\rangle=\langle
x,e_\beta\rangle-\langle x,e_\beta\rangle=0$ for all $\beta$. So
$x-Px\in\{e_\alpha\}^\perp=M^\perp$ ({prf:ref}`prop-orthogonality`(1)),
and $P=P_M$, where $M$ is complete. Then $\ker P=M^\perp$ by
{prf:ref}`prop-orthogonal-projection`(2), and $H=M+M^\perp$ by
{prf:ref}`prop-orthogonal-complement`(1).
(4) For $y\in M$, $y=P_My=\sum_\alpha\langle y,e_\alpha\rangle e_\alpha$, and
(2) gives $\|y\|^2=\sum_\alpha|\langle y,e_\alpha\rangle|^2$.
:::

:::{prf:theorem} Orthonormal bases
:label: thm-orthonormal-basis-characterisation

Let $\{e_\alpha:\alpha\in A\}$ be an orthonormal family in a Hilbert space $H$.
The following are equivalent:

1. $\{e_\alpha\}$ is an orthonormal basis of $H$;
1. the set $\{e_\alpha:\alpha\in A\}$ is a maximal orthonormal subset of
   $H$;
1. the only vector orthogonal to every $e_\alpha$ is $0$;
1. $x=\sum_\alpha\langle x,e_\alpha\rangle e_\alpha$ for every $x\in H$;
1. $\|x\|^2=\sum_\alpha|\langle x,e_\alpha\rangle|^2$ for every $x\in H$;
1. $\langle x,y\rangle=\sum_\alpha\langle x,e_\alpha\rangle
  \overline{\langle y,e_\alpha\rangle}$ for all $x,y\in H$, the sum converging
   unconditionally.

If they hold, then $x\mapsto(\langle x,e_\alpha\rangle)_{\alpha\in A}$ is an
isometric isomorphism of $H$ onto $\ell^2(A)$ that preserves inner products and
maps $e_\alpha$ to the family that is $1$ at $\alpha$ and $0$ elsewhere; and if
$A=\{1,2,3,\dots\}$, then $(e_n)$ is an unconditional basis of $H$ with
biorthogonal functionals $x\mapsto\langle x,e_n\rangle$. In particular, if
$(e_n)$ is an orthonormal basis, then $u=\sum_n\langle u,e_n\rangle e_n$ for
every $u\in H$, and every square summable sequence of coefficients occurs.
:::

:::{prf:proof}
Let $M$ be the closed linear span of the $e_\alpha$; by
{prf:ref}`prop-orthogonality`(1), $\{e_\alpha\}^\perp=M^\perp$.
(1)$\Leftrightarrow$(3): if $M=H$, then $M^\perp=\{0\}$ by
{prf:ref}`prop-orthogonality`(2); if $M^\perp=\{0\}$, then $M=H$ by
{prf:ref}`prop-orthogonal-complement`(3).
(2)$\Leftrightarrow$(3): a nonzero $x\perp\{e_\alpha\}$ gives the larger
orthonormal set $\{e_\alpha\}\cup\{x/\|x\|\}$; conversely, a vector of a larger
orthonormal set is a unit vector orthogonal to every $e_\alpha$.
(1)$\Rightarrow$(4): $P_M=I$, and {prf:ref}`thm-orthonormal-sets`(3)
applies. (4)$\Rightarrow$(5) by {prf:ref}`thm-orthonormal-sets`(2), and
(5)$\Rightarrow$(3) because $\|x\|=0$ if $x\perp\{e_\alpha\}$.
(4)$\Rightarrow$(6): the sum converges unconditionally by
{prf:ref}`lem-unconditional-cauchy`, since
$|\langle x,e_\alpha\rangle\overline{\langle y,e_\alpha\rangle}|
\leq\frac12(|\langle x,e_\alpha\rangle|^2+|\langle y,e_\alpha\rangle|^2)$ and by
Bessel's inequality; and $\langle\sum_{\alpha\in F}\langle x,e_\alpha\rangle
e_\alpha,y\rangle=\sum_{\alpha\in F}\langle x,e_\alpha\rangle\langle
e_\alpha,y\rangle$ tends to $\langle x,y\rangle$ by continuity of the inner
product ({prf:ref}`prop-inner-product-norm`(2)).
(6)$\Rightarrow$(5): take $y=x$.

Assume (1) to (6). By Bessel's inequality the map $Ux=(\langle
x,e_\alpha\rangle)_\alpha$ goes into $\ell^2(A)$; it is linear, preserves inner
products by (6), and is onto by {prf:ref}`thm-orthonormal-sets`(2), which
also gives the second statement of the last sentence; $Ue_\beta$ is the family
$(\delta_{\alpha\beta})_\alpha$. Let $A=\{1,2,3,\dots\}$. Then $H$ is
infinite-dimensional, since the $e_n$ are linearly independent
({prf:ref}`prop-orthogonality`(3)). If a sum converges unconditionally
to $x$, then for every bijection $\pi$ of $A$ the series
$\sum_nx_{\pi(n)}$ converges to $x$: given a finite $F_0$ with
$\|x-\sum_{\alpha\in F}x_\alpha\|<\varepsilon$ for finite $F\supseteq F_0$, the
set $\{\pi(1),\dots,\pi(m)\}$ contains $F_0$ for large $m$. So by (4) the series
$\sum_n\langle x,e_n\rangle e_n$ converges to $x$ in every order. If
$x=\sum_na_ne_n$ in norm, then $\langle x,e_k\rangle=a_k$ by continuity of the
inner product; so the expansion is unique, and $(e_n)$ is a basis in the sense
of {prf:ref}`def-schauder-basis`, with the biorthogonal functionals
$x\mapsto\langle x,e_n\rangle$, which are bounded by
{prf:ref}`prop-cauchy-schwarz`. It is unconditional in the sense of
{prf:ref}`def-unconditional-convergence`
and {prf:ref}`def-unconditional-basis`.
:::

:::{prf:theorem} Existence of orthonormal bases
:label: thm-orthonormal-basis-existence

1. Every orthonormal subset of an inner product space $V$ is contained in a
   maximal orthonormal subset of $V$.
1. Every orthonormal subset of a Hilbert space $H$ is contained in an
   orthonormal basis of $H$. In particular every Hilbert space has an orthonormal
   basis, by Zorn's lemma.
1. Every finite-dimensional inner product space $V$ is a Hilbert space and
   has a finite orthonormal basis, which is a basis of the vector space $V$.
:::

:::{prf:proof}
(1) Let $S$ be orthonormal. The orthonormal subsets of $V$ containing $S$,
ordered by inclusion, form a nonempty family in which every chain has an upper
bound, its union: two vectors of the union lie in a common member of the chain.
By Zorn's lemma there is a maximal element, which is maximal among all
orthonormal subsets of $V$.
(2) By the implication from (2) to (1) in
{prf:ref}`thm-orthonormal-basis-characterisation`, a maximal orthonormal
subset of $H$ is an orthonormal basis; start from $S=\emptyset$ for the last
statement.
(3) $V$ is complete by {prf:ref}`thm-finite-dimensional-norms`, as a normed
space by {prf:ref}`prop-inner-product-norm`(1). An orthonormal basis of
$V$, which exists by (2), is linearly independent
({prf:ref}`prop-orthogonality`(3)), hence finite; its span is
finite-dimensional, hence closed ({prf:ref}`thm-finite-dimensional-norms`),
so it equals its closed span $V$.
:::

:::{prf:corollary} Separable Hilbert spaces
:label: cor-separable-orthonormal-basis

Every separable Hilbert space has a countable orthonormal basis, obtained by the
Gram–Schmidt process.
:::

:::{prf:proof}
Let $\{x_n:n\geq1\}$ be dense in $H$ (if $H=\{0\}$, the empty family is an
orthonormal basis). The Gram–Schmidt process ({prf:ref}`thm-gram-schmidt`(3))
gives a countable orthonormal family whose linear span is
$\operatorname{span}\{x_n\}$, which is dense; so its closed linear span is $H$.
:::

:::{prf:proposition} Dimension
:label: prop-hilbert-dimension

All orthonormal bases of a Hilbert space $H$ have the same cardinality, the
*dimension* of $H$, and two Hilbert spaces are isometrically isomorphic,
that is, *unitarily equivalent*, if and only if they have the same
dimension. In particular every separable infinite-dimensional Hilbert space is
isometric to $\ell^2$. For Hilbert spaces $H$ and $K$, the direct sum
$H\oplus_2K$ is a Hilbert space in which $H$ and $K$ are orthogonal
complements.
:::

:::{prf:proof}
Let $\{e_\alpha:\alpha\in A\}$ and $\{f_\beta:\beta\in B\}$ be orthonormal
bases of $H$. If $A$ is finite with $n$ elements, then
$\operatorname{span}\{e_\alpha\}$ is closed
({prf:ref}`thm-finite-dimensional-norms`), so it is $H$, and the $e_\alpha$
form a basis of the vector space $H$ ({prf:ref}`prop-orthogonality`(3));
then the linearly independent family $\{f_\beta\}$ has at most $n$ elements,
and by the same argument exactly $n$. Let $A$ and $B$ be infinite. For
$\beta\in B$, Bessel's inequality ({prf:ref}`thm-orthonormal-sets`(1)) shows
that fewer than $k$ indices $\alpha$ have $|\langle
f_\beta,e_\alpha\rangle|^2>1/k$, so
$A_\beta=\{\alpha:\langle f_\beta,e_\alpha\rangle\neq0\}$ is countable. Every
$\alpha$ lies in some $A_\beta$, for otherwise $e_\alpha\neq0$ would be
orthogonal to every $f_\beta$, against
{prf:ref}`thm-orthonormal-basis-characterisation`(3). Hence
$|A|\leq|B|\cdot\aleph_0=|B|$, and symmetrically $|B|\leq|A|$. By
{prf:ref}`thm-orthonormal-basis-existence`(2) the dimension is defined.

If $H$ and $K$ have orthonormal bases indexed by $A$ and $B$ and $\sigma\colon
A\to B$ is a bijection, then
{prf:ref}`thm-orthonormal-basis-characterisation` gives isometric
isomorphisms $H\to\ell^2(A)$ and $K\to\ell^2(B)$, and $(a_\alpha)_\alpha\mapsto
(a_{\sigma^{-1}(\beta)})_\beta$ is one of $\ell^2(A)$ onto $\ell^2(B)$; so $H$
and $K$ are isometrically isomorphic. Conversely, an isometric isomorphism
$U\colon H\to K$ preserves inner products
({prf:ref}`prop-polarization`(3)), so it maps an orthonormal basis of $H$
to an orthonormal family whose closed linear span is $U(H)=K$. A separable
infinite-dimensional Hilbert space has a countable orthonormal basis
({prf:ref}`cor-separable-orthonormal-basis`), which is infinite by the
finite case above, so the space is isometrically isomorphic to
$\ell^2(\{1,2,3,\dots\})=\ell^2$. Finally, $H\oplus_2K$ is a Hilbert space by
{prf:ref}`prop-hilbert-sum`(2); $H\oplus0$ and $0\oplus K$ are closed
subspaces, and $\langle(x,y),(h,0)\rangle=\langle x,h\rangle$ vanishes for all
$h\in H$ if and only if $x=0$, so $(H\oplus0)^\perp=0\oplus K$, and similarly
$(0\oplus K)^\perp=H\oplus0$.
:::

(sec-hilbert-functionals-forms)=
## Functionals, forms, and tensor products

:::{prf:theorem} Riesz–Fréchet representation theorem
:label: thm-riesz-frechet

Let $V$ be an inner product space. For $y\in V$ the functional
$f_y(x)=\langle x,y\rangle$ lies in $V^*$ with $\|f_y\|=\|y\|$, and $y\mapsto
f_y$ is a conjugate linear isometry of $V$ into $V^*$. If $V=H$ is a Hilbert
space, then for every $f\in H^*$ there is a unique $y\in H$ with
$f(x)=\langle x,y\rangle$ for all $x\in H$, and $\|y\|=\|f\|$. The map $f\mapsto
y$ is a conjugate linear isometry of $H^*$ onto $H$, and $H^*$ is a Hilbert
space for the transported inner product $\langle f_y,f_z\rangle=\langle
z,y\rangle$.
:::

:::{prf:proof}
$f_y$ is linear, and $|f_y(x)|\leq\|x\|\,\|y\|$ by
{prf:ref}`prop-cauchy-schwarz`, while $f_y(y)=\|y\|^2$; so
$\|f_y\|=\|y\|$. Since $\langle x,y+\lambda z\rangle=\langle
x,y\rangle+\overline{\lambda}\langle x,z\rangle$, the map $y\mapsto f_y$ is
conjugate linear, and it is isometric. Let $V=H$ be complete and $f\in H^*$,
$f\neq0$ (for $f=0$ take $y=0$). Its kernel $N$ is a closed subspace different
from $H$, so $N^\perp\neq\{0\}$ by
{prf:ref}`prop-orthogonal-complement`(3); choose $z\in N^\perp$ nonzero.
Then $f(z)\neq0$, as $N\cap N^\perp=\{0\}$, and we may take $f(z)=1$. For $x\in
H$, $x-f(x)z\in N$, so $\langle x,z\rangle=f(x)\|z\|^2$, and $y=z/\|z\|^2$
satisfies $f=f_y$. If $f_y=f_{y'}$, then $y-y'\in H^\perp=\{0\}$
({prf:ref}`prop-orthogonality`(2)). So $f\mapsto y$ is the inverse of
$y\mapsto f_y$, a conjugate linear isometry of $H^*$ onto $H$. The form
$\langle f_y,f_z\rangle=\langle z,y\rangle$ is then linear in $f_y$, since
$\lambda f_y=f_{\overline{\lambda}y}$, conjugate symmetric, and positive
definite, with $\langle f_y,f_y\rangle=\|y\|^2=\|f_y\|^2$; so its norm is the
norm of $H^*$, which is complete because $H$ is.
:::

:::{prf:proposition} Bounded sesquilinear forms
:label: prop-bounded-sesquilinear-forms

Let $H$ be a Hilbert space and $b\colon H\times H\to\mathbb{F}$ a map, linear in
the first variable and conjugate linear in the second, with $|b(x,y)|\leq
C\|x\|\,\|y\|$ for some constant $C$ and all $x,y$. Then there is a unique
$A\in B(H)$ with $b(x,y)=\langle x,Ay\rangle$ for all $x,y\in H$.
:::

:::{prf:proof}
For fixed $y$, $x\mapsto b(x,y)$ is a linear functional of norm at most
$C\|y\|$, so by {prf:ref}`thm-riesz-frechet` there is a unique $Ay\in H$ with
$b(x,y)=\langle x,Ay\rangle$ for all $x$, and $\|Ay\|\leq C\|y\|$. Since
$\langle x,A(y+\lambda y')\rangle=b(x,y)+\overline{\lambda}b(x,y')=\langle
x,Ay+\lambda Ay'\rangle$ for all $x$, uniqueness gives
$A(y+\lambda y')=Ay+\lambda Ay'$. So $A\in B(H)$, and $A$ is unique because each
$Ay$ is.
:::

:::{prf:theorem} Lax–Milgram theorem
:label: thm-lax-milgram

Let $H$ be a real Hilbert space and $a\colon H\times H\to\mathbb{R}$ a bilinear
map that is bounded, $|a(u,v)|\leq C\|u\|\,\|v\|$, and coercive,
$a(v,v)\geq\alpha\|v\|^2$, for some constants $C$ and $\alpha>0$ and all
$u,v\in H$.

1. There is a unique $A\in B(H)$ with $a(u,v)=\langle Au,v\rangle$ for all
   $u,v\in H$, and $A$ is an isomorphism of $H$ onto $H$.
1. For every $\varphi\in H^*$ there is a unique $u\in H$ with
   $a(u,v)=\varphi(v)$ for all $v\in H$.
:::

:::{prf:proof}
(1) Over $\mathbb{R}$, $b(x,y)=a(y,x)$ is bounded and linear in each variable,
so {prf:ref}`prop-bounded-sesquilinear-forms` gives a unique $A\in B(H)$
with $a(y,x)=\langle x,Ay\rangle=\langle Ay,x\rangle$. By
{prf:ref}`prop-cauchy-schwarz`,
$\alpha\|u\|^2\leq a(u,u)=\langle Au,u\rangle\leq\|Au\|\,\|u\|$, so
$\alpha\|u\|\leq\|Au\|$. Hence $A$ is injective, and its range is closed: if
$Au_n\to w$, then $(u_n)$ is a Cauchy sequence, with a limit $u$, and $Au=w$.
If $w\perp\operatorname{ran}A$, then $\alpha\|w\|^2\leq\langle Aw,w\rangle=0$;
so $(\operatorname{ran}A)^\perp=\{0\}$ and $\operatorname{ran}A=H$ by
{prf:ref}`prop-orthogonal-complement`(3). The inverse satisfies
$\|A^{-1}w\|\leq\alpha^{-1}\|w\|$, so $A$ is an isomorphism.
(2) By {prf:ref}`thm-riesz-frechet` there is $f\in H$ with
$\varphi(v)=\langle v,f\rangle=\langle f,v\rangle$. Then $u=A^{-1}f$ satisfies
$a(u,v)=\langle Au,v\rangle=\varphi(v)$. If also $a(u',v)=\varphi(v)$ for all
$v$, then $\langle A(u-u'),v\rangle=0$ for all $v$, so $A(u-u')=0$ and $u=u'$.
:::

:::{prf:proposition} Tensor products
:label: prop-tensor-product-inner-product

Let $V$ and $W$ be inner product spaces over $\mathbb{F}$. There is an inner
product on the algebraic tensor product $V\otimes W$ with $\langle a\otimes
b,c\otimes d\rangle=\langle a,c\rangle\langle b,d\rangle$ for $a,c\in V$ and
$b,d\in W$. For it, $\|a\otimes b\|=\|a\|\,\|b\|$, and if
$\{e_\alpha:\alpha\in A\}$ and $\{f_\beta:\beta\in B\}$ are orthonormal families
in $V$ and $W$, then $\{e_\alpha\otimes f_\beta:(\alpha,\beta)\in A\times B\}$
is an orthonormal family in $V\otimes W$.
:::

:::{prf:proof}
For $(c,d)\in V\times W$ the map $(a,b)\mapsto\langle a,c\rangle\langle
b,d\rangle$ is bilinear, so there is a linear functional $\varphi_{c,d}$ on
$V\otimes W$ with $\varphi_{c,d}(a\otimes b)=\langle a,c\rangle\langle
b,d\rangle$. The functionals $\varphi_{c+\lambda c',d}$ and
$\varphi_{c,d}+\overline{\lambda}\varphi_{c',d}$ agree on elementary tensors,
hence are equal, and similarly in $d$. So for fixed $z\in V\otimes W$ the map
$(c,d)\mapsto\overline{\varphi_{c,d}(z)}$ is bilinear, and there is a linear
functional $\psi_z$ with $\psi_z(c\otimes d)=\overline{\varphi_{c,d}(z)}$. Set
$\langle z,z'\rangle=\overline{\psi_z(z')}$. It is conjugate linear in $z'$;
comparing on elementary tensors, $\psi_{z+\lambda z_2}=\psi_z
+\overline{\lambda}\psi_{z_2}$, so it is linear in $z$; and $\langle a\otimes
b,c\otimes d\rangle=\varphi_{c,d}(a\otimes b)=\langle a,c\rangle\langle
b,d\rangle$. The forms $(z,z')\mapsto\langle z,z'\rangle$ and
$(z,z')\mapsto\overline{\langle z',z\rangle}$ are both linear in $z$ and
conjugate linear in $z'$ and agree on pairs of elementary tensors, so they are
equal. Let $z=\sum_{k=1}^ma_k\otimes b_k$. The Gram–Schmidt process
({prf:ref}`thm-gram-schmidt`(3)) gives orthonormal bases $e_1,\dots,e_p$ of
$\operatorname{span}\{a_k\}$ and $f_1,\dots,f_q$ of
$\operatorname{span}\{b_k\}$; expanding the $a_k$ and $b_k$ in them,
$z=\sum_{j,l}c_{jl}\,e_j\otimes f_l$ for scalars $c_{jl}$, and
$\langle z,z\rangle=\sum_{j,l,j',l'}c_{jl}\overline{c_{j'l'}}\langle
e_j,e_{j'}\rangle\langle f_l,f_{l'}\rangle=\sum_{j,l}|c_{jl}|^2$. This is
nonnegative, and zero only if all $c_{jl}$ vanish, that is, $z=0$. Finally
$\|a\otimes b\|^2=\langle a,a\rangle\langle b,b\rangle$, and $\langle
e_\alpha\otimes f_\beta,e_{\alpha'}\otimes f_{\beta'}\rangle
=\delta_{\alpha\alpha'}\delta_{\beta\beta'}$.
:::

:::{prf:remark} Recognising Hilbert spaces
:label: rem-hilbert-characterisations

A norm that satisfies the parallelogram law comes from an inner product
({prf:ref}`thm-jordan-von-neumann`). A Banach space in which every closed
subspace has a closed complement ({prf:ref}`def-complemented-subspace`) is
isomorphic to a Hilbert space; this is given here without proof. So every Banach
space that is not isomorphic to a Hilbert space has closed subspaces without a
closed complement.
:::

% history

Hilbert spaces come from the theory of integral equations, which Hilbert based in 1906 on
quadratic forms in infinitely many variables whose squares have a convergent sum
{cite:p}`Hilbert1906`. Schmidt studied the space $\ell^2$ of these sequences in 1908 with its
inner product and norm {cite:p}`Schmidt1908`. The orthogonalisation process is in a paper of
Schmidt of 1907 {cite:p}`Schmidt1907`, who regarded it as essentially the same as a procedure
published by Gram in 1883 {cite:p}`Gram1883`; a related algorithm of Laplace is of 1820, see the
survey by Leon, Björck, and Gander {cite:p}`LeonBjorckGander2013`. For $L^2$, Riesz proved in
1907 that every square summable sequence is the sequence of coefficients of a function with
respect to a given orthonormal system {cite:p}`Riesz1907Orthogonal`, and Fischer, independently
and at about the same time, that $L^2$ is complete {cite:p}`Fischer1907`. The representation of
continuous linear functionals on $L^2$ by functions in $L^2$ was stated by Riesz (p. 1410 of
{cite}`Riesz1907Geometry`) and by Fréchet (p. 1415 of {cite}`Frechet1907`) in two notes that appeared on
the same day of that year.

The abstract definition is due to von Neumann, who introduced it in work on the foundations of
quantum mechanics in 1927 {cite:p}`vonNeumann1927Quantum` and used it for the theory of
unbounded operators in 1929 {cite:p}`vonNeumann1929Operators`. In these papers a Hilbert space
is separable and infinite-dimensional, which is not assumed here. Löwig studied complete inner
product spaces of arbitrary dimension in 1934, proved the representation theorem for them, and
classified them by the cardinality of an orthonormal basis {cite:p}`Loewig1934`; Rellich, in the
same year, carried the spectral theory over to spaces that are not separable
{cite:p}`Rellich1934`. The representation theorem had usually been proved by means of a
countable orthonormal basis. Riesz deduced it in 1934 from the existence of a vector orthogonal
to a given subspace that is not dense, which was proved without separability by an argument that
Levi had used for Dirichlet's principle {cite:p}`Riesz1934, Levi1906`.

Fréchet proved in 1935 that a separable complete normed space can be identified with Hilbert
space if and only if this is so for its three-dimensional subspaces and the three-dimensional
Euclidean space (pp. 710 and 717–718 of {cite}`Frechet1935`). Jordan and von Neumann showed
that two-dimensional subspaces suffice, by means of the parallelogram law (Theorem I and
Section 4 of {cite}`JordanVonNeumann1935`). {prf:ref}`thm-jordan-von-neumann` is therefore
attributed to Fréchet, von Neumann, and Jordan (Comments on Chapter 5, item 1, Theorem 5.12 of
{cite}`Brezis2011`). The second statement of {prf:ref}`rem-hilbert-characterisations` is a
theorem of Lindenstrauss and Tzafriri of 1971 (Theorem 1 of {cite}`LindenstraussTzafriri1971`);
there is an account in the book of Albiac and Kalton (Theorem 12.4.4 of
{cite}`AlbiacKalton2006`).

In the book of Brezis the Lax–Milgram theorem is a corollary of a theorem of Stampacchia on
closed convex sets, and the proof of {prf:ref}`thm-lax-milgram` is the direct argument that the
book adds (Section 5.3 of {cite}`Brezis2011`). The tensor product of two Hilbert spaces is the
subject of the second chapter of a paper of Murray and von Neumann of 1936, where it is called
the direct product (Chapter II of {cite}`MurrayvonNeumann1936`). The inner product of
{prf:ref}`prop-tensor-product-inner-product` is the one on the algebraic tensor product, whose
completion is the subject of [](#sec-tensor-products-operators).

The text follows the books of Davidson {cite:p}`Davidson2025` and Brezis {cite:p}`Brezis2011`.
Inner product spaces that need not be complete, Hilbert sums, and orthogonal families of
subspaces are treated in the chapter on Hilbert spaces of Bourbaki (Chapter V of
{cite}`Bourbaki1987TVS`), whose prehilbertian spaces carry what is called here a semi-inner
product, and orthogonal projections also in the books of Rudin (Chapter 12 of {cite}`Rudin1991`)
and Weidmann (Chapter 4 of {cite}`Weidmann1980`). Many of the results on Hilbert spaces are also
in the book of Reed and Simon, for complex scalars (Sections II.1 to II.4 of
{cite}`ReedSimon1980`); an orthonormal basis is there a maximal orthonormal set, as in
{prf:ref}`thm-orthonormal-basis-characterisation`. The inner products of Bourbaki, Weidmann, and
Reed and Simon are linear in the second variable and conjugate linear in the first. For
{prf:ref}`thm-riesz-frechet` Mathlib refers to the book of Einsiedler and Ward (Corollary 3.19, pp.
80–81 of {cite}`EinsiedlerWard2017`).

% formalisation-note

The statements on this page are formalised in Mathlib, most of them completely,
in the files `Defs.lean`, `Basic.lean`, `Continuous.lean`,
`Orthogonal.lean`, `Orthonormal.lean`, `Subspace.lean`,
`Convex.lean`, `LinearMap.lean`, and `Completion.lean` (by
Zhouhang Zhou, Sébastien Gouëzel, and Frédéric Dupuis) of the folder
`Mathlib/Analysis/InnerProductSpace`, and in its files
`Projection/Minimal.lean`, `Projection/Basic.lean`,
`Projection/Submodule.lean`, `Projection/Reflection.lean`, and
`Projection/FiniteDimensional.lean` (by Zhouhang Zhou, Frédéric Dupuis,
and Heather Macbeth), `Dual.lean` (by Frédéric Dupuis),
`l2Space.lean` and `OfNorm.lean` (by Heather Macbeth),
`GramSchmidtOrtho.lean` (by Jiale Miao, Kevin Buzzard, and Alexander
Bentkamp), `ProdL2.lean` (by Moritz Doll), `PiL2.lean` (by Joseph
Myers, Sébastien Gouëzel, and Heather Macbeth), `TensorProduct.lean` (by
Monica Omar), and `LaxMilgram.lean` (by Daniel Roca González). Mathlib
often allows a semi-inner product, or an incomplete space where this page
assumes a Hilbert space; the links of the statements say so. Its inner product
is conjugate linear in the first variable, so that the inner product of $x$ and
$y$ there is $\langle y,x\rangle$ in the notation of this page. The Pythagorean identity for
several vectors, the uniqueness of the projection onto a convex set and its Lipschitz
estimate, separable spaces, and the dimension are linked to Tau Ceti, to the files
`TauCeti/Analysis/InnerProductSpace/OrthogonalFamily.lean`,
`TauCeti/Analysis/InnerProductSpace/Projection/MetricProj.lean`,
`TauCeti/Analysis/InnerProductSpace/Projection/Minimal.lean`, and
`TauCeti/Analysis/InnerProductSpace/HilbertBasis/Dimension.lean`.
