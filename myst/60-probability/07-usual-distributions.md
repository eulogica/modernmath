(sec-usual-distributions)=
# The usual probability distributions

A few families of probability measures on the real line occur again and again: they describe the number of successes in a series of
independent trials, the waiting time for an event, or a point that is chosen at random in an interval. For example, the number of heads in
$n$ tosses of a coin has a binomial distribution. If $n$ is large and heads is rare, then this distribution is close to a Poisson
distribution, which has only one parameter.

This page contains, as its main results, the theorem that a sum of independent trials has a binomial distribution
({prf:ref}`thm-binomial-distribution`), the Poisson limit theorem ({prf:ref}`thm-poisson-limit-theorem`), and the characterisation
of the exponential distributions as the distributions without memory ({prf:ref}`thm-exponential-distributions-without-memory`).

It also contains probability mass functions ({prf:ref}`def-probability-mass-function` and
{prf:ref}`prop-probability-mass-functions`); the waiting time for the first success
({prf:ref}`prop-waiting-time-first-success`); the moments and sums of variables with a Poisson distribution
({prf:ref}`thm-sums-of-poisson-variables`) and with a gamma distribution ({prf:ref}`thm-rules-for-gamma-distributions`); uniform
distributions ({prf:ref}`def-uniform-distribution`); and the beta, Pareto, and Cauchy distributions
({prf:ref}`def-beta-pareto-cauchy-distributions` and {prf:ref}`prop-cauchy-distributions`). The normal distributions are
treated on [](#sec-gaussian-measures).

**Conventions.** On this page $(\Omega,\mathcal{F},P)$ is a probability space, and all random variables are defined on it, if
nothing else is said. We put $0^0=1$. A distribution on $\mathbb{N}=\{0,1,2,\dots\}$ is also regarded as a distribution on $\mathbb{R}$.

(sec-usd-discrete)=
## Discrete distributions

:::{prf:definition} Probability mass function
:label: def-probability-mass-function

Let $X$ be a set. A *probability mass function* on $X$ is a function $p\colon X\to[0,1]$ with $\sum_{x\in X}p(x)=1$. Its
*distribution* is the measure $\mu_p$ on the $\sigma$-algebra of all subsets of $X$ with

$$
\mu_p(A)=\sum_{x\in A}p(x)\qquad(A\subseteq X) .
$$
:::

:::{prf:proposition} Distributions of probability mass functions
:label: prop-probability-mass-functions

Let $X$ be a set.

1. If $p$ is a probability mass function on $X$, then $p(x)\neq0$ for only countably many $x$, and $\mu_p$ is a probability measure
   with $\mu_p(\{x\})=p(x)$ for all $x\in X$.
1. Let $X$ be countable. Then $p\mapsto\mu_p$ is a bijection from the probability mass functions on $X$ to the probability measures on
   the $\sigma$-algebra of all subsets of $X$.
1. Let $p$ be a probability mass function on $X$, and let $f\colon X\to\mathbb{C}$ be a function. Then $f$ is integrable with respect
   to $\mu_p$ if and only if $\sum_xp(x)|f(x)|<\infty$, and in this case $\int f\,d\mu_p=\sum_xp(x)f(x)$.
:::

:::{prf:proof}
(1) For every integer $n\geq1$ there are at most $n$ points with $p(x)\geq\frac1n$. So the set $\{p\neq0\}$ is countable. A sum of
nonnegative numbers can be formed in blocks, so $\mu_p$ is $\sigma$-additive, and $\mu_p(X)=1$. (2) If $\mu$ is a probability measure on
all subsets of $X$, then $p(x)=\mu(\{x\})$ is a probability mass function with $\mu=\mu_p$, because $X$ is countable. It is the only one
by (1). (3) We have $\mu_p=\sum_xp(x)\,\delta_x$, where the sum has only countably many summands that are not $0$, and
{prf:ref}`prop-sums-of-measures` applies.
:::

:::{prf:definition} Binomial, geometric, and Poisson distributions
:label: def-binomial-geometric-poisson

These distributions on $\mathbb{N}$ are given by their probability mass functions.

1. The *binomial distribution* with the parameters $n\in\mathbb{N}$ and $p\in[0,1]$ has the values $\binom nkp^k(1-p)^{n-k}$ for
   $k\leq n$ and $0$ for $k>n$. For $n=1$ it is the *Bernoulli distribution* with the parameter $p$, with the values $1-p$ at $0$ and
   $p$ at $1$.
1. The *geometric distribution* with the parameter $p\in(0,1]$ has the values $(1-p)^kp$ for $k\in\mathbb{N}$.
1. The *Poisson distribution* with the parameter $\lambda\in[0,\infty)$ has the values $e^{-\lambda}\frac{\lambda^k}{k!}$ for
   $k\in\mathbb{N}$.
:::

The sum of the values is $1$ in each case, by the binomial theorem, the geometric series, and the exponential series. For $\lambda=0$ the
Poisson distribution is the point mass at $0$.

:::{prf:theorem} Number of successes in independent trials
:label: thm-binomial-distribution

Let $X_1,\dots,X_n$ be independent random variables that have the Bernoulli distribution with the parameter $p\in[0,1]$. Then
$S=X_1+\dots+X_n$ has the binomial distribution with the parameters $n$ and $p$. Moreover, $\mathbb{E}(S)=np$ and
$\operatorname{Var}(S)=np(1-p)$.
:::

:::{prf:proof}
Let $k\leq n$. For a set $K\subseteq\{1,\dots,n\}$ with $k$ elements, the probability that $X_i=1$ holds exactly for the $i\in K$ is
$p^k(1-p)^{n-k}$ by independence. The event $S=k$ is the disjoint union of these events, and there are $\binom nk$ sets $K$. Since
$X_i^2=X_i$, we have $\mathbb{E}(X_i)=p$ and $\operatorname{Var}(X_i)=p-p^2$, and the variances add up by
{prf:ref}`thm-variance-of-sums`.
:::

:::{prf:proposition} Waiting time for the first success
:label: prop-waiting-time-first-success

Let $X_1,X_2,\dots$ be independent random variables that have the Bernoulli distribution with the parameter $p\in(0,1]$. Let $T$ be the
number of zeros before the first $1$ in the sequence $X_1,X_2,\dots$, with $T=\infty$ if all $X_i$ are $0$. Then $T<\infty$ almost surely,
$T$ has the geometric distribution with the parameter $p$, and $\mathbb{E}(T)=\frac{1-p}p$.
:::

:::{prf:proof}
The event $T\geq n$ means that $X_1=\dots=X_n=0$, so $P(T\geq n)=(1-p)^n$. This converges to $0$ for $n\to\infty$. The event $T=n$ means
that $X_1=\dots=X_n=0$ and $X_{n+1}=1$, so $P(T=n)=(1-p)^np$. Finally $T=\sum_{n\geq1}1_{\{T\geq n\}}$, so
$\mathbb{E}(T)=\sum_{n\geq1}(1-p)^n=\frac{1-p}p$.
:::

:::{prf:theorem} Moments and sums of Poisson variables
:label: thm-sums-of-poisson-variables

Let $X$ be a random variable that has the Poisson distribution with the parameter $\lambda$.

1. We have $\mathbb{E}(e^{zX})=e^{\lambda(e^z-1)}$ for every complex number $z$. In particular, the characteristic function of $X$ is
   $t\mapsto e^{\lambda(e^{it}-1)}$.
1. $\mathbb{E}(X)=\operatorname{Var}(X)=\lambda$.
1. If $Y$ is independent of $X$ and has the Poisson distribution with the parameter $\kappa$, then $X+Y$ has the Poisson distribution
   with the parameter $\lambda+\kappa$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-probability-mass-functions`(3) the expectation is
$e^{-\lambda}\sum_k\frac{(\lambda e^z)^k}{k!}=e^{-\lambda}e^{\lambda e^z}$. (2) The cumulant generating function is
$K_X(t)=\lambda(e^t-1)$, and $K_X'(0)=K_X''(0)=\lambda$. So {prf:ref}`prop-cumulants-and-tilted-measures` gives the claim. (3) The
characteristic function of $X+Y$ is the product $e^{\lambda(e^{it}-1)}e^{\kappa(e^{it}-1)}$, and
{prf:ref}`thm-uniqueness-characteristic-functions` applies.
:::

:::{prf:theorem} Poisson limit theorem
:label: thm-poisson-limit-theorem

Let $p_1,p_2,\dots$ be numbers in $[0,1]$ such that $np_n$ converges to a number $\lambda\in[0,\infty)$. Then

$$
\lim_{n\to\infty}\binom nkp_n^k(1-p_n)^{n-k}=e^{-\lambda}\frac{\lambda^k}{k!}\qquad(k\in\mathbb{N}) .
$$

So random variables $X_n$ that have the binomial distributions with the parameters $n$ and $p_n$ converge in distribution to a random
variable that has the Poisson distribution with the parameter $\lambda$.
:::

:::{prf:proof}
We have

$$
\binom nkp_n^k(1-p_n)^{n-k}=\frac{(np_n)^k}{k!}\cdot\prod_{j=0}^{k-1}\Big(1-\frac jn\Big)\cdot(1-p_n)^{-k}\cdot(1-p_n)^n
$$

as soon as $p_n<1$. The first factor converges to $\frac{\lambda^k}{k!}$. The second and the third one converge to $1$, since $p_n\to0$.
Since $\log(1-x)=-x+O(x^2)$ for $x\to0$, we have $n\log(1-p_n)=-np_n+O(np_n^2)\to-\lambda$, so the last factor converges to
$e^{-\lambda}$. For a real number $x$ the probability $P(X_n\leq x)$ is the sum of the values for the finitely many $k\leq x$. So the
distribution functions converge at every point, and {prf:ref}`thm-convergence-of-distribution-functions` applies.
:::

(sec-usd-uniform)=
## Uniform and exponential distributions

:::{prf:definition} Uniform distribution on a set
:label: def-uniform-distribution

Let $(E,\mathcal{E},\mu)$ be a measure space, and let $S\in\mathcal{E}$ be a set with $0<\mu(S)<\infty$. A measurable map
$X\colon\Omega\to E$ is *uniformly distributed* on $S$ if

$$
P(X\in A)=\frac{\mu(A\cap S)}{\mu(S)}\qquad(A\in\mathcal{E}) .
$$

For a subset of $\mathbb{R}^d$ the measure $\mu$ is Lebesgue measure, and for a finite set it is the counting measure, if nothing else is
said.
:::

:::{prf:example} Uniform distributions on finite sets and on intervals
:label: ex-uniform-distributions

1. If $X$ is uniformly distributed on the set $\{1,\dots,6\}$, then every number has the probability $\frac16$. This is the model of a
   fair die, with $\mathbb{E}(X)=\frac72$ and $\operatorname{Var}(X)=\frac{35}{12}$.
1. If $X$ is uniformly distributed on the interval $[a,b]$ with $a<b$, then $\mathbb{E}(X)=\frac{a+b}2$ and
   $\operatorname{Var}(X)=\frac{(b-a)^2}{12}$.
:::

:::{prf:proof}
(1) We have $\mathbb{E}(X)=\frac{21}6$ and $\mathbb{E}(X^2)=\frac{91}6$, and $\frac{91}6-\frac{49}4=\frac{35}{12}$. (2) By
{prf:ref}`prop-rules-for-variance` it is enough to consider $a=0$ and $b=1$, where $\mathbb{E}(X)=\frac12$,
$\mathbb{E}(X^2)=\frac13$, and $\frac13-\frac14=\frac1{12}$.
:::

:::{prf:definition} Gamma and exponential distributions
:label: def-gamma-exponential-distributions

Let $a>0$ and $r>0$. The *gamma distribution* with the shape parameter $a$ and the rate $r$ is the probability measure on
$\mathbb{R}$ with the density

$$
x\mapsto\frac{r^a}{\Gamma(a)}\,x^{a-1}e^{-rx}\quad(x>0),\qquad x\mapsto0\quad(x\leq0)
$$

with respect to Lebesgue measure. For $a=1$ it is the *exponential distribution* with the rate $r$, with the density $re^{-rx}$ for
$x>0$.
:::

The substitution $y=rx$ shows that the integral of the density is $1$.

:::{prf:theorem} Rules for gamma distributions
:label: thm-rules-for-gamma-distributions

Let $X$ be a random variable that has the gamma distribution with the shape parameter $a$ and the rate $r$.

1. The variable $e^{tX}$ is integrable if and only if $t<r$, and $\mathbb{E}(e^{tX})=\big(\frac r{r-t}\big)^a$ for $t<r$.
1. $\mathbb{E}(X)=\frac ar$ and $\operatorname{Var}(X)=\frac a{r^2}$.
1. If $Y$ is independent of $X$ and has the gamma distribution with the shape parameter $b$ and the same rate $r$, then $X+Y$ has the
   gamma distribution with the shape parameter $a+b$ and the rate $r$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-integration-with-density` the expectation is $\frac{r^a}{\Gamma(a)}\int_0^\infty x^{a-1}e^{-(r-t)x}\,dx$. For
$t<r$ the substitution $y=(r-t)x$ gives $\frac{r^a}{(r-t)^a}$, and for $t\geq r$ the integral is infinite. (2) We have
$K_X(t)=a\log r-a\log(r-t)$, so $K_X'(0)=\frac ar$ and $K_X''(0)=\frac a{r^2}$, and {prf:ref}`prop-cumulants-and-tilted-measures`
gives the claim. (3) By {prf:ref}`prop-rules-for-moment-generating-functions`(4) the moment generating function of $X+Y$ on
$(-\infty,r)$ is $\big(\frac r{r-t}\big)^{a+b}$. {prf:ref}`thm-uniqueness-moment-generating-functions` gives the claim.
:::

So the sum of $n$ independent variables that have the exponential distribution with the rate $r$ has the gamma distribution with the shape
parameter $n$ and the rate $r$.

:::{prf:theorem} Distributions without memory
:label: thm-exponential-distributions-without-memory

1. Let $X$ have the exponential distribution with the rate $r$. Then $P(X>t)=e^{-rt}$ for all $t\geq0$, and so
   $P(X>s+t\mid X>s)=P(X>t)$ for all $s,t\geq0$.
1. Conversely, let $X$ be a real random variable with $P(X>0)=1$ and $P(X>s+t)=P(X>s)\,P(X>t)$ for all $s,t\geq0$. Then $X$ has the
   exponential distribution with a rate $r>0$.
:::

:::{prf:proof}
(1) The first formula follows by integration of the density, and the second one from $e^{-r(s+t)}=e^{-rs}e^{-rt}$. (2) Let $G(t)=P(X>t)$
for $t\geq0$. This function is decreasing and continuous from the right, $G(0)=1$, $G(t)\to0$ for $t\to\infty$, and $G(s+t)=G(s)G(t)$. So
$G(\frac mn)=G(\frac1n)^m$ and $G(1)=G(\frac1n)^n$ for all integers $m\geq0$ and $n\geq1$. If $G(1)$ were $0$, then $G(\frac1n)=0$ for all
$n$, and $G$ would not be continuous from the right at $0$. If $G(1)$ were $1$, then $G(m)=1$ for all $m$, which contradicts $G(t)\to0$.
So $G(1)=e^{-r}$ with a number $r>0$, and $G(q)=e^{-rq}$ for all rational numbers $q\geq0$. Since $G$ is decreasing, this holds for all
real $q\geq0$. So $X$ has the distribution function of the exponential distribution, and the claim follows from
{prf:ref}`prop-distribution-functions`.
:::

(sec-usd-beta)=
## Beta, Pareto, and Cauchy distributions

:::{prf:definition} Beta, Pareto, and Cauchy distributions
:label: def-beta-pareto-cauchy-distributions

The following functions, which are $0$ outside the given intervals, are the densities of probability measures on $\mathbb{R}$ with respect
to Lebesgue measure.

1. The *beta distribution* with the parameters $a,b>0$ has the density $\frac1{B(a,b)}\,x^{a-1}(1-x)^{b-1}$ for $0<x<1$, where $B$
   is the beta function.
1. The *Pareto distribution* with the scale $s>0$ and the exponent $r>0$ has the density $r\,s^r\,x^{-(r+1)}$ for $x\geq s$.
1. The *Cauchy distribution* with the centre $m\in\mathbb{R}$ and the scale $c>0$ has the density $\frac c{\pi((x-m)^2+c^2)}$ for
   $x\in\mathbb{R}$.
:::

The integral of the first density is $1$ by the definition of the beta function. The second one has the primitive $-s^rx^{-r}$, and the
third one has the primitive $\frac1\pi\arctan\frac{x-m}c$.

:::{prf:example} Images of uniform and exponential variables
:label: ex-images-of-uniform-variables

Let $U$ be uniformly distributed on $(0,1)$.

1. For $r>0$ the variable $-\frac1r\log U$ has the exponential distribution with the rate $r$.
1. If $Y$ has the exponential distribution with the rate $r$ and $s>0$, then $se^Y$ has the Pareto distribution with the scale $s$ and
   the exponent $r$. So $sU^{-1/r}$ has this distribution as well.
1. The variable $m+c\tan\big(\pi(U-\frac12)\big)$ has the Cauchy distribution with the centre $m$ and the scale $c$.
1. If $U_1,\dots,U_n$ are independent and uniformly distributed on $(0,1)$, then $\max(U_1,\dots,U_n)$ has the beta distribution with
   the parameters $n$ and $1$.
:::

:::{prf:proof}
By {prf:ref}`prop-distribution-functions` it is enough to compute the distribution functions. (1) For $t\geq0$ we have
$P(-\frac1r\log U>t)=P(U<e^{-rt})=e^{-rt}$. (2) For $x\geq s$ we have $P(se^Y>x)=P(Y>\log\frac xs)=\big(\frac sx\big)^r$. (3) We have
$P\big(m+c\tan(\pi(U-\frac12))\leq x\big)=P\big(U\leq\frac12+\frac1\pi\arctan\frac{x-m}c\big)$, which is the number
$\frac12+\frac1\pi\arctan\frac{x-m}c$. (4) For $0<x<1$ we have $P(\max U_i\leq x)=x^n$, which is the integral of $nt^{n-1}$ over $(0,x)$,
and $B(n,1)=\frac1n$.
:::

:::{prf:proposition} Properties of Cauchy distributions
:label: prop-cauchy-distributions

Let $X$ be a random variable that has the Cauchy distribution with the centre $m$ and the scale $c$.

1. The variable $X$ is not integrable, so it has no expectation.
1. The characteristic function of $X$ is $t\mapsto e^{imt-c|t|}$.
1. If $Y$ is independent of $X$ and has the Cauchy distribution with the centre $m'$ and the scale $c'$, then $X+Y$ has the Cauchy
   distribution with the centre $m+m'$ and the scale $c+c'$.
1. If $X_1,\dots,X_n$ are independent and have the same distribution as $X$, then their mean $\frac1n(X_1+\dots+X_n)$ has this
   distribution as well.
:::

:::{prf:proof}
Since $X=m+cZ$, where $Z$ has the Cauchy distribution with the centre $0$ and the scale $1$, it is enough for (1) and (2) to consider
$m=0$ and $c=1$. (1) The integral of $\frac{x}{\pi(1+x^2)}$ over $(0,\infty)$ is infinite. (2) For real $x$ we have

$$
\int_{-\infty}^\infty e^{-itx}e^{-|t|}\,dt=\frac1{1+ix}+\frac1{1-ix}=\frac2{1+x^2} .
$$

The function $t\mapsto e^{-|t|}$ is integrable, and so is this transform. So $e^{-|t|}=\frac1{2\pi}\int e^{itx}\frac2{1+x^2}\,dx$ for
almost every $t$ by {prf:ref}`thm-fourier-inversion`, and for every $t$, because both sides are continuous. (3) The characteristic
function of $X+Y$ is $e^{i(m+m')t-(c+c')|t|}$, and {prf:ref}`thm-uniqueness-characteristic-functions` applies. (4) The characteristic
function of the mean at $t$ is the $n$th power of $e^{imt/n-c|t|/n}$.
:::

So the mean of independent variables with a Cauchy distribution does not approach a number, however many of them there are. The law of
large numbers needs an assumption on the expectation.

% history

The Poisson distribution was derived by Poisson as the limit of binomial probabilities, and de Moivre had already used a certain Poisson
approximation of binomial probabilities; so Last and Penrose report, who also name the “law of small numbers” of von Bortkiewicz as an
early application (Appendix C, note 1 of {cite}`LastPenrose2018`). We have not read the works of these three authors for this page. Billingsley
proves the limit theorem for sums of independent trials with unequal probabilities, by a construction that puts all variables on one
probability space (Theorem 23.2, p. 302 of {cite}`Billingsley1995`). The exponential distributions appear there as the distributions of waiting
times without memory (pp. 189–190 of {cite}`Billingsley1995`), and the Cauchy distribution as an example of a distribution that is reproduced
by the mean of independent observations (Problem 20.14, p. 271 of {cite}`Billingsley1995`). This page does not trace the other distributions to
their first appearance.

The text follows Billingsley (Sections 14, 20, 21, and 23 of {cite}`Billingsley1995`), Last and Penrose (Chapter 1 of {cite}`LastPenrose2018`), and
Mathlib.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directories `Mathlib/Probability/Distributions` and
`Mathlib/Probability/ProbabilityMassFunction`. In the first one the files are `Bernoulli.lean` (by Etienne Marion and
David Ledvinka), `Binomial.lean` (by Yaël Dillies and Etienne Marion), `Geometric.lean` (by Josha Dekker and Etienne
Marion), `Poisson/Basic.lean` (by Josha Dekker, Etienne Marion, and Hanzhang Cheng), `Poisson/PoissonLimitThm.lean`
(by Yi Yuan), `Uniform.lean` (by Josha Dekker, Devon Tuma, and Kexing Ying), `Gamma.lean` (by Josha Dekker),
`Exponential.lean` (by Claus Clausen and Patrick Massot), `Beta.lean` (by Tommy Löfgren), `Pareto.lean` (by
Alvan Caleb Arulandu), and `Cauchy.lean` (by David Ledvinka). In the second one they are `Basic.lean` and
`Constructions.lean` (by Johannes Hölzl and Devon Tuma), and `Integrals.lean` (by Joachim Breitner).
