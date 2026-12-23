(sec-compact-hausdorff-spaces)=
# Compact sets in Hausdorff and regular spaces

In a Hausdorff space, compact sets can be separated by neighbourhoods as points can, and they
are closed ({prf:ref}`thm-compact-sets-hausdorff`). So a compact Hausdorff space is normal
({prf:ref}`thm-compact-normal`), and a continuous map from a compact space to a Hausdorff
space is closed; if it is bijective, it is a homeomorphism
({prf:ref}`thm-compact-to-hausdorff`). In a regular space, a compact set and a disjoint
closed set are separated by neighbourhoods ({prf:ref}`prop-compact-sets-regular`). Part of
this holds in all $R_1$ spaces, with inseparable points in place of equal points
({prf:ref}`prop-compact-sets-r1`).

Compact sets are those of {prf:ref}`def-compact-space`; no separation axiom is part of the
definition. Hausdorff and $R_1$ spaces are in [](#sec-hausdorff-spaces), regular spaces
in [](#sec-regular-spaces), and normal spaces in [](#sec-normal-spaces).

:::{prf:proposition} Compact sets in $R_1$ spaces
:label: prop-compact-sets-r1

Let $X$ be an $R_1$ space and let $K$ and $L$ be compact subsets of $X$.

1. If no point of $K$ is inseparable from a point of $L$, then $K$ and $L$ are separated by
   neighbourhoods. In particular this holds if $K$ and $L$ are disjoint and one of them is closed.
1. The closure $\overline{K}$ is the set of the points of $X$ that are inseparable from a point
   of $K$, and $\overline{K}=\bigcup_{x\in K}\overline{\{x\}}$. Every open set that contains $K$
   contains $\overline{K}$.
1. The closure $\overline{K}$ is compact. A set $S\subseteq X$ is contained in a compact subset
   of $X$ if and only if $\overline{S}$ is compact.

:::

:::{prf:proof}
(1) First let $y\in X$ be a point that is not inseparable from any point of $K$. For every
$x\in K$ there are disjoint open sets $U_x\ni x$ and $V_x\ni y$. Finitely many of the $U_x$ cover
$K$; their union and the intersection of the corresponding $V_x$ are disjoint open sets that
contain $K$ and $y$. Now suppose that no point of $L$ is inseparable from a point of $K$. By the
first case there are, for every $y\in L$, disjoint open sets $U_y\supseteq K$ and $V_y\ni y$.
Finitely many of the $V_y$ cover $L$; their union and the intersection of the corresponding $U_y$
are disjoint open sets that contain $L$ and $K$. If $K$ and $L$ are disjoint and $L$ is closed, a
point that is inseparable from a point of $L$ belongs to $L$
({prf:ref}`prop-inseparable-points`), so it is not in $K$; the case where $K$ is closed is
the same.

(2) Let $y\in\overline{K}$. No open set that contains $y$ is disjoint from $K$, so by the first
case in the proof of (1) the point $y$ is inseparable from a point of $K$. If $y$ is inseparable
from $x\in K$, then $y\in\overline{\{x\}}$, and $\overline{\{x\}}\subseteq\overline{K}$. This
proves both descriptions of $\overline{K}$. If $U$ is open and $K\subseteq U$, then $U$ contains
every point that is inseparable from a point of $K$, so $\overline{K}\subseteq U$.

(3) By (2) every open cover of $K$ is a cover of $\overline{K}$, because the union of its sets is
open, and the same holds for its finite subfamilies. So $\overline{K}$ is compact. If $S\subseteq
K$, then $\overline{S}$ is a closed subset of $\overline{K}$, so it is compact
({prf:ref}`prop-compact-sets`). Conversely $S\subseteq\overline{S}$.
:::

:::{prf:theorem} Compact sets in Hausdorff spaces
:label: thm-compact-sets-hausdorff

Let $X$ be a Hausdorff space.

1. Every two disjoint compact subsets of $X$ are separated by neighbourhoods.
1. Every compact subset of $X$ is closed. In particular the intersection of two compact subsets of
   $X$ is compact.
1. If $K$ and $L$ are compact subsets of $X$, every neighbourhood of $K\cap L$ contains $U\cap V$
   for some neighbourhood $U$ of $K$ and some neighbourhood $V$ of $L$.
1. Let $(K_i)_{i\in I}$ be a nonempty family of compact subsets of $X$ such that for all
   $i,j\in I$ there is $k\in I$ with $K_k\subseteq K_i\cap K_j$. Every neighbourhood of
   $\bigcap_{i\in I}K_i$ contains some $K_i$.

:::

:::{prf:proof}
The space $X$ is an $R_1$ space and a $T_0$ space ({prf:ref}`thm-hausdorff-criteria`), so
inseparable points of $X$ are equal ({prf:ref}`prop-t0-criteria`).

(1) This is the first part of {prf:ref}`prop-compact-sets-r1`.

(2) By {prf:ref}`prop-compact-sets-r1` the closure of a compact set $K$ consists of the
points inseparable from a point of $K$, so it is $K$. The intersection of two compact sets is a
closed subset of a compact set, so it is compact ({prf:ref}`prop-compact-sets`).

(3) Let $W$ be an open set that contains $K\cap L$. The sets $K\setminus W$ and $L$ are compact and
disjoint, so by (1) there are disjoint open sets $U'\supseteq K\setminus W$ and $V\supseteq L$. Put
$U=U'\cup W$. Then $K\subseteq U$ and $U\cap V=W\cap V\subseteq W$.

(4) By (2) the $K_i$ are closed, so this is {prf:ref}`prop-compact-intersections`.
:::

:::{prf:proposition} Compact sets in regular spaces
:label: prop-compact-sets-regular

Let $X$ be a regular space and $K\subseteq X$ a compact set.

1. The set $K$ and every closed set $F\subseteq X$ with $K\cap F=\emptyset$ are separated by
   neighbourhoods.
1. For every open set $U\supseteq K$ there is an open set $V$ with
   $K\subseteq V\subseteq\overline{V}\subseteq U$. So the closed neighbourhoods of $K$ form a
   fundamental system of neighbourhoods of $K$.
1. $\overline{K}=\ker(K)$.

:::

:::{prf:proof}
(1) For every $x\in K$ there are disjoint open sets $U_x\ni x$ and $V_x\supseteq F$. Finitely many
of the $U_x$ cover $K$. Their union and the intersection of the corresponding $V_x$ are disjoint
open sets that contain $K$ and $F$.

(2) By (1) there are disjoint open sets $V\supseteq K$ and $W\supseteq X\setminus U$. The closed set
$X\setminus W$ contains $V$, so $\overline{V}\subseteq X\setminus W\subseteq U$.

(3) The space $X$ is an $R_1$ space ({prf:ref}`prop-regular-hierarchy`), so by
{prf:ref}`prop-compact-sets-r1` every open set that contains $K$ contains $\overline{K}$,
that is, $\overline{K}\subseteq\ker(K)$. Conversely, if $x\notin\overline{K}$, then $\{x\}$ and the
closed set $\overline{K}$ are separated by neighbourhoods, so some open set contains $K$ and not
$x$, and $x\notin\ker(K)$ ({prf:ref}`prop-neighbourhood-kernel`).
:::

:::{prf:theorem} Compact Hausdorff spaces are normal
:label: thm-compact-normal

Every compact Hausdorff space is normal, and therefore a $T_4$ space. More generally, every compact
$R_1$ space is normal.
:::

:::{prf:proof}
Let $X$ be a compact $R_1$ space. Disjoint closed subsets of $X$ are compact
({prf:ref}`prop-compact-sets`), so they are separated by neighbourhoods by
{prf:ref}`prop-compact-sets-r1`. Every Hausdorff space is an $R_1$ space and a $T_1$ space
({prf:ref}`prop-hausdorff-hierarchy`).
:::

By Urysohn's lemma, a compact Hausdorff space is therefore a Tychonoff space
({prf:ref}`cor-normal-completely-regular`).

:::{prf:theorem} Maps from compact spaces to Hausdorff spaces
:label: thm-compact-to-hausdorff

Let $X$ be a compact space, $Y$ a Hausdorff space, and $f\colon X\to Y$ a continuous map.

1. The map $f$ is closed, and $f^{-1}(B)$ is compact for every compact set $B\subseteq Y$.
1. If $f$ is injective, it is a closed embedding; if $f$ is surjective, it is a quotient map; if
   $f$ is bijective, it is a homeomorphism.
1. A Hausdorff topology on the set $X$ that is coarser than the topology of $X$ is equal to it.
1. Let $Z$ be a topological space, $A\subseteq Z$ a set with compact closure, and
   $g\colon Z\to Y$ a map that is continuous on $\overline{A}$. Then
   $g(\overline{A})=\overline{g(A)}$.

:::

:::{prf:proof}
(1) A closed subset of $X$ is compact, so its image is compact ({prf:ref}`prop-compact-sets`)
and therefore closed ({prf:ref}`thm-compact-sets-hausdorff`). A compact set $B\subseteq Y$ is
closed, so $f^{-1}(B)$ is a closed subset of the compact space $X$.

(2) By (1) the map $f$ is continuous and closed, and the assertions are in
{prf:ref}`prop-open-closed-embeddings`, {prf:ref}`prop-quotient-criteria`,
and {prf:ref}`prop-homeomorphism-criteria`.

(3) The identity map from $X$ to the set $X$ with the coarser topology is continuous and bijective
({prf:ref}`prop-continuity-comparison`), so it is a homeomorphism by (2).

(4) The restriction of $g$ to the subspace $\overline{A}$ is continuous
({prf:ref}`prop-subspace-maps`), and $A$ is dense in this subspace
({prf:ref}`prop-subspace-closure`), so $g(\overline{A})\subseteq\overline{g(A)}$ by
{prf:ref}`thm-continuity-criteria`. The set $g(\overline{A})$ is compact, hence closed, and
contains $g(A)$, so it contains $\overline{g(A)}$.
:::

:::{prf:proposition} Decomposition of compact sets
:label: prop-compact-decomposition

Let $X$ be an $R_1$ space, $K\subseteq X$ a compact set, and $U_1,\dots,U_n$ open subsets of $X$ with
$K\subseteq U_1\cup\dots\cup U_n$. Then there are compact sets $K_1,\dots,K_n$ with
$K_i\subseteq U_i$ for every $i$ and $K=K_1\cup\dots\cup K_n$.
:::

:::{prf:proof}
By induction it is enough to treat the case $n=2$; the cases $n\leq1$ are clear. The sets
$K\setminus U_1$ and $K\setminus U_2$ are compact ({prf:ref}`prop-compact-sets`). Let
$x\in K\setminus U_1$ and $y\in K\setminus U_2$. Then $y\in U_1$, because
$K\subseteq U_1\cup U_2$, and $x\notin U_1$, so $x$ and $y$ are not inseparable. By
{prf:ref}`prop-compact-sets-r1` there are disjoint open sets $V_1\supseteq K\setminus U_1$
and $V_2\supseteq K\setminus U_2$. The sets $K_1=K\setminus V_1$ and $K_2=K\setminus V_2$ are
compact, $K_1\subseteq U_1$ and $K_2\subseteq U_2$, and $K_1\cup K_2=K\setminus(V_1\cap V_2)=K$.
:::

:::{prf:proposition} Maps injective near a compact set
:label: prop-injective-near-compact

Let $X$ be a topological space, $Y$ a Hausdorff space, $K\subseteq X$ a compact set, and
$f\colon X\to Y$ a map that is continuous at every point of $K$. If $f$ is injective on $K$, and
every point of $K$ has a neighbourhood on which $f$ is injective, then $f$ is injective on some
neighbourhood of $K$.
:::

:::{prf:proof}
Let $W$ be the set of the $(x,x')\in X\times X$ with $x=x'$ or $f(x)\neq f(x')$. It is a
neighbourhood of every point $(x,x')$ with $x,x'\in K$. If $x=x'$, let $U$ be a neighbourhood of
$x$ on which $f$ is injective; then $U\times U\subseteq W$. If $x\neq x'$, then $f(x)\neq f(x')$,
and these points have disjoint neighbourhoods $V$ and $V'$; then
$f^{-1}(V)\times f^{-1}(V')\subseteq W$, and $f^{-1}(V)$ and $f^{-1}(V')$ are neighbourhoods of $x$
and $x'$. So $W$ is a neighbourhood of $K\times K$, and by {prf:ref}`thm-tube-lemma` there are
open sets $U\supseteq K$ and $U'\supseteq K$ with $U\times U'\subseteq W$. The map $f$ is injective on
$U\cap U'$.
:::

:::{prf:proposition} Compact subsets of dense subspaces
:label: prop-dense-compact-interior

Let $Y$ be a Hausdorff space and $i\colon X\to Y$ an inducing map such that $i(X)$ and
$Y\setminus i(X)$ are dense in $Y$. Then every compact subset of $X$ has empty interior. In
particular every compact set of rational numbers has empty interior in $\mathbb{Q}$.
:::

:::{prf:proof}
Let $K\subseteq X$ be compact and $U\subseteq K$ open in $X$. Then $U=i^{-1}(W)$ for an open set
$W\subseteq Y$, and $W\cap i(X)=i(U)\subseteq i(K)$. Since $W$ is open and $i(X)$ is dense,
$W\subseteq\overline{W\cap i(X)}$ ({prf:ref}`prop-closure`). The set $i(K)$ is compact, hence
closed, so $W\subseteq i(K)\subseteq i(X)$. An open set that does not meet the dense set
$Y\setminus i(X)$ is empty, so $W=\emptyset$ and $U=\emptyset$. For the last assertion take for $i$
the inclusion of $\mathbb{Q}$ in $\mathbb{R}$.
:::

% history

The first theorems on compact sets in general spaces are in the paper of 1921 in which Vietoris
defined compactness. Vietoris proved there, for compact spaces that are regular, that compact
sets are closed and that disjoint closed sets have disjoint neighbourhoods
({cite}`Vietoris1921`; p. 133 of {cite}`Engelking1989`); Reitberger reports that Vietoris
regarded the second as the main result of the paper, and that the proof is the one that Bourbaki
gives (Section 2 of {cite}`Reitberger1997`). Alexandroff and Urysohn, who did not know this
work, proved both statements for compact Hausdorff spaces in their memoir on compact spaces
{cite:p}`AlexandroffUrysohn1929`. The histories of regular and normal spaces are in
[](#sec-regular-spaces) and [](#sec-normal-spaces).

Alexandroff studied the continuous maps of compact spaces in a paper of 1927 and showed that a
continuous map from a compact space to a Hausdorff space is closed, and a homeomorphism if it is
bijective {cite:p}`Alexandroff1927`. The paper relates these maps to decompositions of a space
into closed sets, and also shows that the first assertion fails for spaces that are not
Hausdorff.

The text follows Bourbaki (Chapter I, §9 of {cite}`Bourbaki1989`), Engelking (Section 3.1 of
{cite}`Engelking1989`), and Kelley (Chapter 5 of {cite}`Kelley1975`). In the first two, compact
spaces are Hausdorff spaces by definition. The extension of these results to $R_1$ spaces
replaces equal points by inseparable ones; for the axiom $R_1$ see [](#sec-hausdorff-spaces).

% formalisation-note

The statements on $R_1$ spaces are as in Mathlib. The statements are formalised in Mathlib, in
the files `Topology/Separation/Basic.lean`, `Topology/Separation/Hausdorff.lean`, and
`Topology/Separation/Regular.lean`, by Johannes Hölzl and Mario Carneiro,
`Topology/DenseEmbedding.lean`, by Johannes Hölzl, Mario Carneiro, and Patrick Massot, and
`Topology/Homeomorph/Lemmas.lean`, by Johannes Hölzl, Patrick Massot, Sébastien Gouëzel,
Zhouhang Zhou, and Reid Barton.
