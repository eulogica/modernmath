(sec-sample-mean-and-sample-variance)=
# Sample mean and sample variance

The sample mean of finitely many observed numbers is their sum divided by their number, and the sample variance measures how far the
numbers are spread around the sample mean. If the numbers are independent observations of a random variable, then the sample mean
estimates its expectation, and the sample variance estimates its variance.

For example, let the observations be $2,4,4,5,10$. Their sum is $25$, so the sample mean is $\bar x=5$. The deviations from the mean are
$-3,-1,-1,0,5$; their sum is $0$, and the sum of their squares is $9+1+1+0+25=36$. The mean square deviation is $\frac{36}5=7.2$. The
sample variance, for which the sum of squares is divided by $n-1=4$, is $s^2=9$, and so $s=3$. The sum of the cubes of the deviations is
$-27-1-1+0+125=96>0$: the one large observation makes the sample asymmetric.

This page contains, as its main results, the expectations, the variances, and the covariance of the sample mean and the sample variance
({prf:ref}`thm-moments-of-sample-variance`); their convergence to the expectation and the variance, with the limit distribution of the
error ({prf:ref}`thm-limits-of-sample-mean-and-variance`); and the theorem that the sample mean and the sample variance of a normal
sample are independent, with their distributions and that of Student's ratio ({prf:ref}`thm-normal-samples`).

It also contains the definition of the sample mean, the sample variance, and the empirical moments
({prf:ref}`def-sample-mean-and-variance`); the rules for sums of squares ({prf:ref}`prop-sums-of-squares`); bounds for the
deviations from the sample mean ({prf:ref}`prop-deviations-from-the-sample-mean`); the chi-squared distributions and the Student
distributions ({prf:ref}`def-chi-squared-and-student-distributions`) with their densities
({prf:ref}`prop-densities-of-chi-squared-and-student`); the skewness and the kurtosis ({prf:ref}`def-skewness-and-kurtosis`)
with their rules ({prf:ref}`prop-rules-for-skewness-and-kurtosis`) and the inequality between them
({prf:ref}`thm-skewness-kurtosis-inequality`); and the values for the usual distributions
({prf:ref}`ex-skewness-and-kurtosis-of-usual-distributions`).

**Conventions.** On this page $n\geq1$ is an integer. The normal distribution with the mean $m$ and the variance $v$ is $N(m,v)$
({prf:ref}`def-normal-distribution`). The expectation is $\mathbb{E}$, the variance $\operatorname{Var}$, and the covariance
$\operatorname{Cov}$ ({prf:ref}`def-variance-covariance`).

(sec-sm-data)=
## Data

:::{prf:definition} Sample mean, sample variance, and empirical moments
:label: def-sample-mean-and-variance

Let $x=(x_1,\dots,x_n)\in\mathbb{R}^n$. The *sample mean* of $x$ is the number
$$
\bar x=\frac1n(x_1+\dots+x_n) .
$$
For an integer $p\geq1$ the numbers
$$
a_p(x)=\frac1n\sum_{i=1}^nx_i^p\qquad\text{and}\qquad m_p(x)=\frac1n\sum_{i=1}^n(x_i-\bar x)^p
$$
are the *empirical moment* and the *empirical central moment* of order $p$. If $n\geq2$, then the *sample variance* of $x$ is
$$
s^2(x)=\frac1{n-1}\sum_{i=1}^n(x_i-\bar x)^2=\frac n{n-1}\,m_2(x),
$$
and $s(x)=\sqrt{s^2(x)}$ is the *sample standard deviation*.

Let $\mu$ be a probability measure on a measurable space $E$. A *sample* of size $n$ from $\mu$ consists of $n$ independent random
variables $X_1,\dots,X_n$ with values in $E$ that all have the distribution $\mu$. If they are real, then $\bar X_n$ and $S_n^2$ are the
sample mean and the sample variance of $(X_1,\dots,X_n)$. They are random variables.
:::

The name sample variance is also used for $m_2(x)$. The empirical moments are the moments of a probability measure: the *empirical
distribution* $\frac1n\sum_i\delta_{x_i}$ gives every observation the weight $\frac1n$. Its expectation is $\bar x$, its variance is
$m_2(x)$, and its central moment of order $p$ is $m_p(x)$. So the rules for the variance apply to data.

:::{prf:proposition} Rules for sums of squares
:label: prop-sums-of-squares

Let $x\in\mathbb{R}^n$.

1. $\sum_i(x_i-\bar x)=0$, and for every real number $c$

   $$
   \sum_{i=1}^n(x_i-c)^2=\sum_{i=1}^n(x_i-\bar x)^2+n(\bar x-c)^2 .
   $$

   So $\sum_i(x_i-c)^2$ is smallest for $c=\bar x$, and only there.
1. We have

   $$
   \sum_{i=1}^n(x_i-\bar x)^2=\sum_{i=1}^nx_i^2-n\bar x^2=\frac1{2n}\sum_{i=1}^n\sum_{j=1}^n(x_i-x_j)^2 .
   $$

1. If $a$ and $b$ are real numbers and $y_i=ax_i+b$, then $\bar y=a\bar x+b$ and $m_p(y)=a^pm_p(x)$ for $p\geq1$, and
   $s^2(y)=a^2s^2(x)$ if $n\geq2$.
1. Let $\{1,\dots,n\}$ be the disjoint union of nonempty sets $I_1,\dots,I_k$, let $n_j=|I_j|$, and let $\bar x_j$ be the mean of the
   numbers $x_i$ with $i\in I_j$. Then

   $$
   \sum_{i=1}^n(x_i-\bar x)^2=\sum_{j=1}^k\sum_{i\in I_j}(x_i-\bar x_j)^2+\sum_{j=1}^kn_j(\bar x_j-\bar x)^2 .
   $$
:::

:::{prf:proof}
(1) We have $\sum_i(x_i-\bar x)=n\bar x-n\bar x=0$. Let $d_i=x_i-\bar x$. Then $(x_i-c)^2=d_i^2+2d_i(\bar x-c)+(\bar x-c)^2$, and the sum of
the middle terms is $0$.

(2) The first equation is (1) with $c=0$. For the second one,
$\sum_{i,j}(x_i-x_j)^2=2n\sum_ix_i^2-2\big(\sum_ix_i\big)^2=2n\big(\sum_ix_i^2-n\bar x^2\big)$.

(3) The formula for $\bar y$ is clear, and $y_i-\bar y=a(x_i-\bar x)$.

(4) By (1), applied to the numbers $x_i$ with $i\in I_j$ and to $c=\bar x$, we have
$\sum_{i\in I_j}(x_i-\bar x)^2=\sum_{i\in I_j}(x_i-\bar x_j)^2+n_j(\bar x_j-\bar x)^2$. The claim is the sum over $j$.
:::

In (4) the sum of squares is divided into a part within the groups and a part between the groups.

:::{prf:proposition} Deviations from the sample mean
:label: prop-deviations-from-the-sample-mean

Let $x\in\mathbb{R}^n$.

1. If $m_2(x)>0$ and $c>0$, then $|x_i-\bar x|\geq c\sqrt{m_2(x)}$ for at most $\frac n{c^2}$ indices $i$.
1. For every $i$ we have $(x_i-\bar x)^2\leq(n-1)\,m_2(x)$, with equality if and only if the numbers $x_j$ with $j\neq i$ are all equal.
:::

:::{prf:proof}
Let $d_i=x_i-\bar x$. (1) If $k$ is the number of these indices, then $nm_2(x)=\sum_id_i^2\geq kc^2m_2(x)$.

(2) By {prf:ref}`prop-sums-of-squares`(1) $d_i=-\sum_{j\neq i}d_j$, and so $d_i^2\leq(n-1)\sum_{j\neq i}d_j^2$ by the
Cauchy–Schwarz inequality, with equality if and only if the numbers $d_j$ with $j\neq i$ are all equal. We add $(n-1)d_i^2$ to both sides
and divide by $n$.
:::

In the example above $m_2=7.2$, and $10$ has the deviation $5$; here $25<4\cdot7.2=28.8$.

(sec-sm-samples)=
## Samples

:::{prf:theorem} Moments of the sample mean and the sample variance
:label: thm-moments-of-sample-variance

Let $X_1,\dots,X_n$ be a sample from a distribution with the expectation $m$ and the finite variance $\sigma^2\geq0$.

1. $\mathbb{E}(\bar X_n)=m$ and $\operatorname{Var}(\bar X_n)=\frac{\sigma^2}n$.
1. If $n\geq2$, then $\mathbb{E}(S_n^2)=\sigma^2$. So $\mathbb{E}(m_2(X_1,\dots,X_n))=\frac{n-1}n\sigma^2$.
1. Let $n\geq2$ and $\mathbb{E}(X_1^4)<\infty$, and let $\mu_3$ and $\mu_4$ be the central moments of $X_1$ of the orders $3$ and $4$. Then

   $$
   \operatorname{Var}(S_n^2)=\frac1n\Big(\mu_4-\frac{n-3}{n-1}\,\sigma^4\Big)\qquad\text{and}\qquad
   \operatorname{Cov}(\bar X_n,S_n^2)=\frac{\mu_3}n .
   $$

The claims (1) and (2) hold as well for pairwise uncorrelated random variables $X_1,\dots,X_n$ that have the same expectation $m$ and the
same finite variance $\sigma^2$.
:::

:::{prf:proof}
By {prf:ref}`prop-sums-of-squares`(3) we may replace $X_i$ by $X_i-m$. So let $m=0$.

(1) The expectation is linear, and $\operatorname{Var}(X_1+\dots+X_n)=n\sigma^2$ by {prf:ref}`thm-variance-of-sums`(2).

(2) We have $\mathbb{E}(X_i^2)=\sigma^2$ and $\mathbb{E}(\bar X_n^2)=\frac{\sigma^2}n$. By {prf:ref}`prop-sums-of-squares`(2)
$(n-1)\,\mathbb{E}(S_n^2)=n\sigma^2-n\frac{\sigma^2}n=(n-1)\sigma^2$.

(3) Since $n\bar X_n^2=\frac1n\big(\sum_iX_i^2+\sum_{i\neq j}X_iX_j\big)$, {prf:ref}`prop-sums-of-squares`(2) gives $S_n^2=A-B$ with
$$
A=\frac1n\sum_{i=1}^nX_i^2\qquad\text{and}\qquad B=\frac1{n(n-1)}\sum_{i\neq j}X_iX_j .
$$
All products of four of the variables are integrable, since $4|abcd|\leq a^4+b^4+c^4+d^4$. The expectation of a product of powers of the
$X_i$ is the product of the expectations of these powers ({prf:ref}`thm-expectation-of-independent-product`). So it is $0$ if one of the
variables occurs in it with the exponent $1$. Therefore $\mathbb{E}(B)=0$. If $i\neq j$, then one of the variables $X_i$ and $X_j$ occurs in
$X_k^2X_iX_j$ with the exponent $1$, and so $\operatorname{Cov}(A,B)=\mathbb{E}(AB)=0$. For the same reason
$\mathbb{E}(X_kX_iX_j)=0$ for all $k$ and all $i\neq j$, and so $\mathbb{E}(\bar X_nB)=0$.
In the expansion of $\mathbb{E}(B^2)$ only the products $X_i^2X_j^2$ have an expectation different from $0$, and each pair $(i,j)$ with
$i\neq j$ gives this product with $(i,j)$ and with $(j,i)$. Hence
$$
\operatorname{Var}(A)=\frac{\mu_4-\sigma^4}n,\qquad\operatorname{Var}(B)=\frac{2n(n-1)\sigma^4}{n^2(n-1)^2}=\frac{2\sigma^4}{n(n-1)},
$$
and $\operatorname{Var}(S_n^2)=\operatorname{Var}(A)+\operatorname{Var}(B)=\frac1n\big(\mu_4-\sigma^4+\frac{2\sigma^4}{n-1}\big)$, which is
the first claim. Finally
$\operatorname{Cov}(\bar X_n,S_n^2)=\mathbb{E}(\bar X_nA)=\frac1{n^2}\sum_{i,k}\mathbb{E}(X_iX_k^2)=\frac1{n^2}\,n\mu_3$.

In (1) and (2) we used only that the variables are pairwise uncorrelated with the same expectation and the same variance.
:::

So division by $n-1$ gives an estimator of the variance without a systematic error, and division by $n$ gives on the average a number that is
too small: by {prf:ref}`prop-sums-of-squares`(1) the sum of the squares $(X_i-c)^2$ is smallest for $c=\bar X_n$, and so
$\sum_i(X_i-\bar X_n)^2\leq\sum_i(X_i-m)^2$.

:::{prf:theorem} Limits of the sample mean and the sample variance
:label: thm-limits-of-sample-mean-and-variance

Let $X_1,X_2,\dots$ be independent random variables that all have the same distribution, with the expectation $m$ and the finite variance
$\sigma^2$. Let $S_n^2$ be the sample variance of $X_1,\dots,X_n$ for $n\geq2$.

1. $\bar X_n\to m$ and $S_n^2\to\sigma^2$ almost surely. If $p\geq1$ is an integer with $\mathbb{E}(|X_1|^p)<\infty$, then the empirical
   moments and the empirical central moments of order $p$ of $X_1,\dots,X_n$ converge almost surely to $\mathbb{E}(X_1^p)$ and to
   $\mathbb{E}((X_1-m)^p)$.
1. $\sqrt n(\bar X_n-m)\xrightarrow{d}N(0,\sigma^2)$. If $\sigma>0$, then $\sqrt n(\bar X_n-m)/S_n\xrightarrow{d}N(0,1)$, where the
   quotient is replaced by $0$ if $S_n=0$.
1. Let $\mathbb{E}(X_1^4)<\infty$, and let $\mu_3$ and $\mu_4$ be the central moments of $X_1$ of the orders $3$ and $4$. Then

   $$
   \sqrt n\,\big(\bar X_n-m,\,S_n^2-\sigma^2\big)\xrightarrow{d}N(0,\Sigma),\qquad
   \Sigma=\begin{pmatrix}\sigma^2&\mu_3\\\mu_3&\mu_4-\sigma^4\end{pmatrix} .
   $$

   In particular $\sqrt n(S_n^2-\sigma^2)\xrightarrow{d}N(0,\mu_4-\sigma^4)$.
:::

:::{prf:proof}
(1) The law of large numbers ({prf:ref}`thm-strong-law-of-large-numbers`) for the variables $X_i^q$ with $q\leq p$ gives the convergence
of the empirical moments of the orders $q\leq p$; for $q=1$ this is $\bar X_n\to m$. By the binomial formula the empirical central moment of
order $p$ is
$$
\sum_{q=0}^p\binom pq(-\bar X_n)^{p-q}\,\frac1n\sum_{i=1}^nX_i^q,
$$
and it converges almost surely to $\sum_q\binom pq(-m)^{p-q}\mathbb{E}(X_1^q)=\mathbb{E}((X_1-m)^p)$. For $p=2$ we multiply by
$\frac n{n-1}\to1$.

(2) The first claim is the central limit theorem ({prf:ref}`thm-central-limit-theorem`). By (1) and
{prf:ref}`thm-convergence-probability-distribution` the variables $S_n$ converge in probability to $\sigma$. So the second claim is
Slutsky's theorem ({prf:ref}`thm-slutsky`(3)).

(3) By {prf:ref}`prop-sums-of-squares`(3) we may assume that $m=0$. Let $A_n=\frac1n\sum_{i\leq n}X_i^2$. The random vectors
$(X_i,X_i^2)$ are independent with the same distribution, and the matrix of their covariances is $\Sigma$, since
$\operatorname{Cov}(X_1,X_1^2)=\mathbb{E}(X_1^3)=\mu_3$ and $\operatorname{Var}(X_1^2)=\mu_4-\sigma^4$. By the central limit theorem
$\sqrt n(\bar X_n,A_n-\sigma^2)\xrightarrow{d}N(0,\Sigma)$. By {prf:ref}`prop-sums-of-squares`(2)
$$
\sqrt n\,(S_n^2-A_n)=\frac{\sqrt n}{n-1}\,A_n-\frac n{n-1}\,\bar X_n\cdot\sqrt n\bar X_n .
$$
Here $A_n\to\sigma^2$ and $\bar X_n\to0$ almost surely, and $\sqrt n\bar X_n$ converges in distribution. By Slutsky's theorem the right side
converges in distribution to $0$, and so in probability. The claim follows from {prf:ref}`thm-converging-together`. The last claim is the
continuous mapping theorem ({prf:ref}`thm-continuous-mapping-theorem`) for the projection to the second coordinate.
:::

(sec-sm-normal-samples)=
## Normal samples

:::{prf:definition} Chi-squared distributions and Student distributions
:label: def-chi-squared-and-student-distributions

Let $k\geq1$ be an integer.

1. The *chi-squared distribution* with $k$ degrees of freedom is the distribution of $Z_1^2+\dots+Z_k^2$, where $Z_1,\dots,Z_k$ are
   independent random variables with the distribution $N(0,1)$.
1. The *Student distribution* with $k$ degrees of freedom is the distribution of $Z/\sqrt{V/k}$, where $Z$ and $V$ are independent,
   $Z$ has the distribution $N(0,1)$, and $V$ has the chi-squared distribution with $k$ degrees of freedom. The quotient is replaced by $0$ if
   $V=0$, which has the probability $0$.
:::

:::{prf:proposition} Densities of the chi-squared and the Student distributions
:label: prop-densities-of-chi-squared-and-student

Let $k\geq1$ be an integer.

1. The chi-squared distribution with $k$ degrees of freedom is the gamma distribution with the shape parameter $\frac k2$ and the rate
   $\frac12$. It has the density $\frac1{2^{k/2}\Gamma(k/2)}\,x^{k/2-1}e^{-x/2}$ for $x>0$, the expectation $k$, and the variance $2k$.
1. The Student distribution with $k$ degrees of freedom has the density

   $$
   f_k(t)=\frac{\Gamma\big(\frac{k+1}2\big)}{\sqrt{\pi k}\,\Gamma\big(\frac k2\big)}\Big(1+\frac{t^2}k\Big)^{-(k+1)/2}\qquad(t\in\mathbb{R}) .
   $$

   For $k=1$ it is the Cauchy distribution with the centre $0$ and the scale $1$.
1. Let $T$ have the Student distribution with $k$ degrees of freedom. Then $T$ is integrable if and only if $k\geq2$, and then
   $\mathbb{E}(T)=0$. It is square integrable if and only if $k\geq3$, and then $\operatorname{Var}(T)=\frac k{k-2}$.
1. For $k\to\infty$ the Student distributions with $k$ degrees of freedom converge weakly to $N(0,1)$.
:::

:::{prf:proof}
(1) If $Z$ has the distribution $N(0,1)$, then for $x>0$ the substitution $z=\sqrt y$ gives
$$
P(Z^2\leq x)=\frac2{\sqrt{2\pi}}\int_0^{\sqrt x}e^{-z^2/2}\,dz=\frac1{\sqrt{2\pi}}\int_0^xy^{-1/2}e^{-y/2}\,dy .
$$
Since $\Gamma(\frac12)=\sqrt\pi$, this is the
density of the gamma distribution with the shape parameter $\frac12$ and the rate $\frac12$. The claims follow from
{prf:ref}`thm-rules-for-gamma-distributions`(3) and (2).

(2) Let $g$ be the density in (1), and let $B\subseteq\mathbb{R}$ be a Borel set. Since $Z$ and $V$ are independent, $(Z,V)$ has the product
density. The substitution $z=t\sqrt{v/k}$ gives
$$
P\Big(\frac Z{\sqrt{V/k}}\in B\Big)=\int_0^\infty g(v)\int_B\frac1{\sqrt{2\pi}}\,e^{-t^2v/(2k)}\sqrt{\frac vk}\,dt\,dv=\int_Bf_k(t)\,dt,
$$
where by {prf:ref}`thm-tonelli`
$$
\begin{aligned}
f_k(t)&=\frac1{\sqrt{2\pi k}\,2^{k/2}\,\Gamma(k/2)}\int_0^\infty v^{(k+1)/2-1}e^{-v(1+t^2/k)/2}\,dv\\
&=\frac{\Gamma\big(\frac{k+1}2\big)}{\sqrt{2\pi k}\,2^{k/2}\,\Gamma(k/2)}\Big(\frac2{1+t^2/k}\Big)^{(k+1)/2} .
\end{aligned}
$$
This is the claimed formula, since $2^{(k+1)/2}=\sqrt2\cdot2^{k/2}$. For $k=1$ the density is $\frac1{\pi(1+t^2)}$.

(3) The product $f_k(t)|t|^{k+1}$ has a positive finite limit for $|t|\to\infty$. So $|t|^pf_k(t)$ is integrable if and only if $p<k$. This
gives the conditions. For $k\geq2$ the expectation is $0$, since $f_k$ is even. For $k\geq3$ we have
$\mathbb{E}(T^2)=k\,\mathbb{E}(Z^2)\,\mathbb{E}(1/V)=k\,\mathbb{E}(1/V)$, and by (1)
$$
\mathbb{E}\Big(\frac1V\Big)=\frac1{2^{k/2}\Gamma(k/2)}\int_0^\infty x^{k/2-2}e^{-x/2}\,dx=\frac{2^{k/2-1}\,\Gamma(\frac k2-1)}{2^{k/2}\,\Gamma(\frac k2)}
=\frac1{k-2} .
$$

(4) Let $Z$ and $V_k$ be independent, where $V_k$ has the chi-squared distribution with $k$ degrees of freedom. Then $V_k/k$ has the
expectation $1$ and the variance $\frac2k$. By Chebyshev's inequality $V_k/k$ converges in probability to $1$, and so does $\sqrt{V_k/k}$ by
the continuous mapping theorem and {prf:ref}`thm-convergence-probability-distribution`(3). By Slutsky's theorem
$Z/\sqrt{V_k/k}\xrightarrow{d}Z$.
:::

By (1), or directly by the definition, the sum of independent variables with the chi-squared distributions with $j$ and $k$ degrees of freedom
has the chi-squared distribution with $j+k$ degrees of freedom.

:::{prf:theorem} Sample mean and sample variance of a normal sample
:label: thm-normal-samples

Let $n\geq2$, and let $X_1,\dots,X_n$ be a sample from the normal distribution $N(m,\sigma^2)$ with $\sigma>0$.

1. $\bar X_n$ and $(X_1-\bar X_n,\dots,X_n-\bar X_n)$ are independent, and so $\bar X_n$ and $S_n^2$ are independent. The distribution of
   $\bar X_n$ is $N(m,\frac{\sigma^2}n)$.
1. $\frac{(n-1)S_n^2}{\sigma^2}$ has the chi-squared distribution with $n-1$ degrees of freedom.
1. $S_n>0$ almost surely, and $\frac{\sqrt n(\bar X_n-m)}{S_n}$ has the Student distribution with $n-1$ degrees of freedom.
:::

:::{prf:proof}
The variables $Y_i=(X_i-m)/\sigma$ are independent with the distribution $N(0,1)$. So the vector $Y=(Y_1,\dots,Y_n)$ has the distribution
$N(0,I)$, where $I$ is the identity matrix ({prf:ref}`thm-independence-of-gaussian-variables`(1) and
{prf:ref}`thm-multivariate-normal-distributions`(1)). We choose an orthogonal matrix $U$ with the first row
$(\frac1{\sqrt n},\dots,\frac1{\sqrt n})$ ({prf:ref}`thm-gram-schmidt`). Then $W=UY$ has the distribution $N(0,UU^{\mathsf T})=N(0,I)$ by
{prf:ref}`thm-multivariate-normal-distributions`(2). So its coordinates $W_1,\dots,W_n$ have the distribution $N(0,1)$, and they are
independent by {prf:ref}`thm-independence-of-gaussian-variables`(2).

(1) We have $W_1=\sqrt n\,\bar Y_n$, where $\bar Y_n$ is the mean of $Y_1,\dots,Y_n$. The vector $W'=(W_2,\dots,W_n)$ is independent of $W_1$.
Since $Y=U^{\mathsf T}W$, we have $Y_i=\frac1{\sqrt n}W_1+\sum_{j\geq2}U_{ji}W_j=\bar Y_n+\sum_{j\geq2}U_{ji}W_j$. So $Y_i-\bar Y_n$ is a
function of $W'$. Now $\bar X_n=m+\sigma\bar Y_n$ and $X_i-\bar X_n=\sigma(Y_i-\bar Y_n)$. Since $W_1$ has the distribution $N(0,1)$, the
distribution of $\bar X_n=m+\frac\sigma{\sqrt n}W_1$ is $N(m,\frac{\sigma^2}n)$.

(2) Since $U$ is orthogonal, $\sum_iY_i^2=\sum_iW_i^2$. By {prf:ref}`prop-sums-of-squares`(2)
$$
\frac{(n-1)S_n^2}{\sigma^2}=\sum_{i=1}^n(Y_i-\bar Y_n)^2=\sum_{i=1}^nY_i^2-n\bar Y_n^2=\sum_{i=1}^nW_i^2-W_1^2=W_2^2+\dots+W_n^2 .
$$

(3) Let $V=W_2^2+\dots+W_n^2$. By (2) and {prf:ref}`prop-densities-of-chi-squared-and-student`(1) $V>0$ almost surely. Moreover
$\sqrt n(\bar X_n-m)=\sigma W_1$ and $S_n=\sigma\sqrt{V/(n-1)}$. So the quotient is $W_1/\sqrt{V/(n-1)}$, where $W_1$ and $V$ are independent.
:::

The distribution in (3) does not depend on $m$ and $\sigma$. The quotient with $\sigma$ in place of $S_n$ has the distribution $N(0,1)$.

(sec-sm-skewness-and-kurtosis)=
## Skewness and kurtosis

:::{prf:definition} Skewness and kurtosis
:label: def-skewness-and-kurtosis

Let $X$ be a real random variable with $\mathbb{E}(X^4)<\infty$, with the expectation $m$, and with the variance $\sigma^2>0$. The
*skewness* and the *kurtosis* of $X$, and of its distribution, are the numbers
$$
\gamma(X)=\frac{\mathbb{E}((X-m)^3)}{\sigma^3}\qquad\text{and}\qquad\beta(X)=\frac{\mathbb{E}((X-m)^4)}{\sigma^4} .
$$
The *excess kurtosis* is $\beta(X)-3$. For $x\in\mathbb{R}^n$ with $m_2(x)>0$ the empirical skewness and the empirical kurtosis are
$m_3(x)/m_2(x)^{3/2}$ and $m_4(x)/m_2(x)^2$.
:::

The empirical skewness and kurtosis are those of the empirical distribution. In the example at the beginning of the page $m_3=\frac{96}5=19.2$,
$m_4=\frac{81+1+1+0+625}5=141.6$, and $m_2=7.2$. So the skewness is $19.2/7.2^{3/2}\approx0.99$, and the kurtosis is
$141.6/51.84\approx2.73$.

:::{prf:proposition} Rules for the skewness and the kurtosis
:label: prop-rules-for-skewness-and-kurtosis

Let $X$ be a real random variable with $\mathbb{E}(X^4)<\infty$ and $\operatorname{Var}(X)>0$.

1. If $a\neq0$ and $b$ are real numbers, then $\beta(aX+b)=\beta(X)$, and $\gamma(aX+b)$ is $\gamma(X)$ for $a>0$ and $-\gamma(X)$ for
   $a<0$. If $X-c$ and $c-X$ have the same distribution for some real number $c$, then $\gamma(X)=0$.
1. If $X_1,\dots,X_n$ is a sample from the distribution of $X$, then

   $$
   \gamma(\bar X_n)=\frac{\gamma(X)}{\sqrt n}\qquad\text{and}\qquad\beta(\bar X_n)-3=\frac{\beta(X)-3}n .
   $$

1. If $0$ is in the interior of the interval on which the cumulant generating function $K$ of $X$ is defined, then
   $\gamma(X)=K'''(0)/K''(0)^{3/2}$ and $\beta(X)-3=K''''(0)/K''(0)^2$.
:::

:::{prf:proof}
(1) The central moment of order $p$ of $aX+b$ is $a^p$ times that of $X$, and the third power of its standard deviation is $|a|^3\sigma^3$.
If $X-c$ and $c-X$ have the same distribution, then $\gamma(X)=\gamma(X-c)=\gamma(c-X)=-\gamma(X)$.

(2) By (1) we may assume that $\mathbb{E}(X)=0$ and $\operatorname{Var}(X)=1$, and replace $\bar X_n$ by $S=X_1+\dots+X_n$, which has the
variance $n$. The expectation of a product of the $X_i$ is $0$ if one of them occurs with the exponent $1$. So $\mathbb{E}(S^3)=n\gamma(X)$.
The products of four variables are the $n$ fourth powers and the products $X_i^2X_j^2$ with $i<j$, each of which occurs $6$ times. Hence
$\mathbb{E}(S^4)=n\beta(X)+3n(n-1)$. We divide by $n^{3/2}$ and by $n^2$.

(3) Let $m=\mathbb{E}(X)$. The cumulant generating function of $X-m$ is $K(t)-mt$, which has the same derivatives of the orders $2$, $3$, and
$4$. So let $m=0$. Then $M=e^K$ with $K(0)=K'(0)=0$, and the third and the fourth derivative of $e^K$ at $0$ are $K'''(0)$ and
$K''''(0)+3K''(0)^2$. By {prf:ref}`thm-holomorphic-moment-generating-function` these are $\mathbb{E}(X^3)$ and $\mathbb{E}(X^4)$, and
$K''(0)=\mathbb{E}(X^2)$.
:::

With the kurtosis $\beta$ of the distribution of $X_1$ the formula of {prf:ref}`thm-moments-of-sample-variance`(3) is
$\operatorname{Var}(S_n^2)=\sigma^4\big(\frac2{n-1}+\frac{\beta-3}n\big)$. For normal samples $\beta=3$, and this is $\frac{2\sigma^4}{n-1}$,
in accordance with {prf:ref}`thm-normal-samples`(2).

:::{prf:theorem} Inequality between skewness and kurtosis
:label: thm-skewness-kurtosis-inequality

1. Let $X$ be a real random variable with $\mathbb{E}(X^4)<\infty$ and $\operatorname{Var}(X)>0$. Then

   $$
   \beta(X)\geq\gamma(X)^2+1,
   $$

   with equality if and only if there are two real numbers such that $X$ is almost surely equal to one of them. In particular
   $\beta(X)\geq1$, with equality if and only if $X$ takes two values with the probability $\frac12$ each.
1. Let $x\in\mathbb{R}^n$ with $m_2(x)>0$. Then

   $$
   \frac{m_4(x)}{m_2(x)^2}\geq\frac{m_3(x)^2}{m_2(x)^3}+1,
   $$

   with equality if and only if the set $\{x_1,\dots,x_n\}$ has two elements.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-skewness-and-kurtosis`(1) we may assume that $\mathbb{E}(X)=0$ and $\mathbb{E}(X^2)=1$. Let
$\gamma=\gamma(X)=\mathbb{E}(X^3)$ and $\beta=\beta(X)=\mathbb{E}(X^4)$. Then
$$
0\leq\mathbb{E}\big((X^2-\gamma X-1)^2\big)=\beta+\gamma^2+1-2\gamma^2-2+2\gamma\cdot0=\beta-\gamma^2-1 .
$$
If equality holds, then $X^2-\gamma X-1=0$ almost surely, and $X$ is almost surely one of the two roots of this polynomial. Conversely, let
$X\in\{u,v\}$ almost surely. Then $0=\mathbb{E}((X-u)(X-v))=1+uv$, so $uv=-1$, and $0=\mathbb{E}(X(X-u)(X-v))=\gamma-(u+v)$. So
$(X-u)(X-v)=X^2-\gamma X-1$ vanishes almost surely, and equality holds.

If $\beta=1$, then $\gamma=0$, and $X$ is one of the roots $1$ and $-1$ of $X^2-1$ almost surely; since $\mathbb{E}(X)=0$, both have the
probability $\frac12$. Conversely, if $X$ takes two values with the probability $\frac12$ each, then these are $1$ and $-1$, and so
$\beta=1$.

(2) This is (1) for a random variable whose distribution is the empirical distribution of $x$.
:::

:::{prf:example} Skewness and kurtosis of the usual distributions
:label: ex-skewness-and-kurtosis-of-usual-distributions

1. The normal distributions $N(m,v)$ with $v>0$ have the skewness $0$ and the kurtosis $3$.
1. The Bernoulli distribution with the parameter $p\in(0,1)$ has the skewness $\frac{1-2p}{\sqrt{p(1-p)}}$ and the kurtosis
   $\frac1{p(1-p)}-3$. The binomial distribution with the parameters $n$ and $p$ has the skewness $\frac{1-2p}{\sqrt{np(1-p)}}$ and the excess
   kurtosis $\frac{1-6p(1-p)}{np(1-p)}$.
1. The Poisson distribution with the parameter $\lambda>0$ has the skewness $\frac1{\sqrt\lambda}$ and the excess kurtosis
   $\frac1\lambda$.
1. The gamma distribution with the shape parameter $a$ has the skewness $\frac2{\sqrt a}$ and the excess kurtosis $\frac6a$, for every rate.
   So the exponential distributions have the skewness $2$ and the kurtosis $9$, and the chi-squared distribution with $k$ degrees of freedom has
   the skewness $\sqrt{8/k}$ and the excess kurtosis $\frac{12}k$.
1. The uniform distribution on an interval $[a,b]$ with $a<b$ has the skewness $0$ and the kurtosis $\frac95$.
:::

:::{prf:proof}
The claims (1), (3), and (4) follow from {prf:ref}`prop-rules-for-skewness-and-kurtosis`(3). The cumulant generating function of
$N(m,v)$ is $mt+\frac12vt^2$. For the Poisson distribution it is $\lambda(e^t-1)$, with all derivatives $\lambda$ at $0$. For the gamma
distribution with the rate $r$ it is $-a\log(1-\frac tr)$, with the derivatives $\frac a{r^2}$, $\frac{2a}{r^3}$, and $\frac{6a}{r^4}$ of the
orders $2$, $3$, and $4$ at $0$.

(2) Let $q=1-p$. The third central moment of the Bernoulli distribution is $pq^3-qp^3=pq(q-p)$, and the variance is $pq$. So the skewness is
$\frac{q-p}{\sqrt{pq}}$. Since the variable takes two values, {prf:ref}`thm-skewness-kurtosis-inequality`(1) gives the kurtosis
$\frac{(q-p)^2}{pq}+1=\frac{1-4pq}{pq}+1=\frac1{pq}-3$. A binomial variable is the sum of a sample from the Bernoulli distribution
({prf:ref}`thm-binomial-distribution`), and so the second claim follows from {prf:ref}`prop-rules-for-skewness-and-kurtosis`(1)
and (2).

(5) By {prf:ref}`prop-rules-for-skewness-and-kurtosis`(1) we may take the interval $[-1,1]$. Then the third moment is $0$, the second
one is $\frac13$, and the fourth one is $\frac15$.
:::

% history

The chi-squared distribution was found by Helmert and by Karl Pearson, as Cramér reports (p. 234
of {cite}`Cramer1946`). Student's paper of 1908 studies the means of small samples from a normal
population {cite:p}`Student1908`. Its Section I computes the first four moments of the variance of
the sample, with the divisor $n$, and finds that they are those of a curve that we call a gamma
distribution. The paper says that there is no proof that this is the distribution, and it assumes
it in what follows. Section II shows that the squares of the mean and of the standard deviation
are uncorrelated, and Section III derives from this the density of the quotient of the deviation
of the mean and the standard deviation of the sample.

Fisher's paper of 1925 supplies the proofs that Student's paper lacks. It regards the observations
as the coordinates of a point of a Euclidean space and finds the joint density of the mean and the
standard deviation. From this it obtains their independence, the distribution of the variance, and
the distribution of Student's ratio, now with the divisor $n-1$ (Sections 2 and 3 of
{cite}`Fisher1925Student`). Cramér's book of 1946 has the proof of {prf:ref}`thm-normal-samples`
with an orthogonal transformation (§29.3 of {cite}`Cramer1946`). It credits Helmert, Pearson, and
Student with isolated results on the exact distributions, and Fisher with their systematic study
and with rigorous proofs (p. 379 of {cite}`Cramer1946`).

Doob's paper of 1935 derives from the central limit theorem the limit distributions of functions
of the first two empirical moments that have continuous second derivatives (Theorem 1, pp. 166–167
of {cite}`Doob1935`). Cramér's book gives the moments and the limit distributions of the empirical
central moments in its Chapters 27 and 28.

Pearson's paper of 1916 proves the inequality of {prf:ref}`thm-skewness-kurtosis-inequality`(2)
for finitely many numbers by means of a determinant of sums of powers, and says that the proof is
due to G. N. Watson (pp. 432–433 of {cite}`Pearson1916`). Wilkins's note of 1944 gives another
proof and the case of equality {cite:p}`Wilkins1944`.

% formalisation-note

The formalisation links on this page point to Mathlib for the strong law of large numbers and the central limit theorem, in the files
`StrongLaw.lean` (by Sébastien Gouëzel) and `CentralLimitTheorem.lean` (by Thomas Zhu, Etienne Marion, and Ivo
Malinowski) of the directory `Mathlib/Probability`, and otherwise to Tau Ceti. There the mean and the sample variance of finitely
many numbers are defined in the file `Convex/FiniteMean.lean` of the directory `TauCeti/Analysis`, and the sums of squares
are in the files `Finset/SquaredDeviation.lean` and `Finset/WeightedVariance.lean` of the directory
`TauCeti/Algebra/BigOperators`. The expectations and the limit of the sample variance are in the files
`Moments/Sample/Mean.lean` and `Moments/Sample/Variance.lean` of the directory `TauCeti/Probability`. These
files are by the Tau Ceti contributors. Empirical moments are in `Samples/EmpiricalMean.lean` (by Claude) and samples from normal
distributions in `GaussianSample/Basic.lean` (by Codex), two files of the directory `TauCeti/Statistics`. The files on the
chi-squared distributions, the Student distributions, and the multivariate $t$ distributions are in the directory
`TauCeti/Probability/Distributions`, by Claude, Codex, and the Tau Ceti contributors. Skewness and kurtosis were not found in the two
libraries at these commits.
