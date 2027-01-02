(sec-continuous-functions-of-one-variable)=
# Continuous functions of one real variable

A function of a real variable is continuous at a point if its values at nearby points are as close as one wishes to its value there. A continuous function on a closed bounded interval takes a largest value, a smallest value, and every value in between.

For example, let $f(x)=x^2$, let $a$ be a real number, and let $\varepsilon>0$. If $|x-a|<1$, then $|x+a|\leq|x-a|+2|a|<2|a|+1$, and so
$$
|x^2-a^2|=|x-a|\,|x+a|\leq(2|a|+1)\,|x-a|.
$$
So $|x^2-a^2|<\varepsilon$ for all $x$ with $|x-a|<\delta$, where $\delta$ is the smaller of the numbers $1$ and $\frac\varepsilon{2|a|+1}$. For $a=3$ and $\varepsilon=\frac1{100}$ this gives $\delta=\frac1{700}$. The number $\delta$ depends on $\varepsilon$ and also on the point $a$: it has to be chosen smaller and smaller as $|a|$ grows. The function $g(x)=\frac{x^2-9}{x-3}$ is not defined at $3$, but it agrees with $x+3$ at all other points. So its values are close to $6$ near $3$, and $6$ is its limit at $3$.

This page contains

* limits and continuity ({prf:ref}`def-limit-of-function`), with examples ({prf:ref}`ex-limits-of-functions`), and their description by sequences ({prf:ref}`prop-function-limits-by-sequences`);
* the rules for limits ({prf:ref}`prop-rules-for-function-limits`) and for continuous functions ({prf:ref}`thm-continuous-functions-rules`), and the kinds of discontinuities ({prf:ref}`def-kinds-of-discontinuities`);
* the intermediate value theorem, proved by bisection ({prf:ref}`thm-intermediate-value-bisection`), with applications to equations ({prf:ref}`ex-zeros-by-bisection`);
* the extreme value theorem ({prf:ref}`thm-extreme-value-interval`) and the images of intervals ({prf:ref}`cor-images-of-intervals`);
* uniform continuity and the Heine–Cantor theorem ({prf:ref}`thm-uniform-continuity-interval` and {prf:ref}`ex-uniform-continuity-on-line`);
* monotone functions ({prf:ref}`thm-monotone-functions-interval`), the continuity of inverse functions ({prf:ref}`thm-continuous-inverse-interval`), and roots ({prf:ref}`ex-continuity-of-roots`);
* Dirichlet's function, which is not continuous at any point ({prf:ref}`ex-dirichlet-function`).

As usual, an interval is a set $I$ of real numbers that contains with any two points all numbers between them. If $I$ is not empty and has the infimum $s$ and the supremum $t$ in $[-\infty,\infty]$, then every $x$ with $s<x<t$ belongs to $I$, so $I$ is one of the sets $(s,t)$, $[s,t)$, $(s,t]$, and $[s,t]$. A *basic neighbourhood* of a real number $a$ is an interval $(a-\delta,a+\delta)$ with $\delta>0$. A basic neighbourhood of $\infty$ is a set $(c,\infty]$ with $c\in\mathbb{R}$, and one of $-\infty$ is a set $[-\infty,c)$. Two different elements of $[-\infty,\infty]$ have disjoint basic neighbourhoods. A sequence $(x_n)$ of real numbers has the limit $a\in[-\infty,\infty]$ if and only if every basic neighbourhood of $a$ contains $x_n$ for all large $n$ ({prf:ref}`def-limit-real-sequence`).

:::{prf:definition} Limits and continuity
:label: def-limit-of-function

Let $D$ be a set of real numbers and $f\colon D\to\mathbb{R}$ a function.

1. An element $a$ of $[-\infty,\infty]$ is an *accumulation point* of $D$ if every basic neighbourhood of $a$ contains a point of $D$ different from $a$.
1. Let $a$ be an accumulation point of $D$, and let $\ell\in[-\infty,\infty]$. The function $f$ has the *limit* $\ell$ at $a$ if for every basic neighbourhood $V$ of $\ell$ there is a basic neighbourhood $U$ of $a$ such that $f(x)\in V$ for all $x\in D\cap U$ with $x\neq a$. We write $f(x)\to\ell$ as $x\to a$, or $\lim_{x\to a}f(x)=\ell$. If $a$ and $\ell$ are real, this says that for every $\varepsilon>0$ there is $\delta>0$ such that $|f(x)-\ell|<\varepsilon$ for all $x\in D$ with $0<|x-a|<\delta$.
1. Let $a$ be a real number. The *limit from the left* $\lim_{x\to a^-}f(x)$ is the limit at $a$ of the restriction of $f$ to $D\cap(-\infty,a)$, and the *limit from the right* $\lim_{x\to a^+}f(x)$ is that of its restriction to $D\cap(a,\infty)$, if $a$ is an accumulation point of these sets and the limits exist.
1. The function $f$ is *continuous* at a point $a\in D$ if for every $\varepsilon>0$ there is $\delta>0$ such that $|f(x)-f(a)|<\varepsilon$ for all $x\in D$ with $|x-a|<\delta$. It is continuous if it is continuous at every point of $D$.
1. The line $y=mx+q$ is an *asymptote* of $f$ for $x\to\infty$ if $f(x)-(mx+q)\to0$ as $x\to\infty$, and in the same way for $x\to-\infty$. The line $x=a$ is a *vertical asymptote* of $f$ if $f$ has the limit $\infty$ or $-\infty$ at $a$ from the left or from the right.

:::

A function has at most one limit at $a$, because different elements of $[-\infty,\infty]$ have disjoint basic neighbourhoods. The value $f(a)$, if there is one, plays no part in the limit at $a$. If $a\in D$ is an accumulation point of $D$, then $f$ is continuous at $a$ if and only if $f(x)\to f(a)$ as $x\to a$. At a point of $D$ that is not an accumulation point of $D$ every function is continuous. Limits and continuity of maps between topological spaces, of which these are special cases, are treated on [](#sec-filter-convergence) and [](#sec-continuous-maps).

:::{prf:example} Limits of functions
:label: ex-limits-of-functions

1. For $x\neq1$ let
$$
f(x)=\frac{2x^2+1}{x-1}=2x+2+\frac3{x-1}.
$$
   The fraction on the right tends to $0$ as $x\to\infty$ and as $x\to-\infty$, so the line $y=2x+2$ is an asymptote on both sides. If $x\to1$ from the right, then $f(x)\to\infty$, and if $x\to1$ from the left, then $f(x)\to-\infty$. So $x=1$ is a vertical asymptote, and $f$ has no limit at $1$.
1. The function $x\mapsto\sin\frac1x$ on $\mathbb{R}\setminus\{0\}$ has no limit at $0$. In every interval $(-\delta,\delta)$ it has the values $0$ and $1$, at the points $\frac1{2\pi n}$ and $\frac1{2\pi n+\pi/2}$ with large $n\in\mathbb{N}$. On the other hand, $x\sin\frac1x\to0$ as $x\to0$, because $|x\sin\frac1x|\leq|x|$.
1. For $x\in\mathbb{R}$ let $\lfloor x\rfloor$ be the largest integer that is at most $x$. At an integer $k$ this function has the limit $k-1$ from the left and the limit $k$ from the right. It is continuous at every point that is not an integer.

:::

:::{prf:proposition} Limits by sequences
:label: prop-function-limits-by-sequences

Let $f\colon D\to\mathbb{R}$ be a function on a set $D$ of real numbers, and let $a\in[-\infty,\infty]$ be an accumulation point of $D$.

1. There are sequences $(x_n)$ of points of $D$ different from $a$ with $x_n\to a$. The function $f$ has the limit $\ell\in[-\infty,\infty]$ at $a$ if and only if $f(x_n)\to\ell$ for every such sequence.
1. If $(f(x_n))$ has a limit in $[-\infty,\infty]$ for every such sequence, then $f$ has a limit at $a$.
1. The function $f$ is continuous at a point $b\in D$ if and only if $f(x_n)\to f(b)$ for every sequence $(x_n)$ in $D$ with $x_n\to b$.

:::

:::{prf:proof}
For $n\in\mathbb{N}$ let $U_n$ be the basic neighbourhood $(a-\frac1{n+1},a+\frac1{n+1})$ of $a$ if $a$ is real, $(n,\infty]$ if $a=\infty$, and $[-\infty,-n)$ if $a=-\infty$. Every basic neighbourhood of $a$ contains $U_n$ for all large $n$. So if $x_n\in U_n$ for all $n$, then $x_n\to a$.

(1) Since $a$ is an accumulation point of $D$, we can choose $x_n\in D\cap U_n$ with $x_n\neq a$, and then $x_n\to a$. Let $\ell$ be the limit of $f$ at $a$, let $(x_n)$ be a sequence as in (1), and let $V$ be a basic neighbourhood of $\ell$. There is a basic neighbourhood $U$ of $a$ such that $f(x)\in V$ for all $x\in D\cap U$ with $x\neq a$. Since $x_n\in U$ for all large $n$, also $f(x_n)\in V$ for all large $n$. So $f(x_n)\to\ell$. Conversely, suppose that $\ell$ is not the limit of $f$ at $a$. Then there is a basic neighbourhood $V$ of $\ell$ such that for every $n$ there is $x_n\in D\cap U_n$ with $x_n\neq a$ and $f(x_n)\notin V$. So $x_n\to a$, but $(f(x_n))$ does not have the limit $\ell$.

(2) Let $(x_n)$ and $(y_n)$ be two such sequences. The sequence $x_0,y_0,x_1,y_1,\ldots$ is another one, and by hypothesis the values of $f$ along it have a limit. It is also the limit of the subsequences $(f(x_n))$ and $(f(y_n))$, and each of them has only one limit ({prf:ref}`prop-limits-and-order` (2) and (3)). So the limit is the same for all such sequences, and the claim follows from (1).

(3) This is proved like (1), with the basic neighbourhoods of $b$ and without the condition $x\neq a$.
:::

:::{prf:proposition} Rules for limits of functions
:label: prop-rules-for-function-limits

Let $f$, $g$, and $h$ be real functions on a set $D$ of real numbers, and let $a\in[-\infty,\infty]$ be an accumulation point of $D$.

1. Let $f(x)\to\ell$ and $g(x)\to m$ as $x\to a$, with real numbers $\ell$ and $m$. Then $f(x)+g(x)\to\ell+m$ and $f(x)g(x)\to\ell m$, and if $m\neq0$, then $\frac{f(x)}{g(x)}\to\frac\ell m$, where the quotient is a function on the set of the points $x\in D$ with $g(x)\neq0$. Moreover $|f(x)|\to|\ell|$.
1. If $f(x)\to\ell$ and $g(x)\to m$ with $\ell,m\in[-\infty,\infty]$, and $f(x)\leq g(x)$ for all $x\in D$, then $\ell\leq m$. If $f(x)\leq g(x)\leq h(x)$ for all $x\in D$ and $f$ and $h$ have the same limit $\ell$ at $a$, then $g(x)\to\ell$.
1. If $f(x)\to\ell$ and $c<\ell$ is a real number, there is a basic neighbourhood $U$ of $a$ such that $f(x)>c$ for all $x\in D\cap U$ with $x\neq a$. If $c>\ell$ is a real number, there is $U$ such that $f(x)<c$ for these $x$.
1. Let $a$ be real and an accumulation point of $D\cap(-\infty,a)$ and of $D\cap(a,\infty)$. Then $f$ has the limit $\ell\in[-\infty,\infty]$ at $a$ if and only if it has the limit $\ell$ at $a$ from the left and from the right.
1. (Change of variable) Let $F$ be a real function on a set $E$ that contains $f(D)$. Let $f(x)\to b$ as $x\to a$, let $b\in[-\infty,\infty]$ be an accumulation point of $E$, and let $F(y)\to\ell$ as $y\to b$. If $f(x)\neq b$ for all $x\in D$ with $x\neq a$, or if $b\in E$ and $F$ is continuous at $b$, then $F(f(x))\to\ell$ as $x\to a$.

:::

:::{prf:proof}
(1), (2), and (3) We use {prf:ref}`prop-function-limits-by-sequences` (1). Let $(x_n)$ be a sequence of points of $D$ different from $a$ with $x_n\to a$. The claims in (1) follow from {prf:ref}`thm-algebra-of-limits` for the sequences $(f(x_n))$ and $(g(x_n))$. If $m\neq0$, then by (3) we have $g(x)\neq0$ for all $x\neq a$ of $D$ in a basic neighbourhood of $a$, so $a$ is an accumulation point of the set of the points with $g(x)\neq0$. The claims in (2) follow from {prf:ref}`prop-limits-and-order` (5) and (6). Item (3) follows from the definition: the set of the real numbers greater than $c$ contains all real numbers of some basic neighbourhood of $\ell$.

(4) If $f$ has the limit $\ell$ at $a$, then so have its restrictions. Conversely, let $V$ be a basic neighbourhood of $\ell$. There are $\delta_1,\delta_2>0$ such that $f(x)\in V$ for all $x\in D$ with $a-\delta_1<x<a$ and for all $x\in D$ with $a<x<a+\delta_2$. So $f(x)\in V$ for all $x\in D$ with $0<|x-a|<\min(\delta_1,\delta_2)$.

(5) Let $V$ be a basic neighbourhood of $\ell$. There is a basic neighbourhood $W$ of $b$ such that $F(y)\in V$ for all $y\in E\cap W$ with $y\neq b$. If $b\in E$ and $F$ is continuous at $b$, then $\ell=F(b)$, and this holds also for $y=b$. There is a basic neighbourhood $U$ of $a$ such that $f(x)\in W$ for all $x\in D\cap U$ with $x\neq a$. In both cases $F(f(x))\in V$ for these $x$.
:::

By {prf:ref}`prop-function-limits-by-sequences` the rules for infinite limits of sequences ({prf:ref}`prop-rules-infinite-limits`) hold for functions too. The condition in (5) is needed. If $f(x)=0$ for all $x$, and $F(y)=0$ for $y\neq0$ and $F(0)=1$, then $F(y)\to0$ as $y\to0$, but $F(f(x))=1$ for all $x$.

:::{prf:theorem} Rules for continuous functions
:label: thm-continuous-functions-rules

Let $f$ and $g$ be real functions on a set $D$ of real numbers that are continuous at a point $a\in D$.

1. The functions $f+g$, $fg$, $|f|$, $\max(f,g)$, and $\min(f,g)$ are continuous at $a$. If $g(a)\neq0$, then $\frac fg$ is defined at all points of $D$ near $a$ and is continuous at $a$.
1. If $F$ is a real function on a set $E$ that contains $f(D)$, and $F$ is continuous at $f(a)$, then $F\circ f$ is continuous at $a$.
1. Polynomials are continuous on $\mathbb{R}$, and a quotient $\frac PQ$ of polynomials is continuous at every point where $Q$ is not zero.

:::

:::{prf:proof}
(1) Let $(x_n)$ be a sequence in $D$ with $x_n\to a$. By {prf:ref}`prop-function-limits-by-sequences` (3) we have $f(x_n)\to f(a)$ and $g(x_n)\to g(a)$. So the claims on $f+g$, $fg$, $|f|$, and $\frac fg$ follow from {prf:ref}`thm-algebra-of-limits`. If $g(a)\neq0$, there is $\delta>0$ with $|g(x)-g(a)|<|g(a)|$ for all $x\in D$ with $|x-a|<\delta$, and $g(x)\neq0$ for these $x$. Finally $\max(f,g)=\frac12(f+g+|f-g|)$ and $\min(f,g)=\frac12(f+g-|f-g|)$.

(2) If $x_n\to a$, then $f(x_n)\to f(a)$, and so $F(f(x_n))\to F(f(a))$.

(3) Constant functions and the function $x\mapsto x$ are continuous. So polynomials are continuous by (1), and then also their quotients.
:::

Every differentiable function is continuous ({prf:ref}`prop-differentiable-continuous`). So the exponential function, the logarithm, the powers, the sine, and the cosine are continuous ({prf:ref}`prop-exponential-logarithm-powers`), and with the theorem this covers most of the functions that are given by formulas.

:::{prf:definition} Kinds of discontinuities
:label: def-kinds-of-discontinuities

Let $f$ be a real function on an interval $I$, and let $a$ be a point of $I$ that is not an end point, at which $f$ is not continuous.

1. The discontinuity at $a$ is *removable* if $f$ has a real limit at $a$. This limit is then different from $f(a)$.
1. It is a *jump* if the limits of $f$ at $a$ from the left and from the right exist, are real, and are different.
1. In both cases it is *of the first kind*. Otherwise it is *of the second kind*.

:::

By {prf:ref}`prop-rules-for-function-limits` (4), $f$ is continuous at $a$ if and only if both one-sided limits at $a$ exist and are equal to $f(a)$. If the discontinuity is removable, $f$ becomes continuous at $a$ when $f(a)$ is replaced by the limit. The function $\lfloor x\rfloor$ has a jump at every integer. The function with the value $\sin\frac1x$ for $x\neq0$ and any value at $0$ has a discontinuity of the second kind at $0$ ({prf:ref}`ex-limits-of-functions`).

:::{prf:theorem} Intermediate value theorem by bisection
:label: thm-intermediate-value-bisection

Let $a<b$ be real numbers, and let $f\colon[a,b]\to\mathbb{R}$ be a continuous function.

1. Suppose that one of the numbers $f(a)$ and $f(b)$ is positive and the other one is negative. Let $a_0=a$ and $b_0=b$. If $a_n$ and $b_n$ are defined, let $c_n=\frac12(a_n+b_n)$. If $f(c_n)=0$, the construction ends. Otherwise let $[a_{n+1},b_{n+1}]$ be that one of the intervals $[a_n,c_n]$ and $[c_n,b_n]$ at whose end points $f$ has values of different signs. If the construction ends, $c_n$ is a zero of $f$. If it does not end, then $a_n$, $b_n$, and $c_n$ converge to a zero $x\in(a,b)$ of $f$, and $|c_n-x|\leq\frac{b-a}{2^{n+1}}$ for all $n$.
1. The function $f$ takes every value between $f(a)$ and $f(b)$.

:::

:::{prf:proof}
(1) Suppose that the construction does not end. The intervals $[a_n,b_n]$ are nested and have the lengths $\frac{b-a}{2^n}$, which tend to $0$. By {prf:ref}`thm-nested-intervals` they have a single common point $x$, and $a_n\to x$ and $b_n\to x$. By the construction $f(a_n)$ has the sign of $f(a)$ for all $n$, and $f(b_n)$ has the sign of $f(b)$. Since $f$ is continuous, $f(a_n)\to f(x)$ and $f(b_n)\to f(x)$. By {prf:ref}`prop-limits-and-order` (5), applied to both sequences, $f(x)\leq0$ and $f(x)\geq0$. So $f(x)=0$, and $x$ is different from $a$ and $b$. Both $x$ and the midpoint $c_n$ belong to $[a_n,b_n]$, so their distance is at most half the length of this interval.

(2) Let $y$ be a number between $f(a)$ and $f(b)$. If it is one of them, there is nothing to prove. Otherwise $f-y$ is continuous by {prf:ref}`thm-continuous-functions-rules`, and it has values of different signs at $a$ and $b$. By (1) it has a zero.
:::

The theorem for functions on connected spaces is {prf:ref}`thm-intermediate-value-order`.

:::{prf:example} Zeros and fixed points
:label: ex-zeros-by-bisection

1. The polynomial $f(x)=x^3+x-1$ has the values $f(0)=-1$ and $f(1)=1$, so it has a zero in $(0,1)$, and only one in $\mathbb{R}$ because it is strictly increasing. The bisection gives $f(0.5)=-0.375$, $f(0.75)=0.171875$, $f(0.625)\approx-0.131$, and $f(0.6875)\approx0.012$. So the zero lies between $0.625$ and $0.6875$. Since $2^{20}>10^6$, the midpoint $c_{19}$ differs from the zero by less than $10^{-6}$.
1. Every polynomial $P$ of odd degree $n$ with real coefficients has a real zero. Let $c$ be its leading coefficient. Then $\frac{P(x)}{cx^n}\to1$ as $x\to\infty$ and as $x\to-\infty$. So for large $r>0$ the numbers $P(r)$ and $P(-r)$ have the signs of $cr^n$ and $-cr^n$, which are different.
1. Every continuous function $f\colon[a,b]\to[a,b]$ has a fixed point, that is, a point $x$ with $f(x)=x$. Indeed $f(x)-x$ is at least $0$ for $x=a$ and at most $0$ for $x=b$.
1. Continuity is needed. The function with the value $-1$ for $x<0$ and $1$ for $x\geq0$ has values of both signs and no zero.

:::

:::{prf:theorem} Extreme value theorem
:label: thm-extreme-value-interval

1. Let $a\leq b$ be real numbers. A continuous function $f\colon[a,b]\to\mathbb{R}$ is bounded, and it has a largest and a smallest value.
1. Let $f\colon\mathbb{R}\to\mathbb{R}$ be a continuous function with $f(x)\to\infty$ as $x\to\infty$ and as $x\to-\infty$. Then $f$ has a smallest value.

:::

:::{prf:proof}
(1) Let $s\in(-\infty,\infty]$ be the supremum of the values of $f$. There are points $x_n\in[a,b]$ with $f(x_n)\to s$: choose $f(x_n)>s-\frac1{n+1}$ if $s$ is real, and $f(x_n)>n$ if $s=\infty$. By {prf:ref}`thm-bolzano-weierstrass-sequences` (2) a subsequence $(x_{n_k})$ converges to some real number $x$, and $a\leq x\leq b$ by {prf:ref}`prop-limits-and-order` (5). Since $f$ is continuous, $f(x_{n_k})\to f(x)$. A subsequence of $(f(x_n))$ has the limit $s$, so $s=f(x)$ because limits are unique. Hence $s$ is real, and it is the largest value of $f$. For the smallest value we apply this to $-f$.

(2) There is $r>0$ with $f(x)>f(0)$ for all $x$ with $|x|>r$. By (1) the function $f$ has a smallest value $f(x)$ on $[-r,r]$. It is at most $f(0)$, so it is the smallest value of $f$ on $\mathbb{R}$.
:::

The function $\frac1x$ on $(0,1]$ is not bounded, and the function $x$ on $[0,1)$ is bounded and has no largest value. So in (1) the interval has to be closed and bounded. The form for compact spaces is {prf:ref}`thm-extreme-values`.

:::{prf:corollary} Images of intervals
:label: cor-images-of-intervals

Let $f$ be a continuous real function on an interval $I$. Then $f(I)$ is an interval. If $I$ is a closed bounded interval and $I\neq\varnothing$, then $f(I)=[m,M]$, where $m$ is the smallest and $M$ the largest value of $f$.
:::

:::{prf:proof}
Let $f(x)<y<f(x')$ with $x,x'\in I$. By {prf:ref}`thm-intermediate-value-bisection` there is a point between $x$ and $x'$ at which $f$ has the value $y$, and it belongs to $I$. So $f(I)$ is an interval. If $I$ is closed and bounded, $m$ and $M$ exist by {prf:ref}`thm-extreme-value-interval`.
:::

For other intervals the image can be of a different kind. The function $x^2$ maps $(-1,1)$ onto $[0,1)$, and $\frac1x$ maps $(0,1]$ onto $[1,\infty)$.

A real function $f$ on a set $D$ of real numbers is *uniformly continuous* if for every $\varepsilon>0$ there is $\delta>0$ such that $|f(x)-f(y)|<\varepsilon$ for all $x,y\in D$ with $|x-y|<\delta$. So $\delta$ depends on $\varepsilon$ only, and not on the point. A uniformly continuous function is continuous.

:::{prf:theorem} Heine–Cantor theorem on intervals
:label: thm-uniform-continuity-interval

1. A real function $f$ on a set $D$ of real numbers is uniformly continuous if and only if $f(x_n)-f(y_n)\to0$ for all sequences $(x_n)$ and $(y_n)$ in $D$ with $x_n-y_n\to0$.
1. A continuous function $f\colon[a,b]\to\mathbb{R}$ on a closed bounded interval is uniformly continuous.
1. Let $a<b$ be real numbers. A continuous function $f\colon(a,b)\to\mathbb{R}$ is uniformly continuous if and only if it has real limits at $a$ and at $b$.

:::

:::{prf:proof}
(1) Let $f$ be uniformly continuous and $x_n-y_n\to0$. For $\varepsilon>0$ let $\delta$ be as in the definition. For all large $n$ we have $|x_n-y_n|<\delta$, and then $|f(x_n)-f(y_n)|<\varepsilon$. Conversely, suppose that $f$ is not uniformly continuous. Then there are $\varepsilon>0$ and, for every $n$, points $x_n,y_n\in D$ with $|x_n-y_n|<\frac1{n+1}$ and $|f(x_n)-f(y_n)|\geq\varepsilon$. So $x_n-y_n\to0$, but $f(x_n)-f(y_n)$ does not tend to $0$.

(2) Suppose that $f$ is not uniformly continuous, and let $\varepsilon$, $x_n$, and $y_n$ be as in the proof of (1). By {prf:ref}`thm-bolzano-weierstrass-sequences` (2) a subsequence $(x_{n_k})$ converges to a number $x$, and $x\in[a,b]$. Since $x_{n_k}-y_{n_k}\to0$, also $y_{n_k}\to x$. So $f(x_{n_k})$ and $f(y_{n_k})$ both tend to $f(x)$, and their difference tends to $0$. This contradicts $|f(x_n)-f(y_n)|\geq\varepsilon$ for all $n$.

(3) If $f$ has real limits at $a$ and $b$, we take them as values at $a$ and $b$ and obtain a continuous function on $[a,b]$. It is uniformly continuous by (2), and so is $f$. Conversely, let $f$ be uniformly continuous, and let $(x_n)$ be a sequence in $(a,b)$ with $x_n\to a$. For $\varepsilon>0$ let $\delta$ be as in the definition. Since $(x_n)$ converges, $|x_m-x_n|<\delta$ for all large $m$ and $n$, and then $|f(x_m)-f(x_n)|<\varepsilon$. So $(f(x_n))$ converges to a real number by {prf:ref}`thm-cauchy-criterion-sequences`. By {prf:ref}`prop-function-limits-by-sequences` (2) and (1) the function $f$ has a real limit at $a$. The proof for $b$ is the same.
:::

The theorem for maps from compact spaces is {prf:ref}`thm-heine-cantor`.

:::{prf:example} Uniform continuity of some functions
:label: ex-uniform-continuity-on-line

1. The function $x^2$ is not uniformly continuous on $\mathbb{R}$. For $x_n=n+\frac1n$ and $y_n=n$ with $n\geq1$ we have $x_n-y_n\to0$, but $x_n^2-y_n^2=2+\frac1{n^2}\geq2$. On $[-r,r]$ it is uniformly continuous, with $\delta=\frac\varepsilon{2r}$, because $|x^2-y^2|\leq2r|x-y|$.
1. The function $\sin\frac1x$ on $(0,1)$ is bounded and continuous, but not uniformly continuous, because it has no limit at $0$ ({prf:ref}`ex-limits-of-functions`).
1. The function $\sqrt x$ is uniformly continuous on $[0,\infty)$, with $\delta=\varepsilon^2$. For $0\leq y\leq x$ we have $(\sqrt x-\sqrt y)^2\leq(\sqrt x-\sqrt y)(\sqrt x+\sqrt y)=x-y$, and so $|\sqrt x-\sqrt y|\leq\sqrt{|x-y|}$.

:::

:::{prf:theorem} Monotone functions on intervals
:label: thm-monotone-functions-interval

Let $f$ be an increasing function on an interval $I$.

1. If $a\in I$ is not the left end point of $I$, then $\lim_{x\to a^-}f(x)=\sup\{f(x):x\in I,\ x<a\}\leq f(a)$. If $a\in I$ is not the right end point, then $\lim_{x\to a^+}f(x)=\inf\{f(x):x\in I,\ x>a\}\geq f(a)$. If $a<b$ are points of $I$, then $\lim_{x\to a^+}f(x)\leq\lim_{x\to b^-}f(x)$.
1. Every discontinuity of $f$ that is not an end point of $I$ is a jump, and $f$ has at most countably many discontinuities.
1. The function $f$ is continuous if and only if $f(I)$ is an interval.

Decreasing functions have the same properties, with the supremum and the infimum and the inequalities in (1) interchanged.
:::

:::{prf:proof}
(1) The set of the numbers $f(x)$ with $x\in I$ and $x<a$ is not empty and has the upper bound $f(a)$. Let $s$ be its supremum, and let $\varepsilon>0$. There is $x_0\in I$ with $x_0<a$ and $f(x_0)>s-\varepsilon$. For $x_0<x<a$ we have $s-\varepsilon<f(x_0)\leq f(x)\leq s$. So $s$ is the limit from the left. The second claim is proved in the same way. If $a<b$, let $a<x<b$. The limit from the right at $a$ is at most $f(x)$, and $f(x)$ is at most the limit from the left at $b$.

(2) Let $a$ be a point of $I$ that is not an end point, and suppose that $f$ is not continuous at $a$. By (1) the one-sided limits $s_a$ and $t_a$ at $a$ exist, are real, and satisfy $s_a\leq f(a)\leq t_a$. They are not both equal to $f(a)$, so $s_a<t_a$, and the discontinuity is a jump. We choose a rational number $r_a$ with $s_a<r_a<t_a$ ({prf:ref}`prop-rationals-irrationals-dense`). If $a<b$ are two such points, then $r_a<t_a\leq s_b<r_b$ by (1). So $a\mapsto r_a$ is an injective map from the set of these discontinuities to the countable set $\mathbb{Q}$. There are at most two more discontinuities, at the end points of $I$.

(3) If $f$ is continuous, $f(I)$ is an interval by {prf:ref}`cor-images-of-intervals`. Let $f$ be discontinuous at $a\in I$. Then $a$ is not the left end point and $s=\lim_{x\to a^-}f(x)<f(a)$, or $a$ is not the right end point and $\lim_{x\to a^+}f(x)>f(a)$. In the first case $f(x)\leq s$ for $x<a$ and $f(x)\geq f(a)$ for $x\geq a$. So no number between $s$ and $f(a)$ is a value of $f$, although $f$ has values on both sides, and $f(I)$ is not an interval. The second case is the same.

If $f$ is decreasing, these results hold for $-f$.
:::

General forms for linearly ordered spaces are {prf:ref}`thm-monotone-one-sided-limits` and {prf:ref}`thm-monotone-discontinuities` and {prf:ref}`prop-monotone-dense-image`.

:::{prf:theorem} Continuity of inverse functions
:label: thm-continuous-inverse-interval

Let $f$ be a real function on an interval $I$.

1. If $f$ is continuous and injective, then it is strictly increasing or strictly decreasing.
1. If $f$ is strictly increasing or strictly decreasing, then it is injective, and its inverse function $f^{-1}\colon f(I)\to I$ is continuous.
1. If $f$ is continuous and injective, then $J=f(I)$ is an interval, and $f^{-1}\colon J\to I$ is continuous and, like $f$, strictly increasing or strictly decreasing.

:::

:::{prf:proof}
(1) We may assume that $I$ has at least two points. Let $u<v$ be two of them. If $f(u)>f(v)$, we replace $f$ by $-f$, so let $f(u)<f(v)$. Let $x<y$ be any points of $I$. For $t\in[0,1]$ let
$$
h(t)=f\bigl((1-t)v+ty\bigr)-f\bigl((1-t)u+tx\bigr).
$$
The function $h$ is continuous by {prf:ref}`thm-continuous-functions-rules`. Since $(1-t)u+tx<(1-t)v+ty$ and $f$ is injective, $h$ has no zero. So $h(0)=f(v)-f(u)>0$ implies that $h(1)=f(y)-f(x)>0$ by {prf:ref}`thm-intermediate-value-bisection`. Hence $f$ is strictly increasing.

(2) It is clear that $f$ is injective. Let $f$ be strictly increasing, and let $b=f(a)$ with $a\in I$. Let $\varepsilon>0$. If $a$ is not the right end point of $I$, there is $a'\in I$ with $a<a'<a+\varepsilon$. For all $y\in f(I)$ with $y<f(a')$ we have $f^{-1}(y)<a'<a+\varepsilon$. If $a$ is the right end point, then $f^{-1}(y)\leq a$ for all $y\in f(I)$. In the same way, if $a$ is not the left end point, there is $a''\in I$ with $a-\varepsilon<a''<a$, and $f^{-1}(y)>a''>a-\varepsilon$ for all $y\in f(I)$ with $y>f(a'')$. Since $f(a'')<b<f(a')$, there is $\delta>0$ such that $|f^{-1}(y)-a|<\varepsilon$ for all $y\in f(I)$ with $|y-b|<\delta$. If $f$ is strictly decreasing, we apply this to $-f$, and $f^{-1}(y)=(-f)^{-1}(-y)$.

(3) This follows from (1), (2), and {prf:ref}`cor-images-of-intervals`. The inverse of a strictly increasing function is strictly increasing, and the inverse of a strictly decreasing one is strictly decreasing.
:::

In (2) the function $f$ need not be continuous, but the domain has to be an interval. The function on $[0,1)\cup[2,3]$ with $f(x)=x$ for $x<1$ and $f(x)=x-1$ for $x\geq2$ is continuous and strictly increasing, and it maps this set onto $[0,2]$, but its inverse is not continuous at $1$. The derivative of an inverse function is computed in {prf:ref}`thm-derivative-inverse-function`.

:::{prf:example} Roots
:label: ex-continuity-of-roots

Let $n\geq1$ be an integer. The function $x\mapsto x^n$ is continuous and strictly increasing on $[0,\infty)$, it has the value $0$ at $0$, and it is not bounded because $x^n\geq x$ for $x\geq1$. So its image is $[0,\infty)$ by {prf:ref}`cor-images-of-intervals`. Hence every $y\geq0$ has exactly one $n$-th root $\sqrt[n]y\geq0$, and $y\mapsto\sqrt[n]y$ is continuous and strictly increasing on $[0,\infty)$ by {prf:ref}`thm-continuous-inverse-interval`. If $n$ is odd, the same argument on $\mathbb{R}$ gives a continuous and strictly increasing $n$-th root on $\mathbb{R}$.

For $0\leq y\leq x$ the binomial theorem gives $x=y+(x-y)\leq\bigl(\sqrt[n]y+\sqrt[n]{x-y}\bigr)^n$, so $|\sqrt[n]x-\sqrt[n]y|\leq\sqrt[n]{|x-y|}$. This shows again that the root is continuous, and even that it is uniformly continuous, with $\delta=\varepsilon^n$.
:::

:::{prf:example} Dirichlet's function
:label: ex-dirichlet-function

Let $f(x)=1$ if $x$ is rational and $f(x)=0$ if $x$ is irrational. Every interval with more than one point contains rational and irrational numbers ({prf:ref}`prop-rationals-irrationals-dense`). So for every $a\in\mathbb{R}$ and every $\delta>0$ there is $x$ with $|x-a|<\delta$ and $|f(x)-f(a)|=1$, and $f$ is not continuous at any point. At every point $f$ has no limit from the left and none from the right, so all its discontinuities are of the second kind.

The function $g(x)=xf(x)$ is continuous at $0$, because $|g(x)|\leq|x|$. It is not continuous at any other point. Otherwise $f(x)=\frac{g(x)}x$ would be continuous there.
:::

Thomae's function ({prf:ref}`ex-thomae-function`) is continuous at all irrational points and at no rational point.

% history

Bolzano's paper of 1817 objects to proofs of the intermediate value theorem that use geometry,
time, or motion. It calls a function continuous for the values $x$ within certain limits if for
every such $x$ the difference $f(x+\omega)-f(x)$ can be made smaller than any given quantity by
taking $\omega$ small enough (pp. 6–12 of {cite}`Bolzano1817`). Let a property hold for all $x$
below some number, but not for all $x$. Bolzano shows that there is a greatest number $U$ such
that the property holds for all $x<U$. This rests on his criterion for the convergence of a
sequence, and his proof of the criterion does not show that the limit exists
([](#sec-sequences-of-real-numbers)). He deduces that two continuous functions $f$ and $\varphi$
with $f(\alpha)<\varphi(\alpha)$ and $f(\beta)>\varphi(\beta)$ have the same value at a point
between $\alpha$ and $\beta$ (§7, pp. 35–38, and §§12 and 15, pp. 41–55 of {cite}`Bolzano1817`).

Cauchy's textbook of 1821 calls a function continuous between two limits if, between these limits,
an infinitely small increment of the variable always produces an infinitely small increment of the
function, and it speaks also of continuity in the neighbourhood of a value (Chapter II, §2, pp.
34–35 of {cite}`Cauchy1821`). The intermediate value theorem is deduced there from the picture of
a curve that meets a line (Chapter II, §2, Theorem 4, pp. 43–44 of {cite}`Cauchy1821`). A note at
the end of the book, on the numerical solution of equations, proves it by repeated division of the
interval into $m$ equal parts, and observes that half the length of the interval bounds the error
of its midpoint (Note III, Theorem 1, pp. 460–463 of {cite}`Cauchy1821`). The bisection of this
page is the case $m=2$.

Heine's paper of 1872 on the elements of the theory of functions starts with a construction of the
real numbers and then treats continuous functions. A function is continuous at a single value by
the condition with two small quantities that is now usual, and Heine shows that this means that it
maps sequences with the limit $X$ to sequences with the limit $f(X)$. He credits Cantor with this
idea (B, §2 of {cite}`Heine1872`). He distinguishes continuity at the single points from uniform
continuity. He proves, with sequences that he constructs step by step, that a continuous function
on a closed interval with values of both signs has a zero, that it attains its largest and its
smallest value, and that it is uniformly continuous (B, §3 of {cite}`Heine1872`). The last result
is now called the Heine–Cantor theorem.

Rudin (Chapter 4 of {cite}`Rudin1976`), Abbott (Chapter 4 of {cite}`Abbott2015`), and Apostol
(Chapter 4 of {cite}`Apostol1974`) prove these theorems with compact and connected sets, so that
they hold in metric spaces too. The direct proofs of this page with convergent subsequences are
close to those of Abbott for the uniform continuity. The theorem on monotone functions follows
Rudin (Theorems 4.29 and 4.30 of {cite}`Rudin1976`), and the statement that an injective
continuous function on an interval is strictly monotone is in Bourbaki (Chapter IV, §2, no. 6,
Theorem 5 of {cite}`Bourbaki1989`).

% formalisation-note

Most statements of this page are formalised in Mathlib, for maps between topological, ordered, or uniform spaces. The intermediate value theorem is in the file `IntermediateValue.lean` (Yury Kudryashov, Alistair Tucker, and Wen Yang), the extreme value theorem in `Compact.lean` (Patrick Massot and Yury Kudryashov), and the facts on monotone functions in `Monotone.lean` (Johannes Hölzl, Mario Carneiro, and Yury Kudryashov) and `MonotoneContinuity.lean` (Yury Kudryashov and Heather Macbeth), all in the folder `Topology/Order`. The Heine–Cantor theorem is in `HeineCantor.lean` of `Topology/UniformSpace` (Patrick Massot and Yury Kudryashov). The bisection with its error bound is formalised in Tau Ceti, in `Bisection.lean` of `Analysis/NonlinearEquations`. That a uniformly continuous function has a limit at every point of the closure of its domain is also there, in `Complete.lean` of `Topology/UniformSpace`.
