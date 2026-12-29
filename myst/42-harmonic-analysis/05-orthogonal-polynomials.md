(sec-orthogonal-polynomials)=
# Orthogonal polynomials

Orthogonal polynomials are obtained from the powers of a real variable by the Gram–Schmidt process in the Hilbert space of square integrable functions of a measure on the real line. They satisfy a recurrence with three terms, all their zeros are real and simple, and the zeros of two consecutive ones separate each other. The best approximation of a function by polynomials in the mean square is a partial sum of its expansion in orthogonal polynomials. The Legendre polynomials, the Chebyshev polynomials, the Hermite polynomials, and the Laguerre polynomials are the examples with the simplest weights on a bounded interval, on the line, and on a half-line.

This page contains:

* the definition ({prf:ref}`def-orthogonal-polynomials`), existence and uniqueness ({prf:ref}`thm-existence-orthogonal-polynomials`), and the extremal property ({prf:ref}`prop-extremal-property-orthogonal-polynomials`);
* the three-term recurrence ({prf:ref}`thm-three-term-recurrence`) and the case of an even weight ({prf:ref}`prop-orthogonal-polynomials-even-weight`);
* the Christoffel–Darboux formula ({prf:ref}`thm-christoffel-darboux`);
* the zeros ({prf:ref}`thm-zeros-orthogonal-polynomials` and {prf:ref}`thm-interlacing-orthogonal-polynomials`), also as eigenvalues of a Jacobi matrix ({prf:ref}`prop-jacobi-matrix-orthogonal-polynomials`);
* completeness for measures with exponentially small tails ({prf:ref}`thm-completeness-orthogonal-polynomials`);
* the Legendre polynomials, the Chebyshev polynomials, the Hermite polynomials, and the Laguerre polynomials ({prf:ref}`thm-legendre-polynomials` to {prf:ref}`thm-laguerre-polynomials`).

**Conventions.** Throughout, $\mu$ is a measure on the Borel sets of $\mathbb{R}$ with $\int|x|^n\,d\mu(x)<\infty$ for all $n\ge0$, and $\mu(\mathbb{R}\setminus F)>0$ for every finite set $F$. We write $\langle f,g\rangle=\int f\bar g\,d\mu$ for the inner product of $L^2(\mu)$ and $\|f\|$ for the norm ({prf:ref}`def-lebesgue-space`). For $n\ge0$ let $\mathcal{P}_n$ be the space of the polynomials of degree at most $n$ with complex coefficients, and let $\mathcal{P}_{-1}=\{0\}$. All polynomials belong to $L^2(\mu)$. A polynomial $p\ne0$ has only finitely many zeros, so $\|p\|>0$. We write $x$ also for the polynomial $x\mapsto x$. A polynomial is *monic* if its leading coefficient is $1$. Let $I$ be the smallest closed interval in $\mathbb{R}$, bounded or not, with $\mu(\mathbb{R}\setminus I)=0$. It has more than one point. A *weight* on an interval is a nonnegative measurable function $w$ there, and it stands for the measure $w(x)\,dx$.

## Existence and the extremal property

:::{prf:definition} Orthogonal polynomials
:label: def-orthogonal-polynomials

A sequence $(q_n)_{n\ge0}$ of polynomials is a *sequence of orthogonal polynomials* for $\mu$ if $q_n$ has the degree $n$ for every $n\ge0$ and $\langle q_n,q_k\rangle=0$ for $n\ne k$. It is *orthonormal* if moreover $\|q_n\|=1$ for every $n$.
:::

:::{prf:theorem} Existence and uniqueness
:label: thm-existence-orthogonal-polynomials

1. There is exactly one sequence $(p_n)$ of monic orthogonal polynomials for $\mu$. The coefficients of $p_n$ are real. There is exactly one orthonormal sequence $(\varphi_n)$ of orthogonal polynomials with positive leading coefficients, and $\varphi_n=p_n/\|p_n\|$.
1. Let $(q_n)$ be a sequence of orthogonal polynomials for $\mu$, and let $n\ge0$. Then $q_0,\dots,q_n$ is a basis of $\mathcal{P}_n$, and $\langle q_n,r\rangle=0$ for all $r\in\mathcal{P}_{n-1}$.
1. Let $n\ge0$ and $q\in\mathcal{P}_n$. If $\langle q,r\rangle=0$ for all $r\in\mathcal{P}_{n-1}$, then $q=cp_n$ with a number $c\in\mathbb{C}$.

:::

:::{prf:proof}
(2) Polynomials $q_0,\dots,q_n$ of the degrees $0,\dots,n$ form a basis of $\mathcal{P}_n$. So $r\in\mathcal{P}_{n-1}$ is a linear combination of $q_0,\dots,q_{n-1}$, which are orthogonal to $q_n$.

(1) *Existence.* The powers $1,x,x^2,\dots$ are linearly independent in $L^2(\mu)$, because no polynomial $p\ne0$ has the norm $0$. The Gram–Schmidt process ({prf:ref}`thm-gram-schmidt`) gives pairwise orthogonal $p_n\ne0$ such that $p_n-x^n$ is a linear combination of $p_0,\dots,p_{n-1}$, and these polynomials span $\mathcal{P}_{n-1}$. So $p_n$ is monic of degree $n$. The coefficients of the linear combination are quotients of integrals of real polynomials, by induction, so $p_n$ is real.

(3) By (2) we have $q=\sum_{k\le n}c_kp_k$. For $k<n$ we get $c_k\|p_k\|^2=\langle q,p_k\rangle=0$. So $q=c_np_n$.

(1) *Uniqueness.* Let $(q_n)$ be a sequence of orthogonal polynomials. By (2) and (3) we have $q_n=c_np_n$ with $c_n\ne0$. If $q_n$ is monic, then $c_n=1$. If $\|q_n\|=1$ and the leading coefficient $c_n$ is positive, then $c_n=1/\|p_n\|$.
:::

From now on, $p_n$ and $\varphi_n$ are the polynomials of {prf:ref}`thm-existence-orthogonal-polynomials`(1). By (3) the monic polynomial $p_n$ is already determined by the condition that it is orthogonal to $\mathcal{P}_{n-1}$.

:::{prf:proposition} Extremal property
:label: prop-extremal-property-orthogonal-polynomials

Let $n\ge0$.

1. If $q$ is a monic polynomial of degree $n$, then $\|q\|\ge\|p_n\|$, with equality only for $q=p_n$.
1. Let $f\in L^2(\mu)$ and $s=\sum_{k=0}^n\langle f,\varphi_k\rangle\,\varphi_k$. Then $\|f-s\|<\|f-q\|$ for every $q\in\mathcal{P}_n$ with $q\ne s$, and $\|f-s\|^2=\|f\|^2-\sum_{k=0}^n|\langle f,\varphi_k\rangle|^2$.

:::

:::{prf:proof}
(1) We have $q-p_n\in\mathcal{P}_{n-1}$, so $q-p_n$ is orthogonal to $p_n$ by {prf:ref}`thm-existence-orthogonal-polynomials`(2), and $\|q\|^2=\|p_n\|^2+\|q-p_n\|^2$.

(2) The polynomials $\varphi_0,\dots,\varphi_n$ are an orthonormal basis of $\mathcal{P}_n$. So $s$ is the orthogonal projection of $f$ onto $\mathcal{P}_n$ ({prf:ref}`thm-orthonormal-sets`(3)), and the claims are the general properties of orthogonal projections ({prf:ref}`prop-orthogonal-projection`(1) and (3)).
:::

## The three-term recurrence

:::{prf:theorem} Three-term recurrence
:label: thm-three-term-recurrence

For $n\ge0$ let
$$
a_n=\frac1{\|p_n\|^2}\int x\,p_n(x)^2\,d\mu(x),\qquad b_{n+1}=\frac{\|p_{n+1}\|^2}{\|p_n\|^2}>0,
$$
and let $b_0=0$ and $p_{-1}=\varphi_{-1}=0$. Then for all $n\ge0$
$$
p_{n+1}=(x-a_n)\,p_n-b_n\,p_{n-1},\qquad x\,\varphi_n=\sqrt{b_{n+1}}\,\varphi_{n+1}+a_n\,\varphi_n+\sqrt{b_n}\,\varphi_{n-1}.
$$
The numbers $a_n$ are interior points of $I$.
:::

:::{prf:proof}
The polynomials $xp_n$ and $p_{n+1}$ are monic of degree $n+1$. So $xp_n-p_{n+1}=\sum_{k\le n}c_kp_k$ with numbers $c_k$, and
$$
c_k\,\|p_k\|^2=\langle xp_n-p_{n+1},p_k\rangle=\langle p_n,xp_k\rangle\qquad(0\le k\le n).
$$
For $k\le n-2$ this is $0$, because $xp_k\in\mathcal{P}_{n-1}$. For $k=n-1$ the polynomial $xp_{n-1}-p_n$ belongs to $\mathcal{P}_{n-1}$, so $\langle p_n,xp_{n-1}\rangle=\|p_n\|^2$ and $c_{n-1}=b_n$. For $k=n$ we get $c_n=a_n$. This is the first formula. We insert $p_k=\|p_k\|\,\varphi_k$ and divide by $\|p_n\|$, and we obtain the second one.

If $\alpha$ is a finite left end of $I$, then $(a_n-\alpha)\|p_n\|^2=\int(x-\alpha)p_n(x)^2\,d\mu(x)$. The integrand is nonnegative on $I$ and has only finitely many zeros, so the integral is positive and $a_n>\alpha$. The same argument applies to a finite right end.
:::

:::{prf:proposition} Even weights
:label: prop-orthogonal-polynomials-even-weight

If $\mu(-A)=\mu(A)$ for all Borel sets $A\subseteq\mathbb{R}$, then $p_n(-x)=(-1)^np_n(x)$ and $a_n=0$ for all $n\ge0$.
:::

:::{prf:proof}
The polynomials $(-1)^np_n(-x)$ are monic of degree $n$, and they are pairwise orthogonal, because $\mu$ is invariant under $x\mapsto-x$. By {prf:ref}`thm-existence-orthogonal-polynomials`(1) they are the polynomials $p_n$. So $xp_n(x)^2$ is an odd function, and its integral is $0$.
:::

:::{prf:theorem} Christoffel–Darboux formula
:label: thm-christoffel-darboux

Let $n\ge0$. For $x,y\in\mathbb{C}$ with $x\ne y$ we have
$$
\sum_{k=0}^n\varphi_k(x)\varphi_k(y)=\sqrt{b_{n+1}}\;\frac{\varphi_{n+1}(x)\varphi_n(y)-\varphi_n(x)\varphi_{n+1}(y)}{x-y},
$$
and for every $x\in\mathbb{C}$ we have
$$
\sum_{k=0}^n\varphi_k(x)^2=\sqrt{b_{n+1}}\,\bigl(\varphi_{n+1}'(x)\varphi_n(x)-\varphi_n'(x)\varphi_{n+1}(x)\bigr).
$$
:::

:::{prf:proof}
Let $D_k=\sqrt{b_{k+1}}\,(\varphi_{k+1}(x)\varphi_k(y)-\varphi_k(x)\varphi_{k+1}(y))$ for $k\ge0$, and $D_{-1}=0$. We multiply the recurrence for $x\varphi_k(x)$ by $\varphi_k(y)$ and the recurrence for $y\varphi_k(y)$ by $\varphi_k(x)$ ({prf:ref}`thm-three-term-recurrence`). The difference is
$$
(x-y)\,\varphi_k(x)\varphi_k(y)=D_k-D_{k-1}.
$$
The sum over $k\le n$ gives the first formula. In its numerator we subtract and add $\varphi_n(y)\varphi_{n+1}(y)$, so that the quotient is
$$
\frac{\varphi_{n+1}(x)-\varphi_{n+1}(y)}{x-y}\,\varphi_n(y)-\frac{\varphi_n(x)-\varphi_n(y)}{x-y}\,\varphi_{n+1}(y).
$$
We let $y\to x$ and obtain the second formula.
:::

## Zeros

:::{prf:theorem} Zeros
:label: thm-zeros-orthogonal-polynomials

For $n\ge1$ the polynomial $p_n$ has $n$ different zeros. They are real, and they are interior points of $I$.
:::

:::{prf:proof}
Let $x_1,\dots,x_m$ be the interior points of $I$ at which $p_n$ changes its sign, and let $q=\prod_{j=1}^m(x-x_j)$. Then $p_nq$ does not change its sign in the interior of $I$. By continuity it has a constant sign on $I$, and it has only finitely many zeros. So $\langle p_n,q\rangle\ne0$. By {prf:ref}`thm-existence-orthogonal-polynomials`(2) the degree $m$ of $q$ is at least $n$. Since $p_n$ has at most $n$ zeros, $m=n$, and $x_1,\dots,x_n$ are all zeros of $p_n$.
:::

:::{prf:theorem} Interlacing of the zeros
:label: thm-interlacing-orthogonal-polynomials

Let $n\ge1$. Then $p_n$ and $p_{n+1}$ have no common zero, and between two consecutive zeros of $p_{n+1}$ there is exactly one zero of $p_n$.
:::

:::{prf:proof}
Let $x_0<x_1<\dots<x_n$ be the zeros of $p_{n+1}$ ({prf:ref}`thm-zeros-orthogonal-polynomials`). The sum $\sum_{k\le n}\varphi_k(x_j)^2$ is positive, because $\varphi_0$ is a constant different from $0$. So {prf:ref}`thm-christoffel-darboux` gives $\varphi_{n+1}'(x_j)\varphi_n(x_j)>0$ for every $j$. In particular $p_n(x_j)\ne0$. Since the zeros of $\varphi_{n+1}$ are simple, $\varphi_{n+1}'$ has opposite signs at $x_{j-1}$ and $x_j$. Then so does $\varphi_n$, and it has a zero between them. These are $n$ intervals, and $p_n$ has $n$ zeros. So there is exactly one zero in each interval.
:::

:::{prf:proposition} Jacobi matrix
:label: prop-jacobi-matrix-orthogonal-polynomials

For $n\ge1$ let $J_n$ be the real symmetric $n\times n$ matrix with the diagonal entries $a_0,\dots,a_{n-1}$, with the entries $\sqrt{b_1},\dots,\sqrt{b_{n-1}}$ next to the diagonal on both sides, and with all other entries $0$. Then $p_n(z)=\det(zI_n-J_n)$ for $z\in\mathbb{C}$, where $I_n$ is the identity matrix. So the eigenvalues of $J_n$ are the zeros of $p_n$. If $\lambda$ is a zero of $p_n$, then $(\varphi_0(\lambda),\dots,\varphi_{n-1}(\lambda))^{\mathsf T}$ is an eigenvector of $J_n$ for $\lambda$.
:::

:::{prf:proof}
Let $d_0=1$, and let $d_k$ be the characteristic polynomial of $J_k$ for $1\le k\le n$, where $J_k$ is the upper left $k\times k$ block of $J_n$. The matrix $J_n$ is an upper Hessenberg matrix, and {prf:ref}`thm-hessenberg-form-and-characteristic-polynomial`(1) gives $d_1=z-a_0$ and $d_k=(z-a_{k-1})\,d_{k-1}-b_{k-1}\,d_{k-2}$ for $k\ge2$. This is the recurrence of the polynomials $p_k$ ({prf:ref}`thm-three-term-recurrence`). So $d_n=p_n$.

Let $p_n(\lambda)=0$ and $v=(\varphi_0(\lambda),\dots,\varphi_{n-1}(\lambda))^{\mathsf T}$. For $0\le k\le n-1$ the recurrence for $\varphi_k$ at the point $\lambda$ is row $k+1$ of the equation $\lambda v=J_nv$. In the last row the term $\sqrt{b_n}\,\varphi_n(\lambda)$ is $0$. We have $v\ne0$, because $\varphi_0(\lambda)\ne0$.
:::

## Completeness

:::{prf:theorem} Completeness
:label: thm-completeness-orthogonal-polynomials

Suppose that $\int e^{c|x|}\,d\mu(x)<\infty$ for some $c>0$. This is the case, for example, if $I$ is bounded. Then $(\varphi_n)_{n\ge0}$ is an orthonormal basis of $L^2(\mu)$. So for every $f\in L^2(\mu)$
$$
f=\sum_{n=0}^\infty\langle f,\varphi_n\rangle\,\varphi_n\ \text{ in }L^2(\mu),\qquad\|f\|^2=\sum_{n=0}^\infty|\langle f,\varphi_n\rangle|^2.
$$
:::

:::{prf:proof}
By {prf:ref}`thm-orthonormal-basis-characterisation` it is enough to show that $f=0$ if $f\in L^2(\mu)$ is orthogonal to all polynomials. The real part and the imaginary part of $f$ are then also orthogonal to all polynomials. So we may assume that $f$ is real-valued.

By Hölder's inequality ({prf:ref}`thm-hoelder-inequality-integrals`) $\int|f|\,e^{c|x|/2}\,d\mu\le\|f\|\,(\int e^{c|x|}\,d\mu)^{1/2}<\infty$. So $F(z)=\int f(x)\,e^{zx}\,d\mu(x)$ is defined for $|\operatorname{Re}z|<\frac c2$. It is holomorphic there by {prf:ref}`thm-integrals-with-parameter`(2), because for $0<c'<\frac c2$ the function $|x|\,e^{c'|x|}$ is bounded by a multiple of $e^{c|x|/2}$. For $|z|<\frac c2$ the partial sums of the exponential series satisfy $|\sum_{n\le N}\frac{(zx)^n}{n!}|\le e^{c|x|/2}$. So by dominated convergence ({prf:ref}`thm-dominated-convergence`)
$$
F(z)=\sum_{n=0}^\infty\frac{z^n}{n!}\int f(x)\,x^n\,d\mu(x)=0.
$$
By the identity theorem ({prf:ref}`thm-identity-theorem`) $F$ is $0$ on the whole strip, in particular on the imaginary axis. So the finite measures $\max(f,0)\,d\mu$ and $\max(-f,0)\,d\mu$ have the same characteristic function. By {prf:ref}`thm-uniqueness-characteristic-functions` they are equal. The first one is $0$ on the set $\{f\le0\}$ and the second one on the set $\{f>0\}$, so both are $0$. Therefore $f=0$ almost everywhere.
:::

If $I$ is bounded, one can also use the Weierstrass approximation theorem ({prf:ref}`thm-weierstrass-approximation`) and the density of the continuous functions in $L^2(\mu)$.

## The classical examples

:::{prf:theorem} Legendre polynomials
:label: thm-legendre-polynomials

For $n\ge0$ let
$$
P_n(x)=\frac1{2^n\,n!}\,\frac{d^n}{dx^n}(x^2-1)^n.
$$

1. The polynomials $P_n$ are orthogonal polynomials for the weight $1$ on $[-1,1]$, and $\int_{-1}^1P_n(x)^2\,dx=\frac2{2n+1}$. The leading coefficient of $P_n$ is $\frac{(2n)!}{2^n(n!)^2}$, and $P_n(1)=1$ and $P_n(-x)=(-1)^nP_n(x)$.
1. For $n\ge1$ we have $(n+1)P_{n+1}(x)=(2n+1)\,x\,P_n(x)-n\,P_{n-1}(x)$.
1. For $n\ge0$ we have $\bigl((1-x^2)\,P_n'(x)\bigr)'+n(n+1)\,P_n(x)=0$.
1. The functions $\sqrt{n+\frac12}\,P_n$ form an orthonormal basis of $L^2([-1,1])$.

:::

:::{prf:proof}
(1) The leading coefficient is $\frac1{2^nn!}\cdot2n(2n-1)\cdots(n+1)$, and $P_n$ has the degree $n$. We write $(x^2-1)^n=(x-1)^n(x+1)^n$ and use the product rule. At $x=1$ only the term with all $n$ derivatives on the first factor is not $0$, so $P_n(1)=\frac1{2^nn!}\,n!\,2^n=1$. The parity is clear. All derivatives of $(x^2-1)^n$ of order less than $n$ are $0$ at $\pm1$. So $n$ integrations by parts ({prf:ref}`thm-integration-by-parts-on-an-interval`) give for every polynomial $q$
$$
\int_{-1}^1P_n(x)\,q(x)\,dx=\frac1{2^n\,n!}\int_{-1}^1(1-x^2)^n\,q^{(n)}(x)\,dx.
$$
This is $0$ if the degree of $q$ is less than $n$. For $q=P_n$ the derivative $q^{(n)}$ is the constant $\frac{(2n)!}{2^nn!}$. We integrate $(1-x)^n(1+x)^n$ by parts $n$ times and get
$$
\int_{-1}^1(1-x)^n(1+x)^n\,dx=\frac{(n!)^2}{(2n)!}\int_{-1}^1(1+x)^{2n}\,dx=\frac{(n!)^2}{(2n)!}\cdot\frac{2^{2n+1}}{2n+1}.
$$
So $\int_{-1}^1P_n^2\,dx=\frac{(2n)!}{2^{2n}(n!)^2}\cdot\frac{(n!)^2}{(2n)!}\cdot\frac{2^{2n+1}}{2n+1}=\frac2{2n+1}$.

(2) Let $k_n$ be the leading coefficient of $P_n$. Then $p_n=P_n/k_n$ and $\frac{k_{n+1}}{k_n}=\frac{2n+1}{n+1}$. By {prf:ref}`prop-orthogonal-polynomials-even-weight` we have $a_n=0$, and
$$
b_n=\frac{2/(2n+1)}{2/(2n-1)}\cdot\frac{k_{n-1}^2}{k_n^2}=\frac{2n-1}{2n+1}\cdot\frac{n^2}{(2n-1)^2}=\frac{n^2}{(2n+1)(2n-1)}.
$$
We multiply $p_{n+1}=xp_n-b_np_{n-1}$ ({prf:ref}`thm-three-term-recurrence`) by $k_{n+1}$. The coefficient of $xP_n$ is $\frac{2n+1}{n+1}$, and that of $P_{n-1}$ is $-\frac{2n+1}{n+1}\cdot\frac{2n-1}n\,b_n=-\frac n{n+1}$.

(3) For a polynomial $q$ let $Lq=((1-x^2)q')'$. If $q\in\mathcal{P}_n$, then $Lq\in\mathcal{P}_n$. Two integrations by parts give $\int_{-1}^1(Lq)\,r\,dx=-\int_{-1}^1(1-x^2)q'r'\,dx=\int_{-1}^1q\,(Lr)\,dx$ for polynomials $q$ and $r$. So $LP_n$ is orthogonal to $\mathcal{P}_{n-1}$, and $LP_n=cP_n$ by {prf:ref}`thm-existence-orthogonal-polynomials`(3). The comparison of the coefficients of $x^n$ gives $c=-n(n+1)$.

(4) This follows from (1) and {prf:ref}`thm-completeness-orthogonal-polynomials`.
:::

:::{prf:theorem} Chebyshev polynomials as orthogonal polynomials
:label: thm-chebyshev-polynomials-orthogonal

Let $w(x)=(1-x^2)^{-1/2}$ on $(-1,1)$, and let $T_n$ be the Chebyshev polynomials ({prf:ref}`def-chebyshev-polynomials`).

1. The polynomials $T_n$ are orthogonal polynomials for the weight $w$. The integral $\int_{-1}^1T_n(x)^2\,w(x)\,dx$ is $\pi$ for $n=0$ and $\frac\pi2$ for $n\ge1$. The monic orthogonal polynomials are $1$ and $2^{1-n}T_n$ for $n\ge1$. In {prf:ref}`thm-three-term-recurrence` we have $a_n=0$ for all $n$, $b_1=\frac12$, and $b_n=\frac14$ for $n\ge2$.
1. Let $f$ be a measurable function with $\int_{-1}^1|f|^2\,w\,dx<\infty$, and let $\alpha_n=\frac2\pi\int_{-1}^1f(x)\,T_n(x)\,w(x)\,dx$ for $n\ge0$. Then $\frac{\alpha_0}2+\sum_{n=1}^N\alpha_nT_n(\cos\theta)$ is the partial sum of order $N$ of the Fourier series of the function $\theta\mapsto f(\cos\theta)$. As $N\to\infty$, $\frac{\alpha_0}2+\sum_{n=1}^N\alpha_nT_n$ converges to $f$ in the norm $\bigl(\int_{-1}^1|g|^2\,w\,dx\bigr)^{1/2}$.

:::

:::{prf:proof}
The substitution $x=\cos\theta$ gives $\int_{-1}^1h(x)\,w(x)\,dx=\int_0^\pi h(\cos\theta)\,d\theta$. By {prf:ref}`prop-chebyshev-polynomials`(1) we have $T_n(\cos\theta)=\cos n\theta$.

(1) The integrals are $\int_0^\pi\cos m\theta\cos n\theta\,d\theta$. The degree and the leading coefficient of $T_n$ are in {prf:ref}`prop-chebyshev-polynomials`(2). By {prf:ref}`prop-orthogonal-polynomials-even-weight` we have $a_n=0$. The squares of the norms of the monic polynomials are $\pi$ for $n=0$ and $2^{2-2n}\frac\pi2$ for $n\ge1$, and their quotients are the numbers $b_n$.

(2) The function $g(\theta)=f(\cos\theta)$ is even and periodic, and it is square integrable. We have $\alpha_n=\frac2\pi\int_0^\pi g(\theta)\cos n\theta\,d\theta$. By {prf:ref}`prop-rules-for-fourier-coefficients`(4) the partial sum of order $N$ of the Fourier series of $g$ is $\frac{\alpha_0}2+\sum_{n=1}^N\alpha_n\cos n\theta$. It converges to $g$ in the mean square by {prf:ref}`thm-parseval-fourier-series`, and the same substitution gives the claim.
:::

:::{prf:theorem} Hermite polynomials
:label: thm-hermite-polynomials

For $n\ge0$ let
$$
H_n(x)=(-1)^n\,e^{x^2}\,\frac{d^n}{dx^n}e^{-x^2}.
$$

1. The functions $H_n$ are orthogonal polynomials for the weight $e^{-x^2}$ on $\mathbb{R}$, and $\int_{-\infty}^\infty H_n(x)^2\,e^{-x^2}\,dx=2^n\,n!\,\sqrt\pi$. The leading coefficient of $H_n$ is $2^n$, and $H_n(-x)=(-1)^nH_n(x)$.
1. For $n\ge1$ we have $H_n'=2n\,H_{n-1}$ and $H_{n+1}(x)=2x\,H_n(x)-2n\,H_{n-1}(x)$. For $n\ge0$ we have $H_n''(x)-2x\,H_n'(x)+2n\,H_n(x)=0$.
1. The functions $(2^n\,n!\,\sqrt\pi)^{-1/2}\,H_n(x)\,e^{-x^2/2}$ form an orthonormal basis of $L^2(\mathbb{R})$.

:::

:::{prf:proof}
We differentiate the equation $e^{-x^2}H_n(x)=(-1)^n\frac{d^n}{dx^n}e^{-x^2}$ and get
$$
H_{n+1}(x)=2x\,H_n(x)-H_n'(x)\qquad(n\ge0).
$$
Since $H_0=1$, it follows by induction that $H_n$ is a polynomial of degree $n$ with the leading coefficient $2^n$. The parity is clear.

(1) All derivatives of $e^{-x^2}$ are products of $e^{-x^2}$ and polynomials, so they tend to $0$ faster than any power of $x$ as $|x|\to\infty$. We integrate by parts $n$ times ({prf:ref}`thm-integration-by-parts-on-an-interval`, on $[-R,R]$ with $R\to\infty$) and get for every polynomial $q$
$$
\int_{-\infty}^\infty H_n(x)\,q(x)\,e^{-x^2}\,dx=\int_{-\infty}^\infty q^{(n)}(x)\,e^{-x^2}\,dx.
$$
This is $0$ if the degree of $q$ is less than $n$. For $q=H_n$ the derivative is the constant $2^nn!$, and $\int e^{-x^2}\,dx=\sqrt\pi$.

(2) The degree of $H_n'$ is $n-1$. Let $q$ be a polynomial of degree at most $n-2$. By integration by parts $\int H_n'\,q\,e^{-x^2}\,dx=-\int H_n\,(q'-2xq)\,e^{-x^2}\,dx=0$, because $q'-2xq$ has a degree less than $n$. So $H_n'=cH_{n-1}$ by {prf:ref}`thm-existence-orthogonal-polynomials`(3). The leading coefficients give $n2^n=c2^{n-1}$, so $c=2n$. We insert this into the formula for $H_{n+1}$ and get the recurrence. We also differentiate that formula. Since $H_{n+1}'=2(n+1)H_n$, we get $2(n+1)H_n=2H_n+2xH_n'-H_n''$, which is the differential equation.

(3) We have $\int e^{|x|}e^{-x^2}\,dx<\infty$. By (1) and {prf:ref}`thm-completeness-orthogonal-polynomials` the polynomials $(2^nn!\sqrt\pi)^{-1/2}H_n$ form an orthonormal basis of the space $L^2$ for the measure $e^{-x^2}\,dx$. The map $f\mapsto f\,e^{-x^2/2}$ is an isometry of this space onto $L^2(\mathbb{R})$.
:::

:::{prf:theorem} Laguerre polynomials
:label: thm-laguerre-polynomials

For $n\ge0$ let
$$
L_n(x)=\frac{e^x}{n!}\,\frac{d^n}{dx^n}\bigl(x^n\,e^{-x}\bigr)=\sum_{k=0}^n\binom nk\,\frac{(-1)^k}{k!}\,x^k.
$$

1. The polynomials $L_n$ form an orthonormal sequence of orthogonal polynomials for the weight $e^{-x}$ on $(0,\infty)$.
1. For $n\ge1$ we have $(n+1)L_{n+1}(x)=(2n+1-x)\,L_n(x)-n\,L_{n-1}(x)$. For $n\ge0$ we have $x\,L_n''(x)+(1-x)\,L_n'(x)+n\,L_n(x)=0$.
1. The functions $L_n(x)\,e^{-x/2}$ form an orthonormal basis of $L^2((0,\infty))$.

:::

:::{prf:proof}
By the product rule $\frac{d^n}{dx^n}(x^ne^{-x})=\sum_{k=0}^n\binom nk\,\frac{n!}{k!}\,x^k\,(-1)^ke^{-x}$. This is the second formula for $L_n$. The leading coefficient of $L_n$ is $\frac{(-1)^n}{n!}$.

(1) For $j<n$ the $j$-th derivative of $x^ne^{-x}$ is $0$ at $x=0$, and it tends to $0$ faster than any power of $x$ as $x\to\infty$. We integrate by parts $n$ times ({prf:ref}`thm-integration-by-parts-on-an-interval`, on $[0,R]$ with $R\to\infty$) and get for every polynomial $q$
$$
\int_0^\infty L_n(x)\,q(x)\,e^{-x}\,dx=\frac{(-1)^n}{n!}\int_0^\infty x^n\,q^{(n)}(x)\,e^{-x}\,dx.
$$
This is $0$ if the degree of $q$ is less than $n$. For $q=L_n$ the derivative is the constant $(-1)^n$. Since $\int_0^\infty x^ne^{-x}\,dx=n!$, the integral is $1$.

(2) The monic polynomials are $p_n=(-1)^nn!\,L_n$, and $\|p_n\|=n!$. So $b_n=n^2$. The coefficient of $x^{n-1}$ in $p_n$ is $-n^2$. We compare the coefficients of $x^n$ in the recurrence of {prf:ref}`thm-three-term-recurrence` and get $-(n+1)^2=-n^2-a_n$, so $a_n=2n+1$. We divide $p_{n+1}=(x-2n-1)p_n-n^2p_{n-1}$ by $(-1)^{n+1}n!$ and obtain the recurrence for $L_n$. For a polynomial $q$ let $\Lambda q=e^x\,(x\,e^{-x}\,q')'=xq''+(1-x)q'$. If $q\in\mathcal{P}_n$, then $\Lambda q\in\mathcal{P}_n$. Two integrations by parts give $\int_0^\infty(\Lambda q)\,r\,e^{-x}\,dx=-\int_0^\infty x\,q'r'\,e^{-x}\,dx=\int_0^\infty q\,(\Lambda r)\,e^{-x}\,dx$ for polynomials $q$ and $r$. So $\Lambda L_n$ is orthogonal to $\mathcal{P}_{n-1}$, and $\Lambda L_n=cL_n$ by {prf:ref}`thm-existence-orthogonal-polynomials`(3). The comparison of the coefficients of $x^n$ gives $c=-n$.

(3) We have $\int_0^\infty e^{x/2}\,e^{-x}\,dx<\infty$. By (1) and {prf:ref}`thm-completeness-orthogonal-polynomials` the polynomials $L_n$ form an orthonormal basis of the space $L^2$ for the measure $e^{-x}\,dx$ on $(0,\infty)$. The map $f\mapsto f\,e^{-x/2}$ is an isometry of this space onto $L^2((0,\infty))$.
:::

% history

The Legendre polynomials are older than the general theory. According to Whittaker and Watson,
Legendre introduced them in 1784, in a memoir published in 1785, and gave their orthogonality in
1784 and 1789, and the formula with the $n$-th derivative is in a work of Rodrigues published
between 1814 and 1816. They add that the recurrence with three terms is contained in substance in a memoir of Lagrange on
probability from the years 1770 to 1773 (Sections 15.1, 15.11, 15.14, and 15.21 of
{cite}`WhittakerWatson1920`). Damanik, Pushnitski, and Simon write that the theory of orthogonal
polynomials on the real line was developed in the nineteenth century (p. 2 of
{cite}`DamanikPushnitskiSimon2008`).

Existence, the recurrence, and the zeros are treated for weights on an interval by Powell
(Sections 11.4 and 12.1 of {cite}`Powell1981`) and by Atkinson (Section 4.4 of
{cite}`Atkinson1989`). Koornwinder's survey treats the general theory and the classical polynomials
together, and it names the Legendre and Hermite polynomials as examples for even weights (Section
3.1 of {cite}`Koornwinder2013`). Powell derives the formulae with $n$-th derivatives for the
polynomials of Legendre, Laguerre, and Hermite from one characterisation of the orthogonal
polynomials (Section 12.3 of {cite}`Powell1981`). Pastur and Shcherbina use the Christoffel–Darboux formula for the
eigenvalues of random matrices (Section 4.2 of {cite}`PasturShcherbina2011`). Damanik, Pushnitski,
and Simon prove it for measures whose values are matrices, and they obtain the interlacing of the
zeros from the minimax principle for the eigenvalues of the Jacobi matrix (Sections 2.6 and 2.9 of
{cite}`DamanikPushnitskiSimon2008`).

Meise and Vogt show with the Fourier transform that the Hermite functions are an orthonormal basis
of $L^2(\mathbb{R})$ (Corollary 14.9 of {cite}`MeiseVogt1997`). The proof of completeness given
here is the same argument for all measures with an exponential moment. For the Legendre
polynomials the completeness is a problem in the book by Reed and Simon, to be solved with the
Stone–Weierstrass theorem (Chapter IV, Problem 21 of {cite}`ReedSimon1980`).

% formalisation-note

The general theory is formalised in Tau Ceti (by the Tau Ceti contributors) for polynomials with real coefficients, in the folder `TauCeti/Analysis/OrthogonalPolynomials`, with the same assumptions on the measure as here. The Christoffel–Darboux formula and the characteristic polynomial of a Jacobi matrix are in `TauCeti/RingTheory/Polynomial/ThreeTermRecurrence.lean`, for sequences that are given by a recurrence, and the completeness is in `TauCeti/Analysis/InnerProductSpace/PolynomialCompleteness.lean`. The classical polynomials are in the folders `Hermite`, `Laguerre`, `Jacobi`, and `Legendre` of `TauCeti/Analysis/SpecialFunctions` and in the folders of `TauCeti/RingTheory/Polynomial`. The orthogonality and the zeros of the Chebyshev polynomials are in Mathlib, in `Orthogonality.lean` and `RootsExtrema.lean` of the folder `Mathlib/Analysis/SpecialFunctions/Trigonometric/Chebyshev` (by Yuval Filmus). The extremal property is there for subspaces of an arbitrary inner product space, in `Mathlib/Analysis/InnerProductSpace/Projection/Minimal.lean` (by Zhouhang Zhou, Frédéric Dupuis, and Heather Macbeth). The case of an even weight and the general theorems on the zeros were not found in Mathlib or Tau Ceti at the commits linked here.
