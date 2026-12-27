(sec-statistical-decisions)=
# Posterior distributions and statistical decisions

In statistics one observes data whose distribution depends on an unknown parameter, and one wants to draw conclusions on the parameter. In
the approach of Bayes the parameter is itself random, with a given distribution, the prior distribution. The posterior distribution is its
conditional distribution if the data are known. In decision theory every conclusion, for example an estimate of the parameter, has a loss
that depends on the parameter, and the quality of a method is measured by its mean loss, the risk. A method can be chosen such that the
mean of the risk with respect to a prior distribution is as small as possible, or such that the largest risk is as small as possible.

This page contains, as its main results, Bayes's formula for the density of the posterior distribution
({prf:ref}`thm-bayes-formula-for-densities`); the comparison of Bayes risks with the minimax risk
({prf:ref}`thm-bayes-risk-and-minimax-risk`); and the theorem that a decision has the smallest mean risk if it minimises the mean loss
with respect to the posterior distribution ({prf:ref}`thm-bayes-estimators-from-posteriors`).

It also contains the definition of posterior distributions ({prf:ref}`def-posterior-distribution`) with their existence
({prf:ref}`prop-existence-of-posteriors`) and the rules for them ({prf:ref}`prop-rules-for-posteriors`); the case of
repeated trials ({prf:ref}`ex-beta-prior-for-repeated-trials`); the definition of decision problems and risks
({prf:ref}`def-decision-problem`); two games of guessing ({prf:ref}`ex-guessing-without-data`); the theorem that a processing of
the data does not lower the risk ({prf:ref}`thm-risk-and-processing-of-data`); the estimation of the mean of a normal distribution
({prf:ref}`ex-estimating-a-normal-mean`); and the test of two hypotheses ({prf:ref}`ex-testing-two-hypotheses`).

**Conventions.** On this page $\Theta$, the *parameter space*, and $X$, the *sample space*, are measurable spaces, and
$P$ is a probability kernel from $\Theta$ to $X$ ({prf:ref}`def-transition-kernel`). So $P(\theta)$ is the distribution of the data
if the parameter is $\theta$; the family $(P(\theta))_{\theta\in\Theta}$ is called a *statistical model*. Moreover $\pi$ is a
probability measure on $\Theta$, the *prior distribution*. Then $\pi\otimes P$ is the joint distribution of the parameter and the
data, and $P\bullet\pi=\int P(\theta)\,d\pi(\theta)$ is the distribution of the data ({prf:ref}`def-composition-of-kernels`). The
normal distribution with the mean $m$ and the variance $v$ is $N(m,v)$.

(sec-sd-posteriors)=
## Posterior distributions

:::{prf:definition} Posterior distribution
:label: def-posterior-distribution

A *posterior distribution* for the model $P$ and the prior distribution $\pi$ is a probability kernel $P^\pi$ from $X$ to $\Theta$
with

$$
\int_BP(\theta)(A)\,d\pi(\theta)=\int_AP^\pi(x)(B)\,d(P\bullet\pi)(x)
$$

for all measurable sets $A\subseteq X$ and $B\subseteq\Theta$. In other words, $(P\bullet\pi)\otimes P^\pi$ is the image of $\pi\otimes P$
under the map $(\theta,x)\mapsto(x,\theta)$.
:::

If $\theta$ and $x$ are random variables with the joint distribution $\pi\otimes P$, then the posterior distributions are the regular
conditional distributions of $\theta$ given $x$ ({prf:ref}`thm-existence-of-conditional-distributions`).

:::{prf:proposition} Existence of posterior distributions
:label: prop-existence-of-posteriors

1. If $\Theta$ is a nonempty standard Borel space, then a posterior distribution $P^\pi$ exists. Two posterior distributions are equal
   at $P\bullet\pi$-almost every $x\in X$.
1. Let $P^\pi$ be a posterior distribution, and let $\Theta$ and $X$ be countably generated. Then $P^\pi(x)\ll\pi$ for
   $P\bullet\pi$-almost every $x\in X$ if and only if $P(\theta)\ll P\bullet\pi$ for $\pi$-almost every $\theta\in\Theta$.
:::

:::{prf:proof}
(1) The posterior distributions are the disintegrations over $X$ of the image of $\pi\otimes P$ under the map
$(\theta,x)\mapsto(x,\theta)$. So the claim is {prf:ref}`thm-existence-of-disintegrations`(1).

(2) Let $\mu=P\bullet\pi$. By {prf:ref}`prop-comparison-of-products-with-kernels`(3) the first condition says that
$\mu\otimes P^\pi\ll\mu\otimes\pi$, and the second that $\pi\otimes P\ll\pi\otimes\mu$. The exchange of the coordinates maps the measures
of the second relation to those of the first.
:::

:::{prf:theorem} Bayes's formula for densities
:label: thm-bayes-formula-for-densities

Let $\nu$ be an s-finite measure on $X$, and let $p\colon\Theta\times X\to[0,\infty]$ be a measurable function such that $P(\theta)$ has
the density $p(\theta,\cdot)$ with respect to $\nu$ for every $\theta\in\Theta$. Let $m(x)=\int p(\theta,x)\,d\pi(\theta)$. Then
$P\bullet\pi$ has the density $m$ with respect to $\nu$, and $0<m(x)<\infty$ for $P\bullet\pi$-almost every $x\in X$. The kernel $P^\pi$
for which $P^\pi(x)$ has the density

$$
\theta\mapsto\frac{p(\theta,x)}{m(x)}
$$

with respect to $\pi$ if $0<m(x)<\infty$, and $P^\pi(x)=\pi$ otherwise, is a posterior distribution.
:::

:::{prf:proof}
By {prf:ref}`prop-kernels-with-density`(3) the measure $\pi\otimes P$ has the density $p$ with respect to $\pi\otimes\nu$. So its
image under the exchange of the coordinates has the density $(x,\theta)\mapsto p(\theta,x)$ with respect to $\nu\otimes\pi$. The claims
are {prf:ref}`ex-disintegrations-by-formulas`(2). Since $P\bullet\pi$ has the density $m$ and is finite, $m$ is finite $\nu$-almost
everywhere, and $\{m=0\}$ is a null set of $P\bullet\pi$.
:::

If $\Theta$ and $X$ are finite and $\nu$ is counting measure, this is the elementary form of Bayes's theorem
({prf:ref}`prop-total-probability-bayes`).

:::{prf:proposition} Rules for posterior distributions
:label: prop-rules-for-posteriors

Let $P^\pi$ be a posterior distribution for $P$ and $\pi$, and let $\mu=P\bullet\pi$.

1. $P^\pi\bullet\mu=\pi$. So the prior distribution is the mean of the posterior distributions.
1. $P$ is a posterior distribution for the model $P^\pi$ with the prior distribution $\mu$.
1. Let $Q$ be a probability kernel from $X$ to a measurable space $X'$, and let $Q^\mu$ be a posterior distribution for $Q$ and $\mu$.
   Then $P^\pi\bullet Q^\mu$ is a posterior distribution for the model $Q\bullet P$ and $\pi$.
:::

:::{prf:proof}
(1) This is the equation of {prf:ref}`def-posterior-distribution` with $A=X$. (2) By (1) this is the same equation with exchanged
roles. (3) Let $B\subseteq\Theta$ and $C\subseteq X'$ be measurable, and let $h(x)=P^\pi(x)(B)$. We have
$(Q\bullet P)\bullet\pi=Q\bullet\mu$. The definition of $Q^\mu$, extended from sets to the function $h$, gives

$$
\begin{gathered}
\int_C(P^\pi\bullet Q^\mu)(x')(B)\,d(Q\bullet\mu)(x')=\int_C\int h\,dQ^\mu(x')\,d(Q\bullet\mu)(x')\\
=\int Q(x)(C)\,h(x)\,d\mu(x).
\end{gathered}
$$

The definition of $P^\pi$, extended to the function $x\mapsto Q(x)(C)$, shows that this is
$\int_B\int Q(x)(C)\,dP(\theta)(x)\,d\pi(\theta)=\int_B(Q\bullet P)(\theta)(C)\,d\pi(\theta)$.
:::

:::{prf:example} Repeated trials with a beta prior
:label: ex-beta-prior-for-repeated-trials

Let $\Theta=[0,1]$ and $X=\{0,\dots,n\}$, and let $P(\theta)$ be the binomial distribution with the parameters $n$ and $\theta$, the
distribution of the number of successes in $n$ independent trials with the probability of success $\theta$. Let $\pi$ be the beta
distribution with the parameters $a,b>0$. Then the beta distribution with the parameters $a+k$ and $b+n-k$ is the posterior distribution
for $k$ successes. Its mean is $\frac{a+k}{a+b+n}$. For $a=b=1$ the prior distribution is the uniform distribution, and the mean is
$\frac{k+1}{n+2}$.
:::

:::{prf:proof}
By {prf:ref}`thm-bayes-formula-for-densities`, with counting measure $\nu$, the density of $P^\pi(k)$ with respect to Lebesgue measure
on $(0,1)$ is a constant multiple of $\theta^k(1-\theta)^{n-k}\theta^{a-1}(1-\theta)^{b-1}$. So it is the density of the beta distribution
with the parameters $a+k$ and $b+n-k$. The mean of the beta distribution with the parameters $a$ and $b$ is
$\frac{B(a+1,b)}{B(a,b)}=\frac{\Gamma(a+1)\Gamma(a+b)}{\Gamma(a+b+1)\Gamma(a)}=\frac a{a+b}$.
:::

(sec-sd-risk)=
## Decisions and risks

:::{prf:definition} Decision problems, Bayes risk, and minimax risk
:label: def-decision-problem

Let $Y$ be a nonempty measurable space, the space of the possible *decisions*, and let $\ell\colon\Theta\times Y\to[0,\infty]$ be a
measurable function, the *loss function*. A *decision rule* is a probability kernel $\kappa$ from $X$ to $Y$. It is
*deterministic* if $\kappa=\delta_f$ for a measurable map $f\colon X\to Y$. The *risk* of $\kappa$ at $\theta$ is

$$
r_\kappa(\theta)=\int\int\ell(\theta,y)\,d\kappa(x)(y)\,dP(\theta)(x).
$$

The *Bayes risk* for $\pi$ and the *minimax risk* are

$$
R_\pi(P)=\inf_\kappa\int r_\kappa(\theta)\,d\pi(\theta)\qquad\text{and}\qquad R_{*}(P)=\inf_\kappa\,\sup_{\theta\in\Theta}r_\kappa(\theta),
$$

where $\kappa$ ranges over all decision rules. A decision rule is a *Bayes rule* for $\pi$ if the first infimum is attained at it,
and it is *minimax* if the second one is. If the decisions are estimates of the parameter or of a function of it, then a decision
rule is also called an *estimator*.
:::

The function $r_\kappa$ is measurable by {prf:ref}`lem-integrals-against-a-kernel`.

:::{prf:theorem} Bayes risk and minimax risk
:label: thm-bayes-risk-and-minimax-risk

1. $\sup_\pi R_\pi(P)\leq R_{*}(P)$, where $\pi$ ranges over all probability measures on $\Theta$.
1. Let $\kappa$ be a decision rule, and let $(\pi_n)$ be a sequence of prior distributions with
   $\sup_\theta r_\kappa(\theta)\leq\sup_nR_{\pi_n}(P)$. Then $\kappa$ is minimax, and $R_{*}(P)=\sup_nR_{\pi_n}(P)$. In particular, a
   Bayes rule whose risk is the same at all points of $\Theta$ is minimax.
:::

:::{prf:proof}
(1) For every decision rule $\kappa$ we have $R_\pi(P)\leq\int r_\kappa\,d\pi\leq\sup_\theta r_\kappa(\theta)$, because $\pi$ is a
probability measure. (2) By (1) $R_{*}(P)\leq\sup_\theta r_\kappa(\theta)\leq\sup_nR_{\pi_n}(P)\leq R_{*}(P)$. If $\kappa$ is a Bayes rule
for $\pi$ with the constant risk $c$, then $R_\pi(P)=\int r_\kappa\,d\pi=c$, and the condition holds for the constant sequence
$\pi_n=\pi$.
:::

:::{prf:example} Guessing without data
:label: ex-guessing-without-data

Let $X$ be a space with one point, so that a decision rule is a probability measure $\kappa$ on $Y$.

1. Let $\Theta=Y=\{0,1\}$, and let the loss be $0$ for a correct guess and $1$ for a wrong guess. Then $R_{*}(P)=\frac12$, and the only
   minimax decision rule is $\kappa(\{0\})=\kappa(\{1\})=\frac12$. So no deterministic decision rule is minimax.
1. Let $\Theta=Y=\mathbb{N}$, and let $\ell(\theta,y)=1$ if $y<\theta$ and $\ell(\theta,y)=0$ if $y\geq\theta$. Then $R_\pi(P)=0$ for
   every prior distribution $\pi$, but $R_{*}(P)=1$.
:::

:::{prf:proof}
(1) The risk is $\kappa(\{1\})$ at $0$ and $\kappa(\{0\})$ at $1$. The larger one of these two numbers with the sum $1$ is at least
$\frac12$, with equality only if both are $\frac12$. (2) For the decision rule $\delta_y$ the mean risk is $\pi(\{\theta:\theta>y\})$, and
this tends to $0$ for $y\to\infty$. For every probability measure $\kappa$ on $\mathbb{N}$ the risk
$r_\kappa(\theta)=\kappa(\{y:y<\theta\})$ tends to $1$ for $\theta\to\infty$.
:::

:::{prf:theorem} Risks and the processing of data
:label: thm-risk-and-processing-of-data

Let $Q$ be a probability kernel from $X$ to a measurable space $X'$. Then

$$
R_\pi(P)\leq R_\pi(Q\bullet P)\qquad\text{and}\qquad R_{*}(P)\leq R_{*}(Q\bullet P).
$$

In particular $R_\pi(P)\leq\inf_{y\in Y}\int\ell(\theta,y)\,d\pi(\theta)$, and equality holds if the kernel $P$ is constant.
:::

:::{prf:proof}
If $\kappa'$ is a decision rule for the model $Q\bullet P$, then $\kappa=\kappa'\bullet Q$ is a decision rule for $P$, and it has the same
risk, because $\kappa\bullet P=\kappa'\bullet(Q\bullet P)$ and $r_\kappa(\theta)=\int\ell(\theta,y)\,d(\kappa\bullet P)(\theta)(y)$. This
proves the two inequalities. The constant decision rule $x\mapsto\delta_y$ has the mean risk $\int\ell(\theta,y)\,d\pi(\theta)$. Let
$P(\theta)=\nu$ for every $\theta$, and let $\kappa$ be a decision rule. Then
$r_\kappa(\theta)=\int\ell(\theta,y)\,d(\kappa\bullet\nu)(y)$, and by Tonelli's theorem the mean risk is
$\int\int\ell(\theta,y)\,d\pi(\theta)\,d(\kappa\bullet\nu)(y)\geq\inf_y\int\ell(\theta,y)\,d\pi(\theta)$.
:::

The kernel $Q$ describes a further processing of the data, possibly with the help of chance. The theorem says that this processing cannot
make the data more useful. The number $\inf_y\int\ell(\theta,y)\,d\pi(\theta)$ is the Bayes risk without data. If it is finite, then its difference from $R_\pi(P)$ measures the value of the data for the decision. This difference is not negative, and by the theorem it does not grow if the data are processed.

(sec-sd-bayes-rules)=
## Bayes rules

:::{prf:theorem} Bayes rules and posterior distributions
:label: thm-bayes-estimators-from-posteriors

Let $P^\pi$ be a posterior distribution, let $\mu=P\bullet\pi$, and let $L(x,y)=\int\ell(\theta,y)\,dP^\pi(x)(\theta)$ be the mean loss of
the decision $y$ after the observation of $x$.

1. $\int r_\kappa\,d\pi=\int\int L(x,y)\,d\kappa(x)(y)\,d\mu(x)$ for every decision rule $\kappa$.
1. If $g\colon X\to[0,\infty]$ is a measurable function with $g(x)\leq L(x,y)$ for all $x\in X$ and $y\in Y$, then
   $\int g\,d\mu\leq R_\pi(P)$.
1. Let $f\colon X\to Y$ be a measurable map with $L(x,f(x))=\inf_{y\in Y}L(x,y)$ for $\mu$-almost every $x$. Then $\delta_f$ is a Bayes
   rule for $\pi$, and $R_\pi(P)=\int L(x,f(x))\,d\mu(x)$. If this number is finite, then a decision rule $\kappa$ is a Bayes rule if and
   only if $\kappa(x)(\{y:L(x,y)=L(x,f(x))\})=1$ for $\mu$-almost every $x$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-integrals-against-a-kernel`(1) the function $L$ is measurable. Let $h(\theta,x)=\int\ell(\theta,y)\,d\kappa(x)(y)$.
Then $\int r_\kappa\,d\pi$ is the integral of $h$ with respect to $\pi\otimes P$. By the definition of the posterior distribution it is
$\int\int h(\theta,x)\,dP^\pi(x)(\theta)\,d\mu(x)$, and by Tonelli's theorem the inner integral is $\int L(x,y)\,d\kappa(x)(y)$.

(2) By (1) every decision rule has at least the mean risk $\int g\,d\mu$.

(3) The function $g(x)=L(x,f(x))$ is measurable, and $g(x)\leq L(x,y)$ for almost every $x$ and all $y$. The decision rule $\delta_f$ has
the mean risk $\int g\,d\mu$ by (1). So it is a Bayes rule by (2), where a null set of points $x$ does not matter. Let
$\int g\,d\mu<\infty$. A decision rule $\kappa$ is a Bayes rule if and only if $\int\int(L(x,y)-g(x))\,d\kappa(x)(y)\,d\mu(x)=0$. The
integrand is nonnegative for almost every $x$. So this holds if and only if $L(x,y)=g(x)$ for $\kappa(x)$-almost every $y$, for
$\mu$-almost every $x$.
:::

:::{prf:example} Estimating the mean of a normal distribution
:label: ex-estimating-a-normal-mean

Let $\Theta=X=Y=\mathbb{R}$, let $P(\theta)=N(\theta,v)$ with $v>0$, and let $\ell(\theta,y)=(\theta-y)^2$.

1. If the prior distribution $\pi$ has a finite second moment, then the map that sends $x$ to the mean of $P^\pi(x)$, or to $0$ if this
   mean does not exist, gives a Bayes rule for $\pi$, and the Bayes risk is the integral of the variance of $P^\pi(x)$ with respect to
   $P\bullet\pi$.
1. For $\pi=N(0,s)$ with $s>0$ the posterior distribution is $N\big(\frac{s}{s+v}x,\frac{sv}{s+v}\big)$. So $x\mapsto\frac{s}{s+v}x$
   gives a Bayes rule, and $R_\pi(P)=\frac{sv}{s+v}$.
1. The identity map $x\mapsto x$ gives a minimax decision rule, and $R_{*}(P)=v$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-posteriors`(1) the measures $P^\pi(x)$ have a finite second moment for almost every $x$. For such a
point $x$, with the mean $f(x)$ and the variance $w(x)$ of $P^\pi(x)$, we have $L(x,y)=w(x)+(y-f(x))^2$. So the claim follows from
{prf:ref}`thm-bayes-estimators-from-posteriors`(3).

(2) Let $\theta$ and $z$ be independent with the distributions $N(0,s)$ and $N(0,v)$. Then $(\theta,\theta+z)$ has the distribution
$\pi\otimes P$, and it is jointly normal. We have $\operatorname{Var}(\theta+z)=s+v$ and $\operatorname{Cov}(\theta,\theta+z)=s$. The
conditional distribution of $\theta$ given $\theta+z=x$ is $N\big(\frac s{s+v}x,\,s-\frac{s^2}{s+v}\big)$ by
{prf:ref}`ex-conditional-distributions-of-normal-variables`, and $s-\frac{s^2}{s+v}=\frac{sv}{s+v}$. The rest is (1).

(3) The risk of the identity map is $\int(\theta-x)^2\,dN(\theta,v)(x)=v$ for every $\theta$. For the prior distributions $\pi_n=N(0,n)$
the Bayes risks $\frac{nv}{n+v}$ converge to $v$. So the claim is {prf:ref}`thm-bayes-risk-and-minimax-risk`(2).
:::

:::{prf:example} Testing two hypotheses
:label: ex-testing-two-hypotheses

Let $\Theta=Y=\{0,1\}$, and let the loss be $0$ for a correct decision and $1$ for a wrong one. Let $P(0)$ and $P(1)$ have the densities
$f_0$ and $f_1$ with respect to a $\sigma$-finite measure $\nu$ on $X$, let $q\in[0,1]$, and let $\pi(\{1\})=q$ and $\pi(\{0\})=1-q$.

1. The posterior probability of the hypothesis $1$ is $\frac{qf_1(x)}{(1-q)f_0(x)+qf_1(x)}$ for $P\bullet\pi$-almost every $x$.
1. The decision for the hypothesis $1$ if $qf_1(x)>(1-q)f_0(x)$, and for $0$ otherwise, is a Bayes rule, and
   $R_\pi(P)=\int\min((1-q)f_0,qf_1)\,d\nu$.
1. For $q=\frac12$ the Bayes risk is $\frac12-\frac12\sup_A|P(0)(A)-P(1)(A)|$, where $A$ ranges over the measurable subsets of $X$.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-bayes-formula-for-densities`. (2) The mean loss $L(x,1)$ is the posterior probability of $0$, and $L(x,0)$ is
that of $1$. So the rule minimises $L(x,\cdot)$, and by {prf:ref}`thm-bayes-estimators-from-posteriors`(3) the Bayes risk is the
integral of $\min(L(x,0),L(x,1))$ with respect to the measure with the density $(1-q)f_0+qf_1$. (3) By
{prf:ref}`prop-total-variation-distance` $\int\min(f_0,f_1)\,d\nu=1-\frac12\|P(0)-P(1)\|=1-\sup_A|P(0)(A)-P(1)(A)|$.
:::

% history

The problem of Bayes's essay, which was published in 1763, is to find the chance that an unknown probability lies between two given
numbers if the numbers of successes and failures in repeated trials are known (p. 376 of {cite}`Bayes1763`). The unknown probability is there
the position of a ball that is thrown on a table and comes to rest at every place with the same chance. So the prior distribution is the
uniform distribution, and the answer is a quotient of two areas under the graph of $\theta\mapsto\theta^p(1-\theta)^q$
(Proposition 9, pp. 391–392 of {cite}`Bayes1763`). A scholium argues that the same rule holds for every event of which nothing is known in
advance (pp. 392–394 of {cite}`Bayes1763`).

Wald developed the theory of statistical decision functions, in which the loss, the risk, the prior distributions, the Bayes solutions,
and the minimax solutions have the meaning of this page (pp. 172–173, 182, and 184 of {cite}`Wald1949`). There the statistician and Nature are
the players of a game. For discrete observations and a bounded loss function, and under conditions of compactness on the decisions and on
the cost of observations, Wald proves that the least upper bound of the Bayes risks is equal to the minimax risk (Theorem 2.1,
p. 178 of {cite}`Wald1949`).

Blackwell compared experiments with finitely many parameters. If an experiment is obtained from another one by a kernel, then the other
one allows at least the same losses in every decision problem (Theorem 3, p. 267 of {cite}`Blackwell1953`); this is close to
{prf:ref}`thm-risk-and-processing-of-data`. The converse was proved by Sherman and by Stein for experiments with finitely many
outcomes, and by Blackwell in general (Theorems 6 and 8, pp. 267–268 of {cite}`Blackwell1953`).

The text follows Polyanskiy and Wu (Chapter 28 of {cite}`PolyanskiyWu2024`), Billingsley (Section 33 of {cite}`Billingsley1995`), and Mathlib.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/Probability`: the files
`Kernel/Posterior.lean` (by Rémy Degenne) and `Decision/Risk/Defs.lean`, `Decision/Risk/Basic.lean`,
`Decision/Risk/RiskIncrease.lean`, and `Decision/BayesEstimator.lean` (by Rémy Degenne and Lorenzo Luccioli).
