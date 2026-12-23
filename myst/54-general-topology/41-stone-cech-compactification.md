(sec-stone-cech-compactification)=
# Stone–Čech compactification

The Stone–Čech compactification of a topological space $X$ is a compact Hausdorff space $\beta X$ with a continuous map
$i_X\colon X\to\beta X$ through which every continuous map from $X$ to a compact Hausdorff space factors in exactly one way
({prf:ref}`thm-stone-cech-universal`). It is constructed here as a quotient of the space of the ultrafilters on $X$
({prf:ref}`def-stone-cech-compactification`), and it is also the closure of the image of $X$ in a cube
({prf:ref}`prop-stone-cech-cube`). The map $i_X$ is an embedding exactly when $X$ is a Tychonoff space, so the Tychonoff
spaces are the spaces that embed in compact Hausdorff spaces ({prf:ref}`thm-stone-cech-embedding`).

The space $\beta X$ is defined here for every topological space $X$. Elsewhere $X$ is often
required to be a Tychonoff space; then $\beta X$ is a compactification in the sense that $X$ is
a dense subspace of it. The categorical form of the universal property, that $X\mapsto\beta X$
is left adjoint to the inclusion of the compact Hausdorff spaces in the topological spaces, is
{prf:ref}`ex-stone-cech`.

:::{prf:definition} Stone–Čech compactification
:label: def-stone-cech-compactification

Let $X$ be a topological space. Let $\sim$ be the smallest equivalence relation on the ultrafilter space
$\operatorname{Ult}(X)$ such that $u\sim v$ whenever $u$ and $v$ converge to a common point of $X$. The *Stone–Čech
compactification* $\beta X$ of $X$ is the largest Hausdorff quotient of the quotient space $\operatorname{Ult}(X)/{\sim}$. Let
$q_X\colon\operatorname{Ult}(X)\to\beta X$ be the composite of the two canonical maps. The *canonical map*
$i_X\colon X\to\beta X$ sends $x$ to the image $q_X(\pi_X(x))$ of the principal ultrafilter at $x$.
:::

:::{prf:theorem} Universal property of the Stone–Čech compactification
:label: thm-stone-cech-universal

Let $X$ be a topological space.

1. The space $\beta X$ is a compact Hausdorff space, and $i_X$ is continuous with dense image.
1. For every compact Hausdorff space $Y$ and every continuous map $f\colon X\to Y$ there is exactly one continuous map
   $\beta f\colon\beta X\to Y$ with $\beta f\circ i_X=f$. In particular every bounded continuous function $f\colon X\to\mathbb{R}$
   factors in exactly one way as $f=g\circ i_X$ with $g\colon\beta X\to\mathbb{R}$ continuous.
1. Let $Z$ be a compact Hausdorff space and $j\colon X\to Z$ a continuous map such that for every compact Hausdorff space $Y$
   and every continuous map $f\colon X\to Y$ there is exactly one continuous map $g\colon Z\to Y$ with $g\circ j=f$. Then there
   is exactly one homeomorphism $h\colon\beta X\to Z$ with $h\circ i_X=j$.
1. For $x,y\in X$ we have $i_X(x)=i_X(y)$ if and only if $f(x)=f(y)$ for every continuous map $f$ from $X$ to a compact
   Hausdorff space.

:::

:::{prf:proof}
(1) The space $\operatorname{Ult}(X)$ is compact ({prf:ref}`thm-ultrafilter-space-compact`), and $q_X$ is continuous and
surjective, so $\beta X$ is compact ({prf:ref}`prop-compact-sets`). It is a Hausdorff space by
{prf:ref}`thm-hausdorff-quotient`. Let $u$ be an ultrafilter on $X$ that converges to $x\in X$. Along $u$ the map $\pi_X$ has
limit $u$ ({prf:ref}`prop-ultrafilter-space`), so $i_X=q_X\circ\pi_X$ has limit $q_X(u)$ along $u$
({prf:ref}`prop-continuity-at-point`). The principal ultrafilter $\pi_X(x)$ converges to $x$ as well, so
$u\sim\pi_X(x)$ and $q_X(u)=i_X(x)$. By {prf:ref}`thm-continuity-criteria` the map $i_X$ is continuous. The set $\pi_X(X)$ is
dense in $\operatorname{Ult}(X)$ ({prf:ref}`prop-ultrafilter-space`), so
$\beta X=q_X\bigl(\overline{\pi_X(X)}\bigr)\subseteq\overline{q_X(\pi_X(X))}=\overline{i_X(X)}$ ({prf:ref}`thm-continuity-criteria`).

(2) Let $\widehat{f}\colon\operatorname{Ult}(X)\to Y$ be the continuous map with $\widehat{f}\circ\pi_X=f$ of
{prf:ref}`thm-ultrafilter-extension`; the point $\widehat{f}(u)$ is the only limit of $f_*(u)$. If $u$ and $v$ converge to
$x\in X$, then $f_*(u)$ and $f_*(v)$ converge to $f(x)$, because $f$ is continuous, so
$\widehat{f}(u)=f(x)=\widehat{f}(v)$. The relation $\widehat{f}(u)=\widehat{f}(v)$ is an equivalence relation on
$\operatorname{Ult}(X)$, so $u\sim v$ implies $\widehat{f}(u)=\widehat{f}(v)$. By {prf:ref}`prop-quotient-universal` the map
$\widehat{f}$ factors through a continuous map $\operatorname{Ult}(X)/{\sim}\to Y$, and by {prf:ref}`thm-hausdorff-quotient` this
map factors through a continuous map $\beta f\colon\beta X\to Y$. So $\beta f\circ q_X=\widehat{f}$, and
$\beta f\circ i_X=\widehat{f}\circ\pi_X=f$. The uniqueness holds because $i_X(X)$ is dense in $\beta X$
({prf:ref}`prop-closed-conditions-dense`). A bounded continuous function takes its values in a compact interval $[a,b]$, and
if $g\colon\beta X\to\mathbb{R}$ is continuous with $g\circ i_X=f$, then $g(\beta X)\subseteq[a,b]$, because $i_X(X)$ is dense.

(3) There are continuous maps $h=\beta j\colon\beta X\to Z$ with $h\circ i_X=j$ and $g\colon Z\to\beta X$ with $g\circ j=i_X$. Then
$g\circ h\circ i_X=i_X$ and $h\circ g\circ j=j$, so $g\circ h=\mathrm{id}_{\beta X}$ and $h\circ g=\mathrm{id}_Z$ by the uniqueness in
the two universal properties. So $h$ is a homeomorphism ({prf:ref}`prop-homeomorphism-criteria`), and it is the only
continuous map with $h\circ i_X=j$.

(4) If $i_X(x)=i_X(y)$, then $f(x)=\beta f(i_X(x))=\beta f(i_X(y))=f(y)$. The converse is the case $f=i_X$.
:::

:::{prf:theorem} Embedding in the Stone–Čech compactification
:label: thm-stone-cech-embedding

Let $X$ be a topological space.

1. The space $X$ is completely regular if and only if $i_X$ is inducing.
1. The space $X$ is a Tychonoff space if and only if $i_X$ is an embedding. In this case $i_X$ is a dense embedding.
1. The space $X$ is a Tychonoff space if and only if there is an embedding of $X$ in a compact Hausdorff space.

:::

:::{prf:proof}
A compact Hausdorff space is a $T_4$ space ({prf:ref}`thm-compact-normal`), so it is a Tychonoff space
({prf:ref}`cor-normal-completely-regular`). This applies to $\beta X$ ({prf:ref}`thm-stone-cech-universal`).

(1) If $i_X$ is inducing, $X$ is completely regular ({prf:ref}`prop-completely-regular`). Conversely, let $X$ be completely
regular, $x\in X$, and $V$ an open set that contains $x$. There is a continuous function $f\colon X\to[0,1]$ with $f(x)=0$ and
$f(y)=1$ for every $y\in X\setminus V$. The interval $[0,1]$ is a compact Hausdorff space, so there is a continuous function
$g\colon\beta X\to[0,1]$ with $g\circ i_X=f$ ({prf:ref}`thm-stone-cech-universal`). The set $U=g^{-1}([0,1))$ is a neighbourhood of
$i_X(x)$, and $i_X^{-1}(U)=f^{-1}([0,1))\subseteq V$. Since $i_X$ is continuous, it is inducing
({prf:ref}`prop-embeddings`).

(2) If $X$ is a Tychonoff space, $i_X$ is inducing by (1), and an inducing map from a $T_0$ space is injective
({prf:ref}`prop-t0-spaces`). If $i_X$ is an embedding, $X$ is completely regular by (1), and it is a $T_0$ space, because
$\beta X$ is one ({prf:ref}`prop-t0-t1-permanence`). The image of $i_X$ is dense by {prf:ref}`thm-stone-cech-universal`.

(3) If $X$ is a Tychonoff space, $i_X$ is such an embedding. Conversely, a space with an embedding in a compact Hausdorff space is a
Tychonoff space, because it is homeomorphic to a subspace of a Tychonoff space ({prf:ref}`prop-completely-regular`).
:::

:::{prf:proposition} The Stone–Čech compactification in a cube
:label: prop-stone-cech-cube

Let $X$ be a topological space, $C$ the set of the continuous functions $X\to[0,1]$, and $e\colon X\to[0,1]^C$ the map
$x\mapsto(f(x))_{f\in C}$. The space $[0,1]^C$ is a compact Hausdorff space, $e$ is continuous, and
$\beta e\colon\beta X\to[0,1]^C$ is a closed embedding with image $\overline{e(X)}$. So $\overline{e(X)}$ with the map $e$ is the
Stone–Čech compactification of $X$ up to homeomorphism.
:::

:::{prf:proof}
The space $[0,1]^C$ is compact by {prf:ref}`thm-tychonoff` and a Hausdorff space by {prf:ref}`prop-hausdorff-permanence`. The
components of $e$ are continuous, so $e$ is continuous ({prf:ref}`prop-initial-topologies`), and
$\beta e$ exists by {prf:ref}`thm-stone-cech-universal`. Let $p\neq q$ be points of $\beta X$. By
{prf:ref}`thm-compact-normal` and {prf:ref}`thm-urysohn-lemma` there is a continuous function $g\colon\beta X\to[0,1]$ with $g(p)=0$
and $g(q)=1$. Let $f=g\circ i_X\in C$. The composite of $\beta e$ with the projection to the factor with index $f$ is a continuous
function on $\beta X$ whose composite with $i_X$ is $f$, so it is $g$. Hence the components with index $f$ of $\beta e(p)$ and
$\beta e(q)$ are $0$ and $1$. So $\beta e$ is injective, and it is a closed embedding by {prf:ref}`thm-compact-to-hausdorff`. Its image
is closed and contains $e(X)=\beta e(i_X(X))$, so it contains $\overline{e(X)}$. Since $i_X(X)$ is dense in $\beta X$, the image is
contained in $\overline{e(X)}$ ({prf:ref}`thm-continuity-criteria`).
:::

:::{prf:proposition} Stone–Čech compactification of a discrete space
:label: prop-stone-cech-discrete

Let $X$ be a discrete space. The canonical map $q_X\colon\operatorname{Ult}(X)\to\beta X$ is a homeomorphism, and
$q_X\circ\pi_X=i_X$. So the Stone–Čech compactification of $X$ is the space of the ultrafilters on $X$.
:::

:::{prf:proof}
Every map from $X$ to a topological space is continuous. So {prf:ref}`thm-ultrafilter-space-compact`
and {prf:ref}`thm-ultrafilter-extension` say that the compact Hausdorff space $\operatorname{Ult}(X)$ with the map $\pi_X$ has the
property of {prf:ref}`thm-stone-cech-universal`(3). So there is a homeomorphism $h\colon\beta X\to\operatorname{Ult}(X)$ with
$h\circ i_X=\pi_X$. Then $h\circ q_X\circ\pi_X=\pi_X$, and $h\circ q_X$ is the identity, because $\pi_X(X)$ is dense in
$\operatorname{Ult}(X)$ ({prf:ref}`prop-closed-conditions-dense`). So $q_X=h^{-1}$ is a homeomorphism.
:::

% history

Tychonoff proved in 1930 that the completely regular Hausdorff spaces are exactly the subspaces
of compact Hausdorff spaces, by embedding such a space in a cube, a product of intervals (Satz
II, p. 545 of {cite}`Tychonoff1930`). The compactification $\beta X$ was introduced in 1937 in
two papers. Čech embedded $X$ in the cube with one factor for every continuous function from $X$
to $[0,1]$, as in {prf:ref}`prop-stone-cech-cube`, characterised the closure of $X$ by the
extension of bounded continuous functions, and showed that the space is determined by this
property (Chapter II, pp. 831–832 of {cite}`Cech1937`). M. H. Stone, in a long paper that
applies the theory of Boolean rings to topology, obtained a compact space whose points
correspond to the maximal ideals of the ring of the bounded continuous real functions on $X$, as
a quotient of the space of the prime ideals of a Boolean ring of subsets of $X$ (Theorem 78 of
{cite}`Stone1937`). Stone proved that every function of the ring extends to this space (Theorem
79 of {cite}`Stone1937`), and that the space maps continuously onto every other compactification
of $X$ (Theorem 88 of {cite}`Stone1937`).

Čech credited the proof of the existence of $\beta X$ to Tychonoff (pp. 823 and 831 of
{cite}`Cech1937`). Herrlich and Strecker remark that this is too generous: Tychonoff kept the
number of factors small, and the compactification obtained in this way need not have the
extension property (pp. 265–266 of {cite}`HerrlichStrecker1997`).

In 1938 Wallman constructed a compact space from the maximal filters of closed sets of a $T_1$
space {cite:p}`Wallman1938`. For normal spaces it is again $\beta X$ (Corollary 3.6.23 of
{cite}`Engelking1989`). Samuel used ultrafilters to compactify uniform spaces in 1948
{cite:p}`Samuel1948Ultrafilters`.

The text constructs $\beta X$ for every topological space. This generality is that of Riehl's
book, where the existence of $\beta X$ is an application of the general theory of adjoint
functors (Example 4.6.12 of {cite}`Riehl2016`). Engelking (Section 3.6 of
{cite}`Engelking1989`), Willard (Section 19 of {cite}`Willard1970`), and Kelley (Chapter 5, p.
152 of {cite}`Kelley1975`) treat Tychonoff spaces, and construct $\beta X$ as Čech did or as a
largest compactification. The construction with ultrafilters agrees for discrete spaces with
that of Bourbaki (Chapter I, §9, Exercise 25 of {cite}`Bourbaki1989`); for other spaces Bourbaki
uses maximal filters of closed sets.

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Compactification/StoneCech.lean`, by Reid Barton,
and `Topology/Separation/CompletelyRegular.lean`, by Matias Heikkilä.
