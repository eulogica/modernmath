(sec-convex-functions)=
# Convex functions and Jensen's inequality

A function on a convex set is convex when its value on a segment lies on or below the chord joining the values at the endpoints. Jensen's inequality extends that comparison from two points to every finite convex combination, and a strictly convex function attains equality only when the points that carry positive weight agree. On an interval, the maximum of a convex function is attained at an endpoint.

This page contains convex and concave functions ({prf:ref}`def-convex-function`), strict convexity and strict concavity ({prf:ref}`def-strictly-convex-function`), Jensen's inequality ({prf:ref}`thm-jensen`), the equality case ({prf:ref}`thm-jensen-equality`), the maximum principle ({prf:ref}`thm-convex-maximum-principle`), and the bound on an interval ({prf:ref}`prop-convex-on-interval`).

Throughout, $K$ is an ordered field and $E$ is a vector space over $K$. The codomain $\beta$ is a partially ordered abelian group and a vector space over $K$, and the scalar multiplication satisfies: if $a>0$ and $u<v$, then $a\cdot u<a\cdot v$; if $u>0$ and $a<b$, then $a\cdot u<b\cdot u$. In particular, $a\geq 0$ and $u\leq v$ imply $a\cdot u\leq a\cdot v$, and $u\geq 0$ and $a\leq b$ imply $a\cdot u\leq b\cdot u$. Where a total order on $\beta$ is required, it is stated.

:::{prf:definition} Convex and concave functions
:label: def-convex-function

Let $s$ be a subset of $E$ and let $f\colon E\to\beta$. The function $f$ is *convex* on $s$ when $s$ is convex and, for all $x,y\in s$ and all $a,b\in K$ with $a\geq 0$, $b\geq 0$, and $a+b=1$,
$$
f(a\cdot x+b\cdot y)\leq a\cdot f(x)+b\cdot f(y).
$$
The function $f$ is *concave* on $s$ when $s$ is convex and the opposite inequality holds for all such $x,y,a,b$.
:::

:::{prf:definition} Strictly convex and strictly concave functions
:label: def-strictly-convex-function

Let $s$ be a subset of $E$ and let $f\colon E\to\beta$. The function $f$ is *strictly convex* on $s$ when $s$ is convex and, for all distinct $x,y\in s$ and all $a,b\in K$ with $a>0$, $b>0$, and $a+b=1$,
$$
f(a\cdot x+b\cdot y)<a\cdot f(x)+b\cdot f(y).
$$
The function $f$ is *strictly concave* on $s$ when $s$ is convex and the opposite strict inequality holds for all such $x,y,a,b$.
:::

:::{prf:theorem} Jensen's inequality
:label: thm-jensen

Let $f$ be convex on a set $s$, let $t$ be a finite set, let $w_i$ be scalars, and let $p_i\in s$. If $w_i\geq 0$ and $\sum_{i\in t}w_i=1$, then
$$
f\Bigl(\sum_{i\in t}w_i\cdot p_i\Bigr)\leq\sum_{i\in t}w_i\cdot f(p_i).
$$
If instead $w_i\geq 0$ and $W=\sum_{i\in t}w_i>0$, then the same comparison holds for the centre of mass: $f$ at $W^{-1}\cdot\sum_{i\in t}w_i\cdot p_i$ is at most $W^{-1}\cdot\sum_{i\in t}w_i\cdot f(p_i)$. If $f$ is concave on $s$, both inequalities are reversed.
:::

:::{prf:proof}
Consider the convex case and the weights of sum $1$. Indices of weight zero do not contribute, so one may assume that every weight is positive. Let $m$ be the number of indices, and proceed by induction on $m$. The sum of the weights is $1$, so $m\geq 1$. If $m=1$, both sides equal $f(p_i)$. If $m\geq 2$, each weight is strictly less than $1$. Choose $i_0$, set $\sigma=1-w_{i_0}>0$, and set
$$
y=\sum_{i\neq i_0}(w_i/\sigma)\cdot p_i.
$$
The scalars $w_i/\sigma$ are convex weights on $m-1$ points of $s$, so $y$ is a convex combination of points of $s$. {prf:ref}`thm-convex-hull-combinations` places $y$ in $\operatorname{conv}_K(s)$. The set $s$ is a convex set containing $s$, so {prf:ref}`def-convex-hull` gives $\operatorname{conv}_K(s)\subseteq s$, and therefore $y\in s$. By induction, $f(y)\leq\sum_{i\neq i_0}(w_i/\sigma)\cdot f(p_i)$. The point $x=\sum_{i\in t}w_i\cdot p_i$ equals $w_{i_0}\cdot p_{i_0}+\sigma\cdot y$, and $w_{i_0}+\sigma=1$. Both endpoints lie in $s$, so convexity gives $f(x)\leq w_{i_0}\cdot f(p_{i_0})+\sigma\cdot f(y)$. Multiplication by $\sigma>0$ preserves the inductive inequality, and $\sigma\cdot((w_i/\sigma)\cdot f(p_i))=w_i\cdot f(p_i)$. Adding $w_{i_0}\cdot f(p_{i_0})$ yields the claim.

For a positive total weight $W$, the scalars $w_i/W$ are convex weights of sum $1$, and the convex combination they form is the centre of mass. The comparison already proved is the centre-of-mass form.

If $f$ is concave, the two-point inequality used in the induction is reversed, and every later inequality reverses with it.
:::

:::{prf:theorem} Equality in Jensen's inequality
:label: thm-jensen-equality

Let $f$ be strictly convex on a set $s$, let $t$ be a finite set, let $w_i>0$ satisfy $\sum_{i\in t}w_i=1$, and let $p_i\in s$. Then
$$
f\Bigl(\sum_{i\in t}w_i\cdot p_i\Bigr)=\sum_{i\in t}w_i\cdot f(p_i)
$$
if and only if $p_j=\sum_{i\in t}w_i\cdot p_i$ for every $j\in t$. If $f$ is strictly concave on $s$, the same equivalence holds.
:::

:::{prf:proof}
A strictly convex function is convex. The domain is already convex. If $a=0$ or $b=0$ and $a+b=1$, with $a,b\geq 0$, both sides of the two-point comparison equal the value at the remaining point. If $x=y$, both sides equal $f(x)$. If $x\neq y$ and $a,b>0$, the strict inequality implies the weak one. {prf:ref}`thm-jensen` therefore applies to $f$.

Let $x=\sum_{i\in t}w_i\cdot p_i$. If $p_j=x$ for every $j$, then $f(p_j)=f(x)$ and $\sum_{i\in t}w_i\cdot f(p_i)=f(x)$.

Conversely, suppose equality holds and, for a contradiction, that $p_j\neq x$ for some $j$. The points $p_i$ are not all equal: if they were, their convex combination would equal that common value, which would be $x$. Choose $j$ and $k$ with $p_j\neq p_k$, and set $c=w_j+w_k>0$ and
$$
q=(w_j/c)\cdot p_j+(w_k/c)\cdot p_k.
$$
Then $w_j/c>0$, $w_k/c>0$, and the two weights sum to $1$, so strict convexity gives $f(q)<(w_j/c)\cdot f(p_j)+(w_k/c)\cdot f(p_k)$. The point $x$ is the convex combination of $q$, with weight $c$, and of the points $p_i$ for $i\neq j,k$, with their weights $w_i$. Those weights are nonnegative and sum to $1$. Since $f$ is convex, {prf:ref}`thm-jensen` gives
$$
f(x)\leq c\cdot f(q)+\sum_{i\neq j,k}w_i\cdot f(p_i).
$$
Multiplication by $c>0$ is strictly increasing on $\beta$, so $c\cdot f(q)<w_j\cdot f(p_j)+w_k\cdot f(p_k)$. Translation in $\beta$ preserves a strict inequality, and therefore $f(x)<\sum_{i\in t}w_i\cdot f(p_i)$, which contradicts equality.

If $f$ is strictly concave, the inequality $a\cdot f(x)+b\cdot f(y)<f(a\cdot x+b\cdot y)$ negates to $(-f)(a\cdot x+b\cdot y)<a\cdot(-f)(x)+b\cdot(-f)(y)$, so $-f$ is strictly convex on $s$. The equivalence already proved for $-f$ is the equivalence for $f$.
:::

:::{prf:theorem} Maximum principle for convex functions
:label: thm-convex-maximum-principle

Assume in addition that the order of $\beta$ is total. Let $f$ be convex on a set $s$, let $t$ be a subset of $s$, and let $x\in\operatorname{conv}_K(t)$. Then there is a point $y\in t$ with $f(x)\leq f(y)$. If $f$ is concave on $s$, there is a point $y\in t$ with $f(y)\leq f(x)$.
:::

:::{prf:proof}
By {prf:ref}`thm-convex-hull-combinations`, $x=\sum_{i\in F}w_i\cdot p_i$ for a finite set $F$, points $p_i\in t$, and convex weights $w_i$. {prf:ref}`thm-jensen` gives $f(x)\leq\sum_{i\in F}w_i\cdot f(p_i)$. Drop the indices of weight zero, so that every remaining weight is positive; at least one remains. If $f(p_i)<f(x)$ for every remaining index, multiplication by $w_i>0$ would give $w_i\cdot f(p_i)<w_i\cdot f(x)$. Each difference $w_i\cdot f(x)-w_i\cdot f(p_i)$ is then strictly positive. A sum of strictly positive elements of a partially ordered abelian group is strictly positive: translation is an isomorphism of the order, so $u>0$ and $v>0$ give $u+v>v>0$, and the claim follows by induction on the number of summands. The sum of these differences is therefore strictly positive, which means $\sum w_i\cdot f(p_i)<\sum w_i\cdot f(x)$. Scalar multiplication distributes over addition in the vector space $\beta$, so the right-hand side equals $\bigl(\sum w_i\bigr)\cdot f(x)$. The weights sum to $1$, and $1\cdot f(x)=f(x)$. Thus $\sum w_i\cdot f(p_i)<f(x)$, a contradiction. The order of $\beta$ is total, so the failure of $f(p_i)<f(x)$ is $f(x)\leq f(p_i)$. That point $p_i$ lies in $t$.

If $f$ is concave, the inequality $f(a\cdot x+b\cdot y)\geq a\cdot f(x)+b\cdot f(y)$ negates to the inequality that says that $-f$ is convex on $s$. The convex case already proved gives $y\in t$ with $-f(x)\leq -f(y)$, that is, $f(y)\leq f(x)$.
:::

:::{prf:proposition} Convex functions on an interval
:label: prop-convex-on-interval

Assume that the order of $\beta$ is total. Let $s$ be a subset of the ordered field $K$, regarded as a vector space over itself, and let $f\colon K\to\beta$ be convex on $s$. If $x,y\in s$, $x\leq y$, and $x\leq z\leq y$, then $z\in s$ and $f(z)\leq\max\{f(x),f(y)\}$. If $f$ is concave on $s$, then $\min\{f(x),f(y)\}\leq f(z)$.
:::

:::{prf:proof}
In the ordered field $K$ one has $0<1$. Indeed $1\neq 0$, and $1<0$ would give $0<-1$, hence $0<(-1)(-1)=1$. The inverse of a positive element is positive: if $0<c$ and $c^{-1}<0$, then $0<-c^{-1}$ and $0<c\cdot(-c^{-1})=-1$, so $1<0$.

The point $z$ lies on the segment from $x$ to $y$. If $x=y$, then $z=x$. If $x<y$, the scalars $a=(y-z)/(y-x)$ and $b=(z-x)/(y-x)$ are nonnegative and sum to $1$, and $a\cdot x+b\cdot y=z$. Since $s$ is convex, $z\in s$. The same formulae show that every convex combination of $x$ and $y$ lies between $x$ and $y$ in the order of $K$: if $a+b=1$ and $a,b\geq 0$, then $a\cdot x+b\cdot y-x=b\cdot(y-x)\geq 0$ and $y-(a\cdot x+b\cdot y)=a\cdot(y-x)\geq 0$. Thus $\operatorname{conv}_K\{x,y\}$ is the set of $z$ with $x\leq z\leq y$.

{prf:ref}`thm-convex-maximum-principle`, applied to $\{x,y\}$, gives $f(z)\leq f(x)$ or $f(z)\leq f(y)$. In a total order, a value that is at most one of two values is at most their maximum. If $f$ is concave, the same theorem gives a point of $\{x,y\}$ whose value is at most $f(z)$, and that value is at least the minimum of $f(x)$ and $f(y)$.
:::

% history

Jensen's inequality is stated for an ordered field, from the combinations onward. The centre of mass is undefined when the weights sum to zero. No source for these statements was opened, so the page does not attribute them. Extreme points are not restated here and are on the page on [extreme points and dual spaces](#sec-extreme-points).

% formalisation-note

The formalisation note is written in a later pass.
