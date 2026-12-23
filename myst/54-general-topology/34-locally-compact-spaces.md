(sec-locally-compact-spaces)=
# Locally compact spaces

A space is weakly locally compact if every point has a compact neighbourhood, and locally compact if
every point has a fundamental system of compact neighbourhoods
({prf:ref}`def-locally-compact-space`). For Hausdorff spaces, and more generally for $R_1$ spaces,
the two notions agree, and such a space is regular ({prf:ref}`prop-locally-compact-r1`). Compact
sets then have fundamental systems of closed compact neighbourhoods
({prf:ref}`prop-compact-neighbourhoods`), and there are enough continuous functions with compact
support to separate compact sets from closed sets ({prf:ref}`thm-urysohn-locally-compact`). Local
compactness passes to locally closed subspaces and to images under open maps
({prf:ref}`prop-locally-compact-constructions`).

Elsewhere a locally compact space is often a space in which every point has a compact
neighbourhood, and often it is moreover required to be a Hausdorff space. Compact sets are those
of [](#sec-compact-spaces). Locally compact groups are in [](#sec-locally-compact-groups).

:::{prf:definition} Locally compact space, weakly locally compact space
:label: def-locally-compact-space

Let $X$ be a topological space. The space $X$ is *weakly locally compact* if every point of $X$ has
a compact neighbourhood. It is *locally compact* if, for every
point $x\in X$, every neighbourhood of $x$ contains a compact neighbourhood of $x$, that is, if the
compact neighbourhoods of $x$ form a fundamental system of neighbourhoods of $x$.
:::

:::{prf:proposition} Local compactness in $R_1$ spaces
:label: prop-locally-compact-r1

1. Every locally compact space is weakly locally compact, and every compact space is weakly locally
   compact.
1. Let $X$ be a weakly locally compact $R_1$ space, for example a weakly locally compact
   Hausdorff space. Then every neighbourhood of a point $x\in X$ contains a closed compact
   neighbourhood of $x$. In particular $X$ is locally compact and regular.

:::

:::{prf:proof}
(1) The whole space is a neighbourhood of each of its points.

(2) Let $L$ be a compact neighbourhood of $x$ and $U$ an open set that contains $x$. The set
$L\setminus U$ is compact ({prf:ref}`prop-compact-sets`). Its points are not inseparable from $x$,
because $U$ contains every point that is inseparable from $x$. By
{prf:ref}`prop-compact-sets-r1` there are disjoint open sets $V\ni x$ and
$W\supseteq L\setminus U$. Let $N$ be the closure of $V\cap L$. It is a closed neighbourhood of $x$, and
it is compact, because $V\cap L$ is contained in a compact set ({prf:ref}`prop-compact-sets-r1`). Let
$y\in N$. Since $V\cap W=\emptyset$ and $W$ is open, $y\notin W$. Since $y\in\overline{L}$, the point $y$ is
inseparable from a point $z\in L$ ({prf:ref}`prop-compact-sets-r1`). Then $z\notin W$, so $z\in U$,
and therefore $y\in U$. So $N\subseteq U$. Hence $X$ is locally compact, and it is regular by
{prf:ref}`thm-regular-criteria`.
:::

:::{prf:proposition} Neighbourhoods of compact sets
:label: prop-compact-neighbourhoods

Let $X$ be a topological space, $K\subseteq X$ a compact set, and $U\subseteq X$ an open set with
$K\subseteq U$.

1. If $X$ is weakly locally compact, there is a compact set $L\subseteq X$ whose interior contains $K$.
1. If $X$ is locally compact, there is a compact set $L\subseteq U$ whose interior contains $K$.
1. If $X$ is a weakly locally compact $R_1$ space, there is an open set $V$ such that
   $K\subseteq V\subseteq\overline{V}\subseteq U$ and $\overline{V}$ is compact.

:::

:::{prf:proof}
(1) and (2) Every $x\in K$ has a compact neighbourhood $L_x$, with $L_x\subseteq U$ in (2). Finitely many of
the interiors of the $L_x$ cover $K$. The union $L$ of the corresponding $L_x$ is compact
({prf:ref}`prop-compact-sets`), and its interior contains $K$.

(3) By {prf:ref}`prop-locally-compact-r1` the space $X$ is locally compact. Let $L$ be as in (2) and
let $V$ be the interior of $L$. By {prf:ref}`prop-compact-sets-r1` the set $\overline{V}$ is compact,
because it is the closure of a subset of $L$, and $\overline{V}\subseteq\overline{L}\subseteq U$, because the
open set $U$ contains the compact set $L$.
:::

:::{prf:proposition} Constructions of locally compact spaces
:label: prop-locally-compact-constructions

1. Let $X$ be a locally compact space, $Y$ a topological space, and $f\colon Y\to X$ an
   inducing map whose image is locally closed in $X$. Then $Y$ is locally compact. In
   particular every locally closed subspace of $X$ is locally compact, and so is every open
   and every closed subspace.
1. Every closed subspace of a weakly locally compact space is weakly locally compact.
1. If $(X_i)_{i\in I}$ is a finite family of locally compact spaces, or an arbitrary family
   of spaces that are compact and locally compact, then $\prod_{i\in I}X_i$ is locally
   compact. The product of a finite family of weakly locally compact spaces is weakly
   locally compact.
1. Let $f\colon X\to Y$ be an open quotient map of topological spaces. If $X$ is locally compact, or
   weakly locally compact, so is $Y$.

:::

:::{prf:proof}
(1) Let $f(Y)=O\cap F$ with $O$ open and $F$ closed in $X$. Let $y\in Y$ and let $V$ be a neighbourhood of
$y$. Since $f$ is inducing, there is a neighbourhood $W$ of $f(y)$ with $f^{-1}(W)\subseteq V$. Let
$K\subseteq W\cap O$ be a compact neighbourhood of $f(y)$. Then $f(f^{-1}(K))=K\cap f(Y)=K\cap F$ is compact,
so $f^{-1}(K)$ is compact ({prf:ref}`prop-compact-sets`). It is a neighbourhood of $y$, because $f$ is
continuous, and it is contained in $V$.

(2) If $A\subseteq X$ is closed, $x\in A$, and $K$ is a compact neighbourhood of $x$ in $X$, then $K\cap A$ is
a compact neighbourhood of $x$ in $A$ ({prf:ref}`prop-compact-sets`).

(3) Let $x=(x_i)_{i\in I}$ be a point of the product and $V$ a neighbourhood of $x$. There are a finite set
$J\subseteq I$ and neighbourhoods $U_j$ of $x_j$ for $j\in J$ such that $V$ contains the set of the points
$z$ with $z_j\in U_j$ for every $j\in J$ ({prf:ref}`prop-product-topology`); if $I$ is finite, we take
$J=I$. Let $K_j\subseteq U_j$ be a compact neighbourhood of $x_j$ for $j\in J$, and $K_i=X_i$ for
$i\in I\setminus J$; these $X_i$ are compact by hypothesis. By {prf:ref}`thm-tychonoff` the set
$\prod_{i\in I}K_i$ is compact. It is a neighbourhood of $x$, because $J$ is finite, and it is contained in
$V$. The same argument, with $I$ finite and $V$ the whole product, proves the last assertion.

(4) Let $y\in Y$, let $V$ be a neighbourhood of $y$, and choose $x\in X$ with $f(x)=y$. If $X$ is locally
compact, there is a compact neighbourhood $K$ of $x$ contained in $f^{-1}(V)$. The set $f(K)$ is compact, it is
contained in $V$, and it is a neighbourhood of $y$, because $f$ is open
({prf:ref}`prop-open-map-criteria`). The same argument with $V=Y$ proves the other case.
:::

:::{prf:proposition} Locally compact subspaces of Hausdorff spaces
:label: prop-locally-compact-subspaces

Let $X$ be a Hausdorff space and $A\subseteq X$. If the subspace $A$ is locally compact, then $A$ is locally
closed in $X$. So a subspace of a locally compact Hausdorff space is locally compact if and
only if it is locally closed.
:::

:::{prf:proof}
Let $x\in A$, and let $K\subseteq A$ be a compact neighbourhood of $x$ in the subspace $A$. There is an open
set $O\subseteq X$ with $x\in O$ and $O\cap A\subseteq K$. Then $O\cap A=O\cap K$, and $K$ is closed in $X$ by
{prf:ref}`thm-compact-sets-hausdorff`. So $A$ is locally closed at $x$. Since $x$ is an arbitrary point of
$A$, the set $A$ is locally closed ({prf:ref}`prop-locally-closed`). The converse is
{prf:ref}`prop-locally-compact-constructions`.
:::

:::{prf:definition} Support of a function
:label: def-function-support

Let $X$ be a topological space and $f\colon X\to\mathbb{R}$ a function. The *support* of $f$ is the closure
$\operatorname{supp}(f)$ in $X$ of the set $\{x\in X:f(x)\neq0\}$. The function $f$ *has compact support* if
$\operatorname{supp}(f)$ is compact.
:::

:::{prf:theorem} Urysohn's lemma for locally compact spaces
:label: thm-urysohn-locally-compact

Let $X$ be a locally compact regular space, for example a locally compact Hausdorff space, let
$K\subseteq X$ be a compact set, and $F\subseteq X$ a closed set with $K\cap F=\emptyset$.

1. There is a continuous function $f\colon X\to[0,1]$ with compact support such that $f(x)=1$ for every
   $x\in K$ and $\operatorname{supp}(f)\cap F=\emptyset$; in particular $f(x)=0$ for every $x\in F$.
1. If $K$ is a $G_\delta$ set, there is a continuous function $f\colon X\to[0,1]$ with compact support such
   that $K=f^{-1}(\{1\})$ and $f(x)=0$ for every $x\in F$.
1. The space $X$ is completely regular. In particular every locally compact Hausdorff space is a Tychonoff
   space.

:::

:::{prf:proof}
A regular space is an $R_1$ space ({prf:ref}`prop-regular-hierarchy`), and a locally compact Hausdorff
space is regular ({prf:ref}`prop-locally-compact-r1`).

(1) By {prf:ref}`prop-compact-neighbourhoods` there is an open set $V$ with
$K\subseteq V\subseteq\overline{V}\subseteq X\setminus F$ and $\overline{V}$ compact, and an open set $V'$ with
$K\subseteq V'\subseteq\overline{V'}\subseteq V$. The set $\overline{K}$ is contained in $V'$
({prf:ref}`prop-compact-sets-r1`). The subspace $\overline{V}$ is a compact $R_1$ space
({prf:ref}`prop-hausdorff-permanence`), so it is normal by {prf:ref}`thm-compact-normal`, and
$\overline{K}$ and $\overline{V}\setminus V'$ are disjoint closed subsets of it. By
{prf:ref}`thm-urysohn-lemma` there is a continuous function $g\colon\overline{V}\to[0,1]$ equal to $1$ on
$\overline{K}$ and to $0$ on $\overline{V}\setminus V'$. Let $f$ be equal to $g$ on $\overline{V}$ and to $0$
on $X\setminus V'$. This is well defined on $X=\overline{V}\cup(X\setminus V')$, and $f$ is continuous on the
closed sets $\overline{V}$ and $X\setminus V'$, so it is continuous ({prf:ref}`prop-pasting`). Its support
is contained in $\overline{V'}\subseteq\overline{V}$, so it is compact and does not meet $F$.

(2) Let $K=\bigcap_{n\in\mathbb{N}}U_n$ with $U_n$ open, and let $V$ be as in (1). By (1), for every $n$ there is a
continuous function $f_n\colon X\to[0,1]$ equal to $1$ on $K$ and to $0$ outside $U_n\cap V$. The function
$f=\sum_{n\in\mathbb{N}}2^{-n-1}f_n$ is continuous ({prf:ref}`lem-continuous-real-functions`), it takes values in
$[0,1]$, and it is equal to $1$ on $K$ and to $0$ outside $V$. If $x\notin K$, there is $n$ with $x\notin U_n$, so
$f_n(x)=0$ and $f(x)<1$. So $f^{-1}(\{1\})=K$, and $\operatorname{supp}(f)$ is a closed subset of the compact
set $\overline{V}$, which does not meet $F$.

(3) If $F\subseteq X$ is closed and $x\in X\setminus F$, let $f$ be as in (1) for $K=\{x\}$. The function $1-f$ is
continuous, equal to $0$ at $x$, and equal to $1$ on $F$.
:::

:::{prf:theorem} Shrinking covers of compact sets
:label: thm-shrinking-locally-compact

Let $X$ be a locally compact Hausdorff space, $K\subseteq X$ a compact set, and $U_1,\dots,U_n$ open sets with
$K\subseteq U_1\cup\dots\cup U_n$. Then there are open sets $V_1,\dots,V_n$ with
$K\subseteq V_1\cup\dots\cup V_n$ such that $\overline{V_i}$ is compact and $\overline{V_i}\subseteq U_i$ for every
$i$.
:::

:::{prf:proof}
For every $x\in K$ choose $i(x)$ with $x\in U_{i(x)}$ and, by {prf:ref}`prop-compact-neighbourhoods`, an open
set $W_x$ with $x\in W_x$ such that $\overline{W_x}$ is compact and contained in $U_{i(x)}$. There is a finite set
$E\subseteq K$ with $K\subseteq\bigcup_{x\in E}W_x$. Let $V_i$ be the union of the $W_x$ with $x\in E$ and
$i(x)=i$. The sets $V_i$ are open and cover $K$, and $\overline{V_i}$ is the union of the finitely many sets
$\overline{W_x}$ with $x\in E$ and $i(x)=i$, so it is compact and contained in $U_i$.
:::

Without local compactness, the closures $\overline{V_i}$ can still be chosen inside the $U_i$ if $X$ is a normal space
and $K$ is closed ({prf:ref}`thm-shrinking-lemma`).

% history

Locally compact spaces were introduced by Alexandroff in a note of 1923
{cite:p}`Alexandroff1923Local`, soon after the compact ones. The note announced that these
spaces are the open subspaces of compact spaces; the proof appeared in the paper of 1924 on
their metrisation, which also adds one point to such a space to make it compact
({cite}`Alexandroff1924`; pp. 155 and 171 of {cite}`Engelking1989`). In the same year Tietze
studied conditions under which ideal elements can be added to a space so that infinite sets have
limit points, in connection with the covering theorem of Borel {cite:p}`Tietze1924`. The
compactification by one point is the subject of [](#sec-one-point-compactification).

Alexandroff worked with Hausdorff spaces, where the two conditions of
{prf:ref}`def-locally-compact-space` are equivalent. For other spaces the books differ. In
Kelley's book a space is locally compact if every point has a compact neighbourhood (Chapter 5
of {cite}`Kelley1975`), Bourbaki and Engelking require moreover a Hausdorff space (Chapter I,
§9, no. 7 of {cite}`Bourbaki1989`; Section 3.3 of {cite}`Engelking1989`), and Willard asks for a
fundamental system of compact neighbourhoods at every point (Section 18 of {cite}`Willard1970`).
The text follows Willard in the name, and uses all four books for the results.
{prf:ref}`prop-locally-compact-r1` and {prf:ref}`prop-compact-neighbourhoods` are stated there
for Hausdorff spaces, or for regular ones, and are proved here for $R_1$ spaces.
{prf:ref}`thm-urysohn-locally-compact` is deduced from Urysohn's lemma for normal spaces, whose
history is in [](#sec-urysohn-tietze).

% formalisation-note

The names of the two notions of local compactness are those of Mathlib. The statements are
formalised in Mathlib, in the files `Topology/Compactness/LocallyCompact.lean`, by Johannes
Hölzl, Mario Carneiro, and Yury Kudryashov, `Topology/Separation/Basic.lean` and
`Topology/Separation/Regular.lean`, by Johannes Hölzl and Mario Carneiro,
`Topology/UrysohnsLemma.lean`, by Yury Kudryashov, and `Topology/ShrinkingLemma.lean`, by Yury
Kudryashov and Reid Barton.
