(sec-equicontinuity)=
# Equicontinuous sets of maps

A set of maps into a uniform space is equicontinuous if its maps are continuous and the neighbourhoods in the
definition of continuity can be chosen for all maps at the same time ({prf:ref}`def-equicontinuous`). This means
that the points of the space, seen as evaluation maps on the set, depend continuously on the point for uniform
convergence ({prf:ref}`thm-equicontinuity-evaluation`). Pointwise limits of equicontinuous families are continuous
({prf:ref}`thm-equicontinuous-closure`), and on an equicontinuous set pointwise convergence, even on a dense
subset, agrees with compact convergence ({prf:ref}`thm-equicontinuous-convergence`). These facts are the main step
of the Arzelà–Ascoli theorem ({prf:ref}`thm-arzela-ascoli`).

We use the notation $\mathcal{F}(X,Y)$, $\mathcal{F}_u(X,Y)$, $\mathcal{F}_p(X,Y)$, $\mathcal{F}_{\mathfrak{S}}(X,Y)$, and
$W(A,V)$ of {prf:ref}`def-s-convergence`. Uniform spaces need not be Hausdorff spaces.

:::{prf:definition} Equicontinuous set of maps
:label: def-equicontinuous

Let $Y$ be a uniform space, $X$ a set, and $H$ a set of maps $X\to Y$.

1. Let $X$ be a topological space and $x\in X$. The set $H$ is *equicontinuous at $x$* if for every entourage
   $V$ of $Y$ there is a neighbourhood $U$ of $x$ with $(u(x),u(y))\in V$ for all $y\in U$ and $u\in H$. It is
   *equicontinuous* if it is equicontinuous at every point of $X$. For $A\subseteq X$, the set $H$ is
   *equicontinuous on $A$* if the set $H|_A=\{u|_A:u\in H\}$ of maps from the subspace $A$ to $Y$ is
   equicontinuous.
1. Let $X$ be a uniform space. The set $H$ is *uniformly equicontinuous* if for every entourage $V$ of $Y$
   there is an entourage $U$ of $X$ with $(u(x),u(y))\in V$ for all $(x,y)\in U$ and $u\in H$.

A family of maps $X\to Y$ has one of these properties if the set of its members has it.
:::

:::{prf:proposition} Properties of equicontinuous sets
:label: prop-equicontinuity

Let $X$ be a topological space, $x\in X$, $Y$ a uniform space, and $H$ a set of maps $X\to Y$.

1. If $H$ is equicontinuous at $x$, every map of $H$ is continuous at $x$. If $X$ is a uniform space and $H$ is
   uniformly equicontinuous, then $H$ is equicontinuous and every map of $H$ is uniformly continuous. A finite set of
   maps is equicontinuous at $x$ if and only if its maps are continuous at $x$, and it is uniformly equicontinuous if and
   only if its maps are uniformly continuous.
1. Subsets and finite unions of sets that are equicontinuous at $x$ are equicontinuous at $x$. The same holds for
   uniformly equicontinuous sets.
1. The set $H$ is equicontinuous at $x$ if and only if for every entourage $V$ of $Y$ there is a neighbourhood $U$
   of $x$ with $(u(y),u(z))\in V$ for all $y,z\in U$ and $u\in H$.
1. Let $Y$ carry the initial uniformity for a family $(h_j\colon Y\to Y_j)_{j\in J}$ of maps into uniform spaces.
   Then $H$ is equicontinuous at $x$ if and only if the set $\{h_j\circ u:u\in H\}$ is equicontinuous at $x$ for every
   $j\in J$. The same holds for uniform equicontinuity.
1. Let $h\colon Y\to Y'$ be a uniformly continuous map and $g\colon X'\to X$ a continuous map. If $H$ is
   equicontinuous, so is $\{h\circ u\circ g:u\in H\}$. If $X$ and $X'$ are uniform spaces, $g$ is uniformly continuous,
   and $H$ is uniformly equicontinuous, then $\{h\circ u\circ g:u\in H\}$ is uniformly equicontinuous.

:::

:::{prf:proof}
(1) and (2) follow from the definitions, since finite intersections of neighbourhoods are neighbourhoods, finite
intersections of entourages are entourages, and the sets $U(x)$ for the entourages $U$ of a uniform space $X$ are
neighbourhoods of $x$.

(3) The condition is sufficient, because $x\in U$. Conversely, let $H$ be equicontinuous at $x$, let $V$ be an
entourage and $W$ a symmetric entourage with $W\circ W\subseteq V$. There is a neighbourhood $U$ of $x$ with
$(u(x),u(y))\in W$ for all $y\in U$ and $u\in H$. For $y,z\in U$ the pairs $(u(y),u(x))$ and $(u(x),u(z))$ belong to
$W$, so $(u(y),u(z))\in V$.

(4) The finite intersections of the sets $(h_j\times h_j)^{-1}(V)$, with $j\in J$ and $V$ an entourage of $Y_j$, form
a fundamental system of entourages of $Y$, and $(u(x),u(y))\in(h_j\times h_j)^{-1}(V)$ means that
$(h_j(u(x)),h_j(u(y)))\in V$. So the claims follow as in (1).

(5) follows from the definitions.
:::

:::{prf:theorem} Equicontinuity and evaluation maps
:label: thm-equicontinuity-evaluation

Let $X$ be a topological space, $Y$ a uniform space, and $H$ a set of maps $X\to Y$. For $x\in X$ let
$\mathrm{ev}_x\colon H\to Y$ be the map $u\mapsto u(x)$.

1. The set $H$ is equicontinuous at $x_0\in X$ if and only if the map $X\to\mathcal{F}_u(H,Y)$,
   $x\mapsto\mathrm{ev}_x$, is continuous at $x_0$.
1. Let $X$ be a uniform space. The set $H$ is uniformly equicontinuous if and only if the map
   $X\to\mathcal{F}_u(H,Y)$, $x\mapsto\mathrm{ev}_x$, is uniformly continuous.
1. If $X$ is a compact uniform space, every equicontinuous set of maps $X\to Y$ is uniformly equicontinuous.

:::

:::{prf:proof}
Let $V$ be an entourage of $Y$. For $x,y\in X$ the pair $(\mathrm{ev}_x,\mathrm{ev}_y)$ belongs to the entourage
$W(H,V)$ of $\mathcal{F}_u(H,Y)$ if and only if $(u(x),u(y))\in V$ for all $u\in H$. As these entourages form a
fundamental system ({prf:ref}`prop-s-convergence`), (1) and (2) follow. If $X$ is compact, continuous maps from
$X$ to uniform spaces are uniformly continuous ({prf:ref}`thm-heine-cantor`), so (3) follows from (1) and (2).
:::

:::{prf:proposition} Equicontinuous sets of homomorphisms
:label: prop-equicontinuous-homomorphisms

Let $G$ and $G'$ be topological groups with their left uniformities, and let $H$ be a set of homomorphisms $G\to G'$.
If $H$ is equicontinuous at the identity element $e$ of $G$, then $H$ is uniformly equicontinuous. The same holds for
the right uniformities.
:::

:::{prf:proof}
Let $V'$ be a neighbourhood of the identity element of $G'$. There is a neighbourhood $V$ of $e$ with $u(z)\in V'$ for
all $z\in V$ and $u\in H$. If $x,y\in G$ and $x^{-1}y\in V$, then $u(x)^{-1}u(y)=u(x^{-1}y)\in V'$ for all $u\in H$. For
the right uniformities we use $yx^{-1}$ instead.
:::

:::{prf:theorem} Closures and pointwise limits
:label: thm-equicontinuous-closure

Let $X$ be a topological space, $x\in X$, $Y$ a uniform space, and $H$ a set of maps $X\to Y$.

1. If $H$ is equicontinuous at $x$, the closure of $H$ in $\mathcal{F}_p(X,Y)$ is equicontinuous at $x$. If $X$ is
   a uniform space and $H$ is uniformly equicontinuous, the closure of $H$ in $\mathcal{F}_p(X,Y)$ is uniformly
   equicontinuous.
1. Let $(f_i)_{i\in I}$ be a family of maps $X\to Y$ that converges pointwise to $f\colon X\to Y$ along a proper
   filter on $I$. If the family is equicontinuous at $x$, then $f$ is continuous at $x$. So if the family is
   equicontinuous, $f$ is continuous. If $X$ is a uniform space and the family is uniformly equicontinuous, $f$ is
   uniformly continuous.

:::

:::{prf:proof}
(1) Let $V$ be a closed entourage of $Y$, and let $U$ be a neighbourhood of $x$ with $(u(x),u(y))\in V$ for all
$y\in U$ and $u\in H$. For $y\in X$ the map $\mathcal{F}_p(X,Y)\to Y\times Y$, $u\mapsto(u(x),u(y))$, is continuous
({prf:ref}`prop-s-convergence`). So the set of the maps $u\in\mathcal{F}(X,Y)$ with $(u(x),u(y))\in V$ for all
$y\in U$ is closed in $\mathcal{F}_p(X,Y)$. It contains $H$, so it contains the closure of $H$. The closed entourages
form a fundamental system of entourages ({prf:ref}`prop-uniform-topology`), so the closure is equicontinuous at
$x$. The proof for uniform equicontinuity is the same, with the conditions $(u(y),u(z))\in V$ for all $(y,z)$ in an
entourage of $X$.

(2) The map $f$ belongs to the closure of the set of the $f_i$ in $\mathcal{F}_p(X,Y)$
({prf:ref}`prop-closure-filters`). So the claims follow from (1) and {prf:ref}`prop-equicontinuity`(1).
:::

:::{prf:theorem} Convergence on equicontinuous sets
:label: thm-equicontinuous-convergence

Let $X$ be a topological space, $Y$ a uniform space, and $H$ a set of maps $X\to Y$.

1. Let $\mathfrak{S}$ be a covering of $X$ by compact sets, and let $H$ be equicontinuous on every
   $A\in\mathfrak{S}$. Then the uniformity of $\mathfrak{S}$-convergence and the uniformity of pointwise convergence
   induce the same uniformity on $H$.
1. Let $H$ be equicontinuous and $D\subseteq X$ dense. Then the uniformities of compact convergence, of pointwise
   convergence, and of $\mathfrak{D}$-convergence for the set $\mathfrak{D}$ of the finite subsets of $D$ induce the same
   uniformity on $H$.
1. Let $H$ be equicontinuous, and let it carry the topology of pointwise convergence. Then the map $H\times X\to Y$,
   $(u,x)\mapsto u(x)$, is continuous.
1. Let $H$ be equicontinuous, $(f_i)_{i\in I}$ a family of elements of $H$, $\mathcal{G}$ a filter on $I$, and
   $f\colon X\to Y$ a continuous map. The set of the points $x\in X$ such that $f_i(x)$ tends to $f(x)$ along
   $\mathcal{G}$ is closed. So if the family converges pointwise to $f$ on a dense subset of $X$, it converges to $f$
   uniformly on every compact subset of $X$.
1. Let $Y$ be complete, $H$ equicontinuous, $(f_i)_{i\in I}$ a family of elements of $H$, $\mathcal{G}$ a proper
   filter on $I$, and $D\subseteq X$ a dense set such that $f_i(x)$ has a limit along $\mathcal{G}$ for every $x\in D$.
   Then there is a continuous map $X\to Y$ to which the family converges uniformly on every compact subset of $X$.

:::

:::{prf:proof}
Let $V$ be an entourage of $Y$ and $W$ a symmetric entourage with $W\circ W\circ W\subseteq V$.

(1) The uniformity of $\mathfrak{S}$-convergence is finer than that of pointwise convergence, because $\mathfrak{S}$
covers $X$ ({prf:ref}`prop-s-convergence`(3)). Let $A\in\mathfrak{S}$. By {prf:ref}`prop-equicontinuity`(3)
every $a\in A$ has an open neighbourhood $U_a$ in the subspace $A$ with $(u(y),u(z))\in W$ for all $y,z\in U_a$ and
$u\in H$. There are $a_1,\dots,a_n\in A$ with $A=\bigcup_{k=1}^nU_{a_k}$. Let $u,v\in H$ with $(u(a_k),v(a_k))\in W$
for all $k$. For $y\in A$ there is $k$ with $y\in U_{a_k}$, and the pairs $(u(y),u(a_k))$, $(u(a_k),v(a_k))$, and
$(v(a_k),v(y))$ belong to $W$, so $(u(y),v(y))\in V$. Hence
$(H\times H)\cap W(\{a_1,\dots,a_n\},W)\subseteq W(A,V)$.

(2) The uniformity of $\mathfrak{D}$-convergence is coarser than that of pointwise convergence, and this is coarser
than that of compact convergence. Let $A\subseteq X$ be compact. We argue as in (1), but with open neighbourhoods $U_a$
of $a$ in $X$, and we choose points $d_k\in D\cap U_{a_k}$, which exist because $D$ is dense. Let $u,v\in H$ with
$(u(d_k),v(d_k))\in W$ for all $k$. For $y\in A\cap U_{a_k}$ the pairs $(u(y),u(d_k))$, $(u(d_k),v(d_k))$, and
$(v(d_k),v(y))$ belong to $W$, so $(u(y),v(y))\in V$. Hence
$(H\times H)\cap W(\{d_1,\dots,d_n\},W)\subseteq W(A,V)$.

(3) Let $(u,x)\in H\times X$, and let $U$ be a neighbourhood of $x$ with $(v(x),v(y))\in W$ for all $y\in U$ and
$v\in H$. The set of the $v\in H$ with $(u(x),v(x))\in W$ is a neighbourhood of $u$ in $H$. For such $v$ and $y\in U$ we
have $(u(x),v(y))\in W\circ W\subseteq V$, because $W\subseteq W\circ W$ and so $W\circ W\subseteq W\circ W\circ W$.

(4) Let $S$ be this set and $x\in\overline{S}$. There is a neighbourhood $U$ of $x$ with $(f(x),f(y))\in W$ and
$(u(x),u(y))\in W$ for all $y\in U$ and $u\in H$. Choose $y\in U\cap S$. There is $M\in\mathcal{G}$ with
$(f(y),f_i(y))\in W$ for all $i\in M$. For $i\in M$ the pairs $(f(x),f(y))$, $(f(y),f_i(y))$, and $(f_i(y),f_i(x))$
belong to $W$, so $(f(x),f_i(x))\in V$. Hence $x\in S$. If $S$ is dense, it follows that $S=X$, that is, the family
converges pointwise to $f$. The set $H\cup\{f\}$ is equicontinuous, so by (2) the family converges to $f$ in the
topology of compact convergence, that is, uniformly on every compact subset of $X$
({prf:ref}`prop-s-convergence`(2)).

(5) By {prf:ref}`prop-cauchy-filters`, the image of $\mathcal{G}$ under $i\mapsto f_i$ is a Cauchy filter on $H$
for the uniformity of $\mathfrak{D}$-convergence. By (2) it is one for the uniformity of compact convergence, so the
family is uniformly Cauchy on every compact subset of $X$. In particular $f_i(x)$ has a limit $f(x)$ along
$\mathcal{G}$ for every $x\in X$, since $Y$ is complete. The map $f$ is continuous by
{prf:ref}`thm-equicontinuous-closure`(2), and the family converges uniformly to $f$ on every compact subset of $X$ by
{prf:ref}`prop-uniform-convergence`(4).
:::

:::{prf:example}
:label: ex-equicontinuous

1. Let $X$ and $Y$ be pseudometric spaces and $b\colon[0,\infty)\to[0,\infty)$ a function with $b(0)=0$ that is
   continuous at $0$. Every set of maps $u\colon X\to Y$ with $d(u(x),u(y))\le b(d(x,y))$ for all $x,y\in X$ is
   uniformly equicontinuous. For example, for a given $K$ the $K$-Lipschitz maps $X\to Y$ form a uniformly equicontinuous
   set, and so do the isometric maps $X\to Y$. By the mean value theorem, the differentiable functions on an interval
   whose derivative has absolute value at most $K$ form a uniformly equicontinuous set.
1. The functions $u_n(x)=x^n$ with $n\ge1$ are uniformly continuous on $[0,1]$, but they do not form an
   equicontinuous set at $1$: every neighbourhood of $1$ contains a point $x<1$, and $1-x^n$ tends to $1$. On $[0,1)$
   they form an equicontinuous set, because on $[0,r]$ with $r<1$ the function $u_n$ is Lipschitz with the constant
   $nr^{n-1}$, and these constants are bounded.
1. Let $E$ and $G$ be normed spaces. A set $H$ of continuous linear maps $E\to G$ is equicontinuous if and only if
   $\sup_{T\in H}\|T\|<\infty$. If the supremum is $K$, the maps of $H$ are $K$-Lipschitz. Conversely, if there is
   $\delta>0$ with $\|T(x)\|\le1$ for all $T\in H$ and $\|x\|\le\delta$, then $\|T\|\le\frac1\delta$ for all $T\in H$. So
   by the uniform boundedness principle ({prf:ref}`thm-uniform-boundedness`), a set $H$ of continuous linear maps from
   a Banach space to a normed space is equicontinuous if $\{T(x):T\in H\}$ is bounded for every $x$. For other
   topological vector spaces see {prf:ref}`thm-barrelled-banach-steinhaus`.

:::

% history

Ascoli introduced equicontinuity in a paper of 1883 on limits of curves ({cite}`Ascoli1883`;
Historical Note to Chapter X, p. 347 of {cite}`Bourbaki1989b`), and Arzelà used it for sets of
functions of a real variable (no. 15, p. 11 of {cite}`Frechet1906`). In 1906 Fréchet gave a
definition for real-valued functions on a set in which only limits of sequences are defined, and
proved that the pointwise limit of an equicontinuous sequence is continuous, that the convergence
is uniform if the set is compact, and that convergence at the points of a set implies convergence
at its limit points (nos. 15–17, pp. 11–13 of {cite}`Frechet1906`). These results are contained in
{prf:ref}`thm-equicontinuous-closure` and {prf:ref}`thm-equicontinuous-convergence`.

The section follows Bourbaki (Chapter X, §2 of {cite}`Bourbaki1989b`), who has these results for
uniform spaces, also for uniformly equicontinuous sets and uniform convergence on totally bounded
sets, and Kelley (Chapter 7 of {cite}`Kelley1975`). Rudin uses the word equicontinuous for
uniformly equicontinuous sets of functions on metric spaces (Definition 7.22 of
{cite}`Rudin1976`). Kelley and Morse introduced a related notion that needs no uniformity on $Y$,
the evenly continuous families of maps between topological spaces (Chapter 7, p. 235 of
{cite}`Kelley1975`; notes to Section 3.4 of {cite}`Engelking1989`).

% formalisation-note

The statements are formalised in Mathlib, in the files `UniformSpace/Equicontinuity.lean`, `UniformSpace/Ascoli.lean`,
`MetricSpace/Equicontinuity.lean`, and `Algebra/Equicontinuity.lean` (by Anatole Dedecker) of the folder `Topology`. The
part of {prf:ref}`thm-equicontinuous-convergence` on dense subsets is formalised only in the form (4).
