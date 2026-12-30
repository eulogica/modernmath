(sec-change-of-variables)=
# Change of variables

A differentiable map $f$ of a region of $\mathbb{R}^n$ into $\mathbb{R}^n$ is close to a linear map near every point, and a linear map
multiplies volumes by the absolute value of its determinant. So the volume of the image of a set $S$ under an injective map $f$ is the
integral over $S$ of the absolute value of the determinant of the derivative of $f$. The rule for the substitution of variables in an
integral follows from this formula for volumes. On this page the maps are only assumed to be differentiable, their derivatives do not have
to be continuous, and the sets $S$ are arbitrary Borel sets.

This page contains, as its main results, the formula for the measure of the image of a differentiable injective map
({prf:ref}`thm-measure-of-differentiable-images`), the change of variables in integrals ({prf:ref}`thm-change-of-variables` and
{prf:ref}`cor-change-of-variables-for-diffeomorphisms`), and the theorem that the image of the set where the derivative is not
invertible is a null set ({prf:ref}`thm-images-of-critical-points`).

It also contains derivatives relative to an arbitrary set ({prf:ref}`def-derivative-relative-to-a-set` and
{prf:ref}`prop-relative-derivatives-almost-everywhere`); the comparison of a map with linear maps
({prf:ref}`lem-decomposition-by-linear-maps` and {prf:ref}`lem-measure-of-nearly-linear-images`, and
{prf:ref}`lem-derivative-at-density-points`); the substitution rule for monotone functions of one variable
({prf:ref}`thm-monotone-substitution`); and polar coordinates ({prf:ref}`ex-polar-coordinates`).

**Conventions.** On this page $E$ is a real normed space of finite dimension $n\geq1$, and $\mu$ is a Haar measure on $E$
({prf:ref}`def-haar-measure`). For $E=\mathbb{R}^n$ one can take Lebesgue measure. The outer measure of an arbitrary set
$S\subseteq E$ is $\mu^{*}(S)$, and null sets are the sets with $\mu^{*}(S)=0$. The closed ball with centre $x$ and radius $r$ is
$\overline{B}(x,r)$, and $\overline{B}=\overline{B}(0,1)$. Let $L(E)$ be the space of the linear maps $E\to E$ with the operator norm. All
these maps are continuous, and $L(E)$ is a normed space of finite dimension. The determinant $\det A$ of $A\in L(E)$ is that of
{prf:ref}`def-determinant-endomorphism`. It is a polynomial in the entries of the matrix of $A$, and so it is a continuous function
on $L(E)$. For $E=\mathbb{R}$ the elements of $L(E)$ are the maps $t\mapsto ct$ with $c\in\mathbb{R}$, and $\det A=c$.

(sec-cv-relative-derivatives)=
## Derivatives relative to a set

:::{prf:definition} Derivatives relative to a set
:label: def-derivative-relative-to-a-set

Let $E$ be a real normed space of finite dimension, let $S\subseteq E$, and let $f\colon S\to E$ be a map.

1. Let $x\in S$. A linear map $A\colon E\to E$ is a *derivative of $f$ at $x$ relative to $S$* if for every $\varepsilon>0$ there
   is $\delta>0$ such that

   $$
   \|f(y)-f(x)-A(y-x)\|\leq\varepsilon\|y-x\|\qquad\text{for all }y\in S\text{ with }\|y-x\|<\delta .
   $$

1. Let $A\colon E\to E$ be a linear map, let $T\subseteq S$, and let $r\geq0$. We say that $A$ *approximates $f$ on $T$ up to $r$*
   if

   $$
   \|f(x)-f(y)-A(x-y)\|\leq r\|x-y\|\qquad\text{for all }x,y\in T.
   $$
:::

If $x$ is an interior point of $S$, then there is at most one derivative at $x$ relative to $S$, and it is the Fréchet derivative $Df(x)$
of $f$ at $x$. In general it is not unique. For example, every linear map is a derivative at an isolated point of $S$. A derivative of $f$
at $x$ relative to $S$ is also a derivative relative to every subset of $S$ that contains $x$. If $f$ has a derivative at $x$ relative to
$S$, then $f$ is continuous at $x$ as a map on $S$.

:::{prf:lemma} Decomposition by linear maps
:label: lem-decomposition-by-linear-maps

Let $E$ be a real normed space of finite dimension, let $S\subseteq E$ be a nonempty set, and let $f\colon S\to E$ be a map with a
derivative $A(x)$ relative to $S$ at every point $x\in S$. For every linear map $B\colon E\to E$ let $r(B)>0$ be a number. Then there are
points $z_1,z_2,\dots$ in $S$ and disjoint Borel sets $T_1,T_2,\dots$ in $E$ with $S\subseteq\bigcup_kT_k$ such that $A(z_k)$ approximates
$f$ on $S\cap T_k$ up to $r(A(z_k))$, for every $k$.
:::

:::{prf:proof}
The open balls in $L(E)$ with centres $A(z)$ and radii $r(A(z))$, for $z\in S$, cover the set $\{A(x):x\in S\}$. By
{prf:ref}`thm-second-countable-lindelof` there are points $w_1,w_2,\dots$ in $S$ such that for every $x\in S$ there is $m$ with
$\|A(x)-A(w_m)\|<r(A(w_m))$. For $m,j\geq1$ let $M_{m,j}$ be the set of the points $x\in S$ with

$$
\|f(y)-f(x)-A(w_m)(y-x)\|\leq r(A(w_m))\,\|y-x\|\qquad\text{for all }y\in S\text{ with }\|y-x\|<\tfrac1j .
$$

Let $x\in S$, choose $m$ as above, and put $\varepsilon=r(A(w_m))-\|A(x)-A(w_m)\|$. The definition of the derivative $A(x)$ with this
number $\varepsilon$ shows that $x\in M_{m,j}$ for large $j$. So $S$ is the union of the sets $M_{m,j}$.

Let $D$ be a countable dense subset of $E$. For $d\in D$ let $C_{m,j,d}$ be the closure of $M_{m,j}\cap B(d,\frac1{2j})$ in $E$, where
$B(d,\frac1{2j})$ is the open ball. Any two points of $M_{m,j}\cap B(d,\frac1{2j})$ have a distance less than $\frac1j$, and so $A(w_m)$
approximates $f$ on this set up to $r(A(w_m))$. Since $f$ is continuous on $S$, the same inequality holds for all points of $S$ that are
limits of points of this set. So $A(w_m)$ approximates $f$ on $S\cap C_{m,j,d}$ up to $r(A(w_m))$. The closed sets $C_{m,j,d}$ form a
countable family that covers $S$. We number them as $C_1,C_2,\dots$, let $z_k$ be the point $w_m$ that belongs to $C_k$, and put
$T_k=C_k\setminus\bigcup_{i<k}C_i$.
:::

:::{prf:lemma} Measure of nearly linear images
:label: lem-measure-of-nearly-linear-images

Let $E$ be a real normed space of finite dimension $n\geq1$ with a Haar measure $\mu$, and let $A\colon E\to E$ be a linear map.

1. Let $c>|\det A|$. There is $\delta>0$ such that $\mu^{*}(f(T))\leq c\,\mu^{*}(T)$ for every set $T\subseteq E$ and every map
   $f\colon T\to E$ that $A$ approximates on $T$ up to $\delta$.
1. Let $0<c<|\det A|$. There is $\delta>0$ such that $f$ is injective and $\mu^{*}(f(T))\geq c\,\mu^{*}(T)$ for every set
   $T\subseteq E$ and every map $f\colon T\to E$ that $A$ approximates on $T$ up to $\delta$.
:::

:::{prf:proof}
(1) The sets $K_\delta=A(\overline{B})+\delta\overline{B}$ with $\delta>0$ are compact, they decrease as $\delta$ decreases, and their
intersection is $A(\overline{B})$. We have $\mu(A(\overline{B}))=|\det A|\,\mu(\overline{B})$ by
{prf:ref}`prop-haar-measures-on-vector-spaces`(2); if $\det A=0$, then $A(E)$ is a proper subspace, and it is a null set by
{prf:ref}`prop-haar-measures-on-vector-spaces`(4). So there is $\delta>0$ with $\mu(K_\delta)\leq c\,\mu(\overline{B})$. Let $f$
and $T$ be as in the claim for this $\delta$. For $x\in T$ and $r>0$ the image of $T\cap\overline{B}(x,r)$ is contained in
$f(x)+rK_\delta$, and

$$
\mu(f(x)+rK_\delta)=r^n\mu(K_\delta)\leq c\,r^n\mu(\overline{B})=c\,\mu(\overline{B}(x,r)).
$$

We may assume that $\mu^{*}(T)<\infty$. Let $\varepsilon>0$. By {prf:ref}`thm-besicovitch-covering-almost-everywhere`(2) there are
countably many balls $\overline{B}(x_i,r_i)$ with $x_i\in T$ that cover $T$ and satisfy
$\sum_i\mu(\overline{B}(x_i,r_i))\leq\mu^{*}(T)+\varepsilon$. It follows that
$\mu^{*}(f(T))\leq\sum_ic\,\mu(\overline{B}(x_i,r_i))\leq c\,(\mu^{*}(T)+\varepsilon)$.

(2) The map $A$ is invertible, and $|\det A^{-1}|<\frac1c$. Let $\delta'>0$ be the number that (1) gives for $A^{-1}$ and $\frac1c$. Let
$a=\|A^{-1}\|$, and choose $\delta>0$ with $a\delta<1$ and $\frac{a^2\delta}{1-a\delta}\leq\delta'$. Let $f$ and $T$ be as in the claim
for this $\delta$. For $x,y\in T$ we have

$$
\|x-y\|\leq a\|A(x-y)\|\leq a\|f(x)-f(y)\|+a\delta\|x-y\|,
$$

and so $\|x-y\|\leq\frac a{1-a\delta}\|f(x)-f(y)\|$. Hence $f$ is injective. Let $g\colon f(T)\to T$ be its inverse, and let $u=f(x)$ and
$v=f(y)$. Then

$$
\|g(u)-g(v)-A^{-1}(u-v)\|=\|A^{-1}\big(A(x-y)-(f(x)-f(y))\big)\|\leq a\delta\|x-y\|\leq\delta'\|u-v\|.
$$

So $A^{-1}$ approximates $g$ on $f(T)$ up to $\delta'$, and (1) gives $\mu^{*}(T)=\mu^{*}(g(f(T)))\leq\frac1c\mu^{*}(f(T))$.
:::

:::{prf:lemma} Derivatives at density points
:label: lem-derivative-at-density-points

Let $E$ be a real normed space of finite dimension $n\geq1$ with a Haar measure $\mu$. Let $S\subseteq E$, and let $f\colon S\to E$ be a
map with a derivative $A(x)$ relative to $S$ at every point $x\in S$. Let $T\subseteq S$, and let $A$ be a linear map that approximates
$f$ on $T$ up to $r$. Then $\|A(x)-A\|\leq r$ for almost every $x\in T$.
:::

:::{prf:proof}
By {prf:ref}`cor-differentiation-along-balls`(1), applied with $K=m$ for $m=1,2,\dots$, almost every $x\in T$ has the following
property. If $u\in E$ is a vector with $\|u\|=1$, if $m\geq1$, and if $\varrho_j>0$ are numbers with $\varrho_j\to0$, then $T$ meets the
ball $\overline{B}(x+\varrho_ju,\varrho_j/m)$ for all large $j$. Let $x$ be such a point, and let $u$, $m$, and $(\varrho_j)$ be as above.
For large $j$ there are $e_j\in E$ with $\|e_j\|\leq\frac1m$ and $y_j=x+\varrho_j(u+e_j)\in T$. Let $\varepsilon>0$. For large $j$ we have

$$
\begin{gathered}
\|(A(x)-A)(y_j-x)\|\leq\|f(y_j)-f(x)-A(y_j-x)\|+\|f(y_j)-f(x)-A(x)(y_j-x)\|\\
\leq(r+\varepsilon)\|y_j-x\| .
\end{gathered}
$$

We divide by $\varrho_j$ and obtain $\|(A(x)-A)(u+e_j)\|\leq(r+\varepsilon)(1+\frac1m)$. Hence

$$
\|(A(x)-A)u\|\leq(r+\varepsilon)\big(1+\tfrac1m\big)+\tfrac1m\|A(x)-A\| .
$$

This holds for all $\varepsilon>0$ and all $m\geq1$. So $\|(A(x)-A)u\|\leq r$ for every unit vector $u$.
:::

:::{prf:proposition} Uniqueness and measurability of relative derivatives
:label: prop-relative-derivatives-almost-everywhere

Let $E$ be a real normed space of finite dimension $n\geq1$ with a Haar measure $\mu$. Let $S\subseteq E$, and let $f\colon S\to E$ be a
map with a derivative $A(x)$ relative to $S$ at every point $x\in S$.

1. If $A'(x)$ is a derivative of $f$ at $x$ relative to $S$ for every $x\in S$, then $A'(x)=A(x)$ for almost every $x\in S$.
1. There is a Borel map $A_0$ from $E$ to the space of the linear maps $E\to E$ such that $A(x)=A_0(x)$ for almost every $x\in S$.
:::

:::{prf:proof}
We may assume that $S$ is not empty. For $m\geq1$ let $z_{m,k}$ and $T_{m,k}$, with $k\geq1$, be as in
{prf:ref}`lem-decomposition-by-linear-maps` for the constant function $r=\frac1m$. Let $A_m(x)=A(z_{m,k})$ for $x\in T_{m,k}$, and
$A_m(x)=0$ for $x\notin\bigcup_kT_{m,k}$. This is a Borel map on $E$. By {prf:ref}`lem-derivative-at-density-points` we have
$\|A(x)-A_m(x)\|\leq\frac1m$ and $\|A'(x)-A_m(x)\|\leq\frac1m$ for almost every $x\in S$. This proves (1). It also shows that
$A_m(x)\to A(x)$ for almost every $x\in S$. For (2) let $A_0(x)$ be the limit of the sequence $(A_m(x))$ if it converges, and $A_0(x)=0$
if it does not converge. This is a Borel map.
:::

By (2) the function $x\mapsto|\det A(x)|$ is equal almost everywhere on $S$ to a Borel function on $E$. So its integral over a Borel set
$S$ is defined, and by (1) it does not depend on the choice of the derivatives.

(sec-cv-images)=
## Measures of images

:::{prf:theorem} Images of null sets and of critical points
:label: thm-images-of-critical-points

Let $E$ be a real normed space of finite dimension $n\geq1$ with a Haar measure $\mu$. Let $S\subseteq E$ be an arbitrary set, and let
$f\colon S\to E$ be a map with a derivative $A(x)$ relative to $S$ at every point $x\in S$.

1. If $S$ is a null set, then $f(S)$ is a null set.
1. If $\det A(x)=0$ for every $x\in S$, then $f(S)$ is a null set.
:::

:::{prf:proof}
We may assume that $S$ is not empty. Let $\varepsilon>0$. For every $B\in L(E)$ let $r(B)$ be the number $\delta$ of
{prf:ref}`lem-measure-of-nearly-linear-images`(1) for $B$ and $c=|\det B|+\varepsilon$. Let $z_k$ and $T_k$ be as in
{prf:ref}`lem-decomposition-by-linear-maps`. Then

$$
\mu^{*}(f(S))\leq\sum_k\mu^{*}(f(S\cap T_k))\leq\sum_k\big(|\det A(z_k)|+\varepsilon\big)\,\mu^{*}(S\cap T_k).
$$ (eq-image-under-pieces)

(1) If $S$ is a null set, then the right side is $0$.

(2) Since $S$ is the union of its intersections with the balls $\overline{B}(0,j)$, we may assume that $S$ is bounded. The right side of
{eq}`eq-image-under-pieces` is equal to $\varepsilon\sum_k\mu^{*}(S\cap T_k)$. Let $H$ be a Borel set with $S\subseteq H$ and
$\mu(H)=\mu^{*}(S)<\infty$. The Borel sets $T_k$ are disjoint, and therefore $\sum_k\mu^{*}(S\cap T_k)\leq\sum_k\mu(H\cap T_k)\leq\mu(H)$.
So $\mu^{*}(f(S))\leq\varepsilon\mu(H)$ for every $\varepsilon>0$.
:::

A continuous map does not have the property in (1) in general. The map $x\mapsto\frac12(x+c(x))$ with the Cantor function $c$ of
{prf:ref}`ex-functions-of-bounded-variation`(2) is a homeomorphism of $[0,1]$, and it maps the Cantor set to a set of measure
$\frac12$.

:::{prf:theorem} Measure of the image of a differentiable map
:label: thm-measure-of-differentiable-images

Let $E$ be a real normed space of finite dimension $n\geq1$ with a Haar measure $\mu$. Let $S\subseteq E$ be a Borel set, and let
$f\colon S\to E$ be a map with a derivative $A(x)$ relative to $S$ at every point $x\in S$.

1. $\mu^{*}(f(S))\leq\int_S|\det A(x)|\,d\mu(x)$.
1. If $f$ is injective, then $f(S)$ is a Borel set, and

   $$
   \mu(f(S))=\int_S|\det A(x)|\,d\mu(x).
   $$
:::

:::{prf:proof}
The map $f$ is continuous on $S$. If it is injective, then it maps Borel subsets of $S$ to Borel sets, by {prf:ref}`thm-lusin-souslin`.

The set $S$ is the union of the disjoint bounded Borel sets $S_j=\{x\in S:j-1\leq\|x\|<j\}$ with $j\geq1$. If the claims hold for these
sets, then they hold for $S$: in (1) we use $\mu^{*}(f(S))\leq\sum_j\mu^{*}(f(S_j))$, and in (2) the Borel sets $f(S_j)$ are disjoint. So
we may assume that $\mu(S)<\infty$ and that $S$ is not empty.

Let $\varepsilon>0$. For every $B\in L(E)$ we choose a number $r(B)>0$ with the following properties. If $\|C-B\|\leq r(B)$, then
$\big||\det C|-|\det B|\big|\leq\varepsilon$. The claim of {prf:ref}`lem-measure-of-nearly-linear-images`(1) holds for $B$,
$c=|\det B|+\varepsilon$, and $\delta=r(B)$. If $|\det B|>\varepsilon$, then the claim of
{prf:ref}`lem-measure-of-nearly-linear-images`(2) holds for $B$, $c=|\det B|-\varepsilon$, and $\delta=r(B)$. Let $z_k$ and $T_k$ be as
in {prf:ref}`lem-decomposition-by-linear-maps`, and let $P_k=S\cap T_k$ and $q_k=|\det A(z_k)|$. By
{prf:ref}`lem-derivative-at-density-points` we have $\big||\det A(x)|-q_k\big|\leq\varepsilon$ for almost every $x\in P_k$. Hence

$$
\mu^{*}(f(S))\leq\sum_k\mu^{*}(f(P_k))\leq\sum_k(q_k+\varepsilon)\mu(P_k)\leq\int_S|\det A(x)|\,d\mu(x)+2\varepsilon\mu(S).
$$

Let $f$ be injective. The Borel sets $f(P_k)$ are disjoint, and $\mu(f(P_k))+\varepsilon\mu(P_k)\geq q_k\mu(P_k)$; this is clear if
$q_k\leq\varepsilon$. Therefore

$$
\begin{gathered}
\mu(f(S))+2\varepsilon\mu(S)=\sum_k\big(\mu(f(P_k))+2\varepsilon\mu(P_k)\big)\\
\geq\sum_k(q_k+\varepsilon)\mu(P_k)\geq\int_S|\det A(x)|\,d\mu(x).
\end{gathered}
$$

Since $\varepsilon>0$ is arbitrary, both claims follow.
:::

For maps of class $C^1$ on open subsets of $\mathbb{R}^n$, {prf:ref}`lem-measure-differentiable-image` contains a version of (1) for
integrals of nonnegative functions.

(sec-cv-integrals)=
## Change of variables in integrals

:::{prf:theorem} Change of variables formula
:label: thm-change-of-variables

Let $E$ be a real normed space of finite dimension $n\geq1$ with a Haar measure $\mu$. Let $S\subseteq E$ be a Borel set, and let
$f\colon S\to E$ be an injective map with a derivative $A(x)$ relative to $S$ at every point $x\in S$.

1. For every measurable function $g\colon f(S)\to[0,\infty]$ we have

   $$
   \int_{f(S)}g\,d\mu=\int_Sg(f(x))\,|\det A(x)|\,d\mu(x).
   $$

1. Let $F$ be a Banach space, and let $g\colon f(S)\to F$ be a function. Then $g$ is Bochner integrable on $f(S)$ if and only if the
   function $x\mapsto|\det A(x)|\,g(f(x))$ is Bochner integrable on $S$. In this case

   $$
   \int_{f(S)}g\,d\mu=\int_S|\det A(x)|\,g(f(x))\,d\mu(x).
   $$
:::

:::{prf:proof}
By {prf:ref}`prop-relative-derivatives-almost-everywhere`(2) there is a Borel function $J\colon S\to[0,\infty)$ with
$J(x)=|\det A(x)|$ for almost every $x\in S$. Let $\mu_S$ be the restriction of $\mu$ to the Borel subsets of $S$, and let $\nu=J\mu_S$ be
the measure on $S$ with the density $J$. By {prf:ref}`thm-lusin-souslin` the set $f(S)$ is Borel, and $f$ is a Borel isomorphism from
$S$ onto $f(S)$. For every Borel set $C\subseteq f(S)$ we apply {prf:ref}`thm-measure-of-differentiable-images`(2) to the restriction
of $f$ to $f^{-1}(C)$ and obtain

$$
\mu(C)=\int_{f^{-1}(C)}J\,d\mu=\nu(f^{-1}(C)).
$$

So the restriction of $\mu$ to $f(S)$ is the image $f_*\nu$ of $\nu$.

(1) By {prf:ref}`prop-integrals-for-derived-measures`(1) and {prf:ref}`thm-integration-with-density`(1) both sides are equal to
$\int_Sg\circ f\,d\nu$.

(2) Since $f$ is a Borel isomorphism, $g$ is almost everywhere strongly measurable for $f_*\nu$ if and only if $g\circ f$ is so for $\nu$.
This holds if and only if $J\cdot(g\circ f)$ is almost everywhere strongly measurable for $\mu_S$: the set $\{J=0\}$ is a null set for
$\nu$, on it the product is $0$, and on $\{J>0\}$ the measures $\nu$ and $\mu_S$ have the same null sets, and $g\circ f$ is the product of
$J\cdot(g\circ f)$ and $1/J$ ({prf:ref}`prop-strongly-measurable-operations`(2)). By (1) for the function $\|g\|$, or for a
measurable function that is equal to it almost everywhere, and by {prf:ref}`thm-bochner-integrability`, this proves the first claim.
The formula for the integrals holds for the functions $g=1_Cv$ with a Borel set $C\subseteq f(S)$ of finite measure and $v\in F$, by (1).
By linearity it holds for simple functions, and both sides are continuous in $g$ for the norm $\int_{f(S)}\|g\|\,d\mu$, by (1). Since the
simple integrable functions are dense for this norm, the formula holds for all Bochner integrable $g$.
:::

:::{prf:corollary} Change of variables for differentiable bijections
:label: cor-change-of-variables-for-diffeomorphisms

Let $E$ be a real normed space of finite dimension $n\geq1$ with a Haar measure $\mu$. Let $U$ and $V$ be open subsets of $E$, and let
$f\colon U\to V$ be a bijective map that is differentiable at every point of $U$. Then

$$
\begin{gathered}
\mu(f(B))=\int_B|\det Df(x)|\,d\mu(x)\qquad\text{and}\\
\int_Vg(y)\,d\mu(y)=\int_U|\det Df(x)|\,g(f(x))\,d\mu(x)
\end{gathered}
$$

for every Borel set $B\subseteq U$, for every measurable function $g\colon V\to[0,\infty]$, and for every function $g\colon V\to F$ with
values in a Banach space $F$ that is Bochner integrable on $V$. A function $g\colon V\to F$ is Bochner integrable on $V$ if and only if
$|\det Df|\cdot(g\circ f)$ is Bochner integrable on $U$. In particular this holds if $f$ is a homeomorphism of class $C^1$ whose inverse
is of class $C^1$.
:::

:::{prf:proof}
At the points of the open set $U$ the derivative $Df(x)$ is a derivative relative to $U$, and relative to every subset of $U$ that
contains $x$. So the claims are {prf:ref}`thm-measure-of-differentiable-images`(2) for $B$ and {prf:ref}`thm-change-of-variables`
for $S=U$.
:::

If $f$ is not injective, then the formulas do not hold in general. For $f(x)=x^2$ on $S=[-1,1]$ the image $[0,1]$ has the measure $1$, and
$\int_S|f'|\,d\lambda=2$. For monotone functions of one variable injectivity is not necessary.

:::{prf:theorem} Substitution with a monotone function
:label: thm-monotone-substitution

Let $\lambda$ be Lebesgue measure on $\mathbb{R}$, let $S\subseteq\mathbb{R}$ be a Borel set, and let $f\colon S\to\mathbb{R}$ be a
function that is nondecreasing on $S$ or nonincreasing on $S$. For every $x\in S$ let $f'(x)\in\mathbb{R}$ be a number such that
$t\mapsto f'(x)t$ is a derivative of $f$ at $x$ relative to $S$. Then $f(S)$ is a Borel set.

1. For every measurable function $g\colon f(S)\to[0,\infty]$ we have

   $$
   \int_{f(S)}g\,d\lambda=\int_Sg(f(x))\,|f'(x)|\,d\lambda(x).
   $$

1. Let $F$ be a Banach space. A function $g\colon f(S)\to F$ is Bochner integrable on $f(S)$ if and only if $x\mapsto|f'(x)|\,g(f(x))$
   is Bochner integrable on $S$, and in this case the formula in (1) holds for $g$.
:::

:::{prf:proof}
Let $D$ be the set of the numbers $y\in f(S)$ that have at least two preimages in $S$. For $y\in D$ let $I_y$ be the interval between the
infimum and the supremum of $f^{-1}(y)$. Since $f$ is monotone, the interiors of these intervals are disjoint, and they are not empty. So
$D$ is countable. The function $f$ is Borel, because it is continuous on $S$. Therefore $S_0=S\setminus f^{-1}(D)$ is a Borel set, $f$ is
injective on $S_0$, and $f(S)=f(S_0)\cup D$ is a Borel set by {prf:ref}`thm-lusin-souslin`.

We show that $f'(x)=0$ for almost every $x\in f^{-1}(D)$. For $y\in D$ the set $f^{-1}(y)$ has only countably many isolated points. If
$x\in f^{-1}(y)$ is not isolated, then there are points $x_j\neq x$ in $f^{-1}(y)$ with $x_j\to x$, and $f(x_j)-f(x)=0$ gives $f'(x)=0$.

So in both claims we can replace $S$ by $S_0$ on the right side, and $f(S)$ by $f(S_0)$ on the left side. Then the claims are those of
{prf:ref}`thm-change-of-variables` for the restriction of $f$ to $S_0$.
:::

:::{prf:example} Polar coordinates
:label: ex-polar-coordinates

Let $U=(0,\infty)\times(-\pi,\pi)$, and let $f\colon U\to\mathbb{R}^2$ be the map with

$$
f(r,\theta)=(r\cos\theta,r\sin\theta).
$$

It is injective, and its image is the open set $V=\mathbb{R}^2\setminus\{(x,0):x\leq0\}$. The half-line that is left out is contained in a
line, and so it is a null set by {prf:ref}`prop-null-sets-in-euclidean-space`(2). The partial derivatives of $f$ are the vectors
$(\cos\theta,\sin\theta)$ and $(-r\sin\theta,r\cos\theta)$. They are continuous, and $\det Df(r,\theta)=r\cos^2\theta+r\sin^2\theta=r$. By
{prf:ref}`cor-change-of-variables-for-diffeomorphisms` and {prf:ref}`thm-tonelli` and {prf:ref}`thm-bochner-fubini` we have

$$
\int_{\mathbb{R}^2}g(x,y)\,dx\,dy=\int_0^\infty\int_{-\pi}^{\pi}g(r\cos\theta,r\sin\theta)\,r\,d\theta\,dr
$$

for every measurable function $g\colon\mathbb{R}^2\to[0,\infty]$ and for every Bochner integrable function $g$ on $\mathbb{R}^2$ with
values in a Banach space.

For $g(x,y)=e^{-x^2-y^2}$ the right side is $2\pi\int_0^\infty re^{-r^2}\,dr=\pi$, and the left side is the square of
$\int_{\mathbb{R}}e^{-x^2}\,dx$, by {prf:ref}`thm-tonelli`. So

$$
\int_{\mathbb{R}}e^{-x^2}\,dx=\sqrt{\pi}.
$$
:::

% history

In 1841 Jacobi derived the general formula for the transformation of multiple integrals from his theory of functional determinants. He
introduces the new variables one after the other, and he shows that the product of the partial derivatives that arise in this way is the
determinant (Section 19, pp. 358–359 of {cite}`Jacobi1841`). He remarks that Euler and Lagrange had found the formula for two and three
variables at almost the same time, Euler a little earlier (p. 359 of {cite}`Jacobi1841`).

In 1910 Lebesgue proved the rule for his integral and for a homeomorphism that takes regions with an area to such regions, under the
assumption that the area of the image is an absolutely continuous function of the region. The factor in the formula is then the derivative
of this set function (no. 57, pp. 447–449 of {cite}`Lebesgue1910`). He leaves open how to recognise from the formulas of the transformation
that this assumption holds (no. 57, p. 449 of {cite}`Lebesgue1910`). {prf:ref}`thm-measure-of-differentiable-images` gives an answer for
differentiable maps.

The text follows Mathlib and Fremlin (Sections 262 and 263 of {cite}`Fremlin2003`). Cohn proves the formula for diffeomorphisms of class $C^1$
(Theorem 6.1.7 of {cite}`Cohn2013`). The formula in {prf:ref}`thm-measure-of-differentiable-images` has a generalisation to Lipschitz maps
$\mathbb{R}^n\to\mathbb{R}^m$ with $n\leq m$, the area formula ({prf:ref}`thm-area-formula`), in which Hausdorff measure replaces Lebesgue measure on the image, and in
which points of the image are counted with their number of preimages (Theorem 3.8 of {cite}`EvansGariepy2015`).

% formalisation-note

The formalisation links on this page point to Mathlib: to `Mathlib/MeasureTheory/Function/Jacobian.lean`,
`Mathlib/MeasureTheory/Function/JacobianOneDim.lean`, and `Mathlib/Analysis/SpecialFunctions/PolarCoord.lean` (by
Sébastien Gouëzel), and to `Mathlib/MeasureTheory/Integral/IntervalIntegral/IntegrationByParts.lean` (by Yury Kudryashov,
Patrick Massot, and Sébastien Gouëzel). Mathlib states the theorems for measurable sets and derivatives within a set, as on this page.
