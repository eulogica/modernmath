(sec-strong-law-of-large-numbers)=
# The strong law of large numbers

If an experiment is repeated many times and the repetitions do not influence each other, then the mean of the observed values approaches
the expectation. The strong law of large numbers makes this precise: the convergence holds with probability one as soon as the expectation
exists. In particular, the relative frequency of an event converges to its probability.

This page contains, as its main results, the strong law of large numbers for pairwise independent variables that all have the same
distribution ({prf:ref}`thm-strong-law-of-large-numbers`); the theorem that the sample means do not converge if the expectation does
not exist ({prf:ref}`thm-strong-law-infinite-mean`); and the criterion for independent variables with different distributions by means
of their variances ({prf:ref}`thm-strong-law-variance-criterion`).

It also contains the law for relative frequencies ({prf:ref}`cor-relative-frequencies`); the theorem that almost every real number is
normal in every base ({prf:ref}`thm-borel-normal-numbers`); the uniform convergence of empirical distribution functions
({prf:ref}`def-empirical-distribution-function` and {prf:ref}`thm-glivenko-cantelli`); and the maximal inequality for sums of
independent variables, with the convergence of random series ({prf:ref}`thm-kolmogorov-maximal-inequality` and
{prf:ref}`cor-random-series-variances`).

**Conventions.** All random variables on this page are defined on one probability space $(\Omega,\mathcal{F},P)$. For a sequence
$X_1,X_2,\dots$ of random variables with values in a vector space we write $S_n=X_1+\dots+X_n$. The variables are *pairwise
independent* if $X_j$ and $X_k$ are independent for all $j\neq k$. The expectation of a random variable with values in a Banach space is
its Bochner integral.

(sec-slln-identical)=
## Variables with the same distribution

:::{prf:theorem} Strong law of large numbers
:label: thm-strong-law-of-large-numbers

Let $E$ be a separable Banach space, and let $X_1,X_2,\dots$ be pairwise independent random variables with values in $E$ that all have the
same distribution. Let $\mathbb{E}(\|X_1\|)<\infty$ and $m=\mathbb{E}(X_1)$.

1. The means $\frac1nS_n$ converge to $m$ almost surely.
1. If $1\leq p<\infty$ and $\mathbb{E}(\|X_1\|^p)<\infty$, then $\mathbb{E}\big(\|\frac1nS_n-m\|^p\big)\to0$.
:::

:::{prf:proof}
*Real variables.* The positive parts $X_k^+$ are pairwise independent and have the same distribution, and so are the negative parts.
So let $X_k\geq0$ for all $k$. Put $Y_k=X_k1_{\{X_k\leq k\}}$ and $T_n=Y_1+\dots+Y_n$. Let $\alpha>1$ and $u_n=\lfloor\alpha^n\rfloor$ for
$n\geq0$. The variables $Y_k$ are bounded and pairwise independent, so

$$
\operatorname{Var}(T_n)=\sum_{k=1}^n\operatorname{Var}(Y_k)\leq\sum_{k=1}^n\mathbb{E}\big(X_1^21_{\{X_1\leq k\}}\big)
\leq n\,\mathbb{E}\big(X_1^21_{\{X_1\leq n\}}\big) .
$$

Let $\varepsilon>0$. By Chebyshev's inequality,

$$
\sum_{n\geq0}P\big(|T_{u_n}-\mathbb{E}(T_{u_n})|\geq\varepsilon u_n\big)
\leq\frac1{\varepsilon^2}\,\mathbb{E}\Big(X_1^2\sum_{n\geq0}\frac1{u_n}1_{\{X_1\leq u_n\}}\Big) .
$$

For $x>0$ let $N$ be the least $n$ with $u_n\geq x$. Then $\alpha^N\geq x$. Since $\lfloor y\rfloor\geq\frac y2$ for $y\geq1$, we obtain

$$
\sum_{n:\,u_n\geq x}\frac1{u_n}\leq\sum_{n\geq N}\frac2{\alpha^n}=\frac{2\alpha}{\alpha-1}\,\alpha^{-N}\leq\frac{2\alpha}{(\alpha-1)\,x} .
$$

So the sum of the probabilities is at most $\frac{2\alpha}{(\alpha-1)\varepsilon^2}\,\mathbb{E}(X_1)<\infty$. By the first part of the
Borel–Cantelli lemma, applied for $\varepsilon=\frac1j$ with $j=1,2,\dots$, the quotients $\big(T_{u_n}-\mathbb{E}(T_{u_n})\big)/u_n$
converge to $0$ almost surely. By monotone convergence $\mathbb{E}(Y_k)=\mathbb{E}(X_11_{\{X_1\leq k\}})\to m$, so the means
$\frac1n\mathbb{E}(T_n)$ converge to $m$ as well. Moreover

$$
\sum_{k\geq1}P(X_k\neq Y_k)=\sum_{k\geq1}P(X_1>k)\leq\int_0^\infty P(X_1>t)\,dt=\mathbb{E}(X_1)<\infty .
$$

Hence almost surely $X_k=Y_k$ for all but finitely many $k$, and $(S_n-T_n)/n\to0$. Altogether $S_{u_n}/u_n\to m$ almost surely. For every
$k\geq1$ there is $n$ with $u_n\leq k\leq u_{n+1}$, and since the $X_j$ are nonnegative,

$$
\frac{u_n}{u_{n+1}}\cdot\frac{S_{u_n}}{u_n}\leq\frac{S_k}k\leq\frac{u_{n+1}}{u_n}\cdot\frac{S_{u_{n+1}}}{u_{n+1}} .
$$

The quotients $u_{n+1}/u_n$ converge to $\alpha$. So almost surely every limit point of $S_k/k$ is in $[m/\alpha,\alpha m]$. We take
$\alpha=1+\frac1j$ with $j=1,2,\dots$ and obtain the claim.

*The general case.* Let $p\geq1$ with $\mathbb{E}(\|X_1\|^p)<\infty$; for (1) we take $p=1$. Let $y_1=0,y_2,\dots$ be a dense
sequence in $E$. For $x\in E$ let $h_r(x)$ be the first of the points $y_1,\dots,y_r$ that has the least distance from $x$. The map $h_r$
is measurable and has finitely many values, $\|x-h_r(x)\|\leq\|x\|$, and $h_r(x)\to x$ for $r\to\infty$. By the dominated convergence
theorem $\mathbb{E}(\|X_1-h_r(X_1)\|^p)\to0$. For given $\varepsilon>0$ we choose $r$ such that $h=h_r$ has
$\mathbb{E}(\|X_1-h(X_1)\|^p)\leq\varepsilon^p$. Then also $\mathbb{E}(\|X_1-h(X_1)\|)\leq\varepsilon$, and
$\|m-\mathbb{E}(h(X_1))\|\leq\varepsilon$. Let $H_n=\frac1n\sum_{k\leq n}h(X_k)$. Since $h$ is a finite sum of terms $1_Ay$ with Borel
sets $A$ and $y\in E$, the real case for the variables $1_A(X_k)$ shows that $H_n\to\mathbb{E}(h(X_1))$ almost surely.

(1) The real case for the variables $\|X_k-h(X_k)\|$ gives almost surely

$$
\limsup_n\Big\|\frac1nS_n-m\Big\|\leq\limsup_n\frac1n\sum_{k=1}^n\|X_k-h(X_k)\|+\lim_n\|H_n-\mathbb{E}(h(X_1))\|+\varepsilon\leq2\varepsilon .
$$

This holds for $\varepsilon=\frac1j$ with $j=1,2,\dots$, so the claim follows.

(2) We write $\|Z\|_p=\mathbb{E}(\|Z\|^p)^{1/p}$. By Minkowski's inequality
$\|\frac1nS_n-H_n\|_p\leq\frac1n\sum_{k\leq n}\|X_k-h(X_k)\|_p\leq\varepsilon$. The variables $H_n$ are bounded by a constant, so
$\|H_n-\mathbb{E}(h(X_1))\|_p\to0$ by the dominated convergence theorem. Hence $\limsup_n\|\frac1nS_n-m\|_p\leq2\varepsilon$.
:::

:::{prf:theorem} Sample means without a finite expectation
:label: thm-strong-law-infinite-mean

1. Let $X_1,X_2,\dots$ be pairwise independent random variables with values in $[0,\infty)$ that all have the same distribution, and
   let $\mathbb{E}(X_1)=\infty$. Then $\frac1nS_n\to\infty$ almost surely.
1. Let $X_1,X_2,\dots$ be independent random variables with values in a separable Banach space that all have the same distribution. If
   the sequence $\frac1nS_n$ converges almost surely, then $\mathbb{E}(\|X_1\|)<\infty$.
:::

:::{prf:proof}
(1) For $c>0$ the variables $\min(X_k,c)$ satisfy the assumptions of {prf:ref}`thm-strong-law-of-large-numbers`. So almost surely
$\liminf_n\frac1nS_n\geq\mathbb{E}(\min(X_1,c))$, and the right-hand side tends to $\infty$ for $c\to\infty$ by monotone convergence. (2)
If $\frac1nS_n$ converges, then

$$
\frac1nX_n=\frac1nS_n-\frac{n-1}n\cdot\frac1{n-1}S_{n-1}\to0 .
$$

So the probability that $\|X_n\|>n$ for infinitely many $n$ is $0$. These events are independent. By the second part of the
Borel–Cantelli lemma $\sum_{n\geq1}P(\|X_1\|>n)=\sum_{n\geq1}P(\|X_n\|>n)<\infty$, and
$\mathbb{E}(\|X_1\|)=\int_0^\infty P(\|X_1\|>t)\,dt\leq1+\sum_{n\geq1}P(\|X_1\|>n)$.
:::

For example, let $X_1,X_2,\dots$ be independent variables with the same Cauchy distribution. Every $\frac1nS_n$ has this distribution as
well ({prf:ref}`prop-cauchy-distributions`(4)), and by the theorem the sequence $\frac1nS_n$ does not converge almost surely.

:::{prf:corollary} Relative frequencies
:label: cor-relative-frequencies

Let $A_1,A_2,\dots$ be pairwise independent events that all have the probability $p$. For almost every $\omega\in\Omega$ the relative
frequency $\frac1n|\{k\leq n:\omega\in A_k\}|$ converges to $p$.
:::

:::{prf:proof}
This is {prf:ref}`thm-strong-law-of-large-numbers`(1) for the indicator functions of the events $A_k$.
:::

(sec-slln-applications)=
## Normal numbers and empirical distributions

:::{prf:theorem} Borel's theorem on normal numbers
:label: thm-borel-normal-numbers

Let $b\geq2$ be an integer. For $x\in[0,1)$ and $n\geq1$ let $d_n(x)\in\{0,\dots,b-1\}$ be the remainder of $\lfloor b^nx\rfloor$ after
division by $b$, the $n$th digit of $x$ in the base $b$. For almost every $x\in[0,1)$ with respect to Lebesgue measure the following holds
for every base $b$ and every finite sequence $w=(w_1,\dots,w_k)$ of digits in the base $b$: the relative frequency

$$
\frac1n\,\big|\{j\in\{0,\dots,n-1\}:d_{j+1}(x)=w_1,\dots,d_{j+k}(x)=w_k\}\big|
$$

converges to $b^{-k}$ for $n\to\infty$.
:::

:::{prf:proof}
There are only countably many pairs $(b,w)$, so we may fix one. Lebesgue measure on $[0,1)$ is a probability measure. For given digits
$e_1,\dots,e_n$ the set of all $x\in[0,1)$ with $d_i(x)=e_i$ for $i\leq n$ is an interval of the length $b^{-n}$. By addition over the
digits with $i\notin J$ we obtain $P(d_i=e_i\text{ for }i\in J)=b^{-|J|}$ for every nonempty finite set $J$. So the random variables
$d_1,d_2,\dots$ are independent by {prf:ref}`thm-independent-pi-systems`, and $P(d_i=e)=\frac1b$ for each digit $e$. Let
$r\in\{0,\dots,k-1\}$. The events

$$
A_i=\{d_{ik+r+1}=w_1,\dots,d_{ik+r+k}=w_k\}\qquad(i=0,1,2,\dots)
$$

depend on disjoint blocks of digits, so they are independent by {prf:ref}`prop-independent-blocks`, and each has the probability
$b^{-k}$. By {prf:ref}`cor-relative-frequencies` almost every $x$ is in $A_i$ for a proportion of the indices $i$ that converges to
$b^{-k}$. The numbers $j<n$ of the form $j=ik+r$ are a proportion of all $j<n$ that converges to $\frac1k$. The claim follows by addition
over the $k$ values of $r$.
:::

A number with the property in the theorem for all $b$ is called *absolutely normal*. The theorem does not provide an example. The
exceptional set is a null set, but it is uncountable: it contains, for example, all numbers in $[0,1)$ that have no digit $1$ in the base
$3$.

:::{prf:definition} Empirical distribution function
:label: def-empirical-distribution-function

Let $X_1,X_2,\dots$ be real random variables. The *empirical distribution functions* are the random functions

$$
\widehat F_n(x)=\frac1n\,|\{k\leq n:X_k\leq x\}|\qquad(n\geq1,\ x\in\mathbb{R}) .
$$
:::

For every $\omega\in\Omega$ the function $\widehat F_n$ is the distribution function of the probability measure on $\mathbb{R}$ that gives
the mass $\frac1n$ to each of the points $X_1(\omega),\dots,X_n(\omega)$, counted with multiplicity.

:::{prf:theorem} Glivenko–Cantelli theorem
:label: thm-glivenko-cantelli

Let $X_1,X_2,\dots$ be pairwise independent real random variables that all have the distribution function $F$. Then
$\sup_{x\in\mathbb{R}}|\widehat F_n(x)-F(x)|\to0$ almost surely.
:::

:::{prf:proof}
The functions $F$ and $\widehat F_n$ are right-continuous, so the supremum over all rational $x$ is the same, and it is a random variable.
We write $F(x-)$ for the limit of $F$ at $x$ from the left, so that $F(x-)=P(X_1<x)$, and similarly for $\widehat F_n$. By
{prf:ref}`cor-relative-frequencies`, applied to the events $X_k\leq x$ and to the events $X_k<x$, for every fixed $x$ we have almost
surely $\widehat F_n(x)\to F(x)$ and $\widehat F_n(x-)\to F(x-)$. Let $r\geq2$ be an integer, and let $x_j=\inf\{x:F(x)\geq\frac jr\}$ for
$0<j<r$. Then $F(x_j-)\leq\frac jr\leq F(x_j)$. We put $x_0=-\infty$ and $x_r=\infty$, with the value $0$ of $F$ and $\widehat F_n$ at
$-\infty$ and the value $1$ of $F(x-)$ and $\widehat F_n(x-)$ at $\infty$. Let $D_n$ be the greatest of the numbers
$|\widehat F_n(x_j)-F(x_j)|$ and $|\widehat F_n(x_j-)-F(x_j-)|$ for $0<j<r$. If $x_{j-1}\leq x<x_j$, then

$$
\begin{gathered}
\widehat F_n(x)\leq\widehat F_n(x_j-)\leq F(x_j-)+D_n\leq F(x_{j-1})+\frac1r+D_n\leq F(x)+\frac1r+D_n,\\
\widehat F_n(x)\geq\widehat F_n(x_{j-1})\geq F(x_{j-1})-D_n\geq F(x_j-)-\frac1r-D_n\geq F(x)-\frac1r-D_n .
\end{gathered}
$$

So the supremum is at most $\frac1r+D_n$, and $D_n\to0$ almost surely. This holds for every $r$.
:::

(sec-slln-variances)=
## Independent variables with different distributions

:::{prf:theorem} Kolmogorov's maximal inequality
:label: thm-kolmogorov-maximal-inequality

Let $X_1,\dots,X_n$ be independent square integrable real random variables with the expectation $0$. For every $a>0$

$$
P\Big(\max_{1\leq k\leq n}|S_k|\geq a\Big)\leq\frac1{a^2}\operatorname{Var}(S_n)=\frac1{a^2}\sum_{k=1}^n\operatorname{Var}(X_k) .
$$
:::

:::{prf:proof}
Let $A_k$ be the event that $|S_k|\geq a$ and $|S_j|<a$ for all $j<k$. The events $A_1,\dots,A_n$ are disjoint. The variable $S_k1_{A_k}$
is a function of $X_1,\dots,X_k$, so it is independent of $S_n-S_k$, and $\mathbb{E}(S_k1_{A_k}(S_n-S_k))=0$. Hence

$$
\mathbb{E}(S_n^21_{A_k})\geq\mathbb{E}(S_k^21_{A_k})+2\,\mathbb{E}\big(S_k1_{A_k}(S_n-S_k)\big)\geq a^2P(A_k) .
$$

The sum over $k$ gives $\operatorname{Var}(S_n)=\mathbb{E}(S_n^2)\geq a^2P(\bigcup_kA_k)$.
:::

:::{prf:corollary} Random series with summable variances
:label: cor-random-series-variances

Let $X_1,X_2,\dots$ be independent square integrable real random variables with the expectation $0$. If
$\sum_{n\geq1}\operatorname{Var}(X_n)<\infty$, then the series $\sum_{n\geq1}X_n$ converges almost surely.
:::

:::{prf:proof}
Let $\varepsilon>0$ and $n\geq1$. By {prf:ref}`thm-kolmogorov-maximal-inequality` for the variables $X_{n+1},\dots,X_{n+r}$, in the
limit $r\to\infty$, the probability that $|S_{n+k}-S_n|\geq\varepsilon$ for some $k\geq1$ is at most
$\varepsilon^{-2}\sum_{j>n}\operatorname{Var}(X_j)$. This tends to $0$ for $n\to\infty$. So almost surely there is $n$ with
$|S_{n+k}-S_n|<\varepsilon$ for all $k$. We take $\varepsilon=\frac1j$ with $j=1,2,\dots$ and conclude that $(S_n)$ is almost surely a
Cauchy sequence.
:::

For example, let $\varepsilon_1,\varepsilon_2,\dots$ be independent with the values $1$ and $-1$, each with the probability $\frac12$.
Then the harmonic series with random signs, $\sum_n\frac{\varepsilon_n}n$, converges almost surely, although the harmonic series diverges.

:::{prf:theorem} Variance criterion for the strong law
:label: thm-strong-law-variance-criterion

Let $X_1,X_2,\dots$ be independent square integrable real random variables. If

$$
\sum_{n\geq1}\frac{\operatorname{Var}(X_n)}{n^2}<\infty,
$$

then $\frac1n\big(S_n-\mathbb{E}(S_n)\big)\to0$ almost surely.
:::

:::{prf:proof}
We subtract the expectations and assume that $\mathbb{E}(X_n)=0$. Let $v_k=\operatorname{Var}(X_k)$ and $\varepsilon>0$, and let $B_n$ be
the event that $|S_k|\geq\varepsilon2^n$ for some $k\leq2^n$. By {prf:ref}`thm-kolmogorov-maximal-inequality`

$$
\sum_{n\geq0}P(B_n)\leq\frac1{\varepsilon^2}\sum_{n\geq0}4^{-n}\sum_{k\leq2^n}v_k
=\frac1{\varepsilon^2}\sum_{k\geq1}v_k\sum_{n:\,2^n\geq k}4^{-n}\leq\frac4{3\varepsilon^2}\sum_{k\geq1}\frac{v_k}{k^2}<\infty,
$$

because the inner sum is a geometric series with the first term at most $k^{-2}$. By the Borel–Cantelli lemma almost surely only finitely
many of the events $B_n$ happen. If $B_n$ does not happen and $2^{n-1}<k\leq2^n$, then $|S_k|<\varepsilon2^n<2\varepsilon k$. So
$\limsup_k\frac1k|S_k|\leq2\varepsilon$ almost surely. We take $\varepsilon=\frac1j$ with $j=1,2,\dots$.
:::

The condition holds, for example, if the variances are bounded. For convergence in mean square it suffices that the variables are
uncorrelated and that $\frac1{n^2}\sum_{k\leq n}\operatorname{Var}(X_k)\to0$, because this is the variance of $\frac1nS_n$
({prf:ref}`thm-variance-of-sums`(2)). Convergence in probability then follows from Chebyshev's inequality
({prf:ref}`thm-chebyshev-inequality`).

% history

Kallenberg gives the following account (p. 856 of {cite}`Kallenberg2021`). The weak law of large numbers, with convergence in probability, was
first obtained by Bernoulli in 1713 for repeated trials, and generalised by Bienaymé, Chebyshev, and Markov. Borel stated the strong law
for repeated trials in 1909, and the first rigorous proof is due to Faber in 1910. In 1933 Kolmogorov showed that the existence of the
expectation is necessary and sufficient for the strong law for independent variables with the same distribution. The convergence of
empirical distribution functions was proved in stages by Glivenko and Cantelli in 1933. We have not read the works of Bernoulli, Markov,
Faber, Glivenko, and Cantelli named here for this page.

The proof of {prf:ref}`thm-strong-law-of-large-numbers` for real variables is due to Etemadi, as Billingsley says; it replaces a chain
of earlier results and needs independence only in pairs (pp. 282–284 of {cite}`Billingsley1995`). We have not read Etemadi's paper of 1981 for
this page. The case of Banach spaces follows Mathlib. {prf:ref}`thm-borel-normal-numbers` carries Borel's name in the book of
Billingsley, who calls it a special case of the strong law (p. 9 of {cite}`Billingsley1995`).

Kolmogorov published the criterion of {prf:ref}`thm-strong-law-variance-criterion` in a note of 1930. It is stated there that the
condition cannot be weakened: if the series diverges for a sequence of numbers $v_n$, then there are independent variables with the
variances $v_n$ for which the strong law does not hold (p. 911 of {cite}`Kolmogorov1930`). The proof on this page is the one of the note.
According to Kallenberg, the convergence theorem for random series goes back to Khinchin and Kolmogorov in 1925, and the maximal
inequality to Kolmogorov's work of 1928 and 1929 (p. 856 of {cite}`Kallenberg2021`).

The text follows Billingsley (Sections 20 and 22 of {cite}`Billingsley1995`), Kallenberg (Chapter 5 of {cite}`Kallenberg2021`), and Mathlib.

% formalisation-note

The formalisation links on this page point to Mathlib, to the file `Mathlib/Probability/StrongLaw.lean` (by Sébastien Gouëzel).
