(sec-divided-differences)=
# Divided differences and Hermite interpolation

Hermite interpolation determines a polynomial by its values and by the values of its first derivatives at given points. The divided difference of a function at $n+1$ points is the coefficient of $x^n$ in
the polynomial of degree at most $n$ that interpolates the function at these points. For two different points $s$ and $t$ it is the quotient $\frac{f(t)-f(s)}{t-s}$, and if the two points coincide, it is the
derivative $f'(t)$. Divided differences are computed by a recurrence, and they give a form of the interpolating polynomial to which further points can be added without a new computation.

This page contains:

- existence and uniqueness of the interpolating polynomial for points with multiplicities ({prf:ref}`thm-hermite-interpolation`), its Newton form ({prf:ref}`thm-newton-form`), and the
   recurrence for divided differences ({prf:ref}`thm-divided-difference-recurrence`);
- the mean value theorem for divided differences ({prf:ref}`thm-divided-difference-mean-value`), and the error of Hermite interpolation ({prf:ref}`thm-hermite-interpolation-error`);
- the rule for products ({prf:ref}`thm-divided-difference-leibniz`);
- a formula for divided differences as integrals of a derivative ({prf:ref}`thm-hermite-genocchi`), and their dependence on the points ({prf:ref}`cor-divided-difference-continuity`);
- cubic interpolation of values and slopes at two points ({prf:ref}`ex-cubic-hermite-interpolation`), and the function $\frac1{c-x}$ ({prf:ref}`ex-divided-differences-of-a-reciprocal`).

**Conventions.** Let $I\subseteq\mathbb{R}$ be an interval with more than one point. Functions are real-valued. For $n\ge0$ let $\mathcal P_n$ be the vector space of the polynomials with real coefficients of
degree at most $n$, including the polynomial $0$. Its dimension is $n+1$. A function on an interval is of class $C^k$ if it has continuous derivatives up to the order $k$, which are one-sided at the end points. An
empty product is $1$.

(sec-interpolation-with-multiplicities)=
## Interpolation with multiplicities

:::{prf:definition} Hermite interpolation
:label: def-hermite-interpolation

Let $T=(t_0,\dots,t_n)$ be a finite sequence of points of $I$, which are called the *nodes*. The nodes need not be different. The *multiplicity* $m(z)$ of a node $z$ is the number of the indices $i$ with
$t_i=z$. A function $f\colon I\to\mathbb{R}$ is *admissible* for $T$ if it is $m(z)-1$ times differentiable at every node $z$.

An admissible function $f$ *vanishes on* $T$ if $f^{(j)}(z)=0$ for every node $z$ and $0\le j<m(z)$. A polynomial $p$ *interpolates* an admissible function $f$ at $T$ if $f-p$ vanishes on $T$, that is, if
$$
p^{(j)}(z)=f^{(j)}(z)\qquad\text{for every node }z\text{ and }0\le j<m(z).
$$
:::

If the nodes are different from each other, every function is admissible, and only the values of $p$ are prescribed. If all nodes are equal to $z$, the Taylor polynomial $T_{n,z}f$ interpolates $f$ at $T$.

:::{prf:lemma} Polynomials that vanish on a sequence of nodes
:label: lem-polynomials-vanishing-on-nodes

Let $T=(t_0,\dots,t_n)$ be a sequence of nodes. A polynomial $p$ vanishes on $T$ if and only if it is divisible by $\prod_{i=0}^n(x-t_i)$. If $g$ is admissible for $T$ and vanishes on $T$, and $h$ is admissible for $T$, then
$gh$ vanishes on $T$.
:::

:::{prf:proof}
By the product rule and induction on $j$, $(gh)^{(j)}=\sum_{i=0}^j\binom jig^{(i)}h^{(j-i)}$ at every node at which $g$ and $h$ are $j$ times differentiable. This proves the last claim.

Let $z$ be a real number and $m\ge1$. A polynomial $p$ of degree at most $N$ is equal to its Taylor polynomial $\sum_{j=0}^N\frac{p^{(j)}(z)}{j!}(x-z)^j$ ({prf:ref}`prop-taylor-polynomial-derivatives`(1)). So $p$ is divisible
by $(x-z)^m$ if and only if $p^{(j)}(z)=0$ for $0\le j<m$. Let $z_1,\dots,z_r$ be the different nodes. The polynomials $(x-z_k)^{m(z_k)}$ have no common zeros, so a polynomial is divisible by all of
them if and only if it is divisible by their product, which is $\prod_i(x-t_i)$.
:::

:::{prf:theorem} Existence and uniqueness of the interpolating polynomial
:label: thm-hermite-interpolation

Let $T=(t_0,\dots,t_n)$ be a sequence of nodes in $I$ with the different nodes $z_1,\dots,z_r$, and let $y_{k,j}$ be real numbers for $1\le k\le r$ and $0\le j<m(z_k)$. There is exactly one polynomial $p\in\mathcal P_n$ with
$p^{(j)}(z_k)=y_{k,j}$ for all $k$ and $j$. In particular, for every function $f\colon I\to\mathbb{R}$ that is admissible for $T$ there is exactly one polynomial in $\mathcal P_n$ that interpolates $f$ at $T$.
:::

:::{prf:proof}
The number of the pairs $(k,j)$ is $\sum_km(z_k)=n+1$. So the map that sends $p$ to the family of the numbers $p^{(j)}(z_k)$ is a linear map $\mathcal P_n\to\mathbb{R}^{n+1}$ between vector spaces of the same finite dimension. If $p$ lies in
its kernel, then $p$ is divisible by the polynomial $\prod_i(x-t_i)$ of degree $n+1$ ({prf:ref}`lem-polynomials-vanishing-on-nodes`), so $p=0$. Hence the map is injective, and it is bijective by
{prf:ref}`cor-injective-surjective`.
:::

(sec-divided-differences-definition)=
## Divided differences

:::{prf:definition} Divided difference
:label: def-divided-difference

Let $T=(t_0,\dots,t_n)$ be a sequence of nodes in $I$, and let $f\colon I\to\mathbb{R}$ be admissible for $T$. The *divided difference* $f[t_0,\dots,t_n]$ is the coefficient of $x^n$ in the polynomial in $\mathcal P_n$ that interpolates
$f$ at $T$. The number $n$ is its *order*.
:::

:::{prf:proposition} First properties of divided differences
:label: prop-divided-difference-properties

Let $T=(t_0,\dots,t_n)$ be a sequence of nodes in $I$, and let $f$ and $g$ be admissible for $T$.

1. The number $f[t_0,\dots,t_n]$ does not depend on the order of the nodes. It is a linear combination of the numbers $f^{(j)}(z)$ for the nodes $z$ and $0\le j<m(z)$, with coefficients that depend only on
   $T$. In particular, it is linear in $f$, and it is equal to $g[t_0,\dots,t_n]$ if $f-g$ vanishes on $T$.
1. If $f\in\mathcal P_n$, then $f[t_0,\dots,t_n]$ is the coefficient of $x^n$ in $f$. In particular, it is $0$ for $f\in\mathcal P_{n-1}$ if $n\ge1$.
1. If $t_0=\dots=t_n=t$, then $f[t_0,\dots,t_n]=\dfrac{f^{(n)}(t)}{n!}$.
1. If the nodes are different from each other, then
   $$
   f[t_0,\dots,t_n]=\sum_{k=0}^n\frac{f(t_k)}{\prod_{j\ne k}(t_k-t_j)}.
   $$
:::

:::{prf:proof}
Let $p$ be the polynomial in $\mathcal P_n$ that interpolates $f$ at $T$.

(1) The condition on $p$ does not depend on the order of the nodes. By {prf:ref}`thm-hermite-interpolation` the linear map that sends a polynomial in $\mathcal P_n$ to its data at $T$ is bijective. The coefficient of $x^n$ in $p$
is the value of a linear form on $\mathcal P_n$, so it is a linear combination of the data. (2) Here $p=f$. (3) The Taylor polynomial $\sum_{j=0}^n\frac{f^{(j)}(t)}{j!}(x-t)^j$ interpolates $f$ at $T$ ({prf:ref}`prop-taylor-polynomial-derivatives`(1)). (4) By {prf:ref}`thm-lagrange-interpolation` we have
$p=\sum_kf(t_k)\,\ell_k$, and the coefficient of $x^n$ in $\ell_k=\prod_{j\ne k}\frac{x-t_j}{t_k-t_j}$ is $\prod_{j\ne k}\frac1{t_k-t_j}$.
:::

So $f[t]=f(t)$, and $f[s,t]=\frac{f(t)-f(s)}{t-s}$ for $s\ne t$.

:::{prf:theorem} Newton form of the interpolating polynomial
:label: thm-newton-form

Let $T=(t_0,\dots,t_n)$ be a sequence of nodes in $I$, and let $f\colon I\to\mathbb{R}$ be admissible for $T$. The polynomial in $\mathcal P_n$ that interpolates $f$ at $T$ is
$$
p(x)=\sum_{k=0}^nf[t_0,\dots,t_k]\,\prod_{i=0}^{k-1}(x-t_i).
$$
For every $x\in I$ that is not a node,
$$
f(x)-p(x)=f[t_0,\dots,t_n,x]\,\prod_{i=0}^n(x-t_i).
$$
:::

:::{prf:proof}
For $0\le k\le n$ let $p_k\in\mathcal P_k$ be the polynomial that interpolates $f$ at $(t_0,\dots,t_k)$. For $k\ge1$ both $p_k$ and $p_{k-1}$ interpolate $f$ at $(t_0,\dots,t_{k-1})$, so $p_k-p_{k-1}$ is divisible by
$\prod_{i<k}(x-t_i)$ ({prf:ref}`lem-polynomials-vanishing-on-nodes`). As its degree is at most $k$, we have $p_k-p_{k-1}=c\prod_{i<k}(x-t_i)$ with a number $c$. This number is the coefficient of $x^k$ in $p_k$, which is
$f[t_0,\dots,t_k]$. Moreover, $p_0=f(t_0)=f[t_0]$. The sum of these equations is the first formula.

Let $u\in I$ be not a node. Then $f$ is admissible for $(t_0,\dots,t_n,u)$. By the first formula the polynomial $p(x)+f[t_0,\dots,t_n,u]\prod_{i=0}^n(x-t_i)$ interpolates $f$ at $(t_0,\dots,t_n,u)$. At $x=u$ this is the second
formula.
:::

:::{prf:theorem} Recurrence for divided differences
:label: thm-divided-difference-recurrence

Let $n\ge1$, let $(t_0,\dots,t_n)$ be a sequence of nodes in $I$ with $t_0\ne t_n$, and let $f$ be admissible for it. Then
$$
f[t_0,\dots,t_n]=\frac{f[t_1,\dots,t_n]-f[t_0,\dots,t_{n-1}]}{t_n-t_0}.
$$
:::

:::{prf:proof}
Let $q$ and $r$ be the polynomials in $\mathcal P_{n-1}$ that interpolate $f$ at $(t_0,\dots,t_{n-1})$ and at $(t_1,\dots,t_n)$, and let
$$
p(x)=\frac{(x-t_0)\,r(x)+(t_n-x)\,q(x)}{t_n-t_0}.
$$
Then $p\in\mathcal P_n$, and the coefficient of $x^n$ in $p$ is the right-hand side of the claim. So it suffices to show that $p$ interpolates $f$ at $T=(t_0,\dots,t_n)$. We have
$$
(t_n-t_0)\,(p-f)=(x-t_0)\,(r-f)+(t_n-x)\,(q-f).
$$
Let $z$ be a node of multiplicity $m$ in $T$. If $z\ne t_0$, then the derivatives of $r-f$ of the orders $0,\dots,m-1$ vanish at $z$, and so do those of $(x-t_0)(r-f)$. If $z=t_0$, then $z$ has the multiplicity
$m-1$ in $(t_1,\dots,t_n)$. For $0\le j<m$ the derivative of $(x-z)(r-f)$ of the order $j$ at $z$ is $j\,(r-f)^{(j-1)}(z)$, which is $0$ for $j=0$ and also for $1\le j\le m-1$. So the first summand vanishes on
$T$. In the same way the second summand vanishes on $T$.
:::

Since the order of the nodes does not matter, the theorem applies to every pair of different nodes: they are moved to the first and to the last place. For the computation one arranges the nodes such that equal ones are neighbours,
for example in increasing order. Then $f[t_i,\dots,t_{i+k}]$ is given for $t_i\ne t_{i+k}$ by the recurrence and for $t_i=t_{i+k}$ by $\frac1{k!}f^{(k)}(t_i)$. So one obtains one column after the other of the scheme
$$
\left.\begin{array}{llll}
f[t_0]\\
f[t_1]&f[t_0,t_1]\\
f[t_2]&f[t_1,t_2]&f[t_0,t_1,t_2]\\
f[t_3]&f[t_2,t_3]&f[t_1,t_2,t_3]&f[t_0,t_1,t_2,t_3]
\end{array}\right.
$$
and the numbers at the ends of its rows are the coefficients of the Newton form. If another node is added at the end that is equal to the last one or different from all others, one computes one more row.

(sec-divided-difference-mean-value)=
## Mean value theorem and error of interpolation

:::{prf:lemma} Rolle's theorem with multiplicities
:label: lem-rolle-with-multiplicities

Let $a<b$ and $n\ge1$. Let $g\colon[a,b]\to\mathbb{R}$ be of class $C^{n-1}$ and $n$ times differentiable at every point of $(a,b)$. If $g$ vanishes on a sequence $(t_0,\dots,t_n)$ of points of $[a,b]$ that are not
all equal, then there is a point $\xi$ with $g^{(n)}(\xi)=0$ strictly between the smallest and the largest of the numbers $t_i$.
:::

:::{prf:proof}
We may assume that $a$ is the smallest and $b$ is the largest node. We show by induction on $k$ for $0\le k\le n-1$ that $g^{(k)}$ vanishes on a sequence of $n+1-k$ points of $[a,b]$ that are not all equal. For $k=0$ this is the
assumption. Let $k\le n-1$, let the claim hold for $k$, and let $z_1<\dots<z_r$ be the different points in the sequence for $k$, with the multiplicities $m_1,\dots,m_r$. Then $r\ge2$. By Rolle's theorem
({prf:ref}`thm-rolle`) $g^{(k+1)}$ has a zero in each of the intervals $(z_i,z_{i+1})$. Moreover, $g^{(k+1)}$ vanishes to the order $m_i-1$ at $z_i$, that is, on the sequence in which $z_i$ appears $m_i-1$ times. Together these
are
$$
(r-1)+\sum_{i=1}^r(m_i-1)=n+1-(k+1)
$$
points. If $k=n-1$, this number is $1$, so $r=2$ and $m_1=m_2=1$. Then the point is a zero of $g^{(n)}$ in $(z_1,z_2)$, as the lemma claims. If $k<n-1$, there are at least two points. They are not all equal: if $r\ge3$, there are zeros in
two disjoint intervals, and if $r=2$, there is one zero in $(z_1,z_2)$ and at least one of the points $z_1$ and $z_2$. This is the claim for $k+1$.
:::

:::{prf:theorem} Mean value theorem for divided differences
:label: thm-divided-difference-mean-value

Let $a<b$ and $n\ge1$, and let $f\colon[a,b]\to\mathbb{R}$ be of class $C^{n-1}$ and $n$ times differentiable at every point of $(a,b)$. Let $t_0,\dots,t_n\in[a,b]$ be not all equal. Then there is a point $\xi$ strictly between the
smallest and the largest of the nodes with
$$
f[t_0,\dots,t_n]=\frac{f^{(n)}(\xi)}{n!}.
$$
:::

:::{prf:proof}
The nodes have multiplicities at most $n$, so $f$ is admissible. Let $p\in\mathcal P_n$ interpolate $f$ at $(t_0,\dots,t_n)$. By {prf:ref}`lem-rolle-with-multiplicities`, applied to $g=f-p$, there is a point $\xi$ with
$f^{(n)}(\xi)=p^{(n)}(\xi)$, and $p^{(n)}=n!\,f[t_0,\dots,t_n]$.
:::

For $n=1$ this is the mean value theorem ({prf:ref}`thm-mean-value`).

:::{prf:theorem} Error of Hermite interpolation
:label: thm-hermite-interpolation-error

Let $a<b$ and $n\ge0$. Let $f\colon[a,b]\to\mathbb{R}$ be of class $C^n$ and $n+1$ times differentiable at every point of $(a,b)$, let $t_0,\dots,t_n\in[a,b]$, and let $p\in\mathcal P_n$ interpolate $f$ at
$(t_0,\dots,t_n)$. For every $x\in[a,b]$ there is a point $\xi\in(a,b)$ with
$$
f(x)-p(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}\,\prod_{i=0}^n(x-t_i).
$$
:::

:::{prf:proof}
If $x$ is a node, both sides are $0$ for every $\xi$. Otherwise the $n+2$ points $t_0,\dots,t_n,x$ are not all equal. So {prf:ref}`thm-divided-difference-mean-value` gives a point $\xi\in(a,b)$ with
$f[t_0,\dots,t_n,x]=\frac{f^{(n+1)}(\xi)}{(n+1)!}$, and the claim is the second formula of {prf:ref}`thm-newton-form`.
:::

For nodes that are different from each other this is {prf:ref}`thm-interpolation-error`. If all nodes are equal, it is Taylor's theorem with Lagrange's remainder ({prf:ref}`thm-taylor-lagrange`(1)).

:::{prf:theorem} Leibniz rule for divided differences
:label: thm-divided-difference-leibniz

Let $(t_0,\dots,t_n)$ be a sequence of nodes in $I$, and let $f$ and $g$ be admissible for it. Then
$$
(fg)[t_0,\dots,t_n]=\sum_{k=0}^nf[t_0,\dots,t_k]\;g[t_k,\dots,t_n].
$$
:::

:::{prf:proof}
Let $a_k=f[t_0,\dots,t_k]$ and $b_l=g[t_l,\dots,t_n]$. By {prf:ref}`thm-newton-form`, applied to $g$ with the nodes in the reverse order, the polynomials that interpolate $f$ and $g$ at $T=(t_0,\dots,t_n)$ are
$$
p=\sum_{k=0}^na_k\prod_{i<k}(x-t_i)\qquad\text{and}\qquad q=\sum_{l=0}^nb_l\prod_{j>l}(x-t_j).
$$
As $fg-pq=(f-p)g+p(g-q)$, the function $fg-pq$ vanishes on $T$ ({prf:ref}`lem-polynomials-vanishing-on-nodes`). The product $pq$ is the sum of the terms $a_kb_l\prod_{i<k}(x-t_i)\prod_{j>l}(x-t_j)$. For $k>l$ every index in $\{0,\dots,n\}$ is less
than $k$ or greater than $l$, so the term is divisible by $\prod_{i=0}^n(x-t_i)$ and vanishes on $T$. Let $r$ be the sum of the terms with $k\le l$. Their degrees $k+n-l$ are at most $n$. So $r\in\mathcal P_n$, and $r$ interpolates
$fg$ at $T$. The coefficient of $x^n$ in $r$ comes from the terms with $k=l$, and it is $\sum_ka_kb_k$.
:::

If all nodes are equal, this is the rule for the derivatives of a product.

(sec-hermite-genocchi-formula)=
## Divided differences as integrals

:::{prf:theorem} Hermite–Genocchi formula
:label: thm-hermite-genocchi

Let $n\ge1$, let $f\colon I\to\mathbb{R}$ be of class $C^n$, and let $t_0,\dots,t_n\in I$. Then
$$
f[t_0,\dots,t_n]=\int_0^1\!\int_0^{s_1}\!\!\cdots\int_0^{s_{n-1}}f^{(n)}\Bigl(t_0+\sum_{i=1}^ns_i\,(t_i-t_{i-1})\Bigr)\,ds_n\cdots ds_2\,ds_1 .
$$
:::

:::{prf:proof}
For $1\ge s_1\ge\dots\ge s_n\ge0$ the argument of $f^{(n)}$ is the convex combination $(1-s_1)t_0+(s_1-s_2)t_1+\dots+s_nt_n$, so it lies in $I$. Let $J_n(t_0,\dots,t_n)$ be the integral, and let $J_0(t_0)=f(t_0)$. The
function $f^{(n)}$ is uniformly continuous on every compact interval in $I$ ({prf:ref}`prop-uniform-continuity-compact`). So $J_n$ is a continuous function on $I^{n+1}$. We prove by induction on $n\ge0$ that
$J_n(t_0,\dots,t_n)=f[t_0,\dots,t_n]$ for every function $f$ of class $C^n$ and all nodes. For $n=0$ this is clear. Let $n\ge1$.

First let $t_{n-1}\ne t_n$. We integrate over $s_n$. With $u=t_0+\sum_{i<n}s_i(t_i-t_{i-1})$ and $v=u+s_{n-1}(t_n-t_{n-1})$ (and $s_0=1$ if $n=1$) we get, by {prf:ref}`thm-second-fundamental-theorem-of-calculus`,
$$
\int_0^{s_{n-1}}f^{(n)}\bigl(u+s_n(t_n-t_{n-1})\bigr)\,ds_n=\frac{f^{(n-1)}(v)-f^{(n-1)}(u)}{t_n-t_{n-1}}.
$$
In $v$ the node $t_{n-1}$ is replaced by $t_n$. So the induction hypothesis and the recurrence ({prf:ref}`thm-divided-difference-recurrence`), for the order $t_{n-1},t_0,\dots,t_{n-2},t_n$ of the nodes, give
$$
J_n(t_0,\dots,t_n)=\frac{f[t_0,\dots,t_{n-2},t_n]-f[t_0,\dots,t_{n-1}]}{t_n-t_{n-1}}=f[t_0,\dots,t_n].
$$

In particular, this holds for nodes that are different from each other. For these nodes $J_n$ does not depend on their order ({prf:ref}`prop-divided-difference-properties`(1)). They form a dense subset of $I^{n+1}$, and $J_n$ is continuous, so $J_n$
is symmetric on $I^{n+1}$. If the nodes are not all equal, we can therefore arrange them such that $t_{n-1}\ne t_n$, and the claim follows from the first case. If all nodes are equal to $t$, the integrand is the constant $f^{(n)}(t)$, and the integral
of $1$ is $\frac1{n!}$. So $J_n(t,\dots,t)=\frac1{n!}f^{(n)}(t)$, and this is the divided difference ({prf:ref}`prop-divided-difference-properties`(3)).
:::

:::{prf:corollary} Dependence on the nodes
:label: cor-divided-difference-continuity

Let $n\ge0$ and $f\colon I\to\mathbb{R}$.

1. If $f$ is of class $C^n$, then $(t_0,\dots,t_n)\mapsto f[t_0,\dots,t_n]$ is a continuous function on $I^{n+1}$.
1. If $f$ is of class $C^{n+1}$, then the function in (1) has continuous partial derivatives, and
   $$
   \frac{\partial}{\partial t_j}f[t_0,\dots,t_n]=f[t_0,\dots,t_n,t_j]\qquad(0\le j\le n).
   $$
:::

:::{prf:proof}
(1) For $n=0$ this is the continuity of $f$. For $n\ge1$ the integral in {prf:ref}`thm-hermite-genocchi` is continuous in the nodes, because $f^{(n)}$ is uniformly continuous on every compact interval in $I$. (2) We may assume that $j=n$, by the
symmetry of the divided differences. Let $t=t_n$, and let $h\ne0$ with $t+h\in I$. By {prf:ref}`thm-divided-difference-recurrence`, for the nodes $t,t_0,\dots,t_{n-1},t+h$,
$$
\frac{f[t_0,\dots,t_{n-1},t+h]-f[t_0,\dots,t_{n-1},t]}h=f[t,t_0,\dots,t_{n-1},t+h].
$$
By (1) for $n+1$ the right-hand side tends to $f[t_0,\dots,t_{n-1},t,t]$ as $h\to0$, and this limit is a continuous function of the nodes.
:::

(sec-divided-difference-examples)=
## Examples

:::{prf:example} Cubic Hermite interpolation
:label: ex-cubic-hermite-interpolation

Let $a<b$ and $h=b-a$, and let $f\colon[a,b]\to\mathbb{R}$ be differentiable at $a$ and $b$. There is exactly one polynomial $p$ of degree at most $3$ that has the same values and the same first derivatives as $f$ at $a$ and
$b$. Its nodes are $a,a,b,b$. With $\delta=f[a,b]=\frac{f(b)-f(a)}h$ the recurrence gives
$$
\begin{gathered}
f[a,a,b]=\frac{\delta-f'(a)}h,\qquad f[a,b,b]=\frac{f'(b)-\delta}h,\\
f[a,a,b,b]=\frac{f'(a)+f'(b)-2\delta}{h^2},
\end{gathered}
$$
so the Newton form is
$$
p(x)=f(a)+f'(a)\,(x-a)+f[a,a,b]\,(x-a)^2+f[a,a,b,b]\,(x-a)^2(x-b).
$$
For $x=a+sh$ this is
$$
\begin{aligned}
p(a+sh)={}&(1-s)^2(1+2s)\,f(a)+s^2(3-2s)\,f(b)\\
&+s(1-s)^2h\,f'(a)-s^2(1-s)\,h\,f'(b).
\end{aligned}
$$
If $f$ is of class $C^4$ on $[a,b]$, then {prf:ref}`thm-hermite-interpolation-error` and the inequality $(x-a)(b-x)\le\frac{h^2}4$ give
$$
|f(x)-p(x)|=\frac{|f^{(4)}(\xi)|}{24}\,(x-a)^2(b-x)^2\le\frac{h^4}{384}\,\max_{[a,b]}|f^{(4)}|\qquad(a\le x\le b).
$$
:::

:::{prf:example} The function $\frac1{c-x}$
:label: ex-divided-differences-of-a-reciprocal

Let $c\in\mathbb{R}\setminus I$ and $f(x)=\frac1{c-x}$. Then
$$
f[t_0,\dots,t_n]=\prod_{i=0}^n\frac1{c-t_i}
$$
for all $t_0,\dots,t_n\in I$. This is clear for $n=0$. Let $n\ge1$ and $g(x)=c-x$. The divided differences of $g$ of order at least $2$ are $0$, those of order $1$ are $-1$, and $fg=1$. So the Leibniz rule gives
$0=(fg)[t_0,\dots,t_n]=f[t_0,\dots,t_n]\,(c-t_n)-f[t_0,\dots,t_{n-1}]$, and the formula follows by induction. By {prf:ref}`thm-newton-form` the polynomial $p\in\mathcal P_n$ that interpolates $f$ at $(t_0,\dots,t_n)$ satisfies
$$
f(x)-p(x)=\frac1{c-x}\,\prod_{i=0}^n\frac{x-t_i}{c-t_i}\qquad(x\in I).
$$
:::

% history

De Boor's survey tells the history of divided differences (pp. 55–67 of {cite}`deBoor2005`). It associates the notion with Newton, because of a lemma in the third book of his *Principia* of
1687 and of his *Methodus differentialis* of 1711. According to the survey, Ampère spoke in 1826 of an interpolating function, and the English term was first used by de Morgan in 1842, as reported
by Whittaker and others (pp. 66–67 of {cite}`deBoor2005`).

The mean value theorem for nodes with multiplicities is attributed there to a paper of Schwarz of 1881–1882 (p. 61 of {cite}`deBoor2005`). The earliest reference for the Leibniz rule that de Boor gives is the thesis of Popoviciu of 1933; a paper of
Steffensen of 1939 became the standard reference (p. 55 of {cite}`deBoor2005`).

The integral formula goes back to Hermite and Genocchi. Hermite's paper of 1878 on Lagrange's interpolation formula contains a formula of this kind for the error of interpolation at different nodes. In a letter to Hermite that was printed in the
same year, Genocchi gave the formula for divided differences; a paper of his of 1869 has a similar formula for iterated differences of another form (pp. 64–65 of {cite}`deBoor2005`). Atkinson proves the formula for different nodes and
deduces from it that divided differences depend continuously on the nodes (Theorem 3.3 and p. 146 of {cite}`Atkinson1989`).

Powell's book on approximation theory treats divided differences and Hermite interpolation in its fifth chapter, with the theorems on existence and uniqueness, the recurrence, and the Newton form (Chapter 5 of {cite}`Powell1981`). The error formula and
the cubic polynomials of {prf:ref}`ex-cubic-hermite-interpolation` are in Atkinson's book (Section 3.6 of {cite}`Atkinson1989`).

% formalisation-note

The formalisation links on this page point to Mathlib and to the Tau Ceti library. In Mathlib the file `Mathlib/LinearAlgebra/Lagrange.lean` (by Kenny Lau and Wrenna Robson) has the formula for the
coefficient of $x^n$ in the polynomial that interpolates at $n+1$ nodes, and the recurrence for interpolating polynomials, both for different nodes. The Tau Ceti library has Hermite interpolation in `TauCeti/LinearAlgebra/HermiteInterpolation.lean`, its error in
`TauCeti/Analysis/Calculus/HermiteInterpolation.lean`, and Rolle's theorem with multiplicities in `TauCeti/Analysis/Calculus/LocalExtr/Rolle.lean` (all by the Tau Ceti contributors).

Mathlib has the divided difference of order $1$, also for two equal nodes, under the name `dslope` in `Mathlib/Analysis/Calculus/DSlope.lean` (by Yury Kudryashov). The Tau Ceti library has the rule for products, the
continuity in the two nodes, and the Hermite–Genocchi formula for this order in the folder `TauCeti/Analysis/Calculus/DSlope` (by Chris Birkbeck and the Tau Ceti contributors). The same folder has the Newton form for nodes that are all equal,
with iterates of `dslope` as divided differences. Divided differences of every order for entire functions are in `TauCeti/Analysis/Complex/DivByMonic.lean` (by the Tau Ceti contributors). Divided differences of higher order
at arbitrary nodes for functions of a real variable and the Hermite–Genocchi formula for $n\ge2$ were not found in the two libraries at the commits used here.
