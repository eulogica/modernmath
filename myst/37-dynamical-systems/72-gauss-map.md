(sec-gauss-map)=
# The Gauss map

The Gauss map takes a number between $0$ and $1$ to the fractional part of its reciprocal. It removes the first partial quotient from the
continued fraction expansion of the number, and it is ergodic for the Gauss measure, the probability measure on $[0,1)$ with the density
$\frac1{(1+x)\log2}$. So the ergodic theorem describes the partial quotients of almost every number. For example, the number $x=\sqrt2-1$
satisfies $\frac1x=2+x$. So it is a fixed point of the Gauss map, and all its partial quotients are equal to $2$, if the integer part $0$ is
not counted. For almost every number, in contrast, the proportion of the partial quotients that are equal to $2$ is
$\log_2\frac98\approx0.17$.

This page contains, as its main results, the invariance of the Gauss measure under the Gauss map
({prf:ref}`thm-invariance-of-the-gauss-measure`); the ergodicity of the Gauss map ({prf:ref}`thm-ergodicity-of-the-gauss-map`), with the
uniqueness of the Gauss measure, up to a constant factor, among the absolutely continuous invariant measures
({prf:ref}`cor-uniqueness-of-the-gauss-measure`); the theorem that the Gauss map is mixing ({prf:ref}`thm-mixing-of-the-gauss-map`), with
the Gauss–Kuzmin theorem, which says that the distribution, for Lebesgue measure on $[0,1)$, of what remains of a number after $n$ partial
quotients tends to the Gauss measure ({prf:ref}`cor-gauss-kuzmin-theorem`); the frequencies of the partial quotients of almost every number
({prf:ref}`thm-frequencies-of-partial-quotients`); Khinchin's theorem on the geometric means of the partial quotients
({prf:ref}`thm-khinchin-constant`); and Lévy's theorem on the growth of the denominators of the convergents ({prf:ref}`thm-levy-constant`).

It also contains the definitions of the Gauss map ({prf:ref}`def-gauss-map`) and of the Gauss measure ({prf:ref}`def-gauss-measure`); the
inverse branches of the Gauss map ({prf:ref}`prop-inverse-branches-of-the-gauss-map`) and its measurability
({prf:ref}`prop-measurability-of-the-gauss-map`); its relation to continued fractions ({prf:ref}`prop-gauss-map-and-continued-fractions`);
the values of the Gauss measure on intervals ({prf:ref}`prop-values-of-the-gauss-measure`) and on the set of the numbers with a given first
partial quotient ({prf:ref}`cor-gauss-measure-and-the-first-partial-quotient`), and its null sets
({prf:ref}`prop-null-sets-of-the-gauss-measure`); the sets of the numbers whose first partial quotients are given
({prf:ref}`prop-cylinders-of-the-gauss-map`), the estimate for them on which the proofs of ergodicity and mixing rest
({prf:ref}`prop-distortion-of-the-gauss-map`), and a criterion for conull sets ({prf:ref}`lem-sets-with-a-proportion-of-every-cylinder`);
the arithmetic means of the partial quotients, which tend to infinity for almost every number
({prf:ref}`prop-arithmetic-means-of-partial-quotients`); and the Farey map, which induces the Gauss map on the interval $(\frac12,1]$ and
preserves an infinite measure ({prf:ref}`ex-farey-map`).

**Conventions.** On this page $\lambda$ is Lebesgue measure on the Borel sets of $[0,1)$, and $J$ is the set of the irrational numbers in
$(0,1)$, whose complement in $[0,1)$ is countable and therefore a null set. The floor $\lfloor t\rfloor$ of a real number $t$ is the
greatest integer that is at most $t$, $\log$ is the natural logarithm, and $\log_2t=\frac{\log t}{\log2}$. For $x\in[0,1)$ let
$\alpha_k(x)$, $a_k(x)$, $p_k(x)$, $q_k(x)$, and $\delta_k(x)$ be the numbers that belong to the continued fraction expansion of $x$ by
{prf:ref}`def-continued-fraction-expansion`. So $a_0(x)=0$, the numbers $a_k(x)$ with $k\geq1$ are positive integers, and they are defined
for every $k$ if and only if $x$ is irrational ({prf:ref}`prop-finite-continued-fractions`). The number $a_0(x)=0$ is not counted among the
first partial quotients of $x$. The terms invariant measure and ergodic are those of {prf:ref}`def-measure-preserving-map` and
{prf:ref}`def-ergodic-map`.

(sec-gauss-map-and-continued-fractions)=
## The map and continued fractions

:::{prf:definition} Gauss map
:label: def-gauss-map

The *Gauss map* is the map $G\colon[0,1)\to[0,1)$ with

$$
G(x)=\frac1x-\Big\lfloor\frac1x\Big\rfloor\quad\text{for }0<x<1,\qquad G(0)=0 .
$$
:::

For $0<x<1$ the integer part of $\frac1x$ is the partial quotient $a_1(x)$, and so the definition says that $x=\frac1{a_1(x)+G(x)}$. On the
set of the points $x$ with a given value $a_1(x)=a$ the Gauss map is therefore injective, and $y\mapsto\frac1{a+y}$ is the inverse map.

:::{prf:proposition} Inverse branches
:label: prop-inverse-branches-of-the-gauss-map

1. Let $a\geq1$ be an integer, and let $y\in[0,1)$ with $a+y>1$. Then $x=\frac1{a+y}$ is in $(0,1)$, $\lfloor\frac1x\rfloor=a$, and
   $G(x)=y$. If $y$ is irrational, then so is $x$.
1. Let $y\in(0,1)$. The points $x\in[0,1)$ with $G(x)=y$ are the numbers $\frac1{a+y}$ with integers $a\geq1$. The points $x\in[0,1)$ with
   $G(x)=0$ are $0$ and the numbers $\frac1a$ with integers $a\geq2$. In particular $G$ is surjective.
:::

:::{prf:proof}
(1) We have $\frac1x=a+y>1$ and $0\leq y<1$, and $\frac1x$ is irrational if $y$ is. (2) If $0<x<1$ and $a=\lfloor\frac1x\rfloor$, then
$a\geq1$ and $\frac1x=a+G(x)$. So the points $x\in(0,1)$ with $G(x)=y$ are of the form $\frac1{a+y}$, and by (1) all these numbers have the
property, except $\frac11=1$ in the case $y=0$. Moreover $G(0)=0$.
:::

:::{prf:proposition} Measurability of the Gauss map
:label: prop-measurability-of-the-gauss-map

The map $G$ is Borel measurable, and for every irrational number $x\in[0,1)$ the number $G(x)$ is irrational.
:::

:::{prf:proof}
For every integer $a\geq1$ the map $G$ is equal to the continuous function $x\mapsto\frac1x-a$ on the interval
$(\frac1{a+1},\frac1a]\cap(0,1)$, and these intervals and $\{0\}$ cover $[0,1)$. So $G$ is measurable by
{prf:ref}`prop-measurable-in-pieces`(1). If $x$ is irrational, then so is $\frac1x$, and $G(x)$ differs from this number by an integer.
:::

:::{prf:proposition} The Gauss map and continued fractions
:label: prop-gauss-map-and-continued-fractions

Let $x\in[0,1)$.

1. We have $G^k(x)=\alpha_k(x)-a_k(x)$ for every $k\in\mathbb{N}$ for which $a_k(x)$ is defined. If $a_{k+1}(x)$ is defined, then
   $G^k(x)\neq0$ and $a_{k+1}(x)=\lfloor\frac1{G^k(x)}\rfloor=a_1(G^k(x))$. If the expansion of $x$ ends at $L$, then $G^k(x)=0$ for every
   $k\geq L$.
1. For every $n\in\mathbb{N}$ for which $a_n(x)$ is defined,

   $$
   \delta_n(x)=\prod_{k=0}^nG^k(x)\qquad\text{and}\qquad
   x=\frac{p_n(x)+G^n(x)\,p_{n-1}(x)}{q_n(x)+G^n(x)\,q_{n-1}(x)}.
   $$
:::

:::{prf:proof}
We write $\alpha_k$, $a_k$, $p_k$, $q_k$, and $\delta_k$ for the numbers that belong to $x$. (1) For $k=0$ we have $\alpha_0-a_0=x$. Let
$G^k(x)=\alpha_k-a_k$. If this number is $0$, then $\alpha_k\in\mathbb{Z}$, the expansion ends at $k$, and $G^m(x)=0$ for $m\geq k$.
Otherwise $\alpha_{k+1}=\frac1{G^k(x)}$ and $a_{k+1}=\lfloor\frac1{G^k(x)}\rfloor$ are defined, and
$\alpha_{k+1}-a_{k+1}=G(G^k(x))=G^{k+1}(x)$. The equation $a_1(y)=\lfloor\frac1y\rfloor$ for $y\in(0,1)$ is the definition of $a_1$.

(2) We show that $\delta_n=G^n(x)\,\delta_{n-1}$. If $a_{n+1}$ is defined, then $\alpha_{n+1}=\frac1{G^n(x)}$ by (1), and
$\delta_{n-1}=\alpha_{n+1}\delta_n$ by {prf:ref}`prop-convergents-of-continued-fractions`(3). Otherwise $\alpha_n\in\mathbb{Z}$, and both
sides are $0$ by {prf:ref}`prop-convergents-of-continued-fractions`(2) and by (1). Since $\delta_{-1}=1$, the first formula follows. By
{prf:ref}`prop-convergents-of-continued-fractions`(2), and by the definition of $p_{-1}$, $q_{-1}$, and $\delta_{-1}$ if $n=0$, we have
$q_nx-p_n=(-1)^n\delta_n$ and $q_{n-1}x-p_{n-1}=(-1)^{n-1}\delta_{n-1}$. Hence

$$
(q_nx-p_n)+G^n(x)(q_{n-1}x-p_{n-1})=(-1)^n\big(\delta_n-G^n(x)\,\delta_{n-1}\big)=0 .
$$

This is the second formula, since $q_n\geq1$ and $q_{n-1}\geq0$.
:::

So if $x$ has the expansion $0,a_1,a_2,a_3,\dots$, then $G(x)$ has the expansion $0,a_2,a_3,\dots$. The fixed points of $G$ are $0$ and the
numbers $x_a=\frac12\big(\sqrt{a^2+4}-a\big)$ with integers $a\geq1$, which are the positive solutions of $x=\frac1{a+x}$ and have the
expansion $0,a,a,a,\dots$.

(sec-gauss-measure)=
## The Gauss measure

Lebesgue measure is not invariant under the Gauss map: the set $G^{-1}([0,\frac12))$ contains the intervals $(\frac23,1)$,
$(\frac25,\frac12)$, $(\frac27,\frac13)$, and $(\frac29,\frac14)$, whose lengths have the sum $\frac{641}{1260}>\frac12$. A measure with the
same null sets is invariant.

:::{prf:definition} Gauss measure
:label: def-gauss-measure

The *Gauss measure* is the measure $\gamma$ on the Borel sets of $[0,1)$ with the density $x\mapsto\frac1{(1+x)\log2}$ with respect to
$\lambda$, that is,

$$
\gamma(B)=\frac1{\log2}\int_B\frac{dx}{1+x}.
$$
:::

:::{prf:proposition} Values of the Gauss measure
:label: prop-values-of-the-gauss-measure

For $0\leq s\leq t\leq1$ the intervals in $[0,1)$ with the endpoints $s$ and $t$ have the Gauss measure $\log_2\frac{1+t}{1+s}$. In
particular $\gamma$ is a probability measure.
:::

:::{prf:proof}
The function $x\mapsto\log(1+x)$ has the derivative $\frac1{1+x}$, and {prf:ref}`thm-second-fundamental-theorem-of-calculus`(1) applies. For
$s=0$ and $t=1$ the value is $1$.
:::

:::{prf:corollary} Numbers with a given first partial quotient
:label: cor-gauss-measure-and-the-first-partial-quotient

For every integer $r\geq1$ the set $I_r=\{y\in(0,1):\lfloor\frac1y\rfloor=r\}$ has the Gauss measure
$\gamma(I_r)=\log_2\big(1+\frac1{r(r+2)}\big)$.
:::

:::{prf:proof}
The set $I_r$ consists of the points $y\in(0,1)$ with $\frac1{r+1}<y\leq\frac1r$. So by {prf:ref}`prop-values-of-the-gauss-measure`

$$
\gamma(I_r)=\log_2\frac{1+\frac1r}{1+\frac1{r+1}}=\log_2\frac{(r+1)^2}{r(r+2)},
$$

and $(r+1)^2=r(r+2)+1$.
:::

:::{prf:proposition} Null sets of the Gauss measure
:label: prop-null-sets-of-the-gauss-measure

The Gauss measure $\gamma$ and Lebesgue measure $\lambda$ on $[0,1)$ have the same null sets.
:::

:::{prf:proof}
The density of $\gamma$ has values between $\frac1{2\log2}$ and $\frac1{\log2}$. So
$\frac1{2\log2}\lambda(B)\leq\gamma(B)\leq\frac1{\log2}\lambda(B)$ for every Borel set $B\subseteq[0,1)$, by
{prf:ref}`prop-rules-for-densities`(1).
:::

So a statement holds for almost every number with respect to $\gamma$ if and only if it does so with respect to Lebesgue measure.

:::{prf:theorem} Invariance of the Gauss measure
:label: thm-invariance-of-the-gauss-measure

The Gauss map $G$ preserves the Gauss measure $\gamma$.
:::

:::{prf:proof}
Let $0<t<1$. By {prf:ref}`prop-inverse-branches-of-the-gauss-map`(1) and (2) the set $G^{-1}([0,t))$ consists of $0$ and of the points of
$(0,1)$ that lie in one of the disjoint intervals $(\frac1{a+t},\frac1a]$ with integers $a\geq1$. By
{prf:ref}`prop-values-of-the-gauss-measure` the interval that belongs to $a$ has the Gauss measure

$$
\log_2\frac{1+\frac1a}{1+\frac1{a+t}}=\log_2\Big(\frac{a+1}a\cdot\frac{a+t}{a+1+t}\Big).
$$

The product of the numbers $\frac{a+1}a\cdot\frac{a+t}{a+1+t}$ for $1\leq a\leq N$ is $(N+1)\frac{1+t}{N+1+t}$, and it converges to $1+t$
for $N\to\infty$. So $\gamma(G^{-1}([0,t)))=\log_2(1+t)=\gamma([0,t))$. The intervals $[0,t)$ with $0<t<1$ form a $\pi$-system that
generates the Borel sets of $[0,1)$, and $\gamma$ is finite. The claim follows with {prf:ref}`prop-measure-preserving-on-generators`.
:::

(sec-gauss-map-ergodicity)=
## Ergodicity

The proof that $G$ is ergodic compares an invariant set with the sets of the numbers whose first $n$ partial quotients are given. The
iterate $G^n$ stretches each of these small sets over the whole interval, and it does so almost evenly.

:::{prf:proposition} Numbers with given first partial quotients
:label: prop-cylinders-of-the-gauss-map

Let $J$ be the set of the irrational numbers in $(0,1)$. Let $n\in\mathbb{N}$, let $a_1,\dots,a_n\geq1$ be integers, let $p_{-1}=1$,
$q_{-1}=0$, $p_0=0$, $q_0=1$, and let $p_k=a_kp_{k-1}+p_{k-2}$ and $q_k=a_kq_{k-1}+q_{k-2}$ for $1\leq k\leq n$. Let $\Delta$ be the set of
the numbers $x\in J$ whose partial quotients satisfy $a_k(x)=a_k$ for $1\leq k\leq n$.

1. The map $G^n$ takes $\Delta$ bijectively onto $J$, and the inverse map is the restriction to $J$ of

   $$
   \psi\colon[0,1]\to[0,1],\qquad\psi(y)=\frac{p_n+y\,p_{n-1}}{q_n+y\,q_{n-1}} .
   $$

1. The set $\Delta$ consists of the irrational numbers between $\frac{p_n}{q_n}$ and $\frac{p_n+p_{n-1}}{q_n+q_{n-1}}$, and
   $\lambda(\Delta)=\frac1{q_n(q_n+q_{n-1})}$.
1. We have $q_n\geq2^{(n-1)/2}$.
:::

:::{prf:proof}
(1) Let $x\in\Delta$. Then $p_k=p_k(x)$ and $q_k=q_k(x)$ for $k\leq n$, and so $\psi(G^n(x))=x$ by
{prf:ref}`prop-gauss-map-and-continued-fractions`(2). By {prf:ref}`prop-measurability-of-the-gauss-map` we have $G^n(x)\in J$. So $G^n$ is
injective on $\Delta$. Conversely let $y\in J$. We define $x_n=y$ and $x_{k-1}=\frac1{a_k+x_k}$ for $k=n,\dots,1$. By
{prf:ref}`prop-inverse-branches-of-the-gauss-map`(1) these numbers are in $J$, and $G(x_{k-1})=x_k$ and $\lfloor\frac1{x_{k-1}}\rfloor=a_k$.
So $x=x_0$ satisfies $G^{k-1}(x)=x_{k-1}$, hence $a_k(x)=a_k$ for $1\leq k\leq n$ by {prf:ref}`prop-gauss-map-and-continued-fractions`(1),
and $G^n(x)=y$. In particular $\Delta$ is not empty, and {prf:ref}`prop-convergents-of-continued-fractions` applies to the numbers $p_k$ and
$q_k$.

(2) By {prf:ref}`prop-convergents-of-continued-fractions`(1) we have $p_{n-1}q_n-p_nq_{n-1}=(-1)^n$, and so for $y,z\in[0,1]$

$$
\psi(z)-\psi(y)=\frac{(-1)^n(z-y)}{(q_n+zq_{n-1})(q_n+yq_{n-1})} .
$$

So $\psi$ is continuous and strictly monotone, and it maps $[0,1]$ onto the closed interval with the endpoints $\psi(0)=\frac{p_n}{q_n}$ and
$\psi(1)=\frac{p_n+p_{n-1}}{q_n+q_{n-1}}$. The difference of the endpoints is $\pm\frac1{q_n(q_n+q_{n-1})}$. This interval is contained in
$[0,1]$, because the set $\psi(J)=\Delta$ is dense in it. If $y$ is rational, then so is $\psi(y)$. Conversely let $x=\psi(y)$ be rational.
Then $y\,(q_{n-1}x-p_{n-1})=p_n-q_nx$. The two brackets are not both $0$, because $p_{n-1}q_n\neq p_nq_{n-1}$, and so $y$ is rational. Hence
$\Delta=\psi(J)$ is the set of all irrational numbers in the interval.

(3) We have $q_0=1$, $q_1=a_1\geq1$ if $n\geq1$, and $q_k\geq q_{k-1}+q_{k-2}\geq2q_{k-2}$ for $2\leq k\leq n$, because the numbers
$q_0,q_1,\dots,q_n$ do not decrease ({prf:ref}`prop-convergents-of-continued-fractions`(4)). The inequality follows by induction.
:::

By (2) and (3) we have $\lambda(\Delta)\leq q_n^{-2}\leq2^{1-n}$. So the sets $\Delta$ become arbitrarily small as $n$ grows.

We call the sets $\Delta$ of this proposition, for all $n\in\mathbb{N}$ and all $a_1,\dots,a_n$, the cylinders of the Gauss map. On a
cylinder with $n$ given partial quotients the map $G^n$ changes the proportions of sets only by a factor that is bounded independently of
$n$ and of the cylinder.

:::{prf:proposition} Bounded distortion
:label: prop-distortion-of-the-gauss-map

Let $n\in\mathbb{N}$, let $a_1,\dots,a_n\geq1$ be integers, and let $\Delta$ be the set of the irrational numbers $x\in(0,1)$ whose partial
quotients satisfy $a_k(x)=a_k$ for $1\leq k\leq n$. For every Borel set $B\subseteq[0,1)$

$$
\tfrac12\,\lambda(\Delta)\,\lambda(B)\leq\lambda\big(\Delta\cap G^{-n}(B)\big)\leq2\,\lambda(\Delta)\,\lambda(B).
$$
:::

:::{prf:proof}
With the notation of {prf:ref}`prop-cylinders-of-the-gauss-map` we have $\Delta\cap G^{-n}(B)=\psi(B\cap J)$. The function $\psi$ has the
derivative $\frac{(-1)^n}{(q_n+yq_{n-1})^2}$, and it maps $(0,1)$ bijectively onto an open interval. So
{prf:ref}`cor-change-of-variables-for-diffeomorphisms` gives

$$
\lambda\big(\Delta\cap G^{-n}(B)\big)=\int_B\frac{dy}{(q_n+yq_{n-1})^2} .
$$

Since $0\leq q_{n-1}\leq q_n$, the integrand is at most $\frac1{q_n^2}\leq\frac2{q_n(q_n+q_{n-1})}$ and at least
$\frac1{(q_n+q_{n-1})^2}\geq\frac1{2q_n(q_n+q_{n-1})}$. Here $\frac1{q_n(q_n+q_{n-1})}=\lambda(\Delta)$.
:::

By this proposition an invariant set $B$ of positive measure takes up at least the proportion $\frac12\lambda(B)$ of every cylinder. Since
the cylinders become arbitrarily small, the complement of $B$ must then be a null set, by the following lemma.

:::{prf:lemma} Sets with a fixed proportion of every cylinder
:label: lem-sets-with-a-proportion-of-every-cylinder

Let $B\subseteq[0,1)$ be a Borel set, and let $c>0$. Suppose that $\lambda(\Delta\cap B)\geq c\,\lambda(\Delta)$ for every cylinder
$\Delta$, that is, for every set $\Delta$ of the irrational numbers $x\in(0,1)$ with $a_k(x)=a_k$ for $1\leq k\leq n$, where
$n\in\mathbb{N}$ and $a_1,\dots,a_n\geq1$ are integers. Then $\lambda(B)=1$.
:::

:::{prf:proof}
Let $E=[0,1)\setminus B$, and let $\varepsilon>0$. By {prf:ref}`thm-regularity-metrizable`(1) there is an open subset $U$ of $[0,1)$ with
$E\subseteq U$ and $\lambda(U\setminus E)<\varepsilon$. We divide $U\cap J$ into cylinders. For $x\in J$ and $n\in\mathbb{N}$ let
$\Delta_n(x)$ be the cylinder of the numbers in $J$ whose partial quotients $a_1,\dots,a_n$ are the same as those of $x$. By
{prf:ref}`prop-cylinders-of-the-gauss-map`(2) and (3) it is contained in an interval of length at most $2^{1-n}$ that contains $x$. So for
$x\in U\cap J$ there is a least $n\in\mathbb{N}$ with $\Delta_n(x)\subseteq U$, which we denote by $n(x)$. Let $\mathcal{D}$ be the family
of the cylinders $\Delta_{n(x)}(x)$ for all $x\in U\cap J$. There are only countably many cylinders, and the union of $\mathcal{D}$ is
$U\cap J$. Two different members of $\mathcal{D}$ are disjoint: if $z$ is a common point of the members that belong to $x$ and $y$, and if
$n(x)\leq n(y)$, then $\Delta_{n(x)}(y)=\Delta_{n(x)}(z)=\Delta_{n(x)}(x)\subseteq U$, and so $n(y)=n(x)$ by the choice of $n(y)$, and the
two members are equal. Hence

$$
\lambda(U\cap B)=\sum_{\Delta\in\mathcal{D}}\lambda(\Delta\cap B)\geq c\sum_{\Delta\in\mathcal{D}}\lambda(\Delta)
=c\,\lambda(U)\geq c\,\lambda(E).
$$

Since $U\cap B=U\setminus E$, the left-hand side is less than $\varepsilon$. As $\varepsilon$ was arbitrary, $\lambda(E)=0$.
:::

:::{prf:theorem} Ergodicity of the Gauss map
:label: thm-ergodicity-of-the-gauss-map

The Gauss map $G$ is ergodic for the Gauss measure $\gamma$. So every Borel set $B\subseteq[0,1)$ with $G^{-1}(B)=B$ has Lebesgue measure
$0$ or $1$.
:::

:::{prf:proof}
Let $B\subseteq[0,1)$ be a Borel set with $G^{-1}(B)=B$ and $\lambda(B)>0$. By {prf:ref}`prop-distortion-of-the-gauss-map` every cylinder
$\Delta$, with $n$ given partial quotients, satisfies

$$
\lambda(\Delta\cap B)=\lambda\big(\Delta\cap G^{-n}(B)\big)\geq\tfrac12\,\lambda(B)\,\lambda(\Delta).
$$

Hence $\lambda(B)=1$ by {prf:ref}`lem-sets-with-a-proportion-of-every-cylinder` with $c=\frac12\lambda(B)$.

So $\lambda(B)$ is $0$ or $1$, and therefore $\gamma(B)=0$ or $\gamma([0,1)\setminus B)=0$ by
{prf:ref}`prop-null-sets-of-the-gauss-measure`. By {prf:ref}`thm-invariance-of-the-gauss-measure` the map $G$ preserves $\gamma$, and by
{prf:ref}`thm-ergodicity-and-invariant-sets`(1) it is ergodic.
:::

:::{prf:corollary} Uniqueness of the Gauss measure
:label: cor-uniqueness-of-the-gauss-measure

Let $\nu$ be a measure on the Borel sets of $[0,1)$ that is absolutely continuous with respect to Lebesgue measure and invariant under the
Gauss map. Then $\nu=c\gamma$ for some $c\in[0,\infty]$. In particular $\gamma$ is the only absolutely continuous invariant probability
measure of $G$.
:::

:::{prf:proof}
By {prf:ref}`prop-null-sets-of-the-gauss-measure` the measure $\nu$ is absolutely continuous with respect to $\gamma$, and
{prf:ref}`thm-invariant-measures-absolutely-continuous-to-ergodic` applies.
:::

The Gauss map has many other invariant probability measures, for example the point masses at its fixed points.

(sec-gauss-map-mixing)=
## Mixing

Since $G$ is ergodic, the arithmetic means of the numbers $\gamma(A\cap G^{-k}(B))$ with $0\leq k<n$ converge to $\gamma(A)\gamma(B)$ as
$n\to\infty$, for all Borel sets $A,B\subseteq[0,1)$ ({prf:ref}`thm-ergodicity-and-averages`). In fact the numbers themselves converge. The
reason is that a set which can be described by the partial quotients from the $n$th one on, for every $n$, is a null set or conull.

:::{prf:theorem} Mixing of the Gauss map
:label: thm-mixing-of-the-gauss-map

The Gauss map $G$ is mixing for the Gauss measure $\gamma$, that is, for all Borel sets $A,B\subseteq[0,1)$

$$
\gamma\big(A\cap G^{-n}(B)\big)\to\gamma(A)\,\gamma(B)\qquad\text{as }n\to\infty .
$$
:::

:::{prf:proof}
By {prf:ref}`thm-invariance-of-the-gauss-measure` the map $G$ preserves $\gamma$. By {prf:ref}`prop-null-sets-of-the-gauss-measure` the
words almost everywhere and conull have the same meaning for $\gamma$ and for $\lambda$.

(i) Let $C\subseteq[0,1)$ be a Borel set such that for every $n\in\mathbb{N}$ there is a Borel set $C_n$ with $C=G^{-n}(C_n)$ almost
everywhere. We show that $C$ is a null set or conull. Let $\lambda(C)>0$, and let $n\in\mathbb{N}$. The cylinders with $n$ given partial
quotients are disjoint, there are countably many of them, and their union is $J$. We add the upper bounds of
{prf:ref}`prop-distortion-of-the-gauss-map` for $C_n$ over these cylinders and obtain $\lambda(C)=\lambda(G^{-n}(C_n))\leq2\,\lambda(C_n)$.
So by the lower bound each of them satisfies

$$
\lambda(\Delta\cap C)=\lambda\big(\Delta\cap G^{-n}(C_n)\big)\geq\tfrac12\,\lambda(C_n)\,\lambda(\Delta)
\geq\tfrac14\,\lambda(C)\,\lambda(\Delta).
$$

This holds for every $n$, and hence for all cylinders. By {prf:ref}`lem-sets-with-a-proportion-of-every-cylinder` we have $\lambda(C)=1$.

(ii) Let $L^2(\gamma)$ be the Hilbert space of real functions ({prf:ref}`ex-hilbert-spaces`(2)), and let $Uf=f\circ G$ for
$f\in L^2(\gamma)$. By {prf:ref}`prop-invariant-measures-and-integrals`(2) this is a linear map of $L^2(\gamma)$ into itself that preserves
the norm. So for $n\in\mathbb{N}$ the image $H_n$ of $U^n$ is a closed subspace, and $H_{n+1}\subseteq H_n$. The intersection
$H=\bigcap_nH_n$ contains the constant functions. Conversely let $h$ be a Borel function in $H$. For every $n$ there is a Borel function
$h_n$ with $h=h_n\circ G^n$ almost everywhere. For $r\in\mathbb{Q}$ the set $\{h>r\}$ is therefore equal to $G^{-n}(\{h_n>r\})$ almost
everywhere, for every $n$, and by (i) it is a null set or conull. It follows that $h$ is equal almost everywhere to a constant, namely to
the supremum of the numbers $r\in\mathbb{Q}$ for which $\{h>r\}$ is conull. So $H$ consists of the constant functions.

(iii) The orthogonal complements $H_n^\perp$ increase with $n$, and so their union $W$ is a subspace. By
{prf:ref}`prop-orthogonal-complement`(2) we have $W^\perp=\bigcap_nH_n^{\perp\perp}=H$, and by part (4) of this proposition the closure of
$W$ is $W^{\perp\perp}=H^\perp$, that is, the set of the functions $g\in L^2(\gamma)$ with $\int g\,d\gamma=0$.

Let $A,B\subseteq[0,1)$ be Borel sets, and let $g=1_A-\gamma(A)$. Then $g\in H^\perp$. For $\varepsilon>0$ there are therefore
$m\in\mathbb{N}$ and $w\in H_m^\perp$ with $\|g-w\|_2<\varepsilon$. Let $n\geq m$. The function $1_B\circ G^n$ is in $H_n\subseteq H_m$, and
so it is orthogonal to $w$. Its norm is at most $1$. By the Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`) and the invariance of
$\gamma$

$$
\begin{aligned}
\big|\gamma\big(A\cap G^{-n}(B)\big)-\gamma(A)\,\gamma(B)\big|&=\Big|\int g\cdot(1_B\circ G^n)\,d\gamma\Big|\\
&=\Big|\int(g-w)\cdot(1_B\circ G^n)\,d\gamma\Big|\leq\varepsilon .
\end{aligned}
$$

This holds for every $n\geq m$, and $\varepsilon$ was arbitrary.
:::

Now let a number $x$ be chosen at random in $(0,1)$, with respect to Lebesgue measure. What remains of its continued fraction after $n$
partial quotients is the number $G^n(x)$. The next result says that the law of this number tends to the Gauss measure.

:::{prf:corollary} Gauss–Kuzmin theorem
:label: cor-gauss-kuzmin-theorem

For every $t\in[0,1]$

$$
\lambda\big(\{x\in[0,1):G^n(x)<t\}\big)\to\log_2(1+t)\qquad\text{as }n\to\infty .
$$
:::

:::{prf:proof}
Let $f(x)=(1+x)\log2$ for $x\in[0,1)$. By {prf:ref}`thm-integration-with-density`(1) we have $\int_Bf\,d\gamma=\lambda(B)$ for every Borel
set $B\subseteq[0,1)$. In particular $\int f\,d\gamma=1$. Since $f$ is bounded, {prf:ref}`thm-mixing-and-square-integrable-functions` for
the action of $\mathbb{N}$ by the iterates of $G$ and for the functions $f$ and $1_B$ gives

$$
\lambda\big(G^{-n}(B)\big)=\int f\cdot(1_B\circ G^n)\,d\gamma\to\int f\,d\gamma\int1_B\,d\gamma=\gamma(B)\qquad\text{as }n\to\infty .
$$

For $B=[0,t)$ this is the claim, by {prf:ref}`prop-values-of-the-gauss-measure`.
:::

The proof shows that $\lambda(G^{-n}(B))\to\gamma(B)$ for every Borel set $B\subseteq[0,1)$. For the set $B=I_r$ of
{prf:ref}`cor-gauss-measure-and-the-first-partial-quotient` this says that the probability that the $n$th partial quotient of a random
number is $r$ tends to $\log_2\big(1+\frac1{r(r+2)}\big)$. The proof gives no rate of convergence.

(sec-gauss-map-partial-quotients)=
## The partial quotients of almost every number

If $x$ is irrational, then $a_k(x)=\lfloor\frac1{G^{k-1}(x)}\rfloor$ for every $k\geq1$. So the mean of a function of the first $n$ partial
quotients of $x$ is an average along the orbit of $x$ under $G$, and each of the following theorems is an application of the pointwise
ergodic theorem to a suitable function. Almost every number is meant for Lebesgue measure on $(0,1)$, or, which is the same, for the Gauss
measure.

:::{prf:theorem} Frequencies of the partial quotients
:label: thm-frequencies-of-partial-quotients

For almost every $x\in(0,1)$ the following holds: for every integer $r\geq1$

$$
\frac1n\,\big|\{k:1\leq k\leq n,\ a_k(x)=r\}\big|\to\log_2\Big(1+\frac1{r(r+2)}\Big)\qquad\text{as }n\to\infty .
$$
:::

:::{prf:proof}
Let $x\in J$ and $r\geq1$. By {prf:ref}`prop-gauss-map-and-continued-fractions`(1) we have $a_k(x)=r$ if and only if $G^{k-1}(x)$ is in the
set $I_r$ of {prf:ref}`cor-gauss-measure-and-the-first-partial-quotient`. The numbers $k-1$ run through $0,\dots,n-1$. So by
{prf:ref}`thm-ergodicity-of-the-gauss-map` and {prf:ref}`cor-frequency-of-visits` the frequency converges to
$\gamma(I_r)=\log_2\big(1+\frac1{r(r+2)}\big)$ for all $x$ outside a null set of $\gamma$, which is a null set for Lebesgue measure as well
({prf:ref}`prop-null-sets-of-the-gauss-measure`). The union of the exceptional sets for all $r$ is a null set.
:::

So about $41.5$ per cent of the partial quotients of almost every number are equal to $1$, about $17$ per cent are equal to $2$, and about
$9.3$ per cent are equal to $3$.

:::{prf:theorem} Khinchin's constant
:label: thm-khinchin-constant

For almost every $x\in(0,1)$ the geometric means of the partial quotients converge to a constant,

$$
\big(a_1(x)a_2(x)\cdots a_n(x)\big)^{1/n}\to K=\prod_{r=1}^\infty\Big(1+\frac1{r(r+2)}\Big)^{\log_2r}\qquad\text{as }n\to\infty ,
$$

and the infinite product converges to a finite number.
:::

:::{prf:proof}
Let $f(y)=\log\lfloor\frac1y\rfloor$ for $0<y<1$ and $f(0)=0$. This function is nonnegative and has the value $\log r$ on the set $I_r$ of
{prf:ref}`cor-gauss-measure-and-the-first-partial-quotient`. So

$$
\int f\,d\gamma=\sum_{r\geq1}\log r\,\log_2\Big(1+\frac1{r(r+2)}\Big)\leq\frac1{\log2}\sum_{r\geq1}\frac{\log r}{r^2}<\infty ,
$$

since $\log(1+u)\leq u$ for $u\geq0$ and $\log r\leq2\sqrt r$. In particular $f$ is integrable. For $x\in J$ we have
$\log a_k(x)=f(G^{k-1}(x))$ by {prf:ref}`prop-gauss-map-and-continued-fractions`(1). By {prf:ref}`thm-ergodicity-of-the-gauss-map` and
{prf:ref}`thm-birkhoff-theorem-for-ergodic-maps` the means $\frac1n\sum_{k=1}^n\log a_k(x)$ converge for almost every $x$ to the integral,
and $\int f\,d\gamma=\sum_{r\geq1}\log_2r\,\log\big(1+\frac1{r(r+2)}\big)=\log K$.
:::

The value of the constant is $K=2.685\dots$.

:::{prf:proposition} Arithmetic means of the partial quotients
:label: prop-arithmetic-means-of-partial-quotients

For almost every $x\in(0,1)$ we have $\frac1n\big(a_1(x)+\dots+a_n(x)\big)\to\infty$ as $n\to\infty$.
:::

:::{prf:proof}
Let $g(y)=\lfloor\frac1y\rfloor$ for $0<y<1$ and $g(0)=0$. Since $\log_2$ is concave, $\log_2(1+u)\geq u$ for $0\leq u\leq1$. With the
values $\gamma(I_r)$ of {prf:ref}`cor-gauss-measure-and-the-first-partial-quotient` we obtain

$$
\int g\,d\gamma=\sum_{r\geq1}r\,\log_2\Big(1+\frac1{r(r+2)}\Big)\geq\sum_{r\geq1}\frac1{r+2}=\infty .
$$

For $x\in J$ we have $a_k(x)=g(G^{k-1}(x))$, and the claim follows with {prf:ref}`prop-averages-of-nonnegative-functions`(2).
:::

:::{prf:theorem} Lévy's constant
:label: thm-levy-constant

For almost every $x\in(0,1)$

$$
\frac1n\log q_n(x)\to\frac{\pi^2}{12\log2}\qquad\text{and}\qquad
\frac1n\log\Big|x-\frac{p_n(x)}{q_n(x)}\Big|\to-\frac{\pi^2}{6\log2}
$$

as $n\to\infty$.
:::

:::{prf:proof}
Let $f(y)=-\log y$ for $0<y<1$ and $f(0)=0$. We compute $c=\int f\,d\gamma$, apply the ergodic theorem to $f$, whose averages along the
orbit of $x$ are the numbers $-\frac1n\log\delta_{n-1}(x)$, and compare $\delta_{n-1}(x)$ with $\frac1{q_n(x)}$.

For $j\in\mathbb{N}$ the function $\frac{y^{j+1}}{(j+1)^2}-\frac{y^{j+1}\log y}{j+1}$ is bounded on $(0,1)$ and has the derivative
$-y^j\log y\geq0$. So by {prf:ref}`thm-fundamental-theorem-for-improper-integrals`(1) and (2)

$$
\int_0^1-y^j\log y\,dy=\frac1{(j+1)^2}.
$$

In particular $f$ is integrable for $\lambda$, and for $\gamma$ as well, because the density of $\gamma$ is bounded. For $m\geq1$ and
$0<y<1$ the sum $s_m(y)=\sum_{j=0}^{m-1}(-y)^j=\frac{1-(-y)^m}{1+y}$ satisfies $|s_m(y)|\leq2$, and it converges to $\frac1{1+y}$ for
$m\to\infty$. So we can integrate $f\,s_m$ term by term and let $m\to\infty$, by {prf:ref}`thm-dominated-convergence` with the bound $2f$.
With {prf:ref}`ex-zeta-at-two` we obtain

$$
\begin{aligned}
c\log2&=\int_0^1\frac{-\log y}{1+y}\,dy=\sum_{j=0}^\infty\frac{(-1)^j}{(j+1)^2}\\
&=\sum_{r=1}^\infty\frac1{r^2}-2\sum_{r=1}^\infty\frac1{(2r)^2}=\frac{\pi^2}6-\frac{\pi^2}{12}=\frac{\pi^2}{12}.
\end{aligned}
$$

By {prf:ref}`thm-ergodicity-of-the-gauss-map` and {prf:ref}`thm-birkhoff-theorem-for-ergodic-maps` almost every $x\in J$ satisfies
$\frac1n\sum_{k=0}^{n-1}f(G^k(x))\to c$. Let $x$ be such a number, and let $n\geq1$. By {prf:ref}`prop-gauss-map-and-continued-fractions`(2)
the sum is $-\log\delta_{n-1}(x)$, and so $\frac1n\log\delta_{n-1}(x)\to-c$.

We write $\delta_k$, $p_k$, and $q_k$ for the numbers that belong to $x$. By {prf:ref}`prop-convergents-of-continued-fractions`(3) we have
$q_n\delta_{n-1}+q_{n-1}\delta_n=1$, and $\delta_n<\delta_{n-1}$ and $q_{n-1}\leq q_n$ by parts (2) and (4) of the same proposition. So
$\frac12<q_n\delta_{n-1}\leq1$, and $|\log q_n+\log\delta_{n-1}|\leq\log2$. This proves the first claim. Finally
$\big|x-\frac{p_n}{q_n}\big|=\frac{\delta_n}{q_n}$, and $\frac1n\log\delta_n-\frac1n\log q_n\to-2c$.
:::

With $c=\frac{\pi^2}{12\log2}$ we have $e^{2c}\approx10.7$. So for almost every number each further partial quotient improves the
approximation by the convergents, in the long-term mean, by a little more than one decimal place.

(sec-farey-map)=
## The Farey map

The Gauss map is induced by a map with only two branches, which takes $r$ steps where the Gauss map removes a partial quotient $r$.

:::{prf:example} The Farey map
:label: ex-farey-map

The *Farey map* is the map $F\colon[0,1]\to[0,1]$ with

$$
F(x)=\frac x{1-x}\quad\text{for }0\leq x\leq\tfrac12,\qquad F(x)=\frac{1-x}x\quad\text{for }\tfrac12<x\leq1 .
$$

Let $m$ be the measure on the Borel sets of $[0,1]$ with the density $\frac1x$ on $(0,1]$ with respect to Lebesgue measure and with
$m(\{0\})=0$, let $A=(\frac12,1]$, and let $\varphi\colon[0,1)\to A$, $\varphi(u)=\frac1{1+u}$.

1. The map $F$ preserves the infinite measure $m$, and it is conservative and ergodic for $m$.
1. The map induced by $F$ on $A$ is conjugate to the Gauss map: $F_A(\varphi(u))=\varphi(G(u))$ for every $u\in[0,1)$. The return time of
   $\varphi(u)$ to $A$ is the partial quotient $a_1(u)$ if $u\neq0$, and it is infinite if $u=0$.
1. The restriction of $m$ to $A$ is $\log2$ times the image of the Gauss measure under $\varphi$.
:::

:::{prf:proof}
We first show that $F$ preserves $m$. We have $m((s,t])=\log\frac ts$ for $0<s\leq t\leq1$. For $0<s<1$ the points $x\leq\frac12$ with
$F(x)>s$ are those with $x>\frac s{1+s}$, and the points $x>\frac12$ with $F(x)>s$ are those with $x<\frac1{1+s}$. So $F^{-1}((s,1])$ is the
interval $(\frac s{1+s},\frac1{1+s})$, and its measure is $\log\frac1s=m((s,1])$. Moreover $F^{-1}(\{0\})=\{0,1\}$ is a null set, as $\{0\}$
is. The intervals $(s,1]$ with $0<s<1$ together with $\{0\}$ and $\varnothing$ form a $\pi$-system that generates the Borel sets of $[0,1]$,
and $[0,1]$ is the union of a sequence of its members of finite measure. So $F$ preserves $m$ by
{prf:ref}`prop-measure-preserving-on-generators`. We have $m([0,1])=\lim_{s\to0}\log\frac1s=\infty$.

(2) The map $\varphi$ is bijective, and $F(\varphi(u))=\frac1{\varphi(u)}-1=u$ for $u\in[0,1)$. For $u=0$ the orbit of $\varphi(0)=1$ is
$1,0,0,\dots$. So the return time is infinite, and $F_A(\varphi(0))=\varphi(0)=\varphi(G(0))$. Let $u\neq0$, let $a=a_1(u)$, and let
$v=G(u)$, so that $\frac1u=a+v$. If $0<x\leq\frac12$, then $\frac1{F(x)}=\frac1x-1$. It follows by induction that $F^j(u)=\frac1{a-j+v}$ for
$0\leq j\leq a-1$, since $\frac1{a-j+v}\leq\frac12$ for $j\leq a-2$. So the points $F^j(u)$ with $0\leq j\leq a-2$ are not in $A$, and
$F^{a-1}(u)=\frac1{1+v}=\varphi(v)$ is in $A$. Since $F^j(u)=F^{j+1}(\varphi(u))$, the return time of $\varphi(u)$ is $a$, and
$F_A(\varphi(u))=\varphi(G(u))$.

(3) For $0<t<1$ the image of $[0,t)$ under $\varphi$ is $(\frac1{1+t},1]$, and it has the measure $\log(1+t)=\log2\cdot\gamma([0,t))$. Both
measures are finite and have the total mass $\log2$, and {prf:ref}`thm-uniqueness-of-measures` applies.

(1) It remains to show that $F$ is conservative and ergodic. By (2) the orbit of every $u\in(0,1)$ visits $A$, and $m(A)=\log2$ is finite.
So $F$ is conservative by {prf:ref}`prop-conservative-by-visits-to-a-finite-set`. By (2), (3), {prf:ref}`thm-ergodicity-of-the-gauss-map`,
and {prf:ref}`prop-factors-of-ergodic-maps`(1) and {prf:ref}`prop-rules-for-ergodic-maps`(1) the map $F_A$ is ergodic for the restriction of
$m$ to $A$. By {prf:ref}`thm-ergodicity-of-induced-maps`(2) the map $F$ is ergodic for $m$.
:::

If $A$ is identified with $[0,1)$ by means of $\varphi$, then {prf:ref}`thm-tower-over-the-induced-map` says that the Farey map is a factor
of the Kakutani tower over the Gauss map with the height function $a_1$, and with the height $1$ at $0$.
{prf:ref}`cor-return-times-and-infinite-measures` gives once more that $a_1$ is not integrable for the Gauss measure.

% history

The question about the distribution of the later partial quotients goes back to Gauss. He notes in his diary on 25 October 1800 that he has
solved a problem of probability about continued fractions which he had once tried in vain. The editors of his works explain that it is this
question, and print an older record of his on it, of 5 February 1799 (p. 552 of {cite}`Gauss1917`). In a letter to Laplace of 30 January
1812 he considers a number between $0$ and $1$, all values being equally probable, and the probability $P(n,x)$ that what remains of its
continued fraction after $n$ partial quotients is less than $x$. He writes that he has found by very simple arguments that $P(n,x)$ is
$\frac{\log(1+x)}{\log2}$ for infinite $n$, and that he did not succeed in determining the difference for large finite values of $n$ (pp.
371–372 of {cite}`Gauss1917`). The limit is the Gauss measure of the interval $[0,x]$, and the formula is
{prf:ref}`cor-gauss-kuzmin-theorem`.

In 1926 Knopp proved that a measurable set of irrational numbers in $(0,1)$ has measure $0$ or $1$ if, for every irrational number $x$ in
$(0,1)$, it contains either all or none of the numbers whose expansions arise from that of $x$ by the removal of finitely many partial
quotients at the beginning (Satz 11, p. 421 of {cite}`Knopp1926`). These are the numbers $G^k(x)$ with $k\in\mathbb{N}$, and the sets are
the invariant sets of the Gauss map. So this is the ergodicity in {prf:ref}`thm-ergodicity-of-the-gauss-map`, without the language of
ergodic theory.

The formula of Gauss was proved by Kuzmin at the congress of Bologna in 1928 (note 1, p. 178 of {cite}`Levy1929`). The printed version of
his lecture, of 1932, has the bound $O(e^{-c\sqrt n})$ for the difference, where $c>0$ is a constant (p. 89 of {cite}`Kuzmin1932`), while
the proof on this page gives the limit alone. His paper contains the remark that the densities $\frac a{1+x}$ with a constant $a$ are
reproduced by the recursion for the densities of the successive remainders (p. 84 of {cite}`Kuzmin1932`), which is the invariance in
{prf:ref}`thm-invariance-of-the-gauss-measure`, and the theorem that no other Riemann integrable functions have this property (p. 89 of
{cite}`Kuzmin1932`). Lévy found another proof of the formula independently, with a geometric rate of convergence (pp. 186–188 of
{cite}`Levy1929`). He proved in the same paper that for almost every number the frequency of every partial quotient is the one in
{prf:ref}`thm-frequencies-of-partial-quotients`, and that every finite block of partial quotients has the frequency given by the Gauss
measure (pp. 190–192 of {cite}`Levy1929`).

Khinchin, who signed his papers on this subject as Khintchine, proved in 1935 that for almost every number the means of
$f(a_1),\dots,f(a_n)$ converge to the expected limit for every nonnegative function $f$ with $f(r)=O(r^{1-\delta})$ for some $\delta>0$ (p.
368 of {cite}`Khintchine1935Kettenbruch`); the case $f=\log$ is {prf:ref}`thm-khinchin-constant` (p. 376 of
{cite}`Khintchine1935Kettenbruch`). For the arithmetic means he proved that $\frac1n(a_1+\dots+a_n)$, divided by $\frac{\log n}{\log2}$,
converges to $1$ in measure, and he noted that it does not do so almost everywhere (p. 377 of {cite}`Khintchine1935Kettenbruch`). His paper
contains the lengths in {prf:ref}`prop-cylinders-of-the-gauss-map`(2) and the bounds $\frac12$ and $2$ of
{prf:ref}`prop-distortion-of-the-gauss-map`, for the density of the later remainder when the first partial quotients are given (pp. 366–367
of {cite}`Khintchine1935Kettenbruch`). In 1936 he showed that $q_n^{1/n}$ converges to an absolute constant for almost every number (p. 283
of {cite}`Khintchine1936`), and Lévy, whom he had informed of this result by a letter, found the value $e^{\pi^2/(12\log2)}$ of the constant
(note 5, p. 289 of {cite}`Levy1936`).

Doeblin's paper of 1940, which he had given to Lévy, by the latter's account, probably at the end of 1937, treats the partial quotients of a
random number as a chain with complete connections, that is, as a random process in which the law of each term depends on all the earlier
ones. He proves the formula of Gauss again, where he uses that its law is an invariant measure of this chain, and adds a central limit
theorem and a law of the iterated logarithm for the sums $f(a_1)+\dots+f(a_n)$ with a bounded function $f$ that is not constant (pp.
353–360, and note 1, p. 353 of {cite}`Doeblin1940`). Ryll-Nardzewski applied ergodic theory to continued fractions in a paper of 1951. He
proves the theorem of Knopp by the density theorem and the invariance of the Gauss measure, notes that the Gauss measure is, up to a
constant factor, the only finite absolutely continuous invariant measure, and derives the theorems of Lévy and Khinchin on the partial
quotients from the ergodic theorem. He attributes the definition of the map as a transformation of the irrational numbers, and the proposal
to study its ergodic properties, to Marczewski, and the proposition on arithmetic means to Hartman (pp. 74–78 of
{cite}`RyllNardzewski1951`).

Billingsley's book proves the ergodicity by the inequalities of {prf:ref}`prop-distortion-of-the-gauss-map` for intervals $B$, and derives
Lévy's theorem from the ergodic theorem, where $\log q_n$ is compared with a Birkhoff sum by means of the convergents of the numbers
$G^k(x)$ (pp. 319–324 of {cite}`Billingsley1995`). The proof on this page uses the product formula of
{prf:ref}`prop-gauss-map-and-continued-fractions`(2) instead. The book has the mixing of the Gauss map and the formula of Gauss as
exercises, and obtains the mixing of a map from the triviality of the $\sigma$-algebra of the sets that are preimages under all its iterates
(Problems 24.4 and 24.9, p. 326 of {cite}`Billingsley1995`). The proof of {prf:ref}`thm-mixing-of-the-gauss-map` takes the same way, with
orthogonal complements in the place of martingales. Walters's book states the invariance and says that the frequencies of the partial
quotients follow from the ergodic theorem (p. 24 of {cite}`Walters1982`). The survey of Nicol and Petersen states that the Farey map is
ergodic for the infinite measure with the density $\frac1x$, and names Rényi and Parry for this result (p. 10 of {cite}`NicolPetersen2023`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The Gauss map and the Gauss measure are in
`TauCeti/Dynamics/Ergodic/GaussMap.lean` (by the Tau Ceti contributors). There the Gauss map is defined on all of $\mathbb{R}$, as the
fractional part of $\frac1x$, with the value $0$ at $0$, and the Gauss measure is a measure on $\mathbb{R}$ that is concentrated on $(0,1]$.
The points $0$ and $1$ are null sets for it, and so it is the image of the measure in {prf:ref}`def-gauss-measure` under the inclusion of
$[0,1)$. The continued fractions of Mathlib are in `Mathlib/Algebra/ContinuedFractions/Computation` (by Kevin Kappelmann). The step from one
fractional part to the next one in their expansion is the Gauss map, which has no name there. The main result of the code on the Gauss map
is the invariance of the Gauss measure. The ergodicity, the mixing, and their consequences for the partial quotients are not stated in these
libraries, and so the statements that follow {prf:ref}`thm-invariance-of-the-gauss-measure` have no links.
