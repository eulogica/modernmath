(sec-topological-spaces)=
# Topological spaces

A topology on a set is a family of subsets, the open sets, that contains the
union of each of its subfamilies and the intersection of each of its finite
subfamilies ({prf:ref}`def-topological-space`). The rest of general
topology is built on the open sets: the neighbourhoods of a point, which form a
filter ({prf:ref}`def-neighbourhood`), and the interior, the closure, and the
frontier of a set ({prf:ref}`def-interior-closure`). The neighbourhood
filters satisfy four simple properties, and any assignment of filters to points
with these properties is the system of neighbourhood filters of exactly one
topology ({prf:ref}`prop-neighbourhood-axioms`
and {prf:ref}`prop-topology-from-neighbourhoods`), so that a topology can be given by
its open sets, by its closed sets ({prf:ref}`prop-open-closed-sets`), or by
its neighbourhoods.

This entry contains the properties of open, closed, and clopen sets
({prf:ref}`prop-open-closed-sets`), the description of open sets and of
the neighbourhoods of a set by the neighbourhoods of points
({prf:ref}`prop-neighbourhoods`), the properties of the neighbourhood
filters ({prf:ref}`prop-neighbourhood-axioms`), the topology defined by a
system of neighbourhoods ({prf:ref}`prop-topology-from-neighbourhoods`),
the properties of interiors, closures, and frontiers
({prf:ref}`prop-interior`, {prf:ref}`prop-closure`, and {prf:ref}`prop-frontier`),
and dense sets ({prf:ref}`def-dense` and {prf:ref}`prop-dense`).
Limits and cluster points of filters, which describe closures once more, are in
[](#sec-filter-convergence); the comparison of topologies on one set is
in [](#sec-comparison-of-topologies), and continuous maps are in
[](#sec-continuous-maps).

Filters are as in {prf:ref}`def-ultrafilter`: a filter on a set $X$ contains
$X$ and is closed under supersets and finite intersections, and it may be improper,
that is, equal to the set $\mathcal{P}(X)$ of all subsets of $X$. For
$A\subseteq X$, $X\setminus A$ is the complement of $A$ in $X$.

:::{prf:definition} Topological space
:label: def-topological-space

A *topology* on a set $X$ is a set $\mathcal{T}$ of subsets of $X$ such that
the union of every family of sets of $\mathcal{T}$ belongs to $\mathcal{T}$, and the
intersection of every finite family of sets of $\mathcal{T}$ belongs to
$\mathcal{T}$. The sets of
$\mathcal{T}$ are the *open* sets of the topology. A *topological space*
is a set with a topology, and its elements are its *points*. The union of the empty
family is $\emptyset$ and the intersection of the empty family is $X$, so both are
open. A subset of $X$ is *closed* if its complement is open, and *clopen* if it is
both open and closed.
:::

:::{prf:proposition} Open and closed sets
:label: prop-open-closed-sets

Let $X$ be a topological space.

1. The sets $\emptyset$ and $X$ are open, the intersection of finitely many open
   sets is open, and the union of any family of open sets is open.
1. The sets $\emptyset$ and $X$ are closed, the union of finitely many closed sets
   is closed, and the intersection of any family of closed sets is closed.
1. A set is open if and only if its complement is closed. The sets $\emptyset$ and
   $X$ are clopen, and the complement of a clopen set and the union and the
   intersection of two clopen sets are clopen.
1. Let $Y$ be a set and $\mathcal{C}$ a set of subsets of $Y$ such that
   $\emptyset\in\mathcal{C}$, $C\cup D\in\mathcal{C}$ for all $C,D\in\mathcal{C}$, and
   the intersection of every subset of $\mathcal{C}$ belongs to $\mathcal{C}$ (for the
   empty subset this intersection is $Y$). Then there is exactly one topology on $Y$
   whose closed sets are the sets of $\mathcal{C}$.

:::

:::{prf:proof}
The first part is the definition, applied to the empty family, to finite families,
and to arbitrary families. The second follows by taking complements, since
$X\setminus\bigcup_iU_i=\bigcap_i(X\setminus U_i)$ and
$X\setminus\bigcap_iU_i=\bigcup_i(X\setminus U_i)$ for every family $(U_i)$ of subsets
of $X$. In the third part, the first
statement holds because $X\setminus(X\setminus A)=A$, and the others follow from the
first two parts. For the last part, the complements of the sets of $\mathcal{C}$
include $Y\setminus\emptyset=Y$, the intersection $(Y\setminus C)\cap(Y\setminus D)
=Y\setminus(C\cup D)$ of the complements of two sets of $\mathcal{C}$, and the union
of the complements of the sets of any subset of $\mathcal{C}$, which is the
complement of their intersection. So they form a topology, whose closed sets are the
sets of $\mathcal{C}$. A topology is determined by its closed sets, since its open
sets are their complements; hence it is unique.
:::

:::{prf:definition} Neighbourhood, neighbourhood filter
:label: def-neighbourhood

Let $X$ be a topological space and $A\subseteq X$. A *neighbourhood* of $A$ is a
subset of $X$ that contains an open set containing $A$, and a neighbourhood of a
point $x\in X$ is a neighbourhood of $\{x\}$. The set of neighbourhoods
of $A$ is denoted $\mathcal{N}(A)$, and the set $\mathcal{N}(x)=\mathcal{N}(\{x\})$ is
the *neighbourhood filter* of $x$. A property of the points of $X$ holds
*near* $x$ if the set of the points that have it is a neighbourhood of $x$. A
*fundamental system of neighbourhoods* of $x$ (or of $A$) is a set
$\mathcal{B}$ of neighbourhoods of $x$ (or of $A$) such that every neighbourhood of
$x$ (or of $A$) contains a set of $\mathcal{B}$.

For $A\subseteq X$ and $x\in X$, the *neighbourhood filter of $x$ within $A$*
is the set $\mathcal{N}_A(x)$ of the subsets of $X$ that contain $V\cap A$ for some
$V\in\mathcal{N}(x)$. The sets $V\cap A$ with $V\in\mathcal{N}(x)$ are the traces on
$A$ of the neighbourhoods of $x$.
:::

:::{prf:proposition} Neighbourhoods and open sets
:label: prop-neighbourhoods

Let $X$ be a topological space, $A\subseteq X$, and $x\in X$.

1. A subset of $X$ is a neighbourhood of $A$ if and only if it is a neighbourhood
   of every point of $A$. In particular, a subset of $X$ is open if and only if it is
   a neighbourhood of each of its points.
1. The open sets that contain $x$ form a fundamental system of neighbourhoods
   of $x$, and the open sets that contain $A$ form a fundamental system of
   neighbourhoods of $A$.

:::

:::{prf:proof}
A neighbourhood of $A$ contains an open set containing $A$, and so it is a
neighbourhood of every point of $A$. Conversely, let $V$ be a neighbourhood of every
point of $A$, and let $U$ be the union of the open sets contained in $V$. Then $U$ is
open and $U\subseteq V$, and every point of $A$ belongs to an open set contained in
$V$, so $A\subseteq U$ and $V$ is a neighbourhood of $A$. With $A=V$ this shows that a
set that is a neighbourhood of each of its points contains an open set containing
itself, and so is open; an open set is a neighbourhood of each of its points. The second part is the definition of a
neighbourhood.
:::

:::{prf:proposition} Properties of neighbourhood filters
:label: prop-neighbourhood-axioms

Let $X$ be a topological space and $x\in X$. Then $\mathcal{N}(x)$ has the following
properties.

- $(V_{\mathrm{I}})$ Every subset of $X$ that contains a set of $\mathcal{N}(x)$
   belongs to $\mathcal{N}(x)$.
- $(V_{\mathrm{II}})$ The intersection of finitely many sets of $\mathcal{N}(x)$
   belongs to $\mathcal{N}(x)$; for no sets this intersection is $X$, so
   $X\in\mathcal{N}(x)$.
- $(V_{\mathrm{III}})$ The point $x$ belongs to every set of $\mathcal{N}(x)$.
- $(V_{\mathrm{IV}})$ For every $V\in\mathcal{N}(x)$ there is $W\in\mathcal{N}(x)$
   such that $V\in\mathcal{N}(y)$ for every $y\in W$; equivalently, the set of the
   points $y$ with $V\in\mathcal{N}(y)$ is a neighbourhood of $x$.

Thus $\mathcal{N}(x)$ is a proper filter on $X$. For every $A\subseteq X$,
$\mathcal{N}_A(x)$ is a filter on $X$ that contains $A$ and every neighbourhood of
$x$, and $\mathcal{N}_X(x)=\mathcal{N}(x)$.
:::

:::{prf:proof}
The first three properties follow from the definition of a neighbourhood, since
the intersection of finitely many open sets containing $x$ is an open set containing
$x$ ({prf:ref}`prop-open-closed-sets`). For the fourth, let $W$ be an open set
with $x\in W\subseteq V$; then $V$ is a neighbourhood of every point of $W$
({prf:ref}`prop-neighbourhoods`). By $(V_{\mathrm{I}})$, the existence of such
a $W$ is equivalent to the set of the points $y$ with $V\in\mathcal{N}(y)$ being a
neighbourhood of $x$. By
$(V_{\mathrm{I}})$ and $(V_{\mathrm{II}})$, $\mathcal{N}(x)$ is a filter, which is
proper by $(V_{\mathrm{III}})$. The set $\mathcal{N}_A(x)$ is closed under supersets,
and it is closed under finite intersections because $(V\cap A)\cap(V'\cap
A)=(V\cap V')\cap A$; it contains $X\cap A=A$ and every $V\in\mathcal{N}(x)$, as
$V\supseteq V\cap A$. For $A=X$ the sets $V\cap A$ are the neighbourhoods of $x$, so
$\mathcal{N}_X(x)=\mathcal{N}(x)$ by $(V_{\mathrm{I}})$.
:::

:::{prf:proposition} Topology defined by neighbourhoods
:label: prop-topology-from-neighbourhoods

Let $X$ be a set, and for each $x\in X$ let $\mathcal{V}(x)$ be a set of subsets of
$X$ with the properties $(V_{\mathrm{I}})$ to $(V_{\mathrm{IV}})$ of
{prf:ref}`prop-neighbourhood-axioms`, with $\mathcal{V}$ in place of
$\mathcal{N}$. Then there is exactly one topology on $X$ in which, for every $x\in X$,
the neighbourhoods of $x$ are the sets of $\mathcal{V}(x)$. Its open sets are the sets
$U\subseteq X$ such that $U\in\mathcal{V}(x)$ for every $x\in U$. In particular, two
topologies on $X$ in which every point has the same neighbourhoods are equal.
:::

:::{prf:proof}
By {prf:ref}`prop-neighbourhoods`, in a topology with these neighbourhoods the
open sets are the sets $U$ with $U\in\mathcal{V}(x)$ for every $x\in U$; this proves
the uniqueness and the description of the open sets. Let $\mathcal{O}$ be the set of
these sets $U$. It is closed under unions by $(V_{\mathrm{I}})$ and under finite
intersections by $(V_{\mathrm{II}})$, so it is a topology. Every neighbourhood of a
point $x$ for $\mathcal{O}$ contains a set $U\in\mathcal{O}$ with $x\in U$, so it
belongs to $\mathcal{V}(x)$ by $(V_{\mathrm{I}})$. Conversely, let $V\in\mathcal{V}(x)$
and let $U$ be the set of the points $y$ with $V\in\mathcal{V}(y)$. Then $x\in U$,
and $U\subseteq V$ by $(V_{\mathrm{III}})$. If $y\in U$, then by $(V_{\mathrm{IV}})$
there is $W\in\mathcal{V}(y)$ such that $V\in\mathcal{V}(z)$ for every $z\in W$, that
is, $W\subseteq U$; so $U\in\mathcal{V}(y)$ by $(V_{\mathrm{I}})$. Hence
$U\in\mathcal{O}$, and $V$ is a neighbourhood of $x$ for $\mathcal{O}$.
:::

:::{prf:definition} Interior, closure, frontier
:label: def-interior-closure

Let $X$ be a topological space and $A\subseteq X$. The *interior*
$\operatorname{int}(A)$ of $A$ is the union of the open sets contained in $A$, and its
points are the *interior points* of $A$. The *closure* $\overline{A}$ of $A$
is the intersection of the closed sets that contain $A$, and its points are the
points *adherent* to $A$. The *frontier* of $A$ is
$\partial A=\overline{A}\setminus\operatorname{int}(A)$, and the *exterior* of $A$
is $\operatorname{int}(X\setminus A)$. Equivalently, an interior point of $A$ is a
point of which $A$ is a neighbourhood, the closure of $A$ is the set of the points
every neighbourhood of which meets $A$, and the frontier of $A$ is the set of the
points that are adherent to both $A$ and $X\setminus A$ (see also {prf:ref}`prop-interior`,
{prf:ref}`prop-closure`, and {prf:ref}`prop-frontier`).
:::

:::{prf:proposition} Interior
:label: prop-interior

Let $X$ be a topological space and $A,B\subseteq X$.

1. The set $\operatorname{int}(A)$ is open and contained in $A$, and it contains
   every open set contained in $A$; thus it is the largest open set contained in $A$.
1. The set $A$ is open if and only if $\operatorname{int}(A)=A$.
1. If $A\subseteq B$, then $\operatorname{int}(A)\subseteq\operatorname{int}(B)$.
   Moreover $\operatorname{int}(\operatorname{int}(A))=\operatorname{int}(A)$,
   $\operatorname{int}(A\cap B)=\operatorname{int}(A)\cap\operatorname{int}(B)$,
   $\operatorname{int}(X)=X$, and $\operatorname{int}(\emptyset)=\emptyset$.
1. A point $x\in X$ belongs to $\operatorname{int}(A)$ if and only if $A$ is a
   neighbourhood of $x$, and $A$ is a neighbourhood of $B$ if and only if
   $B\subseteq\operatorname{int}(A)$.

:::

:::{prf:proof}
The first part holds because a union of open sets is open
({prf:ref}`prop-open-closed-sets`). If $A$ is open, it is the largest open set
contained in $A$, and conversely $\operatorname{int}(A)$ is open; this is the second
part. In the third, $\operatorname{int}(A)$ is an open set contained in $B$, hence in
$\operatorname{int}(B)$; $\operatorname{int}(A)$ is open, so it equals its interior
by the second part; $\operatorname{int}(A)\cap\operatorname{int}(B)$ is an open set
contained in $A\cap B$, and the reverse inclusion follows from monotonicity; and $X$
and $\emptyset$ are open. In the fourth, $x\in\operatorname{int}(A)$ if and only if
$x$ lies in an open set contained in $A$, that is, if and only if $A$ is a
neighbourhood of $x$; and $A$ is a neighbourhood of $B$ if and only if it is a
neighbourhood of every point of $B$ ({prf:ref}`prop-neighbourhoods`), that is,
$B\subseteq\operatorname{int}(A)$.
:::

:::{prf:proposition} Closure
:label: prop-closure

Let $X$ be a topological space and $A,B\subseteq X$.

1. The set $\overline{A}$ is closed and contains $A$, and it is contained in every
   closed set that contains $A$; thus it is the smallest closed set containing $A$.
1. The set $A$ is closed if and only if $\overline{A}=A$.
1. If $A\subseteq B$, then $\overline{A}\subseteq\overline{B}$. Moreover
   $\overline{\overline{A}}=\overline{A}$,
   $\overline{A\cup B}=\overline{A}\cup\overline{B}$, $\overline{\emptyset}=\emptyset$,
   and $\overline{X}=X$.
1. The complement of $\overline{A}$ is $\operatorname{int}(X\setminus A)$, and the
   complement of $\operatorname{int}(A)$ is $\overline{X\setminus A}$.
1. For $x\in X$, the following are equivalent: $x\in\overline{A}$; every
   neighbourhood of $x$ meets $A$; every open set containing $x$ meets $A$.
1. If $A$ is open, then $A\cap\overline{B}\subseteq\overline{A\cap B}$.

:::

:::{prf:proof}
The complement of the intersection of the closed sets containing $A$ is the union of
their complements, which are the open sets contained in $X\setminus A$; this is the
first statement of the fourth part, and the second follows by applying it to
$X\setminus A$. Through these formulae, the first three parts are
{prf:ref}`prop-interior` applied to complements: for instance
$X\setminus\overline{A\cup B}=\operatorname{int}((X\setminus A)\cap(X\setminus B))=
\operatorname{int}(X\setminus A)\cap\operatorname{int}(X\setminus B)$. For the fifth part, $x\notin\overline{A}$
if and only if $x\in\operatorname{int}(X\setminus A)$, that is, if and only if
$X\setminus A$ is a neighbourhood of $x$ ({prf:ref}`prop-interior`), or
equivalently some neighbourhood, or some open set, containing $x$ does not meet $A$.
For the last part, let $x\in A\cap\overline{B}$ and let $V$ be a neighbourhood of $x$.
Since $A$ is open, $V\cap A$ is a neighbourhood of $x$, so it meets $B$; hence $V$
meets $A\cap B$, and $x\in\overline{A\cap B}$ by the fifth part.
:::

:::{prf:proposition} Frontier
:label: prop-frontier

Let $X$ be a topological space and $A\subseteq X$.

1. The frontier of $A$ is $\partial A=\overline{A}\cap\overline{X\setminus A}$; a
   point $x$ belongs to $\partial A$ if and only if every neighbourhood of $x$ meets both
   $A$ and $X\setminus A$.
1. The set $\partial A$ is closed, and $\partial(X\setminus A)=\partial A$.
1. The sets $\operatorname{int}(A)$, $\partial A$, and $\operatorname{int}(X\setminus
   A)$ are pairwise disjoint and their union is $X$, and
   $\overline{A}=\operatorname{int}(A)\cup\partial A$.
1. The set $A$ is closed if and only if $\partial A\subseteq A$.

:::

:::{prf:proof}
By {prf:ref}`prop-closure`, the complement of $\operatorname{int}(A)$ is
$\overline{X\setminus A}$, so
$\partial A=\overline{A}\setminus\operatorname{int}(A)=\overline{A}\cap\overline{X\setminus
A}$, and the description by neighbourhoods follows from the fifth part of
{prf:ref}`prop-closure`. Hence $\partial A$ is an intersection of closed sets,
which is closed ({prf:ref}`prop-open-closed-sets`), and the formula is symmetric in $A$ and $X\setminus A$. The interior of $A$ and its
complement $\overline{X\setminus A}$ partition $X$, and $\overline{X\setminus A}$ is
the disjoint union of $\operatorname{int}(X\setminus A)$ and
$\partial(X\setminus A)=\overline{X\setminus A}\setminus\operatorname{int}(X\setminus
A)$, because $\operatorname{int}(X\setminus A)\subseteq X\setminus
A\subseteq\overline{X\setminus A}$; with $\partial(X\setminus A)=\partial A$ this gives
the partition of $X$. Since $\operatorname{int}(A)\subseteq\overline{A}$, also
$\overline{A}=\operatorname{int}(A)\cup\partial A$. If $A$ is closed, then
$\partial A\subseteq\overline{A}=A$; conversely, if $\partial A\subseteq A$, then
$\overline{A}=\operatorname{int}(A)\cup\partial A\subseteq A$, so $A$ is closed.
:::

:::{prf:definition} Dense set
:label: def-dense

A subset $A$ of a topological space $X$ is *dense* in $X$ if $\overline{A}=X$. A map $f$ from a set into
$X$ has *dense range* if its image is dense in $X$.
:::

:::{prf:proposition} Dense sets
:label: prop-dense

Let $X$ be a topological space and $A\subseteq X$.

1. The set $A$ is dense if and only if every nonempty open subset of $X$ meets $A$, and if and only if
   $\operatorname{int}(X\setminus A)=\emptyset$.
1. The set $X$ is dense, and every set that contains a dense set is dense.
1. If $U$ is a dense open set and $D$ is a dense set, then $U\cap D$ is dense.

:::

:::{prf:proof}
By the fourth part of {prf:ref}`prop-closure`, $\overline{A}=X$ if and only if
$\operatorname{int}(X\setminus A)=\emptyset$, that is, if and only if no nonempty open
set is contained in $X\setminus A$. The second part follows from the monotonicity of
the closure. For the third, the last part of {prf:ref}`prop-closure` gives
$U=U\cap\overline{D}\subseteq\overline{U\cap D}$, so
$X=\overline{U}\subseteq\overline{U\cap D}$.
:::

% history

Limit points, closed sets, dense sets, and frontiers were first studied for sets of points of
Euclidean spaces, by Cantor in papers of the years 1879 to 1884 (notes to Sections 1.1 and 1.3
of {cite}`Engelking1989`). How open and closed sets and limit points came to be basic notions,
first of analysis and then of topology, is the subject of an article by G. H. Moore
{cite:p}`Moore2008`. In 1906 Fréchet passed to abstract sets, and took the limits of sequences
as given {cite:p}`Frechet1906`. Riesz started instead from the accumulation points of sets, in
1907 {cite:p}`Riesz1907` and in an address of 1908 {cite:p}`Riesz1909`.

Topological spaces are due to Hausdorff, who developed their theory in Chapters VII to IX of the
book of 1914 from four axioms on the neighbourhoods of points (Chapter VII, §1, p. 213 of
{cite}`Hausdorff1914`). A neighbourhood is there what is now an open neighbourhood, and the last
of the axioms requires distinct points to have disjoint neighbourhoods
([](#sec-hausdorff-spaces)). Hilbert had described the plane by neighbourhoods in 1902, and Weyl
the Riemann surfaces in 1913 (notes to Section 1.1 of {cite}`Engelking1989`). In 1922 Kuratowski
derived the theory from four properties of the closure {cite:p}`Kuratowski1922Closure`; they are
among those of {prf:ref}`prop-closure`, and separation of points is not one of them. Tietze took
the open sets as the fundamental notion in 1923 {cite:p}`Tietze1923`, and in 1925 Alexandroff
stated the axioms for them in the form of {prf:ref}`def-topological-space`
{cite:p}`Alexandroff1925`, as Reitberger recounts (Section 5 of {cite}`Reitberger1997`).

The text follows Bourbaki (Chapter I, §1 of {cite}`Bourbaki1989`), whose first edition appeared
in 1940 {cite:p}`Bourbaki1940`. There a neighbourhood need not be open, so that the
neighbourhoods of a point form a filter, and the properties $(V_{\mathrm{I}})$ to
$(V_{\mathrm{IV}})$ of {prf:ref}`prop-neighbourhood-axioms` take the place of the axioms of
Hausdorff (Chapter I, Historical Note, p. 166 of {cite}`Bourbaki1989`). Bourbaki defines
interior points, closures, and frontiers by neighbourhoods, as at the end of
{prf:ref}`def-interior-closure`, and limits relative to a subset $A$ by the traces on $A$ of
neighbourhoods (Chapter I, §7, no. 5 of {cite}`Bourbaki1989`).

% formalisation-note

The statements of this entry are formalised in Mathlib. In the folder
`Mathlib/Topology` they are in the files `Defs/Basic.lean`,
`Defs/Filter.lean`, `Basic.lean`, `Closure.lean`,
`Neighborhoods.lean`, and `ClusterPt.lean` (by Johannes Hölzl, Mario
Carneiro, and Jeremy Avigad), `NhdsSet.lean` (by Floris van Doorn and Patrick
Massot), `NhdsWithin.lean` (by Jeremy Avigad and Sébastien Gouëzel),
`Clopen.lean` (by Johannes Hölzl, Mario Carneiro, and Yury Kudryashov), and
`Order.lean` (by Johannes Hölzl and Mario Carneiro), and fundamental systems of
neighbourhoods are expressed with the file `Mathlib/Order/Filter/Bases/Basic.lean`
(by Yury Kudryashov, Johannes Hölzl, Mario Carneiro, and Patrick Massot).
Mathlib states the axioms of a topology for $X$, for the
intersection of two open sets, and for unions, and it defines the neighbourhood
filter of a point as the filter generated by the open sets containing it; the
neighbourhood filter of $x$ within $A$ is the infimum there of $\mathcal{N}(x)$ and the
principal filter of $A$, the coarsest filter finer than $\mathcal{N}(x)$ that contains
$A$ (finer filters are in {prf:ref}`def-filter-convergence`).
