(sec-pointwise-convergence-fourier-series)=
# Pointwise convergence of Fourier series

The Fourier series of a continuous function need not converge at every point, but a mild condition of smoothness near a point is enough for convergence there. The partial sums are the convolutions with the Dirichlet kernel, which oscillates and changes its sign. Its mean absolute value grows like the logarithm of the number of terms, and this is the reason for the divergence for most continuous functions. Whether the series converges at a point depends only on the function near the point. The series converges if the function satisfies a Hölder condition there, or if it is of bounded variation near the point. At a jump the sum is the mean of the two limits, and the partial sums overshoot the jump by about nine per cent of its height on each side, however many terms are taken.

This page contains:

* the sine integral ({prf:ref}`lem-sine-integral`), the Dirichlet kernel ({prf:ref}`def-dirichlet-kernel` and {prf:ref}`prop-dirichlet-kernel`), and the Lebesgue constants ({prf:ref}`thm-lebesgue-constants`);
* criteria for convergence: the localisation principle ({prf:ref}`thm-localisation-principle`), Dini's criterion ({prf:ref}`thm-dini-criterion`), Hölder conditions ({prf:ref}`cor-hoelder-condition-fourier-series`), and the Dirichlet–Jordan theorem for functions of bounded variation ({prf:ref}`thm-dirichlet-jordan`);
* the Dini–Lipschitz theorem on uniform convergence, with an estimate of the error ({prf:ref}`thm-dini-lipschitz`);
* divergence for continuous and for integrable functions ({prf:ref}`thm-divergence-fourier-series`), and a remark on convergence almost everywhere ({prf:ref}`rem-almost-everywhere-convergence-fourier-series`);
* the partial sums of the sawtooth ({prf:ref}`prop-partial-sums-sawtooth`) and the Gibbs phenomenon ({prf:ref}`thm-gibbs-phenomenon`);
* special values, with Leibniz's series and the partial fractions of the cotangent ({prf:ref}`ex-special-sums-fourier-series`).

**Conventions.** The conventions of [](#sec-fourier-series) are in force. So functions are complex-valued, periodic means that $2\pi$ is a period, and $\|f\|_1=\frac1{2\pi}\int_{-\pi}^\pi|f|\,dx$. A function in $L^1(\mathbb{T})$ is given here with its values at all points, because we speak of its limits at a point, but its partial sums $S_Nf$ depend only on its class. For $f\in C(\mathbb{T})$ let $\omega_f(\delta)=\sup\{|f(x)-f(y)|:|x-y|\le\delta\}$ be the modulus of continuity, as in {prf:ref}`def-modulus-of-continuity` for real-valued functions. For a function $f$ of bounded variation on an interval, $f(x+)$ and $f(x-)$ are the limits from the right and from the left, and $V(f;S)$ is the variation on a set $S$ ({prf:ref}`def-variation-of-a-function`).

## The Dirichlet kernel

:::{prf:lemma} Sine integral
:label: lem-sine-integral

For $x\in\mathbb{R}$ let $\operatorname{Si}(x)=\int_0^x\frac{\sin t}t\,dt$. This is an odd continuous function with $|\operatorname{Si}(x)-\operatorname{Si}(y)|\le|x-y|$, and $\operatorname{Si}(x)\to\frac\pi2$ as $x\to\infty$. For $x\ge0$ we have
$$
0\le\operatorname{Si}(x)\le\operatorname{Si}(\pi)=\sum_{k=0}^\infty\frac{(-1)^k\,\pi^{2k+1}}{(2k+1)\,(2k+1)!}=1.8519\ldots,
$$
with equality $\operatorname{Si}(x)=\operatorname{Si}(\pi)$ only for $x=\pi$.
:::

:::{prf:proof}
We have $\bigl|\frac{\sin t}t\bigr|\le1$, and the limit is {prf:ref}`thm-integral-of-sine-over-x`. Let $a_k=\int_{(k-1)\pi}^{k\pi}\frac{|\sin t|}t\,dt$ for $k\ge1$. The function $|\sin t|$ has the period $\pi$ and $\frac1t$ is decreasing, so $a_1>a_2>\dots$. On $[0,\pi]$ the function $\operatorname{Si}$ is strictly increasing. For $x>\pi$ the difference $\operatorname{Si}(x)-\operatorname{Si}(\pi)$ is a sum $-a_2+a_3-\cdots$ with finitely many terms, whose last one may be only a part of $\pm a_k$. The terms alternate in sign and decrease in absolute value. So the sum lies in $[-a_2,0)$, and $\operatorname{Si}(x)\ge a_1-a_2>0$. The series arises by integration of $\frac{\sin t}t=\sum_{k\ge0}\frac{(-1)^kt^{2k}}{(2k+1)!}$, which converges uniformly on $[0,\pi]$. Its terms alternate in sign and decrease in absolute value, so the partial sums give the numerical value. In particular $\operatorname{Si}(\pi)<\pi-\frac{\pi^3}{18}+\frac{\pi^5}{600}<2$.
:::

:::{prf:definition} Dirichlet kernel
:label: def-dirichlet-kernel

For $N\ge0$ the *Dirichlet kernel* is the trigonometric polynomial $D_N(t)=\sum_{|n|\le N}e^{int}$. The numbers $\|D_N\|_1$ are called the *Lebesgue constants*.
:::

:::{prf:proposition} Properties of the Dirichlet kernel
:label: prop-dirichlet-kernel

Let $N\ge0$.

1. We have $D_N(t)=\dfrac{\sin\bigl((N+\frac12)t\bigr)}{\sin\frac t2}$ for $t\notin2\pi\mathbb{Z}$. The function $D_N$ is even, and $\frac1\pi\int_0^\pi D_N(t)\,dt=1$. For $f\in L^1(\mathbb{T})$, $x\in\mathbb{R}$, and $c\in\mathbb{C}$ we have $S_Nf=f*D_N$ and
   $$
   S_Nf(x)-c=\frac1{2\pi}\int_0^\pi\bigl(f(x+t)+f(x-t)-2c\bigr)\,D_N(t)\,dt.
   $$
1. Let $g(0)=0$ and $g(t)=\dfrac1{\sin\frac t2}-\dfrac2t$ for $0<|t|\le\pi$. The function $g$ is odd and continuous on $[-\pi,\pi]$, it is nondecreasing on $[0,\pi]$ with $g(\pi)=1-\frac2\pi<\frac12$, and
   $$
   D_N(t)=\frac{2\sin\bigl((N+\frac12)t\bigr)}t+g(t)\,\sin\bigl((N+\tfrac12)t\bigr)\qquad(0<|t|\le\pi).
   $$
1. For $0\le a\le b\le\pi$ we have $\bigl|\int_a^bD_N(t)\,dt\bigr|\le2\pi$.

:::

:::{prf:proof}
(1) In the product of $D_N(t)$ with $2i\sin\frac t2=e^{it/2}-e^{-it/2}$ all terms cancel but $e^{i(N+\frac12)t}-e^{-i(N+\frac12)t}$. The function $D_N$ is even by its definition, and $\frac1{2\pi}\int_{-\pi}^\pi D_N=\widehat{D_N}(0)=1$ ({prf:ref}`prop-rules-for-fourier-coefficients`(1)). The formula $S_Nf=f*D_N$ is {prf:ref}`prop-convolution-periodic-functions`(2) for $p=D_N$. Since $D_N$ is even, the values for $t$ and $-t$ in the integral of $f(x-t)D_N(t)$ over $[-\pi,\pi]$ can be combined.

(2) The formula for $D_N$ follows from (1), and $g$ is odd. Let $u=\frac t2\in(0,\frac\pi2]$. Then $0\le\frac1{\sin u}-\frac1u=\frac{u-\sin u}{u\sin u}\le\frac{u^2}{6\sin u}$, and this tends to $0$ as $u\to0$. The derivative $\frac1{u^2}-\frac{\cos u}{\sin^2u}$ of $\frac1{\sin u}-\frac1u$ is nonnegative, because $\sin u\ge u-\frac{u^3}6>0$ and $\cos u\le1-\frac{u^2}2+\frac{u^4}{24}$ and therefore
$$
\sin^2u-u^2\cos u\ge u^2\Bigl(1-\frac{u^2}6\Bigr)^2-u^2\Bigl(1-\frac{u^2}2+\frac{u^4}{24}\Bigr)=\frac{u^4}{72}\,(12-u^2)\ge0.
$$

(3) Let $M=N+\frac12$. By (2) and {prf:ref}`lem-sine-integral`
$$
\int_a^bD_N(t)\,dt=2\bigl(\operatorname{Si}(Mb)-\operatorname{Si}(Ma)\bigr)+\int_a^bg(t)\sin Mt\,dt.
$$
The first term is at most $2\operatorname{Si}(\pi)<4$ in absolute value, and the second one is at most $\frac\pi2$.
:::

:::{prf:theorem} Lebesgue constants
:label: thm-lebesgue-constants

1. For $N\ge1$
   $$
   \frac4{\pi^2}\sum_{k=1}^N\frac1k\le\|D_N\|_1\le\frac4{\pi^2}\sum_{k=1}^N\frac1k+2.
   $$
   So the numbers $\|D_N\|_1-\frac4{\pi^2}\log N$ are bounded.
1. For $x\in\mathbb{R}$ the linear functional $f\mapsto S_Nf(x)$ on $C(\mathbb{T})$ has the norm $\|D_N\|_1$. The operators $S_N$ on $C(\mathbb{T})$ and on $L^1(\mathbb{T})$ also have the norm $\|D_N\|_1$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-dirichlet-kernel`(2) we have $\frac{2|\sin Mt|}t\le|D_N(t)|\le\frac{2|\sin Mt|}t+\frac12$ for $0<t\le\pi$ and $M=N+\frac12$. Since $D_N$ is even,
$$
\frac2\pi\int_0^{M\pi}\frac{|\sin s|}s\,ds\le\|D_N\|_1\le\frac2\pi\int_0^{M\pi}\frac{|\sin s|}s\,ds+\frac12.
$$
Let $k\ge1$. The integral of $|\sin s|$ over an interval of length $\pi$ is $2$. So the integral of $\frac{|\sin s|}s$ is at least $\frac2{k\pi}$ over $[(k-1)\pi,k\pi]$ and at most $\frac2{k\pi}$ over $[k\pi,(k+1)\pi]$. The first bound, for $k\le N$, gives the lower estimate. The second bound, for $k\le N$, and $\operatorname{Si}(\pi)<2$ give the upper estimate, because $\frac4\pi+\frac12<2$. Finally $0\le\sum_{k=1}^N\frac1k-\log N\le1$, as the comparison with $\int_1^N\frac{ds}s$ shows.

(2) We have $\|f*D_N\|_\infty\le\|f\|_\infty\|D_N\|_1$ and $\|f*D_N\|_1\le\|f\|_1\|D_N\|_1$ ({prf:ref}`prop-convolution-periodic-functions`). So all three norms are at most $\|D_N\|_1$. For the lower bound on $C(\mathbb{T})$ we may take $x=0$, because $S_N$ commutes with translations. Let $h_k=\frac{D_N}{|D_N|+1/k}$ for $k\ge1$. These are even continuous functions with $|h_k|\le1$, and
$$
S_Nh_k(0)=\frac1{2\pi}\int_{-\pi}^\pi\frac{D_N(t)^2}{|D_N(t)|+1/k}\,dt\to\|D_N\|_1
$$
as $k\to\infty$ by dominated convergence ({prf:ref}`thm-dominated-convergence`). On $L^1(\mathbb{T})$ let $f_k$ be equal to $k$ on $[-\frac\pi k,\frac\pi k]$ and to $0$ on the rest of $(-\pi,\pi]$. Then $\|f_k\|_1=1$, and $f_k*D_N\to D_N$ uniformly as $k\to\infty$, because $D_N$ is uniformly continuous.
:::

## Criteria for convergence

:::{prf:theorem} Localisation principle
:label: thm-localisation-principle

Let $f\in L^1(\mathbb{T})$.

1. Let $0<\delta\le\pi$. The difference
   $$
   S_Nf(x)-\frac1\pi\int_{-\delta}^\delta f(x+t)\,\frac{\sin\bigl((N+\frac12)t\bigr)}t\,dt
   $$
   tends to $0$ as $N\to\infty$, uniformly in $x\in\mathbb{R}$.
1. If $f=0$ almost everywhere on an open interval $I$, then $S_Nf\to0$ uniformly on every compact subset of $I$.
1. If $h\in L^1(\mathbb{T})$ and $f=h$ almost everywhere on a neighbourhood of $x$, then $S_Nf(x)-S_Nh(x)\to0$. So the Fourier series of $f$ and $h$ both converge at $x$ to the same sum, or both diverge at $x$.

:::

:::{prf:proof}
(1) Let $w$ be the function on $[-\pi,\pi]$ that is equal to the function $g$ of {prf:ref}`prop-dirichlet-kernel`(2) on $[-\delta,\delta]$ and to $\frac1{\sin(t/2)}$ for $\delta<|t|\le\pi$. It is bounded. Since $D_N$ is even, $S_Nf(x)=\frac1{2\pi}\int_{-\pi}^\pi f(x+t)D_N(t)\,dt$. So the difference in (1) is
$$
\frac1{2\pi}\int_{-\pi}^\pi f(x+t)\,w(t)\,\sin\bigl((N+\tfrac12)t\bigr)\,dt.
$$
The map that takes $x$ to the function $t\mapsto f(x+t)w(t)$ is continuous from $\mathbb{R}$ to $L^1([-\pi,\pi])$ ({prf:ref}`prop-convolution-periodic-functions`(3)), and it has the period $2\pi$. So its image is compact, and the claim follows from the Riemann–Lebesgue lemma ({prf:ref}`thm-riemann-lebesgue-lemma`(2)).

(2) Let $K$ be a nonempty compact subset of $I$. There is $\delta\in(0,\pi]$ with $[x-\delta,x+\delta]\subseteq I$ for all $x\in K$. For $x\in K$ the integral in (1) is $0$.

(3) This is (2) for $f-h$.
:::

:::{prf:theorem} Dini's criterion
:label: thm-dini-criterion

1. Let $f\in L^1(\mathbb{T})$, $x\in\mathbb{R}$, and $c\in\mathbb{C}$ with
   $$
   \int_0^\pi\frac{|f(x+t)+f(x-t)-2c|}t\,dt<\infty.
   $$
   Then $S_Nf(x)\to c$.
1. If $f\in C(\mathbb{T})$ and $\int_0^\pi\frac{\omega_f(t)}t\,dt<\infty$, then $S_Nf\to f$ uniformly.

:::

:::{prf:proof}
For $0<t\le\pi$ we have $\sin\frac t2\ge\frac t\pi$.

(1) The function $h(t)=\frac{f(x+t)+f(x-t)-2c}{\sin(t/2)}$ is integrable over $(0,\pi)$. By {prf:ref}`prop-dirichlet-kernel`(1) we have $S_Nf(x)-c=\frac1{2\pi}\int_0^\pi h(t)\sin((N+\frac12)t)\,dt$. This tends to $0$ by the Riemann–Lebesgue lemma ({prf:ref}`thm-riemann-lebesgue-lemma`(1)).

(2) Let $h_x$ be the function $h$ of (1) for $c=f(x)$. Then $|h_x(t)|\le\frac{2\pi\,\omega_f(t)}t$, and $h_x(t)$ is continuous in $x$ for every $t$. By dominated convergence ({prf:ref}`thm-dominated-convergence`) the map $x\mapsto h_x$ from $\mathbb{R}$ to $L^1((0,\pi))$ is continuous. It has the period $2\pi$, so its image is compact, and the convergence in (1) is uniform in $x$ by {prf:ref}`thm-riemann-lebesgue-lemma`(2).
:::

:::{prf:corollary} Hölder conditions
:label: cor-hoelder-condition-fourier-series

Let $f\in L^1(\mathbb{T})$, $x\in\mathbb{R}$, $0<\alpha\le1$, and $C\ge0$.

1. Suppose that the limits $f(x+)$ and $f(x-)$ exist, and that for some $\delta>0$ we have $|f(x+t)-f(x+)|\le Ct^\alpha$ and $|f(x-t)-f(x-)|\le Ct^\alpha$ for $0<t<\delta$. Then $S_Nf(x)\to\frac12\bigl(f(x+)+f(x-)\bigr)$.
1. If $f$ is differentiable at $x$, then $S_Nf(x)\to f(x)$.
1. If $|f(y)-f(z)|\le C|y-z|^\alpha$ for all $y,z\in\mathbb{R}$, then $S_Nf\to f$ uniformly.

:::

:::{prf:proof}
(1) For $c=\frac12(f(x+)+f(x-))$ and $0<t<\delta$ we have $|f(x+t)+f(x-t)-2c|\le2Ct^\alpha$, and $\int_0^\delta t^{\alpha-1}\,dt<\infty$. So {prf:ref}`thm-dini-criterion`(1) applies.

(2) If $f$ is differentiable at $x$, then $\frac{f(x\pm t)-f(x)}t$ is bounded for small $t>0$. So (1) applies with $\alpha=1$.

(3) We have $\omega_f(t)\le Ct^\alpha$, so {prf:ref}`thm-dini-criterion`(2) applies.
:::

:::{prf:theorem} Dirichlet–Jordan theorem
:label: thm-dirichlet-jordan

Let $f\in L^1(\mathbb{T})$ be of bounded variation on an interval $[a,b]$ with $a<b$.

1. For $a<x<b$ we have $S_Nf(x)\to\frac12\bigl(f(x+)+f(x-)\bigr)$.
1. Let $f$ be continuous at $x_0\in(a,b)$. Then for every $\varepsilon>0$ there are $\delta>0$ and $N_0$ such that $|S_Nf(x)-f(x_0)|\le\varepsilon$ for $|x-x_0|\le\delta$ and $N\ge N_0$. So $S_Nf\to f$ uniformly on every compact set $K\subset(a,b)$ such that $f$ is continuous at every point of $K$.
1. If $f$ has the finite variation $V$ on $[-\pi,\pi]$, then $|S_Nf(x)|\le\sup|f|+V$ for all $x$ and $N$. If $f$ is also continuous, then $S_Nf\to f$ uniformly.

:::

:::{prf:proof}
*An estimate.* Let $0<\delta\le\pi$, and let $\varphi\colon(0,\delta]\to\mathbb{C}$ be of bounded variation with $\varphi(t)\to0$ as $t\to0$. We show that
$$
\Bigl|\int_0^\delta\varphi(t)\,D_N(t)\,dt\Bigr|\le2\pi\,V(\varphi;(0,\delta]).
$$
We extend $\varphi$ by $0$ to $(-\infty,0]$ and by the constant $\varphi(\delta)$ to $[\delta,\infty)$. Since $\varphi(t)\to0$ as $t\to0$, the variation does not grow. Let $\mu$ be the measure of the extended function ({prf:ref}`thm-measure-of-a-function-of-bounded-variation`). Then $\varphi(t)=\mu((0,t])$ for all $t\in(0,\delta]$ but the countably many points at which $\varphi$ is not continuous. By Fubini's theorem ({prf:ref}`thm-fubini`) the integral is $\int_{(0,\delta]}\int_s^\delta D_N(t)\,dt\,d\mu(s)$. The inner integral is at most $2\pi$ in absolute value ({prf:ref}`prop-dirichlet-kernel`(3)), and $|\mu|(\mathbb{R})\le V(\varphi;(0,\delta])$.

*Notation.* For $x\in(a,b)$ let $m(x)=\frac12(f(x+)+f(x-))$ and $\varphi_x(t)=f(x+t)+f(x-t)-2m(x)$. Then $\varphi_x(t)\to0$ as $t\to0$. For $0<\delta\le\pi$ with $[x-\delta,x+\delta]\subseteq[a,b]$ {prf:ref}`prop-dirichlet-kernel`(1) and the estimate give

$$
|S_Nf(x)-m(x)|\le V(\varphi_x;(0,\delta])+\Bigl|\frac1{2\pi}\int_\delta^\pi\varphi_x(t)\,D_N(t)\,dt\Bigr|,
$$ (eq-dirichlet-jordan)

and $V(\varphi_x;(0,\delta])\le V(f;(x,x+\delta])+V(f;[x-\delta,x))$.

(1) Let $v(t)=V(f;[a,t])$ for $t\in[a,b]$. This function is nondecreasing, and $V(f;[s,t])=v(t)-v(s)$ ({prf:ref}`prop-rules-for-the-variation-of-functions`). So $V(f;(x,x+\delta])=v(x+\delta)-v(x+)$ and $V(f;[x-\delta,x))=v(x-)-v(x-\delta)$, and both tend to $0$ as $\delta\to0$. For fixed $\delta$ the last term of {eq}`eq-dirichlet-jordan` tends to $0$ as $N\to\infty$ by the Riemann–Lebesgue lemma ({prf:ref}`thm-riemann-lebesgue-lemma`(1)), because $\frac1{\sin(t/2)}$ is bounded on $[\delta,\pi]$.

(2) Since $f$ is continuous at $x_0$, we have $V(f;[x_0,x_0+\delta])=V(f;(x_0,x_0+\delta])$, and the same holds on the left. So by the proof of (1) there is $\delta\in(0,\frac\pi2]$ with $[x_0-2\delta,x_0+2\delta]\subseteq[a,b]$ and $V(f;[x_0-2\delta,x_0+2\delta])\le\frac\varepsilon3$. For $|x-x_0|\le\delta$ we get $V(\varphi_x;(0,\delta])\le\frac\varepsilon3$ and $|m(x)-f(x_0)|\le\frac\varepsilon3$. The functions $t\mapsto\frac{f(x+t)+f(x-t)-2c}{\sin(t/2)}$ with $|x-x_0|\le\delta$ and $|c-f(x_0)|\le\frac\varepsilon3$ form a compact subset of $L^1((\delta,\pi))$, because they depend continuously on $(x,c)$ ({prf:ref}`prop-convolution-periodic-functions`(3)). By {prf:ref}`thm-riemann-lebesgue-lemma`(2) there is $N_0$ such that the last term of {eq}`eq-dirichlet-jordan` is at most $\frac\varepsilon3$ for $|x-x_0|\le\delta$ and $N\ge N_0$. The sum of the three bounds is $\varepsilon$. Moreover $|f(x)-f(x_0)|\le\frac\varepsilon3$ for $|x-x_0|\le\delta$. So $|S_Nf(x)-f(x)|\le2\varepsilon$ for these $x$ and $N$, and finitely many of the intervals $(x_0-\delta,x_0+\delta)$ cover $K$.

(3) By the periodicity $f$ has the variation $V$ on every interval of length $2\pi$, and it is of bounded variation on every bounded interval. So {eq}`eq-dirichlet-jordan` holds for $\delta=\pi$, without the last term, and gives $|S_Nf(x)-m(x)|\le V$. The uniform convergence is (2) for $K=[-\pi,\pi]$.
:::

In particular the Fourier series of an absolutely continuous periodic function converges uniformly to the function. The functions with a derivative in $L^2(\mathbb{T})$ are among them, and for them {prf:ref}`thm-absolutely-convergent-fourier-series` gives an estimate of the error.

:::{prf:theorem} Dini–Lipschitz theorem
:label: thm-dini-lipschitz

Let $f\in C(\mathbb{T})$ and $N\ge1$.

1. If $q$ is a trigonometric polynomial of degree at most $N$, then $\|f-S_Nf\|_\infty\le(1+\|D_N\|_1)\,\|f-q\|_\infty$. Moreover
   $$
   \|f-S_Nf\|_\infty\le3\,(1+\|D_N\|_1)\,\omega_f\Bigl(\frac\pi{N+1}\Bigr).
   $$
1. If $\omega_f(\delta)\log\frac1\delta\to0$ as $\delta\to0$, then $S_Nf\to f$ uniformly.
1. If $0<\alpha\le1$ and $|f(x)-f(y)|\le L|x-y|^\alpha$ for all $x,y\in\mathbb{R}$, then $\|f-S_Nf\|_\infty\le33\,L\,N^{-\alpha}\,(1+\log N)$.

:::

:::{prf:proof}
(1) We have $S_Nq=q$ ({prf:ref}`prop-rules-for-fourier-coefficients`(1)), so $f-S_Nf=(f-q)-S_N(f-q)$, and the first claim follows from {prf:ref}`thm-lebesgue-constants`(2). By Jackson's theorem ({prf:ref}`thm-jackson-trigonometric`), applied to the real and to the imaginary part of $f$, there is a polynomial $q$ of this kind with $\|f-q\|_\infty\le3\,\omega_f(\frac\pi{N+1})$.

(2) and (3) By {prf:ref}`thm-lebesgue-constants`(1) we have $1+\|D_N\|_1\le3+\frac4{\pi^2}(1+\log N)\le\frac72(1+\log N)$. So (2) follows from (1) with $\delta=\frac\pi{N+1}$. In (3) the right-hand side of (1) is at most $\frac{21}2(1+\log N)\cdot L\pi^\alpha N^{-\alpha}$, and $\frac{21}2\pi<33$.
:::

## Divergence

:::{prf:theorem} Divergence of Fourier series
:label: thm-divergence-fourier-series

1. Let $E\subset\mathbb{R}$ be countable. The functions $f\in C(\mathbb{T})$ with $\sup_N|S_Nf(x)|=\infty$ for every $x\in E$ form a set whose complement in $C(\mathbb{T})$ is meagre. So there is a continuous periodic function whose Fourier series diverges at every point of $E$, and $E$ may be dense.
1. The functions $f\in L^1(\mathbb{T})$ with $\sup_N\|S_Nf\|_1<\infty$ form a meagre subset of $L^1(\mathbb{T})$. So there is an integrable periodic function whose partial sums do not converge in $L^1(\mathbb{T})$.

:::

:::{prf:proof}
By {prf:ref}`thm-lebesgue-constants` the norms of the functionals $f\mapsto S_Nf(x)$ on $C(\mathbb{T})$ and those of the operators $S_N$ on $L^1(\mathbb{T})$ are $\|D_N\|_1$. These numbers are unbounded, because $\sum\frac1k$ diverges ({prf:ref}`thm-harmonic-series`). So by the uniform boundedness principle ({prf:ref}`thm-uniform-boundedness`) the functions $f\in C(\mathbb{T})$ with $\sup_N|S_Nf(x)|<\infty$ form a meagre set for every $x$, and (2) is the same statement for the operators on $L^1(\mathbb{T})$. In (1) the complement is the union of countably many of these meagre sets, so it is meagre ({prf:ref}`prop-meagre`(1)). A meagre subset of a nonempty complete metric space is not the whole space ({prf:ref}`thm-baire-category`), so the functions in question exist.
:::

:::{prf:remark} Convergence almost everywhere
:label: rem-almost-everywhere-convergence-fourier-series

Two theorems whose proofs are beyond the scope of these pages complete the picture. If $f\in L^p(\mathbb{T})$ with $p>1$, then $S_Nf(x)\to f(x)$ for almost every $x$. So the points at which the Fourier series of a continuous function diverges always form a null set. For $p=1$ the statement is false in the strongest sense: there is a function in $L^1(\mathbb{T})$ whose Fourier series diverges at every point. The means of the partial sums behave better, and they converge almost everywhere for every integrable function ({prf:ref}`thm-fejer-means-almost-everywhere`).
:::

## The Gibbs phenomenon and special values

:::{prf:proposition} Partial sums of the sawtooth
:label: prop-partial-sums-sawtooth

Let $N\ge1$.

1. For $|x|\le\pi$ we have
   $$
   \sum_{n=1}^N\frac{\sin nx}n=\operatorname{Si}\bigl((N+\tfrac12)x\bigr)-\frac x2+r_N(x)\qquad\text{with}\quad|r_N(x)|\le\frac1{2N+1}.
   $$
1. For all $x\in\mathbb{R}$ we have $\Bigl|\displaystyle\sum_{n=1}^N\frac{\sin nx}n\Bigr|\le\pi$.

:::

:::{prf:proof}
(1) All terms are odd functions of $x$, so let $0\le x\le\pi$, and let $M=N+\frac12$. The sum on the left has the derivative $\sum_{n=1}^N\cos nx=\frac12(D_N(x)-1)$. So by {prf:ref}`prop-dirichlet-kernel`(2) the formula holds with $r_N(x)=\frac12\int_0^xg(t)\sin Mt\,dt$. By the second mean value theorem ({prf:ref}`thm-second-mean-value-theorem-for-integrals`(3)) there is $\xi\in[0,x]$ with
$$
|r_N(x)|=\frac{g(x)}2\,\Bigl|\int_\xi^x\sin Mt\,dt\Bigr|\le\frac12\cdot\frac12\cdot\frac2M=\frac1{2N+1}.
$$

(2) We may assume $0\le x\le\pi$, because the sum is an odd function of $x$ with the period $2\pi$. By (1) and {prf:ref}`lem-sine-integral` the sum lies between $-\frac\pi2-\frac13$ and $2+\frac13$.
:::

:::{prf:theorem} Gibbs phenomenon
:label: thm-gibbs-phenomenon

Let $f\in L^1(\mathbb{T})$ be of bounded variation on a neighbourhood of a point $x_0$. Let $m=\frac12(f(x_0+)+f(x_0-))$ and $d=f(x_0+)-f(x_0-)$.

1. For every sequence $(x_N)$ with $x_N\to x_0$ we have
   $$
   S_Nf(x_N)-m-\frac d\pi\operatorname{Si}\bigl((N+\tfrac12)(x_N-x_0)\bigr)\to0.
   $$
1. We have $S_Nf\bigl(x_0+\frac yN\bigr)\to m+\frac d\pi\operatorname{Si}(y)$ as $N\to\infty$, uniformly for $y$ in a bounded subset of $\mathbb{R}$.
1. Let $f$ be real-valued with $d>0$, and let $\kappa=\frac{\operatorname{Si}(\pi)}\pi-\frac12=0.0894\ldots$. For every sequence $(x_N)$ with $x_N\to x_0$
   $$
   f(x_0-)-\kappa d\le\liminf_{N\to\infty}S_Nf(x_N)\le\limsup_{N\to\infty}S_Nf(x_N)\le f(x_0+)+\kappa d,
   $$
   and $S_Nf\bigl(x_0+\frac\pi N\bigr)\to f(x_0+)+\kappa d$ and $S_Nf\bigl(x_0-\frac\pi N\bigr)\to f(x_0-)-\kappa d$.

:::

:::{prf:proof}
(1) Let $s$ be the sawtooth of {prf:ref}`ex-classical-fourier-series`(1). It is of bounded variation on $[-\pi,\pi]$ with $s(0+)=\frac\pi2$ and $s(0-)=-\frac\pi2$. Let $h(x)=f(x)-\frac d\pi s(x-x_0)$ for $x\notin x_0+2\pi\mathbb{Z}$, and let $h(x)=m$ for $x\in x_0+2\pi\mathbb{Z}$. The one-sided limits of $h$ at $x_0$ are $f(x_0+)-\frac d2=m$ and $f(x_0-)+\frac d2=m$. So $h$ is continuous at $x_0$ and of bounded variation near $x_0$, and $S_Nh(x_N)\to m$ by the Dirichlet–Jordan theorem ({prf:ref}`thm-dirichlet-jordan`(2)). Let $u_N=x_N-x_0$. By {prf:ref}`prop-partial-sums-sawtooth`(1) we have $S_Ns(u_N)-\operatorname{Si}((N+\frac12)u_N)\to0$. Since $S_Nf(x_N)=S_Nh(x_N)+\frac d\pi S_Ns(u_N)$, this proves (1).

(2) If the convergence were not uniform for $|y|\le R$, there would be numbers $y_N\in[-R,R]$ such that the difference for $y=y_N$ does not tend to $0$. This contradicts (1) for $x_N=x_0+\frac{y_N}N$, because $|\operatorname{Si}((N+\frac12)\frac{y_N}N)-\operatorname{Si}(y_N)|\le\frac R{2N}$ by {prf:ref}`lem-sine-integral`.

(3) By {prf:ref}`lem-sine-integral` we have $|\operatorname{Si}|\le\operatorname{Si}(\pi)$, so the bounds follow from (1), because $m+\frac d\pi\operatorname{Si}(\pi)=f(x_0+)+\kappa d$ and $m-\frac d\pi\operatorname{Si}(\pi)=f(x_0-)-\kappa d$. The limits are (2) for $y=\pm\pi$.
:::

For the square wave of {prf:ref}`ex-classical-fourier-series`(2) we have $m=0$ and $d=2$ at the point $0$. So the values of the partial sums at $\frac\pi N$ tend to $\frac2\pi\operatorname{Si}(\pi)=1.1789\ldots$, although the function is equal to $1$ on $(0,\pi)$.

:::{prf:example} Special values
:label: ex-special-sums-fourier-series

1. We have $\sum_{n=1}^\infty\frac{\sin nx}n=\frac{\pi-x}2$ for $0<x<2\pi$, and $\sum_{k=0}^\infty\frac{\sin(2k+1)x}{2k+1}=\frac\pi4$ for $0<x<\pi$. The point $x=\frac\pi2$ gives Leibniz's series
   $$
   1-\frac13+\frac15-\frac17+\dots=\frac\pi4.
   $$
1. Let $a\in\mathbb{C}\setminus\mathbb{Z}$. For $|x|\le\pi$
   $$
   \frac{\pi\cos ax}{\sin\pi a}=\frac1a+\sum_{n=1}^\infty(-1)^n\,\frac{2a\cos nx}{a^2-n^2},
   $$
   and the series converges uniformly. For $x=\pi$ and $x=0$ we get the partial fractions
   $$
   \pi\cot\pi a=\frac1a+\sum_{n=1}^\infty\frac{2a}{a^2-n^2},\qquad\frac\pi{\sin\pi a}=\frac1a+\sum_{n=1}^\infty(-1)^n\,\frac{2a}{a^2-n^2}.
   $$

:::

:::{prf:proof}
(1) The sawtooth and the square wave of {prf:ref}`ex-classical-fourier-series` are of bounded variation on $[-\pi,\pi]$. So their series converge to them at each point of continuity ({prf:ref}`thm-dirichlet-jordan`).

(2) The function $f(x)=\cos ax$ on $[-\pi,\pi]$ is even and continuous with $f(-\pi)=f(\pi)$. By {prf:ref}`prop-rules-for-fourier-coefficients`(4) its coefficients are
$$
\begin{aligned}
a_n&=\frac2\pi\int_0^\pi\cos at\,\cos nt\,dt=\frac1\pi\Bigl(\frac{\sin(a+n)\pi}{a+n}+\frac{\sin(a-n)\pi}{a-n}\Bigr)\\
&=(-1)^n\,\frac{\sin\pi a}\pi\cdot\frac{2a}{a^2-n^2}
\end{aligned}
$$
for $n\ge0$. They are summable, so the series converges uniformly to $f$ by {prf:ref}`thm-uniqueness-fourier-coefficients`(3). We divide by $\frac{\sin\pi a}\pi$, which is not $0$.
:::

% history

By the notes of Grafakos the systematic theory of Fourier series began with Dirichlet, who studied
the convergence for piecewise monotone functions by means of the kernel that now has his name.
Jordan introduced and studied the functions of bounded variation, and Grafakos attributes to him
the theorem on their Fourier series (Historical Notes to Chapter 3, p. 239 of
{cite}`Grafakos2014Classical`). Jordan's note of 1881 introduces these functions, and it shows that
Dirichlet's proof of the convergence applies to all of them (pp. 228–229 of {cite}`Jordan1881`).
The history of the notion is on [](#sec-functions-of-bounded-variation). The criterion on the
integral of $\frac{|f(x+t)-f(x)|}t$ is called Dini's in the books of Grafakos and Knapp, and
Grafakos gives the localisation principle under Riemann's name. Powell proves the theorem of Dini
and Lipschitz for real-valued functions in the way that is used here, from Jackson's theorem and a
bound for the norms of the operators $S_N$ (Section 16.2, pp. 192–193 of {cite}`Powell1981`).

That the Fourier series of a continuous function can diverge was observed by du Bois-Reymond.
Grafakos gives the year 1873, Olevskiĭ gives 1872 (p. 200 of {cite}`Olevskii1995`), and Fremlin
cites a paper from 1876 for the construction (Section 282, Notes and comments of
{cite}`Fremlin2003`). The proof given here, with the uniform boundedness principle and the growth
of the Lebesgue constants, is the one in the book of Grafakos.

Olevskiĭ tells the later history. In 1922 Kolmogorov, then a student of nineteen years,
constructed an integrable function whose Fourier series diverges almost everywhere, and four years
later one whose series diverges everywhere. Lusin had conjectured that the Fourier series of a
square integrable function converges almost everywhere. Carleson proved this in 1966, and Hunt
extended the result to all exponents $p>1$ (Sections 0.2, 1.1, and 2.6 of {cite}`Olevskii1995`).

The overshoot at a jump was discovered by Wilbraham and rediscovered by Gibbs. Bôcher analysed it
in detail and gave it the name of Gibbs, as Grafakos writes in his notes (p. 240 of
{cite}`Grafakos2014Classical`).

Rudin's textbook has the convergence under a Lipschitz condition at a point and the localisation
principle (Theorem 8.14 of {cite}`Rudin1976`). Knapp derives the theorem on functions of bounded
variation from the convergence of the means of the partial sums and from a Tauberian theorem
(Theorem 6.55, pp. 386–388 of {cite}`Knapp2016c`). The proof given here uses the bounded integrals
of the Dirichlet kernel in place of these.

% formalisation-note

Tau Ceti (by the Tau Ceti contributors) has the sine integral, with the maximum at $\pi$, in `TauCeti/Analysis/SpecialFunctions/SineIntegral.lean`, the sum of the sawtooth series in `TauCeti/Analysis/SpecialFunctions/Complex/Log/UnitCircle.lean`, Dini's criterion for the Fourier transform on the line in `TauCeti/Analysis/Fourier/Inversion.lean`, and Fejér's construction of a power series that is continuous on the closed disc and has unbounded partial sums at a boundary point in `TauCeti/Analysis/Complex/PowerSeries/Fejer.lean`. Leibniz's series is in Mathlib in `Mathlib/Analysis/Real/Pi/Leibniz.lean` (by Benjamin Davidson and Jeremy Tan), and the series of the cotangent in `Mathlib/Analysis/SpecialFunctions/Trigonometric/Cotangent.lean` (by Chris Birkbeck). Tau Ceti has the series of $\frac\pi{\sin\pi a}$ in `TauCeti/Analysis/SpecialFunctions/Trigonometric/PartialFraction.lean`, and in `TauCeti/Algebra/Field/GeomSum.lean` the sum of the powers $z^j$ for $|j|\le N$, which is the closed formula for the Dirichlet kernel. The formula for the partial sums with this kernel, the Lebesgue constants, the criteria for the convergence of Fourier series, and the Gibbs phenomenon were not found in Mathlib or Tau Ceti at the commits linked here.
