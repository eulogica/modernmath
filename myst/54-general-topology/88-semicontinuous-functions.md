(sec-semicontinuous-functions)=
# Semicontinuous functions

A function $f$ from a topological space to a linearly ordered set is lower semicontinuous if the sets $\{f>a\}$ are open, and upper semicontinuous if the sets
$\{f<a\}$ are open ({prf:ref}`def-semicontinuous` and {prf:ref}`prop-semicontinuity-criteria`). A real-valued function is continuous if and only if it is
both. The supremum of every family of lower semicontinuous functions is lower semicontinuous ({prf:ref}`thm-semicontinuous-suprema`), so the supremum of a family of
continuous functions is lower semicontinuous, and on completely regular spaces every lower semicontinuous function is a supremum of continuous functions
({prf:ref}`thm-semicontinuous-continuous-suprema`). On a hereditarily Lindelöf space a countable subfamily has the same supremum
({prf:ref}`thm-semicontinuous-countable-subfamily`). A lower semicontinuous function attains a least value on every nonempty compact set
({prf:ref}`thm-semicontinuous-minimum`).

For a map $f\colon X\to E$ to a linearly ordered set and $a\in E$ we write $\{f>a\}=\{x\in X:f(x)>a\}$, and $\{f<a\}$, $\{f\ge a\}$, and $\{f\le a\}$ in the same way.
Results on lower semicontinuous functions give results on upper semicontinuous functions, by passing to the opposite order of $E$, and are stated here only for the
former. Linearly ordered spaces, which carry the order topology, are on [](#sec-order-topology); the sets $\mathbb{R}$, $[-\infty,\infty]$, and $[0,\infty]$ are
examples.

:::{prf:definition} Semicontinuous function
:label: def-semicontinuous

Let $X$ be a topological space, $E$ a linearly ordered set, $f\colon X\to E$ a map, and $x\in X$. The map $f$ is *lower semicontinuous at* $x$ if $\{f>a\}$ is a
neighbourhood of $x$ for every $a\in E$ with $a<f(x)$, and *upper semicontinuous at* $x$ if $\{f<b\}$ is a neighbourhood of $x$ for every $b\in E$ with $b>f(x)$.
It is *lower semicontinuous*, or *upper semicontinuous*, if it is so at every point of $X$, and it is lower, or upper, semicontinuous *on* a set
$A\subseteq X$ if its restriction to the subspace $A$ is.
:::

:::{prf:proposition} Criteria for semicontinuity
:label: prop-semicontinuity-criteria

Let $X$ be a topological space, $E$ a linearly ordered set, $f\colon X\to E$ a map, and $x\in X$.

1. The map $f$ is lower semicontinuous if and only if $\{f>a\}$ is open for every $a\in E$, and if and only if $\{f\le a\}$ is closed for every $a\in E$.
1. Let $E$ carry the order topology. Then $f$ is continuous at $x$ if and only if it is lower semicontinuous at $x$ and upper semicontinuous at $x$. In particular $f$
   is continuous if and only if it is lower semicontinuous and upper semicontinuous.
1. Let $E$ carry the order topology. Then $f$ is lower semicontinuous if and only if its epigraph $\{(y,a)\in X\times E:f(y)\le a\}$ is closed in $X\times E$.
1. If $E$ is a complete linearly ordered set, then $f$ is lower semicontinuous at $x$ if and only if $f(x)\le\liminf_{\mathcal{N}(x)}f$, and if and only if
   $f(x)=\liminf_{\mathcal{N}(x)}f$.

:::

:::{prf:proof}
(1) Let $f$ be lower semicontinuous and $a\in E$. The set $\{f>a\}$ is a neighbourhood of each of its points, so it is open ({prf:ref}`prop-neighbourhoods`).
Conversely, if this set is open, it is a neighbourhood of each of its points. The set $\{f\le a\}$ is its complement.

(2) This is {prf:ref}`prop-order-topology-base`(3) for the filter $\mathcal{N}(x)$.

(3) If the epigraph is closed, so is its inverse image $\{f\le a\}$ under the continuous map $y\mapsto(y,a)$ for every $a\in E$, and $f$ is lower semicontinuous by (1).
Conversely, let $f$ be lower semicontinuous and let $a<f(y)$. If there is $c\in E$ with $a<c<f(y)$, then $\{f>c\}\times(\leftarrow,c)$ is a neighbourhood of $(y,a)$ that
does not meet the epigraph. Otherwise $(\leftarrow,f(y))=(\leftarrow,a]$, and $\{f>a\}\times(\leftarrow,f(y))$ is such a neighbourhood. So the complement of the epigraph is open
({prf:ref}`prop-product-topology`).

(4) Let $l=\liminf_{\mathcal{N}(x)}f$, the supremum of the elements $\inf f(V)$ with $V\in\mathcal{N}(x)$. As $x\in V$ for all these $V$, we have $l\le f(x)$. So the two conditions
are equivalent. Let $f$ be lower semicontinuous at $x$, and suppose that $l<f(x)$. The set $V=\{f>l\}$ is a neighbourhood of $x$. If there is $c\in E$ with $l<c<f(x)$, then
$\{f>c\}$ is a neighbourhood of $x$ too, and $l\ge\inf f(\{f>c\})\ge c$, a contradiction. Otherwise $f(y)\ge f(x)$ for all $y\in V$, so $l\ge\inf f(V)\ge f(x)$, a contradiction.
Conversely, let $l=f(x)$ and $a<f(x)$. There is $V\in\mathcal{N}(x)$ with $\inf f(V)>a$, and $V\subseteq\{f>a\}$.
:::

:::{prf:proposition} Characteristic functions
:label: prop-semicontinuous-indicator

Let $X$ be a topological space, $A\subseteq X$, and let $1_A\colon X\to\mathbb{R}$ be the function with the value $1$ on $A$ and the value $0$ on $X\setminus A$. The set $A$ is open if
and only if $1_A$ is lower semicontinuous, and $A$ is closed if and only if $1_A$ is upper semicontinuous.
:::

:::{prf:proof}
The set $\{1_A>a\}$ is empty for $a\ge1$, equal to $A$ for $0\le a<1$, and equal to $X$ for $a<0$. The set $\{1_A\ge a\}$ is empty for $a>1$, equal to $A$ for $0<a\le1$, and equal
to $X$ for $a\le0$. The claims follow from {prf:ref}`prop-semicontinuity-criteria`(1).
:::

:::{prf:proposition} Composition
:label: prop-semicontinuous-composition

Let $X$ be a topological space, $E$ and $F$ linearly ordered sets, $f\colon X\to E$ a map, and $x\in X$ a point at which $f$ is lower semicontinuous.

1. Let $Z$ be a topological space, $z\in Z$, and $g\colon Z\to X$ a map that is continuous at $z$, with $g(z)=x$. Then $f\circ g$ is lower semicontinuous at $z$.
1. Let $E$ carry the order topology, and let $\varphi\colon E\to F$ be an increasing map that is lower semicontinuous at $f(x)$. Then $\varphi\circ f$ is lower semicontinuous at
   $x$. If $F$ carries the order topology, this holds in particular if $\varphi$ is increasing and continuous at $f(x)$.
1. Let $E$ and $F$ carry the order topology, and let $\varphi\colon E\to F$ be a decreasing map that is continuous at $f(x)$. Then $\varphi\circ f$ is upper semicontinuous at $x$.
   In particular a function $f\colon X\to\mathbb{R}$ is lower semicontinuous if and only if $-f$ is upper semicontinuous.

:::

:::{prf:proof}
(1) If $a<f(x)$, then $\{f\circ g>a\}=g^{-1}(\{f>a\})$ is a neighbourhood of $z$.

(2) Let $c\in F$ with $c<\varphi(f(x))$. The set $\{\varphi>c\}$ is a neighbourhood of $f(x)$ in $E$. If $f(x)$ is the least element of $E$, then $\varphi(t)\ge\varphi(f(x))>c$ for all
$t\in E$, and $\{\varphi\circ f>c\}=X$. Otherwise there is $a<f(x)$ with $(a,f(x)]\subseteq\{\varphi>c\}$ ({prf:ref}`prop-order-topology-base`(2)). As $\varphi$ is
increasing, $\varphi(t)>c$ for all $t>a$. So $\{\varphi\circ f>c\}$ contains the neighbourhood $\{f>a\}$ of $x$. If $\varphi$ is continuous at $f(x)$, it is lower semicontinuous at
this point ({prf:ref}`prop-semicontinuity-criteria`(2)).

(3) For the opposite order of $F$ the map $\varphi$ is increasing, and (2) applies.
:::

:::{prf:proposition} Finite operations
:label: prop-semicontinuous-operations

Let $X$ be a topological space and $x\in X$.

1. Let $E$ be a linearly ordered set and let $f,g\colon X\to E$ be lower semicontinuous at $x$. Then $\max(f,g)$ and $\min(f,g)$ are lower semicontinuous at $x$.
1. Let $E$ be $\mathbb{R}$ or $[0,\infty]$ and let $f,g\colon X\to E$ be lower semicontinuous at $x$. Then $f+g$ is lower semicontinuous at $x$.
1. Let $f,g\colon X\to[0,\infty)$ be lower semicontinuous at $x$. Then $fg$ is lower semicontinuous at $x$.

:::

:::{prf:proof}
(1) This holds because $\{\max(f,g)>a\}=\{f>a\}\cup\{g>a\}$ and $\{\min(f,g)>a\}=\{f>a\}\cap\{g>a\}$ for all $a\in E$. If $a<\max(f(x),g(x))$, one of the first two sets is a
neighbourhood of $x$; if $a<\min(f(x),g(x))$, both are.

(2) Let $a\in E$ with $a<f(x)+g(x)$. If $E=[0,\infty]$ and $f(x)=0$, then $\{f+g>a\}$ contains the neighbourhood $\{g>a\}$ of $x$, and the case $g(x)=0$ is similar. In all other cases
there are $r,s\in E$ with $r<f(x)$, $s<g(x)$, and $r+s\ge a$. Then $\{f+g>a\}$ contains the neighbourhood $\{f>r\}\cap\{g>s\}$ of $x$.

(3) Let $0\le a<f(x)g(x)$. Then $f(x)$ and $g(x)$ are positive, and there are $r\in[0,f(x))$ and $s\in[0,g(x))$ with $rs>a$. The set $\{fg>a\}$ contains the neighbourhood
$\{f>r\}\cap\{g>s\}$ of $x$. For $a<0$ the set $\{fg>a\}$ is equal to $X$.
:::

:::{prf:theorem} Suprema of lower semicontinuous functions
:label: thm-semicontinuous-suprema

Let $X$ be a topological space and $x\in X$.

1. Let $E$ be a linearly ordered set and $(f_i)_{i\in I}$ a family of maps $X\to E$ that are lower semicontinuous at $x$, such that $f(y)=\sup_{i\in I}f_i(y)$ exists in $E$ for
   every $y\in X$. Then $f$ is lower semicontinuous at $x$. In particular, the pointwise supremum of a family of continuous maps from $X$ to a linearly ordered space is lower
   semicontinuous, if it exists.
1. Let $(f_i)_{i\in I}$ be a family of functions $X\to[0,\infty]$ that are lower semicontinuous at $x$. Then $y\mapsto\sum_{i\in I}f_i(y)$ is lower semicontinuous at $x$.

:::

:::{prf:proof}
(1) Let $a<f(x)$. Then $a$ is not an upper bound of the elements $f_i(x)$, so there is $i\in I$ with $f_i(x)>a$. The set $\{f>a\}$ contains the neighbourhood $\{f_i>a\}$ of $x$.
Continuous maps to a linearly ordered space are lower semicontinuous ({prf:ref}`prop-semicontinuity-criteria`(2)).

(2) The sum is the supremum of the functions $\sum_{i\in J}f_i$ with $J\subseteq I$ finite, which are lower semicontinuous at $x$ ({prf:ref}`prop-semicontinuous-operations`(2)).
So the claim follows from (1).
:::

:::{prf:theorem} Minima on compact sets
:label: thm-semicontinuous-minimum

Let $X$ be a topological space, $A\subseteq X$ a compact set, $E$ a linearly ordered set, and $f\colon X\to E$ a map that is lower semicontinuous on $A$.

1. If $A$ is not empty, there is $x\in A$ with $f(x)\le f(y)$ for all $y\in A$.
1. The set $\{y\in A:f(y)\le a\}$ is compact for every $a\in E$. In particular the set of the points of $A$ at which the restriction of $f$ to $A$ has its least value is compact.

:::

:::{prf:proof}
The subspace $A$ is a compact space ({prf:ref}`prop-compact-sets`(4)), so we may assume that $A=X$ and that $f$ is lower semicontinuous.

(1) Suppose that $f$ has no least value. Then every $x\in X$ belongs to the open set $\{f>f(y)\}$ for some $y\in X$. As $X$ is compact and not empty, there are $n\ge1$ and
$y_1,\dots,y_n\in X$ such that $X$ is the union of the sets $\{f>f(y_i)\}$ with $1\le i\le n$. Let $f(y_k)$ be the least of the elements $f(y_i)$. Then $f(y_k)>f(y_i)$ for some $i$, a
contradiction.

(2) The set $\{f\le a\}$ is closed ({prf:ref}`prop-semicontinuity-criteria`(1)), so it is compact ({prf:ref}`prop-compact-sets`(2)). If $a$ is the least value of $f$, it is
the set of the points at which $f$ has the value $a$.
:::

:::{prf:theorem} Countable subfamilies with the same supremum
:label: thm-semicontinuous-countable-subfamily

Let $X$ be a hereditarily Lindelöf space, for example a second countable space, let $E$ be a second countable linearly ordered space, and let $(f_i)_{i\in I}$ be a family of lower
semicontinuous maps $X\to E$ such that $\sup_{i\in I}f_i(x)$ exists in $E$ for every $x\in X$. There is a countable set $J\subseteq I$ with
$$
\sup_{i\in J}f_i(x)=\sup_{i\in I}f_i(x)\qquad\text{for all }x\in X.
$$
:::

:::{prf:proof}
A second countable space is hereditarily Lindelöf, because its subspaces are second countable ({prf:ref}`prop-second-countable`(3) and
{prf:ref}`thm-second-countable-lindelof`).

There is a countable set $D\subseteq E$ such that for all $a<b$ in $E$ there is $d\in D$ with $a\le d<b$: the space $E$ has a countable dense subset, only countably many points of $E$
have an immediate successor ({prf:ref}`thm-order-topology-countability`(2)), and the union $D$ of these two sets has the property, since either $(a,b)$ is a nonempty open set or $a$
has the immediate successor $b$.

Let $f(x)=\sup_{i\in I}f_i(x)$. For $d\in D$ the open sets $\{f_i>d\}$ with $i\in I$ have the union $\{f>d\}$. There is a countable set $J_d\subseteq I$ such that already
the sets $\{f_i>d\}$ with $i\in J_d$ have this union ({prf:ref}`prop-hereditarily-lindelof`(2)). The set $J=\bigcup_{d\in D}J_d$ is countable. Let $x\in X$. Then $f(x)$ is an upper
bound of the elements $f_i(x)$ with $i\in J$. Suppose that $e<f(x)$ is another one. There is $d\in D$ with $e\le d<f(x)$, and there is $i\in J_d$ with $f_i(x)>d\ge e$, a contradiction. So
$f(x)$ is the least upper bound.
:::

:::{prf:theorem} Suprema of continuous functions
:label: thm-semicontinuous-continuous-suprema

Let $X$ be a topological space.

1. The space $X$ is completely regular if and only if every lower semicontinuous function $f\colon X\to[-\infty,\infty]$ is the pointwise supremum of the continuous functions
   $g\colon X\to[-\infty,\infty]$ with $g\le f$.
1. Let $X$ be completely regular and hereditarily Lindelöf, and let $f\colon X\to[-\infty,\infty]$ be lower semicontinuous. There is a sequence $(h_n)$ of continuous functions
   $X\to[-\infty,\infty]$ with $h_n\le h_{n+1}$ for all $n$ that converges to $f$ pointwise.

:::

:::{prf:proof}
(1) Let $X$ be completely regular, $x\in X$, and $a\in\mathbb{R}$ with $a<f(x)$. The set $F=\{f\le a\}$ is closed and does not contain $x$. So there is a continuous function
$h\colon X\to[0,1]$ with $h(x)=0$ and $h(y)=1$ for all $y\in F$. Let $\theta\colon[0,1]\to[-\infty,a]$ be a decreasing homeomorphism and $g=\theta\circ h$. Then $g(x)=a$, $g\le a<f$ on
$X\setminus F$, and $g=-\infty$ on $F$. So $g\le f$. As $a$ is arbitrary, the supremum in question is at least $f(x)$. If $f(x)=-\infty$, there is nothing to show.

Conversely, let every lower semicontinuous function be such a supremum, let $F\subseteq X$ be closed, and let $x\in X\setminus F$. The function $f\colon X\to[-\infty,\infty]$ with the value $1$ on
$X\setminus F$ and $0$ on $F$ is lower semicontinuous, because the sets $\{f>a\}$ are $\emptyset$, $X\setminus F$, or $X$. So there is a continuous function $g\le f$ with $g(x)>\frac12$. The function
$h=1-\min(1,2\max(g,0))$ is a continuous map $X\to[0,1]$ with $h(x)=0$ and $h=1$ on $F$.

(2) The space $[-\infty,\infty]$ is separable and densely ordered, so it is second countable ({prf:ref}`thm-order-topology-countability`(2)). By (1) and
{prf:ref}`thm-semicontinuous-countable-subfamily` there is a sequence $(g_n)$ of continuous functions $X\to[-\infty,\infty]$ with $f=\sup_ng_n$; if the countable set of the theorem is
empty, then $f$ is constant with the value $-\infty$, and all $g_n$ can be equal to $f$. Let $h_n=\max(g_0,\dots,g_n)$. This function is lower
semicontinuous and upper semicontinuous ({prf:ref}`prop-semicontinuous-operations`(1)), so it is continuous ({prf:ref}`prop-semicontinuity-criteria`(2)). The sequence $(h_n(x))$ is
increasing and has the supremum $f(x)$, so it converges to $f(x)$ for every $x\in X$ ({prf:ref}`thm-monotone-convergence`).
:::

:::{prf:example}
:label: ex-semicontinuous-functions

1. For $r\in\mathbb{Q}$ let $f_r\colon\mathbb{R}\to\mathbb{R}$ be the function with the value $0$ at $r$ and the value $1$ elsewhere. It is lower semicontinuous. The infimum of the functions $f_r$ is
   the function with the value $0$ at the rational numbers and $1$ at the irrational ones. It is not lower semicontinuous, because the set of the irrational numbers is not open. So
   {prf:ref}`thm-semicontinuous-suprema`(1) does not hold for infima of infinite families.
1. Let $f\colon\mathbb{R}\to\mathbb{R}$ be the function with the value $\frac1q$ at the rational number $\frac pq$, where $p$ and $q\ge1$ are coprime integers, and the value $0$ at the irrational
   numbers. For $a>0$ the set $\{f\ge a\}$ consists of the fractions $\frac pq$ with $1\le q\le\frac1a$, so it is closed, and $f$ is upper semicontinuous. At the irrational numbers $f$ has its least value,
   so it is lower semicontinuous there. At a rational number it is not, because every neighbourhood contains irrational numbers. So $f$ is continuous exactly at the irrational numbers.
1. Let $f\colon[0,1]\to\mathbb{R}$ be the function with $f(0)=0$ and $f(t)=\frac1t$ for $t>0$. The set $\{f>a\}$ is $[0,1]$ for $a<0$ and $(0,1]\cap(0,\frac1a)$ for $a>0$, and it is
   $(0,1]$ for $a=0$. So $f$ is lower semicontinuous. It is not bounded above. So in {prf:ref}`thm-semicontinuous-minimum`(1) least values cannot be replaced by greatest values.

:::

% history

Baire introduced semicontinuous functions in a paper of 1899, for real functions of $n$ real
variables. He defined upper and lower semicontinuity at a point, and showed that the function
whose value at a point $x$ is the infimum over the neighbourhoods $V$ of $x$ of the supremum of a
given function on $V$ is upper semicontinuous (§§5–7, pp. 6–7 of {cite}`Baire1899`). He also
stated that a sum of upper semicontinuous functions is upper semicontinuous, that such a function
attains its greatest value on a domain, and that the sets on which it is at least a given number
are closed (§8, p. 8 of {cite}`Baire1899`). The historical note of Bourbaki's book says that he
was the first to study these functions (Historical Note to Chapter IV, p. 416 of
{cite}`Bourbaki1989`). Engelking credits Fort, in a paper of 1955, with the theorem that a
semicontinuous real-valued function on a topological space is continuous at all points of the
intersection of some sequence of dense open sets. Baire had proved this for functions on the real
line (Problem 1.7.14(b) of {cite}`Engelking1989`). Fort calls the theorem well known and derives it
from a more general one. The paper deduces from it that the pointwise limit of a sequence of
continuous maps from a topological space to a metric space is also continuous at all points of such
an intersection (§3, Theorems 1 and 2, p. 278 of {cite}`Fort1955`).

The page follows Bourbaki (Chapter IV, §6 of {cite}`Bourbaki1989`), who considers functions with
values in $[-\infty,\infty]$ and extends the results to linearly ordered sets in an exercise.
For such functions {prf:ref}`thm-semicontinuous-countable-subfamily` is in an appendix of the
French edition, which also shows that its conclusion holds only for hereditarily Lindelöf spaces
(Chapter IX, Appendix 1, Proposition 3, pp. TG IX.76–77 of {cite}`Bourbaki1974`).
Engelking attributes {prf:ref}`thm-semicontinuous-continuous-suprema`(1) to Bourbaki. For
metrizable spaces $X$ part (2) is a proposition of Bourbaki (Chapter IX, §2, no. 7, Proposition 11
of {cite}`Bourbaki1989b`). A related theorem of Tong and Katětov characterises the normal spaces
among the $T_1$ spaces: they are those in which there is a continuous function between $f$ and $g$
whenever $f\le g$, $f$ is upper semicontinuous, and $g$ is lower semicontinuous. It was proved for
metric spaces by Hahn and for paracompact spaces by Dieudonné before (Problem 1.7.15(b) of
{cite}`Engelking1989`).

% formalisation-note

The statements are formalised in Mathlib, in the following files of the folder `Topology/Semicontinuity`: `Defs.lean` (by Sébastien Gouëzel, Antoine Chambert-Loir, Anatole Dedecker, and Jireh
Loreaux), `Basic.lean` (Sébastien Gouëzel, Antoine Chambert-Loir, and Anatole Dedecker), and `Lindelof.lean` (Anatole Dedecker). The last file contains
{prf:ref}`thm-semicontinuous-countable-subfamily` for densely ordered sets $E$, and refers for it to an appendix of the French edition of Bourbaki's *General Topology*. Mathlib defines semicontinuity for maps to
preordered sets. {prf:ref}`thm-semicontinuous-continuous-suprema` is not in Mathlib.
