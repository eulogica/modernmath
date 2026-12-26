---
description: "Dirichlet series and their abscissa of absolute convergence, products and Dirichlet convolution, derivatives, uniqueness of the coefficients, Landau's theorem on nonnegative coefficients, and Euler products."
---

(sec-dirichlet-series)=
# Dirichlet series

A Dirichlet series is a series $\sum_{n=1}^\infty f(n)n^{-s}$ in a complex variable $s$, whose
coefficients are the values of an arithmetic function $f$. If it converges absolutely at some
point, then it does so on a half-plane, where it represents a holomorphic function. The product of
two Dirichlet series corresponds to the Dirichlet convolution of their coefficients. If $f$ is
multiplicative, then the series is equal to a product over the prime numbers, its Euler product,
wherever it converges absolutely.

The simplest example is the series $\zeta(s)=\sum_{n=1}^\infty n^{-s}$ of the Riemann zeta function, whose coefficients are all $1$. It
converges absolutely for $\operatorname{Re}s>1$ ({prf:ref}`ex-zeta-half-plane`).

This page contains the following statements.

- {prf:ref}`def-dirichlet-series`: Dirichlet series and the abscissa of absolute convergence.
- {prf:ref}`prop-dirichlet-series-convergence`: the half-plane of absolute convergence and the growth of the coefficients.
- {prf:ref}`thm-dirichlet-series-holomorphic`: holomorphy and derivatives.
- {prf:ref}`thm-dirichlet-series-convolution`: sums, products, and convolutions.
- {prf:ref}`thm-dirichlet-series-uniqueness`: uniqueness of the coefficients.
- {prf:ref}`thm-dirichlet-series-partial-sums`: convergence and holomorphy from bounds for the partial sums of the coefficients.
- {prf:ref}`thm-landau-dirichlet-series`: Landau's theorem on Dirichlet series with nonnegative coefficients.
- {prf:ref}`def-completely-multiplicative-function`: completely multiplicative functions.
- {prf:ref}`thm-euler-product`: Euler products.
- {prf:ref}`prop-dirichlet-series-completely-multiplicative`: reciprocals and logarithmic derivatives.
- {prf:ref}`prop-dirichlet-series-examples`: the Dirichlet series of some arithmetic functions.

Throughout, $f$ and $g$ are arithmetic functions with complex values ({prf:ref}`def-arithmetic-function`), and $f*g$ is their Dirichlet
convolution. The letter $p$ denotes prime numbers. For an integer $n\geq1$ and $s\in\mathbb{C}$ let $n^{-s}=e^{-s\log n}$. So $|n^{-s}|=n^{-\sigma}$ with
$\sigma=\operatorname{Re}s$, and $(mn)^{-s}=m^{-s}n^{-s}$.

:::{prf:definition} Dirichlet series
:label: def-dirichlet-series

The *Dirichlet series* of $f$ is the series
$$
L(f,s)=\sum_{n=1}^\infty f(n)\,n^{-s}
$$
for $s\in\mathbb{C}$. Its *abscissa of absolute convergence* $\sigma_{\mathrm a}(f)\in[-\infty,\infty]$ is the infimum of the real
numbers $\sigma$ with $\sum_{n=1}^\infty|f(n)|n^{-\sigma}<\infty$. It is $\infty$ if there is no such number.
:::

:::{prf:proposition} Half-plane of absolute convergence
:label: prop-dirichlet-series-convergence

Let $f$ be an arithmetic function.

1. The series $L(f,s)$ converges absolutely for $\operatorname{Re}s>\sigma_{\mathrm a}(f)$, but not for
   $\operatorname{Re}s<\sigma_{\mathrm a}(f)$.
1. Let $r$ and $C$ be real numbers with $|f(n)|\leq Cn^r$ for all $n\geq1$. Then $\sigma_{\mathrm a}(f)\leq r+1$.
1. If the series $L(f,s_0)$ converges, not necessarily absolutely, then there is a number $C$ with
   $|f(n)|\leq Cn^{\operatorname{Re}s_0}$ for all $n\geq1$, and $\sigma_{\mathrm a}(f)\leq\operatorname{Re}s_0+1$.

:::

:::{prf:proof}
(1) The series $\sum_n|f(n)n^{-s}|$ is $\sum_n|f(n)|n^{-\sigma}$ with $\sigma=\operatorname{Re}s$. If it converges for one $\sigma$, it converges for all larger
ones.

(2) For $\sigma>r+1$ we have $\sum_n|f(n)|n^{-\sigma}\leq C\sum_nn^{-(\sigma-r)}$, and this is finite, because
$n^{-c}\leq\int_{n-1}^nx^{-c}\,dx$ for $c=\sigma-r>1$ and $n\geq2$.

(3) The terms $f(n)n^{-s_0}$ of a convergent series are bounded. So the first claim holds, and the second one follows from (2).
:::

For the constant function $\iota_0$ with the value $1$ we have $\sigma_{\mathrm a}(\iota_0)=1$, because $\sum_n\frac1n=\infty$. If $f(n)=0$
for all large $n$, then $\sigma_{\mathrm a}(f)=-\infty$. If $f(n)=n!$, then $\sigma_{\mathrm a}(f)=\infty$.

:::{prf:theorem} Holomorphy and derivatives
:label: thm-dirichlet-series-holomorphic

Let $\sigma_{\mathrm a}(f)<\infty$. The function $s\mapsto L(f,s)$ is holomorphic on the half-plane
$\operatorname{Re}s>\sigma_{\mathrm a}(f)$. For every integer $k\geq0$ the Dirichlet series with the coefficients $(\log n)^kf(n)$ has the
same abscissa of absolute convergence, and for $\operatorname{Re}s>\sigma_{\mathrm a}(f)$ the $k$-th derivative is
$$
L^{(k)}(f,s)=(-1)^k\sum_{n=1}^\infty(\log n)^kf(n)\,n^{-s}.
$$
:::

:::{prf:proof}
For every $\varepsilon>0$ there is a number $C$ with $(\log n)^k\leq Cn^\varepsilon$ for all $n\geq1$, and $(\log n)^k\geq1$ for $n\geq3$. So
$\sum_n(\log n)^k|f(n)|n^{-\sigma}$ converges for $\sigma>\sigma_{\mathrm a}(f)$, and it diverges for $\sigma<\sigma_{\mathrm a}(f)$. This
is the claim on the abscissa.

The functions $n^{-s}$ are entire with $k$-th derivative $(-\log n)^kn^{-s}$. Let $\sigma_1>\sigma_{\mathrm a}(f)$. On the half-plane
$\operatorname{Re}s>\sigma_1$ we have $|f(n)n^{-s}|\leq u_n$ with $u_n=|f(n)|n^{-\sigma_1}$ and $\sum_nu_n<\infty$. So
{prf:ref}`cor-holomorphic-series` gives the claims on this half-plane, and $\sigma_1$ was arbitrary.
:::

:::{prf:theorem} Sums and convolutions
:label: thm-dirichlet-series-convolution

Let $s$ be a complex number for which $L(f,s)$ and $L(g,s)$ converge absolutely.

1. For $a,b\in\mathbb{C}$ the series $L(af+bg,s)$ converges absolutely, and $L(af+bg,s)=a\,L(f,s)+b\,L(g,s)$.
1. The series $L(f*g,s)$ converges absolutely, and $L(f*g,s)=L(f,s)\,L(g,s)$.
1. If $f*g=\varepsilon$, where $\varepsilon(1)=1$ and $\varepsilon(n)=0$ for $n\geq2$, then $L(f,s)\neq0$ and $L(g,s)=L(f,s)^{-1}$.

:::

:::{prf:proof}
(1) This is clear.

(2) The double series $\sum_{a,b\geq1}f(a)a^{-s}g(b)b^{-s}$ converges absolutely, and its sum is $L(f,s)L(g,s)$. We collect the terms with
$ab=n$. Since $a^{-s}b^{-s}=n^{-s}$ for them, their sum is $(f*g)(n)n^{-s}$. The
sum of the numbers $|(f*g)(n)n^{-s}|$ is at most $\sum_{a,b}|f(a)a^{-s}|\,|g(b)b^{-s}|$, which is finite.

(3) This follows from (2), because $L(\varepsilon,s)=1$.
:::

:::{prf:theorem} Uniqueness of the coefficients
:label: thm-dirichlet-series-uniqueness

Let $\sigma_{\mathrm a}(f)<\infty$ and $\sigma_{\mathrm a}(g)<\infty$. Let $s_1,s_2,\ldots$ be complex numbers with
$\operatorname{Re}s_k\to\infty$ and $L(f,s_k)=L(g,s_k)$ for all $k$. Then $f=g$.
:::

:::{prf:proof}
Let $h=f-g$, and assume that $h\neq0$. Let $m$ be the smallest integer with $h(m)\neq0$, and let $c$ be a real number with
$\sum_n|h(n)|n^{-c}<\infty$. Let $\operatorname{Re}s=\sigma>c$. For $n>m$ we have
$\bigl(\frac mn\bigr)^\sigma\leq\bigl(\frac mn\bigr)^c\bigl(\frac m{m+1}\bigr)^{\sigma-c}$. So
$$
|m^sL(h,s)-h(m)|=\Bigl|\sum_{n>m}h(n)\Bigl(\frac mn\Bigr)^s\Bigr|\leq\Bigl(\frac m{m+1}\Bigr)^{\sigma-c}m^c\sum_{n>m}|h(n)|n^{-c},
$$
and the right-hand side tends to $0$ for $\sigma\to\infty$. But $L(h,s_k)=0$ for all $k$ with $\operatorname{Re}s_k>c$. So $h(m)=0$, a contradiction.
:::

:::{prf:theorem} Partial sums of the coefficients
:label: thm-dirichlet-series-partial-sums

For $x\geq1$ let $A(x)=\sum_{n\leq x}f(n)$. Let $r\geq0$ and $C\geq0$ be real numbers with $|A(x)|\leq Cx^r$ for all $x\geq1$. Then the series
$L(f,s)$ converges for all $s$ with $\operatorname{Re}s>r$, possibly not absolutely. Its sum is a holomorphic function of $s$ on this
half-plane, and
$$
L(f,s)=s\int_1^\infty A(x)\,x^{-s-1}\,dx,\qquad|L(f,s)|\leq\frac{C|s|}{\operatorname{Re}s-r}.
$$
:::

:::{prf:proof}
Let $X\geq1$ be an integer. For $n\leq X$ we have $n^{-s}=X^{-s}+s\int_n^Xx^{-s-1}\,dx$. We multiply by $f(n)$ and sum over $n\leq X$. This gives
$$
\sum_{n=1}^Xf(n)n^{-s}=A(X)X^{-s}+s\int_1^XA(x)\,x^{-s-1}\,dx.
$$
Let $\delta>0$ and $\operatorname{Re}s\geq r+\delta$. Then $|A(X)X^{-s}|\leq CX^{-\delta}$, and
$$
\int_X^\infty|A(x)x^{-s-1}|\,dx\leq C\int_X^\infty x^{-\delta-1}\,dx=\frac C\delta X^{-\delta}.
$$
For $X\to\infty$ we get the convergence of $L(f,s)$ and the integral formula. The estimate follows from
$\int_1^\infty|A(x)x^{-s-1}|\,dx\leq\frac C{\operatorname{Re}s-r}$. The difference of $L(f,s)$ and its partial sum up to $X$ has an absolute value of
at most $C\bigl(1+\frac{|s|}\delta\bigr)X^{-\delta}$. So the partial sums, which are entire functions, converge locally uniformly on
the half-plane $\operatorname{Re}s>r$, and the sum is holomorphic by {prf:ref}`thm-weierstrass-convergence`.
:::

For example, let $f(n)=(-1)^{n-1}$. Then $A(x)\in\{0,1\}$, and $\sum_n(-1)^{n-1}n^{-s}$ converges for $\operatorname{Re}s>0$, although
$\sigma_{\mathrm a}(f)=1$.

:::{prf:theorem} Landau's theorem on nonnegative coefficients
:label: thm-landau-dirichlet-series

Let $f(n)\geq0$ for all $n\geq1$, and let $\sigma_{\mathrm a}(f)<\infty$.

1. If $\sigma_{\mathrm a}(f)$ is a real number, then there is no holomorphic function on an open set that contains the point
   $\sigma_{\mathrm a}(f)$ and the half-plane $\operatorname{Re}s>\sigma_{\mathrm a}(f)$ and that agrees with $L(f,s)$ on this half-plane.
1. Let $c$ and $b$ be real numbers, and let $G$ be a holomorphic function on the half-plane $\operatorname{Re}s>c$ with $G(s)=L(f,s)$ for
   all real numbers $s>b$ for which the series converges. Then $\sigma_{\mathrm a}(f)\leq c$, and $G(s)=L(f,s)$ for all $s$ with $\operatorname{Re}s>c$.

:::

:::{prf:proof}
(1) Let $\sigma_0=\sigma_{\mathrm a}(f)$ be real, and assume that $G$ is a holomorphic function on an open set $U$ as described. The closed disc with the
centre $\sigma_0+1$ and the radius $1$ is a compact subset of $U$, because its only point outside the half-plane is $\sigma_0$. So there is a number $\varepsilon>0$ such
that $U$ contains the open disc with the same centre and the radius $1+2\varepsilon$. By {prf:ref}`thm-holomorphic-analytic` the Taylor
series of $G$ at $\sigma_0+1$ converges on this disc. By {prf:ref}`thm-dirichlet-series-holomorphic`,
$$
G(\sigma_0-\varepsilon)=\sum_{k=0}^\infty\frac{(-1-\varepsilon)^k}{k!}\,G^{(k)}(\sigma_0+1)
=\sum_{k=0}^\infty\sum_{n=1}^\infty\frac{(1+\varepsilon)^k(\log n)^k}{k!}\,f(n)\,n^{-\sigma_0-1}.
$$
All terms of the double series are nonnegative, so we can interchange the two sums. For each $n$ the sum over $k$ is
$n^{1+\varepsilon}f(n)n^{-\sigma_0-1}$. So $\sum_nf(n)n^{-(\sigma_0-\varepsilon)}<\infty$, which contradicts the definition of $\sigma_0$.

(2) Let $\sigma_1$ be the larger one of the numbers $\sigma_{\mathrm a}(f)$ and $c$. For $\operatorname{Re}s>\sigma_1$ both functions are
holomorphic, and they agree for all large real numbers $s$. So they agree on this half-plane by {prf:ref}`thm-identity-theorem`. If
$\sigma_{\mathrm a}(f)>c$, then $G$ contradicts (1). So $\sigma_{\mathrm a}(f)\leq c$.
:::

The condition on the signs cannot be omitted. For $f(n)=(-1)^{n-1}$ we have $\sigma_{\mathrm a}(f)=1$, but by
{prf:ref}`thm-dirichlet-series-partial-sums` the function $L(f,s)$ is the restriction of a holomorphic function on the half-plane
$\operatorname{Re}s>0$.

:::{prf:definition} Completely multiplicative function
:label: def-completely-multiplicative-function

The arithmetic function $f$ is *completely multiplicative* if $f(1)=1$ and $f(mn)=f(m)f(n)$ for all positive integers $m$ and $n$.
:::

A completely multiplicative function is multiplicative ({prf:ref}`def-multiplicative-function`), and it is determined by its values at
the prime numbers. The functions $\iota_k$ with $\iota_k(n)=n^k$ and the restrictions of the Dirichlet characters to the positive integers
are completely multiplicative ({prf:ref}`def-dirichlet-character`).

:::{prf:theorem} Euler products
:label: thm-euler-product

Let $f$ be multiplicative, and let $s$ be a complex number for which $L(f,s)$ converges absolutely.

1. For every $\varepsilon>0$ there is a finite set $P_0$ of prime numbers such that for every finite set $P\supseteq P_0$ of prime numbers
   $$
   \Bigl|L(f,s)-\prod_{p\in P}\Bigl(\sum_{k=0}^\infty f(p^k)\,p^{-ks}\Bigr)\Bigr|<\varepsilon.
   $$
   In particular
   $$
   L(f,s)=\prod_p\sum_{k=0}^\infty f(p^k)\,p^{-ks},
   $$
   where the product is taken over the prime numbers in increasing order, or in any other order.
1. If $f$ is completely multiplicative, then $|f(p)p^{-s}|<1$ for all prime numbers $p$, and
   $$
   L(f,s)=\prod_p\frac1{1-f(p)p^{-s}}.
   $$

:::

:::{prf:proof}
(1) Let $P$ be a finite set of prime numbers, and let $N(P)$ be the set of the positive integers all of whose prime divisors are in $P$. The
series $\sum_kf(p^k)p^{-ks}$ are parts of the absolutely convergent series $L(f,s)$. So we can multiply finitely many of them term by term.
By {prf:ref}`thm-fundamental-theorem-arithmetic` every element of $N(P)$ is a product of powers $p^{k_p}$ with $p\in P$ in exactly one
way, and by {prf:ref}`prop-multiplicative-functions`(1) we get
$$
\prod_{p\in P}\Bigl(\sum_{k=0}^\infty f(p^k)\,p^{-ks}\Bigr)=\sum_{n\in N(P)}f(n)\,n^{-s}.
$$
Let $x\geq1$ be such that $\sum_{n>x}|f(n)n^{-s}|<\varepsilon$, and let $P_0$ be the set of the prime numbers $p\leq x$. If $P\supseteq P_0$,
then $N(P)$ contains all positive integers $n\leq x$, and the claim follows.

(2) Here $f(p^k)p^{-ks}=(f(p)p^{-s})^k$. Since the series with these terms converges, $|f(p)p^{-s}|<1$, and the sum of the series is
$(1-f(p)p^{-s})^{-1}$.
:::

:::{prf:proposition} Completely multiplicative coefficients
:label: prop-dirichlet-series-completely-multiplicative

Let $f$ be completely multiplicative.

1. If $L(f,s)$ converges absolutely, then $L(f,s)\neq0$, and
   $$
   \frac1{L(f,s)}=\sum_{n=1}^\infty\mu(n)f(n)\,n^{-s}
   $$
   with an absolutely convergent series.
1. For $\operatorname{Re}s>\sigma_{\mathrm a}(f)$,
   $$
   -\frac{L'(f,s)}{L(f,s)}=\sum_{n=1}^\infty\Lambda(n)f(n)\,n^{-s}
   $$
   with an absolutely convergent series.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-moebius-convolution`(1),
$$
(\mu f*f)(n)=\sum_{d\mid n}\mu(d)\,f(d)\,f\Bigl(\frac nd\Bigr)=f(n)\sum_{d\mid n}\mu(d)=\varepsilon(n).
$$
Since $|\mu f|\leq|f|$, the claim
follows from {prf:ref}`thm-dirichlet-series-convolution`(3).

(2) By {prf:ref}`prop-von-mangoldt-sum`,
$(\Lambda f*f)(n)=f(n)\sum_{d\mid n}\Lambda(d)=f(n)\log n$. Since $|\Lambda(n)f(n)|\leq|f(n)|\log n$, the series $L(\Lambda f,s)$ converges absolutely
by {prf:ref}`thm-dirichlet-series-holomorphic`, and by the same theorem and {prf:ref}`thm-dirichlet-series-convolution`(2) we have
$-L'(f,s)=L(\Lambda f,s)\,L(f,s)$. We divide by $L(f,s)$, which is not $0$ by (1).
:::

:::{prf:proposition} Dirichlet series of arithmetic functions
:label: prop-dirichlet-series-examples

Let $\zeta(s)=\sum_{n=1}^\infty n^{-s}$ for $\operatorname{Re}s>1$. All series here converge absolutely.

1. For $\operatorname{Re}s>1$ we have $\zeta(s)\neq0$ and
   $$
   \zeta(s)=\prod_p\frac1{1-p^{-s}},\qquad\frac1{\zeta(s)}=\sum_{n=1}^\infty\frac{\mu(n)}{n^s},\qquad
   -\frac{\zeta'(s)}{\zeta(s)}=\sum_{n=1}^\infty\frac{\Lambda(n)}{n^s}.
   $$
1. Let $k\geq0$ be an integer. For $\operatorname{Re}s>k+1$ we have
   $\sum_{n=1}^\infty\sigma_k(n)n^{-s}=\zeta(s)\zeta(s-k)$. In particular, the numbers $\sigma_0(n)$ of the divisors of $n$ are the coefficients
   of $\zeta(s)^2$.
1. For $\operatorname{Re}s>2$ we have $\sum_{n=1}^\infty\varphi(n)n^{-s}=\frac{\zeta(s-1)}{\zeta(s)}$.

:::

:::{prf:proof}
(1) This is {prf:ref}`thm-euler-product`(2) and {prf:ref}`prop-dirichlet-series-completely-multiplicative` for the function
$f=\iota_0$.

(2) and (3) For $\iota_k(n)=n^k$ we have $L(\iota_k,s)=\zeta(s-k)$ if $\operatorname{Re}s>k+1$. By {prf:ref}`prop-divisor-functions`,
$\sigma_k=\iota_k*\iota_0$ and $\varphi=\mu*\iota_1$. So the claims follow from {prf:ref}`thm-dirichlet-series-convolution`(2) and (1).
:::

The Euler product implies that there are infinitely many prime numbers. For real numbers $s>1$ that tend to $1$, the sum $\zeta(s)$ tends to
$\infty$, because $\sum_n\frac1n=\infty$. If there were only finitely many prime numbers, then $\prod_p(1-p^{-s})^{-1}$ would have the
finite limit $\prod_p(1-p^{-1})^{-1}$.

% history

In a paper that was printed in 1744 Euler proved that the sum $\sum_nn^{-s}$ is equal to the
product $\prod_p(1-p^{-s})^{-1}$, and that the sum of the reciprocals of the prime numbers is
infinite (Theorems 8 and 19, pp. 174–175 and 187–188 of {cite}`Euler1744`). The product formula is
also the basis of his proof that there are infinitely many prime numbers (Chapter 1, pp. 1–2 of
{cite}`Davenport1980`), and Riemann begins his paper of 1859 with it {cite:p}`Riemann1859`. In his
work of 1837 on prime numbers in arithmetic progressions, Dirichlet proved the product formula for
the series that are now called Dirichlet $L$-functions, for real $s>1$. He pointed out that this
condition is necessary for his argument, because the sum of a series that does not converge
absolutely depends on the order of its terms (Sections 1 and 8 of {cite}`Dirichlet1837`).

Hardy and Riesz wrote a tract on the general series $\sum_na_ne^{-\lambda_ns}$, where
$\lambda_1<\lambda_2<\cdots$ tends to infinity; the series of this page are the case
$\lambda_n=\log n$. They attribute the theorem on the half-plane of convergence to Jensen, and the
uniform convergence in angular regions to Cahen (Chapter II, pp. 3–4 of {cite}`HardyRiesz1915`).
{prf:ref}`thm-landau-dirichlet-series` was proved for Dirichlet series by Landau, in a paper of
1905 on a theorem of Chebyshev. He writes that Vivanti stated the corresponding theorem on power
series in 1893, and that Pringsheim published a proof at about the same time (pp. 534 and 536 of
{cite}`Landau1905`). He adds that, as far as he knows, the theorem on Dirichlet series has not been
stated or used before (p. 537 of {cite}`Landau1905`). The proof given here is the one in the tract of Hardy and Riesz (Chapter II,
Theorem 10 of {cite}`HardyRiesz1915`).

The book of Serre develops the part of the theory of Dirichlet series and Euler products that the
proof of Dirichlet's theorem needs (Chapter VI, Sections 2 and 3 of {cite}`Serre1973`).
{prf:ref}`prop-dirichlet-series-completely-multiplicative` is, for Dirichlet characters, in the
book of Iwaniec and Kowalski (Section 3.2 of {cite}`IwaniecKowalski2004`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib Dirichlet series are called $L$-series. Their definition
is in `Mathlib/NumberTheory/LSeries/Basic.lean` (by Aaron Anderson and Michael Stoll), and the abscissa of absolute convergence,
the derivatives, the convolution, and the uniqueness of the coefficients are in the files `Convergence.lean`,
`Deriv.lean`, `Convolution.lean`, and `Injectivity.lean` of the folder
`Mathlib/NumberTheory/LSeries` (all by Michael Stoll). The integral over the partial sums of the coefficients is in
`Mathlib/NumberTheory/LSeries/SumCoeff.lean` (by Xavier Roblot). Euler products are in
`Mathlib/NumberTheory/EulerProduct/Basic.lean` (by Michael Stoll), for functions with values in a complete normed commutative
ring. Tau Ceti (by the Tau Ceti contributors) has the series that do not converge absolutely, in
`TauCeti/NumberTheory/LSeries/Convergence.lean`, Landau's theorem, in `TauCeti/NumberTheory/LSeries/Landau/Basic.lean`,
and the Dirichlet series of the divisor functions and of Euler's function, in the folder `TauCeti/NumberTheory/LSeries`. The file
`CompletelyMultiplicative.lean` of the folder `TauCeti/NumberTheory/ArithmeticFunction` (by Arend Mellendijk and the Tau
Ceti contributors) treats the completely multiplicative arithmetic functions.
