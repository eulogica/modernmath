(sec-radon-nikodym-theorem)=
# Lebesgue decomposition and the Radon–Nikodym theorem

Let $\mu$ and $\nu$ be measures on the same measurable space. The Lebesgue decomposition theorem says that, under a condition of
finiteness, $\mu$ is the sum of a measure that has a density with respect to $\nu$ and of a measure that lives on a null set of $\nu$. The
density is called the Radon–Nikodym derivative of $\mu$ with respect to $\nu$. If every null set of $\nu$ is a null set of $\mu$, then
only the first summand remains, and $\mu$ is the integral of its derivative. This is the Radon–Nikodym theorem. It is the basis of the
notion of conditional expectation and of the description of the dual spaces of the Lebesgue spaces.

This page contains, as its main results, the Lebesgue decomposition theorem ({prf:ref}`thm-lebesgue-decomposition`), the Radon–Nikodym
theorem ({prf:ref}`thm-radon-nikodym`), and their versions for complex measures ({prf:ref}`thm-decomposition-of-complex-measures`).

It also contains the definition of the Radon–Nikodym derivative ({prf:ref}`def-radon-nikodym-derivative`) and its rules
({prf:ref}`prop-rules-for-radon-nikodym-derivatives`); the chain rule ({prf:ref}`thm-chain-rule-for-measures`); Jensen's
inequality for densities ({prf:ref}`prop-jensen-for-densities`); formulas for the distance of two finite measures in total
variation ({prf:ref}`prop-total-variation-distance`); and an example without a Lebesgue decomposition
({prf:ref}`ex-no-lebesgue-decomposition`).

**Conventions.** The conventions are those of [](#sec-densities-of-measures) and [](#sec-signed-and-complex-measures). In
particular $f\mu$ is the measure with the density $f$ with respect to $\mu$, the restriction of a measure $\mu$ to a measurable set $A$ is
the measure $\mu|_A$ on the whole space with $\mu|_A(B)=\mu(A\cap B)$, and $0\cdot\infty=0$.

(sec-rn-theorems)=
## The two theorems

:::{prf:lemma} A common part of two measures
:label: lem-common-part-of-measures

Let $\mu$ and $\nu$ be finite measures on a measurable space $X$ that are not mutually singular. Then there are a number $\varepsilon>0$
and a measurable set $E\subseteq X$ with $\nu(E)>0$ such that $\varepsilon\nu(A)\leq\mu(A)$ for every measurable set $A\subseteq E$.
:::

:::{prf:proof}
By {prf:ref}`cor-comparison-of-measures` there is for every $n\geq1$ a measurable set $H_n$ such that $\frac1n\nu(A)\leq\mu(A)$ for
$A\subseteq H_n$ and $\mu(A)\leq\frac1n\nu(A)$ for $A\subseteq X\setminus H_n$. Let $N=\bigcap_n(X\setminus H_n)$. Then
$\mu(N)\leq\frac1n\nu(N)$ for every $n$, and so $\mu(N)=0$. Since $\mu$ and $\nu$ are not mutually singular, $\nu(X\setminus N)>0$. As
$X\setminus N$ is the union of the sets $H_n$, there is an $n$ with $\nu(H_n)>0$. The claim holds for $\varepsilon=1/n$ and $E=H_n$.
:::

:::{prf:theorem} Lebesgue decomposition theorem
:label: thm-lebesgue-decomposition

Let $\mu$ and $\nu$ be measures on a measurable space $X$. Suppose that $\mu$ is s-finite and that $\nu$ is $\sigma$-finite.

1. There is exactly one pair $(\mu_a,\mu_s)$ of measures on $X$ with

   $$
   \mu=\mu_a+\mu_s,\qquad\mu_a\ll\nu,\qquad\text{and}\qquad\mu_s\perp\nu.
   $$

1. There is a measurable function $f\colon X\to[0,\infty]$ with $\mu_a=f\nu$. Two such functions are equal almost everywhere for $\nu$.
1. If $N$ is a measurable set with $\nu(N)=0$ and $\mu_s(X\setminus N)=0$, then $\mu_s=\mu|_N$ and $\mu_a=\mu|_{X\setminus N}$.
:::

:::{prf:proof}
*Uniqueness.* Let $\mu=\mu_a+\mu_s$ be as in (1), and let $N$ be as in (3). Then $\mu_a(N)=0$, and therefore
$\mu(A\cap N)=\mu_s(A\cap N)=\mu_s(A)$ and $\mu(A\setminus N)=\mu_a(A\setminus N)=\mu_a(A)$ for every measurable set $A$. This is (3). If
$(\mu_a',\mu_s')$ is a second pair with a set $N'$, then $N\cup N'$ is a set as in (3) for both pairs, and so the pairs are equal. Two
functions $f$ as in (2) are equal almost everywhere for $\nu$ by {prf:ref}`thm-uniqueness-of-densities`.

*Existence for finite measures.* Let $\mathcal{F}$ be the set of the measurable functions $f\colon X\to[0,\infty]$ with
$f\nu\leq\mu$. If $f,g\in\mathcal{F}$, then $\max(f,g)\in\mathcal{F}$, as we see by splitting a measurable set $A$ into $A\cap\{f\geq g\}$
and $A\cap\{f<g\}$. By the monotone convergence theorem $\mathcal{F}$ contains the limits of its increasing sequences. Let $c$ be the
supremum of the integrals $\int f\,d\nu$ for $f\in\mathcal{F}$; it is at most $\mu(X)$. We choose functions $f_n\in\mathcal{F}$ with
$\int f_n\,d\nu\to c$. Since we may replace $f_n$ by $\max(f_1,\dots,f_n)$, we may assume that the sequence is increasing. Its limit $f$
lies in $\mathcal{F}$, and $\int f\,d\nu=c$. The set function $\sigma=\mu-f\nu$ is a finite measure. Suppose that $\sigma$ and $\nu$ are
not mutually singular, and let $\varepsilon$ and $E$ be as in {prf:ref}`lem-common-part-of-measures` for $\sigma$ and $\nu$. Then
$(f+\varepsilon1_E)\nu\leq f\nu+\sigma=\mu$, and so $f+\varepsilon1_E\in\mathcal{F}$. But its integral is $c+\varepsilon\nu(E)>c$, a
contradiction. Hence $\sigma\perp\nu$, and $\mu=f\nu+\sigma$ is a decomposition as in (1) and (2).

*Existence in general.* By {prf:ref}`prop-strictly-positive-integrable-function` there is a measurable function
$h\colon X\to(0,1]$ such that $h\nu$ is a finite measure that is equivalent to $\nu$. Let $\mu=\sum_n\mu_n$ for a sequence of finite
measures. By the first case $\mu_n=f_n(h\nu)+\sigma_n$ with $\sigma_n\perp h\nu$, and so $\sigma_n\perp\nu$. Let $f=\sum_nf_nh$ and
$\sigma=\sum_n\sigma_n$. By {prf:ref}`prop-rules-for-densities`(3) we have $\mu=f\nu+\sigma$, and $\sigma\perp\nu$ by
{prf:ref}`prop-mutually-singular-measures`(2).
:::

:::{prf:definition} Radon–Nikodym derivative
:label: def-radon-nikodym-derivative

Let $\mu$ be an s-finite measure and let $\nu$ be a $\sigma$-finite measure on a measurable space $X$. With the notation of
{prf:ref}`thm-lebesgue-decomposition`, the measure $\mu_a$ is the *absolutely continuous part* and the measure $\mu_s$ is the
*singular part* of $\mu$ with respect to $\nu$. A measurable function $f\colon X\to[0,\infty]$ with $\mu_a=f\nu$ is called a
*Radon–Nikodym derivative* of $\mu$ with respect to $\nu$, and it is written $\frac{d\mu}{d\nu}$.
:::

The derivative is determined up to equality almost everywhere for $\nu$. Equations between derivatives are understood in this sense.

:::{prf:theorem} Radon–Nikodym theorem
:label: thm-radon-nikodym

Let $\mu$ and $\nu$ be measures on a measurable space $X$, and let $\nu$ be $\sigma$-finite. The following are equivalent.

1. $\mu\ll\nu$.
1. There is a measurable function $f\colon X\to[0,\infty]$ with $\mu(A)=\int_Af\,d\nu$ for every measurable set $A$.

In this case $\mu$ is s-finite, and $f$ is a Radon–Nikodym derivative of $\mu$ with respect to $\nu$; so it is unique up to equality
almost everywhere for $\nu$. The measure $\mu$ is finite if and only if $\int f\,d\nu<\infty$, and it is $\sigma$-finite if and only if
$f<\infty$ almost everywhere for $\nu$.
:::

:::{prf:proof}
(2) implies (1) by {prf:ref}`prop-rules-for-densities`(2). Let $\mu\ll\nu$. By
{prf:ref}`prop-absolutely-continuous-to-s-finite` the measure $\mu$ is s-finite. Let $\mu=f\nu+\mu_s$ be its Lebesgue decomposition
with respect to $\nu$. Then $\mu_s\leq\mu\ll\nu$ and $\mu_s\perp\nu$, and so $\mu_s=0$ by
{prf:ref}`prop-mutually-singular-measures`(3). Hence $\mu=f\nu$. The claims about finiteness are
{prf:ref}`prop-finiteness-of-measures-with-density`.
:::

The hypothesis on $\nu$ cannot be omitted: by {prf:ref}`ex-densities-without-finiteness`(1) Lebesgue measure on $[0,1]$ is absolutely
continuous with respect to counting measure, but it has no density.

:::{prf:example} No Lebesgue decomposition
:label: ex-no-lebesgue-decomposition

Let $\gamma$ be counting measure and let $\lambda$ be Lebesgue measure on the Borel sets of $[0,1]$. Then $\gamma$ is not the sum of a
measure $\gamma_a\ll\lambda$ and a measure $\gamma_s\perp\lambda$. For suppose that $\lambda(N)=0$ and $\gamma_s([0,1]\setminus N)=0$. Let
$x\in[0,1]\setminus N$. Then $\gamma_s(\{x\})=0$ and $\gamma_a(\{x\})=0$, but $\gamma(\{x\})=1$. So the hypothesis that $\mu$ is s-finite
cannot be omitted in {prf:ref}`thm-lebesgue-decomposition`.
:::

(sec-rn-rules)=
## Rules for the derivative

:::{prf:proposition} Rules for Radon–Nikodym derivatives
:label: prop-rules-for-radon-nikodym-derivatives

Let $\mu,\mu_1,\mu_2,\dots$ be s-finite measures and let $\nu$ be a $\sigma$-finite measure on a measurable space $X$.

1. If $\mu=\sum_n\mu_n$, then $\frac{d\mu}{d\nu}=\sum_n\frac{d\mu_n}{d\nu}$. If $c\in[0,\infty]$, then
   $\frac{d(c\mu)}{d\nu}=c\,\frac{d\mu}{d\nu}$.
1. If $g\colon X\to[0,\infty]$ is measurable, then $\frac{d(g\mu)}{d\nu}=g\,\frac{d\mu}{d\nu}$. In particular
   $\frac{d(\mu|_A)}{d\nu}=1_A\frac{d\mu}{d\nu}$ for every measurable set $A$.
1. If $g\colon X\to(0,\infty)$ is measurable, then $\frac{d\mu}{d(g\nu)}=\frac1g\,\frac{d\mu}{d\nu}$.
1. If $\mu$ is $\sigma$-finite, then $\frac{d\mu}{d\nu}<\infty$ almost everywhere for $\nu$.
1. $\mu\leq\nu$ if and only if $\mu\ll\nu$ and $\frac{d\mu}{d\nu}\leq1$ almost everywhere for $\nu$.
1. Let $\mu\ll\nu$. Then $\int g\,d\mu=\int g\,\frac{d\mu}{d\nu}\,d\nu$ for every measurable function $g\colon X\to[0,\infty]$. If
   $\mu$ is $\sigma$-finite and $\frac{d\mu}{d\nu}$ is chosen with finite values, then a measurable function $g\colon X\to\mathbb{C}$ is
   integrable for $\mu$ if and only if $g\,\frac{d\mu}{d\nu}$ is integrable for $\nu$, and in this case the formula holds as well.
:::

:::{prf:proof}
Let $\mu=f\nu+\mu_s$ and $\mu_n=f_n\nu+(\mu_n)_s$ be the Lebesgue decompositions. In (1), (2), and (3) we write down a decomposition that
satisfies the conditions of {prf:ref}`thm-lebesgue-decomposition`, and we use that it is unique.

(1) We have $\sum_n\mu_n=(\sum_nf_n)\nu+\sum_n(\mu_n)_s$ and $c\mu=(cf)\nu+c\mu_s$, and the second summands are singular with respect to
$\nu$ by {prf:ref}`prop-mutually-singular-measures`.

(2) We have $g\mu=(gf)\nu+g\mu_s$, and $g\mu_s\ll\mu_s\perp\nu$. The measure $g\mu$ is s-finite by
{prf:ref}`prop-finiteness-of-measures-with-density`(3).

(3) The measure $g\nu$ is $\sigma$-finite and equivalent to $\nu$. We have $f\nu=\frac fg(g\nu)$ and $\mu_s\perp g\nu$.

(4) If $\mu$ is $\sigma$-finite, then so is $f\nu\leq\mu$, and {prf:ref}`prop-finiteness-of-measures-with-density`(2) applies.

(5) If $\mu\leq\nu$, then $\mu\ll\nu$ and $f\nu=\mu\leq1\nu$. So $f\leq1$ almost everywhere by {prf:ref}`thm-uniqueness-of-densities`.
The converse is clear.

(6) This is {prf:ref}`thm-integration-with-density` for the measure $\mu=f\nu$.
:::

:::{prf:theorem} Chain rule for measures
:label: thm-chain-rule-for-measures

Let $\mu$, $\nu$, and $\kappa$ be $\sigma$-finite measures on a measurable space $X$.

1. If $\mu\ll\nu$, then $\frac{d\mu}{d\kappa}=\frac{d\mu}{d\nu}\,\frac{d\nu}{d\kappa}$ almost everywhere for $\kappa$.
1. If $\nu\ll\kappa$, then $\frac{d\mu}{d\kappa}=\frac{d\mu}{d\nu}\,\frac{d\nu}{d\kappa}$ almost everywhere for $\nu$. In this case
   $0<\frac{d\nu}{d\kappa}<\infty$ almost everywhere for $\nu$, and so $\frac{d\mu}{d\nu}$ is the quotient of $\frac{d\mu}{d\kappa}$ and
   $\frac{d\nu}{d\kappa}$ almost everywhere for $\nu$.
1. If $\mu\ll\nu$, then $\frac{d\nu}{d\mu}=\big(\frac{d\mu}{d\nu}\big)^{-1}$ almost everywhere for $\mu$.
:::

:::{prf:proof}
Let $f=\frac{d\mu}{d\nu}$ and $g=\frac{d\nu}{d\kappa}$. (1) Since $\mu=f\nu$, this is
{prf:ref}`prop-rules-for-radon-nikodym-derivatives`(2) for the measure $\nu$ and the function $f$.

(2) Let $\mu=f\nu+\mu_s$ be the Lebesgue decomposition with respect to $\nu$. By (1) and
{prf:ref}`prop-rules-for-radon-nikodym-derivatives`(1) we have $\frac{d\mu}{d\kappa}=fg+\frac{d\mu_s}{d\kappa}$ almost everywhere
for $\kappa$, and so also almost everywhere for $\nu$. Let $N$ be a measurable set with $\nu(N)=0$ and $\mu_s(X\setminus N)=0$. The
integral of $\frac{d\mu_s}{d\kappa}$ over $X\setminus N$ for $\kappa$ is at most $\mu_s(X\setminus N)=0$. So $\frac{d\mu_s}{d\kappa}=0$
almost everywhere on $X\setminus N$ for $\kappa$, and hence almost everywhere for $\nu$. This gives the formula. Finally $g<\infty$ almost
everywhere for $\kappa$, since $\nu$ is $\sigma$-finite, and $\nu(\{g=0\})=\int_{\{g=0\}}g\,d\kappa=0$.

(3) We apply (2) to the measures $\nu$, $\mu$, and $\nu$ in place of $\mu$, $\nu$, and $\kappa$. It says that
$1=\frac{d\nu}{d\nu}=\frac{d\nu}{d\mu}\,\frac{d\mu}{d\nu}$ almost everywhere for $\mu$, and that $0<\frac{d\mu}{d\nu}<\infty$ almost
everywhere for $\mu$.
:::

:::{prf:proposition} Jensen's inequality for densities
:label: prop-jensen-for-densities

Let $\mu$ and $\nu$ be finite measures on a measurable space $X$ with $\mu\ll\nu$ and $\nu(X)>0$, let $f$ be a Radon–Nikodym derivative
of $\mu$ with respect to $\nu$ with finite values, and let $\varphi\colon[0,\infty)\to\mathbb{R}$ be a convex function such that
$\varphi\circ f$ is integrable for $\nu$. Then

$$
\nu(X)\,\varphi\Big(\frac{\mu(X)}{\nu(X)}\Big)\leq\int\varphi\circ f\,d\nu.
$$
:::

:::{prf:proof}
Let $a=\mu(X)/\nu(X)$. If $a=0$, then $\int f\,d\nu=0$, and so $f=0$ almost everywhere for $\nu$ and there is equality. If $a>0$, then by
{prf:ref}`prop-support-lines`(1) there is a number $m$ with $\varphi(t)\geq\varphi(a)+m(t-a)$ for every $t\geq0$. We put $t=f(x)$
and integrate. Since $\int f\,d\nu=\mu(X)=a\nu(X)$, the integral of the right-hand side is $\varphi(a)\nu(X)$.
:::

(sec-rn-complex)=
## Complex measures

:::{prf:definition} Absolutely continuous and singular complex measures
:label: def-absolutely-continuous-complex-measure

Let $\mu$ be a complex measure and let $\nu$ be a measure on a measurable space $X$. The complex measure $\mu$ is *absolutely
continuous* with respect to $\nu$, written $\mu\ll\nu$, if $|\mu|\ll\nu$, and it is *singular* with respect to $\nu$, written
$\mu\perp\nu$, if $|\mu|\perp\nu$.
:::

By {prf:ref}`prop-variation-of-complex-measures`(4) we have $\mu\ll\nu$ if and only if $\mu(A)=0$ for every null set $A$ of $\nu$,
and $\mu\perp\nu$ if and only if there is a null set $N$ of $\nu$ such that $\mu(A)=0$ for every measurable set $A\subseteq X\setminus N$.

:::{prf:theorem} Decomposition and densities of complex measures
:label: thm-decomposition-of-complex-measures

Let $\mu$ be a complex measure and let $\nu$ be a $\sigma$-finite measure on a measurable space $X$.

1. There is exactly one pair $(\mu_a,\mu_s)$ of complex measures on $X$ with $\mu=\mu_a+\mu_s$, $\mu_a\ll\nu$, and $\mu_s\perp\nu$. It
   satisfies $|\mu|=|\mu_a|+|\mu_s|$.
1. There is a function $f\colon X\to\mathbb{C}$ that is integrable for $\nu$ and satisfies $\mu_a=f\nu$. It is unique up to equality
   almost everywhere for $\nu$. In particular $\mu\ll\nu$ if and only if $\mu=f\nu$ for an integrable function $f$.
1. There is a measurable function $h\colon X\to\mathbb{C}$ with $|h(x)|=1$ for every $x\in X$ and $\mu=h|\mu|$. It is unique up to
   equality almost everywhere for $|\mu|$.

If $\mu$ is a signed measure, then $\mu_a$ and $\mu_s$ are signed measures, and $f$ and $h$ may be chosen with real values.
:::

:::{prf:proof}
*Existence in (1) and (2).* We have $\mu=\rho_1-\rho_2+i(\rho_3-\rho_4)$, where the finite measures $\rho_k$ are the positive and the
negative parts of the real and the imaginary part of $\mu$. Let $\rho_k=f_k\nu+\sigma_k$ be their Lebesgue decompositions with respect to
$\nu$. The functions $f_k$ are integrable and may be chosen with finite values. Put $f=f_1-f_2+i(f_3-f_4)$ and
$\mu_s=\sigma_1-\sigma_2+i(\sigma_3-\sigma_4)$. Then $\mu=f\nu+\mu_s$, and $|\mu_s|\leq\sigma_1+\sigma_2+\sigma_3+\sigma_4$ is singular
with respect to $\nu$. If $\mu$ is real, then we may omit $\rho_3$ and $\rho_4$.

*Uniqueness.* Let $(\mu_a',\mu_s')$ be a second pair, and let $\tau=\mu_a-\mu_a'=\mu_s'-\mu_s$. Then
$|\tau|\leq|\mu_a|+|\mu_a'|\ll\nu$ and $|\tau|\leq|\mu_s|+|\mu_s'|\perp\nu$. Hence $\tau=0$ by
{prf:ref}`prop-mutually-singular-measures`. Since $|\mu_a|\perp|\mu_s|$, the formula for $|\mu|$ is
{prf:ref}`prop-variation-of-complex-measures`(5). The function $f$ is unique by {prf:ref}`prop-complex-densities`(3).

(3) We apply (2) to $\nu=|\mu|$. There is an integrable function $h$ with $\mu=h|\mu|$, and it is unique almost everywhere. By
{prf:ref}`prop-complex-densities`(2) we have $|\mu|=|h||\mu|$, and so $|h|=1$ almost everywhere for $|\mu|$. We put $h=1$ on the
null set where this fails.
:::

:::{prf:proposition} Distance in total variation
:label: prop-total-variation-distance

Let $\mu$ and $\nu$ be finite measures on a measurable space $X$, and let $\|\mu-\nu\|$ be the total variation of the signed measure
$\mu-\nu$.

1. Let $\lambda$ be a $\sigma$-finite measure on $X$ with $\mu\ll\lambda$ and $\nu\ll\lambda$, for example $\lambda=\mu+\nu$, and let
   $f$ and $g$ be Radon–Nikodym derivatives of $\mu$ and $\nu$ with respect to $\lambda$ with finite values. Then

   $$
   \|\mu-\nu\|=\int|f-g|\,d\lambda=\mu(X)+\nu(X)-2(\mu\wedge\nu)(X)\qquad\text{and}\qquad\mu\wedge\nu=\min(f,g)\lambda.
   $$

1. $\|\mu-\nu\|=\int\big|\frac{d\mu}{d\nu}-1\big|\,d\nu+\mu_s(X)$, where $\mu_s$ is the singular part of $\mu$ with respect to $\nu$.
1. If $\mu(X)=\nu(X)$, then $\|\mu-\nu\|=2\sup_A|\mu(A)-\nu(A)|$, where $A$ ranges over the measurable sets.
1. $\mu\perp\nu$ if and only if $\|\mu-\nu\|=\mu(X)+\nu(X)$.
:::

:::{prf:proof}
(1) We have $\mu-\nu=(f-g)\lambda$, and so $|\mu-\nu|=|f-g|\lambda$ and $(\mu-\nu)^+=(f-g)^+\lambda$ by
{prf:ref}`prop-complex-densities`. By {prf:ref}`prop-difference-of-measures`(2) the measure $\mu\wedge\nu$ is
$\mu-(\mu-\nu)^+=(f-(f-g)^+)\lambda=\min(f,g)\lambda$, and $|\mu-\nu|=(\mu-\nu)^++(\mu-\nu)^-=\mu+\nu-2\mu\wedge\nu$.

(2) We have $\mu-\nu=\big(\frac{d\mu}{d\nu}-1\big)\nu+\mu_s$. The two summands have mutually singular variations, and so
{prf:ref}`prop-variation-of-complex-measures`(5) and {prf:ref}`prop-complex-densities`(2) give the formula.

(3) Since $(\mu-\nu)(X)=0$, the numbers $(\mu-\nu)^+(X)$ and $(\mu-\nu)^-(X)$ are equal. By
{prf:ref}`prop-positive-and-negative-part`(1) they are the suprema of $\mu(A)-\nu(A)$ and of $\nu(A)-\mu(A)$, and their sum is
$\|\mu-\nu\|$.

(4) By (1) the equation says that $(\mu\wedge\nu)(X)=0$. This means that $\mu\perp\nu$, by
{prf:ref}`prop-mutually-singular-measures`(4).
:::

% history

Lebesgue proved in 1910 that every additive and absolutely continuous function of the measurable subsets of a Euclidean space is the
indefinite integral of an integrable function, which is equal to its derivative almost everywhere (no. 31, p. 399 of {cite}`Lebesgue1910`). For
functions of one variable the theorem is due to Vitali, who proved in 1905 that the indefinite integrals are the absolutely continuous
functions (p. 1021 of {cite}`Vitali1905a`); this is {prf:ref}`thm-absolutely-continuous-functions-and-measures`. The theorem was then proved
in increasing generality by Radon in 1913 {cite:p}`Radon1913`, by Daniell in 1920, and by Nikodym in 1930 (Historical Notes,
p. 854 of {cite}`Kallenberg2021`). Daniell considers a countably additive function $F$ and a nonnegative one $\beta$ on the Borel subsets of an
interval in a Euclidean space, such that the null sets of $\beta$ are null sets of $F$. He obtains the density of $F$ as the limit of the
quotients $F(e)/\beta(e)$ along the cells $e$ of successive subdivisions of the interval (pp. 445–448 of {cite}`Daniell1920`). Nikodym
considers a countably additive function on a $\sigma$-algebra of subsets of an arbitrary set, and a finite measure whose null sets are
null sets of the function (Théorème III, p. 168 of {cite}`Nikodym1930`). The decomposition into an absolutely continuous and a singular part,
for two countably additive functions on an arbitrary $\sigma$-algebra, is in Hahn's book of 1921 (Chapter VI, §4, Theorems XI
and XII, p. 422 of {cite}`Hahn1921a`). A proof that gives both theorems at once was found by von Neumann (Historical Notes,
p. 854 of {cite}`Kallenberg2021`). We have not read the works of Radon and von Neumann for this page.

The text follows Billingsley (Section 32 of {cite}`Billingsley1995`) and Kallenberg (Chapter 2 of {cite}`Kallenberg2021`) for the two theorems, and
Cohn (Sections 4.2 and 4.3 of {cite}`Cohn2013`) for complex measures.

% formalisation-note

The formalisation links on this page point to Mathlib, where the derivative is called `rnDeriv`. The Lebesgue decomposition is in
`Mathlib/MeasureTheory/Measure/Decomposition/Lebesgue.lean` (by Kexing Ying), the Radon–Nikodym theorem and the rules for the
derivative are in `Mathlib/MeasureTheory/Measure/Decomposition/RadonNikodym.lean` (by Kexing Ying and Rémy Degenne), and the
distance in total variation is in `Mathlib/MeasureTheory/Measure/TotalVariation/Basic.lean` (by Rémy Degenne).
