(sec-extremally-disconnected-spaces)=
# Extremally disconnected spaces

A topological space is extremally disconnected if the closure of every open set is open
({prf:ref}`def-extremally-disconnected`). The extremally disconnected compact Hausdorff spaces
are the projective objects among the compact Hausdorff spaces: the spaces from which every
continuous map lifts along every continuous surjection ({prf:ref}`thm-gleason-projective`). The
Stone–Čech compactifications of discrete spaces are examples, and every compact Hausdorff space
is a continuous image of one of them ({prf:ref}`prop-projective-compact-spaces` and
{prf:ref}`cor-stone-cech-extremally-disconnected`).

No separation axiom is included in the definition. With some definitions an
extremally disconnected space is moreover a Hausdorff space.

:::{prf:definition} Extremally disconnected space
:label: def-extremally-disconnected

A topological space $X$ is *extremally disconnected* if the closure of every open subset of $X$ is open.
:::

:::{prf:proposition} Disjoint open sets
:label: prop-extremally-disconnected-criteria

Let $X$ be a topological space. The following are equivalent:

- (a) $X$ is extremally disconnected;
- (b) every two disjoint open subsets of $X$ have disjoint closures;
- (c) the interior of every closed subset of $X$ is closed.

:::

:::{prf:proof}
Let (a) hold, and let $U$ and $V$ be disjoint open sets. Since $V$ is open, $\overline{U}\cap V=\emptyset$. Since $\overline{U}$ is
open, $\overline{U}\cap\overline{V}=\emptyset$. Conversely, let (b) hold and let $U$ be open. The open sets $U$ and
$X\setminus\overline{U}$ are disjoint, so $\overline{U}$ does not meet the closure of $X\setminus\overline{U}$, whose complement is
the interior of $\overline{U}$ ({prf:ref}`prop-closure`). So $\overline{U}$ is contained in its interior, and it is open.
Finally, (a) and (c) are equivalent, because the complement of the closure of an open set $U$ is the interior of the closed set
$X\setminus U$ ({prf:ref}`prop-closure`).
:::

:::{prf:proposition} Properties of extremally disconnected spaces
:label: prop-extremally-disconnected-spaces

1. Discrete spaces are extremally disconnected, and a space that is homeomorphic to an extremally disconnected space is
   extremally disconnected.
1. Open subspaces and dense subspaces of extremally disconnected spaces are extremally disconnected.
1. The sum of a family $(X_i)_{i\in I}$ of topological spaces is extremally disconnected if and only if every $X_i$ is
   extremally disconnected.
1. Let $X$ be an extremally disconnected Hausdorff space. For all $x\neq y$ in $X$ there is a clopen set that contains $x$ and
   does not contain $y$. Every convergent sequence in $X$ is eventually constant.
1. Every extremally disconnected regular space is zero-dimensional. In particular this
   holds for compact Hausdorff spaces.

:::

:::{prf:proof}
(1) Every subset of a discrete space is open, and a homeomorphism maps open sets to open sets and closures to closures
({prf:ref}`prop-homeomorphisms`).

(2) Let $X$ be extremally disconnected, let $A\subseteq X$ be open or dense, and let $U=V\cap A$ with $V$ open in $X$. The closure of
$U$ in $A$ is $\overline{U}\cap A$ ({prf:ref}`prop-subspace-closure`). If $A$ is open, $U$ is open in $X$. If $A$ is dense, then
$V=V\cap\overline{A}\subseteq\overline{V\cap A}$ ({prf:ref}`prop-closure`), so $\overline{U}=\overline{V}$. In both cases
$\overline{U}$ is open in $X$, so $\overline{U}\cap A$ is open in $A$.

(3) If the sum is extremally disconnected, so is every $X_i$, which is homeomorphic to an open subspace of the sum
({prf:ref}`prop-sum-topology`). Conversely, let every $X_i$ be extremally disconnected and let $U$ be an open subset of the
sum. A subset of the sum is open, or closed, if and only if its inverse images in all the $X_i$ are. So the inverse image of
$\overline{U}$ in $X_i$ is the closure of the inverse image of $U$, and it is open. So $\overline{U}$ is open.

(4) Let $U$ and $V$ be disjoint open sets with $x\in U$ and $y\in V$. The set $\overline{U}$ is clopen, it contains $x$, and it does not
contain $y$. Now let $(x_n)$ be a sequence with limit $p$, and suppose that it is not eventually constant. Then $x_n\neq p$ for
infinitely many $n$. We construct pairwise disjoint open sets $U_1,U_2,\dots$ with $p\notin\overline{U_k}$ and indices
$n(1)<n(2)<\cdots$ with $x_{n(k)}\in U_k$. Let $U_1,\dots,U_k$ and $n(1),\dots,n(k)$ be constructed. The open set
$O=X\setminus(\overline{U_1}\cup\dots\cup\overline{U_k})$ contains $p$, so there is an index $n(k+1)$, greater than $n(k)$ if $k\geq1$,
with $x_{n(k+1)}\in O$ and $x_{n(k+1)}\neq p$. There are disjoint open sets $W\ni x_{n(k+1)}$ and $W'\ni p$. Let $U_{k+1}=W\cap O$; then
$p\notin\overline{U_{k+1}}$. The union of the $U_k$ with $k$ even and the union of the
$U_k$ with $k$ odd are open and disjoint. Each of them contains $x_{n(k)}$ for infinitely many $k$, so $p$ belongs to both closures. This contradicts
{prf:ref}`prop-extremally-disconnected-criteria`.

(5) Let $U$ be an open set and $x\in U$. There is an open set $V$ with $x\in V\subseteq\overline{V}\subseteq U$
({prf:ref}`thm-regular-criteria`), and $\overline{V}$ is clopen. A compact Hausdorff space is normal
({prf:ref}`thm-compact-normal`) and its points are closed, so it is regular.
:::

:::{prf:example} The one-point compactification of the natural numbers
:label: ex-zero-dimensional-not-extremally

A compact Hausdorff zero-dimensional space need not be extremally disconnected. The one-point compactification $\mathbb{N}^{+}$ of the
discrete space $\mathbb{N}$ is a compact Hausdorff space ({prf:ref}`thm-one-point-compactification` and
{prf:ref}`prop-one-point-separation`). It is completely regular ({prf:ref}`thm-compact-normal` and
{prf:ref}`cor-normal-completely-regular`) and countable, so it is zero-dimensional
({prf:ref}`prop-small-completely-regular`). By {prf:ref}`prop-one-point-maps`, applied to the identity of
$\mathbb{N}^{+}$, the sequence $0,1,2,\dots$ converges to $\infty$, and it is not eventually constant. So $\mathbb{N}^{+}$ is not
extremally disconnected ({prf:ref}`prop-extremally-disconnected-spaces`).
:::

:::{prf:definition} Irreducible surjection
:label: def-irreducible-surjection

Let $E$ and $A$ be topological spaces. A continuous surjective map $f\colon E\to A$ is *irreducible* if $f(E_0)\neq A$ for
every closed subset $E_0\neq E$ of $E$.
:::

:::{prf:lemma} Restriction to an irreducible surjection
:label: lem-irreducible-restriction

Let $D$ be a compact space, $A$ a $T_1$ space, and $f\colon D\to A$ a continuous surjective map. There is a compact set
$E\subseteq D$ such that the restriction $f|_E\colon E\to A$ is an irreducible surjection.
:::

:::{prf:proof}
Let $\mathcal{F}$ be the set of the closed sets $F\subseteq D$ with $f(F)=A$. It contains $D$. Let $\mathcal{C}$ be a nonempty chain in
$\mathcal{F}$ with respect to inclusion, and let $a\in A$. The sets $C\cap f^{-1}(\{a\})$ with $C\in\mathcal{C}$ are nonempty and
closed, hence compact, and of any two of them one contains the other. So their intersection is not empty
({prf:ref}`prop-compact-intersections`), and $a\in f(\bigcap\mathcal{C})$. Hence $\bigcap\mathcal{C}\in\mathcal{F}$. By
{prf:ref}`thm-zorn-lemma` the set $\mathcal{F}$ has a minimal element $E$. It is closed in $D$, so it is compact. If $E_0\neq E$ is a
closed subset of the subspace $E$, it is closed in $D$, and $f(E_0)\neq A$, because $E$ is minimal.
:::

:::{prf:lemma} Images of open sets under irreducible surjections
:label: lem-irreducible-open-image

Let $E$ and $A$ be topological spaces, $f\colon E\to A$ an irreducible surjection, and $G\subseteq E$ an open set. Then
$f(G)\subseteq\overline{A\setminus f(E\setminus G)}$.
:::

:::{prf:proof}
Let $x\in G$ and let $N$ be an open set that contains $f(x)$. The set $G'=G\cap f^{-1}(N)$ is open, and it is not empty, because it
contains $x$. So $E\setminus G'$ is a closed set different from $E$, and there is a point $a\in A\setminus f(E\setminus G')$. Since $f$ is
surjective, $a=f(z)$ for some $z\in E$, and $z\in G'$. So $a\in N$. Moreover $a\notin f(E\setminus G)$, because
$E\setminus G\subseteq E\setminus G'$. So $N$ meets $A\setminus f(E\setminus G)$, and $f(x)$ belongs to the closure of this set
({prf:ref}`prop-closure`).
:::

:::{prf:lemma} Irreducible surjections onto extremally disconnected spaces
:label: lem-irreducible-homeomorphism

Let $E$ be a compact Hausdorff space, $A$ an extremally disconnected Hausdorff space, and $f\colon E\to A$ an irreducible surjection.
Then $f$ is a homeomorphism.
:::

:::{prf:proof}
Let $x_1\neq x_2$ in $E$, and let $G_1\ni x_1$ and $G_2\ni x_2$ be disjoint open sets. The map $f$ is closed
({prf:ref}`thm-compact-to-hausdorff`), so the sets $O_i=A\setminus f(E\setminus G_i)$ are open. They are disjoint: if
$f(z)\in O_1\cap O_2$, then $z\in G_1\cap G_2=\emptyset$. So their closures are disjoint
({prf:ref}`prop-extremally-disconnected-criteria`). By {prf:ref}`lem-irreducible-open-image` the point $f(x_i)$ belongs to
$\overline{O_i}$, so $f(x_1)\neq f(x_2)$. Hence $f$ is a continuous bijection of a compact space onto a Hausdorff space, and it is a
homeomorphism ({prf:ref}`thm-compact-to-hausdorff`).
:::

:::{prf:definition} Projective compact Hausdorff space
:label: def-projective-compact-space

A compact Hausdorff space $P$ is *projective* if for all compact Hausdorff spaces $Y$ and $Z$, every continuous map
$f\colon P\to Z$, and every continuous surjective map $g\colon Y\to Z$ there is a continuous map $h\colon P\to Y$ with $g\circ h=f$.
:::

:::{prf:proposition} Examples of projective compact Hausdorff spaces
:label: prop-projective-compact-spaces

1. For every discrete space $X$ the space $\beta X$, which is homeomorphic to the ultrafilter space $\operatorname{Ult}(X)$, is
   projective.
1. Every compact Hausdorff space is the image of a projective compact Hausdorff space under a continuous map.

:::

:::{prf:proof}
(1) The homeomorphism is that of {prf:ref}`prop-stone-cech-discrete`. Let $f\colon\beta X\to Z$ and $g\colon Y\to Z$ be as in
{prf:ref}`def-projective-compact-space`. For every $x\in X$ choose a point $s(x)\in Y$ with $g(s(x))=f(i_X(x))$. The map
$s\colon X\to Y$ is continuous, because $X$ is discrete, so there is a continuous map $h\colon\beta X\to Y$ with $h\circ i_X=s$
({prf:ref}`thm-stone-cech-universal`). The continuous maps $g\circ h$ and $f$ agree on the dense set $i_X(X)$, so they are equal
({prf:ref}`prop-closed-conditions-dense`).

(2) Let $Y$ be a compact Hausdorff space and $X$ the set $Y$ with the discrete topology. The identity $X\to Y$ is continuous, so it
extends to a continuous map $\beta X\to Y$, which is surjective, and $\beta X$ is projective by (1).
:::

:::{prf:theorem} Projective and extremally disconnected compact spaces
:label: thm-gleason-projective

A compact Hausdorff space is projective if and only if it is extremally disconnected.
:::

:::{prf:proof}
Let $P$ be a projective compact Hausdorff space and $U\subseteq P$ an open set. The set
$Y=\bigl((P\setminus U)\times\{0\}\bigr)\cup\bigl(\overline{U}\times\{1\}\bigr)$ is a closed subset of the product of $P$ and the
discrete space $\{0,1\}$. So $Y$ is a compact Hausdorff space, and the projection $g\colon Y\to P$ is continuous and surjective. Hence
there is a continuous map $h\colon P\to Y$ with $g\circ h=\mathrm{id}_P$. The set $Y_1=\overline{U}\times\{1\}$ is clopen in $Y$, so
$h^{-1}(Y_1)$ is clopen in $P$. It contains $U$, because for $x\in U$ the only point of $Y$ over $x$ is $(x,1)$. So it contains
$\overline{U}$. If $h(x)\in Y_1$, then $x=g(h(x))\in\overline{U}$. Hence $\overline{U}=h^{-1}(Y_1)$ is open.

Conversely, let $A$ be an extremally disconnected compact Hausdorff space, and let $f\colon A\to Z$ and $g\colon Y\to Z$ be as in
{prf:ref}`def-projective-compact-space`. The set $D=\{(a,y)\in A\times Y:f(a)=g(y)\}$ is closed in $A\times Y$, because $Z$ is a
Hausdorff space ({prf:ref}`prop-coincidence-set`), so $D$ is a compact Hausdorff space. The projection $p\colon D\to A$ is
surjective, because $g$ is. By {prf:ref}`lem-irreducible-restriction` there is a compact set $E\subseteq D$ such that $p|_E$ is an
irreducible surjection onto $A$, and by {prf:ref}`lem-irreducible-homeomorphism` the map $p|_E$ is a homeomorphism. For $a\in A$ let
$h(a)$ be the second component of the point $(p|_E)^{-1}(a)=(a,h(a))$. The map $h\colon A\to Y$ is continuous, and $g(h(a))=f(a)$, because
$(a,h(a))\in D$.
:::

:::{prf:corollary} Stone–Čech compactifications of discrete spaces
:label: cor-stone-cech-extremally-disconnected

For every discrete space $X$ the space $\beta X$, which is homeomorphic to the ultrafilter space $\operatorname{Ult}(X)$, is
extremally disconnected. Every compact Hausdorff space is the image of an extremally disconnected
compact Hausdorff space under a continuous map.
:::

:::{prf:proof}
This follows from {prf:ref}`prop-projective-compact-spaces` and {prf:ref}`thm-gleason-projective`.
:::

Moreover, the extremally disconnected space and the map onto a given compact Hausdorff space can
be chosen so that the map is irreducible, and the pair is then unique up to homeomorphism. This
is given here without proof.

% history

Extremally disconnected spaces were defined by M. H. Stone in 1937, in a paper that classifies
Boolean rings by means of their ideals and of the corresponding locally compact totally
disconnected spaces ({cite}`Stone1937Special`; notes to Section 6.2 of {cite}`Engelking1989`).
In a paper of 1936 on unions of $\aleph_1$ sets Hausdorff had proved, in other language, that
the complement of the integers in their Stone–Čech compactification is not extremally
disconnected ({cite}`Hausdorff1936Summen`; notes to Section 6.2 of {cite}`Engelking1989`).

{prf:ref}`thm-gleason-projective` is due to Gleason. In a paper of 1958 Gleason took the notion
of a projective object over from homological algebra to categories of topological spaces, showed
that the projective spaces of many such categories are extremally disconnected, and in several
of them therefore discrete, and determined the projective compact Hausdorff spaces
{cite:p}`Gleason1958`. The proof given here, with the lemmas on irreducible surjections, is the
one of that paper. So is the argument on convergent sequences in
{prf:ref}`prop-extremally-disconnected-spaces`. Gleason also proved that every compact Hausdorff
space is the image of an extremally disconnected one under an irreducible map, which is unique
up to homeomorphism, and constructed it as the space of a complete Boolean algebra (Section 3 of
{cite}`Gleason1958`). By duality this gives a theorem of Sikorski, that the injective Boolean
algebras are the complete ones (Theorem 5.2 of {cite}`Gleason1958`). Rainwater returned to the
subject in a note of 1959 {cite:p}`Rainwater1959`. Iliadis and Ponomarev extended the
construction to wider classes of spaces in 1963, under the name of absolute
({cite}`Iliadis1963, Ponomarev1963`; Problems 6.3.19 and 6.3.20 of {cite}`Engelking1989`).

Willard's definition includes no separation axiom (Problem 15G of {cite}`Willard1970`); the
spaces of Gleason, Engelking (Section 6.2 of {cite}`Engelking1989`), and Bourbaki (Chapter I,
§11, Exercise 21 of {cite}`Bourbaki1989`) are Hausdorff spaces. The text follows Gleason for the
theorem and Willard and Engelking for the elementary properties.

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/ExtremallyDisconnected.lean` and
`Topology/Category/CompHaus/Projective.lean`, by Johan Commelin, and
`Topology/Category/Stonean/Adjunctions.lean`, by Dagur Asgeirsson.
