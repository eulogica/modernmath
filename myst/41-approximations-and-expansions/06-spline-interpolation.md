(sec-spline-interpolation)=
# Interpolation by splines

Interpolation by splines looks for a spline that has given values at given points. If the points and the knots of the spline interlace in a certain way, there is exactly one such spline. In the most common case
the pieces are cubic polynomials that are joined with continuous first and second derivatives. Among all functions with the given values such a cubic spline has the least mean square of the second derivative. If the
number of points increases, the interpolating cubic splines of a function converge to it under weak conditions, whereas the interpolating polynomials may diverge.

This page contains:

- the Schoenberg–Whitney theorem on the points at which splines can be interpolated ({prf:ref}`thm-schoenberg-whitney`);
- cubic splines with the usual conditions at the end points ({prf:ref}`def-cubic-spline-interpolant`), their existence and uniqueness ({prf:ref}`thm-cubic-spline-interpolation`), and their
   computation ({prf:ref}`prop-cubic-spline-slopes` and {prf:ref}`prop-tridiagonal-elimination`);
- their minimal property ({prf:ref}`thm-cubic-spline-minimal-property`), also for natural splines of higher odd degree ({prf:ref}`thm-natural-splines`);
- error bounds for smooth functions ({prf:ref}`thm-cubic-spline-error`), convergence for continuous functions ({prf:ref}`thm-cubic-spline-convergence`), and interpolation at the integers
   ({prf:ref}`thm-cardinal-cubic-splines`);
- interpolation of points in space by curves ({prf:ref}`def-interpolating-spline-curve`), interpolation by separate polynomials ({prf:ref}`thm-piecewise-polynomial-interpolation`), and Runge's example
   ({prf:ref}`ex-runge`).

**Conventions.** Splines, knot sequences, and the B-splines $N_{i,k}$ of degree $k$ are as on [](#sec-b-splines), and $\mathcal P_k$ is the space of the real polynomials of degree at most $k$. For a function $f$ on $[a,b]$ let
$\|f\|=\sup_{[a,b]}|f|$. In the sections on cubic splines let $n\ge1$ and
$$
a=x_0<x_1<\dots<x_n=b,\quad h_i=x_{i+1}-x_i\ \ (0\le i<n),\quad h=\max_ih_i .
$$
For given real numbers $y_0,\dots,y_n$ let $\delta_i=(y_{i+1}-y_i)/h_i$. The limits of a function $u$ at $x$ from the left and from the right are $u(x-)$ and $u(x+)$.

(sec-schoenberg-whitney)=
## Splines with given values

:::{prf:theorem} Schoenberg–Whitney theorem
:label: thm-schoenberg-whitney

Let $k,n\ge0$, let $t_0\le\dots\le t_{n+k+1}$ be real numbers with $t_i<t_{i+k+1}$ for $0\le i\le n$, and let $x_0<\dots<x_n$ be real numbers. The following are equivalent:

- (a) for all real numbers $y_0,\dots,y_n$ there is exactly one linear combination $s=\sum_{j=0}^nc_jN_{j,k}$ with $s(x_i)=y_i$ for $0\le i\le n$;
- (b) $N_{i,k}(x_i)>0$ for $0\le i\le n$, that is, $t_i<x_i<t_{i+k+1}$, or $x_i=t_i=t_{i+k}$.
:::

:::{prf:proof}
The two forms of (b) are equivalent by {prf:ref}`prop-b-spline-support`. Condition (a) says that the matrix $A=(N_{j,k}(x_i))_{i,j}$ is invertible.

Suppose that $N_{i,k}(x_i)=0$ for some $i$. If $x_i\ge t_{i+k+1}$, then $N_{j,k}(x_l)=0$ for $j\le i\le l$, since $x_l\ge x_i\ge t_{j+k+1}$. So the first $i+1$ columns of $A$ have nonzero entries only in the first $i$ rows, and they are linearly
dependent. Otherwise $x_i\le t_i$. We claim that $N_{j,k}(x_l)=0$ for $l\le i\le j$. This is clear if $x_l<t_j$. If $x_l\ge t_j$, then $x_l=x_i=t_i=t_j$ and $l=i$. If $N_{j,k}(t_j)$ is not $0$, then $t_j=t_{j+k}$. For $j>i$ this gives $t_i=t_{i+k+1}$, which is
excluded, and for $j=i$ it contradicts $N_{i,k}(x_i)=0$. So the first $i+1$ rows of $A$ have nonzero entries only in the first $i$ columns, and they are linearly dependent.

Conversely, let (b) hold, and suppose that $\sum_jN_{j,k}(x_i)\,c_j=0$ for all $i$ with numbers $c_j$ that are not all $0$. Let $s=\sum_jc_jN_{j,k}$. Let $G$ be the union of the open intervals $(t_j,t_{j+k+1})$ with $c_j\neq0$. Its connected components are open intervals. Let
$(\alpha,\beta)$ be one of them, and let $l$ and $m$ be the smallest and the largest index $j$ with $c_j\ne0$ and $(t_j,t_{j+k+1})\subseteq(\alpha,\beta)$. Then $\alpha=t_l$ and $\beta=t_{m+k+1}$, and $s=\sum_{j=l}^mc_jN_{j,k}$ on $(\alpha,\beta)$.

The function $s$ is not identically $0$ on any interval $(t_j,t_{j+1})\subseteq(\alpha,\beta)$ with $t_j<t_{j+1}$: otherwise $c_{j-k}=\dots=c_j=0$ by {prf:ref}`cor-b-spline-smoothness`(1), where $c_i=0$ for $i\notin\{0,\dots,n\}$. Then no interval $(t_i,t_{i+k+1})$ with $c_i\ne0$ contains a point of
$(t_j,t_{j+1})$, but $(t_j,t_{j+1})\subseteq G$. By {prf:ref}`thm-spline-zeros` $s$ has at most $m-l$ zeros in $(\alpha,\beta)$. On the other hand, let $l\le i\le m$. By (b) we have $t_l\le t_i\le x_i<t_{i+k+1}\le t_{m+k+1}$. If $x_i=t_l$, then $x_i=t_i=t_{i+k}$ and $t_l=\dots=t_{i+k}$, so $i=l$ because
$t_l<t_{l+k+1}$. Then $N_{l,k}(x_l)=1$, and all other B-splines vanish at $x_l$ because the sum of all B-splines is $1$ ({prf:ref}`cor-b-spline-partition-of-unity`). So $s(x_l)=c_l\ne0$, a contradiction. Hence the $m-l+1$ points $x_l,\dots,x_m$ are zeros of $s$ in
$(\alpha,\beta)$, a contradiction.
:::

Let the numbers $t_i$ be as in {prf:ref}`thm-curry-schoenberg`, and let $x_0,\dots,x_n\in[a,b]$. Then the theorem describes when there is exactly one spline on $[a,b]$ with the given knots and with the values $y_i$ at $x_i$. If $x_n=b$ and
$t_{n+1}=\dots=t_{n+k+1}=b$, the value of $N_{j,k}$ at $b$ is understood as the limit from the left. This limit is $1$ for $j=n$ ({prf:ref}`prop-b-spline-support`(4)), so it is $0$ for $j<n$. Hence the last row of the matrix is $(0,\dots,0,1)$, and the theorem
for the remaining points $x_0,\dots,x_{n-1}$ and $N_{0,k},\dots,N_{n-1,k}$ shows that the statement remains true with this convention.

:::{prf:example} Interpolation at the averages of knots
:label: ex-greville-points

Let $k\ge1$ and $n\ge k$, let $a=t_0=\dots=t_k$ and $b=t_{n+1}=\dots=t_{n+k+1}$, and let $t_{k+1}\le\dots\le t_n$ be points of $(a,b)$ of which no one appears more than $k$ times. Then the averages $t_i^*=\frac1k(t_{i+1}+\dots+t_{i+k})$ satisfy
$$
a=t_0^*<t_1^*<\dots<t_n^*=b,
$$
because $k(t_{i+1}^*-t_i^*)=t_{i+k+1}-t_{i+1}>0$. For $0<i<n$ the knots $t_i,\dots,t_{i+k}$ are not all equal, and neither are $t_{i+1},\dots,t_{i+k+1}$, so $t_i<t_i^*<t_{i+k+1}$. For $i=0$ we have $N_{0,k}(a)=1$, and $N_{n,k}$ has the limit $1$ at $b$. So for all
$y_0,\dots,y_n$ there is exactly one spline of degree $k$ on $[a,b]$ with these knots that has the value $y_i$ at $t_i^*$ for all $i$.
:::

(sec-cubic-splines)=
## Cubic splines

:::{prf:definition} Interpolating cubic splines
:label: def-cubic-spline-interpolant

Let $y_0,\dots,y_n$ be real numbers. A *cubic spline with the nodes* $x_0,\dots,x_n$ is a function $s\colon[a,b]\to\mathbb{R}$ of class $C^2$ that is equal to a polynomial of degree at most $3$ on every interval $[x_i,x_{i+1}]$. It
*interpolates* the values $y_i$ if $s(x_i)=y_i$ for $0\le i\le n$. An interpolating cubic spline is called

1. *complete* with the slopes $\alpha$ and $\beta$ if $s'(a)=\alpha$ and $s'(b)=\beta$;
1. *natural* if $s''(a)=s''(b)=0$;
1. *periodic* if $y_0=y_n$, $s'(a)=s'(b)$, and $s''(a)=s''(b)$;
1. a spline with the *not-a-knot* condition if $n\ge3$ and $s$ is equal to one polynomial on $[x_0,x_2]$ and to one polynomial on $[x_{n-2},x_n]$.
:::

:::{prf:proposition} Slopes of a cubic spline
:label: prop-cubic-spline-slopes

Let $y_0,\dots,y_n$ and $\sigma_0,\dots,\sigma_n$ be real numbers. Let $u\colon[a,b]\to\mathbb{R}$ be the function of class $C^1$ that is a polynomial of degree at most $3$ on every interval $[x_i,x_{i+1}]$, with $u(x_i)=y_i$ and $u'(x_i)=\sigma_i$ for all $i$. Let
$q_i=\frac1{h_{i-1}}+\frac1{h_i}$ for $1\le i\le n-1$.

1. For $0\le i<n$ and $0\le\theta\le1$
   $$
   \begin{aligned}
   u(x_i+\theta h_i)={}&(1-\theta)^2(1+2\theta)\,y_i+\theta^2(3-2\theta)\,y_{i+1}\\
   &+h_i\,\theta(1-\theta)\,\bigl((1-\theta)\,\sigma_i-\theta\,\sigma_{i+1}\bigr).
   \end{aligned}
   $$
1. For $1\le i\le n-1$
   $$
   \tfrac12\bigl(u''(x_i+)-u''(x_i-)\bigr)=3\Bigl(\frac{\delta_{i-1}}{h_{i-1}}+\frac{\delta_i}{h_i}\Bigr)-\Bigl(\frac{\sigma_{i-1}}{h_{i-1}}+2q_i\sigma_i+\frac{\sigma_{i+1}}{h_i}\Bigr).
   $$
   So $u$ is a cubic spline if and only if the right-hand side is $0$ for $1\le i\le n-1$.
1. Let $\eta\ge0$, and let $e_0,\dots,e_n$ be real numbers with $\bigl|\frac{e_{i-1}}{h_{i-1}}+2q_ie_i+\frac{e_{i+1}}{h_i}\bigr|\le q_i\eta$ for $1\le i\le n-1$. Then $\max_i|e_i|\le\max(|e_0|,|e_n|,\eta)$.
:::

:::{prf:proof}
There is exactly one such function $u$, and (1) holds, by {prf:ref}`ex-cubic-hermite-interpolation`. We compute the second derivatives of the polynomial in (1) at $\theta=0$ and $\theta=1$ and find
$$
u''(x_i+)=\frac{6\delta_i-4\sigma_i-2\sigma_{i+1}}{h_i},\qquad u''(x_{i+1}-)=\frac{-6\delta_i+2\sigma_i+4\sigma_{i+1}}{h_i}.
$$
This gives (2). For (3) let $|e_i|$ be the maximum. If $1\le i\le n-1$, then $2q_i|e_i|\le q_i\eta+q_i|e_i|$, so $|e_i|\le\eta$.
:::

:::{prf:theorem} Existence and uniqueness of interpolating cubic splines
:label: thm-cubic-spline-interpolation

Let $y_0,\dots,y_n$ be real numbers.

1. For all $\alpha,\beta\in\mathbb{R}$ there is exactly one complete cubic spline with the slopes $\alpha$ and $\beta$ that interpolates the values $y_i$.
1. There is exactly one natural cubic spline that interpolates the values $y_i$.
1. If $n\ge2$ and $y_0=y_n$, there is exactly one periodic cubic spline that interpolates the values $y_i$.
1. If $n\ge3$, there is exactly one cubic spline with the not-a-knot condition that interpolates the values $y_i$.
:::

:::{prf:proof}
In the first three cases the spline is determined by its slopes $\sigma_i=s'(x_i)$, and these must satisfy the equations of {prf:ref}`prop-cubic-spline-slopes`(2) with the right-hand side $0$. In each of these equations the coefficient of $\sigma_i$ is twice the sum of the other
two coefficients, which are positive.

(1) Here $\sigma_0=\alpha$ and $\sigma_n=\beta$ are given, and we have $n-1$ equations for $\sigma_1,\dots,\sigma_{n-1}$. The matrix is strictly diagonally dominant, so it is invertible ({prf:ref}`thm-strictly-diagonally-dominant-matrices`(1)). (2) By the formulas for $u''$ in the proof
of that proposition the conditions $s''(a)=0$ and $s''(b)=0$ are
$$
2\sigma_0+\sigma_1=3\delta_0,\qquad\sigma_{n-1}+2\sigma_n=3\delta_{n-1}.
$$
Together with the other equations they form a system of $n+1$ equations for $\sigma_0,\dots,\sigma_n$ with a strictly diagonally dominant matrix. (3) Now $\sigma_n=\sigma_0$, and $s''(a)=s''(b)$ is the equation
$$
\frac{\sigma_{n-1}}{h_{n-1}}+2\Bigl(\frac1{h_{n-1}}+\frac1{h_0}\Bigr)\sigma_0+\frac{\sigma_1}{h_0}=3\Bigl(\frac{\delta_{n-1}}{h_{n-1}}+\frac{\delta_0}{h_0}\Bigr).
$$
We get $n$ equations for $\sigma_0,\dots,\sigma_{n-1}$ with a strictly diagonally dominant matrix. For $n=2$ the two coefficients of the same unknown are added.

(4) The splines with this condition are the splines of degree $3$ on $[a,b]$ with the simple inner knots $x_2,\dots,x_{n-2}$. Let $t_i=x_{i-2}$ for $4\le i\le n$, let $t_3=a$ and $t_{n+1}=b$, and choose $t_0<t_1<t_2<a$ and $b<t_{n+2}<t_{n+3}<t_{n+4}$. By
{prf:ref}`thm-curry-schoenberg` the splines are the linear combinations of $N_{0,3},\dots,N_{n,3}$, which are continuous. We have $t_i<x_i<t_{i+4}$ for $0\le i\le n$: on the left, $t_i\le a$ for $i\le3$ with $t_0<a$, and $t_i=x_{i-2}$ for $4\le i\le n$; on the right, $t_{i+4}=x_{i+2}$
for $i\le n-4$, and $t_{i+4}\ge b$ for $i\ge n-3$ with $t_{n+4}>b$. So the claim follows from {prf:ref}`thm-schoenberg-whitney`.
:::

The systems of equations for complete and for natural splines have tridiagonal matrices. They are solved with a number of operations that is proportional to $n$.

:::{prf:proposition} Elimination for tridiagonal systems
:label: prop-tridiagonal-elimination

Let $m\ge2$, and let $a_i,b_i,c_i,d_i$ be real numbers for $1\le i\le m$, with $a_1=c_m=0$ and $|b_i|>|a_i|+|c_i|$ for all $i$. The system of equations
$$
a_iz_{i-1}+b_iz_i+c_iz_{i+1}=d_i\qquad(1\le i\le m),
$$
in which the terms with $z_0$ and $z_{m+1}$ are omitted, has exactly one solution. It is computed by the recurrences
$$
\beta_i=b_i-a_i\gamma_{i-1},\qquad\gamma_i=\frac{c_i}{\beta_i},\qquad\zeta_i=\frac{d_i-a_i\zeta_{i-1}}{\beta_i}\qquad(i=1,\dots,m)
$$
with $\gamma_0=\zeta_0=0$, followed by $z_m=\zeta_m$ and $z_i=\zeta_i-\gamma_iz_{i+1}$ for $i=m-1,\dots,1$. We have $|\beta_i|>|c_i|$ and $|\gamma_i|<1$ for all $i$. The computation needs at most $5m-4$ multiplications and divisions and at most $3m-3$ subtractions.
:::

:::{prf:proof}
By induction $|\gamma_{i-1}|<1$, so $|\beta_i|\ge|b_i|-|a_i|>|c_i|\ge0$ and $|\gamma_i|<1$. Let $(z_i)$ be a solution. We show by induction that $z_i+\gamma_iz_{i+1}=\zeta_i$ for $1\le i\le m$, where the term with $z_{m+1}$ is omitted. If $z_{i-1}=\zeta_{i-1}-\gamma_{i-1}z_i$, the
equation with the index $i$ becomes $\beta_iz_i+c_iz_{i+1}=d_i-a_i\zeta_{i-1}$, and the claim follows after a division by $\beta_i$. So the solution is unique and given by the recurrences. Conversely, the numbers $z_i$ defined by the recurrences satisfy the equations by the same computation.

For the numbers of operations we omit those with $a_1$, $\gamma_0$, $\zeta_0$, and $c_m$. The numbers $\beta_i$ need $m-1$ multiplications and $m-1$ subtractions, the numbers $\gamma_i$ need $m-1$ divisions, the numbers $\zeta_i$ need $m-1$ multiplications, $m-1$ subtractions, and $m$ divisions, and the last
recurrence needs $m-1$ multiplications and $m-1$ subtractions.
:::

(sec-spline-minimal-property)=
## Minimal properties

:::{prf:theorem} Minimal property of cubic splines
:label: thm-cubic-spline-minimal-property

Let $f\colon[a,b]\to\mathbb{R}$ be of class $C^2$, and let $s$ be a cubic spline with the nodes $x_0,\dots,x_n$ that interpolates the values $f(x_i)$. Suppose that $s$ is complete with the slopes $f'(a)$ and $f'(b)$, or that $s$ is natural, or that $s$ is periodic and
$f'(a)=f'(b)$.

1. We have
   $$
   \int_a^bf''(x)^2\,dx=\int_a^bs''(x)^2\,dx+\int_a^b\bigl(f''(x)-s''(x)\bigr)^2\,dx .
   $$
   So $\int_a^b(s'')^2\le\int_a^b(f'')^2$, and equality holds only if $f=s$.
1. If $s$ is complete, then $\int_a^b(f''-s'')^2\le\int_a^b(f''-u'')^2$ for every cubic spline $u$ with the nodes $x_0,\dots,x_n$.
:::

:::{prf:proof}
Let $g=f-s$. This function vanishes at all nodes. Let $u$ be a cubic spline with these nodes. On the interval $[x_i,x_{i+1}]$ the third derivative of $u$ is a constant $\kappa_i$. Integration by parts ({prf:ref}`thm-integration-by-parts-on-an-interval`) gives
$$
\begin{aligned}
\int_a^bu''g''\,dx&=u''(b)g'(b)-u''(a)g'(a)-\sum_{i=0}^{n-1}\kappa_i\int_{x_i}^{x_{i+1}}g'\,dx\\
&=u''(b)g'(b)-u''(a)g'(a).
\end{aligned}
$$
For a complete spline $s$ we have $g'(a)=g'(b)=0$, so $\int_a^bu''g''=0$ for every $u$. For a natural spline $s$ this holds for $u=s$, because $s''(a)=s''(b)=0$. For a periodic spline $s$ it also holds for $u=s$, because $s''(a)=s''(b)$ and $g'(a)=g'(b)$. In
all cases $\int_a^bs''g''=0$, and $f''=s''+g''$ implies the formula in (1). If equality holds, the continuous function $g''$ is $0$, so $g$ is a polynomial of degree at most $1$ that vanishes at $a$ and $b$, and $g=0$. For (2) we write $f''-u''=g''+(s-u)''$. The integral of the
product of the two summands is $0$, so $\int_a^b(f''-u'')^2=\int_a^b(g'')^2+\int_a^b(s''-u'')^2$.
:::

:::{prf:theorem} Natural splines of odd degree
:label: thm-natural-splines

Let $q\ge1$ and $n+1\ge q$, and let $y_0,\dots,y_n$ be real numbers. A *natural spline of degree $2q-1$* with the nodes $x_0,\dots,x_n$ is a function $s\colon\mathbb{R}\to\mathbb{R}$ of class $C^{2q-2}$ that is equal to a polynomial of degree at most $2q-1$ on every
interval $[x_i,x_{i+1}]$ and to polynomials of degree at most $q-1$ on $(-\infty,x_0]$ and on $[x_n,\infty)$.

1. There is exactly one natural spline $s$ of degree $2q-1$ with these nodes and with $s(x_i)=y_i$ for $0\le i\le n$.
1. Let $[c,d]$ be an interval that contains $[x_0,x_n]$, and let $g\colon[c,d]\to\mathbb{R}$ be of class $C^q$ with $g(x_i)=y_i$ for all $i$. Then
   $$
   \int_c^ds^{(q)}(x)^2\,dx\le\int_c^dg^{(q)}(x)^2\,dx ,
   $$
   and equality holds only if $g=s$ on $[c,d]$.
:::

:::{prf:proof}
For $q=1$ the derivative of $s$ is defined outside the nodes. We first show the following claim. *Let $s$ be a natural spline of degree $2q-1$. Let $v\colon[c,d]\to\mathbb{R}$ be of class $C^{q-1}$, let $v^{(q-1)}$ be continuously differentiable on the closed parts of a
finite division of $[c,d]$, and let $v(x_i)=0$ for all $i$. Then $\int_c^ds^{(q)}v^{(q)}=0$.* Outside $[x_0,x_n]$ we have $s^{(q)}=0$. The derivatives $s^{(q)},\dots,s^{(2q-2)}$ are continuous, so they vanish at $x_0$ and $x_n$. Hence $q-1$ integrations by parts give
$$
\int_c^ds^{(q)}v^{(q)}\,dx=(-1)^{q-1}\int_{x_0}^{x_n}s^{(2q-1)}v'\,dx .
$$
The function $s^{(2q-1)}$ is constant between two neighbouring nodes, and $v$ vanishes at the nodes. So the integral is $0$.

(1) As in the proof of {prf:ref}`thm-truncated-powers`, the functions that satisfy the conditions for a natural spline, but with the degree $2q-1$ in place of $q-1$ on $[x_n,\infty)$, are the functions
$$
s(x)=p(x)+\sum_{j=0}^n\beta_j\,(x-x_j)_+^{2q-1}\qquad(p\in\mathcal P_{q-1},\ \beta_0,\dots,\beta_n\in\mathbb{R}),
$$
and $p$ and the numbers $\beta_j$ are determined by $s$. On $[x_n,\infty)$ the coefficient of $x^{2q-1-r}$ in $\sum_j\beta_j(x-x_j)^{2q-1}$ is $(-1)^r\binom{2q-1}r\sum_j\beta_jx_j^r$. So $s$ is a natural spline if and only if $\sum_j\beta_jx_j^r=0$ for $0\le r\le q-1$. Together with
$s(x_i)=y_i$ these are $q+n+1$ linear equations for $q+n+1$ unknown numbers. It suffices to show that $0$ is the only solution if all $y_i$ are $0$ ({prf:ref}`cor-injective-surjective`). In this case the claim for $v=s$ gives $\int_{x_0}^{x_n}(s^{(q)})^2=0$. So $s^{(q)}=0$ outside
the nodes. As $s^{(q-1)}$ is continuous, $s$ is a polynomial of degree at most $q-1$ with at least $q$ zeros, and $s=0$.

(2) The function $v=g-s$ satisfies the assumptions of the claim. Hence $\int_c^d(g^{(q)})^2=\int_c^d(s^{(q)})^2+\int_c^d(v^{(q)})^2$. If equality holds, then $v$ is a polynomial of degree at most $q-1$ with at least $q$ zeros as before, so $v=0$.
:::

For $q=2$ the restrictions of these functions to $[a,b]$ are the natural cubic splines of {prf:ref}`def-cubic-spline-interpolant`.

(sec-cubic-spline-error)=
## Error and convergence

:::{prf:theorem} Error of complete cubic splines
:label: thm-cubic-spline-error

Let $f\colon[a,b]\to\mathbb{R}$ be of class $C^4$, and let $s$ be the complete cubic spline with the nodes $x_0,\dots,x_n$ and the slopes $f'(a)$ and $f'(b)$ that interpolates the values $f(x_i)$. Then
$$
\|f-s\|\le\frac5{384}\,h^4\,\|f^{(4)}\|,\qquad|f'(x_i)-s'(x_i)|\le\frac1{24}\,h^3\,\|f^{(4)}\|\quad(0\le i\le n).
$$
:::

:::{prf:proof}
Let $M=\|f^{(4)}\|$, and let $u$ be the function of {prf:ref}`prop-cubic-spline-slopes` with $y_i=f(x_i)$ and $\sigma_i=f'(x_i)$. Then $|f-u|\le\frac1{384}h^4M$ by {prf:ref}`ex-cubic-hermite-interpolation`.

We compare the second derivatives of $u$ and $f$ at the nodes. Let $z=x_i$ and $w=x_{i+1}$, let $p$ be the polynomial that is equal to $u$ on $[z,w]$, and let $\hat p(x)=p(x)+f[z,z,w,w,z]\,(x-z)^2(x-w)^2$. By {prf:ref}`thm-newton-form` $\hat p$ interpolates $f$ at the nodes $z,z,w,w,z$, so
$\hat p''(z)=f''(z)$. Hence $f''(z)-u''(z+)=2h_i^2f[z,z,w,w,z]$, and $|f''(z)-u''(z+)|\le\frac1{12}h_i^2M$ by {prf:ref}`thm-divided-difference-mean-value`. In the same way $|f''(x_i)-u''(x_i-)|\le\frac1{12}h_{i-1}^2M$ for $i\ge1$.

Let $e_i=s'(x_i)-f'(x_i)$. Then $e_0=e_n=0$. We subtract the equations of {prf:ref}`prop-cubic-spline-slopes`(2) for $s$ and for $u$, and get for $1\le i\le n-1$
$$
\Bigl|\frac{e_{i-1}}{h_{i-1}}+2q_ie_i+\frac{e_{i+1}}{h_i}\Bigr|=\tfrac12\,\bigl|u''(x_i+)-u''(x_i-)\bigr|\le\frac{h_{i-1}^2+h_i^2}{24}\,M .
$$
Since $h_{i-1}^2+h_i^2\le h(h_{i-1}+h_i)=h\,h_{i-1}h_iq_i\le h^3q_i$, part (3) of that proposition gives $|e_i|\le\frac1{24}h^3M$ for all $i$. This is the second inequality. By part (1) of the proposition, applied to $s$ and $u$, we have for $x=x_i+\theta h_i$
$$
|s(x)-u(x)|=h_i\,\theta(1-\theta)\,\bigl|(1-\theta)e_i-\theta e_{i+1}\bigr|\le\frac h4\cdot\frac{h^3M}{24}=\frac4{384}\,h^4M .
$$
The first inequality follows, because $|f-s|\le|f-u|+|u-s|$.
:::

:::{prf:theorem} Convergence for continuous functions
:label: thm-cubic-spline-convergence

Let $f\colon[a,b]\to\mathbb{R}$ be continuous, let $\omega_f$ be its modulus of continuity, and let $\rho=h/\min_ih_i$. Let $s$ be the natural cubic spline with the nodes $x_0,\dots,x_n$ that interpolates the values $f(x_i)$, or let $n\ge2$ and $f(a)=f(b)$, and let $s$ be the periodic one. Then
$$
\|f-s\|\le\bigl(1+\tfrac34\,\rho\bigr)\,\omega_f(h).
$$
In particular, the splines for a sequence of divisions of $[a,b]$ converge uniformly to $f$ if $h$ tends to $0$ and the ratios $\rho$ remain bounded.
:::

:::{prf:proof}
Let $\sigma_i=s'(x_i)$ and $D=\max_i|\delta_i|$. Then $D\le\omega_f(h)/\min_ih_i=\rho\,\omega_f(h)/h$. We show that $|\sigma_i|\le3D$ for all $i$. The right-hand sides of the equations in {prf:ref}`prop-cubic-spline-slopes`(2) have absolute values at most $3Dq_i$. So by part (3) of this proposition it
suffices to consider $\sigma_0$ and $\sigma_n$, if one of them has the largest absolute value among all $\sigma_i$. For a natural spline $2\sigma_0+\sigma_1=3\delta_0$, so $2|\sigma_0|\le3D+|\sigma_0|$ in the first case, and the second case is similar. For a periodic spline $\sigma_0=\sigma_n$, and the last
equation in the proof of {prf:ref}`thm-cubic-spline-interpolation` gives $|\sigma_0|\le3D$ in the same way.

Let $x=x_i+\theta h_i$ with $0\le\theta\le1$. The numbers $(1-\theta)^2(1+2\theta)$ and $\theta^2(3-2\theta)$ are at least $0$, and their sum is $1$. So part (1) of the proposition gives
$$
\begin{aligned}
|f(x)-s(x)|&\le\max\bigl(|f(x)-f(x_i)|,|f(x)-f(x_{i+1})|\bigr)+\tfrac34\,hD\\
&\le\omega_f(h)+\tfrac34\,\rho\,\omega_f(h).
\end{aligned}
$$
The last claim follows because $\omega_f(h)\to0$ as $h\to0$ ({prf:ref}`lem-modulus-of-continuity`(1)).
:::

:::{prf:theorem} Cubic splines with nodes at the integers
:label: thm-cardinal-cubic-splines

Let $\mu=\sqrt3-2$, so that $|\mu|=0.267\ldots$, and let $\mathcal C$ be the space of the functions $s\colon\mathbb{R}\to\mathbb{R}$ of class $C^2$ that are equal to a polynomial of degree at most $3$ on $[i,i+1]$ for every $i\in\mathbb{Z}$.

1. For every bounded family $(y_i)_{i\in\mathbb{Z}}$ of real numbers there is exactly one bounded function $s\in\mathcal C$ with $s(i)=y_i$ for all $i\in\mathbb{Z}$.
1. Let $L$ be this function for $y_0=1$ and $y_i=0$ for $i\ne0$. Then $L'(0)=0$, and $L'(i)=3\mu^i$ and $L'(-i)=-3\mu^i$ for $i\ge1$. For $i\ge1$ and $i\le|x|\le i+1$ we have $|L(x)|\le\frac34|\mu|^i$.
1. The function in (1) is $s(x)=\sum_{j\in\mathbb{Z}}y_jL(x-j)$. It satisfies $\sup|s|\le\frac{1+3\sqrt3}4\,\sup_i|y_i|$, and the constant is the best possible.
:::

:::{prf:proof}
By {prf:ref}`prop-cubic-spline-slopes`, for unit intervals, a function $s\in\mathcal C$ with the values $y_i$ corresponds to a family of slopes $\sigma_i=s'(i)$ with
$$
\sigma_{i-1}+4\sigma_i+\sigma_{i+1}=3(y_{i+1}-y_{i-1})\qquad(i\in\mathbb{Z}).
$$
If the values and the slopes are bounded, then $s$ is bounded, by part (1) of that proposition. Conversely, if $|s|\le K$, then at $\theta=\frac13$ and $\theta=\frac23$ the numbers $\frac23\sigma_i-\frac13\sigma_{i+1}$ and $\frac13\sigma_i-\frac23\sigma_{i+1}$ are bounded by a multiple of $K$, so the slopes
are bounded.

(1) The numbers $\mu$ and $\mu^{-1}=-\sqrt3-2$ are the zeros of $X^2+4X+1$. If all $y_i$ are $0$, then $\sigma_i=A\mu^i+B\mu^{-i}$ with constants $A$ and $B$, which are determined by $\sigma_0$ and $\sigma_1$. This is bounded only for $A=B=0$. So there is at most one bounded function. For the existence let
$d_i=3(y_{i+1}-y_{i-1})$ and
$$
\sigma_i=\frac1{2\sqrt3}\sum_{j\in\mathbb{Z}}\mu^{|i-j|}\,d_j .
$$
The series converges, and it is bounded in $i$. For $g_i=\frac1{2\sqrt3}\mu^{|i|}$ we have $g_{i-1}+4g_i+g_{i+1}=0$ for $i\ne0$ and $4g_0+2g_1=\frac{4+2\mu}{2\sqrt3}=1$. So the numbers $\sigma_i$ satisfy the equations.

(2) Here $d_{-1}=3$, $d_1=-3$, and the other $d_j$ are $0$. So $\sigma_0=0$, and for $i\ge1$
$$
\sigma_i=\frac{\sqrt3}2\bigl(\mu^{i+1}-\mu^{i-1}\bigr)=\frac{\sqrt3}2\,\mu^{i-1}(\mu^2-1)=3\mu^i,
$$
since $\mu^2-1=6-4\sqrt3=2\sqrt3\,\mu$. The function $x\mapsto L(-x)$ has the same values at the integers, so it is $L$, and $\sigma_{-i}=-\sigma_i$. For $x=i+\theta$ with $i\ge1$ and $0\le\theta\le1$
$$
L(x)=\theta(1-\theta)\,\bigl((1-\theta)\,3\mu^i-\theta\,3\mu^{i+1}\bigr),
$$
and the bound follows from $\theta(1-\theta)\le\frac14$.

(3) By (2) the series converges uniformly on bounded sets together with its first two derivatives, because on each unit interval it is a series of polynomials of degree at most $3$. Its sum belongs to $\mathcal C$, is bounded, and has the values $y_i$. For the bound it suffices to consider $0\le x\le1$, since the
integers can be shifted. Since $\mu<0$, the last formula shows that $L(x)$ has the sign $(-1)^i$ for $i<|x|<i+1$ if $i\ge1$. On $[0,1]$ we have $L(x)=(1-x)^2(1+2x)-3\mu x^2(1-x)\ge0$. So for $0<x<1$ the number $L(x-j)$ has the sign $(-1)^j$ for $j\le0$ and $(-1)^{j-1}$ for $j\ge1$. Hence
$\sum_j|L(x-j)|=s_0(x)$, where $s_0$ is the function for the values $y_j=(-1)^j$ for $j\le0$ and $y_j=(-1)^{j-1}$ for $j\ge1$. Then $s_0(0)=s_0(1)=1$ and
$$
s_0'(0)=\sum_{j\in\mathbb{Z}}y_jL'(-j)=6\sum_{i\ge1}|\mu|^i=\frac{6|\mu|}{1-|\mu|}=3(\sqrt3-1),
$$
and $s_0'(1)=-s_0'(0)$ because $s_0(1-x)=s_0(x)$. So $s_0(x)=1+3(\sqrt3-1)\,x(1-x)$ on $[0,1]$. The maximum is $s_0(\frac12)=1+\frac34(\sqrt3-1)=\frac{1+3\sqrt3}4$, and it is attained for the bounded values $y_j=\pm1$.
:::

So a change of one value $y_j$ changes the spline at the distance $r$ from the point $j$ only by an amount that decreases exponentially with $r$.

(sec-interpolating-spline-curves)=
## Curves through given points

:::{prf:definition} Interpolating spline curves
:label: def-interpolating-spline-curve

Let $P_0,\dots,P_n$ be points in $\mathbb{R}^d$ with $P_i\ne P_{i+1}$ for $0\le i<n$, and let $0\le e\le1$. The parameters $u_0<\dots<u_n$ are defined by
$$
u_0=0,\qquad u_{i+1}=u_i+|P_{i+1}-P_i|^e\quad(0\le i<n).
$$
For $e=0$ they are called *uniform*, for $e=1$ they are given by the *chord lengths*, and for $e=\frac12$ they are called *centripetal*. The *interpolating natural cubic spline curve* is the curve $\gamma\colon[u_0,u_n]\to\mathbb{R}^d$ whose coordinates are the
natural cubic splines with the nodes $u_i$ that interpolate the coordinates of the points $P_i$. So $\gamma(u_i)=P_i$. Complete, periodic, and not-a-knot spline curves are defined in the same way.
:::

The curve $\gamma$ is of class $C^2$ as a function of the parameter. Its form depends on the choice of the parameters. It minimises $\int|\gamma''(u)|^2du$ among all curves of class $C^2$ on $[u_0,u_n]$ with these values at the parameters $u_i$, by
{prf:ref}`thm-cubic-spline-minimal-property`(1) for each coordinate.

(sec-piecewise-interpolation)=
## Separate polynomials, and Runge's example

:::{prf:theorem} Piecewise interpolation
:label: thm-piecewise-polynomial-interpolation

Let $f\colon[a,b]\to\mathbb{R}$.

1. Let $m\ge1$, let $f$ be of class $C^{m+1}$, and let $p\colon[a,b]\to\mathbb{R}$ be the function that is equal, on every interval $[x_i,x_{i+1}]$, to the polynomial of degree at most $m$ with the values of $f$ at the $m+1$ points $x_i+\frac jmh_i$, $0\le j\le m$. Then $p$ is
   continuous, and
   $$
   \|f-p\|\le\frac1{4(m+1)}\Bigl(\frac hm\Bigr)^{m+1}\|f^{(m+1)}\|.
   $$
   For $m=1$ this is $\|f-p\|\le\frac18h^2\|f''\|$.
1. Let $f$ be of class $C^4$, and let $u\colon[a,b]\to\mathbb{R}$ be the function that is equal, on every interval $[x_i,x_{i+1}]$, to the polynomial of degree at most $3$ with the values and the first derivatives of $f$ at $x_i$ and $x_{i+1}$. Then $u$ is of class $C^1$, and
   $\|f-u\|\le\frac1{384}h^4\|f^{(4)}\|$.
:::

:::{prf:proof}
(2) is contained in {prf:ref}`ex-cubic-hermite-interpolation`. (1) The function $p$ is continuous because neighbouring polynomials have the same value at the common end point. Let $x=x_i+\theta\frac{h_i}m$ with $0\le\theta\le m$. By {prf:ref}`thm-interpolation-error`
$$
|f(x)-p(x)|\le\frac{\|f^{(m+1)}\|}{(m+1)!}\Bigl(\frac hm\Bigr)^{m+1}\prod_{j=0}^m|\theta-j| .
$$
It suffices to show that the last product is at most $\frac{m!}4$. Let $l\le\theta\le l+1$ with $0\le l\le m-1$. Then $|\theta-l|\,|\theta-l-1|\le\frac14$, $\prod_{j<l}|\theta-j|\le(l+1)!$, and $\prod_{j>l+1}|\theta-j|\le(m-l)!$. Finally,
$(l+1)!\,(m-l)!=(m+1)!\,\binom{m+1}{l+1}^{-1}\le m!$, because $1\le l+1\le m$.
:::

:::{prf:example} Runge's example
:label: ex-runge

Let $f(x)=\frac1{1+x^2}$ on $[-5,5]$. For an odd number $n$ let $p_n\in\mathcal P_n$ be the polynomial with the values of $f$ at the $n+1$ equally spaced points $-5+\frac{10}ni$, $0\le i\le n$. Let $z_1<\dots<z_r=5$ be the positive ones, so $r=\frac{n+1}2$ and $z_j=\frac5n(2j-1)$. Then
$$
f(x)-p_n(x)=\frac1{1+x^2}\,\prod_{j=1}^r\frac{z_j^2-x^2}{1+z_j^2}.
$$
Indeed, let $W(x)$ be the product. Since $W$ is a polynomial in $x^2$ of degree $r$ with the value $1$ at $x^2=-1$, the function $\frac{1-W(x)}{1+x^2}$ is a polynomial of degree at most $2r-2=n-1$. It has the values of $f$ at the given points, so it is $p_n$.

At $x=5-\frac5n=\frac5n(2r-2)$, the midpoint between the last two points, we have
$$
\prod_{j=1}^r|z_j^2-x^2|=\Bigl(\frac5n\Bigr)^{2r}\prod_{j=1}^r|2j-2r+1|\,(2j+2r-3)=\Bigl(\frac5n\Bigr)^{n+1}\,1\cdot3\cdots(2n-1),
$$
because the first factors are $1,1,3,\dots,2r-3$ and the second ones are $2r-1,2r+1,\dots,4r-3=2n-1$. By Stirling's formula the logarithm of this number, divided by $n$, tends to $\log10-1$. The points $z_j$ are the midpoints of intervals of the length $\frac{10}n$, so
$$
\frac1n\sum_{j=1}^r\log(1+z_j^2)\to\frac1{10}\int_0^5\log(1+y^2)\,dy=\tfrac12\log26-1+\tfrac15\arctan5 .
$$
Hence $\frac1n\log|f(x)-p_n(x)|\to\log10-\frac12\log26-\frac15\arctan5=0.398\ldots$ at these points. So $\max_{[-5,5]}|f-p_n|$ tends to infinity exponentially for odd $n\to\infty$, although $f$ is smooth and all $p_n$ interpolate $f$.

For the complete cubic splines $s_n$ with the same nodes and the slopes $f'(\pm5)$, {prf:ref}`thm-cubic-spline-error` gives
$$
|f(x)-s_n(x)|\le\frac5{384}\cdot24\,h^4=\frac5{16}\,h^4,\qquad h=\frac{10}n,
$$
because $f(x)=\frac1{2i}\bigl(\frac1{x-i}-\frac1{x+i}\bigr)$ implies $|f^{(4)}(x)|\le\frac{4!}{|x-i|^5}\le24$.
:::

% history

The conditions for interpolation in {prf:ref}`thm-schoenberg-whitney` are due to Schoenberg and Whitney, according to Powell (p. 322 of {cite}`Powell1981`; {cite}`SchoenbergWhitney1953`). Powell proves the theorem for simple knots (Theorem 19.4 of {cite}`Powell1981`), and a draft of a book by Lyche and Mørken has a proof
for knots with multiplicities (Theorem 10.6 of {cite}`LycheMorken2026`). De Boor states it for knots with multiplicities, refers to a paper of 1976 for an elementary proof, and remarks that the original theorem is about truncated powers and not about
B-splines (Theorem XIII.1, p. 200 of {cite}`deBoor1978`).

The minimal property of the cubic splines is due to Holladay, and Schoenberg generalised it to natural splines of higher degree, according to Powell (p. 323 of {cite}`Powell1981`; {cite}`Holladay1957`). The books of de Boor, Atkinson, and Powell have proofs
(pp. 64–67 of {cite}`deBoor1978`; p. 170 of {cite}`Atkinson1989`; Section 23.2 of {cite}`Powell1981`). De Boor also proves that the second derivative of the complete spline is the best approximation of $f''$ in the mean square by continuous functions that are
linear between the nodes, which is part (2) of {prf:ref}`thm-cubic-spline-minimal-property` (Corollary 2, p. 67 of {cite}`deBoor1978`).

Atkinson states the error bound with the constant $\frac5{384}$, and further bounds for the derivatives, and refers to a book of de Boor of 1978 for proofs (Theorem 3.4 of {cite}`Atkinson1989`). That book proves the bound with $\frac1{16}$ in place of $\frac5{384}$. It attributes
the constant $\frac5{384}$ to a paper of Hall of 1968, and the proof that this constant is the best possible one to a paper of Hall and Meyer of 1976, and it has the proof of the bound as an exercise with hints
(Corollary 3 and (6), p. 68, and Problem 2, p. 70 of {cite}`deBoor1978`). For equal distances the constant was found by Hall and by Schultz, according to Powell, who also computes the
spline for the nodes at the integers and its norm (p. 323 and pp. 216–218 of {cite}`Powell1981`). According to Powell, Marsden showed that the interpolation operator of cubic splines is unbounded
for unevenly spaced points (p. 321 of {cite}`Powell1981`). The bound of {prf:ref}`thm-cubic-spline-convergence` depends on the ratio $\rho$ of the distances.

Atkinson attributes the example of the function $\frac1{1+x^2}$ to Runge. He reports that the interpolating polynomials diverge for $3.64<|x|<5$, and he refers to a book of Isaacson and Keller for the proof (pp. 158–159 of {cite}`Atkinson1989`). Buss describes the interpolation of points by spline curves
with parameters given by the chord lengths (Section VIII.13 of {cite}`Buss2003`). Lyche and Mørken compare uniform, chord length, and centripetal parameters (Section 6.2.4 of {cite}`LycheMorken2026`).

% formalisation-note

The formalisation links on this page point to Mathlib and to the Tau Ceti library. Mathlib has the theorem that strictly diagonally dominant matrices are invertible, in `Mathlib/LinearAlgebra/Matrix/Gershgorin.lean` (by Xavier Roblot). The Tau Ceti library has formulas for the
error of interpolation at different points and of Hermite interpolation, in the files `TauCeti/Analysis/Polynomial/InterpolationError.lean` and `TauCeti/Analysis/Calculus/HermiteInterpolation.lean`, and Runge's example, with a formula for the error and a bound from below for the product in it, in the folder
`TauCeti/Analysis/Polynomial/Runge` (all by the Tau Ceti contributors). Interpolation by splines, the Schoenberg–Whitney theorem, and the
elimination for tridiagonal systems were not found in Mathlib or in the Tau Ceti library at the commits used here.
