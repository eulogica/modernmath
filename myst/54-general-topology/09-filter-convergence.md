(sec-filter-convergence)=
# Limits and cluster points of filters

A filter on a topological space converges to a point if it contains every
neighbourhood of the point, and a point is a cluster point of a filter if it lies
in the closure of each of its sets ({prf:ref}`def-filter-convergence`
and {prf:ref}`def-cluster-point`). Through the image of a filter under a map, these
notions give the limits and cluster points of maps along filters, which include
the limits of sequences, of nets, and of maps at a point. Ultrafilters reduce
cluster points to limits: a point is a cluster point of a filter if and only if
some ultrafilter finer than the filter converges to it
({prf:ref}`prop-cluster-points`).

This entry contains the criteria for convergence
({prf:ref}`prop-filter-convergence`), the characterisations of cluster
points ({prf:ref}`prop-cluster-points`), the description of closures,
closed sets, and open sets by filters and ultrafilters
({prf:ref}`prop-closure-filters`), and the limits and cluster points of
maps, sequences, and nets ({prf:ref}`prop-map-limits`). Continuity at a
point, which is a limit, is in [](#sec-continuous-maps). Filters,
principal filters, ultrafilters, and the ultrafilter lemma are in
[](#sec-ultraproducts-compactness).

Filters may be improper ({prf:ref}`def-ultrafilter`): the improper filter converges to every
point and has no cluster point. Elsewhere filters are often required to be proper; where a
statement needs this, the hypothesis is stated. A cluster point of the principal filter of a set
$A$ is a point of $\overline{A}$, not necessarily an accumulation point of $A$
({prf:ref}`def-accumulation-point`).

:::{prf:definition} Finer filter, image of a filter, convergence
:label: def-filter-convergence

Let $I$ be a set and $\mathcal{F}$, $\mathcal{G}$ filters on $I$. The filter
$\mathcal{F}$ is *finer* than $\mathcal{G}$, and $\mathcal{G}$ is *coarser*
than $\mathcal{F}$, if $\mathcal{G}\subseteq\mathcal{F}$. For a map $f\colon I\to J$,
the *image* of $\mathcal{F}$ is the filter
$f_*(\mathcal{F})=\{Y\subseteq J:f^{-1}(Y)\in\mathcal{F}\}$ on $J$. If $D$ is a nonempty set with a
preorder $\leq$ in which every two elements have a common upper bound, the sets that
contain $\{e\in D:e\geq d\}$ for some $d\in D$ form a proper filter on $D$, the
*filter of sections* of $D$; for $\mathbb{N}$ it is the cofinite filter.

Let $X$ be a topological space. A filter $\mathcal{F}$ on $X$ *converges* to a
point $x\in X$, and $x$ is a *limit* of $\mathcal{F}$, if $\mathcal{F}$ is finer
than $\mathcal{N}(x)$. A map
$f\colon I\to X$ *has limit* $x$ along a filter $\mathcal{F}$ on $I$, or $f(i)$
*tends to* $x$ as $i$ tends along $\mathcal{F}$, if $f_*(\mathcal{F})$ converges
to $x$, that is, if $f^{-1}(V)\in\mathcal{F}$ for every neighbourhood $V$ of $x$. A
*net* in $X$ is a map $f\colon D\to X$ from a nonempty preordered set $D$ in which
every two elements have a common upper bound; it converges to $x$ if it has limit $x$
along the filter of sections of $D$. For $D=\mathbb{N}$, a sequence
$(x_n)$ converges to $x$ if and only if, for every neighbourhood $V$ of $x$, $x_n\in V$
for all but finitely many $n$.
:::

:::{prf:proposition} Convergence of filters
:label: prop-filter-convergence

Let $X$ be a topological space, $x\in X$, and $\mathcal{F}$ a filter on $X$.

1. If $\mathcal{F}$ converges to $x$, then every filter finer than $\mathcal{F}$
   converges to $x$.
1. Let $\mathcal{B}$ be a fundamental system of neighbourhoods of $x$. Then
   $\mathcal{F}$ converges to $x$ if and only if $\mathcal{B}\subseteq\mathcal{F}$. In particular,
   $\mathcal{F}$ converges to $x$ if and only if it contains every open set
   containing $x$.
1. The filter $\mathcal{F}$ converges to $x$ if and only if every ultrafilter finer
   than $\mathcal{F}$ converges to $x$.
1. The principal ultrafilter at $x$ converges to $x$, and so does the improper
   filter $\mathcal{P}(X)$.

:::

:::{prf:proof}
The first part holds because inclusion is transitive. In the second, if
$\mathcal{B}\subseteq\mathcal{F}$, every neighbourhood of $x$ contains a set of
$\mathcal{B}$ and so belongs to $\mathcal{F}$; the converse is clear, and the open
sets containing $x$ form a fundamental system of neighbourhoods of $x$
({prf:ref}`prop-neighbourhoods`). In the third, one direction is the first
part. Conversely, suppose that every ultrafilter finer than $\mathcal{F}$ converges to
$x$, and let $V\in\mathcal{N}(x)$. Then $V$ belongs to every ultrafilter that contains
$\mathcal{F}$, so $V\in\mathcal{F}$ by the ultrafilter lemma
({prf:ref}`lem-ultrafilter-lemma`); in other words,
$\mathcal{F}$ is the intersection of the ultrafilters finer than it. Finally, every neighbourhood of $x$
contains $x$ ({prf:ref}`prop-neighbourhood-axioms`), so it belongs to the
principal ultrafilter at $x$, and it belongs to $\mathcal{P}(X)$.
:::

:::{prf:definition} Cluster point
:label: def-cluster-point

Let $X$ be a topological space and $\mathcal{F}$ a filter on $X$. A point $x\in X$ is
a *cluster point* of $\mathcal{F}$ if $x$ belongs to the closure of every set of
$\mathcal{F}$. For a map
$f\colon I\to X$ and a filter $\mathcal{F}$ on $I$, a point $x$ is a cluster point of
$f$ along $\mathcal{F}$ if it is a cluster point of $f_*(\mathcal{F})$; a cluster point of a net
$f\colon D\to X$, or of a sequence, is a cluster point of it along the filter of
sections of $D$.
:::

:::{prf:proposition} Cluster points of a filter
:label: prop-cluster-points

Let $X$ be a topological space, $\mathcal{F}$ a filter on $X$, and $x\in X$.

1. The following are equivalent:
   - (a) $x$ is a cluster point of $\mathcal{F}$;
   - (b) every neighbourhood of $x$ meets every set of $\mathcal{F}$;
   - (c) the filter generated by $\mathcal{N}(x)\cup\mathcal{F}$ is proper;
   - (d) some proper filter finer than $\mathcal{F}$ converges to $x$;
   - (e) some ultrafilter finer than $\mathcal{F}$ converges to $x$.
1. If $\mathcal{F}$ is proper and converges to $x$, then $x$ is a cluster point of
   $\mathcal{F}$.
1. An ultrafilter on $X$ converges to $x$ if and only if $x$ is a cluster point of
   it.
1. A cluster point of $\mathcal{F}$ is a cluster point of every filter coarser than
   $\mathcal{F}$.
1. The set of the cluster points of $\mathcal{F}$ is
   $\bigcap_{M\in\mathcal{F}}\overline{M}$, and it is closed.

:::

:::{prf:proof}
Conditions (a) and (b) are equivalent by the fifth part of
{prf:ref}`prop-closure`. By {prf:ref}`prop-filter-generation`, the
filter generated by $\mathcal{N}(x)\cup\mathcal{F}$ is proper if and only if this set
has the finite intersection property; as $\mathcal{N}(x)$ and $\mathcal{F}$ are closed
under finite intersections, this means that $V\cap M\neq\emptyset$ for all
$V\in\mathcal{N}(x)$ and $M\in\mathcal{F}$, which is (b). If (c) holds, the ultrafilter
lemma ({prf:ref}`lem-ultrafilter-lemma`) gives an ultrafilter containing
$\mathcal{N}(x)\cup\mathcal{F}$, which is (e); (e) implies (d); and if a proper
filter $\mathcal{G}$ contains $\mathcal{N}(x)\cup\mathcal{F}$, then $V\cap M\in
\mathcal{G}$ is nonempty for all $V\in\mathcal{N}(x)$ and $M\in\mathcal{F}$, which is
(b). The second part is (d) with
$\mathcal{F}$ itself. For the third, if $x$ is a cluster point of an ultrafilter
$\mathcal{U}$, then by (e) some ultrafilter $\mathcal{U}'\supseteq\mathcal{U}$
converges to $x$, and $\mathcal{U}'=\mathcal{U}$ because ultrafilters are maximal
proper filters ({prf:ref}`prop-ultrafilter-properties`); the converse is the
second part. The fourth part is clear from the definition, and in the fifth the set
of cluster points is an intersection of closed sets, which is closed
({prf:ref}`prop-closure` and {prf:ref}`prop-open-closed-sets`).
:::

:::{prf:proposition} Closure and filters
:label: prop-closure-filters

Let $X$ be a topological space, $A\subseteq X$, and $x\in X$. The following are
equivalent:

- (a) $x\in\overline{A}$;
- (b) $x$ is a cluster point of the principal filter $\{S\subseteq X:A\subseteq S\}$;
- (c) the filter $\mathcal{N}_A(x)$ is proper;
- (d) some proper filter on $X$ that contains $A$ converges to $x$;
- (e) some ultrafilter on $X$ that contains $A$ converges to $x$.

Consequently, $A$ is closed if and only if $x\in A$ whenever an ultrafilter containing
$A$ converges to $x$, and $A$ is open if and only if $A$ belongs to every ultrafilter
that converges to a point of $A$.
:::

:::{prf:proof}
Every set $S\supseteq A$ satisfies $\overline{S}\supseteq\overline{A}$, so (a) and (b)
are equivalent. The filter generated by $\mathcal{N}(x)$ and the principal filter of
$A$ is $\mathcal{N}_A(x)$, and a filter is finer than the principal filter of $A$ if
and only if it contains $A$; so the equivalence of (b) with (c), (d), and (e) is the
first part of {prf:ref}`prop-cluster-points`. By the equivalence of (a) and (e),
$\overline{A}\subseteq A$ if and only if $A$ contains the limits of the ultrafilters
that contain $A$, and $\overline{A}\subseteq A$ means that $A$ is closed
({prf:ref}`prop-closure`). Finally, $A$ is open if and only if $A\in\mathcal{N}(x)$
for every $x\in A$ ({prf:ref}`prop-neighbourhoods`), and by the ultrafilter lemma
({prf:ref}`lem-ultrafilter-lemma`) $A\in\mathcal{N}(x)$ if and only if $A$ belongs to
every ultrafilter that contains $\mathcal{N}(x)$, that is, to every ultrafilter that
converges to $x$.
:::

:::{prf:proposition} Limits and cluster points of maps
:label: prop-map-limits

Let $I$ be a set, $\mathcal{F}$ a filter on $I$, $X$ a topological space,
$f\colon I\to X$ a map, and $y\in X$.

1. Let $\mathcal{B}$ be a fundamental system of neighbourhoods of $y$. Then $f$ has
   limit $y$ along $\mathcal{F}$ if and only if $f^{-1}(V)\in\mathcal{F}$ for every
   $V\in\mathcal{B}$.
1. The point $y$ is a cluster point of $f$ along $\mathcal{F}$ if and only if, for
   every neighbourhood $V$ of $y$ and every $M\in\mathcal{F}$, there is $i\in M$ with
   $f(i)\in V$.
1. The point $y$ is a cluster point of $f$ along $\mathcal{F}$ if and only if $f$
   has limit $y$ along some ultrafilter on $I$ finer than $\mathcal{F}$.
1. If $\mathcal{F}$ is proper and $f$ has limit $y$ along $\mathcal{F}$, then $y$ is
   a cluster point of $f$ along $\mathcal{F}$.
1. Let $D$ be a nonempty preordered set in which every two elements have a common
   upper bound. A point $y$ is a cluster point of a net $g\colon D\to X$ if and only if
   $y\in\overline{g(\{e\in D:e\geq d\})}$ for every $d\in D$. In particular, $y$ is a
   cluster point of a sequence $(x_n)$ in $X$ if and only if, for every neighbourhood
   $V$ of $y$ and every $n_0$, there is $n\geq n_0$ with $x_n\in V$.

:::

:::{prf:proof}
The first part is the second part of {prf:ref}`prop-filter-convergence` for
$f_*(\mathcal{F})$, and the second is the condition (b) of
{prf:ref}`prop-cluster-points` for $f_*(\mathcal{F})$, since $f(M)$ meets $V$ if
and only if $f^{-1}(V)$ meets $M$, and $f_*(\mathcal{F})$ consists of the supersets of
the sets $f(M)$ with $M\in\mathcal{F}$. For the third, if $\mathcal{U}$ is an
ultrafilter on $I$ finer than $\mathcal{F}$ along which $f$ has limit $y$, then
$f_*(\mathcal{U})$ is an ultrafilter ({prf:ref}`prop-ultrafilter-images`)
finer than $f_*(\mathcal{F})$ that converges to $y$, so $y$ is a cluster point of
$f_*(\mathcal{F})$ ({prf:ref}`prop-cluster-points`). Conversely, if $y$ is a
cluster point of $f$ along $\mathcal{F}$, then by the second part the sets
$M\cap f^{-1}(V)$ with $M\in\mathcal{F}$ and $V\in\mathcal{N}(y)$ are nonempty; they are
closed under finite intersections, so they lie in an ultrafilter $\mathcal{U}$ on $I$
({prf:ref}`lem-ultrafilter-lemma`), which is finer than $\mathcal{F}$ and along which
$f$ has limit $y$. In particular $y$ is then the limit of $f$
along a filter finer than $\mathcal{F}$. The fourth part is the
second part of {prf:ref}`prop-cluster-points` for the proper filter
$f_*(\mathcal{F})$. For the fifth, the images $g(\{e\in D:e\geq d\})$ form a base of
the image of the filter of sections: every set of the image contains one of them, and
the closure is monotone ({prf:ref}`prop-closure`), so the condition is the
definition of a cluster point. For a sequence, $y\in\overline{\{x_n:n\geq n_0\}}$ if
and only if every neighbourhood of $y$ contains some $x_n$ with $n\geq n_0$
({prf:ref}`prop-closure`).
:::

% history

Sequences describe closures and continuity in metric spaces, but not in general spaces, and two
notions were introduced to replace them. In 1922 E. H. Moore and H. L. Smith defined limits
along directed sets, for functions with numerical values {cite:p}`MooreSmith1922`. In 1937
Birkhoff used directed sets of points to describe arbitrary topological spaces
{cite:p}`Birkhoff1937`. Birkhoff replaced subsequences by the restrictions to cofinal subsets,
which made the theory limited and complicated; Kelley gave the theory of nets its present form
in 1950 {cite:p}`Kelley1950` (notes to Section 1.6 of {cite}`Engelking1989`).

Filters were introduced by Cartan, with finer filters and the cluster points of a filter, in two
notes of 1937 {cite:p}`Cartan1937`; the second note characterises the compact spaces as those in
which every ultrafilter converges, and describes continuous maps by filters
{cite:p}`Cartan1937Ultrafilters`. Families of sets of this kind had been used before. They occur
in Riesz's address of 1908 {cite:p}`Riesz1909`, as Engelking notes, and in 1921 Vietoris worked
with bases of filters, and with systems of sets indexed by directed sets, in a study of continua
{cite:p}`Vietoris1921`; Reitberger describes this work and its neglect (Section 1 of
{cite}`Reitberger1997`). The convergence of filters became the basis of general topology in the
first edition of Bourbaki's book, in 1940 {cite:p}`Bourbaki1940`. Bartle compared nets and
filters in 1955 {cite:p}`Bartle1955`: a net converges as its filter of sections does
({prf:ref}`def-filter-convergence`).

The text follows §6 and §7 of Chapter I of Bourbaki {cite:p}`Bourbaki1989`, where filters are
always proper. Two of the arguments are taken from there: the proof of the third part of
{prf:ref}`prop-filter-convergence`, which writes a filter as the intersection of the
ultrafilters finer than it, and the proof that a cluster point of a map along a filter is a
limit along a finer filter ({prf:ref}`prop-map-limits`).

% formalisation-note

The statements of this entry are formalised in Mathlib. In the folder
`Mathlib/Topology` they are in the files `Defs/Filter.lean`,
`Neighborhoods.lean`, `ClusterPt.lean`, and `Ultrafilter.lean`
(by Johannes Hölzl, Mario Carneiro, and Jeremy Avigad), and in the folder
`Mathlib/Order/Filter` in the files `Defs.lean` (by Johannes Hölzl and
Jeremy Avigad), `AtTopBot/Defs.lean` (by Johannes Hölzl, Jeremy Avigad, Yury
Kudryashov, and Patrick Massot), `Cofinite.lean` and `Ultrafilter/Defs.lean`
(by Johannes Hölzl, Jeremy Avigad, and Yury Kudryashov), and `Bases/Basic.lean` (by
Yury Kudryashov, Johannes Hölzl, Mario Carneiro, and Patrick Massot).
Mathlib orders filters so that $\mathcal{F}\leq\mathcal{G}$
means that $\mathcal{F}$ is finer than $\mathcal{G}$; a filter converges to $x$ when it
is $\leq\mathcal{N}(x)$, and a map has limit $y$ along $\mathcal{F}$ when
$f_*(\mathcal{F})\leq\mathcal{N}(y)$ (`Filter.Tendsto`). Mathlib defines a cluster
point of $\mathcal{F}$ by the condition (c) of {prf:ref}`prop-cluster-points`,
and the filter of sections of a directed set is `Filter.atTop`.
