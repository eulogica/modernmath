(sec-hausdorff-measures)=
# Hausdorff measures

The $s$-dimensional Hausdorff measure of a subset of a metric space is defined with coverings by small sets, where a set of diameter $d$
counts as $d^s$. The number $s\geq0$ need not be an integer. For $s=1$ this measure generalises the length of a curve, on $\mathbb{R}^n$
the $n$-dimensional measure is a multiple of Lebesgue measure, and for every set there is one value of $s$ at which the measure changes
from $\infty$ to $0$: the Hausdorff dimension of the set.

This page contains, as its main results, Carathéodory's criterion for the measurability of the Borel sets
({prf:ref}`thm-caratheodory-criterion`), the comparison with Lebesgue measure ({prf:ref}`thm-hausdorff-lebesgue-measure`), and the
measure and the dimension of the Cantor set ({prf:ref}`thm-hausdorff-measure-cantor-set`).

It also contains the first properties of Hausdorff measures ({prf:ref}`prop-hausdorff-measures`); their behaviour under Hölder and
Lipschitz maps ({prf:ref}`thm-hausdorff-measure-holder-images`); and the Hausdorff dimension with its rules
({prf:ref}`prop-hausdorff-measure-zero-or-infinite` and {prf:ref}`prop-hausdorff-dimension`).

**Conventions.** On this page $X$ and $Y$ are metric spaces, and $d$ denotes their metrics. The *diameter* of a nonempty set
$A\subseteq X$ is $\operatorname{diam}A=\sup\{d(x,y):x,y\in A\}\in[0,\infty]$, and the *distance* of two nonempty sets is
$d(A,B)=\inf\{d(x,y):x\in A,\ y\in B\}$. We put $0^0=1$. For the $0$-th power this means that every nonempty set $A$ has
$(\operatorname{diam}A)^0=1$.

(sec-hau-metric-outer-measures)=
## Metric outer measures

:::{prf:definition} Metric outer measure
:label: def-metric-outer-measure

Let $X$ be a metric space. An outer measure $\mu^*$ on $X$ is a *metric outer measure* if

$$
\mu^*(A\cup B)=\mu^*(A)+\mu^*(B)
$$

for all nonempty sets $A,B\subseteq X$ that are positively separated ({prf:ref}`def-positively-separated`), which means that
their distance $d(A,B)$ is positive.
:::

:::{prf:theorem} Carathéodory's criterion for Borel sets
:label: thm-caratheodory-criterion

Let $X$ be a metric space, and let $\mu^*$ be an outer measure on $X$. Every Borel set of $X$ is $\mu^*$-measurable if and only if $\mu^*$
is a metric outer measure. In this case the restriction of $\mu^*$ to the Borel sets is a measure.
:::

:::{prf:proof}
Let all Borel sets be measurable, and let $d(A,B)>0$. The closure $F$ of $A$ is disjoint from $B$, and so
$\mu^*(A\cup B)=\mu^*((A\cup B)\cap F)+\mu^*((A\cup B)\setminus F)=\mu^*(A)+\mu^*(B)$.

Conversely let $\mu^*$ be a metric outer measure. The measurable sets form a $\sigma$-algebra on which $\mu^*$ is a measure
({prf:ref}`thm-caratheodory-measurable`). So it is enough to show that a nonempty closed set $F$ is measurable; that is, that
$\mu^*(E)\geq\mu^*(E\cap F)+\mu^*(E\setminus F)$ for every $E\subseteq X$ with $\mu^*(E)<\infty$. For $n\geq1$ let

$$
E_n=\{x\in E:d(x,F)\geq\tfrac1n\}\qquad\text{and}\qquad D_n=E_{n+1}\setminus E_n .
$$

Since $F$ is closed, the union of the sets $E_n$ is $E\setminus F$. If $E\cap F$ and $E_n$ are not empty, their distance is at least
$\frac1n$, and so

$$
\mu^*(E)\geq\mu^*((E\cap F)\cup E_n)=\mu^*(E\cap F)+\mu^*(E_n).
$$

It remains to show that $\mu^*(E_n)\to\mu^*(E\setminus F)$. Let $m\geq n+2$, $x\in D_n$, and $y\in D_m$. Then $d(x,F)\geq\frac1{n+1}$ and
$d(y,F)<\frac1m\leq\frac1{n+2}$, and so $d(x,y)\geq\frac1{n+1}-\frac1{n+2}$. Hence the sets $D_n$ and
$D_{n+2}\cup D_{n+4}\cup\dots\cup D_{n+2k}$ have a positive distance if they are not empty. By induction the sum of $\mu^*(D_n)$ over
finitely many even numbers $n$ is the value of $\mu^*$ at a subset of $E$, and the same holds for the odd numbers. So
$\sum_n\mu^*(D_n)\leq2\mu^*(E)<\infty$. Now

$$
\mu^*(E_n)\leq\mu^*(E\setminus F)\leq\mu^*(E_n)+\sum_{k\geq n}\mu^*(D_k),
$$

and the last sum tends to $0$.
:::

(sec-hau-hausdorff-measures)=
## Hausdorff measures

:::{prf:definition} Hausdorff measure
:label: def-hausdorff-measure

Let $X$ be a metric space, and let $h\colon[0,\infty)\to[0,\infty)$ be a nondecreasing function. For $\delta>0$ and $A\subseteq X$ let

$$
\mathcal{H}^h_\delta(A)=\inf\Big\{\sum_nh(\operatorname{diam}A_n):
A\subseteq\bigcup_nA_n\text{ and }\operatorname{diam}A_n\leq\delta\text{ for every }n\Big\}.
$$

Here $(A_n)$ is a finite or infinite sequence of nonempty subsets of $X$, the sum of the empty sequence is $0$, and the infimum is
$\infty$ if there is no such sequence. This number increases if $\delta$ decreases, and the *Hausdorff outer measure* of $A$ for the
function $h$ is

$$
\mathcal{H}^h(A)=\sup_{\delta>0}\mathcal{H}^h_\delta(A)=\lim_{\delta\to0}\mathcal{H}^h_\delta(A).
$$

For a real number $s\geq0$ and $h(t)=t^s$ we write $\mathcal{H}^s$ and $\mathcal{H}^s_\delta$ for $\mathcal{H}^h$ and
$\mathcal{H}^h_\delta$. The restriction of $\mathcal{H}^s$ to the Borel sets is the *$s$-dimensional Hausdorff measure* on $X$.
:::

The measure $\mathcal{H}^s$ is often multiplied by a constant that depends on $s$, or defined with coverings by balls only. This changes
it by a factor that is bounded from above and from below, and it does not change the notion of dimension below.

:::{prf:proposition} First properties of Hausdorff measures
:label: prop-hausdorff-measures

Let $X$ be a metric space, let $h\colon[0,\infty)\to[0,\infty)$ be a nondecreasing function, and let $s\geq0$.

1. $\mathcal{H}^h$ is a metric outer measure. So its restriction to the Borel sets is a measure.
1. For every $A\subseteq X$ there is a Borel set $B\supseteq A$ with $\mathcal{H}^h(B)=\mathcal{H}^h(A)$.
1. If $A\subseteq Z\subseteq X$, then $\mathcal{H}^h(A)$ is the same number in the metric space $Z$ and in $X$.
1. $\mathcal{H}^0(A)$ is the number of the elements of $A$ if $A$ is finite, and it is $\infty$ if $A$ is infinite.
1. If $s>0$, then $\mathcal{H}^s(A)=0$ for every countable set $A$.
1. If $\mathcal{H}^h(A)<\infty$, then the metric space $A$ is separable.
:::

:::{prf:proof}
(1) For $\delta>0$ the function $\mathcal{H}^h_\delta$ is an outer measure by {prf:ref}`prop-outer-measure-covers`, applied to the
empty set and the nonempty sets of diameter at most $\delta$. A supremum of outer measures is an outer measure. Let $d(A,B)>0$, and let
$0<\delta<d(A,B)$. A set of diameter at most $\delta$ does not meet both $A$ and $B$. So a sequence that covers $A\cup B$ as in the
definition contains two disjoint subsequences, one that covers $A$ and one that covers $B$. Hence
$\mathcal{H}^h_\delta(A\cup B)\geq\mathcal{H}^h_\delta(A)+\mathcal{H}^h_\delta(B)$, and the claim follows with $\delta\to0$. The second
claim is {prf:ref}`thm-caratheodory-criterion`.

(2) If $\mathcal{H}^h(A)=\infty$, let $B=X$. Otherwise there is for every $n\geq1$ a sequence $(A_{n,k})_k$ of sets of diameter at most
$\frac1n$ that covers $A$ with $\sum_kh(\operatorname{diam}A_{n,k})\leq\mathcal{H}^h_{1/n}(A)+\frac1n$. The closure of $A_{n,k}$ has the
same diameter. So $B=\bigcap_n\bigcup_k\overline{A_{n,k}}$ is a Borel set that contains $A$, and
$\mathcal{H}^h_{1/n}(B)\leq\mathcal{H}^h_{1/n}(A)+\frac1n$ for every $n$.

(3) If the sets $A_n$ cover $A$, then so do the sets $A_n\cap A$, and their diameters are not larger. So we may consider only coverings by
subsets of $A$.

(4) If $A$ contains $n$ different points, and $\delta$ is smaller than the distances of these points, then every covering of $A$ by sets
of diameter at most $\delta$ has at least $n$ members, and so $\mathcal{H}^0(A)\geq n$. A set with $n$ elements is covered by $n$ sets
with one element.

(5) A point has diameter $0$, and $0^s=0$.

(6) For every $n\geq1$ the set $A$ is covered by a sequence of sets of diameter at most $\frac1n$. Choose a point of $A$ in each of those
that meet $A$. The countable set of all the chosen points is dense in $A$.
:::

:::{prf:theorem} Hausdorff measures of Hölder images
:label: thm-hausdorff-measure-holder-images

Let $X$ and $Y$ be metric spaces, let $A\subseteq X$, and let $f\colon A\to Y$ be a map. Let $C\geq0$ and $r>0$ be real numbers with

$$
d(f(x),f(y))\leq C\,d(x,y)^r\qquad\text{for all }x,y\in A .
$$

Then $\mathcal{H}^s(f(A))\leq C^s\,\mathcal{H}^{rs}(A)$ for every $s\geq0$, except if $C=0$, $s>0$, and $\mathcal{H}^{rs}(A)=\infty$,
where $\mathcal{H}^s(f(A))=0$. In particular the following hold for all $s\geq0$.

1. If $f$ is $K$-Lipschitz with $K>0$, then $\mathcal{H}^s(f(A))\leq K^s\,\mathcal{H}^s(A)$.
1. If $d(x,y)\leq K\,d(f(x),f(y))$ for all $x,y\in A$, where $K>0$, then $\mathcal{H}^s(A)\leq K^s\,\mathcal{H}^s(f(A))$.
1. If $f$ is an isometric embedding, then $\mathcal{H}^s(f(A))=\mathcal{H}^s(A)$.
1. If $E$ is a normed space, $x\in E$, $\lambda\neq0$ is a scalar, and $B\subseteq E$, then
   $\mathcal{H}^s(x+\lambda B)=|\lambda|^s\,\mathcal{H}^s(B)$.
:::

:::{prf:proof}
If $C=0$, then $f(A)$ has at most one element, and the claim follows from {prf:ref}`prop-hausdorff-measures`(4) and (5). Let $C>0$,
let $\delta>0$, and let $(A_n)$ be a sequence of nonempty subsets of $A$ that covers $A$, with $\operatorname{diam}A_n\leq\delta$. Then
$\operatorname{diam}f(A_n)\leq C(\operatorname{diam}A_n)^r\leq C\delta^r$, and

$$
\mathcal{H}^s_{C\delta^r}(f(A))\leq\sum_n(\operatorname{diam}f(A_n))^s\leq C^s\sum_n(\operatorname{diam}A_n)^{rs}.
$$

Hence $\mathcal{H}^s_{C\delta^r}(f(A))\leq C^s\mathcal{H}^{rs}_\delta(A)$, and the claim follows with $\delta\to0$. Item (1) is the case
$r=1$. In (2) the map $f$ is injective, and (1) applies to its inverse $f(A)\to A$. Items (3) and (4) follow from (1) and (2) with $K=1$,
and with the constants $|\lambda|$ and $|\lambda|^{-1}$.
:::

:::{prf:theorem} Hausdorff measure and Lebesgue measure
:label: thm-hausdorff-lebesgue-measure

Let $n\geq1$, and let $\lambda_n$ be Lebesgue measure on $\mathbb{R}^n$.

1. If $\mathbb{R}^n$ has the metric of the norm $\|x\|_\infty=\max_i|x_i|$, then $\mathcal{H}^n(A)=\lambda_n(A)$ for every Borel set
   $A$.
1. If $\mathbb{R}^n$ has the metric of an arbitrary norm, there is a real number $c>0$ with $\mathcal{H}^n(A)=c\lambda_n(A)$ for every
   Borel set $A$.
1. If $x$ and $y$ are points of a real normed space, then the segment $\{(1-t)x+ty:0\leq t\leq1\}$ has the measure $\|x-y\|$ for
   $\mathcal{H}^1$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-hausdorff-measures`(1) and {prf:ref}`thm-hausdorff-measure-holder-images`(3) the measure $\mathcal{H}^n$
on the Borel sets is invariant under translations. So by {prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2) it is enough to show
that the cube $Q=[0,1)^n$ has the measure $\mathcal{H}^n(Q)=1$. For $k\geq1$ the cube $Q$ is the union of $k^n$ cubes of diameter
$\frac1k$, and so $\mathcal{H}^n_{1/k}(Q)\leq k^nk^{-n}=1$. Conversely let $(A_j)$ be a sequence of nonempty sets that covers $Q$, with
finite diameters $d_j$. Then $A_j$ is contained in a product of $n$ closed intervals of length $d_j$. Hence
$1=\lambda_n(Q)\leq\sum_jd_j^n$, and so $\mathcal{H}^n(Q)\geq1$.

(2) By {prf:ref}`thm-finite-dimensional-norms` the identity map between $\mathbb{R}^n$ with the given norm and with the norm
$\|\cdot\|_\infty$ is a Lipschitz map in both directions. So $0<\mathcal{H}^n(Q)<\infty$ by (1) and
{prf:ref}`thm-hausdorff-measure-holder-images`. Now {prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2) applies again, with
$c=\mathcal{H}^n(Q)$.

(3) If $x\neq y$, then $t\mapsto x+t\|y-x\|^{-1}(y-x)$ is an isometric embedding of the interval $[0,\|x-y\|]$ of $\mathbb{R}$ whose image
is the segment. So (1) with $n=1$ and {prf:ref}`thm-hausdorff-measure-holder-images`(3) give the claim.
:::

(sec-hau-dimension)=
## Hausdorff dimension

:::{prf:proposition} Change from infinity to zero
:label: prop-hausdorff-measure-zero-or-infinite

Let $X$ be a metric space, let $A\subseteq X$, and let $0\leq s<t$ be real numbers. Then $\mathcal{H}^t(A)=0$ or
$\mathcal{H}^s(A)=\infty$. Moreover $\mathcal{H}^t(A)\leq\mathcal{H}^s(A)$.
:::

:::{prf:proof}
Let $\delta>0$. If $(A_n)$ is a sequence of nonempty sets of diameter at most $\delta$ that covers $A$, then

$$
\mathcal{H}^t_\delta(A)\leq\sum_n(\operatorname{diam}A_n)^t\leq\delta^{t-s}\sum_n(\operatorname{diam}A_n)^s .
$$

Hence $\mathcal{H}^t_\delta(A)\leq\delta^{t-s}\mathcal{H}^s_\delta(A)\leq\delta^{t-s}\mathcal{H}^s(A)$. If $\mathcal{H}^s(A)<\infty$, then
$\delta\to0$ gives $\mathcal{H}^t(A)=0$. The last claim follows.
:::

:::{prf:definition} Hausdorff dimension
:label: def-hausdorff-dimension

Let $X$ be a metric space. The *Hausdorff dimension* of a set $A\subseteq X$ is the number

$$
\dim_H(A)=\sup\{s\geq0:\mathcal{H}^s(A)=\infty\}\in[0,\infty],
$$

where the supremum of the empty set is $0$.
:::

By {prf:ref}`prop-hausdorff-measure-zero-or-infinite` we have $\mathcal{H}^s(A)=\infty$ for $s<\dim_H(A)$ and $\mathcal{H}^s(A)=0$
for $s>\dim_H(A)$. For $s=\dim_H(A)$ the measure can be $0$, or $\infty$, or a number between them. By
{prf:ref}`prop-hausdorff-measures`(3) the dimension of $A$ depends only on the metric space $A$.

:::{prf:proposition} Rules for the Hausdorff dimension
:label: prop-hausdorff-dimension

Let $X$ and $Y$ be metric spaces.

1. If $0<\mathcal{H}^s(A)<\infty$ for a set $A\subseteq X$, then $\dim_H(A)=s$.
1. If $A\subseteq B\subseteq X$, then $\dim_H(A)\leq\dim_H(B)$. If $A$ is the union of a sequence $(A_n)$ of subsets of $X$, then
   $\dim_H(A)=\sup_n\dim_H(A_n)$. Every countable set has the dimension $0$.
1. If $A\subseteq X$ and $f\colon A\to Y$ satisfies $d(f(x),f(y))\leq C\,d(x,y)^r$ for all $x,y\in A$, with $C\geq0$ and $r>0$, then
   $\dim_H(f(A))\leq\frac1r\dim_H(A)$.
1. If $A\subseteq X$ is separable and $f\colon A\to Y$ is locally Lipschitz, then $\dim_H(f(A))\leq\dim_H(A)$. If $f\colon A\to f(A)$
   is bijective and $f$ and its inverse are Lipschitz, then $\dim_H(f(A))=\dim_H(A)$.
1. Let $E$ be a real normed space of finite dimension $n$. Then $\dim_H(A)\leq n$ for every $A\subseteq E$, and $\dim_H(A)=n$ if $A$
   has an interior point.
1. Let $E$ and $F$ be real normed spaces of finite dimension $m$ and $n$, let $A\subseteq E$, and let $f\colon A\to F$ be locally
   Lipschitz. If $\dim_H(A)<n$, and in particular if $m<n$, then $f(A)$ is a null set for Lebesgue measure on $F\cong\mathbb{R}^n$, and
   $F\setminus f(A)$ is dense in $F$.
:::

:::{prf:proof}
(1) and the first claim in (2) are clear. In (2) let $s>\sup_n\dim_H(A_n)$. Then $\mathcal{H}^s(A_n)=0$ for every $n$, and so
$\mathcal{H}^s(A)=0$. This gives $\dim_H(A)\leq s$. A point has $\mathcal{H}^0$-measure $1$, and so its dimension is $0$.

(3) Let $s>\frac1r\dim_H(A)$. Then $\mathcal{H}^{rs}(A)=0$, and $\mathcal{H}^s(f(A))=0$ by
{prf:ref}`thm-hausdorff-measure-holder-images`.

(4) Every point of $A$ has a neighbourhood in $A$ on which $f$ is Lipschitz. By {prf:ref}`thm-separable-metric-spaces` countably many
of these sets $U_n$ cover $A$. So (2) and (3) give

$$
\dim_H(f(A))=\sup_n\dim_H(f(U_n))\leq\sup_n\dim_H(U_n)=\dim_H(A).
$$

The second claim follows by applying (3) to $f$ and to its inverse.

(5) If $n=0$, this is clear. Let $n\geq1$. A linear isomorphism $E\to\mathbb{R}^n$ and its inverse are Lipschitz, so by (4) we may assume
that $E$ is $\mathbb{R}^n$ with the norm $\|\cdot\|_\infty$. The cubes $[-k,k]^n$ have finite measure for $\mathcal{H}^n$ by
{prf:ref}`thm-hausdorff-lebesgue-measure`(1), and so their dimension is at most $n$. By (2) we have $\dim_H(\mathbb{R}^n)\leq n$. A set
with an interior point contains a cube $Q$ with $0<\mathcal{H}^n(Q)<\infty$, and $\dim_H(Q)=n$ by (1).

(6) The space $E$ is separable, and so $\dim_H(f(A))\leq\dim_H(A)<n$ by (4). Hence $\mathcal{H}^n(f(A))=0$, and $f(A)$ is a null set by
{prf:ref}`thm-hausdorff-lebesgue-measure`(2) and {prf:ref}`prop-hausdorff-measures`(2). It has no interior point by (5), and so
its complement is dense. If $m<n$, then $\dim_H(A)\leq m<n$ by (5).
:::

In particular (6) applies for $m<n$ to the continuously differentiable maps from an open subset of $\mathbb{R}^m$ to $\mathbb{R}^n$, which
are locally Lipschitz. A continuous map can raise the dimension: there are continuous maps from $[0,1]$ onto $[0,1]^2$.

:::{prf:theorem} Hausdorff measure of the Cantor set
:label: thm-hausdorff-measure-cantor-set

Let $C\subseteq[0,1]$ be the ternary Cantor set, and let $s=\frac{\log2}{\log3}$. Then $\mathcal{H}^s(C)=1$. In particular $\dim_H(C)=s$.
:::

:::{prf:proof}
We have $0<s<1$ and $3^s=2$. The set $C$ is contained in the pre-Cantor set $C_n$, which is the union of $2^n$ intervals of length
$3^{-n}$. Hence $\mathcal{H}^s_\delta(C)\leq2^n3^{-ns}=1$ if $3^{-n}\leq\delta$, and so $\mathcal{H}^s(C)\leq1$.

For the opposite inequality we use the Cantor function $c\colon[0,1]\to[0,1]$ and the continuous nondecreasing functions $c_0,c_1,\dots$
of {prf:ref}`ex-functions-of-bounded-variation`(2), which converge uniformly to $c$. By induction every $c_m$ with $m\geq n$ is
constant on each of the open intervals that form $[0,1]\setminus C_n$. So $c$ is constant on the closure of each of the open intervals
that form $[0,1]\setminus C$, and the end points of these intervals belong to $C$. Since $c$ is continuous with $c(0)=0$ and $c(1)=1$, it
takes all values in $[0,1]$, and so $c(C)=[0,1]$.

We claim that $c_n(y)-c_n(x)\leq(y-x)^s$ for $0\leq x\leq y\leq1$. For $n=0$ this holds because $s<1$. Suppose that it holds for $n$. If
$x$ and $y$ are both in $[0,\frac13]$ or both in $[\frac23,1]$, then $c_{n+1}(y)-c_{n+1}(x)\leq\frac12(3(y-x))^s=(y-x)^s$. Let
$x\leq\frac13$ and $y\geq\frac23$, and put $a=\frac13-x$ and $b=y-\frac23$. Then

$$
c_{n+1}(y)-c_{n+1}(x)=\tfrac12\big(1-c_n(3x)\big)+\tfrac12c_n(3y-2)\leq\tfrac12(3a)^s+\tfrac12(3b)^s=a^s+b^s .
$$

The function $t\mapsto t^s$ is concave, and so $a^s+b^s\leq2\big(\frac{a+b}2\big)^s=\big(\frac{3(a+b)}2\big)^s$. Since $a+b\leq\frac23$,
we have $\frac{3(a+b)}2\leq a+b+\frac13=y-x$. If $x\leq\frac13\leq y\leq\frac23$, then $c_{n+1}(y)=c_{n+1}(\frac13)$, and the first case
for $x$ and $\frac13$ gives the claim. The case $\frac13\leq x\leq\frac23\leq y$ is similar, and if $x$ and $y$ are both in
$[\frac13,\frac23]$, the difference is $0$.

So $|c(x)-c(y)|\leq|x-y|^s$ for all $x,y\in[0,1]$. By {prf:ref}`thm-hausdorff-lebesgue-measure`(1)
and {prf:ref}`thm-hausdorff-measure-holder-images`

$$
1=\mathcal{H}^1([0,1])=\mathcal{H}^1(c(C))\leq\mathcal{H}^s(C).
$$

The last claim is {prf:ref}`prop-hausdorff-dimension`(1).
:::

% history

In 1914 Carathéodory defined the linear measure of a set in $\mathbb{R}^q$ by coverings with small sets (no. 23 of {cite}`Caratheodory1914`), and,
in the same way, $p$-dimensional measures for integers $p\leq q$ (no. 31, p. 426 of {cite}`Caratheodory1914`). He based the theory on axioms for outer
measures. The fourth of them is the additivity for two sets with a positive distance, and it has the consequence that all Borel sets are
measurable (p. 158 of {cite}`Hausdorff1918`).

Hausdorff published his paper in 1918. He gave a construction of outer measures from an arbitrary system of small sets with weights
(p. 159 of {cite}`Hausdorff1918`), and observed that the definition of the $p$-dimensional measure makes sense if $p$ is not an integer. He
considered also general functions in place of the powers, and called a set of the dimension that such a function gives if its measure is
positive and finite (p. 166 of {cite}`Hausdorff1918`). As examples he computed the dimensions of Cantor sets, among them the number
$\log2/\log3$ for the ternary set (p. 172 of {cite}`Hausdorff1918`). The abstract form of the criterion in
{prf:ref}`thm-caratheodory-criterion` is in the book of Saks, who credits the theory to Carathéodory (Chapter II of {cite}`Saks1937`).

The constant in {prf:ref}`thm-hausdorff-lebesgue-measure`(2) for the Euclidean norm is $c=2^n/\omega_n$, where $\omega_n$ is the volume
of the unit ball. This is a consequence of the isodiametric inequality, by which a ball has the largest volume among the sets of a given
diameter (264H and 264I of {cite}`Fremlin2003`); see {prf:ref}`thm-normalised-hausdorff-measure-and-lebesgue-measure`. The text follows Section 264 of the book of Fremlin {cite:p}`Fremlin2003`. For the Cantor set he
estimates the coverings directly, and the proof here uses the Hölder continuity of the Cantor function.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files `Mathlib/MeasureTheory/Measure/Hausdorff.lean` and
`Mathlib/Topology/MetricSpace/HausdorffDimension.lean` (by Yury Kudryashov). Mathlib defines the measures on extended metric
spaces.
