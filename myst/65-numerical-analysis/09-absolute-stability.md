(sec-absolute-stability)=
# Absolute stability

Absolute stability describes the behaviour of a numerical method for differential equations with a fixed step over a long time. An absolutely stable computation does not grow when the exact solution decays. For some equations this forces an explicit method to use very small
steps, although the solution itself changes slowly, and certain implicit methods do not have this restriction.

For example, the equation $x'=-50x$ with $x(0)=1$ has the solution $e^{-50t}$, which is very small at the time $1$. Euler's method with the step $h=0.05$ multiplies the value in each step by $1-50h=-1.5$. After $20$ steps the result is $(-1.5)^{20}\approx3325$. The implicit Euler method with the
same step divides the value in each step by $1+50h=3.5$, and the result is about $10^{-11}$. Euler's method gives bounded values only for $h\le0.04$.

This page contains:

* the stability function of a Runge–Kutta method, the region of absolute stability ({prf:ref}`def-stability-function-and-region`, and {prf:ref}`prop-numerical-solutions-of-the-test-equation` and {prf:ref}`prop-form-of-the-stability-function`), and the regions of some
  methods ({prf:ref}`thm-stability-regions-of-the-first-methods`);
* linear systems ({prf:ref}`thm-absolute-stability-for-linear-systems`), stiffness ({prf:ref}`def-stiffness-quotient` and {prf:ref}`ex-stiff-linear-system`), and A-stability ({prf:ref}`def-a-stability` and {prf:ref}`prop-a-stable-methods-of-low-order`);
* the limits of explicit methods and of multistep methods ({prf:ref}`prop-stability-regions-of-explicit-methods` and {prf:ref}`thm-second-dahlquist-barrier`);
* equations with a one-sided Lipschitz condition ({prf:ref}`def-one-sided-lipschitz-condition`, {prf:ref}`prop-contractivity-from-a-one-sided-lipschitz-condition`, and {prf:ref}`thm-implicit-euler-and-midpoint-for-dissipative-equations`);
* B-stability and algebraic stability ({prf:ref}`def-b-stability-and-algebraic-stability` and {prf:ref}`thm-algebraic-stability`), and the stability of the Gauss methods and of the Radau IIA methods ({prf:ref}`thm-stability-of-gauss-and-radau-methods`).

**Conventions.** A Runge–Kutta method with $s$ stages has the coefficients $A=(a_{ij})$, $b=(b_1,\dots,b_s)^{\mathsf T}$, and $c_1,\dots,c_s$ as in {prf:ref}`def-runge-kutta-method`. We write $\mathbf 1$ for the column $(1,\dots,1)^{\mathsf T}$ with $s$ entries. A linear
multistep method with $k$ steps has the coefficients $\alpha_j,\beta_j$ with $\alpha_k=1$ and the characteristic polynomials $\rho$ and $\sigma$ as in {prf:ref}`def-linear-multistep-method`. The step $h>0$ is fixed. For an equation $x'=f(x)$, where $f$ is defined on the whole space, a *numerical solution* is a sequence
$(x_n)_{n\ge0}$ that satisfies the equations of the method for all $n\ge0$. We regard $\mathbb{C}^m$ also as a real vector space. The identity matrix is written as $1$.

(sec-stability-function)=
## The stability function and the region of absolute stability

:::{prf:definition} Stability function and region of absolute stability
:label: def-stability-function-and-region

1. The *stability function* of a Runge–Kutta method is the function

   $$
   R(z)=1+z\,b^{\mathsf T}(1-zA)^{-1}\mathbf 1\qquad(z\in\mathbb{C},\ \det(1-zA)\ne0).
   $$

   Its *region of absolute stability* $S$ is the set of all $z\in\mathbb{C}$ with $\det(1-zA)\ne0$ and $|R(z)|\le1$.
1. The *region of absolute stability* $S$ of a linear multistep method is the set of all $z\in\mathbb{C}$ with $z\beta_k\ne1$ for which the polynomial $\rho-z\sigma$, divided by its leading coefficient $1-z\beta_k$, satisfies the root condition.
:::

So $0\in S$ for every Runge–Kutta method, and $0\in S$ for a linear multistep method if and only if it is zero-stable ({prf:ref}`thm-zero-stability-and-the-root-condition`).

:::{prf:proposition} Numerical solutions of the test equation
:label: prop-numerical-solutions-of-the-test-equation

Let $\lambda\in\mathbb{C}$, and let $z=h\lambda$. Consider the equation $x'=\lambda x$ on $\mathbb{C}$.

1. If $\det(1-zA)\ne0$, then a Runge–Kutta method has exactly one family of stages at every point $y$, and the next value is $R(z)\,y$. So the numerical solutions are the sequences $x_n=R(z)^nx_0$, and they are all bounded if and only if $z\in S$.
1. If $z\beta_k\ne1$, then the numerical solutions of a linear multistep method are the solutions of the recurrence $\sum_{j=0}^k(\alpha_j-z\beta_j)\,x_{n+j}=0$, and they are all bounded if and only if $z\in S$.
:::

:::{prf:proof}
(1) The equations for the stages $X=(X_1,\dots,X_s)^{\mathsf T}$ are $X=y\mathbf 1+zAX$. So $X=y\,(1-zA)^{-1}\mathbf 1$, and the next value is $y+z\,b^{\mathsf T}X=R(z)\,y$.

(2) The recurrence is the equation of the method, and the second claim is {prf:ref}`thm-bounded-solutions-of-a-recurrence`(1).
:::

:::{prf:proposition} Form of the stability function
:label: prop-form-of-the-stability-function

Consider a Runge–Kutta method with $s$ stages.

1. If $\det(1-zA)\ne0$, then

   $$
   R(z)=\frac{\det\bigl(1-zA+z\mathbf 1b^{\mathsf T}\bigr)}{\det(1-zA)} .
   $$

   So $R$ is a quotient of two polynomials of degree at most $s$ that have the value $1$ at $0$.
1. If the method is explicit, then $R(z)=1+\sum_{j=1}^sz^j\,b^{\mathsf T}A^{j-1}\mathbf 1$, a polynomial of degree at most $s$.
1. If the method has order at least $p$, then $R(z)=e^z+O(z^{p+1})$ for $z\to0$. An explicit method with $s$ stages and order at least $s$ has the stability function $R(z)=\sum_{j=0}^s\frac{z^j}{j!}$.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-matrix-determinant-lemma` for the matrix $1-zA$ and the columns $z\mathbf 1$ and $b$. The entries of both matrices are polynomials of degree at most $1$ in $z$.

(2) The matrix $A$ has zeros on and above the diagonal. So $\det(1-zA)=1$, $A^s=0$, and $(1-zA)^{-1}=\sum_{j<s}z^jA^j$.

(3) We apply the method to $x'=x$ on $\mathbb{R}$ at the point $1$. By {prf:ref}`prop-numerical-solutions-of-the-test-equation` the next value is $R(h)$ for small $h$, and the exact solution is $e^h$. So $R(h)-e^h=O(h^{p+1})$ for $h\to0$, $h>0$. Since $R(z)-e^z$ is a power series in $z$ near $0$, its
coefficients of $z^j$ for $j\le p$ are $0$. The second claim follows with (2).
:::

:::{prf:theorem} Regions of some methods
:label: thm-stability-regions-of-the-first-methods

The regions $S$ of the following methods are as stated.

1. Euler's method: $S=\{z:|1+z|\le1\}$.
1. The implicit Euler method: $S=\{z:|1-z|\ge1\}$.
1. The trapezoidal method and the implicit midpoint method: $S=\{z:\operatorname{Re}z\le0\}$.
1. The midpoint method with two steps: $S=\{iy:-1<y<1\}$.
1. The classical Runge–Kutta method: $S\cap\mathbb{R}=[\xi,0]$, where $\xi\approx-2.7853$ is the real zero of $z^3+4z^2+12z+24$.
1. The Adams–Bashforth method with two steps: $S\cap\mathbb{R}=[-1,0]$.
:::

:::{prf:proof}
(1) and (2) The stability functions are $1+z$ and $\frac1{1-z}$. The point $z=1$, where $\det(1-zA)=0$, does not satisfy $|1-z|\ge1$.

(3) The next value $y'$ for $x'=\lambda x$ satisfies $y'=y+\frac z2(y+y')$ in both methods. So $R(z)=\frac{2+z}{2-z}$ for $z\ne2$. Moreover $|2+z|\le|2-z|$ if and only if $\operatorname{Re}z\le0$.

(4) The polynomial $\zeta^2-2z\zeta-1$ has zeros $\zeta_1$ and $\zeta_2$ with $\zeta_1\zeta_2=-1$ and $\zeta_1+\zeta_2=2z$. If it satisfies the root condition, then $|\zeta_1|=|\zeta_2|=1$. So $\zeta_2=-\overline{\zeta_1}$, and $z=\frac12(\zeta_1-\overline{\zeta_1})=iy$ with $y=\operatorname{Im}\zeta_1$ and
$|y|\le1$. For $y=\pm1$ we would have $\zeta_1=\zeta_2=\pm i$. Conversely, let $z=iy$ with $|y|<1$. The zeros are $iy\pm\sqrt{1-y^2}$. They are different and have absolute value $1$.

(5) By {prf:ref}`prop-form-of-the-stability-function`(3) and {prf:ref}`thm-classical-runge-kutta-method` $R(z)=1+z+\frac{z^2}2+\frac{z^3}6+\frac{z^4}{24}$. For real $z$

$$
R(z)=\frac14+\frac{(2z+3)^2}{12}+\frac{z^2(z+2)^2}{24}>0 .
$$

So $z\in S$ means $R(z)\le1$, that is, $z\,(z^3+4z^2+12z+24)\le0$. The second factor has the derivative $3z^2+8z+12>0$. So it increases, and it is positive for $z\ge0$. Hence the condition is $\xi\le z\le0$.

(6) The polynomial is $\zeta^2-\bigl(1+\frac32z\bigr)\zeta+\frac z2$. By {prf:ref}`prop-root-condition-in-degree-two`(3) $z\in S$ for real $z$ if and only if $|z|\le2$ and $\bigl|1+\frac32z\bigr|\le1+\frac z2$, and not both $\frac z2=1$ and $1+\frac32z=\pm2$. The second condition means $z\le0$ and $z\ge-1$.
:::

(sec-stiffness)=
## Linear systems and stiffness

:::{prf:theorem} Linear systems
:label: thm-absolute-stability-for-linear-systems

Let $B\in M_m(\mathbb{C})$ be diagonalisable, and consider the equation $x'=Bx$ on $\mathbb{C}^m$. Take a Runge–Kutta method with $\det(1-h\lambda A)\ne0$ for all eigenvalues $\lambda$ of $B$, or a linear multistep method with $h\lambda\beta_k\ne1$ for all eigenvalues $\lambda$ of $B$.

1. All numerical solutions are bounded if and only if $h\lambda\in S$ for every eigenvalue $\lambda$ of $B$.
1. Suppose that $\mathbb{C}^m$ has an orthonormal basis of eigenvectors of $B$, and take a Runge–Kutta method with $h\lambda\in S$ for every eigenvalue $\lambda$ of $B$. Then every numerical solution satisfies $\|x_{n+1}\|\le\|x_n\|$ for all $n$ in the Euclidean norm.
:::

:::{prf:proof}
Let $v_1,\dots,v_m$ be a basis of eigenvectors, with $Bv_i=\lambda_iv_i$. We write all points that occur in the equations of the method in this basis. Since the equations are linear, $(x_n)$ with $x_n=\sum_iu_{n,i}v_i$ is a numerical solution of $x'=Bx$ if and only if, for every $i$, the sequence $(u_{n,i})_n$ is a numerical solution of
$u'=\lambda_iu$. The sequence $(x_n)$ is bounded if and only if all its coordinate sequences are bounded. So (1) follows from {prf:ref}`prop-numerical-solutions-of-the-test-equation`. In (2) we have $u_{n+1,i}=R(h\lambda_i)\,u_{n,i}$, and hence

$$
\|x_{n+1}\|^2=\sum_i|R(h\lambda_i)|^2\,|u_{n,i}|^2\le\sum_i|u_{n,i}|^2=\|x_n\|^2 .
$$
:::

The matrices with such an orthonormal basis are the normal matrices. For other diagonalisable matrices the norms $\|x_n\|$ can grow before they decrease.

:::{prf:definition} Stiffness quotient
:label: def-stiffness-quotient

Let $B\in M_m(\mathbb{C})$, and let $\operatorname{Re}\lambda<0$ for every eigenvalue $\lambda$ of $B$. The *stiffness quotient* of the equation $x'=Bx$ is

$$
\frac{\max_\lambda|\operatorname{Re}\lambda|}{\min_\lambda|\operatorname{Re}\lambda|},
$$

where $\lambda$ runs through the eigenvalues of $B$. The equation is called *stiff* if this number is large.
:::

For nonlinear equations, and also for a single equation such as $x'=-50\,(x-\cos t)$, the word has no precise meaning. An initial value problem is called stiff if an explicit method needs a much smaller step for its stability than for the accuracy of the result.

:::{prf:definition} A-stability and L-stability
:label: def-a-stability

Let a Runge–Kutta method or a linear multistep method with the region of absolute stability $S$ be given.

1. The method is *A-stable* if $z\in S$ for all $z\in\mathbb{C}$ with $\operatorname{Re}z<0$.
1. Let $0<\alpha\le\frac\pi2$. The method is *A($\alpha$)-stable* if $z\in S$ for all $z=-re^{i\varphi}$ with $r>0$ and $-\alpha<\varphi<\alpha$.
1. A Runge–Kutta method is *L-stable* if it is A-stable and $R(z)\to0$ for $|z|\to\infty$.
:::

So A-stability is the same as A($\frac\pi2$)-stability. For an A-stable method and an equation $x'=Bx$ with a diagonalisable matrix $B$ whose eigenvalues have negative real parts, all numerical solutions are bounded for every step $h$. If the method is L-stable, then components that decay fast are almost removed in
a single step, even if the step is large.

:::{prf:proposition} Some A-stable methods
:label: prop-a-stable-methods-of-low-order

1. The implicit Euler method is L-stable. The trapezoidal method and the implicit midpoint method are A-stable, but not L-stable.
1. The backward differentiation formula with two steps is A-stable.
:::

:::{prf:proof}
(1) This follows from {prf:ref}`thm-stability-regions-of-the-first-methods` and its proof, since $\frac1{1-z}\to0$ and $\frac{2+z}{2-z}\to-1$ for $|z|\to\infty$.

(2) Here $\rho=\zeta^2-\frac43\zeta+\frac13$ and $\sigma=\frac23\zeta^2$. Let $\zeta\ne0$ and $w=\frac1\zeta$. If $\rho(\zeta)=z\,\sigma(\zeta)$, then

$$
z=q(w)=\frac32\Bigl(1-\frac43w+\frac13w^2\Bigr).
$$

For $w=e^{it}$ and $c=\cos t$ we have $\operatorname{Re}q(w)=\frac32-2c+\frac12(2c^2-1)=(1-c)^2\ge0$. By {prf:ref}`cor-maximum-modulus-boundary`(1) for the function $e^{-q}$, which satisfies $|e^{-q}|=e^{-\operatorname{Re}q}$, we get $\operatorname{Re}q(w)\ge0$ for all $|w|\le1$. So if $\operatorname{Re}z<0$, then all zeros of $\rho-z\sigma$ satisfy
$|\zeta|<1$. Its leading coefficient $1-\frac23z$ is not $0$. So $z\in S$.
:::

:::{prf:example} A stiff system
:label: ex-stiff-linear-system

Consider the equation

$$
x'=\begin{pmatrix}998&1998\\-999&-1999\end{pmatrix}x,\qquad x(0)=\begin{pmatrix}1\\0\end{pmatrix}.
$$

The eigenvalues are $-1$ with the eigenvector $(2,-1)$ and $-1000$ with the eigenvector $(-1,1)$. So the stiffness quotient is $1000$. The first coordinate of the solution is $2e^{-t}-e^{-1000t}$. After a very short time it is practically $2e^{-t}$, and at the time $1$ it is $0.735759$. A Runge–Kutta method with $N$ steps
of length $h=\frac1N$ gives for it the value $2R(-h)^N-R(-1000h)^N$. The results are as follows.

1. Euler's method: about $-9\cdot10^{19}$ for $N=10$, $-3\cdot10^{95}$ for $N=100$, $-5\cdot10^{16}$ for $N=480$, and $0.73505$ for $N=520$. The condition $1000h\in[0,2]$ means $N\ge500$.
1. The implicit Euler method: $0.77109$ for $N=10$ and $0.73942$ for $N=100$.
1. The trapezoidal method: $0.06486$ for $N=10$ and $0.735753$ for $N=100$. In the first case the part of the eigenvalue $-1000$ is multiplied in each step by $-\frac{49}{51}$, so it does not grow, but it decays much too slowly.
1. The Radau IIA method with two stages, which is L-stable: $0.735749$ for $N=10$.
:::

(sec-second-dahlquist-barrier)=
## Limits of explicit methods and of multistep methods

:::{prf:proposition} Explicit methods
:label: prop-stability-regions-of-explicit-methods

Let an explicit Runge–Kutta method or an explicit linear multistep method have order at least $1$. Then its region of absolute stability is bounded. In particular, the method is not A($\alpha$)-stable for any $\alpha>0$.
:::

:::{prf:proof}
For a Runge–Kutta method $R$ is a polynomial, and $R(z)=1+z+O(z^2)$ for $z\to0$ by {prf:ref}`prop-form-of-the-stability-function`. So $R$ is not constant, and $|R(z)|\to\infty$ for $|z|\to\infty$.

For a multistep method let $z\in S$. Since $\beta_k=0$, the polynomial $\rho-z\sigma$ is monic, and it is a product of $k$ factors $\zeta-\zeta_i$ with $|\zeta_i|\le1$. So $|\alpha_j-z\beta_j|\le\binom kj$ for all $j$. If some $\beta_j\ne0$, then this inequality shows that $S$ is bounded. If $\sigma=0$, then
$\rho(1)=\rho'(1)=0$ by {prf:ref}`thm-order-conditions-for-multistep-methods`. So $\rho-z\sigma=\rho$ has a multiple zero at $1$, and $S$ is empty.
:::

:::{prf:theorem} Second Dahlquist barrier
:label: thm-second-dahlquist-barrier

Let a linear multistep method be zero-stable and A-stable, and let it have order at least $1$.

1. The method is implicit, and its order is at most $2$.
1. If the order is $2$, then the error constant $c_3$ satisfies

   $$
   \frac{c_3}{\sigma(1)}\le-\frac1{12}.
   $$

   Equality holds if and only if $2(\zeta-1)\,\sigma(\zeta)=(\zeta+1)\,\rho(\zeta)$. The trapezoidal method has this property, and it is the only one with $k=1$.
:::

:::{prf:proof}
By {prf:ref}`prop-stability-regions-of-explicit-methods` the method is implicit. Assume from now on that the order is at least $2$.

*Step 1.* Let $|\zeta|>1$. If $\operatorname{Re}z<0$, then $z\in S$, so $1-z\beta_k\ne0$ and $\rho(\zeta)-z\sigma(\zeta)=(1-z\beta_k)\prod_{i=1}^k(\zeta-\zeta_i)$ with $|\zeta_i|\le1$, where the $\zeta_i$ depend on $z$. So

$$
|\rho(\zeta)-z\,\sigma(\zeta)|\ge|1-z\beta_k|\,(|\zeta|-1)^k>0 .
$$

For $z=-t$ and $t\to0$, $t>0$, we get $|\rho(\zeta)|\ge(|\zeta|-1)^k>0$. Let $q=\frac{\sigma(\zeta)}{\rho(\zeta)}$. If $\operatorname{Re}q<0$, then $z=\frac1q$ has a negative real part and $\rho(\zeta)-z\sigma(\zeta)=0$, a contradiction. Hence $\rho(\zeta)\ne0$ and
$\operatorname{Re}\frac{\sigma(\zeta)}{\rho(\zeta)}\ge0$ for all $|\zeta|>1$.

*Step 2.* Consider the rational function

$$
d(\zeta)=\frac{\sigma(\zeta)}{\rho(\zeta)}-\frac{\zeta+1}{2(\zeta-1)} .
$$

By {prf:ref}`thm-order-conditions-for-multistep-methods` $\rho(1)=0$ and $\rho'(1)=\sigma(1)$, and $\rho'(1)\ne0$, because the method is zero-stable ({prf:ref}`thm-zero-stability-and-the-root-condition`). Moreover $\rho(\zeta)=\sigma(\zeta)\log\zeta+c_3(\zeta-1)^3+O((\zeta-1)^4)$ for $\zeta\to1$. We divide by $\rho(\zeta)\log\zeta$, where
$\rho(\zeta)=\sigma(1)(\zeta-1)+O((\zeta-1)^2)$ and $\log\zeta=(\zeta-1)+O((\zeta-1)^2)$. The result is

$$
\frac{\sigma(\zeta)}{\rho(\zeta)}=\frac1{\log\zeta}-\frac{c_3}{\sigma(1)}(\zeta-1)+O\bigl((\zeta-1)^2\bigr).
$$

For the trapezoidal method the number $\frac{c_3}{\sigma(1)}$ is $-\frac1{12}$. So

$$
d(\zeta)=\kappa\,(\zeta-1)+O\bigl((\zeta-1)^2\bigr)\quad(\zeta\to1),\qquad\kappa=-\frac{c_3}{\sigma(1)}-\frac1{12} .
$$

*Step 3.* We show $\operatorname{Re}d(\zeta)\ge0$ for all $|\zeta|>1$. Since $(\zeta+1)(\bar\zeta-1)$ has the real part $|\zeta|^2-1$, Step 1 gives

$$
\operatorname{Re}d(\zeta)\ge-\frac{|\zeta|^2-1}{2\,|\zeta-1|^2}\qquad(|\zeta|>1).
$$

Let $\varepsilon>0$. By Step 2 there is $\eta>0$ with $|d(\zeta)|\le\varepsilon$ for $0<|\zeta-1|<\eta$. For $|\zeta-1|\ge\eta$ the right-hand side is at least $-\frac{|\zeta|^2-1}{2\eta^2}$. So there is $r_0>1$ with $\operatorname{Re}d(\zeta)\ge-\varepsilon$ for $1<|\zeta|\le r_0$. The function $g(w)=d\bigl(\frac1w\bigr)$ is rational and has no
poles for $0<|w|<1$. It also has none at $0$, because $\frac\sigma\rho\to\beta_k$ for $|\zeta|\to\infty$. By {prf:ref}`cor-maximum-modulus-boundary`(1) for the function $e^{-g}$ on the discs $|w|\le\frac1r$ with $1<r\le r_0$, we get $|e^{-g}|\le e^\varepsilon$, and so $\operatorname{Re}g\ge-\varepsilon$ for all $|w|<1$. This holds for every
$\varepsilon>0$.

*Step 4.* For $\zeta=1+t$ with $t>0$ Step 3 gives $\kappa t+O(t^2)\ge0$. So $\kappa\ge0$, that is, $\frac{c_3}{\sigma(1)}\le-\frac1{12}$. In particular $c_3\ne0$, and by {prf:ref}`thm-order-conditions-for-multistep-methods` the order is $2$. This proves (1) and the inequality.

Let $\kappa=0$, and suppose $d\ne0$. Then $d(\zeta)=\kappa'(\zeta-1)^m+O((\zeta-1)^{m+1})$ with $m\ge2$ and a real number $\kappa'\ne0$. For $\zeta=1+te^{i\varphi}$ with $t>0$ and $|\varphi|<\frac\pi2$ we have $|\zeta|>1$ and $\operatorname{Re}d(\zeta)=\kappa't^m\cos(m\varphi)+O(t^{m+1})$. Since $m\ge2$, the numbers $m\varphi$ cover the
interval $(-\pi,\pi)$, so $\kappa'\cos(m\varphi)<0$ for some $\varphi$. This contradicts Step 3. So $d=0$, which is the stated equation. Conversely, $d=0$ implies $\kappa=0$. For $k=1$ we have $\rho=\zeta-1$, and the equation is $\sigma=\frac12(\zeta+1)$.
:::

Zero-stability cannot be omitted in this theorem. The method with $\rho=(\zeta-1)^2$ and $\sigma=\frac12(\zeta^2-1)$ has order $3$. For $\operatorname{Re}z<0$ the zeros of $\rho-z\sigma$ are $1$ and $\frac{2+z}{2-z}$, so the method is A-stable. But it is not zero-stable. The error constant of the backward differentiation formula
with two steps is $c_3=-\frac29$, and $\frac{c_3}{\sigma(1)}=-\frac13$.

(sec-one-sided-lipschitz)=
## Equations with a one-sided Lipschitz condition

For nonlinear equations the sign of $\operatorname{Re}\lambda$ is replaced by the following condition.

:::{prf:definition} One-sided Lipschitz condition
:label: def-one-sided-lipschitz-condition

Let $E$ be a real inner product space, let $J\subseteq\mathbb{R}$ be an interval, and let $m\in\mathbb{R}$. A map $f\colon J\times E\to E$ satisfies the *one-sided Lipschitz condition* with the constant $m$ if

$$
\langle f(t,x)-f(t,y),\,x-y\rangle\le m\,\|x-y\|^2\qquad(t\in J,\ x,y\in E).
$$

If this holds with $m=0$, then $f$ is called *dissipative*.
:::

A map that is Lipschitz in the second variable with the constant $L$ satisfies the condition with $m=L$, by the Cauchy–Schwarz inequality. But $m$ can be much smaller, and it can be negative. For $f(t,x)=Bx$ with a square matrix $B$ the smallest possible $m$ is the largest eigenvalue of $\frac12(B+B^*)$. This is the
logarithmic norm of $B$ for the Euclidean norm ({prf:ref}`prop-properties-logarithmic-norm`(3)).

:::{prf:proposition} Distance of two solutions
:label: prop-contractivity-from-a-one-sided-lipschitz-condition

Let $f\colon J\times E\to E$ satisfy the one-sided Lipschitz condition with the constant $m$, and let $x$ and $y$ be solutions of $x'=f(t,x)$ on $J$. Then

$$
\|x(t)-y(t)\|\le e^{m(t-s)}\,\|x(s)-y(s)\|\qquad(s,t\in J,\ s\le t).
$$
:::

:::{prf:proof}
Let $\varphi(t)=\|x(t)-y(t)\|^2$. Then $\varphi'=2\langle f(t,x)-f(t,y),x-y\rangle\le2m\varphi$. So the derivative of $e^{-2mt}\varphi(t)$ is not positive, and this function decreases ({prf:ref}`thm-derivative-monotone`).
:::

:::{prf:theorem} Implicit Euler method and implicit midpoint method
:label: thm-implicit-euler-and-midpoint-for-dissipative-equations

Let $E$ be a real Hilbert space. Let $f\colon[t_0,T]\times E\to E$ be continuous, Lipschitz in the second variable with some constant $L$, and let $f$ satisfy the one-sided Lipschitz condition with the constant $m$. Let $h>0$ and $t_0\le t\le T-h$.

1. If $hm<1$, then for every $y\in E$ there is exactly one $z\in E$ with $z=y+h\,f(t+h,z)$, the next value of the implicit Euler method. If $z'$ belongs to $y'$, then

   $$
   \|z-z'\|\le\frac1{1-hm}\,\|y-y'\|.
   $$

1. Let $m\le0$, let $x$ be a solution of $x'=f(t,x)$ on $[t_0,T]$ of class $C^2$ with $\|x''\|\le M$, and let $x_0,\dots,x_N$ be the points of the implicit Euler method on an equidistant grid with the step $h$. Then

   $$
   \|x(t_n)-x_n\|\le\|x(t_0)-x_0\|+(t_n-t_0)\,\frac{Mh}2\qquad(0\le n\le N).
   $$

1. If $m\le0$, then for every $y\in E$ there is exactly one $z\in E$ with $z=y+h\,f\bigl(t+\frac h2,\frac{y+z}2\bigr)$, the next value of the implicit midpoint method. If $z'$ belongs to $y'$, then $\|z-z'\|\le\|y-y'\|$.
:::

:::{prf:proof}
(1) Let $G(z)=z-h\,f(t+h,z)$. For $z,z'\in E$ let $\delta=z-z'$ and $\gamma=G(z)-G(z')$. Then

$$
\langle\gamma,\delta\rangle\ge(1-hm)\,\|\delta\|^2,\qquad\|\gamma\|\le(1+hL)\,\|\delta\| .
$$

We have to solve $G(z)=y$. For $\varepsilon>0$ consider the map $\Phi(z)=z-\varepsilon\,(G(z)-y)$. Then

$$
\|\Phi(z)-\Phi(z')\|^2=\|\delta\|^2-2\varepsilon\langle\gamma,\delta\rangle+\varepsilon^2\|\gamma\|^2\le\bigl(1-2\varepsilon(1-hm)+\varepsilon^2(1+hL)^2\bigr)\|\delta\|^2 .
$$

For small $\varepsilon$ the factor lies in $(0,1)$. So $\Phi$ is a contraction and has exactly one fixed point ({prf:ref}`thm-banach-fixed-point`). If $G(z)=y$ and $G(z')=y'$, then $(1-hm)\|\delta\|^2\le\langle y-y',\delta\rangle\le\|y-y'\|\,\|\delta\|$.

(2) Let $r=x(t_{n+1})-x(t_n)-h\,x'(t_{n+1})$. By {prf:ref}`thm-taylor-bound`(1) at the point $t_{n+1}$ we have $\|r\|\le\frac{Mh^2}2$. Since $x(t_{n+1})=x(t_n)+r+h\,f(t_{n+1},x(t_{n+1}))$, the point $x(t_{n+1})$ is the next value for $x(t_n)+r$. By (1) with $m=0$

$$
\|x(t_{n+1})-x_{n+1}\|\le\|x(t_n)+r-x_n\|\le\|x(t_n)-x_n\|+\frac{Mh^2}2 .
$$

(3) The points $z$ with the stated property correspond to the points $X=\frac{y+z}2$ with $X=y+\frac h2f\bigl(t+\frac h2,X\bigr)$. By (1) with $\frac h2$ in place of $h$ and the time $t$ there is exactly one such $X$. Let $X'$ belong to $y'$, and let $\phi=f\bigl(t+\frac h2,X\bigr)-f\bigl(t+\frac h2,X'\bigr)$. Then $(z-z')-(y-y')=h\phi$ and
$(z-z')+(y-y')=2(X-X')$. So $\|z-z'\|^2-\|y-y'\|^2=2h\langle\phi,X-X'\rangle\le0$.
:::

The bound in (2) does not contain the Lipschitz constant $L$. So the implicit Euler method is accurate for a stiff equation as soon as the step is small for the solution itself. But the iteration $z\mapsto y+h\,f(t+h,z)$ converges in general only for $hL<1$. So for a stiff equation the value $z$ is computed in another way, for instance with the derivative of $f$.

(sec-algebraic-stability)=
## B-stability and algebraic stability

:::{prf:definition} B-stability and algebraic stability
:label: def-b-stability-and-algebraic-stability

Consider a Runge–Kutta method with $s$ stages.

1. It is *BN-stable* if the following holds for every real inner product space $E$, every continuous dissipative map $f\colon\mathbb{R}\times E\to E$, all $t\in\mathbb{R}$ and $h>0$, and all $y,y'\in E$. If $z$ and $z'$ are next values that belong to stages at $(t,y)$ and at $(t,y')$ with the step $h$, then $\|z-z'\|\le\|y-y'\|$. It is
   *B-stable* if this holds for all such maps $f$ that do not depend on $t$.
1. It is *algebraically stable* if $b_i\ge0$ for all $i$ and the symmetric matrix $M=(m_{ij})$ with

   $$
   m_{ij}=b_ia_{ij}+b_ja_{ji}-b_ib_j
   $$

   is positive semidefinite.
:::

So two numerical solutions of a dissipative equation do not move away from each other, as is the case for two exact solutions. Algebraic stability is a condition on finitely many numbers.

:::{prf:theorem} Algebraic stability
:label: thm-algebraic-stability

Consider a Runge–Kutta method with $s$ stages and the numbers $m_{ij}$ of {prf:ref}`def-b-stability-and-algebraic-stability`.

1. Let $E$ be a real inner product space, let $d,v_1,\dots,v_s\in E$ and $h\in\mathbb{R}$, and let $Y_i=d+h\sum_ja_{ij}v_j$ and $w=d+h\sum_ib_iv_i$. Then

   $$
   \|w\|^2=\|d\|^2+2h\sum_ib_i\,\langle v_i,Y_i\rangle-h^2\sum_{i,j}m_{ij}\,\langle v_i,v_j\rangle .
   $$

1. If the method is algebraically stable, then it is BN-stable, and $|R(z)|\le1$ for all $z\in\mathbb{C}$ with $\operatorname{Re}z\le0$ and $\det(1-zA)\ne0$. If moreover $b_i>0$ for all $i$, then it is A-stable.
1. If the method is BN-stable and the numbers $c_1,\dots,c_s$ are different, then it is algebraically stable.
:::

:::{prf:proof}
(1) We have $\|w\|^2=\|d\|^2+2h\sum_ib_i\langle v_i,d\rangle+h^2\sum_{i,j}b_ib_j\langle v_i,v_j\rangle$ and $\langle v_i,d\rangle=\langle v_i,Y_i\rangle-h\sum_ja_{ij}\langle v_i,v_j\rangle$. Moreover $2\sum_{i,j}b_ia_{ij}\langle v_i,v_j\rangle=\sum_{i,j}(b_ia_{ij}+b_ja_{ji})\langle v_i,v_j\rangle$.

(2) By {prf:ref}`thm-characterisations-of-positive-semidefinite-matrices` there are real columns $w_1,\dots,w_l$ with $M=\sum_rw_rw_r^{\mathsf T}$. So

$$
\sum_{i,j}m_{ij}\langle v_i,v_j\rangle=\sum_r\Bigl\|\sum_i(w_r)_iv_i\Bigr\|^2\ge0
$$

for all $v_i\in E$. Let $X_i$ and $X_i'$ be stages at $(t,y)$ and $(t,y')$ for a dissipative map $f$. We apply (1) with $d=y-y'$ and $v_i=f(t+c_ih,X_i)-f(t+c_ih,X'_i)$. Then $Y_i=X_i-X'_i$, $w=z-z'$, and $\langle v_i,Y_i\rangle\le0$. So $\|z-z'\|\le\|y-y'\|$.

The space $\mathbb{C}$ with $\langle x,y\rangle=\operatorname{Re}(x\bar y)$ is a real inner product space, and for $\operatorname{Re}z\le0$ the map $x\mapsto zx$ is dissipative on it. For $h=1$, $y=1$, and $y'=0$ we get $|R(z)|\le1$ by {prf:ref}`prop-numerical-solutions-of-the-test-equation`. Now let all $b_i>0$ and $\operatorname{Re}z<0$, and suppose
$X=zAX$ for a column $X\ne0$. Then (1) with $d=0$, $h=1$, and $v_i=zX_i$, for which $Y_i=X_i$, gives

$$
0\le|w|^2\le2\operatorname{Re}z\,\sum_ib_i|X_i|^2<0,
$$

a contradiction. So $\det(1-zA)\ne0$.

(3) Let $\zeta_1,\dots,\zeta_s\in\mathbb{C}$ with $\operatorname{Re}\zeta_i\le0$. Since the $c_i$ are different, there is a continuous function $\lambda\colon\mathbb{R}\to\mathbb{C}$ with $\operatorname{Re}\lambda\le0$ and $\lambda(c_i)=\zeta_i$ for all $i$. For $\varepsilon>0$ the map $f(t,x)=\varepsilon\lambda(t)\,x$ on $\mathbb{C}$ is continuous and
dissipative. We consider the stages at $(0,1)$ with the step $1$. Their equations are $X_i=1+\varepsilon\sum_ja_{ij}\zeta_jX_j$. For small $\varepsilon$ they have exactly one solution, and $X_i\to1$ for $\varepsilon\to0$. At $(0,0)$ we take the stages $0$. By BN-stability the next value $w$ for the $X_i$ satisfies $|w|\le1$. So (1) with $d=1$, $h=1$,
$v_i=\varepsilon\zeta_iX_i$, and $Y_i=X_i$ gives

$$
2\sum_ib_i\operatorname{Re}(\zeta_i)\,|X_i|^2\le\varepsilon\sum_{i,j}m_{ij}\operatorname{Re}\bigl(\zeta_iX_i\,\overline{\zeta_jX_j}\bigr).
$$

For $\varepsilon\to0$ we get $\sum_ib_i\operatorname{Re}\zeta_i\le0$. With $\zeta_i=-1$ for one $i$ and $\zeta_j=0$ for $j\ne i$ this is $b_i\ge0$. Now let $\zeta_i=\sqrt{-1}\,\xi_i$ with real numbers $\xi_i$. Then the left-hand side is $0$. We divide by $\varepsilon$, let $\varepsilon\to0$, and get $\sum_{i,j}m_{ij}\xi_i\xi_j\ge0$. So $M$ is positive semidefinite.
:::

:::{prf:theorem} Gauss methods and Radau IIA methods
:label: thm-stability-of-gauss-and-radau-methods

Let $s\ge1$.

1. The Gauss method with $s$ stages is algebraically stable, with $M=0$. We have $\det(1-zA)\ne0$ and $|R(z)|\le1$ for all $z$ with $\operatorname{Re}z\le0$, and $|R(iy)|=1$ for all real $y$. So the method is B-stable and A-stable, but not L-stable.
1. The Radau IIA method with $s$ stages is algebraically stable, and $\det(1-zA)\ne0$ for all $z$ with $\operatorname{Re}z\le0$. The method is B-stable and L-stable.
:::

:::{prf:proof}
Both methods are collocation methods with different nodes $c_i$ and with weights $b_i>0$, and $c_i\in(0,1]$ for all $i$. So they satisfy $C(s)$ and $B(s)$ ({prf:ref}`thm-collocation-methods`). The formula $\sum_ib_ig(c_i)$ is equal to $\int_0^1g(\theta)\,d\theta$ for all polynomials $g$ of degree at most $2s-1$ for the Gauss method, and of degree at most
$2s-2$ for the Radau IIA method.

*Algebraic stability.* The matrix $V=(c_i^{k-1})$ with $1\le i,k\le s$ is invertible ({prf:ref}`prop-vandermonde-determinant`). By $C(s)$ and $B(s)$ the entry of $V^{\mathsf T}MV$ with the indices $k$ and $l$ is

$$
\begin{aligned}
\sum_{i,j}c_i^{k-1}m_{ij}c_j^{l-1}&=\frac1l\sum_ib_ic_i^{k+l-1}+\frac1k\sum_jb_jc_j^{k+l-1}-\frac1{kl}\\
&=\Bigl(\frac1k+\frac1l\Bigr)\Bigl(\sum_ib_ic_i^{k+l-1}-\frac1{k+l}\Bigr).
\end{aligned}
$$

For the Gauss method this is $0$ for all $k$ and $l$, so $M=0$. For the Radau IIA method it is $0$ unless $k=l=s$. Let $g(\theta)=(\theta-1)\prod_i(\theta-c_i)^2$, where the product is over the nodes $c_i\ne1$. Then $g$ is monic of degree $2s-1$ and vanishes at all nodes, and $g(\theta)-\theta^{2s-1}$ is integrated exactly. So

$$
\sum_ib_ic_i^{2s-1}-\frac1{2s}=-\int_0^1g(\theta)\,d\theta>0 .
$$

Hence $V^{\mathsf T}MV$ is a diagonal matrix with entries $\ge0$, and $M$ is positive semidefinite ({prf:ref}`prop-rules-for-positive-semidefinite-matrices`(2)).

*The determinant.* Let $\operatorname{Re}z\le0$, and suppose $X=zAX$ with a column $X\ne0$ in $\mathbb{C}^s$. These are stages at $(0,0)$ with the step $1$ for the equation $x'=zx$. By {prf:ref}`thm-collocation-methods`(1) there is a polynomial $u$ of degree at most $s$ with $u(0)=0$, $u(c_i)=X_i$, and $u'(c_i)=zX_i$. Let
$u=\theta v$. The function $g=|v|^2+\theta\operatorname{Re}(v'\bar v)$ is a polynomial in the real variable $\theta$ of degree at most $2s-2$, and $\theta g=\operatorname{Re}(u'\bar u)$. So $g(c_i)=\frac{\operatorname{Re}z}{c_i}|X_i|^2\le0$ and $\int_0^1g=\sum_ib_ig(c_i)\le0$. But

$$
\int_0^1g(\theta)\,d\theta=\int_0^1|v|^2\,d\theta+\frac12\int_0^1\theta\,\bigl(|v|^2\bigr)'\,d\theta=\frac12\int_0^1|v|^2\,d\theta+\frac12|v(1)|^2>0,
$$

a contradiction. So $\det(1-zA)\ne0$.

*Stability.* By {prf:ref}`thm-algebraic-stability`(2) both methods are BN-stable and A-stable, and $|R(z)|\le1$ for $\operatorname{Re}z\le0$. For the Gauss method $M=0$. So {prf:ref}`thm-algebraic-stability`(1) with $d=1$, $h=1$, and $v_i=zX_i$, where the $X_i=Y_i$ are the stages for $x'=zx$ at the point $1$, gives

$$
|R(z)|^2=1+2\operatorname{Re}z\,\sum_ib_i|X_i|^2 .
$$

For $z=iy$ this is $1$, and so $R(z)$ does not tend to $0$ for $|z|\to\infty$.

For the Radau IIA method one of the nodes is $1$, say $c_s=1$. Then $a_{sj}=b_j$ by the definition of the collocation method. So the next value is the last stage, and $R(z)$ is the last entry of $(1-zA)^{-1}\mathbf 1$. The matrix $A$ is invertible. For let $Ak=0$. The polynomial $u(\theta)=\sum_jk_j\int_0^\theta\ell_j$ has degree at
most $s$ and the $s+1$ zeros $0,c_1,\dots,c_s$, so $u=0$, and $k_i=u'(c_i)=0$ for all $i$. Therefore $(1-zA)^{-1}=-z^{-1}\,(A-z^{-1})^{-1}\to0$ for $|z|\to\infty$, and $R(z)\to0$.
:::

For $s=1$ the Radau IIA method is the implicit Euler method. For $s=2$ the stability functions are

$$
\frac{12+6z+z^2}{12-6z+z^2}\quad\text{(Gauss)}\qquad\text{and}\qquad\frac{6+2z}{6-4z+z^2}\quad\text{(Radau IIA)}.
$$

So A-stable Runge–Kutta methods exist for every order, in contrast to multistep methods.

% history

Atkinson attributes the theorem that an A-stable multistep method has at most the order $2$ to a
paper of Dahlquist from 1963 (p. 409 of {cite}`Atkinson1989`). He gives no proof, and neither do
Quarteroni, Sacco, and Saleri, nor Griffiths and Higham (Property 11.2, p. 500 of
{cite}`QuarteroniSaccoSaleri2000`) (Theorem 6.15, p. 89 of {cite}`GriffithsHigham2010`).

Quarteroni, Sacco, and Saleri state the formula with the two determinants in
{prf:ref}`prop-form-of-the-stability-function`(1) without a proof (p. 517 of
{cite}`QuarteroniSaccoSaleri2000`). In the book of Griffiths and Higham the equation of the
implicit Euler method for a scalar equation with a one-sided Lipschitz condition is the subject of
an exercise (Exercise 8.9, p. 119 of {cite}`GriffithsHigham2010`).

Dujardin and Lacroix-Violet write that Dahlquist introduced A-stability and that Butcher
introduced B-stability. They prove the A-stability of the Gauss methods with an argument of Wright
from 1970, and they refer to Ehle's work of 1968 for this result (Sections 1 and 3.3 of
{cite}`DujardinLacroixViolet2023`).

The equivalence of BN-stability and algebraic stability is a theorem of Burrage and Butcher from
1979, as Dekker reports (Theorem 2.1 of {cite}`Dekker1982`). He mentions an extension of
Hundsdorfer and Spijker to methods for which some of the numbers $c_i$ are equal. He also shows
that the method Radau IIA with two stages is algebraically stable (Example 4.2 of
{cite}`Dekker1982`).

% formalisation-note

The matrix $M$, algebraic stability, the identity in {prf:ref}`thm-algebraic-stability`(1), the equivalence of BN-stability on $\mathbb{C}$ and algebraic stability, and the uniqueness of the stages under a one-sided Lipschitz condition are in the folder `RungeKutta` of `TauCeti/Analysis/ODE`. The algebraic stability of the Gauss method with one stage and of the
Radau IIA methods with one and two stages is in `TauCeti/Examples/Analysis/ODE/RungeKutta/AlgebraicStability.lean`. These files are by the Tau Ceti contributors. Mathlib contains the matrix determinant lemma, which gives the formula in
{prf:ref}`prop-form-of-the-stability-function`(1). No declaration was found for the region of absolute stability, for A-stability and L-stability, for the second barrier, or for the stability of the Gauss and Radau methods with an arbitrary number of stages.
