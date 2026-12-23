(sec-dense-embeddings)=
# Dense embeddings and extension by continuity

This section treats the embeddings of a space onto a dense subspace of another space and
the extension of maps from a dense subspace to the whole space. A map from a dense subset
$A$ of $X$ to a $T_3$ space extends to a continuous map on $X$ if and only if it has a limit
relative to $A$ at every point of $X$, and the extension is then unique
({prf:ref}`thm-extension-by-continuity`).

Regular spaces need not be Hausdorff spaces, and the regular spaces that are Hausdorff are
the $T_3$ spaces ({prf:ref}`def-regular-space` and
{prf:ref}`prop-regular-hierarchy`); elsewhere the word regular is often reserved for the
$T_3$ spaces.

:::{prf:definition} Dense inducing map, dense embedding
:label: def-dense-embedding

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a map. The map $f$ is
*dense inducing* if it is inducing and $f(X)$ is dense in $Y$. It is a *dense
embedding* if it is an embedding and $f(X)$ is dense in $Y$, that is, if it is dense
inducing and injective.
:::

:::{prf:proposition} Dense embeddings
:label: prop-dense-embeddings

Let $X$, $Y$, $Z$, and $W$ be topological spaces and $f\colon X\to Y$ a map.

1. The inclusion of a dense subspace of $X$ in $X$ is a dense embedding; in particular
   the identity of $X$ is a dense embedding.
1. The map $f$ is dense inducing if and only if it is continuous, $f(X)$ is dense in $Y$,
   and for every $x\in X$ and every neighbourhood $V$ of $x$ there is a neighbourhood $U$ of
   $f(x)$ with $f^{-1}(U)\subseteq V$.
1. If $f$ is dense inducing and $A\subseteq X$, then $f(A)$ is dense in $Y$ if and only if
   $A$ is dense in $X$.
1. If $f$ and $g\colon Z\to W$ are dense inducing, or dense embeddings, then so is the map
   $(x,z)\mapsto(f(x),g(z))$ from $X\times Z$ to $Y\times W$.
1. If $f$ is dense inducing and $X$ is separable, then $Y$ is separable.
1. If $f$ is a dense embedding and $A\subseteq X$, the map $x\mapsto f(x)$ from the
   subspace $A$ to the subspace $\overline{f(A)}$ of $Y$ is a dense embedding.

:::

:::{prf:proof}
(1) The inclusion of a subspace is an embedding ({prf:ref}`prop-embeddings`), and its
image is the subspace.

(2) By {prf:ref}`prop-embeddings`, $f$ is inducing if and only if, for every
$x\in X$, a set $V\subseteq X$ is a neighbourhood of $x$ exactly when it contains $f^{-1}(U)$
for a neighbourhood $U$ of $f(x)$. If this holds, $f$ is continuous. Conversely, if $f$ is
continuous, every set that contains $f^{-1}(U)$ for a neighbourhood $U$ of $f(x)$ is a
neighbourhood of $x$, so only the condition in (2) is left.

(3) By {prf:ref}`prop-embeddings`, $\overline{A}=f^{-1}\bigl(\overline{f(A)}\bigr)$. If
$f(A)$ is dense, then $\overline{A}=f^{-1}(Y)=X$. If $A$ is dense, then
$f(X)\subseteq\overline{f(A)}$, so $Y=\overline{f(X)}\subseteq\overline{f(A)}$.

(4) The product map is inducing by {prf:ref}`prop-product-subspaces`, and it is
injective if $f$ and $g$ are. Its image $f(X)\times g(Z)$ is dense in $Y\times W$ by
{prf:ref}`prop-product-closure`.

(5) The map $f$ is continuous with dense image, so
{prf:ref}`prop-separable-spaces` applies.

(6) Let $h\colon A\to\overline{f(A)}$ be the map. Its composite with the inclusion of
$\overline{f(A)}$ in $Y$ is the composite of the inclusion of $A$ in $X$ and $f$, which is
an embedding, so $h$ is an embedding by {prf:ref}`prop-embeddings`. Its image $f(A)$
is dense in the subspace $\overline{f(A)}$ by {prf:ref}`prop-subspace-closure`.
:::

:::{prf:proposition} Dense inducing maps and neighbourhoods
:label: prop-dense-inducing-neighbourhoods

Let $X$ and $Y$ be topological spaces, $f\colon X\to Y$ a dense inducing map, and $x\in X$.

1. If $V$ is a neighbourhood of $x$, then $\overline{f(V)}$ is a neighbourhood of $f(x)$.
1. If $Y$ is regular and $\mathcal{B}$ is a fundamental system of neighbourhoods of $x$,
   then the sets $\overline{f(V)}$ with $V\in\mathcal{B}$ form a fundamental system of
   neighbourhoods of $f(x)$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-dense-embeddings` there is an open set $U\ni f(x)$ with
$f^{-1}(U)\subseteq V$. Since $f(X)$ is dense and $U$ is open,
$U=U\cap\overline{f(X)}\subseteq\overline{U\cap f(X)}$ ({prf:ref}`prop-closure`), and
$U\cap f(X)=f(f^{-1}(U))\subseteq f(V)$. So $U\subseteq\overline{f(V)}$.

(2) Let $W$ be a neighbourhood of $f(x)$. By {prf:ref}`thm-regular-criteria` it contains a
closed neighbourhood $F$ of $f(x)$. The set $f^{-1}(F)$ is a neighbourhood of $x$, because
$f$ is continuous, so it contains some $V\in\mathcal{B}$, and
$\overline{f(V)}\subseteq F\subseteq W$. The sets $\overline{f(V)}$ are neighbourhoods of
$f(x)$ by (1).
:::

:::{prf:proposition} Closed conditions on a dense set
:label: prop-closed-conditions-dense

Let $S$ be a set, $Y$ a topological space, and $f\colon S\to Y$ a map whose image is dense in
$Y$.

1. If $C\subseteq Y$ is closed and $f(s)\in C$ for every $s\in S$, then $C=Y$.
1. Let $n\geq1$ and let $C\subseteq Y^n$ be a closed set of the product space $Y^n$ with
   $(f(s_1),\dots,f(s_n))\in C$ for all $s_1,\dots,s_n\in S$. Then $C=Y^n$.
1. If $Z$ is a Hausdorff space and $g,h\colon Y\to Z$ are continuous maps with
   $g\circ f=h\circ f$, then $g=h$.

:::

:::{prf:proof}
(1) The closed set $C$ contains $f(S)$, hence $\overline{f(S)}=Y$.

(2) The set $C$ contains $f(S)^n$, which is dense in $Y^n$ by
{prf:ref}`prop-product-closure`, and (1) applies to the map
$(s_1,\dots,s_n)\mapsto(f(s_1),\dots,f(s_n))$ from $S^n$ to $Y^n$.

(3) The maps $g$ and $h$ agree on the dense set $f(S)$, so they are equal by
{prf:ref}`prop-coincidence-set`.
:::

:::{prf:definition} Limit relative to a set
:label: def-relative-limit

Let $X$ and $Y$ be topological spaces, $A\subseteq B\subseteq X$, $f\colon B\to Y$ a map, and
$x\in X$. A point $y\in Y$ is a *limit of $f$ at $x$ relative to* $A$ if for every
neighbourhood $W$ of $y$ there is a neighbourhood $V$ of $x$ with $f(V\cap A)\subseteq W$.
This says that the restriction $f|_A\colon A\to Y$ has limit $y$ along the filter on $A$ that
consists of the sets $V\cap A$ with $V\in\mathcal{N}(x)$.
:::

:::{prf:theorem} Extension by continuity
:label: thm-extension-by-continuity

Let $X$ and $Y$ be topological spaces, $A\subseteq X$, and $f\colon A\to Y$ a map.

1. Let $Y$ be regular and $B\subseteq\overline{A}$, and let $f$ have a limit at $x$ relative
   to $A$ for every $x\in B$. Then there is a continuous map $g\colon B\to Y$ on the subspace $B$
   such that $g(x)$ is a limit of $f$ at $x$ relative to $A$ for every $x\in B$.
1. Let $Y$ be a $T_3$ space and let $A$ be dense in $X$. There is a continuous map
   $g\colon X\to Y$ with $g(x)=f(x)$ for every $x\in A$ if and only if $f$ has a limit at $x$
   relative to $A$ for every $x\in X$. This map $g$ is then unique, and for every $x\in X$ the
   point $g(x)$ is the only limit of $f$ at $x$ relative to $A$.

:::

:::{prf:proof}
(1) For every $x\in B$ choose a limit $g(x)$ of $f$ at $x$ relative to $A$. We show that the map
$g\colon B\to Y$ is continuous. Let $x\in B$ and let $W$ be a neighbourhood of $g(x)$. By
{prf:ref}`thm-regular-criteria`, $W$ contains a closed neighbourhood $F$ of $g(x)$, and
there is an open set $U\ni x$ with $f(U\cap A)\subseteq F$. Let $x'\in U\cap B$ and let $V$ be
a neighbourhood of $g(x')$. There is a neighbourhood $U'\subseteq U$ of $x'$ with
$f(U'\cap A)\subseteq V$, and $U'\cap A\neq\emptyset$ because $x'\in\overline{A}$. So $V$
meets $F$. Hence $g(x')\in\overline{F}=F\subseteq W$. Thus $g(U\cap B)\subseteq W$, and $g$ is
continuous at $x$.

(2) By {prf:ref}`prop-regular-hierarchy`, $Y$ is a Hausdorff space and a $T_1$ space.
Let $g$ be a continuous map that extends $f$. For $x\in X$ and a neighbourhood $W$ of $g(x)$
there is a neighbourhood $V$ of $x$ with $g(V)\subseteq W$, so $f(V\cap A)\subseteq W$. So
$g(x)$ is a limit of $f$ at $x$ relative to $A$, and it is the only one by
{prf:ref}`prop-unique-limits`, since the filter of the sets $V\cap A$ is proper for
$x\in\overline{A}=X$. The map $g$ is unique by {prf:ref}`prop-coincidence-set`.

Conversely, let $f$ have a limit at every $x\in X$ relative to $A$. By (1) with $B=X$ there is a
continuous map $g\colon X\to Y$ such that $g(x)$ is a limit of $f$ at $x$ relative to $A$ for
every $x\in X$. Let $x\in A$. Every neighbourhood $W$ of
$g(x)$ contains $f(V\cap A)$ for a neighbourhood $V$ of $x$, hence contains $f(x)$. Since
$Y\setminus\{f(x)\}$ is open ({prf:ref}`thm-t1-criteria`), it follows that $g(x)=f(x)$.
:::

:::{prf:corollary} Extension along a dense inducing map
:label: cor-extension-dense-inducing

Let $X$ and $Y$ be topological spaces, $i\colon X\to Y$ a dense inducing map, $Z$ a $T_3$
space, and $f\colon X\to Z$ a map. There is a continuous map $g\colon Y\to Z$ with
$g\circ i=f$ if and only if for every $y\in Y$ there is $z\in Z$ such that every
neighbourhood of $z$ contains $f(i^{-1}(V))$ for some neighbourhood $V$ of $y$. This map $g$
is then unique, and $g(y)=z$ for every such pair $(y,z)$.
:::

:::{prf:proof}
Let $A=i(X)$, a dense subset of $Y$. If $g\colon Y\to Z$ is continuous with $g\circ i=f$, then
for $y\in Y$ the point $z=g(y)$ has the property in the statement, since
$f(i^{-1}(V))\subseteq g(V)$. The map $g$ is unique by
{prf:ref}`prop-closed-conditions-dense`.

Conversely, let the condition hold. Let $x,x'\in X$ with $i(x)=i(x')$, and let $z$ be a point
as in the statement for $y=i(x)$. Every neighbourhood of $z$ contains $f(x)$ and $f(x')$. As
$Z$ is a $T_1$ space, $f(x)=z=f(x')$. So there is a map $h\colon A\to Z$ with $f=h\circ i$.
Since $h(V\cap A)=f(i^{-1}(V))$ for every $V\subseteq Y$, the condition says that $h$ has a
limit at every $y\in Y$ relative to $A$. By {prf:ref}`thm-extension-by-continuity` there is
a continuous map $g\colon Y\to Z$ that extends $h$, so $g\circ i=f$, and $g(y)$ is the only
limit of $h$ at $y$ relative to $A$.
:::

% history

The theorem on extension by continuity is due to Bourbaki and Dieudonné. In a note of 1939 they
proved that a map from a dense subset of a space to a regular space extends to a continuous map
on the whole space if it has a limit at every point, and that regular spaces are characterised
by this property; as a second application of regularity the note treats double limits
{cite:p}`BourbakiDieudonne1939`. The theorem entered the first edition of Bourbaki's book in
1940 {cite:p}`Bourbaki1940`.

Extensions from a dense subspace also occur in the theory of compactifications, where a space is
embedded as a dense subspace of a compact Hausdorff space. Čech {cite:p}`Cech1937` and Stone
(Theorems 78 and 79 of {cite}`Stone1937`) constructed in 1937 the compactification to which
every bounded continuous real function extends ([](#sec-stone-cech-compactification)).

The text follows Bourbaki for the limits relative to a subset (Chapter I, §7, no. 5 of
{cite}`Bourbaki1989`) and for {prf:ref}`thm-extension-by-continuity` (Chapter I, §8, no. 5,
Theorem 1 of {cite}`Bourbaki1989`), where regular spaces are Hausdorff by definition. The first
part of the theorem dispenses with this assumption, and gives up the uniqueness of the
extension. The dense inducing maps, which need not be injective, and the extension along them
are taken from Mathlib; they serve in particular for the completion of spaces that are not
Hausdorff.

% formalisation-note

The statements are formalised in Mathlib, in the files
`Topology/DenseEmbedding.lean`, by Johannes Hölzl, Mario Carneiro, and Patrick
Massot, and `Topology/ExtendFrom.lean`, by Patrick Massot and Anatole Dedecker.
