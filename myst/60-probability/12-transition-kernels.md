(sec-transition-kernels)=
# Transition kernels

A kernel from a measurable space $X$ to a measurable space $Y$ assigns to every point $x$ of $X$ a measure on $Y$ that depends measurably
on $x$. If all these measures are probability measures, then the kernel describes a random passage from $X$ to $Y$: the point $x$
determines the distribution of the next point, but not the point itself. Kernels can be composed like maps. They describe the steps of
Markov chains, conditional distributions, and the dependence of random data on an unknown parameter.

This page contains, as its main results, the theorem on integrals with respect to products of kernels, which generalises Tonelli's theorem
and Fubini's theorem ({prf:ref}`thm-products-of-kernels`); the description of the kernels that contain no randomness
({prf:ref}`thm-deterministic-kernels`); and the theorem that every probability kernel to a standard Borel space is given by a function
of the point and of a uniformly distributed random variable ({prf:ref}`thm-representation-of-kernels`).

It also contains the definition of kernels ({prf:ref}`def-transition-kernel`) with first examples ({prf:ref}`ex-kernels`); the
measurability of integrals against a kernel ({prf:ref}`lem-integrals-against-a-kernel`); the composition and the product of kernels
({prf:ref}`def-composition-of-kernels`) with the rules for composition ({prf:ref}`prop-composition-of-kernels`) and the
Chapman–Kolmogorov equations ({prf:ref}`cor-chapman-kolmogorov`); kernels with a density
({prf:ref}`prop-kernels-with-density`); invariant and reversible measures ({prf:ref}`def-invariant-measure-of-kernel`) with
their properties ({prf:ref}`prop-invariant-measures-of-kernels`); irreducible kernels ({prf:ref}`def-irreducible-kernel`)
with their maximal measures ({prf:ref}`prop-irreducible-kernels`); and the random walk on a finite graph
({prf:ref}`ex-random-walk-on-graph`).

**Conventions.** On this page $X$, $Y$, $Z$, and $W$ are measurable spaces, and $\mathcal{G}(X)$ is the measurable space of all
measures on $X$ ({prf:ref}`def-measurable-space-of-measures`). The point mass at $x$ is $\delta_x$, and $h_{*}\mu$ is the image of
the measure $\mu$ under the measurable map $h$. The section of a set $D\subseteq Y\times Z$ at $y\in Y$ is $D_y=\{z\in Z:(y,z)\in D\}$. We
put $0\cdot\infty=0$. A Banach space is real or complex, and functions with values in it are integrated in the sense of
{prf:ref}`def-integrable-function`.

(sec-tk-kernels)=
## Kernels

:::{prf:definition} Kernels
:label: def-transition-kernel

A *kernel* from $X$ to $Y$ is a measurable map $\kappa\colon X\to\mathcal{G}(Y)$. The kernel $\kappa$ is

1. a *probability kernel*, or *Markov kernel*, if $\kappa(x)(Y)=1$ for every $x\in X$;
1. *finite* if there is a real number $C$ with $\kappa(x)(Y)\leq C$ for every $x\in X$;
1. *s-finite* if there is a sequence of finite kernels $\kappa_n$ from $X$ to $Y$ with $\kappa(x)(B)=\sum_n\kappa_n(x)(B)$ for all
   $x\in X$ and all measurable sets $B\subseteq Y$. We then write $\kappa=\sum_n\kappa_n$.
:::

By {prf:ref}`prop-maps-into-space-of-measures`(1) a kernel from $X$ to $Y$ is the same as a family of measures $\kappa(x)$ on $Y$
such that the function $x\mapsto\kappa(x)(B)$ is measurable for every measurable set $B\subseteq Y$. The sum of a sequence of kernels is a
kernel, and the sum of a sequence of s-finite kernels is s-finite. If the measures $\kappa(x)$ are finite, but not bounded by one
constant, then $\kappa$ is s-finite: it is the sum of the finite kernels $x\mapsto1_{A_n}(x)\kappa(x)$ with
$A_n=\{x:n-1\leq\kappa(x)(Y)<n\}$ for $n\geq1$.

:::{prf:example} Maps, measures, and matrices as kernels
:label: ex-kernels

1. Every measurable map $h\colon X\to Y$ gives a probability kernel $\delta_h$ from $X$ to $Y$ with $\delta_h(x)=\delta_{h(x)}$, the
   *deterministic kernel* of $h$. The kernel of the identity map of $X$ is written $\delta_X$.
1. Every measure $\mu$ on $Y$ gives a constant kernel $x\mapsto\mu$. It is s-finite if $\mu$ is s-finite. In particular, the measures
   on $Y$ are the kernels to $Y$ from a space with one point.
1. Let $X$ be countable, and let all its subsets be measurable. Then every map $X\to\mathcal{G}(Y)$ is a kernel. If $Y$ is also
   countable and all its subsets are measurable, then the kernels $\kappa$ from $X$ to $Y$ correspond to the matrices
   $(k(x,y))_{x\in X,\,y\in Y}$ with entries in $[0,\infty]$, by $k(x,y)=\kappa(x)(\{y\})$. The probability kernels correspond to the
   matrices whose rows have the sum $1$.
:::

:::{prf:proof}
(1) The map $\delta_h$ is the composite of $h$ and the map $y\mapsto\delta_y$, which is measurable by
{prf:ref}`prop-measurable-operations-on-measures`(1). (2) Constant maps are measurable, and if $\mu=\sum_n\mu_n$ with finite
measures $\mu_n$, then the kernel is the sum of the finite kernels $x\mapsto\mu_n$. (3) Every map on $X$ is measurable. A measure on a
countable space in which all subsets are measurable is determined by its values at the points, and these values can be prescribed
({prf:ref}`prop-measures-on-countable-spaces`).
:::

:::{prf:lemma} Integrals against a kernel
:label: lem-integrals-against-a-kernel

Let $\kappa$ be an s-finite kernel from $X$ to $Y$.

1. If $f\colon X\times Y\to[0,\infty]$ is measurable, then the function $x\mapsto\int f(x,y)\,d\kappa(x)(y)$ is measurable. In
   particular, if $D\subseteq X\times Y$ is measurable, then $x\mapsto\kappa(x)(D_x)$ is measurable.
1. Let $E$ be a Banach space, let $f\colon X\times Y\to E$ be strongly measurable, and let $X'$ be the set of the points $x\in X$ for
   which $f(x,\cdot)$ is integrable with respect to $\kappa(x)$. Then $X'$ is measurable, and the function $X\to E$ that is equal to
   $\int f(x,y)\,d\kappa(x)(y)$ for $x\in X'$ and to $0$ for $x\notin X'$ is strongly measurable.
:::

:::{prf:proof}
(1) The integral with respect to a sum of measures is the sum of the integrals ({prf:ref}`prop-integrals-for-derived-measures`(3)),
so we may assume that $\kappa$ is finite. Let $\mathcal{L}$ be the set of the measurable sets $D\subseteq X\times Y$ for which
$x\mapsto\kappa(x)(D_x)$ is measurable. It contains the sets $A\times B$ with $A\subseteq X$ and $B\subseteq Y$ measurable, because
$\kappa(x)((A\times B)_x)=1_A(x)\kappa(x)(B)$. These sets form a $\pi$-system that generates the $\sigma$-algebra of $X\times Y$. If
$D\in\mathcal{L}$, then the complement of $D$ belongs to $\mathcal{L}$, because the measure of its section is
$\kappa(x)(Y)-\kappa(x)(D_x)$ and the measures are finite. The union of a disjoint sequence in $\mathcal{L}$ belongs to $\mathcal{L}$. So
$\mathcal{L}$ contains all measurable sets by the $\pi$-$\lambda$ theorem ({prf:ref}`thm-pi-lambda`). The set of the functions $f$ for
which the claim holds contains the functions $1_D$, and it is closed under sums, under multiples, and under suprema of increasing
sequences. So it contains all measurable functions $f\colon X\times Y\to[0,\infty]$ ({prf:ref}`cor-measurable-function-induction`).

(2) By (1) the function $x\mapsto\int\|f(x,y)\|\,d\kappa(x)(y)$ is measurable, and $X'$ is the set of the points at which it is finite.
Let $f_1,f_2,\dots$ be simple functions on $X\times Y$ that converge to $f$ at every point. We replace the value $f_n(x,y)$ by $0$ if
$\|f_n(x,y)\|>2\|f(x,y)\|$. The new functions are simple, they converge to $f$, and $\|f_n\|\leq2\|f\|$. We write $f_n=\sum_i1_{D_i}e_i$
with finitely many disjoint measurable sets $D_i$ and vectors $e_i\neq0$. For $x\in X'$ the function $f_n(x,\cdot)$ is integrable, so
$\kappa(x)((D_i)_x)<\infty$, and

$$
\int f_n(x,y)\,d\kappa(x)(y)=\sum_i\kappa(x)((D_i)_x)\,e_i.
$$

By (1) this is a strongly measurable function of $x$ if we give it the value $0$ outside $X'$. By the dominated convergence theorem
({prf:ref}`thm-dominated-convergence`) these functions converge at every point to the function of the claim. So this function is
strongly measurable ({prf:ref}`prop-rules-for-strongly-measurable-maps`(1)).
:::

(sec-tk-composition)=
## Composition and products

:::{prf:definition} Composites and products of kernels
:label: def-composition-of-kernels

Let $\kappa$ be a kernel from $X$ to $Y$.

1. Let $\lambda$ be a kernel from $Y$ to $Z$. The *composite* $\lambda\bullet\kappa$ is the kernel from $X$ to $Z$ with

   $$
   (\lambda\bullet\kappa)(x)(C)=\int\lambda(y)(C)\,d\kappa(x)(y)
   $$

   for every $x\in X$ and every measurable set $C\subseteq Z$. For a measure $\mu$ on $X$ we write $\kappa\bullet\mu$ for the measure
   $\int\kappa\,d\mu$ on $Y$.
1. Let $\kappa$ be s-finite, and let $\lambda$ be an s-finite kernel from $X\times Y$ to $Z$. The *product* $\kappa\otimes\lambda$
   is the kernel from $X$ to $Y\times Z$ with

   $$
   (\kappa\otimes\lambda)(x)(D)=\int\lambda(x,y)(D_y)\,d\kappa(x)(y)
   $$

   for every $x\in X$ and every measurable set $D\subseteq Y\times Z$. In the same way, for an s-finite measure $\mu$ on $X$, the measure
   $\mu\otimes\kappa$ on $X\times Y$ is given by $(\mu\otimes\kappa)(D)=\int\kappa(x)(D_x)\,d\mu(x)$.

A kernel $\lambda$ from $Y$ to $Z$ is also regarded as a kernel from $X\times Y$ to $Z$ that does not depend on $x$, and a kernel
$\lambda$ from $X$ to $Z$ as one that does not depend on $y$. In the latter case $(\kappa\otimes\lambda)(x)=\kappa(x)\otimes\lambda(x)$ is
the product measure.
:::

The composite is a kernel, because it is the composite of the measurable map $\kappa$ and the map $m\mapsto\int\lambda\,dm$, which is
measurable by {prf:ref}`thm-integrals-of-families-of-measures`(2). That the product is a kernel is part of
{prf:ref}`thm-products-of-kernels`. The measures are kernels from a space with one point, and under this identification the two
products $\kappa\otimes\lambda$ and $\mu\otimes\kappa$ are the same operation. So the statements on products of kernels below hold also
for the measures $\mu\otimes\kappa$. If $\kappa$ and $\lambda$ are probability kernels, then $\kappa\otimes\lambda$ describes an
experiment in two steps: first a point $y$ is chosen with the distribution $\kappa(x)$, and then a point $z$ with the distribution
$\lambda(x,y)$. The product keeps the pair $(y,z)$, and the composite only the result $z$.

:::{prf:theorem} Integration with respect to products of kernels
:label: thm-products-of-kernels

Let $\kappa$ be an s-finite kernel from $X$ to $Y$, let $\lambda$ be an s-finite kernel from $X\times Y$ to $Z$, and let $x\in X$.

1. $\kappa\otimes\lambda$ is an s-finite kernel from $X$ to $Y\times Z$. If $\kappa$ and $\lambda$ are finite, then so is
   $\kappa\otimes\lambda$. If they are probability kernels, then so is $\kappa\otimes\lambda$.
1. For every measurable function $f\colon Y\times Z\to[0,\infty]$

   $$
   \int f\,d(\kappa\otimes\lambda)(x)=\int\int f(y,z)\,d\lambda(x,y)(z)\,d\kappa(x)(y).
   $$

1. Let $E$ be a Banach space, and let $f\colon Y\times Z\to E$ be strongly measurable. Then $f$ is integrable with respect to
   $(\kappa\otimes\lambda)(x)$ if and only if $\int\int\|f(y,z)\|\,d\lambda(x,y)(z)\,d\kappa(x)(y)<\infty$. In this case $f(y,\cdot)$ is
   integrable with respect to $\lambda(x,y)$ for $\kappa(x)$-almost every $y$, and the formula in (2) holds.
1. If $\nu$ is an s-finite kernel from $X\times Y\times Z$ to $W$, then
   $(\kappa\otimes\lambda)\otimes\nu=\kappa\otimes(\lambda\otimes\nu)$.
1. The image of $(\kappa\otimes\lambda)(x)$ under the projection to $Y$ is the measure with the density $y\mapsto\lambda(x,y)(Z)$ with
   respect to $\kappa(x)$. It is $\kappa(x)$ if $\lambda$ is a probability kernel. The image under the projection to $Z$ is
   $\int\lambda(x,y)\,d\kappa(x)(y)$. If $\lambda$ does not depend on $x$, then this image is $(\lambda\bullet\kappa)(x)$.
:::

:::{prf:proof}
(1) Let $D\subseteq Y\times Z$ be measurable. By {prf:ref}`lem-integrals-against-a-kernel`(1), applied to the kernel $\lambda$ and the
function $((x,y),z)\mapsto1_D(y,z)$, the function $(x,y)\mapsto\lambda(x,y)(D_y)$ is measurable. By the same lemma, applied to $\kappa$,
the function $x\mapsto(\kappa\otimes\lambda)(x)(D)$ is measurable. For fixed $x$ the set function $(\kappa\otimes\lambda)(x)$ is countably
additive, because series of nonnegative functions can be integrated term by term. So $\kappa\otimes\lambda$ is a kernel. If
$\kappa(x)(Y)\leq C$ and $\lambda(x,y)(Z)\leq C'$ for all $x$ and $y$, then $(\kappa\otimes\lambda)(x)(Y\times Z)\leq CC'$, and for
probability kernels the value is $1$. If $\kappa=\sum_m\kappa_m$ and $\lambda=\sum_n\lambda_n$ with finite kernels, then
$\kappa\otimes\lambda=\sum_{m,n}\kappa_m\otimes\lambda_n$, by the rules for integrals with respect to sums of measures. So
$\kappa\otimes\lambda$ is s-finite.

(2) For $f=1_D$ this is the definition. Both sides are additive in $f$, compatible with multiples, and compatible with suprema of
increasing sequences by the monotone convergence theorem. So the claim follows from {prf:ref}`cor-measurable-function-induction`.

(3) The first claim is (2) for the function $\|f\|$. If the double integral is finite, then the inner integral
$g(y)=\int\|f(y,z)\|\,d\lambda(x,y)(z)$ is finite for $\kappa(x)$-almost every $y$. As in the proof of
{prf:ref}`lem-integrals-against-a-kernel` let $f_1,f_2,\dots$ be simple functions that converge to $f$ with $\|f_n\|\leq2\|f\|$. For the
functions $f_n$ the formula follows from the case $f=1_D$ with $(\kappa\otimes\lambda)(x)(D)<\infty$ by linearity. For $n\to\infty$ the
left-hand sides converge to $\int f\,d(\kappa\otimes\lambda)(x)$ by the dominated convergence theorem. If $g(y)<\infty$, then
$\int f_n(y,z)\,d\lambda(x,y)(z)$ converges to $\int f(y,z)\,d\lambda(x,y)(z)$ by the same theorem, and the norms are at most $2g(y)$. The
function $g$ is integrable with respect to $\kappa(x)$. So the right-hand sides converge to the right-hand side for $f$.

(4) By (2), for every measurable function $f\colon Y\times Z\times W\to[0,\infty]$ the integral with respect to either side at $x$ is

$$
\int\int\int f(y,z,w)\,d\nu(x,y,z)(w)\,d\lambda(x,y)(z)\,d\kappa(x)(y).
$$

(5) For measurable sets $B\subseteq Y$ and $C\subseteq Z$ the definition gives

$$
\begin{gathered}
(\kappa\otimes\lambda)(x)(B\times Z)=\int_B\lambda(x,y)(Z)\,d\kappa(x)(y),\\
(\kappa\otimes\lambda)(x)(Y\times C)=\int\lambda(x,y)(C)\,d\kappa(x)(y).
\end{gathered}
$$
:::

If $\kappa(x)=\mu$ and $\lambda(x,y)=\nu$ are constant, then (2) and (3) are Tonelli's theorem and Fubini's theorem for the product measure
$\mu\otimes\nu$.

:::{prf:proposition} Rules for the composition of kernels
:label: prop-composition-of-kernels

Let $\kappa$ be a kernel from $X$ to $Y$, let $\lambda$ be a kernel from $Y$ to $Z$, and let $\nu$ be a kernel from $Z$ to $W$.

1. If $\kappa$ and $\lambda$ are finite, or s-finite, or probability kernels, then so is $\lambda\bullet\kappa$.
1. $\nu\bullet(\lambda\bullet\kappa)=(\nu\bullet\lambda)\bullet\kappa$, and $\delta_Y\bullet\kappa=\kappa=\kappa\bullet\delta_X$.
1. If $h\colon Y\to Z$ and $g\colon W\to X$ are measurable maps, then $(\delta_h\bullet\kappa)(x)=h_{*}\kappa(x)$ for $x\in X$, and
   $(\kappa\bullet\delta_g)(w)=\kappa(g(w))$ for $w\in W$.
1. For a measurable function $f\colon Y\to[0,\infty]$ let $T_\kappa f\colon X\to[0,\infty]$ be the function
   $(T_\kappa f)(x)=\int f\,d\kappa(x)$. Then $T_\kappa f$ is measurable, $T_{\lambda\bullet\kappa}=T_\kappa\circ T_\lambda$, and
   $\int f\,d(\kappa\bullet\mu)=\int T_\kappa f\,d\mu$ for every measure $\mu$ on $X$. The kernel $\kappa$ is determined by the map
   $T_\kappa$.
:::

:::{prf:proof}
(1) If $\kappa(x)(Y)\leq C$ and $\lambda(y)(Z)\leq C'$, then $(\lambda\bullet\kappa)(x)(Z)\leq CC'$, and for probability kernels the value
is $1$. If $\kappa=\sum_m\kappa_m$ and $\lambda=\sum_n\lambda_n$, then $\lambda\bullet\kappa=\sum_{m,n}\lambda_n\bullet\kappa_m$.

(2) The first claim is {prf:ref}`thm-integrals-of-families-of-measures`(3) with $m=\kappa(x)$. The others are item (4) of the same
theorem.

(3) This is {prf:ref}`thm-integrals-of-families-of-measures`(4).

(4) The function $T_\kappa f$ is the composite of $\kappa$ and the function $m\mapsto\int f\,dm$, which is measurable by
{prf:ref}`prop-measurable-operations-on-measures`(3). The formulas for $T_{\lambda\bullet\kappa}$ and for $\kappa\bullet\mu$ are
{prf:ref}`thm-integrals-of-families-of-measures`(1). Finally $\kappa(x)(B)=(T_\kappa1_B)(x)$.
:::

:::{prf:corollary} Chapman–Kolmogorov equations
:label: cor-chapman-kolmogorov

Let $\kappa$ be a kernel from $X$ to $X$, and let $\kappa^0=\delta_X$ and $\kappa^{n+1}=\kappa\bullet\kappa^n$ for $n\geq0$. Then
$\kappa^{m+n}=\kappa^m\bullet\kappa^n$ for all $m,n\geq0$, that is,

$$
\kappa^{m+n}(x)(A)=\int\kappa^m(y)(A)\,d\kappa^n(x)(y)
$$

for every $x\in X$ and every measurable set $A\subseteq X$.
:::

:::{prf:proof}
This follows by induction on $m$ from the associative law:
$\kappa^{m+1+n}=\kappa\bullet(\kappa^m\bullet\kappa^n)=(\kappa\bullet\kappa^m)\bullet\kappa^n$.
:::

For a countable space $X$ in which all subsets are measurable, $\kappa^n$ corresponds to the $n$-th power of the matrix of $\kappa$. If
$\kappa$ is a probability kernel, then $\kappa^n(x)$ is the distribution of the position after $n$ steps of a random motion that starts at
$x$ and moves from a point $y$ to a point with the distribution $\kappa(y)$, independently of the way to $y$.

(sec-tk-deterministic)=
## Kernels without randomness, and kernels from a random number

:::{prf:theorem} Deterministic kernels
:label: thm-deterministic-kernels

Let $\kappa$ be a probability kernel from $X$ to $Y$.

1. The following conditions are equivalent: (a) $\kappa(x)(B)\in\{0,1\}$ for every $x\in X$ and every measurable set $B\subseteq Y$; and (b)
   $\kappa(x)\otimes\kappa(x)=d_{*}\kappa(x)$ for every $x\in X$, where $d\colon Y\to Y\times Y$ is the map $d(y)=(y,y)$.
1. Let $Y$ be a standard Borel space or, more generally, a countably generated measurable space that separates points. Then the
   conditions in (1) hold if and only if $\kappa=\delta_h$ for a measurable map $h\colon X\to Y$. The map $h$ is unique.
1. Let $\lambda$ be a probability kernel from $Y$ to $Z$ such that $\lambda\bullet\kappa$ satisfies the conditions in (1). Then
   $(\kappa\otimes\lambda)(x)=\kappa(x)\otimes(\lambda\bullet\kappa)(x)$ for every $x\in X$.
:::

:::{prf:proof}
(1) The sets $B\times C$ with measurable $B,C\subseteq Y$ form a $\pi$-system that generates the $\sigma$-algebra of $Y\times Y$. So (b)
holds if and only if $\kappa(x)(B)\kappa(x)(C)=\kappa(x)(B\cap C)$ for all $x$, $B$, and $C$ ({prf:ref}`thm-uniqueness-of-measures`).
For $B=C$ this gives (a). Conversely, let (a) hold. If one of the numbers $\kappa(x)(B)$ and $\kappa(x)(C)$ is $0$, then both sides are
$0$, and if both numbers are $1$, then both sides are $1$.

(2) The measures $\delta_{h(x)}$ have only the values $0$ and $1$. Conversely, let (a) hold. By {prf:ref}`prop-zero-one-measure`
there is for every $x\in X$ exactly one point $h(x)\in Y$ with $\kappa(x)=\delta_{h(x)}$. For a measurable set $B\subseteq Y$ the set
$h^{-1}(B)=\{x:\kappa(x)(B)=1\}$ is measurable. So $h$ is measurable.

(3) Let $x\in X$, and let $B\subseteq Y$ and $C\subseteq Z$ be measurable. Then
$(\kappa\otimes\lambda)(x)(B\times C)=\int_B\lambda(y)(C)\,d\kappa(x)(y)$, and $\int\lambda(y)(C)\,d\kappa(x)(y)$ is the number
$(\lambda\bullet\kappa)(x)(C)$. If this number is $0$, then $\lambda(y)(C)=0$ for $\kappa(x)$-almost every $y$, and the integral over $B$
is $0$. If it is $1$, then the integral of the nonnegative function $1-\lambda(y)(C)$ is $0$, so $\lambda(y)(C)=1$ for $\kappa(x)$-almost
every $y$, and the integral over $B$ is $\kappa(x)(B)$. In both cases it is $\kappa(x)(B)\,(\lambda\bullet\kappa)(x)(C)$. So the two
finite measures agree on a $\pi$-system that generates the $\sigma$-algebra of $Y\times Z$, and they are equal.
:::

:::{prf:theorem} Kernels from a uniformly distributed variable
:label: thm-representation-of-kernels

Let $Y$ be a nonempty standard Borel space, let $\kappa$ be a probability kernel from $X$ to $Y$, and let $\ell$ be Lebesgue measure on
$[0,1]$. Then there is a measurable map $f\colon X\times[0,1]\to Y$ such that $\kappa(x)$ is the image of $\ell$ under $f(x,\cdot)$, for
every $x\in X$. So if $U$ is a random variable that is uniformly distributed on $[0,1]$, then $f(x,U)$ has the distribution $\kappa(x)$.
:::

:::{prf:proof}
By {prf:ref}`cor-standard-borel-real` the space $Y$ is Borel isomorphic to a Borel subset of $\mathbb{R}$, and $\mathbb{R}$ is
homeomorphic to the interval $(0,1)$. So we may assume that $Y$ is a Borel subset of $[0,1]$, and we regard the measures $\kappa(x)$ as
measures on $[0,1]$ with $\kappa(x)([0,1]\setminus Y)=0$. Let $F(x,t)=\kappa(x)([0,t])$ for $t\in[0,1]$, and let

$$
g(x,u)=\inf\{t\in[0,1]:F(x,t)\geq u\}\qquad(x\in X,\ u\in[0,1]).
$$

The set on the right contains $1$. The function $F(x,\cdot)$ is nondecreasing and continuous from the right, so this set is a closed
interval that ends at $1$. Hence $g(x,u)\leq t$ if and only if $u\leq F(x,t)$. For every $t$ the function $F(\cdot,t)$ is measurable. So
the sets $\{(x,u):g(x,u)\leq t\}=\{(x,u):u\leq F(x,t)\}$ are measurable, and $g\colon X\times[0,1]\to[0,1]$ is measurable. Moreover
$\ell(\{u:g(x,u)\leq t\})=F(x,t)$ for all $t\in[0,1]$. So the image of $\ell$ under $g(x,\cdot)$ and the measure $\kappa(x)$ agree on the
intervals $[0,t]$, and they are equal by {prf:ref}`thm-uniqueness-of-measures`.

Now let $y_0\in Y$, and let $f(x,u)=g(x,u)$ if $g(x,u)\in Y$ and $f(x,u)=y_0$ otherwise. Then $f$ is measurable. For every $x$ the set of
the $u$ with $g(x,u)\notin Y$ has the measure $\kappa(x)([0,1]\setminus Y)=0$, so $f(x,\cdot)$ and $g(x,\cdot)$ have the same image of
$\ell$.
:::

(sec-tk-densities)=
## Kernels with a density

:::{prf:proposition} Kernels with a density
:label: prop-kernels-with-density

Let $\kappa$ be an s-finite kernel from $X$ to $Y$, and let $f\colon X\times Y\to[0,\infty]$ be measurable. For $x\in X$ let
$(f\cdot\kappa)(x)$ be the measure on $Y$ with the density $f(x,\cdot)$ with respect to $\kappa(x)$.

1. $f\cdot\kappa$ is an s-finite kernel from $X$ to $Y$. If $\kappa$ is finite and $f$ is bounded, then $f\cdot\kappa$ is finite.
1. $\int g\,d(f\cdot\kappa)(x)=\int g(y)f(x,y)\,d\kappa(x)(y)$ for every $x\in X$ and every measurable function
   $g\colon Y\to[0,\infty]$.
1. Let $\mu$ be an s-finite measure on $X$, and let $p\colon X\to[0,\infty]$ be measurable. Then $(p\cdot\mu)\otimes(f\cdot\kappa)$ is
   the measure with the density $(x,y)\mapsto p(x)f(x,y)$ with respect to $\mu\otimes\kappa$.
:::

:::{prf:proof}
(1) For a measurable set $B\subseteq Y$ the function $x\mapsto\int1_B(y)f(x,y)\,d\kappa(x)(y)$ is measurable by
{prf:ref}`lem-integrals-against-a-kernel`(1). So $f\cdot\kappa$ is a kernel. If $f\leq C$ and $\kappa(x)(Y)\leq C'$ for every $x$, then
$(f\cdot\kappa)(x)(Y)\leq CC'$. In general let $\kappa=\sum_n\kappa_n$ with finite kernels $\kappa_n$, and for $m\geq1$ let
$f_m=\min(f,m)-\min(f,m-1)$. The functions $f_m$ are measurable with values in $[0,1]$, and $\sum_mf_m=f$, also at the points where
$f=\infty$. So $f\cdot\kappa=\sum_{m,n}f_m\cdot\kappa_n$ is a countable sum of finite kernels.

(2) This is {prf:ref}`thm-integration-with-density`.

(3) In particular the measure $p\cdot\mu$ is s-finite. For a measurable set $D\subseteq X\times Y$ the value of either measure at $D$ is
$\int p(x)\int1_D(x,y)f(x,y)\,d\kappa(x)(y)\,d\mu(x)$, by (2) and {prf:ref}`thm-products-of-kernels`(2).
:::

(sec-tk-invariant)=
## Invariant measures and irreducible kernels

:::{prf:definition} Invariant and reversible measures
:label: def-invariant-measure-of-kernel

Let $\kappa$ be a kernel from $X$ to $X$, and let $\mu$ be a measure on $X$.

1. The measure $\mu$ is *invariant* for $\kappa$ if $\kappa\bullet\mu=\mu$, that is, if $\int\kappa(x)(A)\,d\mu(x)=\mu(A)$ for
   every measurable set $A\subseteq X$.
1. The measure $\mu$ is *reversible* for $\kappa$ if $\int_A\kappa(x)(B)\,d\mu(x)=\int_B\kappa(x)(A)\,d\mu(x)$ for all measurable
   sets $A,B\subseteq X$.
:::

For a countable set $X$ and the matrix $k(x,y)=\kappa(x)(\{y\})$ the second condition says that $\mu(\{x\})k(x,y)=\mu(\{y\})k(y,x)$ for
all $x,y\in X$. These equations are called the equations of *detailed balance*. If $\mu$ is an invariant probability measure and a
random motion with the steps $\kappa$ starts at a point with the distribution $\mu$, then its position after any number of steps has the
distribution $\mu$.

:::{prf:proposition} Properties of invariant measures
:label: prop-invariant-measures-of-kernels

Let $\kappa$ and $\lambda$ be kernels from $X$ to $X$, and let $\mu$ be a measure on $X$.

1. If $\mu$ is invariant for $\kappa$ and for $\lambda$, then it is invariant for $\lambda\bullet\kappa$. In particular it is invariant
   for $\kappa^n$ for every $n\geq0$.
1. If $\kappa$ is a probability kernel and $\mu$ is reversible for $\kappa$, then $\mu$ is invariant for $\kappa$.
1. If $\kappa$ is a probability kernel and $\mu$ is $\sigma$-finite, then $\mu$ is reversible for $\kappa$ if and only if the measure
   $\mu\otimes\kappa$ on $X\times X$ is invariant under the map $(x,y)\mapsto(y,x)$.
1. If $h\colon X\to X$ is measurable, then $\mu$ is invariant for the deterministic kernel $\delta_h$ if and only if $h_{*}\mu=\mu$.
:::

:::{prf:proof}
(1) By the associative law $(\lambda\bullet\kappa)\bullet\mu=\lambda\bullet(\kappa\bullet\mu)=\lambda\bullet\mu=\mu$. The kernel
$\kappa^0=\delta_X$ leaves every measure invariant.

(2) We take $B=X$ in the definition. Then $\mu(A)=\int_A\kappa(x)(X)\,d\mu(x)=\int\kappa(x)(A)\,d\mu(x)$.

(3) Let $s(x,y)=(y,x)$. For measurable sets $A,B\subseteq X$ we have $(\mu\otimes\kappa)(A\times B)=\int_A\kappa(x)(B)\,d\mu(x)$ and
$s_{*}(\mu\otimes\kappa)(A\times B)=\int_B\kappa(x)(A)\,d\mu(x)$. So the invariance implies that $\mu$ is reversible. Conversely, if $\mu$
is reversible, then the two measures agree on the $\pi$-system of the sets $A\times B$, which generates the $\sigma$-algebra of
$X\times X$. The space $X$ is the union of an increasing sequence of measurable sets $X_n$ with $\mu(X_n)<\infty$, and
$(\mu\otimes\kappa)(X_n\times X)=\mu(X_n)<\infty$. So the two measures are equal by {prf:ref}`thm-uniqueness-of-measures`.

(4) This follows from $\delta_h\bullet\mu=h_{*}\mu$ ({prf:ref}`thm-integrals-of-families-of-measures`(4)).
:::

An invariant measure need not be reversible. For example, let $X=\mathbb{Z}/3\mathbb{Z}$, let $h(x)=x+1$, and let $\mu$ be counting
measure. Then $h_{*}\mu=\mu$, but $\delta_h(0)(\{1\})=1$ and $\delta_h(1)(\{0\})=0$.

:::{prf:definition} Irreducible kernels
:label: def-irreducible-kernel

Let $\kappa$ be a kernel from $X$ to $X$, and let $\varphi$ be a measure on $X$. The kernel $\kappa$ is *$\varphi$-irreducible* if
for every $x\in X$ and every measurable set $A\subseteq X$ with $\varphi(A)>0$ there is an integer $n\geq0$ with $\kappa^n(x)(A)>0$.
:::

:::{prf:proposition} Properties of irreducible kernels
:label: prop-irreducible-kernels

Let $\kappa$ be a probability kernel from $X$ to $X$, let $\varphi$ be a measure on $X$, and let $R$ be the probability kernel
$R=\sum_{n\geq0}2^{-n-1}\kappa^n$.

1. The following conditions are equivalent: (a) $\kappa$ is $\varphi$-irreducible; (b) $\varphi$ is absolutely continuous with respect to
   $R(x)$ for every $x\in X$; and (c) for every $x\in X$ and every measurable set $A\subseteq X$ with $\varphi(A)>0$ there is an integer
   $n\geq1$ with $\kappa^n(x)(A)>0$.
1. If $\kappa$ is $\varphi$-irreducible and the measure $\varphi'$ is absolutely continuous with respect to $\varphi$, then $\kappa$ is
   $\varphi'$-irreducible.
1. Let $\varphi$ be s-finite and not zero, and let $\kappa$ be $\varphi$-irreducible. Then there is a probability measure $\psi$ on $X$
   such that $\kappa$ is $\psi$-irreducible and such that every measure $\varphi'$ for which $\kappa$ is $\varphi'$-irreducible is
   absolutely continuous with respect to $\psi$. All probability measures with these properties have the same null sets.
:::

:::{prf:proof}
(1) We have $R(x)(A)>0$ if and only if $\kappa^n(x)(A)>0$ for some $n\geq0$. So (a) and (b) are equivalent, and (c) implies (a). Let (a)
hold, let $x\in X$, and let $A$ be a measurable set with $\kappa^n(x)(A)=0$ for every $n\geq1$. By {prf:ref}`cor-chapman-kolmogorov`
we have $\int\kappa^m(y)(A)\,d\kappa(x)(y)=\kappa^{m+1}(x)(A)=0$ for every $m\geq0$. So for $\kappa(x)$-almost every $y$ we have
$\kappa^m(y)(A)=0$ for all $m\geq0$. Since $\kappa(x)$ is a probability measure, there is such a point $y$, and by (a) this implies
$\varphi(A)=0$. This proves (c).

(2) This follows from the definition.

(3) By {prf:ref}`prop-s-finite-measures`(3) there is a finite measure with the same null sets as $\varphi$, and it is not zero. So
we may assume that $\varphi$ is a probability measure. Let $\psi=R\bullet\varphi$. Let $\psi(A)>0$. Then the set $B=\{y:R(y)(A)>0\}$
satisfies $\varphi(B)>0$. Let $x\in X$. There is an $m\geq0$ with $\kappa^m(x)(B)>0$, and then

$$
0<\int R(y)(A)\,d\kappa^m(x)(y)=\sum_{n\geq0}2^{-n-1}\kappa^{n+m}(x)(A).
$$

So $\kappa^{n+m}(x)(A)>0$ for some $n$, and $\kappa$ is $\psi$-irreducible. Now let $\kappa$ be $\varphi'$-irreducible, and let
$\varphi'(A)>0$. Then $R(y)(A)>0$ for every $y\in X$ by (1), so $\psi(A)=\int R(y)(A)\,d\varphi(y)>0$. The last statement is clear.
:::

:::{prf:example} Random walk on a finite graph
:label: ex-random-walk-on-graph

Let $G$ be a finite graph without loops and multiple edges in which every vertex $v$ has at least one neighbour, and let $\deg(v)$ be the
number of the neighbours of $v$. All subsets of the set $V$ of the vertices are measurable. Let $\kappa$ be the probability kernel from
$V$ to $V$ for which $\kappa(v)$ is the uniform distribution on the set of the neighbours of $v$.

1. The measure $\mu$ with $\mu(\{v\})=\deg(v)$ is reversible for $\kappa$. So it is invariant.
1. The kernel $\kappa$ is irreducible with respect to counting measure if and only if the graph $G$ is connected.
:::

:::{prf:proof}
(1) Let $v,w\in V$. If $v$ and $w$ are neighbours, then $\mu(\{v\})\kappa(v)(\{w\})=\deg(v)\cdot\frac{1}{\deg(v)}=1$, and otherwise this
product is $0$. This is symmetric in $v$ and $w$. By summation over $v\in A$ and $w\in B$ we get the condition for reversible measures.
The second claim is {prf:ref}`prop-invariant-measures-of-kernels`(2).

(2) By induction on $n$ we have $\kappa^n(v)(\{w\})>0$ if and only if there is a walk with $n$ steps from $v$ to $w$. So the condition
says that any two vertices are joined by a walk.
:::

% history

Kolmogorov described in 1931 the random processes for which the state $x$ at a time $t_1$ determines the probability that the state at a
later time $t_2$ belongs to a set $\mathfrak{E}$. This probability is required to be countably additive as a function of $\mathfrak{E}$
and measurable as a function of $x$, and the equation for three times $t_1<t_2<t_3$ is stated: for finite and countable sets of states it
is proved with the theorem of total probability, and for uncountable sets it is an axiom (pp. 416–420 of {cite}`Kolmogorov1931`). Kallenberg
reports that the equation had been noted before, in special cases, by Chapman and Smoluchowski (p. 862 of {cite}`Kallenberg2021`).

According to Meyn and Tweedie, irreducibility with respect to a measure was developed as a tool for general Markov chains by Doeblin, and
the maximal measures were introduced by Tweedie (p. 99 of {cite}`MeynTweedie1993`). The name deterministic is used by Fritz for the kernels,
and more general morphisms, that commute with the copying of their values, and Fritz determines them for probability kernels and for
normal distributions (Section 10 of {cite}`Fritz2020`).

The text follows Kallenberg (Chapter 3 of {cite}`Kallenberg2021`), the description of the kernels of Mathlib by Degenne
{cite:p}`Degenne2025Kernels`, Meyn and Tweedie (Chapters 3, 4, and 10 of {cite}`MeynTweedie1993`), and, for chains with finitely many states,
Levin and Peres (Chapter 1 of {cite}`LevinPeres2017`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/Probability/Kernel`: the files
`Defs.lean`, `Basic.lean`, `MeasurableLIntegral.lean`, `MeasurableIntegral.lean`,
`WithDensity.lean`, and most files of the folder `Composition` (by Rémy Degenne, partly with Etienne Marion and
Lorenzo Luccioli), `Deterministic.lean` (by Gaëtan Serré), `Representation.lean` (by Gaëtan Serré and Rémy Degenne),
`Invariance.lean` (by Kexing Ying and Matteo Cipollina), and `Irreducible.lean` (by Bryan Wang).
