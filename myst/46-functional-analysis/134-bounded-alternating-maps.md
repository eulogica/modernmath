(sec-bounded-alternating-maps)=
# Bounded alternating maps

A multilinear map is alternating if it vanishes whenever two of its arguments are equal. The bounded alternating maps on a normed space
form a closed subspace of the space of bounded multilinear maps, and the alternatization gives a projection onto it. This page treats
these spaces, the passage from an alternating map of $n+1$ variables to an operator whose values are alternating maps of $n$ variables,
and the converse passage, which is an alternating sum. For differential forms this alternating sum gives the exterior derivative.

This page contains the following statements.

* {prf:ref}`def-alternating-map`: alternating maps.
* {prf:ref}`prop-alternating-characterisations`: characterisations of alternating maps.
* {prf:ref}`prop-alternating-map-space`: the space of bounded alternating maps.
* {prf:ref}`thm-alternatization`: the alternatization.
* {prf:ref}`prop-alternating-currying`: currying of alternating maps.
* {prf:ref}`prop-alternating-uncurrying`: the alternating sum of an operator with alternating values.
* {prf:ref}`thm-alternating-uncurrying-twice`: the alternating sum applied twice.

Throughout, $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, $E$ and $F$ are normed spaces over $\mathbb{F}$, and $L^n(E;F)$ is the space of
bounded $n$-linear maps from $E^n$ to $F$ with its norm ({prf:ref}`def-bounded-multilinear-map`). The sign of a permutation $\sigma$
is $\operatorname{sgn}(\sigma)$. A hat over a variable means that this variable is left out.

:::{prf:definition} Alternating map
:label: def-alternating-map

Let $n\geq1$. A multilinear map $f\colon E^n\to F$ is *alternating* if $f(x_1,\dots,x_n)=0$ for all $x_1,\dots,x_n\in E$ such that
$x_i=x_j$ for some $i\neq j$. The set of all bounded alternating maps from $E^n$ to $F$ is denoted by $\operatorname{Alt}^n(E;F)$, and
$\operatorname{Alt}^0(E;F)=F$.
:::

For $n=1$ the condition is empty, and $\operatorname{Alt}^1(E;F)=B(E,F)$.

:::{prf:proposition} Characterisations
:label: prop-alternating-characterisations

Let $n\geq2$. For a multilinear map $f\colon E^n\to F$ the following are equivalent:

1. $f$ is alternating;
1. $f(x_1,\dots,x_n)=0$ if $x_i=x_{i+1}$ for some $i<n$;
1. $f(x_{\sigma(1)},\dots,x_{\sigma(n)})=\operatorname{sgn}(\sigma)f(x_1,\dots,x_n)$ for all $x_1,\dots,x_n\in E$ and all permutations
   $\sigma$ of $\{1,\dots,n\}$;
1. $f(x_1,\dots,x_n)=0$ if $x_1,\dots,x_n$ are linearly dependent.
:::

:::{prf:proof}
Clearly (1) implies (2). Assume (2). If all variables except two neighbours are fixed, $f$ gives a bilinear map $b$ with $b(x,x)=0$ for
all $x\in E$. So $0=b(x+y,x+y)=b(x,y)+b(y,x)$. This is (3) for the permutations that exchange $i$ and $i+1$. If (3) holds for $\sigma$ and
$\tau$, it holds for $\sigma\tau$, because
$f(x_{\sigma(\tau(1))},\dots,x_{\sigma(\tau(n))})=\operatorname{sgn}(\tau)f(x_{\sigma(1)},\dots,x_{\sigma(n)})$. The permutations that
exchange two neighbours generate the group of all permutations, so (3) holds. Assume (3), and let $x_i=x_j$ with $i\neq j$. For the
permutation that exchanges $i$ and $j$ we obtain $f(x_1,\dots,x_n)=-f(x_1,\dots,x_n)$. So this value is $0$, and (1) holds. Assume (1),
and let $x_1,\dots,x_n$ be linearly dependent. Then some $x_i$ is a linear combination of the other ones, and $f(x_1,\dots,x_n)$ is the
same linear combination of values of $f$ at points with two equal coordinates. So (4) holds. Clearly (4) implies (1).
:::

:::{prf:proposition} The space of bounded alternating maps
:label: prop-alternating-map-space

Let $n\geq1$.

1. $\operatorname{Alt}^n(E;F)$ is a closed linear subspace of $L^n(E;F)$. It is a Banach space if $F$ is a Banach space.
1. Let $D$ and $G$ be normed spaces, $u\in B(D,E)$, $T\in B(F,G)$, and $f\in\operatorname{Alt}^n(E;F)$. The map
   $u^*f(y_1,\dots,y_n)=f(uy_1,\dots,uy_n)$ belongs to $\operatorname{Alt}^n(D;F)$, and $\|u^*f\|\leq\|u\|^n\|f\|$. The map $T\circ f$
   belongs to $\operatorname{Alt}^n(E;G)$, and $\|T\circ f\|\leq\|T\|\,\|f\|$.
1. If $E$ has finite dimension $d<n$, then $\operatorname{Alt}^n(E;F)=0$.
1. Let $E$ have finite dimension $d\geq n$, and let $e_1,\dots,e_d$ be a basis of $E$. Every alternating map from $E^n$ to $F$ is
   bounded, and

   $$
   f\mapsto\bigl(f(e_{i_1},\dots,e_{i_n})\bigr)_{1\leq i_1<\dots<i_n\leq d}
   $$

   is a linear bijection from $\operatorname{Alt}^n(E;F)$ onto the space of families in $F$ with $\binom dn$ members.
:::

:::{prf:proof}
(1) For fixed $x_1,\dots,x_n$ the map $f\mapsto f(x_1,\dots,x_n)$ is linear and continuous on $L^n(E;F)$. So $\operatorname{Alt}^n(E;F)$
is an intersection of closed linear subspaces. The second claim follows from {prf:ref}`prop-multilinear-map-space`. (2) Clearly
$u^*f$ and $T\circ f$ are alternating, and the inequalities are in {prf:ref}`prop-multilinear-composition`. For $n=1$ the claims
(3) and (4) are clear, so let $n\geq2$ in their proofs. (3) Any $n$ vectors in $E$ are linearly dependent, so the claim follows from
{prf:ref}`prop-alternating-characterisations`.

(4) Multilinear maps on spaces of finite dimension are bounded, by {prf:ref}`prop-multilinear-examples`. A multilinear map is
determined by its values at the points whose coordinates belong to the basis. If $f$ is alternating, these values are $0$ if two
coordinates are equal, and the other ones are determined by the values for increasing indices, by
{prf:ref}`prop-alternating-characterisations`(3). So the map is injective. Let $e_1^*,\dots,e_d^*$ be the dual basis, and let
elements $z_I\in F$ be given for all $I=\{i_1<\dots<i_n\}\subseteq\{1,\dots,d\}$. The map

$$
f(x_1,\dots,x_n)=\sum_I\det\bigl(e_{i_a}^*(x_b)\bigr)_{a,b=1}^n\,z_I
$$

is multilinear and alternating, because determinants have these properties as functions of the columns. Let $x_b=e_{j_b}$ for a set
$J=\{j_1<\dots<j_n\}$. If $I=J$, the matrix is the unit matrix. If $I\neq J$, some $i_a$ does not belong to $J$, and the row of this index
is $0$. So $f(e_{j_1},\dots,e_{j_n})=z_J$, and the map is surjective.
:::

:::{prf:theorem} Alternatization
:label: thm-alternatization

Let $n\geq1$. For $f\in L^n(E;F)$ let

$$
Af(x_1,\dots,x_n)=\sum_\sigma\operatorname{sgn}(\sigma)f(x_{\sigma(1)},\dots,x_{\sigma(n)}),
$$

where $\sigma$ runs over the permutations of $\{1,\dots,n\}$.

1. $Af\in\operatorname{Alt}^n(E;F)$, and $A$ is a bounded operator from $L^n(E;F)$ to $\operatorname{Alt}^n(E;F)$ with $\|A\|\leq n!$.
1. If $f$ is alternating, then $Af=n!\,f$.
1. The operator $\frac1{n!}A$ is a projection of $L^n(E;F)$ onto $\operatorname{Alt}^n(E;F)$. Its norm is $1$ if
   $\operatorname{Alt}^n(E;F)\neq0$, and then $\|A\|=n!$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-multilinear-permutation` every term is a bounded multilinear map with the norm $\|f\|$, and there are $n!$
terms. So $\|Af\|\leq n!\,\|f\|$. For a permutation $\tau$ we have

$$
Af(x_{\tau(1)},\dots,x_{\tau(n)})=\sum_\sigma\operatorname{sgn}(\sigma)f(x_{\tau\sigma(1)},\dots,x_{\tau\sigma(n)})
=\operatorname{sgn}(\tau)Af(x_1,\dots,x_n),
$$

because $\operatorname{sgn}(\sigma)=\operatorname{sgn}(\tau)\operatorname{sgn}(\tau\sigma)$. By
{prf:ref}`prop-alternating-characterisations` the map $Af$ is alternating if $n\geq2$, and for $n=1$ there is nothing to show. (2)
By the same proposition every term of the sum is $f(x_1,\dots,x_n)$. (3) By (1) and (2) the operator $P=\frac1{n!}A$ has values in
$\operatorname{Alt}^n(E;F)$, it is the identity on this subspace, and $\|P\|\leq1$.
:::

:::{prf:proposition} Currying of alternating maps
:label: prop-alternating-currying

Let $n\geq1$. For $f\in\operatorname{Alt}^{n+1}(E;F)$ and $x\in E$ let $\iota_xf(x_1,\dots,x_n)=f(x,x_1,\dots,x_n)$.

1. The map $f\mapsto(x\mapsto\iota_xf)$ is a linear isometry of $\operatorname{Alt}^{n+1}(E;F)$ into $B(E,\operatorname{Alt}^n(E;F))$.
1. Its range is the set of all $T\in B(E,\operatorname{Alt}^n(E;F))$ such that $T(x)(x,x_2,\dots,x_n)=0$ for all
   $x,x_2,\dots,x_n\in E$.
1. If $n\geq2$, then $\iota_x\iota_xf=0$ and $\iota_x\iota_yf=-\iota_y\iota_xf$ for $x,y\in E$.
:::

:::{prf:proof}
(1) Clearly $\iota_xf$ is alternating. The claim follows from {prf:ref}`cor-multilinear-currying-variable`(1), because the norm of
$\operatorname{Alt}^n(E;F)$ is the norm of $L^n(E;F)$. (2) The condition holds for the operators in the range. Assume that $T$ satisfies
it, and let $f(x_0,\dots,x_n)=T(x_0)(x_1,\dots,x_n)$. This is a bounded multilinear map, and it is $0$ if two neighbouring variables are
equal: for $x_0=x_1$ by the condition, and for $x_i=x_{i+1}$ with $i\geq1$ because $T(x_0)$ is alternating. By
{prf:ref}`prop-alternating-characterisations` the map $f$ is alternating, and $T(x)=\iota_xf$. (3) We have
$\iota_x\iota_yf(x_1,\dots,x_{n-1})=f(y,x,x_1,\dots,x_{n-1})$. So the claims follow from
{prf:ref}`prop-alternating-characterisations`.
:::

For $n=1$ claim (2) says that the bounded alternating bilinear maps correspond to the operators $T\in B(E,B(E,F))$ with $T(x)x=0$ for all
$x\in E$.

:::{prf:proposition} Alternating sums
:label: prop-alternating-uncurrying

Let $n\geq0$. For $T\in B(E,\operatorname{Alt}^n(E;F))$ and $x_0,\dots,x_n\in E$ let

$$
T^\wedge(x_0,\dots,x_n)=\sum_{i=0}^n(-1)^iT(x_i)(x_0,\dots,\widehat{x_i},\dots,x_n).
$$

1. The map $T^\wedge$ belongs to $\operatorname{Alt}^{n+1}(E;F)$, and $T\mapsto T^\wedge$ is a bounded operator with
   $\|T^\wedge\|\leq(n+1)\|T\|$.
1. If $n\geq1$, $f\in\operatorname{Alt}^{n+1}(E;F)$, and $T(x)=\iota_xf$ for $x\in E$, then $T^\wedge=(n+1)f$.
:::

:::{prf:proof}
(1) The map $T^\wedge$ is multilinear, and each of its $n+1$ terms has norm at most $\|T\|\,\|x_0\|\cdots\|x_n\|$. Let $x_j=x_{j+1}$. The
terms with $i\neq j,j+1$ are $0$, because $T(x_i)$ is alternating. The terms for $i=j$ and $i=j+1$ have opposite signs, and
$T(x_j)(x_0,\dots,\widehat{x_j},\dots,x_n)=T(x_{j+1})(x_0,\dots,\widehat{x_{j+1}},\dots,x_n)$. So $T^\wedge(x_0,\dots,x_n)=0$, and
$T^\wedge$ is alternating by {prf:ref}`prop-alternating-characterisations`. (2) The permutation that moves $x_i$ to the first place
and keeps the order of the other variables has the sign $(-1)^i$. So $f(x_i,x_0,\dots,\widehat{x_i},\dots,x_n)=(-1)^if(x_0,\dots,x_n)$ for
$0\leq i\leq n$, and every term of $T^\wedge$ is $f$.
:::

So $T\mapsto\frac1{n+1}T^\wedge$ is a projection of norm at most $1$ of $B(E,\operatorname{Alt}^n(E;F))$ onto the isometric copy of
$\operatorname{Alt}^{n+1}(E;F)$ in {prf:ref}`prop-alternating-currying`, for $n\geq1$.

:::{prf:theorem} Alternating sums applied twice
:label: thm-alternating-uncurrying-twice

Let $n\geq0$, and let $S\in B\bigl(E,B(E,\operatorname{Alt}^n(E;F))\bigr)$ satisfy $S(x)(y)=S(y)(x)$ for all $x,y\in E$. Let
$S_1(x)=S(x)^\wedge\in\operatorname{Alt}^{n+1}(E;F)$ for $x\in E$. Then $S_1\in B(E,\operatorname{Alt}^{n+1}(E;F))$ and $(S_1)^\wedge=0$.
:::

:::{prf:proof}
By {prf:ref}`prop-alternating-uncurrying`(1) the map $S_1$ is a bounded operator. For $i\neq j$ let $r_{ij}$ be the point
$(x_0,\dots,x_{n+1})$ without the coordinates $x_i$ and $x_j$. In the sequence $x_0,\dots,\widehat{x_i},\dots,x_{n+1}$ the element $x_j$
has the place $j$ if $j<i$, and the place $j-1$ if $j>i$, where the places are counted from $0$. So

$$
(S_1)^\wedge(x_0,\dots,x_{n+1})=\sum_{j<i}(-1)^{i+j}S(x_i)(x_j)(r_{ij})-\sum_{j>i}(-1)^{i+j}S(x_i)(x_j)(r_{ij}).
$$

If we exchange the names of $i$ and $j$ in the second sum, its terms are $(-1)^{i+j}S(x_j)(x_i)(r_{ij})$ with $j<i$. By the symmetry of
$S$ the two sums are equal.
:::

Let $W\subseteq E$ be open, and let $\omega\colon W\to\operatorname{Alt}^n(E;F)$ be smooth ({prf:ref}`def-frechet-derivative`). The
*exterior derivative* of $\omega$ is the map $d\omega\colon W\to\operatorname{Alt}^{n+1}(E;F)$ with $d\omega(x)=(D\omega(x))^\wedge$.
The operator $D(D\omega)(x)$ satisfies the symmetry condition of {prf:ref}`thm-alternating-uncurrying-twice`, because second
derivatives are symmetric. Since $T\mapsto T^\wedge$ is a bounded operator, the derivative of $d\omega$ at $x$ is
$h\mapsto\bigl(D(D\omega)(x)h\bigr)^\wedge$. So the theorem gives $d(d\omega)=0$.

% history

In textbooks on calculus and on manifolds alternating maps are treated on spaces of finite dimension. The characterisations and the
projection onto the alternating maps are in Lemma 14.1 and Proposition 14.3 of {cite}`Lee2013` and in Chapter 7,
Section 5 of {cite}`LoomisSternberg1990`, and a basis is in Proposition 14.8 of {cite}`Lee2013`. In both books the projection is defined with the
factor $1/n!$. In the book of Lang differential forms are treated on Banach spaces and on manifolds modelled on them. The local formula
for the exterior derivative is the alternating sum of this page (Chapter V, Proposition 3.2 of {cite}`Lang1999`), and $d(d\omega)=0$ is
(Chapter V, Proposition 3.5 of {cite}`Lang1999`). The symmetry of the second derivative, which is used above for $d(d\omega)=0$, is
(Theorem 23.2.10 of {cite}`VelazquezSandovalDiaz2026`).

% formalisation-note

In Mathlib, alternating maps are in `Mathlib/LinearAlgebra/Alternating/Basic.lean` by Eric Wieser and Zhangir Azerbayev. Bounded
alternating maps are in `Mathlib/Analysis/Normed/Module/Alternating/Basic.lean` by Sébastien Gouëzel, Yury Kudryashov, Heather
Macbeth, and Patrick Massot, and in `Mathlib/Topology/Algebra/Module/Alternating/Topology.lean` by Yury Kudryashov. Currying is in
`Mathlib/Analysis/Normed/Module/Alternating/Curry.lean` by Yury Kudryashov and Eric Wieser, and the alternating sums are in
`Mathlib/Analysis/Normed/Module/Alternating/Uncurry/Fin.lean` by Yury Kudryashov. The bound
for the norm of the alternatization and the forms of degree greater than the dimension are
linked to Tau Ceti, to the files
`TauCeti/Topology/Algebra/Module/Alternating/TopDegree.lean` and
`TauCeti/Analysis/Normed/Module/Alternating/Alternatization.lean`. That a map which changes
sign when two neighbouring variables are exchanged vanishes where these variables are equal
is linked to the file `TauCeti/LinearAlgebra/Alternating/Basic.lean`.
