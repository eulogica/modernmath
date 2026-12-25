(sec-hausdorff-spaces)=
# Hausdorff spaces

A space is Hausdorff if any two distinct points have disjoint neighbourhoods
({prf:ref}`def-hausdorff-space`). Equivalently, a proper filter has at most one
limit, or the diagonal is closed ({prf:ref}`thm-hausdorff-criteria`). So continuous
maps into a Hausdorff space that agree on a dense set are equal
({prf:ref}`prop-coincidence-set`). The section also treats two related conditions:
the $R_1$ spaces, in which any two points that are not inseparable have disjoint
neighbourhoods, and the $T_{2\frac12}$ spaces, in which distinct points have
neighbourhoods with disjoint closures. Every space has a largest Hausdorff quotient
({prf:ref}`thm-hausdorff-quotient`).

Inseparable points and $T_0$, $T_1$, and $R_0$ spaces are those of [](#sec-t0-t1-spaces).

:::{prf:definition} Separation by neighbourhoods
:label: def-separated-by-neighbourhoods

Subsets $A$ and $B$ of a topological space $X$ are *separated by neighbourhoods* if
there are disjoint open sets $U$ and $V$ of $X$ with $A\subseteq U$ and $B\subseteq V$.
:::

:::{prf:proposition} Separation by neighbourhoods
:label: prop-separated-by-neighbourhoods

Let $X$ and $Y$ be topological spaces and $A,B,C\subseteq X$.

1. The sets $A$ and $B$ are separated by neighbourhoods if and only if some
   neighbourhood of $A$ and some neighbourhood of $B$ are disjoint. In this case so are $B$
   and $A$, and $A'$ and $B'$ for all $A'\subseteq A$ and $B'\subseteq B$.
1. If $A$ and $B$ are separated by neighbourhoods, then
   $\overline{A}\cap B=\emptyset$ and $A\cap\overline{B}=\emptyset$, and $A\cup B$ is open,
   or closed, if and only if both $A$ and $B$ are.
1. If $C$ is separated by neighbourhoods from $A$ and from $B$, it is separated by
   neighbourhoods from $A\cup B$.
1. If $f\colon Y\to X$ is continuous and $A$ and $B$ are separated by neighbourhoods,
   then so are $f^{-1}(A)$ and $f^{-1}(B)$.

:::

:::{prf:proof}
(1) Every neighbourhood of a set contains an open set that contains the set. The other
assertions are clear.

(2) Let $U\supseteq A$ and $V\supseteq B$ be open and disjoint. Then $X\setminus V$ is
closed and contains $A$, so it contains $\overline{A}$, and $\overline{A}\cap B=\emptyset$;
the other equality follows by symmetry. If $A\cup B$ is open, so are
$A=(A\cup B)\cap U$ and $B=(A\cup B)\cap V$. If $A\cup B$ is closed, then
$\overline{A}\subseteq(A\cup B)\setminus B\subseteq A$, so $A$ is closed, and likewise $B$.
The converses hold for all sets $A$ and $B$.

(3) If $U_1\supseteq A$ and $V_1\supseteq C$ are disjoint open sets, and so are
$U_2\supseteq B$ and $V_2\supseteq C$, then $U_1\cup U_2$ and $V_1\cap V_2$ are disjoint
open sets that contain $A\cup B$ and $C$.

(4) If $U\supseteq A$ and $V\supseteq B$ are disjoint open sets, then $f^{-1}(U)$ and
$f^{-1}(V)$ are disjoint open sets that contain $f^{-1}(A)$ and $f^{-1}(B)$.
:::

:::{prf:definition} Hausdorff, $R_1$, and $T_{2\frac12}$ spaces
:label: def-hausdorff-space

Let $X$ be a topological space.

1. The space $X$ is a *Hausdorff space*, or a *$T_2$ space*, if every two
   distinct points of $X$ have disjoint neighbourhoods.
1. The space $X$ is an *$R_1$ space*, or *preregular*, if every two points of $X$ that are
   not inseparable have disjoint neighbourhoods. Equivalently, the closures of two points
   have disjoint neighbourhoods if they do not coincide.
1. The space $X$ is a *$T_{2\frac12}$ space*, or a *Urysohn space*, if every
   two distinct points of $X$ have neighbourhoods $U$ and $V$ with
   $\overline{U}\cap\overline{V}=\emptyset$.

The two conditions in (2) are equivalent; the second one concerns the points whose
closures are different. Two points are inseparable if and only if their closures coincide
({prf:ref}`prop-inseparable-points`), and disjoint
neighbourhoods of the closures are disjoint neighbourhoods of the points. Conversely, let
$X$ be an $R_1$ space, and let $U$ be an open set that contains a point $x$. If
$z\in\overline{\{x\}}$, then every neighbourhood of $z$ contains $x$
({prf:ref}`prop-specialisation-criteria`), so $x$ and $z$ have no disjoint
neighbourhoods; hence they are inseparable, and $z\in U$. So
$\overline{\{x\}}\subseteq U$. Two points with different closures are not inseparable, so
they have disjoint open neighbourhoods, and these are neighbourhoods of the closures.
:::

:::{prf:theorem} Characterisations of Hausdorff spaces
:label: thm-hausdorff-criteria

Let $X$ be a topological space. The following are equivalent:

- (a) $X$ is a Hausdorff space;
- (b) every proper filter on $X$ has at most one limit;
- (c) every ultrafilter on $X$ has at most one limit;
- (d) the diagonal $\{(x,x):x\in X\}$ is closed in $X\times X$;
- (e) $X$ is a $T_0$ space and an $R_1$ space.

:::

:::{prf:proof}
(a) implies (b): if a filter $\mathcal{F}$ converges to distinct points $x$ and $y$ with
disjoint neighbourhoods $U$ and $V$, then $\emptyset=U\cap V\in\mathcal{F}$, and
$\mathcal{F}$ is not proper. (b) implies (c), since ultrafilters are proper. (c) implies
(a): suppose that every neighbourhood of $x$ meets every neighbourhood of $y$. The sets
that contain $U\cap V$ for some $U\in\mathcal{N}(x)$ and $V\in\mathcal{N}(y)$ form a proper
filter, which is contained in an ultrafilter by {prf:ref}`lem-ultrafilter-lemma`. This
ultrafilter converges to $x$ and to $y$, so $x=y$ by (c).

(a) and (d) are equivalent: by {prf:ref}`prop-product-topology` the complement of
the diagonal is open if and only if for all $x\neq y$ there are open sets $U\ni x$ and
$V\ni y$ such that $U\times V$ does not meet the diagonal, that is, such that
$U\cap V=\emptyset$.

(a) and (e) are equivalent: in a Hausdorff space no two distinct points are inseparable,
so $X$ is $T_0$ ({prf:ref}`prop-t0-criteria`) and $R_1$. Conversely, distinct points
of a $T_0$ space are not inseparable, so they have disjoint neighbourhoods if the space is
$R_1$.
:::

:::{prf:proposition} Hausdorff spaces and the other conditions
:label: prop-hausdorff-hierarchy

Every $T_{2\frac12}$ space is a Hausdorff space, every Hausdorff space is a $T_1$ space
and an $R_1$ space, and every $R_1$ space is an $R_0$ space. Every discrete space is a
Hausdorff space.
:::

:::{prf:proof}
The first assertion holds because a set is contained in its closure. If $X$ is Hausdorff
and $x\neq y$, some open set contains $x$ and not $y$, so $X$ is $T_1$ by
{prf:ref}`thm-t1-criteria`, and it is $R_1$ by {prf:ref}`thm-hausdorff-criteria`.
Let $X$ be an $R_1$ space and $x\rightsquigarrow y$. Then $x$ belongs to every
neighbourhood of $y$ ({prf:ref}`prop-specialisation-criteria`), so $x$ and $y$ have
no disjoint neighbourhoods; hence they are inseparable, and $y\rightsquigarrow x$. In a
discrete space, $\{x\}$ and $\{y\}$ are disjoint neighbourhoods of the distinct points $x$
and $y$.
:::

:::{prf:proposition} Uniqueness of limits
:label: prop-unique-limits

Let $I$ be a set, $\mathcal{F}$ a filter on $I$, $X$ a topological space,
$f,g\colon I\to X$ maps, and $a,b\in X$.

1. If $X$ is a Hausdorff space, $\mathcal{F}$ is proper, and $f$ has limits $a$ and $b$
   along $\mathcal{F}$, then $a=b$. More generally, if $X$ is a Hausdorff space, $f$ has
   limit $a$, and $g$ has limit $b$ along $\mathcal{F}$, and every $M\in\mathcal{F}$ contains
   an $i$ with $f(i)=g(i)$, then $a=b$.
1. If $X$ is an $R_1$ space, $\mathcal{F}$ is proper, and $f$ has limits $a$ and $b$
   along $\mathcal{F}$, then $a$ and $b$ are inseparable.
1. If $X$ is an $R_1$ space, the set of the pairs $(x,y)$ of inseparable points is
   closed in $X\times X$.

:::

:::{prf:proof}
(1) Let $U$ and $V$ be disjoint neighbourhoods of $a$ and $b$. The set
$M=f^{-1}(U)\cap g^{-1}(V)$ belongs to $\mathcal{F}$, and $f(i)\neq g(i)$ for every
$i\in M$. So if $a\neq b$, the condition in the second assertion fails. The first
assertion is the case $f=g$, since the sets of a proper filter are not empty.

(2) If $a$ and $b$ are not inseparable, they have disjoint neighbourhoods $U$ and $V$, and
$\emptyset=f^{-1}(U)\cap f^{-1}(V)\in\mathcal{F}$, which is impossible.

(3) Let $x$ and $y$ be points that are not inseparable and let $U\ni x$ and $V\ni y$ be
disjoint open sets. No pair $(x',y')\in U\times V$ consists of inseparable points, because
$U$ contains $x'$ and not $y'$ ({prf:ref}`prop-inseparable-points`). So the
complement of the set is open by {prf:ref}`prop-product-topology`.
:::

:::{prf:proposition} Coincidence of continuous maps
:label: prop-coincidence-set

Let $X$ be a topological space, $Y$ a Hausdorff space, and $f,g\colon X\to Y$ maps.

1. If $f$ and $g$ are continuous, the set $\{x\in X:f(x)=g(x)\}$ is closed in $X$. If $A\subseteq X$ is closed and $f$ and $g$ are
   continuous on $A$, then $\{x\in A:f(x)=g(x)\}$ is closed in $X$.
1. If $f$ and $g$ are continuous and agree on a set $A\subseteq X$, they agree on
   $\overline{A}$. In particular $f=g$ if $f$ and $g$ agree on a dense set.
1. If $f$ is continuous, its graph $\{(x,f(x)):x\in X\}$ is closed in $X\times Y$.
1. If $r\colon Y\to X$ and $s\colon X\to Y$ are continuous maps with $r(s(x))=x$ for
   every $x\in X$, then $s$ is a closed embedding. In particular, if $X$ is a subspace of
   $Y$ and a *retract* of $Y$, that is, if there is a continuous map $r\colon Y\to X$
   with $r(x)=x$ for every $x\in X$, then $X$ is closed in $Y$.
1. Let $f$ and $g$ be continuous at $a\in X$. Then $f(a)\neq g(a)$ if and only if
   $f(x)\neq g(x)$ for every $x$ in some neighbourhood of $a$. If $\{a\}$ is not open and
   $f(x)=g(x)$ for every $x\neq a$ in some neighbourhood of $a$, then $f(a)=g(a)$.

:::

:::{prf:proof}
(1) The first set is the inverse image of the diagonal of $Y\times Y$ under the continuous
map $x\mapsto(f(x),g(x))$, so it is closed by {prf:ref}`thm-hausdorff-criteria`. For
the second assertion apply the first to the restrictions of $f$ and $g$ to the subspace
$A$; a closed subset of the closed subspace $A$ is closed in $X$.

(2) By (1) the set where $f$ and $g$ agree is closed, so it contains $\overline{A}$ if it
contains $A$.

(3) The graph is the set where the continuous maps $(x,y)\mapsto f(x)$ and
$(x,y)\mapsto y$ from $X\times Y$ to $Y$ agree.

(4) The map $s$ is injective. If $U\subseteq X$ is open, then $U=s^{-1}(r^{-1}(U))$ with
$r^{-1}(U)$ open, so $s$ is an embedding. Its image is the set of the $y\in Y$ with
$s(r(y))=y$, which is closed by (1). The last
assertion is the case where $X$ is a subspace of $Y$ and $s$ is the inclusion.

(5) If $f(a)\neq g(a)$, let $U$ and $V$ be disjoint neighbourhoods of $f(a)$ and $g(a)$.
Then $f(x)\neq g(x)$ for every $x$ in the neighbourhood $f^{-1}(U)\cap g^{-1}(V)$ of $a$.
The converse is clear. If $\{a\}$ is not open, every neighbourhood of $a$ contains a point
$x\neq a$, so the second assertion follows from the first.
:::

:::{prf:proposition} Permanence of the Hausdorff property
:label: prop-hausdorff-permanence

Let $X$ and $Y$ be topological spaces.

1. If there is an injective continuous map $X\to Y$ and $Y$ is a Hausdorff space, or a
   $T_{2\frac12}$ space, then so is $X$. In particular this holds for subspaces of $Y$ and
   for the spaces obtained from $Y$ by passing to a finer topology.
1. If there is an inducing map $X\to Y$ and $Y$ is an $R_1$ space, then $X$ is an $R_1$
   space. If a set carries the coarsest topology that is finer than each topology of a
   family of $R_1$ topologies, it is an $R_1$ space.
1. Products of Hausdorff spaces are Hausdorff spaces, and products of $R_1$ spaces are $R_1$ spaces.
1. Sums of Hausdorff spaces are Hausdorff spaces.

:::

:::{prf:proof}
(1) Let $f\colon X\to Y$ be injective and continuous and $x\neq y$ in $X$. If $U$ and $V$
are disjoint neighbourhoods of $f(x)$ and $f(y)$, then $f^{-1}(U)$ and $f^{-1}(V)$ are
disjoint neighbourhoods of $x$ and $y$. If moreover
$\overline{U}\cap\overline{V}=\emptyset$, the closures of $f^{-1}(U)$ and $f^{-1}(V)$ are
disjoint, since $\overline{f^{-1}(U)}\subseteq f^{-1}(\overline{U})$ for continuous $f$
({prf:ref}`thm-continuity-criteria`). The inclusion of a subspace, and the identity map
onto the same set with a coarser topology, are injective and continuous.

(2) Let $(f_i\colon X\to Y_i)_{i\in I}$ be a family of maps to $R_1$ spaces and let $X$
carry the initial topology for it. By {prf:ref}`prop-product-subspaces` the map
$x\mapsto(f_i(x))_{i\in I}$ from $X$ to $\prod_iY_i$ is inducing. So if $x$ and $y$ are not
inseparable, then $f_i(x)$ and $f_i(y)$ are not inseparable for some $i$, by
{prf:ref}`prop-specialisation-maps`. They have disjoint neighbourhoods in $Y_i$,
whose inverse images are disjoint neighbourhoods of $x$ and $y$. The two assertions are
the case of one map and the case where the $f_i$ are the identity maps to the set with the
given topologies.

(3) The product topology is the initial topology for the projections, so products of $R_1$
spaces are $R_1$ by the proof of (2). Since products of $T_0$ spaces are $T_0$
({prf:ref}`prop-t0-t1-permanence`), the assertion on Hausdorff spaces follows from
{prf:ref}`thm-hausdorff-criteria`.

(4) Let $x\neq y$ be points of a sum $\bigsqcup_iX_i$ of Hausdorff spaces. If they belong
to different summands, the images of these summands are disjoint and open
({prf:ref}`prop-sum-topology`). If they belong to the same summand, they have
disjoint neighbourhoods in it, whose images are neighbourhoods in the sum, since the
injections are open embeddings.
:::

:::{prf:proposition} Finite sets in Hausdorff spaces
:label: prop-hausdorff-finite-sets

Let $X$ be a Hausdorff space.

1. For every finite set $S\subseteq X$ there are open sets $U_x\ni x$ ($x\in S$) such
   that $U_x\cap U_y=\emptyset$ for all distinct $x,y\in S$.
1. Every two disjoint finite subsets of $X$ are separated by neighbourhoods.

:::

:::{prf:proof}
(1) For every pair of distinct points $x,y\in S$ choose disjoint open sets
$U_{x,y}\ni x$ and $U_{y,x}\ni y$. The set $U_x=\bigcap_{y\in S,\,y\neq x}U_{x,y}$ is open,
because $S$ is finite, and $U_x\cap U_y\subseteq U_{x,y}\cap U_{y,x}=\emptyset$.

(2) If $S$ and $T$ are finite and disjoint, take sets $U_x$ as in (1) for $S\cup T$. The
unions of the $U_x$ with $x\in S$ and of the $U_x$ with $x\in T$ are disjoint.
:::

:::{prf:proposition} Hausdorff quotients
:label: prop-hausdorff-quotients

Let $X$ be a topological space.

1. Let $f\colon X\to Y$ be an open quotient map. Then $Y$ is a Hausdorff space if and
   only if the set $\{(x,x')\in X\times X:f(x)=f(x')\}$ is closed in $X\times X$. In
   particular, if $R$ is an open equivalence relation on $X$, then $X/R$ is a Hausdorff
   space if and only if the graph of $R$ is closed.
1. The separation quotient of $X$ is a Hausdorff space if and only if $X$ is an $R_1$
   space.

:::

:::{prf:proof}
(1) The map $(x,x')\mapsto(f(x),f(x'))$ from $X\times X$ to $Y\times Y$ is an open quotient
map by {prf:ref}`prop-open-quotient-maps`, so a subset of $Y\times Y$ is closed if
and only if its inverse image is ({prf:ref}`prop-quotient-maps`). The inverse image
of the diagonal of $Y$ is the set in the statement, and
{prf:ref}`thm-hausdorff-criteria` applies.

(2) Let $\pi\colon X\to X_0$ be the canonical map onto the separation quotient. It is
inducing, surjective, and open, and $X_0$ is a $T_0$ space
({prf:ref}`thm-separation-quotient`). If $X_0$ is Hausdorff, then $X$ is $R_1$ by
{prf:ref}`prop-hausdorff-permanence`. Conversely, let $X$ be $R_1$ and
$\pi(x)\neq\pi(y)$. Then $x$ and $y$ are not inseparable, so they have disjoint open
neighbourhoods $U$ and $V$. The sets $\pi(U)$ and $\pi(V)$ are open, and they are disjoint
because $\pi^{-1}(\pi(U))=U$ and $\pi^{-1}(\pi(V))=V$.
:::

:::{prf:definition} Largest Hausdorff quotient
:label: def-hausdorff-quotient

Let $X$ be a topological space. For $x,y\in X$ let $x\equiv y$ mean that $x$ and $y$ are
equivalent for every equivalence relation $R$ on $X$ such that $X/R$ is a Hausdorff space.
This is an equivalence relation, as an intersection of equivalence relations. The quotient
space $X_{\mathrm{H}}=X/{\equiv}$ is the *largest Hausdorff quotient* of $X$.
:::

:::{prf:theorem} Universal property of the largest Hausdorff quotient
:label: thm-hausdorff-quotient

Let $X$ be a topological space and $\pi\colon X\to X_{\mathrm{H}}$ the canonical map onto
its largest Hausdorff quotient.

1. $X_{\mathrm{H}}$ is a Hausdorff space.
1. For every continuous map $f$ from $X$ to a Hausdorff space $Y$ there is exactly one
   map $\bar f\colon X_{\mathrm{H}}\to Y$ with $f=\bar f\circ\pi$, and $\bar f$ is
   continuous.

:::

:::{prf:proof}
(1) Let $\pi(x)\neq\pi(y)$. There is an equivalence relation $R$ on $X$ such that $X/R$ is
a Hausdorff space and $x$ and $y$ are not equivalent for $R$. Points equivalent for
$\equiv$ are equivalent for $R$, so there is a continuous map
$q\colon X_{\mathrm{H}}\to X/R$ such that $q\circ\pi$ is the canonical map
({prf:ref}`prop-quotient-universal`). The points $q(\pi(x))$ and $q(\pi(y))$ are
distinct, so they have disjoint neighbourhoods, and the inverse images of these under $q$
are disjoint neighbourhoods of $\pi(x)$ and $\pi(y)$.

(2) Let $E(f)$ be the equivalence relation $f(x)=f(x')$ on $X$. The map $X/E(f)\to Y$
induced by $f$ is injective and continuous ({prf:ref}`prop-quotient-universal`), so
$X/E(f)$ is a Hausdorff space by {prf:ref}`prop-hausdorff-permanence`. Hence
$x\equiv x'$ implies $f(x)=f(x')$, and $\bar f$ exists and is continuous by
{prf:ref}`prop-quotient-universal`. It is unique because $\pi$ is surjective.
:::

% history

The Hausdorff property is the last of the four axioms on neighbourhoods by which Hausdorff
defined topological spaces in 1914: any two distinct points have disjoint neighbourhoods
(Chapter VII, §1, p. 213 of {cite}`Hausdorff1914`). When Kuratowski
{cite:p}`Kuratowski1922Closure` and Alexandroff {cite:p}`Alexandroff1925` founded the theory on
closures and on open sets ([](#sec-topological-spaces)), the condition became a separate one,
which a space may satisfy or not. A paper of Urysohn, also of 1925, compares several conditions
of separation. It says when two sets are separated by neighbourhoods (Section 3, p. 265 of
{cite}`Urysohn1925`), and it introduces the spaces in which distinct points have neighbourhoods
with disjoint closures (Section 5, p. 267 of {cite}`Urysohn1925`), which are therefore also
called Urysohn spaces.

The $R_1$ spaces are due to Davis, who defined them in 1961 by the closures of points, together
with the $R_0$ spaces (pp. 889–890 of {cite}`Davis1961`); the Hausdorff spaces are the $T_0$
spaces among them ({prf:ref}`thm-hausdorff-criteria`). The largest Hausdorff quotient of a space
was constructed by Alexandroff in 1939 {cite:p}`Alexandroff1939`, and in another way by Samuel
in 1948 {cite:p}`Samuel1948Ultrafilters`, according to Herrlich and Strecker (p. 302 of
{cite}`HerrlichStrecker1997`).

The text follows Bourbaki (Chapter I, §8 of {cite}`Bourbaki1989`), where the Hausdorff spaces
are also called separated, and Willard's book (Section 13 of {cite}`Willard1970`). The
equivalence of (a), (b), and (d) in {prf:ref}`thm-hausdorff-criteria` is proved by Bourbaki
(Chapter I, §8, no. 1, Proposition 1 of {cite}`Bourbaki1989`) and by Willard (Theorem 13.7 of
{cite}`Willard1970`). The existence of a Hausdorff space with the universal property of
{prf:ref}`thm-hausdorff-quotient` is an exercise in Bourbaki (Chapter I, §8, Exercise 27 of
{cite}`Bourbaki1989`). The results on retracts and on graphs are also in the books of Engelking
(Section 1.5 of {cite}`Engelking1989`) and Willard. The condition $R_1$ is stated as in Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in the files
`Topology/Separation/SeparatedNhds.lean`,
`Topology/Separation/Basic.lean`, and
`Topology/Separation/Hausdorff.lean`, by Johannes Hölzl and Mario Carneiro, with
the definition of $T_{2\frac12}$ spaces in `Topology/Separation/Regular.lean`, by
the same authors.
