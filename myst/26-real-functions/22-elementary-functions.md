(sec-elementary-functions)=
# Exponential, logarithm, and trigonometric functions

The exponential function is the function that is its own derivative and has the value $1$ at $0$, and the logarithm is its inverse. The cosine and the sine are the coordinates of a point that moves with speed $1$ on a circle of radius $1$.

For example, an amount of money that grows by $5$ per cent each year is multiplied by $1.05^t$ in $t$ years. This power makes sense for every real number $t$, because $1.05^t=e^{t\log1.05}$. The amount has doubled when $t\log1.05=\log2$, that is, when
$$
t=\frac{\log2}{\log1.05}=\frac{0.6931\ldots}{0.0487\ldots}\approx14.2 .
$$
So it takes a little more than $14$ years. A quick estimate comes from the inequality $\log(1+x)\leq x$ of this page. It gives $t\geq\frac{\log2}{0.05}>13.8$.

This page contains

* the characterisation of the exponential function by its derivative, with estimates ({prf:ref}`thm-exponential-function-real`), and the rules for the logarithm ({prf:ref}`prop-real-logarithm-rules`) and for powers and logarithms with any base ({prf:ref}`prop-exponentials-to-a-base`);
* the functional equations of these functions ({prf:ref}`thm-cauchy-functional-equations`) and the comparison of their growth ({prf:ref}`prop-growth-of-exponential-and-logarithm`);
* the differential equation and the series of the sine and the cosine ({prf:ref}`thm-sine-cosine-differential-equation`), the formulas for multiples, products, and sums ({prf:ref}`prop-trigonometric-formulas`), and the periods, zeros, and special values ({prf:ref}`thm-periods-and-values`);
* inequalities and limits at $0$ ({prf:ref}`prop-elementary-limits-at-zero` and {prf:ref}`ex-elementary-limits`) and the length of an arc of a circle ({prf:ref}`thm-length-of-circular-arc`);
* the inverse trigonometric functions ({prf:ref}`def-inverse-trigonometric-functions`, {prf:ref}`prop-inverse-trigonometric-functions`, and {prf:ref}`ex-arctangent-formulas`) and the hyperbolic functions ({prf:ref}`def-hyperbolic-functions` and {prf:ref}`prop-hyperbolic-functions`).

As usual, $\exp(x)$ is the sum of the series $\sum_{n=0}^\infty\frac{x^n}{n!}$ for every real or complex number $x$, and $e=\exp(1)$ is the number of {prf:ref}`thm-number-e`. The logarithm $\log\colon(0,\infty)\to\mathbb{R}$ is the inverse function of $\exp\colon\mathbb{R}\to(0,\infty)$, and $y^p=\exp(p\log y)$ for $y>0$ and $p\in\mathbb{R}$. In particular $e^x=\exp(x)$ for $x\in\mathbb{R}$. For $t\in\mathbb{R}$ the numbers $\cos t$ and $\sin t$ are the real and the imaginary part of $\exp(it)$, and $\pi$ is the least positive zero of the sine. That these definitions make sense is part of {prf:ref}`prop-exponential-logarithm-powers`, and everything on this page is derived from that proposition.

:::{prf:theorem} Exponential function
:label: thm-exponential-function-real

1. For $x,y\in\mathbb{R}$ we have $e^{x+y}=e^xe^y$ and $e^{-x}=\frac1{e^x}$. The function $x\mapsto e^x$ is strictly increasing, $e^x\to\infty$ as $x\to\infty$, and $e^x\to0$ as $x\to-\infty$.
1. We have $e^x\geq1+x$ for all $x\in\mathbb{R}$, and $e^x\leq\frac1{1-x}$ for all $x<1$. In both inequalities equality holds only for $x=0$.
1. Let $I$ be an interval with more than one point, let $c$ be a real number, and let $f\colon I\to\mathbb{R}$ be a differentiable function. Then $f'=cf$ if and only if there is a number $A$ with $f(x)=Ae^{cx}$ for all $x\in I$. In particular the exponential function is the only differentiable function $f\colon\mathbb{R}\to\mathbb{R}$ with $f'=f$ and $f(0)=1$.

:::

:::{prf:proof}
(1) The formulas are contained in {prf:ref}`thm-exponential-sum`, and the function is a strictly increasing bijection from $\mathbb{R}$ onto $(0,\infty)$ by {prf:ref}`prop-exponential-logarithm-powers` (1). Let $c>0$, and let $b$ be the number with $e^b=c$. Then $e^x>c$ for all $x>b$, and $0<e^x<c$ for all $x<b$. Since $c$ is arbitrary, this gives both limits.

(2) The derivative of $g(x)=e^x-1-x$ is $e^x-1$. It is negative for $x<0$ and positive for $x>0$. So $g$ is strictly decreasing on $(-\infty,0]$ and strictly increasing on $[0,\infty)$ by {prf:ref}`thm-derivative-monotone`, and $g(0)=0$. This is the first claim. It gives $e^{-x}\geq1-x$, with equality only for $x=0$. If $x<1$, then $1-x>0$, and the second claim follows by taking reciprocals.

(3) The function $Ae^{cx}$ has the derivative $cAe^{cx}$. Conversely, let $f'=cf$. The function $h(x)=f(x)e^{-cx}$ has the derivative $f'(x)e^{-cx}-cf(x)e^{-cx}=0$. So it is a constant $A$ by {prf:ref}`thm-derivative-monotone` (3), and $f(x)=Ae^{cx}$. If $c=1$, $I=\mathbb{R}$, and $f(0)=1$, then $A=1$.
:::

By (2) with $x=\frac1n$ and $e=(e^{1/n})^n$ we have $\bigl(1+\frac1n\bigr)^n<e<\bigl(1+\frac1{n-1}\bigr)^n$ for every integer $n\geq2$. For $n=10$ this gives $2.59<e<2.87$. The partial sums of the series are much better: $1+1+\frac12+\frac16+\frac1{24}+\frac1{120}=2.7166\ldots$, and $e=2.71828\ldots$

:::{prf:proposition} Rules for the logarithm
:label: prop-real-logarithm-rules

1. The logarithm is a strictly increasing bijection from $(0,\infty)$ onto $\mathbb{R}$, with $\log1=0$ and $\log e=1$. We have $\log x\to\infty$ as $x\to\infty$, and $\log x\to-\infty$ as $x\to0$. For $x,y>0$ and $p\in\mathbb{R}$
$$
\log(xy)=\log x+\log y,\qquad\log\frac xy=\log x-\log y,\qquad\log(x^p)=p\log x .
$$
1. For every $x>0$ we have $1-\frac1x\leq\log x\leq x-1$, with equality only for $x=1$. So $\frac x{1+x}\leq\log(1+x)\leq x$ for every $x>-1$.
1. The function $x\mapsto\log|x|$ on $\mathbb{R}\setminus\{0\}$ has the derivative $\frac1x$.

:::

:::{prf:proof}
(1) The first claim holds because $\log$ is the inverse function of the strictly increasing bijection $\exp$. If $c$ is a real number, then $\log x>c$ for all $x>e^c$, and $\log x<c$ for all $x\in(0,e^c)$. This gives the limits. The first formula is in {prf:ref}`prop-exponential-logarithm-powers` (2). It gives $\log\frac xy+\log y=\log x$. Finally $\log(x^p)=\log(\exp(p\log x))=p\log x$.

(2) For $t=\log x$ the inequality $e^t\geq1+t$ of {prf:ref}`thm-exponential-function-real` (2) says that $x\geq1+\log x$, with equality only for $\log x=0$. We apply this to $\frac1x$ and obtain $-\log x\leq\frac1x-1$. The last claim follows with $1+x$ in place of $x$, because $1-\frac1{1+x}=\frac x{1+x}$.

(3) For $x>0$ this is in {prf:ref}`prop-exponential-logarithm-powers` (2). For $x<0$ the derivative of $\log(-x)$ is $\frac{-1}{-x}=\frac1x$ by the chain rule.
:::

:::{prf:proposition} Exponentials and logarithms to a base
:label: prop-exponentials-to-a-base

Let $a>0$ and $a\neq1$.

1. The function $x\mapsto a^x=e^{x\log a}$ is a bijection from $\mathbb{R}$ onto $(0,\infty)$ with the derivative $a^x\log a$. It is strictly increasing if $a>1$ and strictly decreasing if $a<1$.
1. Its inverse function is $\log_ay=\frac{\log y}{\log a}$ for $y>0$. It is called the *logarithm to the base* $a$.
1. For $y,z>0$ and $p\in\mathbb{R}$ we have $\log_a(yz)=\log_ay+\log_az$ and $\log_a(y^p)=p\log_ay$. If $b>0$ and $b\neq1$, then $\log_by=\frac{\log_ay}{\log_ab}$.

:::

:::{prf:proof}
(1) The number $\log a$ is positive if $a>1$ and negative if $a<1$. So $x\mapsto x\log a$ is a bijection from $\mathbb{R}$ onto $\mathbb{R}$, strictly increasing in the first case and strictly decreasing in the second. The claim follows by composition with $\exp$, and the derivative follows from the chain rule.

(2) We have $y=e^{x\log a}$ if and only if $\log y=x\log a$.

(3) The first two formulas follow from {prf:ref}`prop-real-logarithm-rules` (1) by division by $\log a$, and $\frac{\log_ay}{\log_ab}=\frac{\log y}{\log b}$.
:::

For example, $2^{10}=1024>10^3$ and $2^{13}=8192<10^4$, so $\frac3{10}<\log_{10}2<\frac4{13}$. An integer $N\geq1$ has $k$ decimal digits if and only if $10^{k-1}\leq N<10^k$, that is, $k-1\leq\log_{10}N<k$. Since $30<100\log_{10}2<30.8$, the number $2^{100}$ has $31$ digits.

:::{prf:theorem} Cauchy's functional equations
:label: thm-cauchy-functional-equations

1. Let $f\colon\mathbb{R}\to\mathbb{R}$ be a function with $f(x+y)=f(x)+f(y)$ for all $x,y\in\mathbb{R}$. If $f$ is bounded above on some interval with more than one point, then $f(x)=f(1)\,x$ for all $x\in\mathbb{R}$. This holds in particular if $f$ is monotone, or if $f$ is continuous at one point at least.
1. Let $g\colon\mathbb{R}\to\mathbb{R}$ be a function with $g(x+y)=g(x)g(y)$ for all $x,y\in\mathbb{R}$ that is not the function $0$. If $g$ is monotone, or continuous at one point at least, then $a=g(1)$ is positive and $g(x)=a^x$ for all $x\in\mathbb{R}$.
1. Let $h\colon(0,\infty)\to\mathbb{R}$ be a function with $h(xy)=h(x)+h(y)$ for all $x,y>0$. If $h$ is monotone, or continuous at one point at least, then $h(x)=h(e)\log x$ for all $x>0$.
1. Let $q\colon(0,\infty)\to\mathbb{R}$ be a function with $q(xy)=q(x)q(y)$ for all $x,y>0$ that is not the function $0$. If $q$ is monotone, or continuous at one point at least, then there is a real number $c$ with $q(x)=x^c$ for all $x>0$.

:::

:::{prf:proof}
(1) Let $c=f(1)$ and $k(x)=f(x)-cx$. Then $k(x+y)=k(x)+k(y)$ for all $x$ and $y$. So $k(0)=0$, $k(-x)=-k(x)$, and $k(mx)=mk(x)$ for $m\in\mathbb{Z}$. If $r=\frac mn$ with $m,n\in\mathbb{Z}$ and $n\geq1$, then $nk(r)=k(m)=mk(1)=0$. So $k(r)=0$ for every rational number $r$. Let $f$ be bounded above on $[u,v]$ with $u<v$. Then $k$ is bounded above on $[u,v]$ too, by a number $M$. Let $x\in\mathbb{R}$ and let $n\geq1$ be an integer. By {prf:ref}`prop-rationals-irrationals-dense` there is a rational number $r$ with $u\leq nx+r\leq v$. So
$$
nk(x)=k(nx)+k(r)=k(nx+r)\leq M,
$$
and $k(x)\leq\frac Mn$ for every $n$. Hence $k(x)\leq0$. Since this holds also for $-x$, we have $k(x)=0$, that is, $f(x)=cx$.

A monotone function is bounded above on $[0,1]$ by its larger value at the end points. If $f$ is continuous at $x_0$, then $f(x)<f(x_0)+1$ for all $x$ near $x_0$.

(2) If $g(x_0)=0$ for some $x_0$, then $g(x)=g(x_0)g(x-x_0)=0$ for all $x$, which is excluded. So $g(x)=g\bigl(\frac x2\bigr)^2>0$ for all $x$. The function $f=\log\circ\,g$ satisfies $f(x+y)=f(x)+f(y)$, and it is monotone if $g$ is, and continuous at each point where $g$ is. By (1) we have $f(x)=f(1)\,x$, that is, $g(x)=e^{x\log g(1)}=g(1)^x$.

(3) The function $f(t)=h(e^t)$ satisfies $f(s+t)=f(s)+f(t)$. It is monotone if $h$ is, and if $h$ is continuous at $x_0$, then $f$ is continuous at $\log x_0$. By (1) we have $h(e^t)=h(e)\,t$ for all $t$, and $t=\log x$ gives the claim.

(4) In the same way (2) applies to $g(t)=q(e^t)$, which is not the function $0$. So $q(e)>0$ and $q(e^t)=q(e)^t$ for all $t$. With $t=\log x$ and $c=\log q(e)$ we obtain $q(x)=e^{c\log x}=x^c$.
:::

Item (1) for continuous maps between topological vector spaces is {prf:ref}`thm-continuous-additive-linear`.

:::{prf:proposition} Comparison of growth
:label: prop-growth-of-exponential-and-logarithm

Let $a$ and $b$ be positive real numbers.

1. $\frac{e^{ax}}{x^b}\to\infty$ as $x\to\infty$.
1. $\frac{(\log x)^b}{x^a}\to0$ as $x\to\infty$.
1. $x^a\,|\log x|^b\to0$ as $x\to0$ with $x>0$.
1. $x^{1/x}\to1$ as $x\to\infty$, and $x^x\to1$ as $x\to0$ with $x>0$.

:::

:::{prf:proof}
(1) Let $c=\frac a{2b}$. For $x>0$ we have $e^{cx}>1+cx>cx$ by {prf:ref}`thm-exponential-function-real` (2), and so $e^{ax}=(e^{cx})^{2b}>(cx)^{2b}$. Hence $\frac{e^{ax}}{x^b}>c^{2b}x^b$, and $x^b\to\infty$ as $x\to\infty$, because $x^b>K$ for $x>K^{1/b}$ and every $K>0$.

(2) For $x=e^t$ with $t>0$ we have $\frac{(\log x)^b}{x^a}=\frac{t^b}{e^{at}}$, and $t=\log x\to\infty$ as $x\to\infty$. So the claim follows from (1).

(3) For $x=\frac1y$ with $y>1$ we have $x^a|\log x|^b=\frac{(\log y)^b}{y^a}$, and $y\to\infty$ as $x\to0$. So the claim follows from (2).

(4) We have $x^{1/x}=\exp\bigl(\frac{\log x}x\bigr)$ and $x^x=\exp(x\log x)$. By (2) and (3) the exponents tend to $0$, and $\exp$ is continuous at $0$ with the value $1$.
:::

So the exponential function grows faster than every power, but this may become visible only for large numbers. Since $100\log600>639>600$ and $100\log700<656<700$, we have $e^{600}<600^{100}$ and $e^{700}>700^{100}$.

:::{prf:theorem} Sine and cosine
:label: thm-sine-cosine-differential-equation

1. For every $x\in\mathbb{R}$
$$
\cos x=\sum_{k=0}^\infty(-1)^k\frac{x^{2k}}{(2k)!},\qquad\sin x=\sum_{k=0}^\infty(-1)^k\frac{x^{2k+1}}{(2k+1)!} .
$$
1. Let $I$ be an interval with more than one point, and let $x_0\in I$. If $f\colon I\to\mathbb{R}$ is twice differentiable and $f''=-f$, then $f(x)=f(x_0)\cos(x-x_0)+f'(x_0)\sin(x-x_0)$ for all $x\in I$. In particular the cosine is the only such function on $\mathbb{R}$ with $f(0)=1$ and $f'(0)=0$, and the sine is the only one with $f(0)=0$ and $f'(0)=1$.

:::

:::{prf:proof}
(1) We take the real and the imaginary parts of the partial sums of $\exp(ix)=\sum_{n=0}^\infty\frac{i^nx^n}{n!}$. For $n=2k$ we have $i^n=(-1)^k$, and for $n=2k+1$ we have $i^n=(-1)^ki$.

(2) Since $\cos'=-\sin$ and $\sin'=\cos$, the function $g(x)=f(x)-f(x_0)\cos(x-x_0)-f'(x_0)\sin(x-x_0)$ satisfies $g''=-g$ and $g(x_0)=g'(x_0)=0$. The function $g^2+(g')^2$ has the derivative $2gg'+2g'g''=0$. By {prf:ref}`thm-derivative-monotone` (3) it is constant, and its value at $x_0$ is $0$. So $g=0$. The cosine and the sine satisfy $f''=-f$, and this gives the last claim.
:::

We recall that $\cos^2x+\sin^2x=1$, that $\cos(-x)=\cos x$ and $\sin(-x)=-\sin x$, and that
$$
\cos(x+y)=\cos x\cos y-\sin x\sin y,\qquad\sin(x+y)=\sin x\cos y+\cos x\sin y
$$
({prf:ref}`lem-cosine-addition`). The last two formulas are the real and the imaginary part of $e^{i(x+y)}=e^{ix}e^{iy}$.

:::{prf:proposition} Formulas for multiples, products, and sums
:label: prop-trigonometric-formulas

For $x,y\in\mathbb{R}$ we have

1. $\cos2x=\cos^2x-\sin^2x=2\cos^2x-1=1-2\sin^2x$ and $\sin2x=2\sin x\cos x$;
1. $2\cos x\cos y=\cos(x-y)+\cos(x+y)$, $2\sin x\sin y=\cos(x-y)-\cos(x+y)$, and $2\sin x\cos y=\sin(x+y)+\sin(x-y)$;
1. $\cos x+\cos y=2\cos\frac{x+y}2\cos\frac{x-y}2$, $\cos x-\cos y=-2\sin\frac{x+y}2\sin\frac{x-y}2$, and $\sin x+\sin y=2\sin\frac{x+y}2\cos\frac{x-y}2$.

:::

:::{prf:proof}
(1) These are the addition formulas of {prf:ref}`lem-cosine-addition` for $x=y$, together with $\cos^2x+\sin^2x=1$. (2) We add or subtract the addition formulas for $x+y$ and for $x-y=x+(-y)$. (3) We replace $x$ and $y$ in (2) by $\frac{x+y}2$ and $\frac{x-y}2$.
:::

:::{prf:theorem} Periods, zeros, and special values
:label: thm-periods-and-values

1. For every $x\in\mathbb{R}$ we have $\cos\bigl(x+\frac\pi2\bigr)=-\sin x$, $\sin\bigl(x+\frac\pi2\bigr)=\cos x$, $\cos(x+\pi)=-\cos x$, and $\sin(x+\pi)=-\sin x$.
1. We have $\sin x=0$ if and only if $x=k\pi$ with $k\in\mathbb{Z}$, and $\cos x=0$ if and only if $x=\frac\pi2+k\pi$ with $k\in\mathbb{Z}$. The cosine and the sine have the period $2\pi$. If $T$ is a real number with $\sin(x+T)=\sin x$ for all $x\in\mathbb{R}$, or with $\cos(x+T)=\cos x$ for all $x\in\mathbb{R}$, then $T=2k\pi$ with $k\in\mathbb{Z}$.
1. The sine is a strictly increasing bijection from $\bigl[-\frac\pi2,\frac\pi2\bigr]$ onto $[-1,1]$, and the cosine is a strictly decreasing bijection from $[0,\pi]$ onto $[-1,1]$.
1. We have
$$
\begin{aligned}
\sin\frac\pi6&=\cos\frac\pi3=\frac12,&\sin\frac\pi4&=\cos\frac\pi4=\frac{\sqrt2}2,\\
\sin\frac\pi3&=\cos\frac\pi6=\frac{\sqrt3}2,&\sin\frac\pi2&=1 .
\end{aligned}
$$

:::

:::{prf:proof}
(1) By {prf:ref}`prop-exponential-logarithm-powers` we have $\cos\frac\pi2=0$ and $\sin\frac\pi2>0$, and so $\sin\frac\pi2=1$ because $\cos^2\frac\pi2+\sin^2\frac\pi2=1$. The addition formulas with $y=\frac\pi2$ give the first two formulas, and applying them twice gives the others.

(2) Let $x=k\pi+s$ with $k\in\mathbb{Z}$ and $0\leq s<\pi$. By (1) we have $\sin x=(-1)^k\sin s$, and $\sin s=0$ only for $s=0$. So the claim on the zeros of the sine holds, and that on the cosine follows from $\cos x=\sin\bigl(x+\frac\pi2\bigr)$. By (1) the number $2\pi$ is a period of both functions. Let $\sin(x+T)=\sin x$ for all $x$. For $x=0$ we obtain $\sin T=0$, so $T=m\pi$ with $m\in\mathbb{Z}$, and for $x=\frac\pi2$ we obtain $1=\sin\bigl(\frac\pi2+m\pi\bigr)=(-1)^m$. So $m$ is even. Since $\cos x=\sin\bigl(x+\frac\pi2\bigr)$, a period of the cosine is also a period of the sine.

(3) The derivative $\cos$ of $\sin$ is positive on $\bigl(-\frac\pi2,\frac\pi2\bigr)$, so $\sin$ is strictly increasing on $\bigl[-\frac\pi2,\frac\pi2\bigr]$ by {prf:ref}`thm-derivative-monotone`. Its values at the end points are $-1$ and $1$, so its image is $[-1,1]$ by {prf:ref}`cor-images-of-intervals`. The claim on the cosine is contained in {prf:ref}`lem-cosine-addition` (3).

(4) The cosine and the sine are positive on $\bigl(0,\frac\pi2\bigr)$. By {prf:ref}`prop-trigonometric-formulas` (1) we have $0=\cos\frac\pi2=2\cos^2\frac\pi4-1=1-2\sin^2\frac\pi4$. This gives the values at $\frac\pi4$. By (1) with $x=-\frac\pi6$ and $x=-\frac\pi3$ we have $\cos\frac\pi3=\sin\frac\pi6$ and $\cos\frac\pi6=\sin\frac\pi3$. Let $c=\sin\frac\pi6$. Then $c=\cos\frac\pi3=1-2c^2$, that is, $(2c-1)(c+1)=0$. Since $c>0$, we have $c=\frac12$, and $\cos\frac\pi6=\sqrt{1-c^2}=\frac{\sqrt3}2$.
:::

:::{prf:proposition} Inequalities and limits at zero
:label: prop-elementary-limits-at-zero

1. For $x>0$ we have $x-\frac{x^3}6<\sin x<x$. For $x\neq0$ we have $1-\frac{x^2}2<\cos x<1-\frac{x^2}2+\frac{x^4}{24}$.
1. For $0<x<\frac\pi2$ we have $\frac2\pi x<\sin x<x<\frac{\sin x}{\cos x}$.
1. As $x\to0$ we have, for every $p\in\mathbb{R}$,
$$
\begin{aligned}
\frac{\sin x}x&\to1,&\frac{1-\cos x}{x^2}&\to\frac12,&\frac{e^x-1}x&\to1,\\
\frac{\log(1+x)}x&\to1,&\frac{(1+x)^p-1}x&\to p,&(1+x)^{1/x}&\to e .
\end{aligned}
$$

:::

:::{prf:proof}
(1) Consider the functions
$$
\begin{aligned}
g_1(x)&=x-\sin x,&g_2(x)&=\cos x-1+\frac{x^2}2,\\
g_3(x)&=\sin x-x+\frac{x^3}6,&g_4(x)&=1-\frac{x^2}2+\frac{x^4}{24}-\cos x .
\end{aligned}
$$
They have the value $0$ at $0$, and $g_2'=g_1$, $g_3'=g_2$, and $g_4'=g_3$. Since $g_1'(x)=1-\cos x$ is positive for $0<x<2\pi$ and nowhere negative, $g_1$ is strictly increasing on $[0,2\pi]$ and increasing on $[0,\infty)$. So $g_1(x)>0$ for all $x>0$. By {prf:ref}`thm-derivative-monotone` it follows in turn that $g_2$, $g_3$, and $g_4$ are strictly increasing on $[0,\infty)$ and positive for $x>0$. The functions $g_2$ and $g_4$ are even, so they are positive for $x<0$ too.

(2) Let $g(x)=\sin x-\frac2\pi x$. Then $g(0)=g\bigl(\frac\pi2\bigr)=0$. By {prf:ref}`thm-rolle` the derivative $g'(x)=\cos x-\frac2\pi$ has a zero $c\in\bigl(0,\frac\pi2\bigr)$. Since the cosine is strictly decreasing on $\bigl[0,\frac\pi2\bigr]$, we have $g'>0$ on $(0,c)$ and $g'<0$ on $\bigl(c,\frac\pi2\bigr)$. So $g$ is strictly increasing on $[0,c]$ and strictly decreasing on $\bigl[c,\frac\pi2\bigr]$, and therefore positive on $\bigl(0,\frac\pi2\bigr)$. The second inequality is in (1). The derivative of $\frac{\sin x}{\cos x}-x$ is
$$
\frac{\cos^2x+\sin^2x}{\cos^2x}-1=\frac{\sin^2x}{\cos^2x},
$$
and it is positive on $\bigl(0,\frac\pi2\bigr)$. This gives the last inequality.

(3) By (1) we have $1-\frac{x^2}6<\frac{\sin x}x<1$ for $x\neq0$, because the quotient is an even function, and $\frac12-\frac{x^2}{24}<\frac{1-\cos x}{x^2}<\frac12$. So the first two limits follow from {prf:ref}`prop-rules-for-function-limits` (2). The next three are the derivatives at $0$ of $e^x$, $\log(1+x)$, and $(1+x)^p$. Finally $(1+x)^{1/x}=\exp\bigl(\frac{\log(1+x)}x\bigr)\to\exp(1)$, because $\exp$ is continuous.
:::

:::{prf:example} Bounds for $\pi$, and some limits
:label: ex-elementary-limits

1. By {prf:ref}`prop-elementary-limits-at-zero` (1) for $x=\frac\pi6$ we have $\frac12=\sin\frac\pi6<\frac\pi6$, so $\pi>3$. For $x=0.53$ it gives $\sin0.53>0.53-\frac{0.53^3}6>0.505>\sin\frac\pi6$. Since the sine is strictly increasing on $\bigl[0,\frac\pi2\bigr]$, we have $\frac\pi6<0.53$. So $3<\pi<3.18$.
1. As $x\to0$,
$$
\frac1{x^3}\Bigl(\frac{\sin x}{\cos x}-\sin x\Bigr)=\frac{\sin x}x\cdot\frac{1-\cos x}{x^2}\cdot\frac1{\cos x}\to\frac12 .
$$
1. For $a>0$ we have $x\bigl(a^{1/x}-1\bigr)\to\log a$ as $x\to\infty$. For $a=1$ this is clear. For $a\neq1$ let $t=\frac{\log a}x$. Then $t\to0$, and the expression is $\log a\cdot\frac{e^t-1}t$.
1. For every $a\in\mathbb{R}$ we have $\bigl(1+\frac ax\bigr)^x\to e^a$ as $x\to\infty$. For $a\neq0$ and $t=\frac ax$ the logarithm of the left-hand side is $a\,\frac{\log(1+t)}t$, and it tends to $a$.

:::

:::{prf:theorem} Length of an arc of a circle
:label: thm-length-of-circular-arc

Let $s<t$ be real numbers with $t\leq s+2\pi$. For $s=t_0<t_1<\dots<t_n=t$ let
$$
L(t_0,\ldots,t_n)=\sum_{j=1}^n|e^{it_j}-e^{it_{j-1}}|
$$
be the length of the polygon with the vertices $(\cos t_j,\sin t_j)$, which is inscribed in the circle of radius $1$.

1. For $u,v\in\mathbb{R}$ we have $|e^{iv}-e^{iu}|=2\bigl|\sin\frac{v-u}2\bigr|$.
1. The supremum of the numbers $L(t_0,\ldots,t_n)$ is $t-s$. So the arc of the points $(\cos u,\sin u)$ with $s\leq u\leq t$ has the length $t-s$, and the circle of radius $1$ has the length $2\pi$.
1. If the $t_j$ divide $[s,t]$ into $n$ equal parts, then $0<(t-s)-L(t_0,\ldots,t_n)<\frac{(t-s)^3}{24n^2}$.

:::

:::{prf:proof}
(1) The square of the left-hand side is
$$
\begin{aligned}
(\cos v-\cos u)^2+(\sin v-\sin u)^2&=2-2(\cos v\cos u+\sin v\sin u)\\
&=2-2\cos(v-u)=4\sin^2\frac{v-u}2
\end{aligned}
$$
by the addition formula and {prf:ref}`prop-trigonometric-formulas` (1).

(3) Let $d=\frac{t-s}{2n}$, so that $0<d\leq\pi$. By (1) we have $L(t_0,\ldots,t_n)=2n\sin d$, because $\sin d\geq0$. By {prf:ref}`prop-elementary-limits-at-zero` (1) this is smaller than $2nd=t-s$ and larger than $2n\bigl(d-\frac{d^3}6\bigr)=(t-s)-\frac{(t-s)^3}{24n^2}$.

(2) By (1) and {prf:ref}`prop-elementary-limits-at-zero` (1) we have $|e^{it_j}-e^{it_{j-1}}|\leq t_j-t_{j-1}$. So every number $L(t_0,\ldots,t_n)$ is at most $t-s$. By (3) these numbers come arbitrarily near to $t-s$. The length of a curve is the supremum of the lengths of the inscribed polygons.
:::

So the number $t$ in $\cos t$ and $\sin t$ is the angle, measured by the length of its arc on the circle of radius $1$ (in radians). For $n=6$ the polygon in (3) for the whole circle is the regular hexagon with the length $6$, and for $n=12$ its length is $24\sin\frac\pi{12}=6.211\ldots$, while $2\pi=6.283\ldots$ The supremum in (2) is the variation of the function $u\mapsto e^{iu}$ on $[s,t]$ in the sense of {prf:ref}`def-variation-of-a-function`.

:::{prf:definition} Tangent and inverse trigonometric functions
:label: def-inverse-trigonometric-functions

The *tangent* is the function $\tan x=\frac{\sin x}{\cos x}$ on the set of the real numbers $x$ that are not of the form $\frac\pi2+k\pi$ with $k\in\mathbb{Z}$.

1. The *arc sine* $\arcsin\colon[-1,1]\to\bigl[-\frac\pi2,\frac\pi2\bigr]$ is the inverse function of the sine on $\bigl[-\frac\pi2,\frac\pi2\bigr]$.
1. The *arc cosine* $\arccos\colon[-1,1]\to[0,\pi]$ is the inverse function of the cosine on $[0,\pi]$.
1. The *arc tangent* $\arctan\colon\mathbb{R}\to\bigl(-\frac\pi2,\frac\pi2\bigr)$ is the inverse function of the tangent on $\bigl(-\frac\pi2,\frac\pi2\bigr)$.

:::

The first two functions exist by {prf:ref}`thm-periods-and-values` (3). For the third one, the tangent has the derivative $\frac{\cos^2x+\sin^2x}{\cos^2x}=\frac1{\cos^2x}=1+\tan^2x>0$, so it is strictly increasing on $\bigl(-\frac\pi2,\frac\pi2\bigr)$. It tends to $\infty$ as $x\to\frac\pi2$ and to $-\infty$ as $x\to-\frac\pi2$ in this interval, because $\sin x$ tends to $1$ or $-1$ and $\cos x$ tends to $0$ through positive values. So its image is $\mathbb{R}$ by {prf:ref}`cor-images-of-intervals`. The tangent is an odd function with the period $\pi$. If $\cos x$, $\cos y$, and $\cos(x+y)$ are not $0$, the addition formulas give
$$
\tan(x+y)=\frac{\sin x\cos y+\cos x\sin y}{\cos x\cos y-\sin x\sin y}=\frac{\tan x+\tan y}{1-\tan x\tan y} .
$$

The three functions are inverse only to these restrictions. For example, $\arcsin(\sin\pi)=0$.

:::{prf:proposition} Inverse trigonometric functions
:label: prop-inverse-trigonometric-functions

1. We have $\arcsin x+\arccos x=\frac\pi2$ for $x\in[-1,1]$. For $|x|<1$
$$
\arcsin'(x)=\frac1{\sqrt{1-x^2}},\qquad\arccos'(x)=-\frac1{\sqrt{1-x^2}} .
$$
1. We have $\arctan'(x)=\frac1{1+x^2}$ for $x\in\mathbb{R}$, and $\arctan x$ tends to $\frac\pi2$ as $x\to\infty$ and to $-\frac\pi2$ as $x\to-\infty$.
1. We have $\arctan x+\arctan\frac1x=\frac\pi2$ for $x>0$ and $\arctan x+\arctan\frac1x=-\frac\pi2$ for $x<0$.
1. For $x,y\in\mathbb{R}$ with $xy\neq1$
$$
\arctan x+\arctan y=\arctan\frac{x+y}{1-xy}+m\pi,
$$
   where $m=0$ if $xy<1$, $m=1$ if $xy>1$ and $x>0$, and $m=-1$ if $xy>1$ and $x<0$.

:::

:::{prf:proof}
(1) Let $t=\arcsin x$. Then $\frac\pi2-t\in[0,\pi]$ and $\cos\bigl(\frac\pi2-t\bigr)=\sin t=x$, so $\arccos x=\frac\pi2-t$. If $|x|<1$, then $|t|<\frac\pi2$ and $\cos t=\sqrt{1-\sin^2t}=\sqrt{1-x^2}>0$. By {prf:ref}`thm-derivative-inverse-function` we have $\arcsin'(x)=\frac1{\cos t}$, and the derivative of $\arccos=\frac\pi2-\arcsin$ follows.

(2) For $t=\arctan x$ the derivative of the tangent at $t$ is $1+\tan^2t=1+x^2$. So the first claim follows from {prf:ref}`thm-derivative-inverse-function`. The arc tangent is strictly increasing with the image $\bigl(-\frac\pi2,\frac\pi2\bigr)$. If $c<\frac\pi2$, then $\arctan x>c$ for all large $x$, and if $c>-\frac\pi2$, then $\arctan x<c$ for all $x$ below some number.

(3) Let $x>0$ and $t=\arctan x$. Then $0<t<\frac\pi2$, and so $0<\frac\pi2-t<\frac\pi2$ and $\tan\bigl(\frac\pi2-t\bigr)=\frac{\cos t}{\sin t}=\frac1x$. For $x<0$ we use that $\arctan$ is an odd function.

(4) Let $u=\arctan x$ and $v=\arctan y$. Then $|u+v|<\pi$ and $\cos(u+v)=\cos u\cos v\,(1-xy)$, where $\cos u$ and $\cos v$ are positive. We have $\cos(u+v)\neq0$, and so $\tan(u+v)=\frac{x+y}{1-xy}$. For $|w|<\pi$ we have $\cos w>0$ if $|w|<\frac\pi2$, and $\cos w<0$ if $|w|>\frac\pi2$. If $xy<1$, then $\cos(u+v)>0$, so $|u+v|<\frac\pi2$, and $u+v=\arctan\frac{x+y}{1-xy}$. Let $xy>1$. Then $\cos(u+v)<0$, so $|u+v|>\frac\pi2$. If $x>0$, then $y>0$ and $u+v>0$. So $u+v-\pi\in\bigl(-\frac\pi2,0\bigr)$, and the tangent of this number is also $\frac{x+y}{1-xy}$. If $x<0$, then $y<0$, and the same argument applies to $u+v+\pi$.
:::

:::{prf:example} Sums of arc tangents, and polar coordinates
:label: ex-arctangent-formulas

1. Since $\tan\frac\pi4=1$ and $\bigl(\frac12+\frac13\bigr)\big/\bigl(1-\frac16\bigr)=1$, we have $\frac\pi4=\arctan\frac12+\arctan\frac13$.
1. Since $2\cdot3>1$ and $\frac{2+3}{1-6}=-1$, we have $\arctan2+\arctan3=\pi-\frac\pi4$, and so $\arctan1+\arctan2+\arctan3=\pi$.
1. Let $(a,b)$ be a point of the plane with $a\neq0$, and let $r=\sqrt{a^2+b^2}$. Then $(a,b)=(r\cos t,r\sin t)$ for $t=\arctan\frac ba$ if $a>0$, and for $t=\arctan\frac ba+\pi$ if $a<0$. Let $w=\arctan\frac ba$. Then $\frac1{\cos^2w}=1+\tan^2w=\frac{r^2}{a^2}$, so $\cos w=\frac{|a|}r$ and $\sin w=\tan w\cos w=\frac ba\cdot\frac{|a|}r$. For $a>0$ this is the claim. For $a<0$ both signs are wrong, and they change when $\pi$ is added to $w$.

:::

:::{prf:definition} Hyperbolic functions
:label: def-hyperbolic-functions

For $x\in\mathbb{R}$ the *hyperbolic cosine*, the *hyperbolic sine*, and the *hyperbolic tangent* are
$$
\cosh x=\frac{e^x+e^{-x}}2,\qquad\sinh x=\frac{e^x-e^{-x}}2,\qquad\tanh x=\frac{\sinh x}{\cosh x} .
$$
:::

:::{prf:proposition} Hyperbolic functions and their inverses
:label: prop-hyperbolic-functions

1. For $x,y\in\mathbb{R}$ we have $\cosh^2x-\sinh^2x=1$, and
$$
\begin{aligned}
\cosh(x+y)&=\cosh x\cosh y+\sinh x\sinh y,\\
\sinh(x+y)&=\sinh x\cosh y+\cosh x\sinh y .
\end{aligned}
$$
1. We have $\cosh'=\sinh$, $\sinh'=\cosh$, and $\tanh'=\frac1{\cosh^2}=1-\tanh^2$. The functions $\sinh\colon\mathbb{R}\to\mathbb{R}$, $\tanh\colon\mathbb{R}\to(-1,1)$, and $\cosh\colon[0,\infty)\to[1,\infty)$ are strictly increasing bijections.
1. Their inverse functions are
$$
\begin{aligned}
\operatorname{arsinh}y&=\log\bigl(y+\sqrt{y^2+1}\bigr)&&\text{for }y\in\mathbb{R},\\
\operatorname{arcosh}y&=\log\bigl(y+\sqrt{y^2-1}\bigr)&&\text{for }y\geq1,\\
\operatorname{artanh}y&=\frac12\log\frac{1+y}{1-y}&&\text{for }|y|<1 .
\end{aligned}
$$
   They have the derivatives $\frac1{\sqrt{y^2+1}}$, $\frac1{\sqrt{y^2-1}}$ for $y>1$, and $\frac1{1-y^2}$.
1. The map $t\mapsto(\cosh t,\sinh t)$ is a bijection from $\mathbb{R}$ onto the branch of the hyperbola $x^2-y^2=1$ with $x>0$.

:::

:::{prf:proof}
(1) We have $\cosh x+\sinh x=e^x$ and $\cosh x-\sinh x=e^{-x}$. The product of these two equations is the first formula. Since
$$
\begin{aligned}
(e^x+e^{-x})(e^y+e^{-y})+(e^x-e^{-x})(e^y-e^{-y})&=2e^{x+y}+2e^{-x-y},\\
(e^x-e^{-x})(e^y+e^{-y})+(e^x+e^{-x})(e^y-e^{-y})&=2e^{x+y}-2e^{-x-y},
\end{aligned}
$$
the other two formulas follow after division by $4$.

(2) The derivatives of $\cosh$ and $\sinh$ follow from the definition, and $\tanh'=\frac{\cosh^2-\sinh^2}{\cosh^2}$. So $\sinh'>0$ and $\tanh'>0$, and both functions are strictly increasing. Since $e^{-x}\leq1$ for $x\geq0$, we have $\sinh x\to\infty$ and $\cosh x\to\infty$ as $x\to\infty$. Since $\sinh$ is odd, its image is $\mathbb{R}$ by {prf:ref}`cor-images-of-intervals`. For $x>0$ we have $\cosh'(x)=\sinh x>0$, and $\cosh0=1$. So $\cosh$ is strictly increasing on $[0,\infty)$ with the image $[1,\infty)$. Finally $\tanh x=1-\frac2{e^{2x}+1}$ is smaller than $1$ and tends to $1$ as $x\to\infty$, and $\tanh$ is odd. So its image is $(-1,1)$.

(3) Let $y=\sinh x$. Then $\cosh x=\sqrt{y^2+1}$ by (1), because $\cosh x>0$. So $e^x=\cosh x+\sinh x=y+\sqrt{y^2+1}$. Let $y=\cosh x$ with $x\geq0$. Then $\sinh x=\sqrt{y^2-1}$, and $e^x=y+\sqrt{y^2-1}$. Let $y=\tanh x=\frac{e^{2x}-1}{e^{2x}+1}$. Then $e^{2x}=\frac{1+y}{1-y}$. By {prf:ref}`thm-derivative-inverse-function` the derivatives are $\frac1{\cosh x}$, $\frac1{\sinh x}$ for $x>0$, and $\frac1{1-\tanh^2x}$, and this is the claim.

(4) By (1) the points $(\cosh t,\sinh t)$ are on the hyperbola, and $\cosh t>0$. Let $x^2-y^2=1$ and $x>0$. By (2) there is exactly one $t$ with $\sinh t=y$, and then $\cosh t=\sqrt{1+y^2}=x$.
:::

The formulas in (1) come from those for the cosine and the sine by the substitution of $ix$ for $x$, because $\cosh x=\cos(ix)$ and $i\sinh x=\sin(ix)$ when the series of {prf:ref}`thm-sine-cosine-differential-equation` are used for complex numbers. The complex exponential function is studied on [](#sec-holomorphic-functions).

% history

Euler's *Introductio* of 1748 treats the exponential function, the logarithm, and the functions of
an arc of a circle in two consecutive chapters. It obtains the series of $e^z$ from the power of
$1+\frac zi$ with an infinitely large exponent $i$, and it introduces the number $e$ and computes
many of its decimals (Chapter VII, §§115–123 of {cite}`Euler1748`). For the sine and the cosine it
collects the addition formulas with their consequences for products and sums (Chapter VIII,
§§128–131 of {cite}`Euler1748`), derives the two series (Chapter VIII, §134 of {cite}`Euler1748`),
and connects them with the exponential function of an imaginary number (Chapter VIII, §138 of
{cite}`Euler1748`). The example $\frac\pi4=\arctan\frac12+\arctan\frac13$ is used there for the
computation of $\pi$ (Chapter VIII, §142 of {cite}`Euler1748`).

Cauchy determined in his textbook of 1821 all continuous functions that satisfy one of the four
functional equations of this page (Chapter V, §1, pp. 104–112 of {cite}`Cauchy1821`). The proof
goes from integers to fractions and then to all numbers by continuity. If a function satisfies the
first equation and is not of the form $cx$, then its graph is dense in the plane (Theorem 2.2 of
{cite}`Jung2011`), and so the function is not bounded above on any interval with more than one
point. Cauchy's book also compares the growth of $x$ with that of its logarithm and of the
exponential functions (Chapter II, §3, pp. 52–53 of {cite}`Cauchy1821`), and it proves that
$\frac{\sin x}x$ tends to $1$ by comparing an arc with its chord and its tangents (Chapter II, §3,
pp. 63–64 of {cite}`Cauchy1821`).

The books differ in the definition from which they start. Rudin (Chapter 8 of {cite}`Rudin1976`),
Beals (Chapters 5, 8, and 9 of {cite}`Beals2004`), and Knapp (Chapter I, §7 of {cite}`Knapp2016c`)
define the exponential function and the trigonometric functions by power series, as is done here,
and $\pi$ by the least positive zero of the cosine. Hardy defines the logarithm by the integral of
$\frac1t$ and the exponential function as its inverse function (§§197 and 204 of
{cite}`Hardy1921`), and he remarks that the trigonometric functions can be based in the same way
on the integral of $\frac1{1+t^2}$ (§158 of {cite}`Hardy1921`). Beals shows with inscribed
polygons that the variable of the sine and the cosine is the length of an arc (Theorem 9.5 of
{cite}`Beals2004`).

McMahon's monograph develops the hyperbolic functions from areas of sectors of a hyperbola, in
parallel with the circular functions, and obtains their expressions by exponentials and the
logarithmic formulas for their inverses (Articles 17 and 19 of {cite}`McMahon1906`). Its
historical appendix names Vincenzo Riccati, in a work of 1757, as the inventor of the hyperbolic
trigonometry, and reports that Lambert systematised the subject and adopted the notation that
is now usual (Article 40 of {cite}`McMahon1906`).

% formalisation-note

The elementary functions are developed in Mathlib in the folder `Analysis/SpecialFunctions`, in the files `Exp.lean`, `Log/Basic.lean`, and `Trigonometric/Basic.lean` and in those next to them, by Chris Hughes, Abhimanyu Pallavi Sudhir, Jean Lo, Calle Sönne, Benjamin Davidson, and others. As on this page, the exponential function is the sum of its series, and $\pi$ is defined as twice a zero of the cosine in $[1,2]$. The inequalities for the sine are in `Trigonometric/Bounds.lean` (David Loeffler, Yaël Dillies, and Bhavik Mehta), and the inverse hyperbolic functions are in `Arsinh.lean` (James Arthur, Chris Hughes, and Shing Tak Lam), `Arcosh.lean`, and `Artanh.lean` (both by Yuval Filmus). For additive functions Mathlib has the formula in the continuous case, in `Topology/Instances/RealVectorSpace.lean`, and it also proves that an additive function is continuous if it is measurable or bounded near $0$. Tau Ceti solves the differential equation $f'=cf$ on an interval, in `Analysis/ODE/ScalarLinear.lean`, and computes the length of a continuously differentiable curve, in `Analysis/Calculus/MetricVariation.lean`.
