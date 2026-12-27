(sec-regular-measures)=
# Regular measures

A measure on a topological space is regular if the measure of a set can be computed from the outside by open sets and from the inside by
compact sets. Regularity connects the measure with the topology: it makes it possible to approximate measurable functions by continuous
ones, and to recover a measure from the integrals of the continuous functions. On the spaces that occur most often in analysis, such as
the open subsets of $\mathbb{R}^n$ and the separable complete metric spaces, every finite Borel measure is regular.

This page contains, as its main results, the regularity of the measures on metrizable spaces ({prf:ref}`thm-regularity-metrizable`);
the theorem that a finite Borel measure on a separable completely metrizable space is almost carried by a compact set
({prf:ref}`thm-tightness-polish`); Lusin's theorem on the continuity of measurable functions ({prf:ref}`thm-lusin`); and the
Vitali–Carathéodory theorem on the approximation by semicontinuous functions ({prf:ref}`thm-vitali-caratheodory`).

It also contains the definition of regularity ({prf:ref}`def-regular-measure`) with its first consequences
({prf:ref}`prop-regular-measures` and {prf:ref}`prop-self-supporting-sets`); a criterion for regularity
({prf:ref}`lem-regularity-from-open-sets`); the measures that are positive on open sets ({prf:ref}`def-strictly-positive-measure`
and {prf:ref}`prop-strictly-positive-measures`); the theorem that a finite measure is determined by the integrals of the bounded
continuous functions ({prf:ref}`thm-measures-determined-by-continuous-functions`); and measures that are not regular
({prf:ref}`ex-regular-and-inner-regular`).

**Conventions.** On this page $X$ is a topological space, $\mathcal{A}$ is a $\sigma$-algebra on $X$ that contains the open sets,
and $\mu$ is a measure on $\mathcal{A}$. A *Borel measure* on $X$ is a measure on the $\sigma$-algebra of the Borel sets of $X$. In a
Hausdorff space the compact sets are closed, and so they belong to $\mathcal{A}$. The restriction of $\mu$ to a set $A\in\mathcal{A}$ is
the measure $\mu|_A$ on $\mathcal{A}$ with $\mu|_A(B)=\mu(A\cap B)$. A set $A\in\mathcal{A}$ is *$\sigma$-finite* for $\mu$ if it is
the union of a sequence of sets in $\mathcal{A}$ of finite measure.

(sec-rm-regularity)=
## Regularity

:::{prf:definition} Outer regular, regular, and weakly regular measures
:label: def-regular-measure

Let $X$ be a topological space, and let $\mu$ be a measure on a $\sigma$-algebra $\mathcal{A}$ on $X$ that contains the open sets.

1. The measure $\mu$ is *outer regular* if $\mu(A)=\inf\{\mu(U):U\supseteq A,\ U\text{ open}\}$ for every $A\in\mathcal{A}$.
1. The measure $\mu$ is *weakly regular* if it is outer regular and $\mu(U)=\sup\{\mu(F):F\subseteq U,\ F\text{ closed}\}$ for
   every open set $U\subseteq X$.
1. Let $X$ be a Hausdorff space. The measure $\mu$ is *regular* if it is outer regular, $\mu(K)<\infty$ for every compact set
   $K\subseteq X$, and $\mu(U)=\sup\{\mu(K):K\subseteq U,\ K\text{ compact}\}$ for every open set $U\subseteq X$.
1. Let $X$ be a Hausdorff space. The measure $\mu$ is *inner regular* if $\mu(A)=\sup\{\mu(K):K\subseteq A,\ K\text{ compact}\}$
   for every $A\in\mathcal{A}$.
:::

A regular measure is weakly regular, since compact subsets of a Hausdorff space are closed. A regular measure need not be inner regular,
and an inner regular measure need not be regular; see {prf:ref}`ex-regular-and-inner-regular`.

:::{prf:proposition} Properties of regular measures
:label: prop-regular-measures

Let $X$ be a Hausdorff space, and let $\mu$ be a measure on a $\sigma$-algebra $\mathcal{A}$ on $X$ that contains the open sets.

1. Let $\mu$ be regular, and let $A\in\mathcal{A}$ be the union of a sequence of sets in $\mathcal{A}$ of finite measure. Then
   $\mu(A)=\sup\{\mu(K):K\subseteq A,\ K\text{ compact}\}$.
1. Let $\mu$ be regular, let $A\in\mathcal{A}$ with $\mu(A)<\infty$, and let $\varepsilon>0$. There are a compact set $K$ and an open
   set $U$ with $K\subseteq A\subseteq U$ and $\mu(U\setminus K)<\varepsilon$.
1. If $\mu(X)<\infty$, then $\mu$ is regular if and only if it is inner regular.
1. If $\mu$ is regular and $c\in[0,\infty)$, then $c\mu$ is regular. If $\mu$ is regular, $A\in\mathcal{A}$, and $\mu(A)<\infty$, then
   the measure $B\mapsto\mu(A\cap B)$ on $\mathcal{A}$ is regular.
1. Two regular measures on $\mathcal{A}$ that agree on the compact sets are equal. Two outer regular measures on $\mathcal{A}$ that
   agree on the open sets are equal.
1. If $h\colon X\to Y$ is a homeomorphism onto a topological space $Y$ and $\mu$ is a regular Borel measure on $X$, then the image
   measure $h_*\mu$ is a regular Borel measure on $Y$.
:::

:::{prf:proof}
(1) and (2). Let first $\mu(A)<\infty$, and let $\varepsilon>0$. There is an open set $U\supseteq A$ with $\mu(U)<\mu(A)+\varepsilon$, and
there is a compact set $L\subseteq U$ with $\mu(L)>\mu(U)-\varepsilon$. Since $\mu(U\setminus A)<\varepsilon$, there is an open set
$W\supseteq U\setminus A$ with $\mu(W)<\varepsilon$. The set $K=L\setminus W$ is compact and is contained in $A$, and
$\mu(U\setminus K)\leq\mu(U\setminus L)+\mu(W)<2\varepsilon$. This proves (2), and (1) for sets of finite measure. In the general case $A$
is the union of an increasing sequence of sets $A_n\in\mathcal{A}$ of finite measure, and $\mu(A)=\lim\mu(A_n)$. So the claim for $A$
follows from the claim for the sets $A_n$.

(3) If $\mu$ is finite and regular, then it is inner regular by (1). Let $\mu$ be finite and inner regular, let $A\in\mathcal{A}$, and let
$\varepsilon>0$. There is a compact set $K\subseteq X\setminus A$ with $\mu(K)>\mu(X\setminus A)-\varepsilon$. The set $U=X\setminus K$ is
open, it contains $A$, and $\mu(U)<\mu(A)+\varepsilon$. So $\mu$ is outer regular. The other two conditions are clear.

(4) The first claim is clear. For the second, let $\nu$ be the measure $B\mapsto\mu(A\cap B)$. It is finite. By (1) for the sets $A\cap B$
it is inner regular, and so it is regular by (3).

(5) A regular measure is determined by its values at the compact sets, because these determine its values at the open sets, and an outer
regular measure is determined by its values at the open sets.

(6) The map $h$ gives a bijection between the open sets of $X$ and of $Y$, between the compact sets, and between the Borel sets.
:::

A finite measure is therefore regular if it can be approximated from the inside. The next lemma shows that it is enough to approximate the
open sets.

:::{prf:lemma} Regularity from the approximation of open sets
:label: lem-regularity-from-open-sets

Let $\mu$ be a finite Borel measure on a topological space $X$ such that $\mu(U)=\sup\{\mu(F):F\subseteq U,\ F\text{ closed}\}$ for every
open set $U\subseteq X$. Then for every Borel set $A\subseteq X$ and every $\varepsilon>0$ there are a closed set $F$ and an open set $U$
with $F\subseteq A\subseteq U$ and $\mu(U\setminus F)<\varepsilon$. In particular $\mu$ is weakly regular.
:::

:::{prf:proof}
Let $\mathcal{B}$ be the family of the Borel sets $A$ that have the property for every $\varepsilon>0$. It contains the open sets by
assumption. With $A$ it contains $X\setminus A$, because $X\setminus U\subseteq X\setminus A\subseteq X\setminus F$ and
$(X\setminus F)\setminus(X\setminus U)=U\setminus F$. Let $A=\bigcup_{n\geq1}A_n$ with $A_n\in\mathcal{B}$, and choose
$F_n\subseteq A_n\subseteq U_n$ with $\mu(U_n\setminus F_n)<2^{-n-1}\varepsilon$. Let $U=\bigcup_nU_n$. Then
$\mu(U\setminus\bigcup_nF_n)<\frac\varepsilon2$. Since $\mu$ is finite, $\mu(U\setminus(F_1\cup\dots\cup F_N))<\varepsilon$ for some $N$.
So $A\in\mathcal{B}$, and $\mathcal{B}$ is a $\sigma$-algebra that contains the open sets.
:::

:::{prf:theorem} Regularity of measures on metrizable spaces
:label: thm-regularity-metrizable

Let $X$ be a metrizable space, and let $\mu$ be a Borel measure on $X$.

1. Suppose that $X$ is the union of a sequence of open sets of finite measure. Then for every Borel set $A\subseteq X$ and every
   $\varepsilon>0$ there are a closed set $F$ and an open set $U$ with $F\subseteq A\subseteq U$ and $\mu(U\setminus F)<\varepsilon$. So
   $\mu$ is weakly regular. The assumption holds if $\mu$ is finite, and if $\mu$ is locally finite and $X$ is separable.
1. If $X$ is $\sigma$-compact and $\mu$ is locally finite, then $\mu$ is regular.
1. If $X$ is locally compact and separable, and $\mu(K)<\infty$ for every compact set $K\subseteq X$, then $\mu$ is regular.

The space $X$ is metrizable, locally compact, and separable if and only if it is a locally compact Hausdorff space with a countable base.
:::

:::{prf:proof}
Let $d$ be a metric that defines the topology of $X$. An open set $U\neq X$ is the union of the increasing sequence of the closed sets
$\{x\in X:d(x,y)\geq\frac1n\text{ for all }y\in X\setminus U\}$ ({prf:ref}`thm-metric-perfectly-normal`). Hence every finite Borel
measure on $X$ satisfies the assumption of {prf:ref}`lem-regularity-from-open-sets`.

(1) Let $X=\bigcup_{n\geq1}X_n$ with open sets $X_n$ of finite measure. The measures $B\mapsto\mu(B\cap X_n)$ are finite. By
{prf:ref}`lem-regularity-from-open-sets` there are open sets $U_n\supseteq A$ with $\mu((U_n\cap X_n)\setminus A)<2^{-n-1}\varepsilon$.
The set $U=\bigcup_n(U_n\cap X_n)$ is open, it contains $A$, and $\mu(U\setminus A)<\frac\varepsilon2$. The same argument for
$X\setminus A$ gives an open set $V\supseteq X\setminus A$ with $\mu(V\cap A)<\frac\varepsilon2$. The set $F=X\setminus V$ is closed, it
is contained in $A$, and $\mu(U\setminus F)=\mu(U\setminus A)+\mu(A\cap V)<\varepsilon$. If $\mu$ is locally finite and $X$ is separable,
then $X$ is second countable ({prf:ref}`thm-separable-metric-spaces`), and the assumption holds by
{prf:ref}`prop-locally-finite-measures`(2).

(2) A $\sigma$-compact metrizable space is separable, since compact metrizable spaces are. So $\mu$ is weakly regular by (1), and it is
finite on compact sets by {prf:ref}`prop-locally-finite-measures`(1). Let $X$ be the union of the increasing sequence of compact
sets $K_n$. If $F$ is closed, then $\mu(F)=\lim\mu(F\cap K_n)$, and the sets $F\cap K_n$ are compact. So
$\mu(U)=\sup\{\mu(F):F\subseteq U\text{ closed}\}=\sup\{\mu(K):K\subseteq U\text{ compact}\}$ for every open set $U$.

(3) In a locally compact space every point has a compact neighbourhood, so $\mu$ is locally finite. A separable metrizable space is second
countable, and so it is a Lindelöf space ({prf:ref}`thm-second-countable-lindelof`); if it is locally compact, it is $\sigma$-compact
({prf:ref}`prop-locally-compact-lindelof`). So the claim follows from (2). For the last statement, a locally compact Hausdorff
space is regular ({prf:ref}`prop-locally-compact-r1`), and a regular Hausdorff space with a countable base is metrizable
({prf:ref}`thm-urysohn-metrization`) and separable.
:::

In particular every Borel measure on an open subset of $\mathbb{R}^n$ that is finite on the compact subsets is regular. This applies to
Lebesgue measure.

:::{prf:theorem} Tightness of finite measures
:label: thm-tightness-polish

Let $X$ be a separable completely metrizable space, and let $\mu$ be a Borel measure on $X$.

1. If $\mu$ is finite, then for every $\varepsilon>0$ there is a compact set $K\subseteq X$ with $\mu(X\setminus K)<\varepsilon$.
   Moreover $\mu$ is regular and inner regular.
1. If $A\subseteq X$ is a Borel set that is the union of a sequence of Borel sets of finite measure, then
   $\mu(A)=\sup\{\mu(K):K\subseteq A,\ K\text{ compact}\}$.
:::

:::{prf:proof}
(1) Let $d$ be a complete metric that defines the topology of $X$, and let $(x_i)_{i\geq1}$ be a dense sequence in $X$; the case
$X=\varnothing$ is trivial. For every $n\geq1$ the closed balls $B_{n,i}$ with centre $x_i$ and radius $\frac1n$ cover $X$. Since $\mu$ is
finite, there is a number $m_n$ such that the set $K_n=B_{n,1}\cup\dots\cup B_{n,m_n}$ satisfies $\mu(X\setminus K_n)<2^{-n}\varepsilon$.
Let $K=\bigcap_nK_n$. This set is closed, and so it is complete for the metric $d$. It is totally bounded, since $K\subseteq K_n$ for
every $n$. Hence it is compact, and $\mu(X\setminus K)<\varepsilon$.

Let $A$ be a Borel set. By {prf:ref}`thm-regularity-metrizable`(1) there is a closed set $F\subseteq A$ with
$\mu(A\setminus F)<\varepsilon$. The set $F\cap K$ is compact, and $\mu(A\setminus(F\cap K))<2\varepsilon$. So $\mu$ is inner regular, and
it is regular by {prf:ref}`prop-regular-measures`(3).

(2) The set $A$ is the union of an increasing sequence of Borel sets $A_n$ of finite measure. By (1) for the finite measures
$B\mapsto\mu(A_n\cap B)$ there are compact sets $K_n\subseteq A_n$ with $\mu(A_n\setminus K_n)<\frac1n$. Since $\mu(A_n)\to\mu(A)$, also
$\mu(K_n)\to\mu(A)$.
:::

A finite Borel measure on $X$ with the property in {prf:ref}`thm-tightness-polish`(1) is called *tight*. Neither regularity nor
finiteness on the compact sets is claimed in (2). On the space $\mathbb{Q}$ of the rational numbers, which is not completely metrizable,
every finite Borel measure is a sum of point masses, and so it is tight too.

:::{prf:example} Regular and inner regular measures
:label: ex-regular-and-inner-regular

1. Let $\mu$ be the restriction of the measure of {prf:ref}`prop-dieudonne-measure` to the Borel sets of the ordinal $\omega_1$
   with the order topology. Then $\mu$ is a finite Borel measure on a locally compact Hausdorff space with $\mu(\omega_1)=1$. It is not
   regular, because every compact subset of $\omega_1$ is contained in an interval $[0,\alpha]$ with $\alpha<\omega_1$, and so it is a null
   set.
1. Let $\mathbb{R}_d$ be the set of the real numbers with the discrete topology, and let $X=\mathbb{R}\times\mathbb{R}_d$, which is a
   locally compact metrizable space. For a Borel set $A\subseteq X$ and $y\in\mathbb{R}$ let $A_y=\{x\in\mathbb{R}:(x,y)\in A\}$. Let
   $\nu(A)=\sum_{y\in\mathbb{R}}\lambda(A_y)$, where $\lambda$ is Lebesgue measure on $\mathbb{R}$. Let $\mu(A)=\nu(A)$ if
   $A_y=\varnothing$ for all but countably many $y$, and $\mu(A)=\infty$ otherwise. Then $\mu$ and $\nu$ are Borel measures on $X$ that are
   finite on the compact sets. They agree on the compact sets, which have only finitely many nonempty sections, and on the open sets, whose
   nonempty sections have positive measure. The measure $\nu$ is inner regular, and $\mu$ is regular. Let $D=\{0\}\times\mathbb{R}_d$. Then
   $\nu(D)=0$ and $\mu(D)=\infty$. So $\nu$ is not outer regular, since $\nu(U)=\infty$ for every open set $U\supseteq D$, and $\mu$ is not
   inner regular, since the compact subsets of $D$ are finite and have measure $0$.
:::

(sec-rm-positive)=
## Sets and measures without null pieces

:::{prf:definition} Strictly positive measure
:label: def-strictly-positive-measure

Let $X$ be a topological space. A measure $\mu$ on a $\sigma$-algebra on $X$ that contains the open sets is *strictly positive* if
$\mu(U)>0$ for every nonempty open set $U\subseteq X$.
:::

Lebesgue measure on $\mathbb{R}^n$ is strictly positive, because every nonempty open set contains a box of positive measure.

:::{prf:proposition} Properties of strictly positive measures
:label: prop-strictly-positive-measures

Let $X$ be a topological space, and let $\mu$ be a strictly positive measure on a $\sigma$-algebra $\mathcal{A}$ on $X$ that contains the
open sets.

1. A set $A\in\mathcal{A}$ with $\mu(X\setminus A)=0$ is dense in $X$, and a set in $\mathcal{A}$ of measure zero has empty interior.
1. Let $Y$ be a Hausdorff space, and let $f,g\colon X\to Y$ be continuous. If $f=g$ almost everywhere, then $f=g$.
1. A closed null set is nowhere dense, and a null set that is the union of a sequence of closed sets is meagre.
1. If $\nu$ is a measure on $\mathcal{A}$ such that every null set of $\nu$ is a null set of $\mu$, then $\nu$ is strictly positive.

A measure on a $\sigma$-algebra that contains the open sets is strictly positive if and only if its support is the whole space.
:::

:::{prf:proof}
(1) A nonempty open set has positive measure, so it is not contained in a null set. (2) The set $\{f\neq g\}$ is open, since $Y$ is a
Hausdorff space, and it is a null set. By (1) it is empty. (3) The interior of a closed null set is empty by (1), and the second claim
follows from the first. (4) If $U$ is open and $\nu(U)=0$, then $\mu(U)=0$, and so $U=\varnothing$. The last statement follows from the
definition of the support: a point $x$ belongs to the support if and only if every open neighbourhood of $x$ has positive measure.
:::

A null set can be dense, like $\mathbb{Q}$ in $\mathbb{R}$, and a nowhere dense closed set can have positive measure.

:::{prf:proposition} Removing the null pieces of a set
:label: prop-self-supporting-sets

Let $X$ be a Hausdorff space, let $\mu$ be a regular measure on a $\sigma$-algebra $\mathcal{A}$ on $X$ that contains the open sets, and
let $A\in\mathcal{A}$ be the union of a sequence of sets in $\mathcal{A}$ of finite measure, or an open set. Let $A_0$ be the set of the
points $x\in A$ such that $\mu(A\cap U)>0$ for every open neighbourhood $U$ of $x$.

1. There is an open set $W$ with $A_0=A\setminus W$. If $A$ is closed, or compact, then so is $A_0$.
1. $\mu(A\setminus A_0)=0$.
1. If $U$ is an open set with $U\cap A_0\neq\varnothing$, then $\mu(U\cap A_0)>0$.

In particular the complement of the support of $\mu$ is a null set, and the measure $\mu$ is zero if its support is empty.
:::

:::{prf:proof}
(1) Let $W$ be the union of all open sets $U$ with $\mu(A\cap U)=0$. A point $x\in A$ is not in $A_0$ if and only if it belongs to $W$.

(2) Let $K$ be a compact subset of $A\cap W$. It is covered by finitely many open sets $U$ with $\mu(A\cap U)=0$, and so $\mu(K)=0$. If
$A$ is open, then $A\cap W$ is open, and $\mu(A\cap W)=0$ by the regularity of $\mu$. In the other case $A\cap W$ is the union of a
sequence of sets of finite measure, and $\mu(A\cap W)=0$ by {prf:ref}`prop-regular-measures`(1).

(3) Let $x\in U\cap A_0$. Then $\mu(U\cap A)>0$, and $\mu(U\cap A_0)=\mu(U\cap A)$ by (2). The last statement is the case $A=X$, in which
$A_0$ is the support of $\mu$.
:::

(sec-rm-functions)=
## Measurable functions and continuous functions

:::{prf:theorem} Lusin's theorem
:label: thm-lusin

Let $X$ be a Hausdorff space, let $\mu$ be a regular measure on a $\sigma$-algebra $\mathcal{A}$ on $X$ that contains the open sets, and
let $A\in\mathcal{A}$ with $\mu(A)<\infty$ and $\varepsilon>0$.

1. Let $Y$ be a second countable topological space, and let $f\colon A\to Y$ be a map such that $f^{-1}(V)\in\mathcal{A}$ for every
   open set $V\subseteq Y$. Then there is a compact set $K\subseteq A$ with $\mu(A\setminus K)<\varepsilon$ such that the restriction of
   $f$ to $K$ is continuous.
1. Let $X$ be locally compact, and let $f\colon A\to\mathbb{R}$ be measurable. Then there are a compact set $K\subseteq A$ with
   $\mu(A\setminus K)<\varepsilon$ and a continuous function $g\colon X\to\mathbb{R}$ with compact support such that $g=f$ on $K$ and
   $|g|\leq\sup_A|f|$.
:::

:::{prf:proof}
(1) Let $V_1,V_2,\dots$ be a base of $Y$. For every $n$ the sets $f^{-1}(V_n)$ and $A\setminus f^{-1}(V_n)$ have finite measure. By
{prf:ref}`prop-regular-measures`(2) there are compact sets $K_n\subseteq f^{-1}(V_n)$ and $L_n\subseteq A\setminus f^{-1}(V_n)$
with $\mu(A\setminus(K_n\cup L_n))<2^{-n}\varepsilon$. The set $K=\bigcap_n(K_n\cup L_n)$ is compact, and $\mu(A\setminus K)<\varepsilon$.
For every $n$ we have $K\cap f^{-1}(V_n)=K\setminus L_n$, which is open in $K$. So the restriction of $f$ to $K$ is continuous.

(2) Let $K$ be as in (1). If $K=\varnothing$, let $g=0$. Otherwise let $c=\max_K|f|$. There is an open set $W\supseteq K$ whose closure is
compact, by {prf:ref}`prop-locally-compact-r1`. The compact Hausdorff space $\overline{W}$ is normal
({prf:ref}`thm-compact-normal`), and by Tietze's extension theorem there is a continuous function $h\colon\overline{W}\to[-c,c]$ that
is equal to $f$ on $K$. By {prf:ref}`thm-urysohn-locally-compact` there is a continuous function $\varphi\colon X\to[0,1]$ with compact
support contained in $W$ that is equal to $1$ on $K$. Let $g=\varphi h$ on $W$ and $g=0$ on $X\setminus W$. This function has the required
properties.
:::

The theorem does not say that $f$ is continuous at the points of $K$. For example, the indicator function of $\mathbb{Q}\cap[0,1]$ is not
continuous at any point of $[0,1]$, but its restriction to a closed set of irrational numbers is constant.

:::{prf:theorem} Vitali–Carathéodory theorem
:label: thm-vitali-caratheodory

Let $X$ be a topological space, let $\mu$ be a weakly regular measure on a $\sigma$-algebra on $X$ that contains the open sets, let
$f\colon X\to\mathbb{R}$ be integrable, and let $\varepsilon>0$. Then there are an integrable lower semicontinuous function
$g\colon X\to(-\infty,\infty]$ and an integrable upper semicontinuous function $h\colon X\to[-\infty,\infty)$ with

$$
h\leq f\leq g\qquad\text{and}\qquad\int(g-h)\,d\mu<\varepsilon .
$$

If $\mu$ is $\sigma$-finite, then $g$ and $h$ can be chosen such that $h(x)<f(x)<g(x)$ for every $x\in X$. If $f\geq0$, then $h$ can be
chosen bounded, with $h\geq0$, in the first statement.
:::

:::{prf:proof}
*Nonnegative functions.* Let $f\geq0$. By {prf:ref}`thm-simple-approximation` the function $f$ is the limit of an increasing
sequence of nonnegative simple functions. The differences of successive functions are nonnegative simple functions, and so
$f=\sum_{k\geq1}c_k1_{A_k}$ with real numbers $c_k>0$ and measurable sets $A_k$. By monotone convergence
$\sum_kc_k\mu(A_k)=\int f\,d\mu<\infty$. In particular $\mu(A_k)<\infty$ for every $k$. Since $\mu$ is outer regular, there are open sets
$U_k\supseteq A_k$ with $c_k\mu(U_k\setminus A_k)<2^{-k-2}\varepsilon$. There are also closed sets $F_k\subseteq A_k$ with
$c_k\mu(A_k\setminus F_k)<2^{-k-2}\varepsilon$. To see this, let $\delta>0$, choose a closed set $F\subseteq U_k$ with
$\mu(U_k\setminus F)<\delta$ and an open set $W\supseteq U_k\setminus A_k$ with $\mu(W)<\mu(U_k\setminus A_k)+\delta$, and put
$F'=F\setminus W$. Then $F'$ is closed, $F'\subseteq A_k$, and

$$
\mu(A_k\setminus F')\leq\mu(U_k\setminus F)+\mu(W\cap A_k)<\delta+\mu(W)-\mu(U_k\setminus A_k)<2\delta .
$$

Let $g=\sum_kc_k1_{U_k}$, and let $h=\sum_{k\leq N}c_k1_{F_k}$, where $N$ is so large that $\sum_{k>N}c_k\mu(A_k)<\frac\varepsilon4$. The
function $g$ is lower semicontinuous by {prf:ref}`prop-semicontinuous-indicator` and {prf:ref}`thm-semicontinuous-suprema`(2),
and $h$ is upper semicontinuous and bounded, because $-h$ is a finite sum of lower semicontinuous functions. We have $0\leq h\leq f\leq g$
and

$$
\int g\,d\mu\leq\int f\,d\mu+\frac\varepsilon4,\qquad\int h\,d\mu\geq\int f\,d\mu-\frac\varepsilon4-\frac\varepsilon4 .
$$

So $g$ and $h$ are integrable, and $\int(g-h)\,d\mu\leq\frac34\varepsilon<\varepsilon$.

*The general case.* Let $f^+$ and $f^-$ be the positive and the negative part of $f$, and let $(g_1,h_1)$ and $(g_2,h_2)$ be pairs as
in the first case for $f^+$ and $f^-$, with $\frac\varepsilon2$ in place of $\varepsilon$. The functions $g=g_1-h_2$ and $h=h_1-g_2$ have
the required inequalities. If $h_2\leq c$, then $g+c=g_1+(c-h_2)$ is a sum of two lower semicontinuous functions with values in
$[0,\infty]$, and so $g$ is lower semicontinuous. In the same way $h$ is upper semicontinuous.

*Strict inequalities.* If $\mu$ is $\sigma$-finite, there is a measurable function $w\colon X\to(0,\infty)$ with
$\int w\,d\mu<\frac\varepsilon4$ by {prf:ref}`prop-strictly-positive-integrable-function`. Let $g$ be the first function of a pair
for $f+w$ and $\frac\varepsilon4$, and let $h$ be the second function of a pair for $f-w$ and $\frac\varepsilon4$. Then
$h\leq f-w<f<f+w\leq g$, and $\int(g-h)\,d\mu<\frac\varepsilon4+\int2w\,d\mu+\frac\varepsilon4\leq\varepsilon$.
:::

The function $g$ must be allowed to take the value $\infty$. In fact, let $g\colon\mathbb{R}\to\mathbb{R}$ be lower semicontinuous. The
closed sets $\{g\leq n\}$ cover $\mathbb{R}$, and by Baire's theorem ({prf:ref}`thm-baire-closed-cover`) one of them contains a
nonempty open interval. So $g\geq f$ is impossible if $f$ is not bounded above on any such interval. An example is the function that has
the value $q$ at a rational number $\frac pq$ in lowest terms, with $q\geq1$, and the value $0$ at the irrational numbers. Its integral is
$0$.

:::{prf:theorem} Measures determined by continuous functions
:label: thm-measures-determined-by-continuous-functions

Let $X$ and $Y$ be perfectly normal spaces, for example metrizable spaces.

1. Let $\mu$ and $\nu$ be finite Borel measures on $X$ such that $\int f\,d\mu=\int f\,d\nu$ for every bounded continuous function
   $f\colon X\to[0,\infty)$. Then $\mu=\nu$.
1. Let $\varrho$ and $\varrho'$ be finite measures on the product $\sigma$-algebra of the Borel sets of $X$ and of $Y$ such that
   $\int f(x)g(y)\,d\varrho(x,y)=\int f(x)g(y)\,d\varrho'(x,y)$ for all bounded continuous functions $f\colon X\to[0,\infty)$ and
   $g\colon Y\to[0,\infty)$. Then $\varrho=\varrho'$.
1. Let $\mu$ and $\nu$ be finite Borel measures on $X$ and on $Y$, and let $\varrho$ be a finite measure on the product
   $\sigma$-algebra such that $\int f(x)g(y)\,d\varrho(x,y)=\int f\,d\mu\int g\,d\nu$ for all functions $f$ and $g$ as in (2). Then
   $\varrho$ is the product measure $\mu\otimes\nu$.
:::

:::{prf:proof}
Let $F\subseteq X$ be a closed set. There is a continuous function $h\colon X\to[0,1]$ with $F=h^{-1}(0)$
({prf:ref}`thm-perfectly-normal-zero-sets`). The functions $f_n=(1-h)^n$ are continuous with values in $[0,1]$, and they decrease to the
indicator function $1_F$.

(1) By dominated convergence $\mu(F)=\lim\int f_n\,d\mu=\lim\int f_n\,d\nu=\nu(F)$ for every closed set $F$. The closed sets form a
$\pi$-system that contains $X$ and generates the Borel sets. So $\mu=\nu$ by {prf:ref}`thm-uniqueness-of-measures`.

(2) Let $F\subseteq X$ and $G\subseteq Y$ be closed, and let $f_n$ and $g_n$ be the functions for $F$ and $G$. The products $f_n(x)g_n(y)$
tend to the indicator function of $F\times G$. By dominated convergence $\varrho(F\times G)=\varrho'(F\times G)$. These products form a
$\pi$-system that contains $X\times Y$ and generates the product $\sigma$-algebra ({prf:ref}`prop-generators-of-products`). So the
claim follows from {prf:ref}`thm-uniqueness-of-measures`.

(3) By Tonelli's theorem the measure $\mu\otimes\nu$ has the same property, and the claim follows from (2).
:::

% history

Vitali proved in a note of 1905 that a finite measurable function on an interval is continuous on a closed set whose measure is
arbitrarily close to the length of the interval (§3, p. 601 of {cite}`Vitali1905b`). He remarks that this seems to be the theorem to which
Borel and Lebesgue refer in notes of December 1903, and that Lebesgue, who states it in his book, had not yet given an explicit proof. The
theorem has the name of Lusin, who published a note on it in 1912. It summarises results that he had published in Russian in 1911, and it
proves with Egoroff's theorem that every measurable function on the interval $[0,1]$ is continuous on a perfect set whose measure is
arbitrarily close to $1$ (pp. 1688–1689 of {cite}`Lusin1912`). Saks and Cohn prove the theorem first for functions with finitely many or
countably many values, and then use the uniform convergence of a sequence of such functions (Chapter III, §7 of {cite}`Saks1937`,
Theorem 7.4.4 of {cite}`Cohn2013`). The proof in the text uses a countable base of the range instead.

Carathéodory showed in his book of 1918 that every measurable function on a measurable subset of $\mathbb{R}^n$ is equal almost everywhere
to the upper limit of a sequence of upper semicontinuous functions that are not greater than the given function (§369, Theorem 5,
p. 406 of {cite}`Caratheodory1918`). By Saks's account, this completes the theorem of Vitali that every measurable function on an interval is the
sum of a function of Baire class at most two and of a function that is zero outside a null set (pp. 599 and 603 of {cite}`Vitali1905b`), and
Saks added the statement on the integrals in his own book (Chapter III, §7, pp. 75–76 of {cite}`Saks1937`). The version with strict
inequalities for $\sigma$-finite measures, which is used in the theory of differentiation, is the one of Mathlib.

The text follows Cohn (Sections 7.2, 7.4, 7.5, and 8.1 of {cite}`Cohn2013`) for regular measures, Billingsley (Section 1 of
{cite}`Billingsley1999`) for tight measures and for the measures that are determined by continuous functions. The proof of the
Vitali–Carathéodory theorem writes a nonnegative function as a sum of multiples of indicator functions, as the formalisation in Mathlib
does. Fremlin approximates such a function by its level sets, and he assumes only outer regularity (412W of {cite}`Fremlin2003Vol4`).
Regularity is also proved by Billingsley for Euclidean spaces (Theorem 12.3 of {cite}`Billingsley1995`) and by Kallenberg for metric
spaces (Lemma 1.36 of {cite}`Kallenberg2021`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory`: the files
`Measure/Regular.lean` (by Sébastien Gouëzel, Floris van Doorn, and Yury Kudryashov),
`Measure/RegularityCompacts.lean` (by Rémy Degenne and Peter Pfaffelhuber), `Measure/OpenPos.lean` (by Yury
Kudryashov), `Measure/Support.lean` (by Jon Bannon and Jireh Loreaux), `Measure/EverywherePos.lean` (by Sébastien
Gouëzel), `Measure/HasOuterApproxClosed.lean` (by Kalle Kytölä), and `Integral/Bochner/VitaliCaratheodory.lean` (by
Sébastien Gouëzel). Mathlib separates the properties: a measure can be regular, weakly regular, inner regular, or inner regular on the
sets of finite measure.
