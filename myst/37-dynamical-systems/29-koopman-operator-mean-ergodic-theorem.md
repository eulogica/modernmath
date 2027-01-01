(sec-koopman-operator-mean-ergodic-theorem)=
# The Koopman operator and the mean ergodic theorem

The Koopman operator of a map $T$ of a measure space is the linear operator that takes a function $f$ on the space to the function
$f\circ T$. If $T$ preserves the measure, then this operator does not change the norms of the Lebesgue spaces, and the mean ergodic theorem
says that the averages $\frac1n(f+f\circ T+\dots+f\circ T^{n-1})$ of a square integrable function converge in $L^2$ to the orthogonal
projection of $f$ onto the space of the invariant functions. For example, let $T$ be a permutation of a finite set with the uniform measure.
The averages then converge to the function that has at each point the mean value of $f$ over the cycle of the point. In general the cycles
are replaced by the $\sigma$-algebra of the invariant sets: if the measure is finite, the limit is the conditional expectation of $f$ given
this $\sigma$-algebra.

This page contains, as its main results, the mean ergodic theorem in $L^2$ for an arbitrary invariant measure
({prf:ref}`thm-mean-ergodic-theorem-for-maps`); the description of the limit as a conditional expectation
({prf:ref}`thm-mean-ergodic-theorem-conditional-expectation`); the mean ergodic theorem in $L^p$ for a finite measure and functions with
values in a Banach space ({prf:ref}`thm-mean-ergodic-theorem-in-lebesgue-spaces`), with the case of ergodic maps
({prf:ref}`thm-mean-ergodic-theorem-for-ergodic-maps`); the characterisation of ergodicity by averages
({prf:ref}`thm-ergodicity-and-averages`); Khintchine's recurrence theorem ({prf:ref}`thm-khintchine-recurrence`); and the theorems that the
eigenfunctions of an ergodic map have constant modulus ({prf:ref}`thm-eigenfunctions-of-ergodic-maps`) and that its eigenvalues form a group
if the measure is finite and not zero ({prf:ref}`thm-group-of-eigenvalues`).

It also contains the definition of the Koopman operator ({prf:ref}`def-koopman-operator`) and its rules
({prf:ref}`prop-rules-for-the-koopman-operator`); the $\sigma$-algebra of the invariant sets ({prf:ref}`def-invariant-sigma-algebra`) and
the functions that are measurable for it ({prf:ref}`prop-functions-measurable-for-invariant-sets`); the theorem that a function which is
invariant almost everywhere is equal almost everywhere to an invariant function ({prf:ref}`thm-almost-invariant-functions`); the fixed
vectors of the Koopman operator ({prf:ref}`prop-fixed-space-of-the-koopman-operator`); the condition under which the averages for an
infinite measure converge in $L^1$ ({prf:ref}`prop-convergence-in-l1-for-infinite-measures`); eigenvalues and eigenfunctions
({prf:ref}`def-eigenfunction-of-a-map` and {prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`); the averages
$\frac1n\sum_{k<n}c^{-k}\,f\circ T^k$ of a square integrable function $f$, where $c$ is a number of modulus $1$
({prf:ref}`prop-averages-with-a-factor`); and examples on the circle and on the line ({prf:ref}`ex-eigenvalues-on-the-circle` and
{prf:ref}`ex-limits-of-the-mean-ergodic-theorem`).

**Conventions.** The conventions are those of [](#sec-birkhoff-sums). In particular $\mathbb{N}=\{0,1,2,\dots\}$, $\mathbb{K}$ is
$\mathbb{R}$ or $\mathbb{C}$, and $S_nf$ and $A_nf$ are the Birkhoff sums and averages of a function $f$ under the map that is considered
({prf:ref}`def-birkhoff-sum`). A function from $X$ to a metric space is called measurable for a $\sigma$-algebra $\mathcal{G}$ on $X$, or
$\mathcal{G}$-measurable, if it is strongly measurable as a function on the measurable space $(X,\mathcal{G})$
({prf:ref}`def-strongly-measurable-map`); for functions with values in a separable space, such as $\mathbb{K}$, this is the usual
measurability. Conditional expectations $\mathbb{E}(f\mid\mathcal{G})$ are as in {prf:ref}`def-conditional-expectation-random-variable`;
they are defined if the measure is $\sigma$-finite on $\mathcal{G}$, and this is always so for a finite measure. Quasi-ergodic and ergodic
maps, invariant and almost invariant sets, and conull sets are as in {prf:ref}`def-ergodic-map`.

(sec-ko-definition)=
## The Koopman operator

:::{prf:definition} Koopman operator
:label: def-koopman-operator

Let $(X,\mathcal{A},\mu)$ be a measure space, let $T\colon X\to X$ be nonsingular for $\mu$, and let $L^0(\mu)$ be the space of the
measurable functions $X\to\mathbb{K}$, where functions that are equal almost everywhere are identified. The *Koopman operator* of $T$ is the
map $U_T\colon L^0(\mu)\to L^0(\mu)$ with $U_Tf=f\circ T$. If $T$ preserves $\mu$, then the linear isometries $f\mapsto f\circ T$ of the
spaces $L^p(\mu)$ with $0<p\leq\infty$, and of the spaces $L^p(\mu;V)$ with $1\leq p\leq\infty$ and a normed space $V$, are also called
Koopman operators and denoted by $U_T$.
:::

The function $f\circ T$ is defined up to equality almost everywhere because $T$ is nonsingular ({prf:ref}`prop-nonsingular-maps`(2)). The
statements on isometries are {prf:ref}`prop-invariant-measures-and-integrals`(2) and {prf:ref}`prop-integrals-of-birkhoff-averages`(2).

:::{prf:proposition} Rules for the Koopman operator
:label: prop-rules-for-the-koopman-operator

Let $(X,\mathcal{A},\mu)$ be a measure space, let $S,T\colon X\to X$ be nonsingular for $\mu$, and let $f,g\in L^0(\mu)$.

1. The map $U_T$ is linear, and it satisfies $U_T1=1$, $U_T(fg)=(U_Tf)(U_Tg)$, $U_T\overline f=\overline{U_Tf}$, and $U_T|f|=|U_Tf|$. If $f$
   and $g$ are real and $f\leq g$ almost everywhere, then $U_Tf\leq U_Tg$ almost everywhere.
1. The Koopman operator of the identity map is the identity. We have $U_{S\circ T}=U_T\,U_S$, and $U_T^n=U_{T^n}$ for every
   $n\in\mathbb{N}$.
:::

:::{prf:proof}
(1) The value of each of the functions in question at $x$ is computed from the values of $f$ and $g$ at $T(x)$. If $f(y)\leq g(y)$ for all
$y$ outside a null set $N$, then $f(T(x))\leq g(T(x))$ for all $x$ outside the null set $T^{-1}(N)$.

(2) The maps $S\circ T$ and $T^n$ are nonsingular ({prf:ref}`prop-nonsingular-maps`(1)), and $f\circ(S\circ T)=(f\circ S)\circ T$. The last
statement follows by induction.
:::

By definition a function $f$ is fixed by $U_T$ if and only if $f\circ T=f$ almost everywhere.

(sec-ko-invariant-sets)=
## Invariant sets and invariant functions

The limits in the ergodic theorems are invariant functions. These functions can be described by the invariant sets.

:::{prf:definition} The sigma-algebra of invariant sets
:label: def-invariant-sigma-algebra

Let $(X,\mathcal{A})$ be a measurable space, and let $T\colon X\to X$ be a measurable map. The *$\sigma$-algebra of the invariant sets* of
$T$ is $\mathcal{I}_T=\{A\in\mathcal{A}:T^{-1}(A)=A\}$.
:::

:::{prf:proposition} Functions that are measurable for the invariant sets
:label: prop-functions-measurable-for-invariant-sets

Let $(X,\mathcal{A})$ be a measurable space, and let $T\colon X\to X$ be a measurable map.

1. The family $\mathcal{I}_T$ is a $\sigma$-algebra on $X$, and $\mathcal{I}_T\subseteq\mathcal{I}_{T^n}$ for every $n\in\mathbb{N}$.
1. Let $Z$ be a measurable space in which every set with one element is measurable. A map $g\colon X\to Z$ is measurable from
   $(X,\mathcal{I}_T)$ to $Z$ if and only if it is measurable from $(X,\mathcal{A})$ to $Z$ and $g\circ T=g$.
1. Let $S\colon Y\to Y$ be a measurable map of a measurable space, and let $h\colon X\to Y$ be a measurable map with $h\circ T=S\circ h$.
   Then $h^{-1}(B)\in\mathcal{I}_T$ for every $B\in\mathcal{I}_S$.
:::

:::{prf:proof}
(1) Preimages commute with complements and with countable unions, and $T^{-1}(X)=X$. If $T^{-1}(A)=A$, then $T^{-n}(A)=A$ by induction.

(2) Let $g$ be measurable for $\mathcal{A}$ and let $g\circ T=g$. For a measurable set $B\subseteq Z$ we have
$T^{-1}(g^{-1}(B))=(g\circ T)^{-1}(B)=g^{-1}(B)$, and so $g^{-1}(B)\in\mathcal{I}_T$. Conversely let $g$ be measurable for $\mathcal{I}_T$,
and let $x\in X$. The set $A=g^{-1}(\{g(x)\})$ is in $\mathcal{I}_T$ and contains $x$. So $x\in T^{-1}(A)$, that is, $g(T(x))=g(x)$.

(3) We have $T^{-1}(h^{-1}(B))=h^{-1}(S^{-1}(B))=h^{-1}(B)$.
:::

For an element of $L^0(\mu)$ the equation $f\circ T=f$ has a meaning only up to a null set. By the following theorem every solution is the
class of a function that satisfies the equation at every point.

:::{prf:theorem} Functions that are invariant almost everywhere
:label: thm-almost-invariant-functions

Let $(X,\mathcal{A},\mu)$ be a measure space, let $T\colon X\to X$ be nonsingular for $\mu$, and let $E$ be a metric space.

1. A function $g\colon X\to E$ is $\mathcal{I}_T$-measurable if and only if it is $\mathcal{A}$-measurable and $g\circ T=g$.
1. Let $f\colon X\to E$ be almost everywhere strongly measurable. Then $f\circ T=f$ almost everywhere if and only if there is an
   $\mathcal{I}_T$-measurable function $g\colon X\to E$ with $g=f$ almost everywhere.
:::

:::{prf:proof}
(1) A function is strongly measurable if and only if it is measurable and its range is separable
({prf:ref}`thm-strongly-measurable-separable-range`(1)). The sets with one element are Borel sets of $E$. So the claim follows from
{prf:ref}`prop-functions-measurable-for-invariant-sets`(2).

(2) If $g$ is $\mathcal{I}_T$-measurable and equal to $f$ almost everywhere, then $f\circ T=g\circ T=g=f$ almost everywhere by
{prf:ref}`prop-nonsingular-maps`(2) and by (1).

Conversely let $f\circ T=f$ almost everywhere. We may assume that $X$ is not empty. Let $h\colon X\to E$ be an $\mathcal{A}$-measurable
function with $h=f$ almost everywhere, and let $e$ be a point of $E$. Then $h\circ T=h$ almost everywhere, and hence
$h\circ T^{n+1}=h\circ T^n$ almost everywhere for every $n\in\mathbb{N}$, by {prf:ref}`prop-nonsingular-maps`(2). Let

$$
C=\bigcup_{m\in\mathbb{N}}\ \bigcap_{n\geq m}\{x\in X:h(T^{n+1}(x))=h(T^n(x))\}
$$

be the set of the points $x$ for which the sequence $h(x),h(T(x)),h(T^2(x)),\dots$ is constant from some index on. It is measurable by
{prf:ref}`prop-coincidence-and-convergence-sets`(1), and $T^{-1}(C)=C$, because the sequence of $T(x)$ is that of $x$ without its first
term. For $x\in C$ let $g(x)$ be the final value of the sequence, and let $g(x)=e$ for $x\in X\setminus C$. Then $g\circ T=g$. The function
$g$ is the limit of the $\mathcal{A}$-measurable functions that are equal to $h\circ T^n$ on $C$ and to $e$ on $X\setminus C$, and so it is
$\mathcal{A}$-measurable ({prf:ref}`prop-rules-for-strongly-measurable-maps`(1), (2), and (4)). By (1) it is $\mathcal{I}_T$-measurable.
Almost every $x\in X$ satisfies $h(T^n(x))=h(x)$ for every $n$ ({prf:ref}`prop-negligible-sets`(1)), and for these $x$ we have $x\in C$ and
$g(x)=h(x)$. So $g=h=f$ almost everywhere.
:::

For the function $f=1_A$ of an almost invariant set $A$ this is the statement of {prf:ref}`thm-almost-invariant-sets` that $A$ is equal
almost everywhere to a set in $\mathcal{I}_T$.

:::{prf:proposition} The fixed vectors of the Koopman operator
:label: prop-fixed-space-of-the-koopman-operator

Let $T\colon X\to X$ preserve the measure $\mu$ of a measure space $(X,\mathcal{A},\mu)$, let $V$ be a normed space, and let
$1\leq p\leq\infty$. The set

$$
F=\{f\in L^p(\mu;V):f\circ T=f\text{ almost everywhere}\}
$$

is a closed linear subspace of $L^p(\mu;V)$. It consists of the elements of $L^p(\mu;V)$ whose class contains an $\mathcal{I}_T$-measurable
function. If $f\in F$, then $f\circ T^n=f$ almost everywhere for every $n\in\mathbb{N}$.
:::

:::{prf:proof}
The Koopman operator $U_T$ is a linear isometry of $L^p(\mu;V)$ by {prf:ref}`prop-integrals-of-birkhoff-averages`(2). So $F$ is the kernel
of the continuous linear map $U_T-1$, and it is contained in the kernel of $U_T^n-1$. The second statement is
{prf:ref}`thm-almost-invariant-functions`(2).
:::

If $V$ is a Banach space and $\mu$ is $\sigma$-finite on $\mathcal{I}_T$, then $F$ can be identified with the space
$L^p(\mu|_{\mathcal{I}_T};V)$ of functions on the measurable space $(X,\mathcal{I}_T)$; compare
{prf:ref}`thm-conditional-expectation-projection`(1). For an infinite measure this condition is restrictive. If $T$ is ergodic and $X$ is a
countable union of sets in $\mathcal{I}_T$ of finite measure, then these sets are null or conull, not all of them are null unless
$\mu(X)=0$, and so $\mu(X)<\infty$. Hence the infinite measure of an ergodic map is never $\sigma$-finite on $\mathcal{I}_T$.

(sec-ko-mean-ergodic-theorem)=
## The mean ergodic theorem

:::{prf:theorem} Mean ergodic theorem for measure-preserving maps
:label: thm-mean-ergodic-theorem-for-maps

Let $T\colon X\to X$ preserve the measure $\mu$ of a measure space $(X,\mathcal{A},\mu)$, and let $P$ be the orthogonal projection of the
Hilbert space $L^2(\mu)$ onto the closed subspace of the functions $g$ with $g\circ T=g$ almost everywhere. For every $f\in L^2(\mu)$ we
have

$$
\Big\|\frac1n\sum_{k=0}^{n-1}f\circ T^k-Pf\Big\|_2\to0\qquad\text{as }n\to\infty .
$$
:::

:::{prf:proof}
The Koopman operator $U_T$ is a linear isometry of $L^2(\mu)$, its fixed vectors are the functions $g$ in the theorem, and $A_nf$ represents
$\frac1n\sum_{k<n}U_T^kf$ ({prf:ref}`prop-integrals-of-birkhoff-averages`(2)). So the claim is the mean ergodic theorem for contractions of
a Hilbert space ({prf:ref}`thm-mean-ergodic-hilbert`).
:::

The measure is arbitrary here. If $\mu$ is infinite and $T$ is ergodic, then an invariant function in $L^2(\mu)$ is constant almost
everywhere, and so it is $0$. In this case $\|A_nf\|_2\to0$ for every $f\in L^2(\mu)$.

:::{prf:theorem} The limit as a conditional expectation
:label: thm-mean-ergodic-theorem-conditional-expectation

Let $T\colon X\to X$ preserve the measure $\mu$ of a measure space $(X,\mathcal{A},\mu)$, let $\mu$ be $\sigma$-finite on $\mathcal{I}_T$,
and let $f\colon X\to\mathbb{R}$ belong to $L^1(\mu)\cap L^2(\mu)$. Then $\mathbb{E}(f\mid\mathcal{I}_T)$ is the orthogonal projection of
$f$ onto the subspace of the functions $g$ in the real Hilbert space $L^2(\mu)$ with $g\circ T=g$ almost everywhere, and

$$
\big\|A_nf-\mathbb{E}(f\mid\mathcal{I}_T)\big\|_2\to0\qquad\text{as }n\to\infty .
$$
:::

:::{prf:proof}
By {prf:ref}`thm-conditional-expectation-projection`(2) the conditional expectation is the orthogonal projection of $f$ onto the subspace of
the elements of $L^2(\mu)$ whose class contains an $\mathcal{I}_T$-measurable function. By
{prf:ref}`prop-fixed-space-of-the-koopman-operator` this is the subspace of the functions $g$ with $g\circ T=g$ almost everywhere. The
second statement is {prf:ref}`thm-mean-ergodic-theorem-for-maps`.
:::

For complex functions the same follows by taking real and imaginary parts.

:::{prf:theorem} Mean ergodic theorem in Lebesgue spaces
:label: thm-mean-ergodic-theorem-in-lebesgue-spaces

Let $\mu$ be a finite measure on a measurable space $(X,\mathcal{A})$, let $T\colon X\to X$ preserve $\mu$, let $V$ be a Banach space, let
$1\leq p<\infty$, and let $f\in L^p(\mu;V)$. Then

$$
\big\|A_nf-\mathbb{E}(f\mid\mathcal{I}_T)\big\|_p\to0\qquad\text{as }n\to\infty .
$$
:::

:::{prf:proof}
Since $\mu$ is finite, $L^p(\mu;V)\subseteq L^1(\mu;V)$ by {prf:ref}`prop-comparison-of-exponents`(1), and conditional expectations given
$\mathcal{I}_T$ are defined. Let $D$ be the set of the functions $f\in L^p(\mu;V)$ for which the theorem holds. It is a linear subspace. We
show that it is closed. Let $f\in L^p(\mu;V)$ and $g\in D$. The maps $f\mapsto A_nf$ and $f\mapsto\mathbb{E}(f\mid\mathcal{I}_T)$ do not
increase the norm of $L^p(\mu;V)$, by {prf:ref}`prop-integrals-of-birkhoff-averages`(2) and {prf:ref}`cor-contraction-in-lebesgue-spaces`.
Therefore

$$
\big\|A_nf-\mathbb{E}(f\mid\mathcal{I}_T)\big\|_p\leq2\|f-g\|_p+\big\|A_ng-\mathbb{E}(g\mid\mathcal{I}_T)\big\|_p ,
$$

and the upper limit of the left side is at most $2\|f-g\|_p$. If $f$ is in the closure of $D$, this number can be made arbitrarily small.

Let $A\in\mathcal{A}$, let $v\in V$, and let $h_n=|A_n1_A-\mathbb{E}(1_A\mid\mathcal{I}_T)|$. By
{prf:ref}`thm-mean-ergodic-theorem-conditional-expectation` we have $\|h_n\|_2\to0$. Since $0\leq A_n1_A\leq1$ and
$0\leq\mathbb{E}(1_A\mid\mathcal{I}_T)\leq1$ almost everywhere ({prf:ref}`prop-rules-for-conditional-expectations`(1) and (2)), we have
$h_n\leq1$ almost everywhere. If $p\geq2$, then $\int h_n^p\,d\mu\leq\int h_n^2\,d\mu\to0$, and if $p<2$, then
$\|h_n\|_p\leq\mu(X)^{\frac1p-\frac12}\|h_n\|_2\to0$ by {prf:ref}`prop-comparison-of-exponents`(1). Now $A_n(1_Av)=(A_n1_A)v$, and
$\mathbb{E}(1_Av\mid\mathcal{I}_T)=\mathbb{E}(1_A\mid\mathcal{I}_T)\,v$ by {prf:ref}`prop-rules-for-conditional-expectations`(3) for the
operator $t\mapsto tv$. So $1_Av\in D$. The linear combinations of these functions are dense in $L^p(\mu;V)$ ({prf:ref}`thm-bochner-lp`(2)),
and so $D=L^p(\mu;V)$.
:::

For $p=\infty$ the averages need not converge, and for an infinite measure they need not converge in $L^1$, even if they converge uniformly
({prf:ref}`ex-limits-of-the-mean-ergodic-theorem`). For $\sigma$-finite measures the following proposition says when they converge in $L^1$.

:::{prf:proposition} Convergence in $L^1$ for infinite measures
:label: prop-convergence-in-l1-for-infinite-measures

Let $\mu$ be a $\sigma$-finite measure on a measurable space $(X,\mathcal{A})$, and let $T\colon X\to X$ preserve $\mu$. The following are
equivalent:

- (a) $\mu$ is $\sigma$-finite on $\mathcal{I}_T$, that is, $X$ is the union of countably many sets in $\mathcal{I}_T$ of finite measure;
- (b) for every $f\in L^1(\mu)$ the averages $A_nf$ converge in $L^1(\mu)$ as $n\to\infty$.

If they hold, then $\big\|A_nf-\mathbb{E}(f\mid\mathcal{I}_T)\big\|_1\to0$ as $n\to\infty$ for every Banach space $V$ and every
$f\in L^1(\mu;V)$.
:::

:::{prf:proof}
Let (a) hold, let $f\in L^1(\mu;V)$, and let $g=\mathbb{E}(f\mid\mathcal{I}_T)$. There are sets $C_1\subseteq C_2\subseteq\cdots$ in
$\mathcal{I}_T$ of finite measure with the union $X$. Let $C$ be one of them, let $D=X\setminus C$, and let $\mu|_C$ be the restriction of
$\mu$ to $C$, that is, the finite measure $A\mapsto\mu(A\cap C)$ on $X$. Since $T^{-1}(C)=C$, we have
$\mu|_C(T^{-1}(A))=\mu(T^{-1}(A\cap C))=\mu|_C(A)$ for every $A\in\mathcal{A}$, and so $T$ preserves $\mu|_C$. For $G\in\mathcal{I}_T$ we
have $G\cap C\in\mathcal{I}_T$ and hence $\int_Gg\,d\mu|_C=\int_{G\cap C}g\,d\mu=\int_{G\cap C}f\,d\mu=\int_Gf\,d\mu|_C$; for values in $V$
the first and the last equation follow from the case of simple functions, by {prf:ref}`def-bochner-integral`. So $g$ is also a conditional
expectation of $f$ given $\mathcal{I}_T$ for the measure $\mu|_C$, and $\int_C\|A_nf-g\|\,d\mu\to0$ by
{prf:ref}`thm-mean-ergodic-theorem-in-lebesgue-spaces`.

On $D$ we use only bounds. Since $T^{-1}(D)=D$, we have $1_D\,(\|f\|\circ T^k)=(1_D\|f\|)\circ T^k$, and therefore

$$
\int_D\|A_nf\|\,d\mu\leq\frac1n\sum_{k=0}^{n-1}\int(1_D\|f\|)\circ T^k\,d\mu=\int_D\|f\|\,d\mu .
$$

Moreover $\int_D\|g\|\,d\mu\leq\int_D\mathbb{E}(\|f\|\mid\mathcal{I}_T)\,d\mu=\int_D\|f\|\,d\mu$ by
{prf:ref}`thm-existence-of-conditional-expectations`(2). So the upper limit of $\|A_nf-g\|_1$ is at most $2\int_{X\setminus C_m}\|f\|\,d\mu$
for every $m$, and this number converges to $0$ as $m\to\infty$ by dominated convergence ({prf:ref}`thm-dominated-convergence`). This proves
the last statement, and it contains (b).

Let (b) hold. Since $\mu$ is $\sigma$-finite, there is an integrable function $h\colon X\to(0,1]$
({prf:ref}`prop-strictly-positive-integrable-function`). Let $g$ be the limit of the averages $A_nh$ in $L^1(\mu)$. Since the composition
with $T$ is an isometry of $L^1(\mu)$ ({prf:ref}`prop-integrals-of-birkhoff-averages`(2)), we have $(A_nh)\circ T\to g\circ T$ in
$L^1(\mu)$. The norm of $(A_nh)\circ T-A_nh=\frac1n(h\circ T^n-h)$ is at most $\frac2n\|h\|_1$, and so $g\circ T=g$ almost everywhere. By
{prf:ref}`thm-almost-invariant-functions`(2) we may take $g$ to be $\mathcal{I}_T$-measurable, and also $g\geq0$, because $A_nh\geq0$ for
every $n$. For $B\in\mathcal{I}_T$ we have $\int_BA_nh\,d\mu=\int_Bh\,d\mu$ for every $n$, as above for the set $D$, and so
$\int_Bg\,d\mu=\int_Bh\,d\mu$. For $B=\{x\in X:g(x)=0\}$ it follows that $\int_Bh\,d\mu=0$. Since $h>0$, the set $B$ is a null set. The sets
$\{x\in X:g(x)>\frac1k\}$ with $k\geq1$ belong to $\mathcal{I}_T$, they have finite measure because $g$ is integrable
({prf:ref}`prop-markov-inequality`(1)), and their union with $B$ is $X$. This proves (a).
:::

An ergodic map with an infinite measure does not satisfy (a), as was shown after {prf:ref}`prop-fixed-space-of-the-koopman-operator`. So for
such a map and a $\sigma$-finite measure there is an integrable function whose averages do not converge in $L^1$. The hypothesis that $\mu$
is $\sigma$-finite is needed for the implication from (b) to (a): for the identity map of an uncountable set with counting measure, (b)
holds and (a) does not.

(sec-ko-ergodic-maps)=
## Ergodic maps

:::{prf:theorem} Mean ergodic theorem for ergodic maps
:label: thm-mean-ergodic-theorem-for-ergodic-maps

Let $\mu$ be a finite measure with $\mu(X)>0$ on a measurable space $(X,\mathcal{A})$, and let $V$ be a Banach space. For $f\in L^1(\mu;V)$
let $m(f)=\frac1{\mu(X)}\int f\,d\mu$.

1. If $T\colon X\to X$ is quasi-ergodic for $\mu$ and $f\in L^1(\mu;V)$, then $\mathbb{E}(f\mid\mathcal{I}_T)=m(f)$ almost everywhere.
1. If $T\colon X\to X$ is ergodic for $\mu$, $1\leq p<\infty$, and $f\in L^p(\mu;V)$, then $\|A_nf-m(f)\|_p\to0$ as $n\to\infty$.
:::

:::{prf:proof}
(1) The constant function $m(f)$ is $\mathcal{I}_T$-measurable and integrable. A set $G\in\mathcal{I}_T$ is null or conull
({prf:ref}`thm-ergodicity-and-invariant-sets`(1)). In the first case $\int_Gm(f)\,d\mu=0=\int_Gf\,d\mu$, and in the second case
$\int_Gm(f)\,d\mu=\mu(X)\,m(f)=\int f\,d\mu=\int_Gf\,d\mu$. So $m(f)$ is a conditional expectation of $f$, and it is unique up to equality
almost everywhere ({prf:ref}`thm-existence-of-conditional-expectations`(1)).

(2) An ergodic map is quasi-ergodic, and the claim follows from (1) and {prf:ref}`thm-mean-ergodic-theorem-in-lebesgue-spaces`.
:::

:::{prf:theorem} Ergodicity and averages
:label: thm-ergodicity-and-averages

Let $T\colon X\to X$ preserve a probability measure $\mu$ on a measurable space $(X,\mathcal{A})$, and let $\mathcal{C}$ be a $\pi$-system
with $\sigma(\mathcal{C})=\mathcal{A}$. The following are equivalent:

- (a) $T$ is ergodic for $\mu$;
- (b) $\mathbb{E}(1_A\mid\mathcal{I}_T)=\mu(A)$ almost everywhere, for every $A\in\mathcal{C}$;
- (c) $\frac1n\sum_{k=0}^{n-1}\mu(T^{-k}(A)\cap B)\to\mu(A)\mu(B)$ as $n\to\infty$, for all $A,B\in\mathcal{C}$;
- (d) $\big\|A_nf-\int f\,d\mu\big\|_1\to0$ as $n\to\infty$, for every $f\in L^1(\mu)$.
:::

:::{prf:proof}
(a) implies (d) by {prf:ref}`thm-mean-ergodic-theorem-for-ergodic-maps`(2). For $A,B\in\mathcal{A}$ we have

$$
\int_BA_n1_A\,d\mu=\frac1n\sum_{k=0}^{n-1}\mu(T^{-k}(A)\cap B) .
$$

If (d) holds, then the left side converges to $\int_B\mu(A)\,d\mu=\mu(A)\mu(B)$, and this proves (c).

Let (c) hold, let $A\in\mathcal{C}$, and let $h=\mathbb{E}(1_A\mid\mathcal{I}_T)$. We may take $h\geq0$. Since $A_n1_A\to h$ in $L^1(\mu)$
by {prf:ref}`thm-mean-ergodic-theorem-in-lebesgue-spaces`, we have $\int_Bh\,d\mu=\mu(A)\mu(B)$ for every $B\in\mathcal{C}$, and also for
$B=X$, because $\int h\,d\mu=\int1_A\,d\mu$. Both sides of this equation are finite measures as functions of $B$, by the monotone
convergence theorem. So they are equal for every $B\in\mathcal{A}$ by {prf:ref}`thm-uniqueness-of-measures`, and hence $h=\mu(A)$ almost
everywhere ({prf:ref}`prop-rules-for-integrable-functions`(5)). This is (b).

Let (b) hold, and let $B\in\mathcal{I}_T$. For $A\in\mathcal{C}$ we have
$\mu(A\cap B)=\int_B1_A\,d\mu=\int_B\mathbb{E}(1_A\mid\mathcal{I}_T)\,d\mu=\mu(A)\mu(B)$, and this equation also holds for $A=X$. Both sides
are finite measures as functions of $A$, and so the equation holds for every $A\in\mathcal{A}$, again by
{prf:ref}`thm-uniqueness-of-measures`. For $A=B$ it says that $\mu(B)=\mu(B)^2$. So $\mu(B)\in\{0,1\}$, and $T$ is ergodic by
{prf:ref}`thm-ergodicity-and-invariant-sets`(2).
:::

The convergence in (c) is weaker than the convergence $\mu(T^{-k}(A)\cap B)\to\mu(A)\mu(B)$ of the single terms. For the exchange of two
points with the uniform measure, the terms alternate between two values if $A$ and $B$ consist of one point each.

Applied to the function $1_A$ and the set $A$ itself, the mean ergodic theorem gives a quantitative form of recurrence.

:::{prf:theorem} Khintchine's recurrence theorem
:label: thm-khintchine-recurrence

Let $T\colon X\to X$ preserve a probability measure $\mu$ on a measurable space $(X,\mathcal{A})$, let $A\in\mathcal{A}$, and let
$h=\mathbb{E}(1_A\mid\mathcal{I}_T)$.

1. As $n\to\infty$, we have $\frac1n\sum_{k=m}^{m+n-1}\mu(A\cap T^{-k}(A))\to\int h^2\,d\mu$ uniformly for $m\in\mathbb{N}$. Moreover
   $\int h^2\,d\mu\geq\mu(A)^2$.
1. For every $\varepsilon>0$ there is an integer $n\geq1$ such that among any $n$ consecutive elements of $\mathbb{N}$ there is a number $k$
   with $\mu(A\cap T^{-k}(A))>\mu(A)^2-\varepsilon$.
:::

:::{prf:proof}
(1) Let $U$ be the Koopman operator of $T$ on the real Hilbert space $L^2(\mu)$. The sum in (1) is
$\sum_{k=m}^{m+n-1}\langle1_A,U^k1_A\rangle=n\,\langle1_A,U^mA_n1_A\rangle$. The function $h$ is the orthogonal projection of $1_A$ onto the
fixed vectors of $U$ ({prf:ref}`thm-mean-ergodic-theorem-conditional-expectation`). So $U^mh=h$
({prf:ref}`prop-fixed-space-of-the-koopman-operator`), and since $U$ is an isometry,

$$
\big|\langle1_A,U^mA_n1_A\rangle-\langle1_A,h\rangle\big|\leq\|1_A\|_2\,\|U^m(A_n1_A-h)\|_2\leq\|A_n1_A-h\|_2 .
$$

The right side does not depend on $m$, and it converges to $0$ by the same theorem. Since $1_A-h$ is orthogonal to $h$, we have
$\langle1_A,h\rangle=\langle h,h\rangle=\int h^2\,d\mu$. By Hölder's inequality
$\mu(A)=\int h\cdot1\,d\mu\leq\big(\int h^2\,d\mu\big)^{1/2}$.

(2) By (1) there is $n$ such that the average in (1) is greater than $\mu(A)^2-\varepsilon$ for every $m\in\mathbb{N}$. Then at least one of
its $n$ terms is greater than this number.
:::

By the Poincaré recurrence theorem there are infinitely many $k$ with $\mu(A\cap T^{-k}(A))>0$ if $\mu(A)>0$. The theorem says how often,
and how large, these intersections are. The bound $\mu(A)^2$ cannot be improved in general: for some maps, called mixing
({prf:ref}`def-mixing-action`), the measures $\mu(A\cap T^{-k}(A))$ converge to $\mu(A)^2$ for every $A$. A set $S\subseteq\mathbb{N}$ that,
for some $n$, meets every set of $n$ consecutive elements of $\mathbb{N}$ is called syndetic in $\mathbb{N}$; compare
{prf:ref}`def-syndetic-set` for subsets of $\mathbb{Z}$.

(sec-ko-eigenfunctions)=
## Eigenfunctions

In this subsection the functions are complex, that is, $\mathbb{K}=\mathbb{C}$.

:::{prf:definition} Eigenvalues and eigenfunctions of a map
:label: def-eigenfunction-of-a-map

Let $T\colon X\to X$ preserve the measure $\mu$ of a measure space $(X,\mathcal{A},\mu)$, and let $1\leq p\leq\infty$. An *eigenvalue* of
$T$ on $L^p(\mu)$ is an eigenvalue of the Koopman operator $U_T$ of $L^p(\mu)$, that is, a number $c\in\mathbb{C}$ for which there is a
function $f\in L^p(\mu)$ with $f\neq0$ and $f\circ T=cf$ almost everywhere. Every such function is an *eigenfunction* of $T$ for $c$.
:::

:::{prf:proposition} Eigenfunctions of measure-preserving maps
:label: prop-eigenfunctions-of-measure-preserving-maps

Let $T\colon X\to X$ preserve the measure $\mu$ of a measure space $(X,\mathcal{A},\mu)$, and let $1\leq p\leq\infty$.

1. If $f$ is an eigenfunction of $T$ in $L^p(\mu)$ for $c$, then $|c|=1$ and $|f|\circ T=|f|$ almost everywhere, and $\overline f$ is an
   eigenfunction for $\overline c=c^{-1}$.
1. If $\mu$ is finite, then $T$ has the same eigenvalues on all the spaces $L^p(\mu)$ with $1\leq p\leq\infty$, and for each of them there
   is a bounded eigenfunction.
1. Two eigenfunctions in $L^2(\mu)$ for different eigenvalues are orthogonal. In particular, if $L^2(\mu)$ is separable, then $T$ has only
   countably many eigenvalues on $L^2(\mu)$.
:::

:::{prf:proof}
Let $U=U_T$. (1) Since $U$ is an isometry, $\|f\|_p=\|Uf\|_p=|c|\,\|f\|_p$, and $\|f\|_p\neq0$. The other statements follow from
{prf:ref}`prop-rules-for-the-koopman-operator`(1), as $U|f|=|cf|=|f|$ and $U\overline f=\overline{cf}$.

(2) Let $f\in L^p(\mu)$ be an eigenfunction for $c$. For a sufficiently large number $r$ the function $g=1_{\{|f|\leq r\}}f$ is not $0$
almost everywhere. By (1) we have $1_{\{|f|\leq r\}}\circ T=1_{\{|f|\leq r\}}$ almost everywhere, and so $g\circ T=cg$ almost everywhere.
The function $g$ is bounded, and it belongs to $L^q(\mu)$ for every $q$ because $\mu$ is finite.

(3) Let $f$ and $g$ be eigenfunctions for $c$ and $d$. By {prf:ref}`prop-invariant-measures-and-integrals`(2), for the integrable function
$f\overline g$, we have $\langle f,g\rangle=\int(f\overline g)\circ T\,d\mu=c\,\overline d\,\langle f,g\rangle$. If $c\neq d$, then
$c\,\overline d=cd^{-1}\neq1$, and so $\langle f,g\rangle=0$. If we choose an eigenfunction of norm $1$ for each eigenvalue, then any two of
them have the distance $\sqrt2$. So the open balls of radius $\frac12$ around them are disjoint. Each of them contains a point of a given
countable dense set.
:::

The averages of the mean ergodic theorem converge to the invariant part of a function. With the factor $c^{-k}$ in the $k$th term they
single out, in the same way, the part that is multiplied by $c$ under the composition with $T$.

:::{prf:proposition} Averages with a factor
:label: prop-averages-with-a-factor

Let $T\colon X\to X$ preserve the measure $\mu$ of a measure space $(X,\mathcal{A},\mu)$, let $c\in\mathbb{C}$ with $|c|=1$, and let $P_c$
be the orthogonal projection of the Hilbert space $L^2(\mu)$ onto the closed subspace of the functions $g$ with $g\circ T=cg$ almost
everywhere. For every $f\in L^2(\mu)$ we have

$$
\Big\|\frac1n\sum_{k=0}^{n-1}c^{-k}\,f\circ T^k-P_cf\Big\|_2\to0\qquad\text{as }n\to\infty .
$$
:::

:::{prf:proof}
Let $U$ be the Koopman operator of $T$ on $L^2(\mu)$. It is a linear isometry ({prf:ref}`prop-integrals-of-birkhoff-averages`(2)), and so is
$c^{-1}U$. The fixed vectors of $c^{-1}U$ are the functions $g$ with $g\circ T=cg$ almost everywhere, and $(c^{-1}U)^kf=c^{-k}\,f\circ T^k$
by {prf:ref}`prop-rules-for-the-koopman-operator`(2). So the claim is the mean ergodic theorem for contractions of a Hilbert space
({prf:ref}`thm-mean-ergodic-hilbert`), applied to $c^{-1}U$.
:::

For $c=1$ this is {prf:ref}`thm-mean-ergodic-theorem-for-maps`. If $c$ is not an eigenvalue of $T$ on $L^2(\mu)$, then $P_c=0$, and the
averages converge to $0$.

:::{prf:theorem} Eigenfunctions of ergodic maps
:label: thm-eigenfunctions-of-ergodic-maps

Let $T\colon X\to X$ be ergodic for the measure $\mu$ of a measure space $(X,\mathcal{A},\mu)$, let $1\leq p\leq\infty$, and let
$f\in L^p(\mu)$ be an eigenfunction of $T$ for $c$.

1. There is a number $r>0$ with $|f|=r$ almost everywhere. In particular $f\neq0$ almost everywhere.
1. If $g\in L^p(\mu)$ and $g\circ T=cg$ almost everywhere, then $g=af$ almost everywhere for some $a\in\mathbb{C}$. So the eigenspace of
   $U_T$ for $c$ is the line $\mathbb{C}f$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`(1) we have $|f|\circ T=|f|$ almost everywhere. So $|f|$ is equal almost
everywhere to a constant $r\geq0$ by {prf:ref}`thm-ergodicity-and-invariant-functions`(1), and $r\neq0$ because $f\neq0$ as an element of
$L^p(\mu)$.

(2) The function $q=\frac gf$, with the value $0$ where $f$ vanishes, is measurable, and $q\circ T=\frac{cg}{cf}=q$ almost everywhere,
because $f$ and $f\circ T$ vanish only on null sets and $c\neq0$. So $q$ is equal almost everywhere to a constant $a$, again by
{prf:ref}`thm-ergodicity-and-invariant-functions`(1), and $g=af$ almost everywhere.
:::

If $\mu$ is infinite and $p<\infty$, then a function with constant modulus $r>0$ is not in $L^p(\mu)$, and so an ergodic map has no
eigenvalues on $L^p(\mu)$. Bounded eigenfunctions may exist in this case.

:::{prf:theorem} The group of eigenvalues
:label: thm-group-of-eigenvalues

Let $\mu$ be a finite measure with $\mu(X)>0$ on a measurable space $(X,\mathcal{A})$, let $T\colon X\to X$ be ergodic for $\mu$, and let
$1\leq p\leq\infty$. The eigenvalues of $T$ on $L^p(\mu)$ form a subgroup of the multiplicative group of the complex numbers of modulus $1$.
:::

:::{prf:proof}
All eigenvalues have modulus $1$ by {prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`(1). The constant function $1$ is an
eigenfunction for the number $1$, because $\mu$ is finite and not zero. Let $f$ and $g$ be eigenfunctions for $c$ and $d$. Their moduli are
equal almost everywhere to positive constants ({prf:ref}`thm-eigenfunctions-of-ergodic-maps`(1)). So $fg$ is essentially bounded and not
zero, and $(fg)\circ T=cd\,fg$ almost everywhere. Hence $cd$ is an eigenvalue. The number $c^{-1}$ is an eigenvalue by
{prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`(1).
:::

By {prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`(2) the group does not depend on $p$. A map that preserves a probability measure
is weakly mixing if and only if all its eigenfunctions are constant almost everywhere ({prf:ref}`cor-eigenvalues-of-weakly-mixing-maps`).

(sec-ko-examples)=
## Examples

:::{prf:example} Rotations and multiplications of the circle
:label: ex-eigenvalues-on-the-circle

Let $\lambda$ be the Haar measure on $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with $\lambda(\mathbb{T})=1$, and for $n\in\mathbb{Z}$ let
$e_n\colon\mathbb{T}\to\mathbb{C}$ be the function that has the value $e^{2\pi inx}$ at the class of $x\in\mathbb{R}$. The functions $e_n$
form an orthonormal basis of $L^2(\lambda)$.

1. Let $\alpha\in\mathbb{T}$ be the class of an irrational number. The rotation $R(u)=u+\alpha$ is ergodic for $\lambda$. Its eigenvalues on
   $L^2(\lambda)$ are the numbers $e_n(\alpha)$ with $n\in\mathbb{Z}$, which are pairwise different, and $e_n$ is an eigenfunction for
   $e_n(\alpha)$.
1. Let $b$ be an integer with $|b|\geq2$. The map $E_b(u)=bu$ is ergodic for $\lambda$, and $1$ is its only eigenvalue on $L^2(\lambda)$.
:::

:::{prf:proof}
The functions $e_n$ are continuous, and $e_n(u+v)=e_n(u)e_n(v)$ and $e_me_n=e_{m+n}$. If $n\neq0$, there is $v$ with $e_n(v)\neq1$. Since
$\lambda$ is invariant under the rotation by $v$, we have $\int e_n\,d\lambda=e_n(v)\int e_n\,d\lambda$, and so $\int e_n\,d\lambda=0$.
Hence the functions $e_n$ are orthonormal. Their linear combinations form a subalgebra of the continuous functions on the compact space
$\mathbb{T}$ that contains the constants and the complex conjugates of its elements, and $e_1$ separates the points. So they are dense in
the space of the continuous functions for the supremum norm ({prf:ref}`thm-stone-weierstrass-complex`). They are also dense in
$L^2(\lambda)$, because the continuous functions are ({prf:ref}`thm-density-continuous-functions`(1) and (3)) and $\|g\|_2\leq\sup|g|$ for
continuous $g$.

(1) We have $e_n\circ R=e_n(\alpha)e_n$. If $e_m(\alpha)=e_n(\alpha)$, then $(m-n)\alpha=0$, and so $m=n$, since $\alpha$ is not of finite
order ({prf:ref}`prop-circle-torsion`(1)). Let $f=\sum_na_ne_n$ be a function in $L^2(\lambda)$ with $f\circ R=cf$ almost everywhere. The
Koopman operator is continuous, and so $\sum_na_ne_n(\alpha)e_n=\sum_nca_ne_n$. Hence $e_n(\alpha)=c$ for every $n$ with $a_n\neq0$, and
there is at most one such $n$. So $c$ is one of the numbers $e_n(\alpha)$ if $f\neq0$. For $c=1$ it follows that $f=a_0$ is constant, and
$R$ is ergodic by {prf:ref}`thm-ergodicity-and-invariant-functions`(3).

(2) We have $e_n\circ E_b=e_{bn}$. Let $f=\sum_na_ne_n$ be a function in $L^2(\lambda)$ with $f\circ E_b=cf$ almost everywhere and $f\neq0$.
Then $|c|=1$ ({prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`(1)) and $\sum_na_ne_{bn}=\sum_nca_ne_n$, and the coefficients of
$e_{bn}$ give $a_n=ca_{bn}$. So $|a_n|=|a_{b^kn}|$ for every $k\in\mathbb{N}$. If $n\neq0$, the integers $b^kn$ are pairwise different, and
since $\sum_m|a_m|^2<\infty$, we get $a_n=0$. So $f=a_0$ is constant, and $c=1$. The ergodicity follows as in (1).
:::

:::{prf:example} Limits of the mean ergodic theorem
:label: ex-limits-of-the-mean-ergodic-theorem

1. Let $T(x)=x+1$ for $x\in\mathbb{R}$, and let $f=1_{[0,1)}$. The averages $A_nf$ converge to $0$ uniformly and in $L^p$ for Lebesgue
   measure for every $p$ with $1<p\leq\infty$, but they do not converge in $L^1$.
1. Let $R$ be the rotation of $\mathbb{T}$ by the class of an irrational number, and let $W\subseteq\mathbb{T}$ be a dense open set with
   $\lambda(W)<1$. The averages $A_n1_W$ converge to $\lambda(W)$ in $L^p(\lambda)$ for every $p$ with $1\leq p<\infty$, but they do not
   converge in $L^\infty(\lambda)$.
:::

:::{prf:proof}
(1) The function $A_nf$ is $\frac1n$ on the interval $[-n+1,1)$ of length $n$, and $0$ elsewhere. So $\|A_nf\|_p=n^{\frac1p-1}$ for
$p<\infty$, and $\|A_nf\|_\infty=\frac1n$. If $A_nf\to g$ in $L^1$, then a subsequence converges to $g$ almost everywhere
({prf:ref}`thm-completeness-lebesgue-spaces`(4)), and so $g=0$. This contradicts $\|A_nf\|_1=1$.

(2) Such sets exist: one takes the union of open arcs of length $2^{-k-2}$ around the $k$th point, $k\geq1$, of a countable dense set. An
arc of length $l\leq1$ has the measure $l$, because $\lambda$ is the image of Lebesgue measure on $[0,1)$
({prf:ref}`ex-measure-preserving-maps`). The rotation $R$ is ergodic by {prf:ref}`ex-eigenvalues-on-the-circle`(1), and the first statement
is {prf:ref}`thm-mean-ergodic-theorem-for-ergodic-maps`(2). A limit in $L^\infty(\lambda)$ would be a limit in $L^1(\lambda)$ as well, and
so it would be $\lambda(W)$. But for every $n\geq1$ the set $\bigcap_{k=0}^{n-1}R^{-k}(W)$ is a finite intersection of dense open sets. So
it is a nonempty open set, and it has positive measure ({prf:ref}`prop-haar-measure-properties`(1)). On this set $A_n1_W=1$, and therefore
$\|A_n1_W-\lambda(W)\|_\infty\geq1-\lambda(W)>0$.
:::

% history

Koopman observed in 1931 that the maps $S_t$ of a flow which preserves a measure with a positive density act on a Hilbert space of functions
by the unitary operators $U_t\varphi=\varphi\circ S_t$ (p. 316 of {cite}`Koopman1931`). He also noted that $U_t$ commutes with every
function of several variables (pp. 317–318 of {cite}`Koopman1931`), which contains the rules for products and for the modulus in
{prf:ref}`prop-rules-for-the-koopman-operator`(1).

Von Neumann used these operators to prove the mean ergodic theorem. For a flow the averages $\frac1{t-s}\int_s^tU_\tau f\,d\tau$ converge in
$L^2$, as $t-s\to\infty$, to the projection of $f$ onto the functions that are fixed by all the operators $U_\tau$ (pp. 72–74 of
{cite}`vonNeumann1932Ergodic`). He described the projection by integrals of $f$ over the sets on which a certain invariant function $G$ is
at most $\lambda$ (pp. 74–77 of {cite}`vonNeumann1932Ergodic`). For a finite measure this is a conditional expectation in the present
language. The paper was communicated on 10 December 1931 and is in the volume of 1932 (p. 70 of {cite}`vonNeumann1932Ergodic`), so that
Birkhoff's proof of the pointwise ergodic theorem, in the volume of 1931, came out first. The mean ergodic theorem is older all the same:
Birkhoff and Koopman report that von Neumann told them of it on 22 October 1931, and that Birkhoff found his theorem shortly afterwards (p.
281 of {cite}`BirkhoffKoopman1932`). Von Neumann's proof uses the spectral theorem for one-parameter groups of unitary operators. In a paper
communicated on 4 December 1931 Hopf gave a proof without it, and showed that for an ergodic flow on a space of finite measure the limit is
the mean value of the function (pp. 94–98 of {cite}`Hopf1932TimeAverage`). The proof that splits the space into the fixed vectors and the
closure of the vectors $f-Uf$ is attributed to F. Riesz by Halmos (pp. 15–17 of {cite}`Halmos1956`) and, as del Junco reports (p. 82 of
{cite}`delJunco2023`), by Hopf in his book of 1937 {cite:p}`Hopf1937`, which we have not seen.

In 1938 Riesz proved that the averages converge for every linear operator of a Hilbert space that does not increase the norm (Theorem 1, pp.
274–275 of {cite}`Riesz1938`), and for every such operator on $L^p(0,1)$ with $p>1$ (Theorem 2, p. 276 of {cite}`Riesz1938`). In $L^1$ this
holds for every function for which the averages have uniformly absolutely continuous integrals, and Riesz remarked that this condition is
satisfied for the operator $f\mapsto f\circ S$ of a measure-preserving map $S$ of the interval (Theorem 3, p. 277 of {cite}`Riesz1938`).
This contains the convergence in {prf:ref}`thm-mean-ergodic-theorem-in-lebesgue-spaces` for scalar functions on the interval. The proof
given here is that of the book of Eisner, Farkas, Haase, and Nagel. For scalar functions and probability measures this book also has the
description of the fixed vectors in {prf:ref}`prop-fixed-space-of-the-koopman-operator` and the limit as a conditional expectation, with the
$\sigma$-algebra of the sets that are invariant up to a null set (Theorem 8.8 and Remark 8.9, pp. 140–141 of
{cite}`EisnerFarkasHaaseNagel2015`). It has the equivalence of the conditions (a), (c), and (d) of {prf:ref}`thm-ergodicity-and-averages`
(Theorem 8.10 and Remark 8.11(4), pp. 141–143 of {cite}`EisnerFarkasHaaseNagel2015`), and the translation of the line as an example for
which the averages need not converge in $L^1$ (Example 8.25, p. 150 of {cite}`EisnerFarkasHaaseNagel2015`).

Khintchine published his sharpening of the recurrence theorem in 1935. He considers a flow on a set $V$ of finite measure, and proves for a
measurable set $E$ with the measure $|E|$ that the measure of $E\cap E_t$, where $E_t$ is the image of $E$ at the time $t$, exceeds
$\frac{|E|^2}{|V|}-\varepsilon$ for a relatively dense set of times $t$ (pp. 177–179 of {cite}`Khintchine1935`). He uses a spectral
representation of these measures as functions of $t$. As here, the proof shows that the averages of these measures over long intervals of
time are close to a number that is at least $\frac{|E|^2}{|V|}$, uniformly in the position of the interval. Khintchine also notes that the
bound cannot be improved. The book of Eisner and Farkas deduces the theorem for maps from the mean ergodic theorem, and refers to Hopf's
book of 1937 {cite:p}`Hopf1937` for this proof (Proposition 7.3 and Theorem 7.6, pp. 140–141 of {cite}`EisnerFarkas2025`).

The results on eigenfunctions also go back to Koopman's paper. He shows that the modulus of an eigenfunction of a flow is invariant, that
one may take it to be $1$ if there are no invariant functions but the constants, and that a product of powers of such eigenfunctions is an
eigenfunction for the corresponding product of eigenvalues (p. 318 of {cite}`Koopman1931`). In a paper of 1932 von Neumann stated for
ergodic flows on a space of finite measure that all eigenfunctions have constant modulus, that the eigenvalues are simple, and that the
numbers $\lambda$ for which the functions $e^{i\lambda t}$ of the time occur as eigenvalues form an additive group (Satz 4 and the text
after it, pp. 624–625 of {cite}`vonNeumann1932Operatorenmethode`). Halmos and von Neumann stated the last fact for maps with an orthonormal
basis of eigenfunctions in 1942 (p. 346 of {cite}`HalmosVonNeumann1942`). Halmos's lectures contain
{prf:ref}`thm-eigenfunctions-of-ergodic-maps` and {prf:ref}`thm-group-of-eigenvalues` for invertible maps of a space of finite measure and
square integrable functions (p. 34 of {cite}`Halmos1956`), and the book of Eisner, Farkas, Haase, and Nagel has them, with items (1) and (2)
of {prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`, for probability measures and maps that need not be bijective (Proposition
7.18, p. 127 of {cite}`EisnerFarkasHaaseNagel2015`). Fourier series were used by Hopf to show that certain linear flows on a torus are
ergodic (p. 98 of {cite}`Hopf1932TimeAverage`), and by Halmos for the rotations in {prf:ref}`ex-eigenvalues-on-the-circle` (p. 26 of
{cite}`Halmos1956`). Halmos deduces the ergodicity of the map $u\mapsto2u$ from that of a shift (p. 29 of {cite}`Halmos1956`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the composition of a class of functions with a nonsingular
map is in `Mathlib/MeasureTheory/Function/AEEqFun.lean` (by Johannes Hölzl and Zhouhang Zhou), and the isometry of $L^p$ in
`Mathlib/MeasureTheory/Function/LpSpace/Basic.lean` (by Rémy Degenne and Sébastien Gouëzel). The $\sigma$-algebra of the invariant sets is
defined in `Mathlib/MeasureTheory/MeasurableSpace/Invariants.lean` (by Yury Kudryashov). The files of Tau Ceti are by the Tau Ceti
contributors. In the directory `TauCeti/Probability/Ergodic`, `KoopmanMarkov.lean` has the Koopman operator on classes of measurable real
functions, its fixed vectors and the invariant functions are in `FixedSpace.lean` and `InvariantSigma.lean`, `MeanErgodic.lean` has the mean
ergodic theorem in $L^2$ for functions with values in a Hilbert space, `CondExpProjection.lean` has the limit as a conditional expectation,
and `PointwiseErgodic.lean` has the convergence in $L^p$, which is deduced there from the pointwise theorem. The eigenfunctions of ergodic
maps are in `TauCeti/Dynamics/Ergodic/Eigenfunction.lean`, for functions with values in a normed field. The convergence of the averages with
the factors $c^{-k}$ is in `TauCeti/Analysis/InnerProductSpace/MeanErgodic/Basic.lean`, for operators on a Hilbert space that do not
increase the norm. The convergence in $L^1$ for infinite measures, the recurrence theorem of Khintchine, and the characterisation of
ergodicity by the averages of the numbers $\mu(T^{-k}(A)\cap B)$ are not among the formalised results. The maps of
{prf:ref}`ex-eigenvalues-on-the-circle` are ergodic by `Mathlib/Dynamics/Ergodic/AddCircleAdd.lean` (by Yury Kudryashov) and
`Mathlib/Dynamics/Ergodic/AddCircle.lean` (by Oliver Nash).
