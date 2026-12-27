(sec-uniform-convergence)=
# Uniform convergence

A family of maps into a uniform space converges uniformly if it comes close to its limit at all points at the same
time ({prf:ref}`def-uniform-convergence`). Locally uniform limits of continuous maps are continuous, and uniform
limits of uniformly continuous maps are uniformly continuous ({prf:ref}`thm-uniform-limits`), but pointwise limits
of continuous maps need not be continuous ({prf:ref}`ex-uniform-convergence`). On compact sets, locally uniform
convergence is uniform convergence ({prf:ref}`prop-locally-uniform-convergence`). By Dini's theorem, a monotone
net of continuous real-valued functions that converges pointwise to a continuous function converges locally uniformly
({prf:ref}`thm-dini`).

We consider families $(f_i)_{i\in I}$ of maps and their limits along a filter $\mathcal{F}$ on the index set $I$
({prf:ref}`def-filter-convergence`). For a sequence, $I=\mathbb{N}$ and $\mathcal{F}$ is the cofinite filter,
and for a net, $\mathcal{F}$ is the filter of sections. We use the notation $V\circ W$ and $V(x)$ of
{prf:ref}`def-entourage-base`, and $V^3=V\circ V\circ V$. Uniform spaces need not be Hausdorff spaces.

:::{prf:definition} Uniform convergence
:label: def-uniform-convergence

Let $X$ be a set, $Y$ a uniform space, $(f_i)_{i\in I}$ a family of maps $f_i\colon X\to Y$, $\mathcal{F}$ a filter on
$I$, $f\colon X\to Y$ a map, and $A\subseteq X$.

1. The family *converges pointwise on $A$* to $f$ along $\mathcal{F}$ if, for every $x\in A$, $f_i(x)$ tends
   to $f(x)$ as $i$ tends along $\mathcal{F}$.
1. The family *converges uniformly on $A$* to $f$ along $\mathcal{F}$ if for every entourage $V$ of $Y$ there
   is $F\in\mathcal{F}$ with $(f(x),f_i(x))\in V$ for all $i\in F$ and $x\in A$.
1. The family is *uniformly Cauchy on $A$* along $\mathcal{F}$ if for every entourage $V$ of $Y$ there is
   $F\in\mathcal{F}$ with $(f_i(x),f_j(x))\in V$ for all $i,j\in F$ and $x\in A$.
1. Let $X$ be a topological space. The family *converges locally uniformly on $A$* to $f$ along $\mathcal{F}$
   if for every entourage $V$ of $Y$ and every $x\in A$ there are a neighbourhood $U$ of $x$ and $F\in\mathcal{F}$ with
   $(f(y),f_i(y))\in V$ for all $i\in F$ and $y\in U\cap A$.

If $A=X$, we omit the words “on $X$”.
:::

It is enough to consider the entourages $V$ of a fundamental system of entourages of $Y$. So a sequence $(f_n)$ of
maps into a pseudometric space $Y$ converges uniformly on $A$ to $f$ if and only if for every $\varepsilon>0$ there is
$N$ with $d(f(x),f_n(x))<\varepsilon$ for all $n\ge N$ and $x\in A$.

:::{prf:proposition} Properties of uniform convergence
:label: prop-uniform-convergence

Let $X$, $Y$, $(f_i)_{i\in I}$, $\mathcal{F}$, $f$, and $A$ be as in {prf:ref}`def-uniform-convergence`.
Convergence and Cauchy conditions are understood along $\mathcal{F}$.

1. If the family converges uniformly on $A$ to $f$, it converges pointwise on $A$ to $f$. If $X$ is a topological
   space, uniform convergence on $A$ implies locally uniform convergence on $A$, and this implies pointwise convergence
   on $A$.
1. If the family converges uniformly to $f$ on $A$ and on $B\subseteq X$, it converges uniformly to $f$ on
   $A\cup B$, on every subset of $A$, and on $A$ along every filter that is finer than $\mathcal{F}$.
1. Let the family converge uniformly on $A$ to $f$. If $g\colon Z\to X$ is a map, $(f_i\circ g)_{i\in I}$ converges
   uniformly on $g^{-1}(A)$ to $f\circ g$. If $h\colon Y\to Y'$ is a uniformly continuous map to a uniform space $Y'$,
   $(h\circ f_i)_{i\in I}$ converges uniformly on $A$ to $h\circ f$. The same holds for locally uniform convergence if
   $g$ is a continuous map of topological spaces.
1. The family converges uniformly on $A$ to $f$ if and only if it is uniformly Cauchy on $A$ and converges
   pointwise on $A$ to $f$.
1. If $Y$ is complete, $\mathcal{F}$ is proper, and the family is uniformly Cauchy on $A$, there is a map $X\to Y$
   to which the family converges uniformly on $A$.

:::

:::{prf:proof}
(1) The sets $V(f(x))$ for the entourages $V$ of $Y$ form a fundamental system of neighbourhoods of $f(x)$
({prf:ref}`prop-uniform-topology`). So locally uniform convergence and uniform convergence on $A$ imply
pointwise convergence on $A$. In {prf:ref}`def-uniform-convergence`(4) one can take $U=X$ if the convergence is
uniform.

(2) If $F,F'\in\mathcal{F}$ belong to the entourage $V$ and the sets $A$ and $B$, then $F\cap F'$ belongs to $V$ and
$A\cup B$. The other claims are clear.

(3) The first claim is clear, and for locally uniform convergence we use that $g^{-1}(U)$ is a neighbourhood of
$z\in Z$ if $U$ is a neighbourhood of $g(z)$. If $V'$ is an entourage of $Y'$, then $(h\times h)^{-1}(V')$ is an
entourage of $Y$, and this gives the claims on $h$.

(4) Let the family converge uniformly on $A$ to $f$. Let $V$ be an entourage of $Y$ and $W$ a symmetric entourage with
$W\circ W\subseteq V$ ({prf:ref}`prop-entourage-bases`). There is $F\in\mathcal{F}$ with $(f(x),f_i(x))\in W$
for all $i\in F$ and $x\in A$. For $i,j\in F$ and $x\in A$ the pairs $(f_i(x),f(x))$ and $(f(x),f_j(x))$ belong to
$W$, so $(f_i(x),f_j(x))\in V$. Hence the family is uniformly Cauchy on $A$, and it converges pointwise on $A$ by (1).

Conversely, let the family be uniformly Cauchy on $A$ and converge pointwise on $A$ to $f$. If $\mathcal{F}$ is not
proper, it contains the empty set and there is nothing to prove. Let $\mathcal{F}$ be proper and let $V$ be a closed
entourage of $Y$. There is $F\in\mathcal{F}$ with $(f_j(x),f_i(x))\in V$ for all $i,j\in F$ and $x\in A$. For $i\in F$
and $x\in A$ the set $\{y\in Y:(y,f_i(x))\in V\}$ is closed and contains $f_j(x)$ for every $j\in F$. As $f(x)$ is a
limit of these points along the proper filter $\mathcal{F}$, it belongs to this set, that is, $(f(x),f_i(x))\in V$.
The closed entourages form a fundamental system of entourages ({prf:ref}`prop-uniform-topology`), so the family
converges uniformly on $A$ to $f$.

(5) For every $x\in A$ the image of $\mathcal{F}$ under the map $i\mapsto f_i(x)$ is a Cauchy filter
({prf:ref}`prop-cauchy-filters`), so it converges to a point $f(x)$ of $Y$. The set $I$ is not empty since
$\mathcal{F}$ is proper; choose $i_0\in I$ and put $f(x)=f_{i_0}(x)$ for $x\in X\setminus A$. The claim follows from
(4).
:::

:::{prf:theorem} Uniform limits of continuous maps
:label: thm-uniform-limits

Let $X$ be a set, $Y$ a uniform space, $(f_i)_{i\in I}$ a family of maps $X\to Y$, $\mathcal{F}$ a proper filter on
$I$, and $f\colon X\to Y$ a map.

1. Let $X$ be a topological space and let the family converge locally uniformly to $f$ along $\mathcal{F}$. If
   $x\in X$ and all $f_i$ are continuous at $x$, then $f$ is continuous at $x$. In particular, if all $f_i$ are
   continuous, $f$ is continuous.
1. Let $X$ be a uniform space and let the family converge uniformly to $f$ along $\mathcal{F}$. If all $f_i$ are
   uniformly continuous, $f$ is uniformly continuous.
1. Let the family converge uniformly to $f$ along $\mathcal{F}$, let $\mathcal{G}$ be a filter on $X$, and for
   every $i\in I$ let $y_i\in Y$ be a limit of $f_i$ along $\mathcal{G}$. If $y$ is a limit of $(y_i)_{i\in I}$ along
   $\mathcal{F}$, then $y$ is a limit of $f$ along $\mathcal{G}$. If $Y$ is complete and $\mathcal{G}$ is proper, then
   $(y_i)_{i\in I}$ has a limit along $\mathcal{F}$.

In (1) and (2) it is enough that every set of $\mathcal{F}$ contains an index $i$ for which $f_i$ is continuous at
$x$, or uniformly continuous.
:::

If $Y$ is a Hausdorff space, (3) says that
$$
\lim_{x\to\mathcal{G}}\,\lim_{i\to\mathcal{F}}f_i(x)=\lim_{i\to\mathcal{F}}\,\lim_{x\to\mathcal{G}}f_i(x),
$$
where $x\to\mathcal{G}$ and $i\to\mathcal{F}$ stand for the limits along these filters.

:::{prf:proof}
Let $V$ be a symmetric entourage of $Y$ and $W$ a symmetric entourage with $W^3\subseteq V$
({prf:ref}`prop-entourage-bases`).

(1) There are a neighbourhood $U$ of $x$ and $F\in\mathcal{F}$ with $(f(y),f_i(y))\in W$ for all $i\in F$ and
$y\in U$. Choose $i\in F$ such that $f_i$ is continuous at $x$. There is a neighbourhood $U'\subseteq U$ of $x$ with
$(f_i(x),f_i(y))\in W$ for all $y\in U'$. For $y\in U'$ the pairs $(f(x),f_i(x))$, $(f_i(x),f_i(y))$, and
$(f_i(y),f(y))$ belong to $W$, so $(f(x),f(y))\in V$.

(2) There is $F\in\mathcal{F}$ with $(f(x),f_i(x))\in W$ for all $i\in F$ and $x\in X$. Choose $i\in F$ such that
$f_i$ is uniformly continuous, and an entourage $U$ of $X$ with $(f_i(x),f_i(y))\in W$ for all $(x,y)\in U$. As in
(1), $(f(x),f(y))\in V$ for all $(x,y)\in U$.

(3) There are $F,F'\in\mathcal{F}$ with $(f_i(x),f(x))\in W$ for all $i\in F$ and $x\in X$ and $(y,y_i)\in W$ for all
$i\in F'$. Choose $i\in F\cap F'$. The set $M=\{x\in X:(y_i,f_i(x))\in W\}$ belongs to $\mathcal{G}$. For $x\in M$ the
pairs $(y,y_i)$, $(y_i,f_i(x))$, and $(f_i(x),f(x))$ belong to $W$, so $f(x)\in V(y)$. Hence $y$ is a limit of $f$
along $\mathcal{G}$.

Now let $Y$ be complete, let $\mathcal{G}$ be proper, and let $V$ be a closed entourage of $Y$. By
{prf:ref}`prop-uniform-convergence`(4) there is $F\in\mathcal{F}$ with $(f_i(x),f_j(x))\in V$ for all
$i,j\in F$ and $x\in X$. For $i,j\in F$ the point $(y_i,y_j)$ of $Y\times Y$ is a limit of
$x\mapsto(f_i(x),f_j(x))$ along $\mathcal{G}$, so it belongs to the closed set $V$. The closed entourages form a
fundamental system of entourages ({prf:ref}`prop-uniform-topology`). So the image of $\mathcal{F}$ under
$i\mapsto y_i$ is a Cauchy filter, and it converges.
:::

:::{prf:proposition} Locally uniform convergence and compact sets
:label: prop-locally-uniform-convergence

Let $X$ be a topological space, $Y$ a uniform space, $(f_i)_{i\in I}$ a family of maps $X\to Y$, $\mathcal{F}$ a filter
on $I$, $f\colon X\to Y$ a map, and $A\subseteq X$. All limits are limits along $\mathcal{F}$.

1. Let the family converge locally uniformly to $f$, let $f$ be continuous at $x\in X$, and let $(x_i)_{i\in I}$ be
   a family of points of $X$ that tends to $x$. Then $f_i(x_i)$ tends to $f(x)$.
1. If every point of $A$ has a neighbourhood $U$ such that the family converges uniformly on $U\cap A$ to $f$, then
   it converges locally uniformly on $A$ to $f$.
1. If $A$ is compact, the family converges locally uniformly on $A$ to $f$ if and only if it converges uniformly on
   $A$ to $f$. So a family that converges locally uniformly on $A$ converges uniformly on every compact subset of $A$.
1. If $X$ is locally compact and $A$ is open, the family converges locally uniformly on $A$ to $f$ if and only if
   it converges uniformly to $f$ on every compact subset of $A$, and if and only if every point of $A$ has a
   neighbourhood on which the family converges uniformly to $f$.

:::

:::{prf:proof}
(1) Let $V$ be an entourage of $Y$ and $W$ an entourage with $W\circ W\subseteq V$. There are a neighbourhood $U$ of
$x$ and $F\in\mathcal{F}$ with $(f(y),f_i(y))\in W$ for all $i\in F$ and $y\in U$, and a neighbourhood $U'\subseteq U$
of $x$ with $(f(x),f(y))\in W$ for all $y\in U'$. The set $F'=\{i\in I:x_i\in U'\}$ belongs to $\mathcal{F}$. For
$i\in F\cap F'$ the pairs $(f(x),f(x_i))$ and $(f(x_i),f_i(x_i))$ belong to $W$, so $(f(x),f_i(x_i))\in V$.

(2) is clear from the definition.

(3) Let $A$ be compact, let the family converge locally uniformly on $A$ to $f$, and let $V$ be an entourage of $Y$.
Every point $x\in A$ has an open neighbourhood $U_x$ for which there is $F_x\in\mathcal{F}$ with $(f(y),f_i(y))\in V$
for all $i\in F_x$ and $y\in U_x\cap A$. There are $x_1,\dots,x_n\in A$ with $A\subseteq\bigcup_{k=1}^nU_{x_k}$, and
the set $F=\bigcap_{k=1}^nF_{x_k}$ satisfies the condition of uniform convergence on $A$. The converse is
{prf:ref}`prop-uniform-convergence`(1). The last claim follows, because locally uniform convergence on $A$
implies locally uniform convergence on the subsets of $A$.

(4) If the family converges locally uniformly on $A$, it converges uniformly on every compact subset of $A$ by (3).
Let this be the case. Every point of $A$ has a compact neighbourhood that is contained in $A$, since $X$ is locally
compact and $A$ is open, and the family converges uniformly on it. This implies locally uniform convergence on $A$ by
(2).
:::

:::{prf:theorem} Dini's theorem
:label: thm-dini

Let $X$ be a topological space, $D$ a nonempty preordered set in which every two elements have a common upper bound,
and $(f_d)_{d\in D}$ a net of continuous functions $f_d\colon X\to\mathbb{R}$ with $f_d\le f_e$ for all $d\le e$ in
$D$, or with $f_d\ge f_e$ for all $d\le e$ in $D$. If the net converges pointwise to a continuous function
$f\colon X\to\mathbb{R}$, it converges to $f$ locally uniformly, and so uniformly on every compact subset of $X$.

In particular, let $(u_n)_{n\in\mathbb{N}}$ be a sequence of continuous functions $X\to[0,\infty)$ such that the
series $\sum_nu_n$ converges pointwise to a continuous function. Then its partial sums converge uniformly on every
compact subset of $X$.
:::

:::{prf:proof}
In the second case we consider the functions $-f_d$ and $-f$. So let $f_d\le f_e$ for all $d\le e$. Then $f_d\le f$ for
every $d\in D$. Let $x\in X$ and $\varepsilon>0$. There is $d\in D$ with $f(x)-f_d(x)<\varepsilon$. As $f-f_d$ is
continuous, $x$ has a neighbourhood $U$ with $f(y)-f_d(y)<\varepsilon$ for all $y\in U$. For $e\ge d$ and $y\in U$ we
have $0\le f(y)-f_e(y)\le f(y)-f_d(y)<\varepsilon$. So the net converges locally uniformly to $f$, and uniformly on
every compact subset of $X$ by {prf:ref}`prop-locally-uniform-convergence`(3). The partial sums of a series of
nonnegative functions form an increasing sequence.
:::

:::{prf:example}
:label: ex-uniform-convergence

1. The functions $x\mapsto x^n$ with $n\ge1$ converge pointwise on $[0,1]$ to the function that is $1$ at $1$ and
   $0$ elsewhere. This function is not continuous, so the convergence is not locally uniform on $[0,1]$. On $[0,1)$ they
   converge locally uniformly to $0$, because $x^n\le r^n$ for $0\le x\le r<1$. They do not converge uniformly on
   $[0,1)$, because $\sup_{0\le x<1}x^n=1$ for every $n$.
1. The functions $x\mapsto\frac{x}{n+x}$ with $n\ge1$ form a decreasing sequence on $[0,\infty)$ that converges
   pointwise to $0$. By Dini's theorem it converges uniformly on every compact subset of $[0,\infty)$. It does not
   converge uniformly on $[0,\infty)$, because the value at $n$ is $\frac12$.
1. For $n\ge1$ let $u_n\colon[0,1]\to\mathbb{R}$, $u_n(x)=\max(0,1-|nx-1|)$. We have $u_n(0)=0$, and $u_n(x)=0$ if
   $x\ge\frac2n$. So $(u_n)$ converges pointwise to $0$. Since $u_n(\frac1n)=1$, it does not converge uniformly, although
   $[0,1]$ is compact and the limit is continuous. So Dini's theorem does not hold without monotonicity, and in
   {prf:ref}`prop-locally-uniform-convergence`(1) pointwise convergence is not enough: $\frac1n$ tends to $0$, but
   $u_n(\frac1n)$ does not.

:::

% history

Cauchy believed that he had proved that the sum of a convergent series of continuous functions is
continuous. Abel pointed out the error almost immediately, and proved that a power series is
continuous inside its interval of convergence, by an argument that uses uniform convergence in
this case. The notion was formulated in general by Stokes and by Seidel in 1847–1848,
independently of each other, and by Cauchy himself in 1853. Weierstrass uses it under this name in
a work on power series that is dated 1841 and was published in 1894 (Historical Note to Chapter X,
p. 347 of {cite}`Bourbaki1989b`).

In his book of 1878 Dini defined uniform convergence for series of functions of a real variable,
under the name of convergence *in egual grado* (§91, pp. 102–103 of {cite}`Dini1878`), and proved
that the sum of a uniformly convergent series of continuous functions is continuous (§98, p. 110
of {cite}`Dini1878`). {prf:ref}`thm-dini` goes back to the partial converse that follows it there:
a series of positive continuous functions on an interval $[\alpha,\beta]$ whose sum is continuous
converges uniformly (§99, pp. 110–112 of {cite}`Dini1878`). Bourbaki has the theorem for directed
sets of functions on a compact space (Chapter X, §4, no. 1, Theorem 1 of {cite}`Bourbaki1989b`),
and Engelking for monotone sequences on such a space (Lemma 3.2.18 of {cite}`Engelking1989`).
Fréchet extended uniform convergence to real-valued functions on sets of an abstract kind in 1906,
and proved that the limits of uniformly convergent sequences of continuous functions are
continuous (no. 13, pp. 9–10 of {cite}`Frechet1906`).

The text follows Bourbaki (Chapter X, §1 of {cite}`Bourbaki1989b`) and Kelley (Chapter 7 of
{cite}`Kelley1975`). Both define uniform convergence as convergence in a uniform space of maps,
which is the subject of [](#sec-function-space-uniformities). Rudin treats sequences of functions
on metric spaces (Chapter 7 of {cite}`Rudin1976`), and Willard has nets of maps into uniform
spaces (Section 42 of {cite}`Willard1970`).

% formalisation-note

The statements are formalised in Mathlib, in the files `UniformConvergence.lean`, `LocallyUniformConvergence.lean`, and
`UniformApproximation.lean` (by Sébastien Gouëzel) and `Dini.lean` (by Jireh Loreaux) of the folder
`Topology/UniformSpace`.
