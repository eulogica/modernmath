(sec-gaussian-measures)=
# Gaussian measures

The normal distributions on the real line have the densities that are proportional to $e^{-(x-m)^2/(2v)}$. A probability measure on a
Banach space is called Gaussian if its images under all bounded linear functionals are normal distributions. The error of a measurement
with several coordinates is often described by a Gaussian measure on $\mathbb{R}^d$, and the path of a Brownian motion by a Gaussian
measure on a space of continuous functions.

This page contains, as its main results, Fernique's theorem, that the function $e^{c\|x\|^2}$ is integrable for a Gaussian measure if
$c>0$ is small enough ({prf:ref}`thm-fernique`); the description of Gaussian measures by their means and covariances
({prf:ref}`thm-mean-and-covariance-gaussian`), with the case of $\mathbb{R}^d$ ({prf:ref}`thm-multivariate-normal-distributions`);
and the theorem that jointly Gaussian variables are independent if they are uncorrelated
({prf:ref}`thm-independence-of-gaussian-variables`).

It also contains the normal distributions on the line ({prf:ref}`def-normal-distribution` and
{prf:ref}`prop-rules-for-normal-distributions`); the definition and the rules for Gaussian measures
({prf:ref}`def-gaussian-measure` and {prf:ref}`prop-rules-for-gaussian-measures`); an example on the sequence space $\ell^2$
({prf:ref}`ex-gaussian-measures-on-l2`); and uncorrelated normal variables that are not independent
({prf:ref}`ex-uncorrelated-normal-variables`).

**Conventions.** On this page $E$ is a separable real Banach space with the $\sigma$-algebra of its Borel sets, and $E^{*}$ is the
space of the bounded linear functionals $\ell\colon E\to\mathbb{R}$. The characteristic function of a measure $\mu$ is $\varphi_\mu$
({prf:ref}`def-characteristic-function`), and $\ell_{*}\mu$ is the image of $\mu$ under $\ell$. On $\mathbb{R}^d$ we use the inner
product $x\cdot y$ and the Euclidean norm $|x|$, and vectors are columns.

(sec-gau-line)=
## Normal distributions on the line

:::{prf:definition} Normal distributions
:label: def-normal-distribution

Let $m\in\mathbb{R}$ and $v\geq0$. The *normal distribution* $N(m,v)$ with the mean $m$ and the variance $v$ is the probability
measure on $\mathbb{R}$ with the density

$$
x\mapsto\frac1{\sqrt{2\pi v}}\,e^{-(x-m)^2/(2v)}
$$

with respect to Lebesgue measure if $v>0$, and it is the point mass $\delta_m$ if $v=0$. The distribution $N(0,1)$ is the *standard
normal distribution*.
:::

:::{prf:proposition} Rules for normal distributions
:label: prop-rules-for-normal-distributions

Let $X$ be a random variable with the distribution $N(m,v)$.

1. We have $\mathbb{E}(e^{zX})=e^{mz+vz^2/2}$ for every complex number $z$. In particular, the characteristic function of $X$ is
   $t\mapsto e^{imt-vt^2/2}$, and the moment generating function is $t\mapsto e^{mt+vt^2/2}$.
1. All moments of $X$ are finite, $\mathbb{E}(X)=m$, and $\operatorname{Var}(X)=v$.
1. If $a$ and $b$ are real numbers, then $aX+b$ has the distribution $N(am+b,a^2v)$.
1. If $Y$ is independent of $X$ and has the distribution $N(m',v')$, then $X+Y$ has the distribution $N(m+m',v+v')$.
:::

:::{prf:proof}
(1) For $v=0$ this is clear, so let $v>0$. For real $t$ we complete the square:

$$
tx-\frac{(x-m)^2}{2v}=mt+\frac{vt^2}2-\frac{(x-m-vt)^2}{2v} .
$$

The integral of the density of $N(m+vt,v)$ is $1$, and the formula follows for $z=t$. Both sides are holomorphic functions of
$z\in\mathbb{C}$ by {prf:ref}`thm-holomorphic-moment-generating-function`, and they agree on $\mathbb{R}$, so they agree on
$\mathbb{C}$. (2) The cumulant generating function is $K_X(t)=mt+\frac{vt^2}2$, with $K_X'(0)=m$ and $K_X''(0)=v$. So
{prf:ref}`prop-cumulants-and-tilted-measures` gives the claim. (3) and (4) The characteristic function of $aX+b$ is
$t\mapsto e^{ibt}e^{imat-va^2t^2/2}$, and that of $X+Y$ is the product of those of $X$ and $Y$. A distribution is determined by its
characteristic function ({prf:ref}`thm-uniqueness-characteristic-functions`).
:::

(sec-gau-banach)=
## Gaussian measures on Banach spaces

:::{prf:definition} Gaussian measures and Gaussian random variables
:label: def-gaussian-measure

Let $E$ be a separable real Banach space. A probability measure $\mu$ on the Borel sets of $E$ is *Gaussian* if $\ell_{*}\mu$ is a
normal distribution for every $\ell\in E^{*}$. It is *centred* if all these normal distributions have the mean $0$. A random variable
with values in $E$ is *Gaussian* if its distribution is Gaussian. Random variables $X_1,\dots,X_n$ on the same probability space with
values in separable Banach spaces $E_1,\dots,E_n$ are *jointly Gaussian* if $(X_1,\dots,X_n)$ is a Gaussian random variable with
values in $E_1\times\dots\times E_n$.
:::

The Gaussian measures on $\mathbb{R}$ are the normal distributions, by {prf:ref}`prop-rules-for-normal-distributions`(3). Point
masses are Gaussian measures.

:::{prf:proposition} Rules for Gaussian measures
:label: prop-rules-for-gaussian-measures

Let $E$ and $F$ be separable real Banach spaces, and let $\mu$ be a Gaussian measure on $E$.

1. Every $\ell\in E^{*}$ is square integrable with respect to $\mu$, and

   $$
   \varphi_\mu(\ell)=\exp\Big(i\int\ell\,d\mu-\frac12\operatorname{Var}_\mu(\ell)\Big) .
   $$

   Conversely, a finite measure $\mu$ on $E$ is Gaussian if every $\ell\in E^{*}$ is square integrable and this formula holds for every
   $\ell$.
1. If $T\colon E\to F$ is a bounded linear map and $b\in F$, then the image of $\mu$ under the map $x\mapsto Tx+b$ is a Gaussian
   measure.
1. If $\nu$ is a Gaussian measure on $F$, then $\mu\otimes\nu$ is a Gaussian measure on $E\times F$. If $F=E$, then $\mu*\nu$ is a
   Gaussian measure on $E$.
:::

:::{prf:proof}
(1) If $\ell_{*}\mu=N(m,v)$, then $m=\int\ell\,d\mu$ and $v=\operatorname{Var}_\mu(\ell)$, and
$\varphi_\mu(\ell)=\varphi_{\ell_{*}\mu}(1)=e^{im-v/2}$. Conversely, let the formula hold, and let $m=\int\ell\,d\mu$ and
$v=\operatorname{Var}_\mu(\ell)$. We have $\mu(E)=\varphi_\mu(0)=1$, and $\varphi_{\ell_{*}\mu}(s)=\varphi_\mu(s\ell)=e^{ims-vs^2/2}$ for
all real $s$. So $\ell_{*}\mu=N(m,v)$ by {prf:ref}`thm-uniqueness-characteristic-functions`. (2) For $\ell\in F^{*}$ the image of $\mu$
under $x\mapsto\ell(Tx)+\ell(b)$ is the image of the normal distribution $(\ell\circ T)_{*}\mu$ under a translation. (3) A functional on
$E\times F$ has the form $(x,y)\mapsto\ell(x)+\ell'(y)$. The image of $\mu\otimes\nu$ under it is the distribution of the sum of two
independent normal variables, so it is a normal distribution. The measure $\mu*\nu$ is the image of $\mu\otimes\nu$ under the bounded
linear map $(x,y)\mapsto x+y$, and (2) applies.
:::

:::{prf:theorem} Fernique's theorem
:label: thm-fernique

Let $\mu$ be a Gaussian measure on a separable real Banach space $E$. There is a number $c>0$ with

$$
\int_Ee^{c\|x\|^2}\,d\mu(x)<\infty .
$$

In particular, $\int\|x\|^p\,d\mu(x)<\infty$ for every $p\in(0,\infty)$.
:::

:::{prf:proof}
We first assume that $\mu$ is centred. Let $q(\ell)=\int\ell^2\,d\mu$ for $\ell\in E^{*}$, so that $\varphi_\mu(\ell)=e^{-q(\ell)/2}$.
This is a quadratic form, and $q(\ell+\ell')+q(\ell'-\ell)=2q(\ell)+2q(\ell')$. Let $R(x,y)=\frac1{\sqrt2}(x-y,x+y)$ for $x,y\in E$. The
characteristic function of the image of $\mu\otimes\mu$ under $R$ at $(\ell,\ell')$ is

$$
\varphi_\mu\Big(\frac{\ell+\ell'}{\sqrt2}\Big)\,\varphi_\mu\Big(\frac{\ell'-\ell}{\sqrt2}\Big)
=e^{-(q(\ell)+q(\ell'))/2}=\varphi_\mu(\ell)\,\varphi_\mu(\ell') .
$$

So $R$ preserves the measure $\mu\otimes\mu$ by {prf:ref}`thm-uniqueness-characteristic-functions`. For $x,y\in E$ the triangle
inequality gives $\min(\|x\|,\|y\|)\geq\frac12(\|x+y\|-\|x-y\|)$. Hence for $0<s\leq t$

$$
\begin{gathered}
\mu(\|x\|\leq s)\,\mu(\|x\|>t)=(\mu\otimes\mu)\big(\|x-y\|\leq\sqrt2\,s,\ \|x+y\|>\sqrt2\,t\big)\\
\leq(\mu\otimes\mu)\Big(\|x\|>\frac{t-s}{\sqrt2},\ \|y\|>\frac{t-s}{\sqrt2}\Big)=\mu\Big(\|x\|>\frac{t-s}{\sqrt2}\Big)^2 .
\end{gathered}
$$

We choose $s>0$ with $\mu(\|x\|\leq s)\geq\frac34$ and put $t_0=s$ and $t_{n+1}=s+\sqrt2\,t_n$. Let $r_n=\mu(\|x\|>t_n)/\mu(\|x\|\leq s)$.
The inequality for $t=t_{n+1}$ says that $r_{n+1}\leq r_n^2$. Since $r_0\leq\frac13$, we obtain $\mu(\|x\|>t_n)\leq r_n\leq3^{-2^n}$.
Moreover

$$
t_n=s\,\frac{(\sqrt2)^{n+1}-1}{\sqrt2-1}\leq s\,(\sqrt2+1)\,(\sqrt2)^{n+1},\qquad\text{so}\quad t_n^2\leq12\,s^2\,2^n .
$$

Let $c=\frac1{48s^2}$. Then $c\,t_{n+1}^2\leq\frac12\,2^n$. We divide $E$ into the ball $\|x\|\leq s$ and the sets $t_n<\|x\|\leq t_{n+1}$
and obtain

$$
\int e^{c\|x\|^2}\,d\mu\leq e^{cs^2}+\sum_{n\geq0}e^{2^n/2}\,3^{-2^n}<\infty .
$$

Now let $\mu$ be arbitrary. The image $\nu$ of $\mu\otimes\mu$ under $(x,y)\mapsto x-y$ is a centred Gaussian measure: if
$\ell_{*}\mu=N(m,v)$, then $\ell_{*}\nu=N(0,2v)$. So there is $c>0$ with $\int\int e^{c\|x-y\|^2}\,d\mu(x)\,d\mu(y)<\infty$. By Tonelli's
theorem there is a point $y$ with $\int e^{c\|x-y\|^2}\,d\mu(x)<\infty$. Since $\|x\|^2\leq2\|x-y\|^2+2\|y\|^2$, the function
$e^{c\|x\|^2/2}$ is integrable. The last claim follows, because $t^pe^{-ct^2}$ is a bounded function of $t\geq0$.
:::

:::{prf:theorem} Mean and covariance of a Gaussian measure
:label: thm-mean-and-covariance-gaussian

1. Let $\mu$ be a Gaussian measure on $E$. The Bochner integral $m=\int_Ex\,d\mu(x)$ exists. It is called the *mean* of $\mu$. The
   *covariance* of $\mu$,

   $$
   C(\ell,\ell')=\int_E\ell(x-m)\,\ell'(x-m)\,d\mu(x)\qquad(\ell,\ell'\in E^{*}),
   $$

   is a bounded symmetric bilinear form on $E^{*}$ with $C(\ell,\ell)\geq0$, and $\varphi_\mu(\ell)=e^{i\ell(m)-C(\ell,\ell)/2}$ for every
   $\ell\in E^{*}$.
1. Conversely, let $\mu$ be a finite measure on $E$. Suppose that there are a vector $m\in E$ and a symmetric bilinear form $C$ on
   $E^{*}$ with $C(\ell,\ell)\geq0$ and $\varphi_\mu(\ell)=e^{i\ell(m)-C(\ell,\ell)/2}$ for all $\ell\in E^{*}$. Then $\mu$ is a Gaussian
   measure with the mean $m$ and the covariance $C$.
1. Two Gaussian measures on $E$ with the same mean and the same covariance are equal.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-fernique` the functions $\|x\|$ and $\|x\|^2$ are integrable. So the Bochner integral exists, and
$\ell(m)=\int\ell\,d\mu$ for $\ell\in E^{*}$. We have

$$
|C(\ell,\ell')|\leq\|\ell\|\,\|\ell'\|\int\|x-m\|^2\,d\mu(x) .
$$

Since $C(\ell,\ell)=\operatorname{Var}_\mu(\ell)$, the last formula is {prf:ref}`prop-rules-for-gaussian-measures`(1).

(2) We have $\varphi_{\ell_{*}\mu}(s)=\varphi_\mu(s\ell)=e^{i\ell(m)s-C(\ell,\ell)s^2/2}$. So $\ell_{*}\mu$ is the normal distribution
$N(\ell(m),C(\ell,\ell))$, and $\mu$ is Gaussian. Let $m'$ and $C'$ be its mean and covariance. Then $\ell(m')=\ell(m)$ for all $\ell$,
so $m'=m$ by the Hahn–Banach theorem ({prf:ref}`cor-norming-functionals`), and $C'(\ell,\ell)=C(\ell,\ell)$ for all $\ell$. A symmetric
bilinear form is determined by its values at the pairs $(\ell,\ell)$.

(3) This follows from (1) and {prf:ref}`thm-uniqueness-characteristic-functions`.
:::

:::{prf:example} Gaussian measures on the space of square summable sequences
:label: ex-gaussian-measures-on-l2

Let $a=(a_n)_{n\geq1}$ be a square summable sequence of real numbers, and let $\xi_1,\xi_2,\dots$ be independent random variables with the
distribution $N(0,1)$. Then the sequence $X=(a_n\xi_n)_{n\geq1}$ is almost surely in $\ell^2$, and its distribution is a centred Gaussian
measure on $\ell^2$ with the covariance $C(x,y)=\sum_na_n^2x_ny_n$ for $x,y\in\ell^2$.
:::

:::{prf:proof}
Such random variables exist by {prf:ref}`thm-independent-variables-and-products`. We have
$\mathbb{E}\big(\sum_na_n^2\xi_n^2\big)=\sum_na_n^2<\infty$, so $\sum_na_n^2\xi_n^2$ is finite almost surely. Let $x\in\ell^2$. The sum
$\sum_{n\leq k}a_nx_n\xi_n$ converges to $\langle x,X\rangle$ almost surely for $k\to\infty$, and its characteristic function at $1$ is
$\exp(-\frac12\sum_{n\leq k}a_n^2x_n^2)$. So the dominated convergence theorem gives

$$
\mathbb{E}\big(e^{i\langle x,X\rangle}\big)=\exp\Big(-\frac12\sum_na_n^2x_n^2\Big),
$$

and {prf:ref}`thm-mean-and-covariance-gaussian`(2) applies.
:::

If all $a_n$ were equal to $1$, then the sequence would be almost surely unbounded. So the independent standard normal variables do not
define a Gaussian measure on $\ell^2$ that is invariant under rotations.

(sec-gau-euclidean)=
## Gaussian measures on Euclidean spaces

:::{prf:theorem} Normal distributions in several variables
:label: thm-multivariate-normal-distributions

Let $m\in\mathbb{R}^d$, and let $S$ be a real symmetric $d\times d$ matrix with $t\cdot St\geq0$ for all $t\in\mathbb{R}^d$.

1. There is exactly one probability measure $N(m,S)$ on $\mathbb{R}^d$ with the characteristic function
   $t\mapsto e^{im\cdot t-(t\cdot St)/2}$. It is Gaussian. If $X=(X_1,\dots,X_d)$ has this distribution, then $\mathbb{E}(X_j)=m_j$ and
   $\operatorname{Cov}(X_j,X_k)=S_{jk}$ for all $j,k$. Every Gaussian measure on $\mathbb{R}^d$ has the form $N(m,S)$.
1. If $A$ is a real $k\times d$ matrix, $b\in\mathbb{R}^k$, and $X$ has the distribution $N(m,S)$, then $AX+b$ has the distribution
   $N(Am+b,ASA^{\mathsf T})$.
1. If $S$ is invertible, then $N(m,S)$ has the density

   $$
   x\mapsto\frac1{\sqrt{(2\pi)^d\det S}}\,\exp\Big(-\frac12(x-m)\cdot S^{-1}(x-m)\Big)
   $$

   with respect to Lebesgue measure. If $S$ is not invertible, then $N(m,S)$ is concentrated on the affine subspace $m+S\mathbb{R}^d$, a
   null set for Lebesgue measure.
:::

:::{prf:proof}
(1) Let $\gamma$ be the product of $d$ copies of $N(0,1)$. It is a Gaussian measure with $\varphi_\gamma(t)=e^{-|t|^2/2}$. By the spectral
theorem ({prf:ref}`thm-finite-dimensional-spectral-theorem`) there is a symmetric matrix $B$ with $B^2=S$. The image of $\gamma$ under
$x\mapsto m+Bx$ is Gaussian and has the characteristic function $e^{im\cdot t-|Bt|^2/2}=e^{im\cdot t-(t\cdot St)/2}$. It is the only
measure with this characteristic function. The functionals on $\mathbb{R}^d$ are the maps $x\mapsto x\cdot t$, so by
{prf:ref}`thm-mean-and-covariance-gaussian` the mean is $m$ and the covariance is $C(s,t)=s\cdot St$. The entries of $m$ and $S$ are
the values for the unit vectors. The covariance of any Gaussian measure on $\mathbb{R}^d$ has this form with $S_{jk}=C(e_j,e_k)$.

(2) The characteristic function of $AX+b$ at $t\in\mathbb{R}^k$ is
$e^{ib\cdot t}\,\mathbb{E}(e^{iX\cdot A^{\mathsf T}t})=e^{i(Am+b)\cdot t-(t\cdot ASA^{\mathsf T}t)/2}$.

(3) Let $S$ be invertible. Then $B$ is invertible, and $(\det B)^2=\det S$. The density of $\gamma$ is $(2\pi)^{-d/2}e^{-|x|^2/2}$. By
{prf:ref}`thm-linear-images-of-lebesgue-measure` the image under $x\mapsto m+Bx$ has the density
$|\det B|^{-1}(2\pi)^{-d/2}e^{-|B^{-1}(x-m)|^2/2}$, and $|B^{-1}y|^2=y\cdot S^{-1}y$. If $S$ is not invertible, let $X$ have the
distribution $N(m,S)$, and let $t_1,\dots,t_r$ be a basis of the kernel of $S$. The variable $(X-m)\cdot t_j$ has the mean $0$ and the
variance $t_j\cdot St_j=0$, so it is $0$ almost surely. Hence $X-m$ is almost surely orthogonal to the kernel of $S$, that is, it lies in
$S\mathbb{R}^d$. A subspace that is not equal to $\mathbb{R}^d$ is a null set ({prf:ref}`prop-null-sets-in-euclidean-space`).
:::

(sec-gau-independence)=
## Independence

:::{prf:theorem} Independence of jointly Gaussian variables
:label: thm-independence-of-gaussian-variables

Let $X_1,\dots,X_n$ be random variables on the same probability space with values in separable real Banach spaces $E_1,\dots,E_n$.

1. If $X_1,\dots,X_n$ are independent and each of them is Gaussian, then they are jointly Gaussian.
1. Let $X_1,\dots,X_n$ be jointly Gaussian. They are independent if and only if $\operatorname{Cov}(\ell(X_j),\ell'(X_k))=0$ for all
   $j\neq k$, $\ell\in E_j^{*}$, and $\ell'\in E_k^{*}$. In particular, jointly Gaussian real random variables are independent if and only
   if they are uncorrelated.
:::

:::{prf:proof}
(1) The distribution of $(X_1,\dots,X_n)$ is the product of the distributions of the $X_j$, and it is Gaussian by
{prf:ref}`prop-rules-for-gaussian-measures`(3). (2) If the variables are independent, then so are $\ell(X_j)$ and $\ell'(X_k)$, and
their covariance is $0$. Conversely, let $\ell_j\in E_j^{*}$ for $j\leq n$. The real random variable $Y=\sum_j\ell_j(X_j)$ is normal. Its
mean is the sum of the means of the $\ell_j(X_j)$, and by the assumption its variance is the sum of their variances
({prf:ref}`thm-variance-of-sums`). So

$$
\mathbb{E}(e^{iY})=e^{i\mathbb{E}(Y)-\operatorname{Var}(Y)/2}=\prod_{j=1}^n\varphi_{X_j}(\ell_j),
$$

and {prf:ref}`cor-independence-characteristic-functions`(2) gives the independence.
:::

:::{prf:example} Uncorrelated normal variables that are not independent
:label: ex-uncorrelated-normal-variables

Let $X$ and $\varepsilon$ be independent, where $X$ has the distribution $N(0,1)$ and $\varepsilon$ has the values $1$ and $-1$ with the
probability $\frac12$ each. Let $Y=\varepsilon X$. Then $Y$ has the distribution $N(0,1)$ as well, and $X$ and $Y$ are uncorrelated, but
they are not independent. So they are not jointly Gaussian.
:::

:::{prf:proof}
For a Borel set $A$ we have $P(Y\in A)=\frac12P(X\in A)+\frac12P(-X\in A)=P(X\in A)$. The covariance is
$\mathbb{E}(\varepsilon X^2)=\mathbb{E}(\varepsilon)\,\mathbb{E}(X^2)=0$. But $|X|=|Y|$, so $P(|X|\leq1,|Y|>1)=0$, while
$P(|X|\leq1)\,P(|Y|>1)>0$. The last claim follows from {prf:ref}`thm-independence-of-gaussian-variables`. It can also be seen directly:
the variable $X+Y$ has the value $0$ with the probability $\frac12$, so it is not normal.
:::

% history

According to Kallenberg, the normal law appears in the work of de Moivre in 1738 as an approximation of binomial probabilities, and Gauss
used it to model the distribution of errors in astronomical observations (p. 857 of {cite}`Kallenberg2021`). We have not read these works for
this page.

{prf:ref}`thm-fernique` was proved by Fernique in a note of 1970, for centred Gaussian vectors. They have their values in a real vector
space with a $\sigma$-algebra for which the vector operations are measurable, and the norm may be replaced by any measurable seminorm.
Fernique calls a random vector $X$ Gaussian if, for two independent vectors $X_1$ and $X_2$ with the distribution of $X$ and for all real
numbers $s$ and $t$ with $s^2+t^2=1$, the vectors $sX_1+tX_2$ and $tX_1-sX_2$ are again independent and have the distribution of $X$
(Sections 1 and 2, pp. 1698–1699 of {cite}`Fernique1970`). For centred measures the proof given here follows his. A remark that was added in
proof says that an article of Shepp, then about to appear, solves the same problem by other methods (p. 1699 of {cite}`Fernique1970`). The
lecture notes of Hairer have the theorem with the same argument (Theorem 4.13, p. 21 of {cite}`Hairer2009`). Hairer points out that it uses
only the invariance of $\mu\otimes\mu$ under one rotation, and that every number $c$ smaller than $1/(2\|C\|)$ is possible, where $\|C\|$ is
the norm of the covariance; the notes refer to Ledoux for this (Remark 4.15, p. 22 of {cite}`Hairer2009`).

The text follows Mathlib, Hairer (Section 4 of {cite}`Hairer2009`), and, for $\mathbb{R}^d$, Billingsley (pp. 383–385 of {cite}`Billingsley1995`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/Probability/Distributions`: the files
`Gaussian/Real.lean` (by Lorenzo Luccioli, Rémy Degenne, and Alexander Bentkamp), `Gaussian/Basic.lean`,
`Gaussian/Fernique.lean`, and `Fernique.lean` (by Rémy Degenne), `Gaussian/Multivariate.lean` (by Rémy
Degenne and Etienne Marion), and `Gaussian/CharFun.lean` and the directory `Gaussian/HasGaussianLaw` (by Etienne
Marion); and to the files `CovarianceBilin.lean` (by Rémy Degenne and Etienne Marion) and `CovarianceBilinDual.lean`
(by Rémy Degenne) of the directory `Mathlib/Probability/Moments`.
