(sec-regular-spaces)=
# Regular and completely regular spaces

A space is regular if points can be separated by neighbourhoods from the closed sets that
do not contain them; equivalently, the closed neighbourhoods of every point form a
fundamental system of neighbourhoods ({prf:ref}`thm-regular-criteria`). It is
completely regular if they can be separated by continuous real functions
({prf:ref}`def-completely-regular`). Both properties pass to subspaces, to products
and more generally to initial topologies
({prf:ref}`prop-regular-permanence` and {prf:ref}`prop-completely-regular`).

On this page regular and completely regular spaces need not be Hausdorff spaces;
elsewhere they are often required to be. The regular spaces that are Hausdorff are called $T_3$
spaces, and the completely regular ones Tychonoff spaces. The conditions $T_0$, $R_1$, and
$T_{2\frac12}$ are those of {prf:ref}`def-t0-t1-spaces`
and {prf:ref}`def-hausdorff-space`. The set $\mathbb{R}$ and its subsets carry the usual
topology.

:::{prf:definition} Regular and $T_3$ spaces
:label: def-regular-space

A topological space $X$ is *regular* if $\{x\}$ and $F$ are separated by
neighbourhoods for every closed set $F\subseteq X$ and every $x\in X\setminus F$. A
*$T_3$ space* is a regular $T_0$ space. Elsewhere a $T_3$ space is a regular
$T_1$ space, which is equivalent
(cf. {prf:ref}`prop-regular-hierarchy`).
:::

:::{prf:theorem} Characterisations of regular spaces
:label: thm-regular-criteria

Let $X$ be a topological space and $\mathcal{S}$ a subbase of its topology. The following
are equivalent:

- (a) $X$ is regular;
- (b) every neighbourhood of every point $x\in X$ contains a closed neighbourhood of
   $x$;
- (c) for every open set $U\subseteq X$ and every $x\in U$ there is an open set $V$
   with $x\in V\subseteq\overline{V}\subseteq U$;
- (d) for every $x\in X$, the closures of the neighbourhoods of $x$ form a
   fundamental system of neighbourhoods of $x$;
- (e) for all $x\in X$ and $A\subseteq X$, the sets $\{x\}$ and $A$ are separated by
   neighbourhoods if and only if $x\notin\overline{A}$;
- (f) for every $S\in\mathcal{S}$ and every $x\in S$, the sets $\{x\}$ and
   $X\setminus S$ are separated by neighbourhoods.

:::

:::{prf:proof}
(a) implies (c): if $x\in U$ with $U$ open, let $V\ni x$ and $W\supseteq X\setminus U$ be
disjoint open sets. Then $V\subseteq X\setminus W$, which is closed, so
$\overline{V}\subseteq X\setminus W\subseteq U$. (c) implies (b), since every neighbourhood
of $x$ contains an open set $U\ni x$ and the set $\overline{V}$ of (c) is a closed
neighbourhood of $x$. (b) implies (d): the closure of a neighbourhood of $x$ is a
neighbourhood of $x$, and a closed neighbourhood of $x$ is its own closure.

(d) implies (e): let $x\notin\overline{A}$. By (d) there is a neighbourhood $V$ of $x$ with
$\overline{V}\subseteq X\setminus\overline{A}$. Then $V$ and $X\setminus\overline{V}$ are
disjoint neighbourhoods of $x$ and of $A$. The converse in (e) holds in every space by
{prf:ref}`prop-separated-by-neighbourhoods`. (e) implies (a), since
$\overline{F}=F$ for closed $F$.

(a) implies (f), because the sets $X\setminus S$ with $S\in\mathcal{S}$ are closed. (f)
implies (a): let $F$ be closed and $x\notin F$. There are $S_1,\dots,S_n\in\mathcal{S}$
with $x\in S_1\cap\dots\cap S_n\subseteq X\setminus F$
({prf:ref}`prop-generated-topology`). By (f), $\{x\}$ is separated by
neighbourhoods from each of the sets $X\setminus S_1,\dots,X\setminus S_n$, hence from
their union by {prf:ref}`prop-separated-by-neighbourhoods`, and this union contains
$F$.
:::

:::{prf:proposition} Bases of regular spaces
:label: prop-regular-bases

Let $X$ be a regular space, $\mathcal{B}$ a base of its topology, $U\subseteq X$ an open
set, and $x\in U$. Then there is $V\in\mathcal{B}$ with $x\in V$ and $\overline{V}\subseteq U$.
Consequently, $U$ is the union of the sets $V\in\mathcal{B}$ with $\overline{V}\subseteq U$,
and also the union of their closures.
:::

:::{prf:proof}
By {prf:ref}`thm-regular-criteria` there is an open set $W$ with
$x\in W\subseteq\overline{W}\subseteq U$, and there is $V\in\mathcal{B}$ with
$x\in V\subseteq W$; then $\overline{V}\subseteq\overline{W}\subseteq U$. The other
assertions follow, since every such $V$ and its closure are contained in $U$.
:::

:::{prf:proposition} Regular spaces and the other conditions
:label: prop-regular-hierarchy

Every regular space is an $R_1$ space, and every $T_3$ space is a $T_{2\frac12}$ space. In
particular, for a regular space $X$ the following are equivalent: $X$ is a $T_0$ space, $X$
is a $T_1$ space, $X$ is a Hausdorff space, and $X$ is a $T_{2\frac12}$ space.
:::

:::{prf:proof}
Let $X$ be regular and let $x,y\in X$ be points that are not inseparable. By
{prf:ref}`prop-inseparable-points`, $x\notin\overline{\{y\}}$ or
$y\notin\overline{\{x\}}$. In the first case $\{x\}$ and the closed set $\overline{\{y\}}$
have disjoint neighbourhoods, so $x$ and $y$ have; the second case is the same. So $X$ is
$R_1$.

If moreover $X$ is $T_0$, it is a Hausdorff space by {prf:ref}`thm-hausdorff-criteria`.
So distinct points $x$ and $y$ have disjoint neighbourhoods $U$ and $V$, and by
{prf:ref}`thm-regular-criteria` these contain closed neighbourhoods of $x$ and of $y$,
which are disjoint. Hence $X$ is $T_{2\frac12}$. The equivalences follow from
{prf:ref}`prop-hausdorff-hierarchy`, since every $T_1$ space is $T_0$
({prf:ref}`thm-t1-criteria`).
:::

:::{prf:proposition} Permanence of regularity
:label: prop-regular-permanence

Let $X$ be a topological space.

1. If there is an inducing map from $X$ to a regular space, then $X$ is regular. In
   particular, subspaces of regular spaces are regular, and subspaces of $T_3$ spaces are
   $T_3$ spaces.
1. If $X$ carries the initial topology for a family of maps from $X$ to regular spaces,
   then $X$ is regular. In particular, products of regular spaces are regular and products
   of $T_3$ spaces are $T_3$ spaces.

:::

:::{prf:proof}
(2) Let $X$ carry the initial topology for the maps $f_i\colon X\to Y_i$ ($i\in I$), with
every $Y_i$ regular. The sets $f_i^{-1}(U)$ with $i\in I$ and $U\subseteq Y_i$ open form a
subbase of the topology of $X$. If $x\in f_i^{-1}(U)$, then $\{f_i(x)\}$ and
$Y_i\setminus U$ are separated by neighbourhoods, and so are their inverse images under the
continuous map $f_i$ ({prf:ref}`prop-separated-by-neighbourhoods`), which contain
$\{x\}$ and $X\setminus f_i^{-1}(U)$. So condition (f) of
{prf:ref}`thm-regular-criteria` holds. The product topology is the initial topology for
the projections.

(1) This is the case of (2) with one map. The assertions on $T_3$ spaces follow, since
subspaces and products of $T_0$ spaces are $T_0$ ({prf:ref}`prop-t0-t1-permanence`).
:::

:::{prf:proposition} Points of relative continuity
:label: prop-regular-continuity

Let $X$ be a topological space, $Y$ a regular space, $f\colon X\to Y$ a map, and
$A\subseteq X$. Let $B$ be the set of the points $x\in\overline{A}$ at which $f$ is
continuous relative to $A$. Then $f$ is continuous on $B$.
:::

:::{prf:proof}
Let $x\in B$ and let $W$ be a neighbourhood of $f(x)$. By
{prf:ref}`thm-regular-criteria`, $W$ contains a closed neighbourhood $F$ of $f(x)$.
Since $f$ is continuous at $x$ relative to $A$, there is an open set $U\ni x$ with
$f(U\cap A)\subseteq F$. Let $x'\in U\cap B$ and let $V$ be a neighbourhood of $f(x')$.
There is a neighbourhood $U'\subseteq U$ of $x'$ with $f(U'\cap A)\subseteq V$, and
$U'\cap A\neq\emptyset$ because $x'\in\overline{A}$. So $V$ meets $f(U\cap A)$, hence $F$.
It follows that $f(x')\in\overline{F}=F\subseteq W$. Thus $f(U\cap B)\subseteq W$, and $f$
is continuous at $x$ relative to $B$.
:::

:::{prf:lemma} Continuous real functions
:label: lem-continuous-real-functions

Let $X$ be a topological space.

1. If $f,g\colon X\to\mathbb{R}$ are continuous, so are $f+g$, $f-g$, $fg$, $|f|$,
   $\min(f,g)$, and $\max(f,g)$, and so is $f/g$ if $g(x)\neq0$ for every $x\in X$.
1. Let $f,f_1,f_2,\dots\colon X\to\mathbb{R}$ be functions such that every $f_n$ is
   continuous and $\sup_{x\in X}|f(x)-f_n(x)|\to0$. Then $f$ is continuous.
1. Let $f_1,f_2,\dots\colon X\to\mathbb{R}$ be continuous functions and $M_n\geq0$ real
   numbers with $\sum_nM_n<\infty$ and $|f_n(x)|\leq M_n$ for all $n$ and $x$. Then
   $x\mapsto\sum_nf_n(x)$ is a continuous function on $X$.

:::

:::{prf:proof}
A function $h\colon X\to\mathbb{R}$ is continuous if and only if for every $a\in X$ and
$\varepsilon>0$ the set of the $x$ with $|h(x)-h(a)|<\varepsilon$ is a neighbourhood of
$a$.

(1) Let $a\in X$ and $0<\varepsilon\leq1$. In the neighbourhood of $a$ where
$|f(x)-f(a)|<\varepsilon$ and $|g(x)-g(a)|<\varepsilon$ one has
$|(f\pm g)(x)-(f\pm g)(a)|<2\varepsilon$, $\bigl||f(x)|-|f(a)|\bigr|<\varepsilon$, and
$$
|f(x)g(x)-f(a)g(a)|\leq|f(x)-f(a)|\,|g(x)|+|f(a)|\,|g(x)-g(a)|
\leq\varepsilon\,(|g(a)|+1+|f(a)|).
$$
So $f\pm g$, $|f|$, and $fg$ are continuous, and hence
$\max(f,g)=\frac12(f+g+|f-g|)$ and $\min(f,g)=\frac12(f+g-|f-g|)$ are. If $g$ has no
zeros, $1/g$ is the composite of the continuous map $g\colon X\to\mathbb{R}\setminus\{0\}$
and the continuous function $t\mapsto1/t$, and $f/g=f\cdot(1/g)$.

(2) Let $a\in X$ and $\varepsilon>0$, and choose $n$ with $|f(x)-f_n(x)|<\varepsilon/3$ for
every $x\in X$. If $|f_n(x)-f_n(a)|<\varepsilon/3$, then $|f(x)-f(a)|<\varepsilon$.

(3) The series converges absolutely at every $x$, and its partial sums $s_n$ are continuous
by (1). They satisfy
$\bigl|\sum_kf_k(x)-s_n(x)\bigr|\leq\sum_{k>n}M_k$, so (2) applies.
:::

:::{prf:definition} Completely regular and Tychonoff spaces
:label: def-completely-regular

A topological space $X$ is *completely regular* if for every closed set $F\subseteq X$
and every $x\in X\setminus F$ there is a continuous function $f\colon X\to[0,1]$ with
$f(x)=0$ and $f(y)=1$ for every $y\in F$. A *Tychonoff space*, or
*$T_{3\frac12}$ space*, is a completely regular $T_0$ space. Elsewhere a Tychonoff space is a completely regular $T_1$ space, which is equivalent
(cf. {prf:ref}`prop-completely-regular`).
:::

:::{prf:proposition} Completely regular spaces
:label: prop-completely-regular

Let $X$ be a topological space.

1. If $X$ is completely regular, it is regular, and if $X$ is a Tychonoff space, it is a
   $T_3$ space. In particular, a completely regular space is a
   Tychonoff space if and only if it is a $T_1$ space.
1. If $X$ is a Tychonoff space and $x\neq y$ in $X$, there is a continuous function
   $f\colon X\to[0,1]$ with $f(x)\neq f(y)$.
1. If there is an inducing map from $X$ to a completely regular space, then $X$ is
   completely regular. In particular, subspaces of completely regular spaces are completely
   regular, and subspaces of Tychonoff spaces are Tychonoff spaces.
1. If $X$ carries the initial topology for a family of maps from $X$ to completely
   regular spaces, then $X$ is completely regular. In particular, products of completely
   regular spaces are completely regular, and products of Tychonoff spaces are Tychonoff
   spaces.

:::

:::{prf:proof}
(1) Let $F$ be closed, $x\notin F$, and $f\colon X\to[0,1]$ continuous with $f(x)=0$ and
$f=1$ on $F$. Then $\{z:f(z)<\frac12\}$ and $\{z:f(z)>\frac12\}$ are disjoint open sets that
contain $x$ and $F$. So $X$ is regular. The other assertions follow from
{prf:ref}`prop-regular-hierarchy`.

(2) By (1) and {prf:ref}`prop-regular-hierarchy`, $X$ is $T_1$, so $\{y\}$ is closed,
and there is a continuous $f\colon X\to[0,1]$ with $f(x)=0$ and $f(y)=1$.

(4) Let $X$ carry the initial topology for the maps $f_i\colon X\to Y_i$ ($i\in I$), with
every $Y_i$ completely regular. Let $F\subseteq X$ be closed and $x\notin F$. There are
$i_1,\dots,i_n\in I$ and open sets $U_k\subseteq Y_{i_k}$ such that
$x\in\bigcap_{k=1}^nf_{i_k}^{-1}(U_k)\subseteq X\setminus F$. For every $k$ there is a
continuous function $g_k\colon Y_{i_k}\to[0,1]$ with $g_k(f_{i_k}(x))=0$ and $g_k=1$ on
$Y_{i_k}\setminus U_k$. The function
$g=\max(0,g_1\circ f_{i_1},\dots,g_n\circ f_{i_n})$ is continuous by
{prf:ref}`lem-continuous-real-functions`, has values in $[0,1]$, and satisfies $g(x)=0$. If
$n\geq1$ and $y\in F$, then $f_{i_k}(y)\notin U_k$ for some $k$, so $g(y)=1$. If $n=0$, then
$F=\emptyset$ and there is nothing more to prove.

(3) This is the case of (4) with one map. The assertions on Tychonoff spaces in (3) and (4)
follow from {prf:ref}`prop-t0-t1-permanence`.
:::

% history

Regularity entered topology as an axiom on neighbourhoods. In 1921 Vietoris added to Hausdorff's
axioms the requirement that every neighbourhood of a point contain a smaller one whose closure
lies in it {cite:p}`Vietoris1921`; this is condition (c) of {prf:ref}`thm-regular-criteria`. The
form with a point and a closed set is due to Tietze, in 1923 {cite:p}`Tietze1923`, and the name
goes back to Alexandroff, as Reitberger recounts (Section 3 of {cite}`Reitberger1997`). In 1939
Bourbaki and Dieudonné showed that a map from a dense subset of a topological space to a regular
space extends continuously to the whole space as soon as it has a limit at every point, and that
this property characterises regular spaces {cite:p}`BourbakiDieudonne1939`.
{prf:ref}`prop-regular-continuity` rests on the same argument.

The condition that defines the completely regular spaces was stated by Urysohn in 1925, without
a name {cite:p}`Urysohn1925`. Tychonoff named these spaces in 1930, showed that they are the
subspaces of compact Hausdorff spaces, and gave an example of a regular space that is not
completely regular (p. 545, Satz II, and pp. 553–556 of {cite}`Tychonoff1930`). In 1940 Tukey
proposed to call them Tychonoff spaces (Chapter IX, §3, p. 84 of {cite}`Tukey1940`; pp. 264–265
of {cite}`HerrlichStrecker1997`). For the origin of the separation axioms see also Engelking's notes (p. 47 of {cite}`Engelking1989`).

The text follows Section 14 of Willard's book {cite:p}`Willard1970` and Chapter 4 of Kelley's
book {cite:p}`Kelley1975`, the latter for completely regular spaces. In these two books regular
and completely regular spaces need not be Hausdorff, but $T_3$ spaces and Tychonoff spaces are
$T_1$ spaces by definition. For Bourbaki {cite:p}`Bourbaki1989` and Engelking
{cite:p}`Engelking1989` regular spaces are Hausdorff spaces. The criterion with a subbase and
the facts on continuous real functions are taken from Engelking's book, and the permanence of
regularity from all three (Theorem 14.4 of {cite}`Willard1970`; Chapter I, §8, no. 4,
Proposition 12 of {cite}`Bourbaki1989`; Theorem 2.3.11 of {cite}`Engelking1989`).

% formalisation-note

The statements are formalised in Mathlib, in the files
`Topology/Separation/Regular.lean`, by Johannes Hölzl and Mario Carneiro, and
`Topology/Separation/CompletelyRegular.lean`, by Matias Heikkilä; those on
continuous real functions are in the files on topological algebra and on uniform
convergence.
