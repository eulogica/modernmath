(sec-central-limit-theorem)=
# The central limit theorem

The sum of a large number of independent random variables, each of which contributes only little, has approximately a normal distribution.
This explains why normal distributions occur so often in statistics and in the theory of errors. The central limit theorem gives a precise
form of this statement: after subtraction of the expectation and division by the standard deviation, the distributions of the sums
converge to the standard normal distribution.

This page contains, as its main results, the central limit theorem for independent random vectors with the same distribution
({prf:ref}`thm-central-limit-theorem`) and Lindeberg's theorem on sums of independent variables with different distributions
({prf:ref}`thm-lindeberg`).

It also contains two lemmas on products of complex numbers and on the second-order approximation of characteristic functions
({prf:ref}`lem-products-and-exponentials` and {prf:ref}`lem-second-order-characteristic-function`); the approximation of binomial
distributions by normal distributions ({prf:ref}`cor-de-moivre-laplace`); the Lindeberg condition
({prf:ref}`def-lindeberg-condition`); Lyapunov's criterion ({prf:ref}`cor-lyapunov-condition`); and an example in which single
summands dominate and the limit is not normal ({prf:ref}`ex-dominating-summands`).

**Conventions.** The normal distributions $N(m,v)$ on $\mathbb{R}$ and $N(m,S)$ on $\mathbb{R}^d$ are those of
[](#sec-gaussian-measures). We write $\xrightarrow{d}$ for the convergence in distribution
({prf:ref}`def-convergence-in-distribution`). If the limit $N(m,S)$ of a sequence of random variables is given as a distribution,
then the convergence to every random variable with this distribution is meant.

(sec-clt-lemmas)=
## Two lemmas

:::{prf:lemma} Products close to exponentials
:label: lem-products-and-exponentials

1. If $z_1,\dots,z_n$ and $w_1,\dots,w_n$ are complex numbers of absolute value at most $1$, then

   $$
   |z_1\cdots z_n-w_1\cdots w_n|\leq\sum_{k=1}^n|z_k-w_k| .
   $$

1. If $c_1,c_2,\dots$ are complex numbers with $c_n\to c$, then $\big(1+\frac{c_n}n\big)^n\to e^c$.
:::

:::{prf:proof}
(1) The difference of the products is the sum of the terms $z_1\cdots z_{k-1}(z_k-w_k)w_{k+1}\cdots w_n$ for $k\leq n$. (2) Let
$|c_n|\leq C$ for all $n$, and let $z=1+\frac{c_n}n$ and $w=e^{c_n/n}$. Both have an absolute value of at most $e^{C/n}$. As in (1),
$|z^n-w^n|\leq n\,|z-w|\,e^{C(n-1)/n}$. From the power series of the exponential function we get $|z-w|\leq\frac{C^2}{n^2}e^{C/n}$. So
$|z^n-e^{c_n}|\leq\frac{C^2}ne^C\to0$, and $e^{c_n}\to e^c$.
:::

:::{prf:lemma} Second-order approximation of a characteristic function
:label: lem-second-order-characteristic-function

1. For every real number $x$ we have $\big|e^{ix}-1-ix+\frac{x^2}2\big|\leq\min\big(x^2,|x|^3\big)$.
1. Let $X$ be a square integrable real random variable with the expectation $0$ and the variance $v$. For every real number $t$ and
   every $\varepsilon>0$

   $$
   \Big|\varphi_X(t)-1+\frac{t^2v}2\Big|\leq\varepsilon\,|t|^3v+t^2\,\mathbb{E}\big(X^21_{\{|X|\geq\varepsilon\}}\big) .
   $$
:::

:::{prf:proof}
(1) Let $r_1(x)=e^{ix}-1-ix$ and $r_2(x)=r_1(x)+\frac{x^2}2$. We have $|e^{ix}-1|=\big|\int_0^xe^{is}\,ds\big|\leq|x|$. The derivative of
$r_1$ is $i(e^{ix}-1)$, so $|r_1(x)|\leq\frac{x^2}2$, and hence $|r_2(x)|\leq x^2$. The derivative of $r_2$ is $ir_1$, so
$|r_2(x)|\leq\frac{|x|^3}6$. (2) By (1) the left-hand side is at most $\mathbb{E}\big(\min(t^2X^2,|t|^3|X|^3)\big)$. We use the bound
$|t|^3|X|^3\leq\varepsilon|t|^3X^2$ if $|X|<\varepsilon$, and the bound $t^2X^2$ otherwise.
:::

(sec-clt-identical)=
## Variables with the same distribution

:::{prf:theorem} Central limit theorem
:label: thm-central-limit-theorem

Let $X_1,X_2,\dots$ be independent random variables with values in $\mathbb{R}^d$ that all have the same distribution, and let
$\mathbb{E}(|X_1|^2)<\infty$. Let $m=\mathbb{E}(X_1)$, and let $S$ be the $d\times d$ matrix of the covariances of the coordinates of
$X_1$. Then

$$
\frac1{\sqrt n}\big(X_1+\dots+X_n-nm\big)\xrightarrow{d}N(0,S)\qquad(n\to\infty) .
$$

In particular, if $d=1$ and $v=\operatorname{Var}(X_1)>0$, then for all real numbers $a<b$

$$
P\Big(a\leq\frac{X_1+\dots+X_n-nm}{\sqrt{nv}}\leq b\Big)\longrightarrow\frac1{\sqrt{2\pi}}\int_a^be^{-x^2/2}\,dx .
$$
:::

:::{prf:proof}
Let $t\in\mathbb{R}^d$. The real random variables $Y_k=(X_k-m)\cdot t$ are independent and have the same distribution, with the
expectation $0$ and the variance $w=t\cdot St$. By {prf:ref}`thm-derivatives-characteristic-functions`(3) their characteristic function
is $\varphi(s)=1-\frac{ws^2}2+R(s)$ with $R(s)/s^2\to0$ for $s\to0$. The characteristic function of $\frac1{\sqrt n}(X_1+\dots+X_n-nm)$ at
$t$ is

$$
\varphi\Big(\frac1{\sqrt n}\Big)^n=\Big(1+\frac{c_n}n\Big)^n\qquad\text{with}\quad c_n=-\frac w2+n\,R\Big(\frac1{\sqrt n}\Big)\to-\frac w2 .
$$

By {prf:ref}`lem-products-and-exponentials`(2) it converges to $e^{-(t\cdot St)/2}$, the value at $t$ of the characteristic function of
$N(0,S)$. So the first claim follows from {prf:ref}`cor-convergence-in-distribution-characteristic-functions`. For $d=1$ and $v>0$ we
divide by $\sqrt v$. The distribution function $\Phi$ of $N(0,1)$ is continuous, and by
{prf:ref}`thm-convergence-of-distribution-functions` the distribution functions converge to $\Phi$ at every point. The probability that
the variable is equal to $a$ is at most the difference of the values of the distribution function at $a$ and $a-\delta$, for every
$\delta>0$, so it tends to $0$.
:::

:::{prf:corollary} Normal approximation of binomial distributions
:label: cor-de-moivre-laplace

Let $0<p<1$, and let $B_n$ have the binomial distribution with the parameters $n$ and $p$. For all real numbers $a<b$ and $n\to\infty$

$$
P\big(np+a\sqrt{np(1-p)}\leq B_n\leq np+b\sqrt{np(1-p)}\big)\longrightarrow\frac1{\sqrt{2\pi}}\int_a^be^{-x^2/2}\,dx .
$$
:::

:::{prf:proof}
Let $X_1,X_2,\dots$ be independent variables with the Bernoulli distribution with the parameter $p$. They have the expectation $p$ and the
variance $p(1-p)$, and $X_1+\dots+X_n$ has the same distribution as $B_n$ ({prf:ref}`thm-binomial-distribution`). So
{prf:ref}`thm-central-limit-theorem` applies.
:::

The theorem refines the law of large numbers: the mean $\frac1n(X_1+\dots+X_n)$ differs from $m$ by a random quantity of the order
$\frac1{\sqrt n}$. The second moment cannot be omitted. If the variables $X_k$ have a Cauchy distribution, then the means have the same
distribution for every $n$ ({prf:ref}`prop-cauchy-distributions`), and no normalisation leads to a normal
distribution with a positive variance.

(sec-clt-lindeberg)=
## Lindeberg's theorem

:::{prf:definition} Lindeberg condition
:label: def-lindeberg-condition

A *triangular array* consists of independent real random variables $X_{n,1},\dots,X_{n,r_n}$ for every $n\geq1$; the probability
space may depend on $n$. Suppose that all these variables are square integrable with the expectation $0$, and that

$$
s_n^2=\sum_{k=1}^{r_n}\operatorname{Var}(X_{n,k})>0\qquad\text{for every }n .
$$

The array satisfies the *Lindeberg condition* if for every $\varepsilon>0$

$$
\frac1{s_n^2}\sum_{k=1}^{r_n}\mathbb{E}\big(X_{n,k}^2\,1_{\{|X_{n,k}|\geq\varepsilon s_n\}}\big)\longrightarrow0\qquad(n\to\infty) .
$$
:::

For independent variables $X_1,X_2,\dots$ with the same distribution, the expectation $0$, and the variance $v>0$, the array $X_{n,k}=X_k$
with $r_n=n$ has $s_n^2=nv$. The quantity in the condition is $\frac1v\mathbb{E}(X_1^21_{\{|X_1|\geq\varepsilon\sqrt{nv}\}})$, and it
tends to $0$ by the dominated convergence theorem. So the following theorem contains the case $d=1$ of
{prf:ref}`thm-central-limit-theorem`.

:::{prf:theorem} Lindeberg's theorem
:label: thm-lindeberg

Suppose that the triangular array $(X_{n,k})$ satisfies the Lindeberg condition. Then

$$
\frac1{s_n}\sum_{k=1}^{r_n}X_{n,k}\xrightarrow{d}N(0,1)\qquad(n\to\infty) .
$$
:::

:::{prf:proof}
We divide the variables by $s_n$ and assume that $s_n=1$. Let $v_{n,k}=\operatorname{Var}(X_{n,k})$, so that $\sum_kv_{n,k}=1$, and let
$L_n(\varepsilon)=\sum_k\mathbb{E}\big(X_{n,k}^21_{\{|X_{n,k}|\geq\varepsilon\}}\big)$. For every $\varepsilon>0$ we have
$\max_kv_{n,k}\leq\varepsilon^2+L_n(\varepsilon)$, so $\max_kv_{n,k}\to0$. Let $t\in\mathbb{R}$, and let $\varphi_{n,k}$ be the
characteristic function of $X_{n,k}$. By {prf:ref}`lem-second-order-characteristic-function`

$$
\sum_{k=1}^{r_n}\Big|\varphi_{n,k}(t)-1+\frac{t^2v_{n,k}}2\Big|\leq\varepsilon\,|t|^3+t^2L_n(\varepsilon) .
$$

The limit superior for $n\to\infty$ is at most $\varepsilon|t|^3$ for every $\varepsilon>0$, so the left-hand side tends to $0$. For
$x\geq0$ we have $0\leq e^{-x}-1+x\leq\frac{x^2}2$, so

$$
\sum_{k=1}^{r_n}\Big|e^{-t^2v_{n,k}/2}-1+\frac{t^2v_{n,k}}2\Big|\leq\frac{t^4}8\sum_{k=1}^{r_n}v_{n,k}^2\leq\frac{t^4}8\max_kv_{n,k}\to0 .
$$

The numbers $\varphi_{n,k}(t)$ and $e^{-t^2v_{n,k}/2}$ have an absolute value of at most $1$. By
{prf:ref}`lem-products-and-exponentials`(1) the difference of the products $\prod_k\varphi_{n,k}(t)$ and
$\prod_ke^{-t^2v_{n,k}/2}=e^{-t^2/2}$ tends to $0$. The first product is the characteristic function of $\sum_kX_{n,k}$ at $t$, and
{prf:ref}`cor-convergence-in-distribution-characteristic-functions` gives the claim.
:::

:::{prf:corollary} Lyapunov's criterion
:label: cor-lyapunov-condition

1. Let $(X_{n,k})$ be a triangular array of variables with the expectation $0$ and with $s_n>0$ for every $n$. Suppose that there is
   $\delta>0$ with

   $$
   \frac1{s_n^{2+\delta}}\sum_{k=1}^{r_n}\mathbb{E}\big(|X_{n,k}|^{2+\delta}\big)\longrightarrow0\qquad(n\to\infty) .
   $$

   Then $\frac1{s_n}\sum_kX_{n,k}\xrightarrow{d}N(0,1)$.
1. Let $X_1,X_2,\dots$ be independent real random variables with the expectation $0$ and with $|X_k|\leq C$ for all $k$ and a constant
   $C$. If $s_n^2=\sum_{k\leq n}\operatorname{Var}(X_k)$ tends to $\infty$, then $\frac1{s_n}(X_1+\dots+X_n)\xrightarrow{d}N(0,1)$.
:::

:::{prf:proof}
(1) If $|x|\geq\varepsilon s_n$, then $x^2\leq|x|^{2+\delta}(\varepsilon s_n)^{-\delta}$. So the quantity in the Lindeberg condition is at
most $\varepsilon^{-\delta}s_n^{-2-\delta}\sum_k\mathbb{E}(|X_{n,k}|^{2+\delta})$, and {prf:ref}`thm-lindeberg` applies. (2) We apply
(1) with $\delta=1$. The sum of the third moments is at most $Cs_n^2$, and $Cs_n^2/s_n^3\to0$.
:::

:::{prf:example} Summands that dominate the sum
:label: ex-dominating-summands

Let $\varepsilon_1,\varepsilon_2,\dots$ be independent variables with the values $1$ and $-1$, each with the probability $\frac12$, and
let $X_k=2^k\varepsilon_k$. Then $s_n^2=\sum_{k\leq n}4^k=\frac43(4^n-1)$, and $\frac1{s_n}(X_1+\dots+X_n)$ converges in distribution to
the uniform distribution on the interval $[-\sqrt3,\sqrt3]$. So the Lindeberg condition does not hold.
:::

:::{prf:proof}
The variable $2^{-n}(X_1+\dots+X_n)=\sum_{k=1}^n2^{k-n}\varepsilon_k$ has the same distribution as
$Z_n=\sum_{j=0}^{n-1}2^{-j}\varepsilon_{j+1}$. The sequence $Z_n$ converges to $Z=\sum_{j\geq0}2^{-j}\varepsilon_{j+1}$. We write
$\varepsilon_{j+1}=2x_j-1$ with $x_j\in\{0,1\}$. Then $Z=4\sum_{j\geq0}x_j2^{-j-1}-2$, and by {prf:ref}`ex-infinite-coin-tossing`(2)
this is $4U-2$ with a variable $U$ that is uniformly distributed on $[0,1]$. So $Z$ is uniformly distributed on $[-2,2]$. Since
$2^n/s_n\to\frac{\sqrt3}2$, the limit in the statement is the distribution of $\frac{\sqrt3}2Z$ by Slutsky's theorem. It is not normal, so
by {prf:ref}`thm-lindeberg` the Lindeberg condition does not hold.
:::

% history

Kallenberg gives the following account (p. 857 of {cite}`Kallenberg2021`). The theorem has its name from Pólya, in 1920. Its history begins
with de Moivre, who in 1738 approximated binomial probabilities by the normal density. Laplace stated a general version, but the proof was
incomplete, and so was a later proof of Chebyshev. The first rigorous proof is due to Lyapunov in 1901, under an additional assumption on
the moments. The first extension to higher dimensions is due to Bernstein in 1927, and Feller and Lévy solved the general problem of
convergence to a normal distribution independently in 1935. We have not read these works for this page.

In 1922 Lindeberg published an elementary proof under weaker assumptions. It shows that the distribution function of a finite sum of
independent variables is as close to that of a normal distribution as desired, if the truncated second moments are small enough
(pp. 219–220 and 224 of {cite}`Lindeberg1922`). For a sequence of variables the paper derives a limit theorem from this and compares the
condition with that of Lyapunov (pp. 224–225 of {cite}`Lindeberg1922`). Lindeberg's method does not use characteristic functions: the summands
are replaced one after the other by normal variables. The proofs with characteristic functions on this page rest on Lévy's continuity
theorem ({prf:ref}`thm-levy-continuity`). Billingsley calls the case of variables with the same distribution the Lindeberg–Lévy
theorem (p. 357 of {cite}`Billingsley1995`). Feller proved that the Lindeberg condition is also necessary if the greatest of the quotients of
the variances by $s_n^2$ tends to $0$; this is part of Kallenberg's Theorem 6.13 (p. 135 of {cite}`Kallenberg2021`).

The text follows Billingsley (Sections 27 and 29 of {cite}`Billingsley1995`) and Mathlib.

% formalisation-note

The formalisation links on this page point to Mathlib, to the file `Mathlib/Probability/CentralLimitTheorem.lean` (by Thomas
Zhu, Etienne Marion, and Ivo Malinowski), and to the file `Mathlib/Analysis/SpecialFunctions/Complex/LogBounds.lean` (by Michael
Stoll) for one of the lemmas.
