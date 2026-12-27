(sec-derivatives-one-variable)=
# Derivatives of functions of one real variable

The derivative of a function of a real variable at a point is the limit of its difference quotients there. It is the slope of the line that
best approximates the graph near the point, and the velocity when the variable is time. The mean value theorem leads from the derivative back
to the function: it expresses the increment of the function over an interval in terms of the derivative at an intermediate point. For example,
a function on an interval is strictly increasing if its derivative is positive everywhere, and constant if its derivative is zero everywhere.

This page contains the following statements.

* {prf:ref}`def-derivative`: derivatives and one-sided derivatives.
* {prf:ref}`prop-differentiable-continuous`, {prf:ref}`prop-derivative-rules`, and {prf:ref}`thm-chain-rule-one-variable`:
  the continuity of differentiable functions, and the rules for sums, products, quotients, and compositions.
* {prf:ref}`thm-derivative-inverse-function`: the derivative of the inverse function.
* {prf:ref}`def-local-extremum` and {prf:ref}`prop-derivative-local-extremum`: local maxima and minima.
* {prf:ref}`thm-rolle` and {prf:ref}`thm-mean-value`: Rolle's theorem and the mean value theorem for one and for two functions.
* {prf:ref}`thm-derivative-monotone`: the sign of the derivative and monotonicity.
* {prf:ref}`prop-exponential-logarithm-powers`: the exponential function, the logarithm, powers, sine, cosine, and the number $\pi$.
* {prf:ref}`thm-mean-value-inequality` and {prf:ref}`cor-limit-of-derivatives`: the mean value inequality for functions with
  values in a normed space, and limits of derivatives.
* {prf:ref}`thm-darboux`: derivatives take all intermediate values.
* {prf:ref}`thm-lhopital`: L'Hôpital's rule.
* {prf:ref}`ex-derivatives`: examples and counterexamples.

Throughout, $I$ is an interval of $\mathbb{R}$ with more than one point, which may be open, closed, half-open, or unbounded, and $Y$ is a
real normed space ({prf:ref}`def-normed-space`); a complex normed space is also a real one. The case $Y=\mathbb{R}$ is the
classical one, and $Y=\mathbb{R}^n$ is the case of curves. A function $f\colon I\to\mathbb{R}$ is *increasing* if $f(s)\le f(t)$ for
$s<t$, and *strictly increasing* if $f(s)<f(t)$ for $s<t$; *decreasing* and *strictly decreasing* functions are defined
similarly. Derivatives of maps that are defined on open sets of normed spaces are treated on [](#sec-frechet-derivative), and
derivatives with respect to a complex variable on [](#sec-holomorphic-functions).

:::{prf:definition} Derivative
:label: def-derivative

Let $f\colon I\to Y$ be a function and $x\in I$. The function $f$ is *differentiable* at $x$ if the difference quotients

$$
\frac{f(t)-f(x)}{t-x},\qquad t\in I\setminus\{x\},
$$

have a limit in $Y$ as $t$ tends to $x$. This limit, which is unique by {prf:ref}`prop-unique-limits`, is the *derivative*
$f'(x)$ of $f$ at $x$. The function $f$ is *differentiable* if it is differentiable at every point of $I$, and then the function
$f'\colon I\to Y$ is its *derivative*.

If $x$ is not the right end point of $I$, the *right derivative* $f'_+(x)$ is the limit of the difference quotients as $t$ tends to $x$
with $t>x$, if it exists. If $x$ is not the left end point of $I$, the *left derivative* $f'_-(x)$ is the limit with $t<x$. So the derivative at an end point of $I$ is a
one-sided derivative, and $f$ is differentiable at an interior point $x$ of $I$ if and only if $f'_-(x)$ and $f'_+(x)$ exist and are equal.
:::

:::{prf:proposition} Differentiability and continuity
:label: prop-differentiable-continuous

Let $f\colon I\to Y$ be a function, $x\in I$, and $v\in Y$.

1. The function $f$ is differentiable at $x$ with $f'(x)=v$ if and only if there is a function $\varphi\colon I\to Y$ that is continuous
   at $x$, with $\varphi(x)=v$ and

   $$
   f(t)=f(x)+(t-x)\varphi(t)\qquad\text{for all }t\in I.
   $$

1. If $f$ is differentiable at $x$, then it is continuous at $x$.
1. Let $T\colon Y\to Z$ be a bounded linear map to a real normed space $Z$. If $f$ is differentiable at $x$, then $T\circ f$ is
   differentiable at $x$, with $(T\circ f)'(x)=T(f'(x))$.
:::

:::{prf:proof}
(1) A function $\varphi$ satisfies the equation and $\varphi(x)=v$ if and only if $\varphi(x)=v$ and $\varphi(t)$ is the difference quotient for $t\ne x$. This
function is continuous at $x$ if and only if the difference quotients tend to $v$.

(2) If $\varphi$ is as in (1), then $(t-x)\varphi(t)$ tends to $0\cdot\varphi(x)=0$ as $t$ tends to $x$.

(3) If $\varphi$ is as in (1), then $T(f(t))=T(f(x))+(t-x)\,T(\varphi(t))$, and $T\circ\varphi$ is continuous at $x$ by
{prf:ref}`prop-bounded-operators`. So (1) gives the claim.
:::

:::{prf:proposition} Rules for derivatives
:label: prop-derivative-rules

Let $f,g\colon I\to Y$ and $\alpha,\beta\colon I\to\mathbb{R}$ be differentiable at $x\in I$, and let $\lambda\in\mathbb{R}$.

1. The functions $f+g$ and $\lambda f$ are differentiable at $x$, with $(f+g)'(x)=f'(x)+g'(x)$ and $(\lambda f)'(x)=\lambda f'(x)$.
1. The function $\alpha f$ is differentiable at $x$, with $(\alpha f)'(x)=\alpha'(x)f(x)+\alpha(x)f'(x)$.
1. If $\alpha$ has no zeros in $I$, then $\beta/\alpha$ is differentiable at $x$, with

   $$
   \Bigl(\frac{\beta}{\alpha}\Bigr)'(x)=\frac{\beta'(x)\alpha(x)-\beta(x)\alpha'(x)}{\alpha(x)^2}.
   $$

1. Constant functions have the derivative $0$, and for $n\ge1$ the function $t\mapsto t^n$ has the derivative $t\mapsto nt^{n-1}$.
:::

:::{prf:proof}
By {prf:ref}`prop-differentiable-continuous`(1) there are functions $\varphi$ and $\gamma$ on $I$ that are continuous at $x$, with $\varphi(x)=f'(x)$,
$\gamma(x)=\alpha'(x)$, and

$$
f(t)=f(x)+(t-x)\varphi(t),\qquad\alpha(t)=\alpha(x)+(t-x)\gamma(t)\qquad\text{for }t\in I.
$$

(1) follows from the rules for limits of sums and multiples.

(2) We have

$$
\alpha(t)f(t)=\alpha(x)f(x)+(t-x)\bigl(\gamma(t)f(t)+\alpha(x)\varphi(t)\bigr).
$$

By {prf:ref}`prop-differentiable-continuous`(2) the function in the bracket is continuous at $x$. Its value there is
$\alpha'(x)f(x)+\alpha(x)f'(x)$.

(3) We have

$$
\frac1{\alpha(t)}=\frac1{\alpha(x)}-(t-x)\frac{\gamma(t)}{\alpha(t)\alpha(x)},
$$

so $1/\alpha$ has the derivative $-\alpha'(x)/\alpha(x)^2$ at $x$. The formula follows from (2), applied to $1/\alpha$ and $\beta$.

(4) The difference quotients of a constant function are $0$, and those of $t\mapsto t$ are $1$. If the claim holds for $n$, then by (2) the derivative of
$t^{n+1}=t\cdot t^n$ is $t^n+t\cdot nt^{n-1}=(n+1)t^n$.
:::

:::{prf:theorem} Chain rule in one variable
:label: thm-chain-rule-one-variable

Let $J\subseteq\mathbb{R}$ be an interval with more than one point, and let $g\colon I\to\mathbb{R}$ be a function with $g(I)\subseteq J$. If $g$ is
differentiable at $x\in I$ and $f\colon J\to Y$ is differentiable at $g(x)$, then $f\circ g$ is differentiable at $x$, and

$$
(f\circ g)'(x)=g'(x)\,f'(g(x)).
$$
:::

:::{prf:proof}
By {prf:ref}`prop-differentiable-continuous`(1) there are $\gamma\colon I\to\mathbb{R}$, continuous at $x$, and $\varphi\colon J\to Y$,
continuous at $g(x)$, with $g(t)=g(x)+(t-x)\gamma(t)$ for $t\in I$ and $f(s)=f(g(x))+(s-g(x))\varphi(s)$ for $s\in J$. Hence

$$
f(g(t))=f(g(x))+(t-x)\,\gamma(t)\,\varphi(g(t))\qquad\text{for }t\in I.
$$

Since $g$ is continuous at $x$, so is $t\mapsto\gamma(t)\varphi(g(t))$, and its value at $x$ is $g'(x)f'(g(x))$.
:::

:::{prf:theorem} Derivative of the inverse function
:label: thm-derivative-inverse-function

Let $f\colon I\to\mathbb{R}$ be continuous and injective. Then $f$ is strictly increasing or strictly decreasing, $J=f(I)$ is an interval with more than one point, and
the inverse function $g\colon J\to I$ is continuous.

Let $f$ be differentiable at $x\in I$. If $f'(x)\ne0$, then $g$ is differentiable at $f(x)$, and

$$
g'(f(x))=\frac1{f'(x)}.
$$

If $f'(x)=0$, then $g$ is not differentiable at $f(x)$.
:::

:::{prf:proof}
The interval $I$ is connected ({prf:ref}`thm-connected-subsets-line`), and its topology is its order topology
({prf:ref}`prop-order-topology-subspace`(2)). So {prf:ref}`thm-injective-continuous-order` gives the first claim. Let
$\varphi\colon I\to\mathbb{R}$ be the function in {prf:ref}`prop-differentiable-continuous`(1), and let $f'(x)\ne0$. Then $\varphi(x)=f'(x)\ne0$, and $\varphi(t)\neq0$ for
$t\neq x$, because $f$ is injective. For $s\in J$ and $t=g(s)$ the equation $f(t)=f(x)+(t-x)\varphi(t)$ gives

$$
g(s)=g(f(x))+(s-f(x))\,\frac1{\varphi(g(s))},
$$

and $1/(\varphi\circ g)$ is continuous at $f(x)$ with the value $1/f'(x)$. This proves the second claim. If $g$ is differentiable at $f(x)$, then
{prf:ref}`thm-chain-rule-one-variable`, applied to $g(f(t))=t$, gives $1=f'(x)\,g'(f(x))$, and so $f'(x)\ne0$.
:::

:::{prf:definition} Local maximum, local minimum
:label: def-local-extremum

Let $S$ be a topological space, $f\colon S\to\mathbb{R}$ a function, and $c\in S$. The function $f$ has a *local maximum* at $c$ if there is a
neighbourhood $U$ of $c$ with $f(t)\le f(c)$ for all $t\in U$, and a *local minimum* at $c$ if there is one with $f(t)\ge f(c)$ for all
$t\in U$. The local maximum or minimum is *strict* if $U$ can be chosen with $f(t)\neq f(c)$ for all $t\in U\setminus\{c\}$. A
*local extremum* is a local maximum or a local minimum.
:::

:::{prf:proposition} Derivative at a local extremum
:label: prop-derivative-local-extremum

Let $f\colon I\to\mathbb{R}$ have a local extremum at an interior point $c$ of $I$. If $f$ is differentiable at $c$, then $f'(c)=0$.
:::

:::{prf:proof}
Suppose that the extremum is a maximum; otherwise consider $-f$. For $t$ near $c$ the quotient $\frac{f(t)-f(c)}{t-c}$ is $\le0$ if $t>c$, and
$\ge0$ if $t<c$. Since $c$ is an interior point, there are such $t$ arbitrarily near $c$ on both sides. So the limit $f'(c)$ is both $\le0$ and $\ge0$.
:::

:::{prf:theorem} Rolle's theorem
:label: thm-rolle

Let $a<b$, and let $f\colon[a,b]\to\mathbb{R}$ be continuous on $[a,b]$ and differentiable at every point of $(a,b)$. If $f(a)=f(b)$, then
there is $c\in(a,b)$ with $f'(c)=0$.
:::

:::{prf:proof}
By {prf:ref}`prop-extreme-values-order`(4) there is $c\in(a,b)$ at which $f$ takes its greatest or its least value. So
{prf:ref}`prop-derivative-local-extremum` gives $f'(c)=0$.
:::

:::{prf:theorem} Mean value theorem
:label: thm-mean-value

Let $a<b$, and let $f,g\colon[a,b]\to\mathbb{R}$ be continuous on $[a,b]$ and differentiable at every point of $(a,b)$.

1. There is $c\in(a,b)$ with $f(b)-f(a)=f'(c)(b-a)$.
1. (Cauchy's mean value theorem) There is $c\in(a,b)$ with

   $$
   (f(b)-f(a))\,g'(c)=(g(b)-g(a))\,f'(c).
   $$
:::

:::{prf:proof}
(2) The function $h=(f(b)-f(a))\,g-(g(b)-g(a))\,f$ is continuous on $[a,b]$ and differentiable at the points of $(a,b)$, and

$$
h(a)=f(b)g(a)-g(b)f(a)=h(b).
$$

By {prf:ref}`thm-rolle` there is $c\in(a,b)$ with $h'(c)=0$. This is the claim, by {prf:ref}`prop-derivative-rules`(1).

(1) is the case $g(t)=t$ of (2).
:::

:::{prf:theorem} Monotonicity and the sign of the derivative
:label: thm-derivative-monotone

Let $f\colon I\to\mathbb{R}$ be continuous, and differentiable at every interior point of $I$.

1. The function $f$ is increasing if and only if $f'(t)\ge0$ for every interior point $t$ of $I$, and it is decreasing if and only if
   $f'(t)\le0$ for every interior point $t$.
1. If $f'(t)>0$ for every interior point $t$, then $f$ is strictly increasing. If $f'(t)<0$ for every interior point $t$, then $f$ is strictly
   decreasing.
1. The function $f$ is constant if and only if $f'(t)=0$ for every interior point $t$.
:::

:::{prf:proof}
Let $s<t$ in $I$. By {prf:ref}`thm-mean-value`(1) there is $c\in(s,t)$ with $f(t)-f(s)=f'(c)(t-s)$, and $c$ is an interior point of $I$. So the conditions
on $f'$ imply the claims on $f$. Conversely, if $f$ is increasing, then all its difference quotients are $\ge0$, and so are their limits. For
decreasing functions consider $-f$. A constant function is increasing and decreasing.
:::

:::{prf:proposition} Exponential function, logarithm, powers, sine, cosine, and $\pi$
:label: prop-exponential-logarithm-powers

1. The function $\exp\colon\mathbb{R}\to\mathbb{R}$ is a strictly increasing bijection onto $(0,\infty)$, and $\exp'=\exp$.
1. Its inverse function from $(0,\infty)$ to $\mathbb{R}$ is the *logarithm* $\log$. It is differentiable, with $\log'(y)=\frac1y$, and
   $\log(yz)=\log y+\log z$ for $y,z>0$.
1. For $p\in\mathbb{R}$ and $y>0$ let $y^p=\exp(p\log y)$. For $p\in\mathbb{N}$ this is the product of $p$ factors $y$. We have
   $y^{p+q}=y^py^q$, $(y^p)^q=y^{pq}$, and $(yz)^p=y^pz^p$. The function $y\mapsto y^p$ on $(0,\infty)$ has the derivative $y\mapsto p\,y^{p-1}$. If $p>0$, then with $0^p=0$ it is
   continuous and strictly increasing on $[0,\infty)$.
1. For $t\in\mathbb{R}$ let $\cos t$ and $\sin t$ be the real and the imaginary part of $\exp(it)$. Then $\cos^2t+\sin^2t=1$,
   $\cos'=-\sin$, and $\sin'=\cos$.
1. There is a least number $\pi>0$ with $\sin\pi=0$. We have $\sin t>0$ for $0<t<\pi$, and $\exp(i\pi)=-1$. The function $\exp\colon\mathbb{C}\to\mathbb{C}$ has the
   period $2\pi i$, that is, $\exp(z+2\pi i)=\exp(z)$ for all $z\in\mathbb{C}$, and $\exp(z)=1$ if and only if $z=2\pi ik$ with $k\in\mathbb{Z}$.
1. We have $\cos\frac\pi2=0$, and $\cos t>0$ for $|t|<\frac\pi2$. The function $t\mapsto\exp(it)$ is a bijection from $[0,2\pi)$ onto the set of the complex
   numbers of absolute value $1$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-exponential-derivative`(1) with $A=\mathbb{R}$ and $a=1$, the function $\exp$ is differentiable and $\exp'=\exp$. By
{prf:ref}`thm-exponential-sum` we have $\exp(t)=\exp(t/2)^2$ and $\exp(t)\exp(-t)=1$, so $\exp(t)>0$. By
{prf:ref}`thm-derivative-monotone`(2), $\exp$ is strictly increasing. For $t>0$ there is $c\in(0,t)$ with $\exp(t)-1=\exp(c)\,t\ge t$ by
{prf:ref}`thm-mean-value`(1). So $\exp$ takes arbitrarily large values, and because of $\exp(-t)=1/\exp(t)$ it takes values
arbitrarily near $0$. By {prf:ref}`thm-intermediate-value-order`(2) its range is $(0,\infty)$.

(2) By {prf:ref}`thm-derivative-inverse-function` the logarithm is differentiable, and its derivative at $y=\exp(x)$ is
$1/\exp(x)=1/y$. The last formula follows from $\exp(\log y+\log z)=yz$.

(3) We have $\exp(p\log y)=\exp(\log y)^p$ for $p\in\mathbb{N}$ by {prf:ref}`thm-exponential-sum`(2). The first and the third rule follow from the rules for $\exp$ and $\log$, and
$(y^p)^q=\exp(q\,p\log y)$ because $\log(y^p)=p\log y$. By {prf:ref}`thm-chain-rule-one-variable` the derivative of $\exp(p\log y)$ is
$\frac py\exp(p\log y)=p\,y^py^{-1}=p\,y^{p-1}$. Let $p>0$. Then $y\mapsto y^p$ is a composition of strictly increasing functions, and its values are positive. For $\varepsilon>0$ and
$0<y<\varepsilon^{1/p}$ we have $y^p<\varepsilon$, so it is continuous at $0$.

(4) By {prf:ref}`thm-exponential-derivative`(1) the function $t\mapsto\exp(it)$ from $\mathbb{R}$ to $\mathbb{C}$ has the derivative
$i\exp(it)=-\sin t+i\cos t$. The real and the imaginary part are bounded real linear maps from $\mathbb{C}$ to $\mathbb{R}$, so
{prf:ref}`prop-differentiable-continuous`(3) gives $\cos'$ and $\sin'$. The complex conjugate of $\exp(it)$ is $\exp(-it)$, because the
coefficients of the exponential series are real. So $\cos^2t+\sin^2t=\exp(it)\exp(-it)=1$.

(5) We have $\cos0=1$ and $\sin0=0$, because $\exp(0)=1$. Since $\sin'(0)=1$, there is $\delta>0$ with $\sin t>0$ for $0<t<\delta$. Suppose that $\sin$ has no zero in $(0,\infty)$. Then
$\sin t>0$ for all $t>0$ by {prf:ref}`thm-intermediate-value-order`(2). If $\cos s<0$ for some $s>0$, then $\cos t\le\cos s$ for $t\ge s$, because $\cos'=-\sin<0$ on $(0,\infty)$. So
$\sin t\le\sin s+(t-s)\cos s$ for $t\geq s$ by {prf:ref}`thm-mean-value`(1), and this is negative for large $t$. If $\cos t\ge0$ for all $t>0$, then $\sin$ is increasing on $(0,\infty)$,
and in the same way $\cos t\le\cos1-(t-1)\sin1$ for $t\ge1$, which is negative for large $t$. Both cases are contradictions. So $\sin$ has zeros in $(0,\infty)$, and all of them are at least $\delta$. Since $\sin$ is continuous,
their infimum $\pi$ is a zero. It is the least one, and $\sin t>0$ for $0<t<\pi$ by {prf:ref}`thm-intermediate-value-order`(2).

By {prf:ref}`thm-derivative-monotone`(2), $\cos$ is strictly decreasing on $[0,\pi]$, so $\cos\pi<1$. Since $\cos^2\pi=1$ by (4), we have $\cos\pi=-1$, that is, $\exp(i\pi)=-1$. By
{prf:ref}`thm-exponential-sum` it follows that $\exp(2\pi i)=(-1)^2=1$ and $\exp(z+2\pi i)=\exp(z)$. In particular $\exp(2\pi ik)=1$ for $k\in\mathbb{Z}$. Conversely, let $\exp(z)=1$ and
$z=x+iy$ with $x,y\in\mathbb{R}$. Then $1=|\exp(x)\exp(iy)|=\exp(x)$ by (4), and so $x=0$ by (1). Let $y=2\pi k+s$ with $k\in\mathbb{Z}$ and $0\le s<2\pi$. Then $\exp(is/2)^2=\exp(is)=1$, so
$\exp(is/2)=\pm1$ and $\sin(s/2)=0$. Since $0\le s/2<\pi$, this gives $s=0$.

(6) By (5) we have $\exp(i\frac\pi2)^2=\exp(i\pi)=-1$. So $\exp(i\frac\pi2)=\pm i$, and $\cos\frac\pi2=0$. The function $\cos$ is even, because $\exp(-it)$ is the complex conjugate of $\exp(it)$. It is
strictly decreasing on $[0,\pi]$ by {prf:ref}`thm-derivative-monotone`(2), because $\cos'=-\sin$ is negative on $(0,\pi)$. So $\cos t>\cos\frac\pi2=0$ for $0\le t<\frac\pi2$, and hence for $|t|<\frac\pi2$.

By (4) we have $|\exp(it)|=1$ for all $t\in\mathbb{R}$. Let $a,b\in\mathbb{R}$ with $a^2+b^2=1$. Since $\cos0=1$ and $\cos\pi=-1$, there is $t\in[0,\pi]$ with $\cos t=a$ by
{prf:ref}`thm-intermediate-value-order`(2). Then $\sin t\ge0$ by (5) and $\sin^2t=1-a^2=b^2$ by (4), so $\sin t=|b|$. If $b\ge0$, this says that $\exp(it)=a+ib$. If $b<0$, then $\sin t\ne0$, so $0<t<\pi$ and
$\pi<2\pi-t<2\pi$, and $\exp(i(2\pi-t))=\exp(-it)=a-i|b|=a+ib$. So every complex number of absolute value $1$ is a value of the function on $[0,2\pi)$. Finally, let $0\le s\le t<2\pi$ and $\exp(is)=\exp(it)$. Then
$\exp(i(t-s))=1$, so $t-s$ is an integer multiple of $2\pi$ by (5). Since $0\le t-s<2\pi$, this gives $s=t$.
:::

:::{prf:theorem} Mean value inequality
:label: thm-mean-value-inequality

Let $a<b$, and let $f\colon[a,b]\to Y$ and $g\colon[a,b]\to\mathbb{R}$ be continuous on $[a,b]$ and differentiable at every point of $(a,b)$.

1. If $\|f'(t)\|\le g'(t)$ for all $t\in(a,b)$, then $\|f(b)-f(a)\|\le g(b)-g(a)$.
1. Let $v\in Y$ and $C\ge0$. If $\|f'(t)-v\|\le C$ for all $t\in(a,b)$, then $\|f(b)-f(a)-(b-a)v\|\le C(b-a)$. In particular
   $\|f(b)-f(a)\|\le C(b-a)$ if $\|f'(t)\|\le C$ for all $t\in(a,b)$, and $f$ is constant if $f'(t)=0$ for all $t\in(a,b)$.
:::

:::{prf:proof}
(1) If $f(b)=f(a)$, the claim is $g(a)\leq g(b)$, which follows from $g'\ge0$ by {prf:ref}`thm-derivative-monotone`(1). Otherwise, by
{prf:ref}`cor-norming-functionals`, there is a bounded linear functional $\psi$ on $Y$ with $\|\psi\|=1$ and
$\psi(f(b)-f(a))=\|f(b)-f(a)\|$. By {prf:ref}`prop-differentiable-continuous`(3) the function $h=g-\psi\circ f$ has at $t\in(a,b)$ the derivative

$$
h'(t)=g'(t)-\psi(f'(t))\ge g'(t)-\|f'(t)\|\ge0.
$$

So $h$ is increasing by {prf:ref}`thm-derivative-monotone`(1), and $h(a)\le h(b)$ means that $\|f(b)-f(a)\|\le g(b)-g(a)$.

(2) By {prf:ref}`prop-derivative-rules` the function $t\mapsto f(t)-tv$ has the derivative $f'(t)-v$. So the first claim follows from (1) with $g(t)=Ct$. The second one
is the case $v=0$. If $f'=0$ on $(a,b)$, this case with $C=0$, applied to the intervals $[a,t]$, gives $f(t)=f(a)$ for all $t\in(a,b]$.
:::

:::{prf:corollary} Limits of derivatives
:label: cor-limit-of-derivatives

Let $f\colon I\to Y$ be continuous, let $x\in I$, and let $f$ be differentiable at every point of $I\setminus\{x\}$. If $f'(t)$ has the limit $v\in Y$ as $t$ tends to
$x$ with $t\ne x$, then $f$ is differentiable at $x$, and $f'(x)=v$.
:::

:::{prf:proof}
Let $\varepsilon>0$. There is $\delta>0$ with $\|f'(t)-v\|\le\varepsilon$ for all $t\in I$ with $0<|t-x|<\delta$. For such $t$,
{prf:ref}`thm-mean-value-inequality`(2), applied to the interval with the end points $t$ and $x$, gives $\|f(t)-f(x)-(t-x)v\|\le\varepsilon|t-x|$. So the
distance of the difference quotient from $v$ is at most $\varepsilon$.
:::

:::{prf:theorem} Darboux's theorem
:label: thm-darboux

Let $f\colon I\to\mathbb{R}$ be differentiable.

1. If $a<b$ are points of $I$ and $\lambda$ lies strictly between $f'(a)$ and $f'(b)$, then there is $c\in(a,b)$ with $f'(c)=\lambda$. So $f'(I)$ is an
   interval or a point.
1. If $f'$ has no zeros, then either $f'(t)>0$ for all $t\in I$ or $f'(t)<0$ for all $t\in I$, and $f$ is strictly increasing or strictly
   decreasing.
1. If $f'(t)$ has a limit in $\mathbb{R}$ as $t$ tends to $x\in I$ from the left or from the right, then this limit is $f'(x)$. So $f'$ has no jumps.
:::

:::{prf:proof}
(1) We may assume that $f'(a)<\lambda<f'(b)$; otherwise consider $-f$ and $-\lambda$. Let $h(t)=f(t)-\lambda t$. By
{prf:ref}`thm-heine-borel` and {prf:ref}`thm-extreme-values`, $h$ takes its least value on $[a,b]$ at a point $c$. Since $h'(a)<0$, we have $h(t)<h(a)$ for all $t>a$ that are
near $a$, and since $h'(b)>0$, we have $h(t)<h(b)$ for all $t<b$ that are near $b$. So $c$ is neither $a$ nor $b$, and $h'(c)=0$ by
{prf:ref}`prop-derivative-local-extremum`. Hence $f'(c)=\lambda$.

(2) The first claim follows from (1) with $\lambda=0$, and the second one from {prf:ref}`thm-derivative-monotone`(2).

(3) Apply {prf:ref}`cor-limit-of-derivatives` to the restriction of $f$ to the points $t\le x$ or to the points $t\ge x$ of $I$. The derivative of this
restriction at $x$ is $f'(x)$.
:::

:::{prf:theorem} L'Hôpital's rule
:label: thm-lhopital

Let $-\infty\le a<b\le\infty$, and let $f,g\colon(a,b)\to\mathbb{R}$ be differentiable, with $g'(t)\ne0$ for all $t\in(a,b)$. Suppose that
$f'(t)/g'(t)$ has the limit $A\in[-\infty,\infty]$ as $t$ tends to $a$, and that one of the following conditions holds.

1. Both $f(t)$ and $g(t)$ tend to $0$ as $t$ tends to $a$.
1. The absolute value $|g(t)|$ tends to $\infty$ as $t$ tends to $a$.

Then $g(t)\ne0$ for all $t$ near $a$, and $f(t)/g(t)$ has the limit $A$ as $t$ tends to $a$. The same holds with $b$ in place of $a$.
:::

:::{prf:proof}
The claim for $b$ follows from the claim for $a$, applied to $f(-t)$ and $g(-t)$ on $(-b,-a)$, because the quotient of the derivatives of these
functions at $t$ is $f'(-t)/g'(-t)$. By {prf:ref}`thm-darboux`(2) the function $g$ is strictly monotone. So it has at most one zero, and
$g(s)\ne g(t)$ for $s\ne t$. For $a<s<t<b$, {prf:ref}`thm-mean-value`(2) gives $c\in(s,t)$ with

$$
q(s,t):=\frac{f(t)-f(s)}{g(t)-g(s)}=\frac{f'(c)}{g'(c)}.
$$

Let $V$ be a closed interval of $[-\infty,\infty]$ that is a neighbourhood of $A$. There is $t_0\in(a,b)$ with $f'(c)/g'(c)\in V$ for all
$c\in(a,t_0)$, and such that $g$ has no zeros in $(a,t_0)$. So $q(s,t)\in V$ for $a<s<t<t_0$.

Suppose that (1) holds. For fixed $t\in(a,t_0)$ the quotient $q(s,t)$ tends to $f(t)/g(t)$ as $s$ tends to $a$. Since $V$ is closed, $f(t)/g(t)\in V$ for all
$t\in(a,t_0)$. Every neighbourhood of $A$ contains such an interval $V$, and the claim follows.

Suppose that (2) holds, and fix $t\in(a,t_0)$. For $s\in(a,t)$ we have $f(s)=f(t)-q(s,t)(g(t)-g(s))$, and so

$$
\frac{f(s)}{g(s)}=q(s,t)\Bigl(1-\frac{g(t)}{g(s)}\Bigr)+\frac{f(t)}{g(s)}.
$$

As $s$ tends to $a$, the bracket tends to $1$ and the last summand tends to $0$. If $A$ is finite, let $\varepsilon>0$ and
$V=[A-\varepsilon,A+\varepsilon]$. Then $q(s,t)$ is bounded, so $\frac{f(s)}{g(s)}-q(s,t)$ tends to $0$, and $\bigl|\frac{f(s)}{g(s)}-A\bigr|\le2\varepsilon$ for all $s$ near $a$. If
$A=\infty$, let $V=[r,\infty]$ with $r>0$. For all $s$ near $a$ the bracket is at least $\frac12$ and the last summand is at least $-1$, so
$\frac{f(s)}{g(s)}\ge\frac r2-1$. Since $r$ is arbitrary, the limit is $\infty$. If $A=-\infty$, consider $-f$.
:::

:::{prf:example}
:label: ex-derivatives

1. The function $t\mapsto|t|$ on $\mathbb{R}$ has the left derivative $-1$ and the right derivative $1$ at $0$. So it is continuous, but not
   differentiable at $0$.
1. Let $f(t)=t^2\sin\frac1t$ for $t\ne0$ and $f(0)=0$. The difference quotient of $f$ at $0$ is $t\sin\frac1t$, so $f'(0)=0$. For $t\neq0$ we have
   $f'(t)=2t\sin\frac1t-\cos\frac1t$, and this has no limit as $t$ tends to $0$. So a derivative need not be continuous, and the converse of
   {prf:ref}`cor-limit-of-derivatives` is false.
1. The function $f(t)=\exp(it)$ from $[0,2\pi]$ to $\mathbb{C}$ satisfies $f(0)=f(2\pi)$ by {prf:ref}`prop-exponential-logarithm-powers`(5), and $|f'(t)|=1$ for all $t$. So {prf:ref}`thm-mean-value` does not hold for
   functions with values in $\mathbb{R}^2$. {prf:ref}`thm-mean-value-inequality` takes its place.
1. The function $f(t)=t^3$ on $\mathbb{R}$ is strictly increasing, although $f'(0)=0$. So the converse of
   {prf:ref}`thm-derivative-monotone`(2) is false. The inverse function of $f$ is not differentiable at $0$, by {prf:ref}`thm-derivative-inverse-function`.
1. For every $n\in\mathbb{N}$ the quotient $\exp(t)/t^n$ tends to $\infty$ as $t$ tends to $\infty$. For $n=0$ this holds by
   {prf:ref}`prop-exponential-logarithm-powers`(1). For $n\ge1$ it follows by induction from {prf:ref}`thm-lhopital`, because the quotient of the derivatives is
   $\frac1n\exp(t)/t^{n-1}$.
1. Let $f(t)=t+\sin t$ and $g(t)=t$. Then $f(t)/g(t)$ tends to $1$ as $t$ tends to $\infty$, but $f'(t)/g'(t)=1+\cos t$ has no limit. So the
   converse of {prf:ref}`thm-lhopital` is false.
:::

% history

The mean value theorem grew out of estimates for the difference quotient. Lagrange showed in his theory of analytic functions, whose second
edition appeared in 1813, that a function with positive derivative is increasing, and deduced that $f(x)=f(0)+xf'(u)$ for some $u$ between $0$ and $x$
(Part I, nos. 38–40 of {cite}`Lagrange1813`). Cauchy defined the derivative in his lectures of 1823 as the limit of the difference quotient (Third lesson of {cite}`Cauchy1823`). He
showed there that the difference quotient of $f$ over an interval lies between the least and the greatest value of $f'$, and he deduced the mean value theorem for functions with
continuous derivative (Seventh lesson of {cite}`Cauchy1823`). In an addition at the end of the book he proved the theorem for two functions, also
for continuous derivatives, and applied it to quotients of the form $\frac00$ and to the remainder of Taylor's formula (Addition of {cite}`Cauchy1823`). In his tract of 1910
Young proves the mean value theorem for functions that are differentiable inside the interval and continuous at its end points. He begins with the case $f(a)=f(b)=0$,
which he calls Rolle's theorem, and reduces the general case to it (Article 15 of {cite}`Young1910`).

Darboux proved in 1875, in a memoir on discontinuous functions, that a derivative takes every value between two of its values, although it need
not be continuous. His proof, like the one here, considers an extreme value of $f(x)-Mx$ (pp. 109–110 of {cite}`Darboux1875`).

The page follows the textbook of Rudin (Chapter 5 of {cite}`Rudin1976`), who treats functions on an interval $[a,b]$ and, in Theorem 5.19, functions with values in $\mathbb{R}^n$.
He treats the functions $\exp$, $\log$, $\sin$, and $\cos$ in a later chapter, where $\pi$ is defined as twice the least positive zero of $\cos$ (Chapter 8 of {cite}`Rudin1976`).
Rolle's theorem in the form given here and the derivative of the inverse function are theorems in the textbook of Beals (Theorems 8.3 and 8.11 of {cite}`Beals2004`). Freed proves the
mean value inequality for functions with values in a normed space, without the use of linear functionals (Theorem 7.22 of {cite}`Freed2019`).

% formalisation-note

The files of Mathlib that are named here are in the folder `Mathlib/Analysis/Calculus`. The derivative is defined in `Deriv/Basic.lean`
for functions on a nontrivially normed field with values in a topological vector space over it. The function `deriv f` has the value $0$ at the points at which $f$ is not differentiable, and the predicate `HasDerivAt` says that
$f$ is differentiable with a given derivative. Derivatives relative to a subset, such as the interval $I$, are expressed by `HasDerivWithinAt` and
`derivWithin`. Most of the theorems of this page are in the files
`LocalExtr/Rolle.lean` by Yury Kudryashov and Anatole Dedecker, `MeanValue.lean` and `Deriv/MeanValue.lean` by Sébastien Gouëzel and Yury Kudryashov,
`Darboux.lean` by Yury Kudryashov, `LHopital.lean` by Anatole Dedecker, and `FDeriv/Extend.lean` by Sébastien Gouëzel. The chain rule, the derivative of the inverse function, and local extrema are in `Deriv/Comp.lean`, `Deriv/Inverse.lean`, and
`LocalExtr/Basic.lean`. The functions in {prf:ref}`prop-exponential-logarithm-powers` are treated in the folder `Mathlib/Analysis/SpecialFunctions`.

L'Hôpital's rule is proved in Mathlib for quotients of the form $\frac00$. Case (2) of
{prf:ref}`thm-lhopital`, in which the denominator tends to $\pm\infty$, was not found in Mathlib. For the limit $0$ it is in Tau Ceti, in the file `TauCeti/Analysis/Calculus/Deriv/Growth.lean` by the Tau Ceti contributors.
