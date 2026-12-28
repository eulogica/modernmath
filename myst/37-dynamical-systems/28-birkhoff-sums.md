(sec-birkhoff-sums)=
# Birkhoff sums and averages

The Birkhoff sums of a function under a map are the sums of the values of the function at the first points of an orbit of the map, and the
Birkhoff averages are these sums divided by the number of the points. For example, let $T(x)=10x-\lfloor10x\rfloor$ for $x\in[0,1)$, and let
$f(x)=1$ if the first decimal digit of $x$ is a seven, and $f(x)=0$ otherwise. The Birkhoff sum $f(x)+f(T(x))+\dots+f(T^{n-1}(x))$ is then
the number of sevens among the first $n$ decimal digits of $x$, and the Birkhoff average is their relative frequency. If a map preserves a
finite measure, then the averages of every integrable function converge at almost every point. This is the pointwise ergodic theorem
({prf:ref}`thm-birkhoff-ergodic-theorem`), whose proof rests on the inequalities of this page.

This page contains, as its main results, the theorem that, if the $m$th iterate of a map is the identity, every function with values in a
real vector space differs from its $m$th Birkhoff average by a coboundary ({prf:ref}`thm-cohomological-equation-on-cycles`); the maximal
ergodic theorem for integrable functions and an arbitrary invariant measure ({prf:ref}`thm-maximal-ergodic-theorem`); the maximal inequality
for the set on which some average exceeds a given number ({prf:ref}`thm-maximal-inequality`), with its consequence for functions with values
in a normed space ({prf:ref}`cor-weak-type-inequality-for-birkhoff-averages`); and the dominated ergodic theorem, which bounds the supremum
of the averages in $L^p$ for $p>1$ ({prf:ref}`thm-dominated-ergodic-theorem`).

It also contains the definition of the sums and averages ({prf:ref}`def-birkhoff-sum`); their rules
({prf:ref}`prop-rules-for-birkhoff-sums`), with those for semiconjugate maps and iterates
({prf:ref}`prop-birkhoff-sums-semiconjugacies-iterates`); coboundaries ({prf:ref}`def-coboundary-of-a-map` and
{prf:ref}`prop-birkhoff-sums-of-coboundaries`); periodic points ({prf:ref}`prop-birkhoff-sums-at-periodic-points`); the comparison of the
averages at two points of a normed space ({prf:ref}`prop-birkhoff-averages-in-normed-spaces`) and their convergence
({prf:ref}`prop-convergence-of-birkhoff-averages`); their upper and lower limits
({prf:ref}`prop-upper-and-lower-limits-of-birkhoff-averages`); the averages for a map that does not increase distances
({prf:ref}`prop-birkhoff-averages-of-nonexpansive-maps`); measurability and integrals ({prf:ref}`prop-measurability-of-birkhoff-sums` and
{prf:ref}`prop-integrals-of-birkhoff-averages`); sums of measures along an orbit ({prf:ref}`prop-birkhoff-sums-of-measures`); the maximal
function ({prf:ref}`def-maximal-function`) with its recursion ({prf:ref}`lem-maxima-of-birkhoff-sums`); and examples
({prf:ref}`ex-birkhoff-averages`).

**Conventions.** We have $\mathbb{N}=\{0,1,2,\dots\}$, and $T^n$ is the $n$th iterate of a map $T\colon X\to X$, with $T^0$ the identity.
The letter $\mathbb{K}$ stands for $\mathbb{R}$ or $\mathbb{C}$, and normed spaces are vector spaces over $\mathbb{K}$. Maps that preserve a
measure and nonsingular maps are as in {prf:ref}`def-measure-preserving-map`. For a function $f$ with values in a normed space, $\|f\|$ is
the function $x\mapsto\|f(x)\|$. For a real function $f$ and a number $a$ we write $\{f>a\}$ for $\{x\in X:f(x)>a\}$. Let $\mu$ be a measure
on $X$, let $V$ be a normed space, and let $1\leq p\leq\infty$. The space $L^p(\mu;V)$ consists of the almost everywhere strongly measurable
functions $f\colon X\to V$ ({prf:ref}`def-strongly-measurable-map`) with $\|f\|_p=\big\|\,\|f\|\,\big\|_{L^p(\mu)}<\infty$, where functions
that are equal almost everywhere are identified. For $V=\mathbb{K}$ this is the space $L^p(\mu)$ of {prf:ref}`def-lebesgue-space`, and for a
Banach space $V$ and a $\sigma$-finite measure it is the space of {prf:ref}`def-bochner-lp`. If $V$ is a Banach space, then a function in
$L^1(\mu;V)$ is integrated as on [](#sec-bochner-integral); that $\mu$ is $\sigma$-finite is not needed, because such a function vanishes
outside a countable union of sets of finite measure ({prf:ref}`prop-markov-inequality`(3)). The class of a function in $L^p(\mu;V)$ contains
a function that is defined and strongly measurable on all of $X$, and Birkhoff sums are formed with such a function; by
{prf:ref}`prop-measurability-of-birkhoff-sums`(2) the choice does not matter up to a null set.

(sec-bs-definition)=
## Definition and rules

:::{prf:definition} Birkhoff sums and Birkhoff averages
:label: def-birkhoff-sum

Let $T\colon X\to X$ be a map of a set, let $M$ be a commutative monoid, written additively, let $f\colon X\to M$ be a function, and let
$n\in\mathbb{N}$. The $n$th *Birkhoff sum* of $f$ under $T$ is the function $S_nf\colon X\to M$ with

$$
S_nf(x)=\sum_{k=0}^{n-1}f(T^k(x)) .
$$

If $M$ is a vector space over a field in which the integer $n$ is not zero, then the $n$th *Birkhoff average* of $f$ under $T$ is the
function $A_nf=\frac1nS_nf$. If the map has to be named, we write $S_n^Tf$ and $A_n^Tf$.
:::

The average $A_nf(x)$ is the only element $v$ of $M$ with $nv=S_nf(x)$. So it does not depend on the field if $M$ is a vector space over
several fields. The most useful of the following rules is the third equation in (1): it says how a Birkhoff sum splits at an intermediate
time.

:::{prf:proposition} Rules for Birkhoff sums and averages
:label: prop-rules-for-birkhoff-sums

Let $T\colon X\to X$ be a map of a set, let $M$ be a commutative monoid, let $f,g\colon X\to M$ be functions, and let $m,n\in\mathbb{N}$.

1. We have $S_0f=0$, $S_1f=f$, and $S_{m+n}f=S_mf+(S_nf)\circ T^m$. In particular $S_{n+1}f=S_nf+f\circ T^n=f+(S_nf)\circ T$.
1. We have $S_n(f+g)=S_nf+S_ng$, and $\varphi\circ S_nf=S_n(\varphi\circ f)$ for every homomorphism $\varphi$ from $M$ to a commutative
   monoid.
1. We have $S_n(f\circ T)=(S_nf)\circ T$.
1. If $f\circ T=f$, then $S_nf=nf$. If $x\in X$ is a point with $T(x)=x$, then $S_nf(x)=nf(x)$.
1. If $M$ is a group, then $(S_nf)\circ T-S_nf=f\circ T^n-f$.
1. Let $M$ be a vector space over a field $K$ in which $n\neq0$, and let $a,b\in K$. Then $A_n(af+bg)=aA_nf+bA_ng$,
   $A_n(f\circ T)=(A_nf)\circ T$, and $(A_nf)\circ T-A_nf=\frac1n(f\circ T^n-f)$. If $f\circ T=f$, then $A_nf=f$.
:::

:::{prf:proof}
(1) The first two equations are clear. In the sum $S_{m+n}f(x)$ the terms with $k<m$ have the sum $S_mf(x)$, and the terms with $k=m+j$,
$0\leq j<n$, are $f(T^j(T^m(x)))$ and have the sum $S_nf(T^m(x))$. The other two equations are the cases $S_{n+1}$ and $S_{1+n}$.

(2) and (3) follow from the definition, since $f(T(T^k(x)))=f(T^k(T(x)))$. In (4) all the terms $f(T^k(x))$ are equal to $f(x)$. For (5) we
compare the two expressions for $S_{n+1}f$ in (1). In (6) we divide by $n$ in (2), (3), (5), and (4), where in (2) also the homomorphisms
$v\mapsto av$ and $v\mapsto bv$ are used.
:::

The equation $S_{m+n}f=S_mf+(S_nf)\circ T^m$ is called the *cocycle identity*. For functions with values in a monoid that is not commutative
see {prf:ref}`def-multiplicative-cocycle` and {prf:ref}`prop-cocycle-identity`.

:::{prf:proposition} Semiconjugate maps and iterates
:label: prop-birkhoff-sums-semiconjugacies-iterates

Let $T\colon X\to X$ and $R\colon Y\to Y$ be maps of sets, let $M$ be a commutative monoid, and let $k,n\in\mathbb{N}$.

1. If $h\colon X\to Y$ is a map with $h\circ T=R\circ h$, then $S_n^T(u\circ h)=(S_n^Ru)\circ h$ for every function $u\colon Y\to M$.
1. We have $S_n^{T^k}(S_k^Tf)=S_{kn}^Tf$ for every function $f\colon X\to M$.
:::

:::{prf:proof}
(1) We have $h\circ T^j=R^j\circ h$ for every $j$, by induction, and so $u(h(T^j(x)))=u(R^j(h(x)))$.

(2) The value of the left side at $x$ is the sum of the terms $f(T^{kj+i}(x))$ with $0\leq j<n$ and $0\leq i<k$. Every integer $l$ with
$0\leq l<kn$ has exactly one representation $l=kj+i$ of this kind.
:::

(sec-bs-coboundaries)=
## Coboundaries and periodic points

The Birkhoff sums of a function of the form $\psi\circ T-\psi$ telescope, and so they are known explicitly.

:::{prf:definition} Coboundaries
:label: def-coboundary-of-a-map

Let $T\colon X\to X$ be a map of a set, and let $G$ be an abelian group. A function $f\colon X\to G$ is a *coboundary* for $T$ if there is a
function $\psi\colon X\to G$ with $f=\psi\circ T-\psi$. Every such function $\psi$ is a *transfer function* of $f$. Two functions $X\to G$
are *cohomologous* for $T$ if their difference is a coboundary for $T$.
:::

The coboundaries form a group, and so being cohomologous is an equivalence relation. In other settings the transfer function is required to
be continuous, measurable, or integrable.

:::{prf:proposition} Birkhoff sums of coboundaries
:label: prop-birkhoff-sums-of-coboundaries

Let $T\colon X\to X$ be a map of a set, let $G$ be an abelian group, and let $f,\psi\colon X\to G$ be functions.

1. We have $f=\psi\circ T-\psi$ if and only if $S_nf=\psi\circ T^n-\psi$ for every $n\in\mathbb{N}$.
1. Let $f=\psi\circ T-\psi$. A function $\psi'\colon X\to G$ is a transfer function of $f$ if and only if $(\psi'-\psi)\circ T=\psi'-\psi$.
:::

:::{prf:proof}
(1) If $f=\psi\circ T-\psi$, then $S_nf=S_n(\psi\circ T)-S_n\psi=(S_n\psi)\circ T-S_n\psi=\psi\circ T^n-\psi$ by
{prf:ref}`prop-rules-for-birkhoff-sums`(2), (3), and (5). The converse is the case $n=1$.

(2) The equation $\psi'\circ T-\psi'=\psi\circ T-\psi$ is another form of $(\psi'-\psi)\circ T=\psi'-\psi$.
:::

Let $f=\psi\circ T-\psi$ have values in a normed space, and let $\|\psi(x)\|\leq C$ for every $x\in X$. Then $\|S_nf(x)\|\leq2C$ for all $x$
and $n$. So the averages of a coboundary with a bounded transfer function converge to $0$ uniformly.

At a periodic point the Birkhoff sums are determined by the values of the function on a finite set, and the averages converge.

:::{prf:proposition} Birkhoff sums at periodic points
:label: prop-birkhoff-sums-at-periodic-points

Let $T\colon X\to X$ be a map of a set, and let $x\in X$ be a periodic point of period $p\geq1$, so that $T^p(x)=x$.

1. Let $M$ be a commutative monoid, and let $f\colon X\to M$ be a function. Then $S_pf(T(x))=S_pf(x)$, and $S_{qp+r}f(x)=q\,S_pf(x)+S_rf(x)$
   for all $q,r\in\mathbb{N}$.
1. Let $V$ be a normed space, and let $f\colon X\to V$ be a function. Then $A_nf(x)\to A_pf(x)$ as $n\to\infty$.
:::

:::{prf:proof}
(1) We have $S_pf(T(x))=\sum_{k=1}^pf(T^k(x))$, and the term $f(T^p(x))=f(x)$ of this sum can be moved to the front. The point $x$ is fixed
by $T^p$. So $S_{pq}f(x)=q\,S_pf(x)$ by {prf:ref}`prop-birkhoff-sums-semiconjugacies-iterates`(2) and
{prf:ref}`prop-rules-for-birkhoff-sums`(4), and the second equation follows from the cocycle identity, since $T^{qp}(x)=x$.

(2) Let $n=qp+r$ with $0\leq r<p$. By (1) we have $S_nf(x)-nA_pf(x)=S_rf(x)-rA_pf(x)$. The right side has only $p$ possible values, and so
its quotient by $n$ converges to $0$.
:::

If all points are periodic with a common period, then every function with values in a real vector space is cohomologous to exactly one
invariant function.

:::{prf:theorem} The cohomological equation on finite cycles
:label: thm-cohomological-equation-on-cycles

Let $m\geq1$ be an integer, let $T\colon X\to X$ be a map of a set such that $T^m$ is the identity, let $E$ be a vector space over a field
in which $m\neq0$, and let $b\colon X\to E$ be a function.

1. The function $A_mb$ is invariant, that is, $(A_mb)\circ T=A_mb$, and it is cohomologous to $b$. More precisely $A_mb-b=c\circ T-c$ for
   the function

   $$
   c(x)=-\frac1m\sum_{j=0}^{m-1}j\,b(T^j(x)) .
   $$

1. If $a\colon X\to E$ is a function with $a\circ T=a$ that is cohomologous to $b$, then $a=A_mb$.

If $T$ is an arbitrary map of $X$ and $x$ is a point with $T^m(x)=x$, then $A_mb(T(x))=A_mb(x)$ and $c(T(x))-c(x)=A_mb(x)-b(x)$ hold at this
point.
:::

:::{prf:proof}
Let $x$ be a point with $T^m(x)=x$. By {prf:ref}`prop-birkhoff-sums-at-periodic-points`(1) we have $S_mb(T(x))=S_mb(x)$, and therefore

$$
\begin{aligned}
\sum_{j=0}^{m-1}j\,b(T^{j+1}(x))&=\sum_{i=1}^m(i-1)\,b(T^i(x))=\sum_{i=1}^mi\,b(T^i(x))-S_mb(T(x))\\
&=\sum_{i=0}^{m-1}i\,b(T^i(x))+m\,b(x)-S_mb(x) .
\end{aligned}
$$

Multiplication by $-\frac1m$ gives $c(T(x))=c(x)-b(x)+A_mb(x)$. This proves (1) and the last statement.

(2) Let $a-b=c'\circ T-c'$. Then $S_ma-S_mb=c'\circ T^m-c'=0$ by {prf:ref}`prop-birkhoff-sums-of-coboundaries`(1), and $S_ma=ma$ by
{prf:ref}`prop-rules-for-birkhoff-sums`(4). So $a=\frac1mS_mb$.
:::

So on a finite cycle the equation $b=c\circ T-c$ has a solution $c$ if and only if the sum of $b$ over the cycle is zero.

(sec-bs-orbits)=
## Averages along an orbit

:::{prf:proposition} Birkhoff averages in normed spaces
:label: prop-birkhoff-averages-in-normed-spaces

Let $T\colon X\to X$ be a map of a set, let $f\colon X\to V$ be a function with values in a normed space, let $x,y\in X$, and let $n\geq1$.

1. We have

   $$
   n\,\|A_nf(x)-A_nf(y)\|=\|S_nf(x)-S_nf(y)\|\leq\sum_{k=0}^{n-1}\|f(T^k(x))-f(T^k(y))\| .
   $$

1. We have $\|S_nf(T(x))-S_nf(x)\|=\|f(T^n(x))-f(x)\|$ and $\|A_nf(T(x))-A_nf(x)\|=\frac1n\|f(T^n(x))-f(x)\|$. In particular, if $f$ is
   bounded on the orbit $\{T^k(x):k\in\mathbb{N}\}$, then $A_nf(T(x))-A_nf(x)\to0$ as $n\to\infty$.
:::

:::{prf:proof}
(1) is the triangle inequality, and (2) follows from {prf:ref}`prop-rules-for-birkhoff-sums`(5) and (6).
:::

:::{prf:proposition} Convergence of Birkhoff averages at a point
:label: prop-convergence-of-birkhoff-averages

Let $T\colon X\to X$ be a map of a set, let $f\colon X\to V$ be a function with values in a normed space, let $x\in X$, and let $c\in V$.

1. We have $\|A_nf(x)\|\leq A_n\|f\|(x)$ for every $n\geq1$.
1. If $A_nf(x)\to c$ as $n\to\infty$, then $\frac1{n+N}S_nf(x)\to c$ for every $N\in\mathbb{N}$, and $\frac1nf(T^n(x))\to0$.
1. We have $A_nf(x)\to c$ if and only if $A_nf(T(x))\to c$. So the set $C$ of the points of $X$ at which the averages $A_nf$ converge
   satisfies $T^{-1}(C)=C$, and the limit has the same value at a point $x\in C$ and at $T(x)$.
:::

:::{prf:proof}
(1) is the triangle inequality. (2) follows from the equations

$$
\begin{aligned}
\frac1{n+N}S_nf(x)&=\frac n{n+N}A_nf(x),\\
\frac1nf(T^n(x))&=\frac1n\big(S_{n+1}f(x)-S_nf(x)\big)=\frac{n+1}nA_{n+1}f(x)-A_nf(x) .
\end{aligned}
$$

For (3) we divide the equation $S_{n+1}f(x)=f(x)+S_nf(T(x))$ of {prf:ref}`prop-rules-for-birkhoff-sums`(1) by $n$, which gives

$$
A_nf(T(x))=\frac{n+1}nA_{n+1}f(x)-\frac1nf(x) .
$$
:::

:::{prf:proposition} Upper and lower limits of Birkhoff averages
:label: prop-upper-and-lower-limits-of-birkhoff-averages

Let $T\colon X\to X$ be a map of a set, and let $f\colon X\to\mathbb{R}$ be a function. For $x\in X$ let

$$
\overline Af(x)=\limsup_{n\to\infty}A_nf(x)\qquad\text{and}\qquad\underline Af(x)=\liminf_{n\to\infty}A_nf(x),
$$

as elements of $[-\infty,\infty]$. Then $\overline Af\circ T=\overline Af$ and $\underline Af\circ T=\underline Af$.
:::

:::{prf:proof}
We first show that $\limsup_n(u_nt_n+v_n)=\limsup_nt_n$ if $(t_n)$, $(u_n)$, and $(v_n)$ are sequences of real numbers with $u_n\to1$ and
$v_n\to0$. If $c'$ is a real number with $c'>\limsup_nt_n$, then $t_n<c'$ and $u_n>0$ for all large $n$, and so $u_nt_n+v_n<u_nc'+v_n$,
where the right side converges to $c'$. Therefore $\limsup_n(u_nt_n+v_n)\leq c'$, and this proves $\limsup_n(u_nt_n+v_n)\leq\limsup_nt_n$.
The opposite inequality is the same statement for the sequence $u_nt_n+v_n$, since $t_n=u_n^{-1}(u_nt_n+v_n)-u_n^{-1}v_n$ for all large $n$.

By {prf:ref}`prop-rules-for-birkhoff-sums`(1) we have $A_nf(T(x))=\frac{n+1}nA_{n+1}f(x)-\frac1nf(x)$, and so
$\overline Af(T(x))=\overline Af(x)$. Since $A_n(-f)=-A_nf$, we have $\underline Af=-\overline A(-f)$
({prf:ref}`thm-limsup-sums-products`(1)), and the statement for $\underline Af$ follows from that for the function $-f$.
:::

By the equation $\underline Af=-\overline A(-f)$ every statement on upper limits gives one on lower limits. No hypothesis on $f$ is needed.
If $f$ is not bounded on the orbit of $x$, then the difference $A_nf(T(x))-A_nf(x)$ need not converge to $0$, but the upper limits of the
two sequences are the same.

:::{prf:proposition} Birkhoff averages of maps that do not increase distances
:label: prop-birkhoff-averages-of-nonexpansive-maps

Let $f$ be a uniformly continuous map of a metric space $(X,d)$ into a normed space $V$, and let $T\colon X\to X$ be a map such that
$d(T(x),T(y))\leq d(x,y)$ for all $x,y\in X$.

1. The family of the functions $A_nf$ with $n\geq1$ is uniformly equicontinuous.
1. If $l\colon X\to V$ is continuous, then the set of the points $x\in X$ with $A_nf(x)\to l(x)$ is closed.
:::

:::{prf:proof}
(1) Let $\varepsilon>0$, and let $\delta>0$ be such that $\|f(x)-f(y)\|\leq\varepsilon$ for all $x,y$ with $d(x,y)\leq\delta$. If
$d(x,y)\leq\delta$, then $d(T^k(x),T^k(y))\leq\delta$ for every $k$, and $\|A_nf(x)-A_nf(y)\|\leq\varepsilon$ for every $n\geq1$ by
{prf:ref}`prop-birkhoff-averages-in-normed-spaces`(1).

(2) Let $x$ be in the closure of this set, and let $\varepsilon>0$. By (1) and the continuity of $l$ there is a point $y$ of the set with
$\|A_nf(x)-A_nf(y)\|\leq\varepsilon$ for every $n\geq1$ and $\|l(x)-l(y)\|\leq\varepsilon$. Then
$\|A_nf(x)-l(x)\|\leq2\varepsilon+\|A_nf(y)-l(y)\|\leq3\varepsilon$ for all large $n$.
:::

(sec-bs-integrals)=
## Measurability and integrals

:::{prf:proposition} Measurability of Birkhoff sums
:label: prop-measurability-of-birkhoff-sums

Let $(X,\mathcal{A},\mu)$ be a measure space, let $T\colon X\to X$ be a measurable map, let $V$ be a normed space, and let $n\geq1$.

1. If $f\colon X\to\mathbb{K}$ is measurable, then $S_nf$ and $A_nf$ are measurable.
1. Let $T$ be nonsingular for $\mu$. If $f$ and $g$ are maps from $X$ to a commutative monoid that are equal almost everywhere, then almost
   every $x\in X$ satisfies $S_kf(x)=S_kg(x)$ for every $k\in\mathbb{N}$. If $f\colon X\to V$ is almost everywhere strongly measurable, then
   so are $S_nf$ and $A_nf$.
1. If $T$ preserves $\mu$ and $f\in L^1(\mu;V)$, then $S_nf$ and $A_nf$ belong to $L^1(\mu;V)$.
:::

:::{prf:proof}
(1) The functions $f\circ T^k$ are measurable, and so are their sums and multiples ({prf:ref}`prop-operations-on-measurable-functions`(4)).

(2) By {prf:ref}`prop-nonsingular-maps`(2) the maps $f\circ T^k$ and $g\circ T^k$ are equal almost everywhere for every $k$. So almost every
$x$ satisfies $f(T^k(x))=g(T^k(x))$ for every $k\in\mathbb{N}$, by {prf:ref}`prop-negligible-sets`(1). Let $f\colon X\to V$ be almost
everywhere strongly measurable. The iterate $T^k$ is nonsingular by {prf:ref}`prop-nonsingular-maps`(1), and so $f\circ T^k$ is almost
everywhere strongly measurable. The addition $V\times V\to V$ and the multiplication by a scalar are continuous. So $S_nf$ and $A_nf$ are
almost everywhere strongly measurable. All this is in {prf:ref}`prop-rules-for-strongly-measurable-maps`(2), (3), and (6).

(3) By {prf:ref}`prop-invariant-measures-and-integrals`(1) we have $\int\|f\circ T^k\|\,d\mu=\int\|f\|\,d\mu$ for every $k$, and so
$\int\|S_nf\|\,d\mu\leq n\int\|f\|\,d\mu<\infty$.
:::

:::{prf:proposition} Integrals and norms of Birkhoff averages
:label: prop-integrals-of-birkhoff-averages

Let $T\colon X\to X$ be a map that preserves the measure $\mu$ of a measure space $(X,\mathcal{A},\mu)$, let $V$ be a normed space, and let
$n\geq1$.

1. If $V$ is a Banach space and $f\in L^1(\mu;V)$, then $\int S_nf\,d\mu=n\int f\,d\mu$ and $\int A_nf\,d\mu=\int f\,d\mu$.
1. Let $1\leq p\leq\infty$. The map $Ug=g\circ T$ is a linear isometry of $L^p(\mu;V)$ into itself, and for $f\in L^p(\mu;V)$ the function
   $A_nf$ represents the element $\frac1n\sum_{k=0}^{n-1}U^kf$. In particular $A_nf\in L^p(\mu;V)$ and $\|A_nf\|_p\leq\|f\|_p$.
:::

:::{prf:proof}
(1) It is enough to show that $\int f\circ T\,d\mu=\int f\,d\mu$ for $f\in L^1(\mu;V)$, since then the integrals of all the functions
$f\circ T^k$ are equal. For $f=1_Av$ with $v\in V$ and $\mu(A)<\infty$ the equation says that $\mu(T^{-1}(A))v=\mu(A)v$, and it follows for
simple functions $g$ that vanish outside a set of finite measure. By {prf:ref}`def-bochner-integral` there are such functions $g_j$ with
$\int\|f-g_j\|\,d\mu\to0$ and $\int g_j\,d\mu\to\int f\,d\mu$. By {prf:ref}`prop-invariant-measures-and-integrals`(1) we have
$\int\|f\circ T-g_j\circ T\|\,d\mu=\int\|f-g_j\|\,d\mu$. So $\int g_j\,d\mu=\int g_j\circ T\,d\mu$ also converges to $\int f\circ T\,d\mu$.

(2) If $g$ is almost everywhere strongly measurable, then so is $g\circ T$ ({prf:ref}`prop-rules-for-strongly-measurable-maps`(6)), and its
class depends only on the class of $g$ ({prf:ref}`prop-nonsingular-maps`(2)). By {prf:ref}`prop-lebesgue-spaces-and-maps`(1), for the
function $\|g\|$ and $T_{*}\mu=\mu$, we have $\|g\circ T\|_p=\|g\|_p$. So $U$ is a linear isometry, and $U^kf$ is the class of $f\circ T^k$.
The inequality follows from Minkowski's inequality ({prf:ref}`thm-minkowski-inequality-integrals`(1)).
:::

:::{prf:proposition} Birkhoff sums of measures
:label: prop-birkhoff-sums-of-measures

Let $X$ be a measurable space, let $T\colon X\to X$ be a map, let $(\mu_y)_{y\in X}$ be a family of measures on $X$, let $x\in X$, and let
$n\geq1$. Let $\sigma$ be the measure $\sum_{k=0}^{n-1}\mu_{T^k(x)}$. If $g\colon X\to\mathbb{K}$ is integrable for each of the measures
$\mu_{T^k(x)}$ with $0\leq k<n$, then it is integrable for $\sigma$, and

$$
\int g\,d\sigma=\sum_{k=0}^{n-1}\int g\,d\mu_{T^k(x)}\qquad\text{and}\qquad
\int g\,d\big(\tfrac1n\sigma\big)=\frac1n\sum_{k=0}^{n-1}\int g\,d\mu_{T^k(x)} .
$$

In particular $\int g\,d\big(\frac1n\sum_{k=0}^{n-1}\delta_{T^k(x)}\big)=A_ng(x)$ for every measurable function $g\colon X\to\mathbb{K}$,
where $\delta_y$ is the point mass at $y$.
:::

:::{prf:proof}
The first equation is {prf:ref}`prop-integrable-for-derived-measures`(3). By {prf:ref}`prop-integrals-for-derived-measures`(3) an integral
for $\frac1n\sigma$ is $\frac1n$ times the integral for $\sigma$; this holds for nonnegative functions, and so for the integrable ones. The
last statement follows, because $\int g\,d\delta_y=g(y)$ ({prf:ref}`prop-integrals-for-derived-measures`(5)).
:::

The measure $\frac1n\sum_{k=0}^{n-1}\delta_{T^k(x)}$ is called the *empirical measure* of the first $n$ points of the orbit of $x$.

(sec-bs-maximal)=
## The maximal ergodic theorem

The theorems of this subsection bound the measure of the set on which the largest of the averages $A_1f,A_2f,\dots$ of a real function $f$
is large. With such a bound, convergence almost everywhere passes from a dense set of functions to its closure
({prf:ref}`lem-closedness-of-convergence-almost-everywhere`).

:::{prf:definition} Maxima of Birkhoff sums, and the maximal function
:label: def-maximal-function

Let $T\colon X\to X$ be a map of a set, and let $f\colon X\to\mathbb{R}$ be a function. For $n\in\mathbb{N}$ and $x\in X$ let

$$
M_nf(x)=\max_{0\leq k\leq n}S_kf(x)\qquad\text{and}\qquad f^*(x)=\sup_{k\geq1}A_kf(x)\in(-\infty,\infty] .
$$

The function $f^*$ is the *maximal function* of $f$ for $T$.
:::

We have $M_nf\geq0$ because $S_0f=0$. The set $\{M_nf>0\}$ consists of the points $x$ with $S_kf(x)>0$ for some $k$ with $1\leq k\leq n$.

:::{prf:lemma} Recursion for the maxima
:label: lem-maxima-of-birkhoff-sums

Let $T\colon X\to X$ be a map of a set, let $f\colon X\to\mathbb{R}$ be a function, and let $n\in\mathbb{N}$.

1. We have $M_{n+1}f=\max(0,f+(M_nf)\circ T)$.
1. We have $M_nf\leq1_{\{M_nf>0\}}f+(M_nf)\circ T$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-birkhoff-sums`(1) we have $S_{k+1}f=f+(S_kf)\circ T$. So the maximum of the functions $S_{k+1}f$ with
$0\leq k\leq n$ is $f+(M_nf)\circ T$, and $M_{n+1}f$ is the maximum of this function and $S_0f=0$.

(2) At a point with $M_nf(x)=0$ the inequality says that $0\leq M_nf(T(x))$. Let $M_nf(x)>0$. Then $M_{n+1}f(x)\geq M_nf(x)>0$, and so
$M_nf(x)\leq M_{n+1}f(x)=f(x)+M_nf(T(x))$ by (1).
:::

:::{prf:theorem} Maximal ergodic theorem
:label: thm-maximal-ergodic-theorem

Let $(X,\mathcal{A},\mu)$ be a measure space, let $T\colon X\to X$ preserve $\mu$, and let $f\colon X\to\mathbb{R}$ be integrable. For
$n\in\mathbb{N}$ let $E_n=\{M_nf>0\}$, and let $E=\bigcup_nE_n$ be the set of the points $x$ with $S_kf(x)>0$ for some $k\geq1$. Then

$$
\int_{E_n}f\,d\mu\geq0\quad\text{for every }n\in\mathbb{N},\qquad\text{and}\qquad\int_Ef\,d\mu\geq0 .
$$
:::

:::{prf:proof}
The functions $M_nf$ are measurable, and $0\leq M_nf\leq\sum_{k=0}^{n-1}|f|\circ T^k$. So $M_nf$ is integrable, and
$\int(M_nf)\circ T\,d\mu=\int M_nf\,d\mu$ by {prf:ref}`prop-invariant-measures-and-integrals`(1). We integrate the inequality of
{prf:ref}`lem-maxima-of-birkhoff-sums`(2) and obtain

$$
\int M_nf\,d\mu\leq\int_{E_n}f\,d\mu+\int M_nf\,d\mu .
$$

This proves the first inequality. The sets $E_n$ increase with $n$. So $1_{E_n}f\to1_Ef$, and the second inequality follows by dominated
convergence ({prf:ref}`thm-dominated-convergence`).
:::

The measure may be infinite. If $f$ is replaced by $f-a$, then the sums become $S_nf-na$, and they are positive if and only if $A_nf>a$. For
an infinite measure the function $f-a$ is not integrable if $f$ is and $a\neq0$, but the argument still works for $a>0$.

:::{prf:theorem} Maximal inequality
:label: thm-maximal-inequality

Let $(X,\mathcal{A},\mu)$ be a measure space, let $T\colon X\to X$ preserve $\mu$, let $f\colon X\to\mathbb{R}$ be measurable, and let
$a\in\mathbb{R}$. For $N\geq1$ let $E_N$ be the set of the points $x$ with $A_nf(x)>a$ for some $n$ with $1\leq n\leq N$, and let
$E=\{f^*>a\}=\bigcup_NE_N$.

1. Let $f\in L^p(\mu)$ with $1\leq p<\infty$, and let $a>0$. Then $\mu(E)\leq a^{-p}\|f\|_p^p<\infty$, the function $f$ is integrable on
   $E$, and

   $$
   a\,\mu(E_N)\leq\int_{E_N}f\,d\mu\quad\text{for every }N\geq1,\qquad\text{and}\qquad a\,\mu(E)\leq\int_Ef\,d\mu .
   $$

1. If $\mu$ is finite and $f$ is integrable, then these two inequalities hold for every $a\in\mathbb{R}$.
:::

:::{prf:proof}
Let $h=f-a$. Then $S_nh=S_nf-na$ by {prf:ref}`prop-rules-for-birkhoff-sums`. So $S_nh(x)>0$ if and only if $A_nf(x)>a$, for every $n\geq1$,
and $E_N=\{M_Nh>0\}$.

(1) At the points with $f(x)>a$ we have $h(x)\leq f(x)\leq a^{1-p}f(x)^p$. So $h^+=\max(h,0)$ is integrable, and so is the function $M_Nh$,
because it is measurable and $0\leq M_Nh\leq\sum_{k=0}^{N-1}h^+\circ T^k$. A point $x$ of $E_N$ satisfies $f(T^k(x))>a$ for some $k<N$. The
set $\{f>a\}$ has finite measure by {prf:ref}`prop-markov-inequality`(1) for $|f|^p$, and its preimages under the maps $T^k$ have the same
measure. So $\mu(E_N)<\infty$. By Hölder's inequality ({prf:ref}`thm-hoelder-inequality-integrals`) $f$ is integrable on $E_N$, and so is
$h$. We integrate the inequality of {prf:ref}`lem-maxima-of-birkhoff-sums`(2) for $h$, subtract $\int(M_Nh)\circ T\,d\mu=\int M_Nh\,d\mu$,
and obtain $\int_{E_N}h\,d\mu\geq0$, that is,

$$
a\,\mu(E_N)\leq\int_{E_N}f\,d\mu\leq\|f\|_p\,\mu(E_N)^{1-1/p},
$$

where the last step is Hölder's inequality. Hence $\mu(E_N)\leq a^{-p}\|f\|_p^p$. The sets $E_N$ increase to $E$, and so
$\mu(E)\leq a^{-p}\|f\|_p^p$. So $f$ is integrable on $E$, and the last inequality follows by dominated convergence.

(2) The function $h$ is integrable, and the two inequalities are those of {prf:ref}`thm-maximal-ergodic-theorem` for $h$.
:::

For an infinite measure and an integrable function $f$ the two inequalities hold for $a\leq0$ as well, but they say nothing new. For $a=0$
they are those of {prf:ref}`thm-maximal-ergodic-theorem`. For $a<0$ the complement of $E_N$ is contained in $\{x\in X:f(x)\leq a\}$, which
has finite measure, so that $\mu(E_N)=\mu(E)=\infty$ and the left sides are $-\infty$.

:::{prf:corollary} Weak type inequality for Birkhoff averages
:label: cor-weak-type-inequality-for-birkhoff-averages

Let $(X,\mathcal{A},\mu)$ be a measure space, let $T\colon X\to X$ preserve $\mu$, let $V$ be a normed space, let $1\leq p<\infty$, and let
$f\in L^p(\mu;V)$. Let $\|f\|^*$ be the maximal function of $\|f\|$. Then

$$
\mu\big(\{\|f\|^*>a\}\big)\leq a^{-p}\,\|f\|_p^p\qquad\text{for every }a>0,
$$

and $\sup_{n\geq1}\|A_nf(x)\|\leq\|f\|^*(x)<\infty$ for almost every $x\in X$.
:::

:::{prf:proof}
The first statement is {prf:ref}`thm-maximal-inequality`(1) for the function $\|f\|$. The inequality
$\|A_nf(x)\|\leq A_n\|f\|(x)\leq\|f\|^*(x)$ is {prf:ref}`prop-convergence-of-birkhoff-averages`(1). The set $\{\|f\|^*=\infty\}$ is
contained in $\{\|f\|^*>a\}$ for every $a>0$, and so it is a null set.
:::

:::{prf:theorem} Dominated ergodic theorem
:label: thm-dominated-ergodic-theorem

Let $(X,\mathcal{A},\mu)$ be a measure space, let $T\colon X\to X$ preserve $\mu$, let $V$ be a normed space, let $1<p\leq\infty$, and let
$f\in L^p(\mu;V)$. Then

$$
\big\|\sup_{n\geq1}\|A_nf\|\,\big\|_p\leq\big\|\,\|f\|^*\big\|_p\leq\frac p{p-1}\,\|f\|_p,
$$

where $\frac p{p-1}=1$ for $p=\infty$.
:::

:::{prf:proof}
The first inequality is {prf:ref}`prop-convergence-of-birkhoff-averages`(1). Let $g=\|f\|$. If $p=\infty$, then
$\|A_ng\|_\infty\leq\|g\|_\infty$ for every $n$ by {prf:ref}`prop-integrals-of-birkhoff-averages`(2), and so $g^*\leq\|g\|_\infty$ almost
everywhere.

Let $p<\infty$, let $N\geq1$, and let $G=\max_{1\leq n\leq N}A_ng$. This function belongs to $L^p(\mu)$, because
$0\leq G\leq\sum_{n=1}^NA_ng$. By {prf:ref}`thm-maximal-inequality`(1) we have $t\,\mu(\{G>t\})\leq\int_{\{G>t\}}g\,d\mu$ for every $t>0$.
The layer cake formula ({prf:ref}`thm-layer-cake`(3)) gives

$$
\int G^p\,d\mu=\int_0^\infty pt^{p-1}\,\mu(\{G>t\})\,dt\leq\int_0^\infty pt^{p-2}\int_{\{G>t\}}g\,d\mu\,dt .
$$

The set $\{g\neq0\}$ is a countable union of sets of finite measure ({prf:ref}`prop-markov-inequality`(3)), and the inner integral does not
change if $\mu$ is replaced by its restriction to this set, which is $\sigma$-finite. So Tonelli's theorem ({prf:ref}`thm-tonelli`) allows
us to exchange the integrals, and the right side is equal to

$$
\int g\int_0^{G}pt^{p-2}\,dt\,d\mu=\frac p{p-1}\int g\,G^{p-1}\,d\mu\leq\frac p{p-1}\,\|g\|_p\,\|G\|_p^{p-1},
$$

where the last step is Hölder's inequality for the exponents $p$ and $\frac p{p-1}$. Since $\|G\|_p<\infty$, it follows that
$\|G\|_p\leq\frac p{p-1}\|g\|_p$. For $N\to\infty$ the functions $G$ increase to $g^*$, and the claim follows by monotone convergence.
:::

For $p=1$ there is no such inequality: the maximal function of an integrable function need not be integrable
({prf:ref}`ex-birkhoff-averages`(2)).

:::{prf:example} Binary digits, and a translation
:label: ex-birkhoff-averages

1. Let $T(x)=2x-\lfloor2x\rfloor$ for $x\in[0,1)$, and let $f$ be the function that is $1$ on $[\frac12,1)$ and $0$ on $[0,\frac12)$. Then
   $S_nf(x)$ is the number of the ones among the first $n$ binary digits of $x$, where the digits do not end in a sequence of ones only, and
   $A_nf(x)$ is their relative frequency. Let $x$ be the number whose $j$th digit is $1$ if $4^k\leq j<2\cdot4^k$ for some $k\in\mathbb{N}$,
   and $0$ otherwise. Then the averages $A_nf(x)$ do not converge.
1. Let $T(x)=x+1$ for $x\in\mathbb{R}$, let $f=1_{[0,1)}$, and let $\lambda$ be Lebesgue measure on $\mathbb{R}$. Then $T$ preserves
   $\lambda$ and $A_nf\to0$ uniformly, although $\int A_nf\,d\lambda=1$ for every $n\geq1$. The maximal function $f^*$ has the value
   $\frac1{k+1}$ on $[-k,-k+1)$ for $k\in\mathbb{N}$, and the value $0$ on $[1,\infty)$. So $f^*$ is not integrable. Moreover
   $a\,\lambda(\{f^*>a\})\to1=\|f\|_1$ as $a\to0$, and so the constant $1$ in the inequality $\lambda(\{f^*>a\})\leq\frac1a\|f\|_1$ of
   {prf:ref}`cor-weak-type-inequality-for-birkhoff-averages` cannot be replaced by a smaller one.
:::

:::{prf:proof}
(1) The $n$th binary digit of $x$ is $\lfloor2^nx\rfloor-2\lfloor2^{n-1}x\rfloor$. It is $1$ if and only if the fractional part of
$2^{n-1}x$, which is $T^{n-1}(x)$, is at least $\frac12$. So it is equal to $f(T^{n-1}(x))$. For the given $x$ and $n=2\cdot4^k-1$ the
number of the ones among the first $n$ digits is $1+4+\dots+4^k=\frac13(4^{k+1}-1)$, and $A_nf(x)\to\frac23$ along these $n$. There are no
further ones up to the digit with the number $n=4^{k+1}-1$, and $A_nf(x)=\frac13$ for these $n$.

(2) The translation preserves $\lambda$ by {prf:ref}`ex-measure-preserving-maps`(3). At most one of the points $x,x+1,x+2,\dots$ lies in
$[0,1)$. So $0\leq S_nf\leq1$, and the integral of $A_nf$ is $\int f\,d\lambda=1$ by {prf:ref}`prop-integrals-of-birkhoff-averages`(1). If
$x\in[-k,-k+1)$, then $x+k$ is the point in $[0,1)$. So $S_nf(x)=1$ if $n\geq k+1$, and $S_nf(x)=0$ otherwise, and the largest average is
$\frac1{k+1}$. If $x\geq1$, all the averages are $0$. The integral of $f^*$ is $\sum_{k\geq0}\frac1{k+1}=\infty$. For $0<a<1$ the measure of
$\{f^*>a\}$ is the number of the integers $k\geq0$ with $k+1<\frac1a$, which lies between $\frac1a-1$ and $\frac1a$.
:::

The first example does not contradict the pointwise ergodic theorem, because the points at which the averages do not converge form a null
set for Lebesgue measure.

% history

Birkhoff used such sums in two notes of 1931 on flows that preserve a volume on a closed analytic manifold. For a surface that the
trajectories cross he considers the time $t_n(P)$ that passes until the trajectory from the point $P$ crosses the surface for the $n$th
time. If $T$ is the map that takes a point of the surface to the next crossing, then $t_n(P)=t_1(T^{n-1}(P))+t_{n-1}(P)$, and so $t_n$ is
the Birkhoff sum of $t_1$ under $T$ ((2) and (3), p. 652 of {cite}`Birkhoff1931Recurrence`). His proof of the ergodic theorem rests on a
lemma: if $\lambda>0$ and the upper limit of $\frac1nt_n$ is at least $\lambda$ at every point of a measurable set $S$ that is invariant up
to a null set, then the integral of $t_1$ over $S$ is at least $\lambda$ times the measure of $S$ (pp. 656–657 of {cite}`Birkhoff1931`).
Hopf stated the lemma in 1932 for the averages $\frac1n(f+f\circ T+\dots+f\circ T^{n-1})$ of a bounded measurable function under a
one-to-one map $T$ that preserves a finite measure (p. 99 of {cite}`Hopf1932TimeAverage`). In 1933 Khintchine treated integrable functions
and flows, and derived from an identity for the averages that the set of the points at which the upper limit is greater than one number and
the lower limit is less than another is invariant (pp. 486–487 of {cite}`Khintchine1933`).

In 1939 Yosida and Kakutani replaced the upper limit in the lemma by the supremum, and called the result the maximal ergodic theorem. For a
one-to-one map that preserves a finite or infinite measure, an integrable function $f$, and every real number $a$ they proved the inequality
$a\,\mu(E)\leq\int_Ef\,d\mu$ for the set $E=\{f^*>a\}$ (Theorem 2, pp. 165–167 of {cite}`YosidaKakutani1939`). They report that the weaker
inequality $a\,\mu(E)\leq\int f\,d\mu$ for nonnegative functions on a space of finite measure had been obtained by Wiener (p. 166 of
{cite}`YosidaKakutani1939`). It is in his paper of the same year, for invertible maps (Theorem IV, pp. 2–3, and pp. 13–14 of
{cite}`Wiener1939`), with the remark that Birkhoff's work of 1931 already contains it in a less sharp form (p. 1, and p. 2 with note 1 of
{cite}`Wiener1939`). The dominated ergodic theorem for real functions on a space of finite measure was found independently by Wiener
(Theorem V, p. 3, and pp. 17–18 of {cite}`Wiener1939`) and by Fukamiya, as Yosida and Kakutani report (p. 166 of
{cite}`YosidaKakutani1939`). Fukamiya's note has the constant $\frac p{p-1}$, and it mentions Wiener's paper in a remark that was added in
proof (Theorem I and the last note, pp. 150–151 of {cite}`Fukamiya1940`). Yosida and Kakutani remark that Wiener's argument also shows for
infinite measures that $f^*\in L^p(\mu)$ if $f\in L^p(\mu)$ and $p>1$ (p. 168 of {cite}`YosidaKakutani1939`).

F. Riesz deduced the maximal ergodic theorem in 1944 from a lemma on finite sequences of real numbers, for maps that need not be one-to-one
and for Lebesgue measure or the measure of a distribution of positive masses, on a set of finite or infinite measure (pp. 224–226 of
{cite}`Riesz1944Ergodique`). Halmos's lectures follow his proof, for the set on which some sum is nonnegative in place of positive (pp.
18–19 of {cite}`Halmos1956`). Hopf extended the theorem to positive linear operators on $L^1(\mu)$ that do not increase the norm, in a paper
of 1954 {cite:p}`Hopf1954` that we have not seen. Garsia states it in this form, and gives the short proof with the maxima $M_nf$, in a note
of 1965 (pp. 381–382 of {cite}`Garsia1965`). This is the proof given here for the operator $f\mapsto f\circ T$.

The book of Eisner, Farkas, Haase, and Nagel has the inequality of {prf:ref}`thm-maximal-inequality`(1) for nonnegative functions in
$L^p(\mu)$, an arbitrary measure, and positive operators that do not increase the norms of $L^1(\mu)$ and $L^\infty(\mu)$ (Theorem 11.11 and
Corollary 11.12, pp. 216–217 of {cite}`EisnerFarkasHaaseNagel2015`). The dominated ergodic theorem is an exercise there, also for an
arbitrary measure (Chapter 11, Exercise 6, p. 223 of {cite}`EisnerFarkasHaaseNagel2015`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the sums and averages are `birkhoffSum` and
`birkhoffAverage`, in the directory `Mathlib/Dynamics/BirkhoffSum`. Its files are `Basic.lean` and `NormedSpace.lean` (by Yury Kudryashov),
`Average.lean` (by Yury Kudryashov, Lua Viana Reis, and Oliver Butterley), `Integrable.lean` and `Maximal.lean` (by Lua Viana Reis), and
`QuasiMeasurePreserving.lean` (by Oliver Butterley and Lua Viana Reis). The average for $n=0$ is defined there, with the value $0$, and the
maximal function is the supremum over all $n\geq0$, that is, $\max(0,f^*)$. The maximal ergodic theorem is stated for arbitrary measures,
and the maximal inequality for finite measures, integrable functions, and numbers $a\geq0$. The maximal inequality for infinite measures and
for $L^p$ with $p>1$, the dominated ergodic theorem, and the convergence of the averages at periodic points that are not fixed are not among
the formalised results. The directory `TauCeti/Dynamics/BirkhoffSum` has, among others, files with the same names, except for
`QuasiMeasurePreserving.lean`, and the files `Semiconj.lean`, `Cyclic.lean`, and `Limsup.lean` (by the Tau Ceti contributors; the author
named in `Basic.lean` and `Semiconj.lean` is Claude). They contain the rules for semiconjugate maps, iterates, and coboundaries, the
equation on finite cycles, and the invariance of the upper and lower limits. The contraction of the norms is in
`TauCeti/Probability/Ergodic/BirkhoffLp.lean` (by the Tau Ceti contributors). Empirical measures are in
`Mathlib/Dynamics/Ergodic/EmpiricalMeasure.lean` (by Jeremy Parker and Lua Viana Reis).
