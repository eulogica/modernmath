(sec-trapezoidal-rule)=
# The trapezoidal rule

The trapezoidal rule approximates the integral of a function over an interval. The interval is divided into $N$ parts of the same length,
and on each part the function is replaced by the linear function with the same values at the two end points. For a function with a bounded
second derivative the error is at most a constant times $N^{-2}$, and the exact constant is known.

This page contains, as its main result, the formula for the error of the trapezoidal rule and the bound that follows from it
({prf:ref}`thm-error-of-the-trapezoidal-rule`).

It also contains the definition of the trapezoidal sums ({prf:ref}`def-trapezoidal-sum`) and their rules
({prf:ref}`prop-rules-for-trapezoidal-sums`), the limit of the error multiplied by $N^2$
({prf:ref}`thm-asymptotic-error-of-the-trapezoidal-rule`), and an example for the function $\frac1x$
({prf:ref}`ex-trapezoidal-rule-logarithm`).

**Conventions.** On this page $a<b$ are real numbers, $N\geq1$ is an integer, and $E$ is a real Banach space. A function on
$[a,b]$ is of class $C^2$ if it is twice differentiable on $[a,b]$, with one-sided derivatives at the end points, and if its second
derivative is continuous on $[a,b]$.

:::{prf:definition} Trapezoidal sum
:label: def-trapezoidal-sum

Let $f\colon[a,b]\to E$ be a function, let $h=\frac{b-a}N$, and let $x_k=a+kh$ for $0\leq k\leq N$. The *trapezoidal sum* of $f$ with
$N$ parts is

$$
T_N(f)=h\,\Big(\frac{f(x_0)}2+f(x_1)+\dots+f(x_{N-1})+\frac{f(x_N)}2\Big).
$$

If $f$ is integrable, then $R_N(f)=\int_a^bf(x)\,dx-T_N(f)$ is the *error* of the trapezoidal rule. The interval is added to the
notation, as in $T_N(f;a,b)$, if there are several intervals.
:::

:::{prf:proposition} Rules for trapezoidal sums
:label: prop-rules-for-trapezoidal-sums

Let $f\colon[a,b]\to E$ be a function, and let $h$ and $x_0,\dots,x_N$ be as in {prf:ref}`def-trapezoidal-sum`.

1. The sum $T_N(f)$ depends linearly on $f$. If $f(x)=u+xv$ with $u,v\in E$, then $R_N(f)=0$.
1. $T_N(f;a,b)=\sum_{k=1}^NT_1(f;x_{k-1},x_k)$. If $f$ is integrable, then $R_N(f;a,b)=\sum_{k=1}^NR_1(f;x_{k-1},x_k)$.
1. $T_{2N}(f)=\frac12T_N(f)+\frac h2\sum_{k=1}^Nf\big(x_{k-1}+\frac h2\big)$.
1. If $\bar f(x)=f(a+b-x)$, then $T_N(\bar f)=T_N(f)$.
:::

:::{prf:proof}
We have $T_1(f;x_{k-1},x_k)=\frac h2(f(x_{k-1})+f(x_k))$, and in the sum over $k$ the values at $x_1,\dots,x_{N-1}$ occur twice. This is
(2). The first claim of (1) is clear. For the second one it is enough by (2) to have $N=1$, and
$\int_a^b(u+xv)\,dx=(b-a)u+\frac{b^2-a^2}2v=\frac{b-a}2\big((u+av)+(u+bv)\big)$. In (3) the points for $2N$ parts are $x_0,\dots,x_N$ and
the $N$ midpoints. For the second set all weights are $\frac h2$, and for the first one they are half of those in $T_N(f)$. (4) is clear,
because $x_k$ is replaced by $x_{N-k}$.
:::

:::{prf:theorem} Error of the trapezoidal rule
:label: thm-error-of-the-trapezoidal-rule

Let $f$ be a continuous function on $[a,b]$ that is twice differentiable on $(a,b)$.

1. If $f$ is real-valued, then there is $\eta\in(a,b)$ with

   $$
   R_N(f)=-\frac{(b-a)^3}{12N^2}\,f''(\eta).
   $$

   In particular $\int_a^bf(x)\,dx\leq T_N(f)$ if $f''\geq0$ on $(a,b)$.
1. Let $f$ have values in $E$, and let $M$ be a number with $\|f''(x)\|\leq M$ for all $x\in(a,b)$. Then

   $$
   \|R_N(f)\|\leq\frac{(b-a)^3}{12N^2}\,M .
   $$
:::

:::{prf:proof}
(1) First let $N=1$. Let $L$ be the linear function with $L(a)=f(a)$ and $L(b)=f(b)$, and let $u(x)=(x-a)(b-x)$. For $x\in(a,b)$ let
$w(x)=\frac{L(x)-f(x)}{u(x)}$. The function $t\mapsto f(t)-L(t)+w(x)u(t)$ has the zeros $a$, $x$, and $b$. By Rolle's theorem
({prf:ref}`thm-rolle`) its derivative has a zero in $(a,x)$ and a zero in $(x,b)$, and its second derivative $f''(t)-2w(x)$ has a zero
between them. So $w(x)=\frac12f''(\xi)$ for some $\xi\in(a,b)$. The function $w$ is continuous on $(a,b)$, and $wu=L-f$ is integrable. By
{prf:ref}`thm-first-mean-value-theorem-for-integrals`(1) for the interval $(a,b)$ there is $c\in(a,b)$ with

$$
T_1(f)-\int_a^bf(x)\,dx=\int_a^b(L(x)-f(x))\,dx=w(c)\int_a^bu(x)\,dx=w(c)\,\frac{(b-a)^3}6 ,
$$

because $\int_a^bL(x)\,dx=T_1(L)=T_1(f)$. This proves the claim for $N=1$.

For arbitrary $N$ this result for the intervals $[x_{k-1},x_k]$ and {prf:ref}`prop-rules-for-trapezoidal-sums`(2) give points
$\eta_k\in(x_{k-1},x_k)$ with

$$
R_N(f)=-\frac{h^3}{12}\sum_{k=1}^Nf''(\eta_k)=-\frac{(b-a)^3}{12N^2}\cdot\frac1N\sum_{k=1}^Nf''(\eta_k).
$$

The mean of the numbers $f''(\eta_k)$ lies between the smallest and the largest of them. So by Darboux's theorem
({prf:ref}`thm-darboux`(1)) for $f'$ on $(a,b)$ it is a value $f''(\eta)$ with $\eta\in(a,b)$.

(2) By {prf:ref}`cor-norming-functionals` there is a bounded linear functional $\ell$ on $E$ with $\|\ell\|\leq1$ and
$\ell(R_N(f))=\|R_N(f)\|$. The real function $\ell\circ f$ satisfies $|(\ell\circ f)''|\leq M$ on $(a,b)$ and
$R_N(\ell\circ f)=\ell(R_N(f))$ ({prf:ref}`prop-bochner-integral-properties`(1)). Now use (1).
:::

The constant $\frac1{12}$ is the best possible one: for $f(x)=x^2$ we have $R_N(f)=-\frac{(b-a)^3}{6N^2}$ and $f''=2$.

:::{prf:theorem} Asymptotic error of the trapezoidal rule
:label: thm-asymptotic-error-of-the-trapezoidal-rule

Let $f\colon[a,b]\to E$ be of class $C^2$. Then

$$
N^2R_N(f)\to-\frac{(b-a)^2}{12}\,\big(f'(b)-f'(a)\big)\qquad\text{as }N\to\infty .
$$
:::

:::{prf:proof}
Let $\varepsilon>0$. Since $f''$ is uniformly continuous, for all large $N$ we have $\|f''(x)-f''(x_k)\|\leq\varepsilon$ for all $k$ and
all $x\in[x_{k-1},x_k]$. We apply {prf:ref}`thm-error-of-the-trapezoidal-rule`(2) on $[x_{k-1},x_k]$ to the function
$f(x)-\frac12x^2f''(x_k)$. The error for $\frac12x^2f''(x_k)$ is $-\frac{h^3}{12}f''(x_k)$. So

$$
\Big\|R_1(f;x_{k-1},x_k)+\frac{h^3}{12}f''(x_k)\Big\|\leq\frac{h^3}{12}\,\varepsilon ,
$$

and $\big\|h^3f''(x_k)-h^2\int_{x_{k-1}}^{x_k}f''(x)\,dx\big\|\leq h^3\varepsilon$. The sum over $k$ gives

$$
\Big\|R_N(f)+\frac{h^2}{12}\int_a^bf''(x)\,dx\Big\|\leq\frac{Nh^3}6\,\varepsilon=\frac{(b-a)^3}{6N^2}\,\varepsilon .
$$

By {prf:ref}`thm-second-fundamental-theorem-of-calculus`(1) the integral is $f'(b)-f'(a)$. Now multiply by $N^2$.
:::

If $f'(a)=f'(b)$, for example if $f$ is the restriction of a periodic function of class $C^2$ to one period, then the error is smaller
than every multiple of $N^{-2}$ for large $N$.

:::{prf:example} Approximation of $\log2$
:label: ex-trapezoidal-rule-logarithm

For $f(x)=\frac1x$ on $[1,2]$ we have

$$
\frac1{48N^2}<T_N(f)-\log2<\frac1{6N^2}\qquad\text{for all }N\geq1 .
$$

For example $T_2(f)=\frac12\big(\frac12+\frac23+\frac14\big)=\frac{17}{24}$.
:::

:::{prf:proof}
The integral of $\frac1x$ over $[1,2]$ is $\log2$, and $f''(x)=\frac2{x^3}$ lies strictly between $\frac14$ and $2$ for $x\in(1,2)$. Now
use {prf:ref}`thm-error-of-the-trapezoidal-rule`(1).
:::

% history
The page follows Atkinson's textbook of numerical analysis. There the error formula and its asymptotic form are proved for real functions
of class $C^2$ (pp. 251–254 of {cite}`Atkinson1989`). The proof on this page uses the same idea, the mean value theorem for integrals applied
to the error of the linear interpolation. It needs only the existence of the second derivative in the open interval, because the values of
a derivative also have the intermediate value property.

For continuous functions that need not be twice differentiable, Cruz-Uribe and Neugebauer prove sharp bounds of other kinds, for example
in terms of a Hölder constant or of the variation of the function (Theorems 1.1 and 1.6, pp. 3–4 of {cite}`CruzUribeNeugebauer2002`). They
use integration by parts, and say that this idea seems to date back to von Mises, and before that to Peano
(p. 3 of {cite}`CruzUribeNeugebauer2002`).

The text follows {cite:p}`Atkinson1989`, and Mathlib in the assumptions of item (2) of {prf:ref}`thm-error-of-the-trapezoidal-rule`.

% formalisation-note

The formalisation links on this page point to Mathlib: to `MeasureTheory.Integral.IntervalIntegral.TrapezoidalRule` (by
P. Michael Kielstra). There the error has the opposite sign, and the interval is allowed to be passed through in the other direction.
