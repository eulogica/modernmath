(sec-tiles-and-tilings)=
# Tiles and tilings

A tiling covers a space with copies of given sets, the prototiles, such that every point belongs to exactly one copy. This page treats
tilings in a discrete setting: a group $G$ acts on a set $X$, and the copies of a prototile are its images under the elements of $G$. The
page contains the basic notions, the tilings of a group by translates of a finite set, the theorem that such tilings of the integers are
periodic, and the extension theorem, which gives a tiling of $X$ if all finite parts of $X$ can be covered.

This page contains the following statements.

* {prf:ref}`def-prototile`: prototiles and protosets.
* {prf:ref}`def-placed-tile`: placed tiles and their points.
* {prf:ref}`prop-placed-tile-equality`: equality of placed tiles.
* {prf:ref}`prop-placed-tile-action`: the action of the group on the placed tiles.
* {prf:ref}`def-tiling`: tilings.
* {prf:ref}`ex-domino-tilings`: tilings by dominoes.
* {prf:ref}`ex-translational-tilings`: tilings by translates of one set.
* {prf:ref}`thm-tilings-of-integers-periodic`: tilings of the integers are periodic.
* {prf:ref}`thm-tiling-extension`: the extension theorem.

Let $G$ be a group that acts on a set $X$ from the left. The image of a point $x$ under $g\in G$ is $gx$. For $T\subseteq X$ and $g\in G$
let $gT=\{gx:x\in T\}$, and let $G_T=\{g\in G:gT=T\}$. This is a subgroup of $G$, the *stabiliser* of the set $T$.

:::{prf:definition} Prototile, protoset
:label: def-prototile

A *prototile* is a pair $(T,S)$ of a subset $T$ of $X$ and a subgroup $S$ of the stabiliser $G_T$. The elements of $S$ are called the
*symmetries* of the prototile. A *protoset* is a family $\mathcal{P}=(T_i,S_i)_{i\in I}$ of prototiles.
:::

The group $S$ says which copies of the prototile are regarded as equal. For $S=G_T$ two copies are equal if they have the same points. If
a tile has marks on it that are not invariant under all elements of $G_T$, then $S$ is the smaller group of the elements that preserve the
marks. Two prototiles of a protoset can have the same points. For example, they can be copies of the same tile with different colours.

:::{prf:definition} Placed tile
:label: def-placed-tile

Let $\mathcal{P}=(T_i,S_i)_{i\in I}$ be a protoset. A *placed tile* of $\mathcal{P}$ is a pair $\tau=(i,gS_i)$ of an index $i\in I$
and a left coset $gS_i$ of the group $S_i$ with $g\in G$. Its *set of points* is

$$
[\tau]=gT_i.
$$
:::

The set $gT_i$ depends only on the coset $gS_i$, because $gsT_i=gT_i$ for all $s\in S_i$. We say that a point $x$ belongs to $\tau$ if
$x\in[\tau]$.

:::{prf:proposition} Equality of placed tiles
:label: prop-placed-tile-equality

Let $\sigma=(i,C)$ and $\tau=(j,D)$ be placed tiles of a protoset $(T_i,S_i)_{i\in I}$.

1. We have $\sigma=\tau$ if and only if $i=j$ and the cosets $C$ and $D$ have a common element.

1. The set $[\sigma]$ is empty if and only if $T_i$ is empty, and it is finite if and only if $T_i$ is finite.
:::

:::{prf:proof}
(1) Two left cosets of the same subgroup are equal if they have a common element. (2) If $C=gS_i$, then the map $x\mapsto gx$ is a
bijection from $T_i$ to $[\sigma]=gT_i$.
:::

If $S_i=G_{T_i}$, then two placed tiles $(i,gS_i)$ and $(i,hS_i)$ with the same set of points are equal, because $gT_i=hT_i$ gives
$g^{-1}h\in G_{T_i}=S_i$.

:::{prf:proposition} Action of the group
:label: prop-placed-tile-action

Let $\mathcal{P}=(T_i,S_i)_{i\in I}$ be a protoset. The group $G$ acts on the set of the placed tiles of $\mathcal{P}$ by

$$
h\,(i,gS_i)=(i,hgS_i)\qquad(h,g\in G,\ i\in I).
$$

For every placed tile $\tau$ and all $h\in G$ and $x\in X$ the following holds.

1. We have $[h\tau]=h[\tau]$.
1. The point $hx$ belongs to $h\tau$ if and only if $x$ belongs to $\tau$.
1. The point $x$ belongs to $h\tau$ if and only if $h^{-1}x$ belongs to $\tau$.
:::

:::{prf:proof}
If $gS_i=g'S_i$, then $hgS_i=hg'S_i$, and so the operation is well defined. It is an action because $h(h'g)=(hh')g$. For $\tau=(i,gS_i)$
we have $[h\tau]=hgT_i=h[\tau]$, which is (1). The statement (2) follows from (1), because $x\mapsto hx$ is injective, and (3) is (2) for
the point $h^{-1}x$.
:::

:::{prf:definition} Tiling
:label: def-tiling

Let $\mathcal{P}=(T_i,S_i)_{i\in I}$ be a protoset such that no set $T_i$ is empty, and let $Y\subseteq X$. A *packing* of
$\mathcal{P}$ is a set $\mathcal{T}$ of placed tiles of $\mathcal{P}$ such that $[\sigma]\cap[\tau]=\emptyset$ for any two different
elements $\sigma$ and $\tau$ of $\mathcal{T}$. A *tiling* of $Y$ by $\mathcal{P}$ is a packing $\mathcal{T}$ with

$$
\bigcup_{\tau\in\mathcal{T}}[\tau]=Y.
$$
:::

So in a tiling of $Y$ every point of $Y$ belongs to exactly one tile. If $\mathcal{T}$ is a tiling of $X$ and $h\in G$, then
$h\mathcal{T}=\{h\tau:\tau\in\mathcal{T}\}$ is a tiling of $X$ as well, by {prf:ref}`prop-placed-tile-action`. For tilings of the
plane by closed sets it is only required that the interiors of the tiles are disjoint.

:::{prf:example} Dominoes
:label: ex-domino-tilings

Let $G=\mathbb{Z}^2$ act on $X=\mathbb{Z}^2$ by translations. We take the two prototiles $\{(0,0),(1,0)\}$ and $\{(0,0),(0,1)\}$, whose
groups of symmetries are trivial. Their copies are called *dominoes*. The elements of $X$ can be seen as the squares of an infinite
chessboard, and a domino covers two squares with a common side.

1. There are infinitely many tilings of $\mathbb{Z}^2$ by dominoes, and there is a tiling of $\{0,\dots,m-1\}\times\{0,\dots,n-1\}$ if
   $m$ or $n$ is even.
1. Let $Y$ be the set $\{0,\dots,7\}^2$ without the two opposite corners $(0,0)$ and $(7,7)$. It has $62$ elements, but there is no
   tiling of $Y$ by dominoes. Call $(x,y)$ *black* if $x+y$ is even and *white* otherwise. Every domino has one black element and
   one white element. The set $\{0,\dots,7\}^2$ has $32$ black and $32$ white elements, and the two corners are black. So $Y$ has $30$
   black and $32$ white elements, and it is not a union of disjoint dominoes.
:::

For subsets $A$ and $F$ of an abelian group $G$, we write $A\oplus F=G$ if for every $g\in G$ there is exactly one pair
$(a,f)\in A\times F$ with $a+f=g$.

:::{prf:example} Tilings by translates
:label: ex-translational-tilings

Let $G$ be an abelian group, written additively, which acts on itself by translations. Let $F$ be a nonempty subset of $G$. We consider
the protoset with the only prototile $(F,\{0\})$. Its placed tiles correspond to the elements $a$ of $G$, and the tile that corresponds to
$a$ has the set $a+F$ of points. A set $A\subseteq G$ corresponds to a tiling of $G$ if and only if every $g\in G$ belongs to $a+F$ for
exactly one $a\in A$. For given $g$ and $a$ there is at most one $f\in F$ with $g=a+f$. So $A$ corresponds to a tiling of $G$ if and only
if $A\oplus F=G$.
:::

A set $A\subseteq\mathbb{Z}$ is called *periodic* if there is an integer $m\geq1$ with $A+m=A$.

:::{prf:theorem} Tilings of the integers
:label: thm-tilings-of-integers-periodic

Let $F$ be a finite nonempty subset of $\mathbb{Z}$, and let $A\subseteq\mathbb{Z}$ with $A\oplus F=\mathbb{Z}$. Then $A$ is periodic.
More precisely, there is an integer $m$ with $1\leq m\leq2^{\max F-\min F}$ and $A+m=A$.
:::

:::{prf:proof}
We can replace $F$ by $F-\min F$ and $A$ by $A+\min F$, and so we assume that $\min F=0$. Let $d=\max F$. If $d=0$, then $F=\{0\}$ and
$A=\mathbb{Z}$, and $m=1$ has the property. Let $d\geq1$. For $n\in\mathbb{Z}$ let

$$
W_n=\{j\in\{0,\dots,d-1\}:n+j\in A\}.
$$

We show that $W_n$ determines $W_{n+1}$ and $W_{n-1}$.

There is exactly one pair $(a,f)\in A\times F$ with $a+f=n+d$, and we have $n\leq a\leq n+d$. If $n+d\in A$, this pair is $(n+d,0)$. So
$n+d\in A$ if and only if there is no $a\in A$ with $n\leq a\leq n+d-1$ and $n+d-a\in F$. This condition depends only on $W_n$. Hence
$W_n$ determines $W_{n+1}$.

There is exactly one pair $(a,f)\in A\times F$ with $a+f=n-1+d$, and we have $n-1\leq a\leq n-1+d$. Since $d\in F$, this pair is $(n-1,d)$
if $n-1\in A$. So $n-1\in A$ if and only if there is no $a\in A$ with $n\leq a\leq n+d-1$ and $n-1+d-a\in F$. This condition depends only
on $W_n$ too, and so $W_n$ determines $W_{n-1}$.

There are only $2^d$ subsets of $\{0,\dots,d-1\}$. So two of the $2^d+1$ sets $W_0,W_1,\dots,W_{2^d}$ are equal, say $W_n=W_{n+m}$ with
$1\leq m\leq2^d$. By induction in both directions we get $W_j=W_{j+m}$ for all $j\in\mathbb{Z}$. Since $j\in A$ is equivalent to
$0\in W_j$, this means that $A+m=A$.
:::

If $A+m=A$, then $A$ is a union of residue classes modulo $m$. So the question whether a given finite set $F$ tiles $\mathbb{Z}$ is a
question about finitely many finite groups $\mathbb{Z}/m\mathbb{Z}$, and it can be decided by an algorithm. In $\mathbb{Z}^d$ a tiling is
called periodic if $A$ is invariant under the translations by the elements of a subgroup of finite index. For $d\geq2$ there are tilings
of $\mathbb{Z}^d$ by translates of a finite set that are not periodic. For example, in a tiling of $\mathbb{Z}^2$ by translates of
$\{(0,0),(1,0)\}$ the rows can be shifted independently of each other.

:::{prf:theorem} Extension theorem
:label: thm-tiling-extension

Let $\mathcal{P}=(T_i,S_i)_{i\in I}$ be a protoset such that no set $T_i$ is empty. Suppose that every point of $X$ belongs to only
finitely many placed tiles of $\mathcal{P}$, and that for every finite set $E\subseteq X$ there is a packing $\mathcal{T}_E$ of
$\mathcal{P}$ whose tiles cover $E$. Then there is a tiling of $X$ by $\mathcal{P}$.

The condition that every point belongs to only finitely many placed tiles is satisfied if $X$ is the group $G$ with the action by
multiplication from the left, $I$ is finite, and every set $T_i$ is finite.
:::

:::{prf:proof}
For $x\in X$ let $Y_x$ be the finite set of the placed tiles to which $x$ belongs. For every finite set $E\subseteq X$ and every $x\in E$
let $f_E(x)$ be the tile of $\mathcal{T}_E$ to which $x$ belongs. By {prf:ref}`thm-rado-selection` there is a function $f$ on $X$ with
$f(x)\in Y_x$ for all $x$ and with the following property: for every finite set $E\subseteq X$ there is a finite set $E'$ with
$E\subseteq E'\subseteq X$ such that $f(x)=f_{E'}(x)$ for all $x\in E$.

Let $\mathcal{T}=\{f(x):x\in X\}$. Every point $x$ belongs to the tile $f(x)$ of $\mathcal{T}$. Let $x,y\in X$ be such that the tiles
$f(x)$ and $f(y)$ have a common point. For $E=\{x,y\}$ we get a set $E'$ as above. The tiles $f(x)=f_{E'}(x)$ and $f(y)=f_{E'}(y)$ belong
to the packing $\mathcal{T}_{E'}$, and so they are equal. Hence $\mathcal{T}$ is a tiling of $X$.

Now let $X=G$, and let $I$ and all sets $T_i$ be finite. If $x\in G$ belongs to the placed tile $(i,gS_i)$, then $x=gt$ for some
$t\in T_i$, and so $g=xt^{-1}$. There are only finitely many such pairs $(i,t)$, and so $x$ belongs to only finitely many placed tiles.
:::

For example, a finite set $F$ tiles $\mathbb{Z}^d$ by translations if for every $n$ the cube $\{-n,\dots,n\}^d$ can be covered by disjoint
translates of $F$, because every finite subset of $\mathbb{Z}^d$ is contained in such a cube.

% history

The standard work on tilings of the plane is the book of Grünbaum and Shephard {cite:p}`GrunbaumShephard1987`. The word *protoset* is
used by Goodman-Strauss, who considers tilings of a metric space with a group of isometries (Section 1 of {cite}`GoodmanStrauss2000`).

According to Coven and Meyerowitz, {prf:ref}`thm-tilings-of-integers-periodic` was found by Hajós and by De Bruijn in 1950, and then
again by Swenson and by Newman. The bound $2^{\max F-\min F}$ comes from Newman's proof (Lemma 1.2 of
{cite}`CovenMeyerowitz1999`), which appeared in 1977 (Theorem 2, p. 108 of {cite}`Newman1977`).
The periodic tiling conjecture says that a finite set that tiles $\mathbb{Z}^d$ by translations has also a periodic
tiling of $\mathbb{Z}^d$. It is true for $d=1$ by Newman's theorem and for $d=2$ by a theorem of Bhattacharya. Greenfeld and Tao proved in
2024 that it is false if $d$ is sufficiently large {cite:p}`GreenfeldTao2024`. For protosets with several tiles the corresponding statement
already fails in the plane: Wang had conjectured that a finite set of square tiles with coloured edges that tiles the plane admits a
periodic tiling, and Berger gave a counterexample with 20426 tiles (Section 1 of {cite}`GreenfeldTao2024`).

% formalisation-note

Prototiles, protosets, and placed tiles are formalised in Mathlib by Joseph Myers in the file
`Mathlib/Combinatorics/Tiling/Tile.lean`. The file does not contain tilings yet. The definitions of prototiles, protosets, and
placed tiles on this page follow it.
