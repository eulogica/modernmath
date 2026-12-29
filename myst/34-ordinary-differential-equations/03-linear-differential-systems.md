(sec-linear-differential-systems)=
# Linear differential systems

A linear differential system has the form $x'=A(t)x+b(t)$, where the coefficient $A(t)$ is a matrix, or a bounded operator, and $b(t)$ is
a vector, both continuous in $t$. Every initial value has exactly one solution, and it exists as long as the coefficients do. For example,
the solution of $x'=-2tx+1$ with $x(0)=0$ is $x(t)=e^{-t^2}\int_0^te^{r^2}\,dr$ for all real $t$.

The solutions with $b=0$ are given by a family of invertible operators, the propagator $U(t,s)$, which takes the value of a solution at
the time $s$ to its value at the time $t$. For a constant matrix $A$ this is the exponential $e^{(t-s)A}$, and the eigenvalues of $A$
determine the growth of the solutions.

This page contains the following statements.

- {prf:ref}`thm-linear-ode-global-solutions`: global solutions, and the space of solutions.
- {prf:ref}`def-propagator-linear-ode` and {prf:ref}`prop-rules-propagator`: the propagator and fundamental matrices.
- {prf:ref}`thm-liouville-formula-linear`: Liouville's formula for the determinant of the propagator.
- {prf:ref}`thm-variation-of-constants-linear`: variation of constants.
- {prf:ref}`prop-commuting-coefficients-propagator`: coefficients that commute, and constant coefficients.
- {prf:ref}`lem-exponential-polynomials-independent` and {prf:ref}`thm-form-of-the-matrix-exponential`: the functions of which the entries
  of $e^{tA}$ consist.
- {prf:ref}`thm-growth-of-the-matrix-exponential`: growth, convergence to zero, and boundedness of the solutions of $x'=Ax$.
- {prf:ref}`def-logarithmic-norm`, {prf:ref}`prop-properties-logarithmic-norm`, and {prf:ref}`thm-growth-bound-logarithmic-norm`: the
  logarithmic norm and the bound that it gives for the propagator.
- {prf:ref}`prop-nonnegative-solutions-metzler`: systems whose solutions stay nonnegative.
- {prf:ref}`thm-linear-equations-of-order-n`, {prf:ref}`def-wronskian`, and {prf:ref}`prop-wronskian-of-solutions`: linear equations of
  order $n$ and the Wronskian.

**Conventions.** On this page $\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$, and $E$ is a Banach space over $\mathbb{K}$, for example
$\mathbb{K}^n$ with any norm. The Banach algebra $B(E)$ consists of the bounded linear operators on $E$, with the operator norm
({prf:ref}`def-operator-norm`), and $1$ is its unit. For $E=\mathbb{K}^n$ it is the algebra $M_n(\mathbb{K})$ of the matrices with $n$
rows and columns, and $n\ge1$. An *interval* is a connected subset of $\mathbb{R}$ with more than one point; it may be open, closed,
half-open, bounded, or unbounded. The derivative of a curve on an interval $I$ is the derivative within $I$
({prf:ref}`def-integral-curve`), that is, the one-sided derivative at an end point that belongs to $I$. The integral of a continuous curve
is the one of {prf:ref}`lem-continuous-curves`. The exponential $e^A=\exp(A)$ of $A\in B(E)$ is that of {prf:ref}`def-banach-exponential`.

## Solutions and the propagator

:::{prf:theorem} Global solutions of linear equations
:label: thm-linear-ode-global-solutions

Let $I$ be an interval, and let $A\colon I\to B(E)$ and $b\colon I\to E$ be continuous.

1. For every $s\in I$ and $x_0\in E$ there is exactly one differentiable map $x\colon I\to E$ with

   $$
   x'(t)=A(t)x(t)+b(t)\quad\text{for all }t\in I,\qquad x(s)=x_0 .
   $$

1. The solutions $x\colon I\to E$ of $x'=A(t)x$ form a vector space over $\mathbb{K}$, and for every $s\in I$ the map $x\mapsto x(s)$ is a
   linear bijection from this space onto $E$. So the space has dimension $n$ if $E=\mathbb{K}^n$, and solutions $x_1,\dots,x_k$ are
   linearly independent if and only if the vectors $x_1(s),\dots,x_k(s)$ are linearly independent for one $s\in I$, or equivalently for
   every $s\in I$.
:::

:::{prf:proof}
(1) Let first $I=[\alpha,\beta]$ be compact. Let $K\ge0$ and $B\ge0$ be bounds of $\|A\|$ and of $\|b\|$ on $I$. For $t\in\mathbb{R}$ let
$c(t)$ be the point of $[\alpha,\beta]$ that is nearest to $t$, and let $f(t,z)=A(c(t))z+b(c(t))$. The map $f$ is continuous on
$\mathbb{R}\times E$, and $z\mapsto f(t,z)$ is $K$-Lipschitz for every $t$.

Two solutions with the same value at $s$ agree on $[s,\beta]$ by {prf:ref}`thm-ode-uniqueness`. If $x$ is a solution, then $y(t)=x(-t)$
solves $y'(t)=-A(-t)y(t)-b(-t)$ on $[-\beta,-\alpha]$. So two such solutions agree on $[\alpha,s]$ by the same theorem, applied to this
equation.

For the existence let $\eta=1/(2K+B+1)$. We show that for every $t_0\in I$ and $y\in E$ there is a solution on
$J=I\cap[t_0-\eta,t_0+\eta]$ with the value $y$ at $t_0$. Put $a=\|y\|+1$. For $t\in J$ and $\|z-y\|\le a$ we have
$\|f(t,z)\|\le K(\|y\|+a)+B\le(2K+B)a$, since $a\ge1$. So the conditions of {prf:ref}`thm-picard-lindelof` hold on $J$ with the centre
$y$, the radii $a$ and $r=0$, and $L=(2K+B)a$, because $L\eta\le a$. This theorem gives the solution. The number $\eta$ does not depend on
$t_0$ and $y$. So we start at $s$ and continue in finitely many steps of length at most $\eta$ to $\beta$ and to $\alpha$, and we begin
every step with the value that the last one has reached. Where two pieces meet, both one-sided derivatives are given by the equation at
the same point, so they are equal. The pieces form a solution on $I$.

A general interval $I$ is the union of an increasing sequence of compact intervals that contain $s$. The solutions on them with the value
$x_0$ at $s$ extend each other by the uniqueness, and together they are a solution on $I$. For $t\in I$ all solutions on $I$ with this
initial value agree at $t$, by the uniqueness on a compact interval that contains $s$ and $t$.

(2) Sums and multiples of solutions of $x'=A(t)x$ are solutions, and $x\mapsto x(s)$ is linear. It is bijective by part (1) with $b=0$. A
linear bijection preserves the dimension and the linear independence of vectors.
:::

A solution is continuously differentiable, since $x'(t)=A(t)x(t)+b(t)$ is continuous in $t$.

:::{prf:definition} Propagator, fundamental matrix
:label: def-propagator-linear-ode

Let $I$ be an interval and $A\colon I\to B(E)$ continuous. The *propagator* of the equation $x'=A(t)x$ is the family of maps
$U(t,s)\colon E\to E$, for $s,t\in I$, where $U(t,s)x_0$ is the value at $t$ of the solution $x$ with $x(s)=x_0$.

Let $E=\mathbb{K}^n$. A *fundamental matrix* of the equation is a differentiable map $X\colon I\to M_n(\mathbb{K})$ with $X'(t)=A(t)X(t)$
for all $t\in I$ such that all matrices $X(t)$ are invertible.
:::

A map $X\colon I\to M_n(\mathbb{K})$ satisfies $X'=A(t)X$ if and only if its columns are solutions of $x'=A(t)x$. By
{prf:ref}`thm-linear-ode-global-solutions`(2) it is a fundamental matrix if and only if they form a basis of the space of solutions.

:::{prf:proposition} Rules for the propagator
:label: prop-rules-propagator

Let $U$ be the propagator of $x'=A(t)x$, where $A\colon I\to B(E)$ is continuous, and let $r,s,t\in I$.

1. We have $U(t,s)\in B(E)$, $U(s,s)=1$, and $U(t,s)U(s,r)=U(t,r)$. So $U(t,s)$ is invertible, with the inverse $U(s,t)$.
1. The map $(t,s)\mapsto U(t,s)$ from $I\times I$ to $B(E)$ is continuous. It is differentiable in each variable, with

   $$
   \partial_tU(t,s)=A(t)U(t,s)\qquad\text{and}\qquad\partial_sU(t,s)=-U(t,s)A(s).
   $$

1. If $Y\colon I\to B(E)$ is differentiable and $Y'(t)=A(t)Y(t)$ for all $t\in I$, then $Y(t)=U(t,s)Y(s)$.
1. Let $E=\mathbb{K}^n$, and let $X\colon I\to M_n(\mathbb{K})$ be differentiable with $X'=A(t)X$. If $X(s)$ is invertible for one
   $s\in I$, then $X$ is a fundamental matrix, and $U(t,s)=X(t)X(s)^{-1}$ for all $s,t\in I$. The other fundamental matrices are the maps
   $t\mapsto X(t)C$ with an invertible matrix $C\in M_n(\mathbb{K})$.
:::

:::{prf:proof}
For $T\in B(E)$ let $\Lambda(T)$ be the operator $Y\mapsto TY$ on the Banach space $B(E)$. The map $\Lambda$ is linear and
$\|\Lambda(T)\|\le\|T\|$. So $t\mapsto\Lambda(A(t))$ is continuous, and {prf:ref}`thm-linear-ode-global-solutions`(1) applies to the
equation $Y'=A(t)Y$ in $B(E)$. Let $Y$ be the solution with $Y(s)=1$. For $x_0\in E$ the curve $t\mapsto Y(t)x_0$ solves $x'=A(t)x$ and
has the value $x_0$ at $s$. Hence $Y(t)=U(t,s)$. This shows that $U(t,s)\in B(E)$, and it gives the derivative in $t$.

By the uniqueness, the solution of $x'=A(t)x$ with the value $U(s,r)x_0$ at $s$ is the one with the value $x_0$ at $r$. Its value at $t$
is $U(t,s)U(s,r)x_0=U(t,r)x_0$. With $r=t$, and with $s$ and $t$ exchanged, we get $U(t,s)U(s,t)=1=U(s,t)U(t,s)$. This proves (1).

If $Y$ is as in (3), then both sides of the equation in (3) solve $Y'=A(t)Y$ in $B(E)$ and have the value $Y(s)$ at $s$. So they are
equal.

Fix $c\in I$. Then $U(t,s)=U(t,c)U(s,c)^{-1}$. The map $t\mapsto U(t,c)$ is differentiable, hence continuous, and the inversion is a
differentiable map on the invertible operators, whose derivative at $T$ is $H\mapsto-T^{-1}HT^{-1}$
({prf:ref}`prop-inversion-differentiable`). So $U$ is continuous on $I\times I$, and by the chain rule

$$
\partial_sU(t,s)=-U(t,c)U(s,c)^{-1}\,A(s)U(s,c)\,U(s,c)^{-1}=-U(t,s)A(s).
$$

For (4), part (3) gives $X(t)=U(t,s)X(s)$. If $X(s)$ is invertible for one $s$, then $X(t)$ is invertible for every $t$, and
$U(t,s)=X(t)X(s)^{-1}$ for all $s$ and $t$. The map $XC$ is a fundamental matrix if $C$ is invertible. If $Z$ is a fundamental matrix,
then $Z(t)=U(t,s)Z(s)=X(t)X(s)^{-1}Z(s)$, which is $X(t)C$ with $C=X(s)^{-1}Z(s)$.
:::

:::{prf:theorem} Liouville's formula
:label: thm-liouville-formula-linear

Let $I$ be an interval, let $A\colon I\to M_n(\mathbb{K})$ be continuous, and let $U$ be the propagator of $x'=A(t)x$. Then

$$
\det U(t,s)=\exp\Bigl(\int_s^t\operatorname{tr}A(r)\,dr\Bigr)\qquad\text{for all }s,t\in I .
$$

If $X\colon I\to M_n(\mathbb{K})$ satisfies $X'=A(t)X$, then

$$
\det X(t)=\det X(s)\,\exp\Bigl(\int_s^t\operatorname{tr}A(r)\,dr\Bigr)\qquad\text{for all }s,t\in I,
$$

so $\det X$ vanishes everywhere on $I$ or nowhere.
:::

:::{prf:proof}
Let $w(t)=\det U(t,s)$. For $t\in I$ and $h\neq0$ with $t+h\in I$ we have $U(t+h,s)=U(t+h,t)U(t,s)$ and $U(t+h,t)=1+hA(t)+R(h)$, where
$R(h)/h\to0$ as $h\to0$, by {prf:ref}`prop-rules-propagator`. In the sum over the permutations that defines the determinant of
$1+hA(t)+R(h)$, every permutation other than the identity contributes a product with at least two factors that are not on the diagonal.
These factors are bounded by a multiple of $|h|$. The identity contributes the product of the numbers $1+ha_{ii}(t)+R_{ii}(h)$. Hence
$\det U(t+h,t)=1+h\operatorname{tr}A(t)+\varrho(h)$ with $\varrho(h)/h\to0$. By the product rule for determinants
$w(t+h)=\det U(t+h,t)\,w(t)$, so $w'(t)=\operatorname{tr}A(t)\,w(t)$. Also $w(s)=1$. The function
$t\mapsto\exp\bigl(\int_s^t\operatorname{tr}A(r)\,dr\bigr)$ solves the same linear equation in $\mathbb{K}$ with the same initial value.
By {prf:ref}`thm-linear-ode-global-solutions`(1) the two functions agree. The formula for $\det X$ follows, since $X(t)=U(t,s)X(s)$.
:::

:::{prf:theorem} Variation of constants
:label: thm-variation-of-constants-linear

Let $A\colon I\to B(E)$ be continuous on an interval $I$, let $U$ be the propagator of $x'=A(t)x$, and let $s\in I$.

1. Let $b\colon I\to E$ be continuous and $x_0\in E$. The solution of $x'=A(t)x+b(t)$ with $x(s)=x_0$ is

   $$
   x(t)=U(t,s)x_0+\int_s^tU(t,r)b(r)\,dr\qquad(t\in I).
   $$

1. Let $B\colon I\to B(E)$ be continuous, and let $V$ be the propagator of $x'=B(t)x$. Then

   $$
   V(t,s)=U(t,s)+\int_s^tU(t,r)\bigl(B(r)-A(r)\bigr)V(r,s)\,dr\qquad(t\in I).
   $$
:::

:::{prf:proof}
If $T$ is a bounded operator between Banach spaces and $g$ is a continuous curve on $I$, then $\int_s^tTg(r)\,dr=T\int_s^tg(r)\,dr$.
Indeed, both sides have the derivative $Tg(t)$ and the value $0$ at $s$, so they agree by {prf:ref}`thm-linear-ode-global-solutions`(1)
for the coefficient $0$.

(1) By this remark and {prf:ref}`prop-rules-propagator`(1), the right-hand side is $x(t)=U(t,s)y(t)$ with
$y(t)=x_0+\int_s^tU(s,r)b(r)\,dr$. By the product rule for the bilinear map $(T,z)\mapsto Tz$ and {prf:ref}`prop-rules-propagator`(2),

$$
x'(t)=A(t)U(t,s)y(t)+U(t,s)U(s,t)b(t)=A(t)x(t)+b(t).
$$

Also $x(s)=x_0$.

(2) Let $x_0\in E$. The curve $x(t)=V(t,s)x_0$ solves $x'=A(t)x+b(t)$ with $b(t)=(B(t)-A(t))V(t,s)x_0$, which is continuous. So part (1)
gives the formula after the application to $x_0$. The evaluation at $x_0$ is a bounded operator from $B(E)$ to $E$, so it may be taken out
of the integral.
:::

## The exponential of a matrix

The rules $e^{A+B}=e^Ae^B$ for commuting $A$ and $B$, $(e^A)^{-1}=e^{-A}$, and $e^{SAS^{-1}}=Se^AS^{-1}$ hold in every Banach algebra
({prf:ref}`thm-exponential-sum` and {prf:ref}`prop-exponential-homomorphisms`).

:::{prf:proposition} Commuting and constant coefficients
:label: prop-commuting-coefficients-propagator

1. Let $A\colon I\to B(E)$ be continuous on an interval $I$ with $A(r)A(t)=A(t)A(r)$ for all $r,t\in I$. Then the propagator of $x'=A(t)x$
   is

   $$
   U(t,s)=\exp\Bigl(\int_s^tA(r)\,dr\Bigr)\qquad(s,t\in I).
   $$

   In particular, $U(t,s)=e^{(t-s)A}$ if $A(t)=A$ does not depend on $t$.
1. Let $A,B\in B(E)$. Then $e^{t(A+B)}=e^{tA}e^{tB}$ for all $t\in\mathbb{R}$ if and only if $AB=BA$.
1. For $A\in M_n(\mathbb{K})$ we have $\det e^A=e^{\operatorname{tr}A}$.
:::

:::{prf:proof}
(1) The closed subalgebra $\mathcal{C}$ of $B(E)$ that is generated by $1$ and the operators $A(t)$, for $t\in I$, is commutative. The
curve $C(t)=\int_s^tA(r)\,dr$ may be formed in the Banach space $\mathcal{C}$, so it has values in $\mathcal{C}$. The exponential on the
commutative algebra $\mathcal{C}$ is differentiable, and its derivative at $c$ is $h\mapsto\exp(c)h$
({prf:ref}`thm-exponential-derivative`(3)). By the chain rule $Y(t)=\exp(C(t))$ satisfies $Y'(t)=Y(t)A(t)=A(t)Y(t)$, and $Y(s)=1$.
{prf:ref}`prop-rules-propagator`(3) gives $Y(t)=U(t,s)$.

(2) If $AB=BA$, then $tA$ and $tB$ commute, and {prf:ref}`thm-exponential-sum`(1) applies. For the converse, the exponential series gives
$e^{tT}=1+tT+\frac12t^2T^2+R_T(t)$ for $T\in B(E)$, with $\|R_T(t)\|\le|t|^3\|T\|^3e^{\|T\|}$ for $|t|\le1$. So the coefficients of $t^2$
on the two sides of the equation agree, that is, $\frac12(A+B)^2=\frac12A^2+AB+\frac12B^2$. Since $(A+B)^2=A^2+AB+BA+B^2$, we get $BA=AB$.

(3) For the constant coefficient $A$ on $[0,1]$ we have $U(1,0)=e^A$ by part (1), and {prf:ref}`thm-liouville-formula-linear` gives
$\det U(1,0)=e^{\operatorname{tr}A}$.
:::

If the values of $A$ do not commute, the formula in part (1) can fail. The determinant of the propagator is nevertheless the exponential
of the integral of the trace, by Liouville's formula.

:::{prf:lemma} Independence of exponential polynomials
:label: lem-exponential-polynomials-independent

Let $\lambda_1,\dots,\lambda_k$ be different complex numbers, and let $J$ be an interval. The functions $t\mapsto t^ie^{\lambda_jt}$ on
$J$, for $i\ge0$ and $1\le j\le k$, are linearly independent over $\mathbb{C}$.
:::

:::{prf:proof}
Let $\mathcal{V}$ be the complex vector space of the infinitely differentiable functions $J\to\mathbb{C}$, and let $D$ be the endomorphism
$g\mapsto g'$ of $\mathcal{V}$. For $\lambda\in\mathbb{C}$ we have $(D-\lambda)(t^ie^{\lambda t})=it^{i-1}e^{\lambda t}$, which is $0$ for
$i=0$. Hence $(D-\lambda)^{i+1}(t^ie^{\lambda t})=0$, and $t^ie^{\lambda t}$ belongs to the generalised eigenspace $G_\lambda(D)$. These
spaces are independent for different $\lambda$ ({prf:ref}`prop-generalised-eigenspaces`(2)). So in a linear combination of the functions
that is zero, the terms with the same $\lambda_j$ have the sum zero. After division by $e^{\lambda_jt}$ this is a polynomial that vanishes
at the infinitely many points of $J$. So its coefficients are zero.
:::

:::{prf:theorem} The form of the exponential of a matrix
:label: thm-form-of-the-matrix-exponential

Let $A\in M_n(\mathbb{C})$ have the different eigenvalues $\lambda_1,\dots,\lambda_k$. Then $\mathbb{C}^n$ is the direct sum of the
generalised eigenspaces $G_{\lambda_1}(A),\dots,G_{\lambda_k}(A)$. Let $P_j$ be the projection onto $G_{\lambda_j}(A)$ along the sum of
the others, and let $m_j\ge1$ be the least integer with $(A-\lambda_j)^{m_j}P_j=0$.

1. For all $t\in\mathbb{R}$ we have

   $$
   e^{tA}=\sum_{j=1}^ke^{\lambda_jt}\sum_{i=0}^{m_j-1}\frac{t^i}{i!}\,(A-\lambda_j)^iP_j .
   $$

   The matrices $(A-\lambda_j)^iP_j$, for $1\le j\le k$ and $0\le i<m_j$, are linearly independent.
1. The functions $t^ie^{\lambda_jt}$, for $1\le j\le k$ and $0\le i<m_j$, form a basis of the space of functions on $\mathbb{R}$ that is
   spanned by the entries of $e^{tA}$. So the components of the solutions of $x'=Ax$ are linear combinations of these functions, and each
   of the functions is needed for this.
1. The number $m_j$ is the size of the largest Jordan block for $\lambda_j$ in the Jordan normal form of $A$
   ({prf:ref}`thm-rational-canonical-form`(5)), whose blocks $J_e(\lambda)$ have the ones above the diagonal. For such a block the entry of
   $e^{tJ_e(\lambda)}$ in the row $p$ and the column $q$ is $e^{\lambda t}t^{q-p}/(q-p)!$ if $p\le q$, and $0$ if $p>q$.
1. If $A$ is real, then the components of the real solutions of $x'=Ax$ are real linear combinations of the functions $t^ie^{at}\cos(bt)$
   and $t^ie^{at}\sin(bt)$, where $a+\mathrm{i}b$ is one of the $\lambda_j$ and $0\le i<m_j$.
:::

:::{prf:proof}
By {prf:ref}`prop-generalised-eigenspaces` the spaces $G_{\lambda_j}(A)$ are independent and stable under $A$, their dimensions are the
multiplicities of the $\lambda_j$ as zeros of the characteristic polynomial, and $G_{\lambda_j}(A)=\ker(A-\lambda_j)^n$. The
multiplicities have the sum $n$, since the characteristic polynomial is a product of linear factors over $\mathbb{C}$. So $\mathbb{C}^n$
is the direct sum. The projections $P_j$ commute with $A$, because $A$ maps every $G_{\lambda_j}(A)$ to itself, and $m_j\le n$.

(1) The matrices $\lambda_jt$ and $t(A-\lambda_j)$ commute, so $e^{tA}=e^{\lambda_jt}e^{t(A-\lambda_j)}$ by
{prf:ref}`thm-exponential-sum`(1). We multiply by $P_j$ and use that $(A-\lambda_j)^iP_j=0$ for $i\ge m_j$. This gives

$$
e^{tA}P_j=e^{\lambda_jt}\sum_{i=0}^{m_j-1}\frac{t^i}{i!}(A-\lambda_j)^iP_j .
$$

The sum over $j$ is the formula, since $\sum_jP_j=1$. Let $\sum_{j,i}c_{ji}(A-\lambda_j)^iP_j=0$. Multiplication by $P_l$ gives
$\sum_ic_{li}N^i=0$ for the restriction $N$ of $A-\lambda_l$ to $G_{\lambda_l}(A)$. We have $N^{m_l}=0$ and $N^{m_l-1}\neq0$. If not all
$c_{li}$ were zero, let $i_0$ be the least index with $c_{li_0}\neq0$. Multiplication by $N^{m_l-1-i_0}$ would give $c_{li_0}N^{m_l-1}=0$,
which is false.

(2) By (1) the entries of $e^{tA}$ are in the span of the functions, which are linearly independent by
{prf:ref}`lem-exponential-polynomials-independent`. By the linear independence in (1) there is for given $j$ and $i$ a linear form $\ell$
on $M_n(\mathbb{C})$ that is $1$ at $(A-\lambda_j)^iP_j$ and $0$ at the other matrices in the formula. So
$\ell(e^{tA})=t^ie^{\lambda_jt}/i!$, and the left-hand side is a linear combination of the entries of $e^{tA}$. A solution is
$x(t)=e^{tA}x(0)$ by {prf:ref}`prop-commuting-coefficients-propagator`(1). So its components are in the span of the entries, and the
columns of $e^{tA}$ are solutions.

(3) In a basis that gives the Jordan normal form ({prf:ref}`thm-rational-canonical-form`(5)), the vectors that belong to the blocks for
$\lambda_j$ span a space on which $A-\lambda_j$ is nilpotent. So it is contained in $G_{\lambda_j}(A)$, and it is equal to it, since both
sums over $j$ are $\mathbb{C}^n$. The restriction of $A-\lambda_j$ consists of the blocks $J_e(0)$. The matrix $J_e(0)^i$ has the entries
$1$ at the places $(p,p+i)$ and $0$ elsewhere, so it is zero if and only if $i\ge e$. Hence $m_j$ is the largest $e$. The formula for the
entries follows from $e^{tJ_e(\lambda)}=e^{\lambda t}\sum_{i<e}\frac{t^i}{i!}J_e(0)^i$.

(4) A component of a real solution is a complex linear combination of functions $t^ie^{at}(\cos(bt)+\mathrm{i}\sin(bt))$, and it is equal
to its real part.
:::

:::{prf:theorem} Growth of the solutions of an autonomous system
:label: thm-growth-of-the-matrix-exponential

Let $A\in M_n(\mathbb{C})$, and let $\omega(A)$ be the largest real part of an eigenvalue of $A$. An eigenvalue $\lambda$ is called
*semisimple* if $G_\lambda(A)=\ker(A-\lambda)$, that is, if its geometric and its algebraic multiplicity agree. Fix a norm on
$\mathbb{C}^n$.

1. For every $\omega>\omega(A)$ there is $C\ge1$ with $\|e^{tA}\|\le Ce^{\omega t}$ for all $t\ge0$. There is such a $C$ also for
   $\omega=\omega(A)$ if and only if all eigenvalues with the real part $\omega(A)$ are semisimple. There is none for $\omega<\omega(A)$.
1. For $x\in\mathbb{C}^n$ we have $e^{tA}x\to0$ as $t\to\infty$ if and only if $x$ is in the sum of the spaces $G_\lambda(A)$ over the
   eigenvalues $\lambda$ with a negative real part.
1. All solutions of $x'=Ax$ tend to $0$ as $t\to\infty$ if and only if $\omega(A)<0$. In this case there are $C\ge1$ and $c>0$ with
   $\|x(t)\|\le Ce^{-c(t-s)}\|x(s)\|$ for every solution $x$ and all $t\ge s$.
1. All solutions of $x'=Ax$ are bounded on $[0,\infty)$ if and only if $\omega(A)\le0$ and all eigenvalues with the real part $0$ are
   semisimple.

If $A$ is real, then (3) and (4) also hold with “all real solutions” in the place of “all solutions”.
:::

:::{prf:proof}
We use the notation of {prf:ref}`thm-form-of-the-matrix-exponential`. The eigenvalue $\lambda_j$ is semisimple if and only if $m_j=1$.

(1) Let $\omega>\omega(A)$. Then $t^i|e^{\lambda_jt}|=t^ie^{(\operatorname{Re}\lambda_j-\omega)t}e^{\omega t}$, and
$t^ie^{(\operatorname{Re}\lambda_j-\omega)t}$ is bounded for $t\ge0$. The formula for $e^{tA}$ gives $C$. If $\omega=\omega(A)$ and
$m_j=1$ for all $j$ with $\operatorname{Re}\lambda_j=\omega(A)$, then the same argument applies, because $t^i$ occurs with $i\ge1$ only
for eigenvalues with a smaller real part. Suppose that $m_j\ge2$ and $\operatorname{Re}\lambda_j=\omega(A)$. There is a vector
$v\in G_{\lambda_j}(A)$ with $w=(A-\lambda_j)v\neq0$ and $(A-\lambda_j)w=0$. Then $e^{tA}v=e^{\lambda_jt}(v+tw)$, and
$e^{-\omega(A)t}\|e^{tA}v\|=\|v+tw\|$ is not bounded. If $\omega<\omega(A)$, let $v$ be an eigenvector for an eigenvalue $\lambda_j$ with
the real part $\omega(A)$. Then $e^{-\omega t}\|e^{tA}v\|=e^{(\omega(A)-\omega)t}\|v\|$ is not bounded.

(2) For every $j$ we have $P_je^{tA}x=e^{\lambda_jt}q_j(t)$, where $q_j(t)=\sum_{i<m_j}\frac{t^i}{i!}(A-\lambda_j)^iP_jx$ is a polynomial
with vector coefficients and $q_j(0)=P_jx$. If $P_jx=0$ for all $j$ with $\operatorname{Re}\lambda_j\ge0$, then $e^{tA}x$ is the sum of
the terms with $\operatorname{Re}\lambda_j<0$, and it tends to $0$. If $P_jx\neq0$ for some $j$ with $\operatorname{Re}\lambda_j\ge0$,
then $q_j$ is not the zero polynomial, so $\|q_j(t)\|$ tends to a positive number or to $\infty$. As $|e^{\lambda_jt}|\ge1$ for $t\ge0$,
the curve $P_je^{tA}x$ does not tend to $0$, and neither does $e^{tA}x$.

(3) The solutions are the curves $x(t)=e^{(t-s)A}x(s)$. All of them tend to $0$ if and only if the sum in (2) is $\mathbb{C}^n$, that is,
if all eigenvalues have a negative real part. Then part (1) with $\omega(A)<-c<0$ gives the estimate.

(4) All solutions are bounded on $[0,\infty)$ if and only if the columns of $e^{tA}$ are, that is, if $\|e^{tA}\|$ is bounded for $t\ge0$.
By (1) this is the case if $\omega(A)<0$, and it is not the case if $\omega(A)>0$. For $\omega(A)=0$ it is the second statement of (1).

Let $A$ be real. If $x$ is a complex solution, then $\operatorname{Re}x$ and $\operatorname{Im}x$ are real solutions. So all solutions
tend to $0$, or are bounded, if all real ones do.
:::

## Bounds with the logarithmic norm

:::{prf:definition} Logarithmic norm
:label: def-logarithmic-norm

Let $E\neq\{0\}$. The *logarithmic norm* of $A\in B(E)$ is the number

$$
\mu(A)=\inf_{h>0}\frac{\|1+hA\|-1}{h}.
$$

It depends on the norm of $E$.
:::

The infimum is finite, because $\|1+hA\|\ge1-h\|A\|$. The logarithmic norm is not a norm: it can be negative, for example $\mu(-1)=-1$.

:::{prf:proposition} Properties of the logarithmic norm
:label: prop-properties-logarithmic-norm

Let $E\neq\{0\}$, $A,B\in B(E)$, and $c\in\mathbb{R}$.

1. The quotient $(\|1+hA\|-1)/h$ does not decrease if $h>0$ increases. It tends to $\mu(A)$ as $h\downarrow0$, and $|\mu(A)|\le\|A\|$.
1. We have $\mu(A+B)\le\mu(A)+\mu(B)$, $\mu(A+c1)=\mu(A)+c$, and $|\mu(A)-\mu(B)|\le\|A-B\|$. If $c\ge0$, then $\mu(cA)=c\,\mu(A)$.
1. Let $E=\mathbb{K}^n$ and $A=(a_{ij})$. For the norms $\|x\|_1=\sum_i|x_i|$, $\|x\|_\infty=\max_i|x_i|$, and
   $\|x\|_2=\bigl(\sum_i|x_i|^2\bigr)^{1/2}$ the logarithmic norms are

   $$
   \mu_1(A)=\max_j\Bigl(\operatorname{Re}a_{jj}+\sum_{i\neq j}|a_{ij}|\Bigr),\quad
   \mu_\infty(A)=\max_i\Bigl(\operatorname{Re}a_{ii}+\sum_{j\neq i}|a_{ij}|\Bigr),
   $$

   and $\mu_2(A)$ is the largest eigenvalue of the Hermitian matrix $\frac12(A+A^*)$, where $A^*$ is the conjugate transpose of $A$.
:::

:::{prf:proof}
Let $q_A(h)=(\|1+hA\|-1)/h$ for $h>0$.

(1) Let $0<h\le k$. From $1+hA=(1-\frac hk)1+\frac hk(1+kA)$ and $\|1\|=1$ we get $\|1+hA\|-1\le\frac hk(\|1+kA\|-1)$, that is,
$q_A(h)\le q_A(k)$. A function that does not decrease tends to its infimum as $h\downarrow0$. From $1-h\|A\|\le\|1+hA\|\le1+h\|A\|$ we get
$|q_A(h)|\le\|A\|$.

(2) Since $1+h(A+B)=\frac12(1+2hA)+\frac12(1+2hB)$, we have $q_{A+B}(h)\le q_A(2h)+q_B(2h)$, and $h\downarrow0$ gives the first statement.
For $c>0$ we have $q_{cA}(h)=c\,q_A(ch)$, and $\mu(0)=0$. For small $h>0$ let $k=h/(1+hc)$. Then $1+h(A+c1)=(1+hc)(1+kA)$, so
$q_{A+c1}(h)=\frac{1+hc}h(\|1+kA\|-1)+c=q_A(k)+c$, which tends to $\mu(A)+c$. Finally $\mu(A)\le\mu(B)+\mu(A-B)\le\mu(B)+\|A-B\|$, and $A$
and $B$ can be exchanged.

(3) The operator norms for $\|\cdot\|_1$ and $\|\cdot\|_\infty$ are the largest sums of the absolute values of a column and of a row
({prf:ref}`thm-matrix-column-row-norms`(3)). So $q_A(h)$ for $\|\cdot\|_1$ is the maximum over $j$ of
$(|1+ha_{jj}|-1)/h+\sum_{i\neq j}|a_{ij}|$. For $h\downarrow0$ we have $(|1+ha|-1)/h\to\operatorname{Re}a$, since
$|1+ha|^2=1+2h\operatorname{Re}a+h^2|a|^2$. The maximum of finitely many functions tends to the maximum of their limits. This gives
$\mu_1$, and $\mu_\infty$ in the same way with rows.

For the norm $\|\cdot\|_2$ let $\mu$ be the largest eigenvalue of $S=\frac12(A+A^*)$. It is the maximum of
$\langle Sx,x\rangle=\operatorname{Re}\langle Ax,x\rangle$ over the unit vectors $x$ ({prf:ref}`thm-rayleigh-quotient`(2)). As
$\|(1+hA)x\|^2=1+2h\operatorname{Re}\langle Ax,x\rangle+h^2\|Ax\|^2$ for these $x$, we have

$$
1+2h\mu\le\|1+hA\|^2\le1+2h\mu+h^2\|A\|^2 .
$$

For $h\downarrow0$ the difference quotients at $0$ of the square roots of both bounds tend to $\mu$, and so does $q_A(h)$.
:::

:::{prf:theorem} Growth bound
:label: thm-growth-bound-logarithmic-norm

Let $E\neq\{0\}$, let $A\colon I\to B(E)$ and $b\colon I\to E$ be continuous on an interval $I$, and let $U$ be the propagator of
$x'=A(t)x$.

1. If $x\colon I\to E$ solves $x'=A(t)x+b(t)$, then for all $s,t\in I$ with $s\le t$

   $$
   \|x(t)\|\le e^{M(t,s)}\|x(s)\|+\int_s^te^{M(t,r)}\|b(r)\|\,dr,
   $$

   where $M(t,r)=\int_r^t\mu(A(q))\,dq$.
1. We have $\|U(t,s)\|\le\exp\bigl(\int_s^t\mu(A(r))\,dr\bigr)$ for $s\le t$, and $\|U(t,s)\|\le\exp\bigl|\int_s^t\|A(r)\|\,dr\bigr|$ for
   all $s,t\in I$.
1. Let $E=\mathbb{K}^n$ and $A\in M_n(\mathbb{K})$. Then $\operatorname{Re}\lambda\le\mu(A)$ for every eigenvalue $\lambda\in\mathbb{C}$
   of $A$.
:::

:::{prf:proof}
(1) The function $r\mapsto\mu(A(r))$ is continuous by {prf:ref}`prop-properties-logarithmic-norm`(2). Let $t\in I$ not be the right end
point of $I$. For $h\downarrow0$ we have $x(t+h)=(1+hA(t))x(t)+hb(t)+R(h)$ with $R(h)/h\to0$. Hence

$$
\frac{\|x(t+h)\|-\|x(t)\|}h\le\frac{\|1+hA(t)\|-1}h\,\|x(t)\|+\|b(t)\|+\frac{\|R(h)\|}h ,
$$

and the upper limit of the left-hand side is at most $\mu(A(t))\|x(t)\|+\|b(t)\|$. Fix $s$, and let $M(t)=M(t,s)$ and

$$
\varphi(t)=e^{-M(t)}\|x(t)\|-\int_s^te^{-M(r)}\|b(r)\|\,dr\qquad(t\in I,\ t\ge s).
$$

The function $e^{-M}$ is positive and has the derivative $-\mu(A(t))e^{-M(t)}$. So the upper limit of the right difference quotients of
$\varphi$ at $t$ is at most

$$
e^{-M(t)}\bigl(\mu(A(t))\|x(t)\|+\|b(t)\|\bigr)-\mu(A(t))e^{-M(t)}\|x(t)\|-e^{-M(t)}\|b(t)\|=0 .
$$

By {prf:ref}`lem-right-derivative-sign` we have $\varphi(t)\le\varphi(s)=\|x(s)\|$. Multiplication by $e^{M(t)}$ gives the claim, since
$M(t)-M(r)=M(t,r)$.

(2) The first bound is (1) with $b=0$ and $x(t)=U(t,s)x_0$. It gives the second one for $s\le t$, since $\mu(A(r))\le\|A(r)\|$. If $x$
solves $x'=A(t)x$, then $y(t)=x(-t)$ solves $y'=-A(-t)y$, and $\mu(-A(-t))\le\|A(-t)\|$. This gives the second bound for $t<s$.

(3) Let $\lambda=a+\mathrm{i}\beta$, and let $v+\mathrm{i}w\neq0$ be an eigenvector in $\mathbb{C}^n$ with $v,w\in\mathbb{R}^n$ if
$\mathbb{K}=\mathbb{R}$. If $\mathbb{K}=\mathbb{C}$, then the solution $e^{t\lambda}z$ of $x'=Ax$ for an eigenvector $z$ has the norm
$e^{at}\|z\|$, and (1) gives $e^{at}\le e^{t\mu(A)}$ for $t\ge0$, so $a\le\mu(A)$. If $\mathbb{K}=\mathbb{R}$, then the real and the
imaginary part of $e^{t\lambda}(v+\mathrm{i}w)$ are real solutions, and their values at $0$ are $v$ and $w$. Let $x$ be one of them with
$x(0)\neq0$. Then $x(t)=e^{at}x(0)$ for all $t$ if $\beta=0$, and for all $t\in(2\pi/\beta)\mathbb{Z}$ if $\beta\neq0$. For such $t>0$
part (1) gives $e^{at}\|x(0)\|\le e^{t\mu(A)}\|x(0)\|$, so $a\le\mu(A)$.
:::

:::{prf:proposition} Systems with nonnegative solutions
:label: prop-nonnegative-solutions-metzler

A matrix $(a_{ij})\in M_n(\mathbb{R})$ is a *Metzler matrix* if $a_{ij}\ge0$ for all $i\neq j$.

1. Let $A\colon I\to M_n(\mathbb{R})$ be continuous on an interval $I$, and let $U$ be the propagator of $x'=A(t)x$. All entries of
   $U(t,s)$ are nonnegative for all $s,t\in I$ with $s\le t$ if and only if $A(t)$ is a Metzler matrix for every $t\in I$.
1. Let $A(t)$ be a Metzler matrix for every $t\in I$, let $b\colon I\to\mathbb{R}^n$ be continuous with nonnegative components, and let
   $x$ be a solution of $x'=A(t)x+b(t)$. If the components of $x(s)$ are nonnegative, then so are those of $x(t)$ for all $t\in I$ with
   $t\ge s$.
1. Let $A\in M_n(\mathbb{R})$. All entries of $e^{tA}$ are nonnegative for all $t\ge0$ if and only if $A$ is a Metzler matrix.
:::

:::{prf:proof}
(1) Let the entries of $U(t,s)$ be nonnegative for $s\le t$, and let $i\neq j$. If $s\in I$ is not the right end point of $I$, then the
entry of $h^{-1}(U(s+h,s)-1)$ at the place $(i,j)$ is nonnegative for small $h>0$, and it tends to $a_{ij}(s)$ as $h\downarrow0$. So
$a_{ij}(s)\ge0$, and by continuity this holds also at a right end point that belongs to $I$.

Let $A(t)$ be a Metzler matrix for every $t$, and let $s<t$ in $I$. There is $c\ge0$ such that the entries of $B(r)=A(r)+c1$ are
nonnegative for all $r\in[s,t]$, because the entries on the diagonal of $A(r)$ are bounded below there. Then $V(r)=e^{c(r-s)}U(r,s)$
satisfies $V'=B(r)V$ on $[s,t]$ and $V(s)=1$, so $V(r)=1+\int_s^rB(q)V(q)\,dq$. Let $V_0=1$ and $V_{k+1}(r)=1+\int_s^rB(q)V_k(q)\,dq$. By
induction the entries of all $V_k(r)$ are nonnegative. If $K$ bounds $\|B\|$ and $D$ bounds $\|V-1\|$ on $[s,t]$, then

$$
\|V(r)-V_{k+1}(r)\|\le\int_s^rK\,\|V(q)-V_k(q)\|\,dq ,
$$

and by induction $\|V(r)-V_k(r)\|\le DK^k(r-s)^k/k!$. So $V_k(t)\to V(t)$, and the entries of $V(t)$ and of $U(t,s)=e^{-c(t-s)}V(t)$ are
nonnegative.

(2) This follows from (1) and {prf:ref}`thm-variation-of-constants-linear`(1).

(3) This is (1) for the constant coefficient $A$ on $\mathbb{R}$, since $U(t,s)=e^{(t-s)A}$.
:::

## Linear equations of higher order

:::{prf:theorem} Linear equations of order $n$
:label: thm-linear-equations-of-order-n

Let $n\ge1$.

1. Let $a_0,\dots,a_{n-1},f\colon I\to\mathbb{K}$ be continuous functions on an interval $I$. A function $x\colon I\to\mathbb{K}$ that is
   $n$ times differentiable solves

   $$
   x^{(n)}+a_{n-1}(t)x^{(n-1)}+\dots+a_1(t)x'+a_0(t)x=f(t)
   $$

   if and only if $y=(x,x',\dots,x^{(n-1)})$ solves the system

   $$
   y_i'=y_{i+1}\quad(1\le i<n),\qquad y_n'=-a_0(t)y_1-\dots-a_{n-1}(t)y_n+f(t),
   $$

   and every solution $y$ of the system has this form with $x=y_1$. So for $s\in I$ and $c_0,\dots,c_{n-1}\in\mathbb{K}$ there is exactly
   one solution $x$ on $I$ with $x^{(i)}(s)=c_i$ for $0\le i<n$. For $f=0$ the solutions form a vector space over $\mathbb{K}$ of
   dimension $n$.
1. Let $a_0,\dots,a_{n-1}\in\mathbb{C}$ be constants, and let

   $$
   p(z)=z^n+a_{n-1}z^{n-1}+\dots+a_0=(z-\lambda_1)^{m_1}\cdots(z-\lambda_k)^{m_k}
   $$

   with different $\lambda_1,\dots,\lambda_k\in\mathbb{C}$ and $m_j\ge1$. The functions $t^ie^{\lambda_jt}$, for $1\le j\le k$ and
   $0\le i<m_j$, form a basis of the space of the complex solutions on $\mathbb{R}$ of $x^{(n)}+a_{n-1}x^{(n-1)}+\dots+a_0x=0$. If the
   $a_i$ are real, then the real solutions are the real linear combinations of the functions $t^ie^{at}\cos(bt)$ and $t^ie^{at}\sin(bt)$,
   where $a+\mathrm{i}b$ is one of the $\lambda_j$ with $b\ge0$ and $0\le i<m_j$.
:::

:::{prf:proof}
(1) If $x$ solves the equation, then $y$ solves the system. If $y$ solves the system, then $x=y_1$ satisfies $x^{(i)}=y_{i+1}$ for
$0\le i<n$ by induction, so $x$ is $n$ times differentiable, and the last equation of the system is the equation for $x$. The system has
the form $y'=A(t)y+f(t)e_n$ with the last basis vector $e_n$ and a continuous matrix $A(t)$. So {prf:ref}`thm-linear-ode-global-solutions`
gives the other statements.

(2) Let $D$ be the operator $g\mapsto g'$ on the infinitely differentiable functions $\mathbb{R}\to\mathbb{C}$. The equation is $p(D)x=0$,
and $p(D)$ is the product of the operators $(D-\lambda_j)^{m_j}$, which commute. Since $(D-\lambda_j)^{i+1}(t^ie^{\lambda_jt})=0$, each of
the $n$ functions is a solution. They are linearly independent by {prf:ref}`lem-exponential-polynomials-independent`, and the space of the
complex solutions has dimension $n$ by (1). So they form a basis.

Let the $a_i$ be real. If $x$ is a complex solution, then so are $\overline x$, $\operatorname{Re}x$, and $\operatorname{Im}x$. So the
functions $t^ie^{at}\cos(bt)$ and $t^ie^{at}\sin(bt)$ in the statement are solutions, as the real and the imaginary parts of
$t^ie^{\lambda_jt}$. The zeros of $p$ that are not real occur in pairs $\lambda_j,\overline{\lambda_j}$ with the same multiplicity. A real
solution is the real part of a complex linear combination of the functions $t^ie^{\lambda_jt}$, hence a real linear combination of the
functions in the statement, where the functions for $\overline{\lambda_j}$ are up to the sign those for $\lambda_j$.
:::

:::{prf:definition} Wronskian
:label: def-wronskian

Let $x_1,\dots,x_n\colon I\to\mathbb{K}$ be functions on an interval that are $n-1$ times differentiable. Their *Wronskian* is the
function

$$
W(x_1,\dots,x_n)\colon I\to\mathbb{K},\qquad W(x_1,\dots,x_n)(t)=\det\bigl(x_j^{(i-1)}(t)\bigr)_{1\le i,j\le n}.
$$
:::

For example, $W(x_1,x_2)=x_1x_2'-x_1'x_2$.

:::{prf:proposition} Wronskian of solutions
:label: prop-wronskian-of-solutions

Let $a_0,\dots,a_{n-1}\colon I\to\mathbb{K}$ be continuous, let $x_1,\dots,x_n\colon I\to\mathbb{K}$ be solutions of
$x^{(n)}+a_{n-1}(t)x^{(n-1)}+\dots+a_0(t)x=0$, and let $W$ be their Wronskian. Then

$$
W(t)=W(s)\exp\Bigl(-\int_s^ta_{n-1}(r)\,dr\Bigr)\qquad\text{for all }s,t\in I .
$$

So $W$ vanishes everywhere or nowhere, and $x_1,\dots,x_n$ are linearly independent if and only if $W(s)\neq0$ for one $s\in I$, or
equivalently for every $s\in I$.
:::

:::{prf:proof}
By {prf:ref}`thm-linear-equations-of-order-n`(1) the matrix $X(t)$ with the entries $x_j^{(i-1)}(t)$ satisfies $X'=A(t)X$ for the matrix
$A(t)$ of the system. The only entry on the diagonal of $A(t)$ that can be different from $0$ is the last one, which is $-a_{n-1}(t)$,
also for $n=1$. So $\operatorname{tr}A(t)=-a_{n-1}(t)$, and {prf:ref}`thm-liouville-formula-linear` gives the formula.

The map $x\mapsto(x,x',\dots,x^{(n-1)})$ is a linear bijection onto the solutions of the system. By
{prf:ref}`thm-linear-ode-global-solutions`(2) the functions $x_1,\dots,x_n$ are linearly independent if and only if the columns of $X(s)$
are, that is, if $W(s)=\det X(s)\neq0$ ({prf:ref}`cor-invertible-matrices`).
:::

For functions that are not solutions of a common equation of this kind, the Wronskian says less. The functions $x_1(t)=t^2$ and
$x_2(t)=t|t|$ on $\mathbb{R}$ are linearly independent, but $x_2'(t)=2|t|$, and their Wronskian $t^2\cdot2|t|-2t\cdot t|t|$ is zero
everywhere.

% history

In a note of 1838 Liouville formed the determinant of the derivatives of the solutions of an equation of order $n$ with respect to the
constants of integration. He proved that it does not depend on the time if the derivative of order $n-1$ does not occur in the equation,
and he gave its derivative in general (pp. 342–345 of {cite}`Liouville1838`). For $n$ equations $x_i'=P_i(t,x_1,\dots,x_n)$ of the first
order he found that the corresponding determinant $u$ satisfies $u'=u\sum_i\partial P_i/\partial x_i$ (pp. 347–349 of
{cite}`Liouville1838`). For a linear system this sum is the trace of the coefficient. Teschl calls the formula for the determinant of the
solutions Abel's identity or Liouville's formula (Lemma 3.11 of {cite}`Teschl2012`), and Ahmad and Ambrosetti prove it for the equation of
order two under the name of Abel's theorem (Theorem 5.2.4 of {cite}`AhmadAmbrosetti2015`).

The first part of the page follows the usual course of the textbooks: global solutions and the space of solutions (Theorems 3.9 and 3.10
of {cite}`Teschl2012`; Theorems 7.3.3 and 7.3.11 of {cite}`AhmadAmbrosetti2015`), variation of constants (Theorem 3.12 of
{cite}`Teschl2012`), and the behaviour of the solutions of an autonomous system for large times (Theorem 3.4 and Corollaries 3.5 and 3.6
of {cite}`Teschl2012`). The books treat systems in $\mathbb{R}^n$. The proofs are given here for operators on a Banach space where this
needs no other argument. Teschl derives the independence of the functions $t^ie^{\lambda_jt}$ from the dimension of the space of solutions
of an equation of order $n$ (Theorem 3.7 of {cite}`Teschl2012`). The proof of {prf:ref}`lem-exponential-polynomials-independent` uses the
generalised eigenspaces of the derivation instead.

Kapela and Zgliczyński write that the logarithmic norm was introduced in 1958 by Dahlquist and by Lozinskii, independently of each other
(Section 3 of {cite}`KapelaZgliczynski2009`). They prove that the limit exists and that the quotients are monotone (Lemma 5 of
{cite}`KapelaZgliczynski2009`). Davydov, Jafarpour, and Bullo list the logarithmic norms of real matrices for several norms (Table III of
{cite}`DavydovJafarpourBullo2022`) and quote from a book of Coppel the differential inequality for the norm of a solution that is used in
the proof of {prf:ref}`thm-growth-bound-logarithmic-norm` (Lemma 13 of {cite}`DavydovJafarpourBullo2022`). We have not seen the works of
Dahlquist, Lozinskii, and Coppel. Weiss and Margaliot recall, without a proof, that the solutions of $x'=A(t)x$ with nonnegative initial
values stay nonnegative if and only if $A(t)$ is a Metzler matrix at every time (Section 1 of {cite}`WeissMargaliot2021`). Teschl's book is
cited in the preliminary version that its author has posted, and the last three articles in the versions on arXiv.

% formalisation-note

The propagator, its rules, Liouville's formula, and variation of constants are formalised in Tau Ceti by the Tau Ceti contributors. They
are in the folder `Analysis/ODE`. The coefficient is there an integrable function, and the solutions are those of the integral equation.
Tau Ceti also has the exponential bound for an element of a Banach algebra whose spectrum lies in a left half-plane, the logarithmic norm
in normed algebras, the exponential of a Metzler matrix, the equation $x''=q(t)x$, and the Wronskian for equations of order two. That the
exponential of a sum of two commuting elements is the product of the exponentials is in Mathlib, in the file
`Analysis/Normed/Algebra/Exponential.lean` by Anatole Dedecker, Eric Wieser, and Yuyang Zhao. The form of the exponential of a matrix, the
formulas for the three logarithmic norms, and the equations of order $n>2$ are not linked.
