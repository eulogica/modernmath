(sec-convolution-of-measures)=
# Convolution of measures

The convolution of two measures on a group is the distribution of the product $xy$, if $x$ is distributed by the first measure and $y$,
independently of $x$, by the second one. If the measures have densities with respect to a left Haar measure, then their convolution has a
density too, and this density is the convolution of the two functions.

This page contains, as its main results, the rules for the convolution of measures ({prf:ref}`thm-rules-for-convolution-of-measures`)
and the formula for the density of a convolution ({prf:ref}`thm-convolution-of-densities`).

It also contains the definition ({prf:ref}`def-convolution-of-measures`); integrals with respect to a convolution
({prf:ref}`prop-integrals-for-convolutions`); the distribution of a product of independent random variables
({prf:ref}`cor-product-of-independent-variables`); convolutions with an absolutely continuous measure
({prf:ref}`prop-convolution-absolutely-continuous`); and examples ({prf:ref}`ex-convolutions-of-measures`).

**Conventions.** On this page $M$ is a monoid with the neutral element $e$ and with a $\sigma$-algebra $\mathcal{M}$ for which the
multiplication $M\times M\to M$ is measurable, where $M\times M$ carries the product $\sigma$-algebra. For example, $M$ can be a
measurable group ({prf:ref}`def-measurable-group`), or a topological monoid whose topology has a countable base, with its Borel
sets. All measures on this page are s-finite ({prf:ref}`def-s-finite-measure`), so that product measures are defined. In particular
they can be finite or $\sigma$-finite measures. The letter $\delta_x$ denotes the Dirac measure at the point $x$.

(sec-cvm-definition)=
## Definition and rules

:::{prf:definition} Convolution of two measures
:label: def-convolution-of-measures

Let $\mu$ and $\nu$ be s-finite measures on $\mathcal{M}$. Their *convolution* $\mu*\nu$ is the image of the product measure
$\mu\otimes\nu$ under the multiplication $M\times M\to M$, $(x,y)\mapsto xy$. So

$$
(\mu*\nu)(A)=(\mu\otimes\nu)(\{(x,y)\in M\times M:xy\in A\})\qquad(A\in\mathcal{M}) .
$$
:::

:::{prf:proposition} Integrals for convolutions
:label: prop-integrals-for-convolutions

Let $\mu$ and $\nu$ be s-finite measures on $\mathcal{M}$.

1. If $f\colon M\to[0,\infty]$ is measurable, then
   $\int f\,d(\mu*\nu)=\int\int f(xy)\,d\nu(y)\,d\mu(x)=\int\int f(xy)\,d\mu(x)\,d\nu(y)$.
1. Let $E$ be a Banach space, and let $f\colon M\to E$ be strongly measurable. Then $f$ is integrable for $\mu*\nu$ if and only if the
   function $y\mapsto f(xy)$ is integrable for $\nu$ for $\mu$-almost every $x$ and the function $x\mapsto\int\|f(xy)\|\,d\nu(y)$ is
   integrable for $\mu$. In this case

   $$
   \int f\,d(\mu*\nu)=\int\int f(xy)\,d\nu(y)\,d\mu(x) .
   $$
:::

:::{prf:proof}
The integral of $f$ with respect to the image measure $\mu*\nu$ is the integral of $(x,y)\mapsto f(xy)$ with respect to $\mu\otimes\nu$.
So (1) is Tonelli's theorem, and (2) is Fubini's theorem together with (1) for the function $\|f\|$.
:::

:::{prf:theorem} Rules for the convolution of measures
:label: thm-rules-for-convolution-of-measures

Let $\mu$, $\nu$, and $\varrho$ be s-finite measures on $\mathcal{M}$.

1. The measure $\mu*\nu$ is s-finite, and $(\mu*\nu)(M)=\mu(M)\,\nu(M)$. So the convolution of finite measures is finite, and the
   convolution of probability measures is a probability measure.
1. $(\mu*\nu)*\varrho=\mu*(\nu*\varrho)$.
1. If $M$ is commutative, then $\mu*\nu=\nu*\mu$.
1. $\delta_x*\mu$ is the image of $\mu$ under $y\mapsto xy$, and $\mu*\delta_x$ is the image of $\mu$ under $y\mapsto yx$. In
   particular $\delta_e*\mu=\mu*\delta_e=\mu$ and $\delta_x*\delta_y=\delta_{xy}$.
1. $(\mu+\nu)*\varrho=\mu*\varrho+\nu*\varrho$, $\varrho*(\mu+\nu)=\varrho*\mu+\varrho*\nu$, and $(c\mu)*\nu=\mu*(c\nu)=c(\mu*\nu)$ for
   $c\in[0,\infty]$.
1. Let $N$ be a monoid with a $\sigma$-algebra for which the multiplication is measurable, and let $\varphi\colon M\to N$ be a
   measurable homomorphism of monoids. Then $\varphi_*(\mu*\nu)=\varphi_*\mu*\varphi_*\nu$.
:::

:::{prf:proof}
(1) An image of an s-finite measure is s-finite, and the product of two s-finite measures is s-finite. The total mass is
$(\mu\otimes\nu)(M\times M)$.

Two measures are equal if they give the same integral to every measurable function $f\colon M\to[0,\infty]$. By
{prf:ref}`prop-integrals-for-convolutions`(1) both sides of (2) give to $f$ the integral

$$
\int\int\int f(xyz)\,d\varrho(z)\,d\nu(y)\,d\mu(x) .
$$

For (3) we use $f(xy)=f(yx)$ and Tonelli's theorem. For (4) we have $\int f\,d(\delta_x*\mu)=\int f(xy)\,d\mu(y)$ and
$\int f\,d(\mu*\delta_x)=\int f(yx)\,d\mu(y)$. The rules (5) follow from the rules for integrals. For (6) let $f\colon N\to[0,\infty]$ be
measurable. Both sides give the integral $\int\int f(\varphi(x)\varphi(y))\,d\nu(y)\,d\mu(x)$ to $f$.
:::

:::{prf:corollary} Products of independent random variables
:label: cor-product-of-independent-variables

Let $X$ and $Y$ be independent random variables on a probability space with values in $M$, and let $\mu_X$ and $\mu_Y$ be their
distributions. The distribution of the random variable $XY$ is $\mu_X*\mu_Y$.
:::

:::{prf:proof}
For measurable sets $A$ and $B$ we have $P(X\in A,Y\in B)=\mu_X(A)\,\mu_Y(B)$. So the distribution of $(X,Y)$ is $\mu_X\otimes\mu_Y$ by
the uniqueness of the product measure. The random variable $XY$ is the composition of $(X,Y)$ and the multiplication.
:::

(sec-cvm-densities)=
## Densities

In this part $G$ is a measurable group, and $\lambda$ is a left invariant s-finite measure on it. For example, $\lambda$ can be a left
Haar measure on a locally compact group with a countable base.

:::{prf:proposition} Convolution with an absolutely continuous measure
:label: prop-convolution-absolutely-continuous

Let $G$ be a measurable group, let $\lambda$ be a left invariant s-finite measure on $G$, and let $\mu$ and $\nu$ be s-finite measures on
$G$. If $\mu\ll\lambda$ or $\nu\ll\lambda$, then $\mu*\nu\ll\lambda$.
:::

:::{prf:proof}
Let $\lambda(A)=0$. Then $(\mu*\nu)(A)=\int\nu(x^{-1}A)\,d\mu(x)=\int\mu(Ay^{-1})\,d\nu(y)$. We have $\lambda(x^{-1}A)=0$ for every $x$,
and $\lambda(Ay^{-1})=0$ for every $y$ by {prf:ref}`prop-null-sets-of-invariant-measures`(1). So one of the two integrals has the
integrand $0$.
:::

:::{prf:theorem} Density of a convolution
:label: thm-convolution-of-densities

Let $G$ be a measurable group, let $\lambda$ be a left invariant s-finite measure on $G$, and let $f,g\colon G\to[0,\infty]$ be measurable
functions. The *convolution* of $f$ and $g$ is the function

$$
(f*g)(x)=\int f(y)\,g(y^{-1}x)\,d\lambda(y)\in[0,\infty]\qquad(x\in G) .
$$

It is measurable, and

$$
(f\lambda)*(g\lambda)=(f*g)\lambda ,
$$

where $f\lambda$ denotes the measure with the density $f$ with respect to $\lambda$. If $h\colon G\to[0,\infty]$ is also measurable, then
$(f*g)*h=f*(g*h)$. If $G$ is abelian and $\lambda(A^{-1})=\lambda(A)$ for every measurable set $A$, then $f*g=g*f$.
:::

:::{prf:proof}
The function $f*g$ is measurable by Tonelli's theorem. The measures $f\lambda$ and $g\lambda$ are s-finite. Let $u\colon G\to[0,\infty]$
be measurable. In the inner integral we replace $y$ by $x^{-1}y$, and then we use Tonelli's theorem:

$$
\begin{gathered}
\int u\,d\big((f\lambda)*(g\lambda)\big)=\int f(x)\int g(y)\,u(xy)\,d\lambda(y)\,d\lambda(x)\\
=\int f(x)\int g(x^{-1}y)\,u(y)\,d\lambda(y)\,d\lambda(x)\\
=\int u(y)\int f(x)\,g(x^{-1}y)\,d\lambda(x)\,d\lambda(y)=\int u\cdot(f*g)\,d\lambda .
\end{gathered}
$$

This proves the formula for the measures. For the associative law we use the same two steps. In the third expression we replace $z$ by
$yz$:

$$
\begin{gathered}
((f*g)*h)(x)=\int\int f(y)\,g(y^{-1}z)\,d\lambda(y)\,h(z^{-1}x)\,d\lambda(z)\\
=\int f(y)\int g(y^{-1}z)\,h(z^{-1}x)\,d\lambda(z)\,d\lambda(y)\\
=\int f(y)\int g(z)\,h(z^{-1}y^{-1}x)\,d\lambda(z)\,d\lambda(y)=(f*(g*h))(x) .
\end{gathered}
$$

In the last case $\lambda$ is invariant under $y\mapsto xy^{-1}$ by {prf:ref}`prop-integrals-for-invariant-measures-on-groups`(3).
So $(f*g)(x)=\int f(xy^{-1})\,g(y)\,d\lambda(y)=(g*f)(x)$.
:::

:::{prf:example} Convolutions of measures
:label: ex-convolutions-of-measures

1. On a countable group with the counting measure $\lambda$ every measure $\mu$ has the density $x\mapsto\mu(\{x\})$. So
   $(\mu*\nu)(\{x\})=\sum_y\mu(\{y\})\,\nu(\{y^{-1}x\})$.
1. Let $G$ be a measurable group with an invariant probability measure $\lambda$, for example a compact group with a countable base and
   its Haar measure. For every probability measure $\mu$ on $G$ we have $\mu*\lambda=\lambda*\mu=\lambda$.
1. Let $\mu$ be the uniform distribution on the interval $[0,1]$. Then $\mu*\mu$ has the density $x\mapsto\max(0,1-|x-1|)$ with respect
   to Lebesgue measure on $\mathbb{R}$.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-convolution-of-densities` for the counting measure. (2) The measure $\lambda$ is invariant from both sides by
{prf:ref}`thm-modular-function-of-measurable-group`(3). So $(\mu*\lambda)(A)=\int\lambda(x^{-1}A)\,d\mu(x)=\lambda(A)$, and
$(\lambda*\mu)(A)=\int\lambda(Ay^{-1})\,d\mu(y)=\lambda(A)$. (3) The density at $x$ is the length of $[0,1]\cap[x-1,x]$.
:::

% history
The convolution of finite measures on a locally compact group is treated in the book of Cohn, together with the algebra of the integrable
functions: the complex regular Borel measures form a Banach algebra, and the measures that are absolutely continuous with respect to the
Haar measure are an ideal in it (Section 9.4, pp. 298–304 of {cite}`Cohn2013`). Kallenberg defines the convolution of $\sigma$-finite measures
on a measurable group (p. 26 of {cite}`Kallenberg2021`). This page does not trace the convolution of measures to its first appearance.

The text follows these two books and Mathlib.

% formalisation-note

The formalisation links on this page point to Mathlib: to the files `Convolution.lean` (by Josha Dekker) and
`IntegralConvolution.lean` (by Rémy Degenne) in the directory `Mathlib/MeasureTheory/Group`, to
`Mathlib/Analysis/LConvolution.lean` (by David Ledvinka), to `Mathlib/MeasureTheory/Measure/WithDensity.lean` (by
Mario Carneiro and Johannes Hölzl), and to `Mathlib/Probability/Independence/Basic.lean` (by Rémy Degenne). One link points to
Tau Ceti, to the file `TauCeti/MeasureTheory/Group/InvariantProbabilityMeasure.lean` (by the contributors of Tau Ceti). Mathlib
defines the convolution for a monoid, and it has separate names for the multiplicative and the additive notation.
