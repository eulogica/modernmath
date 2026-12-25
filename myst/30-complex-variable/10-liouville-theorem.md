(sec-liouville-theorem)=
# Liouville's theorem and removable singularities

Liouville's theorem says that a bounded function that is holomorphic on the whole complex plane is constant. For instance, the function $\sin z$ is bounded on the real line and is not constant, so it cannot be bounded on the plane. The theorem follows from Cauchy's estimates, which bound the derivatives of a holomorphic function at the centre of a disc by the values of the function on the boundary circle. Its best-known consequence is the fundamental theorem of algebra: a nonconstant polynomial $P$ without zeros would give the bounded entire function $1/P$.

This page contains:

* Cauchy's estimates ({prf:ref}`thm-cauchy-estimates`), Liouville's theorem ({prf:ref}`thm-liouville`), and its versions for functions with a limit at infinity ({prf:ref}`cor-entire-limit-infinity`) and for functions of polynomial growth ({prf:ref}`thm-entire-polynomial-growth`);
* the fundamental theorem of algebra ({prf:ref}`thm-fundamental-theorem-algebra`) and the factorisation of real polynomials ({prf:ref}`cor-real-polynomial-factors`);
* the theorem on removable singularities ({prf:ref}`thm-removable-singularity-holomorphic`) and the difference quotients of a holomorphic function ({prf:ref}`cor-difference-quotient-holomorphic`);
* limits ({prf:ref}`thm-weierstrass-convergence`) and series ({prf:ref}`cor-holomorphic-series`) of holomorphic functions, with the zeta function as an example ({prf:ref}`ex-zeta-half-plane`).

**Conventions.** The conventions of [](#sec-holomorphic-functions) are in force: $U$ is an open subset of $\mathbb{C}$, $E$ is a complex Banach space, of which $E=\mathbb{C}$ is the main case, and $B(c,R)$ and $\overline B(c,R)$ are the open and the closed disc. Locally uniform convergence is defined in {prf:ref}`def-uniform-convergence`(4). For functions on $U$ it means that every point of $U$ is the centre of a disc in $U$ on which the functions converge uniformly, and it is the same as uniform convergence on every compact subset of $U$ ({prf:ref}`prop-locally-uniform-convergence`(4)). A holomorphic function has derivatives of all orders ({prf:ref}`thm-holomorphic-analytic`), and we use this without further mention.

## Cauchy's estimates and Liouville's theorem

:::{prf:theorem} Cauchy's estimates
:label: thm-cauchy-estimates

Let $f\colon\overline B(c,R)\to E$ be a continuous function that is holomorphic on $B(c,R)$, and let $\|f(z)\|\le M$ for $|z-c|=R$. Then for all $n\ge0$
$$
\|f^{(n)}(c)\|\le\frac{n!\,M}{R^n}.
$$
:::

:::{prf:proof}
By {prf:ref}`thm-cauchy-formula-derivatives` the derivative is $\frac{n!}{2\pi i}$ times the integral of $f(w)/(w-c)^{n+1}$ over the circle $|w-c|=R$. The integrand has norm at most $M/R^{n+1}$, and the circle has length $2\pi R$. So the claim follows from {prf:ref}`prop-path-integral-properties`(1).
:::

:::{prf:theorem} Liouville's theorem
:label: thm-liouville

Every bounded entire function $f\colon\mathbb{C}\to E$ is constant.
:::

:::{prf:proof}
Let $\|f\|\le M$. For $c\in\mathbb{C}$ and every $R>0$ we have $\|f'(c)\|\le M/R$ by {prf:ref}`thm-cauchy-estimates`, so $f'(c)=0$. By {prf:ref}`prop-zero-derivative-constant` $f$ is constant.
:::

For functions with values in the Banach algebra of bounded operators, this theorem gives a point in the spectrum of an operator ({prf:ref}`thm-spectrum-compact`).

:::{prf:corollary} Entire functions with a limit at infinity
:label: cor-entire-limit-infinity

Let $f\colon\mathbb{C}\to E$ be an entire function, and let $a\in E$ with $f(z)\to a$ as $|z|\to\infty$. Then $f(z)=a$ for all $z\in\mathbb{C}$.
:::

:::{prf:proof}
There is $R>0$ with $\|f(z)\|\le\|a\|+1$ for $|z|>R$, and the continuous function $\|f\|$ is bounded on the compact disc $\overline B(0,R)$ ({prf:ref}`thm-heine-borel`(3) and {prf:ref}`thm-extreme-values`). So $f$ is bounded, and it is constant by {prf:ref}`thm-liouville`. The constant is the limit $a$.
:::

:::{prf:theorem} Entire functions of polynomial growth
:label: thm-entire-polynomial-growth

Let $f\colon\mathbb{C}\to\mathbb{C}$ be an entire function, and let $n\ge0$. Then $f$ is a polynomial of degree at most $n$ if and only if there are constants $M$ and $r>0$ with $|f(z)|\le M|z|^n$ for all $z$ with $|z|\ge r$.
:::

:::{prf:proof}
If $f(z)=\sum_{k=0}^na_kz^k$, then $|f(z)|\le\sum_{k=0}^n|a_k|\cdot|z|^n$ for $|z|\ge1$. Conversely let $|f(z)|\le M|z|^n$ for $|z|\ge r$. For $k>n$ and $R\ge r$, {prf:ref}`thm-cauchy-estimates` gives $|f^{(k)}(0)|\le k!\,MR^{n-k}$. The right-hand side tends to $0$ as $R\to\infty$, so $f^{(k)}(0)=0$. By {prf:ref}`thm-holomorphic-analytic`(2) the function $f$ is the sum of its Taylor series at $0$, which is a polynomial of degree at most $n$.
:::

The same proof applies to functions with values in $E$, and it gives a polynomial with coefficients in $E$.

## The fundamental theorem of algebra

:::{prf:theorem} Fundamental theorem of algebra
:label: thm-fundamental-theorem-algebra

Every nonconstant polynomial $P$ with complex coefficients has a zero in $\mathbb{C}$. In other words, the field $\mathbb{C}$ is algebraically closed ({prf:ref}`def-algebraically-closed`). So if $P$ has degree $n\ge1$ and leading coefficient $a$, then there are $z_1,\dots,z_n\in\mathbb{C}$ with $P(z)=a(z-z_1)\cdots(z-z_n)$.
:::

:::{prf:proof}
Let $P(z)=\sum_{k=0}^na_kz^k$ with $n\ge1$ and $a_n\ne0$. For $z\ne0$ we have
$$
|P(z)|\ge|z|^n\Bigl(|a_n|-\sum_{k=0}^{n-1}\frac{|a_k|}{|z|^{n-k}}\Bigr),
$$
so $|P(z)|\to\infty$ as $|z|\to\infty$. If $P$ had no zero, then $1/P$ would be an entire function ({prf:ref}`prop-holomorphic-rules`(2) and (5)) with $1/P(z)\to0$ as $|z|\to\infty$. By {prf:ref}`cor-entire-limit-infinity` it would be $0$ everywhere, which is impossible.

So $P$ has a zero $z_1$. Division by $z-z_1$ with remainder gives $P(z)=(z-z_1)P_1(z)$ with a polynomial $P_1$ of degree $n-1$ and leading coefficient $a_n$, and the factorisation follows by induction on $n$.
:::

Since $\mathbb{C}$ is the field $\mathbb{R}[X]/(X^2+1)$, it follows that $\mathbb{R}$ is a real closed field ({prf:ref}`thm-real-closed-characterisations`; see also {prf:ref}`ex-real-closed-fields`).

:::{prf:corollary} Factorisation of real polynomials
:label: cor-real-polynomial-factors

Every irreducible polynomial in $\mathbb{R}[x]$ has degree $1$ or $2$. So every nonconstant polynomial with real coefficients is a product of polynomials of degree $1$ and $2$ with real coefficients.
:::

:::{prf:proof}
Let $P\in\mathbb{R}[x]$ be irreducible. It has a zero $z\in\mathbb{C}$ by {prf:ref}`thm-fundamental-theorem-algebra`. If $z$ is real, then $x-z$ divides $P$, and $P$ has degree $1$. Otherwise let $q=(x-z)(x-\overline z)=x^2-2\operatorname{Re}(z)\,x+|z|^2\in\mathbb{R}[x]$. We divide with remainder: $P=hq+s$ with $h,s\in\mathbb{R}[x]$, where $s$ has degree at most $1$. Then $s(z)=0$. A real polynomial $\alpha x+\beta$ with a zero that is not real is $0$, so $s=0$, and $q$ divides $P$. Therefore $P$ has degree $2$. The last claim follows because every nonconstant polynomial in $\mathbb{R}[x]$ is a product of irreducible ones.
:::

## Removable singularities

:::{prf:theorem} Riemann's theorem on removable singularities
:label: thm-removable-singularity-holomorphic

Let $c\in U$, and let $f\colon U\setminus\{c\}\to E$ be holomorphic. The following are equivalent:

- (a) there is a holomorphic function on $U$ that agrees with $f$ on $U\setminus\{c\}$;
- (b) $f$ has a limit in $E$ at the point $c$;
- (c) $f$ is bounded on $B(c,r)\setminus\{c\}$ for some $r>0$;
- (d) $(z-c)f(z)\to0$ as $z\to c$.

In this case the function in (a) is unique, and its value at $c$ is the limit in (b). In particular a continuous function on $U$ that is holomorphic on $U\setminus\{c\}$ is holomorphic on $U$.
:::

:::{prf:proof}
Holomorphic functions are continuous, so (a) implies (b), and the value at $c$ of the function in (a) is the limit. Clearly (b) implies (c), and (c) implies (d).

Assume (d). Let $g(z)=(z-c)^2f(z)$ for $z\in U\setminus\{c\}$ and $g(c)=0$. Then $\frac{g(z)-g(c)}{z-c}=(z-c)f(z)\to0$ as $z\to c$. So $g$ is holomorphic on $U$ with $g(c)=0$ and $g'(c)=0$. Let $B(c,R)\subseteq U$. By {prf:ref}`thm-holomorphic-analytic`(2) we have $g(z)=\sum_{n\ge2}(z-c)^na_n$ on $B(c,R)$. The power series $\sum_{n\ge2}(z-c)^{n-2}a_n$ converges on $B(c,R)$ too, and its sum is holomorphic there ({prf:ref}`thm-power-series-derivative`). It agrees with $f$ on $B(c,R)\setminus\{c\}$. So with the value $a_2$ at $c$ the function $f$ is holomorphic on $U$. This proves (a). If $f$ is already defined and continuous at $c$, then this value is $f(c)$.
:::

The function $\frac1z$ on $\mathbb{C}\setminus\{0\}$ shows that in (d) the factor $z-c$ cannot be replaced by $(z-c)^2$.

:::{prf:corollary} Difference quotients of holomorphic functions
:label: cor-difference-quotient-holomorphic

Let $f\colon U\to E$ be holomorphic and $c\in U$. Then the function
$$
g(z)=\begin{cases}\dfrac{f(z)-f(c)}{z-c}&\text{if }z\ne c,\\[1.5ex]f'(c)&\text{if }z=c\end{cases}
$$
is holomorphic on $U$.
:::

:::{prf:proof}
The function $g$ is holomorphic on $U\setminus\{c\}$ by {prf:ref}`prop-holomorphic-rules`, and it is continuous at $c$ by the definition of $f'(c)$. So the claim follows from {prf:ref}`thm-removable-singularity-holomorphic`.
:::

## Limits and series of holomorphic functions

:::{prf:theorem} Weierstrass convergence theorem
:label: thm-weierstrass-convergence

Let $f_1,f_2,\ldots\colon U\to E$ be holomorphic functions that converge locally uniformly to a function $f\colon U\to E$. Then $f$ is holomorphic, and for every $k\ge0$ the derivatives $f_n^{(k)}$ converge locally uniformly to $f^{(k)}$.
:::

:::{prf:proof}
Let $c\in U$, and let $r>0$ be so small that $\overline B(c,2r)\subseteq U$ and the functions $f_n$ converge uniformly on $\overline B(c,2r)$. Then $f$ is continuous on this disc ({prf:ref}`thm-uniform-limits`(1)). By {prf:ref}`thm-cauchy-integral-formula` we have for $|z-c|<2r$
$$
f_n(z)=\frac1{2\pi i}\oint_{|w-c|=2r}\frac{f_n(w)}{w-z}\,dw.
$$
For fixed $z$ the integrands converge uniformly on the circle as $n\to\infty$. So the formula holds for $f$ as well ({prf:ref}`prop-path-integral-properties`(2)), and $f$ is holomorphic on $B(c,2r)$ by {prf:ref}`prop-cauchy-type-integral`.

Let $|z-c|\le r$. Then $\overline B(z,r)\subseteq\overline B(c,2r)$, and {prf:ref}`thm-cauchy-estimates` for the function $f_n-f$ and the disc with centre $z$ and radius $r$ gives
$$
\bigl\|f_n^{(k)}(z)-f^{(k)}(z)\bigr\|\le\frac{k!}{r^k}\sup_{w\in\overline B(c,2r)}\|f_n(w)-f(w)\|.
$$
The right-hand side does not depend on $z$, and it tends to $0$ as $n\to\infty$. So $f_n^{(k)}\to f^{(k)}$ uniformly on $\overline B(c,r)$.
:::

The analogue for differentiable functions of a real variable is false: the functions $\frac1n\sin(n^2x)$ converge uniformly to $0$, but their derivatives $n\cos(n^2x)$ do not converge.

:::{prf:corollary} Series of holomorphic functions
:label: cor-holomorphic-series

Let $f_1,f_2,\ldots\colon U\to E$ be holomorphic functions, and let $u_1,u_2,\ldots$ be real numbers with $\sum_nu_n<\infty$ and $\|f_n(z)\|\le u_n$ for all $z\in U$ and all $n$. Then $f(z)=\sum_nf_n(z)$ is a holomorphic function on $U$, and $f^{(k)}(z)=\sum_nf_n^{(k)}(z)$ for all $k\ge0$ and $z\in U$.
:::

:::{prf:proof}
For $m<m'$ and $z\in U$ we have $\bigl\|\sum_{n=m+1}^{m'}f_n(z)\bigr\|\le\sum_{n>m}u_n$. So the partial sums converge uniformly on $U$. We apply {prf:ref}`thm-weierstrass-convergence` to them.
:::

:::{prf:example} The zeta function on a half-plane
:label: ex-zeta-half-plane

Let $U=\{s\in\mathbb{C}:\operatorname{Re}s>1\}$, and let $n^{-s}=e^{-s\log n}$ for $n\ge1$. These functions are entire, with derivative $-(\log n)\,n^{-s}$ and $|n^{-s}|=n^{-\operatorname{Re}s}$. For every $\sigma>1$ {prf:ref}`cor-holomorphic-series` applies on the half-plane $\{s:\operatorname{Re}s>\sigma\}$ with $u_n=n^{-\sigma}$. So
$$
\zeta(s)=\sum_{n=1}^\infty\frac1{n^s}
$$
is a holomorphic function on $U$, the Riemann zeta function on this half-plane, and $\zeta'(s)=-\sum_{n\ge1}(\log n)\,n^{-s}$.
:::

% history

Whittaker and Watson call the bound of {prf:ref}`thm-cauchy-estimates` Cauchy's inequality
(Section 5.23, p. 91 of {cite}`WhittakerWatson1920`). They remark that {prf:ref}`thm-liouville` is
really due to Cauchy, who published it in 1844, and that the name was given by Borchardt, who had
heard the theorem in the lectures of Liouville in 1847 (Section 5.63 of
{cite}`WhittakerWatson1920`). Lebl also says that Cauchy proved this theorem, and that Liouville
proved a different but similar one (Section 3.3 of {cite}`Lebl2026`).

Rudin states Liouville's theorem for functions with values in a topological vector space whose
continuous linear functionals separate the points (Theorem 3.32 of {cite}`Rudin1991`). He reports
that A. E. Taylor used it in 1938 to prove that the spectrum of every bounded operator on a
complex Banach space is not empty (Appendix B, p. 401 of {cite}`Rudin1991`).

In 1799 Gauss published a proof that every polynomial in one variable with real coefficients is a
product of real factors of degree $1$ and $2$ (Articles 2 and 4 of {cite}`Gauss1799`). He also
discusses there the earlier proofs, beginning with that of d'Alembert of 1746 (Articles 5 and 7,
pp. 7 and 11 of {cite}`Gauss1799`). According to Basu and Velleman, the proof of Gauss contained a
gap, which they fill in an elementary way {cite:p}`BasuVelleman2017`.

In his dissertation of 1851 Riemann proves that a function $w$ of a complex variable $z$ is finite
and continuous, together with all its derivatives, if it is not discontinuous along a line and if
$(z-z')w$ becomes infinitely small near every point $z'$. Discontinuities that can be removed by
changing a single value are excluded there from the beginning (Article 12 of {cite}`Riemann1851`).
The assumption on $(z-z')w$ is condition (d) of {prf:ref}`thm-removable-singularity-holomorphic`.

According to Bottazzini, Weierstrass proved in 1841 the Laurent expansion of a function in an
annulus, without knowledge of the related results of Cauchy. In a later paper he proved estimates
for the coefficients of a Laurent series and the theorem on double series that is named after him,
and he obtained from it the theorem on the differentiation of uniformly convergent series. These
papers remained in manuscript at the time (Section 1, pp. 925–926 of {cite}`Bottazzini2002`).

The proofs of {prf:ref}`thm-fundamental-theorem-algebra` by Liouville's theorem and of
{prf:ref}`thm-removable-singularity-holomorphic` by the function $(z-c)^2f(z)$ are those of the textbook of
Lebl (Sections 3.3 and 5.2 of {cite}`Lebl2026`). Whittaker and Watson prove
{prf:ref}`thm-weierstrass-convergence` for uniformly convergent series of analytic functions
(Section 5.3 of {cite}`WhittakerWatson1920`). They derive {prf:ref}`cor-entire-limit-infinity`
from Liouville's theorem for complex-valued functions that are analytic everywhere, including
infinity (Section 5.64, p. 106 of {cite}`WhittakerWatson1920`).

% formalisation-note

These results are formalised in Mathlib. Cauchy's estimates and Liouville's theorem are in the file `Mathlib/Analysis/Complex/Liouville.lean`, and removable singularities are in `Mathlib/Analysis/Complex/RemovableSingularity.lean`, both by Yury Kudryashov. The fundamental theorem of algebra is in `Mathlib/Analysis/Complex/Polynomial/Basic.lean` by Chris Hughes, Junyan Xu, and Yury Kudryashov, and locally uniform limits are in `Mathlib/Analysis/Complex/LocallyUniformLimit.lean` by Vincent Beffara. Mathlib states Liouville's theorem for functions on an arbitrary complex normed space, and neither the theorem nor the estimate of the first derivative needs the completeness of $E$. For a series of holomorphic functions as in {prf:ref}`cor-holomorphic-series`, Mathlib states the formula for the first derivative, and Tau Ceti states it for all derivatives, in `TauCeti/Analysis/Complex/IteratedDeriv.lean` by the Tau Ceti contributors.
