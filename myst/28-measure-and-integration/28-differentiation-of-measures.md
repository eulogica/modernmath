---
description: "Differentiation of measures on a metric space: along suitable families of small sets, the quotients of two measures converge almost everywhere to the Radon–Nikodym derivative."
---

(sec-differentiation-of-measures)=
# Differentiation of measures

Let $\varrho$ and $\mu$ be locally finite measures on a metric space. For small balls $a$ around a point $x$ the quotients
$\varrho(a)/\mu(a)$ play the role of the difference quotients of a function. The theorems on this page say that these quotients converge
for $\mu$-almost every $x$, under a condition on the balls and the measure, and that the limit is the Radon–Nikodym derivative of
$\varrho$ with respect to $\mu$.

This page contains, as its main results, the theorem on the differentiation of measures ({prf:ref}`thm-differentiation-of-measures`),
Lebesgue's density theorem ({prf:ref}`thm-lebesgue-density`), and Lebesgue's differentiation theorem, which recovers a locally
integrable function from its means over small sets ({prf:ref}`thm-lebesgue-differentiation`).

It also contains the systems of small sets along which the limits are taken ({prf:ref}`def-vitali-family` and
{prf:ref}`prop-examples-of-vitali-families`); a comparison of measures ({prf:ref}`lem-comparison-along-a-vitali-family`); the case
of balls ({prf:ref}`cor-differentiation-along-balls`); and a theorem on the points that lie in infinitely many sets of a sequence of
neighbourhoods ({prf:ref}`thm-limsup-of-neighbourhoods`).

**Conventions.** On this page $X$ is a separable metric space with the metric $d$, and all measures on $X$ are Borel measures. The
open ball and the closed ball with centre $x$ and radius $r$ are $B(x,r)$ and $\overline{B}(x,r)$. The outer measure $\mu^{*}$ of
arbitrary sets is as in {prf:ref}`def-almost-everywhere`. A function $f\colon X\to F$ with values in a Banach space $F$ is called
*locally integrable* for $\mu$ if it is almost everywhere strongly measurable and every point of $X$ has an open neighbourhood $U$
with $\int_U\|f\|\,d\mu<\infty$. For $F=\mathbb{R}$ and $F=\mathbb{C}$ this agrees with {prf:ref}`def-locally-integrable-function`,
up to changes on null sets. Integrals of functions with values in $F$ are Bochner integrals.

(sec-dm-families)=
## Vitali families

:::{prf:definition} Vitali families
:label: def-vitali-family

Let $\mu$ be a measure on $X$. A *Vitali family* for $\mu$ is a map $\mathcal{V}$ that assigns to every point $x\in X$ a set
$\mathcal{V}(x)$ of Borel subsets of $X$ with nonempty interior and has the following properties.

1. For every $x\in X$ and every $\varepsilon>0$ there is $a\in\mathcal{V}(x)$ with $a\subseteq\overline{B}(x,\varepsilon)$.
1. Let $A\subseteq X$, and for every $x\in A$ let $\mathcal{W}(x)\subseteq\mathcal{V}(x)$ be a subset that contains for every
   $\varepsilon>0$ a set $a\subseteq\overline{B}(x,\varepsilon)$. Then there is a set $T$ of pairs $(x,a)$ with $x\in A$ and
   $a\in\mathcal{W}(x)$ such that $a\cap b=\emptyset$ for any two different pairs $(x,a)$ and $(y,b)$ in $T$, and such that
   $A\setminus\bigcup_{(x,a)\in T}a$ is negligible for $\mu$.

We say that a statement holds *for all small* $a\in\mathcal{V}(x)$ if there is $\varepsilon>0$ such that it holds for all
$a\in\mathcal{V}(x)$ with $a\subseteq\overline{B}(x,\varepsilon)$, and that it holds *for arbitrarily small* $a\in\mathcal{V}(x)$ if
for every $\varepsilon>0$ it holds for some $a\in\mathcal{V}(x)$ with $a\subseteq\overline{B}(x,\varepsilon)$. Let $\Phi$ be a function
with values in a topological space that is defined for all small $a\in\mathcal{V}(x)$. We write

$$
\lim_{\mathcal{V}(x)\ni a\to x}\Phi(a)=c
$$

if for every neighbourhood $U$ of $c$ we have $\Phi(a)\in U$ for all small $a\in\mathcal{V}(x)$.
:::

The set $T$ in (2) is countable, because $X$ is separable and the sets $a$ are disjoint and have nonempty interior. A set
$a\in\mathcal{V}(x)$ does not have to contain the point $x$. The covering theorems give the following examples.

:::{prf:proposition} Examples of Vitali families
:label: prop-examples-of-vitali-families

1. Let $\mu$ be a locally finite measure on $X$, and let $C\geq0$ be a real number such that for every $x\in X$ there are arbitrarily
   small $r>0$ with $\mu(\overline{B}(x,3r))\leq C\mu(\overline{B}(x,r))$. For $x\in X$ let $\mathcal{V}(x)$ be the set of the closed sets
   $a$ with nonempty interior for which there is $r\geq0$ with $a\subseteq\overline{B}(x,r)$ and $\mu(\overline{B}(x,3r))\leq C\mu(a)$.
   Then $\mathcal{V}$ is a Vitali family for $\mu$.
1. Let $\mu$ be a locally finite and uniformly locally doubling measure on $X$, and let $K\geq0$. There is a Vitali family
   $\mathcal{V}$ for $\mu$ such that $\overline{B}(y,r)\in\mathcal{V}(x)$ for all $x,y\in X$ and $r>0$ with $d(x,y)\leq Kr$.
1. For Lebesgue measure on $\mathbb{R}$ there is a Vitali family $\mathcal{V}$ such that $[x,y]$ belongs to $\mathcal{V}(x)$ and to
   $\mathcal{V}(y)$ for all $x<y$ in $\mathbb{R}$.
1. Let $V$ be a real normed space of finite dimension $n\geq1$, and let $\mu$ be an s-finite measure on $V$. Then
   $\mathcal{V}(x)=\{\overline{B}(x,r):r>0\}$ is a Vitali family for $\mu$.
1. If $\mathcal{V}$ is a Vitali family for $\mu$, and $\nu$ is a measure on $X$ with $\nu\ll\mu$, then $\mathcal{V}$ is a Vitali family
   for $\nu$.
:::

:::{prf:proof}
(1) The first property holds by assumption, because the balls $\overline{B}(x,r)$ with
$\mu(\overline{B}(x,3r))\leq C\mu(\overline{B}(x,r))$ belong to $\mathcal{V}(x)$. Let $A$ and $\mathcal{W}$ be as in the second property.
Let $I$ be the set of the triples $i=(x,a,r)$ with $x\in A$, $a\in\mathcal{W}(x)$, $r\geq0$, $a\subseteq\overline{B}(x,r)$, and
$\mu(\overline{B}(x,3r))\leq C\mu(a)$. For such a triple we put $B_i=a$, $x_i=x$, and $r_i=r$. Let $x\in A$ and $\varepsilon>0$. There is
$a\in\mathcal{W}(x)$ with $a\subseteq\overline{B}(x,\varepsilon)$, and there is $r\geq0$ such that $(x,a,r)\in I$. Then also
$(x,a,\min(r,\varepsilon))\in I$. So we can apply {prf:ref}`thm-vitali-covering`. It gives a countable set $J\subseteq I$, and we let
$T$ be the set of the pairs $(x,a)$ with $(x,a,r)\in J$ for some $r$. Two triples in $J$ with the same $a$ are equal, because $a$ is not
empty and the sets with different indices in $J$ are disjoint. So $T$ has the required properties.

(2) We may assume that $K\geq1$. By {prf:ref}`prop-doubling-measures`(1) there are $C\geq0$ and $r_0>0$ such that
$\mu(\overline{B}(y,(4K+3)r))\leq C\mu(\overline{B}(y,r))$ for all $y\in X$ and $0<r\leq r_0$. Since $4K+3\geq3$, the assumption in (1)
holds for this number $C$. Let $\mathcal{V}_0$ be the Vitali family in (1), and let $\mathcal{V}(x)$ consist of the sets in
$\mathcal{V}_0(x)$ and of all closed sets with nonempty interior that are not contained in $\overline{B}(x,\frac12r_0)$. The sets
$a\in\mathcal{V}(x)$ with $a\subseteq\overline{B}(x,\varepsilon)$ and $\varepsilon\leq\frac12r_0$ belong to $\mathcal{V}_0(x)$. In the
second property we can replace $\mathcal{W}(x)$ by its subset of the sets that are contained in $\overline{B}(x,\frac12r_0)$. So
$\mathcal{V}$ is a Vitali family.

Let $d(x,y)\leq Kr$, and let $a=\overline{B}(y,r)$. If $r\leq r_0$, then

$$
a\subseteq\overline{B}(x,(K+1)r)\qquad\text{and}\qquad\overline{B}(x,3(K+1)r)\subseteq\overline{B}(y,(4K+3)r),
$$

so that $a\in\mathcal{V}_0(x)$. If $r>r_0$ and $a$ is not contained in $\overline{B}(x,\frac12r_0)$, then $a\in\mathcal{V}(x)$. Let
$r>r_0$ and $a\subseteq\overline{B}(x,\frac12r_0)$. Then $d(x,y)\leq\frac12r_0$, and so $a\subseteq\overline{B}(y,r_0)$. This means that
$a=\overline{B}(y,r_0)$, and $d(x,y)\leq Kr_0$. By the first case $a\in\mathcal{V}_0(x)$.

(3) Lebesgue measure on $\mathbb{R}$ is a Haar measure, and so it is doubling by {prf:ref}`prop-doubling-measures`(2). The interval
$[x,y]$ is the closed ball with centre $\frac12(x+y)$ and radius $r=\frac12(y-x)$, and the distances of $x$ and $y$ from the centre are
equal to $r$. So the claim is (2) with $K=1$.

(4) The first property is clear. In the second property let $\mathcal{R}_x$ be the set of the numbers $r>0$ with
$\overline{B}(x,r)\in\mathcal{W}(x)$. If $\overline{B}(x,r)\subseteq\overline{B}(x,\varepsilon)$, then $r\leq\varepsilon$, because
$V\neq0$. So $\mathcal{R}_x$ contains arbitrarily small numbers, and the claim is
{prf:ref}`thm-besicovitch-covering-almost-everywhere`(1).

(5) A set that is negligible for $\mu$ is negligible for $\nu$.
:::

(sec-dm-theorem)=
## The Radon–Nikodym derivative as a limit

:::{prf:lemma} Comparison of measures along a Vitali family
:label: lem-comparison-along-a-vitali-family

Let $\mathcal{V}$ be a Vitali family for a measure $\mu$ on $X$.

1. Let $\varrho$ and $\nu$ be measures on $X$ such that $\varrho\ll\mu$ and $\nu$ is locally finite, and let $A\subseteq X$. If for
   every $x\in A$ we have $\varrho(a)\leq\nu(a)$ for arbitrarily small $a\in\mathcal{V}(x)$, then $\varrho^{*}(A)\leq\nu^{*}(A)$.
1. Let $\mu$ be locally finite. For almost every $x\in X$ we have $0<\mu(a)<\infty$ for all small $a\in\mathcal{V}(x)$.
:::

:::{prf:proof}
(1) We may assume that $\nu^{*}(A)<\infty$. Let $\varepsilon>0$. By {prf:ref}`thm-regularity-metrizable`(1) there is an open set
$U\supseteq A$ with $\nu(U)\leq\nu^{*}(A)+\varepsilon$. For $x\in A$ let $\mathcal{W}(x)$ be the set of the sets $a\in\mathcal{V}(x)$ with
$\varrho(a)\leq\nu(a)$ and $a\subseteq U$. Since $U$ contains a ball around $x$, the set $\mathcal{W}(x)$ contains arbitrarily small sets.
Let $T$ be as in {prf:ref}`def-vitali-family`(2). It is countable, and $A\setminus\bigcup_{(x,a)\in T}a$ is negligible for $\mu$,
and therefore for $\varrho$. Hence

$$
\varrho^{*}(A)\leq\sum_{(x,a)\in T}\varrho(a)\leq\sum_{(x,a)\in T}\nu(a)\leq\nu(U)\leq\nu^{*}(A)+\varepsilon .
$$

(2) Every point $x$ has an open neighbourhood of finite measure, and it contains all small $a\in\mathcal{V}(x)$. Let $A$ be the set of the
points $x$ such that $\mu(a)=0$ for arbitrarily small $a\in\mathcal{V}(x)$. By (1) with $\varrho=\mu$ and $\nu=0$ we have $\mu^{*}(A)=0$.
:::

:::{prf:theorem} Differentiation of measures
:label: thm-differentiation-of-measures

Let $\mu$ and $\varrho$ be locally finite measures on $X$, and let $\mathcal{V}$ be a Vitali family for $\mu$. Then

$$
\lim_{\mathcal{V}(x)\ni a\to x}\frac{\varrho(a)}{\mu(a)}=\frac{d\varrho}{d\mu}(x)<\infty
$$

for $\mu$-almost every $x\in X$. In particular the limit is $0$ almost everywhere if $\varrho$ and $\mu$ are mutually singular.
:::

:::{prf:proof}
By {prf:ref}`prop-locally-finite-measures`(2) both measures are $\sigma$-finite, and $X$ is the union of a sequence of open sets of
finite measure for $\mu$. Let $\varrho=\varrho_{\mathrm{ac}}+\varrho_s$ be the Lebesgue decomposition with respect to $\mu$
({prf:ref}`thm-lebesgue-decomposition`), and let $f=\frac{d\varrho}{d\mu}$, so that $\varrho_{\mathrm{ac}}=f\mu$. By
{prf:ref}`prop-rules-for-radon-nikodym-derivatives`(4) we may assume that $f$ has values in $[0,\infty)$. The measures
$\varrho_{\mathrm{ac}}$ and $\varrho_s$ are locally finite. By {prf:ref}`lem-comparison-along-a-vitali-family`(2) the quotients are
defined for all small $a\in\mathcal{V}(x)$, for almost every $x$.

*The singular part.* Let $N$ be a Borel set with $\mu(N)=0$ and $\varrho_s(X\setminus N)=0$. For $t>0$ let $A_t$ be the set of the
points $x\in X\setminus N$ such that $\varrho_s(a)\geq t\mu(a)$ for arbitrarily small $a\in\mathcal{V}(x)$.
{prf:ref}`lem-comparison-along-a-vitali-family`(1), applied to $t\mu$ and $\varrho_s$, gives
$t\mu^{*}(A_t)\leq\varrho_s^{*}(A_t)\leq\varrho_s(X\setminus N)=0$. The union of $N$ and of the sets $A_{1/k}$ with $k\geq1$ is negligible
for $\mu$. For every point $x$ outside of this set the quotients $\varrho_s(a)/\mu(a)$ converge to $0$.

*The absolutely continuous part.* Let $0\leq p<q$ be rational numbers. Let $A$ be the set of the points $x$ with $f(x)\leq p$ such
that $\varrho_{\mathrm{ac}}(a)\geq q\mu(a)$ for arbitrarily small $a\in\mathcal{V}(x)$. We show that $A$ is negligible. It suffices to
show this for every subset $A'\subseteq A$ with $\mu^{*}(A')<\infty$. There is a Borel set $H$ with $A'\subseteq H\subseteq\{f\leq p\}$
and $\mu(H)=\mu^{*}(A')$. By {prf:ref}`lem-comparison-along-a-vitali-family`(1), applied to $q\mu$ and $\varrho_{\mathrm{ac}}$, we have

$$
q\mu^{*}(A')\leq\varrho_{\mathrm{ac}}^{*}(A')\leq\varrho_{\mathrm{ac}}(H)=\int_Hf\,d\mu\leq p\mu(H)=p\mu^{*}(A'),
$$

and therefore $\mu^{*}(A')=0$.

Let $B$ be the set of the points $x$ with $f(x)\geq q$ such that $\varrho_{\mathrm{ac}}(a)\leq p\mu(a)$ for arbitrarily small
$a\in\mathcal{V}(x)$. Let $B'\subseteq B$ be a set with $\mu^{*}(B')<\infty$. Since $\varrho_{\mathrm{ac}}\ll\mu$, the lemma gives
$\varrho_{\mathrm{ac}}^{*}(B')\leq p\mu^{*}(B')$. For every Borel set $H$ with $B'\subseteq H\subseteq\{f\geq q\}$ we have
$\varrho_{\mathrm{ac}}(H)\geq q\mu(H)\geq q\mu^{*}(B')$, and hence $\varrho_{\mathrm{ac}}^{*}(B')\geq q\mu^{*}(B')$. So $\mu^{*}(B')=0$,
and $B$ is negligible.

Let $x$ be a point outside of all these negligible sets, for all pairs $p<q$. If $t>f(x)$, choose rational numbers with $f(x)\leq p<q<t$.
Then $\varrho_{\mathrm{ac}}(a)<q\mu(a)$ for all small $a\in\mathcal{V}(x)$. If $0\leq t<f(x)$, choose rational numbers with
$t<p<q\leq f(x)$. Then $\varrho_{\mathrm{ac}}(a)>p\mu(a)$ for all small $a\in\mathcal{V}(x)$. So the quotients
$\varrho_{\mathrm{ac}}(a)/\mu(a)$ converge to $f(x)$.
:::

:::{prf:theorem} Lebesgue's density theorem
:label: thm-lebesgue-density

Let $\mu$ be a locally finite measure on $X$, let $\mathcal{V}$ be a Vitali family for $\mu$, and let $A\subseteq X$ be an arbitrary set.
Then

$$
\lim_{\mathcal{V}(x)\ni a\to x}\frac{\mu^{*}(A\cap a)}{\mu(a)}=1\qquad\text{for almost every }x\in A.
$$

If $A$ is a Borel set, the limit is $0$ for almost every $x\in X\setminus A$.
:::

:::{prf:proof}
Since $\mu$ is $\sigma$-finite, $A$ has a measurable hull $H$ by {prf:ref}`thm-measurable-hulls`(2). For a Borel set $A$ we take $H=A$.
Then $\mu^{*}(A\cap a)=\mu(H\cap a)$ for every Borel set $a$. The measure $\varrho=\mu|_H$ is locally finite, and its Radon–Nikodym
derivative is $1_H$. So the claim follows from {prf:ref}`thm-differentiation-of-measures`.
:::

A point $x$ for which the limit is $1$ is a *point of density* of $A$ along $\mathcal{V}$.

:::{prf:theorem} Lebesgue's differentiation theorem
:label: thm-lebesgue-differentiation

Let $\mu$ be a locally finite measure on $X$, let $\mathcal{V}$ be a Vitali family for $\mu$, and let $f\colon X\to F$ be a locally
integrable function with values in a Banach space $F$. For almost every $x\in X$ we have

$$
\lim_{\mathcal{V}(x)\ni a\to x}\frac1{\mu(a)}\int_a\|f(y)-f(x)\|\,d\mu(y)=0\qquad\text{and}\qquad
\lim_{\mathcal{V}(x)\ni a\to x}\frac1{\mu(a)}\int_af\,d\mu=f(x).
$$
:::

:::{prf:proof}
If we change $f$ on a null set, then the integrals do not change, and $f(x)$ changes for the points $x$ of a null set only. So we may
assume that $f$ is strongly measurable. By {prf:ref}`thm-strongly-measurable-separable-range`(1), $f$ is measurable and $f(X)$ is
separable. Let $\{d_1,d_2,\dots\}$ be a dense subset of $f(X)$. For every $k$ the function $g_k(y)=\|f(y)-d_k\|$ is measurable, and the
measure $g_k\mu$ is locally finite, because $\mu$ is locally finite and $f$ is locally integrable. By
{prf:ref}`thm-differentiation-of-measures`, for almost every $x\in X$ we have

$$
\lim_{\mathcal{V}(x)\ni a\to x}\frac1{\mu(a)}\int_ag_k\,d\mu=g_k(x)\qquad\text{for all }k\geq1 .
$$

Let $x$ be such a point, and let $\varepsilon>0$. There is $k$ with $g_k(x)=\|f(x)-d_k\|<\varepsilon$. Since
$\|f(y)-f(x)\|\leq g_k(y)+g_k(x)$, the mean of $\|f(y)-f(x)\|$ over $a$ is less than $2\varepsilon$ for all small $a\in\mathcal{V}(x)$.
This proves the first claim. For all small $a$ the function $f$ is Bochner integrable on $a$, and by
{prf:ref}`thm-bochner-integrability`

$$
\Big\|\frac1{\mu(a)}\int_af\,d\mu-f(x)\Big\|=\Big\|\frac1{\mu(a)}\int_a(f(y)-f(x))\,d\mu(y)\Big\|\leq\frac1{\mu(a)}\int_a\|f(y)-f(x)\|\,d\mu(y).
$$

So the second claim follows from the first.
:::

(sec-dm-balls)=
## Differentiation along balls

:::{prf:corollary} Differentiation along balls
:label: cor-differentiation-along-balls

Let $\mu$ and $\varrho$ be locally finite measures on $X$, let $f\colon X\to F$ be locally integrable for $\mu$ with values in a Banach
space $F$, and let $A\subseteq X$.

1. Let $\mu$ be uniformly locally doubling, and let $K\geq0$. Almost every $x\in X$ has the following property. Let $(w_j)$ be a
   sequence in $X$, and let $(\delta_j)$ be a sequence of positive numbers with $\delta_j\to0$ and $d(x,w_j)\leq K\delta_j$ for all $j$.
   Then the balls $a_j=\overline{B}(w_j,\delta_j)$ satisfy

   $$
   \begin{gathered}
   \frac{\varrho(a_j)}{\mu(a_j)}\to\frac{d\varrho}{d\mu}(x),\qquad\frac1{\mu(a_j)}\int_{a_j}f\,d\mu\to f(x),\\
   \frac1{\mu(a_j)}\int_{a_j}\|f(y)-f(x)\|\,d\mu(y)\to0,
   \end{gathered}
   $$

   and $\mu^{*}(A\cap a_j)/\mu(a_j)\to1$ if $x\in A$.
1. Let $X$ be a real normed space of finite dimension $n\geq1$, and let $\mu$ be an arbitrary locally finite measure on $X$. The same
   limits hold for almost every $x\in X$ if $a_j=\overline{B}(x,\delta_j)$ with positive numbers $\delta_j\to0$.

In particular (1) holds for Lebesgue measure on $\mathbb{R}^n$ and for the balls of an arbitrary norm.
:::

:::{prf:proof}
We apply the three theorems to a Vitali family $\mathcal{V}$ for $\mu$. In (1) let $\mathcal{V}$ be the family of
{prf:ref}`prop-examples-of-vitali-families`(2) for the number $K$. Then $a_j\in\mathcal{V}(x)$, and
$a_j\subseteq\overline{B}(x,(K+1)\delta_j)$. So for every $\varepsilon>0$ almost all sets $a_j$ are contained in
$\overline{B}(x,\varepsilon)$. In (2) we use the family of {prf:ref}`prop-examples-of-vitali-families`(4). The measure $\mu$ is
s-finite by the last claim of {prf:ref}`thm-besicovitch-covering-almost-everywhere`. The last claim follows from
{prf:ref}`prop-doubling-measures`(2).
:::

(sec-dm-limsup)=
## Points in infinitely many neighbourhoods

The sets of the points that lie within the distance $r_i$ of a set $S_i$ for infinitely many $i$ occur in the theory of Diophantine
approximation. The following theorem says that such a set changes only by a null set if all numbers $r_i$ are multiplied by the same
constant.

:::{prf:theorem} Neighbourhoods with proportional radii
:label: thm-limsup-of-neighbourhoods

Let $\mu$ be a locally finite and uniformly locally doubling measure on $X$. Let $S_1,S_2,\dots$ be subsets of $X$, and let
$r_1,r_2,\dots$ be positive numbers with $r_i\to0$. For $S\subseteq X$ and $r>0$ let $S^{(r)}$ be the set of the points $x\in X$ with
$d(x,s)<r$ for some $s\in S$, and let $\limsup_iS_i^{(r_i)}=\bigcap_{k\geq1}\bigcup_{i\geq k}S_i^{(r_i)}$ be the set of the points that
belong to $S_i^{(r_i)}$ for infinitely many $i$.

1. Let $M>0$, and let $r_1',r_2',\dots$ be positive numbers with $r_i'\geq Mr_i$ for all but finitely many $i$. Then almost every point
   of $\limsup_iS_i^{(r_i)}$ belongs to $\limsup_iS_i^{(r_i')}$.
1. If $M>0$, then $\limsup_iS_i^{(Mr_i)}=\limsup_iS_i^{(r_i)}$ up to a null set.
1. Up to a null set, $\limsup_iS_i^{(r_i)}$ is the set of the points whose distance from $S_i$ is at most $r_i$ for infinitely many
   $i$.
:::

:::{prf:proof}
(1) We may assume that $r_i'\geq Mr_i$ for all $i$. For $k\geq1$ let $Z_k$ be the set of the points of $\limsup_iS_i^{(r_i)}$ that do not
belong to $\bigcup_{i\geq k}S_i^{(r_i')}$. We have to show that $Z_k$ is negligible. Suppose that it is not. By
{prf:ref}`cor-differentiation-along-balls`(1) with $K=2/M$ there is a point $x\in Z_k$ such that $\mu(Z_k\cap a_j)/\mu(a_j)\to1$ for
all sequences of balls as in the corollary. For infinitely many $i$ there is $s_i\in S_i$ with $d(x,s_i)<r_i$. We use the balls
$a_i=\overline{B}(s_i,\frac12Mr_i)$ for these $i$. We have $d(x,s_i)\leq K\cdot\frac12Mr_i$, and the radii converge to $0$. But for
$i\geq k$ the ball $a_i$ is contained in $S_i^{(r_i')}$, and so it is disjoint from $Z_k$. This is a contradiction.

(2) We apply (1) to the numbers $r_i$ and $Mr_i$, and then to the numbers $Mr_i$ and $r_i$ with $1/M$ in place of $M$.

(3) If the distance of $x$ from $S_i$ is at most $r_i$, then $x\in S_i^{(2r_i)}$. So the claim follows from (2) with $M=2$.
:::

% history

Lebesgue studied the derivatives of set functions in his paper of 1910. He shows that an additive and absolutely continuous function of
measurable sets in $\mathbb{R}^n$ has a finite derivative almost everywhere, taken along sets that fill a fixed proportion of a ball, and
that it is the indefinite integral of this derivative (no. 31, p. 399 of {cite}`Lebesgue1910`). The proof rests on Vitali's covering theorem.
He also defines the density of a set of real numbers at a point and proves that the density of a measurable set is $1$ at almost all of
its points (no. 33, pp. 406–407 of {cite}`Lebesgue1910`), and he deduces the differentiation theorem for integrable functions of one variable
from the case of characteristic functions (no. 34, pp. 407–408 of {cite}`Lebesgue1910`).

Le Donne and Rigot credit Besicovitch with the theorem that Lebesgue's differentiation theorem for concentric balls holds for every
locally finite Borel measure on $\mathbb{R}^n$, and they state a theorem of Preiss that characterises the complete separable metric spaces
with this property by a covering property of balls (Section 1.1 and Theorem 1.5 of {cite}`LeDonneRigot2017`). Beresnevich and Velani use
{prf:ref}`thm-limsup-of-neighbourhoods` to prove a zero-one law for systems of linear forms. The first law of this kind, for the
approximation of numbers by fractions, is due to Cassels, as they report (Section 1 of {cite}`BeresnevichVelani2008`).

The text follows Mathlib, where the notion of a Vitali family unites the theorems of Vitali and of Besicovitch. The proof of
{prf:ref}`thm-differentiation-of-measures` uses the Radon–Nikodym theorem from the beginning, and compares the quotients with the
known density. For Lebesgue measure Cohn proves the theorem on the quotients of two measures and the density theorem (Theorem 6.2.3
and Corollary 6.2.6 of {cite}`Cohn2013`), and Fremlin proves the differentiation theorem for integrable functions and the density theorem
(261C–261E of {cite}`Fremlin2003`). For concentric Euclidean balls and Radon measures on $\mathbb{R}^n$ the theorems are in the book of Evans
and Gariepy (Theorems 1.30 and 1.32 of {cite}`EvansGariepy2015`) and in another volume of the book of Fremlin (472D of {cite}`Fremlin2003Vol4`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory/Covering`: the files
`VitaliFamily.lean`, `Differentiation.lean`, `Vitali.lean`, `Besicovitch.lean`, and
`OneDim.lean` (by Sébastien Gouëzel), and `DensityTheorem.lean` and `LiminfLimsup.lean` (by Oliver Nash).
The last of these files takes its lemma from a paper of Cassels of 1950. Mathlib expresses the limits along a Vitali family by filters,
and it constructs the density in the differentiation theorem from the limits.
