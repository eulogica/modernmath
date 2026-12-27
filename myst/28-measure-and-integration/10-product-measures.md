(sec-product-measures)=
# Product measures and Fubini's theorem

The area of a set in the plane can be computed by cutting the set into parallel lines and integrating the lengths of the sections. This
page constructs the product of two measures in this way. The theorems of Tonelli and Fubini say that an integral over the product is then
an iterated integral, in which one integrates first in one variable and then in the other. If both orders are allowed, the two iterated
integrals are equal. This is one of the most useful ways to compute an integral, and one of its consequences is the layer cake formula,
which expresses the integral of a function by the measures of the sets on which the function is large.

This page contains, as its main results, Tonelli's theorem ({prf:ref}`thm-tonelli`), Fubini's theorem ({prf:ref}`thm-fubini`), and
the layer cake formula ({prf:ref}`thm-layer-cake`).

It also contains the measurability of the measures of the sections ({prf:ref}`lem-measures-of-sections`); the definition of the product
measure and its characterisation by the measures of rectangles ({prf:ref}`def-product-measure` and
{prf:ref}`thm-product-measure`); the description of null sets by their sections ({prf:ref}`prop-null-sets-in-products`); the
rules for images, restrictions, and densities ({prf:ref}`prop-rules-for-product-measures`); maps that preserve measures fibre by
fibre ({prf:ref}`prop-skew-products`); a version of Fubini's theorem for continuous functions with compact support
({prf:ref}`thm-fubini-compact-support`); and examples that show that the hypotheses are needed ({prf:ref}`ex-fubini-fails`).

**Conventions.** The conventions are those of [](#sec-lebesgue-integral) and [](#sec-integrable-functions). Throughout,
$(X,\mathcal{A})$ and $(Y,\mathcal{B})$ are measurable spaces, and $X\times Y$ has the product $\sigma$-algebra
$\mathcal{A}\otimes\mathcal{B}$. For $E\subseteq X\times Y$ we write $E_x=\{y:(x,y)\in E\}$ and $E^y=\{x:(x,y)\in E\}$ for the sections of
$E$. In an iterated integral $\int\int f(x,y)\,d\nu(y)\,d\mu(x)$ the inner integral is the one with respect to $\nu$. Every
$\sigma$-finite measure is s-finite ({prf:ref}`prop-s-finite-measures`), and a reader who is only interested in $\sigma$-finite
measures can read the word s-finite in this way.

(sec-pm-product)=
## The product of two measures

:::{prf:lemma} Measurability of partial integrals
:label: lem-measures-of-sections

Let $\nu$ be an s-finite measure on $Y$, and let $f\colon X\times Y\to[0,\infty]$ be measurable. Then the function
$x\mapsto\int f(x,y)\,d\nu(y)$ is measurable. In particular, if $E\subseteq X\times Y$ is measurable, then the function $x\mapsto\nu(E_x)$
is measurable.
:::

:::{prf:proof}
The functions $f(x,\cdot)$ are measurable by {prf:ref}`prop-maps-into-products`(3). If $\nu=\sum_n\nu_n$ with finite measures
$\nu_n$, then $\int f(x,y)\,d\nu(y)=\sum_n\int f(x,y)\,d\nu_n(y)$ by {prf:ref}`prop-integrals-for-derived-measures`(3). So we may
assume that $\nu$ is finite.

Let $\mathcal{L}$ be the set of all $E\in\mathcal{A}\otimes\mathcal{B}$ for which $x\mapsto\nu(E_x)$ is measurable. It contains the
measurable rectangles, since $\nu((A\times B)_x)=1_A(x)\nu(B)$. These form a $\pi$-system that generates $\mathcal{A}\otimes\mathcal{B}$.
If $E\in\mathcal{L}$, then the complement of $E$ is in $\mathcal{L}$, because the measure of its section is $\nu(Y)-\nu(E_x)$ and $\nu$ is
finite. The union of a disjoint sequence in $\mathcal{L}$ is in $\mathcal{L}$, because the measures of the sections add. By the
$\pi$-$\lambda$ theorem ({prf:ref}`thm-pi-lambda`) we have $\mathcal{L}=\mathcal{A}\otimes\mathcal{B}$.

Now consider the set of the measurable functions $f\colon X\times Y\to[0,\infty]$ for which the claim holds. It contains the
characteristic functions of measurable sets, and it is closed under sums, multiples by nonnegative numbers, and limits of increasing
sequences, by the rules for the integral and the monotone convergence theorem. By {prf:ref}`cor-measurable-function-induction` it
contains all measurable functions.
:::

:::{prf:definition} Product of two measures
:label: def-product-measure

Let $\mu$ be a measure on $X$, and let $\nu$ be an s-finite measure on $Y$. The *product measure* $\mu\otimes\nu$ is the measure on
$X\times Y$ with

$$
(\mu\otimes\nu)(E)=\int\nu(E_x)\,d\mu(x)\qquad(E\in\mathcal{A}\otimes\mathcal{B}).
$$
:::

The function $\nu(E_x)$ is measurable by {prf:ref}`lem-measures-of-sections`. The set function $\mu\otimes\nu$ is countably additive,
since for disjoint sets $E_n$ with union $E$ we have $\nu(E_x)=\sum_n\nu((E_n)_x)$, and series of nonnegative functions can be integrated
term by term.

:::{prf:theorem} Existence and uniqueness of the product measure
:label: thm-product-measure

Let $\mu$ be a measure on $X$, and let $\nu$ be an s-finite measure on $Y$.

1. $(\mu\otimes\nu)(A\times B)=\mu(A)\nu(B)$ for all $A\in\mathcal{A}$ and $B\in\mathcal{B}$.
1. If $\mu$ and $\nu$ are $\sigma$-finite, then $\mu\otimes\nu$ is $\sigma$-finite, and it is the only measure on $X\times Y$ with the
   property in (1).
1. If $\mu=\sum_{i\in I}\mu_i$ and $\nu=\sum_{j\in J}\nu_j$, where $J$ is countable and the measures $\nu_j$ are s-finite, then
   $\mu\otimes\nu=\sum_{i\in I,\,j\in J}\mu_i\otimes\nu_j$. If $\mu$ is s-finite, then so is $\mu\otimes\nu$.
1. If $\mu$ is s-finite, then $(\mu\otimes\nu)(E)=\int\mu(E^y)\,d\nu(y)$ for every $E\in\mathcal{A}\otimes\mathcal{B}$. So the map
   $(x,y)\mapsto(y,x)$ takes $\mu\otimes\nu$ to $\nu\otimes\mu$.
:::

:::{prf:proof}
(1) The section of $A\times B$ at $x$ is $B$ if $x\in A$, and it is empty otherwise. So the integral is
$\int1_A\nu(B)\,d\mu=\mu(A)\nu(B)$.

(2) Let $X=\bigcup_nX_n$ and $Y=\bigcup_nY_n$ with increasing sequences of measurable sets of finite measure. Then $X\times Y$ is the
union of the sets $X_n\times Y_n$, which have finite measure by (1). The measurable rectangles form a $\pi$-system that generates
$\mathcal{A}\otimes\mathcal{B}$, so that the uniqueness follows from {prf:ref}`thm-uniqueness-of-measures`.

(3) For $E\in\mathcal{A}\otimes\mathcal{B}$ we have
$\int\nu(E_x)\,d\mu(x)=\sum_i\int\sum_j\nu_j(E_x)\,d\mu_i(x)=\sum_{i,j}\int\nu_j(E_x)\,d\mu_i(x)$, by
{prf:ref}`prop-integrals-for-derived-measures`(3) and the integration of series. If $\mu$ is s-finite, we may take the measures
$\mu_i$ and $\nu_j$ to be finite and $I$ to be countable, and then the measures $\mu_i\otimes\nu_j$ are finite.

(4) The set function $\varrho(E)=\int\mu(E^y)\,d\nu(y)$ is a measure with $\varrho(A\times B)=\mu(A)\nu(B)$, by the same arguments with
the factors exchanged. If $\mu$ and $\nu$ are finite, then $\varrho=\mu\otimes\nu$ by (2). In general we write $\mu$ and $\nu$ as
countable sums of finite measures. By (3), and by the same rule for $\varrho$, the two measures are equal. The second claim follows, since
$\{(x,y):(y,x)\in F\}^y=F_y$ for $F\in\mathcal{B}\otimes\mathcal{A}$.
:::

(sec-pm-iterated-integrals)=
## Iterated integrals

:::{prf:theorem} Tonelli's theorem
:label: thm-tonelli

Let $\mu$ be a measure on $X$, let $\nu$ be an s-finite measure on $Y$, and let $f\colon X\times Y\to[0,\infty]$ be measurable. Then

$$
\int f\,d(\mu\otimes\nu)=\int\int f(x,y)\,d\nu(y)\,d\mu(x).
$$

If $\mu$ is s-finite, then also

$$
\int f\,d(\mu\otimes\nu)=\int\int f(x,y)\,d\mu(x)\,d\nu(y).
$$
:::

:::{prf:proof}
The inner integrals are measurable functions by {prf:ref}`lem-measures-of-sections`. If $f=1_E$, then the first formula is the definition
of $\mu\otimes\nu$, and the second is {prf:ref}`thm-product-measure`(4). In both formulas the two sides are additive in $f$,
homogeneous for nonnegative numbers, and compatible with limits of increasing sequences, by the monotone convergence theorem. So the
claims follow from {prf:ref}`cor-measurable-function-induction`.
:::

:::{prf:theorem} Fubini's theorem
:label: thm-fubini

Let $\mu$ be a measure on $X$, let $\nu$ be an s-finite measure on $Y$, and let $f\colon X\times Y\to\mathbb{K}$ be measurable.

1. The function $f$ is integrable for $\mu\otimes\nu$ if and only if $\int\int|f(x,y)|\,d\nu(y)\,d\mu(x)<\infty$.
1. Let $f$ be integrable for $\mu\otimes\nu$. Then for almost every $x\in X$ the function $f(x,\cdot)$ is integrable for $\nu$. The
   function $x\mapsto\int f(x,y)\,d\nu(y)$, which is defined almost everywhere, is integrable for $\mu$, and

   $$
   \int f\,d(\mu\otimes\nu)=\int\int f(x,y)\,d\nu(y)\,d\mu(x).
   $$

1. If $\mu$ is s-finite, then (1) and (2) also hold with the two variables exchanged. So if one of the iterated integrals of $|f|$ is
   finite, then

   $$
   \int\int f(x,y)\,d\nu(y)\,d\mu(x)=\int\int f(x,y)\,d\mu(x)\,d\nu(y).
   $$
:::

:::{prf:proof}
(1) This is Tonelli's theorem for $|f|$.

(2) The function $x\mapsto\int|f(x,y)|\,d\nu(y)$ has a finite integral, and so it is finite outside a measurable null set $N$, by
{prf:ref}`prop-markov-inequality`(3). Hence $f(x,\cdot)$ is integrable for $x\in X\setminus N$. First let $f$ have real values. For
$x\in X\setminus N$ we have $\int f(x,y)\,d\nu(y)=\int f^+(x,y)\,d\nu(y)-\int f^-(x,y)\,d\nu(y)$. By Tonelli's theorem the two functions
on the right-hand side are integrable for $\mu$, and their integrals are $\int f^+\,d(\mu\otimes\nu)$ and $\int f^-\,d(\mu\otimes\nu)$.
The claim follows by subtraction. For complex functions we apply this to the real and imaginary parts.

(3) The proof is the same, with the second formula of Tonelli's theorem. If one of the iterated integrals of $|f|$ is finite, then $f$ is
integrable, and both iterated integrals of $f$ are equal to $\int f\,d(\mu\otimes\nu)$.
:::

:::{prf:proposition} Null sets and sections
:label: prop-null-sets-in-products

Let $\mu$ and $\nu$ be s-finite measures on $X$ and $Y$.

1. For a measurable set $E\subseteq X\times Y$ the following are equivalent: $E$ is a null set of $\mu\otimes\nu$; $\nu(E_x)=0$ for
   almost every $x\in X$; $\mu(E^y)=0$ for almost every $y\in Y$.
1. If a statement about $(x,y)$ holds almost everywhere for $\mu\otimes\nu$, then for almost every $x\in X$ it holds for almost every
   $y\in Y$.
1. Let $f$ be a function on $X\times Y$ with values in $[0,\infty]$ or in $\mathbb{K}$ that is equal almost everywhere to a measurable
   function $g$. Then for almost every $x$ we have $f(x,\cdot)=g(x,\cdot)$ almost everywhere. So {prf:ref}`thm-tonelli`
   and {prf:ref}`thm-fubini` hold for $f$, if the inner integrals are taken for those $x$, or those $y$, for which they are defined.
1. Let $A\subseteq X$ and $B\subseteq Y$ be sets that are not negligible. If $A\times B$ is equal almost everywhere to a measurable
   set, then so are $A$ and $B$.
:::

:::{prf:proof}
(1) By {prf:ref}`def-product-measure` and {prf:ref}`thm-product-measure`(4) the measure of $E$ is the integral of $\nu(E_x)$, and
also the integral of $\mu(E^y)$. A nonnegative function has the integral $0$ if and only if it is zero almost everywhere, by
{prf:ref}`prop-markov-inequality`(2).

(2) The set where the statement fails is contained in a measurable null set $E$. For almost every $x$ the section $E_x$ is a null set by
(1), and it contains all $y$ for which the statement fails at $(x,y)$.

(3) The first claim is (2). The integrals of $f$ over $X\times Y$ are those of $g$, and for almost every $x$ the integral of $f(x,\cdot)$
is that of $g(x,\cdot)$; the same holds for almost every $y$.

(4) Let $E$ be measurable and equal to $A\times B$ almost everywhere. By (2) the section $E_x$ is equal almost everywhere to the section
of $A\times B$ for all $x$ outside a negligible set. Since $A$ is not negligible, there is such an $x$ in $A$, and for it the section of
$A\times B$ is $B$. So $B$ is equal almost everywhere to the measurable set $E_x$. The argument for $A$ is the same.
:::

(sec-pm-rules)=
## Rules for product measures

:::{prf:proposition} Rules for product measures
:label: prop-rules-for-product-measures

Let $\mu$ and $\nu$ be s-finite measures on $X$ and $Y$.

1. If $\varrho$ is an s-finite measure on a measurable space $Z$, then the map $((x,y),z)\mapsto(x,(y,z))$ takes
   $(\mu\otimes\nu)\otimes\varrho$ to $\mu\otimes(\nu\otimes\varrho)$.
1. If $\varphi\colon X\to X'$ and $\psi\colon Y\to Y'$ are measurable maps, then the map $(x,y)\mapsto(\varphi(x),\psi(y))$ takes
   $\mu\otimes\nu$ to $\varphi_{*}\mu\otimes\psi_{*}\nu$. The image of $\mu\otimes\nu$ under the projection to $X$ is $\nu(Y)\mu$.
1. $(\mu\otimes\nu)|_{A\times B}=\mu|_A\otimes\nu|_B$ for all $A\in\mathcal{A}$ and $B\in\mathcal{B}$.
1. If $f\colon X\to[0,\infty]$ and $g\colon Y\to[0,\infty]$ are measurable, then $f\mu\otimes g\nu$ has the density
   $(x,y)\mapsto f(x)g(y)$ with respect to $\mu\otimes\nu$.
1. If $\mu'\ll\mu$ and $\nu'\ll\nu$ for s-finite measures $\mu'$ and $\nu'$, then $\mu'\otimes\nu'\ll\mu\otimes\nu$.
1. If $f$ and $g$ are measurable functions on $X$ and $Y$ with values in $[0,\infty]$, or integrable functions with values in
   $\mathbb{K}$, then

   $$
   \int f(x)g(y)\,d(\mu\otimes\nu)(x,y)=\int f\,d\mu\int g\,d\nu.
   $$

   In the second case the function $(x,y)\mapsto f(x)g(y)$ is integrable.
:::

:::{prf:proof}
The measures that occur are s-finite, by {prf:ref}`thm-product-measure`(3), {prf:ref}`prop-s-finite-measures`(2), and
{prf:ref}`prop-finiteness-of-measures-with-density`(3).

(1) By Tonelli's theorem both measures of a measurable set with the characteristic function $h$ are
$\int\int\int h(x,y,z)\,d\varrho(z)\,d\nu(y)\,d\mu(x)$.

(2) For a measurable set $E\subseteq X'\times Y'$ we have

$$
\begin{split}
\int\nu(\{y:(\varphi(x),\psi(y))\in E\})\,d\mu(x)&=\int(\psi_{*}\nu)(E_{\varphi(x)})\,d\mu(x)\\
&=\int(\psi_{*}\nu)(E_{x'})\,d(\varphi_{*}\mu)(x').
\end{split}
$$

The measure of $A\times Y$ is $\mu(A)\nu(Y)$, which gives the second claim.

(3) and (4) By Tonelli's theorem and the rules for integrals with densities, the measure of $E$ for $f\mu\otimes g\nu$ is

$$
\int\int1_E(x,y)g(y)\,d\nu(y)\,f(x)\,d\mu(x)=\int_Ef(x)g(y)\,d(\mu\otimes\nu)(x,y).
$$

This is (4), and (3) is the case $f=1_A$ and $g=1_B$.

(5) Let $E$ be a null set of $\mu\otimes\nu$. By {prf:ref}`prop-null-sets-in-products`(1) we have $\nu(E_x)=0$ for almost every $x$
for $\mu$. So $\nu'(E_x)=0$ for almost every $x$ for $\mu'$, and $E$ is a null set of $\mu'\otimes\nu'$.

(6) For nonnegative functions this is Tonelli's theorem, since $\int f(x)g(y)\,d\nu(y)=f(x)\int g\,d\nu$. If $f$ and $g$ are integrable,
then the integral of $|f(x)g(y)|$ is finite by the first case, and the formula follows from Fubini's theorem.
:::

:::{prf:proposition} Skew products
:label: prop-skew-products

Let $\mu$ be a measure on $X$, let $\nu$ and $\nu'$ be s-finite measures on $Y$ and on a measurable space $Y'$, and let
$\varphi\colon X\to X'$ and $\psi\colon X\times Y\to Y'$ be measurable maps. Suppose that $\psi(x,\cdot)_{*}\nu=\nu'$ for almost every
$x\in X$. Then the map $\Phi(x,y)=(\varphi(x),\psi(x,y))$ takes $\mu\otimes\nu$ to $\varphi_{*}\mu\otimes\nu'$.
:::

:::{prf:proof}
Let $E\subseteq X'\times Y'$ be measurable. For almost every $x$ the section of $\Phi^{-1}(E)$ at $x$ is
$\{y:\psi(x,y)\in E_{\varphi(x)}\}$, and its measure is $\nu'(E_{\varphi(x)})$. So the measure of $\Phi^{-1}(E)$ is
$\int\nu'(E_{\varphi(x)})\,d\mu(x)=\int\nu'(E_{x'})\,d(\varphi_{*}\mu)(x')$, by {prf:ref}`prop-integrals-for-derived-measures`(1).
:::

For instance, let $\psi\colon X\to\mathbb{R}$ be a measurable function. Lebesgue measure $\lambda$ on $\mathbb{R}$ is invariant under
translations, and so the map $(x,t)\mapsto(x,t+\psi(x))$ preserves the measure $\mu\otimes\lambda$ on $X\times\mathbb{R}$.

(sec-pm-layer-cake)=
## The layer cake formula

:::{prf:theorem} Layer cake formula
:label: thm-layer-cake

Let $(X,\mathcal{A},\mu)$ be a measure space, let $f\colon X\to[0,\infty)$ be measurable, and let $\lambda$ be Lebesgue measure on
$\mathbb{R}$.

1. The set $\{(x,t):0\leq t<f(x)\}$ under the graph of $f$ is measurable in $X\times\mathbb{R}$, and its measure for
   $\mu\otimes\lambda$ is $\int f\,d\mu$. The graph $\{(x,f(x)):x\in X\}$ is a null set.
1. The integral of $f$ is

   $$
   \int f\,d\mu=\int_0^\infty\mu(\{f>t\})\,dt=\int_0^\infty\mu(\{f\geq t\})\,dt.
   $$

1. Let $g\colon[0,\infty)\to[0,\infty]$ be measurable, and let $G(t)=\int_0^tg(s)\,ds$. Then

   $$
   \int G(f(x))\,d\mu(x)=\int_0^\infty g(t)\,\mu(\{f>t\})\,dt=\int_0^\infty g(t)\,\mu(\{f\geq t\})\,dt.
   $$
:::

:::{prf:proof}
(1) The two sets are defined by comparing the measurable functions $(x,t)\mapsto t$, $(x,t)\mapsto f(x)$, and $0$. So they are measurable
by {prf:ref}`prop-operations-on-measurable-functions`. Their sections at $x$ are $[0,f(x))$ and $\{f(x)\}$, with the measures
$f(x)$ and $0$.

(2) This is (3) for the function $g=1$.

(3) The functions $t\mapsto\mu(\{f>t\})$ and $t\mapsto\mu(\{f\geq t\})$ are nonincreasing, and so they are measurable. For different $t$
the open intervals between $\mu(\{f>t\})$ and $\mu(\{f\geq t\})$ are disjoint, since $\mu(\{f\geq t\})\leq\mu(\{f>s\})$ for $s<t$. Hence
the two functions differ for at most countably many $t$, and the last two integrals are equal. We prove the first equality.

First let $\mu$ be s-finite. We apply Tonelli's theorem to the function $(x,t)\mapsto1_{\{0\leq t<f(x)\}}g(t)$ on $X\times[0,\infty)$. If
we integrate first over $t$, we get $\int G(f(x))\,d\mu(x)$, and if we integrate first over $x$, we get
$\int_0^\infty g(t)\mu(\{f>t\})\,dt$.

Now let $\mu$ be arbitrary. If $G(t)=0$ for every $t$, then $g=0$ almost everywhere and both sides are $0$. Otherwise let
$a=\sup\{t\geq0:G(t)=0\}<\infty$. By the monotone convergence theorem $G(a)=0$, and so $g=0$ almost everywhere on $[0,a]$. Suppose first
that $\mu(\{f>t\})=\infty$ for some $t>a$. Then $G(t)>0$, and

$$
\int G(f(x))\,d\mu(x)\geq G(t)\,\mu(\{f>t\})=\infty
$$

and

$$
\int_0^tg(s)\,\mu(\{f>s\})\,ds=\infty\cdot G(t)=\infty,
$$

so that both sides are $\infty$. Suppose next that $\mu(\{f>t\})<\infty$ for every $t>a$. Then the measure $\mu'=\mu|_Z$ with
$Z=\{f>a\}=\bigcup_n\{f>a+\frac1n\}$ is $\sigma$-finite. Both sides stay the same if we replace $\mu$ by $\mu'$. For the left-hand side
this holds because $G(f(x))\leq G(a)=0$ for $x\notin Z$. For the right-hand side it holds because $g=0$ almost everywhere on $[0,a]$, and
$\{f>t\}\subseteq Z$ for $t>a$. So the claim follows from the first case.
:::

For example, the function $g(t)=pt^{p-1}$ with $p>0$ gives $\int f^p\,d\mu=p\int_0^\infty t^{p-1}\mu(\{f>t\})\,dt$, once one knows that
$\int_0^tps^{p-1}\,ds=t^p$.

(sec-pm-continuous-functions)=
## Continuous functions and counterexamples

:::{prf:theorem} Fubini's theorem for continuous functions with compact support
:label: thm-fubini-compact-support

Let $X$ and $Y$ be Hausdorff spaces, let $\mu$ and $\nu$ be measures on their Borel sets that are finite on compact sets, and let
$f\colon X\times Y\to\mathbb{K}$ be a continuous function that vanishes outside a compact set. Then

$$
\int\int f(x,y)\,d\nu(y)\,d\mu(x)=\int\int f(x,y)\,d\mu(x)\,d\nu(y).
$$

The measures $\mu$ and $\nu$ are not assumed to be s-finite, and $f$ is not assumed to be measurable for the product $\sigma$-algebra.
:::

:::{prf:proof}
The projections of the compact set are compact sets $K\subseteq X$ and $L\subseteq Y$, and $f$ vanishes outside $K\times L$. These sets
are closed, and hence Borel sets. Let $\varepsilon>0$. Every point of $K\times L$ has a neighbourhood $U\times V$ with open sets $U$ and
$V$ on which any two values of $f$ differ by less than $\varepsilon$. Finitely many of these sets, $U_1\times V_1,\dots,U_n\times V_n$,
cover $K\times L$. We divide $K$ into the nonempty sets $A_1,\dots,A_p$ of the points that belong to the same of the sets $U_i$, and $L$
into the nonempty sets $B_1,\dots,B_q$ of the points that belong to the same of the sets $V_i$. These are Borel sets. Every set
$A_j\times B_k$ meets one of the sets $U_i\times V_i$, and then it is contained in it. We choose a value $c_{jk}$ of $f$ on
$A_j\times B_k$. The function $h=\sum_{j,k}c_{jk}1_{A_j\times B_k}$ is measurable for the product $\sigma$-algebra, and
$|f-h|\leq\varepsilon$.

So $f$ is a limit of a sequence of functions that are measurable for the product $\sigma$-algebra, and it is itself measurable by
{prf:ref}`prop-operations-on-measurable-functions`. Moreover $f$ is bounded, and the measures $\mu|_K$ and $\nu|_L$ are finite. By
{prf:ref}`thm-fubini` the claim holds for $\mu|_K$ and $\nu|_L$. The iterated integrals do not change when these measures are replaced
by $\mu$ and $\nu$, since $f$ vanishes outside $K\times L$.
:::

:::{prf:example} Failure of Fubini's theorem
:label: ex-fubini-fails

Let $\lambda$ be Lebesgue measure.

1. *A measure that is not s-finite.* Let $\gamma$ be counting measure on the Borel sets of $[0,1]$. The diagonal
   $\Delta\subseteq[0,1]\times[0,1]$ is closed, and it is measurable for the product $\sigma$-algebra. Its characteristic function has the
   iterated integrals

   $$
   \int\int1_\Delta(x,y)\,d\gamma(y)\,d\lambda(x)=1,\qquad\int\int1_\Delta(x,y)\,d\lambda(x)\,d\gamma(y)=0.
   $$

1. *A function that is not integrable.* For $x,y\in\mathbb{R}$ let $f(x,y)=1$ if $x\geq0$ and $x\leq y<x+1$, let $f(x,y)=-1$ if
   $x\geq0$ and $x+1\leq y<x+2$, and let $f(x,y)=0$ otherwise. Then $\int f(x,y)\,dy=0$ for every $x$. The integral $\int f(x,y)\,dx$ is
   $y$ for $0\leq y\leq1$, and $2-y$ for $1\leq y\leq2$, and $0$ for all other $y$. So the two iterated integrals are $0$ and $1$.
1. *A set that is not measurable.* Let $X$ be an uncountable well-ordered set in which every element has only countably many
   predecessors, with the measure $\mu$ of {prf:ref}`ex-countable-cocountable-measure`, and let $E=\{(x,y):x<y\}$. Then $E_x$ has a
   countable complement, and $E^y$ is countable. So $\mu(E_x)=1$ for every $x$ and $\mu(E^y)=0$ for every $y$, and the iterated integrals
   of $1_E$ are $1$ and $0$. By Tonelli's theorem $E$ is not measurable in $X\times X$, although all its sections are measurable.
1. *Failure of uniqueness.* Let $\mu=\infty\cdot\lambda$ on $[0,1]$, which is an s-finite measure, and let $\delta$ be the image
   of $\lambda$ under the map $x\mapsto(x,x)$ from $[0,1]$ to $[0,1]^2$. The measures $\mu\otimes\mu=\infty\cdot(\lambda\otimes\lambda)$
   and $\infty\cdot(\lambda\otimes\lambda+\delta)$ have the same values at all measurable rectangles. Indeed, if $\lambda(A)\lambda(B)>0$,
   both values are $\infty$, and if $\lambda(A)\lambda(B)=0$, then $\delta(A\times B)=\lambda(A\cap B)=0$ and both are $0$. But the
   diagonal has measure $0$ for the first and $\infty$ for the second.
:::

% history

A first version of the theorem on iterated integrals is due to Lebesgue. In his thesis he computed the double integral of a bounded
function by two successive simple integrals (nos. 37–39 of {cite}`Lebesgue1902`). In 1907 Fubini proved that the integral of any integrable
function over a region of the plane, whether the function is bounded or not, is equal to the two iterated integrals (no. 1, p. 608 of
{cite}`Fubini1907`). He noted that Beppo Levi had mentioned this theorem in a footnote of the memoir of 1906 on Dirichlet's principle
{cite:p}`Levi1906`; we have not seen that footnote. Fubini left open whether the equality follows if only an iterated integral is known to
exist; he could prove this in special cases, such as that of a bounded function (p. 614 of {cite}`Fubini1907`). Tonelli gave the answer in
1909, in a note on integration by parts. A nonnegative measurable function on a rectangle that has a finite iterated integral is
integrable, and so all three integrals are equal. The same holds for a measurable function $f$ if $|f|$ has a finite iterated integral (no.
1, pp. 246–248 of {cite}`Tonelli1909`). The proof uses Fubini's theorem and Levi's theorem on monotone sequences. Kallenberg also names
Lebesgue, Fubini, and Tonelli in this order (p. 853 of {cite}`Kallenberg2021`). In 1910 Lebesgue stated the theorem for functions of
several variables, with a proof that rests on monotone sequences (p. 430 of {cite}`Lebesgue1910`).

The construction of the product by integrating the measures of the sections follows Cohn (Chapter 5 of {cite}`Cohn2013`) and Billingsley
(Section 18 of {cite}`Billingsley1995`). The extension to s-finite measures is an exercise in Cohn's book, and Mathlib has the results in this
generality. The examples (1) and (3) are in Fremlin (252K and 252L of {cite}`Fremlin2003`). The layer cake formula for measures that are not
$\sigma$-finite, and Fubini's theorem for continuous functions with compact support on general Hausdorff spaces, follow Mathlib.

% formalisation-note

The formalisation links on this page point to Mathlib, where the product measure is treated in
`Mathlib/MeasureTheory/Measure/Prod.lean` and Fubini's theorem in `Mathlib/MeasureTheory/Integral/Prod.lean` (both by
Floris van Doorn), and the layer cake formula in `Mathlib/MeasureTheory/Integral/Layercake.lean` (by Kalle Kytölä).
