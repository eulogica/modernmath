(sec-disintegration-of-measures)=
# Disintegration of measures

A measure $\rho$ on a product $X\times Y$ is disintegrated over $X$ if it is written as an integral of measures that live on the vertical
sections $\{x\}\times Y$. The measure on the section over $x$ is a probability measure $\kappa(x)$ on $Y$ that depends measurably on $x$,
and the sections are weighted by the image of $\rho$ under the projection to $X$. For a product measure all the measures $\kappa(x)$ are
equal. In probability theory $\kappa(x)$ is the distribution of a random variable $\eta$ if the value of another random variable $\xi$ is
known to be $x$, also in the case that every single value of $\xi$ has the probability zero.

This page contains, as its main results, the Radon–Nikodym theorem for kernels, which gives a density that is measurable in both
variables ({prf:ref}`thm-radon-nikodym-for-kernels`); the existence and the uniqueness of disintegrations if $Y$ is a standard Borel
space ({prf:ref}`thm-existence-of-disintegrations`); and the disintegration of a measure along a map
({prf:ref}`thm-disintegration-along-a-map`).

It also contains the comparison of measures that are given by kernels ({prf:ref}`prop-comparison-of-products-with-kernels`); the
definition of disintegrations ({prf:ref}`def-disintegration`); the cases in which they are given by a formula
({prf:ref}`ex-disintegrations-by-formulas`); the disintegration of s-finite measures
({prf:ref}`cor-disintegration-of-s-finite-measures`); and a measure that has no disintegration
({prf:ref}`ex-measure-without-disintegration`).

**Conventions.** On this page $W$, $X$, $Y$, and $Z$ are measurable spaces. Kernels, probability kernels, and finite kernels are
defined in {prf:ref}`def-transition-kernel`, and the measure $\mu\otimes\kappa$ on $X\times Y$, for an s-finite measure $\mu$ on $X$
and an s-finite kernel $\kappa$ from $X$ to $Y$, in {prf:ref}`def-composition-of-kernels`. The section of a set
$D\subseteq X\times Y$ at $x\in X$ is $D_x=\{y\in Y:(x,y)\in D\}$. The image of a measure $\rho$ on $X\times Y$ under the projection to
$X$ is written $\rho_X$, so $\rho_X(A)=\rho(A\times Y)$. The point mass at $y$ is $\delta_y$.

(sec-dm-densities)=
## Densities of kernels

If $\kappa$ and $\lambda$ are finite kernels from $X$ to $Y$, then for every $x\in X$ the measure $\kappa(x)$ has a Lebesgue decomposition
with respect to $\lambda(x)$ ({prf:ref}`thm-lebesgue-decomposition`). The point of the following theorem is that the densities for the
various points $x$ can be chosen together, as a measurable function of two variables.

:::{prf:theorem} Radon–Nikodym theorem for kernels
:label: thm-radon-nikodym-for-kernels

Let $Y$ be countably generated, and let $\kappa$ and $\lambda$ be finite kernels from $X$ to $Y$. There are a measurable function
$f\colon X\times Y\to[0,\infty)$ and a measurable set $N\subseteq X\times Y$ such that, for every $x\in X$, we have $\lambda(x)(N_x)=0$
and

$$
\kappa(x)(B)=\int_Bf(x,y)\,d\lambda(x)(y)+\kappa(x)(B\cap N_x)\quad\text{for all measurable sets }B\subseteq Y.
$$

So $f(x,\cdot)$ is a Radon–Nikodym derivative of $\kappa(x)$ with respect to $\lambda(x)$ for every $x\in X$. Moreover the sets
$\{x:\kappa(x)\ll\lambda(x)\}$ and $\{x:\kappa(x)\perp\lambda(x)\}$ are measurable.
:::

:::{prf:proof}
*First case.* Suppose that $\kappa(x)(B)\leq\lambda(x)(B)$ for all $x$ and $B$. Let $B_1,B_2,\dots$ be sets that generate the
$\sigma$-algebra of $Y$, and let $\mathcal{P}_n$ be the finite partition of $Y$ into the nonempty sets of the form $C_1\cap\dots\cap C_n$
with $C_i\in\{B_i,Y\setminus B_i\}$. For $y\in P\in\mathcal{P}_n$ let

$$
f_n(x,y)=\frac{\kappa(x)(P)}{\lambda(x)(P)}\quad\text{if }\lambda(x)(P)>0,\qquad f_n(x,y)=0\quad\text{if }\lambda(x)(P)=0.
$$

The functions $f_n\colon X\times Y\to[0,1]$ are measurable. If $P\in\mathcal{P}_m$ and $n\geq m$, then $P$ is a finite union of members of
$\mathcal{P}_n$, and so

$$
\int_Pf_n(x,y)\,d\lambda(x)(y)=\kappa(x)(P).
$$ (eq-dm-partition)

Let $n\geq m$. The function $f_m(x,\cdot)$ is constant on the members of $\mathcal{P}_m$. By {eq}`eq-dm-partition`, applied to $f_n$ and
to $f_m$, this gives $\int f_nf_m\,d\lambda(x)=\int f_m^2\,d\lambda(x)$, where we omit the variables of the functions. Hence

$$
\int(f_n-f_m)^2\,d\lambda(x)=\int f_n^2\,d\lambda(x)-\int f_m^2\,d\lambda(x).
$$ (eq-dm-cauchy)

So the numbers $a_n(x)=\int f_n^2\,d\lambda(x)$ form a nondecreasing sequence, and they are bounded by $\lambda(x)(Y)$. Let $a(x)$ be
their limit. The functions $a_n$ and $a$ are measurable by {prf:ref}`lem-integrals-against-a-kernel`(1). For $k\geq1$ let $n_k(x)$ be the
least integer $n\geq k$ with $a_n(x)\geq a(x)-8^{-k}$. The functions $n_k$ are measurable, and $n_k(x)\leq n_{k+1}(x)$. Therefore the
functions $g_k(x,y)=f_{n_k(x)}(x,y)$ are measurable on $X\times Y$, and so is $f=\limsup_kg_k$, with values in $[0,1]$.

Let $x\in X$. By {eq}`eq-dm-cauchy` we have $\int(g_{k+1}-g_k)^2\,d\lambda(x)\leq8^{-k}$. The set of the points $y$ with
$|g_{k+1}(x,y)-g_k(x,y)|\geq2^{-k}$ has at most the measure $4^k8^{-k}=2^{-k}$ by Markov's inequality. These numbers have a finite sum, so
$\lambda(x)$-almost every $y$ belongs to only finitely many of these sets, and for such a point $y$ the sequence $(g_k(x,y))_k$ converges
to $f(x,y)$. For $P\in\mathcal{P}_m$ we have $\int_Pg_k(x,y)\,d\lambda(x)(y)=\kappa(x)(P)$ for all $k\geq m$ by {eq}`eq-dm-partition`.
By the dominated convergence theorem it follows that $\int_Pf(x,y)\,d\lambda(x)(y)=\kappa(x)(P)$. The members of all partitions
$\mathcal{P}_m$, together with the empty set, form a $\pi$-system that generates the $\sigma$-algebra of $Y$. So
$\int_Bf(x,y)\,d\lambda(x)(y)=\kappa(x)(B)$ for every measurable set $B\subseteq Y$ ({prf:ref}`thm-uniqueness-of-measures`). The claim
holds with $N=\emptyset$.

*General case.* The first case for the kernels $\kappa$ and $\kappa+\lambda$ gives a measurable function $h\colon X\times Y\to[0,1]$
with $\kappa(x)(B)=\int_Bh(x,y)\,d(\kappa+\lambda)(x)(y)$. Then $\lambda(x)(B)=\int_B(1-h(x,y))\,d(\kappa+\lambda)(x)(y)$. Let
$N=\{h=1\}$, let $f=h/(1-h)$ outside $N$, and let $f=0$ on $N$. Then $\lambda(x)(N_x)=0$, and by
{prf:ref}`thm-integration-with-density`

$$
\int_Bf(x,y)\,d\lambda(x)(y)=\int_{B\setminus N_x}f(x,y)(1-h(x,y))\,d(\kappa+\lambda)(x)(y)=\kappa(x)(B\setminus N_x).
$$

This proves the formula. The two summands in it are the absolutely continuous and the singular part of $\kappa(x)$ with respect to
$\lambda(x)$ ({prf:ref}`thm-lebesgue-decomposition`). So $\kappa(x)\ll\lambda(x)$ if and only if $\kappa(x)(N_x)=0$, and
$\kappa(x)\perp\lambda(x)$ if and only if $\int f(x,y)\,d\lambda(x)(y)=0$. By {prf:ref}`lem-integrals-against-a-kernel`(1) both
conditions define measurable sets.
:::

:::{prf:proposition} Comparison of measures given by kernels
:label: prop-comparison-of-products-with-kernels

Let $Y$ be countably generated, let $\mu$ and $\nu$ be finite measures on $X$, and let $\kappa$ and $\lambda$ be finite kernels from $X$
to $Y$.

1. $\mu\otimes\kappa=\mu\otimes\lambda$ if and only if $\kappa(x)=\lambda(x)$ for $\mu$-almost every $x\in X$.
1. Let $g\colon X\to[0,\infty)$ be a Radon–Nikodym derivative of $\mu$ with respect to $\nu$, and let $f$ be the function of
   {prf:ref}`thm-radon-nikodym-for-kernels`. Then $(x,y)\mapsto g(x)f(x,y)$ is a Radon–Nikodym derivative of $\mu\otimes\kappa$ with
   respect to $\nu\otimes\lambda$.
1. Let $\kappa(x)\neq0$ for every $x\in X$. Then $\mu\otimes\kappa\ll\nu\otimes\lambda$ if and only if $\mu\ll\nu$ and
   $\kappa(x)\ll\lambda(x)$ for $\mu$-almost every $x$.
1. $\mu\otimes\kappa\perp\mu\otimes\lambda$ if and only if $\kappa(x)\perp\lambda(x)$ for $\mu$-almost every $x$.
:::

:::{prf:proof}
(1) If $\kappa(x)=\lambda(x)$ for almost every $x$, then the two measures are equal by definition. Conversely, let them be equal, and let
$\mathcal{B}$ be a countable $\pi$-system that contains $Y$ and generates the $\sigma$-algebra of $Y$. For $B\in\mathcal{B}$ and every
measurable set $A\subseteq X$ we have $\int_A\kappa(x)(B)\,d\mu(x)=\int_A\lambda(x)(B)\,d\mu(x)$, and so $\kappa(x)(B)=\lambda(x)(B)$ for
almost every $x$ ({prf:ref}`thm-uniqueness-of-densities`). Since $\mathcal{B}$ is countable, this holds for almost every $x$ for all
$B\in\mathcal{B}$ at once, and then $\kappa(x)=\lambda(x)$ by {prf:ref}`thm-uniqueness-of-measures`.

(2) Let $N$ be the set of {prf:ref}`thm-radon-nikodym-for-kernels`, and let $M\subseteq X$ be a measurable set with $\nu(M)=0$ and
$\mu(A)=\int_Ag\,d\nu+\mu(A\cap M)$ for every measurable set $A$ ({prf:ref}`thm-lebesgue-decomposition`). The set $L=(M\times Y)\cup N$
satisfies

$$
(\nu\otimes\lambda)(L)\leq\int_M\lambda(x)(Y)\,d\nu(x)+\int\lambda(x)(N_x)\,d\nu(x)=0.
$$

We may assume that $g=0$ on $M$ and $f=0$ on $N$. If $D\subseteq X\times Y$ is measurable and disjoint from $L$, then

$$
\begin{gathered}
(\mu\otimes\kappa)(D)=\int_{X\setminus M}\kappa(x)(D_x)\,d\mu(x)=\int g(x)\int_{D_x}f(x,y)\,d\lambda(x)(y)\,d\nu(x)\\
=\int_Dg(x)f(x,y)\,d(\nu\otimes\lambda)(x,y).
\end{gathered}
$$

So $\mu\otimes\kappa$ is the sum of the measure with the density $gf$ with respect to $\nu\otimes\lambda$ and of its restriction to the
null set $L$ of $\nu\otimes\lambda$. This is the Lebesgue decomposition of $\mu\otimes\kappa$.

(3) By (2) we have $\mu\otimes\kappa\ll\nu\otimes\lambda$ if and only if $(\mu\otimes\kappa)(L)=0$, that is, if and only if
$\int_M\kappa(x)(Y)\,d\mu(x)=0$ and $\int\kappa(x)(N_x)\,d\mu(x)=0$. Since $\kappa(x)(Y)>0$ for every $x$, the first equation says that
$\mu(M)=0$, that is, $\mu\ll\nu$. The second says that $\kappa(x)(N_x)=0$ for $\mu$-almost every $x$, that is, $\kappa(x)\ll\lambda(x)$.

(4) Let $\nu=\mu$ and $g=1$ in (2). By the uniqueness of the Lebesgue decomposition the two measures are mutually singular if and only if
the integral $\int\int f(x,y)\,d\lambda(x)(y)\,d\mu(x)$ is $0$. This holds if and only if $\int f(x,y)\,d\lambda(x)(y)=0$ for
$\mu$-almost every $x$, and the last equation says that $\kappa(x)\perp\lambda(x)$.
:::

(sec-dm-disintegrations)=
## Disintegrations

:::{prf:definition} Disintegrations of measures and kernels
:label: def-disintegration

Let $\rho$ be a finite measure on $X\times Y$. A *disintegration* of $\rho$ over $X$ is a probability kernel $\kappa$ from $X$ to $Y$
with $\rho=\rho_X\otimes\kappa$, that is, with

$$
\rho(D)=\int\kappa(x)(D_x)\,d\rho_X(x)\qquad\text{for every measurable set }D\subseteq X\times Y.
$$

More generally, let $\pi$ be a finite kernel from $W$ to $X\times Y$, and let $\pi_X$ be the kernel from $W$ to $X$ with
$\pi_X(w)=\pi(w)_X$. A *disintegration* of $\pi$ over $X$ is a probability kernel $\kappa$ from $W\times X$ to $Y$ with
$\pi=\pi_X\otimes\kappa$.
:::

A finite measure on $X\times Y$ is a finite kernel from a space with one point, and for such a kernel the two notions agree. If $\kappa$
is a disintegration of $\rho$, then $\int f\,d\rho=\int\int f(x,y)\,d\kappa(x)(y)\,d\rho_X(x)$ for every measurable function
$f\colon X\times Y\to[0,\infty]$ and for every $\rho$-integrable function $f$ with values in a Banach space
({prf:ref}`thm-products-of-kernels`). Conversely, if $\mu$ is a finite measure on $X$ and $\kappa$ is a probability kernel from $X$ to
$Y$, then $\mu$ is the image of $\mu\otimes\kappa$ under the projection to $X$, and so $\kappa$ is a disintegration of $\mu\otimes\kappa$.

:::{prf:theorem} Existence and uniqueness of disintegrations
:label: thm-existence-of-disintegrations

Let $Y$ be a nonempty standard Borel space.

1. Every finite measure $\rho$ on $X\times Y$ has a disintegration over $X$. If $\kappa$ and $\kappa'$ are two disintegrations of
   $\rho$, then $\kappa(x)=\kappa'(x)$ for $\rho_X$-almost every $x\in X$.
1. If $X$ is countably generated, then every finite kernel $\pi$ from $W$ to $X\times Y$ has a disintegration over $X$. If $\kappa$ and
   $\kappa'$ are two disintegrations of $\pi$, then for every $w\in W$ we have $\kappa(w,x)=\kappa'(w,x)$ for $\pi_X(w)$-almost every
   $x\in X$.
:::

:::{prf:proof}
The uniqueness in both items is {prf:ref}`prop-comparison-of-products-with-kernels`(1), because a standard Borel space is countably
generated. For the existence we treat both items together; in (1) let $W$ be a space with one point $w$, and let $\pi(w)=\rho$. By
{prf:ref}`cor-standard-borel-real` we may assume that $Y$ is a Borel subset of $\mathbb{R}$. For $t\in\mathbb{Q}$ and measurable sets
$A\subseteq X$ let

$$
\pi_t(w)(A)=\pi(w)\big(A\times(Y\cap(-\infty,t])\big).
$$

These are finite kernels from $W$ to $X$ with $\pi_t(w)(A)\leq\pi_X(w)(A)$. There is a measurable function $F_t\colon W\times X\to[0,1]$
with

$$
\pi_t(w)(A)=\int_AF_t(w,x)\,d\pi_X(w)(x)
$$ (eq-dm-distribution)

for all $w$ and $A$. In (1) this is the Radon–Nikodym theorem ({prf:ref}`thm-radon-nikodym`), and in (2) it is
{prf:ref}`thm-radon-nikodym-for-kernels`, where the singular parts vanish; the values can be taken in $[0,1]$ because the densities are
at most $1$ almost everywhere ({prf:ref}`thm-uniqueness-of-densities`).

Let $G$ be the set of the points $(w,x)$ for which the function $t\mapsto F_t(w,x)$ on $\mathbb{Q}$ is nondecreasing, has the limits $0$
for $t\to-\infty$ and $1$ for $t\to\infty$, and satisfies $F_t(w,x)=\lim_nF_{t+1/n}(w,x)$ for every $t\in\mathbb{Q}$. The set $G$ is
measurable. Let $w\in W$. We claim that $(w,x)\in G$ for $\pi_X(w)$-almost every $x$. If $s\leq t$, then $\pi_s(w)(A)\leq\pi_t(w)(A)$ for
every $A$, and so $F_s(w,x)\leq F_t(w,x)$ for almost every $x$. Hence the limits in question exist for almost every $x$. By the dominated
convergence theorem and {eq}`eq-dm-distribution`, the integral of $\lim_nF_{t+1/n}(w,\cdot)$ over $A$ is
$\lim_n\pi_{t+1/n}(w)(A)=\pi_t(w)(A)$, and the integrals of $\lim_nF_{-n}(w,\cdot)$ and of $\lim_nF_n(w,\cdot)$ over $A$ are $0$ and
$\pi_X(w)(A)$. This proves the claim ({prf:ref}`thm-uniqueness-of-densities`).

For $(w,x)\in G$ the function $t\mapsto\inf\{F_s(w,x):s\in\mathbb{Q},\,s>t\}$ on $\mathbb{R}$ is nondecreasing and continuous from the
right, it has the limits $0$ and $1$ at $-\infty$ and $\infty$, and for $t\in\mathbb{Q}$ its value is $F_t(w,x)$. By
{prf:ref}`thm-lebesgue-stieltjes` there is a unique probability measure $\kappa_0(w,x)$ on $\mathbb{R}$ with
$\kappa_0(w,x)((-\infty,t])=F_t(w,x)$ for every $t\in\mathbb{Q}$. For $(w,x)\notin G$ let $\kappa_0(w,x)$ be a point mass at a point
$y_0\in Y$ that does not depend on $(w,x)$. The Borel sets $B\subseteq\mathbb{R}$ for which $(w,x)\mapsto\kappa_0(w,x)(B)$ is measurable
and

$$
\pi(w)(A\times(B\cap Y))=\int_A\kappa_0(w,x)(B)\,d\pi_X(w)(x)
$$ (eq-dm-rectangles)

holds for all $w$ and $A$ form a Dynkin system. It contains the sets $(-\infty,t]$ with $t\in\mathbb{Q}$, which form a $\pi$-system that
generates the Borel sets. So it contains all Borel sets ({prf:ref}`thm-pi-lambda`). For $A=X$ and $B=\mathbb{R}\setminus Y$ the formula
{eq}`eq-dm-rectangles` gives $\kappa_0(w,x)(\mathbb{R}\setminus Y)=0$ for $\pi_X(w)$-almost every $x$. Let $\kappa(w,x)$ be the
restriction of $\kappa_0(w,x)$ to the Borel subsets of $Y$ if $\kappa_0(w,x)(Y)=1$, and let $\kappa(w,x)=\delta_{y_0}$ otherwise. Then
$\kappa$ is a probability kernel from $W\times X$ to $Y$, and by {eq}`eq-dm-rectangles` the finite measures $\pi(w)$ and
$(\pi_X\otimes\kappa)(w)$ agree on the sets $A\times B$. So they are equal ({prf:ref}`thm-uniqueness-of-measures`).
:::

:::{prf:example} Points of positive measure, and densities
:label: ex-disintegrations-by-formulas

1. Let $\rho$ be a finite measure on $X\times Y$, let $\kappa$ be a disintegration of $\rho$ over $X$, and let $x\in X$ be a point for
   which $\{x\}$ is measurable and $\rho(\{x\}\times Y)>0$. Then $\kappa(x)(B)=\rho(\{x\}\times B)/\rho(\{x\}\times Y)$ for every
   measurable set $B\subseteq Y$.
1. Let $\mu$ and $\nu$ be s-finite measures on $X$ and $Y$, let $f\colon X\times Y\to[0,\infty]$ be measurable with
   $\int f\,d(\mu\otimes\nu)<\infty$, and let $\rho$ be the measure with the density $f$ with respect to $\mu\otimes\nu$. Let
   $g(x)=\int f(x,y)\,d\nu(y)$, and let $\theta$ be a probability measure on $Y$. For $0<g(x)<\infty$ let $\kappa(x)$ be the measure with
   the density $y\mapsto f(x,y)/g(x)$ with respect to $\nu$, and otherwise let $\kappa(x)=\theta$. Then $\kappa$ is a disintegration of
   $\rho$ over $X$, and $\rho_X$ is the measure with the density $g$ with respect to $\mu$.
:::

:::{prf:proof}
(1) By definition $\rho(\{x\}\times B)=\int_{\{x\}}\kappa(x')(B)\,d\rho_X(x')=\kappa(x)(B)\,\rho_X(\{x\})$.

(2) By Tonelli's theorem $\rho(A\times Y)=\int_Ag\,d\mu$ for every measurable set $A\subseteq X$. So $\rho_X$ has the density $g$, and
$g<\infty$ holds $\mu$-almost everywhere. The map $\kappa$ is a probability kernel by {prf:ref}`prop-kernels-with-density`(1). For
a measurable set $D\subseteq X\times Y$

$$
\begin{gathered}
\int\kappa(x)(D_x)\,d\rho_X(x)=\int_{\{0<g<\infty\}}\frac{1}{g(x)}\int_{D_x}f(x,y)\,d\nu(y)\,g(x)\,d\mu(x)\\
=\int\int_{D_x}f(x,y)\,d\nu(y)\,d\mu(x)=\rho(D),
\end{gathered}
$$

because the inner integral is $0$ if $g(x)=0$.
:::

The hypothesis that $Y$ is a standard Borel space cannot be omitted, even if $Y$ is countably generated and its measurable sets separate
points.

:::{prf:example} A measure without a disintegration
:label: ex-measure-without-disintegration

Let $X=[0,1]$ with the Borel sets and Lebesgue measure $\ell$. Let $N\subseteq X$ be a set that contains no Borel set of positive measure
and is not contained in a Borel set of measure zero. Let $Y$ be the set $[0,1]$ with the $\sigma$-algebra that is generated by the Borel
sets and $N$.

1. The measurable sets of $Y$ are the sets $(B\cap N)\cup(B'\setminus N)$ with Borel sets $B$ and $B'$, and
   $P\big((B\cap N)\cup(B'\setminus N)\big)=\ell(B')$ defines a probability measure $P$ on $Y$ that extends $\ell$.
1. Let $\rho$ be the image of $P$ under the map $y\mapsto(y,y)$ from $Y$ to $X\times Y$. Then $\rho$ has no disintegration over $X$.
:::

:::{prf:proof}
We first show that such a set $N$ exists. Let $N\subseteq[0,1)$ contain exactly one element of every coset of $\mathbb{Q}$ in
$\mathbb{R}$. Let $C\subseteq N$ be a Borel set. The sets $C+q$ with $q\in\mathbb{Q}\cap[0,1]$ are disjoint subsets of $[0,2]$ with the
same measure, and so $\ell(C)=0$. The countably many translates of $N$ by rational numbers cover $\mathbb{R}$, and so $N$ is not contained
in a Borel set of measure zero.

(1) The sets $(B\cap N)\cup(B'\setminus N)$ form a $\sigma$-algebra, and it is the smallest one that contains the Borel sets and $N$. If
the sets with $B,B'$ and with $C,C'$ are equal, then the symmetric difference of $B'$ and $C'$ is contained in $N$, and so
$\ell(B')=\ell(C')$. If they are disjoint, then $B'\cap C'\subseteq N$, and so $\ell(B'\cap C')=0$. Therefore $P$ is well defined and
countably additive. For $B=B'$ we get $P(B)=\ell(B)$.

(2) We have $\rho_X=\ell$. Suppose that $\kappa$ is a disintegration of $\rho$ over $X$. If $C\subseteq[0,1]$ is a Borel set, then
$\int_A\kappa(x)(C)\,d\ell(x)=P(A\cap C)=\int_A1_C\,d\ell$ for every Borel set $A$, and so $\kappa(x)(C)=1_C(x)$ for almost every $x$. For
almost every $x$ this holds for all intervals $C$ with rational endpoints. Every set $\{x\}$ is an intersection of a decreasing sequence
of such intervals, and so $\kappa(x)(\{x\})=1$ for almost every $x$. For such a point $x$ we have $\kappa(x)(N)=1$ if $x\in N$, and
$\kappa(x)(N)=0$ otherwise. The set $A=\{x:\kappa(x)(N)=1\}$ is a Borel set. So there is a Borel set $M$ of measure zero with
$A\setminus M\subseteq N\subseteq A\cup M$. By the first property of $N$ we get $\ell(A)=0$. So $N$ is contained in the null set
$A\cup M$, a contradiction.
:::

:::{prf:theorem} Disintegration along a map
:label: thm-disintegration-along-a-map

Let $X$ be a nonempty standard Borel space, let $h\colon X\to Z$ be a measurable map, let $\mu$ be a finite measure on $X$, and let
$\nu=h_{*}\mu$.

1. There is a probability kernel $\kappa$ from $Z$ to $X$ such that

   $$
   \mu(A\cap h^{-1}(C))=\int_C\kappa(z)(A)\,d\nu(z)
   $$

   for all measurable sets $A\subseteq X$ and $C\subseteq Z$. In particular $\mu=\kappa\bullet\nu$. Two such kernels are equal at
   $\nu$-almost every $z\in Z$.
1. Let $Z$ be a standard Borel space or, more generally, a countably separated measurable space ({prf:ref}`def-countably-generated`). A
   probability kernel $\kappa$ from $Z$ to $X$ satisfies the condition in (1) if and only if $\mu=\kappa\bullet\nu$ and
   $\kappa(z)(h^{-1}(z))=1$ for $\nu$-almost every $z\in Z$.
:::

:::{prf:proof}
(1) Let $\rho$ be the image of $\mu$ under the map $x\mapsto(h(x),x)$ from $X$ to $Z\times X$. Then
$\rho(C\times A)=\mu(A\cap h^{-1}(C))$, and $\rho_Z=\nu$. So the kernels with the required property are the disintegrations of $\rho$ over
$Z$ ({prf:ref}`thm-uniqueness-of-measures`), and the claim is {prf:ref}`thm-existence-of-disintegrations`(1).

(2) Let $C_1,C_2,\dots$ be a sequence of measurable sets in $Z$ that separates the points of $Z$ and contains the complement of each of its
members; for standard Borel spaces there is one by {prf:ref}`prop-countably-generated`. Then $\{z\}$ is the intersection of the sets
$C_n$ with $z\in C_n$, for every $z\in Z$. So the sets $\{z\}$ and $h^{-1}(z)$ are measurable. If $\kappa$ satisfies the condition
in (1), then $\int_{C_n}\kappa(z)(h^{-1}(C_n))\,d\nu(z)=\mu(h^{-1}(C_n))=\nu(C_n)$, and so $\kappa(z)(h^{-1}(C_n))=1$ for $\nu$-almost
every $z\in C_n$. Therefore, for $\nu$-almost every $z$, this equation holds for every $n$ with $z\in C_n$, and then
$\kappa(z)(h^{-1}(z))=1$.
Conversely, let $\kappa(z)(h^{-1}(z))=1$ for almost every $z$, and let $\mu=\kappa\bullet\nu$. Then
$\kappa(z)(A\cap h^{-1}(C))=1_C(z)\kappa(z)(A)$ for almost every $z$, and the integral of the left-hand side is $\mu(A\cap h^{-1}(C))$.
:::

The condition on $Z$ in (2) cannot be omitted, not even if the points of $Z$ are measurable. Let $X=[0,1]$ with the Borel sets and Lebesgue
measure $\mu$, let $Z=[0,1]$ with the $\sigma$-algebra of the countable sets and their complements, and let $h$ be the identity map. Every
measurable set $C\subseteq Z$ is a null set, or its complement is one. So the constant kernel $\kappa(z)=\mu$ satisfies the condition in
(1), but $\kappa(z)(h^{-1}(z))=0$ for every $z\in Z$. If a group acts on $X$ and $Z$ by measurable maps and preserves $\mu$, and if $h$ is a
factor map, then each element of the group permutes the measures $\kappa(z)$ up to a null set
({prf:ref}`thm-equivariance-of-fibre-measures`).

:::{prf:corollary} Disintegration of s-finite measures
:label: cor-disintegration-of-s-finite-measures

Let $Y$ be a nonempty standard Borel space, and let $\rho$ be an s-finite measure on $X\times Y$.

1. There are a finite measure $\nu$ on $X$ and an s-finite kernel $\kappa$ from $X$ to $Y$ with $\rho=\nu\otimes\kappa$.
1. If $\rho_X$ is $\sigma$-finite, then there is a probability kernel $\kappa$ from $X$ to $Y$ with $\rho=\rho_X\otimes\kappa$. It is
   unique up to equality at $\rho_X$-almost every $x\in X$.
:::

:::{prf:proof}
(1) There is a finite measure $\rho'$ with the same null sets as $\rho$ ({prf:ref}`prop-s-finite-measures`(3)), and by
{prf:ref}`thm-radon-nikodym` the measure $\rho$ has a density $u$ with respect to $\rho'$. By
{prf:ref}`thm-existence-of-disintegrations` we have $\rho'=\nu\otimes\kappa'$ with $\nu=\rho'_X$ and a probability kernel $\kappa'$.
Let $\kappa=u\cdot\kappa'$ be the kernel with the density $u$. Then $\rho=\nu\otimes\kappa$ by
{prf:ref}`prop-kernels-with-density`(3).

(2) By {prf:ref}`prop-strictly-positive-integrable-function` there is a measurable function $g\colon X\to(0,\infty)$ with
$\int g\,d\rho_X<\infty$. The measure $\rho'$ with the density $(x,y)\mapsto g(x)$ with respect to $\rho$ is finite, and $\rho'_X$ has the
density $g$ with respect to $\rho_X$. Let $\kappa$ be a disintegration of $\rho'$. By {prf:ref}`prop-kernels-with-density`(3) the
measure $\rho'=\rho'_X\otimes\kappa$ has the density $(x,y)\mapsto g(x)$ also with respect to $\rho_X\otimes\kappa$. Multiplication with
the density $1/g$ gives $\rho=\rho_X\otimes\kappa$. If $\rho=\rho_X\otimes\kappa'$ for another probability kernel, then $\kappa'$ is a
disintegration of $\rho'$, and the uniqueness follows from {prf:ref}`thm-existence-of-disintegrations`(1), because $\rho_X$ and
$\rho'_X$ have the same null sets.
:::

% history

According to Kallenberg, the disintegration of measures on a product space is due to Doob (p. 854 of {cite}`Kallenberg2021`), in a paper of
1938 {cite:p}`Doob1938` that we have not read for this page. Dieudonné showed in 1948, with the measure of
{prf:ref}`ex-measure-without-disintegration`, that a general theorem of Halmos, whose proof used a theorem of Doob's paper, needs
further hypotheses, and gave the place of the error in the paper of 1938 (pp. 41–42 of {cite}`Dieudonne1948LebesgueNikodym`). The same work
proves that a disintegration exists for the quotient map from a compact metrisable space to a Hausdorff quotient (Théorème 5,
p. 46 of {cite}`Dieudonne1948LebesgueNikodym`). Kallenberg remarks that the formula for integrals which corresponds to the disintegration is rarely
stated, although it is often used (p. 854 of {cite}`Kallenberg2021`).

The text follows Kallenberg (Chapters 3 and 9 of {cite}`Kallenberg2021`) and Mathlib. The examples are from Billingsley's book (Section 33
of {cite}`Billingsley1995`) and from the paper of Dieudonné, and the disintegration along a map is, for standard Borel spaces, an exercise
in the book of Kechris (Exercise 17.35 of {cite}`Kechris1995`). For kernels whose parameter lies in an arbitrary measurable space, the
theorem of Radon and Nikodym and the existence of disintegrations are proved in Mathlib with martingales; the proof given here uses the same
idea for the densities.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/Probability/Kernel`: the files
`RadonNikodym.lean`, `CompProdEqIff.lean`, `Composition/RadonNikodym.lean`, and
`Composition/AbsolutelyContinuous.lean` (by Rémy Degenne, the last one with Lorenzo Luccioli),
`Disintegration/Basic.lean` (by Yaël Dillies, Kin Yau James Wong, and Rémy Degenne),
`Disintegration/StandardBorel.lean` and `CondDistrib.lean` (by Rémy Degenne), and
`Disintegration/Unique.lean` (by Kexing Ying and Rémy Degenne). One link, for {prf:ref}`thm-disintegration-along-a-map`(2), points to
Tau Ceti, to the file `TauCeti/Dynamics/Ergodic/Action/Factor/Disintegration.lean` (by the Tau Ceti contributors).
