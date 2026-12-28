---
description: "The characteristic function of a random vector determines its distribution, turns sums of independent variables into products, and describes convergence in distribution."
---

(sec-characteristic-functions)=
# Characteristic functions

The characteristic function of a random vector $X$ is the function $t\mapsto\int e^{iX\cdot t}\,dP$. It is the Fourier transform of the
distribution of $X$, up to the choice of the constants, and it exists for every random vector. It determines the distribution, it turns
sums of independent random variables into products, and the moments of $X$ are the derivatives of the function at $0$. Convergence in
distribution amounts to convergence of the characteristic functions at every point, which is the reason for their use in the proofs of
limit theorems.

This page contains, as its main results, the theorem that a finite measure on a separable Banach space is determined by its characteristic
function ({prf:ref}`thm-uniqueness-characteristic-functions`), and Lévy's continuity theorem, which describes weak convergence on
$\mathbb{R}^d$ by characteristic functions ({prf:ref}`thm-levy-continuity`).

It also contains the definition ({prf:ref}`def-characteristic-function`) and the rules of calculation
({prf:ref}`prop-rules-for-characteristic-functions`); examples ({prf:ref}`ex-characteristic-functions`); the characterisation of
independence ({prf:ref}`cor-independence-characteristic-functions`); the derivatives and the Taylor formula
({prf:ref}`thm-derivatives-characteristic-functions`); a bound for the measure of the complement of an interval
({prf:ref}`prop-tail-bound-characteristic-functions`); and the Cramér–Wold theorem on projections to lines
({prf:ref}`cor-cramer-wold`).

**Conventions.** On this page $E$ is a real normed space with the $\sigma$-algebra of its Borel sets, and $E^{*}$ is the space of
the bounded linear functionals $\ell\colon E\to\mathbb{R}$ with its norm. Measures on $E$ are Borel measures. A random variable with
values in $E$ is a measurable map $X$ from a probability space $(\Omega,\mathcal{F},P)$ to $E$, and its distribution is the measure
$X_{*}P$ ({prf:ref}`def-probability-space`). On $\mathbb{R}^d$ we use the inner product $x\cdot t$ and the Euclidean norm $|x|$. The
point mass at $x$ is $\delta_x$, and $h_{*}\mu$ is the image of the measure $\mu$ under the map $h$. Weak convergence $\mu_n\to\mu$ is
that of [](#sec-weak-convergence-of-measures).

(sec-cf-rules)=
## Definition and rules

:::{prf:definition} Characteristic functions
:label: def-characteristic-function

Let $\mu$ be a finite measure on $E$. The *characteristic function* of $\mu$ is the function

$$
\varphi_\mu\colon E^{*}\to\mathbb{C},\qquad\varphi_\mu(\ell)=\int_Ee^{i\ell(x)}\,d\mu(x).
$$

Let $E$ be a real Hilbert space, for example $E=\mathbb{R}^d$. We identify $t\in E$ with the functional $x\mapsto\langle x,t\rangle$. So
$\varphi_\mu$ is the function on $E$ with

$$
\varphi_\mu(t)=\int_Ee^{i\langle x,t\rangle}\,d\mu(x).
$$

The *characteristic function* $\varphi_X$ of a random variable $X$ with values in $E$ is the characteristic function of its
distribution, so that $\varphi_X(\ell)=\int e^{i\ell(X)}\,dP$.
:::

If $\mu$ has the density $f\in L^1(\mathbb{R}^d)$ with respect to Lebesgue measure, then $\varphi_\mu(t)=(2\pi)^{d/2}\widehat f(-t)$,
where $\widehat f$ is the Fourier transform in {prf:ref}`def-fourier-transform`.

:::{prf:proposition} Rules for characteristic functions
:label: prop-rules-for-characteristic-functions

Let $E$ and $F$ be real normed spaces, and let $\mu$ be a finite measure on $E$.

1. The function $\varphi_\mu$ is continuous, and for every $\ell\in E^{*}$

   $$
   \varphi_\mu(0)=\mu(E),\qquad|\varphi_\mu(\ell)|\leq\mu(E),\qquad\varphi_\mu(-\ell)=\overline{\varphi_\mu(\ell)}.
   $$

1. If $T\colon E\to F$ is a bounded linear map, then $\varphi_{T_{*}\mu}(\ell)=\varphi_\mu(\ell\circ T)$ for every $\ell\in F^{*}$. In
   particular $\varphi_{\ell_{*}\mu}(s)=\varphi_\mu(s\ell)$ for $\ell\in E^{*}$ and $s\in\mathbb{R}$.
1. Let $a\in E$, and let $\mu_a$ be the image of $\mu$ under the translation $x\mapsto x+a$. Then
   $\varphi_{\mu_a}(\ell)=e^{i\ell(a)}\varphi_\mu(\ell)$ for every $\ell\in E^{*}$. Moreover $\varphi_{\delta_a}(\ell)=e^{i\ell(a)}$.
1. Let $E$ be separable, let $\nu$ be a finite measure on $E$, and let $\mu*\nu$ be the convolution of $\mu$ and $\nu$
   ({prf:ref}`def-convolution-of-measures`), that is, the image of $\mu\otimes\nu$ under the map $(x,y)\mapsto x+y$. Then $\varphi_{\mu*\nu}=\varphi_\mu\,\varphi_\nu$.
1. Let $E_1,\dots,E_n$ be separable real normed spaces, and let $\mu_j$ be a finite measure on $E_j$. Every bounded linear functional
   on $E_1\times\dots\times E_n$ has the form $\ell(x)=\ell_1(x_1)+\dots+\ell_n(x_n)$ with $\ell_j\in E_j^{*}$, and

   $$
   \varphi_{\mu_1\otimes\dots\otimes\mu_n}(\ell)=\varphi_{\mu_1}(\ell_1)\cdots\varphi_{\mu_n}(\ell_n).
   $$
:::

:::{prf:proof}
(1) The function $x\mapsto e^{i\ell(x)}$ is continuous with absolute value $1$. This gives the three formulas. If $\ell_n\to\ell$ in
$E^{*}$, then $e^{i\ell_n(x)}\to e^{i\ell(x)}$ for every $x$, and $\varphi_\mu(\ell_n)\to\varphi_\mu(\ell)$ by the dominated convergence
theorem.

(2) and (3) These are cases of the formula $\int g\,d(h_{*}\mu)=\int g\circ h\,d\mu$ for image measures.

(5) Separable normed spaces are second countable. So the Borel sets of the product are the members of the product $\sigma$-algebra
({prf:ref}`prop-borel-sets-of-products`(2)), and the product measure is a Borel measure. A functional $\ell$ has the stated form
with $\ell_j(x_j)=\ell(0,\dots,x_j,\dots,0)$. The function $x\mapsto e^{i\ell(x)}$ is the product of the functions $e^{i\ell_j(x_j)}$, and
{prf:ref}`cor-integrals-of-products-of-functions` gives the claim.

(4) By (5) the map $(x,y)\mapsto x+y$ is measurable for the product $\sigma$-algebra, and it is linear. The composite of $\ell$ with it is
the functional $(x,y)\mapsto\ell(x)+\ell(y)$. So (4) follows from (2) and (5).
:::

If $X$ and $Y$ are independent random variables with values in a separable space $E$, then the distribution of $X+Y$ is the convolution of
the distributions, and by (4) we have $\varphi_{X+Y}=\varphi_X\,\varphi_Y$.

:::{prf:example} Three characteristic functions
:label: ex-characteristic-functions

1. The standard Gaussian measure on $\mathbb{R}^d$, with the density $(2\pi)^{-d/2}e^{-|x|^2/2}$, has the characteristic function
   $e^{-|t|^2/2}$. Its image under the map $x\mapsto a+\sigma x$ with $a\in\mathbb{R}^d$ and $\sigma>0$ has the characteristic function
   $e^{ia\cdot t-\sigma^2|t|^2/2}$.
1. Let $\mu_n$ be the measure on $\mathbb{R}$ with the density $\frac1{2n}1_{[-n,n]}$. Then $\varphi_{\mu_n}(t)=\frac{\sin(nt)}{nt}$
   for $t\neq0$, and $\varphi_{\mu_n}(0)=1$. For $n\to\infty$ these functions converge at every point to the function that is $1$ at $0$
   and $0$ elsewhere. The sequence $(\mu_n)$ does not converge weakly to a probability measure.
1. Let $E$ be a separable real Hilbert space with an orthonormal sequence $e_1,e_2,\dots$. The characteristic functions of the point
   masses $\delta_{e_n}$ converge at every point to that of $\delta_0$, but $\delta_{e_n}$ does not converge weakly to $\delta_0$.
:::

:::{prf:proof}
(1) The function $e^{-|x|^2/2}$ is its own Fourier transform ({prf:ref}`lem-fourier-gaussian`). This gives the first claim, and the
second one follows from {prf:ref}`prop-rules-for-characteristic-functions`(2) and (3).

(2) The formula follows by integration. If $\mu_n\to\mu$ for a probability measure $\mu$, then $\mu((-r,r))\leq\liminf_n\mu_n((-r,r))=0$
for every $r>0$ by {prf:ref}`thm-portmanteau`, which is impossible.

(3) We have $\varphi_{\delta_{e_n}}(t)=e^{i\langle e_n,t\rangle}\to1$, because $\langle e_n,t\rangle\to0$ by Bessel's inequality. The
function $f(x)=\min(\|x\|,1)$ is bounded and continuous with $f(e_n)=1$ and $f(0)=0$.
:::

(sec-cf-uniqueness)=
## Uniqueness and independence

:::{prf:theorem} Uniqueness theorem for characteristic functions
:label: thm-uniqueness-characteristic-functions

Let $E$ be a separable real Banach space, and let $\mu$ and $\nu$ be finite measures on $E$. If $\varphi_\mu=\varphi_\nu$, then $\mu=\nu$.
In particular, if $\ell_{*}\mu=\ell_{*}\nu$ for every $\ell\in E^{*}$, then $\mu=\nu$.
:::

:::{prf:proof}
Let $\mathcal{A}\subseteq C_b(E,\mathbb{C})$ be the set of the finite linear combinations of the functions $x\mapsto e^{i\ell(x)}$ with
$\ell\in E^{*}$. It is a subalgebra, because $e^{i\ell}e^{im}=e^{i(\ell+m)}$. It contains the constant functions and the complex
conjugates of its members. It separates the points: if $x\neq y$, there is $\ell\in E^{*}$ with $\ell(x-y)=\|x-y\|$ by the Hahn–Banach
theorem, and after multiplication of $\ell$ by a suitable real number we have $\ell(x-y)=1$, so that $e^{i\ell(x)}\neq e^{i\ell(y)}$. By
hypothesis $\int g\,d\mu=\int g\,d\nu$ for every $g\in\mathcal{A}$. The space $E$ is Polish, so $\mu=\nu$ by
{prf:ref}`thm-separating-subalgebras`. The last claim follows, because $\varphi_\mu(\ell)=\varphi_{\ell_{*}\mu}(1)$.
:::

:::{prf:corollary} Independence and characteristic functions
:label: cor-independence-characteristic-functions

Let $E_1,\dots,E_n$ be separable real Banach spaces.

1. Let $\mu_j$ be a finite measure on $E_j$ for every $j$, and let $\xi$ be a finite measure on $E_1\times\dots\times E_n$. Then
   $\xi=\mu_1\otimes\dots\otimes\mu_n$ if and only if

   $$
   \varphi_\xi(\ell)=\varphi_{\mu_1}(\ell_1)\cdots\varphi_{\mu_n}(\ell_n)
   $$

   for all $\ell_1\in E_1^{*},\dots,\ell_n\in E_n^{*}$, where $\ell(x)=\ell_1(x_1)+\dots+\ell_n(x_n)$.
1. Let $X_1,\dots,X_n$ be random variables on one probability space, where $X_j$ has values in $E_j$. They are independent if and only
   if

   $$
   \int e^{i(\ell_1(X_1)+\dots+\ell_n(X_n))}\,dP=\varphi_{X_1}(\ell_1)\cdots\varphi_{X_n}(\ell_n)
   $$

   for all $\ell_1\in E_1^{*},\dots,\ell_n\in E_n^{*}$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-characteristic-functions`(5) the right-hand side is the characteristic function of
$\mu_1\otimes\dots\otimes\mu_n$. So {prf:ref}`thm-uniqueness-characteristic-functions` applies.

(2) Let $\mu_j$ be the distribution of $X_j$ and $\xi$ that of $(X_1,\dots,X_n)$. The random variables are independent if and only if
$P(X_1\in A_1,\dots,X_n\in A_n)=P(X_1\in A_1)\cdots P(X_n\in A_n)$ for all Borel sets $A_j\subseteq E_j$; the formulas for fewer events
are the cases with $A_j=E_j$ for some $j$. This says that $\xi=\mu_1\otimes\dots\otimes\mu_n$
({prf:ref}`thm-finite-products-of-measures`). Now (1) applies.
:::

(sec-cf-moments)=
## Moments and derivatives

:::{prf:theorem} Derivatives of characteristic functions
:label: thm-derivatives-characteristic-functions

Let $n\geq0$ be an integer, and let $\mu$ be a finite measure on a separable real Hilbert space $E$ with $\int\|x\|^n\,d\mu(x)<\infty$.

1. The function $\varphi_\mu\colon E\to\mathbb{C}$ is of class $C^n$, and for $1\leq k\leq n$ its $k$-th derivative at $t\in E$ is the
   multilinear form

   $$
   D^k\varphi_\mu(t)(y_1,\dots,y_k)=i^k\int\langle x,y_1\rangle\cdots\langle x,y_k\rangle\,e^{i\langle x,t\rangle}\,d\mu(x).
   $$

1. If $E=\mathbb{R}$, then $\varphi_\mu^{(k)}(t)=i^k\int x^ke^{itx}\,d\mu(x)$ for $0\leq k\leq n$. In particular
   $\varphi_\mu^{(k)}(0)=i^k\int x^k\,d\mu(x)$.
1. If $E=\mathbb{R}$, then

   $$
   \varphi_\mu(t)=\sum_{k=0}^n\frac{(it)^k}{k!}\int x^k\,d\mu(x)+R(t),\qquad\text{where}\quad\frac{R(t)}{t^n}\to0\quad\text{for }t\to0.
   $$

   So $\varphi_X(t)=1-\frac{t^2}2+R(t)$ with $\frac{R(t)}{t^2}\to0$ for a real random variable $X$ with $\int X\,dP=0$ and
   $\int X^2\,dP=1$.
:::

:::{prf:proof}
(1) Let $M_k=\int\|x\|^k\,d\mu(x)$ for $k\leq n$. This is finite, because $\|x\|^k\leq1+\|x\|^n$. Let $\Phi_0=\varphi_\mu$, and for
$1\leq k\leq n$ let $\Phi_k(t)$ be the right-hand side of the formula. It is a multilinear form of norm at most $M_k$. For real numbers
$u$ we have

$$
|e^{iu}-1|\leq\min(|u|,2),\qquad|e^{iu}-1-iu|\leq\min\big(\tfrac{u^2}2,2|u|\big).
$$

Let $0\leq k<n$. We apply the second inequality to $u=\langle x,h\rangle$, where $|u|\leq\|x\|\,\|h\|$, and obtain

$$
\|\Phi_k(t+h)-\Phi_k(t)-\Phi_{k+1}(t)(h,\cdot)\|\leq\|h\|\int\|x\|^{k+1}\min\big(\tfrac12\|x\|\,\|h\|,2\big)\,d\mu(x).
$$

The integrand is at most $2\|x\|^{k+1}$, and it converges to $0$ at every point for $h\to0$. So by the dominated convergence theorem the
integral converges to $0$. Hence $\Phi_k$ is differentiable, and its derivative is $\Phi_{k+1}$. In the same way

$$
\|\Phi_n(t+h)-\Phi_n(t)\|\leq\int\|x\|^n\min(\|x\|\,\|h\|,2)\,d\mu(x)\to0\qquad\text{for }h\to0,
$$

so $\Phi_n$ is continuous.

(2) This is the case $E=\mathbb{R}$ of (1), with $y_1=\dots=y_k=1$.

(3) For $n=0$ this is the continuity of $\varphi_\mu$. For $n\geq1$ it is Taylor's theorem with Peano's remainder
({prf:ref}`thm-taylor-peano`) for the derivatives in (2).
:::

(sec-cf-levy)=
## Lévy's continuity theorem

:::{prf:proposition} A bound for the tails
:label: prop-tail-bound-characteristic-functions

Let $\mu$ be a finite measure on $\mathbb{R}$ and $r>0$. Then

$$
\int_{-r}^r\varphi_\mu(t)\,dt=2r\int s(rx)\,d\mu(x),\qquad\text{where }s(u)=\frac{\sin u}u\text{ for }u\neq0\text{ and }s(0)=1.
$$

If $\mu$ is a probability measure on a real normed space $E$ and $\ell\in E^{*}$, then

$$
\mu(\{x:|\ell(x)|>r\})\leq\frac r2\,\bigg|\int_{-2/r}^{2/r}(1-\varphi_\mu(t\ell))\,dt\bigg|.
$$
:::

:::{prf:proof}
The function $(x,t)\mapsto e^{itx}$ is bounded, and $\int_{-r}^re^{itx}\,dt=2r\,s(rx)$. So the first formula follows from Fubini's
theorem. For the second one we may assume that $E=\mathbb{R}$ and $\ell(x)=x$, because $\varphi_{\ell_{*}\mu}(t)=\varphi_\mu(t\ell)$. By
the first formula with $c=2/r$ in place of $r$,

$$
\frac1{2c}\int_{-c}^c(1-\varphi_\mu(t))\,dt=\int(1-s(cx))\,d\mu(x).
$$

The function $1-s$ is nonnegative, and $1-s(u)\geq\frac12$ for $|u|>2$. So the right-hand side is at least
$\frac12\mu(\{x:|x|>2/c\})=\frac12\mu(\{x:|x|>r\})$.
:::

:::{prf:theorem} Lévy's continuity theorem
:label: thm-levy-continuity

Let $\mu$ and $\mu_1,\mu_2,\dots$ be probability measures on $\mathbb{R}^d$.

1. If $\mu_n\to\mu$, then $\varphi_{\mu_n}\to\varphi_\mu$ uniformly on every bounded subset of $\mathbb{R}^d$.
1. Suppose that $\varphi_{\mu_n}(t)\to f(t)$ for every $t\in\mathbb{R}^d$, with a function $f\colon\mathbb{R}^d\to\mathbb{C}$ that is
   continuous at $0$. Then the set $\{\mu_1,\mu_2,\dots\}$ is tight, there is exactly one probability measure $\nu$ on $\mathbb{R}^d$ with
   $\varphi_\nu=f$, and $\mu_n\to\nu$.
1. $\mu_n\to\mu$ if and only if $\varphi_{\mu_n}(t)\to\varphi_\mu(t)$ for every $t\in\mathbb{R}^d$.
:::

:::{prf:proof}
If $\mu_n\to\mu$, then $\varphi_{\mu_n}(t)\to\varphi_\mu(t)$ for every $t$, because $x\mapsto e^{ix\cdot t}$ is a bounded continuous
function ({prf:ref}`prop-weak-topology-on-measures`(1)).

(2) The function $f$ is measurable as a limit of continuous functions, and $f(0)=1$. Let $y\in\mathbb{R}^d$ and $r>0$. By
{prf:ref}`prop-tail-bound-characteristic-functions` and the dominated convergence theorem

$$
\begin{gathered}
\limsup_n\mu_n(\{x:|x\cdot y|>r\})\leq\limsup_n\frac r2\int_{-2/r}^{2/r}|1-\varphi_{\mu_n}(ty)|\,dt\\
=\frac r2\int_{-2/r}^{2/r}|1-f(ty)|\,dt.
\end{gathered}
$$

The right-hand side is at most $2\sup\{|1-f(ty)|:|t|\leq2/r\}$, and this converges to $0$ for $r\to\infty$, because $f$ is continuous at
$0$. So the set of the $\mu_n$ is tight by {prf:ref}`prop-tight-sets-in-proper-spaces`(2). By Prokhorov's theorem
({prf:ref}`cor-prokhorov-sequences`) a subsequence converges weakly to a probability measure $\nu$. Then $\varphi_\nu=f$, and there
is only one such measure by {prf:ref}`thm-uniqueness-characteristic-functions`.

Let $\mathcal{A}$ be the set of the finite linear combinations of the functions $x\mapsto e^{ix\cdot t}$ with $t\in\mathbb{R}^d$. As in
the proof of {prf:ref}`thm-uniqueness-characteristic-functions`, it is a subalgebra of $C_b(\mathbb{R}^d,\mathbb{C})$ that satisfies
the hypotheses of {prf:ref}`thm-tight-separating-subalgebra`. We have $\int g\,d\mu_n\to\int g\,d\nu$ for every $g\in\mathcal{A}$,
because $\varphi_{\mu_n}\to f=\varphi_\nu$. So $\mu_n\to\nu$.

(3) One direction has been shown. The other one follows from (2) with $f=\varphi_\mu$, which is continuous.

(1) Let $B\subseteq\mathbb{R}^d$ be bounded and $\varepsilon>0$. By (2) the set of the $\mu_n$ is tight. So there is $r>0$ with
$\mu_n(\{x:|x|>r\})\leq\varepsilon$ for every $n$, and for $\mu$ in place of $\mu_n$. For $t,t'\in\mathbb{R}^d$ we have
$|e^{ix\cdot t}-e^{ix\cdot t'}|\leq\min(|x|\,|t-t'|,2)$, and therefore

$$
|\varphi_{\mu_n}(t)-\varphi_{\mu_n}(t')|\leq r|t-t'|+2\varepsilon,
$$

and the same holds for $\mu$. We cover $B$ by finitely many balls of radius $\varepsilon/r$ with the centres $t_1,\dots,t_m$. If $n$ is so
large that $|\varphi_{\mu_n}(t_j)-\varphi_\mu(t_j)|\leq\varepsilon$ for all $j$, then
$|\varphi_{\mu_n}(t)-\varphi_\mu(t)|\leq7\varepsilon$ for all $t\in B$.
:::

The limit function in {prf:ref}`ex-characteristic-functions`(2) is not continuous at $0$, and
{prf:ref}`ex-characteristic-functions`(3) shows that (3) does not hold for infinite-dimensional Hilbert spaces.

:::{prf:corollary} Cramér–Wold theorem
:label: cor-cramer-wold

Let $\mu$ and $\mu_1,\mu_2,\dots$ be probability measures on $\mathbb{R}^d$. For $t\in\mathbb{R}^d$ let $p_t(x)=x\cdot t$. Then
$\mu_n\to\mu$ if and only if $(p_t)_{*}\mu_n\to(p_t)_{*}\mu$ for every $t\in\mathbb{R}^d$.
:::

:::{prf:proof}
Images under continuous maps preserve weak convergence ({prf:ref}`prop-images-weak-topology`). Conversely, if
$(p_t)_{*}\mu_n\to(p_t)_{*}\mu$, then $\varphi_{\mu_n}(t)=\varphi_{(p_t)_{*}\mu_n}(1)\to\varphi_{(p_t)_{*}\mu}(1)=\varphi_\mu(t)$. So
{prf:ref}`thm-levy-continuity`(3) applies.
:::

% history

According to Kallenberg, characteristic functions were used already by Laplace, and Liapounov was the first to use them for the proof of a
rigorous limit theorem, in 1901 (p. 857 of {cite}`Kallenberg2021`). Lévy's note of 1922 contains a formula that recovers a distribution
function $F$ on the line from its characteristic function, with the remark that it determines $F$, and the theorem that probability laws
converge to a law if and only if their characteristic functions converge to that of the law, uniformly on every bounded interval
(pp. 854–855 of {cite}`Levy1922`). The convergence of laws is defined there as convergence of the distribution functions, except perhaps at
the points at which the limit is not continuous.

Bochner freed the theorem from the assumption of uniform convergence in 1933, and treated distribution functions of several variables: if
the characteristic functions converge everywhere to a continuous function, then the distribution functions converge, without loss of mass,
to one that has this limit as its characteristic function (Satz 17, p. 405 of {cite}`Bochner1933Monotone`). He also proved the uniqueness
theorem in several variables (Satz 13 and 14, p. 402 of {cite}`Bochner1933Monotone`). Kallenberg credits {prf:ref}`cor-cramer-wold` to
Cramér and Wold, in a paper of 1936 (p. 858 of {cite}`Kallenberg2021`), which we have not read for this page.

The text follows Mathlib, where the characteristic function is defined for measures on a Hilbert space and for measures on a Banach space.
Fremlin treats characteristic functions on $\mathbb{R}^d$ (§285 of {cite}`Fremlin2003`). The proof of the uniqueness theorem by an algebra of
trigonometric functions replaces the inversion formula, which Billingsley uses (Theorem 26.2 of {cite}`Billingsley1995`). The proof of the
continuity theorem, with the bound for the tails, is close to those of Billingsley (Theorem 26.3 of {cite}`Billingsley1995`) and Cohn
(Proposition 10.3.15 of {cite}`Cohn2013`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory/Measure`: the files
`CharacteristicFunction/Basic.lean` (by Jakob Stiefel, Rémy Degenne, and Thomas Zhu),
`CharacteristicFunction/TaylorExpansion.lean` (by Thomas Zhu and Etienne Marion), and `IntegralCharFun.lean` and
`LevyConvergence.lean` (by Rémy Degenne); and to the file `Mathlib/Probability/CramerWold.lean` (by Ivo Malinowski).
