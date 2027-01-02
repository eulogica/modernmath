(sec-convex-functions-line)=
# Convex functions of a real variable

A function on an interval is convex if each chord of its graph lies on or above the graph. A convex function is continuous in the interior
of the interval and has one-sided derivatives there, and its graph lies on or above its tangents. Convexity is also a source of
inequalities: the value of a convex function at a weighted mean is at most the weighted mean of its values. For example, the convexity
of the exponential function shows that the geometric mean of positive numbers is at most their arithmetic mean, and this leads to
Young's inequality, Hölder's inequality, and Minkowski's inequality.

This page contains the following statements.

* {prf:ref}`prop-convex-slopes`: convexity in terms of the slopes of the chords.
* {prf:ref}`thm-convex-one-sided-derivatives`: one-sided derivatives, continuity, and differentiability outside a countable set.
* {prf:ref}`prop-support-lines`: lines below the graph, and minima.
* {prf:ref}`thm-convex-derivative`: convexity in terms of the first and the second derivative.
* {prf:ref}`prop-convex-elementary-functions`: the exponential function, the logarithm, and powers.
* {prf:ref}`prop-bernoulli-inequality`: Bernoulli's inequality for real exponents.
* {prf:ref}`prop-products-of-convex-functions`: products of nonnegative convex functions.
* {prf:ref}`prop-gluing-convex-functions`: functions that are convex on two adjacent intervals.
* {prf:ref}`thm-jensen`: Jensen's inequality for finite weighted means.
* {prf:ref}`thm-weighted-am-gm`: the inequality between the arithmetic and the geometric mean.
* {prf:ref}`prop-young-inequality`, {prf:ref}`thm-hoelder-sums`, and {prf:ref}`thm-minkowski-sums`: Young's inequality,
  Hölder's inequality, and Minkowski's inequality for finite sums, with the cases of equality.
* {prf:ref}`thm-power-means`: means with real exponents.
* {prf:ref}`ex-convex-functions`: examples and counterexamples.

Throughout, $I$ is an interval of $\mathbb{R}$ with more than one point, and $J$ is its interior. The functions on this page have finite real values. Convex and
strictly convex functions are those of {prf:ref}`def-convex-functional`. A function $f$ is *concave* if $-f$ is convex, and *strictly concave* if $-f$ is strictly convex. For a
function $f\colon I\to\mathbb{R}$ and points $x\ne y$ of $I$, the *slope* of the chord between $x$ and $y$ is

$$
s_f(x,y)=\frac{f(y)-f(x)}{y-x}=s_f(y,x).
$$

Hölder's inequality and Minkowski's inequality for integrals are part of {prf:ref}`thm-lp-spaces`. For finite sums they are proved here, and the cases
of equality are determined.

:::{prf:proposition} Slopes of convex functions
:label: prop-convex-slopes

For a function $f\colon I\to\mathbb{R}$ the following are equivalent.

1. The function $f$ is convex.
1. For all $x<y<z$ in $I$ we have $s_f(x,y)\le s_f(y,z)$.
1. For all $x<y<z$ in $I$ we have $s_f(x,y)\le s_f(x,z)\le s_f(y,z)$.
1. For every $x\in I$ the function $y\mapsto s_f(x,y)$ on $I\setminus\{x\}$ is increasing.

The same equivalences hold with “strictly convex” in (1), strict inequalities in (2) and (3), and “strictly increasing” in (4).
:::

:::{prf:proof}
Let $x<y<z$ in $I$ and $t=\frac{y-x}{z-x}$. Then $0<t<1$ and $y=(1-t)x+tz$, and

$$
s_f(x,z)=t\,s_f(x,y)+(1-t)\,s_f(y,z).
$$

So $s_f(x,z)$ is a weighted mean of the two other slopes with positive weights, and the inequalities $s_f(x,y)\le s_f(y,z)$, $s_f(x,y)\le s_f(x,z)$, and
$s_f(x,z)\le s_f(y,z)$ are equivalent. The second one means that $f(y)\le f(x)+t(f(z)-f(x))$, that is, $f((1-t)x+tz)\le(1-t)f(x)+tf(z)$. All
$x<z$ in $I$ and $t\in(0,1)$ occur in this way, and it suffices to consider $x<z$ in the definition of convexity, because one can exchange $x$ and $z$. So (1), (2), and (3) are
equivalent.

Let $x\in I$ and $y<y'$ in $I\setminus\{x\}$. The inequality $s_f(x,y)\le s_f(x,y')$ is one of the inequalities in (3) if $x<y$ or $y'<x$, and it
is the inequality in (2) for $y<x<y'$ in the remaining case. So (3) implies (4), and (4) implies (2). The proof for the strict versions is the same.
:::

:::{prf:theorem} One-sided derivatives of convex functions
:label: thm-convex-one-sided-derivatives

Let $f\colon I\to\mathbb{R}$ be convex.

1. At every $x\in J$ the one-sided derivatives exist, and $f'_-(x)\le f'_+(x)$. They are

   $$
   f'_-(x)=\sup_{y\in I,\,y<x}s_f(x,y),\qquad f'_+(x)=\inf_{y\in I,\,y>x}s_f(x,y).
   $$

1. If $x<y$ are points of $J$, then $f'_+(x)\le s_f(x,y)\le f'_-(y)$. So $f'_-$ and $f'_+$ are increasing on $J$. If $f$ is strictly convex, both
   inequalities are strict, and $f'_-$ and $f'_+$ are strictly increasing.
1. If $a<b$ are points of $J$, then $f$ is Lipschitz on $[a,b]$ with the constant $\max(|f'_+(a)|,|f'_-(b)|)$. So $f$ is continuous on $J$.
1. The set of the points of $J$ at which $f$ is not differentiable is countable.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-convex-slopes`(4) the function $y\mapsto s_f(x,y)$ is increasing on $I\setminus\{x\}$. For $y>x$ it is bounded below by its values at the
points to the left of $x$, which exist because $x\in J$. So as $y$ decreases to $x$ it tends to its infimum over $y>x$, which is therefore
$f'_+(x)$. In the same way its supremum over $y<x$ is $f'_-(x)$, and $f'_-(x)\le f'_+(x)$.

(2) The first claim follows from (1), because $s_f(x,y)=s_f(y,x)$. Hence $f'_+(x)\le f'_-(y)\le f'_+(y)$ and $f'_-(x)\le f'_+(x)\le f'_-(y)$. If $f$ is strictly convex, let $x<z<y$. Then
$f'_+(x)\le s_f(x,z)<s_f(x,y)$ and $s_f(x,y)<s_f(z,y)\le f'_-(y)$ by the strict version of {prf:ref}`prop-convex-slopes`(3).

(3) For $a\le x<y\le b$ we have $f'_+(a)\le f'_+(x)\le s_f(x,y)\le f'_-(y)\le f'_-(b)$ by (2). This is the first claim. Every point of $J$ is an interior point of such an interval
$[a,b]$, so $f$ is continuous there by {prf:ref}`prop-lipschitz-maps`(1).

(4) If $f$ is not differentiable at $x\in J$, then $f'_-(x)<f'_+(x)$, and there is a rational number $r(x)$ with $f'_-(x)<r(x)<f'_+(x)$. For two such points
$x<y$ we have $r(x)<f'_+(x)\le f'_-(y)<r(y)$ by (2). So $r$ is an injective map to $\mathbb{Q}$.
:::

:::{prf:proposition} Support lines and minima
:label: prop-support-lines

Let $f\colon I\to\mathbb{R}$ be a function.

1. Let $f$ be convex, $x\in J$, and $m\in\mathbb{R}$. Then $f(y)\ge f(x)+m(y-x)$ holds for all $y\in I$ if and only if $f'_-(x)\le m\le f'_+(x)$.
1. If for every $x\in J$ there is $m\in\mathbb{R}$ with $f(y)\ge f(x)+m(y-x)$ for all $y\in I$, then $f$ is convex.
1. Let $f$ be convex. If $f$ has a local minimum at $x\in I$, then $f(x)$ is the least value of $f$ on $I$. For $x\in J$ this is the case if and only if
   $f'_-(x)\le0\le f'_+(x)$.
:::

:::{prf:proof}
(1) The inequality holds for all $y>x$ if and only if $s_f(x,y)\ge m$ for all $y>x$, and it holds for all $y<x$ if and only if $s_f(x,y)\le m$ for all $y<x$. So the
claim follows from the formulas in {prf:ref}`thm-convex-one-sided-derivatives`(1).

(2) Let $y<z$ be points of $I$, $0<t<1$, and $x=(1-t)y+tz$. Then $x\in J$. Let $m$ be as in the hypothesis. Then

$$
(1-t)f(y)+tf(z)\ge f(x)+m\bigl((1-t)(y-x)+t(z-x)\bigr)=f(x).
$$

(3) Let $y\in I$. For small $t\in(0,1)$ we have $f(x)\le f((1-t)x+ty)\le(1-t)f(x)+tf(y)$, and so $f(x)\le f(y)$. The second claim is (1) with $m=0$.
:::

:::{prf:theorem} Convexity and derivatives
:label: thm-convex-derivative

Let $f\colon I\to\mathbb{R}$ be continuous, and differentiable at every point of $J$.

1. The function $f$ is convex if and only if $f'$ is increasing on $J$, and if and only if $f(y)\ge f(x)+f'(x)(y-x)$ for all $x\in J$ and
   $y\in I$.
1. The function $f$ is strictly convex if and only if $f'$ is strictly increasing on $J$.
1. Let $f$ be twice differentiable on $J$. Then $f$ is convex if and only if $f''(x)\ge0$ for all $x\in J$. If $f''(x)>0$ for all $x\in J$, then $f$ is
   strictly convex.
:::

:::{prf:proof}
Since $f$ is differentiable on $J$, we have $f'=f'_-=f'_+$ there. If $f$ is convex, or strictly convex, then $f'$ is increasing, or strictly increasing, by
{prf:ref}`thm-convex-one-sided-derivatives`(2). Conversely, let $x<y<z$ be points of $I$. By {prf:ref}`thm-mean-value`(1) there are $c\in(x,y)$ and $d\in(y,z)$ with
$s_f(x,y)=f'(c)$ and $s_f(y,z)=f'(d)$. If $f'$ is increasing, then $f'(c)\le f'(d)$, and $f$ is convex by {prf:ref}`prop-convex-slopes`. If $f'$ is strictly increasing, then
$f'(c)<f'(d)$, and $f$ is strictly convex. This proves (2) and the first claim of (1). The second claim of (1) follows from
{prf:ref}`prop-support-lines`(1) and (2).

(3) The function $f'$ is continuous on $J$ by {prf:ref}`prop-differentiable-continuous`(2). So {prf:ref}`thm-derivative-monotone`, applied to $f'$ on the interval $J$, shows that $f'$ is
increasing if and only if $f''\ge0$ on $J$, and that it is strictly increasing if $f''>0$ on $J$. The claims follow from (1) and (2).
:::

:::{prf:proposition} Exponential function, logarithm, and powers
:label: prop-convex-elementary-functions

1. The function $\exp$ is strictly convex on $\mathbb{R}$. We have $\exp(t)\ge1+t$ for all $t\in\mathbb{R}$, with equality only for $t=0$.
1. The function $\log$ is strictly concave on $(0,\infty)$.
1. The function $y\mapsto y^p$ is strictly convex on $[0,\infty)$ if $p>1$, strictly concave on $[0,\infty)$ if $0<p<1$, and strictly convex on $(0,\infty)$ if $p<0$.
:::

:::{prf:proof}
By {prf:ref}`prop-exponential-logarithm-powers` the second derivatives of the functions $\exp(t)$, $\log y$, and $y^p$ are $\exp(t)$, $-y^{-2}$, and $p(p-1)y^{p-2}$. The
function $y^p$ is continuous on $[0,\infty)$ if $p>0$. So the claims on convexity and concavity follow from {prf:ref}`thm-convex-derivative`(3). The inequality in (1) is
{prf:ref}`thm-convex-derivative`(1) with $x=0$. If $\exp(t)=1+t$ for some $t\ne0$, then $\exp(t/2)<\frac12(1+\exp(t))=1+\frac t2$ because $\exp$ is strictly convex. This contradicts the
inequality for $t/2$.
:::

:::{prf:proposition} Bernoulli's inequality for real exponents
:label: prop-bernoulli-inequality

Let $p$ and $u$ be real numbers with $u\ge-1$.

1. If $p>1$, then $(1+u)^p\ge1+pu$.
1. If $0<p<1$, then $(1+u)^p\le1+pu$.
1. If $p<0$ and $u>-1$, then $(1+u)^p\ge1+pu$.

In each case equality holds only for $u=0$.
:::

:::{prf:proof}
Let $f(y)=y^p$, on $[0,\infty)$ for $p>0$ and on $(0,\infty)$ for $p<0$. We have $f'(1)=p$. In (1) and (3) the function $f$ is strictly convex by {prf:ref}`prop-convex-elementary-functions`(3). So
{prf:ref}`thm-convex-derivative`(1) gives $f(y)\ge1+p(y-1)$ for all $y$, and this is the claim for $y=1+u$. Suppose that equality holds for some $y\ne1$, and let $z=\frac12(1+y)$. Then
$f(z)<\frac12(f(1)+f(y))=1+p(z-1)$. This contradicts the inequality for $z$. In (2) the function $-f$ is strictly convex, and the same argument applies to it.
:::

The product of two nonnegative convex functions need not be convex. For example, $t$ and $1-t$ are convex on $[0,1]$, and $t(1-t)$ is strictly concave. The product is convex if the two functions
increase and decrease together.

:::{prf:proposition} Products of convex functions
:label: prop-products-of-convex-functions

Let $S$ be a convex subset of a real vector space, and let $f,g\colon S\to[0,\infty)$.

1. If $f$ and $g$ are convex and $(f(x)-f(y))(g(x)-g(y))\ge0$ for all $x,y\in S$, then $fg$ is convex.
1. If $f$ and $g$ are concave and $(f(x)-f(y))(g(x)-g(y))\le0$ for all $x,y\in S$, then $fg$ is concave.
1. If $f$ is convex, then $f^n$ is convex for every integer $n\ge1$.
:::

:::{prf:proof}
Let $x,y\in S$, $0\le t\le1$, and $z=(1-t)x+ty$. We have

$$
\begin{aligned}
&\bigl((1-t)f(x)+tf(y)\bigr)\bigl((1-t)g(x)+tg(y)\bigr)\\
&\qquad=(1-t)f(x)g(x)+tf(y)g(y)-t(1-t)(f(x)-f(y))(g(x)-g(y)).
\end{aligned}
$$

In (1) the left-hand side is at least $f(z)g(z)$, because all values are nonnegative, and the right-hand side is at most $(1-t)f(x)g(x)+tf(y)g(y)$. In (2) both inequalities are reversed. For (3) we use (1) for the
functions $f^{n-1}$ and $f$ and induction on $n$. The condition in (1) holds, because $a\le b$ implies $a^{n-1}\le b^{n-1}$ for nonnegative numbers $a$ and $b$.
:::

A function that is convex on two adjacent intervals need not be convex on their union. For example, the function $-|x|$ is affine on $(-\infty,0]$ and on $[0,\infty)$, but it is not convex. Only the common endpoint has to be
examined.

:::{prf:proposition} Functions that are convex on two adjacent intervals
:label: prop-gluing-convex-functions

Let $e$ be a point of $J$, and let $f\colon I\to\mathbb{R}$ be a function that is convex on the interval of all $x\in I$ with $x\le e$ and on the interval of all $x\in I$ with $x\ge e$. Then $f$ is convex on $I$ if and only if

$$
f(e)\le(1-t)f(x)+tf(y)
$$

for all $x,y\in I$ and $0<t<1$ with $x<e<y$ and $e=(1-t)x+ty$. In particular $f$ is convex if $f(e)$ is the least value of $f$, for example if $f$ is decreasing on the first interval and increasing on the second one. For concave functions the same holds with the
opposite inequality and with the greatest value.
:::

:::{prf:proof}
If $f$ is convex, then the inequality is a case of the definition. Conversely, suppose that the inequality holds, let $x<y$ be points of $I$, and let $g$ be the affine function with $g(x)=f(x)$ and $g(y)=f(y)$. We have to show that $f\le g$ on $[x,y]$. If $y\le e$ or
$x\ge e$, this holds because $f$ is convex on the two intervals. Let $x<e<y$. Then $f(e)\le g(e)$ by assumption. The function $f-g$ is convex on $[x,e]$, and its values at $x$ and $e$ are at most $0$. So it is at most $0$ on $[x,e]$, and in the same way it is at most $0$ on
$[e,y]$. If $f(e)$ is the least value of $f$, then $f(e)=(1-t)f(e)+tf(e)\le(1-t)f(x)+tf(y)$. For concave functions consider $-f$.
:::

:::{prf:theorem} Jensen's inequality
:label: thm-jensen

Let $S$ be a convex subset of a real vector space and $f\colon S\to\mathbb{R}$ a convex function. Let $n\ge1$, let $x_1,\dots,x_n\in S$, and let $w_1,\dots,w_n\ge0$ with
$w_1+\dots+w_n=1$.

1. The point $\sum_iw_ix_i$ belongs to $S$, and

   $$
   f\Bigl(\sum_{i=1}^nw_ix_i\Bigr)\le\sum_{i=1}^nw_if(x_i).
   $$

1. If $f$ is strictly convex and all $w_i$ are positive, then equality holds if and only if $x_1=\dots=x_n$.

For concave and strictly concave functions $f$ the same holds with the opposite inequality.
:::

:::{prf:proof}
We may omit the indices with $w_i=0$ in (1), so let all $w_i$ be positive. We use induction on $n$. The case $n=1$ is clear. Let $n\ge2$ and
$w=1-w_n=\sum_{i<n}w_i$, so that $0<w<1$. By the inductive hypothesis $y=\sum_{i<n}\frac{w_i}wx_i$ belongs to $S$ and $f(y)\le\sum_{i<n}\frac{w_i}wf(x_i)$. So
$\sum_iw_ix_i=wy+w_nx_n$ belongs to $S$, and

$$
f(wy+w_nx_n)\le wf(y)+w_nf(x_n)\le\sum_{i=1}^nw_if(x_i).
$$

Suppose that $f$ is strictly convex and that equality holds. Then both inequalities are equalities. The first one gives $y=x_n$, and the second one gives $x_1=\dots=x_{n-1}$
by the inductive hypothesis, so that $y=x_1$. Hence all $x_i$ are equal. The converse is clear. For concave functions consider $-f$.
:::

:::{prf:theorem} Inequality of the arithmetic and the geometric mean
:label: thm-weighted-am-gm

Let $a_1,\dots,a_n\ge0$ and $w_1,\dots,w_n>0$ with $w_1+\dots+w_n=1$. Then

$$
a_1^{w_1}\cdots a_n^{w_n}\le w_1a_1+\dots+w_na_n,
$$

with equality if and only if $a_1=\dots=a_n$. In particular $(a_1\cdots a_n)^{1/n}\le\frac1n(a_1+\dots+a_n)$.
:::

:::{prf:proof}
If some $a_i$ is $0$, the left-hand side is $0$, and the right-hand side is $\geq0$, and it is $0$ only if all $a_i$ are $0$. Otherwise let $x_i=\log a_i$. The left-hand side is
$\exp(\sum_iw_ix_i)$ and the right-hand side is $\sum_iw_i\exp(x_i)$. Since $\exp$ is strictly convex ({prf:ref}`prop-convex-elementary-functions`(1)), the claim follows from
{prf:ref}`thm-jensen`.
:::

:::{prf:proposition} Young's inequality
:label: prop-young-inequality

Let $p,q>1$ be real numbers with $\frac1p+\frac1q=1$, and let $u,v\ge0$. Then

$$
uv\le\frac{u^p}p+\frac{v^q}q,
$$

with equality if and only if $u^p=v^q$.
:::

:::{prf:proof}
This is {prf:ref}`thm-weighted-am-gm` for the numbers $u^p$ and $v^q$ with the weights $\frac1p$ and $\frac1q$.
:::

:::{prf:theorem} Hölder's inequality for finite sums
:label: thm-hoelder-sums

Let $p,q>1$ be real numbers with $\frac1p+\frac1q=1$, and let $a_1,\dots,a_n,b_1,\dots,b_n$ be real or complex numbers. Then

$$
\sum_{i=1}^n|a_ib_i|\le\Bigl(\sum_{i=1}^n|a_i|^p\Bigr)^{1/p}\Bigl(\sum_{i=1}^n|b_i|^q\Bigr)^{1/q}.
$$

Equality holds if and only if there are $\lambda,\mu\ge0$, not both $0$, with $\lambda|a_i|^p=\mu|b_i|^q$ for all $i$. For $p=q=2$ this is the
Cauchy–Schwarz inequality (compare {prf:ref}`prop-cauchy-schwarz`).
:::

:::{prf:proof}
Let $A$ and $B$ be the two factors on the right-hand side. If $A=0$, all $a_i$ are $0$, both sides are $0$, and $\lambda=1$, $\mu=0$ satisfy the condition. The case $B=0$ is similar. Let
$A,B>0$. By {prf:ref}`prop-young-inequality` we have

$$
\frac{|a_i|}A\cdot\frac{|b_i|}B\le\frac1p\cdot\frac{|a_i|^p}{A^p}+\frac1q\cdot\frac{|b_i|^q}{B^q}\qquad\text{for all }i.
$$

The sum of the right-hand sides is $\frac1p+\frac1q=1$. This gives the inequality. Equality holds if and only if $|a_i|^p/A^p=|b_i|^q/B^q$ for all $i$. Then
$\lambda=A^{-p}$ and $\mu=B^{-q}$ satisfy the condition. Conversely, if $\lambda|a_i|^p=\mu|b_i|^q$ for all $i$, then $\lambda A^p=\mu B^q$ by summation, so $\lambda$ and $\mu$ are both
positive, and division gives $|a_i|^p/A^p=|b_i|^q/B^q$ for all $i$.
:::

:::{prf:theorem} Minkowski's inequality for finite sums
:label: thm-minkowski-sums

Let $p\ge1$ be a real number, and let $a_1,\dots,a_n,b_1,\dots,b_n$ be real or complex numbers. Then

$$
\Bigl(\sum_{i=1}^n|a_i+b_i|^p\Bigr)^{1/p}\le\Bigl(\sum_{i=1}^n|a_i|^p\Bigr)^{1/p}+\Bigl(\sum_{i=1}^n|b_i|^p\Bigr)^{1/p}.
$$

If $p>1$, equality holds if and only if there are $\lambda,\mu\ge0$, not both $0$, with $\lambda a_i=\mu b_i$ for all $i$.
:::

:::{prf:proof}
For $p=1$ the claim is the triangle inequality. Let $p>1$ and $q=\frac p{p-1}$, so that $\frac1p+\frac1q=1$. Let $c_i=|a_i+b_i|$, and let $A$, $B$, and $C$ be the $p$-th roots of the sums of the numbers
$|a_i|^p$, $|b_i|^p$, and $c_i^p$. If $C=0$, the inequality holds. Let $C>0$. Since $(p-1)q=p$, {prf:ref}`thm-hoelder-sums` gives

$$
C^p=\sum_ic_i\,c_i^{p-1}\le\sum_i|a_i|\,c_i^{p-1}+\sum_i|b_i|\,c_i^{p-1}\le(A+B)\,C^{p/q}.
$$

Division by $C^{p/q}=C^{p-1}$ gives $C\le A+B$.

Suppose that $C=A+B$. If $A=0$, then all $a_i$ are $0$, and $\lambda=1$, $\mu=0$ satisfy the condition; the case $B=0$ is similar. Let $A,B>0$. Then $C>0$, and all inequalities above are
equalities. In the case of equality in {prf:ref}`thm-hoelder-sums` we have $|a_i|^p/A^p=c_i^p/C^p$ and $|b_i|^p/B^p=c_i^p/C^p$ for all $i$, because these numbers are proportional and
their sums are $1$. If $c_i=0$, then $a_i=b_i=0$. If $c_i>0$, then $a_i$ and $b_i$ are not $0$, and equality in the first step gives $|a_i+b_i|=|a_i|+|b_i|$. So $a_i$ is a positive multiple of $b_i$,
and the factor is $|a_i|/|b_i|=A/B$. Hence $Ba_i=Ab_i$ for all $i$.

Conversely, let $\lambda a_i=\mu b_i$ for all $i$. If $\mu>0$, then $b_i=\rho a_i$ for all $i$ with $\rho=\lambda/\mu\ge0$, and both sides of the inequality are $(1+\rho)A$. The case $\lambda>0$ is
similar.
:::

:::{prf:theorem} Power means
:label: thm-power-means

Let $a_1,\dots,a_n>0$ and $w_1,\dots,w_n>0$ with $w_1+\dots+w_n=1$. For $r\in\mathbb{R}$ let

$$
M_r=\Bigl(\sum_{i=1}^nw_ia_i^r\Bigr)^{1/r}\quad\text{if }r\ne0,\qquad M_0=a_1^{w_1}\cdots a_n^{w_n}.
$$

1. If $r<s$, then $M_r\le M_s$, with equality if and only if $a_1=\dots=a_n$.
1. We have $M_r\to M_0$ as $r\to0$, $M_r\to\max_ia_i$ as $r\to\infty$, and $M_r\to\min_ia_i$ as $r\to-\infty$.
:::

:::{prf:proof}
(1) Let $0<r<s$. The function $y\mapsto y^{s/r}$ is strictly convex on $[0,\infty)$ by {prf:ref}`prop-convex-elementary-functions`(3), so {prf:ref}`thm-jensen` for the points $a_i^r$ gives

$$
M_r^s=\Bigl(\sum_iw_ia_i^r\Bigr)^{s/r}\le\sum_iw_ia_i^s=M_s^s,
$$

with equality if and only if the $a_i$ are equal. Let $r=0<s$. Then {prf:ref}`thm-weighted-am-gm` for the numbers $a_i^s$ gives $M_0^s\le M_s^s$, with the same case of equality. So the claim
holds for $0\le r<s$. Let $N_r$ be the means of the numbers $1/a_i$ with the same weights. Then $M_r=1/N_{-r}$ for all $r$. So for $r<s\le0$ the claim $M_r\le M_s$ is
$N_{-s}\le N_{-r}$, which has been shown. For $r<0<s$ we have $M_r\le M_0\le M_s$.

(2) Let $F(r)=\log\sum_iw_i\exp(r\log a_i)$. Then $F(0)=0$, and by the rules for derivatives $F'(0)=\sum_iw_i\log a_i=\log M_0$. So $\log M_r=\frac1rF(r)$ tends to $\log M_0$ as $r\to0$. Let
$a_j=\max_ia_i$ and $r>0$. Then $w_ja_j^r\le M_r^r\le a_j^r$, and so $w_j^{1/r}a_j\le M_r\le a_j$. Since $w_j^{1/r}=\exp(\frac1r\log w_j)$ tends to $1$ as $r\to\infty$, the second
claim follows. The third one follows from it by $M_r=1/N_{-r}$.
:::

:::{prf:example}
:label: ex-convex-functions

1. The function $f(t)=|t|$ on $\mathbb{R}$ is convex, with $f'_-(0)=-1$ and $f'_+(0)=1$. The lines through the origin that lie below its graph are those with a slope
   $m\in[-1,1]$. It is not strictly convex.
1. Let $f(0)=1$ and $f(t)=0$ for $0<t\le1$. This function on $[0,1]$ is convex, but it is not continuous at the end point $0$. So
   {prf:ref}`thm-convex-one-sided-derivatives`(3) does not extend to the end points.
1. The function $t\mapsto t^4$ on $\mathbb{R}$ is strictly convex by {prf:ref}`thm-convex-derivative`(2), because its derivative $4t^3$ is strictly increasing. But its second derivative is $0$ at $0$. So
   the converse of the last claim in {prf:ref}`thm-convex-derivative`(3) is false.
1. Let $(r_n)_{n\ge1}$ be an enumeration of the rational numbers, and let $f(t)=\sum_{n\ge1}2^{-n}(|t-r_n|-|r_n|)$ for $t\in\mathbb{R}$. The series converges, because
   $\bigl||t-r_n|-|r_n|\bigr|\le|t|$, and $f$ is convex as a limit of sums of convex functions. For $m\ge1$ we have $f(t)=2^{-m}|t-r_m|+g(t)$ with a convex function $g$, so

   $$
   f'_+(r_m)-f'_-(r_m)=2^{1-m}+g'_+(r_m)-g'_-(r_m)\ge2^{1-m}.
   $$

   So $f$ is not differentiable at any rational number. The countable set in {prf:ref}`thm-convex-one-sided-derivatives`(4) can be dense.
1. Let $a_1,\dots,a_n>0$. The inequality $M_{-1}\le M_1$ in {prf:ref}`thm-power-means`, with all weights $\frac1n$, says that
   $(a_1+\dots+a_n)\bigl(\frac1{a_1}+\dots+\frac1{a_n}\bigr)\ge n^2$.
:::

% history

Cauchy proved the inequality of the arithmetic and the geometric mean of $n$ numbers with equal weights in his textbook of 1821
(p. 70 of {cite}`Maligranda1998`). The inequality with weights is contained in a paper of Rogers that appeared in 1888 (p. 70 of {cite}`Maligranda1998`). Hölder proved in 1889 that a
function $\varphi$ with increasing derivative satisfies the inequality that is now named after Jensen (Sections 1 and 2 of {cite}`Hoelder1889Mittelwerthssatz`). From the function $x^m$
he deduced a weighted inequality for sums, and he remarked that Rogers had found it before (Section 7 of {cite}`Hoelder1889Mittelwerthssatz`). According to
Maligranda, who compares the two papers, the form of this inequality with two conjugate exponents was first used by F. Riesz in 1910 (p. 73 of {cite}`Maligranda1998`). Maligranda also attributes to Riesz the usual proof
of Minkowski's inequality, which is given here, and the inequality itself to Minkowski's book of 1896 on the geometry of numbers (Remark 4 of {cite}`Maligranda1998`).

Jensen introduced convex functions as a class of their own in 1906. He defined them by the inequality for the midpoint of two points, and proved the inequality for weighted means for
continuous convex functions (Sections 1 and 2 of {cite}`Jensen1906`). He deduced the inequality of Hölder for several factors, and he proved that the power means increase with the exponent and determined their limits at $0$ and at $\infty$ (Section 3 of {cite}`Jensen1906`). Bienaymé had
stated in 1840, without proof, that the power means with weights increase with the exponent (pp. 67–68 of {cite}`Bienayme1841`). Schlömilch proved this in 1858 for equal weights and the exponents $p$ and $\frac1p$ with integers $p\ge1$, and he found the limits, which are the largest of the numbers and
their geometric mean (pp. 301–304 of {cite}`Schloemilch1858`). Jensen refers to both of them (p. 184 of {cite}`Jensen1906`). He also showed that a convex function that is bounded
above on an interval is continuous and has one-sided derivatives (Section 5 of {cite}`Jensen1906`). The function in {prf:ref}`ex-convex-functions`(4) is a variant of one of his examples, which has the rational numbers of an interval as the
points without a derivative (Section 7 of {cite}`Jensen1906`). In an addition to the paper he acknowledged the priority of Hölder
for functions with a second derivative (Addition, p. 192 of {cite}`Jensen1906`). On this page convexity is defined by all points of a chord, so no continuity has to be assumed.

The description of convex functions by slopes and by derivatives is the subject of exercises in the textbook of Rudin (Chapter 4, Exercise 23; Chapter 5, Exercise 14 of {cite}`Rudin1976`), and so is Young's inequality (Chapter 6, Exercise 10 of {cite}`Rudin1976`). Benyamini and Lindenstrauss also discuss the one-sided
derivatives of convex functions (Section 4.1, p. 85 of {cite}`BenyaminiLindenstrauss2000`).

% formalisation-note

In Mathlib, convex functions are defined on convex subsets of modules over an ordered semiring, in the file `Function.lean` of the folder `Mathlib/Analysis/Convex`. The results on slopes and derivatives are in the files
`Slope.lean` by Yury Kudryashov and Malo Jaffré and `Deriv.lean` by Sébastien Gouëzel, Yury Kudryashov, and David Loeffler, and Jensen's inequality is in `Jensen.lean` by Alexander Bentkamp and Yury Kudryashov,
in the same folder. Products of convex functions are in `Mul.lean` by Yaël Dillies, functions that are convex on two adjacent intervals are in `Piecewise.lean` by Mitchell Horner, and Bernoulli's inequality is in `SpecificFunctions/Basic.lean` by Yury Kudryashov, Sébastien Gouëzel, and Heather Macbeth. The inequalities for sums are in the files `MeanInequalities.lean` and `MeanInequalitiesPow.lean` by Yury Kudryashov, Sébastien Gouëzel, Rémy Degenne, and, for the first file, Jireh Loreaux. The full
comparison of power means was not found in Mathlib, but it is in Tau Ceti, in the file `TauCeti/Analysis/MeanInequalities/PowerMean.lean` by the Tau Ceti contributors. That a convex function on an interval is differentiable outside a countable set was found in neither library in this form. But it follows from
theorems of Tau Ceti on convex functions on finite-dimensional spaces, in the files `SingularSet/CMinusC.lean` and `Subgradient/Image.lean` of the folder `TauCeti/Analysis/Convex`, by the Tau Ceti contributors,
if the function is given the value $\infty$ outside the interval. By these theorems, the points in the interior of the interval at which it is not differentiable are covered by
countably many graphs over hyperplanes, and in $\mathbb{R}$ such a graph is a single point. The cases of equality in the inequalities of Hölder and Minkowski for finite sums were found in neither library.
