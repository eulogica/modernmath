(sec-convex-functions)=
# Convex functions and Jensen's inequality

A function on a convex set is convex if its graph lies on or below each of its chords: at a point of a segment the value is at most the corresponding weighted mean of the values at the endpoints. Jensen's inequality extends this from two points to all finite convex combinations. The value of a real-valued convex function at a point of a segment is at most the larger one of its values at the endpoints.

For example, the function $x\mapsto x^2$ on $\mathbb{R}$ is strictly convex, because
$$
ax^2+by^2-(ax+by)^2=ab(x-y)^2
$$
if $a+b=1$. For this function Jensen's inequality says that the square of a weighted mean of numbers is at most the weighted mean of their squares. If the weights are positive, the two are equal only if all the numbers are equal.

This page contains

* the definitions of ordered vector spaces over an ordered field ({prf:ref}`def-ordered-vector-space`), of convex and concave functions ({prf:ref}`def-convex-function`), and of strictly convex and strictly concave functions ({prf:ref}`def-strictly-convex-function`);
* Jensen's inequality for finite convex combinations and for centres of mass ({prf:ref}`thm-jensen-ordered-field`), and the points at which it is an equality for a strictly convex function ({prf:ref}`thm-jensen-equality`);
* the maximum principle, by which the value of a convex function at a point of the convex hull of a set is at most its value at some point of the set, if the values lie in a totally ordered space ({prf:ref}`thm-convex-maximum-principle`), and the case of an interval ({prf:ref}`prop-convex-on-interval`).

Convex sets, convex hulls, and convex combinations are defined on [](#sec-convex-sets). The functions on this page have values in an ordered vector space over an ordered field. The main example is the field $\mathbb{R}$ itself. Convex functions of one real variable, their derivatives, and the inequalities between means that follow from Jensen's inequality are on [](#sec-convex-functions-line).

:::{prf:definition} Ordered vector space
:label: def-ordered-vector-space

Let $K$ be an ordered field. An *ordered vector space* over $K$ is a vector space $\beta$ over $K$ with a partial order for which the additive group of $\beta$ is a partially ordered group and for which $a\cdot u\leq a\cdot v$ for all $a\in K$ with $a\geq 0$ and all $u,v\in\beta$ with $u\leq v$.
:::

If $a>0$ and $u<v$, then $a\cdot u<a\cdot v$, because $a\cdot u=a\cdot v$ implies $u=v$. For $K=\mathbb{R}$ these are the ordered vector spaces of {prf:ref}`def-vector-lattice`. The field $K$ is an ordered vector space over itself. Another example is the space $K^n$ with the order in which $u\leq v$ if $u_i\leq v_i$ for every $i$.

:::{prf:definition} Convex and concave functions
:label: def-convex-function

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $\beta$ be an ordered vector space over $K$. Let $s$ be a subset of $E$, and let $f$ be a function with values in $\beta$ whose domain contains $s$. The function $f$ is *convex* on $s$ if $s$ is convex and
$$
f(a\cdot x+b\cdot y)\leq a\cdot f(x)+b\cdot f(y)
$$
for all $x,y\in s$ and all $a,b\in K$ with $a\geq 0$, $b\geq 0$, and $a+b=1$. It is *concave* on $s$ if $s$ is convex and the opposite inequality holds for all these $x$, $y$, $a$, and $b$.
:::

Only the values of $f$ on $s$ matter. If $x=y$, or if $a$ or $b$ is $0$, both sides of the inequality are equal. So it is enough to require it for $x\neq y$, $a>0$, and $b>0$. The function $f$ is concave on $s$ if and only if $-f$ is convex on $s$, because $u\leq v$ in $\beta$ if and only if $-v\leq-u$. For $\beta=K=\mathbb{R}$ the convex functions on $s$ are the real-valued convex functionals of {prf:ref}`def-convex-functional`.

:::{prf:definition} Strictly convex and strictly concave functions
:label: def-strictly-convex-function

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $\beta$ be an ordered vector space over $K$. Let $s$ be a subset of $E$, and let $f$ be a function with values in $\beta$ whose domain contains $s$. The function $f$ is *strictly convex* on $s$ if $s$ is convex and
$$
f(a\cdot x+b\cdot y)<a\cdot f(x)+b\cdot f(y)
$$
for all $x,y\in s$ with $x\neq y$ and all $a,b\in K$ with $a>0$, $b>0$, and $a+b=1$. It is *strictly concave* on $s$ if $s$ is convex and the opposite strict inequality holds for all these $x$, $y$, $a$, and $b$.
:::

A strictly convex function is convex, and $f$ is strictly concave if and only if $-f$ is strictly convex.

:::{prf:theorem} Jensen's inequality over an ordered field
:label: thm-jensen-ordered-field

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $\beta$ be an ordered vector space over $K$. Let $f$ be a function with values in $\beta$ that is convex on a subset $s$ of $E$. Let $t$ be a finite set, and let $p_i\in s$ and $w_i\in K$ with $w_i\geq 0$, for $i\in t$.

1. If $\sum_{i\in t}w_i=1$, then $f\bigl(\sum_{i\in t}w_i\cdot p_i\bigr)\leq\sum_{i\in t}w_i\cdot f(p_i)$.
1. If $W=\sum_{i\in t}w_i>0$, then $f\bigl(W^{-1}\cdot\sum_{i\in t}w_i\cdot p_i\bigr)\leq W^{-1}\cdot\sum_{i\in t}w_i\cdot f(p_i)$.

If $f$ is concave on $s$, the opposite inequalities hold.
:::

:::{prf:proof}
(1) The indices with weight $0$ do not contribute, so every weight may be assumed to be positive. We use induction on the number $m$ of the elements of $t$. The sum of the weights is $1$, so $m\geq 1$. If $m=1$, both sides are equal. Let $m\geq 2$. Then every weight is smaller than $1$. Choose $j\in t$, and let $\sigma=1-w_j>0$ and
$$
y=\sum_{i\neq j}(w_i/\sigma)\cdot p_i.
$$
The scalars $w_i/\sigma$ with $i\neq j$ are convex weights. By {prf:ref}`thm-convex-hull-combinations` the point $y$ lies in $\operatorname{conv}_K(s)$, which is $s$ because $s$ is convex. By the inductive hypothesis $f(y)\leq\sum_{i\neq j}(w_i/\sigma)\cdot f(p_i)$. Since $\sum_{i\in t}w_i\cdot p_i=w_j\cdot p_j+\sigma\cdot y$ and $w_j+\sigma=1$, the convexity of $f$ gives
$$
f\Bigl(\sum_{i\in t}w_i\cdot p_i\Bigr)\leq w_j\cdot f(p_j)+\sigma\cdot f(y)\leq\sum_{i\in t}w_i\cdot f(p_i).
$$

(2) Apply (1) to the convex weights $w_i/W$.

If $f$ is concave on $s$, then $-f$ is convex on $s$, and the inequalities for $-f$ are the opposite inequalities for $f$.
:::

For $\beta=K=\mathbb{R}$ part (1) is the inequality of {prf:ref}`thm-jensen`.

:::{prf:theorem} Equality in Jensen's inequality
:label: thm-jensen-equality

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $\beta$ be an ordered vector space over $K$. Let $f$ be a function with values in $\beta$ that is strictly convex or strictly concave on a subset $s$ of $E$. Let $t$ be a finite set, and let $p_i\in s$ and $w_i\in K$ with $w_i>0$, for $i\in t$, and $\sum_{i\in t}w_i=1$. Then
$$
f\Bigl(\sum_{i\in t}w_i\cdot p_i\Bigr)=\sum_{i\in t}w_i\cdot f(p_i)
$$
if and only if all the points $p_i$ are equal, that is, if and only if $p_j=\sum_{i\in t}w_i\cdot p_i$ for every $j\in t$.
:::

:::{prf:proof}
If $f$ is strictly concave, then $-f$ is strictly convex, and the equality for $f$ is the equality for $-f$. So let $f$ be strictly convex. If all the points $p_i$ are equal to a point $p$, then $\sum_{i\in t}w_i\cdot p_i=p$, and both sides of the equality are $f(p)$.

Conversely, suppose that $p_j\neq p_k$ for some $j,k\in t$. Let $c=w_j+w_k>0$ and
$$
q=(w_j/c)\cdot p_j+(w_k/c)\cdot p_k.
$$
Then $q\in s$, and strict convexity gives $f(q)<(w_j/c)\cdot f(p_j)+(w_k/c)\cdot f(p_k)$. So $c\cdot f(q)<w_j\cdot f(p_j)+w_k\cdot f(p_k)$. The point $\sum_{i\in t}w_i\cdot p_i$ is the convex combination of $q$ with the weight $c$ and of the points $p_i$ with $i\neq j,k$ and the weights $w_i$. By {prf:ref}`thm-jensen-ordered-field`,
$$
f\Bigl(\sum_{i\in t}w_i\cdot p_i\Bigr)\leq c\cdot f(q)+\sum_{i\neq j,k}w_i\cdot f(p_i)<\sum_{i\in t}w_i\cdot f(p_i).
$$
So the equality does not hold.
:::

:::{prf:theorem} Maximum principle for convex functions
:label: thm-convex-maximum-principle

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $\beta$ be an ordered vector space over $K$ whose order is total. Let $t\subseteq s\subseteq E$, let $f$ be a function with values in $\beta$ whose domain contains $s$, and let $x\in\operatorname{conv}_K(t)$.

1. If $f$ is convex on $s$, there is a point $y\in t$ with $f(x)\leq f(y)$.
1. If $f$ is concave on $s$, there is a point $y\in t$ with $f(y)\leq f(x)$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-convex-hull-combinations` there are a finite set $I$, points $p_i\in t$, and convex weights $w_i$, for $i\in I$, with $x=\sum_{i\in I}w_i\cdot p_i$. The weights may be assumed to be positive. Suppose that $f(p_i)<f(x)$ for every $i\in I$. Then $w_i\cdot f(p_i)<w_i\cdot f(x)$ for every $i\in I$. The set $I$ is not empty, so adding these inequalities gives
$$
\sum_{i\in I}w_i\cdot f(p_i)<\sum_{i\in I}w_i\cdot f(x)=f(x),
$$
against {prf:ref}`thm-jensen-ordered-field`. Since the order of $\beta$ is total, $f(x)\leq f(p_i)$ for some $i\in I$.

(2) Apply (1) to the function $-f$, which is convex on $s$.
:::

:::{prf:proposition} Convex functions on an interval
:label: prop-convex-on-interval

Let $K$ be an ordered field, and let $\beta$ be an ordered vector space over $K$ whose order is total. Let $s$ be a subset of $K$, where $K$ is regarded as a vector space over itself, and let $f$ be a function with values in $\beta$ whose domain contains $s$. Let $x,y\in s$, and let $z\in K$ with $x\leq z\leq y$.

1. If $f$ is convex on $s$, then $z\in s$ and $f(z)\leq\max\{f(x),f(y)\}$.
1. If $f$ is concave on $s$, then $z\in s$ and $\min\{f(x),f(y)\}\leq f(z)$.

:::

:::{prf:proof}
If $x=y$, then $z=x$. If $x<y$, let $a=(y-z)/(y-x)$ and $b=(z-x)/(y-x)$. Then $a\geq 0$, $b\geq 0$, $a+b=1$, and $a\cdot x+b\cdot y=z$. So in both cases $z$ is a convex combination of $x$ and $y$. It lies in $s$, because $s$ is convex, and it lies in $\operatorname{conv}_K\{x,y\}$ by {prf:ref}`thm-convex-hull-combinations`. {prf:ref}`thm-convex-maximum-principle`, applied to the set $\{x,y\}$, gives $f(z)\leq f(x)$ or $f(z)\leq f(y)$ if $f$ is convex, and $f(x)\leq f(z)$ or $f(y)\leq f(z)$ if $f$ is concave.
:::

% history

The inequality for finite convex combinations bears the name of Jensen. The history of convex functions and of this inequality is on [](#sec-convex-functions-line).

The page follows Zălinescu's book, where the functions are defined on a real vector space and may take the values $\pm\infty$ (pp. 39–41 of {cite}`Zalinescu2002`). There {prf:ref}`thm-jensen-ordered-field` and {prf:ref}`thm-jensen-equality` are parts of one theorem on characterisations of convex functions, and the inequality is derived from the convexity of the epigraph, the set of the points on or above the graph. The page uses induction on the number of points instead. Zălinescu also considers functions with values in an ordered vector space over the real numbers (p. 42 of {cite}`Zalinescu2002`). The generality of the page, with an arbitrary ordered field, is that of the library Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in the files `Function.lean` (Alexander Bentkamp and François Dupuis) and `Jensen.lean` (Alexander Bentkamp and Yury Kudryashov) of the folder `Analysis/Convex`.
