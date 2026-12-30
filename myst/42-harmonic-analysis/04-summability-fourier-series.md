(sec-summability-fourier-series)=
# Summability of Fourier series

The means of the partial sums of a Fourier series behave much better than the partial sums themselves. For a continuous periodic function they converge uniformly to the function, and for an integrable function they converge in the mean and almost everywhere. The reason is that they are the convolutions with a positive kernel, the Fejér kernel. The same is true if the terms with the frequency $\pm n$ are multiplied by $r^n$ and $r<1$ tends to $1$. These sums are the values of the Poisson integral of the function on circles in the unit disc, so they solve the Dirichlet problem for the disc. A Tauberian theorem leads back from the means to the partial sums, if the coefficients are at most of the order $\frac1n$.

This page contains:

* Cesàro and Abel means of series ({prf:ref}`def-cesaro-abel-means`), their regularity with Abel's theorem ({prf:ref}`thm-cesaro-abel-regularity`), and examples of divergent series that have a sum in this sense ({prf:ref}`ex-summable-divergent-series`);
* the Hardy–Landau Tauberian theorem for Cesàro means ({prf:ref}`thm-hardy-landau-tauberian`);
* the Fejér kernel ({prf:ref}`def-fejer-kernel` and {prf:ref}`prop-fejer-kernel`), and Fejér's theorem on uniform convergence, convergence in $L^p$, and the values at jumps ({prf:ref}`thm-fejer-uniform-summability`);
* convergence of the Fourier series itself for coefficients of the order $\frac1n$ ({prf:ref}`cor-coefficients-of-order-one-over-n`);
* convergence of the means almost everywhere ({prf:ref}`thm-fejer-means-almost-everywhere`);
* the Poisson kernel as a Fourier series ({prf:ref}`prop-poisson-kernel-fourier-series`), and the Abel means as solutions of the Dirichlet problem for the disc, with radial limits almost everywhere ({prf:ref}`thm-abel-means-fourier-series`).

**Conventions.** The conventions of [](#sec-fourier-series) are in force: functions are complex-valued, periodic means that $2\pi$ is a period, $\|f\|_p$ is formed with the measure $\frac{dx}{2\pi}$ on $(-\pi,\pi]$, and $S_Nf$ is the partial sum $\sum_{|n|\le N}\hat f(n)e^{inx}$. For the values of $f\in L^1(\mathbb{T})$ at a point the convention of [](#sec-pointwise-convergence-fourier-series) is in force, and $D_N$ is the Dirichlet kernel ({prf:ref}`def-dirichlet-kernel`). A complex-valued function is called harmonic if its real part and its imaginary part are harmonic ({prf:ref}`def-harmonic-function`).

## Cesàro and Abel means

:::{prf:definition} Cesàro and Abel means
:label: def-cesaro-abel-means

Let $\sum_{n\ge0}a_n$ be a series of complex numbers, and let $s_n=a_0+\dots+a_n$.

1. The *Cesàro means* of the series are the numbers
   $$
   \sigma_n=\frac{s_0+s_1+\dots+s_n}{n+1}=\sum_{k=0}^n\Bigl(1-\frac k{n+1}\Bigr)a_k\qquad(n\ge0).
   $$
   The series is called *Cesàro summable* to $s$ if $\sigma_n\to s$.
1. The series is called *Abel summable* to $s$ if $\sum_na_nr^n$ converges for $0\le r<1$ and $\sum_{n=0}^\infty a_nr^n\to s$ as $r\to1$. These sums are called the *Abel means* of the series.

:::

:::{prf:theorem} Regularity, with Abel's theorem
:label: thm-cesaro-abel-regularity

Let $\sum_{n\ge0}a_n$ be a series of complex numbers with the partial sums $s_n$ and the Cesàro means $\sigma_n$.

1. If $s_n\to s$, then $\sigma_n\to s$.
1. If $\sigma_n\to s$, then the series is Abel summable to $s$. For $0\le r<1$ we have
   $$
   \sum_{n=0}^\infty a_nr^n=(1-r)^2\sum_{n=0}^\infty(n+1)\,\sigma_n\,r^n\qquad\text{and}\qquad(1-r)^2\sum_{n=0}^\infty(n+1)\,r^n=1.
   $$
1. (Abel's theorem) If $\sum_{n\ge0}a_n$ converges to $s$, then $\sum_{n=0}^\infty a_nr^n\to s$ as $r\to1$, $r<1$.

The statements hold uniformly: if the $a_n$ are bounded functions on a set $X$ and $s_n\to s$ or $\sigma_n\to s$ uniformly on $X$, then the convergence in (1), or in (2), is uniform on $X$.
:::

:::{prf:proof}
We prove the uniform statements. The case of a set $X$ with one element gives the others.

(1) Let $\varepsilon>0$, and let $\sup_X|s_k-s|\le\varepsilon$ for $k\ge m$. The functions $s_k-s$ are bounded, because $s$ is a uniform limit of bounded functions. For $n\ge m$ we have $\sup_X|\sigma_n-s|\le\frac1{n+1}\sum_{k<m}\sup_X|s_k-s|+\varepsilon$, and the first term tends to $0$.

(2) We have $s_n=(n+1)\sigma_n-n\sigma_{n-1}$ and $a_n=s_n-s_{n-1}$ for $n\ge1$. The functions $\sigma_n$ are uniformly bounded, so $\sup_X|s_n|$ and $\sup_X|a_n|$ are at most $C(n+1)$ for some number $C$. So for $0\le r<1$ all power series in question converge absolutely, and
$$
\sum_{n=0}^\infty a_nr^n=(1-r)\sum_{n=0}^\infty s_nr^n=(1-r)^2\sum_{n=0}^\infty(n+1)\,\sigma_n\,r^n.
$$
For $a_0=1$ and $a_n=0$ for $n\ge1$ this is the second formula. Therefore
$$
\Bigl|\sum_{n=0}^\infty a_nr^n-s\Bigr|\le(1-r)^2\sum_{n=0}^\infty(n+1)\,|\sigma_n-s|\,r^n.
$$
Let $\sup_X|\sigma_n-s|\le\varepsilon$ for $n\ge m$. The terms with $n\ge m$ contribute at most $\varepsilon$, and the finitely many others tend to $0$ uniformly as $r\to1$.

(3) This follows from (1) and (2).
:::

:::{prf:example} Divergent series with a sum
:label: ex-summable-divergent-series

1. The series $1-1+1-1+\cdots$ is Cesàro summable to $\frac12$. The series $1-2+3-4+\cdots$ is Abel summable to $\frac14$, but it is not Cesàro summable.
1. For $x\notin2\pi\mathbb{Z}$ the series $\frac12+\sum_{n\ge1}\cos nx$ is Cesàro summable to $0$, and $\sum_{n\ge1}\sin nx$ is Cesàro summable to $\frac12\cot\frac x2$.

:::

:::{prf:proof}
(1) The partial sums of the first series are $1,0,1,0,\dots$. For the second series $\sum_n(-1)^n(n+1)r^n=(1+r)^{-2}\to\frac14$ as $r\to1$. If a series is Cesàro summable, then $\frac{s_n}{n+1}=\sigma_n-\frac n{n+1}\sigma_{n-1}\to0$. But the partial sums of the second series are $1,-1,2,-2,\dots$.

(2) By {prf:ref}`prop-dirichlet-kernel`(1) the partial sums of the first series are $\frac{D_n(x)}2=\frac{\sin((n+\frac12)x)}{2\sin(x/2)}$. In the same way those of the second one are
$$
\sum_{k=1}^n\sin kx=\frac{\cos\frac x2-\cos\bigl((n+\frac12)x\bigr)}{2\sin\frac x2}.
$$
The sum $\sum_{k=0}^ne^{i(k+\frac12)x}$ is the partial sum of a geometric series with the ratio $e^{ix}\ne1$, so it is bounded in $n$. So the means of the numbers $\sin((n+\frac12)x)$ and $\cos((n+\frac12)x)$ tend to $0$.
:::

:::{prf:theorem} Hardy–Landau Tauberian theorem
:label: thm-hardy-landau-tauberian

1. Let the series $\sum_{n\ge0}a_n$ of complex numbers be Cesàro summable to $s$, and let $|na_n|\le M$ for all $n$. Then $\sum_na_n$ converges to $s$. If the $a_n$ are functions on a set $X$ with $|na_n|\le M$ on $X$ for all $n$, and if $\sigma_n\to s$ uniformly on $X$, then $\sum_na_n$ converges uniformly to $s$.
1. If the series $\sum_{n\ge0}a_n$ of real numbers is Cesàro summable to $s$, and if $na_n\ge-M$ for all $n$, then $\sum_na_n$ converges to $s$.

:::

:::{prf:proof}
For $0\le n<m$ we have $(m+1)\sigma_m-(n+1)\sigma_n=s_{n+1}+\dots+s_m$, and therefore

$$
\frac1{m-n}\sum_{k=n+1}^ms_k=\sigma_m+\frac{n+1}{m-n}\,(\sigma_m-\sigma_n).
$$ (eq-tauberian-block)

Let $0<\varepsilon<\frac12$, and for $n\ge\frac1\varepsilon$ let $l=l(n)$ be the largest integer with $l\le\varepsilon(n+1)$. Then $l\ge\frac\varepsilon2(n+1)$.

(1) Let $m=n+l$. For $n<k\le m$ we have $|s_k-s_n|\le\sum_{j=n+1}^k|a_j|\le\frac{Ml}{n+1}\le M\varepsilon$. So by {eq}`eq-tauberian-block`
$$
|s_n-s|\le M\varepsilon+|\sigma_m-s|+\frac2\varepsilon\,|\sigma_m-\sigma_n|.
$$
The last two terms tend to $0$ as $n\to\infty$, and uniformly on $X$ in the second case. Since $\varepsilon$ is arbitrary, (1) follows.

(2) For $n<k\le n+l$ we have $s_k-s_n\ge-\frac{Ml}{n+1}\ge-M\varepsilon$, where we may assume $M\ge0$. So the mean of these numbers $s_k$ is at least $s_n-M\varepsilon$. By {eq}`eq-tauberian-block` it tends to $s$, and $\limsup s_n\le s+M\varepsilon$. For $n-l<k\le n$ we have $s_n-s_k\ge-\frac{Ml}{n-l+1}\ge-\frac{M\varepsilon}{1-\varepsilon}$. The mean of these numbers $s_k$ tends to $s$ by {eq}`eq-tauberian-block`, applied to $n-l$ and $n$, so $\liminf s_n\ge s-\frac{M\varepsilon}{1-\varepsilon}$.
:::

## Fejér means

:::{prf:definition} Fejér kernel and Fejér means
:label: def-fejer-kernel

For $N\ge0$ the *Fejér kernel* is the trigonometric polynomial
$$
K_N(t)=\frac1{N+1}\sum_{n=0}^ND_n(t)=\sum_{|n|\le N}\Bigl(1-\frac{|n|}{N+1}\Bigr)e^{int}.
$$
For $f\in L^1(\mathbb{T})$ the trigonometric polynomials
$$
\sigma_Nf=\frac1{N+1}\sum_{n=0}^NS_nf
$$
are called the *Fejér means* of $f$.
:::

So $\sigma_Nf(x)$ is a Cesàro mean of the series with the partial sums $S_Nf(x)$, whose terms are

$$
a_0(x)=\hat f(0),\qquad a_n(x)=\hat f(n)e^{inx}+\hat f(-n)e^{-inx}\qquad(n\ge1).
$$ (eq-terms-of-fourier-series)

:::{prf:proposition} Properties of the Fejér kernel
:label: prop-fejer-kernel

Let $N\ge0$.

1. We have $K_N(t)=\dfrac1{N+1}\left(\dfrac{\sin\frac{(N+1)t}2}{\sin\frac t2}\right)^2$ for $t\notin2\pi\mathbb{Z}$, and $K_N(t)=N+1$ for $t\in2\pi\mathbb{Z}$.
1. The function $K_N$ is even and nonnegative with $\frac1{2\pi}\int_{-\pi}^\pi K_N(t)\,dt=1$, and
   $$
   K_N(t)\le\min\Bigl(N+1,\ \frac{\pi^2}{(N+1)\,t^2}\Bigr)\qquad(0<|t|\le\pi).
   $$
1. For $f\in L^1(\mathbb{T})$, $x\in\mathbb{R}$, and $c\in\mathbb{C}$ we have $\sigma_Nf=f*K_N$ and
   $$
   \sigma_Nf(x)-c=\frac1{2\pi}\int_0^\pi\bigl(f(x+t)+f(x-t)-2c\bigr)\,K_N(t)\,dt.
   $$

:::

:::{prf:proof}
(1) By {prf:ref}`prop-dirichlet-kernel`(1)
$$
\begin{aligned}
(N+1)\,K_N(t)\,\sin^2\tfrac t2&=\sum_{n=0}^N\sin\bigl((n+\tfrac12)t\bigr)\sin\tfrac t2\\
&=\frac12\sum_{n=0}^N\bigl(\cos nt-\cos(n+1)t\bigr)=\frac{1-\cos(N+1)t}2.
\end{aligned}
$$
The right-hand side is $\sin^2\frac{(N+1)t}2$. The value at $0$ is $\frac1{N+1}\sum_{n=0}^N(2n+1)=N+1$.

(2) The integral is that of the term with $n=0$ in the definition. The coefficients of $K_N$ are nonnegative, so $K_N(t)\le K_N(0)=N+1$. The second bound follows from (1) and $\sin\frac{|t|}2\ge\frac{|t|}\pi$.

(3) This follows from the formulas for $S_nf$ in {prf:ref}`prop-dirichlet-kernel`(1) by taking means.
:::

:::{prf:theorem} Fejér's theorem
:label: thm-fejer-uniform-summability

1. If $f\in C(\mathbb{T})$, then $\sigma_Nf\to f$ uniformly. If $f$ is also real-valued with $m\le f\le M$, then $m\le\sigma_Nf\le M$ for all $N$.
1. If $1\le p<\infty$ and $f\in L^p(\mathbb{T})$, then $\|\sigma_Nf\|_p\le\|f\|_p$ and $\|\sigma_Nf-f\|_p\to0$.
1. Let $f\in L^1(\mathbb{T})$, and suppose that the limits $f(x+)$ and $f(x-)$ exist. Then $\sigma_Nf(x)\to\frac12\bigl(f(x+)+f(x-)\bigr)$. So if the Fourier series of $f$ converges at $x$, its sum is this number.

:::

:::{prf:proof}
Let $\nu_N$ be the probability measure $\frac1{2\pi}K_N(t)\,dt$ on $[-\pi,\pi]$. For $0<\delta\le\pi$ we have
$$
\nu_N(\{t:|t|\ge\delta\})\le\frac{\pi^2}{(N+1)\,\delta^2}
$$
by {prf:ref}`prop-fejer-kernel`(2). So if $G\colon[-\pi,\pi]\to[0,\infty)$ is a bounded measurable function with $G(t)\to0$ as $t\to0$, then $\int G\,d\nu_N\to0$.

(1) Since $\sigma_Nf(x)-f(x)=\int(f(x-t)-f(x))\,d\nu_N(t)$, we have $\|\sigma_Nf-f\|_\infty\le\int\|f_{-t}-f\|_\infty\,d\nu_N(t)$. The function $f$ is uniformly continuous, so $\|f_{-t}-f\|_\infty\to0$ as $t\to0$. The bounds hold because $\sigma_Nf(x)=\int f(x-t)\,d\nu_N(t)$ is a mean value of $f$.

(2) By Hölder's inequality ({prf:ref}`thm-hoelder-inequality-integrals`) for the probability measure $\nu_N$ we have $|\sigma_Nf(x)-f(x)|^p\le\int|f(x-t)-f(x)|^p\,d\nu_N(t)$. We integrate over $x$ and use Tonelli's theorem ({prf:ref}`thm-tonelli`). This gives
$$
\|\sigma_Nf-f\|_p^p\le\int\|f_{-t}-f\|_p^p\,d\nu_N(t),
$$
and $\|f_{-t}-f\|_p\to0$ as $t\to0$ by {prf:ref}`prop-convolution-periodic-functions`(3). In the same way $\|\sigma_Nf\|_p^p\le\int\|f_{-t}\|_p^p\,d\nu_N(t)=\|f\|_p^p$.

(3) Let $c=\frac12(f(x+)+f(x-))$ and $\varphi(t)=|f(x+t)+f(x-t)-2c|$. Let $\varepsilon>0$, and let $\delta\in(0,\pi]$ be such that $\varphi(t)\le\varepsilon$ for $0<t<\delta$. By {prf:ref}`prop-fejer-kernel`
$$
|\sigma_Nf(x)-c|\le\frac1{2\pi}\int_0^\pi\varphi(t)\,K_N(t)\,dt\le\varepsilon+\frac1{2\pi}\cdot\frac{\pi^2}{(N+1)\,\delta^2}\int_0^\pi\varphi(t)\,dt,
$$
and the last term tends to $0$. If $S_Nf(x)$ converges, then $\sigma_Nf(x)$ has the same limit by {prf:ref}`thm-cesaro-abel-regularity`(1).
:::

The bounds in (1) and the positivity of the kernel show that the Fejér means of a function with a jump do not overshoot it, in contrast to the partial sums ({prf:ref}`thm-gibbs-phenomenon`). The theorem gives a second proof of the density of the trigonometric polynomials ({prf:ref}`thm-density-trigonometric-polynomials`), with explicit approximations.

:::{prf:corollary} Coefficients of the order $\frac1n$
:label: cor-coefficients-of-order-one-over-n

Let $f\in L^1(\mathbb{T})$, and let the numbers $n\hat f(n)$ with $n\in\mathbb{Z}$ be bounded. If the limits $f(x+)$ and $f(x-)$ exist, then $S_Nf(x)\to\frac12\bigl(f(x+)+f(x-)\bigr)$. If $f$ is continuous, then $S_Nf\to f$ uniformly.
:::

:::{prf:proof}
The terms {eq}`eq-terms-of-fourier-series` satisfy $|na_n(x)|\le2\sup_k|k\hat f(k)|$ for all $x$. The Cesàro means converge by {prf:ref}`thm-fejer-uniform-summability`, at the point $x$ in the first case and uniformly in the second. So the claim follows from {prf:ref}`thm-hardy-landau-tauberian`(1).
:::

By {prf:ref}`prop-decay-of-fourier-coefficients`(1) the corollary applies to all functions of bounded variation on $[-\pi,\pi]$. This is a second proof of the main case of the Dirichlet–Jordan theorem ({prf:ref}`thm-dirichlet-jordan`).

:::{prf:theorem} Convergence of the Fejér means almost everywhere
:label: thm-fejer-means-almost-everywhere

Let $f\in L^1(\mathbb{T})$.

1. If $x\in\mathbb{R}$ and $c\in\mathbb{C}$ satisfy $\displaystyle\lim_{h\to0+}\frac1h\int_0^h|f(x+t)+f(x-t)-2c|\,dt=0$, then $\sigma_Nf(x)\to c$.
1. We have $\sigma_Nf(x)\to f(x)$ for almost every $x$. So if the Fourier series of $f$ converges almost everywhere on a measurable set $E$, its sum is equal to $f$ almost everywhere on $E$.

:::

:::{prf:proof}
(1) Let $\varphi(t)=|f(x+t)+f(x-t)-2c|$ and $\Phi(h)=\int_0^h\varphi(t)\,dt$. Let $\varepsilon>0$, and let $\delta\in(0,\pi]$ be such that $\Phi(h)\le\varepsilon h$ for $0<h\le\delta$. Let $M=N+1>\frac1\delta$. By {prf:ref}`prop-fejer-kernel` the number $2\pi|\sigma_Nf(x)-c|$ is at most
$$
M\int_0^{1/M}\varphi(t)\,dt+\frac{\pi^2}M\int_{1/M}^\delta\frac{\varphi(t)}{t^2}\,dt+\frac{\pi^2}{M\delta^2}\int_\delta^\pi\varphi(t)\,dt.
$$
The first term is at most $\varepsilon$. We integrate by parts in the second one ({prf:ref}`cor-consequences-of-the-fundamental-theorem`(2)):
$$
\frac{\pi^2}M\int_{1/M}^\delta\frac{\varphi(t)}{t^2}\,dt\le\frac{\pi^2}M\Bigl(\frac{\Phi(\delta)}{\delta^2}+2\int_{1/M}^\delta\frac{\Phi(t)}{t^3}\,dt\Bigr)\le\frac{\pi^2}M\Bigl(\frac\varepsilon\delta+2\varepsilon M\Bigr)\le3\pi^2\varepsilon.
$$
The third term tends to $0$ as $N\to\infty$.

(2) By Lebesgue's differentiation theorem ({prf:ref}`cor-differentiation-along-balls`(2)) almost every $x$ satisfies $\frac1{2h}\int_{x-h}^{x+h}|f(y)-f(x)|\,dy\to0$ as $h\to0$. For such $x$ the condition in (1) holds with $c=f(x)$. The last claim follows from {prf:ref}`thm-cesaro-abel-regularity`(1).
:::

## Abel means and the Poisson integral

:::{prf:proposition} Poisson kernel of the disc
:label: prop-poisson-kernel-fourier-series

For $0\le r<1$ let $P_r(t)=\sum_{n\in\mathbb{Z}}r^{|n|}e^{int}$.

1. We have $P_r(t)=\dfrac{1-r^2}{1-2r\cos t+r^2}>0$ and $\frac1{2\pi}\int_{-\pi}^\pi P_r(t)\,dt=1$.
1. For $f\in L^1(\mathbb{T})$ and $x\in\mathbb{R}$ we have
   $$
   (f*P_r)(x)=\sum_{n\in\mathbb{Z}}r^{|n|}\,\hat f(n)\,e^{inx},
   $$
   and the series converges absolutely and uniformly in $x$. These sums are the Abel means of the series with the terms {eq}`eq-terms-of-fourier-series`.

:::

:::{prf:proof}
(1) The series converges absolutely, and with $z=re^{it}$ we get
$$
P_r(t)=\operatorname{Re}\Bigl(1+2\sum_{n=1}^\infty z^n\Bigr)=\operatorname{Re}\frac{1+z}{1-z}=\frac{1-|z|^2}{|1-z|^2}=\frac{1-r^2}{1-2r\cos t+r^2}.
$$
The mean value is the coefficient for $n=0$ ({prf:ref}`thm-uniqueness-fourier-coefficients`(2)).

(2) The trigonometric polynomials $\sum_{|n|\le N}r^{|n|}e_n$ converge uniformly to $P_r$. So their convolutions with $f$, which are given by {prf:ref}`prop-convolution-periodic-functions`(2), converge uniformly to $f*P_r$. The series converges absolutely, because the coefficients $\hat f(n)$ are bounded.
:::

:::{prf:theorem} Abel means, the Dirichlet problem, and radial limits
:label: thm-abel-means-fourier-series

Let $f\in L^1(\mathbb{T})$. For $0\le r<1$ and $x\in\mathbb{R}$ let
$$
u(re^{ix})=\sum_{n\in\mathbb{Z}}r^{|n|}\,\hat f(n)\,e^{inx}=\frac1{2\pi}\int_{-\pi}^\pi\frac{1-r^2}{1-2r\cos(x-t)+r^2}\,f(t)\,dt.
$$

1. The function $u$ is harmonic in the unit disc $\{z\in\mathbb{C}:|z|<1\}$.
1. If $f$ is continuous, then $u(re^{ix})\to f(x)$ uniformly in $x$ as $r\to1$. The function that is equal to $u$ in the disc and to $f(x)$ at the points $e^{ix}$ is continuous on the closed disc. It is the only continuous function there that is harmonic in the open disc and has these boundary values.
1. If $1\le p<\infty$ and $f\in L^p(\mathbb{T})$, then the functions $x\mapsto u(re^{ix})$ converge to $f$ in $L^p(\mathbb{T})$ as $r\to1$.
1. (Radial limits) For almost every $x$ we have $u(re^{ix})\to f(x)$ as $r\to1$. If the limits $f(x+)$ and $f(x-)$ exist, then $u(re^{ix})\to\frac12\bigl(f(x+)+f(x-)\bigr)$.

:::

:::{prf:proof}
The two formulas for $u$ agree by {prf:ref}`prop-poisson-kernel-fourier-series`.

(1) For $n\ge0$ the functions $z^n$ and $\overline z^n$ have harmonic real and imaginary parts ({prf:ref}`prop-harmonic-real-part`). The series $\sum_{n\ge0}\hat f(n)z^n+\sum_{n\ge1}\hat f(-n)\overline z^n$ converges uniformly to $u$ on every disc with the centre $0$ and a radius less than $1$. So $u$ is harmonic by {prf:ref}`thm-harmonic-limits`.

(2) By {prf:ref}`thm-fejer-uniform-summability`(1) the Cesàro means of the series with the terms {eq}`eq-terms-of-fourier-series` converge uniformly to $f$, and by the uniform version of {prf:ref}`thm-cesaro-abel-regularity`(2) the Abel means do so too. If $z=re^{ix}$ tends to $e^{iy}$, then $r\to1$, and $x$ can be chosen such that $x\to y$, so $|u(z)-f(y)|\le|u(re^{ix})-f(x)|+|f(x)-f(y)|\to0$. The uniqueness is part of {prf:ref}`thm-poisson-integral`(3), applied to the real and the imaginary parts, and the integral is the Poisson integral of {prf:ref}`ex-poisson-disc`.

(3) By {prf:ref}`thm-cesaro-abel-regularity`(2), applied at every $x$ at which $\sigma_Nf(x)$ converges, and by its second formula,
$$
u(re^{ix})-f(x)=(1-r)^2\sum_{n=0}^\infty(n+1)\,r^n\,\bigl(\sigma_nf(x)-f(x)\bigr)
$$
for almost every $x$. The series converges absolutely in $L^p(\mathbb{T})$, because $\|\sigma_nf-f\|_p\le2\|f\|_p$. So the norm of the left-hand side is at most $(1-r)^2\sum_n(n+1)r^n\|\sigma_nf-f\|_p$. Since $\|\sigma_nf-f\|_p\to0$ by {prf:ref}`thm-fejer-uniform-summability`(2), this bound tends to $0$ as $r\to1$, as in the proof of {prf:ref}`thm-cesaro-abel-regularity`(2).

(4) By {prf:ref}`thm-fejer-means-almost-everywhere`(2) and {prf:ref}`thm-fejer-uniform-summability`(3) the Cesàro means converge to the numbers in question. So the Abel means do so by {prf:ref}`thm-cesaro-abel-regularity`(2).
:::

% history

Hardy's book on divergent series is the source of the results on numerical series, and it tells
their history. Frobenius used the means of the partial sums in 1880 and Hölder in 1882, but only
implicitly. According to Hardy, it was Cesàro who stated them formally as a definition of the sum
of a series in 1890, in a paper that was mainly concerned with the multiplication of series
(Section 1.3, p. 8, and the notes on Chapter V, p. 118 of {cite}`Hardy1949`). The method of the
Abel means has its name from the theorem of Abel on the continuity of power series (Section 1.3,
p. 8 of {cite}`Hardy1949`), and Tauber proved the converse for series with $na_n\to0$ (Theorem 85,
p. 149 of {cite}`Hardy1949`). Hardy proved the Tauberian theorem for Cesàro means under the
condition that the numbers $na_n$ are bounded in 1910, and Landau proved the version with a bound
on one side (Notes on Chapter VI, p. 145 of {cite}`Hardy1949`). Hardy's book also has the deeper
theorem for Abel means under the same condition (Theorem 90, p. 154 of {cite}`Hardy1949`).

The means of the partial sums of a Fourier series are named after Fejér. Fatou refers to a note of
Fejér from December 1900 and to a longer article (p. 338 of {cite}`Fatou1906`). The convergence
almost everywhere for integrable functions is due to Lebesgue, by the notes of Grafakos
(Historical Notes to Chapter 3, p. 239 of {cite}`Grafakos2014Classical`). Proofs are in the
treatise of Fremlin (Section 282 of {cite}`Fremlin2003`) and in the books of Grafakos and Knapp
(Theorem 6.48 of {cite}`Knapp2016c`). In Rudin's textbook Fejér's theorem is an exercise
(Exercises 8.15 and 8.16 of {cite}`Rudin1976`).

Fatou studied the Poisson integral of a bounded measurable function on the circle in his article
of 1906. He proved that it has a limit at almost every point of the circle along every path that
is not tangent to the circle, and he treated the radial limits for unbounded functions with an
integrable square (pp. 363–364 and 373–378 of {cite}`Fatou1906`). The proof given here derives the
radial limits for all integrable functions from the convergence of the Fejér means.

% formalisation-note

In Mathlib, the convergence of the means of a convergent sequence is in `Mathlib/Analysis/Asymptotics/SpecificAsymptotics.lean` (by Anatole Dedecker), and Abel's theorem in `Mathlib/Analysis/Complex/AbelLimit.lean` (by Jeremy Tan), where the variable may tend to $1$ in a sector. Tau Ceti (by the Tau Ceti contributors) has both parts of the Hardy–Landau Tauberian theorem in `TauCeti/Analysis/SpecificLimits/Cesaro/Tauberian.lean`, the Fejér kernel in `TauCeti/Analysis/Fourier/Fejer.lean`, and the Poisson integral of a disc in the folder `TauCeti/Analysis/Complex/Poisson`. Fejér's theorem, the convergence of the Fejér means almost everywhere, and the radial limits of the Poisson integral in the disc were not found in Mathlib or Tau Ceti at the commits linked here.
