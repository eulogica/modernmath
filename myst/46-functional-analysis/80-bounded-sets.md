(sec-bounded-sets)=
# Bounded sets in topological vector spaces

A subset of a topological vector space is bounded if every neighbourhood of the origin
absorbs it; in a normed space these are the sets of bounded norm, and in a space whose
topology is defined by seminorms they are the sets on which every seminorm is bounded.

The conventions are those of [](#sec-locally-convex-spaces): topological
vector spaces need not be Hausdorff, and the scalar field $\mathbb{F}$ is $\mathbb{R}$ or
$\mathbb{C}$.

This page contains bounded sets and bounded linear maps ({prf:ref}`def-von-neumann-bounded`),
with two equivalent forms of the definition ({prf:ref}`lem-bounded-scalars`); their stability
under the usual operations ({prf:ref}`prop-tvs-bounded-sets` and
{prf:ref}`prop-bounded-closure`) and the sequential criterion
({prf:ref}`prop-tvs-bounded-sequences`); bounded sets in spaces defined by seminorms
({prf:ref}`prop-bounded-seminorms`) and Kolmogorov's normability criterion
({prf:ref}`thm-kolmogorov-normability`); the relation between continuity and boundedness of
linear maps ({prf:ref}`prop-bounded-continuity`); and totally bounded sets and quasi-complete
spaces ({prf:ref}`def-quasi-complete` and {prf:ref}`prop-quasi-complete` and
{prf:ref}`prop-tvs-totally-bounded-sets`), in which closures of totally bounded sets and closed
convex hulls of compact sets are compact ({prf:ref}`thm-quasi-complete-compact` and
{prf:ref}`cor-closed-convex-hull-compact`).

:::{prf:definition} Bounded sets and bounded linear maps
:label: def-von-neumann-bounded

A subset $B$ of a topological vector space $E$ over $\mathbb{F}$ is *bounded*, or
*von Neumann bounded*, if every neighbourhood of $0$ absorbs $B$, that is, if for
every neighbourhood $V$ of $0$ there is $r>0$ with $B\subseteq cV$ for every
$c\in\mathbb{F}$ with $|c|\geq r$. A linear map $T\colon E\to G$
between topological vector spaces is *bounded* if $T(B)$ is bounded for every bounded
set $B\subseteq E$.
:::

:::{prf:lemma} Bounded sets and scalars
:label: lem-bounded-scalars

Let $B$ be a subset of a topological vector space $E$ over $\mathbb{F}$. The following are
equivalent:

1. $B$ is bounded;
1. for every neighbourhood $V$ of $0$ there is $s>0$ with $B\subseteq tV$ for every real
   $t>s$;
1. for every neighbourhood $V$ of $0$ there is $c\in\mathbb{F}$ with $B\subseteq cV$.

:::

:::{prf:proof}
(1) implies (2) and (2) implies (3) are clear. Assume (3) and let $V$ be a neighbourhood of
$0$. By {prf:ref}`prop-balanced-neighbourhoods` there is a balanced neighbourhood
$W\subseteq V$ of $0$, and by (3) there is $c_0$ with $B\subseteq c_0W$. Let $r=\max(|c_0|,1)$
and $|c|\geq r$. Then $|c_0/c|\leq1$, so $c_0W=c(c_0/c)W\subseteq cW\subseteq cV$.
:::

:::{prf:proposition} Operations on bounded sets
:label: prop-tvs-bounded-sets

Let $E$ and $G$ be topological vector spaces over $\mathbb{F}$.

1. Subsets of bounded sets, finite unions of bounded sets, and finite sets are bounded.
1. If $A,B\subseteq E$ are bounded, then so are $A+B$ and $-A$.
1. Compact subsets of $E$ are bounded.
1. If $T\colon E\to G$ is linear and continuous and $B\subseteq E$ is bounded, then
   $T(B)$ is bounded; in particular $cB$ is bounded for every $c\in\mathbb{F}$.
:::

:::{prf:proof}
(1) Subsets are clear. If $A\subseteq cV$ for $|c|\geq r$ and $B\subseteq cV$ for $|c|\geq s$,
then $A\cup B\subseteq cV$ for $|c|\geq\max(r,s)$. A point $x$ is absorbed by every
neighbourhood of $0$ by {prf:ref}`prop-balanced-sets`(4), so finite sets are
bounded. (2) Let $V$ be a neighbourhood of $0$ and choose a neighbourhood $W$ of $0$ with
$W+W\subseteq V$. If $A\subseteq cW$ and $B\subseteq cW$ for $|c|\geq r$, then $A+B\subseteq
cW+cW\subseteq cV$. If $W\subseteq V$ is a balanced neighbourhood of $0$ and $A\subseteq cW$,
then $-A\subseteq -cW=cW\subseteq cV$. (3) Let $K$ be compact and $V$ a neighbourhood of
$0$, and choose an open balanced neighbourhood $W\subseteq V$ of $0$
({prf:ref}`prop-balanced-neighbourhoods`). The open sets $nW$, $n\geq1$, cover $E$,
since $W$ is absorbent, and increase with $n$, since $W$ is balanced; so $K\subseteq NW$ for
some $N$, and (3) of {prf:ref}`lem-bounded-scalars` holds. (4) If $V$ is a neighbourhood
of $0$ in $G$, then $T^{-1}(V)$ is a neighbourhood of $0$ in $E$, and $B\subseteq
cT^{-1}(V)$ gives $T(B)\subseteq cV$.
:::

:::{prf:proposition} Closures of bounded sets
:label: prop-bounded-closure

The closure of a bounded subset of a topological vector space over $\mathbb{F}$ is bounded.
:::

:::{prf:proof}
Let $B$ be bounded and $V$ a neighbourhood of $0$. By
{prf:ref}`prop-balanced-neighbourhoods` there is a closed neighbourhood $W\subseteq
V$ of $0$, and $B\subseteq cW$ for some $c\neq0$, by {prf:ref}`lem-bounded-scalars`. Since
$x\mapsto cx$ is a homeomorphism, $cW$ is closed, so the closure of $B$ lies in
$cW\subseteq cV$.
:::

:::{prf:proposition} Sequential criterion
:label: prop-tvs-bounded-sequences

For a subset $B$ of a topological vector space $E$ over $\mathbb{F}$ the following are
equivalent:

1. $B$ is bounded;
1. $c_nx_n\to0$ for every sequence $(x_n)$ in $B$ and every sequence $(c_n)$ in
   $\mathbb{F}$ with $c_n\to0$;
1. $n^{-1}x_n\to0$ for every sequence $(x_n)$ in $B$.
:::

:::{prf:proof}
(1) implies (2): let $V$ be a balanced neighbourhood of $0$
({prf:ref}`prop-balanced-neighbourhoods`), and $t>0$ with $B\subseteq tV$. If
$|c_n|t\leq1$ for $n\geq N$, then $c_nx_n=(c_nt)(t^{-1}x_n)\in V$ for $n\geq N$. (2) implies
(3) is clear. If $B$ is not bounded, by {prf:ref}`lem-bounded-scalars` there is a
neighbourhood $U$ of $0$ with $B\not\subseteq cU$ for every $c$; choose a balanced
neighbourhood $V\subseteq U$ of $0$. Then $B\not\subseteq nV$, so there is $x_n\in B$ with
$n^{-1}x_n\notin V$ for every $n$, and (3) fails.
:::

:::{prf:proposition} Bounded sets and seminorms
:label: prop-bounded-seminorms

Let $E$ be a topological vector space over $\mathbb{F}$ whose topology is defined by a
family $(p_i)_{i\in I}$ of seminorms. A set $B\subseteq E$ is bounded if and only if
$\sup_{x\in B}p_i(x)<\infty$ for every $i\in I$. In particular, a subset of a normed space
is bounded if and only if it is bounded in norm.
:::

:::{prf:proof}
If $B$ is bounded and $i\in I$, then $B\subseteq cB_{p_i}(0,1)$ for some $c\neq0$, by
{prf:ref}`lem-bounded-scalars`(2), so $p_i<|c|$ on $B$. Conversely, let $p_i\leq M_i$ on $B$
for every $i$, and let $V$ be a neighbourhood of $0$. By
{prf:ref}`prop-seminorm-topology`(1), $V$ contains some $B_{p_F}(0,r)$ with $F$
finite. Let $M=\max_{i\in F}M_i$. If $|c|>M/r$, then $p_F(c^{-1}x)\leq M/|c|<r$ for $x\in B$, so
$B\subseteq cB_{p_F}(0,r)\subseteq cV$. The topology of a normed space is defined by its
norm ({prf:ref}`prop-seminorm-topology`(6)).
:::

:::{prf:theorem} Kolmogorov's normability criterion
:label: thm-kolmogorov-normability

A topological vector space $E$ over $\mathbb{F}$ is normable, that is, its topology is
defined by a single seminorm, if and only if $0$ has a convex bounded neighbourhood. In that
case $E$ is Hausdorff if and only if this seminorm is a norm.
:::

:::{prf:proof}
If the topology is defined by a seminorm $p$, then $B_p(0,1)$ is a convex neighbourhood of
$0$, and it is bounded by {prf:ref}`prop-bounded-seminorms`. Conversely, let $V$ be a
convex bounded neighbourhood of $0$. It contains a balanced neighbourhood $W$ of $0$
({prf:ref}`prop-balanced-neighbourhoods`), and the convex hull $U$ of $W$ is a
balanced (as in the proof of {prf:ref}`prop-balanced-hulls`(3)), convex, bounded
neighbourhood of $0$ contained in $V$. Its Minkowski functional $p=g_U$ is a continuous
seminorm, and $B_p(0,1)$ is the interior of $U$
({prf:ref}`prop-minkowski-functionals`
and {prf:ref}`prop-minkowski-functional-continuity`). So the balls $B_p(0,r)=rB_p(0,1)$ are open
neighbourhoods of $0$. Given a neighbourhood $N$ of $0$, the bounded set $U$ satisfies
$U\subseteq tN$ for some real $t>0$, so $B_p(0,1/t)\subseteq t^{-1}U\subseteq N$. Hence the
balls of $p$ form a base at $0$, and by translation the topology of $E$ is defined by $p$.
By {prf:ref}`prop-seminorm-hausdorff`, $E$ is then Hausdorff if and only if $p$ is
a norm.
:::

:::{prf:proposition} Continuity and boundedness of linear maps
:label: prop-bounded-continuity

Let $T\colon E\to G$ be a linear map between topological vector spaces over $\mathbb{F}$.

1. If $T$ is continuous, it is bounded.
1. If $T(V)$ is bounded for some neighbourhood $V$ of $0$ in $E$, then $T$ is
   continuous.
1. If $E$ is first countable, for instance metrizable, and $T$ is bounded, then $T$ is
   continuous.

:::

:::{prf:proof}
(1) is {prf:ref}`prop-tvs-bounded-sets`(4). (2) Let $W$ be a neighbourhood of $0$ in $G$.
By {prf:ref}`lem-bounded-scalars` there is $c\neq0$ with $T(V)\subseteq cW$, so the
neighbourhood $c^{-1}V$ of $0$ satisfies $T(c^{-1}V)\subseteq W$. Thus $T$ is continuous at
$0$, and since $T(x+y)=T(x)+T(y)$ and translations are homeomorphisms, $T$ is continuous.
(3) Suppose that $T$ is not continuous at $0$, so that there is a neighbourhood $W$ of $0$ in
$G$ with $T^{-1}(W)$ not a neighbourhood of $0$. Let $V_1\supseteq V_2\supseteq\cdots$ be a
base of neighbourhoods of $0$ in $E$. The neighbourhood $n^{-1}V_n$ of $0$ is not contained in
$T^{-1}(W)$, so there is $y_n\in n^{-1}V_n$ with $T(y_n)\notin W$. Then $z_n=ny_n\in V_n$, so
$z_n\to0$, and $\{0\}\cup\{z_n:n\geq1\}$ is compact, hence bounded
({prf:ref}`prop-tvs-bounded-sets`(3)). Since $T$ is bounded,
$\{T(z_n)\}$ is bounded, so $n^{-1}T(z_n)=T(y_n)\to0$ by
{prf:ref}`prop-tvs-bounded-sequences`, contradicting $T(y_n)\notin W$ for all $n$. As in
(2), $T$ is then continuous.
:::

:::{prf:definition} Totally bounded sets and quasi-complete spaces
:label: def-quasi-complete

Let $E$ be a topological vector space over $\mathbb{F}$. A set $A\subseteq E$ is
*totally bounded*, or *precompact*, if for every neighbourhood $U$ of $0$ there is a
finite set $F\subseteq A$ with $A\subseteq F+U$. A net
$(x_\lambda)$ in $E$ is *Cauchy* if it is Cauchy in the additive group of $E$, that is,
if for every neighbourhood $U$ of $0$ there is $\lambda_0$ with $x_\lambda-x_\mu\in U$ for all
$\lambda,\mu\geq\lambda_0$. A set $A\subseteq E$ is *complete* if every Cauchy net in $A$
converges to a point of $A$, and $E$ is complete if $E$ is a complete subset of itself. The
space $E$ is *quasi-complete* if every closed bounded subset of $E$ is complete.
:::

:::{prf:proposition} Quasi-complete spaces
:label: prop-quasi-complete

Let $E$ be a topological vector space over $\mathbb{F}$.

1. If $E$ is complete, it is quasi-complete.
1. $E$ is quasi-complete if and only if every Cauchy net $(x_\lambda)$ whose set of terms
   is bounded converges.
1. If $E$ is locally convex, every Cauchy sequence in $E$ is bounded; so every Cauchy
   sequence in a quasi-complete locally convex space converges.

:::

:::{prf:proof}
(1) If $E$ is complete and $A$ is closed, a Cauchy net in $A$ converges in $E$, and its limit
lies in $A$. (2) If $E$ is quasi-complete and the set $S$ of terms of a Cauchy net is
bounded, its closure is closed and bounded ({prf:ref}`prop-bounded-closure`), hence
complete, and the net converges. Conversely, a Cauchy net in a closed bounded set $A$ has a
bounded set of terms, so it converges, and its limit lies in $A$. (3) Let $(x_n)$ be Cauchy
and $U$ an absolutely convex neighbourhood of $0$
({prf:ref}`prop-locally-convex-bases`). There is $N$ with $x_n-x_N\in U$ for $n\geq N$,
and there is $c>0$ with $x_1,\dots,x_N\in cU$, since $U$ is absorbent. Then $x_n\in U+cU=
(1+c)U$ for all $n$, by convexity, so $\{x_n\}$ is absorbed by $U$; hence by every
neighbourhood of $0$, which contains such a $U$.
:::

:::{prf:proposition} Totally bounded sets
:label: prop-tvs-totally-bounded-sets

Let $E$ be a Hausdorff locally convex space over $\mathbb{F}$.

1. Compact subsets of $E$ are totally bounded, and the range of a Cauchy sequence is
   totally bounded.
1. Totally bounded sets are bounded.
1. Closures, subsets, finite unions, and convex hulls of totally bounded sets are
   totally bounded.
1. A complete totally bounded subset of $E$ is compact.
:::

:::{prf:proof}
Let $U$ be a neighbourhood of $0$, and choose a balanced neighbourhood $W$ of $0$ with
$W+W\subseteq U$ ({prf:ref}`prop-balanced-neighbourhoods`). (1) If $K$ is compact,
finitely many of the open sets $x+\operatorname{int}W$, $x\in K$, cover $K$. If $(x_n)$ is
Cauchy, there is $N$ with $x_n\in x_N+U$ for $n\geq N$, and $F=\{x_1,\dots,x_N\}$ will do.
(2) Let $A\subseteq F+W$ with $F$ finite. By {prf:ref}`prop-tvs-bounded-sets`(1) and
{prf:ref}`lem-bounded-scalars` there is $r\geq1$ with $F\subseteq cW$ for $|c|\geq r$; as
$W$ is balanced, $W\subseteq cW$ for these $c$, so $A\subseteq cW+cW\subseteq cU$. (3) Let
$A\subseteq F+W$ with $F\subseteq A$ finite. If $x$ lies in the closure of $A$, the
neighbourhood $x+W$ of $x$ meets $A$, so $x\in A-W=A+W\subseteq F+U$. If $B\subseteq A$,
choose for each $f\in F$ with $(f+W)\cap B\neq\emptyset$ a point $b_f$ of it; then
$f+W\subseteq b_f+W+W$, so $B\subseteq\{b_f\}+U$. For finite unions, take the union of the
finite sets. For convex hulls, choose $W$ moreover convex
({prf:ref}`prop-locally-convex-bases`); then $F+W$ is contained in the convex set
$\operatorname{conv}(F)+W$, so $\operatorname{conv}(A)\subseteq\operatorname{conv}(F)+W$. The
set $\operatorname{conv}(F)$ is the image of a simplex under a continuous map, hence compact,
so by (1) it lies in $F'+W$ for a finite set $F'\subseteq\operatorname{conv}(F)\subseteq
\operatorname{conv}(A)$, and $\operatorname{conv}(A)\subseteq F'+U$. (4) is given here without proof.
:::

:::{prf:theorem} Compactness in quasi-complete spaces
:label: thm-quasi-complete-compact

In a Hausdorff quasi-complete locally convex space over $\mathbb{F}$, the closure of a
totally bounded set is compact.
:::

:::{prf:proof}
Let $A$ be totally bounded. Its closure is totally bounded and so bounded
({prf:ref}`prop-tvs-totally-bounded-sets`(3) and (2)); being closed and bounded, it is
complete, and a complete totally bounded set is compact
({prf:ref}`prop-tvs-totally-bounded-sets`(4)).
:::

:::{prf:corollary} Closed convex hulls of compact sets
:label: cor-closed-convex-hull-compact

In a Hausdorff quasi-complete locally convex space over $\mathbb{F}$, the closed convex hull
of a compact set, that is, the closure of its convex hull, is compact.
:::

:::{prf:proof}
A compact set is totally bounded, and so is its convex hull
({prf:ref}`prop-tvs-totally-bounded-sets`(1) and (3)); its closure is compact by
{prf:ref}`thm-quasi-complete-compact`. The closure of a convex set is convex, so it is the
smallest closed convex set containing the compact set.
:::

% history

Kolmogorov defined the bounded subsets of a topological vector space in 1934, by the condition
on sequences in {prf:ref}`prop-tvs-bounded-sequences`(2), with a reference to a paper of Mazur
and Orlicz of 1933 (p. 30 and note 4 of {cite}`Kolmogorov1934`). Mazur and Orlicz had defined
bounded sets by this condition for real complete metric linear spaces, with the remark that Banach
had already studied the notion (p. 152 and note 2 of {cite}`MazurOrlicz1933`). For real spaces in which points
are closed, Kolmogorov proved {prf:ref}`thm-kolmogorov-normability` by measuring vectors with the
multiples of a bounded convex neighbourhood of the origin (Satz, p. 30, and §2, pp. 31–33 of
{cite}`Kolmogorov1934`). Rudin remarks that this may well be
the first theorem about locally convex spaces (Appendix B, notes to Chapter 1 of
{cite}`Rudin1991`). Wehausen proved in 1938 that continuous linear maps take bounded sets to
bounded sets, and that the converse holds when the first space has a bounded open set (Theorems
2 and 3, p. 159 of {cite}`Wehausen1938`). In the same year Hyers studied the real Hausdorff
spaces with a bounded open set. They are metrizable but need not be normable: an example is the
space of the sequences $(x_n)$ with $\sum_n|x_n|^{1/2}<\infty$, which is not locally convex by a
result of Tychonoff (Corollary 4 and the text after it, p. 80 of {cite}`Hyers1938`). The paper
also shows that Kolmogorov's condition on sequences is equivalent to the one on the
neighbourhoods of the origin, and that compact sets are bounded (Theorems 1 and 2, pp. 76–77 of
{cite}`Hyers1938`). The locally convex spaces on which every bounded linear map into a locally
convex space is continuous were described by Mackey in 1946 ({cite}`Mackey1946`; §28, no. 2 of
{cite}`Koethe1969`).

The paper of von Neumann of 1935 defines bounded sets by the neighbourhoods of the origin. It
also treats totally bounded sets in topological vector spaces, and calls a space topologically
complete if the closure of every totally bounded set is compact (Definitions 5, 6, and 10 of
{cite}`vonNeumann1935Complete`). By {prf:ref}`thm-quasi-complete-compact` the Hausdorff
quasi-complete locally convex spaces have this property. That the closed convex hull of a
compact set is compact was proved by Mazur in 1930 for Banach spaces {cite:p}`Mazur1930`.

The text follows the books of Rudin {cite:p}`Rudin1991` and Osborne {cite:p}`Osborne2014`, and
for quasi-complete spaces also the treatise of Bourbaki {cite:p}`Bourbaki1987TVS`. Rudin defines
bounded sets by condition (2) of {prf:ref}`lem-bounded-scalars` and Osborne by condition (3).
For quasi-complete spaces Bourbaki takes the definition used here, and Osborne the condition of
{prf:ref}`prop-quasi-complete`(2). Bourbaki has {prf:ref}`cor-closed-convex-hull-compact` in a
stronger form, for the closed absolutely convex hull of a totally bounded set (Chapter III, §1,
no. 6 of {cite}`Bourbaki1987TVS`). Rudin assumes that the points of the spaces are closed.

% formalisation-note

The formalisation links on this page point to Mathlib, including the files
`Bounded.lean` and `ContinuousOfBounded.lean` (by Moritz Doll) and
`WithSeminorms.lean` (by Moritz Doll and Anatole Dedecker) of the directory
`Mathlib/Analysis/LocallyConvex`, `TotallyBounded.lean` (by Christopher
Hoskin) of the directory `Mathlib/Analysis/Convex`, and `Cauchy.lean` of the
directory `Mathlib/Topology/UniformSpace`. Mathlib's bounded sets are absorbed in the
sense of {prf:ref}`def-balanced-absorbent` by every neighbourhood of $0$; its totally
bounded sets, Cauchy nets, and completeness are those of a uniform space, with filters in
place of nets, and for the uniformity of the additive group they agree with
{prf:ref}`def-quasi-complete`. Most of its results on totally bounded sets and
quasi-completeness need neither the Hausdorff property nor local convexity. Kolmogorov's
criterion is formalised only for a given seminorm.
