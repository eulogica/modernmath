(sec-multilinear-currying)=
# Currying of multilinear maps

A map of several variables can be regarded as a map of some of the variables whose values are maps of the remaining ones. For bounded
multilinear maps between normed spaces this passage, which is called *currying*, preserves the norm. It identifies bounded bilinear
maps with operators whose values are operators, and bounded bilinear forms with operators into a dual space. This page also treats
permutations of the variables, symmetric multilinear maps, and the composition of operators as a bilinear map.

This page contains the following statements.

* {prf:ref}`thm-multilinear-currying`: currying is an isometric isomorphism.
* {prf:ref}`cor-multilinear-currying-variable`: currying with respect to one variable.
* {prf:ref}`prop-multilinear-permutation`: permutations of the variables, and symmetric maps.
* {prf:ref}`prop-bilinear-maps-operators`: bilinear maps and operators.
* {prf:ref}`cor-bilinear-forms-duals`: bilinear forms and operators into dual spaces.
* {prf:ref}`prop-composition-bilinear`: composition of operators.

The conventions are those of the page on bounded multilinear maps: $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, all spaces are normed
spaces over $\mathbb{F}$, and $L(E_1,\dots,E_n;F)$ is the space of bounded multilinear maps with its norm
({prf:ref}`def-bounded-multilinear-map`). For a set $I=\{i_1<\dots<i_k\}\subseteq\{1,\dots,n\}$ we write $L((E_i)_{i\in I};F)$ for
$L(E_{i_1},\dots,E_{i_k};F)$.

:::{prf:theorem} Currying
:label: thm-multilinear-currying

Let $n\geq2$, let $E_1,\dots,E_n$ and $F$ be normed spaces, and let $\{1,\dots,n\}=I\cup J$ with nonempty disjoint sets $I$ and $J$. For
$f\in L(E_1,\dots,E_n;F)$ and $x'=(x_i)_{i\in I}$ let $f_I(x')$ be the map

$$
(x_j)_{j\in J}\mapsto f(x_1,\dots,x_n)
$$

from $\prod_{j\in J}E_j$ to $F$. Then $f\mapsto f_I$ is an isometric isomorphism of $L(E_1,\dots,E_n;F)$ onto
$L\bigl((E_i)_{i\in I};L((E_j)_{j\in J};F)\bigr)$.
:::

:::{prf:proof}
Write $x=(x',x'')$ with $x'=(x_i)_{i\in I}$ and $x''=(x_j)_{j\in J}$. Let $f\in L(E_1,\dots,E_n;F)$. For fixed $x'$ the map $f_I(x')$ is
multilinear, and it is bounded, since $\|f(x',x'')\|\leq\|f\|\prod_{i\in I}\|x_i\|\prod_{j\in J}\|x_j\|$. The map $x'\mapsto f_I(x')$ is
multilinear, because $f$ is linear in each of the variables $x_i$ with $i\in I$. Conversely, let $g$ be a multilinear map from
$\prod_{i\in I}E_i$ to $L((E_j)_{j\in J};F)$. Then $f(x',x'')=g(x')(x'')$ defines a multilinear map $f$ from $E_1\times\dots\times E_n$ to
$F$. In both cases

$$
\sup_{x'}\|f_I(x')\|=\sup_{x'}\sup_{x''}\|f(x',x'')\|=\|f\|\in[0,\infty],
$$

where the suprema are over all $x'$ and $x''$ whose coordinates have norm at most $1$. So $f$ is bounded if and only if $f_I$ is bounded,
and then their norms are equal. The map $f\mapsto f_I$ is linear, and it is surjective because $g=f_I$ for the map $f$ defined by $g$.
:::

:::{prf:corollary} Currying with respect to one variable
:label: cor-multilinear-currying-variable

Let $E_1,\dots,E_n$, $F$, and $G$ be normed spaces.

1. If $n\geq2$ and $1\leq p\leq n$, there are canonical isometric isomorphisms

   $$
   L(E_1,\dots,E_n;F)\cong B\bigl(E_p,L((E_j)_{j\neq p};F)\bigr)\cong L\bigl((E_j)_{j\neq p};B(E_p,F)\bigr).
   $$

1. For $T\in B(G,L(E_1,\dots,E_n;F))$ let $T'(x)(z)=T(z)(x)$ for $x\in E_1\times\dots\times E_n$ and $z\in G$. Then $T\mapsto T'$ is an
   isometric isomorphism of $B(G,L(E_1,\dots,E_n;F))$ onto $L(E_1,\dots,E_n;B(G,F))$.
:::

:::{prf:proof}
(1) These are the cases $I=\{p\}$ and $J=\{p\}$ of {prf:ref}`thm-multilinear-currying`. (2) By (1), applied to the $n+1$ spaces
$G,E_1,\dots,E_n$ and the variable in $G$, both spaces are isometrically isomorphic to $L(G,E_1,\dots,E_n;F)$. The composite isomorphism
is $T\mapsto T'$.
:::

:::{prf:proposition} Permutations of the variables
:label: prop-multilinear-permutation

Let $E_1,\dots,E_n$, $E$, and $F$ be normed spaces, and let $\sigma$ be a permutation of $\{1,\dots,n\}$.

1. For $f\in L(E_1,\dots,E_n;F)$ let $f'(x_{\sigma(1)},\dots,x_{\sigma(n)})=f(x_1,\dots,x_n)$ for $x_i\in E_i$. Then $f\mapsto f'$ is
   an isometric isomorphism of $L(E_1,\dots,E_n;F)$ onto $L(E_{\sigma(1)},\dots,E_{\sigma(n)};F)$.
1. For $f\in L^n(E;F)$ let $(\sigma f)(x_1,\dots,x_n)=f(x_{\sigma(1)},\dots,x_{\sigma(n)})$. This defines an action of the group of all
   permutations of $\{1,\dots,n\}$ on $L^n(E;F)$ by isometric isomorphisms.
1. The map $f\in L^n(E;F)$ is *symmetric* if $\sigma f=f$ for all $\sigma$. The symmetric maps form a closed linear subspace of
   $L^n(E;F)$. It is a Banach space if $F$ is a Banach space.
:::

:::{prf:proof}
(1) The map $f'$ is multilinear, and $\|f'\|=\|f\|$, because both are suprema of the same set of numbers. The inverse is given by
$\sigma^{-1}$. (2) Regard a point of $E^n$ as a function $x\colon\{1,\dots,n\}\to E$. Then $(\sigma f)(x)=f(x\circ\sigma)$, and so
$(\tau(\sigma f))(x)=(\sigma f)(x\circ\tau)=f(x\circ\tau\circ\sigma)=((\tau\sigma)f)(x)$. By (1) the map $f\mapsto\sigma f$ is an
isometric isomorphism. (3) The set of symmetric maps is the intersection of the kernels of the operators $f\mapsto\sigma f-f$, and closed
subspaces of Banach spaces are Banach spaces. The space $L^n(E;F)$ is a Banach space if $F$ is one, by
{prf:ref}`prop-multilinear-map-space`.
:::

:::{prf:proposition} Bilinear maps and operators
:label: prop-bilinear-maps-operators

Let $E$, $G$, and $F$ be normed spaces.

1. For $b\in L(E,G;F)$ let $b_1(x)(y)=b(x,y)$ and $b_2(y)(x)=b(x,y)$ for $x\in E$ and $y\in G$. The maps $b\mapsto b_1$ and
   $b\mapsto b_2$ are isometric isomorphisms of $L(E,G;F)$ onto $B(E,B(G,F))$ and onto $B(G,B(E,F))$.
1. The *flip* of $S\in B(E,B(G,F))$ is the operator $S'\in B(G,B(E,F))$ with $S'(y)(x)=S(x)(y)$ for $x\in E$ and $y\in G$. Then
   $\|S'\|=\|S\|$ and $S''=S$.
:::

:::{prf:proof}
(1) This is {prf:ref}`cor-multilinear-currying-variable`(1) for $n=2$ and $p=1,2$. (2) If $S=b_1$, then $S'=b_2$. So the claims
follow from (1).
:::

:::{prf:corollary} Bilinear forms and dual spaces
:label: cor-bilinear-forms-duals

Let $E$ and $G$ be normed spaces. Then there are canonical isometric isomorphisms

$$
L(E,G;\mathbb{F})\cong B(E,G^*)\cong B(G,E^*).
$$

The flip of an operator $S\in B(E,G^*)$ is $S^*J\in B(G,E^*)$, where $J\colon G\to G^{**}$ is the canonical embedding and
$S^*\colon G^{**}\to E^*$ is the adjoint of $S$. In particular, the bilinear form $(\varphi,x)\mapsto\varphi(x)$ on $E^*\times E$
corresponds to the identity of $E^*$ and to the canonical embedding of $E$ in $E^{**}$.
:::

:::{prf:proof}
The first claim is {prf:ref}`prop-bilinear-maps-operators` with $F=\mathbb{F}$. For $x\in E$ and $y\in G$ we have
$(S^*Jy)(x)=(Jy)(Sx)=(Sx)(y)$. So $S^*J$ is the flip of $S$. If $S$ is the identity of $E^*$, its flip is
$x\mapsto(\varphi\mapsto\varphi(x))$, which is the canonical embedding of $E$ in $E^{**}$.
:::

:::{prf:proposition} Composition of operators
:label: prop-composition-bilinear

Let $D$, $E$, $F$, and $G$ be normed spaces.

1. The composition $(S,T)\mapsto ST$ is a bounded bilinear map from $B(E,F)\times B(D,E)$ to $B(D,F)$. Its norm is at most $1$, and it
   is equal to $1$ if $D$, $E$, and $F$ are not $0$. So if $S_k\to S$ in $B(E,F)$ and $T_k\to T$ in $B(D,E)$, then $S_kT_k\to ST$ in
   $B(D,F)$.
1. Let $b\in L(E,G;F)$. For $T\in B(D,E)$ and $y\in G$ let $b_{T,y}(x)=b(Tx,y)$. The map $(T,y)\mapsto b_{T,y}$ is a bounded bilinear
   map from $B(D,E)\times G$ to $B(D,F)$ of norm at most $\|b\|$.
:::

:::{prf:proof}
(1) The map is bilinear, and $\|STx\|\leq\|S\|\,\|T\|\,\|x\|$. So its norm is at most $1$, and it is continuous by
{prf:ref}`prop-bounded-multilinear-maps`. If the spaces are not $0$, choose vectors $e\in E$ and $z\in F$ of norm $1$, a functional
$\varphi\in D^*$ of norm $1$, and a functional $\psi\in E^*$ of norm $1$ with $\psi(e)=1$. They exist by
{prf:ref}`cor-norming-functionals`. For $Tx=\varphi(x)e$ and $Sv=\psi(v)z$ we have $\|T\|=\|S\|=1$ and $STx=\varphi(x)z$, so that
$\|ST\|=1$. (2) The map is bilinear, and $\|b(Tx,y)\|\leq\|b\|\,\|T\|\,\|x\|\,\|y\|$.
:::

For $D=E=F$ part (1) says that the multiplication of $B(E)$ is jointly continuous for the norm, as in every normed algebra
({prf:ref}`prop-multilinear-examples`).

% history

In the book of Loomis and Sternberg the passage from a bilinear map $U\times V\to W$ to linear maps from $U$ to $\operatorname{Hom}(V,W)$
and from $V$ to $\operatorname{Hom}(U,W)$ is called duality (Chapter 1, Theorem 6.1 of {cite}`LoomisSternberg1990`). For normed spaces the
isometric isomorphism for one variable is in Proposition 23.2.3 of {cite}`VelazquezSandovalDiaz2026`, and the one for two blocks of variables
is in Lemma A.2.5 of {cite}`Walter2013`. In both places it is used to regard higher derivatives as multilinear maps. That the composition of
operators between normed spaces is a continuous bilinear map is (Corollary 3.3.6 of {cite}`Walter2013`). In the theory of tensor products of
Banach spaces the isometric identification of bounded bilinear forms with operators into a dual space describes the dual of the projective
tensor product (Section A.1, p. 439 of {cite}`Pisier2020`).

% formalisation-note

In Mathlib, currying of bounded multilinear maps is in `Mathlib/Analysis/Normed/Module/Multilinear/Curry.lean` by Sébastien
Gouëzel. Bilinear maps as operators with values in operators, their flips, and the composition of operators are in
`Mathlib/Analysis/Normed/Operator/Bilinear.lean` by Jan-David Salchow, Sébastien Gouëzel, and Jean Lo.
