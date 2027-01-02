(sec-linear-multistep-methods)=
# Linear multistep methods

A linear multistep method computes the next approximate value of a solution of a differential equation from several earlier values and slopes, always with the same coefficients. So an explicit method needs only one new slope in each step. An implicit method also needs the solution of an equation for the next value. But errors of earlier
steps can grow in such a recursion, and not every method with a small error in a single step converges.

For example, the methods

$$
\begin{aligned}
x_{n+2}&=x_{n+1}+\tfrac h2\,(3f_{n+1}-f_n),\\
x_{n+2}&=-4x_{n+1}+5x_n+h\,(4f_{n+1}+2f_n),
\end{aligned}
$$

where $f_n$ is the slope at the point $x_n$, compute $x_{n+2}$ from $x_n$ and $x_{n+1}$. For the equation $x'=x$ with $x_0=1$, $x_1=e^h$, and $h=0.1$ the first method gives $2.7088$ at the time $1$, where the exact value is $e=2.7183$, and with $h=0.05$ it gives $2.7157$. In a single step
the second method is more accurate than the first one. But at the time $1$ it gives $-0.127$ for $h=0.1$ and $-1622493$ for $h=0.05$.

This page contains:

* linear multistep methods and the solution of the equation for the next value ({prf:ref}`def-linear-multistep-method` and {prf:ref}`prop-solvability-of-implicit-multistep-methods`);
* the order and its conditions ({prf:ref}`def-order-of-a-multistep-method`, {prf:ref}`thm-order-conditions-for-multistep-methods`, and {prf:ref}`prop-multistep-methods-with-given-first-polynomial`);
* zero-stability and the root condition ({prf:ref}`def-zero-stability-and-convergence`, {prf:ref}`lem-stability-of-multistep-recurrences`, and {prf:ref}`thm-zero-stability-and-the-root-condition`);
* the theorem that a method converges if and only if it is consistent and zero-stable, with the error estimate ({prf:ref}`thm-convergence-of-multistep-methods`);
* the Adams methods ({prf:ref}`thm-adams-methods`), the backward differentiation formulas ({prf:ref}`lem-schur-criterion` and {prf:ref}`thm-backward-differentiation-formulas`), and predictors with correctors
  ({prf:ref}`prop-predictor-corrector-methods`);
* the greatest order of a zero-stable method ({prf:ref}`thm-first-dahlquist-barrier`);
* an unstable method and a method with a weak form of stability ({prf:ref}`ex-unstable-multistep-method` and {prf:ref}`ex-weakly-stable-midpoint-method`).

**Conventions.** On this page $E$ is a real Banach space, $t_0<T$ are real numbers, and $f\colon[t_0,T]\times E\to E$ is continuous and Lipschitz in $y$ with the constant $L$, that is, $\|f(t,y)-f(t,z)\|\le L\|y-z\|$ for all $t$, $y$, and $z$. All grids are equidistant: for an
integer $N\ge1$ let $h=\frac{T-t_0}N$ and $t_n=t_0+nh$. The symbols $O(h^p)$ and $o(h^p)$ refer to $h\to0$ with $h>0$. We set $0^0=1$.

(sec-order-of-multistep-methods)=
## The methods and their order

:::{prf:definition} Linear multistep method
:label: def-linear-multistep-method

Let $k\ge1$, and let $\alpha_0,\dots,\alpha_k$ and $\beta_0,\dots,\beta_k$ be real numbers with $\alpha_k=1$. The *linear multistep method* with $k$ steps and with these coefficients computes from *start values* $x_0,\dots,x_{k-1}\in E$ points $x_k,\dots,x_N$ with

$$
\sum_{j=0}^k\alpha_j\,x_{n+j}=h\sum_{j=0}^k\beta_j\,f(t_{n+j},x_{n+j})\qquad(0\le n\le N-k).
$$

It is *explicit* if $\beta_k=0$, and otherwise it is *implicit*. Its *characteristic polynomials* are

$$
\rho(\zeta)=\sum_{j=0}^k\alpha_j\zeta^j,\qquad\sigma(\zeta)=\sum_{j=0}^k\beta_j\zeta^j .
$$
:::

For $k=1$ and $\rho=\zeta-1$ the polynomial $\sigma=1$ gives Euler's method, $\sigma=\zeta$ the implicit Euler method, and $\sigma=\frac12(\zeta+1)$ the trapezoidal method. The *midpoint method* $x_{n+2}=x_n+2h\,f(t_{n+1},x_{n+1})$ has $\rho=\zeta^2-1$ and $\sigma=2\zeta$.

:::{prf:proposition} Equation for the next value
:label: prop-solvability-of-implicit-multistep-methods

Let $h|\beta_k|L<1$. Let $x_n,\dots,x_{n+k-1}$ be points of $E$, and let

$$
w=-\sum_{j<k}\alpha_jx_{n+j}+h\sum_{j<k}\beta_jf(t_{n+j},x_{n+j}).
$$

There is exactly one $x_{n+k}\in E$ that satisfies the equation of the method, which is $x_{n+k}=w+h\beta_kf(t_{n+k},x_{n+k})$. For every $z_0\in E$ the points $z_{m+1}=w+h\beta_kf(t_{n+k},z_m)$ satisfy

$$
\|z_m-x_{n+k}\|\le(h|\beta_k|L)^m\,\|z_0-x_{n+k}\|\qquad(m\ge0).
$$
:::

:::{prf:proof}
The map $z\mapsto w+h\beta_kf(t_{n+k},z)$ is Lipschitz with the constant $h|\beta_k|L<1$. So it has exactly one fixed point ({prf:ref}`thm-banach-fixed-point`), and the estimate follows by induction on $m$.
:::

:::{prf:definition} Order of a multistep method
:label: def-order-of-a-multistep-method

For a continuously differentiable map $x\colon[t,t+kh]\to E$ let

$$
\mathcal L_hx(t)=\sum_{j=0}^k\bigl(\alpha_j\,x(t+jh)-h\beta_j\,x'(t+jh)\bigr).
$$

Let $p\ge1$ be an integer. The method has *order at least* $p$ if $\mathcal L_hx(t)=O(h^{p+1})$ for every function $x\colon\mathbb{R}\to\mathbb{R}$ of class $C^\infty$ and every $t\in\mathbb{R}$. Its *order* is the largest $p$ with this property. The method is *consistent* if it has
order at least $1$.
:::

If $x$ is a solution of $x'=f(t,x)$, then the values $x(t_n),\dots,x(t_{n+k})$ satisfy the equation of the method up to the error $\mathcal L_hx(t_n)$.

:::{prf:theorem} Conditions for the order
:label: thm-order-conditions-for-multistep-methods

Let $c_0=\sum_j\alpha_j$ and, for $q\ge1$,

$$
c_q=\frac1{q!}\Bigl(\sum_{j=0}^k\alpha_j\,j^q-q\sum_{j=0}^k\beta_j\,j^{q-1}\Bigr).
$$

For $p\ge1$ the following are equivalent.

1. The method has order at least $p$.
1. $c_0=c_1=\dots=c_p=0$.
1. $\mathcal L_hP=0$ for every polynomial $P$ of degree at most $p$ and every $h>0$.
1. $\rho(\zeta)-\sigma(\zeta)\log\zeta=O\bigl((\zeta-1)^{p+1}\bigr)$ for $\zeta\to1$.

In this case $\rho(\zeta)-\sigma(\zeta)\log\zeta=c_{p+1}(\zeta-1)^{p+1}+O\bigl((\zeta-1)^{p+2}\bigr)$, and the following holds for maps $x\colon[t_0,T]\to E$ of class $C^{p+1}$. If $\|x^{(p+1)}\|\le M$ on $[t,t+kh]$, then

$$
\|\mathcal L_hx(t)\|\le K\,M\,h^{p+1},\qquad K=\sum_{j=0}^k\Bigl(\frac{|\alpha_j|\,j^{p+1}}{(p+1)!}+\frac{|\beta_j|\,j^p}{p!}\Bigr),
$$

and $\mathcal L_hx(t)=c_{p+1}h^{p+1}x^{(p+1)}(t)+o(h^{p+1})$ uniformly for $t_0\le t\le T-kh$. In particular, the method is consistent if and only if $\rho(1)=0$ and $\rho'(1)=\sigma(1)$.
:::

:::{prf:proof}
Let $x$ be of class $C^{p+1}$ near $t$. We insert the Taylor expansions

$$
\begin{aligned}
x(t+jh)&=\sum_{q=0}^p\frac{(jh)^q}{q!}\,x^{(q)}(t)+R_j,\\
h\,x'(t+jh)&=\sum_{q=1}^p\frac{h\,(jh)^{q-1}}{(q-1)!}\,x^{(q)}(t)+h\,R'_j
\end{aligned}
$$

into the definition and get

$$
\mathcal L_hx(t)=\sum_{q=0}^pc_qh^qx^{(q)}(t)+\sum_{j=0}^k\bigl(\alpha_jR_j-h\beta_jR'_j\bigr).\tag{$*$}
$$

If $\|x^{(p+1)}\|\le M$, then $\|R_j\|\le\frac{M(jh)^{p+1}}{(p+1)!}$ and $\|R_j'\|\le\frac{M(jh)^p}{p!}$ by {prf:ref}`thm-taylor-bound`(1). So the last sum is at most $K\,M\,h^{p+1}$. Hence (2) implies (1) and the bound for $\mathcal L_hx(t)$. If $x$ is a polynomial of degree at most $p$, then all remainders are $0$.
So (2) implies (3), and for $x(s)=s^q$ with $q\le p$ and $t=0$ we get $\mathcal L_hx(0)=c_q\,q!\,h^q$. So each of the conditions (1) and (3) implies (2).

For $x(s)=e^s$ and $t=0$ we expand the exponentials and get for all complex $h$

$$
\rho(e^h)-h\,\sigma(e^h)=\sum_{q=0}^\infty c_qh^q .
$$

With $h=\log\zeta$ this is $\rho(\zeta)-\sigma(\zeta)\log\zeta=\sum_qc_q(\log\zeta)^q$ for $\zeta$ near $1$. Since $\frac{\log\zeta}{\zeta-1}\to1$ for $\zeta\to1$, this proves that (2) and (4) are equivalent, and the formula with $c_{p+1}$.

Let (2) hold, and let $x$ be of class $C^{p+1}$ on $[t_0,T]$. We apply $(*)$ to $x$ and to its Taylor polynomial $x_t$ of degree $p+1$ at the point $t$. For this polynomial the formula with $p+1$ in place of $p$ has no remainders, so $\mathcal L_hx_t(t)=c_{p+1}h^{p+1}x^{(p+1)}(t)$. The derivative of order $p+1$ of
$x-x_t$ at $s$ is $x^{(p+1)}(s)-x^{(p+1)}(t)$. By {prf:ref}`thm-heine-cantor` its norm for $|s-t|\le kh$ is at most a number $\omega(kh)$ with $\omega(kh)\to0$ for $h\to0$. So the bound that we have proved gives $\|\mathcal L_h(x-x_t)(t)\|\le K\,\omega(kh)\,h^{p+1}$. The last claim is the case $p=1$ of (2), because $c_0=\rho(1)$ and
$c_1=\rho'(1)-\sigma(1)$.
:::

The number $c_{p+1}$ of a method of order $p$ is called its *error constant*. It is $\frac12$ for Euler's method, $-\frac1{12}$ for the trapezoidal method, and $\frac13$ for the midpoint method, and the orders are $1$, $2$, and $2$.

:::{prf:proposition} Methods with a given first polynomial
:label: prop-multistep-methods-with-given-first-polynomial

Let $\rho$ be a monic real polynomial of degree $k\ge1$ with $\rho(1)=0$.

1. There is exactly one polynomial $\sigma$ of degree at most $k$ such that the method with the polynomials $\rho$ and $\sigma$ has order at least $k+1$.
1. There is exactly one polynomial $\sigma$ of degree at most $k-1$ such that this method, which is explicit, has order at least $k$.
:::

:::{prf:proof}
Near $\zeta=1$ we have $\log\zeta=(\zeta-1)\,u(\zeta)$ with a power series $u$ in $\zeta-1$ with real coefficients and $u(1)=1$, and $\rho(\zeta)$ is divisible by $\zeta-1$. So $\frac{\rho(\zeta)}{\log\zeta}=\sum_{m\ge0}g_m(\zeta-1)^m$ with real numbers $g_m$. By
{prf:ref}`thm-order-conditions-for-multistep-methods`(4), division by $\log\zeta$ shows that the order is at least $p$ if and only if

$$
\sum_{m\ge0}g_m(\zeta-1)^m-\sigma(\zeta)=O\bigl((\zeta-1)^p\bigr)\qquad(\zeta\to1).
$$

For $p=k+1$ and a polynomial $\sigma$ of degree at most $k$ this means $\sigma(\zeta)=\sum_{m=0}^kg_m(\zeta-1)^m$, and for $p=k$ and a polynomial of degree at most $k-1$ it means $\sigma(\zeta)=\sum_{m=0}^{k-1}g_m(\zeta-1)^m$.
:::

(sec-zero-stability)=
## Stability and convergence

:::{prf:definition} Zero-stability and convergence
:label: def-zero-stability-and-convergence

Consider a linear multistep method with $k$ steps.

1. It is *zero-stable* if for every continuous function $f\colon[t_0,T]\times\mathbb{R}\to\mathbb{R}$ that is Lipschitz in $y$ there are $h_0>0$ and $K\ge0$ such that the following holds for $h\le h_0$ and $\delta\ge0$. Let $y_0,\dots,y_N$ and $z_0,\dots,z_N$ be real numbers, and let

   $$
   \begin{aligned}
   d_n&=\frac1h\sum_{j=0}^k\alpha_jy_{n+j}-\sum_{j=0}^k\beta_jf(t_{n+j},y_{n+j}),\\
   d'_n&=\frac1h\sum_{j=0}^k\alpha_jz_{n+j}-\sum_{j=0}^k\beta_jf(t_{n+j},z_{n+j})
   \end{aligned}
   $$

   for $0\le n\le N-k$. If $|y_n-z_n|\le\delta$ for $n<k$ and $|d_n-d'_n|\le\delta$ for all $n\le N-k$, then $|y_n-z_n|\le K\delta$ for all $n\le N$.
1. It is *convergent* if for every such $f$, every solution $x$ of $x'=f(t,x)$ on $[t_0,T]$, and every $\varepsilon>0$ there are $h_1,\delta_1>0$ such that the points $x_0,\dots,x_N$ of the method satisfy $|x(t_n)-x_n|\le\varepsilon$ for all $n\le N$ if $h\le h_1$ and $|x_n-x(t_0)|\le\delta_1$ for all $n<k$.
:::

So zero-stability means that small changes of the start values and small errors in the single steps change the result by at most a fixed multiple, which does not depend on the number of steps. The root condition ({prf:ref}`def-root-condition`) for a monic polynomial says that all its zeros $\zeta$ satisfy
$|\zeta|\le1$ and that the zeros with $|\zeta|=1$ are simple.

:::{prf:lemma} Recurrences that satisfy the root condition
:label: lem-stability-of-multistep-recurrences

Let $k\ge1$, and let $\rho=\sum_{j=0}^k\alpha_j\zeta^j$ be a monic real polynomial of degree $k$ that satisfies the root condition. There is $M\ge1$ that depends only on $\rho$ with the following property. Let $\Lambda,\delta\ge0$ with $2M\Lambda h\le1$, let $N\ge k$, and let $e_0,\dots,e_N\in E$ satisfy

$$
\Bigl\|\sum_{j=0}^k\alpha_je_{n+j}\Bigr\|\le h\,\Bigl(\Lambda\max_{m\le n+k}\|e_m\|+\delta\Bigr)\qquad(0\le n\le N-k).
$$

Then

$$
\max_{n\le N}\|e_n\|\le2M\,e^{2M\Lambda(T-t_0)}\,\Bigl(\max_{n<k}\|e_n\|+(T-t_0)\,\delta\Bigr).
$$
:::

:::{prf:proof}
Let $C$ be the matrix with $k$ rows that has the entries $1$ directly above the diagonal, the last row $-\alpha_0,\dots,-\alpha_{k-1}$, and zeros elsewhere. It is the transposed companion matrix of $\rho$. So its powers are bounded ({prf:ref}`prop-powers-of-companion-matrices`). Let $M$ be the supremum, over $m\ge0$, of the greatest sum of the
absolute values of the entries in a row of $C^m$. Since $C^0=1$, we have $M\ge1$. With the maximum norm on $E^k$ we have $\|C^mU\|\le M\|U\|$ for all $U\in E^k$.

Let $g_n=\sum_j\alpha_je_{n+j}$, $U_n=(e_n,\dots,e_{n+k-1})$, and $G_n=(0,\dots,0,g_n)$. Then $U_{n+1}=CU_n+G_n$, and so $U_n=C^nU_0+\sum_{l<n}C^{n-1-l}G_l$. Let $a_n=\max_{m<n+k}\|e_m\|$ for $0\le n\le N-k+1$. Then $\|g_l\|\le h(\Lambda a_{l+1}+\delta)$, and for $n\ge1$

$$
a_n\le M\Bigl(a_0+\sum_{l<n}\|g_l\|\Bigr)\le M(a_0+nh\,\delta)+M\Lambda h\sum_{l=1}^na_l .
$$

Since $M\Lambda h\,a_n\le\frac12a_n$, it follows with $A=2M(a_0+(T-t_0)\delta)$ and $\eta=2M\Lambda h$ that

$$
a_n\le A+\eta\sum_{l=1}^{n-1}a_l\qquad(1\le n\le N-k+1).
$$

By induction $a_n\le A(1+\eta)^{n-1}\le A\,e^{\eta N}$, because $A+\eta\sum_{l=1}^{n-1}A(1+\eta)^{l-1}=A(1+\eta)^{n-1}$. As $\eta N=2M\Lambda(T-t_0)$, this is the claim for $n=N-k+1$.
:::

:::{prf:theorem} Zero-stability and the root condition
:label: thm-zero-stability-and-the-root-condition

A linear multistep method is zero-stable if and only if its first characteristic polynomial $\rho$ satisfies the root condition.
:::

:::{prf:proof}
Let $\rho$ satisfy the root condition, and let $f$ be given, with the Lipschitz constant $L$. In the situation of {prf:ref}`def-zero-stability-and-convergence`(1) let $e_n=y_n-z_n$. Then

$$
\sum_j\alpha_je_{n+j}=h\,(d_n-d_n')+h\sum_j\beta_j\bigl(f(t_{n+j},y_{n+j})-f(t_{n+j},z_{n+j})\bigr).
$$

So {prf:ref}`lem-stability-of-multistep-recurrences` applies with $\Lambda=L\sum_j|\beta_j|$ for all small $h$. It gives the constant $K=2M\,e^{2M\Lambda(T-t_0)}(1+T-t_0)$. If $N<k$, then $|y_n-z_n|\le\delta$ for all $n\le N$.

Conversely, suppose that the root condition does not hold. By {prf:ref}`thm-bounded-solutions-of-a-recurrence`(1) the recurrence $\sum_j\alpha_ju_{n+j}=0$ has an unbounded complex solution. Its real part or its imaginary part is an unbounded real solution $(u_n)$. Let $f=0$, $y_n=u_n$, $z_n=0$, and
$\delta=\max_{n<k}|u_n|$. Then $d_n=d'_n=0$. If the method were zero-stable, we would have $|u_n|\le K\delta$ for all $n\le N$ and all large $N$, a contradiction.
:::

For a one-step method in this class, $\rho=\zeta-1$, and the root condition holds.

:::{prf:theorem} Convergence of multistep methods
:label: thm-convergence-of-multistep-methods

1. A linear multistep method is convergent if and only if it is consistent and zero-stable.
1. Let a linear multistep method be zero-stable and of order at least $p$. Let $f$ be as in the conventions, and let $x$ be a solution of $x'=f(t,x)$ on $[t_0,T]$ of class $C^{p+1}$. There are $C\ge0$ and $h_0>0$ such that for $h\le h_0$ and all start values the points $x_0,\dots,x_N$ of the method satisfy

   $$
   \max_{n\le N}\|x(t_n)-x_n\|\le C\,\Bigl(\max_{n<k}\|x(t_n)-x_n\|+h^p\Bigr).
   $$
:::

:::{prf:proof}
Let $x$ be a solution, and let $e_n=x(t_n)-x_n$. By the definition of $\mathcal L_h$

$$
\sum_j\alpha_je_{n+j}=\mathcal L_hx(t_n)+h\sum_j\beta_j\bigl(f(t_{n+j},x(t_{n+j}))-f(t_{n+j},x_{n+j})\bigr).
$$

Let $\delta(h)$ be the supremum of $\frac1h\|\mathcal L_hx(t)\|$ for $t_0\le t\le T-kh$. If the method is zero-stable, then {prf:ref}`thm-zero-stability-and-the-root-condition` and {prf:ref}`lem-stability-of-multistep-recurrences` with $\Lambda=L\sum_j|\beta_j|$ give for small $h$

$$
\max_{n\le N}\|e_n\|\le2M\,e^{2M\Lambda(T-t_0)}\Bigl(\max_{n<k}\|e_n\|+(T-t_0)\,\delta(h)\Bigr).
$$

(2) By {prf:ref}`thm-order-conditions-for-multistep-methods` $\delta(h)=O(h^p)$, and this is the claim.

(1) Let the method be zero-stable and consistent. We show $\delta(h)\to0$ for $h\to0$. Since $\sum_j\alpha_j=0$ and $\sum_jj\alpha_j=\sum_j\beta_j$,

$$
\mathcal L_hx(t)=\sum_j\alpha_j\bigl(x(t+jh)-x(t)-jh\,x'(t)\bigr)-h\sum_j\beta_j\bigl(x'(t+jh)-x'(t)\bigr).
$$

Let $\omega$ be the modulus of continuity of $x'$, that is, $\omega(s)$ is the supremum of $\|x'(t)-x'(t')\|$ for $|t-t'|\le s$. By the mean value inequality ({prf:ref}`thm-mean-value-inequality`(2)) $\|\mathcal L_hx(t)\|\le h\,\omega(kh)\sum_j\bigl(j|\alpha_j|+|\beta_j|\bigr)$, and $\omega(kh)\to0$ by
{prf:ref}`thm-heine-cantor`. Moreover $x(t_n)\to x(t_0)$ for $n<k$. So the method is convergent.

Conversely, let the method be convergent. First let $f=0$ and $x=0$, and suppose that the root condition does not hold. As in the proof of {prf:ref}`thm-zero-stability-and-the-root-condition` there is an unbounded real sequence $(u_n)$ with $\sum_j\alpha_ju_{n+j}=0$. Let $\delta_1$ belong to $\varepsilon=1$, and let $\eta>0$ with $\eta|u_n|\le\delta_1$
for $n<k$. The points $x_n=\eta u_n$ are points of the method for every $N$, so $|\eta u_n|\le1$ for all $n$, a contradiction. Hence $\rho$ satisfies the root condition, and the method is zero-stable.

Now let $f=0$, $x=1$, and $x_n=1$ for $n<k$. Then $x_k=-\sum_{j<k}\alpha_j=1-\rho(1)$ does not depend on $h$. So $\rho(1)=0$. This zero is simple by the root condition, and so $\rho'(1)\ne0$. Finally let $f=1$ and $x(t)=t-t_0$. With $c=\frac{\sigma(1)}{\rho'(1)}$ the points $x_n=nhc$ satisfy

$$
\sum_j\alpha_jx_{n+j}=hc\,\bigl(n\rho(1)+\rho'(1)\bigr)=h\,\sigma(1)=h\sum_j\beta_j ,
$$

so they are points of the method, and $x_n\to0$ for $h\to0$ and $n<k$. Since $x(t_N)-x_N=(T-t_0)(1-c)$, we get $c=1$. So $\rho'(1)=\sigma(1)$, and the method is consistent by {prf:ref}`thm-order-conditions-for-multistep-methods`.
:::

The start values $x_1,\dots,x_{k-1}$ are usually computed by a one-step method. By (2) it is enough that their errors are $O(h^p)$.

(sec-adams-and-bdf-methods)=
## Adams methods and backward differentiation formulas

:::{prf:theorem} Adams methods
:label: thm-adams-methods

Let $k\ge1$, and write $f_m=f(t_m,x_m)$. Consider the methods

$$
x_{n+k}=x_{n+k-1}+\int_{t_{n+k-1}}^{t_{n+k}}P(t)\,dt,\qquad x_{n+k}=x_{n+k-1}+\int_{t_{n+k-1}}^{t_{n+k}}Q(t)\,dt,
$$

where $P$ is the polynomial of degree at most $k-1$ with $P(t_{n+j})=f_{n+j}$ for $0\le j\le k-1$, and $Q$ is the polynomial of degree at most $k$ with $Q(t_{n+j})=f_{n+j}$ for $0\le j\le k$.

1. The first one is the *Adams–Bashforth method* with $k$ steps. It is an explicit linear multistep method of order $k$.
1. The second one is the *Adams–Moulton method* with $k$ steps. It is an implicit linear multistep method of order $k+1$.
1. Both methods have $\rho(\zeta)=\zeta^{k-1}(\zeta-1)$ and are zero-stable. By their orders, they are the methods of {prf:ref}`prop-multistep-methods-with-given-first-polynomial` for this polynomial.
:::

:::{prf:proof}
Let $\ell_0,\dots,\ell_m$ be the real polynomials of degree $m$ with $\ell_j(i)=1$ for $i=j$ and $\ell_j(i)=0$ for the other integers $i$ with $0\le i\le m$, where $m=k-1$ for $P$ and $m=k$ for $Q$. By {prf:ref}`thm-lagrange-interpolation` the interpolating polynomial is $\sum_j\ell_j(s)f_{n+j}$ at the time $t_n+sh$. So both methods are
linear multistep methods with $\beta_j=\int_{k-1}^k\ell_j(s)\,ds$. In the second one $\beta_k>0$, because $\ell_k(s)=\prod_{i<k}\frac{s-i}{k-i}$ is positive for $s>k-1$. The zeros of $\rho$ are $1$, which is simple, and $0$, so the root condition holds.

Let $x$ be a real polynomial. If $x'$ has degree at most $m$, then it is its own interpolating polynomial, and so $\mathcal L_hx=0$. By {prf:ref}`thm-order-conditions-for-multistep-methods`(3) the order is at least $m+1$. For the polynomial $x$ with $x(0)=0$ and $x'(s)=\prod_{i=0}^m(s-i)$, the interpolating polynomial for $t=0$ and $h=1$ is $0$, and

$$
\mathcal L_1x(0)=\int_{k-1}^k\prod_{i=0}^m(s-i)\,ds .
$$

On $(k-1,k)$ the product is positive for $m=k-1$ and negative for $m=k$, so the integral is not $0$. Since $x$ has degree $m+2$, the order is not larger than $m+1$.
:::

The first Adams–Bashforth methods are Euler's method and

$$
\begin{aligned}
x_{n+2}&=x_{n+1}+\tfrac h2(3f_{n+1}-f_n),\\
x_{n+3}&=x_{n+2}+\tfrac h{12}(23f_{n+2}-16f_{n+1}+5f_n),\\
x_{n+4}&=x_{n+3}+\tfrac h{24}(55f_{n+3}-59f_{n+2}+37f_{n+1}-9f_n).
\end{aligned}
$$

The first Adams–Moulton methods are the trapezoidal method and

$$
\begin{aligned}
x_{n+2}&=x_{n+1}+\tfrac h{12}(5f_{n+2}+8f_{n+1}-f_n),\\
x_{n+3}&=x_{n+2}+\tfrac h{24}(9f_{n+3}+19f_{n+2}-5f_{n+1}+f_n).
\end{aligned}
$$

For the next family of methods we need a test for the root condition that uses only the coefficients. For a real polynomial $p(\zeta)=\sum_{i=0}^na_i\zeta^i$ with $n\ge1$ and $a_n\ne0$ let

$$
p^*(\zeta)=\zeta^n\,p(1/\zeta)=\sum_{i=0}^na_{n-i}\zeta^i,\qquad p_1(\zeta)=\frac{a_n\,p(\zeta)-a_0\,p^*(\zeta)}\zeta .
$$

The numerator vanishes at $0$, so $p_1$ is a polynomial of degree at most $n-1$. Its coefficient of $\zeta^{n-1}$ is $a_n^2-a_0^2$.

:::{prf:lemma} Zeros in the unit disc
:label: lem-schur-criterion

Let $p$ be a real polynomial of degree $n\ge1$ with the leading coefficient $a_n$ and the constant term $a_0$.

1. Let $|a_0|<|a_n|$. All zeros $\zeta$ of $p$ satisfy $|\zeta|<1$ if and only if all zeros of $p_1$ do.
1. Let all zeros $\zeta$ of $p$ satisfy $|\zeta|\le1$. Then $|a_0|\le|a_n|$, and if $|a_0|<|a_n|$, then all zeros of $p_1$ satisfy $|\zeta|\le1$.
:::

:::{prf:proof}
Let $z_1,\dots,z_n$ be the zeros of $p$, with multiplicities. Since $p$ is real, the numbers $\bar z_i$ are the same numbers in another order. So $p(\zeta)=a_n\prod_i(\zeta-z_i)$ and $p^*(\zeta)=a_n\prod_i(1-\bar z_i\zeta)$. For complex numbers $z$ and $\zeta$

$$
|1-\bar z\zeta|^2-|\zeta-z|^2=(1-|z|^2)(1-|\zeta|^2).
$$

Hence, if $|z_i|\le1$ for all $i$, then $|p^*(\zeta)|\le|p(\zeta)|$ for $|\zeta|\ge1$.

(2) We have $|a_0|=|a_n|\prod_i|z_i|\le|a_n|$. Let $|a_0|<|a_n|$ and $|\zeta|>1$. Then $p(\zeta)\ne0$ and

$$
|\zeta\,p_1(\zeta)|\ge|a_n|\,|p(\zeta)|-|a_0|\,|p^*(\zeta)|\ge(|a_n|-|a_0|)\,|p(\zeta)|>0 .
$$

(1) If all zeros of $p$ satisfy $|z_i|<1$, then the same inequality holds for $|\zeta|\ge1$. Conversely, let all zeros of $p_1$ lie in the open unit disc. The polynomial $q=\zeta p_1=a_np-a_0p^*$ has degree $n$, and its zeros also lie there. Moreover $q^*=a_np^*-a_0p$, and so $a_nq+a_0q^*=(a_n^2-a_0^2)\,p$. For $|\zeta|\ge1$ we have
$q(\zeta)\ne0$ and $|q^*(\zeta)|\le|q(\zeta)|$, and hence

$$
(a_n^2-a_0^2)\,|p(\zeta)|\ge(|a_n|-|a_0|)\,|q(\zeta)|>0 .
$$
:::

:::{prf:theorem} Backward differentiation formulas
:label: thm-backward-differentiation-formulas

Let $k\ge1$. For points $x_n,\dots,x_{n+k}\in E$ let $q$ be the polynomial of degree at most $k$ with $q(t_{n+j})=x_{n+j}$ for $0\le j\le k$. The *backward differentiation formula* with $k$ steps is the method with the equation $q'(t_{n+k})=f(t_{n+k},x_{n+k})$.

1. With the backward differences $\nabla^0x_m=x_m$ and $\nabla^{i+1}x_m=\nabla^ix_m-\nabla^ix_{m-1}$ the equation is

   $$
   \sum_{i=1}^k\frac1i\,\nabla^ix_{n+k}=h\,f(t_{n+k},x_{n+k}).
   $$

   After division by $\sum_{i=1}^k\frac1i$ this is an implicit linear multistep method with $k$ steps.
1. The order of the method is $k$.
1. The method is zero-stable for $1\le k\le6$, and it is not zero-stable for $k=7$.
:::

:::{prf:proof}
(1) For $\theta\in\mathbb{R}$ let

$$
r(\theta)=\sum_{i=0}^k\frac{\theta(\theta+1)\dotsm(\theta+i-1)}{i!}\,\nabla^ix_{n+k}.
$$

For an integer $0\le m\le k$ we have $r(-m)=\sum_i(-1)^i\binom mi\nabla^ix_{n+k}=x_{n+k-m}$, because the operator $x_m\mapsto x_{m-1}$ is $1-\nabla$. So $r(\theta)=q(t_{n+k}+\theta h)$ by the uniqueness of the interpolating polynomial ({prf:ref}`thm-lagrange-interpolation`). The derivative of $\theta(\theta+1)\dotsm(\theta+i-1)$ at $0$ is $(i-1)!$. So
$h\,q'(t_{n+k})=r'(0)=\sum_{i=1}^k\frac1i\nabla^ix_{n+k}$. The coefficient of $x_{n+k}$ is $\sum_i\frac1i$.

(2) Let $x$ be a real polynomial of degree at most $k$. Then $q=x$ for the points $x_{n+j}=x(t_{n+j})$, and so $\mathcal L_hx=0$, and the order is at least $k$ by {prf:ref}`thm-order-conditions-for-multistep-methods`(3). For $x(s)=\prod_{i=0}^k(s-i)$, $t=0$, and $h=1$ the interpolating polynomial is $0$, and $x'(k)=k!\ne0$. So $\mathcal L_1x(0)\ne0$, and the order is not
$k+1$.

(3) For $k=1$ we have $\rho=\zeta-1$. In general $\rho(1)=0$, because $\nabla1=0$. Let $p$ be the quotient of $\rho$ by $\zeta-1$, multiplied by a positive integer such that the coefficients become integers. If all zeros of $p$ satisfy $|\zeta|<1$, then $\rho$ satisfies the root condition. We apply {prf:ref}`lem-schur-criterion`(1) to $p$, to $p_1$, and so on, and after each
step we divide by a positive common factor of the coefficients. The following lists contain the coefficients of these polynomials, beginning with the leading one, down to the degree $1$.

$$
\begin{aligned}
k=2\colon\ &(3,-1)\\
k=3\colon\ &(11,-7,2),\ (13,-7)\\
k=4\colon\ &(25,-23,13,-3),\ (77,-67,32),\ (109,-67)\\
k=5\colon\ &(137,-163,137,-63,12),\ (745,-863,685,-267),\\
&(60467,-57505,34988),\ (19091,-11501)\\
k=6\colon\ &(147,-213,237,-163,62,-10),\\
&(21509,-30691,33209,-21591,6984),\\
&(2364919,-2910521,2756347,-1428885),\\
&(20637463,-17112857,13713664),\ (413869,-206179)
\end{aligned}
$$

In each list the last coefficient has a smaller absolute value than the first one, and the zero of the last polynomial, of degree $1$, lies in the open unit disc. So by the lemma all zeros of all these polynomials do. For $k=7$ the lists are

$$
\begin{aligned}
&(1089,-1851,2559,-2341,1334,-430,60),\\
&(8043,-13537,18413,-16387,8838,-2430),\\
&(19594983,-29133917,36091783,-29019017,12729708),\\
&(1103657307,-1001989285,1232276591,-983518033),\\
&(4798774195,2030751691,7167712264).
\end{aligned}
$$

If all zeros of $p$ satisfied $|\zeta|\le1$, then by {prf:ref}`lem-schur-criterion`(2) the same would hold for the last polynomial. But its constant term is larger than its leading coefficient, which contradicts the first claim of {prf:ref}`lem-schur-criterion`(2). So $\rho$ has a zero with $|\zeta|>1$.
:::

For $k=2$ and $k=3$ the formulas are

$$
\begin{aligned}
x_{n+2}-\tfrac43x_{n+1}+\tfrac13x_n&=\tfrac23h\,f_{n+2},\\
x_{n+3}-\tfrac{18}{11}x_{n+2}+\tfrac9{11}x_{n+1}-\tfrac2{11}x_n&=\tfrac6{11}h\,f_{n+3},
\end{aligned}
$$

and for $k=1$ the formula is the implicit Euler method. The backward differentiation formulas are not zero-stable for any $k\ge7$. The proof of this fact is not given here.

:::{prf:proposition} Predictor and corrector
:label: prop-predictor-corrector-methods

Let $(\alpha_j,\beta_j)$ be a zero-stable linear multistep method with $k$ steps and order at least $p\ge1$, the *corrector*. Let $(\alpha^*_j,\beta^*_j)$ be an explicit linear multistep method with $k$ steps, the *predictor*. Consider the recursion

$$
\begin{aligned}
x^*_{n+k}&=\sum_{j<k}\bigl(-\alpha_j^*x_{n+j}+h\beta^*_jf(t_{n+j},x_{n+j})\bigr),\\
x_{n+k}&=\sum_{j<k}\bigl(-\alpha_jx_{n+j}+h\beta_jf(t_{n+j},x_{n+j})\bigr)+h\beta_kf(t_{n+k},x^*_{n+k}).
\end{aligned}
$$

Let $x$ be a solution of $x'=f(t,x)$ on $[t_0,T]$ of class $C^{p+1}$.

1. Let the predictor have order at least $p-1$, or let $p=1$ and $\sum_j\alpha_j^*=0$. There are $C\ge0$ and $h_0>0$ such that for $h\le h_0$ and all start values

   $$
   \max_{n\le N}\|x(t_n)-x_n\|\le C\,\Bigl(\max_{n<k}\|x(t_n)-x_n\|+h^p\Bigr).
   $$

1. (Milne's device.) Let the predictor have order at least $p$, and let $c^*$ and $c$ be the numbers $c_{p+1}$ of {prf:ref}`thm-order-conditions-for-multistep-methods` for the predictor and for the corrector, with $c^*\ne c$. If $x_{n+j}=x(t_{n+j})$ for $0\le j<k$, then

   $$
   x(t_{n+k})-x_{n+k}=\frac c{c^*-c}\,(x_{n+k}-x^*_{n+k})+o(h^{p+1}),
   $$

   uniformly in $n$.
:::

:::{prf:proof}
Let $\mathcal L_h$ and $\mathcal L_h^*$ belong to the corrector and to the predictor. Let $y_n=x(t_n)$, and let $y^*_{n+k}$ be the value of the predictor for the exact values $y_n,\dots,y_{n+k-1}$. By the definition of $\mathcal L_h^*$ we have $y_{n+k}-y^*_{n+k}=\mathcal L^*_hx(t_n)$. Let $\hat y_{n+k}$ be the value of the corrector for $y_n,\dots,y_{n+k-1}$ and
$y^*_{n+k}$. Then

$$
y_{n+k}-\hat y_{n+k}=\mathcal L_hx(t_n)+h\beta_k\bigl(f(t_{n+k},y_{n+k})-f(t_{n+k},y^*_{n+k})\bigr).
$$

(1) Here $\mathcal L_h^*x(t_n)=O(h^p)$ and $\mathcal L_hx(t_n)=O(h^{p+1})$ uniformly in $n$, by {prf:ref}`thm-order-conditions-for-multistep-methods`, or by the mean value inequality for the predictor if $p=1$. So $y_{n+k}-\hat y_{n+k}=O(h^{p+1})$. Let $e_n=y_n-x_n$, and let $m_n=\max_{j<k}\|e_{n+j}\|$. The values $y_{n+k}^*$ and $x^*_{n+k}$ differ by at most
$C_1m_n$ for $h\le T-t_0$, where $C_1=\sum_{j<k}\bigl(|\alpha_j^*|+(T-t_0)L|\beta_j^*|\bigr)$. So

$$
\Bigl\|\sum_{j=0}^k\alpha_je_{n+j}\Bigr\|\le hL\Bigl(\sum_{j<k}|\beta_j|+|\beta_k|\,C_1\Bigr)m_n+\|y_{n+k}-\hat y_{n+k}\|,
$$

and {prf:ref}`lem-stability-of-multistep-recurrences` gives the claim.

(2) Now $x_{n+j}=y_{n+j}$ for $j<k$, so $x^*_{n+k}=y^*_{n+k}$ and $x_{n+k}=\hat y_{n+k}$. By {prf:ref}`thm-order-conditions-for-multistep-methods`

$$
\begin{aligned}
y_{n+k}-x^*_{n+k}&=c^*h^{p+1}x^{(p+1)}(t_n)+o(h^{p+1}),\\
y_{n+k}-x_{n+k}&=c\,h^{p+1}x^{(p+1)}(t_n)+o(h^{p+1}),
\end{aligned}
$$

where the second formula uses that the term with $\beta_k$ is $O(h^{p+2})$. So $x_{n+k}-x^*_{n+k}=(c^*-c)\,h^{p+1}x^{(p+1)}(t_n)+o(h^{p+1})$, and the claim follows.
:::

So the difference of the two values, which is known in the computation, is an estimate of the error of the step. For the Adams–Bashforth method with two steps, where $c^*=\frac5{12}$, and the trapezoidal method, where $c=-\frac1{12}$, the factor is $-\frac16$. For $x'=x$, $h=0.1$, $x_0=1$, and $x_1=e^{0.1}$ the predicted value is $1.220947$ and the corrected one
is $1.221477$. The estimate of the error is $-8.8\cdot10^{-5}$, and the error is $e^{0.2}-1.221477=-7.4\cdot10^{-5}$.

(sec-first-dahlquist-barrier)=
## The greatest order of a zero-stable method

A method with $k$ steps has $2k+1$ free coefficients, and the order $2k$ can be reached. Zero-stable methods cannot have such a high order.

:::{prf:theorem} First Dahlquist barrier
:label: thm-first-dahlquist-barrier

Let a linear multistep method with $k$ steps be zero-stable and have order at least $p\ge1$.

1. If $k$ is odd, then $p\le k+1$. If $k$ is even, then $p\le k+2$.
1. If $\beta_k\le0$, in particular if the method is explicit, then $p\le k$.
:::

:::{prf:proof}
*Step 1.* Let $g_n=\frac1{2n+1}$ for $n\ge0$, and define $\gamma_1,\gamma_2,\dots$ recursively by $g_n=\sum_{\nu=1}^n\gamma_\nu g_{n-\nu}$ for $n\ge1$. We claim that $\gamma_\nu>0$ for all $\nu$ and $\sum_{\nu=1}^n\gamma_\nu<1$ for all $n$. We have $\gamma_1=g_1=\frac13$. The quotients $\frac{g_{m+1}}{g_m}=1-\frac2{2m+3}$ increase strictly with $m$. Let
$n\ge1$ and $\gamma_1,\dots,\gamma_n>0$. Then

$$
\gamma_{n+1}=g_{n+1}-\sum_{\nu=1}^n\gamma_\nu g_{n+1-\nu}=\sum_{\nu=1}^n\gamma_\nu g_{n-\nu}\Bigl(\frac{g_{n+1}}{g_n}-\frac{g_{n+1-\nu}}{g_{n-\nu}}\Bigr)>0 .
$$

Since $g_{n-\nu}>g_n$ for $1\le\nu\le n$, we get $g_n>g_n\sum_{\nu=1}^n\gamma_\nu$. This proves the claim. By the definition of the $\gamma_\nu$, for small $|w|$

$$
\Bigl(\sum_{n\ge0}\frac{w^n}{2n+1}\Bigr)^{-1}=1-\sum_{\nu\ge1}\gamma_\nu w^\nu .
$$

*Step 2.* By {prf:ref}`thm-zero-stability-and-the-root-condition` $\rho$ satisfies the root condition. Since $p\ge1$, $\rho(1)=0$, and this zero is simple. We substitute $\zeta=\frac{z+1}{z-1}$ and consider the polynomials of degree at most $k$

$$
R(z)=\Bigl(\frac{z-1}2\Bigr)^k\rho\Bigl(\frac{z+1}{z-1}\Bigr)=\sum_{j=0}^ka_jz^j,\qquad S(z)=\Bigl(\frac{z-1}2\Bigr)^k\sigma\Bigl(\frac{z+1}{z-1}\Bigr).
$$

Then $R(1)=\alpha_k=1$ and $S(1)=\beta_k$. Since $\rho(\zeta)=(\zeta-1)\rho_1(\zeta)$ with $\rho_1(1)=\rho'(1)\ne0$ and $\zeta-1=\frac2{z-1}$, we have $a_k=0$ and $a_{k-1}=2^{1-k}\rho'(1)\ne0$. If $R(z)=0$, then $z\ne1$ and $\rho(\zeta)=0$, so $|\zeta|\le1$. This means $|z+1|\le|z-1|$, that is, $\operatorname{Re}z\le0$. So the real polynomial
$R$ is $a_{k-1}$ times a product of factors $z+u$ with $u\ge0$ and $z^2+2uz+u^2+v^2$ with $u\ge0$ and $v\in\mathbb{R}$. Hence all $a_j$ have the sign of $a_{k-1}$ or are $0$, and since $\sum_ja_j=R(1)=1$, we have $a_j\ge0$ for all $j$ and $a_{k-1}>0$.

*Step 3.* For real $z\to\infty$ we have $\zeta\to1$ and $\zeta-1=\frac2{z-1}$. So {prf:ref}`thm-order-conditions-for-multistep-methods`(4), multiplied by $\bigl(\frac{z-1}2\bigr)^k$, gives

$$
R(z)-S(z)\,\log\frac{z+1}{z-1}=O(z^{k-p-1})\qquad(z\to\infty).
$$

Here $\log\frac{z+1}{z-1}=\frac2z\sum_{n\ge0}\frac{z^{-2n}}{2n+1}$. We divide by this function, which is $\frac2z(1+O(z^{-2}))$. By Step 1

$$
R(z)\,\Bigl(\frac z2-\frac12\sum_{\nu\ge1}\gamma_\nu z^{1-2\nu}\Bigr)-S(z)=O(z^{k-p})\qquad(z\to\infty).\tag{$**$}
$$

*Step 4.* Let $p\ge k+1$. For $m\ge1$ the coefficient of $z^{-m}$ on the left-hand side of $(**)$ is

$$
-\frac12\sum_{\nu\ge1,\ 2\nu-1-m\ge0}\gamma_\nu\,a_{2\nu-1-m},
$$

where $a_j=0$ for $j>k$, and it is $0$ for $m<p-k$. For $m=1$ the sum contains exactly the $a_j$ with even $j$, and for $m=2$ exactly those with odd $j$, all with positive factors. Suppose $p\ge k+2$. Then $a_j=0$ for all even $j$. As $a_{k-1}>0$, the number $k-1$ is odd, and $k$ is even. If moreover $p\ge k+3$, then also $a_j=0$ for all odd $j$, a contradiction. This
proves (1).

*Step 5.* Let again $p\ge k+1$. By $(**)$ the polynomial $S$ is the part of the product with the powers $z^j$ for $j\ge0$. So

$$
\begin{aligned}
S(z)&=\frac12\sum_{j=0}^{k-1}a_j\Bigl(z^{j+1}-\sum_{\nu\ge1,\ 2\nu-1\le j}\gamma_\nu z^{j+1-2\nu}\Bigr),\\
\beta_k=S(1)&=\frac12\sum_{j=0}^{k-1}a_j\Bigl(1-\sum_{\nu\ge1,\ 2\nu-1\le j}\gamma_\nu\Bigr).
\end{aligned}
$$

By Step 1 the numbers in the last brackets are positive. So $\beta_k>0$. This proves (2).
:::

The Adams–Moulton method with $k$ steps has order $k+1$, and the Adams–Bashforth method has order $k$. So the bound for odd $k$ and the bound for explicit methods are attained. For $k=2$ the order $4=k+2$ is attained by *Milne's method*

$$
x_{n+2}=x_n+\frac h3\,(f_{n+2}+4f_{n+1}+f_n),
$$

which integrates $f$ with Simpson's rule. Here $\rho=\zeta^2-1$ and $c_5=-\frac1{90}$.

:::{prf:example} An unstable method
:label: ex-unstable-multistep-method

The explicit method $x_{n+2}+4x_{n+1}-5x_n=h\,(4f_{n+1}+2f_n)$ has $\rho=\zeta^2+4\zeta-5=(\zeta-1)(\zeta+5)$ and $\sigma=4\zeta+2$. The sums in {prf:ref}`thm-order-conditions-for-multistep-methods` are

$$
\begin{aligned}
c_0&=1+4-5=0, & c_1&=(4+2)-(4+2)=0,\\
2c_2&=(4+4)-2\cdot4=0, & 6c_3&=(4+8)-3\cdot4=0,
\end{aligned}
$$

and $24c_4=(4+16)-4\cdot4=4$. So the order is $3$, more than the order $2$ of the Adams–Bashforth method with two steps. But $\rho$ has the zero $-5$, so the method is not zero-stable and not convergent. For $f=0$ and the start values $x_0=0$ and $x_1=\varepsilon$ it gives $x_n=\frac\varepsilon6\bigl(1-(-5)^n\bigr)$. An error in the start values is multiplied by about $5$ in each
step, and a smaller step makes the result at a fixed time worse. This explains the numbers at the beginning of this page.
:::

:::{prf:example} The midpoint method
:label: ex-weakly-stable-midpoint-method

The midpoint method $x_{n+2}=x_n+2h\,f(t_{n+1},x_{n+1})$ has $\rho=\zeta^2-1$, which satisfies the root condition. So it converges with the order $2$. For the equation $x'=-x$ with $x(0)=1$ the recurrence is $x_{n+2}+2h\,x_{n+1}-x_n=0$, and its solutions are

$$
x_n=A\,\zeta_1^n+B\,\zeta_2^n,\qquad\zeta_1=-h+\sqrt{1+h^2},\quad\zeta_2=-h-\sqrt{1+h^2}.
$$

Here $\zeta_1^n$ is close to the solution $e^{-nh}$. But $|\zeta_2|>1$ for every $h>0$, and the second term grows, with alternating signs, although the exact solution tends to $0$. For $h=0.1$ and the exact start values $1$ and $e^{-0.1}$ the results are

* $x_{10}=0.3687$ at the time $1$, where the exact value is $0.3679$;
* $x_{50}=0.0178$ at the time $5$, where the exact value is $0.0067$;
* $x_{100}=1.6183$ and $x_{101}=-1.7881$ at the times $10$ and $10.1$, where the exact values are less than $0.0001$.

This does not contradict the convergence for $h\to0$ on a fixed interval. The method is called *weakly stable*, because $\rho$ has a second zero of absolute value $1$.
:::

% history

Dahlquist's paper of 1956 contains the general theory of linear multistep methods: the conditions
for the order, the root condition, and the theorem that they are necessary and sufficient for
convergence (pp. 40–46 of {cite}`Dahlquist1956`). It also contains the bounds of
{prf:ref}`thm-first-dahlquist-barrier` (Theorems 4 and 5 of {cite}`Dahlquist1956`). His proof
uses the same substitution as the proof here, with integrals for the numbers of Step 1 (pp. 49–52
of {cite}`Dahlquist1956`). Dahlquist
shows moreover that the order $2k$ can be attained for every $k$ if the root condition is dropped
(Theorem 2, p. 47 of {cite}`Dahlquist1956`). For the existence and uniqueness of the next value of
an implicit method he refers to a book of Collatz (p. 39 of {cite}`Dahlquist1956`).

The terms of this page are those of the textbooks. Atkinson treats the convergence for
non-positive coefficients $\alpha_0,\dots,\alpha_{k-1}$ first and then the general theory for the
equation $x'=\lambda x$ (Sections 6.3 and 6.8 of {cite}`Atkinson1989`). Quarteroni, Sacco, and
Saleri prove the equivalence of zero-stability and the root condition and quote the barrier
without a proof (Theorem 11.4 and Property 11.1 of {cite}`QuarteroniSaccoSaleri2000`). They state
that the backward differentiation formulas are zero-stable only for at most six steps, and refer
to Cryer (p. 492 of {cite}`QuarteroniSaccoSaleri2000`). They also state the orders of the methods
with a predictor and a corrector without a proof (Property 11.3, p. 506 of
{cite}`QuarteroniSaccoSaleri2000`).

% formalisation-note

The coefficients, the characteristic polynomials, the conditions for the order, and the bound for $\mathcal L_hx$ are in the folder `LinearMultistep` of `TauCeti/Analysis/ODE`, by the Tau Ceti contributors. No declaration was found for zero-stability, the root condition, the convergence theorem, the Adams methods, the backward differentiation formulas, or
the two bounds of Dahlquist.
