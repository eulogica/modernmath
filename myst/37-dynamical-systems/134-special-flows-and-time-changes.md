(sec-special-flows-and-time-changes)=
# Special flows and time changes

A special flow, or flow built under a function, is a flow in which a point moves upwards with unit speed until it reaches the graph of a
given function, and then jumps to the bottom of the next column, whose place is given by a fixed transformation. For example, let the
transformation be the rotation of a circle by the angle $\alpha$, and let the function be constant with the value $1$. The space of the flow
is a cylinder of height $1$, a point that reaches the upper edge above $x$ goes on from the point $x+\alpha$ of the lower edge, and the
resulting flow is a flow along parallel lines on a torus. Conversely, if one marks a surface that every orbit of a flow crosses again and
again, then the flow is a special flow over the map that takes a crossing to the next one. The same orbits, run through with another speed,
belong to a time change of the flow. It has the same crossings in the same order, and only the function changes. So a flow up to time
changes is described by the map of the crossings, and this map is determined up to Kakutani equivalence.

This page contains, as its main results, the theorem that a special flow is ergodic if and only if its base is
({prf:ref}`thm-ergodicity-of-special-flows`); the determination of the eigenvalues and of the eigenfunctions of a special flow
({prf:ref}`thm-eigenvalues-of-special-flows`), with a criterion for weak mixing ({prf:ref}`cor-weakly-mixing-special-flows`); the
representation of a flow as a special flow by means of a section ({prf:ref}`thm-special-representation-by-a-section`); Ambrose's theorem,
which gives such a section for every ergodic flow on a probability space that is not trivial
({prf:ref}`thm-ambrose-representation-theorem`); the proposition that two automorphisms are cross-sections of one ergodic flow if and only
if they are Kakutani equivalent ({prf:ref}`prop-two-cross-sections-of-a-flow`); Kakutani's theorem that two ergodic flows are isomorphic up
to a time change if and only if their cross-sections are Kakutani equivalent ({prf:ref}`thm-cross-sections-and-time-changes`); and a
criterion for ergodic flows on standard Borel spaces to be isomorphic up to a time change, by a nonsingular bijection between conull sets
that takes, like its inverse, almost all pairs of points of one orbit to pairs of points of one orbit in the same order of time
({prf:ref}`thm-criterion-for-isomorphism-up-to-a-time-change`).

It also contains the definition of special flows ({prf:ref}`def-special-flow`), with a lemma on sums along orbits
({prf:ref}`lem-divergence-of-sums-of-a-positive-function`), their basic properties ({prf:ref}`prop-special-flows-are-measurable-flows`),
examples ({prf:ref}`ex-special-flows-over-simple-maps`), and their finite invariant measures
({prf:ref}`prop-invariant-measures-of-special-flows`); strict isomorphisms of flows ({prf:ref}`def-strict-isomorphism-of-flows` and
{prf:ref}`prop-strict-isomorphisms-of-flows`); special flows over isomorphic automorphisms
({prf:ref}`prop-suspensions-of-isomorphic-automorphisms`); the reversal of time in special flows ({prf:ref}`prop-reversal-of-special-flows`)
and in special flows under an even function ({prf:ref}`prop-reversal-of-special-flows-with-an-even-roof`); the product of a special flow
with another flow ({prf:ref}`prop-products-of-special-flows-with-flows`); special flows under a constant function
({prf:ref}`cor-special-flows-under-a-constant`); the definition of measurable sections ({prf:ref}`def-measurable-section-of-a-flow`); the
periodic points of an ergodic flow ({prf:ref}`lem-periodic-points-of-ergodic-flows`); the definition of cross-sections
({prf:ref}`def-cross-section-of-a-measurable-flow`); special flows over induced maps ({prf:ref}`prop-special-flows-over-induced-maps`); the
comparison of two sections of one flow ({prf:ref}`lem-two-sections-of-one-flow`), with the case of a product of two special flows
({prf:ref}`cor-cross-sections-of-a-product-of-special-flows`); the map that a time map of a special flow induces on a strip above the base
({prf:ref}`prop-return-of-a-time-map-to-a-strip`); the definition of time changes ({prf:ref}`def-time-change-of-a-flow`), their rules
({prf:ref}`prop-rules-for-time-changes`), and time changes by a density ({prf:ref}`prop-time-change-by-a-density`), with those of linear
flows ({prf:ref}`ex-time-changes-of-linear-flows`); and flows that are isomorphic up to a time change to the flow with the reversed time
({prf:ref}`cor-reversed-flows-and-cross-sections`).

**Conventions.** Here $\mathbb{N}=\{0,1,2,\dots\}$, $\lambda$ is Lebesgue measure on $\mathbb{R}$, and products of measurable spaces carry
the product $\sigma$-algebra. A *measurable automorphism* of a measurable space $Y$ is a bijective map $S\colon Y\to Y$ such that $S$ and
$S^{-1}$ are measurable. If $S$ preserves a measure, then so does $S^{-1}$. A measurable subset $A$ of a measure space $(X,\mu)$ carries the
restriction of $\mu$ to the measurable subsets of $A$, which is written $\mu_A$, and $A$ is conull if $\mu(X\setminus A)=0$. The induced map
$S_A$ of a map $S$ and the return time $\tau_A$ are those of {prf:ref}`def-return-time-and-induced-map`. Flows are measurable flows in the
sense of {prf:ref}`def-measurable-flow`. If $X$ carries a measure $\mu$ that is preserved by a measurable flow $\varphi$ on $X$, we also say
that $\varphi$ is a flow on $(X,\mu)$. A set $E\subseteq X$ is invariant under $\varphi$ if $\varphi_t(E)=E$ for every $t\in\mathbb{R}$, and
the orbit of $x\in X$ is $\{\varphi_t(x):t\in\mathbb{R}\}$. A measurable flow restricts to a measurable flow on every invariant measurable
set. The *reversed flow* of $\varphi$ is the measurable flow with the time maps $\varphi_{-t}$. In a countably separated space
({prf:ref}`def-countably-generated`) the set of the points at which two measurable maps agree is measurable
({prf:ref}`thm-measurable-diagonal`).

(sec-flow-under-a-function)=
## The flow under a function

:::{prf:definition} Special flow
:label: def-special-flow

Let $S$ be a measurable automorphism of a measurable space $Y$, and let $f\colon Y\to(0,\infty)$ be a measurable function. For $y\in Y$ and
$n\in\mathbb{Z}$ let

$$
f_n(y)=\sum_{k=0}^{n-1}f(S^k(y))\quad\text{if }n\geq0,\qquad f_n(y)=-\sum_{k=n}^{-1}f(S^k(y))\quad\text{if }n<0 .
$$

Let $Y_\infty$ be the set of all $y\in Y$ with $f_n(y)\to\infty$ as $n\to\infty$ and $f_n(y)\to-\infty$ as $n\to-\infty$. Let

$$
Y^f=\{(y,s)\in Y\times\mathbb{R}:0\leq s<f(y)\}.
$$

For $t\in\mathbb{R}$ and $(y,s)\in Y^f$ let

$$
S^f_t(y,s)=\big(S^n(y),\,s+t-f_n(y)\big)\quad\text{if }y\in Y_\infty,\qquad S^f_t(y,s)=(y,s)\quad\text{if }y\notin Y_\infty,
$$

where $n$ is the integer with $f_n(y)\leq s+t<f_{n+1}(y)$. The maps $S^f_t$ form the *special flow* $S^f$ over $S$ under $f$, which is also
called the *flow built under the function* $f$. The map $S$ is its *base*, and $f$ is its *roof function*. If $Y$ carries an s-finite
measure $\nu$, then $\nu^f$ is the restriction of $\nu\otimes\lambda$ to the measurable subsets of $Y^f$, and if $0<\int f\,d\nu<\infty$,
then

$$
\widehat\nu^f=\Big(\int f\,d\nu\Big)^{-1}\nu^f .
$$
:::

For $n\in\mathbb{N}$ the function $f_n$ is the Birkhoff sum of $f$ under $S$ (compare {prf:ref}`def-birkhoff-sum`). We have $f_0=0$,
$f_1=f$, and $f_{n+1}(y)-f_n(y)=f(S^n(y))$ for every $n\in\mathbb{Z}$, and therefore

$$
f_{m+n}(y)=f_m(y)+f_n(S^m(y))\qquad(m,n\in\mathbb{Z}),
$$ (eq-cocycle-of-a-roof)

because for fixed $m$ both sides have the value $f_m(y)$ at $n=0$ and the same increments $f(S^{m+n}(y))$. For $y\in Y_\infty$ the numbers
$f_n(y)$ increase strictly with $n$ and have the limits $\infty$ and $-\infty$, so that every real number lies in exactly one of the
intervals $[f_n(y),f_{n+1}(y))$. This shows that the integer $n$ in the definition exists and is unique. In the notation $S^f$ the exponent
is a function; iterates of $S$ are written $S^n$, $S^k$, and so on, with integers. A flow is written with its time maps, so that
$S^f_t(y,0)=(y,t)$ for $0\leq t<f(y)$. The points above $Y\setminus Y_\infty$ are at rest by convention; the following lemma shows that they
form a null set in the cases of interest.

:::{prf:lemma} Sums of a positive function along orbits
:label: lem-divergence-of-sums-of-a-positive-function

Let $T\colon X\to X$ be conservative for a measure $\mu$ on $X$, and let $g\colon X\to(0,\infty)$ be measurable. Then
$\sum_{k\geq0}g(T^k(x))=\infty$ for almost every $x\in X$. In particular, if in {prf:ref}`def-special-flow` the map $S$ preserves a finite
measure $\nu$, then $\nu(Y\setminus Y_\infty)=0$.
:::

:::{prf:proof}
Let $A_m=\{x\in X:g(x)\geq1/m\}$ for $m\geq1$. By {prf:ref}`thm-poincare-recurrence`(1), for almost every $x\in A_m$ we have $T^k(x)\in A_m$
for infinitely many $k$, and then the sum is infinite. The sets $A_m$ cover $X$, and so the first statement follows. If $S$ preserves the
finite measure $\nu$, then $S$ is conservative by {prf:ref}`thm-finite-invariant-measures-are-conservative`(2), and $S^{-1}$ is conservative
by {prf:ref}`prop-operations-on-conservative-maps`(5). The first statement for $T=S$ and for $T=S^{-1}$, with $g=f$, says that
$f_n(y)\to\infty$ as $n\to\infty$ and $f_n(y)\to-\infty$ as $n\to-\infty$ for almost every $y\in Y$.
:::

The special flow is the flow of the vertical translations on the quotient of $Y_\infty\times\mathbb{R}$ by one map, which glues the top of
the column above $y$ to the bottom of the column above $S(y)$. This description makes the proofs short. In the situation of
{prf:ref}`def-special-flow` let

$$
\Theta(y,s)=(S(y),\,s-f(y)),\qquad\text{so that}\qquad\Theta^n(y,s)=(S^n(y),\,s-f_n(y))\quad(n\in\mathbb{Z})
$$ (eq-gluing-map)

by {eq}`eq-cocycle-of-a-roof`.

:::{prf:proposition} Basic properties of special flows
:label: prop-special-flows-are-measurable-flows

In the situation of {prf:ref}`def-special-flow`, the following hold.

1. The special flow $S^f$ is a measurable flow on $Y^f$. The set $Y_\infty$ is measurable, $S(Y_\infty)=Y_\infty$, and the set
   $Y^f_\infty=\{(y,s)\in Y^f:y\in Y_\infty\}$ is measurable and invariant under $S^f$. For $y\in Y_\infty$ and $n\in\mathbb{Z}$ we have
   $S^f_{f_n(y)}(y,0)=(S^n(y),0)$.
1. The map $p\colon Y_\infty\times\mathbb{R}\to Y^f_\infty$, $p(y,s)=S^f_s(y,0)$, is measurable, it is the identity on $Y^f_\infty$, and
   $p(y,s+t)=S^f_t(p(y,s))$ for all $t\in\mathbb{R}$. We have $p(y,s)=p(y',s')$ if and only if $(y',s')=\Theta^n(y,s)$ for some
   $n\in\mathbb{Z}$.
1. Let $\nu$ be an s-finite measure on $Y$ that is preserved by $S$. Then $S^f$ preserves $\nu^f$, and $\nu^f(Y^f)=\int f\,d\nu$. We have
   $\nu^f(Y^f\setminus Y^f_\infty)=0$ if and only if $\nu(Y\setminus Y_\infty)=0$.
1. Let $\nu$ be as in (3), and let $D\subseteq Y_\infty\times\mathbb{R}$ be a measurable set on which $p$ is injective. Then $p(D)$ is
   measurable, the inverse of the bijection $D\to p(D)$ is measurable, and $\nu^f(p(E))=(\nu\otimes\lambda)(E)$ for every measurable set
   $E\subseteq D$. A measurable set $N\subseteq Y^f_\infty$ is a null set of $\nu^f$ if and only if $p^{-1}(N)$ is a null set of
   $\nu\otimes\lambda$.
:::

:::{prf:proof}
*(1) and (2).* The functions $f_n$ are measurable, and so $Y_\infty$ is measurable. By {eq}`eq-cocycle-of-a-roof` we have
$f_n(S(y))=f_{n+1}(y)-f(y)$, and hence $S(Y_\infty)=Y_\infty$. Let $Z=Y_\infty\times\mathbb{R}$. The map $\Theta$ is a measurable
automorphism of $Z$, and it commutes with the maps $\tau_t(y,s)=(y,s+t)$. For $z=(y,s)\in Z$ let $n(z)$ be the integer $n$ with $f_n(y)\leq
s<f_{n+1}(y)$. Since $f_{n+1}(y)-f_n(y)=f(S^n(y))$, an integer $n$ satisfies $\Theta^n(z)\in Y^f$ if and only if $n=n(z)$. So every orbit
$\{\Theta^n(z):n\in\mathbb{Z}\}$ meets $Y^f$ in exactly one point, which we denote by $q(z)=\Theta^{n(z)}(z)$. The map $q\colon Z\to
Y^f_\infty$ is the identity on $Y^f_\infty$, and $q(z)=q(z')$ if and only if $z'=\Theta^n(z)$ for some $n\in\mathbb{Z}$. It is measurable,
because it agrees with $\Theta^n$ on the measurable set $\{z\in Z:n(z)=n\}$, for each of the countably many integers $n$
({prf:ref}`prop-measurable-in-pieces`(1)). By definition,

$$
S^f_t(z)=q(\tau_t(z))\qquad(z\in Y^f_\infty,\ t\in\mathbb{R}).
$$

In particular $q(y,s)=S^f_s(y,0)$, so that $q=p$. For $z\in Z$ and $n=n(z)$ we obtain
$S^f_t(p(z))=p(\tau_t(\Theta^n(z)))=p(\Theta^n(\tau_t(z)))=p(\tau_t(z))$, which is the equation in (2). It gives
$S^f_s(S^f_t(z))=S^f_s(p(\tau_t(z)))=p(\tau_{s+t}(z))=S^f_{s+t}(z)$ for $z\in Y^f_\infty$, and $S^f_0(z)=p(z)=z$. On the set $Y^f\setminus
Y^f_\infty$ all the maps $S^f_t$ are the identity. So $S^f$ is an action of $\mathbb{R}$, and $Y^f_\infty$ is invariant. The map
$(t,(y,s))\mapsto p(y,s+t)$ is measurable, and so the action is a measurable flow. Finally $S^f_{f_n(y)}(y,0)=p(y,f_n(y))$, and
$\Theta^n(y,f_n(y))=(S^n(y),0)$ belongs to $Y^f$.

*(3).* By {prf:ref}`prop-skew-products`, and because $\lambda$ is invariant under translations, the maps $\Theta$ and $\tau_t$ preserve
$\nu\otimes\lambda$. Let $m$ be the restriction of $\nu\otimes\lambda$ to $Z$. Let $E\subseteq Y^f_\infty$ be measurable. For $z\in
Y^f_\infty$ we have $S^f_t(z)\in E$ if and only if $\Theta^k(\tau_t(z))\in E$ for some $k\in\mathbb{Z}$, and $k$ is then unique. The maps
$\Theta^k\circ\tau_t$ are measurable automorphisms of $Z$ that preserve $m$. Hence

$$
\begin{aligned}
\nu^f\big((S^f_t)^{-1}(E)\big)&=\sum_{k\in\mathbb{Z}}m\big(\{z\in Y^f_\infty:\Theta^k(\tau_t(z))\in E\}\big)\\
&=\sum_{k\in\mathbb{Z}}m\big(E\cap\tau_t(\Theta^k(Y^f_\infty))\big)=m(E)=\nu^f(E),
\end{aligned}
$$

because the sets $\Theta^k(Y^f_\infty)$ with $k\in\mathbb{Z}$ form a partition of $Z$, and so do their images under $\tau_t$. On the
invariant set $Y^f\setminus Y^f_\infty$ the flow is trivial. So $S^f$ preserves $\nu^f$. By {prf:ref}`thm-tonelli` we have
$\nu^f(Y^f)=\int\lambda([0,f(y)))\,d\nu(y)=\int f\,d\nu$, and in the same way $\nu^f(Y^f\setminus Y^f_\infty)=\int_{Y\setminus
Y_\infty}f\,d\nu$, which is $0$ if and only if $\nu(Y\setminus Y_\infty)=0$, as $f>0$.

*(4).* Let $D_k=\{z\in D:n(z)=k\}$. The set $p(D)$ is the union of the sets $\Theta^k(D_k)$, which are measurable, and which are pairwise
disjoint because $p$ is injective on $D$. The inverse of $D\to p(D)$ is equal to $\Theta^{-k}$ on $\Theta^k(D_k)$, and so it is measurable.
For $E\subseteq D$ we obtain $\nu^f(p(E))=\sum_k(\nu\otimes\lambda)(\Theta^k(E\cap D_k))=(\nu\otimes\lambda)(E)$. For the last statement
note that $N\subseteq p^{-1}(N)$ and that $p^{-1}(N)$ is the union of the sets $\Theta^k(N)$ with $k\in\mathbb{Z}$, which all have the
measure $(\nu\otimes\lambda)(N)=\nu^f(N)$.
:::

:::{prf:example} Special flows over simple maps
:label: ex-special-flows-over-simple-maps

1. Let $Y$ have one point, and let $f$ have the value $c$. Then $Y^f=[0,c)$, and $S^f_t(s)$ is the number in $[0,c)$ that is congruent to
   $s+t$ modulo $c$. This is the rotation of a circle of length $c$ with unit speed.
1. Let $f$ be constant with the value $c$. Then $S^f_t(y,s)=(S^n(y),s+t-nc)$ with $n=\lfloor(s+t)/c\rfloor$. The time map for the time $c$
   is $S^f_c(y,s)=(S(y),s)$. For $c=1$ the special flow is also called the *suspension* of $S$. If $S$ is a diffeomorphism of a manifold, it
   is the suspension flow on the mapping torus (compare {prf:ref}`prop-suspension-of-a-diffeomorphism`).
1. Let $d\geq1$, let $\pi\colon\mathbb{R}^d\to\mathbb{T}^d$ be the projection, let $\alpha\in\mathbb{R}^d$, let $S(x)=x+\pi(\alpha)$ on
   $Y=\mathbb{T}^d$, and let $f=1$. The map $\Phi(x,s)=(x+\pi(s\alpha),\,s+\mathbb{Z})$ is a bijection from $Y^f=\mathbb{T}^d\times[0,1)$
   onto $\mathbb{T}^{d+1}$ that is measurable with a measurable inverse. For $n=\lfloor s+t\rfloor$ we have

   $$
     \Phi(S^f_t(x,s))=\big(x+\pi(n\alpha)+\pi((s+t-n)\alpha),\,s+t+\mathbb{Z}\big)=\Phi(x,s)+\big(\pi(t\alpha),\,t+\mathbb{Z}\big).
   $$

   So $\Phi$ takes the special flow to the linear flow on $\mathbb{T}^{d+1}$ with the velocity $(\alpha,1)$. It takes the product of the
   Haar measure of $\mathbb{T}^d$ and of Lebesgue measure on $[0,1)$ to the Haar measure of $\mathbb{T}^{d+1}$, by
   {prf:ref}`prop-skew-products`, because translations preserve the Haar measure of $\mathbb{T}^d$.
:::

(sec-ergodicity-of-special-flows)=
## Ergodicity and invariant measures

:::{prf:theorem} Ergodicity of special flows
:label: thm-ergodicity-of-special-flows

In the situation of {prf:ref}`def-special-flow`, let $S$ preserve an s-finite measure $\nu$ on $Y$ with $\nu(Y\setminus Y_\infty)=0$. By
{prf:ref}`lem-divergence-of-sums-of-a-positive-function` this condition holds if $\nu$ is finite.

1. The invariant measurable sets of the restriction of $S^f$ to $Y^f_\infty$ are the sets $B^f=\{(y,s)\in Y^f:y\in B\}$ with a measurable
   set $B\subseteq Y_\infty$ such that $S(B)=B$. The set $B$ is determined by $B^f$, and $\nu^f(B^f)=0$ if and only if $\nu(B)=0$.
1. The flow $S^f$ is ergodic for $\nu^f$ if and only if $S$ is ergodic for $\nu$. If $0<\int f\,d\nu<\infty$, then the same holds with
   $\widehat\nu^f$ in the place of $\nu^f$.
:::

:::{prf:proof}
*(1).* If $S(B)=B$, then $B^f$ is invariant, because the first coordinate of $S^f_t(y,s)$ is $S^n(y)$ for some $n\in\mathbb{Z}$. Let
conversely $E\subseteq Y^f_\infty$ be measurable and invariant. The set $B=\{y\in Y_\infty:(y,0)\in E\}$ is measurable. Since
$S^f_{f(y)}(y,0)=(S(y),0)$, we have $y\in B$ if and only if $S(y)\in B$, and hence $S(B)=B$. Since $(y,s)=S^f_s(y,0)$ for $(y,s)\in
Y^f_\infty$, the point $(y,s)$ belongs to $E$ if and only if $y\in B$. So $E=B^f$. Finally $\nu^f(B^f)=\int_Bf\,d\nu$, and $f>0$.

*(2).* The measure $\nu\otimes\lambda$ is s-finite by {prf:ref}`thm-product-measure`(3), and so is its restriction $\nu^f$ by
{prf:ref}`prop-s-finite-measures`(2). The additive group $\mathbb{R}$ with $\lambda$ satisfies condition (b) of
{prf:ref}`cor-ergodicity-and-invariant-sets-for-actions`. By this corollary $S^f$ is ergodic for $\nu^f$ if and only if every invariant
measurable set is a null set or conull. As $Y^f\setminus Y^f_\infty$ is an invariant null set, only the sets in (1) matter. So $S^f$ is
ergodic if and only if $\nu(B)=0$ or $\nu(Y_\infty\setminus B)=0$ for every measurable set $B\subseteq Y_\infty$ with $S(B)=B$. By
{prf:ref}`thm-ergodicity-and-invariant-sets`(1) this means that $S$ is ergodic for $\nu$. The measures $\nu^f$ and $\widehat\nu^f$ have the
same null sets.
:::

:::{prf:proposition} Finite invariant measures of special flows
:label: prop-invariant-measures-of-special-flows

In the situation of {prf:ref}`def-special-flow`, let $\varrho$ be a finite measure on $Y^f$ that is preserved by $S^f$ and satisfies
$\varrho(Y^f\setminus Y^f_\infty)=0$.

1. There is exactly one s-finite measure $\nu$ on $Y$ with $\nu(Y\setminus Y_\infty)=0$ and $\varrho=\nu^f$. It is $\sigma$-finite, it is
   preserved by $S$, and $\int f\,d\nu=\varrho(Y^f)$. The flow $S^f$ is ergodic for $\varrho$ if and only if $S$ is ergodic for $\nu$.
1. If $f\geq c$ for a constant $c>0$, then $\nu(Y)\leq\varrho(Y^f)/c$. In this case $\nu\mapsto\widehat\nu^f$ is a bijection from the set of
   the probability measures $\nu$ on $Y$ that are preserved by $S$ and satisfy $\int f\,d\nu<\infty$ onto the set of the probability
   measures on $Y^f$ that are preserved by $S^f$.
:::

:::{prf:proof}
*Lifting the measure.* We use the maps $\Theta$, $p$, and $\tau_t(y,s)=(y,s+t)$ of {prf:ref}`prop-special-flows-are-measurable-flows` and
its proof, on $Z=Y_\infty\times\mathbb{R}$. If $k\neq0$, then $f_k(y)\neq0$, and so $\Theta^k$ has no fixed point. For a measurable set
$D\subseteq Z$ and $x\in Y^f_\infty$ let $N_D(x)$ be the number of the points of $D\cap p^{-1}(x)$. The points of $p^{-1}(x)$ are the points
$\Theta^{-k}(x)$ with $k\in\mathbb{Z}$, which are pairwise distinct, and so $N_D(x)=\sum_{k\in\mathbb{Z}}1_{\Theta^k(D)}(x)$ is a measurable
function of $x$. The function $\tilde\varrho(D)=\int N_D\,d\varrho$ is a measure on $Z$. If $p$ is injective on $D$, then $N_D\leq1$, and
hence $\tilde\varrho(D)\leq\varrho(Y^f)$; if $D\subseteq Y^f_\infty$, then $N_D=1_D$, and hence $\tilde\varrho(D)=\varrho(D)$. We have
$N_{\Theta(D)}=N_D$, so that $\Theta$ preserves $\tilde\varrho$. The translation $\tau_t$ maps $p^{-1}(S^f_{-t}(x))$ bijectively onto
$p^{-1}(x)$, because $p\circ\tau_t=S^f_t\circ p$. So $N_{\tau_t(D)}(x)=N_D(S^f_{-t}(x))$, and since $S^f$ preserves $\varrho$, we obtain
$\tilde\varrho(\tau_t(D))=\tilde\varrho(D)$.

*It is a product.* For measurable sets $B\subseteq Y_\infty$ let $\nu(B)=\tilde\varrho(B\times(0,1])$, and let $\nu(Y\setminus Y_\infty)=0$.
This defines a measure $\nu$ on $Y$. Let $n\geq1$, and let $f\geq1/n$ on $B$. Then $B\times[0,1/n)\subseteq Y^f_\infty$, and therefore
$\tilde\varrho(B\times[0,1/n))\leq\varrho(Y^f)$. The measure $I\mapsto\tilde\varrho(B\times I)$ on the Borel sets of $\mathbb{R}$ is
invariant under translations, and it is finite on bounded intervals. By {prf:ref}`thm-lebesgue-measure`(3) it is equal to $\nu(B)\lambda$,
with $\nu(B)<\infty$. The sets $\{y\in Y_\infty:f(y)\geq1/n\}$ cover $Y_\infty$. So $\nu$ is $\sigma$-finite, and $\tilde\varrho(B\times
I)=\nu(B)\lambda(I)$ for all measurable sets $B\subseteq Y_\infty$ and all Borel sets $I$. By {prf:ref}`thm-product-measure`(2) the measure
$\tilde\varrho$ is the restriction of $\nu\otimes\lambda$ to $Z$. For measurable sets $D\subseteq Y^f_\infty$ this gives
$\varrho(D)=\tilde\varrho(D)=\nu^f(D)$. So $\varrho=\nu^f$, and $\int f\,d\nu=\varrho(Y^f)$.

*Invariance and uniqueness.* By {prf:ref}`prop-skew-products` the map $\Theta$ takes $\nu\otimes\lambda$ to $S_{*}\nu\otimes\lambda$. As
$\Theta$ preserves $\tilde\varrho$, the values at $B\times(0,1]$ show that $S_{*}\nu=\nu$. Let $\kappa$ be an s-finite measure with
$\kappa(Y\setminus Y_\infty)=0$ and $\kappa^f=\varrho$. If $f\geq1/n$ on $B\subseteq Y_\infty$, then
$\frac1n\kappa(B)=\varrho(B\times[0,1/n))=\frac1n\nu(B)$. Hence $\kappa=\nu$. The statement on ergodicity is
{prf:ref}`thm-ergodicity-of-special-flows`(2).

*(2).* If $f\geq c>0$, then $Y_\infty=Y$, and $c\,\nu(Y)=\varrho(Y\times[0,c))\leq\varrho(Y^f)$. Let $\varrho$ be a probability measure that
is preserved by $S^f$, and let $\varrho=\nu^f$ as in (1). Then $0<\nu(Y)<\infty$, and $\varrho=\widehat\nu_1^f$ for the probability measure
$\nu_1=\nu(Y)^{-1}\nu$. If $\widehat\nu_1^f=\widehat\nu_2^f$ for two probability measures, then the uniqueness in (1) shows that they are
proportional, and so they are equal. By {prf:ref}`prop-special-flows-are-measurable-flows`(3) the measures $\widehat\nu^f$ are invariant.
:::

(sec-isomorphic-special-flows)=
## Isomorphic special flows

An isomorphism modulo null sets of two flows is a map that commutes with every time map outside a null set, and this null set may depend on
the time ({prf:ref}`def-isomorphism-of-actions`). In the study of orbits it is better to have one invariant conull set on which all
equations hold.

:::{prf:definition} Strict isomorphism of flows
:label: def-strict-isomorphism-of-flows

Let $\varphi$ and $\psi$ be measurable flows on the measure spaces $(X,\mu)$ and $(X',\mu')$ that preserve the measures. A *strict
isomorphism* from $\varphi$ to $\psi$ is a bijection $\theta\colon X_0\to X'_0$ with the following properties:

1. $X_0\subseteq X$ and $X'_0\subseteq X'$ are conull measurable sets, $X_0$ is invariant under $\varphi$, and $X'_0$ is invariant under
   $\psi$;
1. $\theta$ and $\theta^{-1}$ are measurable, and $\mu'(\theta(A))=\mu(A)$ for every measurable set $A\subseteq X_0$;
1. $\theta(\varphi_t(x))=\psi_t(\theta(x))$ for all $x\in X_0$ and $t\in\mathbb{R}$.

If there is one, the flows are *strictly isomorphic*.
:::

The inverse of a strict isomorphism is a strict isomorphism. If $\theta\colon X_0\to X'_0$ is a strict isomorphism from $\varphi$ to $\psi$
and $\eta\colon X'_1\to X''_1$ is one from $\psi$ to a third flow, then the restriction of $\eta\circ\theta$ to $\theta^{-1}(X'_0\cap X'_1)$
is a strict isomorphism. So strict isomorphism is an equivalence relation.

:::{prf:proposition} Isomorphisms and strict isomorphisms
:label: prop-strict-isomorphisms-of-flows

Let $\varphi$ and $\psi$ be measurable flows on the measure spaces $(X,\mu)$ and $(X',\mu')$ that preserve the measures, and let $\mu(X)>0$.

1. If the flows are strictly isomorphic, then they are isomorphic modulo null sets, and one of them is ergodic if and only if the other one
   is.
1. Let $X$ and $X'$ be countably separated, and let $\mu$ and $\mu'$ be s-finite. Let $\theta\colon X\to X'$ and $\eta\colon X'\to X$ form
   an isomorphism modulo null sets between the two flows. Then there is a strict isomorphism from $\varphi$ to $\psi$ that is equal to
   $\theta$ almost everywhere and whose inverse is equal to $\eta$ almost everywhere.
:::

:::{prf:proof}
*(1).* Let $\theta\colon X_0\to X'_0$ be a strict isomorphism. The sets $X_0$ and $X'_0$ are not empty, because $\mu(X)>0$. The map that is
equal to $\theta$ on $X_0$ and constant on $X\setminus X_0$, with a value in $X'_0$, and the map that is obtained in the same way from
$\theta^{-1}$ form an isomorphism modulo null sets. The statement on ergodicity is contained in
{prf:ref}`prop-isomorphism-of-actions-is-an-equivalence-relation`.

*(2).* For $x\in X$ and $t\in\mathbb{R}$ let $c_x(t)=\psi_{-t}(\theta(\varphi_t(x)))$, which is a measurable function of $(x,t)$. We have

$$
c_{\varphi_s(x)}(t)=\psi_s(c_x(s+t))\qquad(s,t\in\mathbb{R}).
$$ (eq-values-along-an-orbit)

Let $X_1$ be the set of the $x\in X$ for which there is a point $h(x)\in X'$ with $c_x(t)=h(x)$ for almost every $t\in\mathbb{R}$. The point
$h(x)$ is unique. A point $x$ belongs to $X_1$ if and only if the set of the pairs $(s,t)$ with $c_x(s)\neq c_x(t)$ is a null set in
$\mathbb{R}^2$. This set is the section at $x$ of a measurable subset of $X\times\mathbb{R}^2$ by {prf:ref}`thm-measurable-diagonal`, and so
$X_1$ is measurable by {prf:ref}`lem-measures-of-sections`. For a measurable set $B\subseteq X'$ the set of the $x\in X_1$ with $h(x)\in B$
is the set of the $x\in X_1$ for which $\{t:c_x(t)\notin B\}$ is a null set. So $h\colon X_1\to X'$ is measurable. By
{eq}`eq-values-along-an-orbit`, $X_1$ is invariant under $\varphi$, and $h(\varphi_s(x))=\psi_s(h(x))$ for all $x\in X_1$ and
$s\in\mathbb{R}$. For every $t$ we have $c_x(t)=\theta(x)$ for almost every $x$, since $\theta$ is a factor map. By
{prf:ref}`thm-product-measure`(4) the set of the pairs $(x,t)$ with $c_x(t)\neq\theta(x)$ is a null set of $\mu\otimes\lambda$, and hence
for almost every $x\in X$ we have $c_x(t)=\theta(x)$ for almost every $t$. So $X_1$ is conull, and $h=\theta$ almost everywhere.

In the same way $\eta$ gives a conull invariant measurable set $X'_1\subseteq X'$ and a measurable map $h'\colon X'_1\to X$ that commutes
with the flows and is equal to $\eta$ almost everywhere. Let

$$
\begin{aligned}
X_2&=\{x\in X_1:h(x)\in X'_1,\ h'(h(x))=x\},\\
X'_2&=\{x'\in X'_1:h'(x')\in X_1,\ h(h'(x'))=x'\}.
\end{aligned}
$$

These sets are measurable by {prf:ref}`thm-measurable-diagonal`, and they are invariant. For $x\in X_2$ we have $h(x)\in X'_2$, because
$h'(h(x))=x\in X_1$ and $h(h'(h(x)))=h(x)$. By symmetry $h'(X'_2)\subseteq X_2$, and so $h$ restricts to a bijection $X_2\to X'_2$ with the
inverse $h'$. Almost every $x\in X$ satisfies $h(x)=\theta(x)$, $\eta(\theta(x))=x$, and, as $\theta$ is measure-preserving, $\theta(x)\in
X'_1$ and $h'(\theta(x))=\eta(\theta(x))$ ({prf:ref}`prop-image-measures`(3)). Such a point belongs to $X_2$. So $X_2$ is conull, and so is
$X'_2$ by symmetry. Finally $\mu(h^{-1}(B))=\mu(\theta^{-1}(B))=\mu'(B)$ for every measurable set $B\subseteq X'_2$. Therefore the
restriction of $h$ to $X_2$ is a strict isomorphism.
:::

The next proposition says that the special flow depends only on the class of the base up to isomorphism, and on the class of the roof
function up to coboundaries (compare {prf:ref}`def-coboundary-of-a-map`).

:::{prf:proposition} Special flows over isomorphic automorphisms
:label: prop-suspensions-of-isomorphic-automorphisms

Let $S$ and $R$ be measurable automorphisms of $Y$ and $W$ that preserve the s-finite measures $\nu$ on $Y$ and $\kappa$ on $W$. Let
$f\colon Y\to(0,\infty)$ and $g\colon W\to(0,\infty)$ be measurable functions such that $Y_\infty$ is conull for $\nu$ and $W_\infty$ is
conull for $\kappa$, where $W_\infty$ is formed with $R$ and $g$. Let $\chi$ be an isomorphism modulo null sets from $S$ to $R$, and suppose
that there is a measurable function $h\colon Y\to\mathbb{R}$ with

$$
g(\chi(y))=f(y)+h(y)-h(S(y))\qquad\text{for almost every }y\in Y .
$$

Then the special flow $S^f$, for the measure $\nu^f$, is strictly isomorphic to the special flow $R^g$, for the measure $\kappa^g$. If
$g\circ\chi=f$ almost everywhere, then $(y,s)\mapsto(\chi(y),s)$ is a strict isomorphism on $B^f$ for some conull measurable set $B\subseteq
Y_\infty$ with $S(B)=B$.
:::

:::{prf:proof}
Outside a measurable null set $N\subseteq Y$ the map $\chi$ is defined, $y\in Y_\infty$, $\chi(y)\in W_\infty$, $\chi(S(y))=R(\chi(y))$, and
the equation for $g$ holds. The set $B=\bigcap_{n\in\mathbb{Z}}S^n(Y\setminus N)$ is measurable and conull, and $S(B)=B$. The set $\chi(B)$
is measurable and conull, and $R(\chi(B))=\chi(S(B))=\chi(B)$. Let $\Theta$ and $p$ be the maps of
{prf:ref}`prop-special-flows-are-measurable-flows` for $S^f$, let $\Theta'$ and $p'$ be those for $R^g$, and let

$$
\Xi\colon B\times\mathbb{R}\to\chi(B)\times\mathbb{R},\qquad\Xi(y,s)=(\chi(y),\,s+h(y)).
$$

This is a bijection, and it is measurable with a measurable inverse. It commutes with the translations $\tau_t(y,s)=(y,s+t)$, and it takes
the restriction of $\nu\otimes\lambda$ to that of $\kappa\otimes\lambda$ by {prf:ref}`prop-skew-products`. Moreover

$$
\begin{aligned}
\Xi(\Theta(y,s))&=\big(\chi(S(y)),\,s-f(y)+h(S(y))\big)\\
&=\big(R(\chi(y)),\,s+h(y)-g(\chi(y))\big)=\Theta'(\Xi(y,s)).
\end{aligned}
$$

So $\Xi$ induces a bijection between the orbits of $\Theta$ in $B\times\mathbb{R}$ and those of $\Theta'$ in $\chi(B)\times\mathbb{R}$. By
{prf:ref}`prop-special-flows-are-measurable-flows`(2) this means that $\theta=p'\circ\Xi$ maps $B^f$ bijectively onto the set $\chi(B)^g$ of
the points of $W^g$ above $\chi(B)$, with the inverse $p\circ\Xi^{-1}$, and that $p'\circ\Xi\circ p=p'\circ\Xi$ on $B\times\mathbb{R}$.
Hence

$$
\theta(S^f_t(z))=p'(\Xi(p(\tau_t(z))))=p'(\Xi(\tau_t(z)))=p'(\tau_t(\Xi(z)))=R^g_t(\theta(z))
$$

for $z\in B^f$. Since $\theta$ is injective on $B^f$, the map $p'$ is injective on the measurable set $\Xi(B^f)$. By part (4) of the same
proposition $\kappa^g(\theta(E))=(\kappa\otimes\lambda)(\Xi(E))=(\nu\otimes\lambda)(E)=\nu^f(E)$ for every measurable set $E\subseteq B^f$.
The sets $B^f$ and $\chi(B)^g$ are invariant and conull. So $\theta$ is a strict isomorphism. If $g\circ\chi=f$ almost everywhere, we take
$h=0$ and choose $N$ such that $g(\chi(y))=f(y)$ for $y\in B$. Then $\Xi$ maps $B^f$ into $W^g$, on which $p'$ is the identity.
:::

:::{prf:proposition} Reversal of time
:label: prop-reversal-of-special-flows

In the situation of {prf:ref}`def-special-flow`, let $S$ preserve an s-finite measure $\nu$ with $\nu(Y\setminus Y_\infty)=0$. The reversed
flow of the special flow over $S$ under $f$ is strictly isomorphic to the special flow over $S^{-1}$ under $f$, both for the measure
$\nu^f$. A strict isomorphism is the map $J\colon Y^f_\infty\to Y^f_\infty$ with

$$
J(y,s)=(y,f(y)-s)\quad\text{if }0<s<f(y),\qquad J(y,0)=(S^{-1}(y),0).
$$
:::

:::{prf:proof}
The set $Y_\infty$ is the same for $S^{-1}$ and $f$ as for $S$ and $f$, because the sums of $f$ along the forward orbit and along the
backward orbit are exchanged. Let $\Theta$ and $p$ be the maps of {prf:ref}`prop-special-flows-are-measurable-flows` for $S$ and $f$, and
let $\Theta'$ and $p'$ be those for $S^{-1}$ and $f$, so that $\Theta'(y,s)=(S^{-1}(y),s-f(y))$. Let $I(y,s)=(y,f(y)-s)$ on
$Y_\infty\times\mathbb{R}$. This is an involution that preserves $\nu\otimes\lambda$, and $I(y,s+t)=(y,f(y)-s-t)$. We have

$$
\Theta'(I(\Theta(y,s)))=\Theta'\big(S(y),\,f(S(y))-s+f(y)\big)=(y,\,f(y)-s)=I(y,s).
$$

So $I$ maps the orbits of $\Theta$ bijectively onto those of $\Theta'$. As in the proof of
{prf:ref}`prop-suspensions-of-isomorphic-automorphisms` it follows that $J=p'\circ I$ is a bijection from $Y^f_\infty$ onto itself, that it
is measurable with a measurable inverse and preserves $\nu^f$, and that $p'\circ I\circ p=p'\circ I$. The point $J(S^f_{-t}(z))$ with
$z=(y,s)$ is equal to $p'(I(y,s-t))=p'(y,f(y)-s+t)$, and this is the image of $J(z)$ under the time map for the time $t$ of the special flow
over $S^{-1}$. If $0<s<f(y)$, then $I(y,s)$ belongs to $Y^f$, and so $J(y,s)=I(y,s)$. Finally $\Theta'(I(y,0))=(S^{-1}(y),0)$, and so
$J(y,0)=(S^{-1}(y),0)$.
:::

:::{prf:proposition} Reversal of time for an even roof function
:label: prop-reversal-of-special-flows-with-an-even-roof

Let $S$ and $R$ be measurable automorphisms of $Y$ and $W$ that preserve the s-finite measures $\nu$ on $Y$ and $\kappa$ on $W$. Let
$f\colon W\to(0,\infty)$ be measurable, and let $\kappa(W\setminus W_\infty)=0$, where $W_\infty$ is formed with $R$ and $f$. Let $\iota$ be
a measurable automorphism of $W$ that preserves $\kappa$ and satisfies

$$
\iota\circ R=R^{-1}\circ\iota\qquad\text{and}\qquad f\circ\iota=f .
$$

For $T=S$ and for $T=S^{-1}$ let $F^T$ be the special flow over $T\times R$ on $Y\times W$ under the function $(y,w)\mapsto f(w)$, for the
measure $\nu\otimes\kappa$ on $Y\times W$. Then $F^{S^{-1}}$ is strictly isomorphic to the reversed flow of $F^S$. A strict isomorphism from
the reversed flow of $F^S$ to $F^{S^{-1}}$ is given for $0<s<f(w)$ by $(y,w,s)\mapsto(y,\iota(w),f(w)-s)$.
:::

:::{prf:proof}
The map $S\times R$ preserves $\nu\otimes\kappa$ ({prf:ref}`prop-rules-for-product-measures`(2)). The sums of the roof function at $(y,w)$
are the sums of $f$ at $w$, and so the set $(Y\times W)_\infty$ is $Y\times W_\infty$, which is conull. By
{prf:ref}`prop-reversal-of-special-flows` the map $(y,w,s)\mapsto(y,w,f(w)-s)$, for $0<s<f(w)$, belongs to a strict isomorphism from the
reversed flow of $F^S$ to the special flow over $S^{-1}\times R^{-1}$ under $f(w)$. The automorphism $\chi(y,w)=(y,\iota(w))$ of $Y\times W$
preserves $\nu\otimes\kappa$. From $\iota\circ R=R^{-1}\circ\iota$ we get $\iota\circ R^{-1}=R\circ\iota$. So $\chi\circ(S^{-1}\times
R^{-1})=(S^{-1}\times R)\circ\chi$, and $f(\iota(w))=f(w)$. By {prf:ref}`prop-suspensions-of-isomorphic-automorphisms` the map
$(y,w,s)\mapsto(y,\iota(w),s)$ is a strict isomorphism from the special flow over $S^{-1}\times R^{-1}$ to $F^{S^{-1}}$. The composite of
the two strict isomorphisms has the stated form.
:::

For example, let $R$ be a translation $w\mapsto w+a$ of the torus $\mathbb{T}^d$, let $\iota(w)=-w$, and let $f$ be an even function, that
is, $f(-w)=f(w)$. Then the hypotheses hold for the Haar measure. If $W$ has one point, the proposition says that the special flow over
$S^{-1}$ under a constant is strictly isomorphic to the reversed flow of the special flow over $S$ under the same constant.

:::{prf:proposition} Product of a special flow with another flow
:label: prop-products-of-special-flows-with-flows

In the situation of {prf:ref}`def-special-flow`, let $S$ preserve an s-finite measure $\nu$ with $\nu(Y\setminus Y_\infty)=0$, and let
$\psi$ be a measurable flow on a measurable space $W$ that preserves an s-finite measure $\kappa$. The map

$$
P(y,w)=\big(S(y),\,\psi_{f(y)}(w)\big)
$$

is a measurable automorphism of $Y\times W$ that preserves $\nu\otimes\kappa$. The special flow over $P$ under the function $(y,w)\mapsto
f(y)$, for the measure $\nu\otimes\kappa$ on the base, is strictly isomorphic to the flow with the time maps $S^f_t\times\psi_t$ on
$Y^f\times W$, for the measure $\nu^f\otimes\kappa$. A strict isomorphism is given for $y\in Y_\infty$ and $0\leq s<f(y)$ by
$((y,w),s)\mapsto((y,s),\psi_s(w))$.
:::

:::{prf:proof}
The map $P$ is bijective with the inverse $(y,w)\mapsto(S^{-1}(y),\psi_{-f(S^{-1}(y))}(w))$, and both maps are measurable. By
{prf:ref}`prop-skew-products`, the map $P$ preserves $\nu\otimes\kappa$. The sums of the roof function at $(y,w)$ are those of $f$ at $y$,
and so $(Y\times W)_\infty=Y_\infty\times W$, which is conull. Let $p$ be the map of {prf:ref}`prop-special-flows-are-measurable-flows` for
$S^f$, and let $\Theta'$ and $p'$ be the maps for the special flow over $P$. Let

$$
\Psi((y,w),s)=\big(p(y,s),\,\psi_s(w)\big)\qquad(y\in Y_\infty,\ w\in W,\ s\in\mathbb{R}).
$$

Then

$$
\Psi\big(\Theta'((y,w),s)\big)=\big(p(S(y),s-f(y)),\,\psi_{s-f(y)}(\psi_{f(y)}(w))\big)=\big(p(y,s),\psi_s(w)\big)=\Psi((y,w),s),
$$

and hence $\Psi\circ p'=\Psi$. Moreover $\Psi((y,w),s+t)=(S^f_t\times\psi_t)(\Psi((y,w),s))$. So the restriction $\Psi_0$ of $\Psi$ to the
points with $0\leq s<f(y)$, which is the map in the proposition, takes the special flow over $P$ to the flow $S^f_t\times\psi_t$ on
$Y^f_\infty\times W$. It is bijective onto this set, and its inverse $((y,s),w)\mapsto((y,\psi_{-s}(w)),s)$ is measurable. Up to the order
of the coordinates, which does not matter for the products of the measures ({prf:ref}`prop-rules-for-product-measures`(1) and
{prf:ref}`thm-product-measure`(4)), $\Psi_0$ is the map $((y,s),w)\mapsto((y,s),\psi_s(w))$, which preserves $\nu^f\otimes\kappa$ by
{prf:ref}`prop-skew-products`.
:::

(sec-eigenvalues-of-special-flows)=
## Eigenvalues

:::{prf:theorem} Eigenvalues of special flows
:label: thm-eigenvalues-of-special-flows

In the situation of {prf:ref}`def-special-flow`, let $S$ preserve an s-finite measure $\nu\neq0$ with $\nu(Y\setminus Y_\infty)=0$, and let
$\omega\in\mathbb{R}$.

1. Let $g\colon Y\to\mathbb{C}$ be a measurable function with

   $$
     g(S(y))=e^{i\omega f(y)}g(y)\qquad\text{for almost every }y\in Y .
   $$ (eq-eigenvalue-equation)

   Then the function $F(y,s)=g(y)e^{i\omega s}$ on $Y^f$ satisfies $F\circ S^f_t=e^{i\omega t}F$ almost everywhere for every
   $t\in\mathbb{R}$.
1. Every function $F\colon Y^f\to\mathbb{C}$ that is measurable for the completion of $\nu^f$ and satisfies $F\circ S^f_t=e^{i\omega t}F$
   almost everywhere for every $t\in\mathbb{R}$ is equal almost everywhere to the function of (1) for a measurable function $g$ with
   {eq}`eq-eigenvalue-equation`. This function $g$ is unique up to equality almost everywhere.

So $\omega$ is an eigenvalue of the special flow $S^f$ if and only if {eq}`eq-eigenvalue-equation` has a measurable solution $g$ that is not
equal to $0$ almost everywhere.
:::

:::{prf:proof}
*(1).* The set $B$ of the points $y\in Y_\infty$ for which the equation holds at $S^n(y)$ for every $n\in\mathbb{Z}$ is conull. For $y\in B$
we get $g(S^n(y))=e^{i\omega f_n(y)}g(y)$ for every $n\in\mathbb{Z}$ by induction on $|n|$, from $f_{n+1}(y)=f_n(y)+f(S^n(y))$. So if
$S^f_t(y,s)=(S^n(y),s+t-f_n(y))$ with $y\in B$, then

$$
F(S^f_t(y,s))=g(S^n(y))\,e^{i\omega(s+t-f_n(y))}=g(y)\,e^{i\omega(s+t)}=e^{i\omega t}F(y,s).
$$

*(2).* By {prf:ref}`prop-almost-everywhere-equal-maps` we may change $F$ on a null set, so that $F$ is measurable; the equations are still
valid, because the time maps preserve $\nu^f$. Let $p$ be the map of {prf:ref}`prop-special-flows-are-measurable-flows`, and let
$H(y,s)=F(p(y,s))e^{-i\omega s}$ for $(y,s)\in Y_\infty\times\mathbb{R}$. For $t\in\mathbb{R}$ we have
$H(y,s+t)=F\big(S^f_t(p(y,s))\big)e^{-i\omega(s+t)}$, and this is equal to $H(y,s)$ unless $p(y,s)$ belongs to a certain null set of
$\nu^f$. The preimage of this set under $p$ is a null set by part (4) of the proposition. So for every $t$ we have $H(y,s+t)=H(y,s)$ for
$\nu\otimes\lambda$-almost every $(y,s)$. By {prf:ref}`thm-product-measure`(4) the equation then holds for almost every triple $(y,s,t)$.
Hence for almost every $y$ it holds for almost every pair $(s,t)$, and for such a $y$ there is a number $s$ with $H(y,s+t)=H(y,s)$ for
almost every $t$. So for almost every $y$ there is a number $g(y)$ with $H(y,s)=g(y)$ for almost every $s\in\mathbb{R}$. For these $y$

$$
g(y)=\lim_{m\to\infty}\int_0^1H(y,s)\,1_{\{|H(y,s)|\leq m\}}\,ds .
$$

The integrals are measurable functions of $y$ by {prf:ref}`lem-measures-of-sections`. The set on which the limit exists in $\mathbb{C}$ is
measurable, and we let $g$ be the limit there and $0$ elsewhere. Since $p\circ\Theta=p$, we have

$$
H(S(y),s-f(y))=F(p(y,s))\,e^{-i\omega(s-f(y))}=e^{i\omega f(y)}H(y,s),
$$

and this gives $g(S(y))=e^{i\omega f(y)}g(y)$ for almost every $y$. On $Y^f_\infty$ the map $p$ is the identity. So $F(y,s)=H(y,s)e^{i\omega
s}=g(y)e^{i\omega s}$ for almost every $(y,s)\in Y^f$. If $g_1$ and $g_2$ give the same function almost everywhere, then for almost every
$y$ we have $g_1(y)=g_2(y)$, because $\lambda([0,f(y)))>0$.

The last statement follows, because $F$ is equal to $0$ almost everywhere if and only if $g$ is.
:::

:::{prf:corollary} Weakly mixing special flows
:label: cor-weakly-mixing-special-flows

In the situation of {prf:ref}`def-special-flow`, let $S$ preserve a probability measure $\nu$ on $Y$, and let $\int f\,d\nu<\infty$. The
special flow $S^f$ is weakly mixing for $\widehat\nu^f$ if and only if $S$ is ergodic for $\nu$ and, for every real number $\omega\neq0$,
every measurable function $g\colon Y\to\mathbb{C}$ with $g(S(y))=e^{i\omega f(y)}g(y)$ for almost every $y$ is equal to $0$ almost
everywhere.
:::

:::{prf:proof}
{prf:ref}`thm-eigenvalues-of-special-flows` applies, by {prf:ref}`lem-divergence-of-sums-of-a-positive-function`. Let $S^f$ be weakly
mixing. By {prf:ref}`cor-eigenfunctions-of-weakly-mixing-flows` every function $F$ with $F\circ S^f_t=e^{i\omega t}F$ almost everywhere for
every $t$, for some $\omega\in\mathbb{R}$, is constant almost everywhere. For a set $B$ as in {prf:ref}`thm-ergodicity-of-special-flows`(1)
the function $1_{B^f}$ is therefore constant almost everywhere, so that $\nu(B)=0$ or $\nu(Y\setminus B)=0$. Hence $S$ is ergodic by
{prf:ref}`thm-ergodicity-and-invariant-sets`(1). If $\omega\neq0$ and $g$ satisfies the equation, then $F(y,s)=g(y)e^{i\omega s}$ is equal
to a constant $c$ almost everywhere, and $c=e^{i\omega t}c$ for every $t$. So $c=0$, and $g=0$ almost everywhere. Let conversely the
condition hold, and let $F$ satisfy $F\circ S^f_t=e^{i\omega t}F$ almost everywhere for every $t$. Then $F(y,s)=g(y)e^{i\omega s}$ almost
everywhere as in {prf:ref}`thm-eigenvalues-of-special-flows`(2). If $\omega\neq0$, then $g=0$ and $F=0$ almost everywhere. If $\omega=0$,
then $g\circ S=g$ almost everywhere, and $g$ is constant almost everywhere by {prf:ref}`thm-ergodicity-and-invariant-functions`(1). So $F$
is constant almost everywhere in both cases, and $S^f$ is weakly mixing by {prf:ref}`cor-eigenfunctions-of-weakly-mixing-flows`.
:::

:::{prf:corollary} Special flows under a constant function
:label: cor-special-flows-under-a-constant

In the situation of {prf:ref}`def-special-flow`, let $S$ preserve a probability measure $\nu$ on $Y$, let $\int f\,d\nu<\infty$, and suppose
that there are a number $c>0$ and a measurable function $h\colon Y\to\mathbb{R}$ with $f(y)=c+h(y)-h(S(y))$ for almost every $y$. A number
$\omega\in\mathbb{R}$ is an eigenvalue of $S^f$ if and only if there is a measurable function $g\colon Y\to\mathbb{C}$ that is not equal to
$0$ almost everywhere and satisfies $g\circ S=e^{i\omega c}g$ almost everywhere. In particular $2\pi k/c$ is an eigenvalue for every
$k\in\mathbb{Z}$, and $S^f$ is not weakly mixing for $\widehat\nu^f$.
:::

:::{prf:proof}
A function $g$ satisfies $g(S(y))=e^{i\omega f(y)}g(y)$ for almost every $y$ if and only if $g_1(y)=e^{i\omega h(y)}g(y)$ satisfies
$g_1(S(y))=e^{i\omega c}g_1(y)$ for almost every $y$, because $h(S(y))+f(y)=c+h(y)$. So the first statement is
{prf:ref}`thm-eigenvalues-of-special-flows`. For $\omega=2\pi k/c$ the constant function $g=1$ is a solution of $g\circ S=e^{i\omega c}g$.
The last statement follows from {prf:ref}`cor-weakly-mixing-special-flows`, with $\omega=2\pi/c$.
:::

(sec-sections-of-measurable-flows)=
## Sections of flows

:::{prf:definition} Measurable section of a flow
:label: def-measurable-section-of-a-flow

Let $\varphi$ be a measurable flow on a measurable space $X$. A *measurable section* of $\varphi$ is a measurable set $C\subseteq X$ with
the following properties:

1. for every $x\in X$ the set $V_x(C)=\{t\in\mathbb{R}:\varphi_t(x)\in C\}$ of the visiting times is unbounded above and below, and it has
   no accumulation point in $\mathbb{R}$;
1. the function $a_C(x)=\min\{t\geq0:\varphi_{-t}(x)\in C\}$ on $X$ is measurable.

For $x\in C$ the number $f_C(x)=\min\{t>0:\varphi_t(x)\in C\}$ is the *return time* of $x$, and the map $S_C\colon C\to C$,
$S_C(x)=\varphi_{f_C(x)}(x)$, is the *return map* of $C$.
:::

The minima exist by (1), because $V_x(C)$ has only finitely many elements in every bounded interval. The number $a_C(x)$ is the time that
has passed at $x$ since the last visit to $C$.

:::{prf:theorem} Representation of a flow by a section
:label: thm-special-representation-by-a-section

Let $C$ be a measurable section of a measurable flow $\varphi$ on $X$, with the return time $f=f_C$ and the return map $S=S_C$.

1. The function $f\colon C\to(0,\infty)$ is measurable, $S$ is a measurable automorphism of $C$, and $C_\infty=C$. The map
   $\Phi(x,s)=\varphi_s(x)$ is a bijection from $C^f$ onto $X$, it is measurable with a measurable inverse, and $\Phi\circ
   S^f_t=\varphi_t\circ\Phi$ for every $t\in\mathbb{R}$.
1. Let $\varphi$ preserve a finite measure $\mu$ on $X$. There is exactly one s-finite measure $\mu_C$ on $C$ such that $\Phi$ takes
   $(\mu_C)^f$ to $\mu$. It is $\sigma$-finite, $S$ preserves it, and $\int f\,d\mu_C=\mu(X)$. If $B\subseteq C$ is measurable, $\delta>0$,
   and $f\geq\delta$ on $B$, then

   $$
     \mu\big(\{\varphi_s(x):x\in B,\ 0\leq s<\delta\}\big)=\delta\,\mu_C(B).
   $$

   The flow $\varphi$ is ergodic for $\mu$ if and only if $S$ is ergodic for $\mu_C$. The measure $\mu_C$ is called the *transverse measure*
   of $C$.
1. Conversely, in the situation of {prf:ref}`def-special-flow`, the set $C=Y_\infty\times\{0\}$ is a measurable section of the restriction
   of $S^f$ to $Y^f_\infty$. It has the return time $(y,0)\mapsto f(y)$ and the return map $(y,0)\mapsto(S(y),0)$. If $S$ preserves an
   s-finite measure $\nu$ with $\nu(Y\setminus Y_\infty)=0$ and $\int f\,d\nu<\infty$, then the transverse measure of $C$ for $\nu^f$ is the
   image of $\nu_{Y_\infty}$ under $y\mapsto(y,0)$.
:::

:::{prf:proof}
*(1).* Let $x\in C$ and $s>0$. We have $f(x)>s$ if and only if the interval $(0,s]$ contains no visiting time of $x$, that is, if and only
if $a_C(\varphi_s(x))=s$. So $f$ is measurable, and hence $S$ is measurable. For $x\in C$ let $b(x)=\min\{t>0:\varphi_{-t}(x)\in C\}$. If
$1/n\leq b(x)$, then $b(x)=\frac1n+a_C(\varphi_{-1/n}(x))$. So $b$ is a limit of measurable functions, and the map
$x\mapsto\varphi_{-b(x)}(x)$ of $C$ into $C$ is measurable. It is the inverse of $S$. The number $f_n(x)$ is the $n$th visiting time of $x$,
if the visiting times are numbered in increasing order by the integers and $0$ has the number $0$. By condition (1) of
{prf:ref}`def-measurable-section-of-a-flow` the visiting times tend to $\infty$ and to $-\infty$, and so $C_\infty=C$. The map $\Phi$ is
measurable. For $x\in X$ the point $x'=\varphi_{-a_C(x)}(x)$ belongs to $C$, we have $0\leq a_C(x)<f(x')$ and $\Phi(x',a_C(x))=x$, and
$(x',a_C(x))$ is the only point of $C^f$ with the image $x$. So $\Phi$ is bijective, and its inverse is measurable. If
$S^f_t(x,s)=(S^n(x),s+t-f_n(x))$, then

$$
\Phi(S^f_t(x,s))=\varphi_{s+t-f_n(x)}\big(\varphi_{f_n(x)}(x)\big)=\varphi_{s+t}(x)=\varphi_t(\Phi(x,s)).
$$

*(2).* The image $\varrho$ of $\mu$ under $\Phi^{-1}$ is a finite measure on $C^f$ that is preserved by $S^f$. So
{prf:ref}`prop-invariant-measures-of-special-flows`(1) gives the existence, the uniqueness, and the properties of $\mu_C$. The set in the
formula is $\Phi(B\times[0,\delta))$. The statement on ergodicity is part of the same proposition.

*(3).* The point $(y,0)$ with $y\in Y_\infty$ has the visiting times $f_n(y)$ with $n\in\mathbb{Z}$, and so it has the return time $f(y)$
and the return map is as stated. The visiting times of $(y,s)$ are the numbers $f_n(y)-s$. So condition (1) of the definition holds, and
$a_C(y,s)=s$. The map $\Phi$ for this section is $((y,0),s)\mapsto S^f_s(y,0)=(y,s)$, and it takes $\nu_{Y_\infty}\otimes\lambda$,
restricted to the points with $0\leq s<f(y)$, to the restriction of $\nu^f$ to $Y^f_\infty$. The uniqueness in (2) gives the last statement.
:::

:::{prf:theorem} Ambrose's representation theorem
:label: thm-ambrose-representation-theorem

Let $\varphi$ be a measurable flow on a probability space $(X,\mu)$ that is ergodic for $\mu$, and suppose that there is a measurable set
$A\subseteq X$ with $0<\mu(A)<1$. There are a conull measurable set $X_0\subseteq X$ that is invariant under $\varphi$, a number $\delta>0$,
and a measurable section $C$ of the restriction of $\varphi$ to $X_0$ whose return time $f$ satisfies $f\geq\delta$. The transverse measure
$\mu_C$ is finite and not $0$, the return map $S$ is ergodic for the probability measure $\nu=\mu_C(C)^{-1}\mu_C$, and $\varphi$ is strictly
isomorphic to the special flow $S^f$ for the measure $\widehat\nu^f$.
:::

:::{prf:proof}
*Averages along the orbits.* For $n\geq1$ let $F_n(x)=n\int_0^{1/n}1_A(\varphi_t(x))\,dt$, which is a measurable function on $X$ by
{prf:ref}`lem-measures-of-sections`. Let $G$ be the measurable set of the $x\in X$ with $F_n(x)\to1_A(x)$. For $x\in X$ and $s\in\mathbb{R}$
we have

$$
F_n(\varphi_s(x))=n\int_s^{s+1/n}1_A(\varphi_t(x))\,dt .
$$

By {prf:ref}`cor-differentiation-along-balls`(1), applied to Lebesgue measure on $\mathbb{R}$ and to the intervals $[s,s+\frac1n]$, which
are the balls with the centres $s+\frac1{2n}$ and the radii $\frac1{2n}$, these averages converge to $1_A(\varphi_s(x))$ for almost every
$s\in\mathbb{R}$. So $\varphi_s(x)\in G$ for almost every $s$. {prf:ref}`thm-tonelli` and the invariance of $\mu$ give

$$
\mu(G)=\int_0^1\mu(\varphi_s^{-1}(G))\,ds=\int\lambda(\{s\in[0,1]:\varphi_s(x)\in G\})\,d\mu(x)=1 .
$$

So $F_n(x)>\frac34$ for all large $n$ if $x$ belongs to $A\cap G$, and $F_n(x)<\frac14$ for all large $n$ if $x$ belongs to $G\setminus A$.
Both sets have positive measure. Hence there is $n$ such that the sets $\{F_n>\frac34\}$ and $\{F_n<\frac14\}$ both have positive measure.
We fix this $n$, put $F=F_n$ and $\delta=\frac1n$, and write $u_x(s)=F(\varphi_s(x))$. The integrals of $1_A(\varphi_t(x))$ over
$[s,s+\delta]$ and over $[s',s'+\delta]$ differ by at most $|s-s'|$. Therefore

$$
|u_x(s)-u_x(s')|\leq\frac{|s-s'|}\delta\qquad(s,s'\in\mathbb{R}).
$$ (eq-lipschitz-averages)

*The set $X_0$.* Let $E$ be one of the sets $\{F<\frac14\}$ and $\{F>\frac34\}$, and let $X_E$ be the set of the $x\in X$ such that
$\varphi_t(x)\in E$ for arbitrarily large and for arbitrarily small $t\in\mathbb{R}$. As $u_x$ is continuous, the set $\{t:\varphi_t(x)\in
E\}$ is open, and so it suffices to consider rational numbers $t$. Hence $X_E$ is measurable, and it is invariant. By
{prf:ref}`thm-poincare-recurrence`(1) for the maps $\varphi_1$ and $\varphi_{-1}$, which are conservative by
{prf:ref}`thm-finite-invariant-measures-are-conservative`(2), almost every point of $E$ belongs to $X_E$. So $\mu(X_E)>0$, and $X_E$ is
conull, because $\varphi$ is ergodic. Let $X_0$ be the intersection of the two sets $X_E$.

*The section.* Let $C$ be the set of the points $x\in X_0$ with $u_x(0)=\frac34$ for which there is $r>0$ with $u_x(-r)<\frac14$ and
$u_x(s)<\frac34$ for $-r\leq s<0$. So the orbit reaches the value $\frac34$ at such a point for the first time after a visit to
$\{F<\frac14\}$. For $x\in X_0$ and $q\in\mathbb{Q}$ let

$$
T_q(x)=\min\{s\geq q:u_x(s)\geq\tfrac34\},
$$

which exists because $u_x$ is continuous and takes values above $\frac34$ at arbitrarily large times. For $c>q$ we have $T_q(x)>c$ if and
only if the maximum of $u_x$ on $[q,c]$ is less than $\frac34$, that is, if and only if there is $m\geq1$ with $u_x(s)\leq\frac34-\frac1m$
for all rational $s\in[q,c]$. So $T_q$ is measurable. We claim that

$$
V_x(C)=\{T_q(x):q\in\mathbb{Q},\ u_x(q)<\tfrac14\}\qquad(x\in X_0).
$$ (eq-visits-to-the-section)

If $u_x(q)<\frac14$ and $t=T_q(x)$, then $u_x(t)=\frac34$ by continuity, and $t\in V_x(C)$ with $r=t-q$. Let conversely $t\in V_x(C)$, and
let $r$ be as in the definition of $C$ for the point $\varphi_t(x)$. Since $u_x(t-r)<\frac14$, there is a rational number $q\in[t-r,t)$ with
$u_x(q)<\frac14$. As $u_x<\frac34$ on $[q,t)$ and $u_x(t)=\frac34$, we have $T_q(x)=t$.

A point $x\in X_0$ belongs to $C$ if and only if $0\in V_x(C)$. So {eq}`eq-visits-to-the-section` shows that $C$ is measurable. Let $t<t'$
be two elements of $V_x(C)$, and let $r'$ be as in the definition of $C$ for the point $\varphi_{t'}(x)$. Since $u_x(t)=\frac34$, the number
$t$ does not lie in $[t'-r',t')$, and so $t<t'-r'<t'$. The function $u_x$ has the value $\frac34$ at $t$ and at $t'$, and a value less than
$\frac14$ at $t'-r'$. By {eq}`eq-lipschitz-averages` both of the differences $t'-r'-t$ and $r'$ are greater than $\frac\delta2$. So
$t'-t>\delta$. In particular $V_x(C)$ has no accumulation point. Let $I$ be one of the intervals $(N,\infty)$ and $(-\infty,-N)$ with $N>0$.
By the definition of $X_0$ there are numbers $t_1<t_2$ in $I$ with $u_x(t_1)<\frac14$ and $u_x(t_2)>\frac34$, and since $u_x$ is continuous,
we may choose $t_1$ rational. Then $T_{t_1}(x)$ is an element of $V_x(C)$ between $t_1$ and $t_2$. So $V_x(C)$ is unbounded above and below.
Finally

$$
a_C(x)=\min\{-T_q(x):q\in\mathbb{Q},\ u_x(q)<\tfrac14,\ T_q(x)\leq0\},
$$

and this is a measurable function of $x\in X_0$, as the infimum of countably many measurable functions that are defined on measurable sets.
So $C$ is a measurable section of the restriction of $\varphi$ to $X_0$, and its return time satisfies $f>\delta$.

*Conclusion.* By {prf:ref}`thm-special-representation-by-a-section` we have $\delta\mu_C(C)\leq\mu(X_0)=1$ and $\int f\,d\mu_C=1$, so that
$0<\mu_C(C)<\infty$. The return map $S$ is ergodic for $\mu_C$ and for $\nu$, and $\widehat\nu^f=(\mu_C)^f$. The inverse of the map $\Phi$
of the same theorem is a strict isomorphism from $\varphi$ to $S^f$.
:::

The flow that rests at a point $x$, with the measure $\delta_x$, is ergodic, and it is not isomorphic to a special flow with a finite
measure $\widehat\nu^f$, because the set $\{(y,s):0\leq s<f(y)/2\}$ has the measure $\frac12$. On a countably separated space this is the
only exception, as the first step in the proof of the next lemma shows.

:::{prf:lemma} Periodic points of an ergodic flow
:label: lem-periodic-points-of-ergodic-flows

Let $\varphi$ be a measurable flow on a countably separated measurable space $X$ that is ergodic for a probability measure $\mu$. Exactly
one of the following holds.

- (a) There is a conull measurable invariant set $X_0\subseteq X$ such that $\varphi_t(x)\neq x$ for all $x\in X_0$ and all $t\neq0$, and
  such that the orbit of every point of $X_0$ is a measurable null set.
- (b) There is a point $x\in X$ whose orbit $O$ is measurable and conull, and either $\varphi_t(x)=x$ for every $t\in\mathbb{R}$, or there
  is a number $c>0$ such that $t\mapsto\varphi_t(x)$ induces a bijection from $\mathbb{R}/c\mathbb{Z}$ onto $O$ that is measurable with a
  measurable inverse and takes the Haar probability measure of $\mathbb{R}/c\mathbb{Z}$ to $\mu_O$.
:::

:::{prf:proof}
*The trivial case.* Suppose that $\mu(A)\in\{0,1\}$ for every measurable set $A$. Let $(A_n)$ be a sequence of measurable sets that
separates points. Let $A'_n=A_n$ if $\mu(A_n)=1$, and $A'_n=X\setminus A_n$ otherwise. The set $\bigcap_nA'_n$ is conull and has at most one
point, and so it is a set $\{x\}$ with $\mu(\{x\})=1$. For $t\in\mathbb{R}$ the set $\varphi_{-t}(\{x\})$ is conull too, and therefore
$\varphi_t(x)=x$. So (b) holds.

*The other case.* Otherwise {prf:ref}`thm-ambrose-representation-theorem` applies, and it suffices to consider the special flow $S^f$ over
an ergodic automorphism $S$ of a probability space $(Y,\nu)$, where $Y=C$ is countably separated and $f\geq\delta>0$, so that $Y_\infty=Y$,
and the measure $\widehat\nu^f$. The set $P=\bigcup_{n\geq1}\{y\in Y:S^n(y)=y\}$ is measurable by {prf:ref}`thm-measurable-diagonal`, and
$S(P)=P$. So $\nu(P)\in\{0,1\}$. The orbit of a point $(y,s)$ is $\{(z,r)\in Y^f:z\in O_y\}$, where $O_y=\{S^n(y):n\in\mathbb{Z}\}$. It is
measurable, because $O_y$ is countable and points are measurable.

Let $\nu(P)=0$, and let $X_0$ correspond to the set of the points of $Y^f$ above $Y\setminus P$, which is conull and invariant. If
$S^f_t(y,s)=(y,s)$ with $y\notin P$, then $S^n(y)=y$ and $s+t-f_n(y)=s$ for some $n$, hence $n=0$ and $t=f_0(y)=0$. For $y\notin P$ the
infinitely many points of $O_y$ have the same measure, which is therefore $0$. So $\nu(O_y)=0$, and the orbit of $(y,s)$ is a null set by
{prf:ref}`thm-ergodicity-of-special-flows`(1). This is (a).

Let $\nu(P)=1$. By {prf:ref}`prop-countably-generated`(2) there is a measurable injective map from $Y$ into $2^{\mathbb{N}}$, and if it is
followed by the injective continuous map $(\varepsilon_n)\mapsto\sum_n2\varepsilon_n3^{-n-1}$, we obtain an injective measurable function
$j\colon Y\to[0,1]$. For $y\in P$ let $m(y)=\min_{n\in\mathbb{Z}}j(S^n(y))$, which exists because $O_y$ is finite. This function is
measurable and invariant under $S$, and so it is equal to a constant $m_0$ almost everywhere
({prf:ref}`thm-ergodicity-and-invariant-functions`(1)). For almost every $y$ the set $O_y$ thus contains the point $y_0$ with $j(y_0)=m_0$,
and hence $O_y=O_{y_0}$. So $O_{y_0}$ is conull, and the orbit $O$ of $(y_0,0)$ is conull by {prf:ref}`thm-ergodicity-of-special-flows`(1).
Let $N$ be the number of the points of $O_{y_0}$, and let $c=f_N(y_0)$. Then $S^f_t(y_0,0)=(S^n(y_0),t-f_n(y_0))$ for $f_n(y_0)\leq
t<f_{n+1}(y_0)$. So $S^f_t(y_0,0)=(y_0,0)$ if and only if $t=f_n(y_0)$ with an integer $n\in N\mathbb{Z}$, that is, if and only if $t\in
c\mathbb{Z}$. The bijection from $[0,c)$ onto $O$ is a translation on each of the intervals $[f_n(y_0),f_{n+1}(y_0))$ with $0\leq n<N$, and
each point of $O_{y_0}$ has the measure $\frac1N$. So the bijection is measurable with a measurable inverse, and it takes $\lambda$ on
$[0,c)$ to $N\nu^f$ on $O$. After normalisation this is the statement (b).

*Only one case holds.* If (a) and (b) held, then the conull set $O$ would meet $X_0$, and so it would be the orbit of a point of $X_0$ and a
null set.
:::

(sec-cross-sections-and-kakutani-equivalence)=
## Cross-sections and Kakutani equivalence

:::{prf:definition} Cross-section of an ergodic flow
:label: def-cross-section-of-a-measurable-flow

Let $\varphi$ be a measurable flow on a probability space $(X,\mu)$ that is ergodic for $\mu$. A *cross-section* of $\varphi$ is a
measurable automorphism $S$ of a measurable space $Y$, together with a probability measure $\nu$ on $Y$ for which $S$ is ergodic, such that
there is a measurable function $f\colon Y\to(0,\infty)$ with $\int f\,d\nu<\infty$ for which $\varphi$ is strictly isomorphic to the special
flow $S^f$ with the measure $\widehat\nu^f$.
:::

By {prf:ref}`thm-ambrose-representation-theorem` the flow $\varphi$ has a cross-section if and only if some measurable set has a measure
strictly between $0$ and $1$. Strictly isomorphic flows have the same cross-sections. If $S$ is a cross-section of $\varphi$ and $R$ is a
measurable automorphism that is isomorphic modulo null sets to $S$, then $R$ is a cross-section of $\varphi$, by
{prf:ref}`prop-suspensions-of-isomorphic-automorphisms`, because the roof function can be carried over to the base of $R$. If the
restriction of $\varphi$ to a conull invariant measurable set has a measurable section $C$ with a finite transverse measure, then the return
map of $C$ is a cross-section, by {prf:ref}`thm-special-representation-by-a-section`.

:::{prf:proposition} Special flows over induced maps
:label: prop-special-flows-over-induced-maps

Let $S$ be a measurable automorphism of $Y$ that preserves a finite measure $\nu$, and let $f\colon Y\to(0,\infty)$ be measurable. Let
$A\subseteq Y$ be a measurable set such that for almost every $y\in Y$ there is $n\in\mathbb{Z}$ with $S^n(y)\in A$; this holds if $S$ is
ergodic and $\nu(A)>0$. Let $A_1$ be the set of the $y\in A$ for which $S^n(y)\in A$ for infinitely many $n>0$ and for infinitely many
$n<0$. Then $A_1$ is measurable, $\nu(A\setminus A_1)=0$, and the induced map $S_A$ restricts to a measurable automorphism $R$ of $A_1$. Let

$$
f_A(y)=\sum_{k=0}^{\tau_A(y)-1}f(S^k(y))\qquad(y\in A_1).
$$

The special flow $S^f$ for the measure $\nu^f$ is strictly isomorphic to the special flow $R^{f_A}$ for the measure $(\nu_{A_1})^{f_A}$. In
particular $\int_{A_1}f_A\,d\nu=\int_Yf\,d\nu$.
:::

:::{prf:proof}
If $S$ is ergodic and $\nu(A)>0$, then almost every orbit meets $A$ by {prf:ref}`thm-orbits-of-ergodic-maps`. Let $Y_1$ be the set of the
$y\in Y$ for which $S^n(y)\in A$ for infinitely many $n>0$ and for infinitely many $n<0$. This set is measurable, $S(Y_1)=Y_1$, and
$A_1=A\cap Y_1$. By {prf:ref}`thm-poincare-recurrence`(1) for $S$ and for $S^{-1}$, which are conservative by
{prf:ref}`thm-finite-invariant-measures-are-conservative`(2), the set $A\setminus Y_1$ is a null set. Almost every point of $Y\setminus Y_1$
is mapped by some $S^n$ into $A$, and then into $A\setminus Y_1$. So $Y\setminus Y_1$ is a null set. The map $R$ sends a point of $A_1$ to
the next point of its orbit in $A$, and its inverse is the restriction of the induced map of $S^{-1}$. Both maps are measurable
({prf:ref}`prop-measurability-of-return-times`), and $R$ preserves $\nu_{A_1}$ by {prf:ref}`cor-induced-maps-for-finite-measures`.

Let $Y_2=Y_1\cap Y_\infty$, which is conull by {prf:ref}`lem-divergence-of-sums-of-a-positive-function`, and let $A_2=A\cap Y_2$. Let $p$ be
the map of {prf:ref}`prop-special-flows-are-measurable-flows` for $S^f$. For $y\in A_2$ let $(N_n(y))_{n\in\mathbb{Z}}$ be the increasing
enumeration of the integers $k$ with $S^k(y)\in A$, with $N_0(y)=0$. Then $R^n(y)=S^{N_n(y)}(y)$, and {eq}`eq-cocycle-of-a-roof` shows that
the sums of $f_A$ under $R$ are $(f_A)_n(y)=f_{N_n(y)}(y)$. In particular the set $(A_1)_\infty$ for $R$ and $f_A$ contains $A_2$. We
consider the map $\Phi(y,s)=p(y,s)=S^f_s(y,0)$ on the set $D$ of the points $(y,s)$ with $y\in A_2$ and $0\leq s<f_A(y)$.

Let $(y',s')\in Y^f$ with $y'\in Y_2$, let $m\geq0$ be the least integer with $S^{-m}(y')\in A$, and let $y=S^{-m}(y')$ and $s=f_m(y)+s'$.
Then $m<\tau_A(y)$, so that $s<f_{m+1}(y)\leq f_A(y)$, and $\Phi(y,s)=S^f_{s'}(S^m(y),0)=(y',s')$. If conversely $(y,s)\in D$ and
$\Phi(y,s)=(y',s')$, then $f_m(y)\leq s<f_{m+1}(y)$ for some $m$ with $0\leq m<\tau_A(y)$, and $y'=S^m(y)$ and $s'=s-f_m(y)$. Since
$S^i(y)\notin A$ for $0<i\leq m$, the integer $m$ is the one above. So $\Phi$ is a bijection from $D$ onto the set of the points of $Y^f$
above $Y_2$. By part (4) of the proposition it is measurable with a measurable inverse, and it takes the restriction of $\nu\otimes\lambda$
to $D$ to the restriction of $\nu^f$. If the time map of $R^{f_A}$ for the time $t$ takes $(y,s)\in D$ to $(R^n(y),s+t-(f_A)_n(y))$, then
$\Phi$ takes this point to

$$
S^f_{s+t-f_{N_n(y)}(y)}\big(S^{N_n(y)}(y),0\big)=S^f_{s+t}(y,0)=S^f_t(\Phi(y,s)).
$$

So $\Phi$ is a strict isomorphism from $R^{f_A}$ to $S^f$. The last statement compares the total masses.
:::

:::{prf:lemma} Two sections of one flow
:label: lem-two-sections-of-one-flow

Let $\varphi$ be a measurable flow on $X$ that preserves a finite measure $\mu$, and let $C$ and $E$ be measurable sections of $\varphi$.
For $x\in X$ let $r(x)=\min\{t\geq0:\varphi_t(x)\in E\}$, and let

$$
C_0=\{x\in C:r(x)<f_C(x)\},\qquad q\colon C_0\to E,\quad q(x)=\varphi_{r(x)}(x),\qquad E_0=q(C_0).
$$

1. The sets $C_0$ and $E_0$ are measurable, and for every $x\in X$ the times $t$ with $\varphi_t(x)\in C_0$ are unbounded above and below,
   and so are those with $\varphi_t(x)\in E_0$.
1. The map $q\colon C_0\to E_0$ is a bijection, it is measurable with a measurable inverse, and $\mu_E(q(B))=\mu_C(B)$ for every measurable
   set $B\subseteq C_0$.
1. If $R$ and $R'$ are the maps that the return maps $S_C$ and $S_E$ induce on $C_0$ and on $E_0$, then $q(R(x))=R'(q(x))$ for every $x\in
   C_0$.
:::

:::{prf:proof}
*(1).* We have $r(x)=0$ for $x\in E$, and otherwise $r(x)=f_E(\varphi_{-a_E(x)}(x))-a_E(x)$. So $r$ is measurable, and $C_0$ is measurable.
The point $q(x)$ is the first point of $E$ on the orbit piece that begins at $x\in C$ and ends before the next visit to $C$. Let $x'\in E$,
and let $b(x')=\min\{t>0:\varphi_{-t}(x')\in E\}$, which is a measurable function on $E$, as in the proof of
{prf:ref}`thm-special-representation-by-a-section`(1). The point $\varphi_{-a_C(x')}(x')$ is the last point of $C$ before $x'$ or at $x'$.
So $x'$ belongs to $E_0$ if and only if no point of $E$ lies on the orbit from $\varphi_{-a_C(x')}(x')$ to $x'$ apart from $x'$ itself, that
is, if and only if $a_C(x')<b(x')$. Hence $E_0$ is measurable. For $x'\in E_0$ the point $\varphi_{-a_C(x')}(x')$ is the only point of $C_0$
that $q$ maps to $x'$. So $q$ is bijective, and $q$ and $q^{-1}$ are measurable.

Let $x\in X$. If $t'$ is a time with $\varphi_{t'}(x)\in E$, and if $t$ is the last time with $t\leq t'$ and $\varphi_t(x)\in C$, then
$\varphi_t(x)\in C_0$, and $q(\varphi_t(x))$ is visited at a time in $[t,t']$. Since the visiting times of $x$ for $C$ and for $E$ are
unbounded above and below, the same holds for $C_0$ and for $E_0$.

*(3).* Let $t_1<t_2$ be two consecutive times with $\varphi_{t_1}(x)\in C_0$ and $\varphi_{t_2}(x)\in C_0$. The points $q(\varphi_{t_1}(x))$
and $q(\varphi_{t_2}(x))$ are visited at times $t'_1\in[t_1,t_2)$ and $t'_2\geq t_2$. So $t\mapsto t+r(\varphi_t(x))$ is a strictly
increasing map from the set of the times $t$ with $\varphi_t(x)\in C_0$ into the set of the times $t'$ with $\varphi_{t'}(x)\in E_0$. It is
surjective: if $x'=\varphi_{t'}(x)\in E_0$, then $t=t'-a_C(x')$ is a time with $\varphi_t(x)=q^{-1}(x')$, and it is mapped to $t'$. Hence
$q$ maps the next point of $C_0$ to the next point of $E_0$. The induced maps $R$ and $R'$ take a point to the next point of $C_0$ and of
$E_0$ on its orbit.

*(2).* It remains to compare the measures. The sets $\{x\in C_0:f_C(x)\geq\frac1n,\ f_E(q(x))\geq\frac1n\}$ increase to $C_0$ as
$n\to\infty$. So we may assume that $f_C\geq\delta$ on $B$ and $f_E\geq\delta$ on $q(B)$ for some $\delta>0$. By
{prf:ref}`thm-special-representation-by-a-section`(2) the set $K=\{\varphi_s(x'):x'\in q(B),\ 0\leq s<\delta\}$ has the measure
$\mu(K)=\delta\mu_E(q(B))$. Let

$$
D=\{(x,s+r(x)):x\in B,\ 0\leq s<\delta\}\subseteq C\times\mathbb{R}.
$$

The map $\tilde\Phi(x,s)=\varphi_s(x)$ on $C\times\mathbb{R}$ is the composite of the map $p$ of
{prf:ref}`prop-special-flows-are-measurable-flows`, for the special flow over $S_C$ under $f_C$, and of the bijection $\Phi$ of
{prf:ref}`thm-special-representation-by-a-section` for the section $C$. It maps $D$ onto $K$. It is injective on $D$, because
$\varphi_{s+r(x)}(x)=\varphi_s(q(x))$, the map $q$ is injective, and $(x',s)\mapsto\varphi_s(x')$ is injective on $q(B)\times[0,\delta)$, as
$\delta\leq f_E$ on $q(B)$. So $p$ is injective on $D$, and part (4) of the proposition gives
$\mu(K)=(\mu_C\otimes\lambda)(D)=\delta\mu_C(B)$. Hence $\mu_E(q(B))=\mu_C(B)$.
:::

:::{prf:proposition} Two cross-sections of a flow
:label: prop-two-cross-sections-of-a-flow

Let $S$ and $R$ be measurable automorphisms of the probability spaces $(Y,\nu)$ and $(W,\kappa)$ that are ergodic for $\nu$ and for
$\kappa$. There is an ergodic measurable flow on a probability space of which $S$ and $R$ are both cross-sections if and only if $S$ and $R$
are Kakutani equivalent. In particular any two cross-sections of an ergodic flow are Kakutani equivalent.
:::

:::{prf:proof}
*Two cross-sections are equivalent.* Let $S$ and $R$ be cross-sections of the ergodic flow $\varphi$ on the probability space $(X,\mu)$, and
let $\theta$ and $\eta$ be strict isomorphisms from $\varphi$ to $S^f$ and to $R^g$, for the measures $\widehat\nu^f$ and
$\widehat\kappa^g$. By {prf:ref}`lem-divergence-of-sums-of-a-positive-function` the points of the special flows above $Y_\infty$ and above
$W_\infty$ form conull invariant sets. So there is a conull invariant measurable set $X_1\subseteq X$ on which $\theta$ and $\eta$ are
defined and have values in these sets. By {prf:ref}`thm-ergodicity-of-special-flows`(1) the set $\theta(X_1)$ consists of the points of
$Y^f$ above a conull measurable set $Y_1\subseteq Y_\infty$ with $S(Y_1)=Y_1$, and $\eta(X_1)$ consists of the points of $W^g$ above such a
set $W_1\subseteq W_\infty$. By {prf:ref}`thm-special-representation-by-a-section`(3) the sets $C=\theta^{-1}(Y_1\times\{0\})$ and
$E=\eta^{-1}(W_1\times\{0\})$ are measurable sections of the restriction of $\varphi$ to $X_1$. The map $y\mapsto\theta^{-1}(y,0)$ is a
measurable bijection from $Y_1$ onto $C$ with a measurable inverse, it takes the restriction of $S$ to the return map of $C$, and it takes
$(\int f\,d\nu)^{-1}\nu_{Y_1}$ to $\mu_C$. The corresponding statements hold for $R$ and $E$.

Let $C_0$, $E_0$, and $q$ be as in {prf:ref}`lem-two-sections-of-one-flow`. By part (1) of the lemma every orbit of $\varphi$ in $X_1$ meets
$C_0$. So the images of $C_0$ under the powers of $S_C$ cover $C$, and $\mu_C(C_0)>0$, because $\mu_C\neq0$. By part (2)
$\mu_E(E_0)=\mu_C(C_0)$, and this number is finite. By parts (2) and (3) the map $q$ is an isomorphism modulo null sets between the maps
that $S_C$ induces on $C_0$ and $S_E$ induces on $E_0$, for the normalised restrictions of $\mu_C$ and $\mu_E$. If we carry these maps over
to $Y$ and $W$, we find that $S$ and $R$ are Kakutani equivalent.

*Equivalent automorphisms are cross-sections of one flow.* Let $S$ and $R$ be Kakutani equivalent. Let $A\subseteq Y$ and $B\subseteq W$ be
measurable sets of positive measure for which the restrictions of $S_A$ to $A$ and of $R_B$ to $B$ are isomorphic modulo null sets, for the
normalised restrictions of $\nu$ and $\kappa$. Let $A_1\subseteq A$ be the conull subset of {prf:ref}`prop-special-flows-over-induced-maps`.
For $y\in Y$ for which there is an integer $m\geq0$ with $S^{-m}(y)\in A_1$ let $m$ be the least such integer, and let
$F(y)=1/\tau_A(S^{-m}(y))$. For all the other points let $F(y)=1$. The function $F\colon Y\to(0,1]$ is measurable, and for $y\in A_1$ we
have $F(S^k(y))=1/\tau_A(y)$ for $0\leq k<\tau_A(y)$, because $S^i(y)\notin A$ for $0<i<\tau_A(y)$. So the function $F_A$ of the proposition
is constant with the value $1$. Hence $S^F$, for the measure $\widehat\nu^F$, is strictly isomorphic to the special flow under the constant
function $1$ over the restriction of $S_A$ to $A_1$, for the normalised measure. In the same way there is a measurable function $G\colon
W\to(0,1]$ such that $R^G$ is strictly isomorphic to the special flow under the constant function $1$ over the restriction of $R_B$ to a
conull subset $B_1$ of $B$. The two restrictions are isomorphic modulo null sets for the normalised measures, by
{prf:ref}`prop-restriction-to-a-conull-invariant-set` and {prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`. By
{prf:ref}`prop-suspensions-of-isomorphic-automorphisms` the special flows under the constant function $1$ over them are strictly isomorphic.
So $S^F$ is strictly isomorphic to $R^G$, for the measures $\widehat\nu^F$ and $\widehat\kappa^G$. The flow $S^F$ is ergodic by
{prf:ref}`thm-ergodicity-of-special-flows`, and $S$ and $R$ are cross-sections of it.
:::

A product of two special flows has two sections that one sees at once: the points at which the first coordinate is at the bottom of its
column, and the points at which the second one is.

:::{prf:corollary} Two cross-sections of a product of special flows
:label: cor-cross-sections-of-a-product-of-special-flows

Let $S$ and $R$ be measurable automorphisms of the probability spaces $(Y,\nu)$ and $(W,\kappa)$ that preserve the measures, and let
$f\colon Y\to(0,\infty)$ and $g\colon W\to(0,\infty)$ be measurable functions with finite integrals. Suppose that the flow $\varphi$ with
the time maps $S^f_t\times R^g_t$ on $Y^f\times W^g$ is ergodic for $\widehat\nu^f\otimes\widehat\kappa^g$. Then the maps

$$
P(y,z)=\big(S(y),R^g_{f(y)}(z)\big)\ \text{ on }Y\times W^g,\qquad Q(z,w)=\big(S^f_{g(w)}(z),R(w)\big)\ \text{ on }Y^f\times W
$$

are ergodic for $\nu\otimes\widehat\kappa^g$ and for $\widehat\nu^f\otimes\kappa$ respectively. Both are cross-sections of $\varphi$, and
they are Kakutani equivalent. In particular, if $g$ is constant with the value $1$, then $Q=S^f_1\times R$.
:::

:::{prf:proof}
By {prf:ref}`prop-products-of-special-flows-with-flows` for $\psi=R^g$ the flow $\varphi$ is strictly isomorphic to the special flow over
$P$ under the function $(y,z)\mapsto f(y)$, whose integral is $\int f\,d\nu$. The measure $\nu^f\otimes\widehat\kappa^g$ corresponds to
$\nu\otimes\widehat\kappa^g$ on the base, and division by $\int f\,d\nu$ gives the normalised measures. By
{prf:ref}`prop-strict-isomorphisms-of-flows`(1) and {prf:ref}`thm-ergodicity-of-special-flows`(2) the map $P$ is ergodic. So $P$ is a
cross-section of $\varphi$. If the two factors are exchanged, the same argument shows that $(w,z)\mapsto(R(w),S^f_{g(w)}(z))$ is an ergodic
cross-section, and this is $Q$ up to the order of the coordinates. The last statements follow from
{prf:ref}`prop-two-cross-sections-of-a-flow` and from the formula for $Q$.
:::

:::{prf:proposition} Return of a time map to a strip
:label: prop-return-of-a-time-map-to-a-strip

Let $S$ be a measurable automorphism of a probability space $(Y,\nu)$ that preserves $\nu$, let $\tau>0$, and let $f\colon
Y\to[\tau,\infty)$ be measurable with $\int f\,d\nu<\infty$. Let $T=S^f_\tau$ be the time map of the special flow for the time $\tau$, and
let $A=Y\times[0,\tau)\subseteq Y^f$.

1. For $(y,s)\in A$ the return time to $A$ under $T$ is $N=\lceil(f(y)-s)/\tau\rceil$, and the induced map satisfies

   $$
     T_A(y,s)=\big(S(y),\,s-f(y)+N\tau\big).
   $$

   So if $[0,\tau)$ is identified with the group $\mathbb{R}/\tau\mathbb{Z}$, then the restriction of $T_A$ to $A$ is the map

   $$
     U(y,s)=\big(S(y),\,s-f(y)\bmod\tau\big)\qquad\text{on }Y\times(\mathbb{R}/\tau\mathbb{Z}).
   $$

   The map $U$ is a measurable automorphism, and it preserves $\nu\otimes\lambda_\tau$, where $\lambda_\tau$ is the Haar probability measure
   of $\mathbb{R}/\tau\mathbb{Z}$.
1. If $T$ is ergodic for $\widehat\nu^f$, then $U$ is ergodic for $\nu\otimes\lambda_\tau$, and $T$ and $U$ are Kakutani equivalent.
1. If $Y=Y'\times W$ and $S=S'\times R$ with maps $S'$ of $Y'$ and $R$ of $W$, and if $f(y',w)$ depends only on $w$, then $U=S'\times U'$
   with $U'(w,s)=(R(w),\,s-f(w)\bmod\tau)$ on $W\times(\mathbb{R}/\tau\mathbb{Z})$.
:::

:::{prf:proof}
*(1).* Since $f\geq\tau$, we have $Y_\infty=Y$. Let $(y,s)\in A$. As $f(y)-s>0$, the integer $N$ is at least $1$, and it is the least
integer $n$ with $s+n\tau\geq f(y)$. For $1\leq n<N$ we have $T^n(y,s)=S^f_{n\tau}(y,s)=(y,s+n\tau)$, and this point is not in $A$, because
$s+n\tau\geq\tau$. The number $s'=s+N\tau-f(y)$ satisfies $0\leq s'<\tau\leq f(S(y))$. So $T^N(y,s)=(S(y),s')$, and this point belongs to
$A$. The map $U$ is bijective with the measurable inverse $(y,s)\mapsto(S^{-1}(y),s+f(S^{-1}(y))\bmod\tau)$, and it preserves
$\nu\otimes\lambda_\tau$ by {prf:ref}`prop-skew-products`.

*(2).* We have $\widehat\nu^f(A)=\tau/\int f\,d\nu>0$, and the normalised restriction of $\widehat\nu^f$ to $A$ corresponds to
$\nu\otimes\lambda_\tau$. So $U$ is ergodic by {prf:ref}`cor-induced-maps-of-ergodic-maps`. The map $U$ is the map that $U$ itself induces
on the whole space. So the sets $A$ and $Y\times(\mathbb{R}/\tau\mathbb{Z})$ show that $T$ and $U$ are Kakutani equivalent.

*(3).* This is the formula for $U$.
:::

(sec-time-changes-of-measurable-flows)=
## Time changes

:::{prf:definition} Time change of a flow
:label: def-time-change-of-a-flow

Let $\varphi$ be a measurable flow on a measurable space $X$ that preserves a probability measure $\mu$. A measurable flow $\psi$ on $X$
that preserves a probability measure $\mu'$ is a *time change* of $\varphi$ if $\mu'$ is equivalent to $\mu$ and there are a conull
measurable set $X_0\subseteq X$ that is invariant under $\varphi$ and under $\psi$ and a measurable function $\kappa\colon\mathbb{R}\times
X_0\to\mathbb{R}$ such that for every $x\in X_0$ the function $t\mapsto\kappa(t,x)$ is an increasing bijection from $\mathbb{R}$ onto
$\mathbb{R}$ with $\kappa(0,x)=0$, and

$$
\varphi_t(x)=\psi_{\kappa(t,x)}(x)\qquad(t\in\mathbb{R}).
$$

Two measurable flows on probability spaces that preserve the measures are *isomorphic up to a time change* if the second one is strictly
isomorphic to a time change of the first one.
:::

The number $\kappa(t,x)$ is the time that $\psi$ needs to go from $x$ to $\varphi_t(x)$. On $X_0$ the two flows have the same orbits, and
they run through them in the same direction. If $X$ is a standard Borel space and $\psi_t(x)\neq x$ for all $x\in X_0$ and $t\neq0$, then
the measurability of $\kappa$ is a consequence of the other conditions: the map $(x,t)\mapsto(x,\psi_t(x))$ on $X_0\times\mathbb{R}$ is
injective, and so its inverse is measurable on its image, by {prf:ref}`thm-lusin-souslin`. The time change of a continuously differentiable
flow with a given speed (compare {prf:ref}`prop-time-change-of-a-flow`) satisfies the equation of the definition, and $\kappa(t,x)$ is then
the integral of the reciprocal of the speed along the orbit.

:::{prf:proposition} Rules for time changes
:label: prop-rules-for-time-changes

All flows in this proposition are measurable flows on probability spaces that preserve the measures.

1. If $\psi$ is a time change of $\varphi$, then $\varphi$ is a time change of $\psi$. If moreover $\chi$ is a time change of $\psi$, then
   $\chi$ is a time change of $\varphi$.
1. Let $\psi$ be a time change of $\varphi$. Then $\varphi$ is ergodic if and only if $\psi$ is.
1. Let $\psi$ be a time change of $\varphi$, and let $\theta$ be a strict isomorphism from $\varphi$ to a flow $\varphi'$. Then there are a
   time change $\psi'$ of $\varphi'$ and a conull invariant measurable set on which $\theta$ is a strict isomorphism from $\psi$ to $\psi'$.
1. Being isomorphic up to a time change is an equivalence relation.
:::

:::{prf:proof}
*(1).* Let $\psi$, $X_0$, and $\kappa$ be as in {prf:ref}`def-time-change-of-a-flow`, and let $\beta(\cdot,x)$ be the inverse of the
function $\kappa(\cdot,x)$. For $c\in\mathbb{R}$ we have $\beta(u,x)\leq c$ if and only if $u\leq\kappa(c,x)$. So $\beta$ is measurable, and
$\psi_u(x)=\varphi_{\beta(u,x)}(x)$ for $x\in X_0$. Hence $\varphi$ is a time change of $\psi$. Let $\chi$ be a time change of $\psi$ with
the set $X'_0$ and the function $\kappa'$. The set $X_0\cap X'_0$ is conull. It is invariant under the three flows, because on $X_0$ the
orbits of $\varphi$ and $\psi$ agree, and on $X'_0$ those of $\psi$ and $\chi$ agree. On it
$\varphi_t(x)=\psi_{\kappa(t,x)}(x)=\chi_{\kappa'(\kappa(t,x),x)}(x)$, and the function $\kappa'(\kappa(t,x),x)$ has the required
properties. The invariant probability measures of $\varphi$ and $\chi$ are equivalent.

*(2).* By {prf:ref}`cor-ergodicity-and-invariant-sets-for-actions`(b) a flow is ergodic if and only if every invariant measurable set is
null or conull. If $E$ is an invariant measurable set for one of the flows, then $E\cap X_0$ is invariant for the other one, and it is equal
to $E$ up to a null set of the two equivalent measures.

*(3).* Let $\theta\colon X_1\to X'_1$. The conull set $X_2=X_0\cap X_1$ is invariant under $\varphi$, and so it is invariant under $\psi$.
The set $X'_2=\theta(X_2)$ is measurable, conull, and invariant under $\varphi'$. Let $\psi'_t=\theta\circ\psi_t\circ\theta^{-1}$ on $X'_2$,
and $\psi'_t=\varphi'_t$ outside $X'_2$. This is a measurable flow. It preserves the image under $\theta$ of the restriction to $X_2$ of the
invariant measure of $\psi$, and this image is equivalent to the invariant measure of $\varphi'$. For $x'\in X'_2$ we have
$\varphi'_t(x')=\psi'_{\kappa(t,\theta^{-1}(x'))}(x')$. So $\psi'$ is a time change of $\varphi'$, and $\theta$ is a strict isomorphism from
$\psi$ to $\psi'$ on $X_2$.

*(4).* The relation is reflexive. Let $\varphi'$ be strictly isomorphic to a time change $\psi$ of $\varphi$. By (1) $\varphi$ is a time
change of $\psi$, and by (3), for a strict isomorphism from $\psi$ to $\varphi'$, it is strictly isomorphic to a time change of $\varphi'$.
So the relation is symmetric. Let moreover $\varphi''$ be strictly isomorphic to a time change $\psi'$ of $\varphi'$. By (3), for a strict
isomorphism from $\varphi'$ to $\psi$, the flow $\psi'$ is strictly isomorphic to a time change of $\psi$, and this is a time change of
$\varphi$ by (1). So $\varphi''$ is strictly isomorphic to a time change of $\varphi$.
:::

:::{prf:proposition} Time change by a density
:label: prop-time-change-by-a-density

Let $\varphi$ be a measurable flow on a probability space $(X,\mu)$ that preserves $\mu$, and let $p\colon X\to(0,\infty)$ be measurable
with $m=\int p\,d\mu<\infty$. For $x\in X$ and $t\in\mathbb{R}$ let

$$
\alpha(t,x)=\int_0^tp(\varphi_s(x))\,ds .
$$

1. There is a conull measurable set $X_0\subseteq X$, invariant under $\varphi$, such that for every $x\in X_0$ the function
   $\alpha(\cdot,x)$ has finite values and is an increasing bijection from $\mathbb{R}$ onto $\mathbb{R}$. Let $\beta(\cdot,x)$ be its
   inverse, let $\psi_u(x)=\varphi_{\beta(u,x)}(x)$ for $x\in X_0$, and let $\psi_u(x)=\varphi_u(x)$ for $x\notin X_0$. This defines a
   measurable flow $\psi$ on $X$ that preserves the probability measure $\frac1mp\mu$, and $\psi$ is a time change of $\varphi$ with
   $\kappa=\alpha$. It is called the time change of $\varphi$ *by the density* $p$.
1. Let $\varphi$ be the special flow $S^f$, for the measure $\mu=\widehat\nu^f$, where $S$ is a measurable automorphism that preserves the
   probability measure $\nu$ on $Y$ and $\int f\,d\nu<\infty$. Let $g(y)=\int_0^{f(y)}p(y,s)\,ds$. This is finite for almost every $y\in Y$,
   and we let $g(y)=1$ for the other points. Then $\int g\,d\nu=\int p\,d\nu^f$, and the time change of $S^f$ by the density $p$ is strictly
   isomorphic to the special flow $S^g$, for the measure $\widehat\nu^g$, by the map $(y,s)\mapsto\big(y,\int_0^sp(y,r)\,dr\big)$.
1. Let $S$ be a measurable automorphism that preserves the probability measure $\nu$ on $Y$, and let $f$ and $g$ be measurable functions
   $Y\to(0,\infty)$ with finite integrals. The time change of $S^f$ by the density $p(y,s)=g(y)/f(y)$ is strictly isomorphic to $S^g$, for
   the measures $\widehat\nu^f$ and $\widehat\nu^g$. So $S^f$ and $S^g$ are isomorphic up to a time change.
:::

:::{prf:proof}
*(1). The set $X_0$ and the flow.* For $n\geq1$ we have $\int\int_{-n}^np(\varphi_s(x))\,ds\,d\mu(x)=2nm<\infty$, and so for almost every
$x$ all the numbers $\alpha(t,x)$ are finite. {prf:ref}`lem-divergence-of-sums-of-a-positive-function`, for the maps $\varphi_1$ and
$\varphi_{-1}$ and the function $x\mapsto\int_0^1\min\{1,p(\varphi_s(x))\}\,ds>0$, shows that $\alpha(t,x)\to\infty$ as $t\to\infty$ and
$\alpha(t,x)\to-\infty$ as $t\to-\infty$ for almost every $x$. Let $X_0$ be the set of all $x$ with these properties. For $x\in X_0$ the
function $\alpha(\cdot,x)$ is continuous, and it is strictly increasing, because $p>0$. The function $\alpha$ is measurable by
{prf:ref}`lem-measures-of-sections`. Hence $X_0$ is measurable. From

$$
\alpha(s+t,x)=\alpha(s,x)+\alpha(t,\varphi_s(x))
$$ (eq-cocycle-of-a-time-change)

we see that $X_0$ is invariant. The function $\beta$ is measurable on $\mathbb{R}\times X_0$, because $\beta(u,x)\leq c$ if and only if
$u\leq\alpha(c,x)$. For $x\in X_0$ and $u,v\in\mathbb{R}$ let $s=\beta(u,x)$ and $t=\beta(v,\varphi_s(x))$. By
{eq}`eq-cocycle-of-a-time-change` we have $\alpha(s+t,x)=u+v$, and hence
$\psi_{u+v}(x)=\varphi_{s+t}(x)=\varphi_t(\varphi_s(x))=\psi_v(\psi_u(x))$. So $\psi$ is a measurable flow. By definition
$\varphi_t(x)=\psi_{\alpha(t,x)}(x)$ for $x\in X_0$.

*The invariant measure.* The measure $p\mu$ is equivalent to $\mu$, because $p>0$ ({prf:ref}`prop-rules-for-densities`(2)). For $x\in X_0$
the continuous increasing bijection $\alpha(\cdot,x)$ takes the measure with the density $t\mapsto p(\varphi_t(x))$ on $\mathbb{R}$ to
$\lambda$, because both measures have the value $\alpha(t_2,x)-\alpha(t_1,x)$ on the image of $(t_1,t_2]$. So for every measurable function
$k\colon\mathbb{R}\to[0,\infty]$

$$
\int k(u)\,du=\int k(\alpha(t,x))\,p(\varphi_t(x))\,dt .
$$ (eq-substitution-along-an-orbit)

Let $h\colon X_0\times\mathbb{R}\to[0,\infty]$ be measurable. We use {eq}`eq-substitution-along-an-orbit` for $k(u)=h(\psi_u(x),u)$, then
the invariance of $\mu$ under $\varphi_t$ for each $t$, and then the equation $\alpha(t,\varphi_{-t}(x))=-\alpha(-t,x)$, which follows from
{eq}`eq-cocycle-of-a-time-change`, and obtain

$$
\begin{aligned}
\int\int h(\psi_u(x),u)\,du\,d\mu(x)&=\int\int h(\varphi_t(x),\alpha(t,x))\,p(\varphi_t(x))\,d\mu(x)\,dt\\
&=\int\int h(x,\alpha(t,\varphi_{-t}(x)))\,p(x)\,d\mu(x)\,dt\\
&=\int p(x)\int h(x,-\alpha(t,x))\,dt\,d\mu(x).
\end{aligned}
$$

In the last step $t$ was replaced by $-t$. By {eq}`eq-substitution-along-an-orbit` for $k(u)=h(x,-u)/p(\psi_u(x))$ the inner integral in the
last line is equal to $\int h(x,-u)\,p(\psi_u(x))^{-1}\,du$. Let $E\subseteq X_0$ be measurable, and let $l\colon\mathbb{R}\to[0,\infty)$ be
measurable. For $h(x,u)=1_E(x)\,l(u)\,p(\psi_{-u}(x))$ we have

$$
h(\psi_u(x),u)=1_E(\psi_u(x))\,l(u)\,p(x)\qquad\text{and}\qquad h(x,-u)\,p(\psi_u(x))^{-1}=1_E(x)\,l(-u).
$$

So

$$
\int l(u)\,(p\mu)(\psi_u^{-1}(E))\,du=\int_Ep\,d\mu\int l(-u)\,du=(p\mu)(E)\int l(u)\,du .
$$

Since $l$ is arbitrary and $p\mu$ is finite, this shows that the function $e_E(u)=(p\mu)(\psi_u^{-1}(E))$ is equal to $(p\mu)(E)$ for almost
every $u$. This holds for every measurable set $E\subseteq X_0$. Let $v\in\mathbb{R}$, and let $E'=\psi_v^{-1}(E)$, which is a subset of
$X_0$. For every $u$ we have $e_E(v+u)=(p\mu)(\psi_u^{-1}(E'))=e_{E'}(u)$. For almost every $u$ the left-hand side is $(p\mu)(E)$ and the
right-hand side is $(p\mu)(E')$. So $(p\mu)(\psi_v^{-1}(E))=(p\mu)(E)$ for every $v\in\mathbb{R}$. Hence $\psi$ preserves $\frac1mp\mu$, and
it is a time change of $\varphi$ with $\kappa=\alpha$.

*(2).* By {prf:ref}`thm-tonelli` we have $\int_Y\int_0^{f(y)}p(y,s)\,ds\,d\nu(y)=\int p\,d\nu^f<\infty$, so that the inner integral is
finite for almost every $y$. By {prf:ref}`lem-divergence-of-sums-of-a-positive-function` the sets $Y_\infty$ for $f$ and for $g$ are conull.
So by {prf:ref}`thm-ergodicity-of-special-flows`(1) there is a conull measurable set $Y_1\subseteq Y$ with $S(Y_1)=Y_1$ that is contained in
both sets, for which the set of the points of $Y^f$ above $Y_1$ is contained in $X_0$, and such that $g(y)=\int_0^{f(y)}p(y,s)\,ds$ for
$y\in Y_1$. For $y\in Y_1$ and $t\in\mathbb{R}$ let $\alpha_y(t)=\alpha(t,(y,0))$. For $0\leq t\leq f(y)$ this is $\int_0^tp(y,r)\,dr$, and
$\alpha_y(f(y))=g(y)$. Since $S^f_{f_n(y)}(y,0)=(S^n(y),0)$, equation {eq}`eq-cocycle-of-a-time-change` gives

$$
\alpha_y(f_n(y)+t)=\alpha_y(f_n(y))+\alpha_{S^n(y)}(t),\qquad\alpha_y(f_n(y))=g_n(y)\qquad(n\in\mathbb{Z},\ t\in\mathbb{R}).
$$

The map $\Xi(y,s)=(y,\alpha_y(s))$ is a bijection from the set of the points of $Y^f$ above $Y_1$ onto the set of the points of $Y^g$ above
$Y_1$. Its inverse $(y,u)\mapsto(y,\beta(u,(y,0)))$ is measurable. Let $u\in\mathbb{R}$ and $t=\beta(u,(y,0))$, and let $n$ be the integer
with $f_n(y)\leq t<f_{n+1}(y)$. Then $g_n(y)\leq u<g_{n+1}(y)$, and

$$
\begin{aligned}
\Xi(\psi_u(y,0))=\Xi(S^f_t(y,0))&=\big(S^n(y),\alpha_{S^n(y)}(t-f_n(y))\big)\\
&=\big(S^n(y),u-g_n(y)\big)=S^g_u(y,0).
\end{aligned}
$$

Every point above $Y_1$ has the form $\psi_v(y,0)$ with $y\in Y_1$, and $\Xi(\psi_u(\psi_v(y,0)))=S^g_{u+v}(y,0)=S^g_u(\Xi(\psi_v(y,0)))$.
So $\Xi$ commutes with the flows. For fixed $y\in Y_1$ the map $\alpha_y$ takes the measure with the density $p(y,\cdot)$ on $[0,f(y))$ to
$\lambda$ on $[0,g(y))$, as in {eq}`eq-substitution-along-an-orbit`. By {prf:ref}`thm-tonelli`, the map $\Xi$ takes the restriction of
$p\nu^f$ to that of $\nu^g$. The invariant probability measure of $\psi$ is the normalised measure $p\nu^f$, and it is taken to
$\widehat\nu^g$.

*(3).* For $p(y,s)=g(y)/f(y)$ we have $\int_0^{f(y)}p(y,s)\,ds=g(y)$ and $\int p\,d\nu^f=\int g\,d\nu<\infty$. So this is a case of (2).
:::

:::{prf:example} Time changes of linear flows
:label: ex-time-changes-of-linear-flows

Let $\alpha\in\mathbb{R}^d$, let $\varphi$ be the linear flow on $\mathbb{T}^{d+1}$ with the velocity $(\alpha,1)$, and let
$p\colon\mathbb{T}^{d+1}\to(0,\infty)$ be measurable with a finite integral for the Haar measure. By
{prf:ref}`ex-special-flows-over-simple-maps`(3) the map $\Phi(x,s)=(x+\pi(s\alpha),s+\mathbb{Z})$ on $\mathbb{T}^d\times[0,1)$ takes the
special flow over the translation $R(x)=x+\pi(\alpha)$ under the constant function $1$ to $\varphi$. So the time change of $\varphi$ by the
density $p$ corresponds to the time change of this special flow by the density $p\circ\Phi$. By {prf:ref}`prop-time-change-by-a-density`(2)
it is strictly isomorphic to the special flow over $R$ under the function

$$
f(x)=\int_0^1p\big(x+\pi(s\alpha),\,s+\mathbb{Z}\big)\,ds,
$$

for the normalised measure. The strict isomorphism takes the point $\Phi(x,s)$ to $\big(x,\int_0^sp(\Phi(x,r))\,dr\big)$. The same
computation applies to a product with another automorphism: if $S$ is a measurable automorphism of a probability space $(Y,\nu)$ that
preserves $\nu$, then the time change of the special flow over $S\times R$ under the constant function $1$ by the density $(y,x,s)\mapsto
p(\Phi(x,s))$ is strictly isomorphic to the special flow over $S\times R$ under $(y,x)\mapsto f(x)$.
:::

:::{prf:theorem} Kakutani's theorem on time changes
:label: thm-cross-sections-and-time-changes

Let $\varphi$ be an ergodic measurable flow on a probability space $(X,\mu)$ that has a cross-section $S$.

1. The map $S$ is a cross-section of every time change of $\varphi$. Every time change of $\varphi$ is strictly isomorphic to a time change
   of $\varphi$ by a density.
1. Let $\varphi'$ be an ergodic measurable flow on a probability space that has a cross-section $S'$. The flows $\varphi$ and $\varphi'$ are
   isomorphic up to a time change if and only if $S$ and $S'$ are Kakutani equivalent.
:::

:::{prf:proof}
*(1).* Let $S$ be ergodic for the probability measure $\nu$ on $Y$, let $\theta$ be a strict isomorphism from $\varphi$ to $S^f$ with the
measure $\widehat\nu^f$, and let $\psi$ be a time change of $\varphi$, with the invariant measure $\mu'$, the set $X_0$, and the function
$\kappa$. By {prf:ref}`lem-divergence-of-sums-of-a-positive-function` and {prf:ref}`thm-ergodicity-of-special-flows`(1) there is a conull
measurable set $Y_1\subseteq Y_\infty$ with $S(Y_1)=Y_1$ such that the set $X_1$ of the points that $\theta$ maps to points of $Y^f$ above
$Y_1$ is contained in $X_0$; it is conull and invariant under $\varphi$ and $\psi$. By {prf:ref}`thm-special-representation-by-a-section`(3)
the set $C=\theta^{-1}(Y_1\times\{0\})$ is a measurable section of the restriction of $\varphi$ to $X_1$, its return map corresponds to the
restriction of $S$ to $Y_1$, and its transverse measure $\mu_C$ corresponds to the multiple $(\int f\,d\nu)^{-1}\nu_{Y_1}$ of $\nu_{Y_1}$.

The set $C$ is also a measurable section of the restriction of $\psi$ to $X_1$. Indeed, the visiting times of $x\in X_1$ to $C$ under $\psi$
are the numbers $\kappa(t,x)$ for the visiting times $t$ under $\varphi$. As $\kappa(\cdot,x)$ is an increasing bijection of $\mathbb{R}$,
and hence a homeomorphism, these numbers are unbounded above and below and have no accumulation point. The time since the last visit is
$-\kappa(-a_C(x),x)$, which is a measurable function of $x$. The return map of $C$ is the same for $\varphi$ and for $\psi$, because the
visits have the same order. Let $\mu'_C$ be the transverse measure of $C$ for $\psi$ and $\mu'$. It is a $\sigma$-finite measure that is
preserved by the return map $S_C$. Let $B\subseteq C$ be a measurable set with $\mu_C(B)=0$. The set $B_1=\bigcup_{n\in\mathbb{Z}}S_C^n(B)$
is a null set of $\mu_C$, and the set $K$ of all points of $X_1$ whose orbit meets $B$ consists of the points $\varphi_s(x)$ with $x\in B_1$
and $0\leq s<f_C(x)$. So $K$ is measurable and $\mu(K)=0$, hence $\mu'(K)=0$. The set $K$ is also the set of the points whose orbit under
$\psi$ meets $B$, and therefore $\mu'_C(B)=0$. So $\mu'_C\ll\mu_C$. The measure $\mu_C$ is finite, and $S_C$ is ergodic for it. By
{prf:ref}`thm-invariant-measures-absolutely-continuous-to-ergodic` there is $c\in[0,\infty]$ with $\mu'_C=c\mu_C$. As $\mu'_C$ is
$\sigma$-finite and not $0$, we have $0<c<\infty$.

By {prf:ref}`thm-special-representation-by-a-section` the flow $\psi$ is strictly isomorphic to the special flow over $S_C$ under the return
time for $\psi$, whose integral for $\mu'_C$ is $1$. We carry this function over to $Y_1$ and extend it by $1$ to a measurable function
$g\colon Y\to(0,\infty)$. Then $\int g\,d\nu<\infty$, and $\psi$ is strictly isomorphic to $S^g$ for the measure $\widehat\nu^g$. The flow
$\psi$ is ergodic by {prf:ref}`prop-rules-for-time-changes`(2), and so $S$ is a cross-section of $\psi$. By
{prf:ref}`prop-time-change-by-a-density`(3), the flow $S^g$ is strictly isomorphic to the time change of $S^f$ by the density $g(y)/f(y)$.
If $p\colon X\to(0,\infty)$ is a measurable function that is equal on $X_1$ to the composite of $\theta$ with this density, then $\theta$
takes the integrals of $p$ along the orbits of $\varphi$ to those of the density along the orbits of $S^f$. So the time change of $\varphi$
by the density $p$ is strictly isomorphic to $S^g$, and hence to $\psi$.

*(2).* Let $\varphi'$ be strictly isomorphic to a time change $\psi$ of $\varphi$. By (1) $S$ is a cross-section of $\psi$, and so it is a
cross-section of $\varphi'$. Hence $S$ and $S'$ are two cross-sections of $\varphi'$, and they are Kakutani equivalent by
{prf:ref}`prop-two-cross-sections-of-a-flow`. Let conversely $S$ and $S'$ be Kakutani equivalent. By the same proposition they are
cross-sections of one ergodic flow $\chi$. So $\varphi$ and $\chi$ are strictly isomorphic to special flows over the same map $S$, for the
same probability measure and under two functions with finite integrals. By {prf:ref}`prop-time-change-by-a-density`(3) and
{prf:ref}`prop-rules-for-time-changes`(4) they are isomorphic up to a time change. In the same way $\chi$ and $\varphi'$ are isomorphic up
to a time change, and hence so are $\varphi$ and $\varphi'$.
:::

:::{prf:corollary} Flows and the reversed time
:label: cor-reversed-flows-and-cross-sections

Let $\varphi$ be an ergodic measurable flow on a probability space that has a cross-section $S$.

1. The map $S^{-1}$ is a cross-section of the reversed flow of $\varphi$. So $\varphi$ is isomorphic up to a time change to its reversed
   flow if and only if $S$ and $S^{-1}$ are Kakutani equivalent.
1. If $\varphi$ is a special flow over $S$ under a constant function, and if $S$ and $S^{-1}$ are isomorphic modulo null sets, then
   $\varphi$ is strictly isomorphic to its reversed flow.
:::

:::{prf:proof}
If $\varphi$ is strictly isomorphic to $S^f$, then its reversed flow is strictly isomorphic to the special flow over $S^{-1}$ under $f$, for
the same measure, by {prf:ref}`prop-reversal-of-special-flows`, whose hypothesis holds by
{prf:ref}`lem-divergence-of-sums-of-a-positive-function`. The map $S^{-1}$ is ergodic for the same measure as $S$. This gives the first
statement of (1), and the second one follows from {prf:ref}`thm-cross-sections-and-time-changes`(2). In (2) the special flows over $S$ and
over $S^{-1}$ under the same constant function are strictly isomorphic by {prf:ref}`prop-suspensions-of-isomorphic-automorphisms`.
:::

The last theorem describes the flows that are isomorphic up to a time change without mentioning a time change or a section. It speaks of a
map between the spaces that is defined only up to null sets, and it needs no regularity of this map along the orbits.

:::{prf:theorem} Criterion for isomorphism up to a time change
:label: thm-criterion-for-isomorphism-up-to-a-time-change

Let $\varphi$ and $\varphi'$ be measurable flows on the standard Borel spaces $X$ and $X'$ that are ergodic for the probability measures
$\mu$ and $\mu'$. The following are equivalent:

- (a) $\varphi$ and $\varphi'$ are isomorphic up to a time change;
- (b) there are conull measurable sets $X_1\subseteq X$ and $X'_1\subseteq X'$ and a bijection $\theta\colon X_1\to X'_1$ such that $\theta$
  and $\theta^{-1}$ are measurable, a measurable set $B\subseteq X_1$ is a null set of $\mu$ if and only if $\theta(B)$ is a null set of
  $\mu'$, and

  $$
    \begin{aligned}
    \theta(\varphi_t(x))&\in\{\varphi'_s(\theta(x)):s>0\}&&\text{for almost every }(x,t)\in X\times(0,\infty),\\
    \theta^{-1}(\varphi'_t(x'))&\in\{\varphi_s(\theta^{-1}(x')):s>0\}&&\text{for almost every }(x',t)\in X'\times(0,\infty).
    \end{aligned}
  $$ (eq-orbits-in-the-order-of-time)

  Here almost every refers to $\mu\otimes\lambda$ and to $\mu'\otimes\lambda$, and the conditions include that $\theta$ is defined at $x$
  and at $\varphi_t(x)$ and that $\theta^{-1}$ is defined at $x'$ and at $\varphi'_t(x')$.
:::

:::{prf:proof}
*(a) implies (b).* Let $\theta\colon X_1\to X'_1$ be a strict isomorphism from a time change $\psi$ of $\varphi$ to $\varphi'$, and let
$X_0$ and $\kappa$ be as in {prf:ref}`def-time-change-of-a-flow`. We may assume that $X_1\subseteq X_0$. The invariant measure of $\psi$ is
equivalent to $\mu$, and $\theta$ takes it to $\mu'$. So $\theta$ satisfies the condition on null sets. For $x\in X_1$ and $t>0$ we have
$\theta(\varphi_t(x))=\theta(\psi_{\kappa(t,x)}(x))=\varphi'_{\kappa(t,x)}(\theta(x))$, and $\kappa(t,x)>0$. For $x'\in X'_1$,
$x=\theta^{-1}(x')$, and $t>0$ we have $\theta^{-1}(\varphi'_t(x'))=\psi_t(x)=\varphi_s(x)$ with $\kappa(s,x)=t$, and so $s>0$.

*(b) implies (a), if one of the flows has a conull orbit.* The condition (b) is symmetric in the two flows, and so is (a) by
{prf:ref}`prop-rules-for-time-changes`(4). So let $\varphi$ be in the case (b) of {prf:ref}`lem-periodic-points-of-ergodic-flows`, and let
$O$ be the conull orbit. If $O=\{x\}$, then $x\in X_1$, and the condition on null sets shows that $\{\theta(x)\}$ is conull for $\mu'$. As
the time maps of $\varphi'$ preserve $\mu'$, they fix $\theta(x)$, and $\{x\}\to\{\theta(x)\}$ is a strict isomorphism from $\varphi$ to
$\varphi'$. Let now $t\mapsto\varphi_t(x)$ have the period $c>0$ on $O$. By the first condition we may choose $x\in O\cap X_1$ such that
$\theta(\varphi_t(x))$ belongs to the orbit $O'$ of $\theta(x)$ for almost every $t>0$. By the lemma this means that $\theta(z)\in O'$ for
almost every $z\in O$. Suppose that $\varphi'$ is in the case (a) of the lemma. Then $O'$ is contained in a null set $N'$ of $\mu'$, namely
in $O'$ itself or in the complement of the conull invariant set of the lemma. So $\theta^{-1}(N'\cap X'_1)$ would be conull and a null set.
Hence $\varphi'$ has a conull orbit too. It is not a fixed point, because then $\mu$ would have an atom, by the condition on null sets, and
the points of $O$ are null sets. So by the lemma both flows are strictly isomorphic to flows as in
{prf:ref}`ex-special-flows-over-simple-maps`(1), which are special flows over the identity map of a space with one point under constant
functions. By {prf:ref}`prop-time-change-by-a-density`(3) and {prf:ref}`prop-rules-for-time-changes`(4) they are isomorphic up to a time
change.

*(b) implies (a) in the other case: preparations.* Now both flows are in the case (a) of the lemma. We replace $X$ and $X'$ by the conull
invariant sets of the lemma, which are standard Borel spaces ({prf:ref}`cor-borel-subspace-standard`), and we make $X_1$ and $X'_1$ smaller
accordingly. The conditions in (b) remain valid. So $\varphi_t(x)\neq x$ and $\varphi'_t(x')\neq x'$ for all $x\in X$, $x'\in X'$, and
$t\neq0$. The map $(x',s)\mapsto(x',\varphi'_s(x'))$ from $X'\times\mathbb{R}$ to $X'\times X'$ is injective and measurable. By
{prf:ref}`thm-lusin-souslin` its image $\mathcal{E}'$, which is the set of the pairs of points on one orbit, is measurable, and so is the
function $\sigma\colon\mathcal{E}'\to\mathbb{R}$ with $\sigma(x',\varphi'_s(x'))=s$. We have
$\sigma(z_1,z_2)+\sigma(z_2,z_3)=\sigma(z_1,z_3)$ for points $z_1,z_2,z_3$ of one orbit. In the same way the set $\mathcal{E}\subseteq
X\times X$ of the pairs of points on one orbit of $\varphi$ is measurable.

Let $x\in X$, and let $u\neq v$ be real numbers. We say that $(u,v)$ is *good* for $x$ if $\varphi_u(x)$ and $\varphi_v(x)$ belong to $X_1$,
their images under $\theta$ lie on one orbit of $\varphi'$, and $\sigma\big(\theta(\varphi_u(x)),\theta(\varphi_v(x))\big)$ has the same
sign as $v-u$. The set of the triples $(x,u,v)$ for which $(u,v)$ is good for $x$ is measurable. If $(u,v)$ is good for $x$, then so is
$(v,u)$. The pair $(u,v)$ is good for $\varphi_s(x)$ if and only if $(s+u,s+v)$ is good for $x$. By {eq}`eq-orbits-in-the-order-of-time` the
pair $(0,t)$ is good for $x$ for almost every $(x,t)$ with $t>0$. Since $\varphi_u$ preserves $\mu$, for every $u$ the pair $(u,u+t)$ is
good for $x$ for almost every such $(x,t)$. So almost every triple $(x,u,v)$ has the property that $(u,v)$ is good for $x$. Let $X_2$ be the
set of the $x\in X$ such that almost every pair $(u,v)$ is good for $x$. This set is measurable ({prf:ref}`lem-measures-of-sections`),
conull, and invariant under $\varphi$.

Let $G$ be the set of the $x\in X_1\cap X_2$ such that $(0,v)$ is good for $x$ for almost every $v\in\mathbb{R}$. For $x\in X_2$ let

$$
R_x=\{u\in\mathbb{R}:\varphi_u(x)\in G\},
$$

which is the set of the $u$ with $\varphi_u(x)\in X_1$ such that $(u,v)$ is good for $x$ for almost every $v$. So $\mathbb{R}\setminus R_x$
is a null set for every $x\in X_2$. It follows that $\mu(G)=\int_0^1\mu(\varphi_u^{-1}(G))\,du=1$. If $u<u'$ are elements of $R_x$, we
choose $v\in(u,u')$ such that $(u,v)$ and $(u',v)$ are good for $x$. Then the points $\theta(\varphi_u(x))$, $\theta(\varphi_v(x))$, and
$\theta(\varphi_{u'}(x))$ lie on one orbit, and the additivity of $\sigma$ shows that $(u,u')$ is good for $x$. So for $x\in X_2$ the points
$\theta(\varphi_u(x))$ with $u\in R_x$ lie on one orbit of $\varphi'$, and the function

$$
g_x(u,u')=\sigma\big(\theta(\varphi_u(x)),\theta(\varphi_{u'}(x))\big)\qquad(u,u'\in R_x)
$$

is strictly increasing in $u'$ and satisfies $g_x(u,u')+g_x(u',u'')=g_x(u,u'')$.

*The range of $g_x$.* Let $P$ be the set of the $x'\in X'_1$ such that for almost every $v\in\mathbb{R}$ the point $\varphi'_v(x')$ belongs
to $\theta(G)$ and $\theta^{-1}(\varphi'_v(x'))$ lies on the orbit of $\theta^{-1}(x')$. This set is measurable, because $\mathcal{E}$ is
measurable. It is conull. Indeed, $\theta(G)$ is conull, and so the first condition holds for almost every $(x',v)$. For $v>0$ the second
condition holds for almost every $(x',v)$ by {eq}`eq-orbits-in-the-order-of-time`. For $v=-t$ with $t>0$ it says, with
$y'=\varphi'_{-t}(x')$, that $\theta^{-1}(\varphi'_t(y'))$ and $\theta^{-1}(y')$ lie on one orbit. This holds for almost every $(y',t)$, and
hence for almost every $(x',t)$, because $\varphi'_t$ preserves $\mu'$. Let

$$
X_3=\{x\in X_2:\varphi_u(x)\in G\text{ and }\theta(\varphi_u(x))\in P\text{ for almost every }u\in\mathbb{R}\}.
$$

This is a measurable, conull, and invariant subset of $X$. Let $x\in X_3$. We choose $u\in R_x$ with $x'=\theta(\varphi_u(x))\in P$. For
almost every $v\in\mathbb{R}$ the point $\varphi'_v(x')$ is equal to $\theta(z)$ with a point $z\in G$ on the orbit of $\varphi_u(x)$, so
that $z=\varphi_{u'}(x)$ with $u'\in R_x$ and $v=g_x(u,u')$. So the range of $g_x(u,\cdot)$ has a complement of measure $0$. By additivity
this holds for every $u\in R_x$. Let

$$
\hat g_x(u,w)=\sup\{g_x(u,r):r\in R_x,\ r<w\}\qquad(u\in R_x,\ w\in\mathbb{R}).
$$

The set $R_x$ and the range of $g_x(u,\cdot)$ are dense in $\mathbb{R}$, because their complements are null sets. As $g_x(u,\cdot)$ is
strictly increasing on $R_x$, the supremum is finite, the function $\hat g_x(u,\cdot)$ is strictly increasing on $\mathbb{R}$, and it
extends $g_x(u,\cdot)$, since a value $g_x(u,w)$ greater than the supremum would leave a gap in the range. Its range is dense, and so it has
no jumps. Hence $\hat g_x(u,\cdot)$ is an increasing bijection from $\mathbb{R}$ onto $\mathbb{R}$. By additivity

$$
\hat g_x(u',w)=\hat g_x(u,w)-g_x(u,u')\qquad(u,u'\in R_x,\ w\in\mathbb{R}).
$$ (eq-change-of-the-base-point)

*The corrected map.* For $x\in X_3$ let

$$
h(x)=\varphi'_{\hat g_x(u,0)}\big(\theta(\varphi_u(x))\big)\qquad\text{with }u\in R_x .
$$

Since $\theta(\varphi_{u'}(x))=\varphi'_{g_x(u,u')}(\theta(\varphi_u(x)))$, equation {eq}`eq-change-of-the-base-point` shows that $h(x)$
does not depend on $u$. If $x\in G\cap X_3$, we may take $u=0$, and $\hat g_x(0,0)=g_x(0,0)=0$. So $h=\theta$ on the conull set $G\cap X_3$.
Let $s\in\mathbb{R}$. We have $R_{\varphi_s(x)}=R_x-s$ and $g_{\varphi_s(x)}(u-s,u'-s)=g_x(u,u')$, and hence $\hat
g_{\varphi_s(x)}(u-s,0)=\hat g_x(u,s)$. Therefore

$$
h(\varphi_s(x))=\varphi'_{\hat g_x(u,s)}\big(\theta(\varphi_u(x))\big)=\varphi'_{\kappa(s,x)}(h(x)),\qquad\kappa(s,x)=\hat g_x(u,s)-\hat g_x(u,0).
$$ (eq-corrected-map-along-an-orbit)

By {eq}`eq-change-of-the-base-point` the number $\kappa(s,x)$ does not depend on $u\in R_x$. The function $\kappa(\cdot,x)$ is an increasing
bijection from $\mathbb{R}$ onto $\mathbb{R}$, and $\kappa(0,x)=0$.

The map $h$ is measurable. For $x\in X_3$, $u\in R_x$, and $c\in\mathbb{R}$ we have $\hat g_x(u,0)>c$ if and only if the set of the $r\in
R_x$ with $r<0$ and $g_x(u,r)>c$ is not empty, and then it contains all the numbers $r'\in R_x$ with $r<r'<0$ for one of its elements $r$,
and so it has positive measure. By {prf:ref}`lem-measures-of-sections`, the number $\hat g_x(u,0)$ is a measurable function of $(x,u)$ on
the measurable set of the pairs with $x\in X_3$ and $u\in R_x$. For a measurable set $B\subseteq X'$ we have $h(x)\in B$ if and only if the
set of the $u\in R_x$ with $\varphi'_{\hat g_x(u,0)}(\theta(\varphi_u(x)))\in B$ has positive measure. So $h^{-1}(B)$ is measurable by the
same lemma. Since $\kappa(s,x)=\sigma(h(x),h(\varphi_s(x)))$, the function $\kappa$ is measurable as well.

The map $h$ is injective. Let $h(x)=h(z)$ with $x,z\in X_3$. If $z=\varphi_s(x)$, then $\kappa(s,x)=0$ by
{eq}`eq-corrected-map-along-an-orbit`, and so $s=0$ and $z=x$. Suppose that $x$ and $z$ lie on different orbits. For almost every
$v\in\mathbb{R}$ the point $\varphi'_v(h(x))$ has the form $\theta(\varphi_{u'}(x))$ with $u'\in R_x$, because the range of $g_x(u,\cdot)$
has a complement of measure $0$. In the same way $\varphi'_v(h(z))$ has the form $\theta(\varphi_{w'}(z))$ with $w'\in R_z$ for almost every
$v$. Since $h(x)=h(z)$ and $\theta$ is injective, the orbits of $x$ and $z$ meet, a contradiction.

*Conclusion.* By {prf:ref}`thm-lusin-souslin` the set $X'_3=h(X_3)$ is measurable, and the inverse of the bijection $h\colon X_3\to X'_3$ is
measurable. By {eq}`eq-corrected-map-along-an-orbit` $X'_3$ is invariant under $\varphi'$. It contains the conull set $\theta(G\cap X_3)$.
So $X'_3$ is conull, and the set $h(X_3\setminus G)=X'_3\setminus\theta(G\cap X_3)$ is a null set. As $h=\theta$ on $G\cap X_3$, a
measurable set $B\subseteq X_3$ is a null set of $\mu$ if and only if $h(B)$ is a null set of $\mu'$. Let $\psi_t=h^{-1}\circ\varphi'_t\circ
h$ on $X_3$ and $\psi_t=\varphi_t$ on $X\setminus X_3$. This is a measurable flow on $X$. It preserves the image of the restriction of
$\mu'$ to $X'_3$ under $h^{-1}$, which is a probability measure that is equivalent to $\mu$. By {eq}`eq-corrected-map-along-an-orbit` we
have $\varphi_s(x)=\psi_{\kappa(s,x)}(x)$ for $x\in X_3$ and $s\in\mathbb{R}$. So $\psi$ is a time change of $\varphi$, and $h$ is a strict
isomorphism from $\psi$ to $\varphi'$.
:::

The conditions in (b) depend only on the class of $\theta$ up to equality almost everywhere. If $X=X'$ and $\mu=\mu'$, then the maps
$\theta$ of the theorem represent the elements of the group of the nonsingular automorphisms of $(X,\mu)$ (compare
{prf:ref}`def-nonsingular-automorphism-group`). So the theorem describes the pairs of ergodic flows on $(X,\mu)$ that are isomorphic up to a
time change by the existence of an element of this group with {eq}`eq-orbits-in-the-order-of-time`.

% history

In his work of 1932 on the operator method in classical mechanics, von Neumann looked for ergodic flows with a purely continuous spectrum,
and he considered flows under a function over a rotation of the unit interval, for functions with values between two positive constants (p.
636 of {cite}`vonNeumann1932Operatorenmethode`). He showed that the eigenfunctions of these flows are the products of the functions
$e^{i\omega s}$ of the height with the solutions of equation {eq}`eq-eigenvalue-equation` on the base (pp. 636–638 of
{cite}`vonNeumann1932Operatorenmethode`). Ambrose put an arbitrary invertible measure-preserving transformation in the place of the
rotation, and proved in 1941 that every measurable, ergodic flow on a finite and complete measure space is isomorphic to such a flow, if
some measurable set is neither a null set nor the complement of one (pp. 723–725 of {cite}`Ambrose1941`). Ambrose and Kakutani extended the
theorem in 1942 to flows that need not be ergodic, under conditions of separability (p. 25 of {cite}`AmbroseKakutani1942`). Cornfeld and
Sinai trace the idea back to Poincaré's first return map for the transversals of a vector field (p. 26 of {cite}`CornfeldSinai1989`).

Kakutani's note of 1943 on induced transformations speaks of the flow built under a ceiling function, and remarks that it is ergodic if and
only if the transformation of the base is (pp. 639–640 of {cite}`Kakutani1943`). Its main theorem says that two ergodic transformations are
equivalent if and only if the flows that are built over them under integrable functions are the same up to isomorphism; it is stated without
a proof (p. 640 of {cite}`Kakutani1943`). The note also restates in this language a conjecture that it attributes to E. Hopf, that one can
obtain a flow with continuous spectrum by changing the velocity of a flow on each trajectory (p. 641 of {cite}`Kakutani1943`). The
equivalence of the note is the relation of {prf:ref}`def-kakutani-equivalence`, up to the normalisation of the measures. Kakutani also put
forward the conjecture, which he thought bold, that any two ergodic transformations are equivalent (p. 639 of {cite}`Kakutani1943`). This is
not the case. Gerber and Kunde report that three classes were once thought possible, those of zero, of finite positive, and of infinite
entropy, and that Feldman found at least two classes for each of these conditions on the entropy (p. 529 of {cite}`GerberKunde2025`).

In the survey of Cornfeld and Sinai, special flows are defined over automorphisms of Lebesgue spaces, and the theorem of Ambrose and
Kakutani is stated for all flows on a Lebesgue space whose fixed points form a null set (Definition 4.3 and Theorem 4.2, p. 26 of
{cite}`CornfeldSinai1989`). In the same volume, Kakutani's theorem has the form that two ergodic automorphisms are the base automorphisms of
two special representations of one flow if and only if they are equivalent (Theorem 5.1, p. 52 of {cite}`CornfeldSinai1989Entropy`). Wagh
proved in 1988 a version without a measure: for every jointly measurable flow without fixed points on a standard Borel space there is a
Borel set that every orbit meets in a non-empty, discrete set of times, and the flow is isomorphic to a flow built under a function (Theorem
1, p. 102, its corollary, p. 105, and Remark 1, p. 107 of {cite}`Wagh1988`). The set is found there by means of the averages of an indicator
function along the orbits, a method that the article says is adapted from Ambrose (p. 102 of {cite}`Wagh1988`). The proof of
{prf:ref}`thm-ambrose-representation-theorem` uses the same averages. The lecture notes of Fisher and Hasselblatt prove the representation
theorem (Theorem 3.6.2, pp. 177–182 of {cite}`FisherHasselblatt2018`). They define the time change of a flow by a density, with its
invariant measure (Proposition 3.5.3 and Theorem 3.5.4, pp. 175–176 of {cite}`FisherHasselblatt2018`), and the equivalence of flows up to
time changes that are smooth along the orbits, which they call monotone or Kakutani equivalence (Definition 3.1.23, p. 144 of
{cite}`FisherHasselblatt2018`), and they note that suspensions are not weakly mixing (Proposition 3.4.9, p. 164 of
{cite}`FisherHasselblatt2018`).

Gerber and Kunde proved that the set of the pairs of Kakutani equivalent ergodic automorphisms is a complete analytic set, and hence not a
Borel set (p. 530 of {cite}`GerberKunde2025`). By Kakutani's theorem on time changes it follows that ergodic flows cannot be classified up
to time changes in a Borel way. Their article describes a reparametrisation of a flow by a measurable family of orientation-preserving
homeomorphisms of $\mathbb{R}$, one for each point (p. 529 of {cite}`GerberKunde2025`). {prf:ref}`def-time-change-of-a-flow` follows this
description, with an explicit condition on the invariant measures.

A preprint of Lupini, which has not been refereed, applies these notions to real-analytic diffeomorphisms of the five-dimensional torus. The
comparison of the two sections of a product flow, which is carried out there for a hyperbolic automorphism of the two-dimensional torus, is
the model of {prf:ref}`lem-two-sections-of-one-flow` and {prf:ref}`cor-cross-sections-of-a-product-of-special-flows`, and the eigenfunctions
of a special flow over this automorphism are determined there, as in {prf:ref}`thm-eigenvalues-of-special-flows` (Section 6.2, p. 26 of
{cite}`LupiniFiveTorus2026`). The return of a time map to a strip above the base, the remark on the direction of time for an even function,
and the passage from a special flow to a flow on a torus by a density are in the same preprint (Sections 7.2 and 7.3, pp. 28–30 of
{cite}`LupiniFiveTorus2026`). The criterion of {prf:ref}`thm-criterion-for-isomorphism-up-to-a-time-change` is proved there for the flows of
ergodic, divergence-free vector fields on the three-dimensional torus, where it serves to show that the set of the pairs of such flows that
are isomorphic up to a time change is analytic (Section 8, pp. 32–33 of {cite}`LupiniFiveTorus2026`). The proof on this page is written for
all ergodic flows on standard Borel spaces, those with a conull orbit included.
