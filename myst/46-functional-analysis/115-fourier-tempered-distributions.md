(sec-fourier-tempered-distributions)=
# The Fourier transform and tempered distributions

The Fourier transform turns derivatives into multiplications with polynomials, and convolutions into products. It is defined by an integral for integrable functions on $\mathbb{R}^n$. It maps the space of the rapidly decreasing smooth functions onto itself, and so it extends by duality to the continuous linear functionals on this space, the tempered distributions. These include
the functions in $L^p(\mathbb{R}^n)$ for all $p$, and every tempered distribution has derivatives of all orders. So a linear differential operator with constant coefficients becomes the multiplication with a polynomial, and it is one of the operators $m(D)$ that multiply the Fourier transform with a function $m$. The [Bessel potential spaces](#sec-bessel-potential-spaces)
are defined by such operators.

This page contains:

* the Fourier transform of an integrable function ({prf:ref}`def-fourier-transform`), its elementary rules ({prf:ref}`prop-fourier-rules`), and convolutions ({prf:ref}`prop-young-convolution`);
* the Schwartz space ({prf:ref}`def-schwartz-space` and {prf:ref}`prop-schwartz-space`), on which the Fourier transform exchanges derivatives and polynomials ({prf:ref}`prop-fourier-schwartz`);
* the Fourier inversion theorem ({prf:ref}`thm-fourier-inversion`) and the Plancherel theorem ({prf:ref}`thm-fourier-plancherel`);
* tempered distributions ({prf:ref}`def-tempered-distribution`), the operations on them ({prf:ref}`def-tempered-operations`), and their Fourier transforms ({prf:ref}`thm-fourier-tempered`);
* Fourier multipliers ({prf:ref}`def-fourier-multiplier` and {prf:ref}`prop-fourier-multipliers`).

**Conventions.** Throughout, $n\ge1$, and all functions are complex-valued. We write $x\cdot y$ for the inner product and $|x|$ for the Euclidean norm of $\mathbb{R}^n$. Integrals and null sets refer to Lebesgue measure on $\mathbb{R}^n$, functions that are equal almost everywhere are identified, and $L^p=L^p(\mathbb{R}^n)$ is the space of {prf:ref}`thm-lp-spaces` with complex scalars. The conjugate exponent
of $p$ is $p'$. A complex-valued function is a *test function* on $\mathbb{R}^n$ if it is infinitely differentiable with compact support; the space of these functions is $C_c^\infty$ on this page. The definitions and results of [](#sec-sobolev-spaces) and [](#sec-sobolev-spaces-higher-order) on real-valued functions apply to complex-valued ones, by consideration of real and imaginary parts. In particular $C_c^\infty$ is dense in $L^p$ for
$p<\infty$ ({prf:ref}`lem-mollification`). Multi-indices, the monomials $x^\alpha$, and the derivatives $\partial^\alpha$ are as on [](#sec-sobolev-spaces-higher-order). We write $(i\xi)^\alpha=i^{|\alpha|}\xi^\alpha$. The integral of $(1+|x|^2)^{-N}$ over $\mathbb{R}^n$ is finite for $2N>n$.

## The Fourier transform of integrable functions

:::{prf:definition} Fourier transform
:label: def-fourier-transform

The *Fourier transform* of $f\in L^1$ is the function $\widehat f$ on $\mathbb{R}^n$ with
$$
\widehat f(\xi)=(2\pi)^{-n/2}\int_{\mathbb{R}^n}f(x)\,e^{-ix\cdot\xi}\,dx.
$$
We also write $\mathcal{F}f$ for $\widehat f$.
:::

:::{prf:proposition} Norms of convolutions
:label: prop-young-convolution

Let $1\le p,q,r\le\infty$ with $\frac1p+\frac1r=1+\frac1q$, and let $f\in L^r$ and $g\in L^p$. For almost every $x$ the function $y\mapsto f(x-y)\,g(y)$ is integrable, and the *convolution*
$$
(f*g)(x)=\int_{\mathbb{R}^n}f(x-y)\,g(y)\,dy=\int_{\mathbb{R}^n}f(y)\,g(x-y)\,dy
$$
belongs to $L^q$, with $\|f*g\|_q\le\|f\|_r\,\|g\|_p$. In particular $\|f*g\|_p\le\|f\|_1\,\|g\|_p$ for $f\in L^1$.
:::

:::{prf:proof}
If $q=\infty$, then $r=p'$, and this is Hölder's inequality ({prf:ref}`thm-lp-spaces`). Let $q<\infty$. Then $p,r<\infty$. The numbers $\frac1q$, $1-\frac1p$, and $1-\frac1r$ are at least $0$ and have sum $1$, and
$$
|f(x-y)|\,|g(y)|=\bigl(|f(x-y)|^r\,|g(y)|^p\bigr)^{1/q}\,\bigl(|f(x-y)|^r\bigr)^{1-1/p}\,\bigl(|g(y)|^p\bigr)^{1-1/r},
$$
because $\frac rq+r-\frac rp=1$ and $\frac pq+p-\frac pr=1$. So Hölder's inequality for three functions, which follows from the one for two, gives
$$
\Bigl(\int|f(x-y)|\,|g(y)|\,dy\Bigr)^q\le\|f\|_r^{rq(1-1/p)}\,\|g\|_p^{pq(1-1/r)}\int|f(x-y)|^r\,|g(y)|^p\,dy.
$$
The integral over $x$ of the last factor is $\|f\|_r^r\,\|g\|_p^p$, by an exchange of the integrals. So the left-hand side is finite for almost every $x$, and its integral over $x$ is at most $\|f\|_r^q\,\|g\|_p^q$. The two integrals for $(f*g)(x)$ agree by the substitution of $x-y$ for $y$.
:::

:::{prf:proposition} Rules for the Fourier transform
:label: prop-fourier-rules

Let $f,g\in L^1$.

1. The function $\widehat f$ is continuous with $|\widehat f|\le(2\pi)^{-n/2}\|f\|_1$, and $\widehat f(\xi)\to0$ for $|\xi|\to\infty$.
1. For $h\in\mathbb{R}^n$ the function $x\mapsto f(x-h)$ has the Fourier transform $e^{-ih\cdot\xi}\,\widehat f(\xi)$, and $x\mapsto e^{ih\cdot x}f(x)$ has the Fourier transform $\widehat f(\xi-h)$. For $\lambda>0$ the function $x\mapsto f(x/\lambda)$ has the Fourier transform $\lambda^n\,\widehat f(\lambda\xi)$.
1. We have $\widehat{f*g}=(2\pi)^{n/2}\,\widehat f\,\widehat g$.
1. We have $\displaystyle\int_{\mathbb{R}^n}\widehat f\,g\,dx=\int_{\mathbb{R}^n}f\,\widehat g\,dx$.

:::

:::{prf:proof}
(2) follows by substitution. (3) and (4) follow by an exchange of the integrals; for (3) we write $e^{-ix\cdot\xi}=e^{-i(x-y)\cdot\xi}\,e^{-iy\cdot\xi}$.

(1) The bound is clear, and $\widehat f$ is continuous by dominated convergence. Let $\xi\ne0$ and $h=\pi\xi/|\xi|^2$. By (2) the function $x\mapsto f(x-h)$ has at $\xi$ the Fourier transform $e^{-i\pi}\widehat f(\xi)=-\widehat f(\xi)$. So $2\,|\widehat f(\xi)|\le(2\pi)^{-n/2}\|f-f(\cdot-h)\|_1$. For $|\xi|\to\infty$ we have $h\to0$, and
$\|f-f(\cdot-h)\|_1\to0$: this is clear if $f$ is a test function, and the test functions are dense in $L^1$ ({prf:ref}`lem-mollification`(4)).
:::

The statement in (1) that $\widehat f$ tends to $0$ at infinity is called the *Riemann–Lebesgue lemma*.

## Rapidly decreasing functions

:::{prf:definition} Schwartz space
:label: def-schwartz-space

For an infinitely differentiable function $f$ on $\mathbb{R}^n$ and an integer $N\ge0$ let
$$
p_N(f)=\max_{|\alpha|\le N}\,\sup_{x\in\mathbb{R}^n}\,(1+|x|^2)^N\,|\partial^\alpha f(x)|.
$$
The function $f$ is *rapidly decreasing* if $p_N(f)<\infty$ for all $N$. The *Schwartz space* $\mathcal{S}$ is the vector space of all these functions with the topology that is defined by the norms $p_0\le p_1\le p_2\le\cdots$.
:::

An infinitely differentiable function $m$ on $\mathbb{R}^n$ has *temperate growth* if for every multi-index $\alpha$ there are numbers $C$ and $N$ with $|\partial^\alpha m(x)|\le C\,(1+|x|^2)^N$ for all $x$. Examples are the polynomials, the functions $e^{ih\cdot x}$ for $h\in\mathbb{R}^n$, and the functions $(1+|x|^2)^a$ for $a\in\mathbb{R}$. Products of functions of temperate growth have
temperate growth.

A linear map $T\colon\mathcal{S}\to\mathcal{S}$ is continuous if and only if for every $N$ there are $M$ and $C$ with $p_N(Tf)\le C\,p_M(f)$ for all $f\in\mathcal{S}$. For the sets $\{f:p_M(f)<\delta\}$ with $M\ge0$ and $\delta>0$ are a neighbourhood base at $0$.

:::{prf:proposition} Properties of the Schwartz space
:label: prop-schwartz-space

1. The space $\mathcal{S}$ is a Fréchet space, and $C_c^\infty$ is dense in $\mathcal{S}$.
1. For every multi-index $\alpha$ and every function $m$ of temperate growth, $f\mapsto\partial^\alpha f$ and $f\mapsto mf$ are continuous linear maps of $\mathcal{S}$ into $\mathcal{S}$.
1. For $1\le p\le\infty$ we have $\mathcal{S}\subseteq L^p$, and there are $N$ and $C$ with $\|f\|_p\le C\,p_N(f)$ for all $f\in\mathcal{S}$. For $p<\infty$ the space $\mathcal{S}$ is dense in $L^p$.

:::

:::{prf:proof}
(2) We have $p_N(\partial^\alpha f)\le p_{N+|\alpha|}(f)$. By the Leibniz rule $\partial^\alpha(mf)$ is a linear combination of the products $\partial^\beta m\,\partial^{\alpha-\beta}f$ with $\beta\le\alpha$. As the derivatives of $m$ of order at most $N$ are bounded by $C\,(1+|x|^2)^K$ for some $C$ and $K$, we get $p_N(mf)\le C'\,p_{N+K}(f)$.

(1) The topology is defined by countably many norms, so it is metrizable ({prf:ref}`thm-locally-convex-metrizable`). Let $(f_j)$ be a Cauchy sequence. Then the functions $(1+|x|^2)^N\,\partial^\alpha f_j$ converge uniformly for $|\alpha|\le N$. So $f_j$ and all its derivatives converge uniformly, the limit $f$ of $(f_j)$ is infinitely differentiable, and
$\partial^\alpha f_j\to\partial^\alpha f$ for all $\alpha$. It follows that $p_N(f)<\infty$ and $p_N(f_j-f)\to0$ for all $N$. Hence $\mathcal{S}$ is complete.

Let $f\in\mathcal{S}$, and let $\zeta$ be a test function that is equal to $1$ on the unit ball. For $0<r\le1$ let $f_r(x)=\zeta(rx)\,f(x)$. The function $f-f_r$ vanishes for $|x|\le1/r$, and by the Leibniz rule $(1+|x|^2)^N|\partial^\alpha(f-f_r)(x)|\le C\,(1+|x|^2)^{-1}\,p_{N+1}(f)$ for $|\alpha|\le N$, with a constant $C$ that does not depend on $r$. So
$p_N(f-f_r)\le C\,r^2\,p_{N+1}(f)\to0$ for $r\to0$.

(3) This is clear for $p=\infty$, with $N=0$. For $p<\infty$ let $N$ be an integer with $2Np>n$. Then $\|f\|_p\le p_N(f)\,\bigl(\int(1+|x|^2)^{-Np}\,dx\bigr)^{1/p}$. The density holds because $C_c^\infty$ is dense in $L^p$ ({prf:ref}`lem-mollification`(4)).
:::

:::{prf:proposition} Fourier transform of rapidly decreasing functions
:label: prop-fourier-schwartz

The Fourier transform is a continuous linear map of $\mathcal{S}$ into $\mathcal{S}$. For $f\in\mathcal{S}$ and every multi-index $\alpha$ the function $\partial^\alpha f$ has the Fourier transform $(i\xi)^\alpha\,\widehat f(\xi)$, and $x\mapsto x^\alpha f(x)$ has the Fourier transform $i^{|\alpha|}\,\partial^\alpha\widehat f$.
:::

:::{prf:proof}
It suffices to prove the two formulas for $|\alpha|=1$. The first one follows by integration by parts. For the second one we differentiate under the integral, which is possible because $x\mapsto|x|\,|f(x)|$ is integrable, and get $\partial_j\widehat f=\mathcal{F}(-ix_jf)$. So all derivatives of $\widehat f$ exist, and for all $\alpha$ and $\beta$ the function
$\xi^\beta\,\partial^\alpha\widehat f$ is a multiple of the Fourier transform of $\partial^\beta(x^\alpha f)$. By {prf:ref}`prop-fourier-rules`(1) it is bounded by a multiple of $\|\partial^\beta(x^\alpha f)\|_1$, and this is at most a multiple of $p_M(f)$ for some $M$, by {prf:ref}`prop-schwartz-space`. The function $(1+|\xi|^2)^N$ is a linear combination of
monomials $\xi^\beta$. So $p_N(\widehat f)\le C\,p_{M'}(f)$ for some $C$ and $M'$.
:::

:::{prf:lemma} Fourier transform of Gaussian functions
:label: lem-fourier-gaussian

For $t>0$ the function $x\mapsto e^{-t|x|^2}$ has the Fourier transform $(2t)^{-n/2}\,e^{-|\xi|^2/(4t)}$. In particular $e^{-|x|^2/2}$ is its own Fourier transform.
:::

:::{prf:proof}
Let $\gamma(x)=e^{-|x|^2/2}$, and first let $n=1$. We have $\gamma\in\mathcal{S}$ and $\gamma'(x)=-x\gamma(x)$. By {prf:ref}`prop-fourier-schwartz` it follows that $i\xi\,\widehat\gamma=-i\,(\widehat\gamma)'$, that is, $(\widehat\gamma)'(\xi)=-\xi\,\widehat\gamma(\xi)$. So $\widehat\gamma$ is a multiple of $\gamma$, and $\widehat\gamma(0)=(2\pi)^{-1/2}\int e^{-x^2/2}\,dx=1$. Hence $\widehat\gamma=\gamma$. For
$n>1$ the function $\gamma$ is a product of functions of one variable, and so is $\widehat\gamma$. The general case follows from {prf:ref}`prop-fourier-rules`(2) with $\lambda=(2t)^{-1/2}$.
:::

## Inversion and the Plancherel theorem

:::{prf:theorem} Fourier inversion theorem
:label: thm-fourier-inversion

1. The Fourier transform is a homeomorphism of $\mathcal{S}$ onto $\mathcal{S}$. Its inverse maps $g\in\mathcal{S}$ to the function
   $$
   \check g(x)=\widehat g(-x)=(2\pi)^{-n/2}\int_{\mathbb{R}^n}g(\xi)\,e^{ix\cdot\xi}\,d\xi.
   $$
   In particular $\mathcal{F}(\mathcal{F}f)(x)=f(-x)$ for $f\in\mathcal{S}$.
1. Let $f\in L^1$ with $\widehat f\in L^1$. Then $f(x)=(2\pi)^{-n/2}\int\widehat f(\xi)\,e^{ix\cdot\xi}\,d\xi$ for almost every $x$. In particular a function $f\in L^1$ with $\widehat f=0$ is equal to $0$ almost everywhere.

:::

:::{prf:proof}
(1) Let $f\in\mathcal{S}$ and $\gamma(x)=e^{-|x|^2/2}$. For $\lambda>0$ we apply {prf:ref}`prop-fourier-rules`(4) to $f$ and $x\mapsto\gamma(x/\lambda)$, whose Fourier transform is $\lambda^n\gamma(\lambda\xi)$ ({prf:ref}`lem-fourier-gaussian`), and substitute $\lambda\xi=y$:
$$
\int\widehat f(\xi)\,\gamma(\xi/\lambda)\,d\xi=\int f(y/\lambda)\,\gamma(y)\,dy.
$$
For $\lambda\to\infty$ dominated convergence gives $\int\widehat f\,d\xi=f(0)\int\gamma\,dy=(2\pi)^{n/2}f(0)$. This is the inversion formula at $0$. For $x\in\mathbb{R}^n$ we apply it to the function $y\mapsto f(y+x)$, whose Fourier transform is $e^{ix\cdot\xi}\,\widehat f(\xi)$, and get
$$
f(x)=(2\pi)^{-n/2}\int\widehat f(\xi)\,e^{ix\cdot\xi}\,d\xi.
$$
So $\mathcal{F}(\mathcal{F}f)(x)=f(-x)$. Hence $\mathcal{F}^4$ is the identity of $\mathcal{S}$, and $\mathcal{F}$ is bijective with the continuous inverse $\mathcal{F}^3$ ({prf:ref}`prop-fourier-schwartz`), which maps $g$ to $\check g$.

(2) Let $f_0(x)$ be the right-hand side. For $g\in\mathcal{S}$ we have by {prf:ref}`prop-fourier-rules`(4) and by (1)
$$
\int f\,\widehat g\,dx=\int\widehat f\,g\,d\xi=\int\widehat f(\xi)\,(2\pi)^{-n/2}\int\widehat g(x)\,e^{ix\cdot\xi}\,dx\,d\xi=\int f_0\,\widehat g\,dx.
$$
By (1) every test function is of the form $\widehat g$. So $f=f_0$ almost everywhere by {prf:ref}`lem-fundamental-lemma-calculus-variations`.
:::

:::{prf:theorem} Plancherel theorem
:label: thm-fourier-plancherel

There is exactly one bounded linear operator $\mathcal{F}\colon L^2\to L^2$ with $\mathcal{F}f=\widehat f$ for all $f\in L^1\cap L^2$. It is a surjective isometry, and
$$
\int_{\mathbb{R}^n}\mathcal{F}f\;\overline{\mathcal{F}g}\,d\xi=\int_{\mathbb{R}^n}f\,\overline g\,dx\qquad\text{for all }f,g\in L^2.
$$
We write $\widehat f=\mathcal{F}f$ for $f\in L^2$ too. The inverse of $\mathcal{F}$ maps $g$ to $\check g$ with $\check g(x)=\widehat g(-x)$.
:::

:::{prf:proof}
Let $f,g\in\mathcal{S}$. The inversion formula ({prf:ref}`thm-fourier-inversion`) for $f$ and an exchange of the integrals give
$$
\int f\,\overline g\,dx=\int\widehat f(\xi)\;\overline{(2\pi)^{-n/2}\int g(x)\,e^{-ix\cdot\xi}\,dx}\;d\xi=\int\widehat f\;\overline{\widehat g}\,d\xi.
$$
So $f\mapsto\widehat f$ is an isometry of $\mathcal{S}$ onto $\mathcal{S}$ for the norm of $L^2$. As $\mathcal{S}$ is dense in $L^2$ ({prf:ref}`prop-schwartz-space`(3)) and $L^2$ is complete, it extends in exactly one way to a bounded operator $\mathcal{F}$ on $L^2$, and this is an isometry with closed and dense image, so it is surjective. The formula for the inner products and the one for
the inverse hold on $L^2$ by continuity.

It remains to show that $\mathcal{F}f=\widehat f$ for $f\in L^1\cap L^2$. There are test functions $f_j$ with $f_j\to f$ in $L^1$ and in $L^2$. For we can approximate $f$ in both norms by its products with the indicator functions of large balls, and these products by their mollifications ({prf:ref}`lem-mollification`). Then $\widehat{f_j}\to\widehat f$ uniformly, by {prf:ref}`prop-fourier-rules`(1),
and $\widehat{f_j}\to\mathcal{F}f$ in $L^2$. A subsequence converges to $\mathcal{F}f$ almost everywhere, so $\mathcal{F}f=\widehat f$.
:::

## Tempered distributions

:::{prf:definition} Tempered distribution
:label: def-tempered-distribution

A *tempered distribution* is a continuous linear functional $u\colon\mathcal{S}\to\mathbb{C}$. The vector space of the tempered distributions is $\mathcal{S}'$, with the topology of pointwise convergence on $\mathcal{S}$.
:::

So a linear functional $u$ on $\mathcal{S}$ is a tempered distribution if and only if there are $N$ and $C$ with $|u(\varphi)|\le C\,p_N(\varphi)$ for all $\varphi\in\mathcal{S}$. As $C_c^\infty$ is dense in $\mathcal{S}$, a tempered distribution is determined by its values on the test functions.

:::{prf:proposition} Functions as tempered distributions
:label: prop-functions-tempered-distributions

Let $f$ be a measurable function on $\mathbb{R}^n$ such that $(1+|x|^2)^{-N}f$ is integrable for some $N$. Then $u_f(\varphi)=\int f\varphi\,dx$ defines a tempered distribution $u_f$, and $f$ is determined by $u_f$ up to equality almost everywhere. This applies to all $f\in L^p$ with $1\le p\le\infty$, and to all measurable functions $f$ with $|f(x)|\le C\,(1+|x|^2)^K$ for some $C$ and $K$. If
$f_j\to f$ in $L^p$, then $u_{f_j}\to u_f$ in $\mathcal{S}'$.
:::

:::{prf:proof}
We have $|u_f(\varphi)|\le p_N(\varphi)\int(1+|x|^2)^{-N}|f|\,dx$. If $u_f=0$, then $f=0$ almost everywhere by {prf:ref}`lem-fundamental-lemma-calculus-variations`, because $f$ is locally integrable. For $f\in L^p$ and $2N>n$ the function $(1+|x|^2)^{-N}$ belongs to $L^{p'}$, so $(1+|x|^2)^{-N}f$ is integrable by Hölder's inequality. If $|f|\le C\,(1+|x|^2)^K$, we choose $N$ with
$2(N-K)>n$. The last claim follows from $|u_{f_j}(\varphi)-u_f(\varphi)|\le\|f_j-f\|_p\,\|\varphi\|_{p'}$ and {prf:ref}`prop-schwartz-space`(3).
:::

We identify $f$ with $u_f$. So $L^p\subseteq\mathcal{S}'$, and we say that a tempered distribution *is a function* if it is of the form $u_f$, or that it *belongs to* $L^p$ if $f\in L^p$. The operations on functions extend to tempered distributions by duality.

:::{prf:definition} Operations on tempered distributions
:label: def-tempered-operations

Let $u\in\mathcal{S}'$, let $\alpha$ be a multi-index, and let $m$ be a function of temperate growth. The tempered distributions $\partial^\alpha u$, $mu$, the *Fourier transform* $\widehat u=\mathcal{F}u$, and $\check u$ are defined for $\varphi\in\mathcal{S}$ by
$$
(\partial^\alpha u)(\varphi)=(-1)^{|\alpha|}\,u(\partial^\alpha\varphi),\quad(mu)(\varphi)=u(m\varphi),\quad\widehat u(\varphi)=u(\widehat\varphi),\quad\check u(\varphi)=u(\check\varphi).
$$
:::

These functionals are continuous because the corresponding maps on $\mathcal{S}$ are ({prf:ref}`prop-schwartz-space` and {prf:ref}`prop-fourier-schwartz`). By the same formulas the four operations are continuous on $\mathcal{S}'$.

:::{prf:theorem} Fourier transform of tempered distributions
:label: thm-fourier-tempered

1. The Fourier transform is a homeomorphism of $\mathcal{S}'$ onto $\mathcal{S}'$ with inverse $u\mapsto\check u$. For $f$ in $L^1$ or in $L^2$ the Fourier transform of the tempered distribution $f$ is the function $\widehat f$.
1. For $u\in\mathcal{S}'$ and every multi-index $\alpha$ we have $\widehat{\partial^\alpha u}=(i\xi)^\alpha\,\widehat u$ and $\widehat{x^\alpha u}=i^{|\alpha|}\,\partial^\alpha\widehat u$.
1. Let $f\in L^p$ and $g\in L^q$ with $1\le p,q\le\infty$. Then $\partial^\alpha f=g$ in $\mathcal{S}'$ if and only if $g$ is the $\alpha$-th weak derivative of $f$ on $\mathbb{R}^n$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-fourier-inversion`(1) the maps $\varphi\mapsto\widehat\varphi$ and $\varphi\mapsto\check\varphi$ of $\mathcal{S}$ are inverse to each other, and hence so are their adjoints $u\mapsto\widehat u$ and $u\mapsto\check u$, which are continuous. For $f\in L^1$ the claim is that $\int f\,\widehat\varphi\,dx=\int\widehat f\,\varphi\,dx$ for all $\varphi\in\mathcal{S}$, which is
{prf:ref}`prop-fourier-rules`(4). For fixed $\varphi$ both sides are continuous in $f$ for the norm of $L^2$ ({prf:ref}`thm-fourier-plancherel`), so the equation holds for $f\in L^2$, because $L^1\cap L^2$ is dense in $L^2$.

(2) For $\varphi\in\mathcal{S}$ we have by {prf:ref}`prop-fourier-schwartz`
$$
\widehat{\partial^\alpha u}(\varphi)=(-1)^{|\alpha|}\,u(\partial^\alpha\widehat\varphi)=(-1)^{|\alpha|}\,i^{-|\alpha|}\,u\bigl(\mathcal{F}(\xi^\alpha\varphi)\bigr)=i^{|\alpha|}\,\widehat u(\xi^\alpha\varphi),
$$
because $(-1)^{|\alpha|}\,i^{-|\alpha|}=i^{|\alpha|}$. In the same way $\widehat{x^\alpha u}(\varphi)=u(x^\alpha\widehat\varphi)=i^{-|\alpha|}\,u(\mathcal{F}(\partial^\alpha\varphi))=i^{-|\alpha|}\,(-1)^{|\alpha|}\,(\partial^\alpha\widehat u)(\varphi)$.

(3) The function $g$ is the $\alpha$-th weak derivative of $f$ if and only if the tempered distributions $\partial^\alpha f$ and $g$ agree on all test functions. As $C_c^\infty$ is dense in $\mathcal{S}$ ({prf:ref}`prop-schwartz-space`(1)), this means that they are equal.
:::

:::{prf:example} Constants and the evaluation at a point
:label: ex-fourier-delta

The *Dirac distribution* $\delta(\varphi)=\varphi(0)$ is tempered, and it is not a function in the sense of {prf:ref}`prop-functions-tempered-distributions`. For a function $f$ with $\int f\varphi\,dx=\varphi(0)$ for all $\varphi\in\mathcal{S}$ would vanish almost everywhere on $\mathbb{R}^n\setminus\{0\}$ by {prf:ref}`lem-fundamental-lemma-calculus-variations`. We have $\widehat\delta(\varphi)=\widehat\varphi(0)=(2\pi)^{-n/2}\int\varphi\,dx$, so
$\widehat\delta$ is the constant function $(2\pi)^{-n/2}$, and by {prf:ref}`thm-fourier-tempered` the constant function $1$ has the Fourier transform $(2\pi)^{n/2}\,\delta$. Hence the Fourier transform of the polynomial $x^\alpha$ is $(2\pi)^{n/2}\,i^{|\alpha|}\,\partial^\alpha\delta$.
:::

The tempered distributions are, by restriction to the test functions, those distributions $u$ on $\mathbb{R}^n$ for which there are $N$ and $C$ with $|u(\varphi)|\le C\,p_N(\varphi)$ for all test functions $\varphi$ ({prf:ref}`prop-tempered-as-distributions`). So a tempered distribution has a support ({prf:ref}`def-support-distribution`), and
the results of [](#sec-supports-of-distributions) apply to it. A tempered distribution whose Fourier transform has its support in $\{0\}$ is a polynomial ({prf:ref}`thm-tempered-spectrum-point`). Every tempered distribution is a finite sum of derivatives of continuous functions that grow at most like a
polynomial ({prf:ref}`thm-structure-tempered`). These two theorems are proved on [](#sec-structure-tempered-distributions).

## Fourier multipliers

:::{prf:definition} Fourier multiplier
:label: def-fourier-multiplier

Let $m$ be a function of temperate growth on $\mathbb{R}^n$. The *Fourier multiplier* with *symbol* $m$ is the linear map $m(D)\colon\mathcal{S}'\to\mathcal{S}'$ with
$$
\mathcal{F}\bigl(m(D)u\bigr)=m\,\widehat u\qquad\text{for all }u\in\mathcal{S}'.
$$
:::

:::{prf:proposition} Properties of Fourier multipliers
:label: prop-fourier-multipliers

Let $m$ and $m'$ be functions of temperate growth.

1. The map $m(D)$ is continuous on $\mathcal{S}'$, and it maps $\mathcal{S}$ into $\mathcal{S}$ continuously. For $u\in\mathcal{S}'$ and $\varphi\in\mathcal{S}$ we have $(m(D)u)(\varphi)=u(m(-D)\varphi)$, where $m(-D)$ is the Fourier multiplier with symbol $\xi\mapsto m(-\xi)$.
1. We have $m(D)\,m'(D)=(mm')(D)$, and the Fourier multiplier with symbol $1$ is the identity. The Fourier multiplier with symbol $\sum_{|\alpha|\le k}c_\alpha\,(i\xi)^\alpha$ is the differential operator $\sum_{|\alpha|\le k}c_\alpha\,\partial^\alpha$. In particular all Fourier multipliers and all derivatives commute.
1. If $m$ is bounded, then $\|m(D)f\|_2\le\sup|m|\;\|f\|_2$ for all $f\in L^2$.
1. If $k\in L^1$ and the function $m=(2\pi)^{n/2}\,\widehat k$ has temperate growth, then $m(D)f=k*f$ for all $f\in L^p$ with $1\le p\le\infty$. In particular $\|m(D)f\|_p\le\|k\|_1\,\|f\|_p$.

:::

:::{prf:proof}
(1) The map $m(D)$ is the composition of $\mathcal{F}$, the multiplication with $m$, and $\mathcal{F}^{-1}$, and these are continuous on $\mathcal{S}'$ and on $\mathcal{S}$ ({prf:ref}`thm-fourier-inversion`(1) and {prf:ref}`thm-fourier-tempered`(1) and {prf:ref}`prop-schwartz-space`(2)). For $\varphi\in\mathcal{S}$ we have $(m(D)u)(\varphi)=(m\,\widehat u)(\check\varphi)=u(\mathcal{F}(m\,\check\varphi))$. As $\check\varphi(\xi)=\widehat\varphi(-\xi)$, the function
$\mathcal{F}(m\,\check\varphi)(x)$ is equal to $(2\pi)^{-n/2}\int m(-\xi)\,\widehat\varphi(\xi)\,e^{ix\cdot\xi}\,d\xi=(m(-D)\varphi)(x)$.

(2) The first two claims are clear, and the third one is {prf:ref}`thm-fourier-tempered`(2).

(3) This follows from {prf:ref}`thm-fourier-plancherel`.

(4) First let $f\in\mathcal{S}$. Then $\mathcal{F}(k*f)=(2\pi)^{n/2}\,\widehat k\,\widehat f=m\,\widehat f$ by {prf:ref}`prop-fourier-rules`(3), so $m(D)f=k*f$. Now let $f\in L^p$ and $\varphi\in\mathcal{S}$. Let $\widetilde k(x)=k(-x)$. Its Fourier transform is $\widehat k(-\xi)$, so $m(-D)\varphi=\widetilde k*\varphi$ by the first case. By (1) and an exchange of the integrals
$$
(m(D)f)(\varphi)=\int f\,(\widetilde k*\varphi)\,dx=\int\!\!\int f(x)\,k(y-x)\,\varphi(y)\,dy\,dx=\int(k*f)\,\varphi\,dy.
$$
The integrals converge absolutely by {prf:ref}`prop-young-convolution` and Hölder's inequality.
:::

% history

Plancherel proved the theorem that has his name in 1910 (p. 404 of {cite}`Rudin1991`). The idea of
a generalised function goes back at least to Riemann. Bochner applied it in his lectures on
Fourier integrals of 1932, and Sobolev's work on such functions also came before that of Schwartz.
The theory of distributions, with its many applications to partial differential equations, was
built by Schwartz, and the first version of his book appeared in 1950. It was one of the main
motivations for the general theory of locally convex spaces that he and Dieudonné began in 1949
(pp. 398–399 of {cite}`Rudin1991`).

The path from the Gaussian function to the inversion theorem and to the Plancherel theorem, with
rapidly decreasing functions, is the one of Rudin's book. There the measure $(2\pi)^{-n/2}\,dx$ is
used throughout, so that the factor $(2\pi)^{n/2}$ in the rule for convolutions does not appear
(Chapter 7 of {cite}`Rudin1991`). The inequality of {prf:ref}`prop-young-convolution` is named
after Young. The book of Brezis proves the case $r=1$ and leaves the general one as an exercise
{cite:p}`Brezis2011`.

% formalisation-note

The definitions and most results of this page are formalised in Mathlib, in the folder `Mathlib/Analysis`. Tempered distributions, Fourier multipliers, and the Fourier transform on $L^2$ are by Moritz Doll, in the files `TemperedDistribution.lean` and `FourierMultiplier.lean` of the folder `Distribution` and in `Fourier/LpSpace.lean`. Rapidly decreasing functions and their Fourier transforms are by
Sébastien Gouëzel and Moritz Doll, in the folder `Distribution/SchwartzSpace`, and the density of the functions with compact support is by Terence Tao. The inversion theorem for integrable functions is by Sébastien Gouëzel, and the Riemann–Lebesgue lemma is by David Loeffler. In Mathlib the Fourier transform has the kernel $e^{-2\pi i\,x\cdot\xi}$ and no factor before the integral, $\mathbb{R}^n$ is replaced by
a real inner product space of finite dimension, and the functions have values in a complex normed space. {prf:ref}`prop-young-convolution` and some results on integrable functions and on Fourier multipliers are formalised in Tau Ceti by the Tau Ceti contributors.
