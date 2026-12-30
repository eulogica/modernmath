(sec-heat-equation-fourier-series)=
# The heat equation on an interval and on the circle

The temperature in a thin closed ring satisfies the heat equation $\partial_tu=\partial_x^2u$ and is periodic in the space variable. Every wave $e^{inx}$ in the initial temperature is damped by the factor $e^{-n^2t}$, so the Fourier series of the initial temperature gives the solution at once. All its derivatives converge rapidly for $t>0$, even if the initial temperature is only integrable. The solution is also the convolution with a positive kernel, which can be written in two ways, as a Fourier series and as a sum of translates of the Gaussian heat kernel of the line. The first form is good for large times and the second one for small times. The temperature in a rod of finite length, with ends at the temperature zero or with insulated ends, is obtained from the ring by reflection.

This page contains:

* the heat kernel of the circle ({prf:ref}`def-periodic-heat-kernel`), with its two forms and its properties ({prf:ref}`thm-periodic-heat-kernel`);
* the initial value problem on the circle for continuous and for integrable data, with uniqueness ({prf:ref}`thm-heat-equation-circle`);
* bounds, positivity, decay for large times, and smoothing ({prf:ref}`prop-heat-circle-positivity` and {prf:ref}`prop-heat-circle-decay`);
* the interval with the boundary values zero, and with insulated ends ({prf:ref}`thm-heat-equation-interval-reflection`), and with constant temperatures at the ends ({prf:ref}`cor-heat-interval-constant-boundary-values`);
* the initial temperature $\pm1$ on two halves of the circle ({prf:ref}`ex-heat-circle-square-wave`).

**Conventions.** The conventions of [](#sec-fourier-series) are in force. So functions are complex-valued, periodic means that $2\pi$ is a period, and $\|f\|_p$ is formed with the measure $\frac{dx}{2\pi}$ on $(-\pi,\pi]$. A function $u$ of $(x,t)$ is called periodic if it is periodic in $x$, and $u(t)$ stands for the function $x\mapsto u(x,t)$. Solutions of the heat equation are classical solutions ({prf:ref}`def-heat-equation-solution`) for $n=1$, and a complex-valued function is a solution if its real part and its imaginary part are. We write $h_t(x)=(4\pi t)^{-1/2}e^{-x^2/(4t)}$ for the heat kernel of the line ({prf:ref}`def-heat-kernel`). The heat equation on bounded sets of $\mathbb{R}^n$ is on [](#sec-heat-equation-bounded-domains).

## The heat kernel of the circle

:::{prf:definition} Heat kernel of the circle
:label: def-periodic-heat-kernel

The *heat kernel of the circle* is the family of the functions
$$
G_t(x)=\sum_{n\in\mathbb{Z}}e^{-n^2t}\,e^{inx}=1+2\sum_{n=1}^\infty e^{-n^2t}\cos nx\qquad(x\in\mathbb{R},\ t>0).
$$
:::

:::{prf:theorem} Properties of the heat kernel of the circle
:label: thm-periodic-heat-kernel

1. The function $(x,t)\mapsto G_t(x)$ is infinitely differentiable on $\mathbb{R}\times(0,\infty)$, its series can be differentiated term by term any number of times, and it is a periodic solution of the heat equation.
1. For $x\in\mathbb{R}$ and $t>0$ we have
   $$
   G_t(x)=2\pi\sum_{m\in\mathbb{Z}}h_t(x-2\pi m)=\sqrt{\frac\pi t}\,\sum_{m\in\mathbb{Z}}e^{-(x-2\pi m)^2/(4t)}.
   $$
1. We have $G_t>0$, $G_t(-x)=G_t(x)$, $\frac1{2\pi}\int_{-\pi}^\pi G_t(x)\,dx=1$, and $G_s*G_t=G_{s+t}$ for $s,t>0$.
1. For $0<\delta\le\pi$ we have $G_t(x)\to0$ as $t\to0$, uniformly for $\delta\le|x|\le\pi$.
1. We have $|G_t(x)-1|\le\dfrac{2e^{-t}}{1-e^{-3t}}$ for all $x\in\mathbb{R}$ and $t>0$.

:::

:::{prf:proof}
(1) For $j,k\ge0$ and $\varepsilon>0$ the family of the numbers $n^{2j}|n|^ke^{-n^2\varepsilon}$ with $n\in\mathbb{Z}$ is summable, and these numbers bound the absolute values of $\partial_t^j\partial_x^k(e^{-n^2t}e^{inx})$ for $t\ge\varepsilon$. So the series can be differentiated term by term ({prf:ref}`thm-integrals-with-parameter`, for the counting measure on $\mathbb{Z}$), and the sums are continuous. Each term satisfies the heat equation.

(2) We use {prf:ref}`lem-theta-poisson`(1) with $\frac\pi t$ in place of $t$ and $\frac x{2\pi}$ in place of $x$. It gives
$$
\sum_{m\in\mathbb{Z}}e^{-\pi^2(m+\frac x{2\pi})^2/t}=\sqrt{\frac t\pi}\,\sum_{n\in\mathbb{Z}}e^{-n^2t}\,e^{inx},
$$
and $\pi^2(m+\frac x{2\pi})^2=\frac14(x+2\pi m)^2$. We replace $m$ by $-m$, and we note that $2\pi h_t(x)=\sqrt{\frac\pi t}\,e^{-x^2/(4t)}$.

(3) The positivity follows from (2). By {prf:ref}`thm-uniqueness-fourier-coefficients`(2) the coefficients of $G_t$ are $e^{-n^2t}$. So the mean value is $1$, and $G_s*G_t$ has the coefficients $e^{-n^2(s+t)}$ ({prf:ref}`prop-convolution-periodic-functions`(2)) and is a continuous function with the same coefficients as $G_{s+t}$.

(4) For $\delta\le|x|\le\pi$ and $m\in\mathbb{Z}$ we have $|x-2\pi m|\ge\delta$ and $|x-2\pi m|\ge\pi|m|$, so $(x-2\pi m)^2\ge\frac12(\delta^2+\pi^2m^2)$. By (2) we get for $0<t\le1$
$$
G_t(x)\le\sqrt{\frac\pi t}\;e^{-\delta^2/(8t)}\sum_{m\in\mathbb{Z}}e^{-\pi^2m^2/8},
$$
and the right-hand side tends to $0$ as $t\to0$.

(5) For $n\ge1$ we have $n^2\ge1+3(n-1)$, so $|G_t(x)-1|\le2\sum_{n\ge1}e^{-n^2t}\le2e^{-t}\sum_{n\ge1}e^{-3(n-1)t}$.
:::

## The initial value problem on the circle

:::{prf:theorem} The heat equation on the circle
:label: thm-heat-equation-circle

Let $f\in L^1(\mathbb{T})$. For $x\in\mathbb{R}$ and $t>0$ let
$$
u(x,t)=\sum_{n\in\mathbb{Z}}\hat f(n)\,e^{-n^2t}\,e^{inx}=(f*G_t)(x)=\int_{-\infty}^\infty h_t(x-y)\,f(y)\,dy.
$$

1. The three expressions are equal. The function $u$ is infinitely differentiable on $\mathbb{R}\times(0,\infty)$, the series can be differentiated term by term any number of times, and $u$ is a periodic solution of the heat equation. We have $u(s+t)=u(s)*G_t$ for $s,t>0$.
1. If $f$ is continuous, then $u(t)\to f$ uniformly as $t\to0$. So $u$ and the values $u(x,0)=f(x)$ form a continuous function on $\mathbb{R}\times[0,\infty)$.
1. If $1\le p<\infty$ and $f\in L^p(\mathbb{T})$, then $\|u(t)\|_p\le\|f\|_p$ for $t>0$, and $\|u(t)-f\|_p\to0$ as $t\to0$.
1. For almost every $x$ we have $u(x,t)\to f(x)$ as $t\to0$. If the limits $f(x+)$ and $f(x-)$ exist, then $u(x,t)\to\frac12\bigl(f(x+)+f(x-)\bigr)$.
1. (Uniqueness) If $v$ is a periodic solution of the heat equation on $\mathbb{R}\times(0,\infty)$ with $\|v(t)-f\|_1\to0$ as $t\to0$, then $v=u$.

:::

:::{prf:proof}
(1) The partial sums of the series for $G_t$ converge uniformly, so {prf:ref}`prop-convolution-periodic-functions`(2) gives the equality of the first two expressions. By {prf:ref}`thm-periodic-heat-kernel`(2) the second one is
$$
\begin{aligned}
\frac1{2\pi}\int_{-\pi}^\pi f(y)\,G_t(x-y)\,dy&=\sum_{m\in\mathbb{Z}}\int_{-\pi}^\pi h_t(x-y-2\pi m)\,f(y)\,dy\\
&=\int_{-\infty}^\infty h_t(x-y)\,f(y)\,dy,
\end{aligned}
$$
where the sum and the integral can be interchanged by Tonelli's theorem ({prf:ref}`thm-tonelli`), applied to $|f|$. The numbers $\hat f(n)$ are bounded, so the series can be differentiated term by term as in the proof of {prf:ref}`thm-periodic-heat-kernel`(1). The coefficients of $u(s)$ are $\hat f(n)e^{-n^2s}$, so $u(s)*G_t=u(s+t)$ by the formula for the data $u(s)$.

(2) and (3) Let $\nu_t$ be the probability measure $\frac1{2\pi}G_t(y)\,dy$ on $[-\pi,\pi]$. By {prf:ref}`thm-periodic-heat-kernel`(4) we have $\nu_t(\{y:|y|\ge\delta\})\to0$ as $t\to0$ for every $\delta\in(0,\pi]$. So $\int H\,d\nu_t\to0$ for every bounded measurable function $H\ge0$ on $[-\pi,\pi]$ with $H(y)\to0$ as $y\to0$. We have $u(x,t)-f(x)=\int(f(x-y)-f(x))\,d\nu_t(y)$. For continuous $f$ we get $\|u(t)-f\|_\infty\le\int\|f_{-y}-f\|_\infty\,d\nu_t(y)$, and this tends to $0$, because $f$ is uniformly continuous. For $f\in L^p(\mathbb{T})$ Hölder's inequality ({prf:ref}`thm-hoelder-inequality-integrals`) and Tonelli's theorem give $\|u(t)-f\|_p^p\le\int\|f_{-y}-f\|_p^p\,d\nu_t(y)$, and this tends to $0$ by {prf:ref}`prop-convolution-periodic-functions`(3). In the same way $\|u(t)\|_p^p\le\int\|f_{-y}\|_p^p\,d\nu_t(y)=\|f\|_p^p$.

(4) By the periodicity we may assume $|x|\le\pi$. Let $F$ be equal to $f$ on $[-3\pi,3\pi]$ and to $0$ elsewhere. This function is integrable on $\mathbb{R}$. If $|y|>3\pi$, then $|x-y|>2\pi$. So
$$
\begin{aligned}
\Bigl|u(x,t)-\int_{-\infty}^\infty h_t(x-y)\,F(y)\,dy\Bigr|&\le\int_{|x-y|>2\pi}h_t(x-y)\,|f(y)|\,dy\\
&\le2\sum_{k=1}^\infty h_t(2\pi k)\cdot2\pi\,\|f\|_1.
\end{aligned}
$$
The last expression tends to $0$ as $t\to0$, and $\int h_t(x-y)F(y)\,dy\to F(x)$ for almost every $x$ by {prf:ref}`thm-heat-equation-integrable-data`(3). This is the first claim. For the second one let $c=\frac12(f(x+)+f(x-))$. Since $G_t$ is even,
$$
u(x,t)-c=\frac1{2\pi}\int_0^\pi\bigl(f(x+y)+f(x-y)-2c\bigr)\,G_t(y)\,dy.
$$
Let $\varepsilon>0$, and let $\delta\in(0,\pi]$ be such that $|f(x+y)+f(x-y)-2c|\le\varepsilon$ for $0<y<\delta$. The part of the integral over $(0,\delta)$ contributes at most $\varepsilon$, and the rest tends to $0$ by {prf:ref}`thm-periodic-heat-kernel`(4).

(5) Let $c_n(t)=\frac1{2\pi}\int_{-\pi}^\pi v(x,t)e^{-inx}\,dx$. By {prf:ref}`thm-integrals-with-parameter`(2) and by {prf:ref}`prop-rules-for-fourier-coefficients`(5), applied twice,
$$
c_n'(t)=\frac1{2\pi}\int_{-\pi}^\pi\partial_x^2v(x,t)\,e^{-inx}\,dx=-n^2c_n(t).
$$
So $c_n(t)=e^{-n^2(t-s)}c_n(s)$ for $0<s<t$. As $s\to0$, we have $|c_n(s)-\hat f(n)|\le\|v(s)-f\|_1\to0$. So $c_n(t)=e^{-n^2t}\hat f(n)$, and the continuous functions $v(t)$ and $u(t)$ have the same Fourier coefficients. They are equal by {prf:ref}`thm-uniqueness-fourier-coefficients`(1).
:::

If $f$ is continuous and $v$ is a continuous periodic function on $\mathbb{R}\times[0,\infty)$ that solves the heat equation for $t>0$ and is equal to $f$ for $t=0$, then $v(t)\to f$ uniformly, and (5) gives $v=u$. No condition of growth is needed here, in contrast to the heat equation on the line ([](#sec-heat-equation)). The factors $e^{-n^2t}$ are a third method of summation for Fourier series, besides the means on [](#sec-summability-fourier-series).

:::{prf:proposition} Bounds and positivity
:label: prop-heat-circle-positivity

Let $f\in L^1(\mathbb{T})$ be real-valued, and let $u$ be the solution of {prf:ref}`thm-heat-equation-circle`.

1. If $a\le f\le b$ almost everywhere with real numbers $a$ and $b$, then $a\le u\le b$. If moreover $f$ is not equal almost everywhere to a constant function, then $a<u(x,t)<b$ for all $x\in\mathbb{R}$ and $t>0$.
1. If $f\ge0$ almost everywhere and $f$ is not equal to $0$ almost everywhere, then $u(x,t)>0$ for all $x\in\mathbb{R}$ and $t>0$.

:::

:::{prf:proof}
By {prf:ref}`thm-periodic-heat-kernel`(3) the number $u(x,t)$ is the mean value of $f$ for the probability measure $\frac1{2\pi}G_t(x-y)\,dy$ on $(-\pi,\pi]$, whose density is positive. If $f\ge0$ and $u(x,t)=0$ for one point $(x,t)$, then $f=0$ almost everywhere. This is (2), and (1) follows by applying it to $f-a$ and $b-f$.
:::

So a local disturbance has an effect at once at all points of the circle. The kernel $G_t$ has no zeros, however small $t$ is.

:::{prf:proposition} Decay for large times, and smoothing
:label: prop-heat-circle-decay

Let $f\in L^1(\mathbb{T})$, let $u$ be the solution of {prf:ref}`thm-heat-equation-circle`, let $m=\frac1{2\pi}\int_{-\pi}^\pi f\,dx$, and let $t>0$.

1. We have $\frac1{2\pi}\int_{-\pi}^\pi u(x,t)\,dx=m$ and $|u(x,t)-m|\le\dfrac{2e^{-t}}{1-e^{-3t}}\,\|f-m\|_1$ for all $x\in\mathbb{R}$.
1. If $f\in L^2(\mathbb{T})$, then $\|u(t)-m\|_2\le e^{-t}\,\|f-m\|_2$. Equality holds if and only if $f(x)=m+ae^{ix}+be^{-ix}$ for almost every $x$, with numbers $a,b\in\mathbb{C}$.
1. If $f\in L^2(\mathbb{T})$ and $k\ge1$, then $\|\partial_x^ku(t)\|_2\le\bigl(\frac k{2et}\bigr)^{k/2}\,\|f\|_2$.
1. Let $g\in L^2(\mathbb{T})$ and $T>0$. There is $f\in L^2(\mathbb{T})$ with $u(T)=g$ if and only if $\sum_ne^{2n^2T}|\hat g(n)|^2<\infty$, and then $f$ is unique.

:::

:::{prf:proof}
The function $u(t)$ has the coefficients $e^{-n^2t}\hat f(n)$, and $m=\hat f(0)$.

(1) The mean value is the coefficient for $n=0$. The function $u(t)-m$ is the convolution of $f-m$ with $G_t$, and also with $G_t-1$, because the mean value of $f-m$ is $0$. So the bound follows from {prf:ref}`thm-periodic-heat-kernel`(5).

(2) By Parseval's identity ({prf:ref}`thm-parseval-fourier-series`(2))
$$
\|u(t)-m\|_2^2=\sum_{n\ne0}e^{-2n^2t}|\hat f(n)|^2\le e^{-2t}\sum_{n\ne0}|\hat f(n)|^2=e^{-2t}\,\|f-m\|_2^2,
$$
with equality if and only if $\hat f(n)=0$ for $|n|\ge2$.

(3) The function $\partial_x^ku(t)$ has the coefficients $(in)^ke^{-n^2t}\hat f(n)$. For $s\ge0$ the function $s^ke^{-s^2t}$ is largest for $s^2=\frac k{2t}$, with the value $(\frac k{2et})^{k/2}$. So the claim follows from Parseval's identity.

(4) We have $u(T)=g$ if and only if $\hat f(n)=e^{n^2T}\hat g(n)$ for all $n$. There is $f\in L^2(\mathbb{T})$ with these coefficients if and only if they are square summable, and it is unique ({prf:ref}`thm-parseval-fourier-series`(3)).
:::

The rate $e^{-t}$ in (2) is the rate that belongs to the constant in Wirtinger's inequality ({prf:ref}`thm-wirtinger-inequality`). By (4) the heat equation cannot be solved backwards in time for most data. For example, a continuous function that is not infinitely differentiable is not the value of a solution at a positive time.

## The heat equation on an interval

:::{prf:theorem} Rod with ends at temperature zero, and insulated rod
:label: thm-heat-equation-interval-reflection

Let $\ell>0$ and $f\in C([0,\ell])$. For $n\ge0$ let
$$
b_n=\frac2\ell\int_0^\ell f(y)\sin\frac{n\pi y}\ell\,dy,\qquad a_n=\frac2\ell\int_0^\ell f(y)\cos\frac{n\pi y}\ell\,dy.
$$

1. Let $f(0)=f(\ell)=0$. There is exactly one continuous function $u$ on $[0,\ell]\times[0,\infty)$ that solves the heat equation on $(0,\ell)\times(0,\infty)$ with $u(x,0)=f(x)$ for $0\le x\le\ell$ and $u(0,t)=u(\ell,t)=0$ for $t>0$. It is
   $$
   \begin{aligned}
   u(x,t)&=\sum_{n=1}^\infty b_n\,e^{-(n\pi/\ell)^2t}\,\sin\frac{n\pi x}\ell\\
   &=\int_0^\ell\sum_{m\in\mathbb{Z}}\bigl(h_t(x-y-2m\ell)-h_t(x+y-2m\ell)\bigr)\,f(y)\,dy.
   \end{aligned}
   $$
1. There is exactly one continuous function $u$ on $[0,\ell]\times[0,\infty)$ whose derivatives $\partial_xu$, $\partial_x^2u$, and $\partial_tu$ exist and are continuous on $[0,\ell]\times(0,\infty)$, and which satisfies the heat equation there with $u(x,0)=f(x)$ for $0\le x\le\ell$ and $\partial_xu(0,t)=\partial_xu(\ell,t)=0$ for $t>0$. It is
   $$
   \begin{aligned}
   u(x,t)&=\frac{a_0}2+\sum_{n=1}^\infty a_n\,e^{-(n\pi/\ell)^2t}\,\cos\frac{n\pi x}\ell\\
   &=\int_0^\ell\sum_{m\in\mathbb{Z}}\bigl(h_t(x-y-2m\ell)+h_t(x+y-2m\ell)\bigr)\,f(y)\,dy.
   \end{aligned}
   $$
1. Let $\|\cdot\|$ be the norm of $L^2((0,\ell))$. In (1) we have $\|u(t)\|\le e^{-(\pi/\ell)^2t}\,\|f\|$. In (2) we have $\|u(t)-m\|\le e^{-(\pi/\ell)^2t}\,\|f-m\|$, where $m=\frac1\ell\int_0^\ell f\,dy$.

In both cases $u$ is infinitely differentiable on $[0,\ell]\times(0,\infty)$, and the series can be differentiated term by term for $t>0$.
:::

:::{prf:proof}
If $u$ solves the heat equation, then so does the function $(\xi,\tau)\mapsto u(\frac{\ell\xi}\pi,\frac{\ell^2\tau}{\pi^2})$. So we may assume $\ell=\pi$. For the integrals we note that $\frac\ell\pi\,h_t(\frac{\ell\xi}\pi)=h_\tau(\xi)$ for $t=\frac{\ell^2\tau}{\pi^2}$.

(1) *Existence.* Let $F$ be the odd extension of $f$ to $[-\pi,\pi]$, continued as a periodic function. It is continuous, because $f(0)=f(\pi)=0$. By {prf:ref}`prop-rules-for-fourier-coefficients`(4) we have $S_NF(x)=\sum_{n=1}^Nb_n\sin nx$. So the solution of {prf:ref}`thm-heat-equation-circle` for the data $F$ is $u(x,t)=\sum_{n\ge1}b_ne^{-n^2t}\sin nx$. It is continuous on $\mathbb{R}\times[0,\infty)$, and it is $0$ for $x=0$ and for $x=\pi$. The integral over $\mathbb{R}$ in {prf:ref}`thm-heat-equation-circle` is the sum over $m\in\mathbb{Z}$ of the integrals over $[2\pi m-\pi,2\pi m+\pi]$, and
$$
\int_{2\pi m-\pi}^{2\pi m+\pi}h_t(x-y)\,F(y)\,dy=\int_0^\pi\bigl(h_t(x-y-2\pi m)-h_t(x+y-2\pi m)\bigr)\,f(y)\,dy.
$$
*Uniqueness.* The difference of two solutions is $0$ for $t=0$ and at the ends of the interval. So it is $0$ by {prf:ref}`cor-parabolic-comparison`(2), applied to its real and to its imaginary part on $(0,\pi)\times(0,T]$ for every $T>0$.

(2) *Existence.* We proceed in the same way with the even extension $F$ of $f$, which is continuous. The solution on the circle is $u(x,t)=\frac{a_0}2+\sum_{n\ge1}a_ne^{-n^2t}\cos nx$, and $\partial_xu$ is $0$ for $x=0$ and for $x=\pi$. In the integral the sign of the second term is $+$. *Uniqueness.* Let $u$ be a solution, and let $v(x,t)$ be its extension to $\mathbb{R}\times[0,\infty)$ that is even and periodic in $x$. Since $\partial_xu=0$ at both ends, $\partial_xv$ exists and is continuous for $t>0$. It is the odd periodic extension of $\partial_xu$. The function $\partial_x^2v$ is the even periodic extension of $\partial_x^2u$, and it is continuous. So $v$ is a periodic solution of the heat equation, and $v(t)\to F$ uniformly as $t\to0$. By {prf:ref}`thm-heat-equation-circle`(5) it is the solution that we have constructed.

(3) The mean value of the odd extension is $0$, and that of the even extension is $m$. The squares of the norms on $(-\pi,\pi)$ are twice those on $(0,\pi)$. So the claims follow from {prf:ref}`prop-heat-circle-decay`(2).
:::

For square integrable initial values the same series are studied on [](#sec-heat-equation-bounded-domains) ({prf:ref}`ex-heat-equation-interval` and {prf:ref}`thm-neumann-heat-equation`), where the solutions are weak solutions.

:::{prf:corollary} Constant temperatures at the ends
:label: cor-heat-interval-constant-boundary-values

Let $\ell>0$, let $f\in C([0,\ell])$, and let $w(x)=f(0)+\frac x\ell\,(f(\ell)-f(0))$. There is exactly one continuous function $u$ on $[0,\ell]\times[0,\infty)$ that solves the heat equation on $(0,\ell)\times(0,\infty)$ with $u(x,0)=f(x)$ for $0\le x\le\ell$ and with $u(0,t)=f(0)$ and $u(\ell,t)=f(\ell)$ for $t>0$. It is $u=w+v$, where $v$ is the solution of {prf:ref}`thm-heat-equation-interval-reflection`(1) for the initial values $f-w$. As $t\to\infty$, we have $u(t)\to w$ uniformly on $[0,\ell]$.
:::

:::{prf:proof}
The function $w$ does not depend on $t$, and $w''=0$. So $u$ solves the problem if and only if $u-w$ solves the problem of {prf:ref}`thm-heat-equation-interval-reflection`(1) for $f-w$, which is $0$ at both ends. The coefficients $b_n$ of $f-w$ satisfy $|b_n|\le2\sup|f-w|$. Therefore $|v(x,t)|\le2\sup|f-w|\sum_{n\ge1}e^{-n(\pi/\ell)^2t}$, and this tends to $0$ as $t\to\infty$.
:::

:::{prf:example} Two halves with the temperatures $1$ and $-1$
:label: ex-heat-circle-square-wave

Let $q$ be the square wave of {prf:ref}`ex-classical-fourier-series`(2), so $q=1$ on $(0,\pi)$ and $q=-1$ on $(-\pi,0)$.

1. The solution for the data $q$ is
   $$
   u(x,t)=\frac4\pi\sum_{k=0}^\infty e^{-(2k+1)^2t}\,\frac{\sin(2k+1)x}{2k+1},
   $$
   and $-1<u(x,t)<1$ for all $x$ and all $t>0$.
1. For $y\in\mathbb{R}$ we have $u(y\sqrt t,t)\to\dfrac2{\sqrt\pi}\displaystyle\int_0^{y/2}e^{-s^2}\,ds$ as $t\to0$. So $u$ has no limit at the point $(0,0)$, although $u(0,t)=0$ for all $t>0$.

:::

:::{prf:proof}
(1) The coefficients are in {prf:ref}`ex-classical-fourier-series`(2), and the bounds are in {prf:ref}`prop-heat-circle-positivity`(1).

(2) The substitution of $\sqrt t\,z$ for the variable of integration in {prf:ref}`thm-heat-equation-circle` gives
$$
u(y\sqrt t,t)=\int_{-\infty}^\infty h_1(y-z)\,q(\sqrt t\,z)\,dz.
$$
As $t\to0$, the factor $q(\sqrt t\,z)$ tends to $1$ for $z>0$ and to $-1$ for $z<0$. By dominated convergence ({prf:ref}`thm-dominated-convergence`) the integral tends to
$$
\int_0^\infty\bigl(h_1(y-z)-h_1(y+z)\bigr)\,dz=\int_{-y}^yh_1(z)\,dz=\frac1{\sqrt\pi}\int_0^ye^{-z^2/4}\,dz,
$$
and the substitution $z=2s$ gives the formula. The limit depends on $y$, so $u$ has no limit at $(0,0)$.
:::

So the solution does not overshoot the values $\pm1$, although every partial sum of high order of the Fourier series of $q$ does ({prf:ref}`thm-gibbs-phenomenon`). The factors $e^{-n^2t}$ remove the Gibbs phenomenon.

% history

Fourier's work on the conduction of heat is the origin of the series that have his name. His book
on the subject was published in 1822 (the text after Definition 8.9 of {cite}`Rudin1976`), and
Grafakos writes that it was this work that led to the systematic study of trigonometric series
(Historical Notes to Chapter 3, p. 239 of {cite}`Grafakos2014Classical`).

Grafakos treats the heat equation on the torus of any dimension for infinitely differentiable
periodic data, with the heat kernel as a Fourier series and with uniqueness by the differential
equation for each coefficient (Section 4.4.2 of {cite}`Grafakos2014Classical`). This is the method
of the uniqueness proof given here. He obtains the kernel as a sum of translates by Poisson's
summation formula, and concludes that the solution tends to the initial value (p. 297 of
{cite}`Grafakos2014Classical`). The limit for large times and the formula $G_s*G_t=G_{s+t}$ are
exercises in his book (Exercises 4.4.1 and 4.4.2, p. 298 of {cite}`Grafakos2014Classical`). Han
solves the problem on an interval by separation of variables for square integrable initial values,
and for continuously differentiable ones up to the time $0$. He notes that the case of continuous
initial values leads to the pointwise convergence of Fourier series, which he does not pursue
(Section 3.3.2, pp. 75–81 of {cite}`Han2011`). On this page that case follows from the positivity
of the kernel. The method of reflection appears in Han's book for the wave equation (Section 6.1,
pp. 208 and 211 of {cite}`Han2011`). The proofs of {prf:ref}`prop-heat-circle-positivity`,
{prf:ref}`cor-heat-interval-constant-boundary-values`, and {prf:ref}`ex-heat-circle-square-wave`
were written for this page, and no source was consulted for these statements.

% formalisation-note

The heat kernel of the circle is in Mathlib, up to a change of variables, as a kernel for the Hurwitz zeta function, with the formula of {prf:ref}`thm-periodic-heat-kernel`(2) as its functional equation, in `Mathlib/NumberTheory/LSeries/HurwitzZetaEven.lean` (by David Loeffler). Tau Ceti (by the Tau Ceti contributors) has the solutions on the line for bounded initial values in the folder `TauCeti/Analysis/PDE/HeatKernel`, and there the heat semigroup of a torus, as an operator on families of Fourier coefficients, in `Torus.lean`. It has the kernel of the circle as the density of the wrapped normal distribution, in `TauCeti/Probability/Distributions/WrappedNormal/Density.lean`, and the uniqueness of classical solutions on a compact set with given initial and boundary values, in `TauCeti/Analysis/PDE/MaximumPrinciple/Parabolic/Basic.lean`. Weak solutions on an interval are expanded in sine functions in `TauCeti/Analysis/PDE/Parabolic/SineSeries.lean`. The rate of convergence on the circle, uniqueness for integrable data, and the formulas for the classical solutions on an interval were not found in Mathlib or Tau Ceti at the commits linked here.
