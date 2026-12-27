(sec-covering-theorems)=
# Covering theorems

A covering theorem selects disjoint sets from a large family of balls, or of similar sets, in such a way that the selected sets still
cover almost all points of a given set. Such theorems lead from information about small balls to information about the measure of large
sets. They are the main tool for the differentiation of measures and for the change of variables in integrals.

This page contains, as its main results, Vitali's covering theorem ({prf:ref}`thm-vitali-covering`), which needs an estimate for the
measure of enlarged balls, and Besicovitch's covering theorem ({prf:ref}`thm-besicovitch-covering`), which holds in normed spaces of
finite dimension and yields coverings up to null sets for every s-finite measure
({prf:ref}`thm-besicovitch-covering-almost-everywhere`).

It also contains Vitali's covering lemma ({prf:ref}`lem-vitali-disjoint-subfamily` and {prf:ref}`cor-vitali-lemma-for-balls`), the
measures for which the measure of a small ball controls the measure of the ball of twice the radius ({prf:ref}`def-doubling-measure`
and {prf:ref}`prop-doubling-measures`), and Vitali's theorem for them ({prf:ref}`cor-vitali-covering-for-doubling-measures`).

**Conventions.** In a metric space $X$ with the metric $d$ we write $B(x,r)=\{y\in X:d(x,y)<r\}$ for the open ball and
$\overline{B}(x,r)=\{y\in X:d(x,y)\leq r\}$ for the closed ball with centre $x$ and radius $r$. A measure on $X$ is always defined on a
$\sigma$-algebra that contains the open sets. For an arbitrary subset $A$ of $X$ the number $\mu^{*}(A)$ is the outer measure of
{prf:ref}`def-almost-everywhere`, and $A$ is negligible if $\mu^{*}(A)=0$. We say that a family of sets $(B_i)_{i\in I}$ is
*disjoint* if $B_i\cap B_j=\emptyset$ for $i\neq j$. If $X$ is separable, then every disjoint family of sets with nonempty interior
is countable, because each of them contains a point of a countable dense set.

(sec-ct-lemma)=
## Vitali's covering lemma

:::{prf:lemma} Vitali's covering lemma
:label: lem-vitali-disjoint-subfamily

Let $(B_i)_{i\in I}$ be a family of nonempty subsets of a set $X$, let $(\delta_i)_{i\in I}$ be a bounded family of real numbers
$\delta_i\geq0$, and let $\tau>1$. There is a set $J\subseteq I$ such that the family $(B_j)_{j\in J}$ is disjoint, and such that for
every $i\in I$ there is $j\in J$ with

$$
B_i\cap B_j\neq\emptyset\qquad\text{and}\qquad\delta_i\leq\tau\delta_j .
$$
:::

:::{prf:proof}
We say that a set $J\subseteq I$ is *admissible* if $(B_j)_{j\in J}$ is disjoint, and if for every $i\in I$ for which $B_i$ meets one
of the sets $B_j$ with $j\in J$ there is $j\in J$ with $B_i\cap B_j\neq\emptyset$ and $\delta_i\leq\tau\delta_j$. The empty set is
admissible, and the union of a nonempty chain of admissible sets is admissible. By {prf:ref}`thm-zorn-lemma`(2) there is a maximal
admissible set $J$. We show that every $B_i$ meets one of the sets $B_j$ with $j\in J$; then $J$ has the required properties.

Suppose that the set $I'$ of the indices $i\in I$ for which $B_i$ is disjoint from all $B_j$ with $j\in J$ is not empty, and let
$m=\sup_{i\in I'}\delta_i$. There is $k\in I'$ with $m\leq\tau\delta_k$. If $m>0$ this holds because $m/\tau<m$, and if $m=0$ every
$k\in I'$ will do. The set $J\cup\{k\}$ is strictly larger than $J$, because $B_k$ is not empty. The family $(B_j)_{j\in J\cup\{k\}}$ is
disjoint. Let $B_i$ meet one of its members. If $B_i$ meets some $B_j$ with $j\in J$, we use that $J$ is admissible. Otherwise $i\in I'$,
and $B_i$ meets $B_k$, and $\delta_i\leq m\leq\tau\delta_k$. So $J\cup\{k\}$ is admissible, and this contradicts the choice of $J$.
:::

:::{prf:corollary} Vitali's covering lemma for balls
:label: cor-vitali-lemma-for-balls

Let $X$ be a metric space, let $x_i\in X$ and $r_i\geq0$ for the indices $i$ of a set $I$, suppose that the numbers $r_i$ are bounded, and
let $\tau>3$. There is a set $J\subseteq I$ such that the balls $\overline{B}(x_j,r_j)$ with $j\in J$ are disjoint, and such that every
ball $\overline{B}(x_i,r_i)$ with $i\in I$ is contained in a ball $\overline{B}(x_j,\tau r_j)$ with $j\in J$. If all $r_i$ are positive,
the same holds for the open balls.
:::

:::{prf:proof}
We apply {prf:ref}`lem-vitali-disjoint-subfamily` to the balls, with $\delta_i=r_i$ and with the number $\tau'=\frac12(\tau-1)>1$ in
place of $\tau$. Let $i\in I$, and let $j\in J$ be such that the balls with the indices $i$ and $j$ have a common point and
$r_i\leq\tau'r_j$. Then $d(x_i,x_j)\leq r_i+r_j$. So every point $y$ of the closed ball with the index $i$ satisfies
$d(y,x_j)\leq2r_i+r_j\leq(2\tau'+1)r_j=\tau r_j$. For open balls the first inequality is strict.
:::

(sec-ct-vitali)=
## Vitali's covering theorem

:::{prf:theorem} Vitali's covering theorem
:label: thm-vitali-covering

Let $\mu$ be a locally finite measure on a separable metric space $X$, let $A\subseteq X$ be an arbitrary set, and let $C\geq0$ be a real
number. Let $(B_i)_{i\in I}$ be a family of closed subsets of $X$ with nonempty interior, and for every $i\in I$ let $x_i\in X$ and
$r_i\geq0$ be such that

$$
B_i\subseteq\overline{B}(x_i,r_i)\qquad\text{and}\qquad\mu\big(\overline{B}(x_i,3r_i)\big)\leq C\,\mu(B_i).
$$

Suppose that for every $x\in A$ and every $\varepsilon>0$ there is $i\in I$ with $x_i=x$ and $r_i\leq\varepsilon$. Then there is a
countable set $J\subseteq I$ such that the family $(B_j)_{j\in J}$ is disjoint and the set $A\setminus\bigcup_{j\in J}B_j$ is negligible.
:::

:::{prf:proof}
Since $\mu$ is locally finite, we can choose for every $x\in X$ a number $R(x)$ with $0<R(x)\leq1$ and
$\mu(\overline{B}(x,9R(x)))<\infty$. The assumption on $A$ still holds if we keep only the indices $i$ with $r_i\leq R(x_i)$, and we do
so. {prf:ref}`lem-vitali-disjoint-subfamily` with $\delta_i=r_i$ and $\tau=2$ gives a set $J\subseteq I$ such that $(B_j)_{j\in J}$ is
disjoint, and such that for every $i\in I$ there is $j\in J$ with $B_i\cap B_j\neq\emptyset$ and $r_i\leq2r_j$. The set $J$ is countable,
because the sets $B_j$ have nonempty interior. Let $A'=A\setminus\bigcup_{j\in J}B_j$. By {prf:ref}`thm-second-countable-lindelof`,
countably many of the balls $B(x,R(x))$ cover $X$. So it suffices to show that $A'\cap B(x,R(x))$ is negligible for every $x\in X$.

We fix $x$, and put $R=R(x)$ and $K=\{j\in J:B_j\cap\overline{B}(x,R)\neq\emptyset\}$. We claim that $\sum_{j\in K}\mu(B_j)<\infty$. Since
the sets $B_j$ are disjoint, it is enough to find a set of finite measure that contains all $B_j$ with $j\in K$. If $j\in K$ and
$y\in B_j$, then $d(y,x)\leq2r_j+R$. Let $\varrho=\sup_{j\in K}r_j$. If $\varrho\leq R$, then $B_j\subseteq\overline{B}(x,3R)$ for all
$j\in K$. If $\varrho>R$, there is $k\in K$ with $r_k>\varrho/2$. Then $d(x,x_k)\leq R+r_k$, and so

$$
d(y,x_k)\leq2r_j+2R+r_k\leq4\varrho+r_k\leq9r_k\leq9R(x_k)
$$

for all $j\in K$ and $y\in B_j$. In both cases the set we found has finite measure by the choice of the numbers $R(x)$.

Let $\varepsilon>0$, and let $F\subseteq K$ be a finite set with $\sum_{j\in K\setminus F}\mu(B_j)\leq\varepsilon$. Let
$z\in A'\cap B(x,R)$. The set $\bigcup_{j\in F}B_j$ is closed and does not contain $z$. So there is $i\in I$ with $x_i=z$ such that
$\overline{B}(z,r_i)$ is contained in $\overline{B}(x,R)$ and does not meet any $B_j$ with $j\in F$. There is $j\in J$ with
$B_i\cap B_j\neq\emptyset$ and $r_i\leq2r_j$. Since $B_i\subseteq\overline{B}(z,r_i)$, we have $j\in K\setminus F$. Moreover
$d(z,x_j)\leq r_i+r_j\leq3r_j$. We have shown that

$$
A'\cap B(x,R)\subseteq\bigcup_{j\in K\setminus F}\overline{B}(x_j,3r_j),
$$

and the measure of the right-hand side is at most $\sum_{j\in K\setminus F}C\mu(B_j)\leq C\varepsilon$. Since $\varepsilon$ was arbitrary,
$A'\cap B(x,R)$ is negligible.
:::

With a number $\tau>1$ close to $1$ in place of $\tau=2$, the same proof works if the factor $3$ in the assumption is replaced by any
number larger than $2$. The sets $B_i$ do not have to be balls, and they do not have to contain the points $x_i$; they only have to fill a
fixed proportion of the enlarged balls.

:::{prf:definition} Doubling measures
:label: def-doubling-measure

Let $\mu$ be a measure on a metric space $X$. The measure $\mu$ is *uniformly locally doubling* if there are real numbers $C\geq0$
and $r_0>0$ such that

$$
\mu\big(\overline{B}(x,2r)\big)\leq C\,\mu\big(\overline{B}(x,r)\big)\qquad\text{for all }x\in X\text{ and }0<r\leq r_0 .
$$

It is *doubling* if there is a real number $C\geq0$ such that this inequality holds for all $x\in X$ and all $r>0$.
:::

:::{prf:proposition} Doubling measures and enlarged balls
:label: prop-doubling-measures

1. Let $\mu$ be a uniformly locally doubling measure on a metric space $X$, and let $K>0$. There are real numbers $C_K\geq0$ and
   $r_K>0$ such that

   $$
   \mu\big(\overline{B}(x,tr)\big)\leq C_K\,\mu\big(\overline{B}(x,r)\big)\qquad\text{for all }x\in X,\ 0<r\leq r_K,\ \text{and }0<t\leq K.
   $$

1. Let $V$ be a real normed space of finite dimension $n\geq1$, and let $\mu$ be a Haar measure on $V$. Then
   $\mu(\overline{B}(x,2r))=2^n\mu(\overline{B}(x,r))$ for all $x\in V$ and $r>0$. So $\mu$ is doubling.
:::

:::{prf:proof}
(1) Let $C$ and $r_0$ be as in {prf:ref}`def-doubling-measure`, where we may assume that $C\geq1$. Choose an integer $m\geq0$ with
$2^m\geq K$. If $0<r\leq2^{-m}r_0$, then we can apply the inequality to the radii $r,2r,\dots,2^{m-1}r$, and obtain
$\mu(\overline{B}(x,2^mr))\leq C^m\mu(\overline{B}(x,r))$. This gives the claim with $C_K=C^m$ and $r_K=2^{-m}r_0$, because
$\overline{B}(x,tr)\subseteq\overline{B}(x,2^mr)$ for $t\leq K$.

(2) By {prf:ref}`prop-haar-measures-on-vector-spaces`(5) the closed ball of radius $r$ has the measure $r^n\mu(B)$, where $B$ is
the open unit ball.
:::

:::{prf:corollary} Vitali's covering theorem for doubling measures
:label: cor-vitali-covering-for-doubling-measures

Let $\mu$ be a locally finite and uniformly locally doubling measure on a separable metric space $X$. Let $A\subseteq X$ be an arbitrary
set, and let $\mathcal{B}$ be a set of closed balls with positive radii such that every point of $A$ belongs to balls in $\mathcal{B}$
with arbitrarily small radii. Then there is a countable set of disjoint balls in $\mathcal{B}$ whose union contains almost every point of
$A$.

In particular this holds for Lebesgue measure on $\mathbb{R}^n$ with $n\geq1$ and for the balls of an arbitrary norm. The balls for the
norm $\max_i|x_i|$ are the cubes with sides parallel to the coordinate axes.
:::

:::{prf:proof}
By {prf:ref}`prop-doubling-measures`(1) there are $C\geq0$ and $r_0>0$ with $\mu(\overline{B}(y,7r))\leq C\mu(\overline{B}(y,r))$
for all $y\in X$ and $0<r\leq r_0$. Let $I$ be the set of the triples $i=(x,y,r)$ with $x\in A$, $0<r\leq r_0$,
$\overline{B}(y,r)\in\mathcal{B}$, and $x\in\overline{B}(y,r)$. For such $i$ we put $B_i=\overline{B}(y,r)$, $x_i=x$, and $r_i=2r$. Then
$B_i\subseteq\overline{B}(x_i,r_i)$ and $\overline{B}(x_i,3r_i)\subseteq\overline{B}(y,7r)$. So the assumptions of
{prf:ref}`thm-vitali-covering` hold, and that theorem gives the claim. Lebesgue measure is a Haar measure on $\mathbb{R}^n$, and it is
doubling for every norm by {prf:ref}`prop-doubling-measures`(2).
:::

(sec-ct-besicovitch)=
## Besicovitch's covering theorem

Vitali's theorem uses the measure to control the enlarged balls. In a normed space of finite dimension the geometry of balls can take the
place of this assumption, provided that the balls are centred at the points of the set that is to be covered. The following two lemmas
contain the geometric part of the argument.

:::{prf:lemma} Separated points in a ball of radius two
:label: lem-separated-points-in-a-ball

Let $V$ be a real normed space of finite dimension $n\geq1$.

1. If $\|x-y\|\geq1$ for any two different points $x$ and $y$ of a set $F\subseteq\overline{B}(0,2)$, then $F$ has at most $5^n$
   elements. We write $N(V)$ for the largest number of elements of such a set $F$.
1. There is a number $\delta$ with $0<\delta<1$ such that every set $F\subseteq\overline{B}(0,2)$ with $\|x-y\|\geq1-\delta$ for any
   two different points $x,y\in F$ has at most $N(V)$ elements.
:::

:::{prf:proof}
(1) Let $\mu$ be a Haar measure on $V$, and let $F$ have $m$ elements or, if $F$ is infinite, take $m$ of them. The open balls
$B(x,\frac12)$ around these points are disjoint, and they are contained in $B(0,\frac52)$. By
{prf:ref}`prop-haar-measures-on-vector-spaces`(5) we obtain $m(\frac12)^n\leq(\frac52)^n$, that is, $m\leq5^n$.

(2) Put $N=N(V)$, and suppose that there is no such $\delta$. Then for every integer $k\geq2$ there are points $x_{k,0},\dots,x_{k,N}$ in
$\overline{B}(0,2)$ with $\|x_{k,i}-x_{k,j}\|\geq1-\frac1k$ for $i\neq j$. The ball is compact by {prf:ref}`thm-riesz-compact-ball`. So
we can pass to a subsequence such that $x_{k,i}$ converges to a point $x_i$ for every $i$. Then $\|x_i-x_j\|\geq1$ for $i\neq j$, and
$x_0,\dots,x_N$ are $N+1$ points as in (1). This contradicts the definition of $N(V)$.
:::

:::{prf:lemma} Balls that meet a given ball
:label: lem-besicovitch-configurations

Let $V$ be a real normed space of finite dimension $n\geq1$, let $\delta$ be a number as in {prf:ref}`lem-separated-points-in-a-ball`(2),
and let $\tau=1+\frac\delta4$. Let $c_0,c_1,\dots,c_m$ be points of $V$, and let $r_0,r_1,\dots,r_m$ be positive numbers with the
following properties.

1. If $1\leq i<j\leq m$, then either $r_i\leq\|c_i-c_j\|$ and $r_j\leq\tau r_i$, or $r_j\leq\|c_i-c_j\|$ and $r_i\leq\tau r_j$.
1. If $1\leq i\leq m$, then $r_i\leq\|c_i-c_0\|\leq r_i+r_0$ and $r_0\leq\tau r_i$.

Then $m+1\leq N(V)$.
:::

:::{prf:proof}
A translation and a homothety do not change the assumptions. So we may assume that $c_0=0$ and $r_0=1$. By (2) we have

$$
r_i\geq\frac1\tau\geq1-\frac\delta4\qquad\text{and}\qquad r_i\leq\|c_i\|\leq r_i+1\qquad(1\leq i\leq m).
$$

Let $c_i'=c_i$ if $\|c_i\|\leq2$, and let $c_i'=\frac2{\|c_i\|}c_i$ if $\|c_i\|>2$. These points belong to $\overline{B}(0,2)$. We show
that $\|c_i'-c_j'\|\geq1-\delta$ for $0\leq i<j\leq m$. By the choice of $\delta$, this proves the lemma.

If $i=0$, then $\|c_j'\|$ is $2$ or $\|c_j\|\geq r_j\geq1-\frac\delta4$. So let $i,j\geq1$. If $\|c_i\|\leq2$ and $\|c_j\|\leq2$, then (1)
gives $\|c_i-c_j\|\geq\min(r_i,r_j)\geq1-\frac\delta4$. In the other cases we may exchange $i$ and $j$, and assume that $\|c_j\|>2$ and
$\|c_i\|\leq\|c_j\|$. Then we have the inequality

$$
\|c_i-c_j\|\geq\|c_j\|-1-\tfrac\delta2\|c_i\| .
$$ (eq-besicovitch-distance)

Indeed, if $r_j\leq\|c_i-c_j\|$, this follows from $r_j\geq\|c_j\|-1$. Otherwise $r_i\leq\|c_i-c_j\|$ and $r_j\leq\tau r_i$ by (1), and
then $r_i\geq\frac1\tau r_j\geq r_j-\frac\delta4r_j\geq\|c_j\|-1-\frac\delta4\tau r_i$, where $\tau r_i\leq2\|c_i\|$.

If $\|c_i\|\leq2$, then $\|c_j-c_j'\|=\|c_j\|-2$, and {eq}`eq-besicovitch-distance` gives

$$
\|c_i'-c_j'\|\geq\|c_i-c_j\|-(\|c_j\|-2)\geq1-\tfrac\delta2\|c_i\|\geq1-\delta .
$$

Let $s=\|c_i\|>2$, and let $e=\frac s{\|c_j\|}c_j$. Then $\|c_j-e\|=\|c_j\|-s$, and $c_i'-c_j'=\frac2s(c_i-e)$. By
{eq}`eq-besicovitch-distance` we have $\|c_i-e\|\geq\|c_i-c_j\|-(\|c_j\|-s)\geq s-1-\frac\delta2s$. Hence
$\|c_i'-c_j'\|\geq2-\frac2s-\delta\geq1-\delta$.
:::

:::{prf:theorem} Besicovitch's covering theorem
:label: thm-besicovitch-covering

Let $V$ be a real normed space of finite dimension $n\geq1$, and let $N=N(V)$, so that $N\leq5^n$. Let $(x_i)_{i\in I}$ be a family of
points of $V$, and let $(r_i)_{i\in I}$ be a bounded family of positive numbers. There are pairwise disjoint sets
$I_1,\dots,I_N\subseteq I$ with the following properties.

1. For every $k$ the balls $\overline{B}(x_i,r_i)$ with $i\in I_k$ are disjoint. In particular $I_k$ is countable.
1. For every $i\in I$ there is $j\in I_1\cup\dots\cup I_N$ with $x_i\in B(x_j,r_j)$.
:::

:::{prf:proof}
*Choice of balls.* Let $\delta$ and $\tau=1+\frac\delta4$ be as in {prf:ref}`lem-besicovitch-configurations`. By transfinite
recursion we choose indices $i(\alpha)\in I$ for ordinals $\alpha=0,1,\dots$ as follows. Suppose that $i(\beta)$ is chosen for all
$\beta<\alpha$, and let $I(\alpha)$ be the set of the indices $i\in I$ for which $x_i$ does not belong to any of the balls
$B(x_{i(\beta)},r_{i(\beta)})$ with $\beta<\alpha$. If $I(\alpha)=\emptyset$ we stop. If $I(\alpha)\neq\emptyset$, we choose
$i(\alpha)\in I(\alpha)$ with $\sup_{i\in I(\alpha)}r_i\leq\tau r_{i(\alpha)}$. This is possible because $\tau>1$ and the supremum is
positive and finite. The indices $i(\alpha)$ are different from each other, and $I$ is a set. So there is an ordinal $\lambda$ at which we
stop. This means that every $x_i$ belongs to a ball $B(x_{i(\alpha)},r_{i(\alpha)})$ with $\alpha<\lambda$. If $\beta<\alpha<\lambda$,
then $i(\alpha)\in I(\alpha)\subseteq I(\beta)$, and therefore

$$
r_{i(\beta)}\leq\|x_{i(\beta)}-x_{i(\alpha)}\|\qquad\text{and}\qquad r_{i(\alpha)}\leq\tau r_{i(\beta)} .
$$ (eq-besicovitch-choice)

*Choice of colours.* By transfinite recursion we define the colour $c(\alpha)$ of $\alpha<\lambda$ as the smallest integer $k\geq1$
such that $\overline{B}(x_{i(\alpha)},r_{i(\alpha)})$ is disjoint from all balls $\overline{B}(x_{i(\beta)},r_{i(\beta)})$ with
$\beta<\alpha$ and $c(\beta)=k$. We claim that there is always such an integer, and that $c(\alpha)\leq N$. Otherwise let $\alpha$ be the
first ordinal for which this fails. Then for every $k\in\{1,\dots,N\}$ there is $\beta_k<\alpha$ with $c(\beta_k)=k$ such that the balls
with the indices $i(\beta_k)$ and $i(\alpha)$ meet. The ordinals $\beta_1,\dots,\beta_N$ are different from each other. Put
$c_0=x_{i(\alpha)}$ and $r_0=r_{i(\alpha)}$, and let $c_k$ and $r_k$ be the centre and the radius of the ball with the index $i(\beta_k)$.
By {eq}`eq-besicovitch-choice` these $N+1$ balls have the properties in {prf:ref}`lem-besicovitch-configurations` with $m=N$. The lemma
gives $N+1\leq N$, a contradiction.

Let $I_k=\{i(\alpha):\alpha<\lambda,\ c(\alpha)=k\}$ for $1\leq k\leq N$. Two balls with different indices in $I_k$ are disjoint by the
definition of the colours. This proves (1), because $V$ is separable, and (2) holds by the choice of $\lambda$.
:::

:::{prf:theorem} Besicovitch's covering theorem for measures
:label: thm-besicovitch-covering-almost-everywhere

Let $V$ be a real normed space of finite dimension $n\geq1$, let $\mu$ be an s-finite measure on $V$, and let $A\subseteq V$ be an
arbitrary set. For every $x\in A$ let $\mathcal{R}_x\subseteq(0,\infty)$ be a set that contains arbitrarily small numbers.

1. There are a countable set $T\subseteq A$ and numbers $r_x\in\mathcal{R}_x$ for $x\in T$ such that the balls $\overline{B}(x,r_x)$
   with $x\in T$ are disjoint, and such that $A\setminus\bigcup_{x\in T}\overline{B}(x,r_x)$ is negligible for $\mu$.
1. Suppose that $\mu$ is outer regular, and let $\varepsilon>0$. There are a countable set $T\subseteq A$ and numbers
   $r_x\in\mathcal{R}_x$ for $x\in T$ such that

   $$
   A\subseteq\bigcup_{x\in T}\overline{B}(x,r_x)\qquad\text{and}\qquad
   \sum_{x\in T}\mu\big(\overline{B}(x,r_x)\big)\leq\mu^{*}(A)+\varepsilon .
   $$

Every locally finite Borel measure on $V$ is $\sigma$-finite and outer regular, and so (1) and (2) apply to it.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-s-finite-measures`(3) there is a finite measure with the same null sets as $\mu$. So we may assume that $\mu$
is finite. Let $N=N(V)$.

*A finite step.* Let $A'\subseteq A$, and let $\varrho_x\in(0,1]$ for $x\in A'$. We claim that there is a finite set $F\subseteq A'$
such that the balls $\overline{B}(x,\varrho_x)$ with $x\in F$ are disjoint, and such that their union $G$ satisfies

$$
\mu^{*}(A'\setminus G)\leq\tfrac N{N+1}\,\mu^{*}(A') .
$$

If $\mu^{*}(A')=0$ we take $F=\emptyset$. Let $\mu^{*}(A')>0$. By {prf:ref}`thm-besicovitch-covering`, $A'$ is covered by the balls
with centres in sets $I_1,\dots,I_N\subseteq A'$, and the balls with centres in one $I_k$ are disjoint. For at least one $k$ the union
$G_k$ of the balls with centres in $I_k$ satisfies $\mu^{*}(A'\cap G_k)\geq\frac1N\mu^{*}(A')$. Since $I_k$ is countable,
{prf:ref}`thm-measurable-hulls`(4) gives a finite set $F\subseteq I_k$ such that the union $G$ of the balls with centres in $F$
satisfies $\mu^{*}(A'\cap G)\geq\frac1{N+1}\mu^{*}(A')$. The set $G$ is closed. If $H$ is a measurable hull of $A'$, then
$\mu^{*}(A'\setminus G)=\mu(H\setminus G)=\mu(H)-\mu(H\cap G)=\mu^{*}(A')-\mu^{*}(A'\cap G)$. This proves the claim.

*Iteration.* We construct finite sets $\emptyset=T_0\subseteq T_1\subseteq\cdots$ of points of $A$ and numbers $r_x\in\mathcal{R}_x$
for $x\in\bigcup_mT_m$. Suppose that $T_m$ and the numbers $r_x$ for $x\in T_m$ are chosen such that the balls $\overline{B}(x,r_x)$ with
$x\in T_m$ are disjoint, and let $G_m$ be their union. This is a closed set. Let $A_m=A\setminus G_m$. For every $x\in A_m$ there is a
number $\varrho_x\in\mathcal{R}_x$ with $\varrho_x\leq1$ such that $\overline{B}(x,\varrho_x)$ is disjoint from $G_m$. We apply the finite
step to $A_m$ and these numbers, add the points of the finite set $F$ to $T_m$, and put $r_x=\varrho_x$ for $x\in F$. Then
$\mu^{*}(A_{m+1})\leq\frac N{N+1}\mu^{*}(A_m)$. Let $T=\bigcup_mT_m$. The balls $\overline{B}(x,r_x)$ with $x\in T$ are disjoint, and the
set of the points of $A$ outside of them is contained in every $A_m$. Since $\mu^{*}(A)<\infty$, this set is negligible.

(2) If $\mu^{*}(A)=\infty$, we choose any $r_x\in\mathcal{R}_x$ for $x\in A$. By {prf:ref}`thm-second-countable-lindelof`, countably
many of the balls $B(x,r_x)$ cover $A$. Let $\mu^{*}(A)<\infty$. Since $\mu$ is outer regular, there is an open set $U\supseteq A$ with
$\mu(U)\leq\mu^{*}(A)+\frac\varepsilon2$. We apply (1) with the sets of the numbers $r\in\mathcal{R}_x$ for which
$\overline{B}(x,r)\subseteq U$. This gives a countable set $T'\subseteq A$ and disjoint balls $\overline{B}(x,r_x)\subseteq U$ with
$x\in T'$, so that $\sum_{x\in T'}\mu(\overline{B}(x,r_x))\leq\mu(U)$. The set $A'$ of the points of $A$ outside of these balls is
negligible. So there is an open set $W\supseteq A'$ with $\mu(W)\leq\frac\varepsilon{2N}$. For $x\in A'$ we choose $r_x\in\mathcal{R}_x$
with $r_x\leq1$ and $\overline{B}(x,r_x)\subseteq W$. By {prf:ref}`thm-besicovitch-covering` there are countable sets
$I_1,\dots,I_N\subseteq A'$ such that the balls $\overline{B}(x,r_x)$ with $x\in I_1\cup\dots\cup I_N$ cover $A'$, and such that the balls
with centres in one $I_k$ are disjoint. Hence

$$
\sum_{k=1}^N\sum_{x\in I_k}\mu\big(\overline{B}(x,r_x)\big)\leq N\mu(W)\leq\tfrac\varepsilon2 ,
$$

and $T=T'\cup I_1\cup\dots\cup I_N$ has the required properties.

The last claim follows from {prf:ref}`prop-locally-finite-measures`(2) and {prf:ref}`thm-regularity-metrizable`(1).
:::

In (1) we can also prescribe positive numbers $R_x$ for $x\in A$ and require that $r_x<R_x$. It suffices to replace $\mathcal{R}_x$ by
$\mathcal{R}_x\cap(0,R_x)$.

% history

Vitali published his theorem in 1908, in a note on sets of points and functions of real variables. He considers a set of segments of a
line, and calls the set of the points that lie in arbitrarily small segments of the set its nucleus. If the nucleus has finite measure,
then there are finitely or countably many disjoint segments in the set such that the sum of their lengths is not less than this measure
(p. 229 of {cite}`Vitali1908`). He remarks that the theorem has an analogue in spaces of two or more dimensions, with squares in place of the
segments (p. 230 of {cite}`Vitali1908`), and he applies it to the derivatives of functions of bounded variation. In 1910 Lebesgue made the
theorem the basis of his theory of the derivatives of set functions in $\mathbb{R}^n$. He replaced the segments by sets that fill a fixed
proportion of a ball around them (no. 26, pp. 390–391 of {cite}`Lebesgue1910`). This is the form of the theorem in the text, where the
condition on the measure replaces the volume of balls in $\mathbb{R}^n$.

Le Donne and Rigot attribute the covering theorem for Euclidean balls to Besicovitch, who used it for the differentiation of measures
(Section 1.1 of {cite}`LeDonneRigot2017`). They call the property of a metric space that is behind it the Besicovitch covering property, and
show that it holds for some of the homogeneous distances on the Heisenberg groups and fails for others that are in common use. So the
property depends on the metric, and not only on the measure or on the topology.

The text follows Mathlib. The proof of Vitali's lemma with Zorn's lemma works for arbitrary sets, and it does not need that the space is
separable. The proof of Besicovitch's theorem selects the balls in the order of their size, as Evans and Gariepy
(Theorem 1.27 of {cite}`EvansGariepy2015`) and Fremlin (472B of {cite}`Fremlin2003Vol4`) do, but it applies to every norm. Fremlin also has the
bound $5^n$ for the Euclidean norm (472A of {cite}`Fremlin2003Vol4`). Vitali's theorem for Lebesgue measure on $\mathbb{R}^n$ is proved for
balls in another volume of his book (261B of {cite}`Fremlin2003`), and for cubes by Cohn (Theorem 6.2.1 of {cite}`Cohn2013`). Doubling measures are
used in the analysis on metric spaces, for example by Gong for the differentiability of Lipschitz functions {cite:p}`Gong2012`.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory`: the files
`Covering/Vitali.lean`, `Covering/Besicovitch.lean`, and `Covering/BesicovitchVectorSpace.lean` (by
Sébastien Gouëzel), `Measure/Doubling.lean` (by Oliver Nash), and `Measure/Lebesgue/EqHaar.lean` (by Floris van Doorn
and Sébastien Gouëzel). Mathlib proves Besicovitch's theorem for all metric spaces that do not contain large *satellite
configurations*. These are the families of balls in {prf:ref}`lem-besicovitch-configurations`, and the lemma says that a normed space of
finite dimension is such a space.
