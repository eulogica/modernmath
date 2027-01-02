(sec-b-splines)=
# B-splines

A spline of degree $k$ is a function on an interval that consists of polynomials of degree at most $k$, which are joined smoothly at given points, the knots. The B-splines are the splines with the smallest
supports. They are positive between the first and the last of their $k+2$ knots, they vanish elsewhere, their sum is $1$, and they form a basis of the space of splines. So a spline is
described by its coefficients in this basis. These coefficients can be computed by simple recurrences, and the graph of the spline follows them closely.

This page contains:

- the space of splines with given knots and its basis of truncated powers ({prf:ref}`thm-truncated-powers`);
- the B-splines, defined by a recurrence ({prf:ref}`def-b-spline`), their supports ({prf:ref}`prop-b-spline-support`), and Marsden's identity ({prf:ref}`thm-marsden-identity`), which writes polynomials
   as linear combinations of B-splines;
- the theorem that the B-splines are a basis ({prf:ref}`thm-curry-schoenberg`), with their smoothness ({prf:ref}`cor-b-spline-smoothness`), derivatives, and integrals ({prf:ref}`thm-b-spline-derivative`);
- B-splines as divided differences and as kernels in integral formulas ({prf:ref}`thm-b-splines-as-divided-differences`);
- the insertion of a knot ({prf:ref}`thm-knot-insertion`), and its consequences for the sign changes ({prf:ref}`thm-spline-sign-changes`) and the zeros ({prf:ref}`thm-spline-zeros`) of a spline;
- the Bernstein polynomials ({prf:ref}`ex-bernstein-polynomials-as-b-splines`) and the splines with the integers as knots ({prf:ref}`ex-cardinal-b-splines`).

**Conventions.** Let $k\ge0$ be an integer, the degree. The number $k+1$ is called the order. The space $\mathcal P_k$ of the polynomials of degree at most $k$, functions of class $C^k$, and divided differences
$f[t_0,\dots,t_n]$ are as on [](#sec-divided-differences). For $\xi,x\in\mathbb{R}$ and $r\ge0$ let $(x-\xi)_+^r=(x-\xi)^r$ if $x\ge\xi$, and $(x-\xi)_+^r=0$ if $x<\xi$. A sum over an empty set of indices is $0$, and an empty product is
$1$.

(sec-spaces-of-splines)=
## Spaces of splines

:::{prf:definition} Splines
:label: def-spline

Let $a<b$, let $a<\xi_1<\dots<\xi_r<b$ with $r\ge0$, and let $m_1,\dots,m_r$ be integers with $1\le m_j\le k+1$. Let $\xi_0=a$ and $\xi_{r+1}=b$. A *spline of degree $k$* on $[a,b]$ with the inner knots $\xi_j$ of the multiplicities
$m_j$ is a function $s\colon[a,b]\to\mathbb{R}$ with the following properties.

1. On each of the intervals $[\xi_0,\xi_1),\dots,[\xi_{r-1},\xi_r)$ and on $[\xi_r,b]$ the function $s$ is equal to a polynomial of degree at most $k$.
1. If $m_j\le k$, then $s$ is $k-m_j$ times continuously differentiable near $\xi_j$.

These functions form a real vector space.
:::

If all multiplicities are $1$ and $k\ge1$, then the splines are the functions of class $C^{k-1}$ that consist of polynomials of degree at most $k$. An inner knot of multiplicity $k+1$ allows a jump.

:::{prf:theorem} Dimension and truncated powers
:label: thm-truncated-powers

The space of the splines in {prf:ref}`def-spline` has the dimension $k+1+m_1+\dots+m_r$. A basis consists of the functions
$$
(x-a)^l\quad(0\le l\le k)\qquad\text{and}\qquad(x-\xi_j)_+^{k-l}\quad(1\le j\le r,\ 0\le l<m_j).
$$
:::

:::{prf:proof}
The functions belong to the space, because $(x-\xi_j)_+^{k-l}$ has continuous derivatives of the orders less than $k-l$, and $k-l>k-m_j$. Let $s$ be a spline, and let $p_j\in\mathcal P_k$ be the polynomial with $s=p_j$
between $\xi_j$ and $\xi_{j+1}$. For $1\le j\le r$ the derivatives of $p_j-p_{j-1}$ of the orders $0,\dots,k-m_j$ vanish at $\xi_j$ by condition (2). So the Taylor expansion at $\xi_j$ ({prf:ref}`prop-taylor-polynomial-derivatives`(1)) has
the form $p_j-p_{j-1}=\sum_{l=0}^{m_j-1}c_{j,l}(x-\xi_j)^{k-l}$. Hence
$$
s=p_0+\sum_{j=1}^r\sum_{l=0}^{m_j-1}c_{j,l}\,(x-\xi_j)_+^{k-l},
$$
and $p_0$ is a linear combination of the powers of $x-a$. Conversely, if such a sum is $0$, then $p_0=0$, because the other terms vanish on $[a,\xi_1)$. Then $\sum_lc_{1,l}(x-\xi_1)^{k-l}$ vanishes between $\xi_1$ and $\xi_2$, so
$c_{1,l}=0$ for all $l$, and so on. So the functions are linearly independent.
:::

All truncated powers whose knots lie to the left of a point contribute to the value of a spline at this point. The B-splines are splines with small supports, so that only $k+1$ of them contribute at a given point.

(sec-b-splines-definition)=
## B-splines

:::{prf:definition} B-splines
:label: def-b-spline

A *knot sequence* is a family $t=(t_i)_{i\in\mathbb{Z}}$ of real numbers with $t_i\le t_{i+1}$ for all $i$, with $t_i\to\infty$ as $i\to\infty$, and with $t_i\to-\infty$ as $i\to-\infty$. The *B-splines* for $t$ are the functions
$N_{i,k}\colon\mathbb{R}\to\mathbb{R}$, for $i\in\mathbb{Z}$ and $k\ge0$, that are defined by $N_{i,0}(x)=1$ if $t_i\le x<t_{i+1}$, $N_{i,0}(x)=0$ otherwise, and
$$
N_{i,k}(x)=\frac{x-t_i}{t_{i+k}-t_i}\,N_{i,k-1}(x)+\frac{t_{i+k+1}-x}{t_{i+k+1}-t_{i+1}}\,N_{i+1,k-1}(x)\qquad(k\ge1).
$$
A term in which the denominator is $0$ is replaced by $0$. The function $N_{i,k}$ is the B-spline of degree $k$ with the knots $t_i,\dots,t_{i+k+1}$.
:::

The function $N_{i,k}$ depends only on the numbers $t_i,\dots,t_{i+k+1}$. So it is also defined for a finite sequence $t_0\le\dots\le t_m$ and $0\le i\le m-k-1$: the sequence is extended in any way to a knot sequence,
for example by $t_{-r}=t_0-r$ and $t_{m+r}=t_m+r$ for $r\ge1$.

:::{prf:proposition} Supports and signs
:label: prop-b-spline-support

Let $t$ be a knot sequence and $i\in\mathbb{Z}$.

1. On every interval $[t_j,t_{j+1})$ the function $N_{i,k}$ is equal to a polynomial of degree at most $k$. In particular, $N_{i,k}$ is continuous from the right.
1. We have $N_{i,k}(x)=0$ if $x<t_i$ or $x\ge t_{i+k+1}$, and $N_{i,k}(x)>0$ if $t_i<x<t_{i+k+1}$.
1. If $t_i=t_{i+k}<t_{i+k+1}$, then $N_{i,k}(t_i)=1$. If $t_i<t_{i+k}$, then $N_{i,k}(t_i)=0$.
1. If $t_i<t_{i+1}=t_{i+k+1}$, then $N_{i,k}(x)=\bigl(\frac{x-t_i}{t_{i+1}-t_i}\bigr)^k$ for $t_i\le x<t_{i+1}$. In particular, $N_{i,k}(x)\to1$ as $x\to t_{i+1}$ from the left.
:::

:::{prf:proof}
We use induction on $k$. For $k=0$ all claims are clear. Let $k\ge1$. Part (1) and the first claim of (2) follow from the recurrence. (3) If $t_i=t_{i+k}$, the first term of the recurrence is $0$. If moreover $t_{i+k}<t_{i+k+1}$, the second
term has at $x=t_i=t_{i+1}$ the value $N_{i+1,k-1}(t_{i+1})$, which is $1$ by the induction hypothesis. If $t_i<t_{i+k}$, the first term vanishes at $x=t_i$. The second one also vanishes there: this is clear if
$t_i<t_{i+1}$, and if $t_i=t_{i+1}$, then $t_{i+1}<t_{i+k}$, and $N_{i+1,k-1}(t_{i+1})=0$ by the induction hypothesis.

(2) Let $t_i<x<t_{i+k+1}$. By the induction hypothesis both terms are at least $0$. The first one is positive if $x<t_{i+k}$, and the second one is positive if $x>t_{i+1}$. Otherwise $t_{i+k}\le x\le t_{i+1}$, so
$x=t_{i+1}=t_{i+k}<t_{i+k+1}$. Then the second term is $N_{i+1,k-1}(t_{i+1})=1$ by (3). (4) The second term of the recurrence is $0$ because $t_{i+1}=t_{i+k+1}$, and $t_{i+k}=t_{i+1}$. So the claim follows by induction.
:::

So on a nonempty interval $[t_j,t_{j+1})$ only the $k+1$ B-splines $N_{j-k,k},\dots,N_{j,k}$ are different from $0$. If $t_i=t_{i+k+1}$, then $N_{i,k}=0$. For every family $(c_i)_{i\in\mathbb{Z}}$ of real numbers the sum $\sum_ic_iN_{i,k}$ is
defined, since only finitely many terms are not $0$ on a bounded set.

:::{prf:theorem} Marsden's identity
:label: thm-marsden-identity

Let $t$ be a knot sequence, and let $\psi_{i,k}(y)=\prod_{r=1}^k(y-t_{i+r})$. For all $x,y\in\mathbb{R}$
$$
(y-x)^k=\sum_{i\in\mathbb{Z}}\psi_{i,k}(y)\,N_{i,k}(x).
$$
:::

:::{prf:proof}
For $k=0$ the claim is that $\sum_iN_{i,0}=1$, which is clear. Let $k\ge1$, and let $\omega_i(x)=\frac{x-t_i}{t_{i+k}-t_i}$ if $t_i<t_{i+k}$, and $\omega_i(x)=0$ otherwise. If $N_{i+1,k-1}\ne0$, the second factor in the recurrence is
$1-\omega_{i+1}(x)$. So
$$
\sum_i\psi_{i,k}(y)N_{i,k}(x)=\sum_i\bigl(\omega_i(x)\,\psi_{i,k}(y)+(1-\omega_i(x))\,\psi_{i-1,k}(y)\bigr)N_{i,k-1}(x).
$$
We have $\psi_{i,k}(y)=(y-t_{i+k})\,\psi_{i,k-1}(y)$ and $\psi_{i-1,k}(y)=(y-t_i)\,\psi_{i,k-1}(y)$. For $t_i<t_{i+k}$ the factor of $N_{i,k-1}(x)$ is therefore
$$
\bigl(y-t_i-\omega_i(x)(t_{i+k}-t_i)\bigr)\,\psi_{i,k-1}(y)=(y-x)\,\psi_{i,k-1}(y),
$$
and for $t_i=t_{i+k}$ we have $N_{i,k-1}=0$. So the sum is $(y-x)\sum_i\psi_{i,k-1}(y)N_{i,k-1}(x)$, and this is $(y-x)^k$ by induction.
:::

:::{prf:corollary} Partition of unity and averages of knots
:label: cor-b-spline-partition-of-unity

Let $t$ be a knot sequence. Then $\sum_iN_{i,k}(x)=1$ for all $x\in\mathbb{R}$. If $k\ge1$, then
$$
\sum_{i\in\mathbb{Z}}t_i^*\,N_{i,k}(x)=x\qquad\text{with}\quad t_i^*=\frac{t_{i+1}+\dots+t_{i+k}}k.
$$
:::

:::{prf:proof}
We compare the coefficients of $y^k$ and of $y^{k-1}$ in {prf:ref}`thm-marsden-identity`. The coefficient of $y^{k-1}$ is $-kx$ on the left and $-\sum_i(t_{i+1}+\dots+t_{i+k})N_{i,k}(x)$ on the right.
:::

(sec-b-spline-basis)=
## The basis of B-splines

:::{prf:theorem} Curry–Schoenberg theorem
:label: thm-curry-schoenberg

Let $n\ge k$, and let $t_0\le t_1\le\dots\le t_{n+k+1}$ be real numbers with
$$
a=t_k<t_{k+1},\qquad t_n<t_{n+1}=b,
$$
such that no number appears more than $k+1$ times among $t_{k+1},\dots,t_n$. Let $\xi_1<\dots<\xi_r$ be the different numbers among $t_{k+1},\dots,t_n$, and let $m_j$ be the number of times that $\xi_j$ appears. Then the restrictions of
$N_{0,k},\dots,N_{n,k}$ to $[a,b)$ are a basis of the space of the restrictions to $[a,b)$ of the splines of degree $k$ on $[a,b]$ with the inner knots $\xi_j$ of the multiplicities $m_j$.
:::

:::{prf:proof}
A spline is determined by its restriction to $[a,b)$. So the space has the dimension $k+1+(n-k)=n+1$ by {prf:ref}`thm-truncated-powers`. It suffices to show that the $n+1$ functions $N_{i,k}$ with $0\le i\le n$ generate a space
that contains the basis of that theorem. For $x\in[a,b)$ only these indices contribute to Marsden's identity, by {prf:ref}`prop-b-spline-support`(2).

If we compare the coefficients of the powers of $y$ in this identity, we find that every power $x^l$ with $0\le l\le k$ is on $[a,b)$ a linear combination of $N_{0,k},\dots,N_{n,k}$. So this holds for every polynomial in $\mathcal P_k$.

Let $\xi=\xi_j$, $m=m_j$, and $0\le l<m$. We take the derivative of order $l$ with respect to $y$ at $y=\xi$ and get
$$
\frac{k!}{(k-l)!}\,(\xi-x)^{k-l}=\sum_{i=0}^n\psi_{i,k}^{(l)}(\xi)\,N_{i,k}(x)\qquad(a\le x<b).
$$
Let $g(x)$ be the sum of the terms with $t_i\ge\xi$. If $x<\xi$, then these terms are $0$, so $g(x)=0$. Let $x\ge\xi$, and let $i$ be an index with $t_i<\xi$ and $N_{i,k}(x)\ne0$. Then $t_{i+k+1}>x\ge\xi$. So all $m$ knots that are equal
to $\xi$ are among $t_{i+1},\dots,t_{i+k}$. Therefore $\psi_{i,k}$ is divisible by $(y-\xi)^m$, and $\psi_{i,k}^{(l)}(\xi)=0$. Hence $g(x)=\frac{k!}{(k-l)!}(\xi-x)^{k-l}$ for $x\ge\xi$. So $(x-\xi)_+^{k-l}$ is a multiple of $g$, which is a
linear combination of B-splines.
:::

On the closed interval $[a,b]$ the value of $N_{i,k}$ at $b$ is therefore understood as the limit from the left, if one works with splines on $[a,b]$. With this convention $N_{0,k},\dots,N_{n,k}$ are a basis of the space of the splines on
$[a,b]$. The first $k$ and the last $k$ of the numbers $t_i$ can be chosen freely outside $(a,b)$, for example all equal to $a$ and $b$.

:::{prf:corollary} Local basis and smoothness
:label: cor-b-spline-smoothness

Let $t$ be a knot sequence.

1. If $t_j<t_{j+1}$, then the restrictions of $N_{j-k,k},\dots,N_{j,k}$ to $[t_j,t_{j+1})$ are a basis of the space of the restrictions of the polynomials in $\mathcal P_k$.
1. Let the number $z$ appear exactly $m$ times among $t_i,\dots,t_{i+k+1}$, with $1\le m\le k$. Then $N_{i,k}$ is $k-m$ times continuously differentiable near $z$.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-curry-schoenberg` for the numbers $t_{j-k},\dots,t_{j+k+1}$, with $n=k$ and without inner knots. (2) If $t_i=t_{i+k+1}$, then $m=k+2$, which is excluded. So $t_i<t_{i+k+1}$. The function $N_{i,k}$ does not change if we replace the
other knots by $t_{i-r}=t_i-r$ and $t_{i+k+1+r}=t_{i+k+1}+r$ for $r\ge1$. We apply {prf:ref}`thm-curry-schoenberg` with $a=t_{i-1}$ and $b=t_{i+k+2}$, so that the inner knots are $t_i,\dots,t_{i+k+1}$. No number appears more than $k+1$ times among them. So
$N_{i,k}$ is a spline on $[a,b]$ in the sense of {prf:ref}`def-spline`, and $z$ is an inner knot of the multiplicity $m$.
:::

:::{prf:theorem} Derivatives and integrals
:label: thm-b-spline-derivative

Let $t$ be a knot sequence.

1. Let $k\ge1$, let $(c_i)_{i\in\mathbb{Z}}$ be real numbers, and let $s=\sum_ic_iN_{i,k}$. The derivative of $s$ from the right is
   $$
   s'_+=\sum_{i\in\mathbb{Z}}k\,\frac{c_i-c_{i-1}}{t_{i+k}-t_i}\,N_{i,k-1},
   $$
   where terms with the denominator $0$ are replaced by $0$. In particular,
   $$
   (N_{i,k})'_+=\frac k{t_{i+k}-t_i}\,N_{i,k-1}-\frac k{t_{i+k+1}-t_{i+1}}\,N_{i+1,k-1}.
   $$
1. For $k\ge0$ we have $\displaystyle\int_{\mathbb{R}}N_{i,k}(x)\,dx=\frac{t_{i+k+1}-t_i}{k+1}$.
:::

:::{prf:proof}
(1) Let $t_j<t_{j+1}$. On $[t_j,t_{j+1})$ both sides depend only on $c_{j-k},\dots,c_j$, and they are linear in these numbers. By {prf:ref}`cor-b-spline-smoothness`(1) the restriction of $s$ determines these coefficients, and it can be
every polynomial in $\mathcal P_k$. The polynomials $x\mapsto(y-x)^k$ with $y\in\mathbb{R}$ generate $\mathcal P_k$, because the coefficients of the powers of $y$ in a polynomial are linear combinations of its values. So it suffices to consider
$s(x)=(y-x)^k$, and then $c_i=\psi_{i,k}(y)$ by {prf:ref}`thm-marsden-identity`. If $t_i<t_{i+k}$, then
$$
k\,\frac{\psi_{i,k}(y)-\psi_{i-1,k}(y)}{t_{i+k}-t_i}=k\,\frac{(y-t_{i+k})-(y-t_i)}{t_{i+k}-t_i}\,\psi_{i,k-1}(y)=-k\,\psi_{i,k-1}(y).
$$
So the right-hand side is $-k\sum_i\psi_{i,k-1}(y)N_{i,k-1}(x)=-k(y-x)^{k-1}$, and this is the derivative of $s$.

(2) If $t_i=t_{i+k+1}$, both sides are $0$. Otherwise we may replace the other knots by $t_{i-r}=t_i-r$ and $t_{i+k+1+r}=t_{i+k+1}+r$ for $r\ge1$. Let $s=\sum_{r\ge i}N_{r,k+1}$. By (1), for the degree $k+1$,
$$
s'_+=\frac{k+1}{t_{i+k+1}-t_i}\,N_{i,k}.
$$
No knot appears more than $k+1$ times, so $s$ is continuous by {prf:ref}`cor-b-spline-smoothness`(2). For $x<t_i$ we have $s(x)=0$. For $x\ge t_{i+k+1}$ only the functions $N_{r,k+1}$ with $r\ge i$ are different from $0$ at $x$, so $s(x)=1$ by
{prf:ref}`cor-b-spline-partition-of-unity`. The claim follows from {prf:ref}`thm-second-fundamental-theorem-of-calculus`.
:::

:::{prf:theorem} B-splines as divided differences and as kernels
:label: thm-b-splines-as-divided-differences

Let $\alpha=t_i$ and $\beta=t_{i+k+1}$ be the first and the last knot of $N_{i,k}$, and let $\alpha<\beta$.

1. For $x\in\mathbb{R}$ let $g_x(y)=(y-x)^k$ if $y>x$, and $g_x(y)=0$ if $y\le x$. If $x$ is not one of the numbers $t_i,\dots,t_{i+k+1}$, then
   $$
   N_{i,k}(x)=(\beta-\alpha)\;g_x[t_i,\dots,t_{i+k+1}].
   $$
1. For every function $f\colon[\alpha,\beta]\to\mathbb{R}$ of class $C^{k+1}$
   $$
   f[t_i,\dots,t_{i+k+1}]=\frac1{k!\,(\beta-\alpha)}\int_\alpha^\beta N_{i,k}(x)\,f^{(k+1)}(x)\,dx .
   $$
:::

:::{prf:proof}
(1) Near every knot the function $g_x$ is a polynomial of degree at most $k$, so its divided difference is defined. We use induction on $k$. For $k=0$ the right-hand side is $g_x(\beta)-g_x(\alpha)$, which is $1$ if $\alpha<x<\beta$, and $0$ if $x<\alpha$ or
$x>\beta$. Let $k\ge1$, and let $h$ be the function $g_x$ for the degree $k-1$. Then $g_x(y)=(y-x)\,h(y)$. By the Leibniz rule ({prf:ref}`thm-divided-difference-leibniz`)
$$
g_x[t_i,\dots,t_{i+k+1}]=(\alpha-x)\,h[t_i,\dots,t_{i+k+1}]+h[t_{i+1},\dots,t_{i+k+1}],
$$
since the divided differences of $y-x$ of order at least $2$ are $0$. We multiply by $\beta-\alpha$ and use the recurrence $(\beta-\alpha)\,h[t_i,\dots,t_{i+k+1}]=h[t_{i+1},\dots,t_{i+k+1}]-h[t_i,\dots,t_{i+k}]$. This gives
$$
(\beta-\alpha)\,g_x[t_i,\dots,t_{i+k+1}]=(x-\alpha)\,h[t_i,\dots,t_{i+k}]+(\beta-x)\,h[t_{i+1},\dots,t_{i+k+1}].
$$
If $t_i<t_{i+k}$, then $h[t_i,\dots,t_{i+k}]=\frac1{t_{i+k}-t_i}N_{i,k-1}(x)$ by the induction hypothesis. If $t_i=t_{i+k}$, then $h[t_i,\dots,t_{i+k}]=\frac1{k!}h^{(k)}(t_i)=0$, because $h$ is a polynomial of degree at most $k-1$ near $t_i$. The same holds for the
second term. So the right-hand side is the right-hand side of the recurrence for $N_{i,k}(x)$.

(2) For $y\in[\alpha,\beta]$ the function $u\mapsto T_{k,u}f(y)$ has the derivative $\frac{(y-u)^k}{k!}f^{(k+1)}(u)$ ({prf:ref}`prop-taylor-polynomial-derivatives`(2)). We integrate it from $\alpha$ to $y$ and get
$$
f(y)=T_{k,\alpha}f(y)+R(y),\qquad R(y)=\frac1{k!}\int_\alpha^y(y-x)^k\,f^{(k+1)}(x)\,dx .
$$
The divided difference of $T_{k,\alpha}f$ of order $k+1$ is $0$. For $0\le j\le k$ we have
$$
R^{(j)}(y)=\frac1{k!}\int_\alpha^\beta g_x^{(j)}(y)\,f^{(k+1)}(x)\,dx,
$$
where $g_x^{(j)}(y)=\frac{k!}{(k-j)!}(y-x)^{k-j}$ for $x<y$ and $g_x^{(j)}(y)=0$ for $x>y$; this follows by induction on $j$, since the integrand for the order $j<k$ vanishes at $x=y$. The divided difference is a fixed linear combination of derivatives of
orders at most $k$ at the knots ({prf:ref}`prop-divided-difference-properties`(1)). So we may apply it under the integral, and
$$
f[t_i,\dots,t_{i+k+1}]=\frac1{k!}\int_\alpha^\beta g_x[t_i,\dots,t_{i+k+1}]\,f^{(k+1)}(x)\,dx .
$$
By (1) this is the claim.
:::

By {prf:ref}`thm-b-spline-derivative`(2) the function $\frac{k+1}{\beta-\alpha}N_{i,k}$ is a probability density. So part (2) says that $(k+1)!\,f[t_i,\dots,t_{i+k+1}]$ is a mean value of the derivative $f^{(k+1)}$ with this
density. This refines {prf:ref}`thm-divided-difference-mean-value`.

(sec-knot-insertion)=
## Insertion of a knot, sign changes, and zeros

:::{prf:theorem} Insertion of a knot
:label: thm-knot-insertion

Let $t$ be a knot sequence, let $z\in\mathbb{R}$, and let $j$ be the index with $t_j\le z<t_{j+1}$. Let $t'$ be the knot sequence with $t'_i=t_i$ for $i\le j$, $t'_{j+1}=z$, and $t'_i=t_{i-1}$ for $i\ge j+2$, and let $N'_{i,k}$ be its B-splines. Let
$$
\omega_i=\begin{cases}1&\text{if }i\le j-k,\\[2pt]\dfrac{z-t_i}{t_{i+k}-t_i}&\text{if }j-k<i\le j,\\[2pt]0&\text{if }i>j.\end{cases}
$$
Then $0\le\omega_i\le1$ for all $i$, and for every family $(c_i)_{i\in\mathbb{Z}}$ of real numbers
$$
\sum_{i\in\mathbb{Z}}c_i\,N_{i,k}=\sum_{i\in\mathbb{Z}}c'_i\,N'_{i,k}\qquad\text{with}\quad c'_i=(1-\omega_i)\,c_{i-1}+\omega_i\,c_i .
$$
:::

:::{prf:proof}
For $j-k<i\le j$ we have $t_i\le t_j\le z<t_{j+1}\le t_{i+k}$, so $0\le\omega_i<1$. The claim is equivalent to
$$
N_{i,k}=\omega_i\,N'_{i,k}+(1-\omega_{i+1})\,N'_{i+1,k}\qquad(i\in\mathbb{Z}).
$$
If $i<j-k$, then $\omega_i=\omega_{i+1}=1$, and $N_{i,k}=N'_{i,k}$ since the knots are the same. If $i>j$, then $\omega_i=\omega_{i+1}=0$, and $N_{i,k}=N'_{i+1,k}$. Let $j-k\le i\le j$, and let $\alpha=t_i$ and $\beta=t_{i+k+1}$. Then $\alpha\le z<\beta$. Both sides are continuous from the
right, so it suffices to consider numbers $x$ that are different from $z$ and from all knots.

Let $U$ be the sequence of the $k+3$ numbers $t_i,\dots,t_{i+k+1},z$, and let $g=g_x$ be as in {prf:ref}`thm-b-splines-as-divided-differences`(1). We write $g[U]$ for the divided difference, and $g[U\setminus u]$ if one entry equal to $u$ is left out. By
{prf:ref}`thm-divided-difference-recurrence`
$$
(z-\alpha)\,g[U]=g[U\setminus\alpha]-g[U\setminus z],\qquad(\beta-z)\,g[U]=g[U\setminus z]-g[U\setminus\beta];
$$
the first equation is trivial if $z=\alpha$. We multiply the first equation by $\beta-z$ and the second one by $z-\alpha$, and compare. This gives
$$
N_{i,k}(x)=(\beta-\alpha)\,g[U\setminus z]=(z-\alpha)\,g[U\setminus\beta]+(\beta-z)\,g[U\setminus\alpha].
$$
The entries of $U\setminus\beta$ are the knots of $N'_{i,k}$. If $i>j-k$, the largest of them is $t_{i+k}$, so $(z-\alpha)\,g[U\setminus\beta]=\omega_iN'_{i,k}(x)$. If $i=j-k$, then $t_{i+k}=t_j\le z$, so the largest is $z$, and for $\alpha<z$ we get
$(z-\alpha)\,g[U\setminus\beta]=N'_{i,k}(x)=\omega_iN'_{i,k}(x)$. For $\alpha=z$ all these knots are equal, and both sides are $0$. The entries of $U\setminus\alpha$ are the knots of $N'_{i+1,k}$. If $i<j$, the smallest of them is $t_{i+1}\le z$, so
$(\beta-z)\,g[U\setminus\alpha]=\frac{\beta-z}{\beta-t_{i+1}}N'_{i+1,k}(x)=(1-\omega_{i+1})N'_{i+1,k}(x)$. If $i=j$, the smallest is $z$, and $(\beta-z)\,g[U\setminus\alpha]=N'_{i+1,k}(x)=(1-\omega_{i+1})N'_{i+1,k}(x)$.
:::

:::{prf:definition} Number of sign changes
:label: def-number-of-sign-changes

For real numbers $v_1,\dots,v_r$ let $S^-(v_1,\dots,v_r)$ be the number of the pairs of neighbours with different signs in the sequence that remains if all zeros are left out. For a family $(c_i)$ whose index set is a set of integers, and for a function
$s\colon X\to\mathbb{R}$ on a set $X\subseteq\mathbb{R}$, let $S^-(c)$ and $S^-(s)$ be the suprema of the numbers $S^-(c_{i_1},\dots,c_{i_r})$ with $i_1<\dots<i_r$ and of the numbers $S^-(s(x_1),\dots,s(x_r))$ with $x_1<\dots<x_r$ in $X$. They
are integers or $\infty$, and they are called the *number of sign changes* of $c$ and of $s$.
:::

:::{prf:theorem} Sign changes of a spline
:label: thm-spline-sign-changes

Let $t$ be a knot sequence, let $c=(c_i)_{i\in\mathbb{Z}}$ be real numbers, and let $s=\sum_ic_iN_{i,k}$. Then $S^-(s)\le S^-(c)$.
:::

:::{prf:proof}
We first show that the insertion of a knot does not increase the number of sign changes of the coefficients. In {prf:ref}`thm-knot-insertion` the number $c'_i$ lies between $c_{i-1}$ and $c_i$. If we insert it between them, the number of sign changes
of the sequence remains the same. So the sequence $\dots,c_{i-1},c'_i,c_i,c'_{i+1},\dots$ has as many sign changes as $c$, and the sequence $c'$, which is a part of it, has at most as many.

Let $x_1<\dots<x_r$ be real numbers. We insert each of them as a knot until it appears at least $\max(k,1)$ times. Let $t^*$ be the knot sequence that we obtain, with the B-splines $N^*_{i,k}$, and let $c^*$ be the coefficients of $s$. Let $x$ be one of
the numbers $x_1,\dots,x_r$, and let $j$ be the index with $t^*_j\le x<t^*_{j+1}$. Then $t^*_j=x$. We claim that $N^*_{j-k,k}(x)=1$. This is {prf:ref}`prop-b-spline-support`(3) if $t^*_{j-k}=x$. Otherwise $k\ge1$ and $t^*_{j-k}<x=t^*_{j-k+1}=\dots=t^*_j$. Then
$N^*_{i,k}(x)=0$ for $j-k<i\le j$ by the same proposition, because $t^*_i=x<t^*_{i+k}$, and the claim holds because the sum of all B-splines is $1$ ({prf:ref}`cor-b-spline-partition-of-unity`). Since no B-spline is negative, all others vanish at $x$, so $s(x)=c^*_{j-k}$. The
index $j$ is larger for a larger point $x$. Hence $S^-(s(x_1),\dots,s(x_r))\le S^-(c^*)\le S^-(c)$.
:::

:::{prf:theorem} Zeros of a spline
:label: thm-spline-zeros

Let $t$ be a knot sequence, let $l\le m$, let $c_l,\dots,c_m$ be real numbers, and let $s=\sum_{i=l}^mc_iN_{i,k}$. Suppose that $s$ is not identically $0$ on any of the intervals $(t_j,t_{j+1})$ with $t_l\le t_j<t_{j+1}\le t_{m+k+1}$, and that there is
such an interval. Then $s$ has at most $m-l$ different zeros in the open interval $(t_l,t_{m+k+1})$.
:::

:::{prf:proof}
Let $e=\sum_{i=l}^mN_{i,k}$. We show that $e(x)>0$ for $t_l<x<t_{m+k+1}$. Let $j$ be the index with $t_j\le x<t_{j+1}$. Then $j\le m+k$. If $t_{j-k}=x$, then $l<j-k\le m$, and $N_{j-k,k}(x)=1$ by {prf:ref}`prop-b-spline-support`(3).
Otherwise $t_{j-k}<x$. Let $i_0\ge j-k$ be the largest index with $t_{i_0}<x$. For $j-k\le i\le i_0$ we have $t_i<x<t_{i+k+1}$, so $N_{i,k}(x)>0$. Since $l\le i_0$, $j-k\le m$, and $l\le m$, one of these indices lies between $l$ and $m$.

Let $z_1<\dots<z_r$ be zeros of $s$ in $(t_l,t_{m+k+1})$. On each interval between two neighbouring knots $s$ is a polynomial that is not $0$, so it has only finitely many zeros there. Hence there are points $y_0<z_1<y_1<\dots<z_r<y_r$ in $(t_l,t_{m+k+1})$ with
$s(y_i)\ne0$ for all $i$. Let $\varepsilon>0$ be so small that $\varepsilon e(y_i)<|s(y_i)|$ for all $i$. Then the functions $s+\varepsilon e$ and $s-\varepsilon e$ have at $y_i$ the same sign as $s$. At all points $z_i$ the first one is positive, and the second one
is negative. Let $p$, $q$, and $u$ be the numbers of the indices $i\in\{1,\dots,r\}$ for which $s(y_{i-1})$ and $s(y_i)$ are both positive, both negative, and of different signs. At the points $y_0,z_1,y_1,\dots,z_r,y_r$ the function $s-\varepsilon e$ has
at least $2p+u$ sign changes, and $s+\varepsilon e$ has at least $2q+u$. The larger of these two numbers is at least $p+q+u=r$. On the other hand, the coefficients $c_i\pm\varepsilon$ with $l\le i\le m$ of these functions have at most $m-l$ sign changes. So
$r\le m-l$ by {prf:ref}`thm-spline-sign-changes`.
:::

(sec-b-spline-examples)=
## Examples

:::{prf:example} Bernstein polynomials
:label: ex-bernstein-polynomials-as-b-splines

Let $t_0=\dots=t_k=0$ and $t_{k+1}=\dots=t_{2k+1}=1$. Then
$$
N_{i,k}(x)=\binom kix^i(1-x)^{k-i}\qquad(0\le i\le k,\ 0\le x<1).
$$
Among the numbers $t_{i+1},\dots,t_{i+k}$ there are $k-i$ zeros and $i$ ones, so $\psi_{i,k}(y)=y^{k-i}(y-1)^i$. Since $y-x=(1-x)y+x(y-1)$, the binomial theorem gives
$$
(y-x)^k=\sum_{i=0}^k\binom kix^i(1-x)^{k-i}\,\psi_{i,k}(y).
$$
The polynomials $\psi_{0,k},\dots,\psi_{k,k}$ are linearly independent: if $\sum_ia_iy^{k-i}(y-1)^i=0$, then the polynomial $\sum_ia_iX^i$ vanishes at all numbers $X=\frac{y-1}y$ with $y\ne0$. So the comparison with {prf:ref}`thm-marsden-identity` proves the formula. For
$k\ge1$ these functions are the Bernstein polynomials $b_{k,i}$ of {prf:ref}`def-bernstein-polynomials`.
:::

:::{prf:example} Splines with the integers as knots
:label: ex-cardinal-b-splines

Let $t_i=i$ for all $i\in\mathbb{Z}$, and let $M_k=N_{0,k}$. The definition shows that $N_{i,k}(x)=M_k(x-i)$ and
$$
M_k(x)=\frac xk\,M_{k-1}(x)+\frac{k+1-x}k\,M_{k-1}(x-1)\qquad(k\ge1).
$$
The function $M_k$ is of class $C^{k-1}$ for $k\ge1$, it is positive on $(0,k+1)$ and vanishes elsewhere, and its integral is $1$. By {prf:ref}`thm-b-spline-derivative`(1) its derivative from the right is $M_{k-1}(x)-M_{k-1}(x-1)$. The function
$x\mapsto\int_{x-1}^xM_{k-1}(u)\,du$ has the same derivative from the right. Both functions are continuous, and they vanish for $x\le0$. Hence
$$
M_k(x)=\int_{x-1}^xM_{k-1}(u)\,du=\int_{\mathbb{R}}M_0(x-u)\,M_{k-1}(u)\,du ,
$$
so $M_k$ is the convolution of $k+1$ copies of the characteristic function $M_0$ of $[0,1)$; the second integral is unchanged if the value of $M_0$ at the end points is changed. For example, $M_1(x)=1-|x-1|$ for $0\le x\le2$. The values of $M_2$ and $M_3$ at the integers
between $0$ and $k+1$ are
$$
M_2(1)=M_2(2)=\tfrac12,\qquad M_3(1)=M_3(3)=\tfrac16,\quad M_3(2)=\tfrac23 .
$$
There is also the formula
$$
M_k(x)=\frac1{k!}\sum_{r=0}^{k+1}(-1)^r\binom{k+1}r(x-r)_+^k .
$$
It holds for all $x$ that are not integers by {prf:ref}`thm-b-splines-as-divided-differences`(1) and {prf:ref}`prop-divided-difference-properties`(4): with $h_x(y)=(x-y)_+^k$ we have $g_x(y)=(y-x)^k-(-1)^kh_x(y)$ for $y\neq x$. The divided difference of order $k+1$ of the polynomial
$(y-x)^k$ is $0$, and the product of the numbers $r-j$ for $0\le j\le k+1$ with $j\ne r$ is $(-1)^{k+1-r}\,r!\,(k+1-r)!$. For integers $x$ it follows by continuity from the right.
:::

% history

The basis theorem is in a paper of Curry and Schoenberg of 1966, according to Powell, who refers to it for the theory of B-splines as a basis and for the theorem that relates divided differences to integrals with B-splines
(pp. 322–323 of {cite}`Powell1981`; {cite}`CurrySchoenberg1966`). De Boor's survey of divided differences names earlier papers of Popoviciu, Tchakaloff, and Favard of the years 1933 to 1940 in which these kernels appear
(p. 62 of {cite}`deBoor2005`). The letter B stands for “basis”, according to Agoston, who refers to Schoenberg (p. 408 of {cite}`Agoston2005`).

The recurrence was proposed for computations by de Boor and by Cox in papers of 1972 (p. 322 of {cite}`Powell1981`; {cite}`deBoor1972`; {cite}`Cox1972`). In a book of 1978 de Boor defines the B-splines by divided differences, deduces the recurrence from the
Leibniz rule, and remarks that it could also serve as the definition (p. 108 and pp. 130–131 of {cite}`deBoor1978`). The book proves the basis theorem for knots with multiplicities (Theorem IX.1, pp. 113–117 of {cite}`deBoor1978`), and it states the bound for the
sign changes with references for the proof (Corollary XI.4, p. 157 of {cite}`deBoor1978`). In an article of 1993 de Boor takes it as the definition, and he deduces the other
properties from an identity of Marsden (Sections 2 to 6 of {cite}`deBoor1993`; {cite}`Marsden1970`). With divided differences as the definition, the recurrence follows from the Leibniz rule, as in an exercise of Powell's book (Exercise 19.7 of {cite}`Powell1981`). The books of
Powell, of Buss, and of Agoston have the theory with proofs or as a tool for computer graphics (Chapters 19 to 22 of {cite}`Powell1981`; Chapter VIII of {cite}`Buss2003`; Section 11.5 of {cite}`Agoston2005`).

The insertion of a knot in this form is attributed to Boehm by Buss and by Agoston (p. 223 of {cite}`Buss2003`; p. 429 of {cite}`Agoston2005`; {cite}`Boehm1980`). De Boor derives the bound for the sign changes from it (Theorem 13 of {cite}`deBoor1993`). A bound for the number of zeros that counts them with their multiplicities is in a draft of
a book by Lyche and Mørken (Theorem 10.5 of {cite}`LycheMorken2026`); Powell has the bound for simple knots, and he attributes a stronger form to Schumaker (Theorem 19.1 and p. 322 of {cite}`Powell1981`).

% formalisation-note

The formalisation links on this page point to Mathlib and to the Tau Ceti library. Mathlib defines the number of sign changes of a finite list in `Mathlib/Data/List/SignVariations.lean` (by Tomaz Mascarenhas). The Tau Ceti library
has the functions $M_k$ of {prf:ref}`ex-cardinal-b-splines` as densities of sums of independent random variables that are uniformly distributed on $(0,1]$, with their formula in terms of truncated powers, in
`TauCeti/Probability/Distributions/IrwinHall/PDF.lean` (by Codex), and a multiple of the B-spline of degree $1$ with three knots $a<c<b$ as the density of the triangular distribution, in
`TauCeti/Probability/Distributions/Triangular/Basic.lean` (by the Tau Ceti contributors). Spaces of splines, B-splines of every degree with arbitrary knots, and Marsden's identity were not found in the two libraries at the commits used here.
The Bernstein polynomials of {prf:ref}`ex-bernstein-polynomials-as-b-splines` are in `Mathlib/RingTheory/Polynomial/Bernstein.lean` (by
Kim Morrison).
