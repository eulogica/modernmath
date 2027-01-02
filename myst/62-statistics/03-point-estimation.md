(sec-point-estimation)=
# Point estimation

Point estimation is the part of statistics in which an unknown parameter of a probability distribution is estimated by a number that is
computed from the observations. The quality of an estimator is measured by its bias, which is its systematic error, and by its mean squared
error.

For example, a coin shows heads with an unknown probability $p$. It is tossed $n$ times, independently, and $K$ is the number of heads. The
relative frequency $T=\frac Kn$ has the expectation $p$ for every $p$, so it has no systematic error, and its mean squared error is its
variance $\frac{p(1-p)}n$. The estimator $T'=\frac{K+1}{n+2}$ has the expectation $\frac{np+1}{n+2}$, so it is too large on the average for
$p<\frac12$, and too small for $p>\frac12$. Its mean squared error is the sum of its variance and of the square of its systematic error, which
is $\frac{np(1-p)+(1-2p)^2}{(n+2)^2}$. For $n=10$ and $p=\frac12$ the two errors are $\frac1{40}=0.025$ for $T$ and
$\frac{2.5}{144}\approx0.017$ for $T'$; for $p=0$ they are $0$ and $\frac1{144}$. So neither estimator is better than the other one for all
$p$. Among the estimators without a systematic error there is a best one, and it is $T$ ({prf:ref}`ex-umvu-estimators`).

This page contains, as its main results, the Fisher–Neyman factorisation theorem, which finds the statistics that contain all the
information of the data on the parameter ({prf:ref}`thm-fisher-neyman-factorisation`); the Rao–Blackwell theorem, which improves an
estimator by means of such a statistic ({prf:ref}`thm-rao-blackwell`); the Lehmann–Scheffé theorem on unbiased estimators of smallest
variance ({prf:ref}`thm-lehmann-scheffe`); and the information inequality, or Cramér–Rao inequality, a lower bound for the variance of an
estimator ({prf:ref}`thm-information-inequality`).

It also contains the definitions of statistical models ({prf:ref}`def-statistical-model`), of the bias and the mean squared error
({prf:ref}`def-bias-and-mean-squared-error`), of sufficient statistics ({prf:ref}`def-sufficient-statistic`), and of complete
statistics ({prf:ref}`def-complete-statistic`), with examples ({prf:ref}`ex-comparison-of-estimators`
and {prf:ref}`ex-sufficient-and-complete-statistics`); the conditional expectation given a sufficient statistic
({prf:ref}`lem-conditional-expectation-given-a-sufficient-statistic`); the unbiased estimators of uniformly minimum variance
({prf:ref}`def-umvu-estimator`) with a criterion ({prf:ref}`prop-covariance-criterion-umvu`) and examples
({prf:ref}`ex-umvu-estimators`); the Fisher information ({prf:ref}`def-fisher-information`) with its rules
({prf:ref}`prop-rules-for-fisher-information`); efficient estimators ({prf:ref}`def-efficient-estimator` and
{prf:ref}`ex-efficient-estimators`); and the bias of Bayes estimators ({prf:ref}`prop-bayes-estimators-are-biased`).

The maximum likelihood estimators and the method of moments are on the page on maximum likelihood ([](#sec-maximum-likelihood)).

(sec-pe-estimators)=
## Estimators

:::{prf:definition} Statistical models, statistics, and estimators
:label: def-statistical-model

A *statistical model* is a family $(P_\theta)_{\theta\in\Theta}$ of probability measures on a measurable space $(X,\mathcal{A})$ with a
nonempty index set $\Theta$, the *parameter space*. Expectations, variances, and covariances with respect to $P_\theta$ are written
$\mathbb{E}_\theta$, $\operatorname{Var}_\theta$, and $\operatorname{Cov}_\theta$.

1. The parameter is *identifiable* if $P_\theta\neq P_{\theta'}$ for $\theta\neq\theta'$.
1. The *model of a sample* of size $n$ is the family of the product measures $P_\theta^{\otimes n}$ on $X^n$. If $P_\theta$ is a
   distribution on $\mathbb{R}$, then the coordinates $X_1,\dots,X_n$ are a sample from $P_\theta$.
1. A *statistic* is a measurable map $T$ from $X$ to a measurable space. Let $g\colon\Theta\to\mathbb{R}$ be a function. An
   *estimator* of $g(\theta)$ is a statistic with values in $\mathbb{R}$ whose value is used as an estimate of $g(\theta)$.
1. The model is *dominated* if there is a $\sigma$-finite measure $\nu$ on $X$ such that every $P_\theta$ has a density $p_\theta$
   with respect to $\nu$. We choose $p_\theta$ with finite values.

An assertion holds *almost surely for the model* if for every $\theta\in\Theta$ it holds $P_\theta$-almost surely.
:::

:::{prf:definition} Bias and mean squared error
:label: def-bias-and-mean-squared-error

Let $T$ be an estimator of $g(\theta)$ that is integrable with respect to every $P_\theta$. Its *bias* is the function
$b(\theta)=\mathbb{E}_\theta(T)-g(\theta)$. The estimator is *unbiased* if $b(\theta)=0$ for every $\theta\in\Theta$. Its *mean
squared error* is
$$
\mathbb{E}_\theta\big((T-g(\theta))^2\big)=\operatorname{Var}_\theta(T)+b(\theta)^2 ,
$$
where both sides are $\infty$ if $T$ is not square integrable.
:::

The equation is {prf:ref}`prop-rules-for-variance`(4). The mean squared error is the risk of the estimator for the squared loss
({prf:ref}`def-decision-problem`).

:::{prf:example} Comparison of estimators
:label: ex-comparison-of-estimators

1. Let $X_1,\dots,X_n$ be a sample from $N(m,v)$ with $n\geq2$, where $m\in\mathbb{R}$ and $v>0$ are unknown, and let
   $Q=\sum_i(X_i-\bar X_n)^2$. For $c>0$ the estimator $cQ$ of $v$ has the bias $((n-1)c-1)v$ and the mean squared error

   $$
   v^2\big(2(n-1)c^2+((n-1)c-1)^2\big) .
   $$

   It is unbiased only for $c=\frac1{n-1}$, with the mean squared error $\frac{2v^2}{n-1}$. For $c=\frac1n$ the mean squared error is
   $\frac{(2n-1)v^2}{n^2}$. It is smallest for $c=\frac1{n+1}$, where it is $\frac{2v^2}{n+1}$.
1. Let $X_1,\dots,X_n$ be a sample from the uniform distribution on $[0,\theta]$ with $\theta>0$ unknown, and let
   $M=\max(X_1,\dots,X_n)$. Then $2\bar X_n$ and $\frac{n+1}nM$ are unbiased estimators of $\theta$, with the variances

   $$
   \frac{\theta^2}{3n}\qquad\text{and}\qquad\frac{\theta^2}{n(n+2)} .
   $$

1. Let $X_1,\dots,X_n$ be a sample from the Bernoulli distribution with the unknown parameter $p\in(0,1)$. A function $g$ on $(0,1)$ has an
   unbiased estimator if and only if it is a polynomial function of degree at most $n$. So there are no unbiased estimators of $\frac1p$ and of
   $\sqrt p$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-normal-samples`(2) $Q/v$ has the chi-squared distribution with $n-1$ degrees of freedom. So $\mathbb{E}(Q)=(n-1)v$
and $\operatorname{Var}(Q)=2(n-1)v^2$. This gives the bias and the mean squared error. The quadratic polynomial in $c$ has the derivative
$4(n-1)c+2(n-1)((n-1)c-1)=2(n-1)((n+1)c-1)$, which is $0$ for $c=\frac1{n+1}$.

(2) We have $\mathbb{E}(X_1)=\frac\theta2$ and $\operatorname{Var}(X_1)=\frac{\theta^2}{12}$, which gives the claims on $2\bar X_n$. For
$0\leq x\leq\theta$ we have $P(M\leq x)=\big(\frac x\theta\big)^n$. So $M$ has the density $nx^{n-1}\theta^{-n}$ on $[0,\theta]$, and
$\mathbb{E}(M)=\frac{n\theta}{n+1}$ and $\mathbb{E}(M^2)=\frac{n\theta^2}{n+2}$. Hence the variance of $\frac{n+1}nM$ is
$\theta^2\big(\frac{(n+1)^2}{n(n+2)}-1\big)=\frac{\theta^2}{n(n+2)}$.

(3) The expectation of an estimator $T$ is the sum of the numbers $T(x)\,p^k(1-p)^{n-k}$ over all $x\in\{0,1\}^n$, where $k=\sum_ix_i$. This is
a polynomial in $p$ of degree at most $n$. Conversely, $X_1\cdots X_j$ has the expectation $p^j$ for $0\leq j\leq n$. The functions $\frac1p$
and $\sqrt p$ on $(0,1)$ are not polynomial functions: the first one is unbounded, and the square of a polynomial has an even degree, so it
is not $p$.
:::

(sec-pe-sufficiency)=
## Sufficient statistics

Let $(P_\theta)_{\theta\in\Theta}$ be a statistical model on $(X,\mathcal{A})$. A statistic is sufficient if the distribution of the data under
the condition of a known value of the statistic does not depend on the parameter. So the rest of the data gives no further information on the
parameter.

:::{prf:definition} Sufficient statistic
:label: def-sufficient-statistic

A statistic $T\colon X\to Y$ is *sufficient* for the model if for every $A\in\mathcal{A}$ there is a measurable function
$h_A\colon Y\to[0,1]$ such that for every $\theta\in\Theta$
$$
P_\theta(A\mid T)=h_A\circ T\qquad P_\theta\text{-almost surely}.
$$
In other words, $P_\theta(A\cap T^{-1}(B))=\int_{T^{-1}(B)}h_A\circ T\,dP_\theta$ for every measurable set $B\subseteq Y$ and every $\theta$.
:::

:::{prf:lemma} Conditional expectation given a sufficient statistic
:label: lem-conditional-expectation-given-a-sufficient-statistic

Let $T\colon X\to Y$ be a sufficient statistic, and let $f\colon X\to\mathbb{R}$ be a measurable function that is integrable with respect to
every $P_\theta$. There is a measurable function $\hat f\colon Y\to\mathbb{R}$ such that $\mathbb{E}_\theta(f\mid T)=\hat f\circ T$
$P_\theta$-almost surely for every $\theta\in\Theta$.
:::

:::{prf:proof}
For a simple function $f=\sum_kc_k1_{A_k}$ we take $\hat f=\sum_kc_kh_{A_k}$. Let $f\geq0$. There are simple functions $f_k$ with
$0\leq f_1\leq f_2\leq\dots$ and $f_k\to f$. By {prf:ref}`thm-conditional-expectation-nonnegative`(3) the functions $\hat f_k\circ T$ converge $P_\theta$-almost surely to $\mathbb{E}_\theta(f\mid T)$, for every $\theta$. Let $\hat f(y)$
be the limit of the sequence $(\hat f_k(y))$ if it exists in $\mathbb{R}$, and $0$ otherwise. This function is measurable and does not depend on
$\theta$. In general we subtract the functions for the negative part of $f$ from those for the positive part.
:::

For a dominated model sufficiency can be seen from the densities.

:::{prf:theorem} Fisher–Neyman factorisation theorem
:label: thm-fisher-neyman-factorisation

Let the model be dominated by the $\sigma$-finite measure $\nu$, with the densities $p_\theta$, and let $T\colon X\to Y$ be a statistic. The
following are equivalent:

- (a) $T$ is sufficient;
- (b) there are measurable functions $h\colon X\to[0,\infty)$ and $g_\theta\colon Y\to[0,\infty)$ for $\theta\in\Theta$ such that for every
   $\theta\in\Theta$

   $$
   p_\theta(x)=g_\theta(T(x))\,h(x)\qquad\text{for }\nu\text{-almost every }x\in X .
   $$
:::

:::{prf:proof}
*Step 1.* We show that there are $\theta_1,\theta_2,\dots\in\Theta$ such that every $P_\theta$ is absolutely continuous with respect to
$\lambda=\sum_{i\geq1}2^{-i}P_{\theta_i}$. By {prf:ref}`prop-strictly-positive-integrable-function` there is a finite measure $\nu'$ with
the same null sets as $\nu$. For a countable set $D\subseteq\Theta$ let $S_D=\bigcup_{\theta\in D}\{p_\theta>0\}$, and let $s$ be the supremum
of the numbers $\nu'(S_D)$. It is attained: if $\nu'(S_{D_k})\to s$, then $D_0=\bigcup_kD_k$ has this property. We may assume that $D_0$ is not
empty, and we choose a sequence $(\theta_i)$ with $D_0=\{\theta_1,\theta_2,\dots\}$. The measure $\lambda$ has the density
$q=\sum_i2^{-i}p_{\theta_i}$ with respect to $\nu$, and $\{q>0\}=S_{D_0}$. Let $\theta\in\Theta$. Since $\nu'(S_{D_0\cup\{\theta\}})\leq s$, the
set $\{p_\theta>0\}\setminus S_{D_0}$ is a null set of $\nu$. So $p_\theta=0$ $\nu$-almost everywhere on $\{q=0\}$. Since $\int q\,d\nu=1$, $q$ is
finite $\nu$-almost everywhere, and we change it on a null set to make it finite. Then $P_\theta$ has the density $p_\theta/q$ with respect to
$\lambda$, where the quotient is $0$ if $q=0$.

*Step 2.* Let $T$ be sufficient, and let $h_A$ be as in {prf:ref}`def-sufficient-statistic`. For all $A\in\mathcal{A}$ and all
measurable sets $B\subseteq Y$
$$
\lambda(A\cap T^{-1}(B))=\sum_{i\geq1}2^{-i}\int_{T^{-1}(B)}h_A\circ T\,dP_{\theta_i}=\int_{T^{-1}(B)}h_A\circ T\,d\lambda .
$$
So $h_A\circ T$ is the conditional probability $\lambda(A\mid T)$. Let $f_\theta=p_\theta/q$ be the density of $P_\theta$ with respect to
$\lambda$. The conditional expectation of $f_\theta$ given $T$ with respect to $\lambda$ has the form $g_\theta\circ T$ with a measurable function
$g_\theta\colon Y\to[0,\infty)$ ({prf:ref}`prop-conditional-expectation-given-a-map`). By {prf:ref}`thm-conditional-expectation-nonnegative`
we can take functions of $T$ out of the conditional expectation with respect to $\lambda$, and so for every $A\in\mathcal{A}$
$$
P_\theta(A)=\int h_A(T)\,dP_\theta=\int h_A(T)f_\theta\,d\lambda=\int h_A(T)\,g_\theta(T)\,d\lambda=\int_Ag_\theta(T)\,d\lambda .
$$
Hence $P_\theta$ has the density $g_\theta\circ T$ with respect to $\lambda$, and the density $(g_\theta\circ T)\,q$ with respect to $\nu$. By
{prf:ref}`thm-uniqueness-of-densities` $p_\theta=(g_\theta\circ T)\,q$ $\nu$-almost everywhere. This is (b) with $h=q$.

*Step 3.* Let (b) hold. Let $G=\sum_i2^{-i}g_{\theta_i}$, a measurable function $Y\to[0,\infty]$. Then $q=(G\circ T)\,h$ $\nu$-almost
everywhere. Since $0<q<\infty$ $\lambda$-almost everywhere, also $h>0$ and $0<G\circ T<\infty$ hold $\lambda$-almost everywhere, and there
$p_\theta/q=g_\theta(T)/G(T)$. Let $k_\theta=g_\theta/G$ where $0<G<\infty$, and $k_\theta=0$ elsewhere. Then $P_\theta$ has the density
$k_\theta\circ T$ with respect to $\lambda$. For $A\in\mathcal{A}$ let $h_A\colon Y\to[0,1]$ be a measurable function with
$h_A\circ T=\lambda(A\mid T)$. For every measurable set $B\subseteq Y$
$$
\begin{aligned}
P_\theta(A\cap T^{-1}(B))&=\int_{T^{-1}(B)}1_A\,k_\theta(T)\,d\lambda=\int_{T^{-1}(B)}h_A(T)\,k_\theta(T)\,d\lambda\\
&=\int_{T^{-1}(B)}h_A(T)\,dP_\theta .
\end{aligned}
$$
So $P_\theta(A\mid T)=h_A\circ T$ for every $\theta$.
:::

:::{prf:definition} Complete statistic
:label: def-complete-statistic

A statistic $T\colon X\to Y$ is *complete* for the model if the following holds for every measurable function $u\colon Y\to\mathbb{R}$: if
$u(T)$ is integrable with $\mathbb{E}_\theta(u(T))=0$ for every $\theta\in\Theta$, then $u(T)=0$ almost surely for the model.
:::

So a statistic is complete if two different functions of it, up to almost sure equality, never have the same expectation for all parameters.

:::{prf:example} Sufficient and complete statistics
:label: ex-sufficient-and-complete-statistics

Let $n\geq1$, and let $X_1,\dots,X_n$ be a sample.

1. For the Bernoulli distributions with the parameters $p\in(0,1)$ the statistic $T=X_1+\dots+X_n$ is sufficient and complete.
1. For the Poisson distributions with the parameters $\lambda>0$ the statistic $T=X_1+\dots+X_n$ is sufficient and complete.
1. For the uniform distributions on $[0,\theta]$ with $\theta>0$ the statistic $T=\max(X_1,\dots,X_n)$ is sufficient and complete.
1. For the normal distributions $N(m,v)$ with $m\in\mathbb{R}$ and $v>0$ the statistic $\big(\sum_iX_i,\sum_iX_i^2\big)$ is sufficient, and if
   $n\geq2$ then so is $(\bar X_n,S_n^2)$.
1. For every model of a sample the whole sample $(X_1,\dots,X_n)$ is sufficient. In the case of (1) it is not complete for $n\geq2$.
:::

:::{prf:proof}
(1) For $x\in\{0,1\}^n$ with $t=\sum_ix_i$ the probability of $x$ is $p^t(1-p)^{n-t}$, a function of $t$. So $T$ is sufficient by
{prf:ref}`thm-fisher-neyman-factorisation` for the counting measure. In fact all sequences with the sum $t$ have the same probability
$1/\binom nt$ under the condition $T=t$. Let $\sum_{k=0}^nu(k)\binom nkp^k(1-p)^{n-k}=0$ for all $p\in(0,1)$. We divide by $(1-p)^n$ and put
$r=\frac p{1-p}$. Then $\sum_ku(k)\binom nkr^k=0$ for all $r>0$, and so $u(0)=\dots=u(n)=0$.

(2) The probability of $x\in\mathbb{N}^n$ is $e^{-n\lambda}\lambda^{t}\prod_i\frac1{x_i!}$ with $t=\sum_ix_i$, so $T$ is sufficient. Its
distribution is the Poisson distribution with the parameter $n\lambda$. If $\sum_{k\geq0}u(k)e^{-n\lambda}\frac{(n\lambda)^k}{k!}=0$ for all
$\lambda>0$, with absolutely convergent series, then the power series $\sum_k\frac{u(k)}{k!}z^k$ converges everywhere and vanishes for $z>0$. So
all its coefficients are $0$.

(3) The density of the sample with respect to Lebesgue measure on $[0,\infty)^n$ is $\theta^{-n}$ if $\max_ix_i\leq\theta$, and $0$ otherwise. So
$T$ is sufficient. It has the density $nt^{n-1}\theta^{-n}$ on $[0,\theta]$ ({prf:ref}`ex-comparison-of-estimators`(2)). Let
$\int_0^\theta u(t)\,t^{n-1}\,dt=0$ for all $\theta>0$. Then the positive and the negative part of $u(t)t^{n-1}$ have the same integral over every
interval $(a,b]$ with $0\leq a<b$. By {prf:ref}`thm-uniqueness-of-measures` they are densities of the same measure on $(0,\infty)$, and so
they are equal almost everywhere ({prf:ref}`thm-uniqueness-of-densities`). Hence $u(t)t^{n-1}=0$, and $u(t)=0$, for almost every $t>0$.

(4) The density of the sample is
$$
(2\pi v)^{-n/2}\exp\Big(-\frac1{2v}\Big(\sum_{i=1}^nx_i^2-2m\sum_{i=1}^nx_i+nm^2\Big)\Big),
$$
a function of $\sum_ix_i$ and $\sum_ix_i^2$. For $n\geq2$ these two numbers are functions of $\bar x$ and $s^2(x)$ by
{prf:ref}`prop-sums-of-squares`(2).

(5) For the identity map $T$ we can take $h_A=1_A$. In the case of (1) the function $x_1-x_2$ has the expectation $0$ for all $p$, and it is not
$0$ almost surely.
:::

The statistics in (4) are complete as well; this is a case of the theorem on exponential families
({prf:ref}`thm-completeness-of-exponential-families`).

:::{prf:theorem} Rao–Blackwell theorem
:label: thm-rao-blackwell

Let $T\colon X\to Y$ be a sufficient statistic, and let $U$ be an estimator of $g(\theta)$ that is integrable with respect to every $P_\theta$. Let
$\hat U\colon Y\to\mathbb{R}$ be a measurable function with $\mathbb{E}_\theta(U\mid T)=\hat U(T)$ for every $\theta\in\Theta$. Then $\hat U(T)$
is an estimator of $g(\theta)$ with the same bias as $U$, and for every $\theta\in\Theta$ the following hold.

1. $\mathbb{E}_\theta\big((\hat U(T)-g(\theta))^2\big)\leq\mathbb{E}_\theta\big((U-g(\theta))^2\big)$. If the right side is finite, then
   equality holds if and only if $U=\hat U(T)$ $P_\theta$-almost surely.
1. If $\ell\colon\mathbb{R}\to[0,\infty)$ is a convex function, then
   $\mathbb{E}_\theta\big(\ell(\hat U(T))\big)\leq\mathbb{E}_\theta\big(\ell(U)\big)$.
:::

:::{prf:proof}
The function $\hat U$ exists by {prf:ref}`lem-conditional-expectation-given-a-sufficient-statistic`, and it does not depend on $\theta$. Since
$\mathbb{E}_\theta(\hat U(T))=\mathbb{E}_\theta(U)$, the bias is the same.

(2) We may assume that the right side is finite. The function $\ell$ is continuous, since it is convex on $\mathbb{R}$
({prf:ref}`thm-convex-one-sided-derivatives`(3)). By Jensen's inequality for conditional expectations ({prf:ref}`thm-conditional-jensen`)
$\ell(\hat U(T))\leq\mathbb{E}_\theta(\ell(U)\mid T)$ almost surely. We take the expectation.

(1) The inequality is (2) with $\ell(y)=(y-g(\theta))^2$. Let the right side be finite. Then $U$ is square integrable, and by
{prf:ref}`thm-conditional-expectation-projection`(2) the variable $U-\hat U(T)$ is orthogonal in $L^2(P_\theta)$ to all square integrable
functions of $T$, in particular to $\hat U(T)-g(\theta)$. Hence
$$
\mathbb{E}_\theta\big((U-g(\theta))^2\big)=\mathbb{E}_\theta\big((\hat U(T)-g(\theta))^2\big)+\mathbb{E}_\theta\big((U-\hat U(T))^2\big) .
$$
:::

So for the squared loss one can restrict attention to estimators that are functions of a sufficient statistic.

(sec-pe-umvu)=
## Unbiased estimators of minimum variance

:::{prf:definition} Uniformly minimum variance unbiased estimator
:label: def-umvu-estimator

Let $\mathcal{U}$ be the set of the unbiased estimators $U$ of $g(\theta)$ with $\operatorname{Var}_\theta(U)<\infty$ for every
$\theta\in\Theta$. An estimator $T\in\mathcal{U}$ has *uniformly minimum variance* among the unbiased estimators of $g(\theta)$, and is called
a *UMVU estimator*, if $\operatorname{Var}_\theta(T)\leq\operatorname{Var}_\theta(U)$ for every $U\in\mathcal{U}$ and every
$\theta\in\Theta$.
:::

:::{prf:proposition} Covariance criterion and uniqueness
:label: prop-covariance-criterion-umvu

Let $\mathcal{Z}$ be the set of the statistics $Z$ with values in $\mathbb{R}$ such that $\mathbb{E}_\theta(Z)=0$ and
$\mathbb{E}_\theta(Z^2)<\infty$ for every $\theta\in\Theta$. Let $T$ be an unbiased estimator of $g(\theta)$ with
$\operatorname{Var}_\theta(T)<\infty$ for every $\theta\in\Theta$.

1. $T$ is a UMVU estimator if and only if $\operatorname{Cov}_\theta(T,Z)=0$ for every $Z\in\mathcal{Z}$ and every $\theta\in\Theta$.
1. Two UMVU estimators of $g(\theta)$ are equal almost surely for the model.
1. If $T_1$ and $T_2$ are UMVU estimators of $g_1(\theta)$ and $g_2(\theta)$, and $a_1$ and $a_2$ are real numbers, then $a_1T_1+a_2T_2$ is a
   UMVU estimator of $a_1g_1(\theta)+a_2g_2(\theta)$.
:::

:::{prf:proof}
(1) Let $T$ be a UMVU estimator, $Z\in\mathcal{Z}$, and $\theta\in\Theta$. For every real number $c$ the estimator $T+cZ$ is unbiased with finite
variances. So $0\leq\operatorname{Var}_\theta(T+cZ)-\operatorname{Var}_\theta(T)=2c\operatorname{Cov}_\theta(T,Z)+c^2\operatorname{Var}_\theta(Z)$
for all $c$, and therefore $\operatorname{Cov}_\theta(T,Z)=0$. Conversely, let the condition hold, and let $U\in\mathcal{U}$. Then
$U-T\in\mathcal{Z}$, and $\operatorname{Var}_\theta(U)=\operatorname{Var}_\theta(T)+\operatorname{Var}_\theta(U-T)\geq\operatorname{Var}_\theta(T)$.

(2) Let $T$ and $T'$ be UMVU estimators of $g(\theta)$, and let $Z=T-T'$. By (1)
$\operatorname{Var}_\theta(Z)=\operatorname{Cov}_\theta(T,Z)-\operatorname{Cov}_\theta(T',Z)=0$, and $\mathbb{E}_\theta(Z)=0$. So $Z=0$
$P_\theta$-almost surely.

(3) The covariance is linear in the first variable. So the claim follows from (1).
:::

:::{prf:theorem} Lehmann–Scheffé theorem
:label: thm-lehmann-scheffe

Let $T\colon X\to Y$ be a sufficient and complete statistic, and let $g(\theta)$ have an unbiased estimator.

1. There is a measurable function $\varphi\colon Y\to\mathbb{R}$ such that $\varphi(T)$ is an unbiased estimator of $g(\theta)$. If $\psi(T)$ is
   another one, then $\varphi(T)=\psi(T)$ almost surely for the model.
1. If $U$ is an unbiased estimator of $g(\theta)$, then $\varphi(T)=\mathbb{E}_\theta(U\mid T)$ and
   $\operatorname{Var}_\theta(\varphi(T))\leq\operatorname{Var}_\theta(U)$ for every $\theta\in\Theta$. If $\operatorname{Var}_\theta(U)$ is finite,
   then equality holds only if $U=\varphi(T)$ $P_\theta$-almost surely.
1. If $\operatorname{Var}_\theta(\varphi(T))<\infty$ for every $\theta\in\Theta$, then $\varphi(T)$ is a UMVU estimator of $g(\theta)$.
:::

:::{prf:proof}
(1) Let $U$ be an unbiased estimator of $g(\theta)$. By the Rao–Blackwell theorem ({prf:ref}`thm-rao-blackwell`) $\hat U(T)$ is unbiased, and
we can take $\varphi=\hat U$. If $\varphi(T)$ and $\psi(T)$ are unbiased, then $(\varphi-\psi)(T)$ has the expectation $0$ for every $\theta$. Since
$T$ is complete, it is $0$ almost surely for the model.

(2) By (1) $\varphi(T)=\hat U(T)=\mathbb{E}_\theta(U\mid T)$ for every unbiased estimator $U$. The claims are
{prf:ref}`thm-rao-blackwell`(1), since the mean squared error of an unbiased estimator is its variance. (3) follows from (2).
:::

So there are two ways to find the best unbiased estimator: one guesses a function of $T$ with the right expectation, or one computes
$\mathbb{E}_\theta(U\mid T)$ for some simple unbiased estimator $U$.

:::{prf:example} Unbiased estimators of minimum variance
:label: ex-umvu-estimators

Let $X_1,\dots,X_n$ be a sample.

1. For the Bernoulli distributions with the parameters $p\in(0,1)$ the sample mean $\bar X_n$ is the UMVU estimator of $p$, and for $n\geq2$ the
   sample variance $S_n^2=\frac n{n-1}\bar X_n(1-\bar X_n)$ is the UMVU estimator of $p(1-p)$.
1. For the Poisson distributions with the parameters $\lambda>0$ the sample mean $\bar X_n$ is the UMVU estimator of $\lambda$. Let $n\geq2$. The
   UMVU estimator of $e^{-\lambda}$, the probability of the value $0$, is

   $$
   \Big(1-\frac1n\Big)^{X_1+\dots+X_n},
   $$

   with the variance $e^{-2\lambda}(e^{\lambda/n}-1)$.
1. For the uniform distributions on $[0,\theta]$ with $\theta>0$ the UMVU estimator of $\theta$ is $\frac{n+1}n\max(X_1,\dots,X_n)$.
:::

:::{prf:proof}
By {prf:ref}`thm-lehmann-scheffe` and {prf:ref}`ex-sufficient-and-complete-statistics` it is enough that the estimators are unbiased with
finite variance and functions of the sum or of the maximum.

(1) The mean and the variance of the Bernoulli distribution are $p$ and $p(1-p)$, and so the estimators are unbiased by
{prf:ref}`thm-moments-of-sample-variance`. Since $X_i^2=X_i$, {prf:ref}`prop-sums-of-squares`(2) gives
$(n-1)S_n^2=n\bar X_n-n\bar X_n^2$.

(2) The first claim follows in the same way. The sum $T=X_1+\dots+X_n$ has the Poisson distribution with the parameter $n\lambda$. So
$\mathbb{E}(a^T)=e^{n\lambda(a-1)}$ for $a>0$ by {prf:ref}`thm-sums-of-poisson-variables`(1). For $a=1-\frac1n$ this is $e^{-\lambda}$, and
$\mathbb{E}(a^{2T})=e^{n\lambda(a^2-1)}=e^{-2\lambda+\lambda/n}$.

(3) This is {prf:ref}`ex-comparison-of-estimators`(2).
:::

In (2) the estimator is the conditional expectation of $1_{\{X_1=0\}}$ given $T$, which is an unbiased estimator of $e^{-\lambda}$ as well.

(sec-pe-fisher-information)=
## Fisher information

:::{prf:definition} Score and Fisher information
:label: def-fisher-information

Let $\Theta\subseteq\mathbb{R}^d$ be open, and let the model $(P_\theta)_{\theta\in\Theta}$ be dominated by the $\sigma$-finite measure $\nu$ with the
densities $p_\theta$. Suppose that there is a null set $N$ of $\nu$ such that the function $\theta\mapsto p_\theta(x)$ is differentiable on $\Theta$ for
every $x\in X\setminus N$. The gradient with respect to $\theta$ is denoted by $\nabla$.

1. The *score* at $\theta$ is the map $s_\theta\colon X\to\mathbb{R}^d$ with

   $$
   s_\theta(x)=\nabla\log p_\theta(x)=\frac{\nabla p_\theta(x)}{p_\theta(x)}\qquad\text{if }x\notin N\text{ and }p_\theta(x)>0,
   $$

   and $s_\theta(x)=0$ otherwise.
1. The model is *regular* at $\theta$ if $\mathbb{E}_\theta(|s_\theta|^2)<\infty$ and $\int\nabla p_\theta\,d\nu=0$. Then the *Fisher
   information* at $\theta$ is the symmetric $d\times d$ matrix $I(\theta)$ with the entries

   $$
   I(\theta)_{jk}=\mathbb{E}_\theta\big((s_\theta)_j(s_\theta)_k\big) .
   $$
:::

If $x\notin N$ and $p_\theta(x)=0$, then the function $\eta\mapsto p_\eta(x)\geq0$ has a minimum at $\theta$, and so $\nabla p_\theta(x)=0$. Hence
$\nabla p_\theta=p_\theta s_\theta$ $\nu$-almost everywhere, and $\nabla p_\theta$ is $\nu$-integrable if $\mathbb{E}_\theta(|s_\theta|^2)<\infty$. The
condition $\int\nabla p_\theta\,d\nu=0$ says that the equation $\int p_\theta\,d\nu=1$ may be differentiated under the integral sign. By
{prf:ref}`thm-integrals-with-parameter` it holds if every partial derivative of $p_\eta(x)$ is bounded, for all $\eta$ in a neighbourhood of
$\theta$, by a $\nu$-integrable function of $x$ that does not depend on $\eta$.

:::{prf:proposition} Rules for the Fisher information
:label: prop-rules-for-fisher-information

Let the model $(P_\theta)_{\theta\in\Theta}$ be regular at $\theta\in\Theta$.

1. $\mathbb{E}_\theta(s_\theta)=0$. So $I(\theta)$ is the matrix of the covariances of the coordinates of the score, and it is positive
   semidefinite.
1. Let $(Q_\theta)_{\theta\in\Theta}$ be another model with the same parameter space that is regular at $\theta$, with the Fisher information $J(\theta)$. Then
   the model $(P_\theta\otimes Q_\theta)_{\theta\in\Theta}$ is regular at $\theta$ with the Fisher information $I(\theta)+J(\theta)$. So the model of a
   sample of size $n$ has the Fisher information $n\,I(\theta)$.
1. Suppose that $p_\eta(x)>0$ for all $\eta\in\Theta$ and $x\notin N$, that $\eta\mapsto p_\eta(x)$ has second partial derivatives at $\theta$ for
   $x\notin N$, and that these are $\nu$-integrable functions of $x$ with $\int\partial_j\partial_kp_\theta\,d\nu=0$ for all $j,k$. Then

   $$
   I(\theta)_{jk}=-\mathbb{E}_\theta\big(\partial_j\partial_k\log p_\theta\big) .
   $$

1. Let $H\subseteq\mathbb{R}^k$ be open, let $\varphi\colon H\to\Theta$ be differentiable, and let $\varphi(\eta)=\theta$. Then the model
   $(P_{\varphi(\zeta)})_{\zeta\in H}$ is regular at $\eta$ with the Fisher information $D\varphi(\eta)^{\mathsf T}I(\theta)\,D\varphi(\eta)$.
:::

:::{prf:proof}
(1) $\mathbb{E}_\theta(s_\theta)=\int s_\theta p_\theta\,d\nu=\int\nabla p_\theta\,d\nu=0$. The last claim is
{prf:ref}`thm-variance-of-sums`(1).

(2) Let $q_\theta$ be the densities of $Q_\theta$ with respect to $\kappa$, and $r_\theta$ the score. The density of $P_\theta\otimes Q_\theta$ with
respect to $\nu\otimes\kappa$ is $p_\theta(x)q_\theta(y)$. Outside a null set it is differentiable in $\theta$, with the gradient
$q_\theta(y)\nabla p_\theta(x)+p_\theta(x)\nabla q_\theta(y)=p_\theta(x)q_\theta(y)(s_\theta(x)+r_\theta(y))$. So the score is
$s_\theta(x)+r_\theta(y)$ almost surely with respect to $P_\theta\otimes Q_\theta$. It is square integrable with the expectation $0$, and the integral of
the gradient is $0$. Since the two summands are independent, the matrix of the covariances of the sum is $I(\theta)+J(\theta)$. The last claim
follows by induction.

(3) For $x\notin N$ we have $\partial_j\partial_k\log p_\theta=\frac{\partial_j\partial_kp_\theta}{p_\theta}-(s_\theta)_j(s_\theta)_k$. We take the
expectation; the first term gives $\int\partial_j\partial_kp_\theta\,d\nu=0$.

(4) By the chain rule the density $p_{\varphi(\zeta)}(x)$ has at $\zeta=\eta$ the gradient $D\varphi(\eta)^{\mathsf T}\nabla p_\theta(x)$ for $x\notin N$.
So the score is $D\varphi(\eta)^{\mathsf T}s_\theta$, and the integral of the gradient is $0$.
:::

:::{prf:theorem} Information inequality, or Cramér–Rao inequality
:label: thm-information-inequality

Let $\Theta\subseteq\mathbb{R}^d$ be open, and let the model $(P_\theta)_{\theta\in\Theta}$ be regular at $\theta$ with an invertible Fisher information
$I(\theta)$. Let $T\colon X\to\mathbb{R}$ be a statistic with $\mathbb{E}_\theta(T^2)<\infty$ that is integrable with respect to $P_\eta$ for all
$\eta$ in a neighbourhood of $\theta$. Let $m(\eta)=\mathbb{E}_\eta(T)$, and suppose that the equation $m(\eta)=\int Tp_\eta\,d\nu$ may be differentiated
under the integral sign at $\theta$, that is, $m$ has partial derivatives at $\theta$, and $\nabla m(\theta)=\int T\,\nabla p_\theta\,d\nu$.

1. We have

   $$
   \operatorname{Var}_\theta(T)\geq\nabla m(\theta)\cdot I(\theta)^{-1}\nabla m(\theta),
   $$

   with equality if and only if $T=m(\theta)+I(\theta)^{-1}\nabla m(\theta)\cdot s_\theta$ $P_\theta$-almost surely.
1. Let $d=1$. Then $I(\theta)>0$, and

   $$
   \operatorname{Var}_\theta(T)\geq\frac{m'(\theta)^2}{I(\theta)},
   $$

   with equality if and only if $T=m(\theta)+\frac{m'(\theta)}{I(\theta)}\,s_\theta$ $P_\theta$-almost surely.
1. Let $d=1$, let $T$ be an estimator of $g(\theta)$ with the bias $b$, and let $g$ and $b$ be differentiable at $\theta$. Then

   $$
   \mathbb{E}_\theta\big((T-g(\theta))^2\big)\geq\frac{(g'(\theta)+b'(\theta))^2}{I(\theta)}+b(\theta)^2 .
   $$

   In particular $\operatorname{Var}_\theta(T)\geq g'(\theta)^2/I(\theta)$ if $T$ is unbiased.
:::

:::{prf:proof}
(1) Let $s=s_\theta$, and let $a=I(\theta)^{-1}\nabla m(\theta)$. By {prf:ref}`prop-rules-for-fisher-information`(1) $\mathbb{E}_\theta(s)=0$, and
so
$$
\operatorname{Cov}_\theta(T,a\cdot s)=\mathbb{E}_\theta(T\,a\cdot s)=\int T\,a\cdot\nabla p_\theta\,d\nu=a\cdot\nabla m(\theta) .
$$
Moreover $\operatorname{Var}_\theta(a\cdot s)=a\cdot I(\theta)a=a\cdot\nabla m(\theta)$. Hence
$$
\begin{aligned}
0\leq\operatorname{Var}_\theta(T-a\cdot s)&=\operatorname{Var}_\theta(T)-2a\cdot\nabla m(\theta)+a\cdot\nabla m(\theta)\\
&=\operatorname{Var}_\theta(T)-\nabla m(\theta)\cdot I(\theta)^{-1}\nabla m(\theta) .
\end{aligned}
$$
Equality holds if and only if $T-a\cdot s$ is $P_\theta$-almost surely equal to its expectation $m(\theta)$.

(2) is the case $d=1$ of (1); here $I(\theta)\geq0$ is invertible, so it is positive. (3) We have $m=g+b$, and the mean squared error is
$\operatorname{Var}_\theta(T)+b(\theta)^2$.
:::

For a sample of size $n$ the number $I(\theta)$ in these bounds is replaced by $n\,I(\theta)$
({prf:ref}`prop-rules-for-fisher-information`(2)). By {prf:ref}`thm-integrals-with-parameter` the condition on $T$ holds if there are a
neighbourhood of $\theta$ and a function $w\colon X\to[0,\infty)$ such that $|\partial_jp_\eta(x)|\leq w(x)$ for all $j$, all $\eta$ in this
neighbourhood, and almost every $x$, and such that $(1+|T|)w$ is $\nu$-integrable.

:::{prf:definition} Efficient estimator
:label: def-efficient-estimator

Let $\Theta\subseteq\mathbb{R}$ be open, let the model $(P_\theta)_{\theta\in\Theta}$ be regular at every $\theta\in\Theta$ with $I(\theta)>0$, and let
$g\colon\Theta\to\mathbb{R}$ be differentiable. Let $T$ be an unbiased estimator of $g(\theta)$ with $\operatorname{Var}_\theta(T)<\infty$ for every
$\theta\in\Theta$.

1. $T$ is *efficient* if $\operatorname{Var}_\theta(T)=g'(\theta)^2/I(\theta)$ for every $\theta\in\Theta$.
1. If $\operatorname{Var}_\theta(T)>0$, then the *efficiency* of $T$ at $\theta$ is the number
   $\frac{g'(\theta)^2}{I(\theta)\operatorname{Var}_\theta(T)}$.
:::

By {prf:ref}`thm-information-inequality`(3) the efficiency of $T$ at $\theta$ is at most $1$ if the equation $g(\eta)=\int Tp_\eta\,d\nu$ may be
differentiated under the integral sign at $\theta$.

:::{prf:example} Efficient estimators, and a model that is not regular
:label: ex-efficient-estimators

Let $X_1,\dots,X_n$ be a sample.

1. The Bernoulli distributions with $p\in(0,1)$ have the Fisher information $\frac1{p(1-p)}$, and the Poisson distributions with $\lambda>0$ have
   the Fisher information $\frac1\lambda$. In both cases $\bar X_n$ is an efficient estimator of the mean.
1. The exponential distributions with the rate $r>0$ have the Fisher information $\frac1{r^2}$. The sample mean $\bar X_n$ is an efficient
   estimator of $\frac1r$. For $n\geq3$ the estimator $(n-1)/(X_1+\dots+X_n)$ of $r$ is unbiased with the variance $\frac{r^2}{n-2}$, which is larger
   than the bound $\frac{r^2}n$.
1. The normal distributions $N(m,v)$ with a fixed variance $v>0$ and the parameter $m\in\mathbb{R}$ have the Fisher information $\frac1v$, and
   $\bar X_n$ is an efficient estimator of $m$. The distributions $N(m,v)$ with a fixed $m$ and the parameter $v>0$ have the Fisher information
   $\frac1{2v^2}$, and $\frac1n\sum_i(X_i-m)^2$ is an efficient estimator of $v$. The sample variance $S_n^2$, for $n\geq2$, has the efficiency
   $\frac{n-1}n$.
1. The uniform distributions on $[0,\theta]$ with $\theta>0$ have no densities $p_\theta$ with respect to Lebesgue measure that satisfy the
   hypothesis of {prf:ref}`def-fisher-information`. The unbiased estimator $\frac{n+1}n\max(X_1,\dots,X_n)$ of $\theta$ has the variance
   $\frac{\theta^2}{n(n+2)}$. So there is no number $c>0$ such that this variance is at least $\frac cn$ for all $n$.
:::

:::{prf:proof}
The densities are differentiable in the parameter, and $\int\nabla p_\theta\,d\nu=\mathbb{E}_\theta(s_\theta)$. So for the regularity we need only that
the score is square integrable with the expectation $0$.

(1) The scores are $\frac xp-\frac{1-x}{1-p}=\frac{x-p}{p(1-p)}$ and $\frac x\lambda-1=\frac{x-\lambda}\lambda$, with the expectation $0$ and the
variances $\frac1{p(1-p)}$ and $\frac1\lambda$. The variances of $\bar X_n$ are $\frac{p(1-p)}n$ and $\frac\lambda n$.

(2) The score is $\frac1r-x$, with the expectation $0$ and the variance $\frac1{r^2}$. The bound for $g(r)=\frac1r$ is
$\frac{r^{-4}}{nr^{-2}}=\frac1{nr^2}$, which is the variance of $\bar X_n$. The sum $T=X_1+\dots+X_n$ has the gamma distribution with the shape
parameter $n$ and the rate $r$. For $j\in\{1,2\}$ and $n>j$
$$
\mathbb{E}(T^{-j})=\frac{r^n}{\Gamma(n)}\int_0^\infty x^{n-j-1}e^{-rx}\,dx=\frac{r^j\,\Gamma(n-j)}{\Gamma(n)} .
$$
So $\mathbb{E}\big(\frac{n-1}T\big)=r$ and
$\operatorname{Var}\big(\frac{n-1}T\big)=r^2\big(\frac{(n-1)^2}{(n-1)(n-2)}-1\big)=\frac{r^2}{n-2}$.

(3) The score for the parameter $m$ is $\frac{x-m}v$, with the expectation $0$ and the variance $\frac1v$. The score for the parameter $v$ is
$-\frac1{2v}+\frac{(x-m)^2}{2v^2}=\frac1{2v}(z^2-1)$ with $z=\frac{x-m}{\sqrt v}$. Since $z^2$ has the chi-squared distribution with one degree of
freedom, with the expectation $1$ and the variance $2$, the score has the expectation $0$ and the variance $\frac1{2v^2}$. For the same reason
$\frac1n\sum_i(X_i-m)^2$ is unbiased with the variance $\frac{2v^2}n$, and $S_n^2$ has the variance $\frac{2v^2}{n-1}$ by
{prf:ref}`thm-normal-samples`(2).

(4) Let $p_\theta$ be densities of these distributions. For every rational number $\theta>0$ the equation
$p_\theta(x)=\theta^{-1}1_{\{x\leq\theta\}}$ holds for almost every $x>0$. So for almost every $x>0$ it holds for all rational numbers $\theta>0$. For
such $x$ the limits of $p_\theta(x)$ for rational $\theta\to x$ from below and from above are $0$ and $\frac1x$. So $\theta\mapsto p_\theta(x)$ is not
continuous at $\theta=x$. The variance is computed in {prf:ref}`ex-comparison-of-estimators`(2).
:::

In (2) the estimator of the rate $r$ is nevertheless a UMVU estimator, since the sum is a sufficient and complete statistic
({prf:ref}`ex-umvu-estimators-in-exponential-families`(2)). So the bound of the information inequality need not be attained by the best unbiased estimator. Another
example is the estimator of $e^{-\lambda}$ in {prf:ref}`ex-umvu-estimators`(2): its variance $e^{-2\lambda}(e^{\lambda/n}-1)$ is larger than the
bound $\frac\lambda ne^{-2\lambda}$.

:::{prf:proposition} Bayes estimators are biased
:label: prop-bayes-estimators-are-biased

Let $\Theta$ be a measurable space, let $\theta\mapsto P_\theta$ be a probability kernel from $\Theta$ to $X$, let $\pi$ be a probability measure on
$\Theta$, and let $g\in L^2(\pi)$. Let $(\theta,x)$ have the joint distribution $\pi\otimes P$, and let $T(x)=\mathbb{E}(g(\theta)\mid x)$ be the Bayes
estimator of $g(\theta)$ for the squared loss. If $\mathbb{E}_\theta(T)=g(\theta)$ for $\pi$-almost every $\theta$, then $T(x)=g(\theta)$ almost surely.
:::

:::{prf:proof}
The variables $g(\theta)$ and $T=T(x)$ are square integrable. The assumption says that $\mathbb{E}(T\mid\theta)=g(\theta)$. So
$\mathbb{E}(T\,g(\theta))=\mathbb{E}(\mathbb{E}(T\mid\theta)\,g(\theta))=\mathbb{E}(g(\theta)^2)$, and
$\mathbb{E}(T\,g(\theta))=\mathbb{E}(T\,\mathbb{E}(g(\theta)\mid x))=\mathbb{E}(T^2)$. Hence
$\mathbb{E}((T-g(\theta))^2)=\mathbb{E}(T^2)-2\,\mathbb{E}(T\,g(\theta))+\mathbb{E}(g(\theta)^2)=0$.
:::

So a Bayes estimator for the squared loss is unbiased only if it makes no error. For example, the Bayes estimator of {prf:ref}`ex-beta-prior-for-repeated-trials`
for the uniform prior distribution is the estimator $\frac{K+1}{n+2}$ at the beginning of this page.

% history

The notions of efficiency and of sufficiency go back to Fisher (p. 8 of {cite}`Chernoff1956`). In
his paper of 1922 an estimate is sufficient if, for a known value of it, the distribution of any
other statistic does not depend on the parameter (pp. 316–317 of {cite}`Fisher1922`), and
efficiency is a property of large samples. For the factorisation theorem Halmos and Savage refer
to Neyman's paper of 1935 {cite:p}`Neyman1935` (p. 234 of {cite}`HalmosSavage1949`). Their paper
of 1949 defines sufficient statistics by means of conditional probabilities and proves the theorem
for dominated families, with the reduction to countably many measures that is used here (Lemma 7
and Corollary 1, pp. 232–234 of {cite}`HalmosSavage1949`). Billingsley's book has the same proof
(Theorem 34.6 of {cite}`Billingsley1995`).

Rao's paper of 1945 proves the information inequality for unbiased estimators of one and of
several parameters. It also replaces an unbiased estimator by one that is a function of a
sufficient statistic and has at most the same variance (pp. 83–85 of {cite}`Rao1945`). Cramér's
book of 1946 proves the inequality for a real parameter, for estimators with a bias, with the case
of equality (§32.3 of {cite}`Cramer1946`). It credits Fisher with the notion of an efficient
estimator, and Dugué with a part of the proof. The general form for several parameters is in the
book of Polyanskiy and Wu (Section 29.1 of {cite}`PolyanskiyWu2024`), which the definition of the
Fisher information follows.

Blackwell's paper of 1947 proves that the conditional expectation of an unbiased estimator given a
sufficient statistic has at most the same variance, for samples whose size may depend on the
observations {cite:p}`Blackwell1947`. Lehmann and Scheffé's note of the same year defines complete
families of distributions, with a condition on bounded functions only (pp. 382–383 of
{cite}`LehmannScheffe1947`). Lehmann and Stein's paper of 1950 credits them with the notion and
uses it without this restriction. It notes that by Blackwell's theorem the conditional expectation
given a sufficient statistic with a complete family is the unbiased estimator of uniformly minimum
variance (pp. 376–377 of {cite}`LehmannStein1950`). Stein's paper of the same year treats the
unbiased estimators with the smallest variance at one parameter, and characterises them by a
linear functional; orthogonality relations are a step of the proof (pp. 407–408 of
{cite}`Stein1950`). Hoel's note of 1951 treats densities of exponential form with one parameter,
where the uniqueness theorem for Laplace transforms gives the uniqueness of the unbiased estimator
that is a function of the sufficient statistic {cite:p}`Hoel1951`.

% formalisation-note

The formalisation links on this page point to Mathlib for two facts on conditional expectations that are used for the theorem of Rao–Blackwell, and otherwise to Tau Ceti. The file
`ConditionalExpectation/CondJensen.lean` of the directory `Mathlib/MeasureTheory/Function` (by Yongxi Lin and Thomas Zhu) has Jensen's inequality, and the file `Mathlib/Probability/CondVar.lean` (by Yaël Dillies) has the conditional variance. In the directory
`TauCeti/Statistics` sufficient statistics and the factorisation theorem are in the files `Basic.lean` and `Factorization.lean` of the subdirectory `Sufficiency`, and the theorems of Rao–Blackwell and Lehmann–Scheffé are in
`Estimation/RaoBlackwell.lean`. These files are by the Tau Ceti contributors, and so is `TauCeti/Probability/Moments/Variance.lean`, which has the equation of the mean squared error. Complete statistics are in
`Completeness/Basic.lean`, unbiased estimators in `Estimation/Unbiased.lean`, the information inequality is in `Estimation/Information.lean`, and the file
`MissingData/FisherIdentity.lean` has the score for a parameter with several coordinates; these four files are by Claude. In Tau Ceti a statistic is sufficient if a single Markov kernel gives the conditional distributions for all parameters. For standard Borel spaces this is equivalent to
{prf:ref}`def-sufficient-statistic`. Efficient estimators in the sense of {prf:ref}`def-efficient-estimator` were not found in the two libraries at these commits.
