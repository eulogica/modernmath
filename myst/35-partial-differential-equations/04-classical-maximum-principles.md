(sec-classical-maximum-principles)=
# Maximum principles for classical solutions

At an interior maximum of a twice continuously differentiable function the gradient vanishes and the matrix of the second derivatives is negative semidefinite. For solutions of elliptic equations of second order this simple fact has strong consequences. If for example $\Delta u\ge0$ in a bounded open set $\Omega$ and $u$ is continuous
on the closure of $\Omega$, then $u$ attains its maximum on the boundary of $\Omega$, and if $\Omega$ is connected and $u$ is not constant, then $u$ attains it only there. So a harmonic function is determined by its boundary values, and it depends monotonically on them. Such statements hold for all elliptic equations of second order in which
the function itself has a coefficient of the right sign. No regularity of the coefficients is needed.

This page contains:

* elliptic operators in non-divergence form ({prf:ref}`def-elliptic-nondivergence`) and their values at a maximum ({prf:ref}`lem-second-derivatives-maximum`);
* the weak maximum principle ({prf:ref}`thm-weak-maximum-principle`), the comparison and uniqueness of solutions ({prf:ref}`cor-classical-comparison`), and a bound for the solutions by the right-hand side ({prf:ref}`thm-classical-supremum-bound`);
* Hopf's lemma on the slope at a maximum on the boundary ({prf:ref}`thm-hopf-lemma`), the strong maximum principle ({prf:ref}`thm-strong-maximum-principle`), and the strong comparison principle ({prf:ref}`cor-strong-comparison`);
* examples which show that the hypotheses are needed ({prf:ref}`ex-weak-maximum-principle-hypotheses` and {prf:ref}`ex-hopf-lemma-corner`).

**Conventions.** The set $\Omega\subseteq\mathbb{R}^n$ is open and not empty, $\overline\Omega$ is its closure, and $\partial\Omega$ is its boundary. Functions are real-valued. We write $C(\overline\Omega)$ for the continuous functions on $\overline\Omega$, and $C^2(\Omega)$ for the twice continuously differentiable functions on $\Omega$. For
$u\in C^2(\Omega)$ let $D^2u$ be the matrix of the second derivatives $\partial_{ij}u$. The trace of a square matrix $A$ is $\operatorname{tr}A$, and $B(y,r)$ is the open ball with centre $y$ and radius $r$. As on [](#sec-dirichlet-problem), the terms of second order of an operator have a minus sign, so $-\Delta$ is an elliptic operator. The
coefficients are arbitrary functions on $\Omega$; they need not be measurable. Weak solutions are the subject of [](#sec-maximum-principle-weak-solutions).

## Elliptic operators in non-divergence form

:::{prf:definition} Elliptic operator in non-divergence form
:label: def-elliptic-nondivergence

Let $A=(a_{ij})$ be a map from $\Omega$ to the real $n\times n$ matrices, and let $b\colon\Omega\to\mathbb{R}^n$ and $c\colon\Omega\to\mathbb{R}$ be functions. The *operator in non-divergence form* with coefficients $A$, $b$, and $c$ is
$$
Lu=-\sum_{i,j=1}^na_{ij}\,\partial_{ij}u+b\cdot\nabla u+cu\qquad\text{for }u\in C^2(\Omega).
$$
Let $\lambda\colon\Omega\to(0,\infty)$ be a function. The operator $L$ is *elliptic* on $\Omega$ with ellipticity function $\lambda$ if $A(x)\xi\cdot\xi\ge\lambda(x)|\xi|^2$ for all $x\in\Omega$ and $\xi\in\mathbb{R}^n$. The coefficients $b$ and $c$ and the trace of $A$ are *bounded relative to* $\lambda$ if there are constants $\beta$,
$\gamma$, and $\Lambda$ such that on $\Omega$
$$
|b|\le\beta\lambda,\qquad|c|\le\gamma\lambda,\qquad\operatorname{tr}A\le\Lambda\lambda.
$$
A function $u\in C^2(\Omega)$ is a *subsolution* of the equation $Lu=f$ if $Lu\le f$ on $\Omega$, and a *supersolution* if $Lu\ge f$ on $\Omega$.
:::

The matrices $A(x)$ need not be symmetric, but only their symmetric parts matter, because $D^2u$ is symmetric. If the functions $a_{ij}$ are continuously differentiable, the operator in divergence form with coefficients $A$, $b$, and $c$ ({prf:ref}`def-uniformly-elliptic`) can be written in non-divergence form, as
$$
-\operatorname{div}(A\nabla u)+b\cdot\nabla u+cu=-\sum_{i,j}a_{ij}\,\partial_{ij}u+\sum_j\Bigl(b_j-\sum_i\partial_ia_{ij}\Bigr)\partial_ju+cu.
$$

:::{prf:lemma} Second derivatives at a maximum
:label: lem-second-derivatives-maximum

Let $u\in C^2(\Omega)$ have a local maximum at $x_0\in\Omega$. Then $\nabla u(x_0)=0$ and $D^2u(x_0)\xi\cdot\xi\le0$ for all $\xi\in\mathbb{R}^n$. If $(a_{ij})$ is a real $n\times n$ matrix with $\sum_{i,j}a_{ij}\xi_i\xi_j\ge0$ for all $\xi\in\mathbb{R}^n$, then
$$
\sum_{i,j=1}^na_{ij}\,\partial_{ij}u(x_0)\le0.
$$
:::

:::{prf:proof}
For $\xi\in\mathbb{R}^n$ the function $t\mapsto u(x_0+t\xi)$ has a local maximum at $t=0$. So its first derivative $\nabla u(x_0)\cdot\xi$ is $0$ there, and its second derivative $D^2u(x_0)\xi\cdot\xi$ is at most $0$. By the spectral theorem ({prf:ref}`thm-finite-dimensional-spectral-theorem`) there is an orthonormal basis $e_1,\dots,e_n$ of $\mathbb{R}^n$ that
consists of eigenvectors of the symmetric matrix $D^2u(x_0)$. Let $\mu_1,\dots,\mu_n$ be the eigenvalues. Then $\mu_k\le0$ and $\partial_{ij}u(x_0)=\sum_k\mu_k(e_k)_i(e_k)_j$. Hence $\sum_{i,j}a_{ij}\,\partial_{ij}u(x_0)=\sum_k\mu_k\sum_{i,j}a_{ij}(e_k)_i(e_k)_j\le0$.
:::

:::{prf:lemma} Exponential barrier
:label: lem-exponential-barrier

Let $L$ be elliptic on $\Omega$ with ellipticity function $\lambda$, with $|b|\le\beta\lambda$ and $c=0$. Let $e\in\mathbb{R}^n$ be a unit vector, let $s\in\mathbb{R}$, and let $h(x)=e^{(\beta+1)(x\cdot e-s)}$. Then $Lh\le-\lambda h$ on $\Omega$.
:::

:::{prf:proof}
Let $\alpha=\beta+1\ge1$. Then $\nabla h=\alpha he$ and $\partial_{ij}h=\alpha^2h\,e_ie_j$, so
$$
Lh=\bigl(-\alpha^2\,Ae\cdot e+\alpha\,b\cdot e\bigr)h\le\bigl(-\alpha^2+\alpha\beta\bigr)\lambda h=-\alpha\lambda h\le-\lambda h.
$$
:::

## The weak maximum principle

:::{prf:theorem} Weak maximum principle
:label: thm-weak-maximum-principle

Let $\Omega$ be bounded, and let $L$ be elliptic on $\Omega$ with ellipticity function $\lambda$ and $|b|\le\beta\lambda$ for a constant $\beta$. Let $u\in C^2(\Omega)\cap C(\overline\Omega)$ satisfy $Lu\le0$ in $\Omega$.

1. If $c=0$, then $\max_{\overline\Omega}u=\max_{\partial\Omega}u$.
1. If $c\ge0$, then $\max_{\overline\Omega}u\le\max_{\partial\Omega}u^+$, where $u^+=\max(u,0)$.

:::

:::{prf:proof}
(1) Let $h(x)=e^{(\beta+1)x_1}$. By {prf:ref}`lem-exponential-barrier` we have $Lh<0$ in $\Omega$. For $\varepsilon>0$ let $v=u+\varepsilon h$, so $Lv<0$ in $\Omega$. The continuous function $v$ has a maximum on the compact set $\overline\Omega$. If it were attained at a point $x_0\in\Omega$, then {prf:ref}`lem-second-derivatives-maximum` would give
$Lv(x_0)=-\sum_{i,j}a_{ij}(x_0)\,\partial_{ij}v(x_0)\ge0$, a contradiction. Hence
$$
\max_{\overline\Omega}u\le\max_{\overline\Omega}v=\max_{\partial\Omega}v\le\max_{\partial\Omega}u+\varepsilon\max_{\partial\Omega}h,
$$
and we let $\varepsilon\to0$.

(2) Let $\Omega'=\{x\in\Omega:u(x)>0\}$. If this set is empty, the claim holds. Otherwise it is open and bounded, and $-\sum_{i,j}a_{ij}\,\partial_{ij}u+b\cdot\nabla u\le-cu\le0$ in $\Omega'$. By (1) the maximum of $u$ on $\overline{\Omega'}$ is attained at a point $x_0\in\partial\Omega'$, and it is positive. If $x_0$ belonged to $\Omega$, then $u(x_0)\le0$, because
$x_0\notin\Omega'$. So $x_0\in\partial\Omega$, and $\max_{\overline\Omega}u=u(x_0)\le\max_{\partial\Omega}u^+$.
:::

If $Lu\ge0$, the theorem for $-u$ shows that $\min_{\overline\Omega}u=\min_{\partial\Omega}u$ for $c=0$, and that $\min_{\overline\Omega}u\ge-\max_{\partial\Omega}u^-$ for $c\ge0$, where $u^-=\max(-u,0)$.

:::{prf:corollary} Comparison and uniqueness
:label: cor-classical-comparison

Let $\Omega$ be bounded, and let $L$ be elliptic on $\Omega$ with ellipticity function $\lambda$, with $|b|\le\beta\lambda$ and $c\ge0$. Let $u,v\in C^2(\Omega)\cap C(\overline\Omega)$.

1. If $Lu\le Lv$ in $\Omega$ and $u\le v$ on $\partial\Omega$, then $u\le v$ in $\Omega$.
1. If $Lu=Lv$ in $\Omega$ and $u=v$ on $\partial\Omega$, then $u=v$ in $\Omega$.

So for all functions $f\colon\Omega\to\mathbb{R}$ and $g\colon\partial\Omega\to\mathbb{R}$ the Dirichlet problem $Lu=f$ in $\Omega$, $u=g$ on $\partial\Omega$ has at most one solution $u\in C^2(\Omega)\cap C(\overline\Omega)$.
:::

:::{prf:proof}
(1) We have $L(u-v)\le0$ in $\Omega$ and $(u-v)^+=0$ on $\partial\Omega$. So $u-v\le0$ by {prf:ref}`thm-weak-maximum-principle`(2). For (2) we apply (1) twice.
:::

:::{prf:theorem} Bound for the supremum
:label: thm-classical-supremum-bound

Let $\Omega$ be bounded, and let it lie between two parallel hyperplanes at distance $d$. Let $L$ be elliptic on $\Omega$ with ellipticity function $\lambda$, with $|b|\le\beta\lambda$ and $c\ge0$. Let $u\in C^2(\Omega)\cap C(\overline\Omega)$ and $K\ge0$.

1. If $Lu\le K\lambda$ in $\Omega$, then $\max_{\overline\Omega}u\le\max_{\partial\Omega}u^++\bigl(e^{(\beta+1)d}-1\bigr)K$.
1. If $|Lu|\le K\lambda$ in $\Omega$, then $\max_{\overline\Omega}|u|\le\max_{\partial\Omega}|u|+\bigl(e^{(\beta+1)d}-1\bigr)K$.

:::

:::{prf:proof}
(1) Let $e$ be a unit vector and $s\in\mathbb{R}$ with $s\le x\cdot e\le s+d$ for all $x\in\Omega$. Let $h(x)=e^{(\beta+1)(x\cdot e-s)}$, so $1\le h\le e^{(\beta+1)d}$ on $\overline\Omega$. Let $m=\max_{\partial\Omega}u^+$ and
$$
v=m+\bigl(e^{(\beta+1)d}-h\bigr)K.
$$
Then $v\ge m\ge0$ on $\overline\Omega$, and {prf:ref}`lem-exponential-barrier` gives $Lv\ge cv+K\lambda h\ge K\lambda\ge Lu$ in $\Omega$. On $\partial\Omega$ we have $u\le m\le v$. By {prf:ref}`cor-classical-comparison` we get $u\le v\le m+(e^{(\beta+1)d}-1)K$ in $\Omega$.

(2) We apply (1) to $u$ and to $-u$.
:::

:::{prf:example} A better bound for the Laplace operator
:label: ex-laplace-supremum-bound

Let $\Omega$ be contained in the ball $B(z,R)$, and let $u\in C^2(\Omega)\cap C(\overline\Omega)$ satisfy $-\Delta u\le K$ in $\Omega$ with $K\ge0$. Then
$$
\max_{\overline\Omega}u\le\max_{\partial\Omega}u+\frac{KR^2}{2n}.
$$
In fact $w(x)=u(x)-\frac{K}{2n}(R^2-|x-z|^2)$ satisfies $-\Delta w=-\Delta u-K\le0$, so {prf:ref}`thm-weak-maximum-principle`(1) gives $u-\frac{KR^2}{2n}\le w\le\max_{\partial\Omega}w\le\max_{\partial\Omega}u$ in $\Omega$. For $\Omega=B(z,R)$ and $u(x)=\frac K{2n}(R^2-|x-z|^2)$ there is equality. In {prf:ref}`thm-classical-supremum-bound`
the constant grows exponentially with the width of $\Omega$, but that theorem holds for all elliptic operators with $c\ge0$ and the same constant $\beta$.
:::

:::{prf:example} The hypotheses of the weak maximum principle
:label: ex-weak-maximum-principle-hypotheses

1. (The sign of $c$) The function $u(x)=\sin x$ on $(0,\pi)$ satisfies $-u''-u=0$ and vanishes at $0$ and $\pi$, but it is positive in between. So for $c=-1$ neither the maximum principle nor the uniqueness of solutions holds.
1. (Unbounded sets) The function $u(x)=x_n$ is harmonic in the half-space $\{x_n>0\}$ and vanishes on its boundary, but it is positive inside.
1. (The bound for $b$) The function $u(x)=1-x^4$ on $(-1,1)$ vanishes at $1$ and $-1$ and satisfies $-u''+b\,u'=0$ for $b(x)=3/x$ if $x\ne0$ and $b(0)=0$. For $-u''=12x^2$ and $u'=-4x^3$. So the condition $|b|\le\beta\lambda$ cannot be omitted.
1. (The positive part) The function $u(x)=-\cosh x$ on $[-1,1]$ satisfies $-u''+u=0$, and its maximum $-1$ is attained at $0$ only. So for $c\ge0$ the maximum of a subsolution need not be attained on the boundary if it is negative.

:::

## Hopf's lemma and the strong maximum principle

An open set $\Omega$ satisfies the *interior ball condition* at $x_0\in\partial\Omega$ if there is a ball $B(y,R)\subseteq\Omega$ with $|x_0-y|=R$. By the following theorem a subsolution in a ball that is less than $m$ stays below $m$ by at least a constant multiple of the distance from the boundary. So at a boundary point where it has the value $m$ it increases with a positive slope.

:::{prf:theorem} Hopf's lemma
:label: thm-hopf-lemma

Let $L$ be elliptic on the ball $B=B(y,R)$ with ellipticity function $\lambda$, and let $b$, $c$, and $\operatorname{tr}A$ be bounded relative to $\lambda$. Let $m\in\mathbb{R}$, and suppose that one of the following conditions holds:

- (a) $c=0$;
- (b) $c\ge0$ and $m\ge0$;
- (c) $m=0$, without a condition on the sign of $c$.

Let $u\in C^2(B)$ satisfy $Lu\le0$ and $u<m$ in $B$.

1. There is a constant $\kappa>0$ such that $m-u(x)\ge\kappa\,(R-|x-y|)$ for all $x\in B$.
1. Let $x_0$ be a point with $|x_0-y|=R$, set $u(x_0)=m$, and let $\nu\in\mathbb{R}^n$ satisfy $\nu\cdot(x_0-y)>0$. Then
   $$
   \liminf_{t\downarrow0}\frac{u(x_0)-u(x_0-t\nu)}t>0.
   $$

In particular, if $u$ extends to a function that is differentiable at $x_0$ with $u(x_0)=m$, then $\nabla u(x_0)\cdot\nu>0$.
:::

:::{prf:proof}
(1) Case (c) follows from case (b). For let $c^+=\max(c,0)$ and $c^-=\max(-c,0)$. As $u<0$, the operator $L'$ with the coefficients $A$, $b$, and $c^+$ satisfies $L'u=Lu+c^-u\le0$, and $c^+$ is bounded relative to $\lambda$. So let (a) or (b) hold.

Let $\beta$, $\gamma$, and $\Lambda$ be the constants of {prf:ref}`def-elliptic-nondivergence`. For $\alpha>0$ let $v(x)=e^{-\alpha|x-y|^2}-e^{-\alpha R^2}$. With $r=|x-y|$ we have
$$
Lv=e^{-\alpha r^2}\bigl(-4\alpha^2A(x-y)\cdot(x-y)+2\alpha\operatorname{tr}A-2\alpha\,b\cdot(x-y)\bigr)+cv.
$$
As $0\le v\le e^{-\alpha r^2}$ in $B$, this gives for $\frac R2\le r<R$
$$
Lv\le\lambda e^{-\alpha r^2}\bigl(-\alpha^2R^2+2\alpha(\Lambda+\beta R)+\gamma\bigr).
$$
We fix $\alpha$ so large that the bracket is negative. The function $m-u$ is continuous and positive on the compact ball $\{r\le\frac R2\}$, so there is $\varepsilon>0$ with $m-u\ge\varepsilon$ there. Let $w=u-m+\varepsilon v$. As $v\le1$, we have $w\le0$ on $\{r\le\frac R2\}$. For $\frac R2<\varrho<R$ we consider $w$ on the open set $U_\varrho=\{\frac R2<r<\varrho\}$.
There $Lw=Lu-cm+\varepsilon Lv\le0$, because $cm\ge0$. On the sphere $\{r=\varrho\}$ we have $w\le\varepsilon v=\varepsilon(e^{-\alpha\varrho^2}-e^{-\alpha R^2})$, since $u<m$. By {prf:ref}`thm-weak-maximum-principle`(2)
$$
w\le\varepsilon\bigl(e^{-\alpha\varrho^2}-e^{-\alpha R^2}\bigr)\qquad\text{on }U_\varrho.
$$
For $\varrho\to R$ we get $w\le0$, that is, $m-u\ge\varepsilon v$, on $\{\frac R2<r<R\}$. The function $g(r)=e^{-\alpha r^2}-e^{-\alpha R^2}$ satisfies $-g'(r)=2\alpha re^{-\alpha r^2}\ge\alpha Re^{-\alpha R^2}$ for $\frac R2\le r\le R$, and $g(R)=0$, so $v(x)\ge\alpha Re^{-\alpha R^2}(R-r)$ for $\frac R2<r<R$. For $r\le\frac R2$ we have
$m-u\ge\varepsilon\ge\frac\varepsilon R(R-r)$. So (1) holds for $\kappa=\varepsilon\min(\alpha Re^{-\alpha R^2},\frac1R)$.

(2) Let $x=x_0-t\nu$ and $q=\nu\cdot(x_0-y)>0$. Then $R^2-|x-y|^2=2tq-t^2|\nu|^2$. This is positive for small $t>0$, so $x\in B$, and
$$
\frac{R-|x-y|}t=\frac{2q-t|\nu|^2}{R+|x-y|}\longrightarrow\frac qR\qquad\text{for }t\downarrow0.
$$
By (1) the limit inferior in (2) is at least $\kappa q/R$. If $u$ is differentiable at $x_0$, it is equal to $\nabla u(x_0)\cdot\nu$.
:::

So if $\Omega$ satisfies the interior ball condition at $x_0\in\partial\Omega$, and if $u$ is a subsolution in $\Omega$ with $u<u(x_0)$ in $\Omega$ that is differentiable at $x_0$, then, under the hypotheses of the theorem on $L$ and on $m=u(x_0)$, the derivative of $u$ at $x_0$ in the direction of the outward normal $x_0-y$ is not only nonnegative, which is clear, but positive.

:::{prf:example} Hopf's lemma fails at a corner
:label: ex-hopf-lemma-corner

The function $u(x)=-x_1x_2$ is harmonic, and it is negative in the quadrant $\Omega=\{x\in\mathbb{R}^2:x_1>0,\ x_2>0\}$. At the corner $x_0=0$ it attains its maximum $0$ on $\overline\Omega$, but $\nabla u(0)=0$. No ball contained in $\Omega$ has $0$ on its boundary. So the interior ball condition cannot be omitted. For equations in divergence form with
discontinuous coefficients Hopf's lemma can fail even at points of a flat boundary ({prf:ref}`ex-hopf-lemma-divergence-form`).
:::

:::{prf:theorem} Strong maximum principle
:label: thm-strong-maximum-principle

Let $\Omega$ be connected, and let $L$ be elliptic on $\Omega$ with ellipticity function $\lambda$. Let every point of $\Omega$ have a neighbourhood on which $b$, $c$, and $\operatorname{tr}A$ are bounded relative to $\lambda$. Let $u\in C^2(\Omega)$ satisfy $Lu\le0$ in $\Omega$, and let $u$ attain a maximum $m$ on $\Omega$, that is, $u\le m$ in $\Omega$ and $u(x_1)=m$
for some $x_1\in\Omega$. If $c=0$, or if $c\ge0$ and $m\ge0$, or if $m=0$, then $u$ is constant.
:::

:::{prf:proof}
The set $F=\{x\in\Omega:u(x)=m\}$ is closed in $\Omega$ and not empty. Suppose that $F\ne\Omega$. As $\Omega$ is connected, $F$ is not open, so there is a point $z\in F$ that is a limit of points of $\Omega\setminus F$. Let $r>0$ be such that the closed ball with centre $z$ and radius $2r$ is contained in $\Omega$, and let $y\in\Omega\setminus F$ with $|y-z|<r$. Let $R$
be the distance of $y$ from $F$. Then $0<R\le|y-z|<r$, so the closed ball $\overline B$ with centre $y$ and radius $R$ is contained in $\Omega$. The ball $B=B(y,R)$ does not meet $F$, so $u<m$ in $B$, and there is a point $x_0\in F$ with $|x_0-y|=R$, because $F\cap\overline{B(z,2r)}$ is compact. As $\overline B$ is covered by finitely many open sets on
which the coefficients are bounded relative to $\lambda$, they are bounded relative to $\lambda$ on $B$. By {prf:ref}`thm-hopf-lemma` we have $\nabla u(x_0)\cdot(x_0-y)>0$. But $u$ has a maximum at the interior point $x_0$, so $\nabla u(x_0)=0$, a contradiction. Hence $F=\Omega$.
:::

By {prf:ref}`ex-weak-maximum-principle-hypotheses`(3) and (4) the bound for $b$ and, for $c\ge0$, the condition $m\ge0$ cannot be omitted. If $L$, $c$, and $m$ are as in the theorem with $c\ge0$ and $u=m$ is constant, then $cm=Lu\le0$, so $m=0$ or $c=0$.

:::{prf:corollary} Strong comparison principle
:label: cor-strong-comparison

Let $\Omega$ be connected, and let $L$ be elliptic on $\Omega$ with ellipticity function $\lambda$. Let every point of $\Omega$ have a neighbourhood on which $b$, $c$, and $\operatorname{tr}A$ are bounded relative to $\lambda$. Let $u,v\in C^2(\Omega)$ satisfy $Lu\le Lv$ and $u\le v$ in $\Omega$. Then either $u<v$ in $\Omega$, or $u=v$ in $\Omega$.
:::

:::{prf:proof}
The function $w=u-v$ satisfies $Lw\le0$ and $w\le0$ in $\Omega$. If $w(x_1)=0$ for some $x_1\in\Omega$, then $w$ attains the maximum $m=0$, so $w$ is constant by {prf:ref}`thm-strong-maximum-principle`, and hence $w=0$.
:::

For example, let $c$ have any sign, and let $u\ge0$ be a solution of $Lu=0$ in a connected open set. Then either $u>0$ everywhere, or $u=0$.

% history

According to the survey of Apushkinskaya and Nazarov {cite:p}`ApushkinskayaNazarov2022`, Gauss
obtained the strong maximum principle for harmonic functions of three variables from his mean
value theorem, and the principle was proved between 1892 and 1905 for elliptic equations with
twice continuously differentiable coefficients under conditions on the sign of $c$. The decisive
step was a paper of Eberhard Hopf of 1927. It treats uniformly elliptic operators with continuous
coefficients, and its proof works without change for bounded coefficients. Hopf also observed that
no condition on the sign of $c$ is needed if the maximum is $0$. Gilbarg and Trudinger say as well
that the strong maximum principle in the generality of {prf:ref}`thm-strong-maximum-principle` was
first proved by Hopf {cite:p}`GilbargTrudinger2001`.

The lemma on the normal derivative has a longer history, also told in the survey
{cite:p}`ApushkinskayaNazarov2022`. Zaremba proved it in 1910 for harmonic functions in a domain
of three-dimensional space that satisfies the interior ball condition, in order to show the
uniqueness of the solution of a mixed boundary value problem {cite:p}`Zaremba1910`. Giraud proved it in 1932 for
uniformly elliptic operators with Hölder continuous coefficients. Hopf and Oleinik proved it
independently in 1952 for operators with continuous coefficients under the interior ball condition, with different comparison
functions. Hopf uses the difference of two exponentials on a spherical shell, and he
writes that he owes the idea of the shell to Gilbarg (pp. 791–793 of {cite}`Hopf1952`). In the paper of Oleinik the strong maximum
principle is a consequence of the lemma, and so is the uniqueness of the solution under boundary
conditions that contain a derivative in an oblique direction {cite:p}`Oleinik1952`.

The statements and proofs on this page follow the book of Gilbarg and Trudinger
{cite:p}`GilbargTrudinger2001`, whose operators have the opposite sign, so that their condition
$c\le0$ is the condition $c\ge0$ here. In Hopf's lemma the constant $\kappa$ is made explicit, and
the values of $u$ on the boundary of the ball are not used.

% formalisation-note

The results are formalised in Tau Ceti, in the files `Basic.lean` and `VariableEllipticity.lean` of the folder `TauCeti/Analysis/PDE/MaximumPrinciple/NonDivergence` and in the file `TauCeti/Analysis/PDE/MaximumPrinciple/HopfLemma.lean` (by the Tau Ceti contributors). There the operators are written as $\sum a_{ij}\,\partial_{ij}u+b\cdot\nabla u-cu$, with second derivatives of
Fréchet type. The examples are not formalised.
