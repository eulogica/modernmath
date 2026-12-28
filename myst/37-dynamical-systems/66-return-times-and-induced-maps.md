(sec-return-times-and-induced-maps)=
# Return times and induced maps

The return time of a point $x$ to a set $A$ under a map $T$ is the least integer $n\geq1$ such that $T^n(x)$ lies in $A$, and the map
induced by $T$ on $A$ takes a point of $A$ to the point at which its orbit first returns to $A$. If $T$ preserves a finite measure and $A$
is measurable, then almost every point of $A$ returns to $A$, the induced map preserves the measure on $A$, and it is ergodic if $T$ is. For
such a map and such a set Kac's formula says that the integral of the return time over $A$ is the measure of the set of all points whose
orbits visit $A$. For example, let $T$ be a permutation of $N$ points that consists of a single cycle, and let $A$ be a set of $k\geq1$ of
these points. The induced map runs through $A$ in the order of the cycle, and the return times of the points of $A$ add up to $N$. So the
mean return time is $N/k$, the reciprocal of the proportion of the points that lie in $A$.

This page contains, as its main results, the theorem that a conservative map induces a conservative map on every measurable set, which
preserves the restriction of the measure if the map itself preserves the measure ({prf:ref}`thm-induced-maps-of-conservative-maps`); the
case of finite measures ({prf:ref}`cor-induced-maps-for-finite-measures`); the comparison of the ergodicity of $T$ and of the induced map
({prf:ref}`thm-ergodicity-of-induced-maps`); Kac's formula for maps that preserve a finite measure and need not be bijective
({prf:ref}`thm-kac-formula`), with the case of ergodic maps ({prf:ref}`cor-kac-formula-for-ergodic-maps`) and Kac's lemma on the mean return
time for an ergodic map and a probability measure ({prf:ref}`cor-kac-lemma`); and the theorem that the return times to $A$ and the measure
on $A$ determine the invariant measure of a conservative map on the set of all points whose orbits visit $A$
({prf:ref}`thm-measure-from-the-levels-over-a-set`, and {prf:ref}`cor-levels-over-a-set-for-finite-measures` for finite measures).

It also contains the definition of return times and induced maps ({prf:ref}`def-return-time-and-induced-map`) and their measurability
({prf:ref}`prop-measurability-of-return-times`); the description of all visits to $A$ by the induced map
({prf:ref}`lem-visits-and-the-induced-map`); the map induced by an induced map ({prf:ref}`prop-inducing-in-steps`); the identity from which
the results on measures follow ({prf:ref}`lem-return-times-and-first-visits`); the case of ergodic maps and finite measures
({prf:ref}`cor-induced-maps-of-ergodic-maps`); Kac's formula for bijective maps and arbitrary invariant measures
({prf:ref}`prop-kac-formula-for-bijective-maps`); the visits of an orbit in both directions of time
({prf:ref}`prop-visits-in-both-directions-of-time`, and {prf:ref}`cor-visits-in-both-directions-for-finite-measures` for finite measures);
the return times for conservative and ergodic maps, whose invariant measure may be infinite
({prf:ref}`cor-return-times-and-infinite-measures`); and examples ({prf:ref}`ex-return-times`).

**Conventions.** The conventions are those of [](#sec-measure-preserving-maps) and [](#sec-conservative-maps-recurrence). In particular
$\mathbb{N}=\{0,1,2,\dots\}$, and $T^{-n}(A)$ is the preimage of $A$ under the $n$th iterate $T^n$ of a map $T\colon X\to X$. The triple
$(X,\mathcal{A},\mu)$ is a measure space, without any condition of finiteness, and $\mu|_A$ is the restriction of $\mu$ to a set
$A\in\mathcal{A}$, that is, the measure $B\mapsto\mu(A\cap B)$ on $\mathcal{A}$ ({prf:ref}`def-restriction-of-measure`). The orbit of $x$
visits a set $A$ at the time $n\in\mathbb{N}$ if $T^n(x)\in A$. The set $\{1,2,\dots\}\cup\{\infty\}$ carries the $\sigma$-algebra of all
its subsets.

(sec-rt-induced-map)=
## The induced map

:::{prf:definition} Return time and induced map
:label: def-return-time-and-induced-map

Let $T\colon X\to X$ be a map of a set, and let $A\subseteq X$. The *return time* of a point $x\in X$ to $A$ is

$$
\tau_A(x)=\min\{n\geq1:T^n(x)\in A\},
$$

with $\tau_A(x)=\infty$ if there is no $n\geq1$ with $T^n(x)\in A$. The *induced map* of $T$ on $A$ is the map $T_A\colon X\to X$ with
$T_A(x)=T^{\tau_A(x)}(x)$ if $\tau_A(x)<\infty$, and $T_A(x)=x$ if $\tau_A(x)=\infty$.
:::

The number $\tau_A(x)$ is at least $1$, also for the points of $A$. For $x\notin A$ it is the time of the first visit to $A$. We have
$T_A(x)\in A$ for every $x\in A$, and for every $x\in X$ with $\tau_A(x)<\infty$. So $T_A$ restricts to a map of $A$ into itself. Usually
only this restriction is called the induced map, or the first return map, and the points of $A$ that do not return to $A$ are left out. If
$T$ is conservative, then these points form a null set by {prf:ref}`thm-conservative-criteria`. It is then even possible to remove a null
set such that all return times are finite on the remaining part $A_0$ of $A$, and such that $T_A(A_0)\subseteq A_0$: the set $A_0$ of the
points of $A$ that return to $A$ infinitely often has both properties, and $\mu(A\setminus A_0)=0$ by the recurrence theorem
({prf:ref}`thm-poincare-recurrence`(1)). The definition above avoids exceptional sets by the convention that $T_A$ fixes the points which do
not return. For the identity map of $X$ every map $T_A$ is the identity.

:::{prf:proposition} Measurability of return times
:label: prop-measurability-of-return-times

Let $T\colon X\to X$ be a map, let $A\subseteq X$, and let $k\in\mathbb{N}$. A point $x\in X$ satisfies $\tau_A(x)>k$ if and only if
$T^i(x)\notin A$ for $1\leq i\leq k$. If $(X,\mathcal{A})$ is a measurable space, $T$ is measurable, and $A\in\mathcal{A}$, then $\tau_A$
and $T_A$ are measurable.
:::

:::{prf:proof}
The first claim is clear. So the set $\{\tau_A>k\}$ is the intersection of the sets $X\setminus T^{-i}(A)$ with $1\leq i\leq k$, and it is
measurable. Hence the sets $\{\tau_A=k\}$ with $k\geq1$ and $\{\tau_A=\infty\}$ are measurable, and so is $\tau_A$. For $B\in\mathcal{A}$
the set

$$
T_A^{-1}(B)=\big(\{\tau_A=\infty\}\cap B\big)\cup\bigcup_{k\geq1}\big(\{\tau_A=k\}\cap T^{-k}(B)\big)
$$

is measurable.
:::

The iterates of the induced map run through all the visits of an orbit to $A$, in their order.

:::{prf:lemma} Visits and the induced map
:label: lem-visits-and-the-induced-map

Let $T\colon X\to X$ be a map, let $A\subseteq X$ and $x\in X$, and let $n\in\mathbb{N}$ with $T^n(x)\in A$ or $n=0$. Then
$T^n(x)=T_A^k(x)$, where $k$ is the number of the integers $i$ with $1\leq i\leq n$ and $T^i(x)\in A$.
:::

:::{prf:proof}
We use induction on $n$. For $n=0$ we have $k=0$. Let $n\geq1$ and $T^n(x)\in A$. Then $m=\tau_A(x)\leq n$, and $y=T_A(x)=T^m(x)$ satisfies
$T^{n-m}(y)=T^n(x)\in A$. The integers $i$ with $1\leq i\leq n$ and $T^i(x)\in A$ are $m$ and the numbers $m+j$ with $1\leq j\leq n-m$ and
$T^j(y)\in A$. So there are $k-1$ numbers $j$ of this kind, and by induction $T_A^{k-1}(y)=T^{n-m}(y)$. Hence
$T_A^k(x)=T_A^{k-1}(y)=T^n(x)$.
:::

:::{prf:proposition} Inducing in two steps
:label: prop-inducing-in-steps

Let $T\colon X\to X$ be a map, and let $B\subseteq A\subseteq X$. The map induced by $T_A$ on $B$ is $T_B$, that is, $(T_A)_B(x)=T_B(x)$ for
every $x\in X$. If $\tau_B(x)<\infty$, and if $k$ is the return time of $x$ to $B$ under $T_A$, then

$$
\tau_B(x)=\sum_{i=0}^{k-1}\tau_A\big(T_A^i(x)\big).
$$
:::

:::{prf:proof}
Let $n=\tau_B(x)<\infty$, and let $n_1<n_2<\dots<n_k=n$ be the integers $i$ with $1\leq i\leq n$ and $T^i(x)\in A$. By
{prf:ref}`lem-visits-and-the-induced-map` we have $T_A^j(x)=T^{n_j}(x)$ for $1\leq j\leq k$. This point is not in $B$ for $j<k$, and it is
$T_B(x)\in B$ for $j=k$. So $k$ is the return time of $x$ to $B$ under $T_A$, and $(T_A)_B(x)=T_A^k(x)=T_B(x)$. With $n_0=0$ we have
$n_{j+1}-n_j=\tau_A(T^{n_j}(x))=\tau_A(T_A^j(x))$ for $0\leq j<k$, and the sum of these numbers is $n$.

Let $\tau_B(x)=\infty$. Then $T_B(x)=x$. If the return time of $x$ to $B$ under $T_A$ is infinite, then $(T_A)_B(x)=x$. Otherwise
$(T_A)_B(x)$ is a point of $B$ of the form $T^m(x)$ with $m\in\mathbb{N}$, because every iterate of $T_A$ takes $x$ to a point of its orbit
under $T$. Since $T^m(x)\notin B$ for $m\geq1$, this point is $x$ as well.
:::

(sec-rt-invariant-measures)=
## Invariant measures of induced maps

The results on invariant measures rest on one identity. It divides the measure of a set $E$ according to the last visit to $A$ before the
time at which $E$ is reached.

:::{prf:lemma} Return times and first visits
:label: lem-return-times-and-first-visits

Let $T\colon X\to X$ preserve $\mu$, let $A,E\in\mathcal{A}$, and for $n\in\mathbb{N}$ let $D_n(A,E)$ be the set of the points $x\in X$ with
$T^i(x)\notin A$ for $0\leq i<n$ and $T^n(x)\in E$. Then for every $n\in\mathbb{N}$

$$
\mu(E)=\sum_{k=1}^n\mu\big(\{x\in A:\tau_A(x)\geq k,\ T^k(x)\in E\}\big)+\mu\big(D_n(A,E)\big).
$$
:::

:::{prf:proof}
We have $D_0(A,E)=E$. Let $n\in\mathbb{N}$, and let $D=D_n(A,E)$. This set is measurable. A point $x$ is in $T^{-1}(D)$ if and only if
$T^i(x)\notin A$ for $1\leq i\leq n$ and $T^{n+1}(x)\in E$. If moreover $x\notin A$, this says that $x\in D_{n+1}(A,E)$, and if $x\in A$, it
says that $\tau_A(x)\geq n+1$ and $T^{n+1}(x)\in E$ ({prf:ref}`prop-measurability-of-return-times`). Since $T$ preserves $\mu$,

$$
\begin{aligned}
\mu(D)&=\mu(T^{-1}(D))\\
&=\mu\big(\{x\in A:\tau_A(x)\geq n+1,\ T^{n+1}(x)\in E\}\big)+\mu\big(D_{n+1}(A,E)\big).
\end{aligned}
$$

The claim follows by induction on $n$.
:::

:::{prf:theorem} Induced maps of conservative maps
:label: thm-induced-maps-of-conservative-maps

Let $T\colon X\to X$ be conservative for $\mu$, and let $A\in\mathcal{A}$.

1. We have $\tau_A(x)<\infty$ for almost every $x\in A$, and $T_A$ is conservative for $\mu|_A$.
1. If $T$ preserves $\mu$, then $T_A$ preserves $\mu|_A$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-conservative-criteria`(c) almost every point of $A$ returns to $A$. Let $N\in\mathcal{A}$ with $\mu(A\cap N)=0$. If
$x\in A$ and $T_A(x)\in N$, then $T_A(x)\in A\cap N$. So $A\cap T_A^{-1}(N)$ is contained in the union of the sets $T^{-m}(A\cap N)$ with
$m\in\mathbb{N}$, which are null sets, and $T_A$ is nonsingular for $\mu|_A$. Let $B\in\mathcal{A}$ with $\mu(A\cap B)>0$. Since $T$ is
conservative, there are $x\in A\cap B$ and $n\geq1$ with $T^n(x)\in A\cap B$. By {prf:ref}`lem-visits-and-the-induced-map` we have
$T^n(x)=T_A^k(x)$ with some $k\geq1$. So $x$ is a point of $B$ that returns to $B$ under $T_A$.

(2) For $C\in\mathcal{A}$ with $C\subseteq A$ let $\mu'(C)=\mu(A\cap T_A^{-1}(C))$. Since $T_A(A)\subseteq A$, we have
$\mu|_A(T_A^{-1}(B))=\mu'(A\cap B)$ for every $B\in\mathcal{A}$, and we have to show that $\mu'(C)=\mu(C)$. If $x\in A$, $\tau_A(x)\geq k$,
and $T^k(x)\in C$, then $\tau_A(x)=k$ and $T_A(x)\in C$, because $C\subseteq A$. So {prf:ref}`lem-return-times-and-first-visits` for $E=C$
says that

$$
\mu(C)=\sum_{k=1}^n\mu\big(\{x\in A:\tau_A(x)=k,\ T_A(x)\in C\}\big)+\mu\big(D_n(A,C)\big),
$$

and by (1) the sum converges to $\mu'(C)$ for $n\to\infty$.

Let $\mu(C)<\infty$. We apply the same formula to $C$ in the place of $A$. By (1) for the set $C$ the sum then converges to $\mu(C)$, and
hence $\mu(D_n(C,C))\to0$. Since $C\subseteq A$, we have $D_n(A,C)\subseteq D_n(C,C)$. So $\mu(D_n(A,C))\to0$ as well, and $\mu'(C)=\mu(C)$.

Let $\mu(C)=\infty$, and suppose that $\mu'(C)<\infty$. Let $D=A\cap T_A^{-1}(C)$. By (1) and {prf:ref}`thm-conservative-criteria`(c) for
almost every $x\in C$ there is $k\geq1$ with $T_A^k(x)\in C$. Then $T_A^{k-1}(x)$ is in $D$, and it is of the form $T^m(x)$ with
$m\in\mathbb{N}$. So $C$ is contained in $\bigcup_{m\geq0}T^{-m}(D)$ up to a null set. The sets $T^{-m}(D)$ have the finite measure
$\mu(D)=\mu'(C)$. Hence there are sets $C_1\subseteq C_2\subseteq\cdots$ in $\mathcal{A}$ of finite measure whose union is equal to $C$
almost everywhere, and

$$
\mu(C)=\lim_{j\to\infty}\mu(C_j)=\lim_{j\to\infty}\mu'(C_j)\leq\mu'(C)<\infty .
$$

This is a contradiction.
:::

Statement (2) fails for maps that are not conservative, even if every point of $A$ returns to $A$. The map $T(x)=x+1$ of $\mathbb{Z}$
preserves counting measure, and it induces on $A=\mathbb{N}$ the map $x\mapsto x+1$ of $\mathbb{N}$, under which the set $\{0\}$ has an
empty preimage. But if $\mu(A)$ is finite, it is enough that $T$ preserves $\mu$ and that almost every point of $A$ returns to $A$. Then the
sum in the proof of (2) still converges to $\mu'(C)$, and so $\mu'(C)\leq\mu(C)$ for every measurable set $C\subseteq A$. The same holds for
$A\setminus C$, and $\mu'(C)+\mu'(A\setminus C)=\mu'(A)=\mu(A)<\infty$. Hence $\mu'(C)=\mu(C)$.

:::{prf:corollary} Induced maps for finite measures
:label: cor-induced-maps-for-finite-measures

Let $T\colon X\to X$ preserve the finite measure $\mu$, and let $A\in\mathcal{A}$. Then $T_A$ preserves $\mu|_A$. If $\mu(A)>0$, then $T_A$
preserves the probability measure $\mu(A)^{-1}\mu|_A$.
:::

:::{prf:proof}
The map $T$ is conservative by {prf:ref}`thm-finite-invariant-measures-are-conservative`(2), and
{prf:ref}`thm-induced-maps-of-conservative-maps`(2) applies. The second claim follows with
{prf:ref}`prop-rules-for-measure-preserving-maps`(6).
:::

:::{prf:theorem} Ergodicity of induced maps
:label: thm-ergodicity-of-induced-maps

Let $T\colon X\to X$ be nonsingular for $\mu$, and let $A\in\mathcal{A}$.

1. Suppose that almost every point of $A$ returns to $A$, as is always the case if $T$ is conservative for $\mu$. If $T$ is quasi-ergodic
   for $\mu$, then $T_A$ is quasi-ergodic for $\mu|_A$. If $T$ is conservative and ergodic for $\mu$, then $T_A$ is ergodic for $\mu|_A$.
1. Suppose that for almost every $x\in X$ there is $n\in\mathbb{N}$ with $T^n(x)\in A$. If $T_A$ is quasi-ergodic for $\mu|_A$, then $T$ is
   quasi-ergodic for $\mu$. If moreover $T$ preserves $\mu$, then $T$ is ergodic for $\mu$.
:::

:::{prf:proof}
(1) If $T$ is conservative, then almost every point of $A$ returns to $A$ by {prf:ref}`thm-conservative-criteria`(c). The map $T_A$ takes
$A$ into itself. So if $N\in\mathcal{A}$ and $\mu(A\cap N)=0$, then $A\cap T_A^{-1}(N)$ is contained in the union of the sets
$T^{-m}(A\cap N)$ with $m\in\mathbb{N}$, which are null sets ({prf:ref}`prop-nonsingular-maps`(1)), and $T_A$ is nonsingular for $\mu|_A$.

Let $T$ be quasi-ergodic for $\mu$, and let $C\in\mathcal{A}$ with $T_A^{-1}(C)=C$. Let $C'$ be the set of the points $x\in X$ whose orbit
visits $A$ and for which the point $T^n(x)$ of the first visit, at the least $n\in\mathbb{N}$ with $T^n(x)\in A$, is in $C$. This set is
measurable, and $A\cap C'=A\cap C$. If $x\notin A$, then the orbits of $x$ and of $T(x)$ visit $A$ for the first time at the same point, or
not at all, and so $x\in C'$ if and only if $T(x)\in C'$. If $x$ is a point of $A$ that returns to $A$, then the orbit of $T(x)$ visits $A$
for the first time at the point $T_A(x)$. So $T(x)\in C'$ if and only if $T_A(x)\in C$, that is, if and only if $x\in C$, and this says that
$x\in C'$. Hence $T^{-1}(C')=C'$ almost everywhere, and $C'$ is null or conull. So one of the sets $A\cap C=A\cap C'$ and
$A\setminus C=A\setminus C'$ is a null set. By {prf:ref}`thm-ergodicity-and-invariant-sets`(1) the map $T_A$ is quasi-ergodic for $\mu|_A$.
If $T$ is conservative and preserves $\mu$, then $T_A$ preserves $\mu|_A$ by {prf:ref}`thm-induced-maps-of-conservative-maps`(2).

(2) Let $C\in\mathcal{A}$ with $T^{-1}(C)=C$. A point $x$ is in $C$ if and only if $T^n(x)\in C$, for every $n\in\mathbb{N}$, and so
$T_A^{-1}(C)=C$. Since $T_A$ is quasi-ergodic for $\mu|_A$, one of the sets $A\cap C$ and $A\setminus C$ is a null set. Let
$\mu(A\cap C)=0$. For almost every $x\in C$ there is $n$ with $T^n(x)\in A$, and then $T^n(x)\in A\cap C$. So $C$ is contained in
$\bigcup_{n\geq0}T^{-n}(A\cap C)$ up to a null set, and $\mu(C)=0$, because $T$ is nonsingular ({prf:ref}`prop-nonsingular-maps`(1)). If
$\mu(A\setminus C)=0$, then $\mu(X\setminus C)=0$ in the same way. By {prf:ref}`thm-ergodicity-and-invariant-sets`(1) the map $T$ is
quasi-ergodic.
:::

The condition in (1) on the points that return cannot be omitted. Let $X=\{a,b\}\cup\mathbb{N}$ with counting measure, and let $T(a)=T(b)=0$
and $T(k)=k+1$ for $k\in\mathbb{N}$. The orbits of any two points meet, and so only $\varnothing$ and $X$ are invariant and $T$ is
quasi-ergodic. But $a$ and $b$ do not return to $\{a,b\}$, and by our convention $T_{\{a,b\}}$ fixes them. For the second claim of (1) the
condition on the returns is not enough. The map $x\mapsto x+1$ of $\mathbb{Z}$ is ergodic for counting measure
({prf:ref}`ex-ergodic-maps`(3)), and every point of $\mathbb{N}$ returns to $\mathbb{N}$, but the map that it induces on $\mathbb{N}$ does
not preserve counting measure. The condition on the visits in (2) cannot be omitted either: the identity map of a space with two points of
positive measure is not ergodic, but the map that it induces on a set with one point is.

:::{prf:corollary} Induced maps of ergodic maps
:label: cor-induced-maps-of-ergodic-maps

Let $T\colon X\to X$ be ergodic for the finite measure $\mu$, and let $A\in\mathcal{A}$. Then $T_A$ is ergodic for $\mu|_A$. If $\mu(A)>0$,
then $T_A$ is ergodic for the probability measure $\mu(A)^{-1}\mu|_A$.
:::

:::{prf:proof}
The map $T$ is conservative by {prf:ref}`thm-finite-invariant-measures-are-conservative`(2), and
{prf:ref}`thm-ergodicity-of-induced-maps`(1) applies. The second claim follows with {prf:ref}`prop-rules-for-ergodic-maps`(1).
:::

(sec-rt-kac-formula)=
## Kac's formula

:::{prf:theorem} Kac's formula
:label: thm-kac-formula

Let $T\colon X\to X$ preserve the finite measure $\mu$, and let $A\in\mathcal{A}$. Then

$$
\int_A\tau_A\,d\mu=\mu\Big(\bigcup_{n\geq0}T^{-n}(A)\Big).
$$
:::

:::{prf:proof}
{prf:ref}`lem-return-times-and-first-visits` for $E=X$ says that

$$
\mu(X)=\sum_{k=1}^n\mu\big(\{x\in A:\tau_A(x)\geq k\}\big)+\mu\big(D_n(A,X)\big),
$$

where $D_n(A,X)$ is the set of the points $x$ with $T^i(x)\notin A$ for $0\leq i<n$. These sets decrease to the complement of
$V=\bigcup_{n\geq0}T^{-n}(A)$. Since $\mu$ is finite, $\mu(D_n(A,X))\to\mu(X)-\mu(V)$ for $n\to\infty$, and therefore

$$
\mu(V)=\sum_{k\geq1}\mu\big(\{x\in A:\tau_A(x)\geq k\}\big)=\int_A\tau_A\,d\mu .
$$

The second equation holds because $\tau_A$ is the sum of the functions $1_{\{\tau_A\geq k\}}$ with $k\geq1$
({prf:ref}`prop-integral-of-nonnegative-functions`(2)).
:::

:::{prf:corollary} Kac's formula for ergodic maps
:label: cor-kac-formula-for-ergodic-maps

Let $T\colon X\to X$ be ergodic for the finite measure $\mu$, and let $A\in\mathcal{A}$ with $\mu(A)>0$. Then

$$
\int_A\tau_A\,d\mu=\mu(X).
$$
:::

:::{prf:proof}
By {prf:ref}`thm-orbits-of-ergodic-maps` almost every orbit visits $A$. So the set on the right-hand side of the formula in
{prf:ref}`thm-kac-formula` is conull.
:::

:::{prf:corollary} Kac's lemma
:label: cor-kac-lemma

Let $T\colon X\to X$ be ergodic for $\mu$, let $\mu(X)=1$, and let $A\in\mathcal{A}$ with $\mu(A)>0$. Then $\tau_A(x)<\infty$ for almost
every $x\in A$, the function $\tau_A$ is integrable over $A$, and

$$
\int_A\tau_A\,d\mu=1 .
$$

So the mean value of the return time for the probability measure $\mu(A)^{-1}\mu|_A$ is $\frac1{\mu(A)}$.
:::

:::{prf:proof}
The value of the integral is {prf:ref}`cor-kac-formula-for-ergodic-maps` for $\mu(X)=1$. A nonnegative measurable function with a finite
integral is finite almost everywhere ({prf:ref}`prop-markov-inequality`(3)).
:::

For a finite invariant measure that is not ergodic {prf:ref}`thm-kac-formula` still gives $\int_A\tau_A\,d\mu\leq\mu(X)$. So the mean return
time to a set $A$ of positive measure is at most $\mu(X)/\mu(A)$. If $T$ is the identity map, then $\tau_A=1$ on $A$, and the integral is
$\mu(A)$.

If $T$ is bijective, then the points of $X$ can be sorted by the time that has passed since their last visit to $A$, and a formula of the
same kind holds for every invariant measure, finite or not.

:::{prf:proposition} Kac's formula for bijective maps
:label: prop-kac-formula-for-bijective-maps

Let $T\colon X\to X$ be bijective, let $T$ and $T^{-1}$ be measurable, let $T$ preserve the measure $\mu$, and let $A\in\mathcal{A}$. Then

$$
\int_A\tau_A\,d\mu=\mu\Big(\bigcup_{n\geq0}T^n(A)\Big).
$$
:::

:::{prf:proof}
For $k\in\mathbb{N}$ let $A_k=\{x\in A:\tau_A(x)>k\}$. A point $y=T^k(x)$ is in $T^k(A_k)$ if and only if $x\in A$ and $T^i(x)\notin A$ for
$1\leq i\leq k$, that is, if and only if $y\in T^k(A)$ and $y\notin T^{k-i}(A)$ for $1\leq i\leq k$. So
$T^k(A_k)=T^k(A)\setminus\bigcup_{j<k}T^j(A)$. These sets are disjoint, their union is $\bigcup_{n\geq0}T^n(A)$, and
$\mu(T^k(A_k))=\mu(A_k)$, because $T^k$ is bijective and preserves $\mu$. Hence

$$
\mu\Big(\bigcup_{n\geq0}T^n(A)\Big)=\sum_{k\geq0}\mu(A_k)=\int_A\tau_A\,d\mu ,
$$

since $\tau_A$ is the sum of the functions $1_{\{\tau_A>k\}}$ with $k\geq0$.
:::

The set on the right consists of the points $x$ for which $T^{-n}(x)$ lies in $A$ for some $n\geq0$, that is, of those whose backward orbits
meet $A$. In {prf:ref}`thm-kac-formula` it is the forward orbits that count. For the map $x\mapsto x+1$ of $\mathbb{Z}$ with counting
measure and $A=\{0\}$ both sides of the proposition are infinite. For conservative maps the two sets are equal almost everywhere.

:::{prf:proposition} Visits in both directions of time
:label: prop-visits-in-both-directions-of-time

Let $T\colon X\to X$ be bijective, let $T$ and $T^{-1}$ be measurable, let $T$ be conservative for $\mu$, and let $A\in\mathcal{A}$. Then
the sets

$$
\bigcup_{n\geq0}T^{-n}(A),\qquad\bigcup_{n\geq0}T^n(A),\qquad\text{and}\qquad\bigcup_{k\in\mathbb{Z}}T^k(A)
$$

are equal almost everywhere.
:::

:::{prf:proof}
The map $T^{-1}$ is conservative for $\mu$ by {prf:ref}`prop-operations-on-conservative-maps`(5). By the recurrence theorem
({prf:ref}`thm-poincare-recurrence`(1)) there is a null set $N$ such that every point of $A\setminus N$ returns to $A$ infinitely often
under $T^{-1}$. The sets $T^{-k}(N)$ with $k\in\mathbb{N}$ are null sets ({prf:ref}`prop-nonsingular-maps`(1)). Let $x$ be a point in none
of them, and let $T^k(x)\in A$ with $k\in\mathbb{N}$. Then $T^k(x)\in A\setminus N$, and there is an integer $m\geq k$ with
$T^{-m}(T^k(x))\in A$. With $j=m-k\geq0$ this says that $T^{-j}(x)\in A$, that is, $x\in T^j(A)$. So the first set is contained in the
second one almost everywhere. The same argument for $T^{-1}$ in the place of $T$ gives the other inclusion, and the third set is the union
of the first two.
:::

The measure need not be invariant here. For the map $x\mapsto x+1$ of $\mathbb{Z}$, which is not conservative for counting measure, and
$A=\{0\}$ the three sets are different.

:::{prf:corollary} Visits in both directions of time for finite measures
:label: cor-visits-in-both-directions-for-finite-measures

Let $T\colon X\to X$ be bijective, let $T$ and $T^{-1}$ be measurable, let $T$ preserve the finite measure $\mu$, and let $A\in\mathcal{A}$.
Then the sets $\bigcup_{n\geq0}T^{-n}(A)$, $\bigcup_{n\geq0}T^n(A)$, and $\bigcup_{k\in\mathbb{Z}}T^k(A)$ are equal almost everywhere.
:::

:::{prf:proof}
The map $T$ is conservative by {prf:ref}`thm-finite-invariant-measures-are-conservative`(2), and
{prf:ref}`prop-visits-in-both-directions-of-time` applies.
:::

For a conservative map the measure $\mu$ itself, and not only the integral of the return time, can be computed from $\mu|_A$: one lets the
points of $A$ move until they return.

:::{prf:theorem} An invariant measure from the levels over a set
:label: thm-measure-from-the-levels-over-a-set

Let $T\colon X\to X$ be conservative for $\mu$ and preserve $\mu$, let $A\in\mathcal{A}$, and let $V=\bigcup_{n\geq0}T^{-n}(A)$. Then

$$
\mu(E\cap V)=\sum_{k\geq0}\mu\big(\{x\in A:\tau_A(x)>k,\ T^k(x)\in E\}\big)\qquad\text{for every }E\in\mathcal{A},
$$

and in particular $\int_A\tau_A\,d\mu=\mu(V)$.
:::

:::{prf:proof}
Let $m(E)$ be the sum on the right-hand side. It defines a measure $m$ on $\mathcal{A}$. We show first that $m(E)\leq\mu(E)$, with equality
if $E\subseteq A$. If $x\in A$, $\tau_A(x)>k\geq1$, and $T^k(x)\in E$, then $T^k(x)\notin A$. So for $E\subseteq A$ only the term with $k=0$
is not zero, and it is $\mu(E)$. If $E\cap A=\varnothing$, then the term with $k=0$ is zero, and the other ones are at most
$\mu(\{x\in A:\tau_A(x)\geq k,\,T^k(x)\in E\})$. So $m(E)\leq\mu(E)$ by {prf:ref}`lem-return-times-and-first-visits`. The general case
follows by dividing $E$ into $E\cap A$ and $E\setminus A$.

Next we show that $T$ preserves $m$. For $E\in\mathcal{A}$ we have

$$
\begin{aligned}
m(T^{-1}(E))&=\sum_{k\geq1}\mu\big(\{x\in A:\tau_A(x)\geq k,\ T^k(x)\in E\}\big)\\
&=\sum_{k\geq1}\mu\big(\{x\in A:\tau_A(x)>k,\ T^k(x)\in E\}\big)\\
&\qquad+\sum_{k\geq1}\mu\big(\{x\in A:\tau_A(x)=k,\ T_A(x)\in E\}\big).
\end{aligned}
$$

By {prf:ref}`thm-induced-maps-of-conservative-maps` the last sum is $\mu(A\cap T_A^{-1}(E))=\mu(A\cap E)$. This is the term with $k=0$ in
the definition of $m(E)$, and so $m(T^{-1}(E))=m(E)$.

By {prf:ref}`thm-poincare-recurrence`(1) almost every $x\in A$ returns to $A$ infinitely often, and then $T^k(x)\in V$ for every
$k\in\mathbb{N}$. So $m(X\setminus V)=0$, and it remains to show that $m(E)=\mu(E)$ for every measurable set $E\subseteq V$.

First let $\mu(A)<\infty$. For $n\in\mathbb{N}$ the set $F=T^{-n}(A)$ satisfies $m(F)=m(A)=\mu(A)=\mu(F)<\infty$. Since $m\leq\mu$, it
follows that $m(E)=\mu(E)$ for every measurable set $E\subseteq F$. The set $V$ is the union of these countably many sets $F$, and so the
equation holds for every measurable set $E\subseteq V$.

Now let $A$ be arbitrary, and let $E\subseteq V$ be measurable. If $m(E)=\infty$, then $\mu(E)=\infty$. Let $m(E)<\infty$. For
$k\in\mathbb{N}$ let $A_k=\{x\in A:\tau_A(x)>k,\,T^k(x)\in E\}$, and let $A'=\bigcup_{k\geq0}A_k$ and $V'=\bigcup_{n\geq0}T^{-n}(A')$. Then
$\mu(A')\leq\sum_{k\geq0}\mu(A_k)=m(E)<\infty$, and so the formula of the theorem holds for $A'$. We show that $E\subseteq V'$ almost
everywhere, and that

$$
A_k=\{x\in A':\tau_{A'}(x)>k,\ T^k(x)\in E\}\qquad\text{for every }k\in\mathbb{N}.
$$

Then the formula for $A'$ says that $\mu(E)=\mu(E\cap V')=\sum_{k\geq0}\mu(A_k)=m(E)$.

Almost every $x\in E$ returns to $E$ infinitely often, and since $x\in V$, there are integers $0\leq i\leq n$ with $T^i(x)\in A$ and
$T^n(x)\in E$. Let $j$ be the greatest integer with $j\leq n$ and $T^j(x)\in A$. Then $T^j(x)\in A_{n-j}\subseteq A'$, and so $x\in V'$. For
the second claim, $A_k$ is contained in the set on the right, because $A'\subseteq A$ and therefore $\tau_{A'}\geq\tau_A$. Conversely let
$x\in A'$ with $\tau_{A'}(x)>k$ and $T^k(x)\in E$, and let $j$ be the greatest integer with $j\leq k$ and $T^j(x)\in A$. Then
$T^j(x)\in A_{k-j}\subseteq A'$, and hence $j=0$. So $\tau_A(x)>k$, that is, $x\in A_k$.

For $E=X$ the formula is the last claim, since $\tau_A$ is the sum of the functions $1_{\{\tau_A>k\}}$ with $k\geq0$.
:::

For a finite measure this contains {prf:ref}`thm-kac-formula`. The sets $\{x\in A:\tau_A(x)>k\}$ with $k\in\mathbb{N}$ are the levels of a
tower over $A$, in which a point climbs from level to level until its orbit returns to $A$, and the theorem says that $\mu$, restricted to
$V$, is the image of the measure of this tower under the map that takes the point over $x$ in the level $k$ to $T^k(x)$. This tower is the
Kakutani tower over the induced map; see {prf:ref}`thm-tower-over-the-induced-map`.

:::{prf:corollary} The levels over a set for finite measures
:label: cor-levels-over-a-set-for-finite-measures

Let $T\colon X\to X$ preserve the finite measure $\mu$, and let $A\in\mathcal{A}$ be a set such that for almost every $x\in X$ there is
$n\in\mathbb{N}$ with $T^n(x)\in A$. Then

$$
\mu(E)=\sum_{k\geq0}\mu\big(\{x\in A:\tau_A(x)>k,\ T^k(x)\in E\}\big)\qquad\text{for every }E\in\mathcal{A}.
$$
:::

:::{prf:proof}
The map $T$ is conservative by {prf:ref}`thm-finite-invariant-measures-are-conservative`(2), and the set $V$ in
{prf:ref}`thm-measure-from-the-levels-over-a-set` is conull. So $\mu(E)=\mu(E\cap V)$ for every $E\in\mathcal{A}$.
:::

:::{prf:corollary} Return times and infinite measures
:label: cor-return-times-and-infinite-measures

Let $T\colon X\to X$ be conservative and ergodic for $\mu$, and let $A\in\mathcal{A}$ with $\mu(A)>0$. Then $\int_A\tau_A\,d\mu=\mu(X)$. In
particular $\tau_A$ is integrable over $A$ if and only if $\mu$ is finite.
:::

:::{prf:proof}
By {prf:ref}`thm-orbits-of-ergodic-maps` almost every orbit visits $A$. So the set $V$ in {prf:ref}`thm-measure-from-the-levels-over-a-set`
has the measure $\mu(X)$.
:::

(sec-rt-examples)=
## Examples

:::{prf:example} Return times
:label: ex-return-times

Let $\lambda$ be the Haar measure on $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with $\lambda(\mathbb{T})=1$, and let
$\pi\colon\mathbb{R}\to\mathbb{T}$ be the projection.

1. Let $T(u)=u+\pi(\frac1q)$ with an integer $q\geq1$, and let $A=\pi([0,\frac1q))$. Then $\tau_A(u)=q$ for every $u\in A$, and $T_A$ is the
   identity on $A$.
1. Let $E_2(u)=2u$ on $\mathbb{T}$, and let $A=\pi([\frac12,1))$. For every $k\geq1$ the points of $A$ with the return time $k$ are the
   points $\pi(x)$ with $\frac12+2^{-k-1}\leq x<\frac12+2^{-k}$, and so they form a set of the measure $2^{-k-1}$. The point $\pi(\frac12)$
   is the only point of $A$ that does not return to $A$.
1. Let $T$ be Boole's transformation, $T(x)=x-\frac1x$ for $x\neq0$ and $T(0)=0$, and let $A=[-1,1]$. For Lebesgue measure almost every
   point of $A$ has a finite return time to $A$, but the return time is not integrable over $A$.
:::

:::{prf:proof}
(1) If $0\leq x<\frac1q$ and $0<i<q$, then $x+\frac iq$ is in $[\frac1q,1)$. So the point $\pi(x)$ returns to $A$ first at the time $q$, and
$T^q$ is the identity.

(2) Let $x=\frac12+t$ with $0<t<\frac12$, and let $k\geq1$ be the integer with $2^{-k-1}\leq t<2^{-k}$. For $1\leq i\leq k$ the point
$E_2^i(\pi(x))$ is $\pi(2^it)$. For $i<k$ we have $0<2^it<\frac12$, and for $i=k$ we have $\frac12\leq2^kt<1$. So $\tau_A(\pi(x))=k$. The
measure of the image of an interval in $[0,1)$ is its length ({prf:ref}`ex-measure-preserving-maps`). The point $\pi(\frac12)$ is mapped to
the fixed point $0$, which is not in $A$.

(3) By {prf:ref}`ex-boole-transformation` the map $T$ preserves Lebesgue measure and is conservative, and so almost every point of $A$
returns to $A$. We show that every orbit visits $A$. Then the last claim follows from {prf:ref}`thm-measure-from-the-levels-over-a-set` with
$V=\mathbb{R}$. If an orbit avoided $A$, all its points would lie in $(1,\infty)$, or all in $(-\infty,-1)$, because $T$ maps $(1,\infty)$
into $(0,\infty)$ and $T(-x)=-T(x)$. In the first case the numbers $x_n=T^n(x)$ would decrease to a number $l\geq1$ with $l=l-\frac1l$,
which is impossible, and the second case follows from the first one.
:::

In (2) the integral of the return time is $\sum_{k\geq1}k\,2^{-k-1}=1$, as Kac's lemma requires, since $E_2$ is ergodic
({prf:ref}`ex-eigenvalues-on-the-circle`(2)). The induced map $T_A$ takes each of the arcs of points with the same return time onto $A$.

% history

Kakutani's paper of 1943 defines the transformation that an invertible, measure-preserving, conservative, and ergodic transformation of a
$\sigma$-finite measure space induces on a set of positive measure, and states that it is ergodic and preserves the measure (§ 3, pp.
636–637 of {cite}`Kakutani1943`). In that paper a transformation $\varphi$ is called ergodic if for all sets $A$ and $B$ of positive measure
some image $\varphi^n(A)$ with $n\geq1$ meets $B$ in a set of positive measure, and this includes that $\varphi$ is conservative (p. 636 of
{cite}`Kakutani1943`). The paper gives definitions and results and leaves the details to another occasion (p. 635 of {cite}`Kakutani1943`).
A transformation that is isomorphic to an induced transformation of $\varphi$ is called a derivative of $\varphi$, and a derivative of a
derivative of $\varphi$ is again one (Lemma 3, p. 637 of {cite}`Kakutani1943`); the reason is {prf:ref}`prop-inducing-in-steps`. Two
transformations are called equivalent if they have a common derivative (p. 638 of {cite}`Kakutani1943`). The measures on the subsets are not
normalised there (p. 635 of {cite}`Kakutani1943`). If they are normalised, one obtains the relation that is called Kakutani equivalence
today; see {prf:ref}`def-kakutani-equivalence`.

The theorem on the mean return time is in a paper of Kac of 1947 on recurrence in stochastic processes. It says that the integral of the
return time over a set of positive measure is $1$, for a one-to-one, ergodic, measure-preserving transformation of a space of measure one
(Theorem $2'$, p. 1006 of {cite}`Kac1947`). Halmos's lectures of 1956 report it, without a proof, in the form that the average time a point
of $E$ needs to return to $E$ is the reciprocal of the measure of $E$, and add that this is false for transformations that are not ergodic
(p. 33 of {cite}`Halmos1956`). The survey of Frantzikinakis and McCutcheon gives the theorem in the same form for maps that need not be
invertible (Theorem 3.3, p. 64 of {cite}`FrantzikinakisMcCutcheon2023`).

Weiss's article on the work of Rokhlin describes the tower over a set $A$ in the case of an ergodic transformation, where the $k$th floor
consists of the points of $T^k(A)$ that do not lie in a lower one, and calls it Kakutani's skyscraper (p. 620 of {cite}`Weiss1989Rokhlin`).
The floors are the sets $T^k(A_k)$ in the proof of {prf:ref}`prop-kac-formula-for-bijective-maps`. Hochman's lecture notes prove Kac's
formula for ergodic invertible maps by a similar division of the space and extend it, by means of the natural extension, to ergodic maps of
standard Borel spaces that need not be invertible (Theorem 3.3.1, p. 21, and Example 5.3.2, p. 53 of {cite}`Hochman2013`).

The proofs without invertibility given here follow the book of Eisner, Farkas, Haase, and Nagel. For a map that preserves a probability
measure it contains the identity of {prf:ref}`lem-return-times-and-first-visits` for $n\geq1$ (Lemma 6.15, p. 102 of
{cite}`EisnerFarkasHaaseNagel2015`), {prf:ref}`thm-kac-formula` for sets of positive measure (Theorem 6.16, p. 103 of
{cite}`EisnerFarkasHaaseNagel2015`), and the invariance of the measure under the induced map (Theorem 6.23, p. 108 of
{cite}`EisnerFarkasHaaseNagel2015`); the ergodicity of the induced map is an exercise there (Exercise 7, p. 111 of
{cite}`EisnerFarkasHaaseNagel2015`). The survey of Danilenko and Silva states, for invertible nonsingular transformations and
$\sigma$-finite measures, that the map induced by a conservative transformation on a set of positive measure is conservative, and it reports
a form of Kac's formula for conservative and ergodic transformations of a probability space that need not preserve the measure (p. 235 of
{cite}`DanilenkoSilva2023`). The survey names as its source a paper of Silva and Thieullen of 1991 {cite:p}`SilvaThieullen1991`, which we
have not checked.

% formalisation-note

The formalisation links on this page point to Tau Ceti. Return times and Kac's formula for bijective maps are in
`TauCeti/Dynamics/Ergodic/ReturnTime.lean`, where the return time is an extended natural number and a case of the hitting times of Mathlib.
Induced maps are in `InducedMap.lean`, in the same directory, their ergodicity is in `InducedMap/Ergodic.lean`, and Kac's formula for maps
that need not be bijective is in `InducedMap/Kac.lean` (all by the Tau Ceti contributors). The Lean code fixes the points with an infinite
return time, as {prf:ref}`def-return-time-and-induced-map` does. The identity of {prf:ref}`lem-return-times-and-first-visits`, the
finiteness of the return times for conservative maps, and Kac's formula for bijective maps are there for arbitrary measures. The other
results on measures are there for finite measures only, and so {prf:ref}`thm-induced-maps-of-conservative-maps`,
{prf:ref}`thm-ergodicity-of-induced-maps`, and {prf:ref}`thm-measure-from-the-levels-over-a-set` and
{prf:ref}`cor-return-times-and-infinite-measures` are formalised in part. That almost every orbit visits a set in both directions of time or
in none is there for finite measures, which is {prf:ref}`cor-visits-in-both-directions-for-finite-measures`.
{prf:ref}`thm-ergodicity-of-induced-maps`(2) and {prf:ref}`prop-inducing-in-steps` are not among the formalised results.
