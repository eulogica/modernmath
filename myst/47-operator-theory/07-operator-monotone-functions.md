(sec-operator-monotone-functions)=
# Operator monotone and operator convex functions

A real function can be applied to self-adjoint operators whose spectra are contained in its domain. If the function is increasing, it need
not preserve the order of the operators. The functions that do are called operator monotone. For example, the powers $\lambda^p$ with
$0\leq p\leq1$ and the logarithm are operator monotone, but the square and the exponential function are not. In the same way the operator
convex functions form a proper subset of the convex functions. The proofs on this page write a power as an integral of simple rational
functions, for which the claims follow from the properties of the inverse.

This page contains the following statements.

* {prf:ref}`def-operator-monotone-function`: operator monotone, convex, and concave functions.
* {prf:ref}`prop-operator-monotone-rules`: sums, limits, compositions, and integrals of such functions.
* {prf:ref}`prop-inverse-operator-convex`: the inverse.
* {prf:ref}`cor-resolvent-functions`: the functions $\lambda/(s+\lambda)$ and $\lambda^2/(s+\lambda)$.
* {prf:ref}`lem-power-integrals`: integral formulas for the powers of a number.
* {prf:ref}`prop-power-integrals-elements`: integral formulas for the powers of an element.
* {prf:ref}`thm-loewner-heinz`: the Löwner–Heinz theorem on the monotonicity of powers.
* {prf:ref}`thm-powers-operator-convex`: convexity and concavity of powers.
* {prf:ref}`thm-logarithm-operator-monotone`: the logarithm.
* {prf:ref}`ex-not-operator-monotone`: functions that are not operator monotone or not operator convex.

Throughout, $J\subseteq\mathbb{R}$ is an interval that contains more than one point. For a C*-algebra $A$ with unit
({prf:ref}`def-cstar-algebra`) let $A_J$ be the set of the self-adjoint elements $a\in A$ with $\sigma(a)\subseteq J$. The spectrum
of an element of $A_J$ is compact, so for two elements $a,b\in A_J$ there are $r\leq s$ in $J$ with $r\leq a\leq s$ and $r\leq b\leq s$
({prf:ref}`cor-spectral-bounds`). Hence $A_J$ is convex. For a continuous function $f\colon J\to\mathbb{R}$ and $a\in A_J$ the
element $f(a)$ is defined by the continuous functional calculus ({prf:ref}`cor-functional-calculus`). The algebra $B(H)$ of the
bounded operators on a complex Hilbert space $H$ is an example, with the usual order of self-adjoint operators
({prf:ref}`prop-positive-spectrum`).

:::{prf:definition} Operator monotone and operator convex functions
:label: def-operator-monotone-function

Let $J\subseteq\mathbb{R}$ be an interval with more than one point, and let $f\colon J\to\mathbb{R}$ be continuous. For a C*-algebra $A$
with unit let $A_J$ be the set of the self-adjoint elements $a\in A$ with $\sigma(a)\subseteq J$.

1. $f$ is *operator monotone* if $a\leq b$ implies $f(a)\leq f(b)$ for all C*-algebras $A$ with unit and all $a,b\in A_J$.
1. $f$ is *operator convex* if

   $$
   f((1-t)a+tb)\leq(1-t)f(a)+tf(b)
   $$

   for all C*-algebras $A$ with unit, all $a,b\in A_J$, and all $t\in[0,1]$. It is *operator concave* if $-f$ is operator convex.
:::

It is enough to consider the algebras $B(H)$, because every C*-algebra is isomorphic to an algebra of operators
({prf:ref}`thm-gelfand-naimark`). For $A=\mathbb{C}$ we see that an operator monotone function is increasing, and that an operator
convex function is convex.

:::{prf:proposition} Construction of operator monotone functions
:label: prop-operator-monotone-rules

Let $J\subseteq\mathbb{R}$ be an interval with more than one point.

1. The function $\alpha+\beta\lambda$ with $\alpha,\beta\in\mathbb{R}$ is operator convex and operator concave. It is operator monotone
   if $\beta\geq0$.
1. If $f$ and $g$ are operator monotone on $J$ and $\alpha,\beta\geq0$, then $\alpha f+\beta g$ is operator monotone. If a sequence of
   operator monotone functions on $J$ converges to $f$ uniformly on every compact subset of $J$, then $f$ is operator monotone.
1. Let $(X,\mu)$ be a measure space, and let $F\colon X\times J\to\mathbb{R}$ be a function such that $x\mapsto F(x,\lambda)$ is
   measurable for every $\lambda\in J$, and $F_x(\lambda)=F(x,\lambda)$ is operator monotone for every $x\in X$. For every compact
   $K\subseteq J$ let there be an integrable function $h$ on $X$ with $|F(x,\lambda)|\leq h(x)$ for all $x\in X$ and $\lambda\in K$. Then
   $f(\lambda)=\int_XF(x,\lambda)\,d\mu(x)$ is operator monotone on $J$.
1. The claims (2) and (3) also hold with *operator convex* or *operator concave* in the place of *operator monotone*.
1. Let $f\colon J\to J'$ and $g\colon J'\to\mathbb{R}$ be continuous, where $J'$ is an interval, and let $g$ be operator monotone. If
   $f$ is operator monotone, then so is $g\circ f$. If $f$ and $g$ are operator concave, then so is $g\circ f$. If $f$ and $g$ are operator
   convex, then so is $g\circ f$.
:::

:::{prf:proof}
(1) is clear, since $f(a)=\alpha1+\beta a$. The first claim of (2) holds because $A_+$ is a convex cone
({prf:ref}`cor-positive-cone`). For the second claim let $f_n\to f$ and $a\leq b$ in $A_J$. Then $f_n(a)\to f(a)$ and
$f_n(b)\to f(b)$ by {prf:ref}`prop-functional-calculus-rules`, and $f(a)\leq f(b)$ by {prf:ref}`prop-positive-cone-closed`.

(3) Let $a\leq b$ in $A_J$, and let $K\subseteq J$ be a compact interval that contains $\sigma(a)$ and $\sigma(b)$. We have
$F_x(b)-F_x(a)\geq0$ for all $x$. By {prf:ref}`prop-integrals-order`, $f(b)-f(a)\geq0$.

(4) The proofs are the same. For (3) let $c=(1-t)a+tb$. If $K$ is a compact interval that contains $\sigma(a)$ and $\sigma(b)$, it also
contains $\sigma(c)$ ({prf:ref}`cor-spectral-bounds`), and {prf:ref}`prop-integrals-order` is applied to
$(1-t)F_x(a)+tF_x(b)-F_x(c)$.

(5) We have $(g\circ f)(a)=g(f(a))$ and $f(a)\in A_{J'}$ by {prf:ref}`cor-functional-calculus`. This gives the first claim. Let $f$
and $g$ be operator concave, let $a,b\in A_J$, and let $c=(1-t)a+tb$. Then $f(c)\geq(1-t)f(a)+tf(b)$, and both sides belong to $A_{J'}$.
Since $g$ is operator monotone and operator concave,

$$
g(f(c))\geq g((1-t)f(a)+tf(b))\geq(1-t)g(f(a))+tg(f(b)).
$$

The proof for operator convex functions is the same with the opposite inequalities for $f$ and $g$.
:::

:::{prf:proposition} The inverse
:label: prop-inverse-operator-convex

On $(0,\infty)$ the function $-1/\lambda$ is operator monotone, and the function $1/\lambda$ is operator convex.
:::

:::{prf:proof}
The first claim is {prf:ref}`lem-inverse-order`. For the second one let $a,b\in A$ be positive and invertible, let $t\in[0,1]$, and let
$c=a^{-1/2}ba^{-1/2}$. This element is positive and invertible ({prf:ref}`thm-positive-invertible`). The function $1/\lambda$ is convex
on $(0,\infty)$, so $((1-t)+t\lambda)^{-1}\leq(1-t)+t\lambda^{-1}$ for all $\lambda>0$. By
{prf:ref}`prop-functional-calculus-order`,

$$
((1-t)1+tc)^{-1}\leq(1-t)1+tc^{-1}.
$$

We multiply both sides from the left and from the right by $a^{-1/2}$ ({prf:ref}`cor-order-conjugation`). On the left we get the
inverse of $a^{1/2}((1-t)1+tc)a^{1/2}=(1-t)a+tb$. On the right we get $(1-t)a^{-1}+tb^{-1}$, because $c^{-1}=a^{1/2}b^{-1}a^{1/2}$.
:::

:::{prf:corollary} Two families of rational functions
:label: cor-resolvent-functions

Let $s>0$. On $[0,\infty)$ the function $\lambda/(s+\lambda)$ is operator monotone and operator concave, and the function
$\lambda^2/(s+\lambda)$ is operator convex.
:::

:::{prf:proof}
Let $a,b\in A$ be positive. Then $s1+a$ and $s1+b$ are positive and invertible, and $a\leq b$ implies $s1+a\leq s1+b$. So
{prf:ref}`prop-inverse-operator-convex` shows that $-1/(s+\lambda)$ is operator monotone and operator concave on $[0,\infty)$. Now

$$
\frac{\lambda}{s+\lambda}=1-\frac{s}{s+\lambda}\quad\text{and}\quad\frac{\lambda^2}{s+\lambda}=\lambda-s+\frac{s^2}{s+\lambda},
$$

and the claims follow from {prf:ref}`prop-operator-monotone-rules`.
:::

:::{prf:lemma} Integral formulas for powers
:label: lem-power-integrals

Let $0<p<1$, and let $c_p=\int_0^\infty\frac{s^{p-1}}{1+s}\,ds$. Then $0<c_p<\infty$, and

$$
\lambda^p=\frac1{c_p}\int_0^\infty s^{p-1}\frac{\lambda}{s+\lambda}\,ds,\qquad
\lambda^{1+p}=\frac1{c_p}\int_0^\infty s^{p-1}\frac{\lambda^2}{s+\lambda}\,ds,
$$

$$
\lambda^{p-1}=\frac1{c_p}\int_0^\infty\frac{s^{p-1}}{s+\lambda}\,ds
$$

for all $\lambda>0$. The first two formulas also hold for $\lambda=0$.
:::

:::{prf:proof}
We have $s^{p-1}/(1+s)\leq s^{p-1}$ for $s\leq1$ and $s^{p-1}/(1+s)\leq s^{p-2}$ for $s\geq1$. Since $0<p<1$, the integral $c_p$ is
finite, and it is positive. For $\lambda>0$ the substitution $s=\lambda u$ gives

$$
\int_0^\infty\frac{s^{p-1}}{s+\lambda}\,ds=\int_0^\infty\frac{\lambda^{p-1}u^{p-1}}{\lambda u+\lambda}\,\lambda\,du=c_p\lambda^{p-1}.
$$

This is the third formula. The other two follow by multiplication with $\lambda$ and $\lambda^2$. For $\lambda=0$ both sides are $0$.
:::

:::{prf:proposition} Integral formulas for powers of elements
:label: prop-power-integrals-elements

Let $A$ be a C*-algebra with unit, let $a\in A$ be positive, let $0<p<1$, and let $c_p$ be as in {prf:ref}`lem-power-integrals`. Then

$$
a^p=\frac1{c_p}\int_0^\infty s^{p-1}a(s1+a)^{-1}\,ds\quad\text{and}\quad
a^{1+p}=\frac1{c_p}\int_0^\infty s^{p-1}a^2(s1+a)^{-1}\,ds.
$$

If $a$ is invertible, then

$$
a^{p-1}=\frac1{c_p}\int_0^\infty s^{p-1}(s1+a)^{-1}\,ds.
$$

The integrals are understood as in {prf:ref}`prop-functional-calculus-integrals`: a bounded linear functional $\varphi$ on $A$ has
the same value at the left-hand side as the integral of the values of $\varphi$ on the right-hand side.
:::

:::{prf:proof}
Let $\sigma(a)\subseteq[0,r]$ with $r>0$. For $\lambda\in[0,r]$ and $s>0$ we have $\lambda/(s+\lambda)\leq\min\{1,r/s\}$. So the functions
$s^{p-1}\lambda/(s+\lambda)$ and $s^{p-1}\lambda^2/(s+\lambda)$ are bounded by $h(s)$ and $rh(s)$, where $h(s)=s^{p-1}\min\{1,r/s\}$ is
integrable on $(0,\infty)$. If $a$ is invertible, let $\sigma(a)\subseteq[\varepsilon,r]$ with $\varepsilon>0$. For $\lambda$ in this
interval, $s^{p-1}/(s+\lambda)\leq s^{p-1}\min\{1/\varepsilon,1/s\}$, which is again integrable. So
{prf:ref}`prop-functional-calculus-integrals` applies to the formulas of {prf:ref}`lem-power-integrals`. The elements in the
integrals are the functions of $a$ by {prf:ref}`prop-functional-calculus-rules`.
:::

:::{prf:theorem} Löwner–Heinz theorem
:label: thm-loewner-heinz

1. For $0\leq p\leq1$ the function $\lambda^p$ is operator monotone on $[0,\infty)$. So if $a$ and $b$ are elements of a C*-algebra
   with $0\leq a\leq b$, then $a^p\leq b^p$ for $0<p\leq1$.
1. For $-1\leq p\leq0$ the function $-\lambda^p$ is operator monotone on $(0,\infty)$. So if $a$ and $b$ are elements of a C*-algebra
   with unit, $a$ is positive and invertible, and $a\leq b$, then $b^p\leq a^p$ for $-1\leq p\leq0$.
:::

:::{prf:proof}
(1) For $p=0$ and $p=1$ this is clear. Let
$0<p<1$. By {prf:ref}`lem-power-integrals`, $\lambda^p$ is the integral of the functions $c_p^{-1}s^{p-1}\lambda/(s+\lambda)$ over
$s\in(0,\infty)$. These functions are operator monotone by {prf:ref}`cor-resolvent-functions`, and on every compact subset of
$[0,\infty)$ they have an integrable bound, as shown in the proof of {prf:ref}`prop-power-integrals-elements`. So $\lambda^p$ is
operator monotone by {prf:ref}`prop-operator-monotone-rules`. If the algebra has no unit, we apply this in its unitisation
({prf:ref}`prop-unitisation` and {prf:ref}`thm-functional-calculus-without-unit`).

(2) The function $-\lambda^p$ is the composition of $\lambda^{-p}$, which is operator monotone by (1), and $-1/\lambda$, which is operator
monotone by {prf:ref}`prop-inverse-operator-convex`. So the claim follows from {prf:ref}`prop-operator-monotone-rules`. If
$a$ is positive and invertible and $a\leq b$, then $b$ is positive and invertible ({prf:ref}`thm-positive-invertible`).
:::

:::{prf:theorem} Convexity of powers
:label: thm-powers-operator-convex

1. For $0\leq p\leq1$ the function $\lambda^p$ is operator concave on $[0,\infty)$.
1. For $1\leq p\leq2$ the function $\lambda^p$ is operator convex on $[0,\infty)$.
1. For $-1\leq p\leq0$ the function $\lambda^p$ is operator convex on $(0,\infty)$.
:::

:::{prf:proof}
The functions $1$ and $\lambda$ are operator convex and operator concave. For $\lambda^2$ and self-adjoint $a$ and $b$ we have

$$
(1-t)a^2+tb^2-((1-t)a+tb)^2=t(1-t)(a-b)^2\geq0,
$$

so $\lambda^2$ is operator convex. For $p=-1$ the claim (3) is {prf:ref}`prop-inverse-operator-convex`. In the other cases we use
{prf:ref}`lem-power-integrals` and {prf:ref}`prop-operator-monotone-rules`, with the integrable bounds in the proof of
{prf:ref}`prop-power-integrals-elements`. For $0<p<1$ the function $\lambda^p$ is an integral of positive multiples of
$\lambda/(s+\lambda)$. For $1<p<2$ the function $\lambda^p$ is an integral of positive multiples of $\lambda^2/(s+\lambda)$. For $-1<p<0$
it is an integral of positive multiples of $1/(s+\lambda)$. The first functions are operator concave and the second ones are operator
convex by {prf:ref}`cor-resolvent-functions`. The third ones are operator convex by {prf:ref}`prop-inverse-operator-convex`,
applied to the elements $s1+a$ and $s1+b$.
:::

:::{prf:theorem} The logarithm
:label: thm-logarithm-operator-monotone

The function $\log\lambda$ is operator monotone and operator concave on $(0,\infty)$. So if $a$ and $b$ are elements of a C*-algebra with
unit, $a$ is positive and invertible, and $a\leq b$, then $\log(a)\leq\log(b)$. The function $\lambda\log\lambda$, with the value $0$ at
$0$, is operator convex on $[0,\infty)$.
:::

:::{prf:proof}
For $0<p\leq1$ the function $(\lambda^p-1)/p$ is operator monotone and operator concave on $(0,\infty)$, by
{prf:ref}`thm-loewner-heinz` and {prf:ref}`thm-powers-operator-convex` and {prf:ref}`prop-operator-monotone-rules`. By the estimate
in the proof of {prf:ref}`prop-logarithm-limit`,

$$
\Bigl|\frac{\lambda^p-1}p-\log\lambda\Bigr|\leq\tfrac12\,p\,(\log\lambda)^2\max\{\lambda^p,\lambda^{-p}\}.
$$

So for $p\to0$ these functions converge to $\log\lambda$ uniformly on every compact subset of $(0,\infty)$, and
{prf:ref}`prop-operator-monotone-rules` gives the first claim. If $a$ is positive and invertible and $a\leq b$, then $b$ is
positive and invertible ({prf:ref}`thm-positive-invertible`).

For the last claim we consider the functions $(\lambda^{1+p}-\lambda)/p$ with $0<p\leq\frac12$. They are operator convex on $[0,\infty)$.
The difference of such a function and $\lambda\log\lambda$ is at most $\frac12p\lambda(\log\lambda)^2\max\{\lambda^p,\lambda^{-p}\}$ in
absolute value. For $0<\lambda\leq1$ this is at most $\frac12p\lambda^{1/2}(\log\lambda)^2$, and $\lambda^{1/2}(\log\lambda)^2$ is bounded
on $(0,1]$. So the functions converge to $\lambda\log\lambda$ uniformly on every compact subset of $[0,\infty)$, and
{prf:ref}`prop-operator-monotone-rules` applies again.
:::

:::{prf:example} Functions that are not operator monotone or not operator convex
:label: ex-not-operator-monotone

The following functions are increasing or convex in the usual sense, but not operator monotone or operator convex.

1. For $p>1$ the function $\lambda^p$ is not operator monotone on $[0,\infty)$. Let

   $$
   a=\begin{pmatrix}2&2\\2&2\end{pmatrix}\quad\text{and}\quad b=\begin{pmatrix}3&0\\0&6\end{pmatrix}.
   $$

   The matrix $b-a$ has the trace $5$ and the determinant $0$, so $0\leq a\leq b$. We have $a=4q$ for a projection $q$, all of whose
   entries are $\frac12$, so $a^p=4^pq$. The determinant of $b^p-a^p$ is

   $$
   (3^p-\tfrac12 4^p)(6^p-\tfrac12 4^p)-\tfrac14 4^{2p}=18^p\Bigl(1-\tfrac12\Bigl(\bigl(\tfrac23\bigr)^p+\bigl(\tfrac43\bigr)^p\Bigr)\Bigr).
   $$

   The function $(\frac23)^p+(\frac43)^p$ is strictly convex in $p$, and its value is $2$ for $p=0$ and for $p=1$. So it is greater than
   $2$ for $p>1$, the determinant is negative, and $a^p\not\leq b^p$.
1. The exponential function is not operator monotone on $\mathbb{R}$. For the matrices in (1) and $\varepsilon>0$ let
   $a_\varepsilon=a+\varepsilon1$ and $b_\varepsilon=b+\varepsilon1$. For small $\varepsilon$ we have
   $a_\varepsilon^2\not\leq b_\varepsilon^2$, because $a^2\not\leq b^2$ and the order is closed
   ({prf:ref}`prop-positive-cone-closed`). By {prf:ref}`thm-logarithm-operator-monotone`,
   $2\log(a_\varepsilon)\leq2\log(b_\varepsilon)$. The exponentials of these elements are $a_\varepsilon^2$ and $b_\varepsilon^2$
   ({prf:ref}`prop-logarithm-rules`).
1. The function $\lambda^3$ is not operator convex on $[0,\infty)$. Let

   $$
   a=\begin{pmatrix}2&1\\1&1\end{pmatrix}\quad\text{and}\quad b=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
   $$

   Both matrices are positive, and

   $$
   \tfrac12(a^3+b^3)-\bigl(\tfrac12(a+b)\bigr)^3=\frac14\begin{pmatrix}11&9\\9&7\end{pmatrix}.
   $$

   The determinant of the last matrix without the factor $\frac14$ is $-4$, so it is not positive.
:::

% history

Löwner introduced the functions that preserve the order of symmetric matrices in 1934, for matrices of a fixed size $n$ and for all sizes
(pp. 177–178 of {cite}`Loewner1934`). The main result of this paper describes the functions on an open interval that are monotone for all
sizes. They are the real analytic functions that have an analytic continuation to the upper half-plane whose imaginary part is not
negative there (§6 of {cite}`Loewner1934`). Two years later Kraus studied convex functions of matrices in the same way {cite:p}`Kraus1936`.

In 1951 Heinz extended results of Löwner from matrices to positive self-adjoint operators on a Hilbert space, which may be unbounded. If
$f\geq0$ is continuous on $[0,\infty)$ and has an analytic continuation as above to the plane without the negative real axis, then
$0\leq S\leq T$ implies $f(S)\leq f(T)$ (Satz 2 of {cite}`Heinz1951`). For the powers Heinz stated this as an inequality for vectors: if
$\|Sx\|\leq\|Tx\|$ for all $x$ in the domain of $T$, then $\|S^px\|\leq\|T^px\|$ for all $x$ in the domain of $T^p$ and $0\leq p\leq1$
(Satz 3 of {cite}`Heinz1951`). Heinz credits to Rellich the fact that the inverse reverses the order (Hilfssatz 4 of {cite}`Heinz1951`). In 1952
Kato gave an elementary proof of the inequality for the powers (Theorem 2 of {cite}`Kato1952`). Bendat and Sherman gave another
proof in 1955 of Löwner's result that operator monotone functions are analytic, and showed that a function $f$ on an open interval
is operator convex if and only if the quotients $(f(x)-f(x_0))/(x-x_0)$ are operator monotone functions of $x$ for all $x_0$
(Theorem 2.7, p. 62, and Theorem 3.3, p. 69 of {cite}`BendatSherman1955`). In a note of 1972 Pedersen proved the inequality for
the powers by showing that the set of the exponents for which it holds is closed and convex (Theorem, p. 309 of
{cite}`Pedersen1972b`). Takesaki's book calls
{prf:ref}`thm-loewner-heinz` the Löwner–Heinz theorem and credits the proof given there to Pedersen (Chapter I,
Notes of {cite}`Takesaki1979`). The proof on this page, with the integral of the functions $\lambda/(s+\lambda)$, is the one in Pedersen's book
(1.3.7 and 1.3.8 of {cite}`Pedersen2018`), and the treatment of convexity follows the course of Carlen (Section 2 of {cite}`Carlen2010`).

For the exponents $p>1$ Blackadar's book gives the matrices of {prf:ref}`ex-not-operator-monotone` (II.3.1.11 of {cite}`Blackadar2006`). A
C*-algebra in which $0\leq a\leq b$ always implies $a^p\leq b^p$, for one $p>1$, is commutative (1.3.9 of {cite}`Pedersen2018`).

% formalisation-note

In Mathlib, the integral formulas and the order of the powers are in the folder
`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow`, and the logarithm is in `ExpLog/Order.lean` in the
same place, by Frédéric Dupuis. Mathlib states the monotonicity and the concavity for the powers with exponents in $[0,1]$ and for the
logarithm. There is no general definition of an operator monotone function, and the
convexity for the other exponents is not yet there. For square matrices, the definition, the
rules for operator monotone and operator convex functions, and the example of the square are
linked to Tau Ceti, to the file `TauCeti/Analysis/Matrix/OperatorMonotone/Basic.lean`.
