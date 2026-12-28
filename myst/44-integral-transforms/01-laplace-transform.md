---
description: "The Laplace transform turns derivatives and convolutions into products, and so linear differential equations with constant coefficients into algebraic equations."
---

(sec-laplace-transform)=
# The Laplace transform

The Laplace transform of a function $f$ on the half-line $(0,\infty)$ is the function $s\mapsto\int_0^\infty e^{-st}f(t)\,dt$ of a complex variable $s$. For example, the Laplace transform of the constant function $1$ is $\frac1s$ for
$\operatorname{Re}s>0$, and the Laplace transform of $e^{at}$ is $\frac1{s-a}$ for $\operatorname{Re}s>\operatorname{Re}a$. The transform turns derivatives into products with $s$, and convolutions into products. So it turns linear
differential equations with constant coefficients into algebraic equations.

This page contains:

- the half-plane of convergence ({prf:ref}`prop-laplace-half-plane`), on which the transform is holomorphic ({prf:ref}`thm-laplace-holomorphic`), and the transforms of powers, exponential functions, sine, and cosine
   ({prf:ref}`prop-laplace-powers`);
- the transforms of derivatives ({prf:ref}`thm-laplace-derivative`) and of convolutions ({prf:ref}`thm-laplace-convolution`);
- the uniqueness theorem ({prf:ref}`thm-laplace-uniqueness`), and two formulas for the inverse of the transform ({prf:ref}`thm-laplace-inversion` and {prf:ref}`thm-post-widder`);
- the relation between the behaviour of a function at $0$ or at infinity and that of its transform ({prf:ref}`thm-laplace-abelian` and {prf:ref}`thm-watson-lemma`), and Landau's theorem on the abscissa of convergence
   ({prf:ref}`thm-landau-laplace`);
- Laplace transforms of measures ({prf:ref}`thm-laplace-measures-uniqueness`), and Bernstein's theorem, which says that they are the completely monotone functions ({prf:ref}`thm-bernstein-completely-monotone`).

**Conventions.** Functions on $(0,\infty)$ have values in $\mathbb{C}$ and are measurable for the Borel sets, and “almost everywhere” refers to Lebesgue measure. Integrals are Lebesgue integrals. So the integrals of complex functions on this page converge
absolutely, although the Laplace transform is sometimes defined with limits $\lim_{R\to\infty}\int_0^R$ that need not converge absolutely. For $\operatorname{Re}s>0$ let $\log s$ be the logarithm of $s$ whose imaginary part $\arg s$ is in $(-\frac\pi2,\frac\pi2)$, and let
$s^w=e^{w\log s}$ for $w\in\mathbb{C}$. This function of $s$ is holomorphic, and for $s>0$ it is the usual power. The set $\mathbb{N}$ contains $0$.

(sec-laplace-definition-rules)=
## Definition and rules

:::{prf:definition} Laplace transform
:label: def-laplace-transform

Let $f\colon(0,\infty)\to\mathbb{C}$ be measurable. Let $D(f)$ be the set of all $s\in\mathbb{C}$ such that the function $t\mapsto e^{-st}f(t)$ is integrable on $(0,\infty)$. The *Laplace transform* of $f$ is the function
$\mathcal L f\colon D(f)\to\mathbb{C}$ with
$$
\mathcal Lf(s)=\int_0^\infty e^{-st}f(t)\,dt.
$$
The *abscissa of absolute convergence* of $f$ is $\sigma(f)=\inf\{\operatorname{Re}s:s\in D(f)\}\in[-\infty,\infty]$, where $\inf\varnothing=\infty$.
:::

Functions that are equal almost everywhere have the same Laplace transform. We also write $\mathcal L$ in front of a formula for $f(t)$.

:::{prf:proposition} Half-plane of convergence
:label: prop-laplace-half-plane

Let $f\colon(0,\infty)\to\mathbb{C}$ be measurable.

1. If $s_0\in D(f)$ and $\operatorname{Re}s\ge\operatorname{Re}s_0$, then $s\in D(f)$. So $D(f)$ contains all $s$ with $\operatorname{Re}s>\sigma(f)$ and no $s$ with $\operatorname{Re}s<\sigma(f)$.
1. Let $f$ be integrable on $(0,T)$ for every $T>0$, and suppose that there are real numbers $M$, $c$, and $T_0>0$ with $|f(t)|\le Me^{ct}$ for all $t\ge T_0$. Then $\sigma(f)\le c$.
:::

:::{prf:proof}
(1) For $t>0$ we have $|e^{-st}f(t)|=e^{-t\operatorname{Re}s}|f(t)|\le e^{-t\operatorname{Re}s_0}|f(t)|=|e^{-s_0t}f(t)|$. (2) Let $\operatorname{Re}s>c$. The function $|e^{-st}|$ is bounded on $(0,T_0)$, so $e^{-st}f(t)$ is integrable there. For $t\ge T_0$ its absolute value is at most
$Me^{-(\operatorname{Re}s-c)t}$.
:::

For example, $D(f)=\varnothing$ for $f(t)=e^{t^2}$, and $D(f)=\mathbb{C}$ for $f(t)=e^{-t^2}$.

:::{prf:proposition} Rules
:label: prop-laplace-rules

Let $f,g\colon(0,\infty)\to\mathbb{C}$ be measurable.

1. If $s\in D(f)\cap D(g)$ and $a,b\in\mathbb{C}$, then $s\in D(af+bg)$ and $\mathcal L(af+bg)(s)=a\,\mathcal Lf(s)+b\,\mathcal Lg(s)$.
1. Let $a\in\mathbb{C}$ and $h(t)=e^{at}f(t)$. Then $D(h)=a+D(f)$ and $\mathcal Lh(s)=\mathcal Lf(s-a)$.
1. Let $c>0$ and $h(t)=f(ct)$. Then $D(h)=c\,D(f)$ and $\mathcal Lh(s)=\frac1c\,\mathcal Lf(\frac sc)$.
1. Let $a\ge0$, and let $h(t)=f(t-a)$ for $t>a$ and $h(t)=0$ for $0<t\le a$. Then $D(h)=D(f)$ and $\mathcal Lh(s)=e^{-as}\,\mathcal Lf(s)$.
:::

:::{prf:proof}
Part (1) is clear. The other parts follow from $e^{-st}e^{at}=e^{-(s-a)t}$, from the substitution $u=ct$, and from the substitution $u=t-a$.
:::

:::{prf:theorem} The transform is holomorphic
:label: thm-laplace-holomorphic

Let $f\colon(0,\infty)\to\mathbb{C}$ be measurable with $\sigma(f)<\infty$. Then $\mathcal Lf$ is holomorphic on the open set of all $s$ with $\operatorname{Re}s>\sigma(f)$. For $n\in\mathbb{N}$ and all such $s$ the function
$t\mapsto t^ne^{-st}f(t)$ is integrable on $(0,\infty)$, and
$$
(\mathcal Lf)^{(n)}(s)=\int_0^\infty(-t)^n\,e^{-st}f(t)\,dt.
$$
:::

:::{prf:proof}
Let $\operatorname{Re}s_0>\sigma(f)$. We choose real numbers $c>\sigma(f)$ and $\eta>0$ with $\operatorname{Re}s_0>c+2\eta$. For $|s-s_0|<\eta$ and $t>0$
$$
\Bigl|\frac{\partial}{\partial s}\,e^{-st}f(t)\Bigr|=t\,e^{-t\operatorname{Re}s}\,|f(t)|\le t\,e^{-\eta t}\,e^{-ct}|f(t)|\le\frac1{e\eta}\,e^{-ct}|f(t)|.
$$
The right-hand side is integrable, because $c\in D(f)$. By {prf:ref}`thm-integrals-with-parameter`(2) $\mathcal Lf$ is differentiable on the disc, and its derivative is the Laplace transform of the function $-tf(t)$. The estimate also shows that
$\sigma(-tf(t))\le\sigma(f)$. So the statement follows by induction on $n$.
:::

:::{prf:proposition} Transforms of elementary functions
:label: prop-laplace-powers

The following formulas hold.

1. Let $\alpha\in\mathbb{C}$ with $\operatorname{Re}\alpha>0$. For $\operatorname{Re}s>0$ we have $\mathcal L(t^{\alpha-1})(s)=\Gamma(\alpha)\,s^{-\alpha}$.
1. Let $n\in\mathbb{N}$ and $a\in\mathbb{C}$. For $\operatorname{Re}s>\operatorname{Re}a$ we have $\mathcal L(t^ne^{at})(s)=\dfrac{n!}{(s-a)^{n+1}}$.
1. Let $\omega\in\mathbb{C}$. For $\operatorname{Re}s>|\operatorname{Im}\omega|$ we have $\mathcal L(\cos\omega t)(s)=\dfrac s{s^2+\omega^2}$ and $\mathcal L(\sin\omega t)(s)=\dfrac\omega{s^2+\omega^2}$.
:::

:::{prf:proof}
(1) The function $|t^{\alpha-1}|=t^{\operatorname{Re}\alpha-1}$ is integrable on $(0,T)$ for all $T>0$, and for every $c>0$ it is at most $e^{ct}$ for all large $t$. So $\sigma(t^{\alpha-1})\le0$ by {prf:ref}`prop-laplace-half-plane`. For real $s>0$ the substitution $u=st$ gives
$$
\int_0^\infty e^{-st}t^{\alpha-1}\,dt=s^{-\alpha}\int_0^\infty e^{-u}u^{\alpha-1}\,du=\Gamma(\alpha)\,s^{-\alpha}.
$$
Both sides are holomorphic functions of $s$ for $\operatorname{Re}s>0$ ({prf:ref}`thm-laplace-holomorphic`), so they agree there by the identity theorem ({prf:ref}`thm-identity-theorem`).

(2) By (1) for $\alpha=n+1$ and {prf:ref}`prop-gamma-factorial`, the transform of $t^n$ is $n!\,s^{-n-1}$. The factor $e^{at}$ is treated by {prf:ref}`prop-laplace-rules`(2).

(3) We have $\cos\omega t=\frac12(e^{i\omega t}+e^{-i\omega t})$ and $\sin\omega t=\frac1{2i}(e^{i\omega t}-e^{-i\omega t})$. So the transforms are $\frac12(\frac1{s-i\omega}+\frac1{s+i\omega})$ and $\frac1{2i}(\frac1{s-i\omega}-\frac1{s+i\omega})$ by (2).
:::

:::{prf:theorem} Transform of a derivative
:label: thm-laplace-derivative

Let $f\colon[0,\infty)\to\mathbb{C}$ be continuous, and continuously differentiable on $(0,\infty)$. If $s\in D(f)\cap D(f')$, then
$$
\mathcal L(f')(s)=s\,\mathcal Lf(s)-f(0).
$$
More generally, let $n\ge1$, and let $f$ be $n$ times continuously differentiable on $(0,\infty)$ such that $f,f',\dots,f^{(n-1)}$ extend to continuous functions on $[0,\infty)$, whose values at $0$ we denote by $f(0),f'(0),\dots,f^{(n-1)}(0)$. If $s$ belongs to $D(f),D(f'),\dots,D(f^{(n)})$, then
$$
\mathcal L(f^{(n)})(s)=s^n\,\mathcal Lf(s)-\sum_{k=0}^{n-1}s^{n-1-k}f^{(k)}(0).
$$
:::

:::{prf:proof}
For $0<\varepsilon<R$ integration by parts gives
$$
\int_\varepsilon^Re^{-st}f'(t)\,dt=e^{-sR}f(R)-e^{-s\varepsilon}f(\varepsilon)+s\int_\varepsilon^Re^{-st}f(t)\,dt.
$$
As $\varepsilon\to0$ and $R\to\infty$, both integrals converge, and $e^{-s\varepsilon}f(\varepsilon)\to f(0)$. So $e^{-sR}f(R)$ converges as $R\to\infty$. The limit is $0$, because $e^{-st}f(t)$ is integrable. This proves the first formula, and the second one follows by induction on $n$.
:::

:::{prf:theorem} Transform of a convolution
:label: thm-laplace-convolution

Let $f,g\colon(0,\infty)\to\mathbb{C}$ be measurable and $s\in D(f)\cap D(g)$. For almost every $t>0$ the function $u\mapsto f(u)\,g(t-u)$ is integrable on $(0,t)$. Let
$$
(f*g)(t)=\int_0^tf(u)\,g(t-u)\,du
$$
for these $t$, and $(f*g)(t)=0$ for the others. Then $s\in D(f*g)$ and $\mathcal L(f*g)(s)=\mathcal Lf(s)\,\mathcal Lg(s)$.
:::

:::{prf:proof}
Let $F(t)=e^{-st}f(t)$ and $G(t)=e^{-st}g(t)$ for $t>0$, and $F(t)=G(t)=0$ for $t\le0$. These functions are integrable on $\mathbb{R}$. By {prf:ref}`prop-young-convolution` the function $u\mapsto F(u)\,G(t-u)$ is integrable for almost every $t$, and $F*G$ is integrable on $\mathbb{R}$. For $t>0$ we have
$F(u)\,G(t-u)=e^{-st}f(u)\,g(t-u)$ if $0<u<t$, and $F(u)\,G(t-u)=0$ otherwise. So $(F*G)(t)=e^{-st}(f*g)(t)$ for almost every $t>0$, and $(F*G)(t)=0$ for $t\le0$. The function
$f*g$ is measurable, because by Tonelli's theorem ({prf:ref}`thm-tonelli`) and Fubini's theorem ({prf:ref}`thm-fubini`) the set of all $t$ with $\int|F(u)\,G(t-u)|\,du<\infty$ is a Borel set, on which $\int F(u)\,G(t-u)\,du$ is a measurable function of $t$. Hence $s\in D(f*g)$. As $\int\int|F(u)\,G(t-u)|\,dt\,du=\int|F|\,du\int|G|\,dt<\infty$, Fubini's theorem gives
$$
\begin{aligned}
&\mathcal L(f*g)(s)=\int_{\mathbb{R}}\int_{\mathbb{R}}F(u)\,G(t-u)\,du\,dt\\
&\quad =\int_{\mathbb{R}}F(u)\int_{\mathbb{R}}G(t-u)\,dt\,du=\mathcal Lf(s)\,\mathcal Lg(s).
\end{aligned}
$$
:::

(sec-laplace-uniqueness-inversion)=
## Uniqueness and inversion

:::{prf:theorem} Uniqueness theorem
:label: thm-laplace-uniqueness

Let $f,g\colon(0,\infty)\to\mathbb{C}$ be measurable, let $c\in D(f)\cap D(g)$ be real and $h>0$, and suppose that $\mathcal Lf(c+nh)=\mathcal Lg(c+nh)$ for $n=1,2,3,\dots$. Then $f=g$ almost everywhere. If $f$ and $g$ are continuous, then $f=g$.
:::

:::{prf:proof}
The function $k(t)=e^{-ct}(f(t)-g(t))$ is integrable on $(0,\infty)$, and $\int_0^\infty k(t)\,e^{-nht}\,dt=0$ for all $n\ge1$. So $\int_0^\infty k(t)\,p(e^{-ht})\,dt=0$ for every polynomial $p$ with $p(0)=0$. Let $\varphi\colon[0,1]\to\mathbb{R}$ be continuous with $\varphi(0)=0$. By the Weierstrass
approximation theorem ({prf:ref}`thm-weierstrass-approximation`) there are polynomials $p_j$ with $p_j\to\varphi$ uniformly on $[0,1]$. The polynomials $p_j-p_j(0)$ also converge uniformly to $\varphi$, and they vanish at $0$. Since $k$ is integrable, it follows that
$\int_0^\infty k(t)\,\varphi(e^{-ht})\,dt=0$.

Let $0<a<b$. There are continuous functions $\varphi_m\colon[0,1]\to[0,1]$ with $\varphi_m(0)=0$ that converge pointwise to the indicator function of the interval $(e^{-hb},e^{-ha})$. By dominated convergence ({prf:ref}`thm-dominated-convergence`) $\int_a^bk(t)\,dt=0$. The intervals $(a,b)$ with $0<a<b$ together with $\varnothing$ are closed under
finite intersections, they generate the Borel sets of $(0,\infty)$, and $(0,\infty)$ is a union of countably many of them. So $k=0$ almost everywhere ({prf:ref}`thm-functions-determined-by-integrals`(2)). Two continuous functions that are equal almost everywhere are equal.
:::

:::{prf:example} A differential equation
:label: ex-laplace-differential-equation

Let $g\colon[0,\infty)\to\mathbb{C}$ be continuous. We look for a twice continuously differentiable function $y\colon[0,\infty)\to\mathbb{C}$ with
$$
y''+y=g,\qquad y(0)=y'(0)=0.
$$
Suppose that $g$, $y$, $y'$, and $y''$ have Laplace transforms for all large real $s$. By {prf:ref}`thm-laplace-derivative` $(s^2+1)\,\mathcal Ly(s)=\mathcal Lg(s)$. So $\mathcal Ly=\mathcal L(\sin t)\,\mathcal Lg$ by {prf:ref}`prop-laplace-powers`, and this is the transform of the convolution of $\sin$ and $g$
({prf:ref}`thm-laplace-convolution`). By {prf:ref}`thm-laplace-uniqueness`
$$
y(t)=\int_0^t\sin(t-u)\,g(u)\,du.
$$
In fact this function is a solution for every continuous function $g$. Indeed,
$$
\begin{aligned}
&y(t)=\sin t\int_0^t\cos u\,g(u)\,du-\cos t\int_0^t\sin u\,g(u)\,du,\\
&y'(t)=\cos t\int_0^t\cos u\,g(u)\,du+\sin t\int_0^t\sin u\,g(u)\,du,
\end{aligned}
$$
and so $y''(t)=g(t)-y(t)$.
:::

:::{prf:theorem} Inversion on a vertical line
:label: thm-laplace-inversion

Let $f\colon(0,\infty)\to\mathbb{C}$ be measurable, let $c\in D(f)$ be real, and suppose that the function $y\mapsto\mathcal Lf(c+iy)$ is integrable on $\mathbb{R}$. Then for almost every $t>0$
$$
f(t)=\frac1{2\pi}\int_{-\infty}^\infty\mathcal Lf(c+iy)\,e^{(c+iy)t}\,dy.
$$
The formula holds at every point $t>0$ at which $f$ is continuous.
:::

:::{prf:proof}
Let $F(t)=e^{-ct}f(t)$ for $t>0$ and $F(t)=0$ for $t\le0$. Then $F\in L^1(\mathbb{R})$, and its Fourier transform is $\widehat F(y)=(2\pi)^{-1/2}\int_{\mathbb{R}}F(t)\,e^{-iyt}\,dt=(2\pi)^{-1/2}\,\mathcal Lf(c+iy)$. By the Fourier inversion theorem ({prf:ref}`thm-fourier-inversion`(2)) for almost every $t$
$$
F(t)=(2\pi)^{-1/2}\int_{-\infty}^\infty\widehat F(y)\,e^{iyt}\,dy=\frac1{2\pi}\int_{-\infty}^\infty\mathcal Lf(c+iy)\,e^{iyt}\,dy.
$$
We multiply by $e^{ct}$. The right-hand side of the formula is a continuous function of $t$ ({prf:ref}`thm-integrals-with-parameter`(1)). The set of all $t>0$ for which the formula holds is dense in $(0,\infty)$, so it contains every point at which $f$ is continuous.
:::

The assumption on $\mathcal Lf$ is not satisfied for the constant function $f=1$, because $\frac1{|c+iy|}$ is not integrable. The proof shows why: the function $F$ must agree almost everywhere with a continuous function on $\mathbb{R}$.

:::{prf:theorem} Post–Widder inversion formula
:label: thm-post-widder

Let $f\colon(0,\infty)\to\mathbb{C}$ be measurable with $\sigma(f)<\infty$, and let $f$ be continuous at the point $t>0$. Then
$$
f(t)=\lim_{n\to\infty}\frac{(-1)^n}{n!}\,\Bigl(\frac nt\Bigr)^{n+1}\,(\mathcal Lf)^{(n)}\Bigl(\frac nt\Bigr),
$$
where the expression is defined for all $n\ge1$ with $\frac nt>\sigma(f)$.
:::

:::{prf:proof}
Let $n\ge1$ with $\frac nt>\sigma(f)$. By {prf:ref}`thm-laplace-holomorphic` and the substitution $u=tv$ the expression on the right-hand side is
$$
\begin{aligned}
&\frac1{n!}\Bigl(\frac nt\Bigr)^{n+1}\int_0^\infty u^ne^{-nu/t}f(u)\,du=\int_0^\infty K_n(v)\,f(tv)\,dv,\\
&K_n(v)=\frac{n^{n+1}}{n!}\,(v\,e^{-v})^n.
\end{aligned}
$$
We have $K_n\ge0$, and $\int_0^\infty K_n(v)\,dv=1$ by {prf:ref}`prop-laplace-powers`(2). The function $v\,e^{-v}$ is strictly increasing on $[0,1]$ and strictly decreasing on $[1,\infty)$, and its maximum is $e^{-1}$. Let $0<\delta<1$. So there is $q<1$ with $v\,e^{-v}\le q\,e^{-1}$ for all $v>0$ with $|v-1|\ge\delta$.
We fix an integer $n_0\ge1$ with $\frac{n_0}t>\sigma(f)$. By {prf:ref}`thm-laplace-holomorphic` the number $C=\int_0^\infty(v\,e^{-v})^{n_0}\,|f(tv)|\,dv$ is finite. The exponential series gives $\frac{n^n}{n!}\le e^n$. So for $n\ge n_0$
$$
\begin{aligned}
&\int_{|v-1|\ge\delta}K_n(v)\,|f(tv)|\,dv\le\frac{n^{n+1}}{n!}\,(q\,e^{-1})^{n-n_0}\,C\\
&\quad \le C\,e^{n_0}\,n\,q^{n-n_0}\longrightarrow0\qquad(n\to\infty).
\end{aligned}
$$
For the constant function $1$ in place of $f$ this gives $\int_{|v-1|\ge\delta}K_n(v)\,dv\to0$. Therefore
$$
\begin{aligned}
&\Bigl|\int_0^\infty K_n(v)\,f(tv)\,dv-f(t)\Bigr|\\
&\quad \le\sup_{|v-1|<\delta}|f(tv)-f(t)|+\int_{|v-1|\ge\delta}K_n(v)\,\bigl(|f(tv)|+|f(t)|\bigr)\,dv.
\end{aligned}
$$
The last integral tends to $0$ as $n\to\infty$, and the supremum tends to $0$ as $\delta\to0$, because $f$ is continuous at $t$.
:::

This formula uses only the values of $\mathcal Lf$ and its derivatives at large real numbers.

(sec-laplace-asymptotics)=
## Behaviour of the transform

:::{prf:proposition} Decay in a half-plane
:label: prop-laplace-decay

Let $f\colon(0,\infty)\to\mathbb{C}$ be measurable, and let $c\in D(f)$ be real. For every $\varepsilon>0$ there is $R>0$ such that $|\mathcal Lf(s)|\le\varepsilon$ for all $s\in\mathbb{C}$ with $\operatorname{Re}s\ge c$ and $|s|\ge R$.
:::

:::{prf:proof}
The function $F(t)=e^{-ct}f(t)$ is integrable on $(0,\infty)$. Let $\eta>0$. By {prf:ref}`thm-density-continuous-functions` there is a continuous function $g$ on $(0,\infty)$ with compact support and $\int_0^\infty|F-g|\,dt\le\eta$. As $g$ is uniformly continuous ({prf:ref}`thm-heine-cantor`), there is a step function
$k=\sum_{j=1}^mc_j\,1_{(a_j,b_j)}$ with $c_j\in\mathbb{C}$, $0<a_j<b_j<\infty$, and $\int_0^\infty|g-k|\,dt\le\eta$. For $w=s-c\ne0$ and $\operatorname{Re}w\ge0$
$$
|\mathcal Lf(s)|=\Bigl|\int_0^\infty e^{-wt}F(t)\,dt\Bigr|\le2\eta+\Bigl|\sum_{j=1}^mc_j\,\frac{e^{-wa_j}-e^{-wb_j}}w\Bigr|\le2\eta+\frac2{|w|}\sum_{j=1}^m|c_j|.
$$
We choose $\eta=\frac\varepsilon4$. For all sufficiently large $|s|$ the last term is at most $\frac\varepsilon2$.
:::

:::{prf:theorem} Behaviour at infinity and at zero
:label: thm-laplace-abelian

Let $f\colon(0,\infty)\to\mathbb{C}$ be measurable, $\alpha>0$, and $\ell\in\mathbb{C}$.

1. Let $f$ be integrable on $(0,T)$ for every $T>0$, and let $t^{1-\alpha}f(t)\to\ell$ as $t\to\infty$. Then $\sigma(f)\le0$, and $s^\alpha\,\mathcal Lf(s)\to\Gamma(\alpha)\,\ell$ as $s\to0$ through positive real numbers.
1. Let $\sigma(f)<\infty$, and let $t^{1-\alpha}f(t)\to\ell$ as $t\to0$. Then $s^\alpha\,\mathcal Lf(s)\to\Gamma(\alpha)\,\ell$ as $s\to\infty$ through real numbers.
:::

:::{prf:proof}
In (1) $\sigma(f)\le0$ by {prf:ref}`prop-laplace-half-plane`(2). Let $g(t)=f(t)-\ell\,t^{\alpha-1}$. By {prf:ref}`prop-laplace-powers`(1) $s^\alpha\,\mathcal Lf(s)=\Gamma(\alpha)\,\ell+s^\alpha\,\mathcal Lg(s)$ for all $s>\max(0,\sigma(f))$. So we show that $s^\alpha\,\mathcal Lg(s)\to0$. Let $\varepsilon>0$.

(1) There is $T>0$ with $|g(t)|\le\varepsilon\,t^{\alpha-1}$ for all $t\ge T$. So for $s>0$
$$
s^\alpha\,|\mathcal Lg(s)|\le s^\alpha\int_0^T|g(t)|\,dt+\varepsilon\,s^\alpha\int_0^\infty e^{-st}t^{\alpha-1}\,dt=s^\alpha\int_0^T|g(t)|\,dt+\varepsilon\,\Gamma(\alpha),
$$
and the first term tends to $0$ as $s\to0$.

(2) There is $T>0$ with $|g(t)|\le\varepsilon\,t^{\alpha-1}$ for $0<t\le T$. We fix a real number $c>\max(0,\sigma(f))$. Then $c\in D(g)$, and for $s>c$
$$
s^\alpha\,|\mathcal Lg(s)|\le\varepsilon\,\Gamma(\alpha)+s^\alpha e^{-(s-c)T}\int_T^\infty e^{-ct}|g(t)|\,dt.
$$
The last term tends to $0$ as $s\to\infty$.
:::

The converse of (1) does not hold without further assumptions. For example, $s\,\mathcal L(\cos t)(s)=\frac{s^2}{s^2+1}\to0$ as $s\to0$, but $\cos t$ has no limit as $t\to\infty$.

:::{prf:theorem} Watson's lemma
:label: thm-watson-lemma

Let $f\colon(0,\infty)\to\mathbb{C}$ be measurable with $\sigma(f)<\infty$. Let $N\in\mathbb{N}$, let $0<\lambda_0<\lambda_1<\dots<\lambda_N$ be real numbers and $a_0,\dots,a_{N-1}\in\mathbb{C}$, and suppose that
$$
f(t)=\sum_{k=0}^{N-1}a_k\,t^{\lambda_k-1}+O(t^{\lambda_N-1})\qquad(t\to0).
$$
Let $0<\delta<\frac\pi2$. Then
$$
\mathcal Lf(s)=\sum_{k=0}^{N-1}a_k\,\Gamma(\lambda_k)\,s^{-\lambda_k}+O(|s|^{-\lambda_N})
$$
as $|s|\to\infty$ in the sector of all $s$ with $\operatorname{Re}s>0$ and $|\arg s|\le\frac\pi2-\delta$.
:::

:::{prf:proof}
Let $r(t)=f(t)-\sum_{k=0}^{N-1}a_k\,t^{\lambda_k-1}$. By {prf:ref}`prop-laplace-powers`(1) the difference of $\mathcal Lf(s)$ and the sum in the theorem is $\mathcal Lr(s)$ for $\operatorname{Re}s>\max(0,\sigma(f))$. There are $C,T>0$ with $|r(t)|\le C\,t^{\lambda_N-1}$ for $0<t\le T$. We fix a real number
$c>\max(0,\sigma(f))$. For $x=\operatorname{Re}s>c$
$$
\begin{aligned}
&|\mathcal Lr(s)|\le C\int_0^\infty e^{-xt}t^{\lambda_N-1}\,dt+e^{-(x-c)T}\int_T^\infty e^{-ct}|r(t)|\,dt\\
&\quad =C\,\Gamma(\lambda_N)\,x^{-\lambda_N}+C'e^{-xT}
\end{aligned}
$$
with a number $C'$ that does not depend on $s$. In the sector we have $x=|s|\cos(\arg s)\ge|s|\sin\delta$. So $x\to\infty$ as $|s|\to\infty$, and both terms are $O(|s|^{-\lambda_N})$.
:::

:::{prf:example} A divergent expansion
:label: ex-watson-divergent

For $t>0$ and $N\in\mathbb{N}$ we have $\frac1{1+t}=\sum_{k=0}^{N-1}(-1)^kt^k+(-1)^N\frac{t^N}{1+t}$. So by Watson's lemma with $\lambda_k=k+1$
$$
\int_0^\infty\frac{e^{-st}}{1+t}\,dt=\sum_{k=0}^{N-1}\frac{(-1)^k\,k!}{s^{k+1}}+O\bigl(|s|^{-N-1}\bigr)
$$
as $|s|\to\infty$ in the sectors of the theorem, for every $N$. But the series $\sum_{k=0}^\infty(-1)^kk!\,s^{-k-1}$ diverges for every $s$.
:::

:::{prf:theorem} Landau's theorem
:label: thm-landau-laplace

Let $f\colon(0,\infty)\to\mathbb{R}$ be measurable, let $T\ge0$ with $f(t)\ge0$ for almost every $t>T$, and let $\sigma(f)$ be a real number. Then there is no holomorphic function $F$ on a disc $B(\sigma(f),r)$ with $r>0$ such that $F(s)=\mathcal Lf(s)$ for all $s$ in the disc with $\operatorname{Re}s>\sigma(f)$.
:::

:::{prf:proof}
Let $\sigma=\sigma(f)$, and suppose that there is such a function $F$. Let $f_1(t)=f(t)$ for $0<t\le T$ and $f_1(t)=0$ for $t>T$. As $D(f)\ne\varnothing$, $f$ is integrable on $(0,T)$. So $D(f_1)=\mathbb{C}$, and $\mathcal Lf_1$ is holomorphic on $\mathbb{C}$. We may replace $f$ by $f-f_1$ and $F$ by $F-\mathcal Lf_1$, and this does not change $D(f)$. So we can assume that $f\ge0$
almost everywhere.

Let $b=\sigma+\frac r4$. The disc $B(b,\frac r2)$ is contained in $B(\sigma,r)$. So the Taylor series of $F$ at $b$ converges to $F$ on $B(b,\frac r2)$ ({prf:ref}`thm-holomorphic-analytic`), and in particular at the point $x=\sigma-\frac r8$. The functions $F$ and $\mathcal Lf$ agree near $b$. So by {prf:ref}`thm-laplace-holomorphic`
$$
F(x)=\sum_{n=0}^\infty\frac{(x-b)^n}{n!}\,(\mathcal Lf)^{(n)}(b)=\sum_{n=0}^\infty\int_0^\infty\frac{((b-x)\,t)^n}{n!}\,e^{-bt}f(t)\,dt.
$$
All the integrands are nonnegative. By the monotone convergence theorem ({prf:ref}`thm-integral-monotone-convergence`) the sum is $\int_0^\infty e^{(b-x)t}e^{-bt}f(t)\,dt=\int_0^\infty e^{-xt}f(t)\,dt$, and this integral is finite. So $x\in D(f)$, which contradicts $x<\sigma$.
:::

So let $f$ be as in the theorem, but let only $\sigma(f)<\infty$ be known. If $\mathcal Lf$ extends to a holomorphic function on an open set that contains $\{s\in\mathbb{C}:\operatorname{Re}s>\sigma(f)\}$ and the real interval $(\sigma_0,\infty)$, then $\sigma(f)\le\sigma_0$. The next example shows that the assumption on the sign of $f$ is necessary.

:::{prf:example} A transform that extends to the plane
:label: ex-laplace-entire-extension

Let $f(t)=e^t\sin(e^t)$. The substitution $u=e^t$ gives $\int_0^\infty|e^{-st}f(t)|\,dt=\int_1^\infty u^{-\operatorname{Re}s}|\sin u|\,du$. We have $\int_1^\infty u^{-1}|\sin u|\,du=\infty$, because $|\sin u|\ge\sin^2u=\frac12(1-\cos2u)$ and $\int_1^Ru^{-1}\cos2u\,du$ is bounded for $R\ge1$. So $\sigma(f)=1$, and for $\operatorname{Re}s>1$
$$
\mathcal Lf(s)=\int_1^\infty u^{-s}\sin u\,du=\cos1-s\int_1^\infty u^{-s-1}\cos u\,du.
$$
The last integral converges absolutely for $\operatorname{Re}s>0$, and there it is a holomorphic function of $s$: with $u=e^t$ it is the Laplace transform of $\cos(e^t)$. A further integration by parts gives
$$
\int_1^\infty u^{-s-1}\cos u\,du=-\sin1+(s+1)\int_1^\infty u^{-s-2}\sin u\,du,
$$
and the last integral converges absolutely for $\operatorname{Re}s>-1$. We can continue in this way. So $\mathcal Lf$ extends to a holomorphic function on $\mathbb{C}$, although $\sigma(f)=1$.
:::

(sec-laplace-measures-completely-monotone)=
## Measures and completely monotone functions

:::{prf:definition} Laplace transform of a measure
:label: def-laplace-transform-measure

Let $\mu$ be a measure on the Borel sets of $[0,\infty)$. The *Laplace transform* of $\mu$ is the function
$$
\mathcal L\mu(s)=\int_{[0,\infty)}e^{-sx}\,d\mu(x)\in[0,\infty]\qquad(s\in\mathbb{R}).
$$
:::

If $\mu$ is finite, then $\mathcal L\mu(s)\le\mu([0,\infty))<\infty$ for $s\ge0$. If $\mu$ has a density $f\ge0$ for Lebesgue measure, then $\mathcal L\mu(s)=\mathcal Lf(s)$ for all real $s\in D(f)$. The unit mass at the point $a\ge0$ has the transform $e^{-as}$.

:::{prf:proposition} Convolution of measures
:label: prop-laplace-measure-convolution

Let $\mu$ and $\nu$ be finite measures on $[0,\infty)$, and let $\mu*\nu$ be their convolution ({prf:ref}`def-convolution-of-measures`), that is, the image of the product measure $\mu\otimes\nu$ under the map $(x,y)\mapsto x+y$. Then $\mathcal L(\mu*\nu)(s)=\mathcal L\mu(s)\,\mathcal L\nu(s)$ for all $s\ge0$.
:::

:::{prf:proof}
Both sides are equal to the iterated integral $\int\int e^{-s(x+y)}\,d\mu(x)\,d\nu(y)$, by {prf:ref}`prop-integrals-for-derived-measures`(1) and Tonelli's theorem ({prf:ref}`thm-tonelli`).
:::

:::{prf:theorem} Uniqueness theorem for measures
:label: thm-laplace-measures-uniqueness

Let $\mu$ and $\nu$ be finite measures on the Borel sets of $[0,\infty)$, let $h>0$, and suppose that $\mathcal L\mu(nh)=\mathcal L\nu(nh)$ for $n=1,2,3,\dots$. Then $\mu=\nu$.
:::

:::{prf:proof}
By assumption $\int p(e^{-hx})\,d\mu(x)=\int p(e^{-hx})\,d\nu(x)$ for every polynomial $p$ with $p(0)=0$. Let $\varphi\colon[0,1]\to\mathbb{R}$ be continuous with $\varphi(0)=0$. By the Weierstrass approximation theorem ({prf:ref}`thm-weierstrass-approximation`) $\varphi$ is the uniform limit of polynomials $p_j$, and so also
of the polynomials $p_j-p_j(0)$. As $\mu$ and $\nu$ are finite, $\int\varphi(e^{-hx})\,d\mu(x)=\int\varphi(e^{-hx})\,d\nu(x)$. Let $a\ge0$. There are continuous functions $\varphi_m\colon[0,1]\to[0,1]$ with $\varphi_m(0)=0$ that converge
pointwise to the indicator function of $[e^{-ha},1]$. By dominated convergence $\mu([0,a])=\nu([0,a])$. The intervals $[0,a]$ are closed under finite intersections, they generate the Borel sets, and $[0,\infty)$ is the union of the intervals $[0,m]$ with $m\in\mathbb{N}$. So $\mu=\nu$ by {prf:ref}`thm-uniqueness-of-measures`.
:::

:::{prf:definition} Completely monotone functions and sequences
:label: def-completely-monotone

A function $f\colon(0,\infty)\to\mathbb{R}$ is *completely monotone* if it has derivatives of all orders and $(-1)^nf^{(n)}(s)\ge0$ for all $n\in\mathbb{N}$ and $s>0$. A sequence $(a_n)_{n\in\mathbb{N}}$ of real numbers is *completely monotone* if for all $n,k\in\mathbb{N}$
$$
\sum_{j=0}^k(-1)^j\binom kj\,a_{n+j}\ge0.
$$
:::

For example, $e^{-as}$ with $a\ge0$ and $s^{-\alpha}$ with $\alpha>0$ are completely monotone functions of $s$. A sequence with this property is decreasing and nonnegative, and so are its differences $a_n-a_{n+1}$, the differences of these, and so on.

:::{prf:lemma} Values at equidistant points
:label: lem-completely-monotone-differences

Let $f\colon(0,\infty)\to\mathbb{R}$ be completely monotone, $s>0$, and $h>0$. Then the sequence $(f(s+nh))_{n\in\mathbb{N}}$ is completely monotone.
:::

:::{prf:proof}
Let $\Delta f(s)=f(s)-f(s+h)$. This function is completely monotone too. Indeed, the function $(-1)^nf^{(n)}$ has the derivative $-(-1)^{n+1}f^{(n+1)}\le0$, so it is decreasing ({prf:ref}`thm-derivative-monotone`), and
$$
(-1)^n(\Delta f)^{(n)}(s)=(-1)^nf^{(n)}(s)-(-1)^nf^{(n)}(s+h)\ge0.
$$
So $\Delta^kf\ge0$ for all $k$. By the binomial formula for
the operator $\Delta$, which is the difference of the identity and the translation by $h$, we have $\Delta^kf(s+nh)=\sum_{j=0}^k(-1)^j\binom kjf(s+nh+jh)$.
:::

:::{prf:theorem} Completely monotone sequences as moments
:label: thm-completely-monotone-moments

Let $(a_n)_{n\in\mathbb{N}}$ be a completely monotone sequence. There is exactly one finite measure $\nu$ on the Borel sets of $[0,1]$ with
$$
a_n=\int_{[0,1]}y^n\,d\nu(y)\qquad\text{for all }n\in\mathbb{N}.
$$
:::

:::{prf:proof}
Let $\Lambda$ be the linear functional on the space of the real polynomials with $\Lambda(y^n)=a_n$ for all $n$. By the binomial theorem $\Lambda(y^k(1-y)^m)=\sum_{j=0}^m(-1)^j\binom mj\,a_{k+j}\ge0$ for all $k,m\in\mathbb{N}$.

*If $p\ge0$ on $[0,1]$, then $\Lambda(p)\ge0$.* Let $p$ be a polynomial of degree at most $d$, and let $B_np$ be its Bernstein polynomials ({prf:ref}`def-bernstein-polynomials`). They are sums of products of the numbers $p(\frac kn)\binom nk\ge0$ and the polynomials $y^k(1-y)^{n-k}$, so $\Lambda(B_np)\ge0$. We show that for $n\to\infty$ the coefficients of $B_np$
converge to those of $p$, and that the degree of $B_np$ is at most $d$. It follows that $\Lambda(p)=\lim_n\Lambda(B_np)\ge0$. By linearity we can assume that $p=y^d$. Write $(k)_i=k(k-1)\cdots(k-i+1)$. There are integers $S_0,\dots,S_d$ with $S_d=1$ and $k^d=\sum_{i=0}^dS_i\,(k)_i$ for all $k\in\mathbb{N}$. Since $(k)_i\binom nk=(n)_i\binom{n-i}{k-i}$ for
$i\le k\le n$, we have $\sum_{k=0}^n(k)_i\binom nky^k(1-y)^{n-k}=(n)_i\,y^i$. So
$$
B_np=\sum_{k=0}^n\frac{k^d}{n^d}\binom nk\,y^k(1-y)^{n-k}=\sum_{i=0}^dS_i\,\frac{(n)_i}{n^d}\,y^i,
$$
and $\frac{(n)_i}{n^d}$ tends to $1$ for $i=d$, and to $0$ for $i<d$.

*The measure.* For a polynomial $p$ with the maximum norm $\|p\|$ on $[0,1]$ the polynomials $\|p\|\pm p$ are nonnegative on $[0,1]$, so $|\Lambda(p)|\le a_0\,\|p\|$. The polynomials are dense in $C([0,1])$ by the Weierstrass approximation theorem ({prf:ref}`thm-weierstrass-approximation`). So $\Lambda$ extends to a continuous linear functional on
$C([0,1])$ with $\|\Lambda\|\le a_0$. By the Riesz representation theorem ({prf:ref}`thm-riesz-representation`) there is exactly one finite signed measure $\nu$ on $[0,1]$ with $\Lambda(\varphi)=\int\varphi\,d\nu$ for all
$\varphi\in C([0,1])$, and $|\nu|([0,1])=\|\Lambda\|\le a_0=\Lambda(1)=\nu([0,1])$. So the negative part of $\nu$ is $0$, that is, $\nu$ is a measure. As the polynomials are dense, $\nu$ is determined by the numbers $a_n$.
:::

Conversely, for every finite measure $\nu$ on $[0,1]$ the sequence of the numbers $\int y^n\,d\nu(y)$ is completely monotone, because the sum in the definition ({prf:ref}`def-completely-monotone`) is $\int y^n(1-y)^k\,d\nu(y)$.

:::{prf:theorem} Bernstein's theorem on completely monotone functions
:label: thm-bernstein-completely-monotone

The following statements hold.

1. Let $f\colon[0,\infty)\to\mathbb{R}$ be a function. It is continuous on $[0,\infty)$ and completely monotone on $(0,\infty)$ if and only if there is a finite measure $\mu$ on the Borel sets of $[0,\infty)$ with $f(s)=\mathcal L\mu(s)$ for all $s\ge0$.
1. Let $f\colon(0,\infty)\to\mathbb{R}$ be a function. It is completely monotone if and only if there is a measure $\mu$ on the Borel sets of $[0,\infty)$ with $f(s)=\mathcal L\mu(s)$ for all $s>0$.

In both cases there is only one such measure $\mu$.
:::

:::{prf:proof}
*Transforms are completely monotone.* Let $\mu$ be a measure on $[0,\infty)$ with $\mathcal L\mu(s)<\infty$ for all $s>0$. Let $a>0$ and $n\in\mathbb{N}$. For $s>2a$ we have $x^ne^{-sx}\le(x^ne^{-ax})\,e^{-ax}$, and the function $x^ne^{-ax}$ is bounded on $[0,\infty)$. So we can differentiate $n$ times under the integral sign
({prf:ref}`thm-integrals-with-parameter`(2)), and $(-1)^n(\mathcal L\mu)^{(n)}(s)=\int x^ne^{-sx}\,d\mu(x)\ge0$ for all $s>0$. If $\mu$ is finite, then $\mathcal L\mu$ is continuous on $[0,\infty)$ by {prf:ref}`thm-integrals-with-parameter`(1).

*Uniqueness.* In (1) this is {prf:ref}`thm-laplace-measures-uniqueness`. In (2) let $\mu$ have the property, and let $\delta>0$. The measure $\mu_\delta$ with the density $e^{-\delta x}$ for $\mu$ is finite, and $\mathcal L\mu_\delta(s)=\mathcal L\mu(\delta+s)=f(\delta+s)$ for all $s\ge0$. So $\mu_\delta$ is determined by $f$. Since $\mu$ has the density $e^{\delta x}$ for $\mu_\delta$, it is
determined by $f$ as well.

*Existence in (1).* Let $f$ be continuous on $[0,\infty)$ and completely monotone on $(0,\infty)$. For $m\in\mathbb{N}$ the sequence $(f(n2^{-m}))_{n\in\mathbb{N}}$ is completely monotone. This follows from {prf:ref}`lem-completely-monotone-differences` with $h=2^{-m}$, if we let $s$ tend to $0$. By {prf:ref}`thm-completely-monotone-moments` there is a finite measure $\nu_m$ on
$[0,1]$ with $f(n2^{-m})=\int y^n\,d\nu_m(y)$ for all $n$. Let $\nu=\nu_0$, and let $\theta(y)=y^{2^m}$ for $y\in[0,1]$. The image $\theta_*\nu_m$ satisfies
$$
\int y^n\,d(\theta_*\nu_m)(y)=\int y^{n2^m}\,d\nu_m(y)=f(n)=\int y^n\,d\nu(y)\qquad\text{for all }n\in\mathbb{N}.
$$
So $\theta_*\nu_m=\nu$ by the uniqueness in {prf:ref}`thm-completely-monotone-moments`. Hence for $r=n2^{-m}$
$$
f(r)=\int y^n\,d\nu_m(y)=\int\theta(y)^r\,d\nu_m(y)=\int_{[0,1]}y^r\,d\nu(y),
$$
where $0^0=1$. The numbers $n2^{-m}$ are dense in $[0,\infty)$, and for $r>0$ both sides are continuous functions of $r$ by dominated convergence. So the formula holds for all $r\ge0$. As $r\to0$ through positive numbers, the right-hand side tends to $\nu((0,1])$, and the left-hand side tends to $f(0)=\nu([0,1])$. So $\nu(\{0\})=0$. Let $\mu$ be the image of the
restriction of $\nu$ to $(0,1]$ under the map $y\mapsto-\ln y$. For all $s\ge0$ we get
$$
\int_{[0,\infty)}e^{-sx}\,d\mu(x)=\int_{(0,1]}y^s\,d\nu(y)=f(s).
$$

*Existence in (2).* Let $f$ be completely monotone on $(0,\infty)$. For $\delta>0$ the function $s\mapsto f(\delta+s)$ on $[0,\infty)$ satisfies the condition in (1). So there is a finite measure $\mu_\delta$ with $f(\delta+s)=\mathcal L\mu_\delta(s)$ for $s\ge0$. For $0<\delta<\delta'$ the measure with the density $e^{-(\delta'-\delta)x}$ for $\mu_\delta$ has the transform
$s\mapsto f(\delta'+s)$, so it is $\mu_{\delta'}$. Therefore the measure $\mu$ with the density $e^{\delta x}$ for $\mu_\delta$ does not depend on $\delta$. For $s>0$ we choose $\delta$ with $0<\delta<s$ and obtain $\mathcal L\mu(s)=\int e^{-(s-\delta)x}\,d\mu_\delta(x)=f(\delta+(s-\delta))=f(s)$.
:::

For example, for $\alpha>0$ the function $s^{-\alpha}$ is the transform of the measure with the density $\frac{x^{\alpha-1}}{\Gamma(\alpha)}$ ({prf:ref}`prop-laplace-powers`(1)). This measure is not finite.

% history

In 1905 Landau proved that the real point of the line of convergence of a Dirichlet series is a singular point of its sum, if the coefficients are positive from some place on. As far as he knew, this theorem had not been stated before (pp. 536–537 of {cite}`Landau1905`). By the same method he proved the corresponding statement for the integrals $\int_{x_0}^\infty\varphi(x)x^{-s-1}\,dx$ with $\varphi\ge0$ (p. 548 of {cite}`Landau1905`). With $x=e^t$ these integrals are Laplace transforms, which gives {prf:ref}`thm-landau-laplace`.

In 1929 Bernstein published the paper on absolutely monotone functions in which {prf:ref}`thm-bernstein-completely-monotone` has its origin (p. 606 of {cite}`LukesMalyNetukaSpurny2010`), {cite:p}`Bernstein1929`. Another proof is in Widder's book on the Laplace transform of 1941 (p. 606 of {cite}`LukesMalyNetukaSpurny2010`), {cite:p}`Widder1941`. Choquet pointed out in the paper
on the theory of capacities that the theorem follows from the Krein–Milman theorem (p. 606 of {cite}`LukesMalyNetukaSpurny2010`), {cite:p}`Choquet1954`. Such a proof, which determines the extreme points of the convex set of the completely monotone functions with $f(0)=1$, is in the book of Lukeš, Malý, Netuka, and Spurný (Section 14.7 of {cite}`LukesMalyNetukaSpurny2010`), and Semadeni gives more
references (23.4.10 of {cite}`Semadeni1971`). The proof on this page uses completely monotone sequences and Bernstein polynomials instead.

Statements like {prf:ref}`thm-laplace-abelian`, which pass from a function to a mean value of it, are called Abelian theorems, after Abel's theorem on power series. Their converses under additional assumptions are called Tauberian theorems, after Tauber, who first proved one of the simplest of them (p. 149 of {cite}`Hardy1949`).

Billingsley derives {prf:ref}`thm-laplace-measures-uniqueness` from a limit formula that is the analogue of {prf:ref}`thm-post-widder` for measures, and then deduces the uniqueness theorem for functions (pp. 285–286 of {cite}`Billingsley1995`). In Kallenberg's book the uniqueness theorem for probability measures is part of a continuity theorem (Theorem 6.3 of {cite}`Kallenberg2021`). In Priestley's book the uniqueness theorem for continuous functions is called Lerch's theorem (p. 261 of {cite}`Priestley2003`). The statements
on the first rules and on convolutions follow that book (Chapter 21 of {cite}`Priestley2003`).

% formalisation-note

The formalisation links on this page point to the Tau Ceti library and to Mathlib. Tau Ceti treats the Laplace transform in the directory `TauCeti/Analysis/LaplaceTransform` (by the Tau Ceti contributors), with Landau's theorem in `Landau.lean` and Watson's lemma in `Watson/Basic.lean` (by
Bastiaan J Braams). {prf:ref}`thm-watson-lemma` and {prf:ref}`thm-landau-laplace` on this page are modelled on the statements in these two files. Completely monotone functions and Bernstein's theorem are in the directory `TauCeti/Analysis/CompletelyMonotone` (by the Tau Ceti contributors). Mathlib proves the formula for the
integral of a convolution on the half-line in `Mathlib/Analysis/Convolution.lean` (by Floris van Doorn), and an inversion theorem for the Mellin transform in `Mathlib/Analysis/MellinInversion.lean` (by Lawrence Wu).
