(sec-densities-of-measures)=
# Densities of measures

A nonnegative measurable function $f$ on a measure space $(X,\mathcal{A},\mu)$ defines a new measure, whose value at a measurable set is
the integral of $f$ over the set. The function $f$ is then called a density of the new measure. Many of the measures that occur in
practice are given in this way, such as the normal distribution, whose density with respect to Lebesgue measure is a Gaussian function.
This page shows how to integrate with respect to a measure with a density, when two functions are densities of the same measure, and when
a measure with a density is finite, $\sigma$-finite, or s-finite.

This page contains, as its main results, the formula for integrals with respect to a measure with a density
({prf:ref}`thm-integration-with-density`) and the uniqueness of densities ({prf:ref}`thm-uniqueness-of-densities`).

It also contains the definition of the measure $f\mu$ ({prf:ref}`def-measure-with-density`) and its rules
({prf:ref}`prop-rules-for-densities`); criteria for the measure $f\mu$ to be finite, $\sigma$-finite, or s-finite
({prf:ref}`prop-finiteness-of-measures-with-density`); the fact that a measure is $\sigma$-finite if and only if it has a strictly
positive integrable function ({prf:ref}`prop-strictly-positive-integrable-function`); the structure of the measures that are
absolutely continuous with respect to an s-finite measure ({prf:ref}`prop-absolutely-continuous-to-s-finite`) and the
$\sigma$-finite part of an s-finite measure ({prf:ref}`cor-sigma-finite-part`); and two examples that show what fails without
finiteness ({prf:ref}`ex-densities-without-finiteness`).

**Conventions.** The conventions are those of [](#sec-lebesgue-integral) and [](#sec-integrable-functions). In particular
$0\cdot\infty=0$, and $\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$.

(sec-dm-integration)=
## Integration with a density

:::{prf:definition} Measure with a density
:label: def-measure-with-density

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $f\colon X\to[0,\infty]$ be measurable. The measure $f\mu$ on $X$ is defined by

$$
(f\mu)(A)=\int_Af\,d\mu\qquad(A\in\mathcal{A}).
$$

It is countably additive by {prf:ref}`prop-integral-of-nonnegative-functions`. If $\nu=f\mu$, then $f$ is a *density* of $\nu$
with respect to $\mu$.
:::

:::{prf:theorem} Integration with respect to a measure with a density
:label: thm-integration-with-density

Let $(X,\mathcal{A},\mu)$ be a measure space, let $f\colon X\to[0,\infty]$ be measurable, and let $A\subseteq X$ be measurable.

1. If $g\colon X\to[0,\infty]$ is measurable, then $\int_Ag\,d(f\mu)=\int_Agf\,d\mu$.
1. Let $f$ have finite values, and let $g\colon X\to\mathbb{K}$ be measurable. Then $g$ is integrable for $f\mu$ if and only if $gf$ is
   integrable for $\mu$, and in this case $\int_Ag\,d(f\mu)=\int_Agf\,d\mu$.
:::

:::{prf:proof}
(1) We may replace $g$ by $1_Ag$, and so we may assume that $A=X$. If $g=1_B$, then both sides are $(f\mu)(B)$. The functions $g$ for
which the formula holds are closed under sums and multiples by nonnegative numbers, and under limits of increasing sequences, by the
monotone convergence theorem on both sides. By {prf:ref}`cor-measurable-function-induction` the formula holds for every measurable
$g\colon X\to[0,\infty]$.

(2) By (1) we have $\int|g|\,d(f\mu)=\int|gf|\,d\mu$, which gives the criterion. If $g$ is real, then $(gf)^{\pm}=g^{\pm}f$, and the
formula follows from (1) for $g^+$ and $g^-$ by subtraction. If $g$ is complex, it follows from the formulas for the real and imaginary
parts.
:::

:::{prf:proposition} Rules for measures with a density
:label: prop-rules-for-densities

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $f,g,f_1,f_2,\dots$ be measurable functions $X\to[0,\infty]$.

1. If $f=g$ almost everywhere, then $f\mu=g\mu$. If $f\leq g$ almost everywhere, then $(f\mu)(A)\leq(g\mu)(A)$ for every measurable set
   $A$.
1. A measurable set $A$ is a null set of $f\mu$ if and only if $f=0$ almost everywhere on $A$. In particular $f\mu\ll\mu$, and $f\mu$
   is equivalent to $\mu$ if and only if $f>0$ almost everywhere.
1. $g(f\mu)=(gf)\mu$, and $(cf)\mu=c(f\mu)$ for every $c\in[0,\infty]$, and $\big(\sum_nf_n\big)\mu=\sum_nf_n\mu$. If $f_n\leq f_{n+1}$
   for every $n$, then $\big((\lim_nf_n)\mu\big)(A)=\lim_n(f_n\mu)(A)$ for every measurable set $A$.
1. If $\mu=\sum_{i\in I}\mu_i$ for a family of measures on $X$, then $f\mu=\sum_{i\in I}f\mu_i$.
1. $1_A\mu=\mu|_A$ and $(f\mu)|_A=(1_Af)\mu=f(\mu|_A)$ for every measurable set $A$.
1. If $\varphi\colon X\to Y$ and $h\colon Y\to[0,\infty]$ are measurable, then
   $\varphi_{*}\big((h\circ\varphi)\mu\big)=h\,(\varphi_{*}\mu)$.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-integral-of-nonnegative-functions`(3) for the functions $1_Af$ and $1_Ag$.

(2) By {prf:ref}`prop-markov-inequality`(2) we have $\int1_Af\,d\mu=0$ if and only if $1_Af=0$ almost everywhere. This holds for
every null set $A$ of $\mu$, and so $f\mu\ll\mu$. The set $N=\{f=0\}$ is a null set of $f\mu$. If $\mu\ll f\mu$, then $\mu(N)=0$.
Conversely, let $\mu(N)=0$, and let $A$ be a null set of $f\mu$. Then $\mu(A\setminus N)=0$, since $f=0$ almost everywhere on $A$, and so
$\mu(A)=0$.

(3) The first claim is {prf:ref}`thm-integration-with-density`(1). The others follow from the rules for the integral of the functions
$1_Af_n$.

(4) and (5) These follow from {prf:ref}`prop-integrals-for-derived-measures`, applied to $1_Bf$ for measurable sets $B$, and from
$\int_B1_Af\,d\mu=\int_{A\cap B}f\,d\mu$.

(6) For a measurable set $B\subseteq Y$ the value of the left-hand side at $B$ is
$\int(1_Bh)\circ\varphi\,d\mu=\int1_Bh\,d(\varphi_{*}\mu)$, by {prf:ref}`prop-integrals-for-derived-measures`(1).
:::

(sec-dm-uniqueness)=
## Uniqueness and finiteness

:::{prf:theorem} Uniqueness of densities
:label: thm-uniqueness-of-densities

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $f,g\colon X\to[0,\infty]$ be measurable. Suppose that $\mu$ is $\sigma$-finite, or
that $\int g\,d\mu<\infty$. If $(f\mu)(A)\leq(g\mu)(A)$ for every measurable set $A$, then $f\leq g$ almost everywhere. In particular, if
$f\mu=g\mu$, then $f=g$ almost everywhere.
:::

:::{prf:proof}
The set $\{g<f\}$ is the union of the measurable sets $B_n=\{g\leq n\text{ and }g+\frac1n\leq f\}$ for $n\geq1$. Let $C\subseteq B_n$ be a
measurable set such that $\int_Cg\,d\mu<\infty$. Then

$$
\int_Cg\,d\mu+\tfrac1n\mu(C)\leq\int_Cf\,d\mu\leq\int_Cg\,d\mu,
$$

and so $\mu(C)=0$. If $\int g\,d\mu<\infty$, we may take $C=B_n$. If $X$ is the union of measurable sets $X_1,X_2,\dots$ of finite
measure, we may take $C=B_n\cap X_m$ for every $m$, since $\int_Cg\,d\mu\leq n\mu(X_m)$. In both cases $\mu(B_n)=0$ for every $n$, and so
$f\leq g$ almost everywhere. For the last claim we exchange $f$ and $g$; if $\int g\,d\mu<\infty$ and $f\mu=g\mu$, then also
$\int f\,d\mu<\infty$.
:::

:::{prf:proposition} Finiteness of measures with a density
:label: prop-finiteness-of-measures-with-density

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $f\colon X\to[0,\infty]$ be measurable.

1. The measure $f\mu$ is finite if and only if $\int f\,d\mu<\infty$.
1. If the measure $f\mu$ is $\sigma$-finite, then $f<\infty$ almost everywhere. If $\mu$ is $\sigma$-finite, then the converse holds.
1. If $\mu$ is s-finite, then $f\mu$ is s-finite.
:::

:::{prf:proof}
(1) The number $\int f\,d\mu$ is $(f\mu)(X)$.

(2) Let $X$ be the union of measurable sets $A_1,A_2,\dots$ with $\int_{A_n}f\,d\mu<\infty$. By
{prf:ref}`prop-markov-inequality`(3) the function $1_{A_n}f$ is finite almost everywhere for every $n$, and so is $f$. For the
converse let $X$ be the union of measurable sets $X_1,X_2,\dots$ with $\mu(X_n)<\infty$. The sets $X_n\cap\{f\leq m\}$ have measure at
most $m\mu(X_n)$ for $f\mu$. Together with the null set $\{f=\infty\}$ they cover $X$.

(3) Let $\mu=\sum_i\mu_i$ for a sequence of finite measures, and let $f_j=\min(f,j)-\min(f,j-1)$ for $j\geq1$. These functions are
measurable with values in $[0,1]$. Since $\sum_{j\leq m}f_j=\min(f,m)$, we have $\sum_jf_j=f$. By
{prf:ref}`prop-rules-for-densities` the measure $f\mu$ is the sum of the countably many finite measures $f_j\mu_i$.
:::

:::{prf:proposition} Strictly positive integrable functions
:label: prop-strictly-positive-integrable-function

Let $(X,\mathcal{A},\mu)$ be a measure space. The measure $\mu$ is $\sigma$-finite if and only if there is a measurable function
$h\colon X\to(0,1]$ with $\int h\,d\mu<\infty$. In this case, for every $\varepsilon>0$ there is such a function with
$\int h\,d\mu<\varepsilon$, and $h\mu$ is a finite measure that is equivalent to $\mu$.
:::

:::{prf:proof}
Let $X$ be the disjoint union of measurable sets $X_1,X_2,\dots$ of finite measure, and let $0<\varepsilon\leq1$. The function $h$ with
the value $\varepsilon2^{-n-1}/(1+\mu(X_n))$ on $X_n$ is measurable, and $\int h\,d\mu\leq\sum_n\varepsilon2^{-n-1}<\varepsilon$.
Conversely, if $h$ is given, then $X$ is the union of the sets $\{h\geq1/n\}$, and these have finite measure by
{prf:ref}`prop-markov-inequality`(1). The last claim is {prf:ref}`prop-rules-for-densities`(2).
:::

:::{prf:proposition} Absolute continuity with respect to an s-finite measure
:label: prop-absolutely-continuous-to-s-finite

Let $\mu$ and $\nu$ be measures on a measurable space $X$ with $\nu\ll\mu$, and let $\mu$ be s-finite. Then there is a measurable set
$E\subseteq X$ such that $\nu|_E$ is $\sigma$-finite and $\nu|_{X\setminus E}=\infty\cdot\mu|_{X\setminus E}$. In particular $\nu$ is
s-finite.
:::

:::{prf:proof}
Let $\mathcal{E}$ be the set of the measurable sets that are unions of countably many measurable sets $B$ with $\nu(B)<\infty$. It
contains the union of each of its countable subsets. By {prf:ref}`thm-principle-of-exhaustion` it has a member $E$ that contains every
other member almost everywhere for $\mu$. The measure $\nu|_E$ is $\sigma$-finite. Let $B\subseteq X\setminus E$ be measurable. If
$\nu(B)<\infty$, then $B\in\mathcal{E}$, and so $\mu(B)=\mu(B\setminus E)=0$ and $\nu(B)=0$. Hence $\nu(B)=0$ if $\mu(B)=0$, and
$\nu(B)=\infty$ if $\mu(B)>0$. This is the claim about $X\setminus E$.

The measure $\infty\cdot\mu|_{X\setminus E}$ is the sum of a sequence of measures that are equal to $\mu|_{X\setminus E}$. By
{prf:ref}`prop-s-finite-measures` it is s-finite, and so is $\nu=\nu|_E+\nu|_{X\setminus E}$.
:::

:::{prf:corollary} The $\sigma$-finite part of an s-finite measure
:label: cor-sigma-finite-part

Let $\mu$ be an s-finite measure on a measurable space $X$. There is a measurable set $S\subseteq X$ such that $\mu|_S$ is $\sigma$-finite
and $\mu(A)\in\{0,\infty\}$ for every measurable set $A\subseteq X\setminus S$. For every set $S$ with these two properties, $\mu$ is
$\sigma$-finite if and only if $\mu(X\setminus S)=0$.
:::

:::{prf:proof}
{prf:ref}`prop-absolutely-continuous-to-s-finite` with $\nu=\mu$ gives a set $S$ such that $\mu|_S$ is $\sigma$-finite and
$\mu|_{X\setminus S}=\infty\cdot\mu|_{X\setminus S}$. The latter measure has only the values $0$ and $\infty$. Let $S$ be any set with the
two properties. If $\mu(X\setminus S)=0$, then $\mu=\mu|_S$ is $\sigma$-finite. If $\mu$ is $\sigma$-finite, then $X\setminus S$ is the
union of countably many measurable sets of finite measure. Each of them has measure $0$, and so $\mu(X\setminus S)=0$.
:::

:::{prf:example} Densities without finiteness
:label: ex-densities-without-finiteness

1. Let $\lambda$ be Lebesgue measure and let $\gamma$ be counting measure on the Borel sets of $[0,1]$. Then $\lambda\ll\gamma$, since
   only the empty set is a null set of $\gamma$. But $\lambda$ has no density with respect to $\gamma$. For if $\lambda=f\gamma$, then
   $f(x)=\lambda(\{x\})=0$ for every $x\in[0,1]$, and so $\lambda=0$, which is false.
1. Let $X=\{x\}$, and let $\mu=\infty\cdot\delta_x$. Then $c\mu=\mu$ for every number $c>0$. So a density with respect to a measure
   that is s-finite but not $\sigma$-finite need not be unique.
:::

% history

Lebesgue considered in 1910 the function that assigns to every measurable set the integral of a given integrable function over it, and he
called it the indefinite integral of the function; he noted that it is countably additive and absolutely continuous (no. 19,
pp. 380–381 of {cite}`Lebesgue1910`). The converse, that under suitable hypotheses every absolutely continuous measure has a density, is the
theorem of Radon and Nikodym ({prf:ref}`thm-radon-nikodym`).

The text follows Billingsley (Section 16 of {cite}`Billingsley1995`) for the integration with a density and for uniqueness, with Kallenberg
{cite:p}`Kallenberg2021`, Cohn {cite:p}`Cohn2013`, and Fremlin (215B of {cite}`Fremlin2003`) for the other statements. The proof of
{prf:ref}`prop-absolutely-continuous-to-s-finite` has the same idea as the one in Mathlib.

% formalisation-note

The formalisation links on this page point to Mathlib, where the measure $f\mu$ is called `withDensity`. It is treated in the file
`Mathlib/MeasureTheory/Measure/WithDensity.lean` (by Mario Carneiro and Johannes Hölzl), the uniqueness of densities in
`Mathlib/MeasureTheory/Function/AEEqOfLIntegral.lean`, and the decomposition of
{prf:ref}`prop-absolutely-continuous-to-s-finite` in `Mathlib/MeasureTheory/Measure/Decomposition/Exhaustion.lean` (both
by Rémy Degenne).
