(sec-continuous-maps)=
# Continuous maps

A map between topological spaces is continuous at a point if it maps the points near
the point to points near its image, and continuous if it is continuous at every
point ({prf:ref}`def-continuous-map`). Continuity can be read off the open
sets, the closed sets, the closures or the ultrafilters
({prf:ref}`thm-continuity-criteria`), and it is preserved by composition
({prf:ref}`prop-continuous-composition`). Continuity relative to a subset
({prf:ref}`def-relative-continuity`) is continuity at the points of the subset
for the neighbourhoods traced on it, and continuous maps can be pasted together
along covers by closed sets or by sets whose interiors cover the space
({prf:ref}`prop-pasting`). Finally, a family of maps into topological spaces
defines a coarsest topology on its domain making the maps continuous, and a family
of maps from topological spaces a finest topology on their common codomain
({prf:ref}`prop-initial-topologies` and {prf:ref}`prop-final-topologies`); the
subspace, product, quotient and sum topologies are of this kind
(Chapter I, §2, no. 3–4, Examples of {cite}`Bourbaki1989`). The treatment follows
Chapter I, §2, §3, no. 2, and §7, no. 4–5 of {cite}`Bourbaki1989`.

This entry contains, besides these statements, the criteria for continuity at a
point ({prf:ref}`prop-continuity-at-point`), the comparison of continuity
with the order of topologies ({prf:ref}`prop-continuity-comparison`), the
properties of continuity relative to a subset
({prf:ref}`prop-relative-continuity`), and the inverse image and the
coinduced topology of a single map ({prf:ref}`def-induced-coinduced`).

:::{prf:definition} Continuity at a point, continuous map
:label: def-continuous-map

Let $X$ and $Y$ be topological spaces, $f\colon X\to Y$ a map and $x\in X$. The map $f$
is *continuous at* $x$ if for every neighbourhood $W$ of $f(x)$ there is a
neighbourhood $V$ of $x$ with $f(V)\subseteq W$, that is, if $f^{-1}(W)$ is a
neighbourhood of $x$ for every neighbourhood $W$ of $f(x)$
(Chapter I, §2, no. 1, Definition 1 of {cite}`Bourbaki1989`); in other words, $f(x')$
tends to $f(x)$ as $x'$ tends along $\mathcal{N}(x)$
(Chapter I, §7, no. 4, Proposition 9 of {cite}`Bourbaki1989`). The map $f$ is
*continuous* if it is continuous at every point of $X$
(Chapter I, §2, no. 1, Definition 2 of {cite}`Bourbaki1989`).
:::

:::{prf:proposition} Continuity at a point
:label: prop-continuity-at-point

Let $X$ and $Y$ be topological spaces, $f\colon X\to Y$ a map and $x\in X$.

1. Let $\mathcal{B}$ be a fundamental system of neighbourhoods of $f(x)$. Then $f$
   is continuous at $x$ if and only if $f^{-1}(W)$ is a neighbourhood of $x$ for every
   $W\in\mathcal{B}$ (Chapter I, §2, no. 1 of {cite}`Bourbaki1989`).
1. If $f$ is continuous at $x$ and $x\in\overline{A}$ for a set $A\subseteq X$, then
   $f(x)\in\overline{f(A)}$ (Chapter I, §2, no. 1, Proposition 1 of {cite}`Bourbaki1989`).
1. The following are equivalent: $f$ is continuous at $x$; for every filter
   $\mathcal{F}$ on $X$ that converges to $x$, $f_*(\mathcal{F})$ converges to $f(x)$;
   for every ultrafilter $\mathcal{U}$ on $X$ that converges to $x$,
   $f_*(\mathcal{U})$ converges to $f(x)$
   (Chapter I, §7, no. 4, Corollary 1 to Proposition 9 of {cite}`Bourbaki1989`).
1. Let $I$ be a set, $\mathcal{F}$ a filter on $I$ and $g\colon I\to X$ a map with
   limit $x$ along $\mathcal{F}$. If $f$ is continuous at $x$, then $f\circ g$ has limit
   $f(x)$ along $\mathcal{F}$
   (Chapter I, §7, no. 4, Corollary 2 to Proposition 9 of {cite}`Bourbaki1989`).

:::

:::{prf:proof}
The first part is the first part of {prf:ref}`prop-map-limits` for the filter
$\mathcal{N}(x)$. For the second, let $W$ be a neighbourhood of $f(x)$. Then
$f^{-1}(W)$ is a neighbourhood of $x$, so it meets $A$, and $W$ meets $f(A)$; hence
$f(x)\in\overline{f(A)}$ by {prf:ref}`prop-closure`
(Chapter I, §2, no. 1, proof of Proposition 1 of {cite}`Bourbaki1989`). In the third part,
if $f$ is continuous at $x$ and $\mathcal{F}\supseteq\mathcal{N}(x)$, then
$f^{-1}(W)\in\mathcal{N}(x)\subseteq\mathcal{F}$ for every neighbourhood $W$ of $f(x)$;
the second condition implies the third. Suppose that $f$ is not continuous at $x$:
there is a neighbourhood $W$ of $f(x)$ such that $f^{-1}(W)\notin\mathcal{N}(x)$. By the
ultrafilter lemma ({prf:ref}`lem-ultrafilter-lemma`) there is an ultrafilter
$\mathcal{U}\supseteq\mathcal{N}(x)$ with $f^{-1}(W)\notin\mathcal{U}$; then
$W\notin f_*(\mathcal{U})$, and $f_*(\mathcal{U})$ does not converge to $f(x)$
(Chapter I, §7, no. 4, proof of Corollary 1 of {cite}`Bourbaki1989`). For the fourth,
if $W$ is a neighbourhood of $f(x)$, then $f^{-1}(W)$ is a neighbourhood of $x$, so
$(f\circ g)^{-1}(W)=g^{-1}(f^{-1}(W))\in\mathcal{F}$.
:::

:::{prf:theorem} Criteria for continuity
:label: thm-continuity-criteria

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a map. The following are
equivalent:

1. $f$ is continuous;
1. $f(\overline{A})\subseteq\overline{f(A)}$ for every $A\subseteq X$;
1. $f^{-1}(F)$ is closed in $X$ for every closed set $F\subseteq Y$;
1. $f^{-1}(U)$ is open in $X$ for every open set $U\subseteq Y$
   (Chapter I, §2, no. 1, Theorem 1 of {cite}`Bourbaki1989`);
1. for every $x\in X$ and every ultrafilter $\mathcal{U}$ on $X$ that converges to
   $x$, $f_*(\mathcal{U})$ converges to $f(x)$
   (Chapter I, §7, no. 4, Corollary 1 to Proposition 9 of {cite}`Bourbaki1989`).

:::

:::{prf:proof}
The first condition implies the second by {prf:ref}`prop-continuity-at-point`.
If the second holds and $F\subseteq Y$ is closed, let $E=f^{-1}(F)$; then
$f(\overline{E})\subseteq\overline{f(E)}\subseteq\overline{F}=F$, so
$\overline{E}\subseteq E$ and $E$ is closed ({prf:ref}`prop-closure`). The third
condition implies the fourth because $f^{-1}(Y\setminus U)=X\setminus f^{-1}(U)$. If
the fourth holds, $x\in X$ and $W$ is a neighbourhood of $f(x)$, then $W$ contains an
open set $U$ containing $f(x)$, and $f^{-1}(U)$ is an open set containing $x$ and
contained in $f^{-1}(W)$, so $f$ is continuous at $x$
(Chapter I, §2, no. 1, proof of Theorem 1 of {cite}`Bourbaki1989`). The first and the last
conditions are equivalent by the third part of
{prf:ref}`prop-continuity-at-point`.
:::

:::{prf:proposition} Composition and examples
:label: prop-continuous-composition

Let $X$, $Y$ and $Z$ be topological spaces.

1. Let $f\colon X\to Y$ and $g\colon Y\to Z$ be maps and $x\in X$. If $f$ is
   continuous at $x$ and $g$ is continuous at $f(x)$, then $g\circ f$ is continuous at
   $x$ (Chapter I, §2, no. 1, Proposition 2 of {cite}`Bourbaki1989`). If $f$ and $g$ are
   continuous, then $g\circ f$ is continuous
   (Chapter I, §2, no. 1, Theorem 2 of {cite}`Bourbaki1989`).
1. The identity map of $X$ and every constant map from $X$ to $Y$ are continuous
   (Chapter I, §2, no. 1, Examples of {cite}`Bourbaki1989`).
1. If $f\colon X\to Y$ is continuous and has dense range and $D\subseteq X$ is
   dense, then $f(D)$ is dense in $Y$.

:::

:::{prf:proof}
If $W$ is a neighbourhood of $g(f(x))$, then $g^{-1}(W)$ is a neighbourhood of $f(x)$,
so $(g\circ f)^{-1}(W)=f^{-1}(g^{-1}(W))$ is a neighbourhood of $x$
(Chapter I, §2, no. 1, proof of Proposition 2 of {cite}`Bourbaki1989`); the second
statement of the first part follows. The preimage of a neighbourhood $W$ under the
identity is $W$, and under a constant map with value in $W$ it is $X$. For the third
part, {prf:ref}`thm-continuity-criteria` gives
$f(X)=f(\overline{D})\subseteq\overline{f(D)}$, so
$Y=\overline{f(X)}\subseteq\overline{f(D)}$.
:::

:::{prf:proposition} Continuity and the comparison of topologies
:label: prop-continuity-comparison

Let $X$ and $Y$ be sets.

1. Let $\mathcal{T}_1$ and $\mathcal{T}_2$ be topologies on $X$. Then
   $\mathcal{T}_1$ is finer than $\mathcal{T}_2$ if and only if the identity map from
   $X$ with $\mathcal{T}_1$ to $X$ with $\mathcal{T}_2$ is continuous
   (Chapter I, §2, no. 2, Definition 3 and Proposition 3 of {cite}`Bourbaki1989`).
1. Let $f\colon X\to Y$ be a map that is continuous for a topology $\mathcal{T}$ on
   $X$ and a topology $\mathcal{S}$ on $Y$. If $\mathcal{T}'$ is a topology on $X$ finer than
   $\mathcal{T}$ and $\mathcal{S}'$ a topology on $Y$ coarser than $\mathcal{S}$, then
   $f$ is continuous from $X$ with $\mathcal{T}'$ to $Y$ with $\mathcal{S}'$
   (Chapter I, §2, no. 2, Remark 3 of {cite}`Bourbaki1989`).
1. Every map from $X$ with the discrete topology to a topological space is
   continuous (Chapter I, §2, no. 1, Examples of {cite}`Bourbaki1989`), and so is every map
   from a topological space to $Y$ with the indiscrete topology. A map $f$ from a
   topological space to $Y$ with the discrete topology is continuous if and only if
   $f^{-1}(\{y\})$ is open for every $y\in Y$.

:::

:::{prf:proof}
By {prf:ref}`thm-continuity-criteria`, the identity is continuous if and only if
every $\mathcal{T}_2$-open set is $\mathcal{T}_1$-open. In the second part, an
$\mathcal{S}'$-open set is $\mathcal{S}$-open, its preimage is $\mathcal{T}$-open, and so
it is $\mathcal{T}'$-open. In the third, every subset of a discrete space is open, and
the preimages of $\emptyset$ and $Y$ are the empty set and the whole domain; if $Y$ is
discrete, every subset of $Y$ is a union of singletons, so the preimages of the
singletons decide continuity.
:::

:::{prf:definition} Continuity relative to a set
:label: def-relative-continuity

Let $X$ and $Y$ be topological spaces, $f\colon X\to Y$ a map, $A\subseteq X$ and
$x\in X$. The map $f$ is *continuous at $x$ relative to* $A$ if $f$ has limit
$f(x)$ along the neighbourhood filter $\mathcal{N}_A(x)$ of $x$ within $A$, that is,
if for every neighbourhood $W$ of $f(x)$ there is a neighbourhood $V$ of $x$ with
$f(V\cap A)\subseteq W$. The map $f$ is *continuous on* $A$ if it is continuous
at every point of $A$ relative to $A$. For $x\in A$, this is continuity at $x$ of the
restriction of $f$ to the subspace $A$, whose neighbourhoods of $x$ are the sets
$V\cap A$ with $V\in\mathcal{N}(x)$, as Bourbaki defines continuity relative to $A$
(Chapter I, §3, no. 1–2 of {cite}`Bourbaki1989`), and it says that $f(x)$ is the limit of
$f$ at $x$ relative to $A$ (Chapter I, §7, no. 5 of {cite}`Bourbaki1989`).
:::

:::{prf:proposition} Continuity relative to a set
:label: prop-relative-continuity

Let $X$, $Y$ and $Z$ be topological spaces, $f\colon X\to Y$ a map, $A\subseteq X$ and
$x\in X$.

1. The map $f$ is continuous on $X$ if and only if it is continuous. If $f$ is
   continuous at $x$, it is continuous at $x$ relative to every subset of $X$; if it
   is continuous at $x$ relative to $A$, it is continuous at $x$ relative to every
   $B\subseteq A$; and if it is continuous on $A$, it is continuous on every
   $B\subseteq A$.
1. If $A$ is a neighbourhood of $x$, then $f$ is continuous at $x$ relative to $A$
   if and only if it is continuous at $x$
   (Chapter I, §3, no. 2 of {cite}`Bourbaki1989`). In particular, if $U\subseteq X$ is open,
   $f$ is continuous on $U$ if and only if it is continuous at every point of $U$.
1. The map $f$ is continuous on $A$ if and only if for every open set $W\subseteq Y$
   there is an open set $U\subseteq X$ with $f^{-1}(W)\cap A=U\cap A$, and if and only
   if for every closed set $F\subseteq Y$ there is a closed set $C\subseteq X$ with
   $f^{-1}(F)\cap A=C\cap A$.
1. If $f$ is continuous on $A$, $g\colon Y\to Z$ is continuous on a set
   $B\subseteq Y$ and $f(A)\subseteq B$, then $g\circ f$ is continuous on $A$.

:::

:::{prf:proof}
Since $\mathcal{N}_X(x)=\mathcal{N}(x)$ ({prf:ref}`prop-neighbourhood-axioms`),
continuity on $X$ is continuity. If $B\subseteq A$, every set $V\cap A$ contains
$V\cap B$, so a condition $f(V\cap A)\subseteq W$ implies $f(V\cap B)\subseteq W$; with
$A=X$ this gives the second statement of the first part, and the others follow. In the
second part, if $A\in\mathcal{N}(x)$, then $V\cap A\in\mathcal{N}(x)$ for every
$V\in\mathcal{N}(x)$, so continuity relative to $A$ at $x$ is continuity at $x$
(Chapter I, §3, no. 2 of {cite}`Bourbaki1989`); an open set is a neighbourhood of each of
its points ({prf:ref}`prop-neighbourhoods`). In the third part, suppose that $f$ is continuous on $A$ and let
$W\subseteq Y$ be open. For every $a\in A\cap f^{-1}(W)$ there is an open set $V_a$
containing $a$ with $f(V_a\cap A)\subseteq W$; the union $U$ of the sets $V_a$ is open
and $U\cap A=f^{-1}(W)\cap A$. Conversely, let $a\in A$ and let $W'$ be a
neighbourhood of $f(a)$, containing an open set $W$ that contains $f(a)$; if $U$ is
open with $f^{-1}(W)\cap A=U\cap A$, then $a\in U$ and $f(U\cap A)\subseteq W'$. The
condition for closed sets is equivalent to the one for open sets, since
$f^{-1}(Y\setminus F)\cap A=A\setminus(f^{-1}(F)\cap A)$ and $(X\setminus C)\cap
A=A\setminus(C\cap A)$. For the last part, let $a\in A$ and let $W$ be a neighbourhood
of $g(f(a))$. There is a neighbourhood $V'$ of $f(a)$ with $g(V'\cap B)\subseteq W$
and a neighbourhood $V$ of $a$ with $f(V\cap A)\subseteq V'$; as $f(V\cap A)\subseteq
B$, $g(f(V\cap A))\subseteq W$.
:::

:::{prf:proposition} Pasting continuous maps
:label: prop-pasting

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a map.

1. Let $(A_i)_{i\in I}$ be a family of subsets of $X$ whose interiors cover $X$. If
   $f$ is continuous on every $A_i$, then $f$ is continuous
   (Chapter I, §3, no. 2, Proposition 4 of {cite}`Bourbaki1989`).
1. Let $A$ and $B$ be closed subsets of $X$. If $f$ is continuous on $A$ and on $B$,
   then $f$ is continuous on $A\cup B$; in particular, if $X=A\cup B$, then $f$ is
   continuous (Chapter I, §3, no. 2, Proposition 4 of {cite}`Bourbaki1989`).
1. Let $g,h\colon X\to Y$ be continuous and $A\subseteq X$ such that $g$ and $h$
   agree on $\partial A$. Then the map equal to $g$ on $A$ and to $h$ on $X\setminus A$
   is continuous.

:::

:::{prf:proof}
For the first part, let $x\in X$ and choose $i$ with $x\in\operatorname{int}(A_i)$.
Then $A_i$ is a neighbourhood of $x$ ({prf:ref}`prop-interior`), and $f$ is
continuous at $x$ by {prf:ref}`prop-relative-continuity`. For the second, let
$x\in A\cup B$ and let $W$ be a neighbourhood of $f(x)$. If $x\in A\cap B$, there are
neighbourhoods $V_1$ and $V_2$ of $x$ with $f(V_1\cap A)\subseteq W$ and $f(V_2\cap
B)\subseteq W$, and $V=V_1\cap V_2$ satisfies $f(V\cap(A\cup B))\subseteq W$. If
$x\in A\setminus B$, the open set $X\setminus B$ contains $x$, and
$V=V_1\cap(X\setminus B)$ satisfies $V\cap(A\cup B)=V\cap A$; the case $x\in B\setminus
A$ is symmetric. For the third, let $k$ be the map of the statement. Its values on
$\overline{A}=A\cup\partial A$ are those of $g$, since $g=h$ on $\partial A$, and its
values on $\overline{X\setminus A}=(X\setminus A)\cup\partial A$ are those of $h$
({prf:ref}`prop-frontier`). Continuity on a set depends only on the values on
that set, so $k$ is continuous on $\overline{A}$ and $\overline{X\setminus A}$
({prf:ref}`prop-relative-continuity`), which are closed
({prf:ref}`prop-closure`) and whose union is $X$, and $k$ is continuous by the second part.
:::

:::{prf:definition} Induced and coinduced topologies, initial and final topologies
:label: def-induced-coinduced

Let $f\colon X\to Y$ be a map of sets.

1. If $\mathcal{S}$ is a topology on $Y$, then
   $f^{-1}(\mathcal{S})=\{f^{-1}(V):V\in\mathcal{S}\}$ is a topology on $X$, the
   *inverse image* of $\mathcal{S}$ under $f$, or the topology *induced* by
   $f$ (Chapter I, §2, no. 3, Example 1 of {cite}`Bourbaki1989`).
1. If $\mathcal{T}$ is a topology on $X$, then
   $f_*(\mathcal{T})=\{V\subseteq Y:f^{-1}(V)\in\mathcal{T}\}$ is a topology on $Y$, the
   topology *coinduced* by $f$, which is the final topology of Bourbaki for the map
   $f$ alone (Chapter I, §2, no. 4, Proposition 6 of {cite}`Bourbaki1989`).

Let $X$ be a set. For a family of maps $f_i\colon X\to Y_i$ into topological spaces
$(Y_i,\mathcal{S}_i)$, the *initial topology* on $X$ is the coarsest topology finer
than every $f_i^{-1}(\mathcal{S}_i)$. For a family of maps $f_i\colon Y_i\to X$ from
topological spaces $(Y_i,\mathcal{T}_i)$, the *final topology* on $X$ is the finest
topology coarser than every $(f_i)_*(\mathcal{T}_i)$. Both exist by
{prf:ref}`prop-lattice-of-topologies`.
:::

:::{prf:proposition} Initial topologies
:label: prop-initial-topologies

Let $X$ be a set, $(f_i\colon X\to Y_i)_{i\in I}$ a family of maps into topological
spaces $(Y_i,\mathcal{S}_i)$, and $\mathcal{T}$ the initial topology on $X$.

1. A map $f$ from $X$ with a topology $\mathcal{T}'$ to $Y$ with a topology
   $\mathcal{S}$ is continuous if and only if $\mathcal{T}'$ is finer than
   $f^{-1}(\mathcal{S})$ (Chapter I, §2, no. 3, Example 1 of {cite}`Bourbaki1989`).
   Consequently, $\mathcal{T}$ is the coarsest topology on $X$ for which every $f_i$ is
   continuous (Chapter I, §2, no. 3, Proposition 4 of {cite}`Bourbaki1989`).
1. A map $g$ from a topological space $Z$ to $X$ with $\mathcal{T}$ is continuous if
   and only if $f_i\circ g$ is continuous for every $i\in I$
   (Chapter I, §2, no. 3, Proposition 4 of {cite}`Bourbaki1989`).
1. Let $f\colon X\to Y$ be a map to a topological space and $x\in X$. The closed sets
   of $f^{-1}(\mathcal{S})$ are the sets $f^{-1}(F)$ with $F$ closed in $Y$, and a set is
   a neighbourhood of $x$ for $f^{-1}(\mathcal{S})$ if and only if it contains
   $f^{-1}(W)$ for some neighbourhood $W$ of $f(x)$
   (Chapter I, §2, no. 3, Example 1 of {cite}`Bourbaki1989`).
1. If $f\colon X\to Y$ and $g\colon Y\to Z$ are maps and $\mathcal{R}$ is a topology
   on $Z$, then $f^{-1}(g^{-1}(\mathcal{R}))=(g\circ f)^{-1}(\mathcal{R})$.

:::

:::{prf:proof}
By {prf:ref}`thm-continuity-criteria`, $f$ is continuous if and only if
$f^{-1}(V)\in\mathcal{T}'$ for every $V\in\mathcal{S}$, that is,
$f^{-1}(\mathcal{S})\subseteq\mathcal{T}'$. A topology therefore makes every $f_i$
continuous if and only if it is finer than every $f_i^{-1}(\mathcal{S}_i)$, that is,
finer than $\mathcal{T}$. In the second part, if $g$ is continuous, so is every
$f_i\circ g$ ({prf:ref}`prop-continuous-composition`). Conversely, $\mathcal{T}$
is generated by the sets $f_i^{-1}(V)$ with $V\in\mathcal{S}_i$
({prf:ref}`prop-lattice-of-topologies`), whose preimages
$g^{-1}(f_i^{-1}(V))=(f_i\circ g)^{-1}(V)$ are open; the sets whose preimages under $g$
are open form a topology on $X$, since preimages commute with unions and intersections,
and this topology contains the generators, hence contains $\mathcal{T}$
({prf:ref}`prop-generated-topology`). The third part follows from
$f^{-1}(Y\setminus F)=X\setminus f^{-1}(F)$ and from the description of the open sets:
a neighbourhood of $x$ contains an open set $f^{-1}(V)$ with $V$ open and $f(x)\in V$,
and $f^{-1}(W)$ contains such a set for every neighbourhood $W$ of $f(x)$
(Chapter I, §2, no. 3, Example 1 of {cite}`Bourbaki1989`). The last part holds because
$(g\circ f)^{-1}(U)=f^{-1}(g^{-1}(U))$ for every $U\subseteq Z$.
:::

:::{prf:proposition} Final topologies
:label: prop-final-topologies

Let $X$ be a set, $(f_i\colon Y_i\to X)_{i\in I}$ a family of maps from topological
spaces $(Y_i,\mathcal{T}_i)$, and $\mathcal{T}$ the final topology on $X$.

1. A set $U\subseteq X$ is $\mathcal{T}$-open if and only if $f_i^{-1}(U)$ is open in
   $Y_i$ for every $i\in I$, and it is $\mathcal{T}$-closed if and only if
   $f_i^{-1}(U)$ is closed in $Y_i$ for every $i\in I$
   (Chapter I, §2, no. 4, Proposition 6 and its Corollary of {cite}`Bourbaki1989`).
1. A map $f$ from $X$ with a topology $\mathcal{T}'$ to $Y$ with a topology
   $\mathcal{S}$ is continuous if and only if $f_*(\mathcal{T}')$ is finer than
   $\mathcal{S}$, and if and only if $\mathcal{T}'$ is finer than $f^{-1}(\mathcal{S})$.
   Consequently, $\mathcal{T}$ is the finest topology on $X$ for which every $f_i$ is
   continuous (Chapter I, §2, no. 4, Proposition 6 of {cite}`Bourbaki1989`).
1. A map $g$ from $X$ with $\mathcal{T}$ to a topological space $Z$ is continuous if
   and only if $g\circ f_i$ is continuous for every $i\in I$
   (Chapter I, §2, no. 4, Proposition 6 of {cite}`Bourbaki1989`).
1. If $f\colon X\to Y$ and $g\colon Y\to Z$ are maps and $\mathcal{T}'$ is a topology
   on $X$, then $g_*(f_*(\mathcal{T}'))=(g\circ f)_*(\mathcal{T}')$.

:::

:::{prf:proof}
By the first part of {prf:ref}`prop-lattice-of-topologies`, the
$\mathcal{T}$-open sets are the sets that are open for every $(f_i)_*(\mathcal{T}_i)$,
that is, the sets $U$ with $f_i^{-1}(U)$ open for every $i$; the condition for closed
sets follows by taking complements. By {prf:ref}`thm-continuity-criteria`, $f$ is
continuous if and only if $f^{-1}(V)\in\mathcal{T}'$ for every $V\in\mathcal{S}$, that
is, $\mathcal{S}\subseteq f_*(\mathcal{T}')$, and, by
{prf:ref}`prop-initial-topologies`, if and only if $f^{-1}(\mathcal{S})\subseteq
\mathcal{T}'$. Applied to the maps $f_i$, this shows that a topology on $X$ makes every
$f_i$ continuous if and only if it is contained in, that is, coarser than, every
$(f_i)_*(\mathcal{T}_i)$, hence if and only if it is coarser than $\mathcal{T}$.
In the third part, if $g$ is continuous, so is every $g\circ f_i$
({prf:ref}`prop-continuous-composition`); conversely, if every $g\circ f_i$ is
continuous and $V\subseteq Z$ is open, then $f_i^{-1}(g^{-1}(V))$ is open for every
$i$, so $g^{-1}(V)$ is $\mathcal{T}$-open by the first part
(Chapter I, §2, no. 4, proof of Proposition 6 of {cite}`Bourbaki1989`). The last part holds
because $(g\circ f)^{-1}(U)=f^{-1}(g^{-1}(U))$ for every $U\subseteq Z$.
:::

% formalisation-note

The statements of this entry are formalised in Mathlib. In the folder
`Mathlib/Topology` they are in the files `Defs/Basic.lean`,
`Defs/Filter.lean`, `Defs/Induced.lean`, `Continuous.lean` and
`Ultrafilter.lean` (by Johannes Hölzl, Mario Carneiro and Jeremy Avigad),
`ContinuousOn.lean` and `Piecewise.lean` (by Sébastien Gouëzel) and
`Order.lean` (by Johannes Hölzl and Mario Carneiro), and in the folder
`Mathlib/Order/Filter` in the files `Tendsto.lean` (by Johannes Hölzl and
Jeremy Avigad) and `Bases/Basic.lean` (by Yury Kudryashov, Johannes Hölzl, Mario
Carneiro and Patrick Massot).
Mathlib defines a continuous map by the
condition on open sets of {prf:ref}`thm-continuity-criteria`, continuity at a point
by the limit of {prf:ref}`def-continuous-map`, and continuity on a set as here.
The initial and the final topologies of a family are the infimum and the supremum of
the induced and the coinduced topologies in Mathlib's order, in which a finer topology
is smaller.
