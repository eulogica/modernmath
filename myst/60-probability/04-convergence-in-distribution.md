(sec-convergence-in-distribution)=
# Convergence in distribution

Random variables converge in distribution if their distributions converge weakly. This is a statement on the distributions alone: the
random variables may be defined on different probability spaces, and their values need not be close to those of the limit. It is the
notion of convergence in the central limit theorem and in most approximations of statistics. For example, if $M_n$ is the largest of $n$
independent numbers that are uniformly distributed on $[0,1]$, then for large $n$ the distribution of $n(1-M_n)$ is close to the
exponential distribution ({prf:ref}`ex-maximum-uniform-variables`).

This page contains, as its main results, the continuous mapping theorem ({prf:ref}`thm-continuous-mapping-theorem`), the relation
between convergence in probability and convergence in distribution ({prf:ref}`thm-convergence-probability-distribution`), Slutsky's
theorem on pairs of random variables, one of which converges to a constant ({prf:ref}`thm-slutsky`), and the criterion by distribution
functions ({prf:ref}`thm-convergence-of-distribution-functions`).

It also contains the definitions ({prf:ref}`def-convergence-in-distribution`) with their first properties
({prf:ref}`prop-convergence-in-distribution-integrals`); an example of random variables that converge in distribution but not in
probability ({prf:ref}`ex-distribution-not-probability`); a theorem on random variables whose distance converges to zero
({prf:ref}`thm-converging-together`); the case of independent random variables
({prf:ref}`prop-independent-convergence-in-distribution`); and the criterion by characteristic functions
({prf:ref}`cor-convergence-in-distribution-characteristic-functions`).

**Conventions.** Topological spaces carry the $\sigma$-algebra of their Borel sets, and a random variable with values in a
topological space $S$ is a measurable map from a probability space to $S$ ({prf:ref}`def-probability-space`). If random variables
$X,X_1,X_2,\dots$ are given without further mention of the probability spaces, then $X$ is defined on $(\Omega,\mathcal{F},P)$ and $X_n$
on $(\Omega_n,\mathcal{F}_n,P_n)$, and these spaces may be different. The space $C_b(S,\mathbb{R})$ consists of the bounded continuous
functions $S\to\mathbb{R}$. For a random variable $X$ and a function $g$ we write $g(X)$ for $g\circ X$. The weak convergence of measures
is treated on [](#sec-weak-convergence-of-measures).

(sec-cd-definitions)=
## Definitions and first properties

:::{prf:definition} Convergence in distribution and in probability
:label: def-convergence-in-distribution

Let $S$ be a topological space.

1. Let $X$ and $X_1,X_2,\dots$ be random variables with values in $S$, with the distributions $\mu$ and $\mu_1,\mu_2,\dots$. The
   sequence $(X_n)$ *converges in distribution* to $X$, written $X_n\xrightarrow{d}X$, if $\mu_n\to\mu$ weakly.
1. Let $S$ be a separable metric space with the metric $d$, and let $X$ and $X_1,X_2,\dots$ be random variables with values in $S$ on
   the same probability space. The sequence $(X_n)$ *converges in probability* to $X$ if $P(d(X_n,X)\geq\varepsilon)\to0$ for every
   $\varepsilon>0$, that is, if it converges in measure.
1. Let $S$ be a metric space with the metric $d$, let $c\in S$, and let $X_1,X_2,\dots$ be random variables with values in $S$,
   possibly on different probability spaces. The sequence $(X_n)$ *converges in probability to the constant* $c$ if
   $P_n(d(X_n,c)\geq\varepsilon)\to0$ for every $\varepsilon>0$.
:::

If $S$ is a separable metric space, then the function $d(X_n,X)$ in (2) is measurable, because the Borel sets of $S\times S$ are the
members of the product $\sigma$-algebra.

:::{prf:proposition} Convergence in distribution by integrals
:label: prop-convergence-in-distribution-integrals

Let $S$ be a topological space, and let $X$ and $X_1,X_2,\dots$ be random variables with values in $S$.

1. We have $X_n\xrightarrow{d}X$ if and only if $\int f(X_n)\,dP_n\to\int f(X)\,dP$ for every $f\in C_b(S,\mathbb{R})$. In this case
   the same holds for all bounded continuous functions $f\colon S\to\mathbb{C}$.
1. If $X_n$ and $Y_n$ have the same distribution for every $n$, if $X$ and $Y$ have the same distribution, and if
   $X_n\xrightarrow{d}X$, then $Y_n\xrightarrow{d}Y$. For instance, let $X_n=Y_n$ almost surely and $X=Y$ almost surely.
1. Let $S$ be perfectly normal, for example metrizable. If $X_n\xrightarrow{d}X$ and $X_n\xrightarrow{d}Y$, then $X$ and $Y$ have the
   same distribution.
:::

:::{prf:proof}
(1) If $\mu$ is the distribution of $X$, then $\int f\,d\mu=\int f(X)\,dP$ by the formula for integrals with respect to image measures. So
the claim follows from {prf:ref}`prop-weak-topology-on-measures`(1).

(2) The definition depends only on the distributions, and random variables that are equal almost surely have the same distribution.

(3) Weak limits are unique by {prf:ref}`thm-weak-limits-unique`.
:::

By the portmanteau theorem ({prf:ref}`thm-portmanteau`), for a metrizable space $S$ we have $X_n\xrightarrow{d}X$ if and only if
$P_n(X_n\in A)\to P(X\in A)$ for every Borel set $A\subseteq S$ with $P(X\in\partial A)=0$.

:::{prf:theorem} Continuous mapping theorem
:label: thm-continuous-mapping-theorem

Let $S$ and $T$ be topological spaces, let $X$ and $X_1,X_2,\dots$ be random variables with values in $S$ and $X_n\xrightarrow{d}X$, and
let $g\colon S\to T$ be a map.

1. If $g$ is continuous, then $g(X_n)\xrightarrow{d}g(X)$.
1. Let $S$ and $T$ be metrizable, let $g$ be Borel measurable, and let $D$ be the set of the points of $S$ at which $g$ is not
   continuous. If $P(X\in D)=0$, then $g(X_n)\xrightarrow{d}g(X)$.
:::

:::{prf:proof}
The distribution of $g(X)$ is the image under $g$ of the distribution of $X$. So (1) is {prf:ref}`prop-images-weak-topology`(1),
and (2) is {prf:ref}`thm-mapping-weak-convergence`.
:::

(sec-cd-probability)=
## Convergence in probability

:::{prf:theorem} Convergence in probability and in distribution
:label: thm-convergence-probability-distribution

Let $S$ be a metric space, and let $X_1,X_2,\dots$ be random variables with values in $S$.

1. Let $S$ be separable, and let $X$ and all the $X_n$ be defined on the same probability space. If $X_n\to X$ almost surely, then
   $X_n\to X$ in probability.
1. Let $S$ be separable, and let $X$ and all the $X_n$ be defined on the same probability space. If $X_n\to X$ in probability, then
   $X_n\xrightarrow{d}X$.
1. Let $c\in S$. The sequence $(X_n)$ converges in probability to the constant $c$ if and only if it converges in distribution to the
   constant random variable $c$.
:::

:::{prf:proof}
(1) Measurable maps into a separable metric space are strongly measurable ({prf:ref}`thm-strongly-measurable-separable-range`). So this
is {prf:ref}`thm-subsequences-in-measure`(1).

(2) Let $f\in C_b(S,\mathbb{R})$. Suppose that $\int f(X_n)\,dP$ does not converge to $\int f(X)\,dP$. Then there are $\varepsilon>0$ and
a subsequence along which the distance of the two numbers is at least $\varepsilon$. By {prf:ref}`thm-subsequences-in-measure`(2) a
further subsequence converges to $X$ almost surely. Along it $f(X_n)\to f(X)$ almost surely, and the integrals converge by the dominated
convergence theorem, a contradiction. Now {prf:ref}`prop-convergence-in-distribution-integrals`(1) applies.

(3) Suppose that $X_n$ converges in distribution to $c$, and let $\varepsilon>0$. The set $F=\{x\in S:d(x,c)\geq\varepsilon\}$ is closed
and does not contain $c$. So $\limsup_nP_n(X_n\in F)\leq\delta_c(F)=0$ by {prf:ref}`thm-portmanteau`. Conversely, suppose that $X_n$
converges in probability to $c$, and let $f\in C_b(S,\mathbb{R})$ with $|f|\leq M$. For $\eta>0$ there is $\varepsilon>0$ with
$|f(x)-f(c)|\leq\eta$ for all $x$ with $d(x,c)<\varepsilon$. So

$$
\Big|\int f(X_n)\,dP_n-f(c)\Big|\leq\eta+2M\,P_n(d(X_n,c)\geq\varepsilon),
$$

and the upper limit of the left-hand side is at most $\eta$, for every $\eta>0$.
:::

:::{prf:example} Convergence in distribution without convergence in probability
:label: ex-distribution-not-probability

Let $P(X=1)=P(X=-1)=\frac12$, and let $X_n=-X$ for every $n$. Then $X_n$ and $X$ have the same distribution, so $X_n\xrightarrow{d}X$. But
$|X_n-X|=2$ everywhere, and $(X_n)$ does not converge to $X$ in probability. Let moreover $Y_n=X$ for every $n$. Then
$X_n\xrightarrow{d}X$ and $Y_n\xrightarrow{d}X$, but $X_n+Y_n=0$, and the constant $0$ does not have the distribution of $X+X$. So
convergence in distribution of two sequences does not imply that of their sums to the sum of the limits.
:::

:::{prf:theorem} Random variables whose distance converges to zero
:label: thm-converging-together

Let $S$ be a separable metric space with the metric $d$. Let $X$ and $X_1,X_2,\dots$ and $Y_1,Y_2,\dots$ be random variables with values
in $S$, where $X_n$ and $Y_n$ are defined on the same probability space $(\Omega_n,\mathcal{F}_n,P_n)$ for every $n$. If
$X_n\xrightarrow{d}X$ and $P_n(d(X_n,Y_n)\geq\varepsilon)\to0$ for every $\varepsilon>0$, then $Y_n\xrightarrow{d}X$.
:::

:::{prf:proof}
Let $f\colon S\to\mathbb{R}$ be a function with $|f|\leq M$ and $|f(x)-f(y)|\leq L\,d(x,y)$ for all $x,y\in S$. For every $\varepsilon>0$

$$
\Big|\int f(Y_n)\,dP_n-\int f(X_n)\,dP_n\Big|\leq L\varepsilon+2M\,P_n(d(X_n,Y_n)\geq\varepsilon).
$$

The upper limit of the left-hand side is at most $L\varepsilon$, for every $\varepsilon>0$, so it is $0$. Therefore
$\int f(Y_n)\,dP_n\to\int f(X)\,dP$. By condition (e) of {prf:ref}`thm-portmanteau` this implies the claim.
:::

:::{prf:theorem} Slutsky's theorem
:label: thm-slutsky

Let $S$ and $T$ be separable metric spaces, and let $c\in T$. Let $X$ and $X_1,X_2,\dots$ be random variables with values in $S$, and let
$Y_1,Y_2,\dots$ be random variables with values in $T$, where $X_n$ and $Y_n$ are defined on the same probability space for every $n$.
Suppose that $X_n\xrightarrow{d}X$, and that $(Y_n)$ converges in probability to the constant $c$.

1. We have $(X_n,Y_n)\xrightarrow{d}(X,c)$ for random variables with values in $S\times T$.
1. If $g$ is a continuous map from $S\times T$ to a topological space, then $g(X_n,Y_n)\xrightarrow{d}g(X,c)$.
1. If $S=T=\mathbb{R}$, then $X_n+Y_n\xrightarrow{d}X+c$ and $X_nY_n\xrightarrow{d}cX$. If moreover $c\neq0$, then
   $X_n/Y_n\xrightarrow{d}X/c$, where $X_n/Y_n$ is replaced by $0$ at the points with $Y_n=0$.
:::

:::{prf:proof}
(1) The Borel sets of $S\times T$ are the members of the product $\sigma$-algebra, because separable metric spaces are second countable.
So $(X_n,Y_n)$ is a random variable. The map $x\mapsto(x,c)$ from $S$ to $S\times T$ is continuous, so $(X_n,c)\xrightarrow{d}(X,c)$ by
{prf:ref}`thm-continuous-mapping-theorem`(1). We give $S\times T$ the maximum of the two metrics. Then the distance of $(X_n,Y_n)$ from
$(X_n,c)$ is the distance of $Y_n$ from $c$, and {prf:ref}`thm-converging-together` gives the claim.

(2) This follows from (1) and {prf:ref}`thm-continuous-mapping-theorem`(1).

(3) The first two claims are cases of (2). For the last one let $g(x,y)=x/y$ for $y\neq0$ and $g(x,0)=0$. This function is Borel
measurable, and it is continuous at every point $(x,y)$ with $y\neq0$. So {prf:ref}`thm-continuous-mapping-theorem`(2) applies.
:::

:::{prf:proposition} Pairs of independent random variables
:label: prop-independent-convergence-in-distribution

Let $S$ and $T$ be separable metric spaces, let $X_n\xrightarrow{d}X$ for random variables with values in $S$, and let
$Y_n\xrightarrow{d}Y$ for random variables with values in $T$. Suppose that $X_n$ and $Y_n$ are defined on the same probability space and
independent for every $n$, and that $X$ and $Y$ are defined on the same probability space and independent. Then
$(X_n,Y_n)\xrightarrow{d}(X,Y)$. In particular, if $S=T=\mathbb{R}^d$, then $X_n+Y_n\xrightarrow{d}X+Y$.
:::

:::{prf:proof}
Random variables $X$ and $Y$ are independent if and only if the distribution of $(X,Y)$ is the product of the distributions of $X$ and
$Y$. So the first claim is {prf:ref}`thm-products-weak-convergence`, and the second one follows from
{prf:ref}`thm-continuous-mapping-theorem`(1).
:::

(sec-cd-criteria)=
## Distribution functions and characteristic functions

:::{prf:theorem} Convergence of distribution functions
:label: thm-convergence-of-distribution-functions

Let $X$ and $X_1,X_2,\dots$ be real random variables with the distribution functions $F$ and $F_1,F_2,\dots$. The following are
equivalent:

- (a) $X_n\xrightarrow{d}X$;
- (b) $F_n(x)\to F(x)$ for every $x\in\mathbb{R}$ at which $F$ is continuous;
- (c) there is a dense set $D\subseteq\mathbb{R}$ with $F_n(x)\to F(x)$ for every $x\in D$.
:::

:::{prf:proof}
Assume (a), and let $F$ be continuous at $x$. By continuity from above $P(X=x)=F(x)-\lim_{y\uparrow x}F(y)=0$. The frontier of
$(-\infty,x]$ is $\{x\}$, so {prf:ref}`thm-portmanteau`(d) gives (b).

Assume (b). For every $k\geq1$ there are at most $k$ points $x$ with $P(X=x)\geq1/k$. So $F$ is continuous outside a countable set, and
the complement of a countable set is dense. This gives (c).

Assume (c). The empty set and the intervals $(a,b]$ with $a,b\in D$ and $a<b$ form a $\pi$-system $\mathcal{S}$, and
$P_n(X_n\in(a,b])=F_n(b)-F_n(a)\to F(b)-F(a)=P(X\in(a,b])$. If $U\subseteq\mathbb{R}$ is open and $x\in U$, there are $a,b\in D$ with
$a<x<b$ and $(a,b]\subseteq U$, and $x$ belongs to the interior of $(a,b]$. So (a) follows from
{prf:ref}`thm-pi-system-weak-convergence`.
:::

The points at which $F$ is not continuous have to be excepted. For the constant random variables $X_n=\frac1n$ and $X=0$ we have
$X_n\xrightarrow{d}X$, but $F_n(0)=0$ for every $n$, while $F(0)=1$.

:::{prf:example} The maximum of uniformly distributed variables
:label: ex-maximum-uniform-variables

Let $U_1,U_2,\dots$ be independent random variables with the uniform distribution on $[0,1]$, and let $M_n=\max(U_1,\dots,U_n)$. For
$x\geq0$ and $n>x$

$$
P(n(1-M_n)<x)=1-P\big(U_1\leq1-\tfrac xn\big)\cdots P\big(U_n\leq1-\tfrac xn\big)=1-\big(1-\tfrac xn\big)^n.
$$

The distribution of $M_n$ has no point of positive measure, so $P(n(1-M_n)\leq x)$ has the same value, and it converges to $1-e^{-x}$. For
$x<0$ the probability is $0$. By {prf:ref}`thm-convergence-of-distribution-functions` the random variables $n(1-M_n)$ converge in
distribution to a random variable with the exponential distribution, which has the distribution function $1-e^{-x}$ for $x\geq0$, and $0$
for $x<0$.
:::

:::{prf:corollary} Criterion by characteristic functions
:label: cor-convergence-in-distribution-characteristic-functions

Let $X$ and $X_1,X_2,\dots$ be random variables with values in $\mathbb{R}^d$. The following are equivalent:

- (a) $X_n\xrightarrow{d}X$;
- (b) $\varphi_{X_n}(t)\to\varphi_X(t)$ for every $t\in\mathbb{R}^d$;
- (c) $X_n\cdot t\xrightarrow{d}X\cdot t$ for every $t\in\mathbb{R}^d$.
:::

:::{prf:proof}
The equivalence of (a) and (b) is {prf:ref}`thm-levy-continuity`(3) for the distributions, and that of (a) and (c) is
{prf:ref}`cor-cramer-wold`.
:::

% history

Lévy's note of 1922 defines the convergence of probability laws on the line as convergence of the distribution functions at all points,
except perhaps at those where the limit is not continuous, and characterises it by characteristic functions (p. 855 of {cite}`Levy1922`). Weak
convergence of measures on general spaces is the subject of [](#sec-weak-convergence-of-measures). Kallenberg reports that the
continuous mapping theorem was obtained for a single function by Mann and Wald in 1943, in a paper that we have not read for this page,
and in general by Prokhorov in 1956 and by Rubin (p. 857 of {cite}`Kallenberg2021`).

Slutsky studied in 1925 sequences of random variables that converge in probability to constants, which he calls their stochastic limits.
He proved that if finitely many sequences have the stochastic limits $c_1,\dots,c_n$, and if the function $F$ is continuous near
$(c_1,\dots,c_n)$, then the values of $F$ have the stochastic limit $F(c_1,\dots,c_n)$ (Satz 18, p. 76 of {cite}`Slutsky1925`). The statement
of {prf:ref}`thm-slutsky`, in which one of the sequences converges only in distribution, goes by his name, but he does not state it in
that paper.

The text follows the books of Billingsley {cite:p}`Billingsley1995,Billingsley1999` and Mathlib, where convergence in distribution is defined
for random variables on different probability spaces, as here. {prf:ref}`thm-convergence-of-distribution-functions`, which Cohn proves
with the portmanteau theorem (Proposition 10.3.3, p. 330 of {cite}`Cohn2013`), is not in Mathlib at the commit used here.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory`: the files
`Function/ConvergenceInDistribution.lean` and `Measure/LevyConvergence.lean` (by Rémy Degenne); and to the file
`Mathlib/Probability/CramerWold.lean` (by Ivo Malinowski).
