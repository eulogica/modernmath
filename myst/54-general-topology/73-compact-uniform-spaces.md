(sec-compact-uniform-spaces)=
# Compact uniform spaces and uniformisable spaces

This page compares uniformities with topologies. The topology of a uniformity is completely regular, and every
completely regular topology is the topology of a uniformity ({prf:ref}`thm-uniformisable-spaces`). In general there
are several such uniformities, but a compact Hausdorff space has exactly one, whose entourages are the neighbourhoods
of the diagonal ({prf:ref}`thm-compact-uniformity`). By the Heine–Cantor theorem, continuous maps from compact
uniform spaces to uniform spaces are uniformly continuous ({prf:ref}`thm-heine-cantor`). These results rest on a
lemma on open coverings ({prf:ref}`thm-lebesgue-uniform`), which for pseudometric spaces is Lebesgue's covering
lemma ({prf:ref}`thm-lebesgue-number`).

We use the notation $V\circ W$, $V(x)$, and $V(M)$ of {prf:ref}`def-entourage-base`. Compact spaces and uniform
spaces need not be Hausdorff spaces.

:::{prf:theorem} Lebesgue's covering lemma
:label: thm-lebesgue-uniform

Let $X$ be a uniform space, $K\subseteq X$ a compact set, and $(U_i)_{i\in I}$ a family of open subsets of $X$ with
$K\subseteq\bigcup_{i\in I}U_i$. There is an entourage $V$ such that for every $x\in K$ there is $i\in I$ with
$V(x)\subseteq U_i$.
:::

:::{prf:proof}
For $x\in K$ choose $i(x)\in I$ with $x\in U_{i(x)}$ and an entourage $W_x$ with $(W_x\circ W_x)(x)\subseteq U_{i(x)}$
({prf:ref}`prop-uniform-topology` and {prf:ref}`prop-entourage-bases`). The interiors of the sets $W_x(x)$ cover
$K$, so there are $x_1,\dots,x_n\in K$ with $K\subseteq\bigcup_{k=1}^nW_{x_k}(x_k)$. Let $V=\bigcap_{k=1}^nW_{x_k}$.
For $x\in K$ there is $k$ with $x\in W_{x_k}(x_k)$, and $V(x)\subseteq W_{x_k}(W_{x_k}(x_k))\subseteq U_{i(x_k)}$.
:::

:::{prf:proposition} Neighbourhoods of compact sets
:label: prop-compact-thickenings

Let $X$ be a uniform space and $K\subseteq X$ a compact set.

1. The sets $V(K)$ for the entourages $V$ of $X$ form a fundamental system of neighbourhoods of $K$.
1. If $F\subseteq X$ is closed and $K\cap F=\emptyset$, there is an entourage $V$ with $V(K)\cap V(F)=\emptyset$.

:::

:::{prf:proof}
(1) The set $V(K)$ is a neighbourhood of every point of $K$, so it is a neighbourhood of $K$
({prf:ref}`prop-neighbourhoods`). Let $U$ be an open set with $K\subseteq U$. By
{prf:ref}`thm-lebesgue-uniform`, for the family with the one member $U$, there is an entourage $V$ with
$V(x)\subseteq U$ for all $x\in K$, that is, $V(K)\subseteq U$.

(2) By (1) there is an entourage $U$ with $U(K)\subseteq X\setminus F$. Let $V$ be a symmetric entourage with
$V\circ V\subseteq U$ ({prf:ref}`prop-entourage-bases`). If $z\in V(k)\cap V(y)$ with $k\in K$ and $y\in F$,
then $(k,z)$ and $(z,y)$ belong to $V$, so $y\in U(k)$, a contradiction.
:::

:::{prf:definition} Uniformisable space
:label: def-uniformisable-space

A uniformity on a topological space $X$ is *compatible with the topology* of $X$ if this topology is the topology
of the uniformity. The space $X$ is *uniformisable* if there is a uniformity on $X$ that is compatible with its
topology.
:::

:::{prf:theorem} Uniformisable spaces
:label: thm-uniformisable-spaces

A topological space is uniformisable if and only if it is completely regular. In particular, a topological space has a
compatible uniformity and is a $T_0$ space if and only if it is a Tychonoff space.
:::

:::{prf:proof}
Let $X$ be completely regular, and let $C$ be the set of all continuous functions $f\colon X\to[0,1]$. Let
$\mathcal{U}$ be the initial uniformity on $X$ for the functions $f\in C$ and the uniformity of the metric $|s-t|$ on
$[0,1]$. Its topology $\mathcal{T}'$ is the initial topology for the functions $f\in C$
({prf:ref}`prop-initial-uniformity`), so it is coarser than the topology $\mathcal{T}$ of $X$. Let
$U\in\mathcal{T}$ and $x\in U$. There is $f\in C$ with $f(x)=0$ and $f(y)=1$ for all $y\in X\setminus U$. The set
$\{y:f(y)<\frac12\}$ belongs to $\mathcal{T}'$, contains $x$, and is contained in $U$. So $U\in\mathcal{T}'$, and
$\mathcal{T}'=\mathcal{T}$.

Conversely, let $X$ carry the topology of a uniformity $\mathcal{U}$, let $F\subseteq X$ be closed, and
$x\in X\setminus F$. There is $V_0\in\mathcal{U}$ with $V_0(x)\cap F=\emptyset$
({prf:ref}`prop-uniform-topology`). By {prf:ref}`prop-entourage-bases` there are symmetric entourages
$V_1,V_2,\dots$ in $\mathcal{U}$ with $V_{n+1}\circ V_{n+1}\subseteq V_n$ for all $n\ge0$. The sets $V_n$ with $n\ge1$
are decreasing, so they form a fundamental system of entourages of a uniformity $\mathcal{U}'\subseteq\mathcal{U}$. By
{prf:ref}`thm-metrizable-uniformity` it is the uniformity of a pseudometric $d$ on $X$. The topology of $X$ is
finer than the topology of $d$ ({prf:ref}`prop-initial-uniformity`(4)), so the function $y\mapsto d(x,y)$ on
$X$ is continuous ({prf:ref}`prop-distance-function`). There is $\varepsilon>0$ with
$\{(a,b):d(a,b)<\varepsilon\}\subseteq V_1\subseteq V_0$. The function $f(y)=\min(1,\frac1\varepsilon d(x,y))$ is
continuous, $f(x)=0$, and if $y\in F$, then $y\notin V_0(x)$, so $d(x,y)\ge\varepsilon$ and $f(y)=1$. So $X$ is
completely regular.

The last claim follows, since a Tychonoff space is a completely regular $T_0$ space.
:::

:::{prf:theorem} Uniformity of a compact space
:label: thm-compact-uniformity

Let $X$ be a compact space.

1. If a uniformity on $X$ is compatible with the topology, its entourages are the neighbourhoods of the diagonal in
   $X\times X$. So there is at most one such uniformity, and with it $X$ is complete and totally bounded.
1. If $X$ is an $R_1$ space, for example a Hausdorff space, the neighbourhoods of the diagonal are the entourages
   of a uniformity that is compatible with the topology.

So a compact Hausdorff space has exactly one compatible uniformity.
:::

:::{prf:proof}
(1) Every entourage is a neighbourhood of the diagonal ({prf:ref}`prop-uniform-topology`). Let $W$ be a
neighbourhood of the diagonal. For every $x\in X$ there is an open set $O_x$ with $x\in O_x$ and
$O_x\times O_x\subseteq W$. By {prf:ref}`thm-lebesgue-uniform` there is an entourage $V$ such that every set $V(y)$
is contained in some $O_x$. If $(y,z)\in V$, then $y,z\in V(y)\subseteq O_x$ for some $x$, so $(y,z)\in W$. Hence
$V\subseteq W$, and $W$ is an entourage. The space $X$ is complete and totally bounded by
{prf:ref}`thm-compact-uniform`.

(2) Closed subsets of $X$ are compact ({prf:ref}`prop-compact-sets`), so disjoint closed subsets of $X$ are
separated by neighbourhoods ({prf:ref}`prop-compact-sets-r1`), that is, $X$ is normal. As $X$ is an $R_1$
space, it is an $R_0$ space ({prf:ref}`prop-hausdorff-hierarchy`), so it is completely regular
({prf:ref}`cor-normal-completely-regular`). By {prf:ref}`thm-uniformisable-spaces` there is a compatible
uniformity, and its entourages are the neighbourhoods of the diagonal by (1).
:::

:::{prf:theorem} Heine–Cantor theorem
:label: thm-heine-cantor

Let $X$ and $Y$ be uniform spaces.

1. If $X$ is compact, every continuous map $f\colon X\to Y$ is uniformly continuous.
1. Let $K\subseteq X$ be compact and let $f\colon X\to Y$ be a map that is continuous at every point of $K$. For
   every entourage $V'$ of $Y$ there is an entourage $V$ of $X$ with $(f(x),f(y))\in V'$ for all $x\in K$ and
   $y\in V(x)$.
1. Let $X$ be compact, $A\subseteq X$ dense, and $Y$ a complete Hausdorff space. A map $f\colon A\to Y$ is the
   restriction of a continuous map $X\to Y$ if and only if it is uniformly continuous for the uniformity induced on $A$.

:::

:::{prf:proof}
(2) Let $W'$ be a symmetric entourage of $Y$ with $W'\circ W'\subseteq V'$. As $f$ is continuous at the points of $K$,
every point $x\in K$ has an open neighbourhood $O_x$ with $f(O_x)\subseteq W'(f(x))$. By
{prf:ref}`thm-lebesgue-uniform` there is an entourage $V$ of $X$ such that for every $x\in K$ there is $p\in K$
with $V(x)\subseteq O_p$. For $x\in K$ and $y\in V(x)$ we have $x,y\in O_p$ for such a point $p$, so $(f(x),f(p))$ and
$(f(p),f(y))$ belong to $W'$, and $(f(x),f(y))\in V'$.

(1) is the case $K=X$ of (2).

(3) If $f$ is the restriction of a continuous map, which is uniformly continuous by (1), then $f$ is uniformly
continuous. The converse is {prf:ref}`thm-uniform-space-extension` for the inclusion $A\to X$.
:::

:::{prf:proposition} Uniform continuity and compact sets
:label: prop-uniform-continuity-compact

Let $X$ and $Y$ be uniform spaces.

1. Let $f\colon X\to Y$ be a continuous map and $y\in Y$ a point such that for every neighbourhood $U$ of $y$ there
   is a compact set $K\subseteq X$ with $f(X\setminus K)\subseteq U$. Then $f$ is uniformly continuous.
1. Every continuous function $f\colon X\to\mathbb{R}$ with compact support is uniformly continuous.
1. Let $T$ and $K$ be topological spaces, let $K$ be compact, and let $f\colon T\times K\to Y$ be a continuous map.
   For every $t_0\in T$ and every entourage $V$ of $Y$ there is a neighbourhood $U$ of $t_0$ with
   $(f(t_0,x),f(t,x))\in V$ for all $t\in U$ and $x\in K$.

:::

:::{prf:proof}
(1) Let $V$ be a symmetric entourage of $Y$ and $W$ a symmetric entourage with $W\circ W\subseteq V$. Let
$K\subseteq X$ be a compact set with $f(X\setminus K)\subseteq W(y)$. By {prf:ref}`thm-heine-cantor`(2) there is a
symmetric entourage $U$ of $X$ with $(f(x),f(z))\in V$ for all $x\in K$ and $z\in U(x)$. Let $(x,z)\in U$. If
$x\in K$, then $(f(x),f(z))\in V$. If $z\in K$, the same holds because $U$ and $V$ are symmetric. If neither $x$ nor
$z$ belongs to $K$, then $f(x)$ and $f(z)$ belong to $W(y)$, so $(f(x),f(z))\in W\circ W\subseteq V$. As the symmetric
entourages form a fundamental system of entourages, $f$ is uniformly continuous.

(2) This is (1) for $y=0$, because $f$ is $0$ outside the support.

(3) Let $V_0$ be an open entourage of $Y$ with $V_0\subseteq V$ ({prf:ref}`prop-uniform-topology`). The map
$(t,x)\mapsto(f(t_0,x),f(t,x))$ from $T\times K$ to $Y\times Y$ is continuous. The inverse image of $V_0$ is open and
contains $\{t_0\}\times K$. By {prf:ref}`thm-tube-lemma` it contains $U\times K$ for some neighbourhood $U$ of
$t_0$.
:::

% history

According to Bourbaki, Heine was the first to define uniform continuity for functions of real
variables, in work inspired by the ideas of Weierstrass and Cantor (Historical Note to Chapter II,
p. 217 of {cite}`Bourbaki1989`). In 1872 Heine proved that a continuous function on a closed
bounded interval is uniformly continuous (Part B, §3, Lehrsatz 6, p. 188 of {cite}`Heine1872`).
The proof can also serve, with some modifications, to show that such an interval is compact
(Historical Note to Chapter II, p. 217 of {cite}`Bourbaki1989`). Lebesgue's covering lemma goes
back to a paper of 1921 {cite:p}`Lebesgue1921`, and its history is in
[](#sec-compact-metric-spaces).

The results on uniform spaces are due to Weil. A note of 1936 announced that a compact Hausdorff
space has exactly one uniformity that induces its topology, and that the topology of a Hausdorff
uniform space is a Tychonoff topology, and called the converse of the second statement evident
(pp. 1003–1004 of {cite}`Weil1936`). The memoir of 1937 contains the proofs. The proof that
these topologies are completely regular extends an unpublished argument of Pontryagin for
topological groups (notes to Sections 8.1 and 8.3 of {cite}`Engelking1989`).

The text follows Bourbaki (Chapter II, §4 of {cite}`Bourbaki1989`), Kelley (Chapter 6 of
{cite}`Kelley1975`), and Engelking (Chapter 8 of {cite}`Engelking1989`). The first and the last
treat compact Hausdorff spaces, and Kelley treats compact regular spaces, which are the compact
$R_1$ spaces of {prf:ref}`thm-compact-uniformity`(2) (Chapter 6, Theorems 29 and 30 of
{cite}`Kelley1975`).

% formalisation-note

Most of the statements are formalised in Mathlib, in the files `Basic.lean` and `Compact.lean` (by Johannes Hölzl, Mario
Carneiro, and Patrick Massot), `HeineCantor.lean` and `OfCompactT2.lean` (by Patrick Massot and Yury Kudryashov), and
`Uniformizable.lean` (by Aaron Liu) of the folder `Topology/UniformSpace`.
