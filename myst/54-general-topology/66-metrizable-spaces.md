(sec-metrizable-spaces)=
# Metrizable spaces

A topological space is metrizable if its topology comes from a metric ({prf:ref}`def-metrizable-space`). This page collects the topological properties of such spaces ({prf:ref}`prop-metrizable-spaces`) and the operations under which they are stable
({prf:ref}`prop-metrizable-permanence`). It contains two metrisation theorems. A uniformity comes from a pseudometric if and only if it has a countable fundamental system of entourages ({prf:ref}`thm-metrizable-uniformity`), and a second countable space is metrizable if and only if it is a $T_3$ space,
which is Urysohn's metrisation theorem ({prf:ref}`thm-urysohn-metrization`). For compact Hausdorff spaces, metrizable and second countable mean the same ({prf:ref}`thm-compact-metrizable`).

Most results are stated for pseudometrics, and those for metrics follow with the $T_0$ axiom. Spaces that are metrizable by a complete metric are treated in [](#sec-completely-metrizable-spaces).

:::{prf:definition} Metrizable space, pseudometrizable space
:label: def-metrizable-space

Let $X$ be a topological space. A pseudometric or metric on $X$ is *compatible* with the topology of $X$ if its topology ({prf:ref}`def-metric-topology`) is the topology of $X$. The space $X$ is *pseudometrizable* if there is a compatible pseudometric on $X$, and *metrizable* if there is a compatible metric on $X$.
:::

:::{prf:proposition} Properties of pseudometrizable spaces
:label: prop-metrizable-spaces

Let $X$ be a topological space.

1. $X$ is metrizable if and only if it is a pseudometrizable $T_0$ space, and then every
   compatible pseudometric on $X$ is a metric. In particular metrizable spaces are Hausdorff
   spaces.
1. $X$ is pseudometrizable if and only if its separation quotient is metrizable.
1. If $X$ is pseudometrizable, it is first countable, regular, perfectly normal, and paracompact.
1. If $X$ is pseudometrizable, a subset of $X$ is compact if and only if it is sequentially
   compact. In particular $X$ is a compact space if and only if every sequence in $X$ has a
   convergent subsequence.

:::

:::{prf:proof}
(1) is {prf:ref}`thm-metric-perfectly-normal`(2).

(2) If $d$ is a compatible pseudometric on $X$, the separation quotient $X_0$ has a compatible metric by {prf:ref}`prop-metric-identification`. Conversely the canonical map $X\to X_0$ is inducing ({prf:ref}`thm-separation-quotient`(1)), and so a compatible metric on $X_0$ gives a
compatible pseudometric on $X$ ({prf:ref}`prop-induced-pseudometric`(2)).

(3) The space is first countable by {prf:ref}`prop-metric-balls`(2), perfectly normal by {prf:ref}`thm-metric-perfectly-normal`(1), and paracompact by {prf:ref}`thm-stone-paracompact`. It is regular, because the closed balls about a point are closed neighbourhoods that form a fundamental system of
neighbourhoods ({prf:ref}`prop-metric-balls`(2) and (3)).

(4) is contained in {prf:ref}`thm-compact-metric-spaces`.
:::

:::{prf:proposition} Permanence of metrizability
:label: prop-metrizable-permanence

Let $X$ be a topological space.

1. If there is an inducing map from $X$ to a pseudometrizable space, then $X$ is
   pseudometrizable. If there is an embedding of $X$ into a metrizable space, then $X$ is
   metrizable. In particular subspaces of pseudometrizable spaces, or of metrizable spaces,
   are pseudometrizable, or metrizable.
1. The product of a countable family of pseudometrizable spaces is pseudometrizable, and the
   product of a countable family of metrizable spaces is metrizable.
1. The sum of a family of pseudometrizable spaces is pseudometrizable, and the sum of a family of
   metrizable spaces is metrizable.

:::

:::{prf:proof}
(1) follows from {prf:ref}`prop-induced-pseudometric`.

(2) For metrizable spaces this is {prf:ref}`prop-countable-product-metric`(2). Let $(X_i)_{i\in I}$ be a countable family of pseudometrizable spaces, and let $\pi_i\colon X_i\to Y_i$ be their separation quotients. The spaces $Y_i$ are metrizable by {prf:ref}`prop-metric-identification`, and
the maps $\pi_i$ are inducing ({prf:ref}`thm-separation-quotient`(1)). The topology of $\prod_iX_i$ is the coarsest one for which all the projections to the spaces $X_i$ are continuous. As $\pi_i$ is inducing, it is also the coarsest one for which all the maps $x\mapsto\pi_i(x_i)$ are continuous
({prf:ref}`prop-initial-topologies`). So the map $\prod_iX_i\to\prod_iY_i$ with components $\pi_i$ is inducing, and the claim follows from (1).

(3) Let $(X_i)_{i\in I}$ be a family of spaces with compatible pseudometrics $d_i$. By {prf:ref}`prop-extended-pseudometrics`(3) the topology of the sum is the topology of an extended pseudometric $d$, and by part (1) of the same proposition it is also the topology of the pseudometric
$\min(1,d)$. If all the $d_i$ are metrics, $\min(1,d)$ is a metric.
:::

:::{prf:lemma} Pseudometrics from chains
:label: lem-chain-pseudometric

Let $X$ be a set and $r\colon X\times X\to[0,\infty)$ a map with $r(x,x)=0$ and $r(x,y)=r(y,x)$ for all $x,y\in X$. For $x,y\in X$ let $d(x,y)$ be the infimum of the sums
$$
r(x_0,x_1)+r(x_1,x_2)+\dots+r(x_{n-1},x_n)
$$
over all $n\ge1$ and all finite sequences $x_0,\dots,x_n$ in $X$ with $x_0=x$ and $x_n=y$.

1. The map $d$ is a pseudometric on $X$, and $d(x,y)\le r(x,y)$ for all $x,y\in X$.
1. Suppose that $r(w,z)\le2\max\bigl(r(w,x),r(x,y),r(y,z)\bigr)$ for all $w,x,y,z\in X$. Then $r(x,y)\le2d(x,y)$ for all $x,y\in X$.

:::

:::{prf:proof}
(1) The sequence $x,y$ gives $d(x,y)\le r(x,y)$, and so $d(x,x)=0$. A sequence from $x$ to $y$, read backwards, is a sequence from $y$ to $x$ with the same sum. A sequence from $x$ to $y$ and one from $y$ to $z$ give together a sequence from $x$ to $z$, whose sum is the sum of the two sums. So $d$ is symmetric and
the triangle inequality holds.

(2) Let $x_0,\dots,x_n$ be a finite sequence in $X$ with $n\ge1$, put $a_i=r(x_i,x_{i+1})$, and $S=a_0+\dots+a_{n-1}$. We show that $r(x_0,x_n)\le2S$ by induction on $n$. This is clear for $n=1$. Let $n\ge2$, and let $m$ be the largest number in $\{0,\dots,n-1\}$ with $a_0+\dots+a_{m-1}\le\frac12S$. The number
$m=0$ has this property, because the empty sum is $0$. If $m<n-1$, then $a_0+\dots+a_m>\frac12S$, and hence $a_{m+1}+\dots+a_{n-1}<\frac12S$. If $m=n-1$, the last sum is empty. By the induction hypothesis $r(x_0,x_m)\le S$ and $r(x_{m+1},x_n)\le S$; if $m=0$, or if $m=n-1$, one of the two numbers is $0$. Moreover
$r(x_m,x_{m+1})=a_m\le S$. The assumption gives $r(x_0,x_n)\le2S$.
:::

:::{prf:theorem} Metrisation of uniformities
:label: thm-metrizable-uniformity

Let $X$ be a set.

1. A uniformity on $X$ is the uniformity of a pseudometric ({prf:ref}`prop-metric-balls`(5))
   if and only if it has a countable fundamental system of entourages, that is, a sequence
   of entourages $V_1,V_2,\dots$ such that every entourage contains some $V_n$. If moreover
   the topology of the uniformity is $T_0$, every such pseudometric is a metric.
1. A topology on $X$ is pseudometrizable if and only if it is the topology of a uniformity on $X$
   with a countable fundamental system of entourages. It is metrizable if and only if moreover it
   is a $T_0$ topology.

:::

:::{prf:proof}
(1) The uniformity of a pseudometric $d$ has the fundamental system of the entourages $\{d<\frac1n\}$ with $n\ge1$. Conversely, let $V_1,V_2,\dots$ be a fundamental system of entourages of a uniformity on $X$. Put $U_0=X\times X$, and choose symmetric entourages $U_1,U_2,\dots$ with
$$
U_n\circ U_n\circ U_n\subseteq U_{n-1}\qquad\text{and}\qquad U_n\subseteq V_n
$$
for all $n\ge1$. As every $U_n$ contains the diagonal, $U_n\subseteq U_{n-1}$. For $x,y\in X$ let $r(x,y)$ be the infimum of the numbers $2^{-n}$ with $(x,y)\in U_n$. Then $r(x,y)\le2^{-n}$ if and only if $(x,y)\in U_n$. The map $r$ is symmetric, and $r(x,x)=0$.

Let $w,x,y,z\in X$ and let $t$ be the maximum of $r(w,x)$, $r(x,y)$, and $r(y,z)$. If $t=2^{-n}$ with $n\ge1$, the three pairs lie in $U_n$. So $(w,z)\in U_{n-1}$ and $r(w,z)\le2t$. If $t=0$, the same argument for all $n$ gives $r(w,z)=0$. If $t=1$, then $r(w,z)\le1\le2t$. By {prf:ref}`lem-chain-pseudometric` there is a
pseudometric $d$ on $X$ with $\frac12r\le d\le r$. Hence
$$
\{d<2^{-n-1}\}\subseteq U_n\subseteq\{d\le2^{-n}\}
$$
for all $n$, and the uniformity of $d$ is the given one. If the topology is $T_0$, then $d$ is a metric by {prf:ref}`prop-metrizable-spaces`(1).

(2) The topology of a pseudometric is the topology of its uniformity ({prf:ref}`prop-metric-balls`(5)). So the first claim follows from (1), and the second one from {prf:ref}`prop-metrizable-spaces`(1).
:::

The same construction gives left-invariant metrics on
topological groups ({prf:ref}`thm-birkhoff-kakutani`).

:::{prf:proposition} Separable subsets of pseudometrizable spaces
:label: prop-separable-pseudometrizable

Let $X$ be a pseudometrizable space and $A\subseteq X$.

1. The following are equivalent: the set $A$ is separable; $A$ has a countable subset that
   is dense in $A$; the subspace $A$ is second countable; the subspace $A$ is a Lindelöf
   space. In particular $X$ is separable if and only if it is second countable, and if and
   only if it is a Lindelöf space.
1. If $A$ is compact, or $\sigma$-compact, then $A$ is separable.
1. If $f\colon Y\to X$ is an inducing map and $A$ is separable, then $f^{-1}(A)$ is separable.
1. If $A$ is separable and $f$ is a continuous map of the subspace $A$ to a topological space $Y$,
   then $f(A)$ is separable.

:::

:::{prf:proof}
(1) A compatible pseudometric on $X$ gives a compatible pseudometric on the subspace $A$ ({prf:ref}`prop-induced-pseudometric`(2)). So the claim is contained in {prf:ref}`thm-separable-metric-spaces`.

(2) A $\sigma$-compact set is Lindelöf ({prf:ref}`prop-sigma-compact-sets`(5)).

(3) The map $f^{-1}(A)\to A$ given by $f$ is inducing, and $A$ is second countable by (1). So the subspace $f^{-1}(A)$ is second countable ({prf:ref}`prop-second-countable`(3)), and hence separable.

(4) The subspace $A$ is separable by (1), and so is its continuous image $f(A)$ ({prf:ref}`prop-separable-spaces`(2)). A separable subspace is a separable set ({prf:ref}`prop-separable-sets`(1)).
:::

The *Hilbert cube* is the product $[0,1]^{\mathbb{N}}$. Let $\ell^\infty$ be the space of all bounded sequences of real numbers with the metric $d(s,t)=\sup_n|s_n-t_n|$.

:::{prf:theorem} Urysohn's metrisation theorem
:label: thm-urysohn-metrization

Let $X$ be a second countable topological space.

1. $X$ is pseudometrizable if and only if it is regular. In this case there are inducing maps
   $X\to[0,1]^{\mathbb{N}}$ and $X\to\ell^\infty$.
1. $X$ is metrizable if and only if it is a $T_3$ space. In this case there are embeddings
   $X\to[0,1]^{\mathbb{N}}$ and $X\to\ell^\infty$.

As every regular second countable Hausdorff space is normal, a second countable Hausdorff space is metrizable if and only if it is normal.
:::

:::{prf:proof}
Pseudometrizable spaces are regular, and metrizable spaces are $T_3$ spaces, by {prf:ref}`prop-metrizable-spaces`. Let now $X$ be regular. Then $X$ is normal by {prf:ref}`thm-regular-lindelof-normal`(2). Let $\mathcal{B}$ be a countable base of $X$, and let $(U_n,V_n)_{n\in\mathbb{N}}$ be a sequence in which every pair
$(U,V)$ of sets of $\mathcal{B}$ with $\overline{U}\subseteq V$ occurs; if there is no such pair, then $X$ is empty and the claims are clear. By Urysohn's lemma ({prf:ref}`thm-urysohn-lemma`) there are continuous functions $f_n\colon X\to[0,1]$ with $f_n=0$ on $\overline{U_n}$ and $f_n=1$ on $X\setminus V_n$.

Let $f\colon X\to[0,1]^{\mathbb{N}}$ be the map $x\mapsto(f_n(x))_n$, and $g\colon X\to\ell^\infty$ the map $x\mapsto(2^{-n}f_n(x))_n$. The map $f$ is continuous. The map $g$ is continuous too: for $x\in X$ and $N\in\mathbb{N}$ the points $y$ with $|f_n(y)-f_n(x)|\le2^{-N}$ for all $n<N$ form a neighbourhood of $x$, and for them
$d(g(x),g(y))\le2^{-N}$. To show that $f$ and $g$ are inducing, let $W\subseteq X$ be open and $x\in W$. There is $V\in\mathcal{B}$ with $x\in V\subseteq W$, and by {prf:ref}`prop-regular-bases` there is $U\in\mathcal{B}$ with $x\in U$ and $\overline{U}\subseteq V$. Let $(U,V)=(U_n,V_n)$. Then $f_n(x)=0$, and
$f_n(y)<1$ implies $y\in V\subseteq W$. The sets $\{t:t_n<1\}\subseteq[0,1]^{\mathbb{N}}$ and $\{s:s_n<2^{-n}\}\subseteq\ell^\infty$ are open, they contain $f(x)$ and $g(x)$, and their inverse images under $f$ and $g$ are contained in $W$.

The spaces $[0,1]^{\mathbb{N}}$ and $\ell^\infty$ are metrizable, so $X$ is pseudometrizable by {prf:ref}`prop-metrizable-permanence`(1). If $X$ is a $T_3$ space, it is a $T_0$ space. Then $f$ and $g$ are injective, because two points with the same image under an inducing map are inseparable. So they are embeddings, and $X$ is metrizable.
:::

:::{prf:theorem} Compact metrizable spaces
:label: thm-compact-metrizable

1. For a compact Hausdorff space $X$ the following are equivalent:
   - (a) $X$ is metrizable;
   - (b) $X$ is second countable;
   - (c) there is a countable set of continuous functions $X\to[0,1]$ such that for any two different points $x,y\in X$ one of them has different values at $x$ and $y$;
   - (d) $X$ is homeomorphic to a closed subspace of the Hilbert cube.

1. Let $f\colon X\to Y$ be a continuous surjective map of a compact metrizable space $X$ onto a
   Hausdorff space $Y$. Then $Y$ is compact and metrizable.

:::

:::{prf:proof}
(1) If $X$ is metrizable, it is second countable by {prf:ref}`thm-compact-metric-spaces`. If $X$ is second countable, it is a $T_3$ space ({prf:ref}`thm-compact-normal`), and by {prf:ref}`thm-urysohn-metrization`(2) there is an embedding of $X$ into the Hilbert cube. Its image is compact
({prf:ref}`prop-compact-sets`(3)) and therefore closed ({prf:ref}`thm-compact-sets-hausdorff`). If $X$ is a subspace of the Hilbert cube, the coordinates are functions as in (c). Finally (c) implies (a) by {prf:ref}`prop-separating-embedding`(2).

(2) The space $Y$ is compact by {prf:ref}`prop-compact-sets`(3), and $f$ is closed by {prf:ref}`thm-compact-to-hausdorff`(1). By (1) there is a countable base $\mathcal{B}$ of $X$, and we may assume that finite unions of sets of $\mathcal{B}$ belong to $\mathcal{B}$. For $V\in\mathcal{B}$ the set $V^*=Y\setminus f(X\setminus V)$ is open,
and $V^*\subseteq f(V)$. We show that the sets $V^*$ form a base of $Y$. Let $W\subseteq Y$ be open and $y\in W$. The set $f^{-1}(y)$ is closed in $X$ and therefore compact. It is covered by finitely many sets of $\mathcal{B}$ that are contained in $f^{-1}(W)$, and so there is $V\in\mathcal{B}$ with
$f^{-1}(y)\subseteq V\subseteq f^{-1}(W)$. Then $y\in V^*\subseteq f(V)\subseteq W$. So $Y$ is second countable, and metrizable by (1).
:::

The nonempty spaces in (2) are the continuous images of the Cantor space in Hausdorff spaces ({prf:ref}`cor-images-of-cantor-space`).

:::{prf:example}
:label: ex-metrizable-spaces

1. A discrete space is metrizable, with $d(x,y)=1$ for $x\ne y$. An indiscrete space is
   pseudometrizable, with $d=0$. It is metrizable only if it has at most one point.
1. The spaces $[0,\infty]$ and $[-\infty,\infty]$ are metrizable, because they are homeomorphic to
   $[0,1]$.
1. If $I$ is uncountable, the compact Hausdorff space $\{0,1\}^I$ is not metrizable. In fact it is
   not first countable. A neighbourhood of a point $x$ contains all points $y$ with $y_i=x_i$ for
   all $i$ in a certain finite set. So for a sequence of neighbourhoods of $x$ there is a
   countable set $J\subseteq I$ such that all points $y$
   with $y_i=x_i$ for $i\in J$ belong to every neighbourhood of the sequence. If
   $j\in I\setminus J$, the neighbourhood $\{y:y_j=x_j\}$ of $x$ contains none of them.
1. The *Sorgenfrey line* is the set $\mathbb{R}$ with the topology that has the intervals
   $[a,b)$ as a base. It is first countable, and the rational numbers are dense in it. It is
   not second countable: if $\mathcal{B}$ is a base, for every $x\in\mathbb{R}$ there is
   $U_x\in\mathcal{B}$ with $x\in U_x\subseteq[x,x+1)$, and $U_x\ne U_y$ for $x\ne y$
   because $x=\min U_x$. So by {prf:ref}`prop-separable-pseudometrizable`(1) it is not
   pseudometrizable.

:::

% history

In 1906 Fréchet introduced the spaces in which the distance of two points is defined
{cite:p}`Frechet1906`, and Hausdorff treated them in 1914 as a special case of the topological
spaces defined there {cite:p}`Hausdorff1914`. When a topology comes from a metric is a question
of the years that followed. Chittenden showed in 1917 that a symmetric function of two points
that satisfies a weaker condition in the place of the triangle inequality can be replaced by a
metric with the same convergent sequences (nos. 1 and 2, p. 161 of {cite}`Chittenden1917`); for
a long time this theorem was the usual first step in proofs of metrisation theorems (pp.
335–336 of {cite}`Engelking1989`). In 1919 Chittenden and Pitcher gave a topological
characterisation of the compact metrizable spaces {cite:p}`ChittendenPitcher1919`, and in 1923
Alexandroff and Urysohn gave a necessary and sufficient condition for metrizability in a note
in the *Comptes Rendus* (notes to Section 8.1 of {cite}`Engelking1989`).

Urysohn found much simpler conditions for spaces with a countable base. The first, of 1924, is
that a compact Hausdorff space is metrizable if and only if it is second countable, the
equivalence of (a) and (b) in {prf:ref}`thm-compact-metrizable` (p. 275 of {cite}`Urysohn1924`).
The theorem that every normal second countable space is metrizable was presented by Urysohn in
Moscow and in Göttingen in 1924. It appeared in 1925, after Urysohn's death, in a paper of which
Alexandroff wrote all but the first section {cite:p}`Urysohn1925a`. The paper ends with the
question whether regularity is enough. Tychonoff answered it by showing that every regular space
with a countable base is normal {cite:p}`Tychonoff1926`, and this gives the form of
{prf:ref}`thm-urysohn-metrization`. Alexandroff proved in 1927 that the Hausdorff continuous
images of compact metric spaces are compact and metrizable (Satz VI, p. 562 of
{cite}`Alexandroff1927`).

{prf:ref}`thm-metrizable-uniformity` joins this development to the uniform spaces, which Weil
introduced in 1937 (notes to Section 35, p. 316 of {cite}`Willard1970`). According to Kelley,
its second part goes back to the note of Alexandroff and Urysohn; the uniform form was first
proved by Chittenden, with proofs simplified by A. H. Frink {cite:p}`Frink1937` and by
Aronszajn; and the first part appears in the present form first in Weil's monograph (Chapter
6, Note 14 of {cite}`Kelley1975`). Frink defines the metric by the infimum of
{prf:ref}`lem-chain-pseudometric`, for a condition on three points in the place of four and
with the constant $4$ in the place of $2$ (Section 2 of {cite}`Frink1937`). Birkhoff
{cite:p}`Birkhoff1936` and Kakutani {cite:p}`Kakutani1936` proved the corresponding theorem
for topological groups in 1936, and its history is in [](#sec-polish-groups).

The text follows Kelley (Chapters 4 and 6 of {cite}`Kelley1975`) for pseudometrics and
uniformities, with the construction of {prf:ref}`lem-chain-pseudometric`, and Engelking (Chapter
4 of {cite}`Engelking1989`) for the operations on metrizable spaces. For Urysohn's theorem see
also the book of Kechris (Theorem 1.1 of {cite}`Kechris1995`). The line with the half-open
intervals of {prf:ref}`ex-metrizable-spaces` is described by Alexandroff and Urysohn in a memoir
of 1929 {cite:p}`AlexandroffUrysohn1929`, and became well known as a counterexample after a
paper of Sorgenfrey of 1947 ({cite}`Sorgenfrey1947`; p. 23 of {cite}`Engelking1989`).

% formalisation-note

Most of the statements are formalised in Mathlib, in the files `Basic.lean`, `Uniformity.lean`, and `Urysohn.lean` of the folder `Topology/Metrizable`, by Yury Kudryashov, and `Topology/Sequences.lean`, by Jan-David Salchow, Patrick Massot, and Yury Kudryashov. Of {prf:ref}`thm-compact-metrizable` Mathlib has one implication, in `Topology/MetricSpace/PiNat.lean`, by Sébastien Gouëzel.
