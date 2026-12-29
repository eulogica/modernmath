(sec-fourier-series)=
# Fourier series

The Fourier series of a function with the period $2\pi$ writes the function as a superposition of the waves $e^{inx}$, whose frequencies $n$ are the integers. The Fourier coefficients are the amplitudes of these waves. They determine an integrable function up to a null set, and the square integrable functions correspond exactly to the square summable families of coefficients. In this space the series converges in the mean, and the mean square of the function is the sum of the squares of the amplitudes. Derivatives become multiplications by $in$. So the coefficients of a smooth function decrease fast, and those of a function with jumps decrease only like $\frac1n$.

This page contains:

* trigonometric polynomials, Fourier coefficients, and Fourier series ({prf:ref}`def-fourier-series`), the convolution of periodic functions ({prf:ref}`prop-convolution-periodic-functions`), and rules for the coefficients ({prf:ref}`prop-rules-for-fourier-coefficients`);
* the theory in $L^2$: best approximation and Bessel's inequality ({prf:ref}`prop-best-approximation-partial-sums`), the density of the trigonometric polynomials ({prf:ref}`thm-density-trigonometric-polynomials`), Parseval's identity and the Riesz–Fischer theorem ({prf:ref}`thm-parseval-fourier-series`), and sine and cosine series on $(0,\pi)$ ({prf:ref}`cor-sine-and-cosine-series`);
* the uniqueness of the coefficients ({prf:ref}`thm-uniqueness-fourier-coefficients`) and the Riemann–Lebesgue lemma ({prf:ref}`thm-riemann-lebesgue-lemma`);
* the decay of the coefficients ({prf:ref}`prop-decay-of-fourier-coefficients`) and absolutely convergent series ({prf:ref}`thm-absolutely-convergent-fourier-series`);
* the series of a sawtooth, of a square wave, and of a parabola, with the values of $\sum n^{-2}$ and $\sum n^{-4}$ ({prf:ref}`ex-classical-fourier-series`);
* Wirtinger's inequality with the case of equality ({prf:ref}`thm-wirtinger-inequality`).

**Conventions.** Functions are complex-valued. A function $f$ on $\mathbb{R}$ is called periodic if $f(x+2\pi)=f(x)$ for all $x$. These functions correspond to the functions on the group $\mathbb{R}/2\pi\mathbb{Z}$, and continuous ones to continuous ones ({prf:ref}`prop-periodic-maps`). A function on a half-open interval of length $2\pi$ is extended to a periodic function without a change of notation. The integral of a periodic function over an interval of length $2\pi$ does not depend on the interval ({prf:ref}`prop-integrals-of-periodic-functions`). For $1\le p\le\infty$ we write $L^p(\mathbb{T})$ for the space of the measurable periodic functions with $\|f\|_p<\infty$, where
$$
\|f\|_p=\Bigl(\frac1{2\pi}\int_{-\pi}^\pi|f(x)|^p\,dx\Bigr)^{1/p}\quad(p<\infty)
$$
and $\|f\|_\infty$ is the essential supremum of $|f|$; functions that are equal almost everywhere are identified. This is the Lebesgue space ({prf:ref}`def-lebesgue-space`) of the interval $(-\pi,\pi]$ with the measure $\frac{dx}{2\pi}$. So it is a Banach space, we have $\|f\|_p\le\|f\|_q$ for $p\le q$ ({prf:ref}`prop-comparison-of-exponents`), and $L^2(\mathbb{T})$ is a Hilbert space with $\langle f,g\rangle=\frac1{2\pi}\int_{-\pi}^\pi f\,\overline g\,dx$. We write $C(\mathbb{T})$ for the space of the continuous periodic functions with the norm $\|f\|_\infty=\sup|f|$. A periodic function is called absolutely continuous, or of bounded variation, if it has this property on $[-\pi,\pi]$. We write $e_n(x)=e^{inx}$ for $n\in\mathbb{Z}$, and $f_h(x)=f(x+h)$ for a translate of $f$.

## Fourier coefficients

:::{prf:definition} Trigonometric polynomials and Fourier series
:label: def-fourier-series

1. A *trigonometric polynomial* of degree at most $N$ is a function $p=\sum_{|n|\le N}c_ne_n$ with complex numbers $c_n$.
1. Let $f\in L^1(\mathbb{T})$. The *Fourier coefficients* of $f$ are the numbers
   $$
   \hat f(n)=\frac1{2\pi}\int_{-\pi}^\pi f(t)\,e^{-int}\,dt\qquad(n\in\mathbb{Z}).
   $$
   The *Fourier series* of $f$ is the series $\sum_{n=-\infty}^\infty\hat f(n)e^{inx}$, and its *partial sums* are the trigonometric polynomials
   $$
   S_Nf(x)=\sum_{|n|\le N}\hat f(n)\,e^{inx}\qquad(N\ge0).
   $$
1. The *real form* of the partial sums is
   $$
   \begin{aligned}
   S_Nf(x)&=\frac{a_0}2+\sum_{n=1}^N\bigl(a_n\cos nx+b_n\sin nx\bigr),\\
   a_n&=\frac1\pi\int_{-\pi}^\pi f(t)\cos nt\,dt,\qquad b_n=\frac1\pi\int_{-\pi}^\pi f(t)\sin nt\,dt.
   \end{aligned}
   $$

:::

The two forms agree, because $a_n=\hat f(n)+\hat f(-n)$ and $b_n=i(\hat f(n)-\hat f(-n))$, and because $a_n\cos nx+b_n\sin nx=\hat f(n)e^{inx}+\hat f(-n)e^{-inx}$ for $n\ge1$. The Fourier series is said to converge at $x$ if the sequence of the numbers $S_Nf(x)$ converges.

:::{prf:proposition} Convolution of periodic functions
:label: prop-convolution-periodic-functions

Let $f,g\in L^1(\mathbb{T})$.

1. For almost every $x$ the function $t\mapsto f(x-t)\,g(t)$ is integrable over $[-\pi,\pi]$. The *convolution*
   $$
   (f*g)(x)=\frac1{2\pi}\int_{-\pi}^\pi f(x-t)\,g(t)\,dt
   $$
   belongs to $L^1(\mathbb{T})$, and $f*g=g*f$ and $\|f*g\|_1\le\|f\|_1\|g\|_1$.
1. We have $\widehat{f*g}(n)=\hat f(n)\,\hat g(n)$ for all $n$. If $p=\sum_{|n|\le N}c_ne_n$, then $f*p=\sum_{|n|\le N}c_n\hat f(n)e_n$.
1. If $1\le p<\infty$ and $f\in L^p(\mathbb{T})$, then the map $h\mapsto f_h$ from $\mathbb{R}$ to $L^p(\mathbb{T})$ is continuous.
1. If $g\in L^\infty(\mathbb{T})$, then the integral in (1) exists for every $x$, and $f*g$ is continuous with $\|f*g\|_\infty\le\|f\|_1\|g\|_\infty$.

:::

:::{prf:proof}
(1) We change $f$ and $g$ on null sets, so that they are Borel functions. Then $(x,t)\mapsto f(x-t)g(t)$ is a Borel function. By Tonelli's theorem ({prf:ref}`thm-tonelli`) the integral of its absolute value over $[-\pi,\pi]^2$ is
$$
\int_{-\pi}^\pi|g(t)|\int_{-\pi}^\pi|f(x-t)|\,dx\,dt=(2\pi)^2\,\|f\|_1\,\|g\|_1,
$$
because the inner integral does not depend on $t$ ({prf:ref}`prop-integrals-of-periodic-functions`). So (1) follows from Fubini's theorem ({prf:ref}`thm-fubini`), except for $f*g=g*f$, which follows by the substitution of $x-t$ for $t$ and the periodicity.

(2) By Fubini's theorem
$$
\widehat{f*g}(n)=\frac1{2\pi}\int_{-\pi}^\pi g(t)\,e^{-int}\,\frac1{2\pi}\int_{-\pi}^\pi f(x-t)\,e^{-in(x-t)}\,dx\,dt=\hat f(n)\,\hat g(n).
$$
For $p=e_n$ we have $(e_n*f)(x)=\frac1{2\pi}\int_{-\pi}^\pi e^{in(x-t)}f(t)\,dt=\hat f(n)e^{inx}$, and the general case follows by linearity.

(3) Let $F$ be the function that is equal to $f$ on $[-2\pi,2\pi]$ and $0$ elsewhere. For $|h|\le\pi$ the functions $f_h-f$ and $F_h-F$ agree on $[-\pi,\pi]$. So $(2\pi)^{1/p}\|f_h-f\|_p\le\|F_h-F\|_{L^p(\mathbb{R})}$, and this tends to $0$ as $h\to0$ by {prf:ref}`cor-continuity-of-translations`. Moreover $\|f_{h'}-f_h\|_p=\|f_{h'-h}-f\|_p$.

(4) The integral exists for every $x$, and its absolute value is at most $\|f\|_1\|g\|_\infty$. The difference of its values at $x+h$ and at $x$ is at most $\|f_h-f\|_1\|g\|_\infty$ in absolute value, so (3) for the exponent $1$ gives the continuity.
:::

:::{prf:proposition} Rules for Fourier coefficients
:label: prop-rules-for-fourier-coefficients

Let $f\in L^1(\mathbb{T})$ and $n\in\mathbb{Z}$.

1. The map $f\mapsto\hat f(n)$ is linear, and $|\hat f(n)|\le\|f\|_1$. If $p=\sum_{|k|\le N}c_ke_k$, then $\hat p(n)=c_n$ for $|n|\le N$ and $\hat p(n)=0$ for $|n|>N$.
1. For $h\in\mathbb{R}$ the function $f_h$ has the coefficients $e^{inh}\hat f(n)$. For $k\in\mathbb{Z}$ the function $e_kf$ has the coefficients $\hat f(n-k)$.
1. The function $\overline f$ has the coefficients $\overline{\hat f(-n)}$, and $x\mapsto f(-x)$ has the coefficients $\hat f(-n)$.
1. If $f$ is even, then $S_Nf(x)=\frac{a_0}2+\sum_{n=1}^Na_n\cos nx$ with $a_n=\frac2\pi\int_0^\pi f(t)\cos nt\,dt$. If $f$ is odd, then $S_Nf(x)=\sum_{n=1}^Nb_n\sin nx$ with $b_n=\frac2\pi\int_0^\pi f(t)\sin nt\,dt$.
1. If $f$ is absolutely continuous, then $\widehat{f'}(n)=in\,\hat f(n)$.

:::

:::{prf:proof}
(1) The first claim is clear. The second one follows from $\frac1{2\pi}\int_{-\pi}^\pi e^{i(k-n)t}\,dt=1$ for $k=n$ and $=0$ for $k\ne n$.

(2) and (3) follow from substitutions, from the periodicity, and from $\overline{e^{-int}}=e^{int}$.

(4) If $f$ is even, then $f(t)\sin nt$ is odd and $f(t)\cos nt$ is even. So $b_n=0$, and $a_n$ is twice $\frac1\pi$ times the integral over $[0,\pi]$. The other case is similar.

(5) The derivative $f'$ exists almost everywhere and is integrable ({prf:ref}`thm-fundamental-theorem-absolutely-continuous`). Integration by parts ({prf:ref}`cor-consequences-of-the-fundamental-theorem`(2)) gives
$$
2\pi\,\widehat{f'}(n)=f(\pi)e^{-in\pi}-f(-\pi)e^{in\pi}+in\int_{-\pi}^\pi f(t)\,e^{-int}\,dt=2\pi in\,\hat f(n),
$$
because $f(\pi)=f(-\pi)$ and $e^{-in\pi}=e^{in\pi}$.
:::

## Square integrable functions

:::{prf:proposition} Best approximation and Bessel's inequality
:label: prop-best-approximation-partial-sums

Let $f\in L^2(\mathbb{T})$, let $N\ge0$, and let $p=\sum_{|n|\le N}c_ne_n$ be a trigonometric polynomial. Then
$$
\|f-p\|_2^2=\|f\|_2^2-\sum_{|n|\le N}|\hat f(n)|^2+\sum_{|n|\le N}|c_n-\hat f(n)|^2.
$$
So $S_Nf$ is the only trigonometric polynomial of degree at most $N$ with the smallest distance from $f$ in $L^2(\mathbb{T})$, and $\sum_{n\in\mathbb{Z}}|\hat f(n)|^2\le\|f\|_2^2$.
:::

:::{prf:proof}
We have $\langle e_m,e_n\rangle=\hat e_m(n)$, which is $1$ for $m=n$ and $0$ for $m\ne n$ by {prf:ref}`prop-rules-for-fourier-coefficients`(1), and $\langle f,e_n\rangle=\hat f(n)$. Therefore
$$
\|f-p\|_2^2=\|f\|_2^2-2\operatorname{Re}\sum_{|n|\le N}\overline{c_n}\,\hat f(n)+\sum_{|n|\le N}|c_n|^2,
$$
and $|c_n|^2-2\operatorname{Re}\overline{c_n}\hat f(n)=|c_n-\hat f(n)|^2-|\hat f(n)|^2$. The left-hand side is smallest exactly for $c_n=\hat f(n)$. In this case it is at least $0$, and $N\to\infty$ gives the last inequality.
:::

:::{prf:theorem} Density of the trigonometric polynomials
:label: thm-density-trigonometric-polynomials

1. The trigonometric polynomials are dense in $C(\mathbb{T})$: every continuous periodic function is a uniform limit of trigonometric polynomials.
1. The trigonometric polynomials are dense in $L^p(\mathbb{T})$ for $1\le p<\infty$.

:::

:::{prf:proof}
(1) The map $x\mapsto e^{ix}$ induces a homeomorphism of $\mathbb{R}/2\pi\mathbb{Z}$ onto the circle $\{z\in\mathbb{C}:|z|=1\}$. So by {prf:ref}`prop-periodic-maps` every function in $C(\mathbb{T})$ is of the form $x\mapsto F(e^{ix})$ with a continuous function $F$ on the circle. The linear combinations of the functions $z^n$ with $n\in\mathbb{Z}$ are uniformly dense in the space of these functions $F$, by the Stone–Weierstrass theorem ({prf:ref}`ex-stone-weierstrass`(1)).

(2) Let $f\in L^p(\mathbb{T})$ and $\varepsilon>0$. By {prf:ref}`thm-density-continuous-functions`, applied to Lebesgue measure on $(-\pi,\pi)$, there is a continuous function $g$ with compact support in $(-\pi,\pi)$ and $\|f-g\|_p<\varepsilon$. Its periodic extension is continuous. By (1) there is a trigonometric polynomial $q$ with $\|g-q\|_\infty<\varepsilon$, and $\|f-q\|_p\le\|f-g\|_p+\|g-q\|_\infty<2\varepsilon$.
:::

{prf:ref}`thm-fejer-uniform-summability` gives explicit trigonometric polynomials with this property, the means of the partial sums, and {prf:ref}`thm-jackson-trigonometric` the order of the best approximation.

:::{prf:theorem} Parseval's identity and the Riesz–Fischer theorem
:label: thm-parseval-fourier-series

1. The functions $e_n$ with $n\in\mathbb{Z}$ are an orthonormal basis of $L^2(\mathbb{T})$. For $f\in L^2(\mathbb{T})$ we have $\|f-S_Nf\|_2\to0$ as $N\to\infty$.
1. (Parseval's identity) For $f,g\in L^2(\mathbb{T})$ the following series converge absolutely, and
   $$
   \frac1{2\pi}\int_{-\pi}^\pi f\,\overline g\,dx=\sum_{n\in\mathbb{Z}}\hat f(n)\,\overline{\hat g(n)},\qquad\frac1{2\pi}\int_{-\pi}^\pi|f|^2\,dx=\sum_{n\in\mathbb{Z}}|\hat f(n)|^2.
   $$
   In the real form, $\frac1\pi\int_{-\pi}^\pi|f|^2\,dx=\frac{|a_0|^2}2+\sum_{n=1}^\infty\bigl(|a_n|^2+|b_n|^2\bigr)$.
1. (Riesz–Fischer theorem) For every family $(c_n)_{n\in\mathbb{Z}}$ of complex numbers with $\sum_n|c_n|^2<\infty$ there is exactly one $f\in L^2(\mathbb{T})$ with $\hat f(n)=c_n$ for all $n$.

:::

:::{prf:proof}
The functions $e_n$ are orthonormal by {prf:ref}`prop-rules-for-fourier-coefficients`(1), and their closed linear span is $L^2(\mathbb{T})$ by {prf:ref}`thm-density-trigonometric-polynomials`(2). So they are an orthonormal basis, and $\langle f,e_n\rangle=\hat f(n)$. The partial sums $S_Nf$ converge to $f$: if $q$ is a trigonometric polynomial of degree at most $M$ with $\|f-q\|_2<\varepsilon$, then $\|f-S_Nf\|_2\le\|f-q\|_2<\varepsilon$ for $N\ge M$ by {prf:ref}`prop-best-approximation-partial-sums`. The items (2) and (3) are the corresponding statements on orthonormal bases ({prf:ref}`thm-orthonormal-basis-characterisation`). The real form follows from
$$
|a_n|^2+|b_n|^2=|\hat f(n)+\hat f(-n)|^2+|\hat f(n)-\hat f(-n)|^2=2|\hat f(n)|^2+2|\hat f(-n)|^2
$$
and $|a_0|^2=4|\hat f(0)|^2$.
:::

:::{prf:corollary} Sine and cosine series on an interval
:label: cor-sine-and-cosine-series

The functions $\sqrt{\frac2\pi}\sin nx$ with $n\ge1$ are an orthonormal basis of $L^2((0,\pi))$ for Lebesgue measure. The functions $\sqrt{\frac1\pi}$ and $\sqrt{\frac2\pi}\cos nx$ with $n\ge1$ are another one. So for $f\in L^2((0,\pi))$
$$
\begin{aligned}
f&=\sum_{n=1}^\infty b_n\sin nx=\frac{a_0}2+\sum_{n=1}^\infty a_n\cos nx,\\
b_n&=\frac2\pi\int_0^\pi f(t)\sin nt\,dt,\qquad a_n=\frac2\pi\int_0^\pi f(t)\cos nt\,dt,
\end{aligned}
$$
where both series converge in $L^2((0,\pi))$, and
$$
\frac2\pi\int_0^\pi|f|^2\,dx=\sum_{n=1}^\infty|b_n|^2=\frac{|a_0|^2}2+\sum_{n=1}^\infty|a_n|^2.
$$
:::

:::{prf:proof}
Let $f\in L^2((0,\pi))$. We extend $f$ to an odd function on $(-\pi,\pi)$ and then to a periodic function, which belongs to $L^2(\mathbb{T})$. By {prf:ref}`prop-rules-for-fourier-coefficients`(4) its partial sums are $\sum_{n=1}^Nb_n\sin nx$, and by {prf:ref}`thm-parseval-fourier-series` they converge to $f$ in $L^2((0,\pi))$. The even extension gives the second series. For $m,n\ge1$ we have
$$
\int_0^\pi\sin mx\,\sin nx\,dx=\frac12\int_{-\pi}^\pi\sin mx\,\sin nx\,dx,
$$
and by $\sin nx=\frac1{2i}(e_n-e_{-n})$ and the orthogonality of the functions $e_n$ this is $\frac\pi2$ for $m=n$ and $0$ otherwise. In the same way the cosine functions, with the constant function, are orthogonal, and their squares have the integrals $\frac\pi2$ and $\pi$. So both systems are orthonormal with a dense linear span, and the last formula is {prf:ref}`thm-orthonormal-basis-characterisation`(5).
:::

## Uniqueness, and coefficients at infinity

:::{prf:theorem} Uniqueness and summable coefficients
:label: thm-uniqueness-fourier-coefficients

1. If $f\in L^1(\mathbb{T})$ and $\hat f(n)=0$ for all $n$, then $f=0$ almost everywhere. So two functions in $L^1(\mathbb{T})$ with the same Fourier coefficients are equal almost everywhere.
1. Let $(c_n)_{n\in\mathbb{Z}}$ be complex numbers with $\sum_n|c_n|<\infty$. Then the series $g(x)=\sum_{n\in\mathbb{Z}}c_ne^{inx}$ converges uniformly, its sum $g$ is a continuous periodic function, and $\hat g(n)=c_n$ for all $n$.
1. If $f\in L^1(\mathbb{T})$ and $\sum_n|\hat f(n)|<\infty$, then $f$ is equal almost everywhere to the continuous function $\sum_{n\in\mathbb{Z}}\hat f(n)e^{inx}$. If $f$ is also continuous, then $S_Nf\to f$ uniformly.

:::

:::{prf:proof}
(1) By linearity $\int_{-\pi}^\pi fq\,dx=0$ for every trigonometric polynomial $q$, and by {prf:ref}`thm-density-trigonometric-polynomials`(1) also for every $q\in C(\mathbb{T})$. Let $-\pi<a<b<\pi$. There are functions $h_k\in C(\mathbb{T})$ with $0\le h_k\le1$ that converge on $(-\pi,\pi)$ to the indicator function of $(a,b)$: for large $k$ let $h_k$ be $1$ on $[a+\frac1k,b-\frac1k]$, let it be $0$ on $[-\pi,\pi]\setminus(a,b)$, and let it be linear in between. By dominated convergence ({prf:ref}`thm-dominated-convergence`) $\int_a^bf\,dx=0$. So all indefinite integrals of $f$ on $(-\pi,\pi)$ are constant, and $f=0$ almost everywhere by {prf:ref}`thm-derivatives-of-indefinite-integrals`. The second claim follows by linearity.

(2) The partial sums converge uniformly, because $\sum_{|n|>N}|c_ne^{inx}|\le\sum_{|n|>N}|c_n|$. So $g$ is continuous ({prf:ref}`thm-uniform-limits`). The $n$-th coefficient of $g$ is the limit of the $n$-th coefficients of the partial sums, by the bound in {prf:ref}`prop-rules-for-fourier-coefficients`(1).

(3) Let $g$ be the function of (2) for $c_n=\hat f(n)$. By (1) $f=g$ almost everywhere. If $f$ is continuous, then $f=g$ everywhere ({prf:ref}`prop-continuous-functions-lebesgue-spaces`(1)).
:::

:::{prf:theorem} Riemann–Lebesgue lemma
:label: thm-riemann-lebesgue-lemma

Let $J\subseteq\mathbb{R}$ be an interval.

1. For $f\in L^1(J)$ the integrals $\int_Jf(t)e^{i\lambda t}\,dt$, $\int_Jf(t)\cos\lambda t\,dt$, and $\int_Jf(t)\sin\lambda t\,dt$ tend to $0$ as the real number $\lambda$ tends to $\infty$ or to $-\infty$.
1. If $K\subseteq L^1(J)$ is compact, then the convergence in (1) is uniform for $f\in K$.
1. If $f\in L^1(\mathbb{T})$, then $\hat f(n)\to0$ as $|n|\to\infty$.

:::

:::{prf:proof}
(1) We extend $f$ by $0$ to $\mathbb{R}$. Up to a constant factor, $\int_Jf(t)e^{i\lambda t}\,dt$ is the value of the Fourier transform of this function at $-\lambda$. So it tends to $0$ by {prf:ref}`prop-fourier-rules`(1). The other two integrals are linear combinations of the values for $\lambda$ and $-\lambda$.

(2) Let $\varepsilon>0$. There are $f_1,\dots,f_m\in K$ such that every $f\in K$ has a distance less than $\varepsilon$ from one of them. The integrals for $f$ and $f_j$ differ by at most $\int_J|f-f_j|\,dt$. So for all large $|\lambda|$ the integrals of all $f\in K$ are less than $2\varepsilon$ in absolute value.

(3) This is (1) for $J=[-\pi,\pi]$ and $\lambda=-n$.
:::

:::{prf:proposition} Decay of the coefficients and smoothness
:label: prop-decay-of-fourier-coefficients

Let $f\in L^1(\mathbb{T})$ and $k\ge1$.

1. If $f$ has the variation $V<\infty$ on $[-\pi,\pi]$, then $|\hat f(n)|\le\frac V{2\pi|n|}$ for $n\ne0$.
1. Let $f$ be of class $C^{k-1}$, and let $f^{(k-1)}$ be absolutely continuous. Then $\widehat{f^{(k)}}(n)=(in)^k\hat f(n)$, and $|n|^k\hat f(n)\to0$ as $|n|\to\infty$. If $f^{(k)}\in L^2(\mathbb{T})$, then $\sum_nn^{2k}|\hat f(n)|^2=\|f^{(k)}\|_2^2$.
1. If $0<\alpha\le1$ and $|f(x)-f(y)|\le L|x-y|^\alpha$ for all $x,y\in\mathbb{R}$, then $|\hat f(n)|\le\frac L2\bigl(\frac\pi{|n|}\bigr)^\alpha$ for $n\ne0$.
1. If $\sum_n|n|^k|\hat f(n)|<\infty$, then $f$ is equal almost everywhere to a periodic function $g$ of class $C^k$, and $g^{(j)}(x)=\sum_{n\in\mathbb{Z}}(in)^j\hat f(n)e^{inx}$ for $0\le j\le k$, where the series converges uniformly.
1. The function $f$ is equal almost everywhere to an infinitely differentiable function if and only if for every $m\ge1$ the numbers $|n|^m\hat f(n)$ are bounded.

:::

:::{prf:proof}
(1) Let $F$ be equal to $f$ on $[-\pi,\pi]$, and let it be constant on $(-\infty,-\pi]$ and on $[\pi,\infty)$. Then $F$ has the variation $V$. Let $G$ arise in the same way from the function $e^{-int}$. It is continuous and of bounded variation, and its measure $\mu_G$ has the density $-ine^{-int}$ on $[-\pi,\pi]$ and is $0$ elsewhere. We have $F(\pi)G(\pi)=F(-\pi)G(-\pi)$. So integration by parts ({prf:ref}`thm-integration-by-parts-bounded-variation`(3)) on $(a,\pi]$ with $a<-\pi$ gives
$$
2\pi in\,\hat f(n)=-\int_{(a,\pi]}F\,d\mu_G=\int_{(a,\pi]}G\,d\mu_F.
$$
Since $|G|=1$, the absolute value is at most $|\mu_F|(\mathbb{R})\le V$ ({prf:ref}`thm-measure-of-a-function-of-bounded-variation`(3)).

(2) We apply {prf:ref}`prop-rules-for-fourier-coefficients`(5) to $f,f',\dots,f^{(k-1)}$ and get the formula for $\widehat{f^{(k)}}$. The limit is the Riemann–Lebesgue lemma for $f^{(k)}$, and the last claim is Parseval's identity ({prf:ref}`thm-parseval-fourier-series`(2)) for $f^{(k)}$.

(3) By {prf:ref}`prop-rules-for-fourier-coefficients`(2) the function $f_h$ with $h=\frac\pi n$ has the coefficient $e^{i\pi}\hat f(n)=-\hat f(n)$. So $2\hat f(n)$ is the $n$-th coefficient of $f-f_h$, and $2|\hat f(n)|\le\|f-f_h\|_1\le L|h|^\alpha$.

(4) By {prf:ref}`thm-uniqueness-fourier-coefficients`(3) the function $f$ is equal almost everywhere to $g(x)=\sum_n\hat f(n)e^{inx}$. We apply {prf:ref}`thm-integrals-with-parameter`(2) to the counting measure on $\mathbb{Z}$. It shows that a series of differentiable functions can be differentiated term by term if the derivatives of the terms are bounded by the members of a convergent series. So $g$ can be differentiated $k$ times term by term, and the sums are continuous by {prf:ref}`thm-uniqueness-fourier-coefficients`(2).

(5) If $f$ is infinitely differentiable, the numbers are bounded by (2). Conversely, if $|n|^{k+2}|\hat f(n)|\le C$ for all $n$, then $\sum_n|n|^k|\hat f(n)|\le2C\sum_{n\ge1}n^{-2}<\infty$, and (4) applies. The continuous function that is equal to $f$ almost everywhere is the same for all $k$.
:::

:::{prf:theorem} Absolutely convergent Fourier series
:label: thm-absolutely-convergent-fourier-series

Let $f$ be a continuous periodic function.

1. If $f$ is absolutely continuous with $f'\in L^2(\mathbb{T})$, then $\sum_n|\hat f(n)|<\infty$, and for $N\ge1$
   $$
   \|f-S_Nf\|_\infty\le\sum_{|n|>N}|\hat f(n)|\le\sqrt{\frac2N}\,\|f'\|_2.
   $$
1. (Bernstein's theorem) If there are numbers $\alpha>\frac12$ and $L$ with $|f(x)-f(y)|\le L|x-y|^\alpha$ for all $x,y\in\mathbb{R}$, then $\sum_n|\hat f(n)|<\infty$.

In both cases $S_Nf\to f$ uniformly.
:::

:::{prf:proof}
If $\sum_n|\hat f(n)|<\infty$, then $f(x)=\sum_n\hat f(n)e^{inx}$ for all $x$ by {prf:ref}`thm-uniqueness-fourier-coefficients`(3), and this gives the first inequality in (1) and the last claim.

(1) By {prf:ref}`prop-decay-of-fourier-coefficients`(2) we have $\sum_nn^2|\hat f(n)|^2=\|f'\|_2^2$. The Cauchy–Schwarz inequality gives
$$
\sum_{|n|>N}|\hat f(n)|\le\Bigl(\sum_{|n|>N}\frac1{n^2}\Bigr)^{1/2}\Bigl(\sum_{|n|>N}n^2|\hat f(n)|^2\Bigr)^{1/2},
$$
and $\sum_{n>N}\frac1{n^2}\le\sum_{n>N}\bigl(\frac1{n-1}-\frac1n\bigr)=\frac1N$.

(2) Let $h>0$. By {prf:ref}`prop-rules-for-fourier-coefficients`(2) the function $f_h-f_{-h}$ has the coefficients $2i\sin(nh)\hat f(n)$. It is bounded by $L(2h)^\alpha$. So Parseval's identity gives
$$
\sum_{n\in\mathbb{Z}}4\sin^2(nh)\,|\hat f(n)|^2\le L^2(2h)^{2\alpha}.
$$
Let $m\ge1$, let $B_m$ be the set of the integers $n$ with $2^{m-1}\le|n|<2^m$, and let $h=\frac\pi{2^{m+1}}$. For $n\in B_m$ the number $|n|h$ lies in $[\frac\pi4,\frac\pi2)$, so $\sin^2(nh)\ge\frac12$, and therefore $\sum_{n\in B_m}|\hat f(n)|^2\le\frac12L^2\pi^{2\alpha}2^{-2m\alpha}$. The set $B_m$ has $2^m$ elements. By the Cauchy–Schwarz inequality
$$
\sum_{n\in B_m}|\hat f(n)|\le2^{m/2}\,\frac{L\pi^\alpha}{\sqrt2}\,2^{-m\alpha}.
$$
The sum over $m$ is finite, because $\alpha>\frac12$.
:::

## Examples and Wirtinger's inequality

:::{prf:example} Sawtooth, square wave, and parabola
:label: ex-classical-fourier-series

1. Let $s(x)=\frac{\pi-x}2$ for $0<x<2\pi$ and $s(0)=0$. Then $S_Ns(x)=\sum_{n=1}^N\frac{\sin nx}n$.
1. Let $q(x)=1$ for $0<x<\pi$, $q(x)=-1$ for $-\pi<x<0$, and $q(0)=q(\pi)=0$. Then
   $$
   S_{2N}\,q(x)=\frac4\pi\sum_{k=0}^{N-1}\frac{\sin(2k+1)x}{2k+1}.
   $$
1. For $|x|\le\pi$
   $$
   (\pi-|x|)^2=\frac{\pi^2}3+4\sum_{n=1}^\infty\frac{\cos nx}{n^2},
   $$
   and the series converges uniformly. In particular
   $$
   \sum_{n=1}^\infty\frac1{n^2}=\frac{\pi^2}6,\qquad\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n^2}=\frac{\pi^2}{12},\qquad\sum_{n=1}^\infty\frac1{n^4}=\frac{\pi^4}{90}.
   $$

:::

:::{prf:proof}
(1) The function $s$ is odd, so $\hat s(0)=0$. For $n\ne0$ an integration by parts over $(0,2\pi)$ gives
$$
2\pi\,\hat s(n)=\Bigl[\frac{\pi-x}2\cdot\frac{e^{-inx}}{-in}\Bigr]_0^{2\pi}-\frac1{2in}\int_0^{2\pi}e^{-inx}\,dx=\frac\pi{2in}+\frac\pi{2in}=\frac\pi{in}.
$$
So $\hat s(n)=\frac1{2in}$, and $\hat s(n)e^{inx}+\hat s(-n)e^{-inx}=\frac{\sin nx}n$.

(2) The function $q$ is odd, and $b_n=\frac2\pi\int_0^\pi\sin nt\,dt=\frac{2(1-(-1)^n)}{\pi n}$. This is $\frac4{\pi n}$ for odd $n$ and $0$ for even $n$.

(3) The function $p(x)=(\pi-|x|)^2$ on $[-\pi,\pi]$ is even and continuous with $p(-\pi)=p(\pi)$. We have $a_0=\frac2\pi\int_0^\pi(\pi-t)^2\,dt=\frac{2\pi^2}3$, and for $n\ge1$ two integrations by parts give
$$
\begin{aligned}
a_n&=\frac2\pi\int_0^\pi(\pi-t)^2\cos nt\,dt=\frac4{\pi n}\int_0^\pi(\pi-t)\sin nt\,dt\\
&=\frac4{\pi n}\Bigl(\frac\pi n-\frac1n\int_0^\pi\cos nt\,dt\Bigr)=\frac4{n^2}.
\end{aligned}
$$
The coefficients are summable, so the series converges uniformly to $p$ by {prf:ref}`thm-uniqueness-fourier-coefficients`(3). For $x=0$ we get $\pi^2=\frac{\pi^2}3+4\sum\frac1{n^2}$, and for $x=\pi$ we get $0=\frac{\pi^2}3+4\sum\frac{(-1)^n}{n^2}$. Parseval's identity in the real form is
$$
\frac1\pi\int_{-\pi}^\pi(\pi-|x|)^4\,dx=\frac{2\pi^4}5=\frac12\Bigl(\frac{2\pi^2}3\Bigr)^2+16\sum_{n=1}^\infty\frac1{n^4},
$$
so $16\sum\frac1{n^4}=\frac{2\pi^4}5-\frac{2\pi^4}9=\frac{8\pi^4}{45}$.
:::

Another way to the value of $\sum n^{-2}$ is {prf:ref}`ex-zeta-at-two`. The convergence of the series in (1) and (2) at each point follows from {prf:ref}`thm-dirichlet-jordan`, and their behaviour near the jumps is described in {prf:ref}`thm-gibbs-phenomenon`.

:::{prf:theorem} Wirtinger's inequality
:label: thm-wirtinger-inequality

1. Let $f$ be an absolutely continuous periodic function with $f'\in L^2(\mathbb{T})$, and let $m=\frac1{2\pi}\int_{-\pi}^\pi f\,dx$. Then
   $$
   \int_{-\pi}^\pi|f(x)-m|^2\,dx\le\int_{-\pi}^\pi|f'(x)|^2\,dx,
   $$
   with equality if and only if $f(x)=m+ae^{ix}+be^{-ix}$ for some $a,b\in\mathbb{C}$.
1. Let $\ell>0$, and let $f\colon[0,\ell]\to\mathbb{C}$ be absolutely continuous with $f'\in L^2((0,\ell))$. Suppose that $f(0)=f(\ell)=0$, or that $\int_0^\ell f\,dx=0$. Then
   $$
   \int_0^\ell|f(x)|^2\,dx\le\Bigl(\frac\ell\pi\Bigr)^2\int_0^\ell|f'(x)|^2\,dx.
   $$
   If $f(0)=f(\ell)=0$, equality holds if and only if $f(x)=c\sin\frac{\pi x}\ell$ for some $c\in\mathbb{C}$. If $\int_0^\ell f\,dx=0$, it holds if and only if $f(x)=c\cos\frac{\pi x}\ell$ for some $c\in\mathbb{C}$.

:::

:::{prf:proof}
(1) We have $m=\hat f(0)$. By Parseval's identity and {prf:ref}`prop-decay-of-fourier-coefficients`(2)
$$
\frac1{2\pi}\int_{-\pi}^\pi\bigl(|f'|^2-|f-m|^2\bigr)\,dx=\sum_{n\ne0}(n^2-1)\,|\hat f(n)|^2\ge0.
$$
This is $0$ if and only if $\hat f(n)=0$ for $|n|\ge2$. By {prf:ref}`thm-uniqueness-fourier-coefficients` this means $f=\hat f(-1)e_{-1}+\hat f(0)+\hat f(1)e_1$.

(2) With $x=\frac{\ell y}\pi$ we may assume $\ell=\pi$. If $f(0)=f(\pi)=0$, let $F$ be the odd extension of $f$ to $[-\pi,\pi]$. It is absolutely continuous with $F(-\pi)=F(\pi)$ and mean $0$, and the integrals of $|F|^2$ and $|F'|^2$ over $[-\pi,\pi]$ are twice those of $|f|^2$ and $|f'|^2$ over $[0,\pi]$. So (1) gives the inequality, with equality if and only if $F(x)=ae^{ix}+be^{-ix}$. This function is odd if and only if $b=-a$, and then it is a multiple of $\sin x$. If $\int_0^\pi f\,dx=0$, let $F$ be the even extension of $f$. It is absolutely continuous with $F(-\pi)=F(\pi)$ and mean $0$, and (1) gives the inequality, with equality if and only if $F(x)=ae^{ix}+be^{-ix}$ with $a=b$.
:::

So $\bigl(\frac\pi\ell\bigr)^2$ is the least eigenvalue of $-\frac{d^2}{dx^2}$ on $(0,\ell)$ for the boundary values $0$, and the least positive one for the Neumann condition. The corresponding rates of decay for the heat equation are in {prf:ref}`thm-heat-equation-interval-reflection`.

% history

Trigonometric series came up in questions of physics, in the theory of oscillations and in that of
the conduction of heat. Fourier's book on heat, the *Théorie analytique de la chaleur*, was
published in 1822 (the text after Definition 8.9 of {cite}`Rudin1976`). Grafakos adds that Fourier
had announced his results in 1811, and that the systematic theory of these series began with
Dirichlet (Historical Notes to Chapter 3, pp. 239–240 of {cite}`Grafakos2014Classical`). Euler had
found the value $\frac{\pi^2}6$ of the sum $\sum n^{-2}$ by other means before the work of Fourier
(p. 74 of {cite}`Knapp2016c`). A paper of Weierstrass from 1885 has the theorem that continuous
periodic functions are approximated uniformly by finite Fourier series (Theorem (D), p. 801 of
{cite}`Weierstrass1885`).

By the same notes of Grafakos, Riemann proved in his memoir on trigonometric series that the
coefficients tend to $0$, and Lebesgue extended this to the functions that are integrable in his
sense. The theory was then rebuilt on Lebesgue's integral, mainly by de la Vallée-Poussin and
Fatou. In his article of 1906 Fatou deduced Parseval's formula for all functions with an
integrable square from the limits of the Poisson integral at the points of the circle
{cite:p}`Fatou1906`. Knapp calls the theorem of Riesz and Fischer an early triumph of this
integral: with Riemann's integral it is difficult to say which square summable families are the
coefficients of a function (p. 78 of {cite}`Knapp2016c`). The theorem was published by Riesz and by
Fischer in 1907 {cite:p}`Riesz1907Orthogonal,Fischer1907`. Detailed accounts of the theory for
integrable functions, with most of the results on this page, are Section 282 of Fremlin's treatise
{cite:p}`Fremlin2003` and Section 7 of Chapter VI of Knapp's book.

Grafakos attributes the theorem on absolutely convergent series of Hölder continuous functions to
Bernstein. He proves it, for functions of several variables too, by the mean squares of
differences of translates and by blocks of frequencies between two powers of $2$ (Theorem 3.3.16,
pp. 201–202 of {cite}`Grafakos2014Classical`). The proof given here has the same plan. He also
proves the inequality between the mean squares of a function and of its derivative, by Parseval's
identity and with the case of equality, and he derives the isoperimetric inequality for plane
curves from it (Section 4.4.1, pp. 293–294 of {cite}`Grafakos2014Classical`). Brezis uses the name
Poincaré–Wirtinger inequality, and he asks for the best constant on an interval in a problem
(Problem 47, pp. 511–513 of {cite}`Brezis2011`). The sine functions on the interval $(0,\pi)$
occur in Han's book as the eigenfunctions of the second derivative for the boundary values $0$, in
the solution of the heat equation by separation of variables (pp. 75–76 of {cite}`Han2011`).

% formalisation-note

Fourier series are in Mathlib in `Mathlib/Analysis/Fourier/AddCircle.lean` (by Heather Macbeth and David Loeffler), for functions on a circle of arbitrary length. The file has the Fourier coefficients, the density theorem, the orthonormal basis, and the convergence of series with summable coefficients. The Riemann–Lebesgue lemma is in `Mathlib/Analysis/Fourier/RiemannLebesgueLemma.lean`, the series of the parabola in `Mathlib/NumberTheory/ZetaValues.lean` (both by David Loeffler), and the convolution in `Mathlib/Analysis/Convolution.lean` (by Floris van Doorn). Tau Ceti (by the Tau Ceti contributors) adds rules for the coefficients, the uniqueness theorem for integrable functions, estimates of the decay, and Wirtinger's inequality with the case of equality, in the folder `TauCeti/Analysis/Fourier`. The bases of sine and cosine functions are in `TauCeti/Analysis/PDE/Spectrum/Interval/SineBasis.lean` and `TauCeti/Analysis/SpecialFunctions/Trigonometric/Chebyshev/Cosine`. The coefficients of a convolution, the estimates for functions of bounded variation and for Hölder continuous functions, and Bernstein's theorem were not found in Mathlib or Tau Ceti at the commits linked here.
