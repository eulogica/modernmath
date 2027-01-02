(sec-maximum-likelihood)=
# Maximum likelihood

The method of maximum likelihood estimates an unknown parameter by the value for which the observed data have the largest probability or the
largest probability density. For large samples the estimates are close to the true parameter, and under regularity conditions their errors are
approximately normally distributed.

For example, a coin shows heads with an unknown probability $p$, and in $10$ independent tosses it shows heads $7$ times. A given sequence of
tosses with $7$ heads has the probability $L(p)=p^7(1-p)^3$. The derivative of $\log L(p)=7\log p+3\log(1-p)$ is $\frac7p-\frac3{1-p}$. It is positive for
$p<\frac7{10}$ and negative for $p>\frac7{10}$. So $L$ has its largest value $L(0.7)\approx0.00222$ at $p=0.7$, the relative frequency of heads, which is the
maximum likelihood estimate. For a fair coin the probability is $L(0.5)=2^{-10}\approx0.00098$, less than half of it. If the number of tosses $n$ is large, then
the estimate is approximately normally distributed around $p$ with the variance $\frac{p(1-p)}n$, and this is the smallest variance of an unbiased estimator
({prf:ref}`ex-efficient-estimators`).

This page contains, as its main results, the consistency of maximum likelihood estimators for a compact parameter space
({prf:ref}`thm-consistency-of-maximum-likelihood`); their asymptotic normality, where the variance of the limit distribution is the inverse of the Fisher
information ({prf:ref}`thm-asymptotic-normality-of-maximum-likelihood`); and the delta method, which gives the limit distributions of functions of estimators
({prf:ref}`thm-delta-method`).

It also contains the definition of the likelihood function ({prf:ref}`def-likelihood`) with examples ({prf:ref}`ex-maximum-likelihood-estimates`); the behaviour
of maximum likelihood estimates under a change of the parameter and under sufficient statistics ({prf:ref}`prop-rules-for-maximum-likelihood`); the relative
entropy of two probability measures ({prf:ref}`def-relative-entropy` and {prf:ref}`prop-relative-entropy`) and its relation to the likelihood
({prf:ref}`prop-likelihood-and-relative-entropy`); maximum a posteriori estimates ({prf:ref}`def-maximum-a-posteriori-estimate`); a model without maximum
likelihood estimates ({prf:ref}`ex-unbounded-likelihood`); the definitions of consistency and asymptotic normality
({prf:ref}`def-consistent-and-asymptotically-normal`); the method of moments ({prf:ref}`def-method-of-moments` and
{prf:ref}`thm-method-of-moments`); and estimators with other limits ({prf:ref}`ex-uniform-model-and-superefficiency`).

**Conventions.**
Models, estimators, and samples are as in {prf:ref}`def-statistical-model`. We put $\log0=-\infty$. The limit theorems are about an infinite sequence
$X_1,X_2,\dots$ of independent random variables with the distribution $P_\theta$, and the probability measure of the space on which they are defined is denoted by
$P_\theta$ as well. For a matrix $B$ the norm $|B|$ is the operator norm for the Euclidean norm.

(sec-ml-likelihood)=
## Likelihood

:::{prf:definition} Likelihood function and maximum likelihood estimate
:label: def-likelihood

Let $(P_\theta)_{\theta\in\Theta}$ be a statistical model on $X$ that is dominated by a $\sigma$-finite measure $\nu$, with the densities
$p_\theta\colon X\to[0,\infty)$. For $x\in X$ the function
$$
L_x\colon\Theta\to[0,\infty),\qquad L_x(\theta)=p_\theta(x),
$$
is the *likelihood function*, and $\ell_x=\log L_x$ is the *log-likelihood function*. A *maximum likelihood estimate* of the parameter at $x$ is a
point $\hat\theta\in\Theta$ with $L_x(\hat\theta)>0$ and $L_x(\hat\theta)\geq L_x(\theta)$ for all $\theta\in\Theta$. For a sample $x=(x_1,\dots,x_n)$ the density is
the product of the densities, and so
$$
\ell_x(\theta)=\sum_{i=1}^n\log p_\theta(x_i) .
$$
:::

A maximum likelihood estimate need not exist, and it need not be unique. It depends on the choice of the densities $p_\theta$, which are determined only up to
null sets of $\nu$.

:::{prf:example} Maximum likelihood estimates
:label: ex-maximum-likelihood-estimates

Let $x=(x_1,\dots,x_n)$ be a sample with the mean $\bar x$, and let $q=\sum_i(x_i-\bar x)^2$.

1. For the Bernoulli distributions with $p\in[0,1]$ the only maximum likelihood estimate is $\bar x$. For the Poisson distributions with $\lambda>0$ it is
   $\bar x$ if $\bar x>0$, and there is none if $\bar x=0$.
1. For the exponential distributions with the rate $r>0$ and $x_1,\dots,x_n>0$ it is $\frac1{\bar x}$.
1. For the normal distributions $N(m,v)$ with $m\in\mathbb{R}$ and $v>0$ it is $(\bar x,\frac qn)$ if $q>0$, and there is none if $q=0$. So the estimate of the
   variance is $\frac{n-1}n$ times the sample variance, and it is biased.
1. For the uniform distributions on $[0,\theta]$ with $\theta>0$ and $x_1,\dots,x_n>0$ it is $\max_ix_i$. For the uniform distributions on $[\theta,\theta+1]$ with
   $\theta\in\mathbb{R}$, every number $\theta$ with $\max_ix_i-1\leq\theta\leq\min_ix_i$ is a maximum likelihood estimate.
:::

:::{prf:proof}
(1) Let $k=n\bar x$. We have $L_x(p)=p^k(1-p)^{n-k}$, with the value $0$ for $p=0$ if $k>0$, and for $p=1$ if $k<n$. For $0<p<1$ the derivative of
$\ell_x$ is $\frac kp-\frac{n-k}{1-p}=\frac{k-np}{p(1-p)}$, which is positive for $p<\bar x$ and negative for $p>\bar x$. For the Poisson distributions
$\ell_x(\lambda)=k\log\lambda-n\lambda-\sum_i\log(x_i!)$ has the derivative $\frac k\lambda-n$, and for $k=0$ the function $\ell_x(\lambda)=-n\lambda$ has no largest
value for $\lambda>0$.

(2) $\ell_x(r)=n\log r-rn\bar x$ has the derivative $\frac nr-n\bar x$, which is positive for $r<\frac1{\bar x}$ and negative for $r>\frac1{\bar x}$.

(3) By {prf:ref}`prop-sums-of-squares`(1) $\sum_i(x_i-m)^2=q+n(\bar x-m)^2$, and so $-2\ell_x(m,v)=n\log(2\pi v)+\frac{q+n(\bar x-m)^2}v$. For every $v$ this is
smallest for $m=\bar x$, and only there. The derivative of $n\log v+\frac qv$ is $\frac{nv-q}{v^2}$. So for $q>0$ the function has its only minimum at $v=\frac qn$. For $q=0$ the function
$n\log v$ has no minimum.

(4) The likelihood is $\theta^{-n}$ if $\theta\geq\max_ix_i$, and $0$ otherwise. In the second case it is $1$ if $\theta\leq x_i\leq\theta+1$ for all $i$, and $0$ otherwise.
:::

:::{prf:proposition} Rules for maximum likelihood estimates
:label: prop-rules-for-maximum-likelihood

Let $(P_\theta)_{\theta\in\Theta}$ be a model with the densities $p_\theta$, and let $x\in X$.

1. Let $\varphi\colon\Theta\to H$ be a bijective map. Then $\hat\theta$ is a maximum likelihood estimate at $x$ for the model $(P_\theta)_{\theta\in\Theta}$ if and only
   if $\varphi(\hat\theta)$ is one for the model $(P_{\varphi^{-1}(\eta)})_{\eta\in H}$.
1. Let $\varphi\colon\Theta\to H$ be a surjective map, and let $L_x^\varphi(\eta)=\sup\{L_x(\theta):\theta\in\Theta,\,\varphi(\theta)=\eta\}$ for $\eta\in H$. If
   $\hat\theta$ is a maximum likelihood estimate at $x$, then $L_x^\varphi$ has its largest value at $\varphi(\hat\theta)$.
1. Let $T\colon X\to Y$ be a statistic with $p_\theta(x)=g_\theta(T(x))\,h(x)$ for all $\theta\in\Theta$, where $g_\theta\colon Y\to[0,\infty)$ and
   $0<h(x)<\infty$. Then $\hat\theta$ is a maximum likelihood estimate at $x$ if and only if $g_{\hat\theta}(T(x))>0$ and $g_{\hat\theta}(T(x))\geq g_\theta(T(x))$ for all
   $\theta\in\Theta$. So the set of the maximum likelihood estimates depends only on $T(x)$.
:::

:::{prf:proof}
(1) The likelihood function of the second model at $x$ is $L_x\circ\varphi^{-1}$.

(2) We have $L_x^\varphi(\varphi(\hat\theta))\geq L_x(\hat\theta)\geq L_x(\theta)$ for all $\theta\in\Theta$, and $L_x^\varphi(\eta)$ is a supremum of such numbers $L_x(\theta)$.

(3) For this $x$ the likelihood function is a positive multiple of $\theta\mapsto g_\theta(T(x))$.
:::

By (2) it is natural to call $\varphi(\hat\theta)$ the maximum likelihood estimate of $\varphi(\theta)$ for every function $\varphi$ of the parameter. For example, $\bar x^2$ is
the one of $m^2$ for the normal distributions.

(sec-ml-relative-entropy)=
## Relative entropy

:::{prf:definition} Relative entropy
:label: def-relative-entropy

Let $P$ and $Q$ be probability measures on a measurable space. The *relative entropy* of $P$ with respect to $Q$ is
$$
D(P\|Q)=\int\log\frac{dP}{dQ}\,dP=\int f\log f\,dQ\in[0,\infty]
$$
if $P$ is absolutely continuous with respect to $Q$, with the density $f=\frac{dP}{dQ}$, where $0\log0=0$. Otherwise $D(P\|Q)=\infty$.
:::

The integral exists in $(-\infty,\infty]$, because $t\log t\geq-\frac1e$ for $t\geq0$ and $Q$ is finite. It is not negative by the following proposition.

:::{prf:proposition} Rules for the relative entropy
:label: prop-relative-entropy

Let $P$ and $Q$ be probability measures on a measurable space $X$.

1. $D(P\|Q)\geq0$, and $D(P\|Q)=0$ if and only if $P=Q$.
1. Let $P$ and $Q$ have the densities $p$ and $q$ with respect to a $\sigma$-finite measure $\nu$, with values in $[0,\infty)$. Then

   $$
   D(P\|Q)=\int_{\{p>0\}}p\log\frac pq\,d\nu,
   $$

   where $\log\frac pq=\infty$ at the points with $p>0=q$. The negative part of the function under the integral is integrable.
:::

:::{prf:proof}
(1) Let $P$ have the density $f$ with respect to $Q$. We apply {prf:ref}`thm-gibbs-inequality`(2) to the measure $Q$ and the functions $f$ and $g=1$. It gives
$-\int f\log f\,dQ\leq0$, with equality if and only if $f=1$ $Q$-almost everywhere, that is, $P=Q$.

(2) Let $B=\{p>0=q\}$. Since $Q(B)=0$ and $P(B)=\int_Bp\,d\nu$, $P$ is absolutely continuous with respect to $Q$ only if $\nu(B)=0$. Conversely, if $\nu(B)=0$, then
$P(A)=\int_{A\cap\{q>0\}}\frac pq\,q\,d\nu$ for all measurable sets $A$. So $P$ has the density $f=\frac pq$, and $f=0$ where $q=0$, with respect to $Q$. Hence
$\int f\log f\,dQ=\int_{\{q>0\}}f\log f\,q\,d\nu=\int_{\{p>0\}}p\log\frac pq\,d\nu$. On $\{p>0\}\setminus B$ we have $p\log\frac pq\geq-\frac qe$, which
gives the last claim in both cases. If $\nu(B)>0$, then the integral is $\infty$, because $p\log\frac pq=\infty$ on $B$.
:::

:::{prf:proposition} Likelihood and relative entropy
:label: prop-likelihood-and-relative-entropy

Let $(P_\theta)_{\theta\in\Theta}$ be a model with the densities $p_\theta$ with respect to $\nu$.

1. For $\theta_0,\theta\in\Theta$ the positive part of $\log\frac{p_\theta}{p_{\theta_0}}$ is integrable with respect to $P_{\theta_0}$, and

   $$
   \mathbb{E}_{\theta_0}\Big(\log\frac{p_\theta}{p_{\theta_0}}\Big)=-D(P_{\theta_0}\|P_\theta)\leq0 .
   $$

   If the parameter is identifiable, then equality holds only for $\theta=\theta_0$.
1. Let $X$ be countable, and let $\nu$ be the counting measure. Let $x=(x_1,\dots,x_n)$ be a sample, and let $\hat P_x=\frac1n\sum_i\delta_{x_i}$ be its empirical
   distribution. Then

   $$
   \frac1n\ell_x(\theta)=-D(\hat P_x\|P_\theta)-H(\hat P_x),
   $$

   where $H(\hat P_x)$ is the Shannon entropy of a random variable with the distribution $\hat P_x$. So the maximum likelihood estimates at $x$ are the parameters with the smallest relative entropy
   $D(\hat P_x\|P_\theta)$, provided that it is finite.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-relative-entropy`(2) $D(P_{\theta_0}\|P_\theta)$ is the integral of $\log\frac{p_{\theta_0}}{p_\theta}$ with respect to $P_{\theta_0}$, and the
negative part of this function is integrable. The rest is {prf:ref}`prop-relative-entropy`(1).

(2) Let $\hat p(y)=\hat P_x(\{y\})$, which is positive for finitely many $y$. Then
$\frac1n\ell_x(\theta)=\sum_y\hat p(y)\log p_\theta(y)=-\sum_y\hat p(y)\log\frac{\hat p(y)}{p_\theta(y)}+\sum_y\hat p(y)\log\hat p(y)$, where the sums are over the $y$ with
$\hat p(y)>0$.
:::

So for a large sample the function $\frac1n(\ell_x(\theta)-\ell_x(\theta_0))$ is close to $-D(P_{\theta_0}\|P_\theta)$, which has its maximum at the true parameter
$\theta_0$. This is the idea of the consistency theorem below.

:::{prf:definition} Maximum a posteriori estimate
:label: def-maximum-a-posteriori-estimate

Let $\Theta$ be a measurable space, and let $(\theta,x)\mapsto p_\theta(x)$ be a measurable function. Let the prior distribution $\pi$ have the density
$w\colon\Theta\to[0,\infty)$ with respect to a $\sigma$-finite measure $\rho$ on $\Theta$. A *maximum a posteriori estimate* at $x$ is a point
$\hat\theta\in\Theta$ at which the function $\theta\mapsto w(\theta)\,p_\theta(x)$ has its largest value, if this value is positive.
:::

By {prf:ref}`thm-bayes-formula-for-densities` this function is a multiple of the density of the posterior distribution with respect to $\rho$, for almost every
$x$. The estimate depends on the measure $\rho$. It maximises
$$
\ell_x(\theta)+\log w(\theta),
$$
the log-likelihood with a penalty $-\log w(\theta)$ for parameters with a small prior density. If $w$ is constant, then it is a maximum likelihood estimate. Let
$\Theta=\mathbb{R}^d$, let $\pi=N(0,sI)$ with $s>0$ and the identity matrix $I$, and let $\rho$ be Lebesgue measure. Then the penalty is $\frac{|\theta|^2}{2s}$ up to a constant. For example, for a sample
from $N(m,v)$ with a known variance $v>0$ and the prior distribution $N(0,s)$ for $m$, one minimises $\frac n{2v}(\bar x-m)^2+\frac{m^2}{2s}$. So the estimate of $m$ is
$\frac{ns}{ns+v}\,\bar x$, which is closer to $0$ than the maximum likelihood estimate $\bar x$.

:::{prf:example} Unbounded likelihood
:label: ex-unbounded-likelihood

Let $P_{m,v}$ be the probability measure $\frac12N(0,1)+\frac12N(m,v)$ on $\mathbb{R}$, for $m\in\mathbb{R}$ and $v>0$, with the density
$$
p_{m,v}(x)=\frac1{2\sqrt{2\pi}}\,e^{-x^2/2}+\frac1{2\sqrt{2\pi v}}\,e^{-(x-m)^2/2v} .
$$
For no sample $x=(x_1,\dots,x_n)$ is there a maximum likelihood estimate of $(m,v)$. In fact, for $m=x_1$ the first factor of the likelihood is at least
$\frac1{2\sqrt{2\pi v}}$, and every other factor is at least $\frac1{2\sqrt{2\pi}}e^{-x_i^2/2}$. So the likelihood tends to $\infty$ for $v\to0$.
:::

(sec-ml-consistency)=
## Consistency

:::{prf:definition} Consistent and asymptotically normal estimators
:label: def-consistent-and-asymptotically-normal

Let $(P_\theta)_{\theta\in\Theta}$ be a statistical model on $X$, let $g\colon\Theta\to\mathbb{R}^k$ be a function, and for every $n\geq1$ let $T_n$ be a
measurable map from $X^n$ to $\mathbb{R}^k$. For every $\theta$ let $X_1,X_2,\dots$ be independent random variables with the distribution $P_\theta$, and let
$T_n$ stand for $T_n(X_1,\dots,X_n)$.

1. The sequence $(T_n)$ is a *consistent* sequence of estimators of $g(\theta)$ if $T_n\to g(\theta)$ in probability for every $\theta\in\Theta$. It is
   *strongly consistent* if $T_n\to g(\theta)$ almost surely for every $\theta\in\Theta$.
1. It is *asymptotically normal* with the asymptotic covariance matrices $V(\theta)$ if $\sqrt n\,(T_n-g(\theta))\xrightarrow{d}N(0,V(\theta))$ for every
   $\theta\in\Theta$. For $k=1$ the number $V(\theta)$ is the *asymptotic variance*.
:::

An asymptotically normal sequence is consistent, because $T_n-g(\theta)$ is the product of $\frac1{\sqrt n}$ and a sequence that converges in distribution
({prf:ref}`thm-slutsky`).

:::{prf:theorem} Consistency of maximum likelihood estimators
:label: thm-consistency-of-maximum-likelihood

Let $\Theta$ be a compact metric space, let $(P_\theta)_{\theta\in\Theta}$ be a model with the densities $p_\theta$ with respect to $\nu$, and let $\theta_0\in\Theta$.
Suppose that

- (a) $P_\theta\neq P_{\theta_0}$ for every $\theta\neq\theta_0$;
- (b) there is a null set $N$ of $\nu$ such that $\theta\mapsto p_\theta(x)$ is continuous on $\Theta$ for every $x\in X\setminus N$;
- (c) there is a function $w\colon X\to[0,\infty)$ that is integrable with respect to $P_{\theta_0}$ such that for $P_{\theta_0}$-almost every $x$ the inequality
   $p_\theta(x)\leq e^{w(x)}p_{\theta_0}(x)$ holds for all $\theta\in\Theta$.

Let $X_1,X_2,\dots$ be independent random variables with the distribution $P_{\theta_0}$. Then almost surely the following holds: if $\hat\theta_n$ is a maximum
likelihood estimate at $(X_1,\dots,X_n)$ for every $n$, then $\hat\theta_n\to\theta_0$.
:::

:::{prf:proof}
Let $X'$ be the set of the $x\in X\setminus N$ with $p_{\theta_0}(x)>0$ for which the inequality in (c) holds for all $\theta$. Its complement is a null set of $P_{\theta_0}$. For
$x\in X'$ let $f_\theta(x)=\log\frac{p_\theta(x)}{p_{\theta_0}(x)}\in[-\infty,\infty)$. This is a continuous function of $\theta$ with $f_\theta(x)\leq w(x)$. For an open ball
$B\subseteq\Theta$ let $f_B=\sup_{\theta\in B}f_\theta$. Since $\Theta$ is separable, $f_B$ is the supremum of countably many of the functions $f_\theta$, and so it is
measurable.

Let $\theta\neq\theta_0$. We show that there are an open ball $B$ with the centre $\theta$ and a number $M>0$ with $\mathbb{E}(\max(f_B(X_1),-M))<0$. By
{prf:ref}`prop-likelihood-and-relative-entropy`(1) and by (a) we have $\mathbb{E}(f_\theta(X_1))=-D(P_{\theta_0}\|P_\theta)<0$, possibly with the value $-\infty$. Let $B_k$ be the
ball with the radius $\frac1k$ and the centre $\theta$. By continuity the functions $w-f_{B_k}\geq0$ increase to $w-f_\theta$ on $X'$. By the monotone convergence theorem
$\mathbb{E}(f_{B_k}(X_1))\to\mathbb{E}(f_\theta(X_1))$. So there is $k$ with $\mathbb{E}(f_{B_k}(X_1))<0$. By the same theorem, applied to $w-\max(f_{B_k},-M)$ for $M\to\infty$, there
is $M$ as claimed.

By the strong law of large numbers, applied to the integrable random variables $\max(f_B(X_i),-M)$, almost surely
$$
\sup_{\eta\in B}\,\sum_{i=1}^nf_\eta(X_i)\leq\sum_{i=1}^n\max(f_B(X_i),-M)<0\qquad\text{for all sufficiently large }n .
$$
Let $\varepsilon>0$. The compact set $\{\eta\in\Theta:d(\eta,\theta_0)\geq\varepsilon\}$ is covered by finitely many such balls. So almost surely for all sufficiently large
$n$ we have $\sum_if_\eta(X_i)<0$, that is, $\prod_ip_\eta(X_i)<\prod_ip_{\theta_0}(X_i)$, for all $\eta$ with $d(\eta,\theta_0)\geq\varepsilon$. Hence a maximum
likelihood estimate at $(X_1,\dots,X_n)$ has a distance less than $\varepsilon$ from $\theta_0$. We take the intersection of the events for $\varepsilon=1,\frac12,\frac13,\dots$
:::

Under these hypotheses a maximum likelihood estimate exists almost surely for every $n$, since the likelihood function is continuous on a compact set and positive at
$\theta_0$. If the parameter space is not compact, then the theorem can be applied after one has shown that the estimates are almost surely in a fixed compact set for all
large $n$. Exponential families are treated directly in {prf:ref}`cor-asymptotics-in-exponential-families`.

(sec-ml-asymptotic-normality)=
## Asymptotic normality

:::{prf:theorem} Asymptotic normality of maximum likelihood estimators
:label: thm-asymptotic-normality-of-maximum-likelihood

Let $\Theta\subseteq\mathbb{R}^d$ be open, let $(P_\theta)_{\theta\in\Theta}$ be a model with the densities $p_\theta$ with respect to $\nu$, and let $\theta_0\in\Theta$. Suppose that
there are an open ball $U\subseteq\Theta$ with the centre $\theta_0$, a null set $N$ of $P_{\theta_0}$, and a function $K\colon X\to[0,\infty)$ that is integrable with respect to
$P_{\theta_0}$ such that

- (a) for $x\in X\setminus N$ the function $\theta\mapsto p_\theta(x)$ is positive and twice continuously differentiable on $U$, and the matrix of the second partial
   derivatives satisfies $|\nabla^2\log p_\theta(x)|\leq K(x)$ for all $\theta\in U$;
- (b) the score $s=\nabla\log p_{\theta_0}$ is square integrable with $\mathbb{E}_{\theta_0}(s)=0$, and the matrix $I$ with the entries $\mathbb{E}_{\theta_0}(s_js_k)$ is
   invertible and equal to $-\mathbb{E}_{\theta_0}(\nabla^2\log p_{\theta_0})$.

Let $X_1,X_2,\dots$ be independent random variables with the distribution $P_{\theta_0}$, and let $\hat\theta_n$ be random variables with values in $\Theta$ with
$\hat\theta_n\to\theta_0$ in probability. Suppose that with a probability that tends to $1$ the gradient of the log-likelihood function of $(X_1,\dots,X_n)$ is $0$ at
$\hat\theta_n$. Then
$$
\sqrt n\,(\hat\theta_n-\theta_0)-\frac1{\sqrt n}\sum_{i=1}^nI^{-1}s(X_i)\longrightarrow0\quad\text{in probability,}
$$
and $\sqrt n\,(\hat\theta_n-\theta_0)\xrightarrow{d}N(0,I^{-1})$.
:::

:::{prf:proof}
Let $\ell_n$ be the log-likelihood function of $(X_1,\dots,X_n)$, let $\Delta_n=\sqrt n(\hat\theta_n-\theta_0)$, and let
$W_n=\frac1{\sqrt n}\nabla\ell_n(\theta_0)=\frac1{\sqrt n}\sum_is(X_i)$.

Let $\varepsilon>0$. For $\delta>0$ smaller than the radius of $U$ let
$$
w_\delta(x)=\sup_{|\theta-\theta_0|\leq\delta}\big|\nabla^2\log p_\theta(x)-\nabla^2\log p_{\theta_0}(x)\big|\leq2K(x) .
$$
It is measurable, since the supremum can be taken over a countable dense set of points $\theta$, and $w_\delta(x)\to0$ for $\delta\to0$ and $x\notin N$. By the dominated
convergence theorem there is $\delta$ with $\mathbb{E}_{\theta_0}(w_\delta)<\varepsilon$. By the strong law of large numbers $\frac1n\sum_iw_\delta(X_i)$ converges almost surely to
$\mathbb{E}_{\theta_0}(w_\delta)$, and $\frac1n\nabla^2\ell_n(\theta_0)$ to $-I$. So the event $A_n$ on which
$$
\frac1n\sum_{i=1}^nw_\delta(X_i)<\varepsilon,\qquad\Big|\frac1n\nabla^2\ell_n(\theta_0)+I\Big|<\varepsilon,\qquad|\hat\theta_n-\theta_0|\leq\delta,\qquad
\nabla\ell_n(\hat\theta_n)=0
$$
has a probability that tends to $1$. On $A_n$ the derivative of $\frac1n\nabla\ell_n$ has on the segment from $\theta_0$ to $\hat\theta_n$ a distance of at most $2\varepsilon$ from $-I$.
By the mean value inequality ({prf:ref}`thm-mean-value-inequality-normed`(3)) $\big|\frac1n\nabla\ell_n(\hat\theta_n)-\frac1n\nabla\ell_n(\theta_0)+I(\hat\theta_n-\theta_0)\big|
\leq2\varepsilon|\hat\theta_n-\theta_0|$, and so
$$
|I\Delta_n-W_n|\leq2\varepsilon|\Delta_n| .
$$
Let $c=|I^{-1}|$ and $4\varepsilon c\leq1$. Then $|\Delta_n|\leq c|W_n|+2\varepsilon c|\Delta_n|$, hence $|\Delta_n|\leq2c|W_n|$ and $|\Delta_n-I^{-1}W_n|\leq4\varepsilon c^2|W_n|$
on $A_n$.

The expectation of $|W_n|^2$ is $\mathbb{E}_{\theta_0}(|s|^2)$ for every $n$, since the summands are independent with the expectation $0$. So by Markov's inequality for every $\eta>0$
$$
\limsup_{n\to\infty}P\big(|\Delta_n-I^{-1}W_n|\geq\eta\big)\leq\frac{16\,\varepsilon^2c^4}{\eta^2}\,\mathbb{E}_{\theta_0}(|s|^2) .
$$
Since $\varepsilon$ can be arbitrarily small, $\Delta_n-I^{-1}W_n\to0$ in probability. By the central limit theorem ({prf:ref}`thm-central-limit-theorem`) $W_n\xrightarrow{d}N(0,I)$. So
$I^{-1}W_n\xrightarrow{d}N(0,I^{-1}II^{-1})=N(0,I^{-1})$, and $\Delta_n$ has the same limit by {prf:ref}`thm-converging-together`.
:::

The matrix $I$ is the Fisher information $I(\theta_0)$ if the model is regular at $\theta_0$ ({prf:ref}`def-fisher-information`), and the two forms of it in (b) are equal under
the hypotheses of {prf:ref}`prop-rules-for-fisher-information`(3). If $\hat\theta_n$ is a maximum likelihood estimate in $U$, then the gradient is $0$ there, since $U$ is open. So the
theorem applies to the consistent sequences of maximum likelihood estimators. Their asymptotic covariance matrix $I(\theta_0)^{-1}$ is the lower bound of the information inequality for
one observation ({prf:ref}`thm-information-inequality`), and in this sense they are *asymptotically efficient*.

:::{prf:theorem} Delta method
:label: thm-delta-method

Let $\theta\in\mathbb{R}^d$, and let $T_1,T_2,\dots$ and $Z$ be random vectors with values in $\mathbb{R}^d$. Let $r_n>0$ be real numbers with $r_n\to\infty$ and
$r_n(T_n-\theta)\xrightarrow{d}Z$.

1. Let $\varphi\colon\mathbb{R}^d\to\mathbb{R}^k$ be a Borel measurable map that is differentiable at $\theta$. Then
   $r_n(\varphi(T_n)-\varphi(\theta))\xrightarrow{d}D\varphi(\theta)Z$. If $Z$ has the distribution $N(0,V)$, then the limit distribution is
   $N\big(0,D\varphi(\theta)\,V\,D\varphi(\theta)^{\mathsf T}\big)$.
1. Let $\varphi\colon\mathbb{R}^d\to\mathbb{R}$ be a Borel measurable function that is differentiable in a neighbourhood of $\theta$ and twice differentiable at $\theta$, and let
   $\nabla\varphi(\theta)=0$. Then

   $$
   r_n^2\big(\varphi(T_n)-\varphi(\theta)\big)\xrightarrow{d}\tfrac12\,Z\cdot\nabla^2\varphi(\theta)Z .
   $$

   In particular, if $d=1$ and $Z$ has the distribution $N(0,v)$, then the limit is $\frac12\varphi''(\theta)\,v\,C$, where $C$ has the chi-squared distribution with one degree of
   freedom.
:::

:::{prf:proof}
Let $Z_n=r_n(T_n-\theta)$. By Slutsky's theorem $T_n-\theta=\frac1{r_n}Z_n$ converges in distribution to $0$, and so $T_n\to\theta$ in probability.

(1) For $y\in\mathbb{R}^d$ let $\varphi(y)-\varphi(\theta)=D\varphi(\theta)(y-\theta)+|y-\theta|\,\varepsilon(y)$ with $\varepsilon(\theta)=0$. The map $\varepsilon$ is Borel measurable and continuous at $\theta$.
So $\varepsilon(T_n)\to0$ in probability by {prf:ref}`thm-continuous-mapping-theorem`(2), and
$$
r_n(\varphi(T_n)-\varphi(\theta))=D\varphi(\theta)Z_n+|Z_n|\,\varepsilon(T_n)\xrightarrow{d}D\varphi(\theta)Z
$$
by {prf:ref}`thm-slutsky`(2), applied to the pairs $(Z_n,\varepsilon(T_n))$. The second claim is {prf:ref}`thm-multivariate-normal-distributions`(2).

(2) Let $H=\nabla^2\varphi(\theta)$, and let $\varphi(y)-\varphi(\theta)=\frac12(y-\theta)\cdot H(y-\theta)+|y-\theta|^2\,\varepsilon(y)$ with $\varepsilon(\theta)=0$. We show that $\varepsilon$ is continuous at
$\theta$. Let $c>0$. Since $\nabla\varphi(\theta)=0$ and $\nabla\varphi$ is differentiable at $\theta$ with the derivative $H$, there is $\delta>0$ with
$|\nabla\varphi(y)-H(y-\theta)|\leq c|y-\theta|$ for $|y-\theta|<\delta$. The function $u(y)=\varphi(y)-\frac12(y-\theta)\cdot H(y-\theta)$ has the gradient
$\nabla\varphi(y)-H(y-\theta)$, because $H$ is symmetric ({prf:ref}`thm-symmetric-second-derivative`(2)). By the mean value inequality $|u(y)-u(\theta)|\leq c|y-\theta|^2$, that is, $|\varepsilon(y)|\leq c$ for $|y-\theta|<\delta$. So as in
(1)
$$
r_n^2(\varphi(T_n)-\varphi(\theta))=\tfrac12Z_n\cdot HZ_n+|Z_n|^2\,\varepsilon(T_n)\xrightarrow{d}\tfrac12Z\cdot HZ .
$$
If $d=1$ and $Z$ has the distribution $N(0,v)$, then $Z^2$ has the distribution of $vC$.
:::

For example, let $\hat p_n$ be the relative frequency of heads in $n$ tosses of a coin with the probability $p$ of heads, and let $\varphi(p)=p(1-p)$. For $p\neq\frac12$ the limit distribution
of $\sqrt n(\varphi(\hat p_n)-\varphi(p))$ is $N\big(0,(1-2p)^2p(1-p)\big)$. For $p=\frac12$ we have $\varphi'(p)=0$ and $\varphi''(p)=-2$, and $n(\varphi(\hat p_n)-\frac14)$ converges in distribution to
$-\frac14C$.

(sec-ml-method-of-moments)=
## The method of moments

:::{prf:definition} Method of moments
:label: def-method-of-moments

Let $\Theta\subseteq\mathbb{R}^k$, let $(P_\theta)_{\theta\in\Theta}$ be a statistical model on $X$, and let $f=(f_1,\dots,f_k)\colon X\to\mathbb{R}^k$ be a measurable map that is integrable with respect to
every $P_\theta$. Let $m(\theta)=\mathbb{E}_\theta(f)$. A *moment estimate* of $\theta$ for a sample $x_1,\dots,x_n$ is a solution $\hat\theta\in\Theta$ of the system of equations
$$
m(\hat\theta)=\frac1n\sum_{i=1}^nf(x_i) .
$$
:::

Often $X=\mathbb{R}$ and $f(x)=(x,x^2,\dots,x^k)$. Then the first $k$ moments of $P_{\hat\theta}$ are the empirical moments of the sample.

:::{prf:theorem} Asymptotic normality of moment estimators
:label: thm-method-of-moments

In the situation of {prf:ref}`def-method-of-moments` let $\Theta$ be open, let $f$ be square integrable with respect to every $P_\theta$, and let $m\colon\Theta\to\mathbb{R}^k$ be injective and continuously
differentiable with an invertible derivative $Dm(\theta)$ for every $\theta\in\Theta$. Let $V(\theta)$ be the matrix with the entries $\operatorname{Cov}_\theta(f_i,f_j)$. Let $\theta\in\Theta$, and let
$X_1,X_2,\dots$ be independent random variables with the distribution $P_\theta$. Almost surely there is for all sufficiently large $n$ exactly one moment estimate $\hat\theta_n$ for
$X_1,\dots,X_n$. If $\hat\theta_n$ is a fixed point of $\Theta$ whenever there is none, then $\hat\theta_n\to\theta$ almost surely, and
$$
\sqrt n\,(\hat\theta_n-\theta)\xrightarrow{d}N\big(0,\,Dm(\theta)^{-1}\,V(\theta)\,(Dm(\theta)^{-1})^{\mathsf T}\big) .
$$
:::

:::{prf:proof}
By the inverse function theorem ({prf:ref}`thm-inverse-function`) $m(\Theta)$ is open, and the inverse map $m^{-1}\colon m(\Theta)\to\Theta$ is continuously differentiable with the derivative
$Dm(\theta)^{-1}$ at $m(\theta)$. Let $\varphi\colon\mathbb{R}^k\to\Theta$ be the map that is $m^{-1}$ on $m(\Theta)$ and constant elsewhere, and let $M_n=\frac1n\sum_if(X_i)$. Then
$\hat\theta_n=\varphi(M_n)$. By the strong law of large numbers $M_n\to m(\theta)\in m(\Theta)$ almost surely. So almost surely $M_n\in m(\Theta)$ for all large $n$, and
$\hat\theta_n\to\theta$. By the central limit theorem $\sqrt n(M_n-m(\theta))\xrightarrow{d}N(0,V(\theta))$. The claim follows from {prf:ref}`thm-delta-method`(1).
:::

For example, the gamma distribution with the shape parameter $a$ and the rate $r$ has the mean $\frac ar$ and the variance $\frac a{r^2}$. Let $\bar x$ be the mean of a sample, and let
$\hat v=\frac1n\sum_i(x_i-\bar x)^2$, and suppose that $\bar x>0$ and $\hat v>0$. Then the moment estimates for the first two moments are $\hat a=\bar x^2/\hat v$ and $\hat r=\bar x/\hat v$. For
a sample of positive numbers that are not all equal the maximum likelihood estimate of $a$ is the solution of the equation
$$
\log a-\frac{\Gamma'(a)}{\Gamma(a)}=\log\bar x-\frac1n\sum_{i=1}^n\log x_i ,
$$
which is solved numerically. It follows from the two conditions after {prf:ref}`thm-maximum-likelihood-in-exponential-families`, where $r=\frac a{\bar x}$.

:::{prf:example} The uniform model, and superefficiency
:label: ex-uniform-model-and-superefficiency

1. Let $X_1,\dots,X_n$ be a sample from the uniform distribution on $[0,\theta]$ with $\theta>0$. The moment estimator $2\bar X_n$ is asymptotically normal with
   the asymptotic variance $\frac{\theta^2}3$. For the maximum likelihood estimator $M_n=\max_iX_i$ the variables $n(\theta-M_n)$ converge in distribution to the exponential distribution with the rate
   $\frac1\theta$. So its error is of the order $\frac1n$, and the limit distribution is not normal.
1. Let $\bar X_n$ be the mean of a sample from $N(m,1)$ with the unknown parameter $m\in\mathbb{R}$, and let

   $$
   T_n=\bar X_n\ \text{ if }|\bar X_n|\geq n^{-1/4},\qquad T_n=0\ \text{ otherwise}.
   $$

   This sequence of estimators of $m$, *Hodges's estimator*, is asymptotically normal with the asymptotic variance $1$ for $m\neq0$, and $0$ for $m=0$. So at $m=0$ it is smaller than the
   inverse of the Fisher information. But for every $c\in\mathbb{R}$ and $m_n=\frac c{\sqrt n}$

   $$
   \liminf_{n\to\infty}\,n\,\mathbb{E}_{m_n}\big((T_n-m_n)^2\big)\geq c^2 ,
   $$

   while $n\,\mathbb{E}_m((\bar X_n-m)^2)=1$ for all $n$ and $m$.
:::

:::{prf:proof}
(1) The first claim is the central limit theorem, since $\operatorname{Var}(2X_1)=\frac{\theta^2}3$. The variables $U_i=X_i/\theta$ are uniformly distributed on $[0,1]$. By
{prf:ref}`ex-maximum-uniform-variables` $n(1-\max_iU_i)$ converges in distribution to a variable $E$ with the exponential distribution with the rate $1$, and $n(\theta-M_n)$ is $\theta$ times this variable. The
distribution of $\theta E$ is the exponential distribution with the rate $\frac1\theta$.

(2) If $m\neq0$, then almost surely $|\bar X_n|\geq n^{-1/4}$ for all large $n$, and so $T_n=\bar X_n$. Since $\sqrt n(\bar X_n-m)$ has the distribution $N(0,1)$, the claim follows from
{prf:ref}`thm-converging-together`. Let $m=m_n=\frac c{\sqrt n}$, and let $Z$ have the distribution $N(0,1)$. Then $\sqrt n\bar X_n$ has the distribution of $Z+c$. So
$P(T_n\neq0)=P(|Z+c|\geq n^{1/4})\to0$. For $c=0$ this gives $\sqrt nT_n\to0$ in probability. In general
$n\,\mathbb{E}_{m_n}((T_n-m_n)^2)\geq n\,m_n^2\,P(T_n=0)=c^2P(T_n=0)\to c^2$. The variance of $\bar X_n$ is $\frac1n$.
:::

So an estimator can have a smaller asymptotic variance than the bound of the information inequality at single points, at the cost of a large error near these points.

% history

Karl Pearson introduced the method of moments, as Cramér reports (p. 497 of {cite}`Cramer1946`).
In his paper of 1894 the two normal components of a mixture are determined from the first five
moments of the observations (§§5–6, pp. 80–82 of {cite}`Pearson1894`). Hall and Heyde's book
describes the method, which it traces to Pearson's system of distributions (Section 6.5 of
{cite}`HallHeyde1980`), and the equation of the method for exponential families is in the book of
Robert and Casella (Section 1.2 of {cite}`RobertCasella2004`).

Gauss used the method of maximum likelihood in particular cases, and Fisher introduced it as a
general method in 1912, as Cramér reports (p. 498 of {cite}`Cramer1946`). Fisher's paper of 1922
calls a number that is proportional to the probability of the observations the likelihood of the
parameter, and recommends the value with the largest likelihood (p. 310 and pp. 323–324 of
{cite}`Fisher1922`). Doob's paper of 1934 remarks that the proofs by Fisher and by Hotelling of
the validity of the method are not rigorous. It treats densities on the real line, and proves a
theorem on consistency and the asymptotic normality of consistent sequences of maximum likelihood
estimates (p. 766 and Theorems 5 and 6 of {cite}`Doob1934`). Cramér's book of 1946 proves for a
real parameter that the likelihood equation has a solution that is consistent and asymptotically
normal, by a method that it credits to Dugué (§33.3 of {cite}`Cramer1946`).

Wald's paper of 1949 reports a correction to Doob's theorem on consistency, and observes that
Cramér's result does not give the consistency of the maximum likelihood estimates (p. 595 of
{cite}`Wald1949Consistency`). It proves the consistency for a closed set of parameters in a
Euclidean space, by means of the strong law of large numbers and the expectations of the suprema
of the log-likelihood over small balls. The proof on this page follows this idea. Kiefer and
Wolfowitz's paper of 1956 has an example of mixtures of normal distributions in which the supremum
of the likelihood is infinite (§6 of {cite}`KieferWolfowitz1956`). Huber's paper of 1967 proves
consistency and asymptotic normality for the minimisers of general functions of the sample and the
parameter, also in the case that the true distribution does not belong to the model
{cite:p}`Huber1967`. Hall and Heyde treat maximum likelihood estimators for dependent observations
by means of martingales (Section 6.2 of {cite}`HallHeyde1980`).

Doob's paper of 1935 finds the limit distributions of functions of the first two moments of a
sample by a Taylor expansion, also in the case that the term of the first order vanishes. It says
that the $\delta$-method is well known in statistics (pp. 166–168 of {cite}`Doob1935`). Cramér's
book has the theorem for the moments of a sample (§28.4 of {cite}`Cramer1946`), and Billingsley's
book has the example of the reciprocal of the sample mean of an exponential distribution (Example
27.2 of {cite}`Billingsley1995`).

Kullback and Leibler's paper of 1951 defines the relative entropy of two equivalent probability
measures and proves that it is nonnegative {cite:p}`KullbackLeibler1951`. Polyanskiy and Wu's book
describes the method of maximum likelihood as the minimisation of a relative entropy, and sketches
the asymptotic normality (Section 29.3 of {cite}`PolyanskiyWu2024`). Chernoff's paper of 1956 is a
survey of the theory of large samples. It credits Hodges with an example of superefficiency, and
refers to Le Cam for the theory of this phenomenon (pp. 8–9 of {cite}`Chernoff1956`). In the book
of Bishop and Bishop maximum a posteriori estimates are introduced as a form of regularisation
(Section 2.6.2 of {cite}`BishopBishop2024`).

% formalisation-note

The formalisation links on this page point to Mathlib for the relative entropy, which is defined in the file `KullbackLeibler/Basic.lean` of the directory `Mathlib/InformationTheory` (by Rémy Degenne and Lorenzo Luccioli), and to Tau Ceti. There
the logarithm of a quotient of densities is in `TauCeti/MeasureTheory/Measure/LogLikelihoodRatio.lean`, the relative entropy on a finite set is in `TauCeti/InformationTheory/KullbackLeibler/Finite.lean`, and the delta method of the second order is in
`TauCeti/Statistics/Asymptotic/Euclidean/SecondOrderDeltaMethod.lean`, all by the Tau Ceti contributors. The consistency of minimum contrast estimators is in `TauCeti/Statistics/Estimation/MinContrast.lean` (by Claude).
