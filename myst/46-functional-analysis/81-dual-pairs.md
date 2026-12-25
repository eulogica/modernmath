(sec-dual-pairs)=
# Duality of locally convex spaces

The Hahn–Banach theorems give a locally convex space enough continuous linear
functionals to extend functionals from subspaces, to separate convex sets, and, in the
Hausdorff case, to separate points. Pairing a space with its dual leads to the weak
topologies and to polars, with the bipolar theorem, the Banach–Alaoglu theorem, and Mazur's
theorem on convex sets.

The conventions are those of [](#sec-locally-convex-spaces): topological vector
spaces need not be Hausdorff, and the scalar field $\mathbb{F}$ is $\mathbb{R}$ or
$\mathbb{C}$. For normed spaces, the weak topologies and several results of this page are
treated in [](#sec-hahn-banach) and [](#sec-weak-topologies).

This page contains the dual of a topological vector space
({prf:ref}`def-topological-dual`); the Hahn–Banach extension theorem for locally
convex spaces ({prf:ref}`thm-locally-convex-hahn-banach`) and the separation of points
in Hausdorff ones ({prf:ref}`cor-separating-dual`); the separation of convex sets
({prf:ref}`thm-locally-convex-separation` and
{prf:ref}`cor-absolutely-convex-separation`); pairings and their weak topologies
({prf:ref}`def-dual-pair` and {prf:ref}`prop-weak-topology`), with the
description of their continuous linear functionals ({prf:ref}`lem-span-functionals` and
{prf:ref}`thm-weak-dual-representation`); polars ({prf:ref}`def-polar` and
{prf:ref}`prop-polar-properties`) and the bipolar theorem
({prf:ref}`thm-bipolar`); the Banach–Alaoglu theorem for topological vector spaces
({prf:ref}`thm-tvs-banach-alaoglu`); and Mazur's theorem
({prf:ref}`thm-locally-convex-mazur` and {prf:ref}`cor-weak-convex-combinations`).

(sec-locally-convex-hahn-banach)=
## The Hahn–Banach theorems

:::{prf:definition} Dual of a topological vector space
:label: def-topological-dual

The *dual* $E^*$ of a topological vector space $E$ over $\mathbb{F}$ is the vector
space of continuous linear functionals $f\colon E\to\mathbb{F}$. The dual *separates the points* of $E$ if for every $x\neq0$ in $E$ there is $f\in E^*$ with $f(x)\neq0$. For a
normed space $E$ this is the dual of [](#sec-hahn-banach).
:::

:::{prf:theorem} Hahn–Banach extension theorem
:label: thm-locally-convex-hahn-banach

Let $E$ be a topological vector space over $\mathbb{F}$ and $M$ a linear subspace of $E$.

1. If $p$ is a continuous seminorm on $E$ and $g\colon M\to\mathbb{F}$ is linear with
   $|g(x)|\leq p(x)$ for $x\in M$, there is $f\in E^*$ extending $g$ with $|f(x)|\leq p(x)$ for
   all $x\in E$.
1. If $E$ is locally convex, every continuous linear functional on $M$, with the subspace
   topology, extends to an element of $E^*$.

:::

:::{prf:proof}
(1) In the real case, {prf:ref}`thm-hahn-banach-sublinear` extends $g$ to a linear $f$ with
$f\leq p$, and then $-f(x)=f(-x)\leq p(x)$, so $|f|\leq p$. In the complex case, extend $\operatorname{Re}g$ in this way
to a real linear functional $h$ with $|h|\leq p$ and put $f(x)=h(x)-ih(ix)$; then $f$ is
complex linear and extends $g$, and if $f(x)=e^{i\theta}|f(x)|$, then
$|f(x)|=f(e^{-i\theta}x)=h(e^{-i\theta}x)\leq p(x)$. In
both cases $|f|\leq p$ with $p$ continuous, so $f$ is continuous by
{prf:ref}`prop-seminorm-continuity`(2). (2) Let $g$ be continuous on $M$. The set
$\{x\in M:|g(x)|<1\}$ is a neighbourhood of $0$ in $M$, so by
{prf:ref}`thm-locally-convex-seminorms` it contains $M\cap B_p(0,r)$ for a continuous
seminorm $p$ on $E$ and some $r>0$. As in the proof of
{prf:ref}`prop-seminorm-continuity`(3), $|g|\leq(2/r)p$ on $M$, and (1) applies to the
continuous seminorm $(2/r)p$.
:::

:::{prf:corollary} Separation of points
:label: cor-separating-dual

If $E$ is a Hausdorff locally convex space over $\mathbb{F}$, then $E^*$ separates the points
of $E$.
:::

:::{prf:proof}
Let $x\neq0$. The topology of $E$ is defined by its continuous seminorms
({prf:ref}`thm-locally-convex-seminorms`), a separating family by
{prf:ref}`prop-seminorm-hausdorff`, so $p(x)>0$ for some continuous seminorm $p$. The
functional $g(tx)=tp(x)$ on $M=\mathbb{F}x$ satisfies $|g(tx)|=p(tx)$, and by
{prf:ref}`thm-locally-convex-hahn-banach`(1) it extends to some $f\in E^*$; then
$f(x)=p(x)\neq0$.
:::

:::{prf:theorem} Separation of convex sets
:label: thm-locally-convex-separation

Let $E$ be a topological vector space over $\mathbb{F}$ and let $A,B\subseteq E$ be disjoint
non-empty convex sets.

1. If $A$ is open, there are $f\in E^*$ and $\alpha\in\mathbb{R}$ with
   $\operatorname{Re}f(a)<\alpha\leq\operatorname{Re}f(b)$ for all $a\in A$ and $b\in B$.
1. If $E$ is locally convex, $A$ is compact, and $B$ is closed, there are $f\in E^*$ and
   $\alpha<\beta$ in $\mathbb{R}$ with $\operatorname{Re}f(a)<\alpha$ and
   $\operatorname{Re}f(b)>\beta$ for all $a\in A$ and $b\in B$.
1. If $E$ is locally convex, every closed convex subset $C$ of $E$ is the intersection of
   the closed half-spaces $\{x:\operatorname{Re}f(x)\leq c\}$, with $f\in E^*$ and
   $c\in\mathbb{R}$, that contain $C$.

:::

:::{prf:proof}
It suffices to treat real spaces: if $E$ is complex and $h$ is a continuous real linear
functional that separates as required, then $f(x)=h(x)-ih(ix)$ lies in $E^*$ and
$\operatorname{Re}f=h$. (1) Choose $a_0\in A$ and $b_0\in B$, and put $x_0=b_0-a_0$ and
$C=A-B+x_0$. Then $C$ is an open convex neighbourhood of $0$, and $x_0\notin C$ because $A$ and
$B$ are disjoint. By {prf:ref}`prop-minkowski-functionals`
and {prf:ref}`prop-minkowski-functional-continuity` the Minkowski functional $g_C$ is sublinear,
continuous, and $C=\{g_C<1\}$, so $g_C(x_0)\geq1$. The functional $tx_0\mapsto t$ on
$\mathbb{R}x_0$ is dominated by $g_C$, and {prf:ref}`thm-hahn-banach-sublinear` extends it
to a linear $h$ with $h\leq g_C$. Then $|h(x)|\leq\max(g_C(x),g_C(-x))$, so $h$ is continuous
at $0$ and hence continuous. For $a\in A$ and $b\in B$, $h(a)-h(b)+1=h(a-b+x_0)<1$, so
$h(a)<h(b)$. If $h(v)=1$ and $a\in A$, then $a+tv\in A$ for small $|t|$, as $A$ is open; so $h(A)$ is
open, and $\alpha=\sup h(A)$ satisfies $h(a)<\alpha\leq h(b)$ for $a\in A$ and $b\in B$. (2) For every $x\in A$
there is a neighbourhood $V_x$ of $0$ with $(x+V_x+V_x)\cap B=\emptyset$, since the
complement of $B$ is open and addition is continuous. Finitely many sets $x_i+V_{x_i}$ cover
$A$, and by {prf:ref}`prop-locally-convex-bases` there is an open convex neighbourhood
$V$ of $0$ inside every $V_{x_i}$. Then $A+V$ is open, convex, contains $A$, and is disjoint
from $B$, and (1) gives $h$ and $\gamma$ with $h<\gamma$ on $A+V$ and $h\geq\gamma$ on $B$.
The continuous function $h$ attains its maximum $m$ on the compact set $A$, and $m<\gamma$;
any $\alpha<\beta$ in the interval $(m,\gamma)$ will do. (3) Each such half-space contains $C$. If $x_0\notin C$, apply (2)
to $\{x_0\}$ and $C$ (or, if $C=\emptyset$, take $f=0$ and $c=-1$): there is $f$ with
$\operatorname{Re}f(x_0)<\alpha<\beta<\operatorname{Re}f$ on $C$, and the half-space
$\{\operatorname{Re}(-f)\leq-\beta\}$ contains $C$ but not $x_0$.
:::

:::{prf:corollary} Separation from absolutely convex sets
:label: cor-absolutely-convex-separation

Let $E$ be a locally convex space over $\mathbb{F}$, $B\subseteq E$ a non-empty closed
absolutely convex set, and $x_0\in E\setminus B$. There is $f\in E^*$ with $|f(x)|\leq1$ for
$x\in B$ and $\operatorname{Re}f(x_0)>1$; in particular $|f(x_0)|>1$.
:::

:::{prf:proof}
By {prf:ref}`thm-locally-convex-separation`(2) applied to $\{x_0\}$ and $B$, and a change of
sign, there are $g\in E^*$ and $\gamma\in\mathbb{R}$ with
$\operatorname{Re}g(x)<\gamma<\operatorname{Re}g(x_0)$ for $x\in B$. Since $0\in B$
({prf:ref}`prop-balanced-sets`(2)), $\gamma>0$; put $f=\gamma^{-1}g$. For $x\in B$
choose $c$ with $|c|=1$ and $cf(x)=|f(x)|$; then $cx\in B$, as $B$ is balanced, and
$|f(x)|=\operatorname{Re}f(cx)<1$.
:::

(sec-pairings-weak-topologies)=
## Pairings and weak topologies

:::{prf:definition} Pairings and weak topologies
:label: def-dual-pair

A *pairing* of vector spaces $E$ and $F$ over $\mathbb{F}$ is a bilinear map
$\langle\cdot,\cdot\rangle\colon E\times F\to\mathbb{F}$. It *separates the points* of
$E$ if for every $x\neq0$ in $E$ there is $y\in F$ with $\langle x,y\rangle\neq0$, and
similarly for $F$. The *weak topology* $\sigma(E,F)$ is the coarsest topology on $E$ for
which every map $x\mapsto\langle x,y\rangle$, $y\in F$, is continuous, and $\sigma(F,E)$ is
defined in the same way. For a topological vector space $E$ with the pairing
$\langle x,f\rangle=f(x)$ of $E$ and $E^*$, the topology $\sigma(E,E^*)$ is the *weak topology* of $E$, and $\sigma(E^*,E)$ is the *weak\* topology* of $E^*$. For normed spaces these are the weak and weak\* topologies of
[](#sec-weak-topologies); compare {prf:ref}`def-weak-topology`
and {prf:ref}`def-weak-star-topology`.
:::

:::{prf:proposition} Weak topologies
:label: prop-weak-topology

Let $\langle\cdot,\cdot\rangle$ be a pairing of vector spaces $E$ and $F$ over $\mathbb{F}$.

1. $\sigma(E,F)$ is the topology defined by the seminorms $x\mapsto|\langle x,y\rangle|$,
   $y\in F$. In particular $E$ with $\sigma(E,F)$ is a locally convex space, and the sets
   $\{x:|\langle x-x_0,y_i\rangle|<\varepsilon,\ i=1,\dots,n\}$, with $y_1,\dots,y_n\in F$ and
   $\varepsilon>0$, form a base of neighbourhoods of $x_0$.
1. A net $(x_\lambda)$ converges to $x$ in $\sigma(E,F)$ if and only if
   $\langle x_\lambda,y\rangle\to\langle x,y\rangle$ for every $y\in F$.
1. A map $g$ from a topological space to $E$ with $\sigma(E,F)$ is continuous if and only
   if every map $z\mapsto\langle g(z),y\rangle$, $y\in F$, is continuous.
1. $\sigma(E,F)$ is Hausdorff if and only if the pairing separates the points of $E$.

In particular, the weak\* topology of the dual of a topological vector space is Hausdorff, and
the weak topology of a topological vector space $E$ is coarser than its topology.
:::

:::{prf:proof}
(1) Write $p_y(x)=|\langle x,y\rangle|$, a seminorm. Each ball $B_{p_G}(x_0,r)$, with $G$
finite, is a finite intersection of preimages of open discs under maps
$x\mapsto\langle x,y\rangle$, so it is open in $\sigma(E,F)$; conversely each map
$x\mapsto\langle x,y\rangle$ is continuous for the seminorm topology, as
$|\langle x,y\rangle-\langle x_0,y\rangle|=p_y(x-x_0)$. So the two topologies coincide, and
{prf:ref}`prop-seminorm-topology`(1) and (5) gives the rest of (1). (2) is
{prf:ref}`prop-seminorm-topology`(3). (3) A map into a space with the coarsest topology
making given maps continuous is continuous if and only if its composites with these maps are
continuous, since their preimages of open sets form a subbase. (4) is
{prf:ref}`prop-seminorm-hausdorff`, as the family $(p_y)$ is separating exactly when the
pairing separates the points of $E$. The pairing of $E^*$ and $E$ separates the points of
$E^*$ by definition, and each $f\in E^*$ is continuous on $E$, so $\sigma(E,E^*)$ is coarser
than the topology of $E$.
:::

:::{prf:lemma} Linear combinations of functionals
:label: lem-span-functionals

Let $f,f_1,\dots,f_n$ be linear functionals on a vector space $E$ over $\mathbb{F}$. The
following are equivalent:

1. $f=c_1f_1+\cdots+c_nf_n$ for some $c_1,\dots,c_n\in\mathbb{F}$;
1. there is $C\geq0$ with $|f(x)|\leq C\max_i|f_i(x)|$ for every $x\in E$;
1. $f(x)=0$ whenever $f_1(x)=\cdots=f_n(x)=0$.
:::

:::{prf:proof}
(1) implies (2) with $C=\sum_i|c_i|$, and (2) implies (3). Assume (3), and let
$\pi(x)=(f_1(x),\dots,f_n(x))\in\mathbb{F}^n$. If $\pi(x)=\pi(x')$, then $f(x)=f(x')$, so
$f=\varphi\circ\pi$ for a linear functional $\varphi$ on $\pi(E)$. Extending $\varphi$ to a
linear functional $\sum_ic_it_i$ on $\mathbb{F}^n$ gives $f=\sum_ic_if_i$.
:::

:::{prf:theorem} Continuous functionals for weak topologies
:label: thm-weak-dual-representation

Let $\langle\cdot,\cdot\rangle$ be a pairing of vector spaces $E$ and $F$ over $\mathbb{F}$.
The continuous linear functionals on $E$ with $\sigma(E,F)$ are exactly the maps
$x\mapsto\langle x,y\rangle$ with $y\in F$, and if the pairing separates the points of $F$,
then $y$ is unique. In particular, for a topological vector space $E$, the dual of $E$ with
its weak topology is $E^*$, and every continuous linear functional on $E^*$ with the weak\*
topology is the evaluation $f\mapsto f(x)$ at some $x\in E$, unique if $E^*$ separates the
points of $E$.
:::

:::{prf:proof}
The maps $x\mapsto\langle x,y\rangle$ are continuous by definition. Let $\varphi$ be a
continuous linear functional on $E$ with $\sigma(E,F)$. Then $|\varphi|$ is a continuous
seminorm, so by {prf:ref}`prop-weak-topology`(1) and {prf:ref}`prop-seminorm-continuity`(3)
there are $y_1,\dots,y_n\in F$ and $C\geq0$ with
$|\varphi(x)|\leq C\max_i|\langle x,y_i\rangle|$. By {prf:ref}`lem-span-functionals`,
$\varphi=\sum_ic_i\langle\cdot,y_i\rangle=\langle\cdot,\sum_ic_iy_i\rangle$. If
$\langle\cdot,y\rangle=\langle\cdot,y'\rangle$ and the pairing separates the points of $F$, then
$y=y'$. For the last assertions, apply this to the pairing of $E$ and $E^*$, which separates the
points of $E^*$, and to the pairing of $E^*$ and $E$, which separates the points of $E$ when
$E^*$ does.
:::

(sec-polars)=
## Polars, compactness, and convex sets

:::{prf:definition} Polars
:label: def-polar

Let $\langle\cdot,\cdot\rangle$ be a pairing of vector spaces $E$ and $F$ over $\mathbb{F}$.
The *polar* of a set $A\subseteq E$ is
$$
A^\circ=\{y\in F:|\langle x,y\rangle|\leq1\text{ for every }x\in A\},
$$
and the polar $D^\circ\subseteq E$ of a set $D\subseteq F$ is defined in the same way. For a
topological vector space $E$ and the pairing of $E$ and $E^*$, the polar of $A\subseteq E$ is a
subset of $E^*$, and the polar of $D\subseteq E^*$ is a subset of $E$; the set $A^{\circ\circ}$
is the *bipolar* of $A$. The set $A^\circ$ is also called the
*absolute polar* of $A$; the name polar is then given to the set of all $y\in F$ with
$\operatorname{Re}\langle x,y\rangle\leq1$ for every $x\in A$, which is the same set when $A$ is
balanced.
:::

:::{prf:proposition} Properties of polars
:label: prop-polar-properties

Let $\langle\cdot,\cdot\rangle$ be a pairing of vector spaces $E$ and $F$ over $\mathbb{F}$,
and let $A,A_i\subseteq E$.

1. $A\subseteq A^{\circ\circ}$, and $A^{\circ\circ\circ}=A^\circ$.
1. If $A_1\subseteq A_2$, then $A_2^\circ\subseteq A_1^\circ$, and
   $(\bigcup_iA_i)^\circ=\bigcap_iA_i^\circ$.
1. $A^\circ$ is absolutely convex, contains $0$, and is closed for $\sigma(F,E)$.
1. $\emptyset^\circ=\{0\}^\circ=F$; if $A$ is a linear subspace, $A^\circ=\{y\in
   F:\langle x,y\rangle=0\text{ for every }x\in A\}$; and if the pairing separates the points of
   $F$, then $E^\circ=\{0\}$.
:::

:::{prf:proof}
(1) If $x\in A$, then $|\langle x,y\rangle|\leq1$ for every $y\in A^\circ$, so $x\in
A^{\circ\circ}$. By (2) applied to $A\subseteq A^{\circ\circ}$, $A^{\circ\circ\circ}\subseteq
A^\circ$, and $A^\circ\subseteq(A^\circ)^{\circ\circ}$ by the first part. (2) follows from the
definition. (3) $A^\circ=\bigcap_{x\in A}\{y:|\langle x,y\rangle|\leq1\}$, an intersection of
preimages of the closed unit disc under the $\sigma(F,E)$-continuous linear maps
$y\mapsto\langle x,y\rangle$; each such preimage is closed, convex, balanced, and contains $0$.
(4) The first part is clear. If $A$ is a subspace and $y\in A^\circ$, then
$|t\langle x,y\rangle|=|\langle tx,y\rangle|\leq1$ for all $t\in\mathbb{F}$ and $x\in A$, so
$\langle x,y\rangle=0$. Taking $A=E$ gives the last part.
:::

:::{prf:theorem} Bipolar theorem
:label: thm-bipolar

Let $E$ be a locally convex space over $\mathbb{F}$ and $A\subseteq E$. For the pairing of $E$
and $E^*$, the bipolar $A^{\circ\circ}$ is the closed absolutely convex hull of
$A\cup\{0\}$, the smallest closed absolutely convex set containing $A$ and $0$. In particular,
$B^{\circ\circ}=B$ for every non-empty closed absolutely convex set $B\subseteq E$.
:::

:::{prf:proof}
Let $H$ be the closed absolutely convex hull of $A\cup\{0\}$. By
{prf:ref}`prop-polar-properties`, $A^{\circ\circ}$ contains $A$ and $0$, is absolutely
convex, and is closed for $\sigma(E,E^*)$, hence closed in $E$, by
{prf:ref}`prop-weak-topology`; so $H\subseteq A^{\circ\circ}$. If $x_0\notin H$,
{prf:ref}`cor-absolutely-convex-separation` gives $f\in E^*$ with $|f|\leq1$ on $H$,
so $f\in A^\circ$, and $|f(x_0)|>1$, so $x_0\notin A^{\circ\circ}$. If $B$ is non-empty,
closed, and absolutely convex, it contains $0$ and is its own closed absolutely convex hull.
:::

:::{prf:theorem} Banach–Alaoglu theorem
:label: thm-tvs-banach-alaoglu

Let $E$ be a topological vector space over $\mathbb{F}$ and $U$ a neighbourhood of $0$ in $E$.
The polar $U^\circ=\{f\in E^*:|f(x)|\leq1\text{ for every }x\in U\}$ is compact in the weak\*
topology.
:::

:::{prf:proof}
Since $U$ is absorbent ({prf:ref}`prop-balanced-sets`(4)), every $x\in E$ lies in
$\gamma(x)U$ for some $\gamma(x)>0$, so $|f(x)|\leq\gamma(x)$ for $f\in U^\circ$. Let
$P=\prod_{x\in E}\{z\in\mathbb{F}:|z|\leq\gamma(x)\}$, compact by Tychonoff's theorem. By
{prf:ref}`prop-weak-topology`(2), the map $f\mapsto(f(x))_{x\in E}$ is a homeomorphism of
$U^\circ$, with the weak\* topology, onto its image in $P$. This image is the set of $z\in P$
that are linear, $z_{ax+by}=az_x+bz_y$, and satisfy $|z_x|\leq1$ for $x\in U$, because a linear
functional bounded on the neighbourhood $U$ is continuous
({prf:ref}`prop-bounded-continuity`(2)). These conditions are closed, so the image is a
closed subset of $P$, hence compact.
:::

:::{prf:theorem} Mazur's theorem
:label: thm-locally-convex-mazur

Let $E$ be a locally convex space over $\mathbb{F}$ and $C\subseteq E$ a convex set. The
closure of $C$ in the weak topology $\sigma(E,E^*)$ is its closure in $E$. In particular, a
convex subset of $E$ is weakly closed if and only if it is closed.
:::

:::{prf:proof}
The weak topology is coarser ({prf:ref}`prop-weak-topology`), so the closure of $C$ lies
in its weak closure. If $x_0$ is not in the closure $\bar C$ of $C$, which is convex, and $C\neq\emptyset$,
{prf:ref}`thm-locally-convex-separation`(2) gives $f\in E^*$ and $\alpha$ with
$\operatorname{Re}f(x_0)<\alpha<\operatorname{Re}f(x)$ for $x\in\bar C$. The set
$\{x:\operatorname{Re}f(x)<\alpha\}$ is a weak neighbourhood of $x_0$ disjoint from $C$, so
$x_0$ is not in the weak closure of $C$.
:::

:::{prf:corollary} Convex combinations of weakly convergent sequences
:label: cor-weak-convex-combinations

Let $E$ be a locally convex space over $\mathbb{F}$ and let $(x_n)$ be a sequence in $E$ that
converges to $x$ in the weak topology. If $x$ has a countable base of neighbourhoods in $E$, for
instance if $E$ is metrizable, there is a sequence $(y_k)$ converging to $x$ in $E$ such that
each $y_k$ is a convex combination of finitely many $x_n$.
:::

:::{prf:proof}
Let $C$ be the convex hull of $\{x_n:n\geq1\}$. Then $x$ lies in the weak closure of $C$, which
is its closure in $E$ by {prf:ref}`thm-locally-convex-mazur`. If $(V_k)$ is a decreasing
countable base of neighbourhoods of $x$, choose $y_k\in C\cap V_k$; then $y_k\to x$.
:::

% history

The extension and separation theorems were first proved for normed spaces; their history is in
[](#sec-hahn-banach). The form with a sublinear function, which gives the theorem for seminorms,
is due to Banach, in 1929 {cite:p}`Banach1929II`, and the complex case to Bohnenblust and
Sobczyk and to Soukhomlinoff, in 1938 {cite:p}`BohnenblustSobczyk1938, Soukhomlinoff1938`. For
the separation of a compact and a closed convex set Megginson refers to papers of Tukey, of
1942, and of Klee, of 1951 ({cite}`Tukey1942, Klee1951`; Theorem 2.2.28 of
{cite}`Megginson1998`).

Von Neumann introduced the weak topology on Hilbert space in 1929
{cite:p}`vonNeumann1929Algebra`, and Bourbaki in 1938 and Alaoglu in 1940 studied the weak
topologies of normed spaces (pp. 1702–1704 of {cite}`Bourbaki1938`; {cite}`Alaoglu1940`). In 1942 Dieudonné
started from two vector spaces and a bilinear form that separates the points of both, defined
the weak topologies $\sigma(E,F)$ and $\sigma(F,E)$, identified their continuous linear
functionals as in {prf:ref}`thm-weak-dual-representation`, and proved that the weak closure of a
linear subspace is the orthogonal space of its orthogonal space (§4, pp. 112–113, Theorem 2,
p. 114, and Theorem 5, p. 116 of {cite}`Dieudonne1942Duality`).
The locally convex topologies on $E$ with the dual $F$ were determined by Mackey in 1946 and by
Arens in 1947 ({cite}`Mackey1946`; {cite}`Arens1947`; Chapter IV, §3 of {cite}`Schaefer1966`).
Schaefer attributes the elaborate form that the theory of duality has today largely to Bourbaki
(Chapter IV, introduction of {cite}`Schaefer1966`).

The compactness of the dual ball was proved by Banach for separable spaces (p. 123 of
{cite}`Banach1932`) and by Alaoglu for all normed spaces {cite:p}`Alaoglu1940`. Mazur proved in
1933 that closed convex subsets of normed spaces are weakly sequentially closed, by a method
that also gives {prf:ref}`thm-locally-convex-mazur` for these spaces {cite:p}`Mazur1933`.

The text follows the books of Rudin {cite:p}`Rudin1991`, whose spaces have closed points, and of
Osborne {cite:p}`Osborne2014`, together with that of Davidson {cite:p}`Davidson2025`, who
considers Hausdorff spaces. Osborne defines the weak topologies by the polars of finite sets.
Polars and the bipolar theorem are also in the books of Robertson and Robertson
{cite:p}`RobertsonRobertson1973` and, for absolutely convex sets, of Meise and Vogt
{cite:p}`MeiseVogt1997`. Schaefer defines the polar by the condition
$\operatorname{Re}\langle x,y\rangle\leq1$, and the theorem then says that the bipolar of $A$ is
the weakly closed convex hull of $A\cup\{0\}$ (Chapter IV, §1, Theorem 1.5 of
{cite}`Schaefer1966`).

% formalisation-note

The formalisation links on this page point to Mathlib, including the files
`HahnBanach.lean` (by Yongxi Lin), `Separation.lean` (by Bhavik Mehta and
Yaël Dillies), `Polar.lean` (by Moritz Doll and Kalle Kytölä),
`WeakDual.lean` (by Moritz Doll), and `WeakSpace.lean` (by Jireh Loreaux) of the
directory `Mathlib/Analysis/LocallyConvex`, and `WeakBilin.lean` (by Kalle
Kytölä and Moritz Doll) of the directory `Mathlib/Topology/Algebra/Module/Spaces`;
and to the files `Separation.lean`, `Bipolar.lean`, and `Mazur.lean` of
the directory `TauCeti/Analysis/LocallyConvex` of Tau Ceti. Mathlib writes $E^*$ as
`StrongDual`, a pairing as a bilinear map $E\to F\to\mathbb{F}$, and the weak
topologies as the types `WeakBilin`, `WeakSpace`, and `WeakDual`. Its
separation theorems are stated for convex sets in the real sense, with real parts of
functionals, and their complex forms ask $E$ to be locally convex as a real space, which is the
same condition. Mathlib proves the Banach–Alaoglu theorem only for seminormed spaces; for
topological vector spaces it is in the file `BanachAlaoglu.lean` of the directory
`TauCeti/Analysis/LocallyConvex/WeakDual` of Tau Ceti.
