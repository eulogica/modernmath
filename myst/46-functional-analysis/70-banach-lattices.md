(sec-banach-lattices)=
# Banach lattices

In the spaces $C(K)$ and $L^p(\mu)$ any two functions have a pointwise maximum, and the norm of a function depends only on its absolute
value. Banach lattices are the abstract form of this situation. This page treats their order structure, positive operators, and the lattice
structure of the dual, the extension of real lattice homomorphisms from ideals ({prf:ref}`lem-character-ideal-extension`), Kakutani's
representation of the AM-spaces by continuous functions and the calculus of homogeneous functions that it gives, atoms
([](#sec-lattice-atoms)), complex Banach lattices, order continuous norms and their description by copies of $\ell^\infty$
({prf:ref}`thm-order-continuity-ell-infinity`), $p$-convexity and $p$-concavity, and the eigenvectors of positive contractions. Ordered
Banach spaces that need not be lattices are the subject of [](#sec-ordered-banach-spaces).

Vector spaces are real, except in [](#sec-complex-banach-lattices)
and [](#sec-positive-contractions), and $\mathbb{N}=\{1,2,\dots\}$.

(sec-vector-lattices)=
## Vector lattices

:::{prf:definition} Vector lattice
:label: def-vector-lattice

An *ordered vector space* is a real vector space $E$ with a partial order such that
$x\leq y$ implies $x+z\leq y+z$ and $ax\leq ay$ for all $z\in E$ and all real $a\geq0$. It is a
*vector lattice*, or *Riesz space*, if any two elements $x,y$ have a least upper bound
$x\vee y$ and a greatest lower bound $x\wedge y$. The elements of $E_+=\{x\in E:x\geq0\}$ are
called *positive*, and for $x\in E$ the elements

$$
 x^+=x\vee0,\qquad x^-=(-x)\vee0,\qquad |x|=x\vee(-x)
$$

are the *positive part*, the *negative part*, and the *modulus* of $x$. Two
elements $x,y$ are *disjoint*, written $x\perp y$, if $|x|\wedge|y|=0$. For $x\leq y$ the
set $[x,y]=\{z\in E:x\leq z\leq y\}$ is an *order interval*, and a subset of $E$ is
*order bounded* if it is contained in an order interval. For a net $(x_i)$ we write
$x_i\uparrow x$ if it is increasing, that is, $x_i\leq x_j$ for $i\leq j$, with supremum $x$,
and $x_i\downarrow x$ if it is decreasing, that is, $x_j\leq x_i$ for $i\leq j$, with infimum
$x$.

The vector lattice $E$ is *Archimedean* if $x\leq0$ whenever $x,y\in E$ and $nx\leq y$ for
all $n\in\mathbb{N}$. It is *Dedekind complete* if every non-empty order bounded subset has
a supremum and an infimum, and *$\sigma$-Dedekind complete* if this holds for every order
bounded sequence.
:::

The additive group of a vector lattice is a commutative lattice-ordered group
({prf:ref}`def-po-group`), so the results of [](#sec-l-groups) apply to it in
additive notation. In particular the maps $y\mapsto x+y$ and $y\mapsto x\wedge y$ preserve all
existing suprema, and the maps $y\mapsto x+y$ and $y\mapsto x\vee y$ all existing infima
({prf:ref}`lem-l-group-distributive`).

:::{prf:proposition} Rules of calculation
:label: prop-vector-lattice-rules

Let $E$ be a vector lattice and $x,y,z\in E$.

1. $x+y=x\vee y+x\wedge y$, $x=x^+-x^-$, $|x|=x^++x^-$, and $x^+\wedge x^-=0$. If $x=u-v$ with $u\wedge v=0$, then $u=x^+$ and $v=x^-$.
1. $|ax|=|a|\,|x|$ for $a\in\mathbb{R}$, $|x+y|\leq|x|+|y|$, and $|\,|x|-|y|\,|\leq|x-y|$.
1. $|x-y|=x\vee y-x\wedge y=|x\vee z-y\vee z|+|x\wedge z-y\wedge z|$.
1. If $x,y,z\geq0$, then $(x+y)\wedge z\leq x\wedge z+y\wedge z$.
1. $x\perp y$ if and only if $|x|\vee|y|=|x|+|y|$, and then $|x+y|=|x|+|y|$.
1. If $y_1,\dots,y_n\geq0$ and $|x|\leq y_1+\dots+y_n$, then $x=x_1+\dots+x_n$ for some $x_j\in E$ with $|x_j|\leq y_j$. If $x\geq0$, one
   can choose $x_j\geq0$.
1. If $E$ is $\sigma$-Dedekind complete, then it is Archimedean.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-po-inverse`, $x+y-x\wedge y=x+y+(-x)\vee(-y)=y\vee x$. The next three
identities are parts (1) and (2) of {prf:ref}`prop-positive-negative-parts` in additive
notation. If $x=u-v$ with $u\wedge v=0$, then $u\vee v=u+v$, so $x^+=(u-v)\vee0=u\vee v-v=u$ and
$v=x^-$.

(2) For $a>0$ multiplication by $a$ preserves the order in both directions, so it preserves
suprema, and $|-x|=|x|$. Since $\pm(x+y)\leq|x|+|y|$, the second statement holds, and
$|x|\leq|x-y|+|y|$ gives the third by symmetry.

(3) We have $x\vee y-x\wedge y=x\vee y+(-x)\vee(-y)=(x-y)^++y+(y-x)^+-y=|x-y|$ by (1). Applying
this to the two pairs on the right and using distributivity, the sum on the right is

$$
 (x\vee y)\vee z-(x\wedge y)\vee z+(x\vee y)\wedge z-(x\wedge y)\wedge z ,
$$

which by (1) is $(x\vee y+z)-(x\wedge y+z)=|x-y|$.

(4) Let $w=(x+y)\wedge z$. Then $w\leq y+x$ and $w\leq z\leq y+z$, so $w\leq y+x\wedge z$. Also
$w\leq z\leq z+x\wedge z$. Hence $w\leq y\wedge z+x\wedge z$.

(5) The equivalence follows from (1). Let $x\perp y$. By (4), $(x^++y^+)\wedge(x^-+y^-)$ is at
most the sum of $x^+\wedge x^-$, $x^+\wedge y^-$, $y^+\wedge x^-$, and $y^+\wedge y^-$, all of
which are $0$. By (1), $(x+y)^+=x^++y^+$ and $(x+y)^-=x^-+y^-$, and the sum of these is
$|x|+|y|$.

(6) If $x\geq0$, this is the Riesz decomposition lemma ({prf:ref}`lem-riesz`). In general
$0\leq x+\sum_jy_j\leq\sum_j2y_j$, so $x+\sum_jy_j=\sum_jz_j$ with $0\leq z_j\leq2y_j$. Put
$x_j=z_j-y_j$.

(7) If $nx\leq y$ for all $n$, then $0\leq nx^+=(nx)^+\leq y^+$, so $s=\sup_nnx^+$ exists. Then
$s+x^+=\sup_n(n+1)x^+\leq s$, so $x^+\leq0$ and $x\leq0$.
:::

:::{prf:definition} Sublattices, ideals, and bands
:label: def-vector-lattice-ideal

Let $E$ be a vector lattice. A linear subspace $U$ of $E$ is a *vector sublattice* if it
contains $x\vee y$ and $x\wedge y$, formed in $E$, for all $x,y\in U$. A set $A\subseteq E$ is
*solid* if $|x|\leq|y|$ and $y\in A$ imply $x\in A$, and a solid linear subspace is an
*ideal*. An ideal is a vector sublattice, because $|x\vee y|\leq|x|+|y|$ and
$|x\wedge y|\leq|x|+|y|$. An ideal $B$ is a *band* if it contains the supremum of each of
its non-empty subsets that has a supremum in $E$.

The *disjoint complement* of $A\subseteq E$ is
$A^\perp=\{x\in E:x\perp y\text{ for all }y\in A\}$. A band $B$ is a *projection band* if
$E=B+B^\perp$. This sum is direct, since $x\perp x$ only for $x=0$, and the projection of $E$
onto $B$ with kernel $B^\perp$ is the *band projection* onto $B$. For $u\in E_+$ the set

$$
 E_u=\{x\in E:|x|\leq nu\text{ for some }n\in\mathbb{N}\}
$$

is the smallest ideal that contains $u$, the *principal ideal* generated by $u$.
:::

:::{prf:proposition} Bands
:label: prop-bands

Let $E$ be a vector lattice.

1. $A^\perp$ is a band for every subset $A$ of $E$.
1. If $P$ is the band projection onto a projection band, then $|Px|=P|x|$ for every $x\in E$, and $0\leq Px\leq x$ for $x\in E_+$.
1. (F. Riesz) If $E$ is Dedekind complete, then every band $B$ of $E$ is a projection band, and its band projection $P$ satisfies
   $Px=\sup([0,x]\cap B)$ for $x\in E_+$.
:::

:::{prf:proof}
(1) Clearly $A^\perp$ is solid. It is a linear subspace by rules (2) and (4) of
{prf:ref}`prop-vector-lattice-rules`. Let $D\subseteq A^\perp$ be non-empty with supremum
$s$ in $E$, and let $y\in A$. Then $s^+=\sup\{d^+:d\in D\}$, so
$s^+\wedge|y|=\sup\{d^+\wedge|y|:d\in D\}=0$ by {prf:ref}`lem-l-group-distributive`, and
$0\leq s^-\leq d^-$ for any $d\in D$. So $s^+$ and $s^-$ belong to $A^\perp$, and so does $s$.

(2) Let $x=b+c$ with $b\in B$ and $c\in B^\perp$. Then $|x|=|b|+|c|$ by rule (5), and
$|b|\in B$, $|c|\in B^\perp$. So $P|x|=|b|=|Px|$. If $x\geq0$, this gives $Px=|b|\geq0$ and
$x-Px=|c|\geq0$.

(3) Let $x\in E_+$. Then $s=\sup([0,x]\cap B)$ exists, belongs to $B$, and satisfies
$0\leq s\leq x$. Let $z=x-s$ and $y\in B$, and put $v=z\wedge|y|$. Then $v\in B$, so $s+v\in B$,
and $0\leq s+v\leq x$. Hence $s+v\leq s$ and $v=0$. So $z\in B^\perp$ and $x=s+z\in B+B^\perp$.
Since $E=E_+-E_+$, the assertion follows.
:::

(sec-lattice-norms)=
## Lattice norms

:::{prf:definition} Banach lattice
:label: def-banach-lattice

A norm on a vector lattice $E$ is a *lattice norm* if $|x|\leq|y|$ implies $\|x\|\leq\|y\|$
for all $x,y\in E$. A *normed vector lattice* is a vector lattice with a lattice norm, and
a *Banach lattice* is a normed vector lattice that is complete.
:::

:::{prf:proposition} The norm and the order
:label: prop-lattice-norm

Let $E$ be a normed vector lattice.

1. $\|\,|x|\,\|=\|x\|$, and $\|x\vee y-x'\vee y'\|\leq\|x-x'\|+\|y-y'\|$ for all $x,x',y,y'\in E$; the same holds for $\wedge$. So the
   lattice operations are uniformly continuous.
1. $E_+$ is closed and $E$ is Archimedean. A Banach lattice with the cone $E_+$ is an ordered Banach space whose cone is normal with
   constant $1$.
1. If an increasing net $(x_i)$ converges in norm to $x$, then $x_i\uparrow x$.
1. The closure of a solid set, of an ideal, or of a vector sublattice is again solid, an ideal, or a vector sublattice. Every band is
   closed.
:::

:::{prf:proof}
We refer to the rules of {prf:ref}`prop-vector-lattice-rules`. (1) The first equality is
clear, and by rule (3) $|x\vee y-x'\vee y|\leq|x-x'|$ and $|x'\vee y-x'\vee y'|\leq|y-y'|$;
similarly for $\wedge$.

(2) By (1) the map $x\mapsto x^-$ is continuous, and $E_+$ is the set of its zeros. If
$nx\leq y$ for all $n\in\mathbb{N}$, then $0\leq nx^+\leq y^+$, so $n\|x^+\|\leq\|y^+\|$ for all
$n$ and $x^+=0$. The rest is clear.

(3) For $i\leq j$ we have $x_j-x_i\in E_+$, and the limit over $j$ gives $x\geq x_i$, since
$E_+$ is closed. If $z\geq x_i$ for all $i$, then $z-x=\lim_i(z-x_i)\geq0$.

(4) Let $A$ be solid, $|x|\leq|y|$, and $y=\lim y_n$ with $y_n\in A$. Then
$x_n=(x\wedge|y_n|)\vee(-|y_n|)$ satisfies $|x_n|\leq|y_n|$, so $x_n\in A$, and
$x_n\to(x\wedge|y|)\vee(-|y|)=x$. The statement on sublattices follows from (1), and that on
ideals from the one on solid sets. Let $B$ be a band, $x_n\in B$, and $x_n\to x$. Then
$y_n=|x|\wedge(|x_1|\vee\dots\vee|x_n|)$ belongs to $B$, the sequence $(y_n)$ is increasing, and
$|x|\wedge|x_n|\leq y_n\leq|x|$. So $y_n\to|x|$ and $|x|=\sup_ny_n\in B$ by (3). Hence $x\in B$.
:::

:::{prf:example}
:label: ex-banach-lattices

The real spaces $C(K)$, for $K$ compact Hausdorff, with the pointwise order, and $L^p(\mu)$,
$1\leq p\leq\infty$, with the order almost everywhere, are Banach lattices; so are the sequence
spaces $\ell^p$, $c$, and $c_0$ with the coordinatewise order.

The space $c_0$ is a closed ideal of $\ell^\infty$, but not a band, since
$e_1+\dots+e_n\uparrow(1,1,\dots)$ in $\ell^\infty$. The space $c$ is a closed vector sublattice
of $\ell^\infty$, but not an ideal.

The Banach lattice $C([0,1])$ is not $\sigma$-Dedekind complete. Let
$f_n(t)=\min\{1,n\max\{0,t-\frac12\}\}$. A continuous upper bound $f$ of $(f_n)$ satisfies
$f\geq1$ on $[\frac12,1]$. For $0<\delta<\frac12$ there is an upper bound in $C([0,1])$ that
vanishes on $[0,\frac12-\delta]$, so a supremum would vanish on $[0,\frac12)$, which is
impossible for a continuous function that is at least $1$ at $\frac12$.

Let $E$ be a Banach lattice and $I$ a set. The space $\ell^\infty(I,E)$ of the bounded families
$(x_i)_{i\in I}$ in $E$, with the coordinatewise order and the norm $\sup_i\|x_i\|$, is a Banach
lattice, and for $1\leq p<\infty$ so is the space $\ell^p(I,E)$ of the families with
$\sum_i\|x_i\|^p<\infty$, with the norm $(\sum_i\|x_i\|^p)^{1/p}$.
:::

(sec-lattice-operators)=
## Positive operators and duality

:::{prf:definition} Positive operators and lattice homomorphisms
:label: def-regular-operator

Let $E$ and $F$ be vector lattices and $T\colon E\to F$ a linear map. It is *positive*,
written $T\geq0$, if $T(E_+)\subseteq F_+$; and $S\leq T$ means that $T-S\geq0$. It is
*regular* if it is the difference of two positive linear maps, and *order bounded* if
it maps order bounded sets to order bounded sets. It is a *lattice homomorphism* if
$T(x\vee y)=Tx\vee Ty$ and $T(x\wedge y)=Tx\wedge Ty$ for all $x,y\in E$, and a *lattice
isomorphism* if moreover it is bijective.
A positive linear map $T$ is *order continuous* if $x_i\downarrow0$ in $E$ implies
$Tx_i\downarrow0$ in $F$.
:::

:::{prf:proposition} Continuity of positive operators
:label: prop-positive-operators

Let $E$ be a Banach lattice, $F$ a normed vector lattice, and $T\colon E\to F$ a positive linear
map. Then $|Tx|\leq T|x|$ for every $x\in E$, the map $T$ is bounded, and
$\|T\|=\sup\{\|Tx\|:x\in E_+,\ \|x\|\leq1\}$. Hence any two complete lattice norms on a vector
lattice are equivalent.
:::

:::{prf:proof}
Since $\pm x\leq|x|$, we have $\pm Tx\leq T|x|$. So $\|Tx\|\leq\|T|x|\,\|$, and it is enough to
consider positive $x$. If $T$ were unbounded, there would be $x_n\in E_+$ with
$\|x_n\|\leq2^{-n}$ and $\|Tx_n\|\geq n$. The series $\sum_nx_n$ converges to some $x$ with
$x\geq x_n\geq0$ for every $n$ ({prf:ref}`prop-lattice-norm`(3)), so
$\|Tx\|\geq\|Tx_n\|\geq n$ for every $n$, which is impossible. For the last statement apply this
to the identity map in both directions.
:::

:::{prf:proposition} Lattice homomorphisms
:label: prop-lattice-homomorphisms

For a linear map $T\colon E\to F$ between vector lattices the following are equivalent.

1. $T$ is a lattice homomorphism.
1. $|Tx|=T|x|$ for every $x\in E$.
1. $Tx\wedge Ty=0$ whenever $x,y\in E$ and $x\wedge y=0$.

A lattice homomorphism is positive, its kernel is an ideal, and its range is a vector sublattice.
A linear bijection $T$ is a lattice isomorphism if and only if $T$ and $T^{-1}$ are positive.
:::

:::{prf:proof}
Clearly (1) implies (3). Suppose (3). If $x\geq0$, then $x\wedge0=0$, so $Tx\wedge0=0$, that is,
$Tx\geq0$. For any $x$ the elements $Tx^+$ and $Tx^-$ are disjoint and positive with difference
$Tx$, so $|Tx|=Tx^++Tx^-=T|x|$ by {prf:ref}`prop-vector-lattice-rules`(1). Suppose (2).
Rules (1) and (3) give $x\vee y=\frac12(x+y+|x-y|)$ and $x\wedge y=\frac12(x+y-|x-y|)$, so (1)
holds.

If $T$ is a lattice homomorphism, $Ty=0$, and $|x|\leq|y|$, then $|Tx|=T|x|\leq T|y|=|Ty|=0$. If
$T$ is bijective and $T$ and $T^{-1}$ are positive, then $T$ is an isomorphism of ordered sets,
so it preserves suprema and infima. Conversely, the inverse of a lattice isomorphism is a
lattice homomorphism, hence positive.
:::

:::{prf:proposition} Quotients
:label: prop-lattice-quotients

Let $J$ be an ideal of a vector lattice $E$ and $Q\colon E\to E/J$ the quotient map. With the
positive cone $Q(E_+)$ the space $E/J$ is a vector lattice and $Q$ is a lattice homomorphism. If
$y\in E_+$ and $0\leq Qx\leq Qy$, then $Qx=Qx'$ for some $x'\in[0,y]$. If $E$ is a Banach
lattice and $J$ is closed, then $E/J$ with the quotient norm is a Banach lattice. If
$T\colon E\to F$ is a lattice homomorphism of Banach lattices with $T(E)=F$, then $T$ induces a
lattice isomorphism of $E/\ker T$ onto $F$ that is bounded with bounded inverse.
:::

:::{prf:proof}
If $Qa=-Qb$ with $a,b\in E_+$, then $0\leq a\leq a+b\in J$, so $a\in J$ and $Qa=0$. So $Q(E_+)$
is the cone of an order that makes $E/J$ an ordered vector space, and $Q$ is positive. Clearly
$Q(x\vee y)$ is an upper bound of $Qx$ and $Qy$. If $Qz$ is another one, there are $j,j'\in J$
with $z+j\geq x$ and $z+j'\geq y$. Then $z+|j|+|j'|\geq x\vee y$, so $Qz\geq Q(x\vee y)$. Hence
$Q(x\vee y)=Qx\vee Qy$, and by passing to negatives $Q(x\wedge y)=Qx\wedge Qy$. For the
statement on $[0,y]$ take $x'=x^+\wedge y$.

Let $E$ be a Banach lattice and $J$ closed. Then $E/J$ is a Banach space
({prf:ref}`prop-quotient-space`). Let $|Qx|\leq|Qy|$ and $j\in J$. Then
$Q|x|\leq Q|y+j|$, so $|x|\leq|y+j|+i$ for some $i\in J$ with $i\geq0$. By
{prf:ref}`prop-vector-lattice-rules`(6), $x=x_1+x_2$ with $|x_1|\leq|y+j|$ and
$|x_2|\leq i$, so $x_2\in J$ and $\|Qx\|\leq\|x_1\|\leq\|y+j\|$. The infimum over $j$ gives
$\|Qx\|\leq\|Qy\|$.

Let $T$ be as in the last statement. It is positive, hence bounded, so its kernel is a closed
ideal. The induced map $E/\ker T\to F$ is a bijective lattice homomorphism, so it and its
inverse are positive, and both are bounded by {prf:ref}`prop-positive-operators`.
:::

:::{prf:lemma} Extension from the cone
:label: lem-additive-extension

Let $E$ and $F$ be vector lattices with $F$ Archimedean, and let $S\colon E_+\to F_+$ satisfy
$S(x+y)=Sx+Sy$ for all $x,y\in E_+$. Then $S$ extends uniquely to a positive linear map
$T\colon E\to F$, namely $Tx=Sx^+-Sx^-$.
:::

:::{prf:proof}
An extension must have this form. The map $S$ is increasing, since $x\leq y$ implies
$Sy=Sx+S(y-x)\geq Sx$, and $S(rx)=rSx$ for rational $r\geq0$. Let $a\geq0$ be real, $x\in E_+$,
and $n\in\mathbb{N}$, and choose rational $r,s$ with $0\leq r\leq a\leq s\leq r+\frac1n$. Then
$S(ax)$ and $aSx$ both lie in $[rSx,sSx]$, so $|S(ax)-aSx|\leq\frac1nSx$. Since $n$ is arbitrary
and $F$ is Archimedean, $S(ax)=aSx$. If $x=u-v$ with $u,v\in E_+$, then $x^++v=u+x^-$, so
$Tx=Su-Sv$. Hence $T$ is additive, and $T(ax)=aTx$ for $a\geq0$. Since $T(-x)=-Tx$, the map $T$
is linear.
:::

:::{prf:theorem} Riesz–Kantorovich theorem
:label: thm-riesz-kantorovich

Let $E$ and $F$ be vector lattices with $F$ Dedekind complete. A linear map $E\to F$ is order
bounded if and only if it is regular, and the space $L_b(E,F)$ of these maps, with the order of
{prf:ref}`def-regular-operator`, is a Dedekind complete vector lattice. For
$S,T\in L_b(E,F)$ and $x\in E_+$

$$
 T^+x=\sup\{Ty:0\leq y\leq x\},\qquad
 |T|x=\sup\{|Ty|:y\in E,\ |y|\leq x\},
$$

$$
 (S\vee T)x=\sup\{Sy+Tz:y,z\in E_+,\ y+z=x\},
$$

$$
 (S\wedge T)x=\inf\{Sy+Tz:y,z\in E_+,\ y+z=x\}.
$$

Moreover $|Tx|\leq|T|\,|x|$ for every $x\in E$; and if $(T_i)$ is an increasing net in
$L_b(E,F)$ that is bounded above, then its supremum $T$ satisfies $Tx=\sup_iT_ix$ for
$x\in E_+$.
:::

:::{prf:proof}
Regular maps are order bounded, since a positive linear map sends $[x,y]$ into $[Tx,Ty]$. The
space $F$ is Archimedean ({prf:ref}`prop-vector-lattice-rules`(7)), so
{prf:ref}`lem-additive-extension` applies.

Let $T\in L_b(E,F)$ and put $Rx=\sup\{Ty:0\leq y\leq x\}\geq0$ for $x\in E_+$. By the Riesz
decomposition lemma $[0,x+x']=[0,x]+[0,x']$, so $R(x+x')=Rx+Rx'$, and $R$ extends to a positive
linear map on $E$. Clearly $R\geq T$. If $U\geq0$ and $U\geq T$, then $Ux\geq Uy\geq Ty$ for
$0\leq y\leq x$, so $U\geq R$. Hence $R$ is the supremum of $T$ and $0$ in the ordered vector
space $L_b(E,F)$, and $T=R-(R-T)$ is regular. It follows that $S\vee T=S+(T-S)^+$ and
$S\wedge T=-((-S)\vee(-T))$ exist, with the formulas stated. In particular
$|T|x=\sup\{Ty-Tz:y,z\in E_+,\ y+z=x\}$. The elements $y-z$ with $y,z\in E_+$ and $y+z=x$ are
exactly those $w$ with $|w|\leq x$, as one sees from $y=\frac12(x+w)$ and $z=\frac12(x-w)$.
Since $|w|\leq x$ implies $|-w|\leq x$, the supremum of the elements $Tw$ is that of the
elements $|Tw|$. This is the formula for $|T|$, and it implies $|Tx|\leq|T|\,|x|$.

Let $(T_i)$ be increasing and bounded above by $U$. Passing to the indices $i\geq i_0$ and
subtracting $T_{i_0}$, we may assume that $T_i\geq0$. Then $Tx=\sup_iT_ix\leq Ux$ defines an
additive map on $E_+$, which extends to a positive linear map, and this is the supremum of
$(T_i)$. Since the finite suprema of elements of a non-empty set form an increasing net,
$L_b(E,F)$ is Dedekind complete.
:::

:::{prf:theorem} The dual of a normed vector lattice
:label: thm-dual-banach-lattice

Let $E$ be a normed vector lattice. With the order in which $f\geq0$ means that $f(x)\geq0$ for
all $x\in E_+$, the dual space $E^*$ is a Dedekind complete Banach lattice. For $f\in E^*$ and
$x\in E_+$,

$$
 f^+(x)=\sup\{f(y):0\leq y\leq x\},\qquad |f|(x)=\sup\{|f(y)|:y\in E,\ |y|\leq x\}.
$$

1. If $E$ is a Banach lattice, every order bounded linear functional on $E$ is continuous.
1. For $f\in E^*$ we have $\|f\|=\sup\{|f|(x):x\in E_+,\ \|x\|\leq1\}$.
1. For $x\in E$ and $f\in E^*$ with $f\geq0$, $f(x^+)=\max\{g(x):g\in E^*,\ 0\leq g\leq f\}$ and $f(|x|)=\max\{g(x):g\in E^*,\ |g|\leq f\}$.
1. An element $x\in E$ is positive if and only if $f(x)\geq0$ for every positive $f\in E^*$; and for $x\in E_+$ we have
   $\|x\|=\max\{f(x):f\in E^*,\ f\geq0,\ \|f\|\leq1\}$.
1. The canonical embedding $J\colon E\to E^{**}$ is an isometric lattice homomorphism. So the closure of $J(E)$ in $E^{**}$ is a Banach
   lattice, which is a completion of $E$.
:::

:::{prf:proof}
A functional $f\in E^*$ is order bounded, since $|f(y)|\leq\|f\|\,\|x\|$ for $|y|\leq x$. Let
$E^\sim=L_b(E,\mathbb{R})$, let $f\in E^*$ and $g\in E^\sim$ with $|g|\leq|f|$, and let
$x\in E$. By {prf:ref}`thm-riesz-kantorovich`

$$
 |g(x)|\leq|g|(|x|)\leq|f|(|x|)=\sup\{|f(y)|:|y|\leq|x|\}\leq\|f\|\,\|x\|.
$$

So $g\in E^*$ and $\|g\|\leq\|f\|$. This shows that $E^*$ is an ideal of the Dedekind complete
vector lattice $E^\sim$, hence itself Dedekind complete, and that its norm is a lattice norm. It
is a Banach space. Taking $g=|f|$ we see that $|f|(x)\leq\|f\|\,\|x\|$ for $x\in E_+$, and
$|f(x)|\leq|f|(|x|)$ gives (2). Every order bounded functional is the difference of two positive
ones, which are continuous if $E$ is a Banach lattice
({prf:ref}`prop-positive-operators`); this is (1).

(3) The inequalities $g(x)\leq g(x^+)\leq f(x^+)$ for $0\leq g\leq f$ and
$g(x)\leq|g|(|x|)\leq f(|x|)$ for $|g|\leq f$ are clear. The functions $p(y)=f(y^+)$ and
$q(y)=f(|y|)$ on $E$ are sublinear. The linear functional $ax\mapsto af(x^+)$ on $\mathbb{R}x$
is dominated by $p$, because $af(x^+)\leq0$ for $a<0$. By
{prf:ref}`thm-hahn-banach-sublinear` it extends to a linear functional $g$ on $E$ with
$g\leq p$. For $y\in E_+$ we get $g(-y)\leq f((-y)^+)=0$ and $g(y)\leq f(y)$, so
$0\leq g\leq f$; in particular $g\in E^*$, and $g(x)=f(x^+)$. Similarly $ax\mapsto af(|x|)$
extends to a linear functional $g\leq q$. Then $|g(y)|\leq f(|y|)$ for every $y$, so $g\in E^*$
and $|g|\leq f$, and $g(x)=f(|x|)$.

(4) If $f(x)\geq0$ for all positive $f$, then (3), applied to $-x$, gives $f(x^-)\leq0$, hence
$f(x^-)=0$, for all positive $f$. So all elements of $E^*$ vanish at $x^-$, and $x^-=0$. If
$x\geq0$, there is $f\in E^*$ with $\|f\|\leq1$ and $f(x)=\|x\|$
({prf:ref}`cor-norming-functionals`), and then $|f|(x)\geq\|x\|$ and $\|\,|f|\,\|\leq1$.

(5) The map $J$ is a linear isometry ({prf:ref}`def-bidual`). For $x\in E$ and $f\geq0$ in
$E^*$, (3) gives $(J|x|)(f)=f(|x|)=\sup\{(Jx)(g):|g|\leq f\}=|Jx|(f)$. So $J|x|=|Jx|$, and $J$
is a lattice homomorphism. The closure of $J(E)$ is a vector sublattice of the Banach lattice
$E^{**}$ ({prf:ref}`prop-lattice-norm`(4)).
:::

We regard $E$ as a vector sublattice of $E^{**}$ through $J$.

:::{prf:lemma} Extension of real lattice homomorphisms from ideals
:label: lem-character-ideal-extension

Let $I$ be an ideal of a normed vector lattice $E$, and let $\chi\colon I\to\mathbb{R}$ be a bounded lattice homomorphism. For $x\in E_+$
let

$$
 \widehat{\chi}(x)=\sup\{\chi(y):y\in I,\ 0\leq y\leq x\}.
$$

1. The function $\widehat{\chi}$ on $E_+$ is the restriction of a unique linear functional $\widehat{\chi}\colon E\to\mathbb{R}$. This
   functional is a lattice homomorphism that extends $\chi$, and $\|\widehat{\chi}\|=\|\chi\|$.
1. If $\chi\neq0$, then $\widehat{\chi}$ is the only lattice homomorphism $E\to\mathbb{R}$ that extends $\chi$. If $y\in I$, $y\geq0$, and
   $\chi(y)>0$, then $\widehat{\chi}(x)=\chi(x\wedge ny)$ for all $x\in E_+$ and all $n\in\mathbb{N}$ with $n\chi(y)\geq\widehat{\chi}(x)$.

If $E$ is a Banach lattice and $I$ is closed, then every lattice homomorphism $I\to\mathbb{R}$ is bounded.
:::

:::{prf:proof}
(1) Lattice homomorphisms are positive ({prf:ref}`prop-lattice-homomorphisms`). For $y\in I$ with $0\leq y\leq x$ we have
$0\leq\chi(y)\leq\|\chi\|\,\|y\|\leq\|\chi\|\,\|x\|$, so $0\leq\widehat{\chi}(x)\leq\|\chi\|\,\|x\|$; and $\widehat{\chi}(x)=\chi(x)$ if
$x\in I$ and $x\geq0$.

Let $x,z\in E_+$. If $y,w\in I$ with $0\leq y\leq x$ and $0\leq w\leq z$, then $0\leq y+w\leq x+z$ and $y+w\in I$, so
$\chi(y)+\chi(w)\leq\widehat{\chi}(x+z)$. Hence $\widehat{\chi}(x)+\widehat{\chi}(z)\leq\widehat{\chi}(x+z)$. Conversely, let $v\in I$ with
$0\leq v\leq x+z$. By {prf:ref}`prop-vector-lattice-rules`(6) we have $v=y+w$ with $0\leq y\leq x$ and $0\leq w\leq z$. Since $y$ and $w$
are at most $v$, they belong to $I$, and $\chi(v)=\chi(y)+\chi(w)\leq\widehat{\chi}(x)+\widehat{\chi}(z)$. So $\widehat{\chi}$ is additive
on $E_+$. By {prf:ref}`lem-additive-extension` it extends to a positive linear functional $\widehat{\chi}$ on $E$, and the extension is
unique because $E=E_+-E_+$. If $x\in I$, then $x^+,x^-\in I$, and $\widehat{\chi}(x)=\chi(x^+)-\chi(x^-)=\chi(x)$. For $x\in E$ we have
$|\widehat{\chi}(x)|\leq\widehat{\chi}(|x|)\leq\|\chi\|\,\|x\|$. So $\widehat{\chi}$ extends $\chi$ and has the same norm.

Let $x,z\in E$ with $x\wedge z=0$. If $\widehat{\chi}(x)>0$ and $\widehat{\chi}(z)>0$, there are $y,w\in I$ with $0\leq y\leq x$, $0\leq
w\leq z$, $\chi(y)>0$, and $\chi(w)>0$. But $0\leq y\wedge w\leq x\wedge z=0$, so $\min\{\chi(y),\chi(w)\}=\chi(y\wedge w)=0$, a
contradiction. So $\min\{\widehat{\chi}(x),\widehat{\chi}(z)\}=0$, and $\widehat{\chi}$ is a lattice homomorphism by
{prf:ref}`prop-lattice-homomorphisms`.

(2) Let $\psi\colon E\to\mathbb{R}$ be a lattice homomorphism that extends $\chi$, and let $y\in I$ with $y\geq0$ and $\chi(y)>0$. Such a
$y$ exists, since $\chi\neq0$ and $\chi(z)=\chi(z^+)-\chi(z^-)$ for $z\in I$. Let $x\in E_+$, and let $n\in\mathbb{N}$ with
$n\chi(y)\geq\psi(x)$. Then $0\leq x\wedge ny\leq ny$, so $x\wedge ny\in I$, and

$$
 \chi(x\wedge ny)=\psi(x\wedge ny)=\min\{\psi(x),n\psi(y)\}=\min\{\psi(x),n\chi(y)\}=\psi(x).
$$

Since $0\leq x\wedge ny\leq x$, this gives $\psi(x)\leq\widehat{\chi}(x)$. On the other hand $\chi(v)=\psi(v)\leq\psi(x)$ for all $v\in I$
with $0\leq v\leq x$, so $\widehat{\chi}(x)\leq\psi(x)$. Hence $\psi=\widehat{\chi}$ on $E_+$, and therefore on $E$. In particular the
formula for $\chi(x\wedge ny)$ holds for $\widehat{\chi}$.

If $E$ is a Banach lattice and $I$ is closed, then $I$ is a Banach lattice, and positive linear functionals on it are bounded
({prf:ref}`prop-positive-operators`).
:::

The zero functional can have several extensions: if $K$ is a compact Hausdorff space and $t\in K$, then the evaluation $f\mapsto f(t)$ is a
lattice homomorphism on $C(K)$ that vanishes on the ideal $\{f\in C(K):f(t)=0\}$.

(sec-am-spaces)=
## AM-spaces and Kakutani's theorem

:::{prf:definition} AM-spaces, AL-spaces, and units
:label: def-am-space

A Banach lattice $E$ is an *AM-space* if $\|x\vee y\|=\max\{\|x\|,\|y\|\}$ for all
$x,y\in E_+$, and an *AL-space* if $\|x+y\|=\|x\|+\|y\|$ for all $x,y\in E_+$.

Let $E$ be a vector lattice and $u\in E_+$. If $E_u=E$, then $u$ is an *order unit* of $E$.
If $x\in E$ and $u\wedge|x|=0$ imply $x=0$, then $u$ is a *weak order unit*. If $E$ is a normed vector lattice and $E_u$ is
dense in $E$, then $u$ is a *quasi-interior point* of $E_+$. If $E$ is an AM-space and $u\in E_+$ is such that
the closed unit ball of $E$ is the order interval $[-u,u]$, then $E$ is an *AM-space with
unit* $u$.
:::

For example, $C(K)$ is an AM-space with unit the constant function $1$, $c_0$ is an AM-space
without a unit, and $L^1(\mu)$ is an AL-space. Elsewhere the two identities are required only
for disjoint $x$ and $y$; this gives the same classes of Banach lattices.

:::{prf:proposition} Principal ideals
:label: prop-principal-ideals

Let $E$ be a Banach lattice and $u\in E_+$.

1. $\|x\|_u=\min\{t\geq0:|x|\leq tu\}$ defines a lattice norm on $E_u$ with $\|x\|\leq\|u\|\,\|x\|_u$, and with this norm $E_u$ is an
   AM-space with unit $u$.
1. If $u$ is an order unit of $E$, then $\|\cdot\|_u$ is equivalent to the norm of $E$.
1. A quasi-interior point of $E_+$ is a weak order unit.
1. If $E$ is separable, then $E_+$ has a quasi-interior point.
:::

:::{prf:proof}
(1) The minimum exists because $E_+$ is closed. Clearly $\|\cdot\|_u$ is a lattice norm with
closed unit ball $[-u,u]$, and $\|x\|\leq\|u\|\,\|x\|_u$. If $0\leq x\leq su$ and
$0\leq y\leq tu$, then $x\vee y\leq\max\{s,t\}u$; this is the AM-identity. Let $(x_n)$ be a
Cauchy sequence for $\|\cdot\|_u$. It converges in $E$ to some $x$. For $\varepsilon>0$ there is
$N$ with $|x_n-x_m|\leq\varepsilon u$ for $n,m\geq N$, and letting $m\to\infty$ we get
$|x_n-x|\leq\varepsilon u$ for $n\geq N$. So $x\in E_u$ and $x_n\to x$ for $\|\cdot\|_u$.

(2) follows from (1) and {prf:ref}`prop-positive-operators`.

(3) Let $u\wedge|x|=0$. For $|y|\leq nu$, {prf:ref}`prop-vector-lattice-rules`(4) gives
$|y|\wedge|x|\leq n(u\wedge|x|)=0$. So $E_u$ is contained in the band $\{x\}^\perp$, which is
closed ({prf:ref}`prop-bands`(1) and {prf:ref}`prop-lattice-norm`(4)). If $E_u$ is dense,
then $x\perp x$ and $x=0$.

(4) Let $\{x_n:n\in\mathbb{N}\}$ be dense in $E$, and put $u=\sum_n2^{-n}(1+\|x_n\|)^{-1}|x_n|$.
Then $x_n\in E_u$ for every $n$.
:::

:::{prf:lemma} Stone–Weierstrass theorem, lattice form
:label: lem-lattice-stone-weierstrass

Let $K$ be a compact Hausdorff space and $U$ a vector sublattice of $C(K)$ that contains the
constant function $1$ and separates the points of $K$. Then $U$ is dense in $C(K)$.
:::

:::{prf:proof}
For $s\neq t$ in $K$ and $a,b\in\mathbb{R}$ there is $g\in U$ with $g(s)=a$ and $g(t)=b$,
because $U$ is a linear subspace that contains $1$ and a function with different values at $s$
and $t$. Let $f\in C(K)$ and $\varepsilon>0$. Fix $s\in K$, and for each $t\in K$ choose
$g_t\in U$ with $g_t(s)=f(s)$ and $g_t(t)=f(t)$. The open sets $\{g_t<f+\varepsilon\}$ cover
$K$, so the minimum $h_s$ of finitely many of the $g_t$ satisfies $h_s<f+\varepsilon$ and
$h_s(s)=f(s)$. The open sets $\{h_s>f-\varepsilon\}$, $s\in K$, cover $K$, so the maximum $h$ of
finitely many of the $h_s$ satisfies $f-\varepsilon<h<f+\varepsilon$, and $h\in U$.
:::

:::{prf:theorem} Kakutani's theorem on AM-spaces with unit
:label: thm-kakutani-am

Let $E\neq\{0\}$ be an AM-space with unit $u$. There are a compact Hausdorff space $K$ and an
isometric lattice isomorphism of $E$ onto $C(K)$ that maps $u$ to the constant function $1$. The
space $K$ is unique up to homeomorphism. More generally, if $K$ and $L$ are compact Hausdorff
spaces and $T\colon C(K)\to C(L)$ is a lattice homomorphism with $T1=1$, then there is a unique
continuous map $\varphi\colon L\to K$ with $Tf=f\circ\varphi$ for every $f\in C(K)$, and
$\varphi$ is a homeomorphism if $T$ is bijective.
:::

:::{prf:proof}
Let $B=\{f\in E^*:f\geq0,\ f(u)=1\}$ and let $K$ be the set of the lattice homomorphisms
$f\colon E\to\mathbb{R}$ with $f(u)=1$. Since $|f(x)|\leq f(|x|)\leq\|x\|f(u)$ for positive $f$,
we have $K\subseteq B$, and $B$ is contained in the unit ball of $E^*$. The set $B$ is convex
and weak* closed, and so is weak* closed its subset
$K=\{f\in B:f(|x|)=|f(x)|\text{ for all }x\in E\}$
({prf:ref}`prop-lattice-homomorphisms`). By the Banach–Alaoglu theorem both are weak*
compact.

*Every extreme point $f$ of $B$ belongs to $K$.* Let $y,z\in E$ with $y\wedge z=0$ and
suppose that $f(y)>0$. We show that $f(z)=0$; this is enough by
{prf:ref}`prop-lattice-homomorphisms`. For $x\in E_+$ put $g(x)=\lim_nf(x\wedge ny)$, the
limit of an increasing sequence bounded by $f(x)$. Since

$$
 (x+x')\wedge ny\leq x\wedge ny+x'\wedge ny\leq(x+x')\wedge2ny
$$

for $x,x'\in E_+$, the function $g$ is additive on $E_+$, so it extends to a positive functional
$g$ on $E$ with $g\leq f$ ({prf:ref}`lem-additive-extension`). We have $g(y)=f(y)>0$, and
$g(z)=0$ because $z\wedge ny\leq n(z\wedge y)=0$. Let $a=g(u)$. Then $0<a\leq1$, since
$0<g(y)\leq\|y\|g(u)\leq\|y\|f(u)$. If $a=1$, then $f-g$ is a positive functional that vanishes
at $u$, so $f=g$. If $a<1$, then $f$ is the convex combination of the elements $a^{-1}g$ and
$(1-a)^{-1}(f-g)$ of $B$ with the coefficients $a$ and $1-a$, so $f=a^{-1}g$. In both cases
$f(z)=0$.

*The map $R\colon E\to C(K)$, $(Rx)(f)=f(x)$, is an isometric lattice isomorphism.* It is a
lattice homomorphism with $Ru=1$, and $|Rx|\leq\|x\|$ on $K$. Let $x\in E_+$, $x\neq0$. By
{prf:ref}`thm-dual-banach-lattice`(4) there is a positive $f\in E^*$ with $\|f\|\leq1$ and
$f(x)=\|x\|$. Then $f(u)\leq1$, since $\|u\|\leq1$, and $\|x\|=f(x)\leq\|x\|f(u)$, so $f\in B$.
Hence $B_x=\{f\in B:f(x)=\|x\|\}$ is a non-empty weak* compact convex face of $B$. By the
Krein–Milman theorem it has an extreme point, which is an extreme point of $B$ and so belongs
to $K$. Thus $\|Rx\|=\|x\|$ for $x\in E_+$, and for every $x\in E$ because $|Rx|=R|x|$. So
$K\neq\emptyset$, and $R(E)$ is a closed vector sublattice of $C(K)$ that contains $1$ and
separates the points of $K$. By {prf:ref}`lem-lattice-stone-weierstrass`, $R(E)=C(K)$.

*Homomorphisms.* First let $\chi\colon C(K)\to\mathbb{R}$ be a lattice homomorphism with
$\chi(1)=1$. We claim that $\chi$ is the evaluation at a point of $K$. Otherwise for each
$s\in K$ there is $f_s\in C(K)$ with $\chi(f_s)\neq f_s(s)$, and $g_s=|f_s-\chi(f_s)1|$
satisfies $\chi(g_s)=0$, $g_s\geq0$, and $g_s(s)>0$. By compactness a finite sum $g$ of such
functions is strictly positive on $K$, so $g\geq\varepsilon1$ for some $\varepsilon>0$, and
$0=\chi(g)\geq\varepsilon$, a contradiction. The point is unique, since $C(K)$ separates points.
Now let $T$ be as in the statement. For $t\in L$ the map $f\mapsto(Tf)(t)$ is such a
homomorphism $\chi$, so there is a unique $\varphi(t)\in K$ with $(Tf)(t)=f(\varphi(t))$ for all
$f$. The map $\varphi$ is continuous because $f\circ\varphi$ is continuous for every $f\in C(K)$
and $K$ has the coarsest topology that makes the functions in $C(K)$ continuous. If $T$ is
bijective, $T^{-1}$ gives a continuous map $\psi\colon K\to L$, and $f\circ\varphi\circ\psi=f$
and $g\circ\psi\circ\varphi=g$ for all $f\in C(K)$ and $g\in C(L)$, so $\varphi$ and $\psi$ are
inverse to each other. In particular $K$ is unique up to homeomorphism.
:::

:::{prf:corollary} Real lattice homomorphisms on spaces of continuous functions
:label: cor-real-homomorphisms-continuous-functions

Let $K$ be a compact Hausdorff space and $\chi\colon C(K)\to\mathbb{R}$ a nonzero lattice homomorphism. Then $\chi(1)>0$, and there is a
unique point $t\in K$ with $\chi(f)=\chi(1)f(t)$ for every $f\in C(K)$. Conversely, for $c>0$ and $t\in K$ the map $f\mapsto cf(t)$ is a
nonzero lattice homomorphism $C(K)\to\mathbb{R}$.
:::

:::{prf:proof}
The last statement holds because the lattice operations of $C(K)$ are pointwise and $c>0$. Let $\chi$ be a nonzero lattice homomorphism. It
is positive, and $|f|\leq\|f\|1$ for $f\in C(K)$, so $|\chi(f)|=\chi(|f|)\leq\|f\|\chi(1)$ by {prf:ref}`prop-lattice-homomorphisms`. Since
$\chi\neq0$, it follows that $\chi(1)>0$. Now $\chi(1)^{-1}\chi$ is a lattice homomorphism that maps $1$ to $1$. Apply
{prf:ref}`thm-kakutani-am` to it, with the space $C(L)=\mathbb{R}$ for a space $L$ with one point: a map $L\to K$ is a point of $K$.
:::

The corollary refers to the order of $C(K)$ only. For every complete lattice norm on $C(K)$, all lattice homomorphisms $C(K)\to\mathbb{R}$
are bounded ({prf:ref}`prop-positive-operators`), and the nonzero ones are the positive multiples of the evaluations at the points of $K$.

:::{prf:proposition} Duality of AM- and AL-spaces
:label: prop-am-al-duality

A Banach lattice $E$ is an AM-space if and only if $E^*$ is an AL-space, and it is an AL-space
if and only if $E^*$ is an AM-space. In the second case $E^*$ is an AM-space with unit $e$,
where $e(x)=\|x\|$ for $x\in E_+$.
:::

:::{prf:proof}
Let $E$ be an AL-space. Then $x\mapsto\|x\|$ extends from $E_+$ to a positive functional $e$ on
$E$ ({prf:ref}`lem-additive-extension`), which is continuous
({prf:ref}`prop-positive-operators`). For $f\in E^*$ and $t\geq0$,
{prf:ref}`thm-dual-banach-lattice`(2) shows that $\|f\|\leq t$ if and only if
$|f|(x)\leq t\|x\|=te(x)$ for all $x\in E_+$, that is, $|f|\leq te$. So the norm of $E^*$ is
$\|\cdot\|_e$, and $E^*$ is an AM-space with unit $e$ by
{prf:ref}`prop-principal-ideals`(1).

Let $E$ be an AM-space and $f,g\in E^*$ positive. If $x,y\in E_+$ have norm at most $1$, then
$f(x)+g(y)\leq(f+g)(x\vee y)\leq\|f+g\|$. So $\|f\|+\|g\|\leq\|f+g\|$, and $E^*$ is an AL-space.

If $E^*$ is an AL-space or an AM-space, then $E^{**}$ is an AM-space or an AL-space,
respectively, and so is its vector sublattice $E$ ({prf:ref}`thm-dual-banach-lattice`(5)).
:::

:::{prf:theorem} Representation of abstract $L^p$-spaces
:label: thm-abstract-lp

Let $1\leq p<\infty$ and let $E$ be a Banach lattice such that $\|x+y\|^p=\|x\|^p+\|y\|^p$ for
all disjoint $x,y\in E_+$. Then there are a measure space $(\Omega,\mu)$ and an isometric
lattice isomorphism of $E$ onto $L^p(\mu)$. In particular, every AL-space is of the form
$L^1(\mu)$. The theorem is given here without proof.
:::

(sec-lattice-atoms)=
## Atoms

:::{prf:definition} Atoms and atomless vector lattices
:label: def-atomless-vector-lattice

Let $E$ be a vector lattice. An *atom* of $E$ is an element $a\in E_+$ with $a\neq0$ such that every $x\in E$ with $0\leq x\leq a$ is a real
multiple of $a$. Then $x=ta$ with $0\leq t\leq1$, and the principal ideal $E_a$ consists of the real multiples of $a$, since $n^{-1}x^+$ and
$n^{-1}x^-$ belong to $[0,a]$ if $|x|\leq na$. The vector lattice $E$ is *atomless* if it has no atoms.
:::

Sometimes the word atom stands for the condition on disjoint elements in the next proposition. In an Archimedean vector lattice, and so in
every normed vector lattice, the two conditions are equivalent.

:::{prf:proposition} Atoms and disjoint elements
:label: prop-atoms-disjoint-elements

Let $E$ be an Archimedean vector lattice and $a\in E_+$ with $a\neq0$. Then $a$ is an atom of $E$ if and only if there are no nonzero
elements $x,y\in[0,a]$ with $x\wedge y=0$.
:::

:::{prf:proof}
If $a$ is an atom, then nonzero elements $x,y\in[0,a]$ are of the form $x=sa$ and $y=ta$ with $s,t>0$, and $x\wedge y=\min\{s,t\}a\neq0$.

Conversely, suppose that there are no such $x$ and $y$, and let $x\in[0,a]$. Let $t\geq0$ be a real number, $u=(x-ta)^+$, and
$v=(1+t)^{-1}(ta-x)^+$. Then $0\leq u\leq x\leq a$ and $0\leq v\leq(1+t)^{-1}ta\leq a$. Moreover $v\leq(ta-x)^+=(x-ta)^-$, so $u\wedge v=0$
by {prf:ref}`prop-vector-lattice-rules`(1). Hence $u=0$ or $v=0$, that is, $x\leq ta$ or $ta\leq x$. Let $s$ be the infimum of the numbers
$t\geq0$ with $x\leq ta$; the number $1$ is one of them. For every $n\in\mathbb{N}$ we have $x\leq(s+\frac1n)a$, and $(s-\frac1n)a\leq x$,
because either $s-\frac1n<0$ or $s-\frac1n$ is not one of these numbers. So $n|x-sa|\leq a$ for all $n\in\mathbb{N}$. Since $E$ is
Archimedean, $|x-sa|\leq0$ and $x=sa$.
:::

:::{prf:proposition} Atoms of spaces of continuous functions and of sums
:label: prop-atomless-continuous-functions

1. Let $K$ be a compact Hausdorff space. The atoms of $C(K)$ are the functions that are positive at one isolated point of $K$ and $0$ at all
   other points of $K$. So $C(K)$ is atomless if and only if $K$ has no isolated point.
1. Let $(E_i)_{i\in I}$ be a family of vector lattices, and let $E$ be an ideal of the vector lattice $\prod_{i\in I}E_i$, with the
   coordinatewise order, that contains every family with at most one nonzero coordinate. The atoms of $E$ are the families that have exactly
   one nonzero coordinate $a_i$ and for which $a_i$ is an atom of $E_i$. So $E$ is atomless if and only if $E_i$ is atomless for every $i\in
   I$.
1. Let $(E_i)_{i\in I}$ be a family of Banach lattices. With the coordinatewise order, its $c_0$-sum and its $\ell^p$-sum for $1\leq
   p\leq\infty$ are ideals as in (2). So each of these sums is atomless if and only if $E_i$ is atomless for every $i\in I$.
:::

:::{prf:proof}
(1) Let $t$ be an isolated point of $K$ and $c>0$. The function $a$ with $a(t)=c$ and $a(s)=0$ for $s\neq t$ is continuous, and every
function $f$ with $0\leq f\leq a$ is $c^{-1}f(t)a$. So $a$ is an atom. Conversely, let $a$ be an atom of $C(K)$, and choose $t\in K$ with
$a(t)>0$. Let $s\in K$ with $s\neq t$. The space $K$ is normal ({prf:ref}`thm-compact-normal`), so by {prf:ref}`thm-urysohn-lemma` there is
a continuous function $g\colon K\to[0,1]$ with $g(t)=1$ and $g(s)=0$. Then $0\leq ga\leq a$, so $ga=ra$ for some $r\in\mathbb{R}$. At $t$
this gives $r=1$, and then at $s$ it gives $a(s)=0$. So $a$ vanishes outside $\{t\}$, and $\{t\}=\{s\in K:a(s)>0\}$ is open.

(2) Let $a=(a_i)$ be an atom of $E$, and choose $i$ with $a_i\neq0$. The family $b$ with $b_i=a_i$ and $b_j=0$ for $j\neq i$ belongs to $E$,
and $0\leq b\leq a$, so $b=ra$ for some $r\in\mathbb{R}$. The $i$th coordinate gives $r=1$, so $a=b$. If $y\in E_i$ and $0\leq y\leq a_i$,
then the family with the $i$th coordinate $y$ and all others $0$ belongs to $[0,a]$, so it is a multiple of $a$, and $y$ is a multiple of
$a_i$. So $a_i$ is an atom of $E_i$.

Conversely, let $a_i$ be an atom of $E_i$, and let $a$ be the family with the $i$th coordinate $a_i$ and all others $0$. It belongs to $E$.
If $y\in E$ and $0\leq y\leq a$, then $y_j=0$ for $j\neq i$ and $y_i=ra_i$ for some $r\in\mathbb{R}$, so $y=ra$. Hence $a$ is an atom of
$E$.

(3) These sums are linear subspaces of the product ({prf:ref}`prop-lp-sum-rules`(5)), and they contain the families with at most one nonzero
coordinate. If $|x_i|\leq|y_i|$ for all $i$, then $\|x_i\|\leq\|y_i\|$ for all $i$, so $x$ belongs to each of them that contains $y$.
:::

For example, $C([0,1])$ is atomless, and the atoms of $c_0$ and of $\ell^p$ are the elements $te_n$ with $t>0$ and $n\in\mathbb{N}$.

(sec-homogeneous-calculus)=
## The calculus of homogeneous functions

:::{prf:definition} Homogeneous functions
:label: def-homogeneous-functions

For $n\in\mathbb{N}$, $H_n$ is the space of the continuous functions
$h\colon\mathbb{R}^n\to\mathbb{R}$ that are *positively homogeneous*, that is,
$h(t\xi)=th(\xi)$ for $t\geq0$ and $\xi\in\mathbb{R}^n$, with the pointwise order and the norm

$$
 \|h\|=\max\{|h(\xi)|:\xi\in\mathbb{R}^n,\ \max_i|\xi_i|=1\}.
$$

Restriction to the compact set $S_n=\{\xi\in\mathbb{R}^n:\max_i|\xi_i|=1\}$ identifies $H_n$
with $C(S_n)$, so $H_n$ is a Banach lattice. The *coordinate functions*
$\pi_1,\dots,\pi_n\in H_n$ are given by $\pi_i(\xi)=\xi_i$.
:::

:::{prf:theorem} Calculus of homogeneous functions
:label: thm-homogeneous-calculus

Let $E$ be a Banach lattice and $x=(x_1,\dots,x_n)\in E^n$. There is a unique lattice
homomorphism $\Phi\colon H_n\to E$ with $\Phi(\pi_i)=x_i$ for all $i$. For $h\in H_n$ the
element $\Phi(h)$ is written $h(x)$ or $h(x_1,\dots,x_n)$.

1. $|h(x_1,\dots,x_n)|\leq\|h\|\,(|x_1|\vee\dots\vee|x_n|)$ for $h\in H_n$.
1. If $T\colon E\to F$ is a lattice homomorphism into a Banach lattice, then $T(h(x))=h(Tx_1,\dots,Tx_n)$.
1. If $g\in H_m$ and $h_1,\dots,h_m\in H_n$, then the function $k$ on $\mathbb{R}^n$ with $k(\xi)=g(h_1(\xi),\dots,h_m(\xi))$ belongs to
   $H_n$, and $k(x)=g(h_1(x),\dots,h_m(x))$.
1. For fixed $h\in H_n$ the map $x\mapsto h(x)$ from $E^n$ to $E$ is continuous.
:::

:::{prf:proof}
*Existence and* (1). Let $u=|x_1|\vee\dots\vee|x_n|$. If $u=0$, take $\Phi=0$. Otherwise
$E_u$ with the norm $\|\cdot\|_u$ can be identified with some $C(K)$ such that $u$ corresponds
to $1$ ({prf:ref}`prop-principal-ideals` and {prf:ref}`thm-kakutani-am`). The elements
$x_i$ are then continuous functions on $K$ with $\max_i|x_i(s)|=1$ for all $s\in K$. Put
$\Phi(h)(s)=h(x_1(s),\dots,x_n(s))$. This is a lattice homomorphism $H_n\to C(K)=E_u\subseteq E$
with $\Phi(\pi_i)=x_i$ and $|\Phi(h)|\leq\|h\|u$.

*Uniqueness.* Let $\Phi$ and $\Phi'$ be two such homomorphisms. They are positive, hence
continuous ({prf:ref}`prop-positive-operators`). The set of those $h$ with
$\Phi(h)=\Phi'(h)$ is a closed vector sublattice of $H_n$ that contains $\pi_1,\dots,\pi_n$ and
hence $|\pi_1|\vee\dots\vee|\pi_n|$. On the set $S_n$ the last function is $1$, and the $\pi_i$
separate the points. By {prf:ref}`lem-lattice-stone-weierstrass` the set is $H_n$.

(2) and (3) follow from uniqueness. The map $h\mapsto T(h(x))$ is a lattice homomorphism
$H_n\to F$ that maps $\pi_i$ to $Tx_i$. With $k$ as in (3), the map $g\mapsto k(x)$ is a lattice
homomorphism $H_m\to E$ that maps the coordinate functions to the elements
$h_1(x),\dots,h_m(x)$.

(4) Let $\delta>0$. We claim that there is $C\geq0$ such that for all $\xi,\eta\in\mathbb{R}^n$

$$
 |h(\xi)-h(\eta)|\leq\delta\sum_i(|\xi_i|+|\eta_i|)+C\sum_i|\xi_i-\eta_i| .
$$

Both sides are positively homogeneous in $(\xi,\eta)$. If the claim fails, then for every
$C\in\mathbb{N}$ there are $\xi^C,\eta^C$ with $\sum_i(|\xi^C_i|+|\eta^C_i|)=1$ for which the
inequality fails. The numbers $|h(\xi^C)-h(\eta^C)|$ are bounded, so $\xi^C-\eta^C\to0$, and
then $h(\xi^C)-h(\eta^C)\to0$ by uniform continuity on bounded sets; but these numbers have
absolute value greater than $\delta$, a contradiction. Both sides of the claimed inequality
belong to $H_{2n}$. Lattice homomorphisms are positive, so by (3) the same inequality holds for
all $x,y\in E^n$:

$$
 |h(x)-h(y)|\leq\delta\sum_i(|x_i|+|y_i|)+C\sum_i|x_i-y_i| .
$$

Taking norms and letting first $y_i\to x_i$ and then $\delta\to0$ we obtain (4).
:::

In particular, an identity or inequality between expressions formed from finitely many variables
with linear and lattice operations, and more generally with functions in the classes $H_n$,
holds in every Banach lattice if it holds for real numbers.
In $C(K)$ the calculus is pointwise, by {prf:ref}`thm-homogeneous-calculus`(2) applied to the
evaluations, and in $L^p(\mu)$ it is pointwise almost everywhere, by uniqueness.

:::{prf:definition} Sums of powers
:label: def-p-sum

For elements $x_1,\dots,x_n$ of a Banach lattice and $1\leq p<\infty$, $(\sum_i|x_i|^p)^{1/p}$
is the element $h(x_1,\dots,x_n)$ for the function $h(\xi)=(\sum_i|\xi_i|^p)^{1/p}$ in $H_n$.
For $p=\infty$ the same expression denotes $|x_1|\vee\dots\vee|x_n|$, which corresponds to
$h(\xi)=\max_i|\xi_i|$, and for real numbers $a_i$ the expression $(\sum_i|a_i|^p)^{1/p}$
denotes $\max_i|a_i|$ if $p=\infty$.
:::

:::{prf:lemma} Sums of powers as suprema
:label: lem-p-sums

Let $E$ be a Banach lattice, $1\leq p,q\leq\infty$ with $1/p+1/q=1$, and $x_1,\dots,x_n\in E$.
Then

$$
 \Bigl(\sum_i|x_i|^p\Bigr)^{1/p}=\sup\Bigl\{\sum_ia_ix_i:a_i\in\mathbb{R},\ \Bigl(\sum_i|a_i|^q\Bigr)^{1/q}\leq1\Bigr\}.
$$

Hence $(\sum_i|x_i+y_i|^p)^{1/p}\leq(\sum_i|x_i|^p)^{1/p}+(\sum_i|y_i|^p)^{1/p}$ for
$y_1,\dots,y_n\in E$, and $(\sum_i|x_i|^p)^{1/p}\leq(\sum_i|y_i|^p)^{1/p}$ if $|x_i|\leq|y_i|$
for all $i$. If $z\in E_+$ and $x_i=a_iz$ with $a_i\in\mathbb{R}$, then
$(\sum_i|x_i|^p)^{1/p}=(\sum_i|a_i|^p)^{1/p}z$.
:::

:::{prf:proof}
Let $h(\xi)=(\sum_i|\xi_i|^p)^{1/p}$ and let $A$ be the set of the $a\in\mathbb{R}^n$ with
$(\sum_i|a_i|^q)^{1/q}\leq1$. By Hölder's inequality $h(\xi)=\max_{a\in A}\sum_ia_i\xi_i$ for
$\xi\in\mathbb{R}^n$. The calculus preserves inequalities, so $h(x_1,\dots,x_n)$ is an upper
bound of the elements $\sum_ia_ix_i$ with $a\in A$. Let $z$ be another one, and let
$\varepsilon>0$. There is a finite set $A_0\subseteq A$ such that for every $a\in A$ some
$b\in A_0$ satisfies $\sum_i|a_i-b_i|\leq\varepsilon$. Then
$h(\xi)\leq\max_{b\in A_0}\sum_ib_i\xi_i+\varepsilon\max_i|\xi_i|$, so
$h(x_1,\dots,x_n)\leq z+\varepsilon(|x_1|\vee\dots\vee|x_n|)$. Since $E_+$ is closed,
$h(x_1,\dots,x_n)\leq z$.

The triangle inequality follows from the formula. If $|x_i|\leq|y_i|$, then for $a\in A$ we have
$\sum_ia_ix_i\leq\sum_i|a_i|\,|y_i|\leq h(y_1,\dots,y_n)$, the last step by the calculus. The
last statement holds because $h(a_1\zeta,\dots,a_n\zeta)=h(a_1,\dots,a_n)|\zeta|$ for
$\zeta\in\mathbb{R}$.
:::

:::{prf:lemma} Sums of powers in the dual
:label: lem-dual-p-sums

Let $E$ be a Banach lattice, $1\leq p,q\leq\infty$ with $1/p+1/q=1$, $x_1,\dots,x_n\in E$, and
$f_1,\dots,f_n\in E^*$. Put $s=(\sum_i|x_i|^p)^{1/p}$ in $E$ and $g=(\sum_i|f_i|^q)^{1/q}$ in
$E^*$.

1. If $x\in E_+$, then $g(x)$ is the supremum of the numbers $\sum_if_i(y_i)$, where $y_i\in E$ and $(\sum_i|y_i|^p)^{1/p}\leq x$.
1. $\sum_if_i(x_i)\leq g(s)\leq\|g\|\,\|s\|$.
1. The norm $\|g\|$ is the supremum of the numbers $\sum_if_i(y_i)$, where $y_i\in E$ and the norm of $(\sum_i|y_i|^p)^{1/p}$ is at most
   $1$.
1. The norm $\|s\|$ is the maximum of the numbers $\sum_ik_i(x_i)$, where $k_i\in E^*$ and the norm of $(\sum_i|k_i|^q)^{1/q}$ is at most
   $1$.
:::

:::{prf:proof}
(1) Let $A$ be the set of the $a\in\mathbb{R}^n$ with $(\sum_i|a_i|^p)^{1/p}\leq1$. By
{prf:ref}`lem-p-sums`, $g$ is the supremum of the functionals $\sum_ia_if_i$ with $a\in A$,
hence of the increasing net of the suprema of finitely many of them. Let $a^1,\dots,a^m\in A$
and $k_j=\sum_ia^j_if_i$. By {prf:ref}`thm-riesz-kantorovich` and induction on $m$, the
number $(k_1\vee\dots\vee k_m)(x)$ is the supremum of the sums $\sum_jk_j(z_j)$ with
$z_j\in E_+$ and $\sum_jz_j=x$. Such a sum is $\sum_if_i(y_i)$ with $y_i=\sum_ja^j_iz_j$, and
{prf:ref}`lem-p-sums` gives

$$
 \Bigl(\sum_i|y_i|^p\Bigr)^{1/p}\leq\sum_j\Bigl(\sum_i|a^j_iz_j|^p\Bigr)^{1/p}\leq\sum_jz_j=x .
$$

So $g(x)$ is at most the supremum in (1), again by {prf:ref}`thm-riesz-kantorovich`.

Conversely, let $(\sum_i|y_i|^p)^{1/p}\leq x$. If $x=0$, then $y_i=0$ for all $i$. Otherwise
identify $E_x$ with a space $C(K)$ in which $x$ is the constant function $1$
({prf:ref}`prop-principal-ideals` and {prf:ref}`thm-kakutani-am`). Then the $y_i$ are
functions on $K$ with $(\sum_i|y_i(t)|^p)^{1/p}\leq1$ for all $t\in K$. Let $\varepsilon>0$. By
compactness there are a continuous partition of unity $p_1,\dots,p_m$ on $K$ and points
$t_1,\dots,t_m$ in $K$ such that $|y_i-\sum_jy_i(t_j)p_j|\leq\varepsilon$ on $K$ for every $i$.
Since $(y_i(t_j))_i\in A$,

$$
 \sum_if_i\Bigl(\sum_jy_i(t_j)p_j\Bigr)=\sum_j\Bigl(\sum_iy_i(t_j)f_i\Bigr)(p_j)\leq\sum_jg(p_j)=g(x),
$$

and the left-hand side differs from $\sum_if_i(y_i)$ by at most $\varepsilon\sum_i|f_i|(x)$. So
$\sum_if_i(y_i)\leq g(x)$.

(2) is (1) for $x=s$ and $y_i=x_i$. (3) follows from (1) and
{prf:ref}`thm-dual-banach-lattice`(2), applied to $g\geq0$.

(4) By (2) these numbers are at most $\|s\|$. Choose a positive $f\in E^*$ with $\|f\|\leq1$ and
$f(s)=\|s\|$ ({prf:ref}`thm-dual-banach-lattice`(4)). By {prf:ref}`lem-p-sums` the function
$P(y_1,\dots,y_n)=f((\sum_i|y_i|^p)^{1/p})$ is sublinear on $E^n$. The linear functional
$a(x_1,\dots,x_n)\mapsto a\|s\|$ on the line through $(x_1,\dots,x_n)$ is dominated by $P$, so
by {prf:ref}`thm-hahn-banach-sublinear` it has a linear extension to $E^n$ dominated by $P$.
This extension has the form $(y_1,\dots,y_n)\mapsto\sum_ik_i(y_i)$ with linear functionals $k_i$
on $E$, and $|k_i(y)|\leq f(|y|)$ for $y\in E$, so $k_i\in E^*$. By (1),
$(\sum_i|k_i|^q)^{1/q}\leq f$, so its norm is at most $1$, and $\sum_ik_i(x_i)=\|s\|$.
:::

(sec-complex-banach-lattices)=
## Complex Banach lattices

:::{prf:definition} Complex Banach lattice
:label: def-complex-banach-lattice

Let $E$ be a Banach lattice, and let $E_{\mathbb{C}}=\{x+iy:x,y\in E\}$ be the complexification
of the vector space $E$. The *modulus* of $z=x+iy$ is the element

$$
 |z|=\bigl(|x|^2+|y|^2\bigr)^{1/2}=\sup_{0\leq\theta\leq2\pi}\bigl((\cos\theta)x+(\sin\theta)y\bigr)
$$

of $E_+$, and its norm is $\|z\|=\|\,|z|\,\|$. The space $E_{\mathbb{C}}$ with the modulus and
this norm is called a *complex Banach lattice*, with *real part* $E$. Its positive
elements are the positive elements of $E$. If $E$ has a property that is defined by the order
and the norm, for instance if it is Dedekind complete, one says that $E_{\mathbb{C}}$ has it. A
linear map $E_{\mathbb{C}}\to F_{\mathbb{C}}$ is *positive*, or a *lattice
homomorphism*, if it maps $E$ into $F$ and its restriction $E\to F$ is positive, or a lattice
homomorphism.
:::

The two expressions for the modulus agree by {prf:ref}`lem-p-sums` with $p=q=2$: the supremum
there is over the disc $a_1^2+a_2^2\leq1$, which is the convex hull of the circle, so the two
sets of elements have the same upper bounds. For $C(K)$ and $L^p(\mu)$ one obtains the spaces of
complex functions with their usual modulus and norm.

:::{prf:proposition} The modulus
:label: prop-complex-banach-lattice

Let $E$ and $F$ be Banach lattices, $z,w\in E_{\mathbb{C}}$, and $a\in\mathbb{C}$.

1. $|az|=|a|\,|z|$ and $|z+w|\leq|z|+|w|$, and $|z|=0$ only for $z=0$. If $z=x+iy$ with $x,y\in E$, then $|x|\vee|y|\leq|z|\leq|x|+|y|$.
   With its norm $E_{\mathbb{C}}$ is a complex Banach space.
1. If $T\colon E\to F$ is positive, its complex-linear extension $T\colon E_{\mathbb{C}}\to F_{\mathbb{C}}$ satisfies $|Tz|\leq T|z|$ and
   has the same norm as $T\colon E\to F$. If $T$ is a lattice homomorphism, then $|Tz|=T|z|$.
1. Let $u\in E_+$, $u\neq0$, and identify $E_u$ with $C(K)$ as in {prf:ref}`thm-kakutani-am`. Then $\{z\in E_{\mathbb{C}}:|z|\leq nu\text{
   for some }n\in\mathbb{N}\}$ is the space of the continuous complex functions on $K$, with the pointwise modulus.
1. If $|z|\leq u_1+\dots+u_n$ with $u_j\in E_+$, then $z=z_1+\dots+z_n$ for some $z_j\in E_{\mathbb{C}}$ with $|z_j|\leq u_j$.
1. For $f\in(E_{\mathbb{C}})^*$ let $g$ and $h$ be the real and imaginary parts of the restriction of $f$ to $E$. Then $f\mapsto g+ih$ is an
   isometric isomorphism of $(E_{\mathbb{C}})^*$ onto $(E^*)_{\mathbb{C}}$, and $|g+ih|(x)=\sup\{|f(z)|:z\in E_{\mathbb{C}},\ |z|\leq x\}$
   for $x\in E_+$.
:::

:::{prf:proof}
(1) The identities and inequalities hold for complex numbers, so they hold in $E$ by the
calculus of {prf:ref}`thm-homogeneous-calculus`. They show that $\|\cdot\|$ is a norm with
$\max\{\|x\|,\|y\|\}\leq\|x+iy\|\leq\|x\|+\|y\|$, so $E_{\mathbb{C}}$ is complete.

(2) Let $z=x+iy$. For every $\theta$ the element $(\cos\theta)Tx+(\sin\theta)Ty$ is at most
$T|z|$, so $|Tz|\leq T|z|$ and $\|Tz\|\leq\|T\|\,\|z\|$. The last statement is
{prf:ref}`thm-homogeneous-calculus`(2).

(3) By (1), $|x+iy|\leq nu$ for some $n$ if and only if $x,y\in E_u$. The modulus of $x+iy$ is
the same in $E$ and in $E_u$, by {prf:ref}`thm-homogeneous-calculus`(2) for the inclusion
$E_u\to E$, and it is pointwise in $C(K)$.

(4) Let $u=\sum_ju_j$; we may assume that $u\neq0$. In the notation of (3), $z$ and the $u_j$
are functions on $K$ with $|z|\leq1$ and $\sum_ju_j=1$. Take $z_j=zu_j$.

(5) Clearly $f\mapsto g+ih$ is a complex-linear bijection onto $(E^*)_{\mathbb{C}}$. For
$x,y\in E$ the real part of $f(x+iy)$ is $g(x)-h(y)$. {prf:ref}`lem-dual-p-sums`(1) with
$p=q=2$ and the functionals $g$ and $-h$ shows that for $x_0\in E_+$ the number $|g+ih|(x_0)$ is
the supremum of the real parts of $f(z)$ with $|z|\leq x_0$, and by (1) this is the supremum of
the numbers $|f(z)|$. The supremum over the $x_0\in E_+$ with $\|x_0\|\leq1$ is $\|\,|g+ih|\,\|$
by {prf:ref}`thm-dual-banach-lattice`(2), and it is $\|f\|$, since $\|z\|=\|\,|z|\,\|$.
:::

(sec-order-continuous-norms)=
## Order continuous norms

:::{prf:definition} Order continuous norms and KB-spaces
:label: def-order-continuous-norm

Let $E$ be a Banach lattice. Its norm is *order continuous* if $\|x_i\|\to0$ for every net
$x_i\downarrow0$ in $E$. The space $E$ is a
*KB-space* (Kantorovich–Banach space) if every increasing norm bounded sequence in $E_+$
converges in norm. It is *monotonically
complete* if every increasing norm bounded net in $E_+$ has a supremum, and it has the
*Fatou property* if $\|x\|=\sup_i\|x_i\|$ for every net $x_i\uparrow x$ in $E_+$.
:::

:::{prf:lemma} Disjoint sequences
:label: lem-disjoint-sequences

Let $E$ be a Banach lattice and $x\in E_+$, and suppose that every sequence of pairwise disjoint
elements of $[0,x]$ converges to $0$ in norm. If $y_n\in E_+$ and $y_1+\dots+y_n\leq x$ for all
$n$, then $\|y_n\|\to0$.
:::

:::{prf:proof}
We may assume that $x\neq0$. For $k\geq2$ call a sequence $(u_n)$ in
$[0,x]$ *$k$-disjoint* if $u_{n_1}\wedge\dots\wedge u_{n_k}=0$ whenever $n_1<\dots<n_k$. We
show by induction on $k$ that every $k$-disjoint sequence in $[0,x]$ converges to $0$ in norm.
For $k=2$ this is the hypothesis. Let it hold for $k$, let $(u_n)$ be $(k+1)$-disjoint and
$0<\varepsilon<1$. Put $s_n=\varepsilon^{-1}\sum_{i<n}u_i$ and

$$
 v_n=(u_n-s_n-\varepsilon x)^+,\qquad w_n=u_n\wedge s_n .
$$

For $n<m$ we have $v_m\leq(x-\varepsilon^{-1}u_n)^+=\varepsilon^{-1}(\varepsilon x-u_n)^+$ and
$v_n\leq(u_n-\varepsilon x)^+$, so $v_n\wedge v_m=0$. By
{prf:ref}`prop-vector-lattice-rules`(4), for $n_1<\dots<n_k$

$$
 w_{n_1}\wedge\dots\wedge w_{n_k}\leq u_{n_1}\wedge\dots\wedge u_{n_k}\wedge s_{n_1}
 \leq\varepsilon^{-1}\sum_{i<n_1}u_{n_1}\wedge\dots\wedge u_{n_k}\wedge u_i=0 .
$$

So $(v_n)$ is $2$-disjoint and $(w_n)$ is $k$-disjoint, and both converge to $0$ in norm. Since
$u_n=w_n+(u_n-s_n)^+\leq w_n+v_n+\varepsilon x$, we get $\limsup_n\|u_n\|\leq\varepsilon\|x\|$,
and $\varepsilon$ is arbitrary.

Now let $(y_n)$ be as in the lemma, let $k\in\mathbb{N}$ and $u_n=(y_n-\frac1{k+1}x)^+$.
Identify $E_x$ with a space $C(K)$ in which $x$ is the constant function $1$
({prf:ref}`prop-principal-ideals` and {prf:ref}`thm-kakutani-am`). If $k+1$ of the
functions $u_n$ were positive at a point of $K$, the sum of the corresponding $y_n$ would be
greater than $1$ there. So $(u_n)$ is $(k+1)$-disjoint, and $\|u_n\|\to0$. Since
$y_n\leq u_n+\frac1{k+1}x$, it follows that $\limsup_n\|y_n\|\leq\frac1{k+1}\|x\|$ for every
$k$.
:::

:::{prf:theorem} Order continuity of the norm
:label: thm-order-continuous-norm

For a Banach lattice $E$ the following are equivalent.

1. The norm of $E$ is order continuous.
1. Every increasing order bounded sequence in $E$ converges in norm.
1. Every order bounded sequence of pairwise disjoint elements of $E_+$ converges to $0$ in norm.
1. $E$ is $\sigma$-Dedekind complete, and $\|x_n\|\to0$ for every sequence $x_n\downarrow0$ in $E$.
1. Every order interval of $E$ is weakly compact.
1. $E$ is an ideal of $E^{**}$.
1. Every positive functional on $E$ is order continuous.

In this case $E$ is Dedekind complete, and every increasing order bounded net in $E$ converges
in norm to its supremum.
:::

:::{prf:proof}
(1)$\Rightarrow$(2). Let $(x_n)$ be increasing with an upper bound, and let $D$ be the set of
all upper bounds of $(x_n)$. If $y,y'\in D$, then $y\wedge y'\in D$, so the elements $y-x_n$
with $y\in D$ and $n\in\mathbb{N}$ form a decreasing net in $E_+$. If $0\leq z\leq y-x_n$ for
all $y\in D$ and all $n$, then $y-z\in D$ for all $y\in D$, so $y-kz\in D$ for all
$k\in\mathbb{N}$ and $kz\leq y-x_1$; since $E$ is Archimedean, $z=0$. Hence the infimum of the
net is $0$. By (1), for $\varepsilon>0$ there are $y\in D$ and $n$ with
$\|y-x_n\|\leq\varepsilon$, and then $\|x_m-x_n\|\leq\varepsilon$ for $m\geq n$. So $(x_n)$ is a
Cauchy sequence.

(2) *implies* (1), (4), *and the last statement.* Let $(x_i)$ be an increasing order
bounded net. If it were not a Cauchy net, there would be $\varepsilon>0$ and indices
$i_1\leq i_2\leq\dots$ with $\|x_{i_{n+1}}-x_{i_n}\|\geq\varepsilon$ for all $n$, against (2).
So it converges in norm, and the limit is its supremum ({prf:ref}`prop-lattice-norm`(3)).
Applying this to the finite suprema of the elements of an order bounded set we see that $E$ is
Dedekind complete. If $x_i\downarrow0$, then $-x_i\uparrow0$ and the net $(-x_i)_{i\geq i_0}$ is
order bounded, so $\|x_i\|\to0$. This gives (1) and (4).

(4)$\Rightarrow$(2). If $(x_n)$ is increasing and order bounded, then it has a supremum $x$, and
$x-x_n\downarrow0$.

(2)$\Leftrightarrow$(3). Let $(x_n)$ be a sequence of pairwise disjoint elements of $[0,x]$. By
{prf:ref}`prop-vector-lattice-rules`(4) and (5),
$x_1+\dots+x_n=x_1\vee\dots\vee x_n\leq x$, so under (2) the series $\sum_nx_n$ converges and
$\|x_n\|\to0$. Conversely, let (3) hold and let $(x_n)$ be increasing and order bounded. If
$(x_n)$ does not converge, then after passing to a subsequence $\|x_{n+1}-x_n\|\geq\varepsilon$
for some $\varepsilon>0$ and all $n$. But the elements $y_n=x_{n+1}-x_n$ are positive, and their
partial sums $x_{n+1}-x_1$ have a common upper bound, so $\|y_n\|\to0$ by
{prf:ref}`lem-disjoint-sequences`, a contradiction.

(1)$\Leftrightarrow$(7). If $f$ is a positive functional, it is continuous, so (1) implies
$f(x_i)\downarrow0$ for $x_i\downarrow0$. Conversely, let (7) hold and $x_i\downarrow0$. Every
element of $E^*$ is a difference of positive functionals, so the increasing net $(-x_i)$
converges weakly to $0$. The cone $E_+$ is normal, so it converges in norm by Dini's theorem
({prf:ref}`thm-dini-normal-cone`).

(2)$\Rightarrow$(5). It is enough to consider $[0,x]$ with $x\in E_+$. This set is convex and
norm closed, hence weakly closed ({prf:ref}`thm-mazur`). Let $f\in E^*$. By James's theorem
({prf:ref}`thm-james`) it is enough to show that $f$ attains its supremum on $[0,x]$, which
is $f^+(x)$. Choose $y_n\in[0,x]$ with $f(y_n)\geq f^+(x)-2^{-n}$. Since $f=f^+-f^-$,

$$
 f^+(x-y_n)+f^-(y_n)=f^+(x)-f(y_n)\leq2^{-n},
$$

and both terms on the left are at least $0$. As we have seen, $E$ is Dedekind complete. Let
$z_n=\sup_{k\geq n}y_k$. The elements $y_n\vee\dots\vee y_m$ converge in norm to $z_n$ as
$m\to\infty$, and $f^-(y_n\vee\dots\vee y_m)\leq\sum_{k=n}^mf^-(y_k)$, so $f^-(z_n)\leq2^{1-n}$.
Also $f^+(x-z_n)\leq f^+(x-y_n)\leq2^{-n}$. The sequence $(z_n)$ in $[0,x]$ is decreasing, so it
converges in norm to some $z\in[0,x]$, and $f^-(z)=0=f^+(x-z)$. Hence $f(z)=f^+(z)=f^+(x)$.

(5)$\Rightarrow$(6). Let $x\in E_+$ and $\Phi\in E^{**}$ with $0\leq\Phi\leq x$. We claim that
$\Phi$ is in the weak* closure of the convex set $[0,x]\subseteq E$. Otherwise, by
{prf:ref}`thm-separation` for the weak* topology and
{prf:ref}`prop-weak-continuous-functionals`, there is $f\in E^*$ with
$\Phi(f)>\sup\{f(y):y\in[0,x]\}=f^+(x)$; but $\Phi(f)\leq\Phi(f^+)\leq f^+(x)$. The weak*
topology of $E^{**}$ induces on $E$ the weak topology, so by (5) the set $[0,x]$ is weak*
compact, hence weak* closed, and $\Phi\in E$. If $\Psi\in E^{**}$ and $|\Psi|\leq|y|$ with
$y\in E$, then $\Psi^+$ and $\Psi^-$ are between $0$ and $|y|$, so $\Psi\in E$.

(6)$\Rightarrow$(5). Let $x\in E_+$. By (6), $[0,x]$ is also the order interval between $0$ and
$x$ in $E^{**}$. This is norm bounded and weak* closed, so it is weak* compact by the
Banach–Alaoglu theorem, and so $[0,x]$ is weakly compact.

(5)$\Rightarrow$(2). Let $(x_n)$ be increasing in an order interval, and let $x$ be a weak
cluster point of it. For positive $f\in E^*$ the sequence $(f(x_n))$ is increasing and bounded,
so it converges to $f(x)$. Hence $x_n\rightharpoonup x$, and $x_n\to x$ in norm by
{prf:ref}`thm-dini-normal-cone`.
:::

By {prf:ref}`thm-order-continuous-norm`(2), a closed vector sublattice of a Banach lattice
with order continuous norm has order continuous norm.

:::{prf:theorem} Order continuous norms and copies of $\ell^\infty$
:label: thm-order-continuity-ell-infinity

Let $E$ be a $\sigma$-Dedekind complete Banach lattice. The norm of $E$ is order continuous if and only if no closed vector sublattice of
$E$ is lattice isomorphic to $\ell^\infty$. If the norm of $E$ is not order continuous, then there are a lattice homomorphism
$V\colon\ell^\infty\to E$ and real numbers $C\geq\delta>0$ with $\delta\|t\|\leq\|Vt\|\leq C\|t\|$ for all $t\in\ell^\infty$.
:::

:::{prf:proof}
Let the norm of $E$ be order continuous, and suppose that $V\colon\ell^\infty\to F$ is a lattice isomorphism onto a closed vector sublattice
$F$ of $E$. Then $F$ is a Banach lattice, and the positive map $V^{-1}\colon F\to\ell^\infty$ is bounded
({prf:ref}`prop-positive-operators`). The elements $Ve_n$, where $e_n$ are the unit vectors, are pairwise disjoint and lie between $0$ and
the image of the constant sequence $1$. So $\|Ve_n\|\to0$ by {prf:ref}`thm-order-continuous-norm`(3). But
$1=\|e_n\|\leq\|V^{-1}\|\,\|Ve_n\|$ for all $n$, a contradiction.

Now suppose that the norm of $E$ is not order continuous. By {prf:ref}`thm-order-continuous-norm`(3) there is an order bounded sequence of
pairwise disjoint elements of $E_+$ that does not converge to $0$ in norm. After passing to a subsequence we have pairwise disjoint
$x_1,x_2,\dots$ in $E_+$, an element $x\in E_+$ with $x_n\leq x$ for all $n$, and $\delta>0$ with $\|x_n\|\geq\delta$ for all $n$. For
$t=(t_n)\in\ell^\infty$ with $t\geq0$ let $s_n(t)=t_1x_1+\dots+t_nx_n$. The elements $t_kx_k$ are pairwise disjoint, so by
{prf:ref}`prop-vector-lattice-rules`(4) and (5) and induction

$$
 s_n(t)=t_1x_1\vee\dots\vee t_nx_n\leq\|t\|x .
$$

The sequence $(s_n(t))_n$ is increasing and order bounded, so it has a supremum $Vt$ in $E$, which is also the supremum of the elements
$t_kx_k$ with $k\in\mathbb{N}$.

Let $t,t'\geq0$ in $\ell^\infty$. Then $s_n(t+t')=s_n(t)+s_n(t')\leq Vt+Vt'$ for all $n$, so $V(t+t')\leq Vt+Vt'$. If $m\leq n$, then
$s_m(t)+s_n(t')\leq s_n(t+t')\leq V(t+t')$. Taking the supremum first over $n$ and then over $m$ we get $Vt+Vt'\leq V(t+t')$
({prf:ref}`lem-l-group-distributive`). So $V$ is additive on the positive elements of $\ell^\infty$, and by
{prf:ref}`lem-additive-extension` it extends to a positive linear map $V\colon\ell^\infty\to E$.

Let $t\wedge t'=0$. Then $t_kx_k\wedge t'_lx_l=0$ for all $k,l\in\mathbb{N}$: for $k=l$ one of the numbers $t_k,t'_k$ is $0$, and for $k\neq
l$ the elements $x_k$ and $x_l$ are disjoint. Two applications of {prf:ref}`lem-l-group-distributive` show that $Vt\wedge Vt'$ is the
supremum of these elements, so $Vt\wedge Vt'=0$. By {prf:ref}`prop-lattice-homomorphisms`, $V$ is a lattice homomorphism.

For $t\in\ell^\infty$ and $k\in\mathbb{N}$ we have $|t_k|x_k\leq V|t|=|Vt|\leq\|t\|x$, so $\delta|t_k|\leq\|Vt\|\leq\|x\|\,\|t\|$. Hence
$\delta\|t\|\leq\|Vt\|\leq C\|t\|$ with $C=\|x\|$, and $C\geq\|x_1\|\geq\delta$. So $V$ is injective, and its range is complete, hence
closed. The range is a vector sublattice, and $V$ is a lattice isomorphism of $\ell^\infty$ onto it.
:::

:::{prf:corollary} Separable Banach lattices
:label: cor-separable-order-continuous-norm

Every separable $\sigma$-Dedekind complete Banach lattice has an order continuous norm.
:::

:::{prf:proof}
Let $E$ be a $\sigma$-Dedekind complete Banach lattice whose norm is not order continuous, and let $V$ and $\delta$ be as in
{prf:ref}`thm-order-continuity-ell-infinity`. For $A\subseteq\mathbb{N}$ let $1_A\in\ell^\infty$ be the characteristic function of $A$. If
$A\neq B$, then $\|V1_A-V1_B\|\geq\delta\|1_A-1_B\|=\delta$, so the open balls with radius $\delta/2$ about the elements $V1_A$ are pairwise
disjoint. By {prf:ref}`thm-cantor-cardinality` there are uncountably many of them, so $E$ is not separable
({prf:ref}`prop-separable-spaces`(5)).
:::

In these two results $\sigma$-Dedekind completeness cannot be omitted. The Banach lattice $C([0,1])$ is separable
({prf:ref}`prop-separability-classical`), so by the same argument no closed vector sublattice of it is lattice isomorphic to $\ell^\infty$,
but its norm is not order continuous (see {prf:ref}`ex-order-continuity`).

:::{prf:proposition} Monotone completeness
:label: prop-monotonically-complete

Let $E$ be a Banach lattice and $F$ a normed vector lattice.

1. If $E$ is monotonically complete, then it is Dedekind complete.
1. The Banach lattice $F^*$ is monotonically complete and has the Fatou property.
1. If $E$ is a KB-space, then every increasing norm bounded net in $E_+$ converges in norm to its supremum. So a KB-space is monotonically
   complete and has the Fatou property, and its norm is order continuous.
:::

:::{prf:proof}
(1) Let $A$ be a non-empty set with an upper bound $y$, and let $a\in A$. The elements $b-a$,
where $b$ is the supremum of $a$ and of finitely many elements of $A$, form an increasing net in
$[0,y-a]$, which is norm bounded. If $s$ is its supremum, then $s+a=\sup A$. Infima are obtained
by passing to negatives.

(2) Let $(f_i)$ be an increasing net of positive functionals with $\|f_i\|\leq M$. For
$x\in E_+$ let $f(x)=\sup_if_i(x)\leq M\|x\|$. This is additive on $E_+$, so it extends to a
positive functional $f$ with $|f(x)|\leq f(|x|)\leq M\|x\|$. Clearly $f=\sup_if_i$ and
$\|f\|\leq\sup_i\|f_i\|\leq\|f\|$. This proves both statements.

(3) As in the proof of {prf:ref}`thm-order-continuous-norm`, an increasing net in $E_+$ that
is not a Cauchy net contains an increasing sequence that is not a Cauchy sequence. So in a
KB-space every increasing norm bounded net in $E_+$ converges in norm, and its limit is its
supremum. Hence the first two statements hold. An increasing order bounded sequence $(x_n)$
converges in norm, because $(x_n-x_1)$ does, so the norm is order continuous by
{prf:ref}`thm-order-continuous-norm`.
:::

:::{prf:theorem} KB-spaces and the bidual
:label: thm-kb-space

A Banach lattice $E$ is a KB-space if and only if it is a band of $E^{**}$. In particular, every
reflexive Banach lattice is a KB-space.
:::

:::{prf:proof}
Let $E$ be a KB-space. Its norm is order continuous, so $E$ is an ideal of $E^{**}$
({prf:ref}`thm-order-continuous-norm`). Let $A\subseteq E$ be a non-empty set with supremum
$\Phi$ in $E^{**}$, and let $a\in A$. The elements $b-a$, where $b$ is the supremum of $a$ and
of finitely many elements of $A$, form an increasing net in $E_+$ with supremum $\Phi-a$ in
$E^{**}$, and it is norm bounded. By {prf:ref}`prop-monotonically-complete`(3) it
converges in norm to some $y\in E$, and $y=\Phi-a$ by {prf:ref}`prop-lattice-norm`(3),
applied in $E^{**}$. So $\Phi\in E$.

Conversely, let $E$ be a band of $E^{**}$ and $(x_n)$ an increasing norm bounded sequence in
$E_+$. By {prf:ref}`prop-monotonically-complete`(2) it has a supremum $\Phi$ in $E^{**}$,
and $\Phi\in E$ because $E$ is a band. So $(x_n)$ is order bounded in $E$. Since $E$ is an ideal
of $E^{**}$, its norm is order continuous, and $(x_n)$ converges in norm
({prf:ref}`thm-order-continuous-norm`).
:::

A Banach lattice is a KB-space if and only if it is weakly sequentially complete (see
{prf:ref}`prop-ell1`), that is, every sequence $(x_n)$ in it for which $(f(x_n))$
converges for every $f\in E^*$ converges weakly; and also if and only if it has no closed vector
sublattice that is lattice isomorphic to $c_0$.

:::{prf:example}
:label: ex-order-continuity

For $1\leq p<\infty$ the space $L^p(\mu)$ is a KB-space: an increasing norm bounded sequence of
positive functions converges almost everywhere to a function in $L^p(\mu)$ by the monotone
convergence theorem, and then in norm by the dominated convergence theorem.

The norm of $c_0$ is order continuous by {prf:ref}`thm-order-continuous-norm`(2), since an
increasing order bounded sequence converges uniformly. But $c_0$ is not a KB-space, and not
monotonically complete, because the sequence $(e_1+\dots+e_n)_n$ has no upper bound in $c_0$.

The space $\ell^\infty$ is the dual of $\ell^1$, so it is monotonically complete and has the
Fatou property. Its norm is not order continuous: the unit vectors $e_n$ are pairwise disjoint
and lie in the order interval between $0$ and the constant sequence $1$.

If $K$ is an infinite compact Hausdorff space, the norm of $C(K)$ is not order continuous.
Indeed, $K$ has a sequence of pairwise disjoint non-empty open subsets, and so there are
pairwise disjoint functions $f_n\in C(K)$ with $0\leq f_n\leq1$ and $\|f_n\|=1$. A positive
functional on $C(K)$ need not be order continuous: on $C([0,1])$ the functions
$f_n(t)=\max\{0,1-nt\}$ satisfy $f_n\downarrow0$, but $f_n(0)=1$ for all $n$.
:::

(sec-p-convex-lattices)=
## Convexity and concavity

:::{prf:definition} Convexity and concavity
:label: def-p-convex-lattice

Let $E$ be a Banach lattice and $1\leq p\leq\infty$. It is *$p$-convex* if there is a
constant $M$ such that

$$
 \Bigl\|\Bigl(\sum_i|x_i|^p\Bigr)^{1/p}\Bigr\|\leq M\Bigl(\sum_i\|x_i\|^p\Bigr)^{1/p}
$$

for all finite families $x_1,\dots,x_n$ in $E$, and *$p$-concave* if there is a constant
$M$ such that

$$
 \Bigl(\sum_i\|x_i\|^p\Bigr)^{1/p}\leq M\Bigl\|\Bigl(\sum_i|x_i|^p\Bigr)^{1/p}\Bigr\|
$$

for all such families; we then also say that $E$ is $p$-convex, or $p$-concave, *with
constant* $M$.
:::

Every Banach lattice is $1$-convex and $\infty$-concave with constant $1$. The space $L^p(\mu)$
is $p$-convex and $p$-concave with constant $1$, since for $p<\infty$ both sides are equal to
$(\int\sum_i|f_i|^p\,d\mu)^{1/p}$. It follows from the definitions that the Banach lattices that
are $\infty$-convex with constant $1$ are the AM-spaces, and those that are $1$-concave with
constant $1$ are the AL-spaces. If $E$ is $p$-convex with constant $M$ and $1\leq r\leq p$, then
$E$ is $r$-convex with constant $M$, and if $E$ is $p$-concave with constant $M$ and
$p\leq r\leq\infty$, then $E$ is $r$-concave with constant $M$.

:::{prf:theorem} Duality of convexity and concavity
:label: thm-convexity-duality

Let $E$ be a Banach lattice, $1\leq p,q\leq\infty$ with $1/p+1/q=1$, and $M\geq0$. Then $E$ is
$p$-convex with constant $M$ if and only if $E^*$ is $q$-concave with constant $M$, and $E$ is
$p$-concave with constant $M$ if and only if $E^*$ is $q$-convex with constant $M$.
:::

:::{prf:proof}
Let $f_1,\dots,f_n\in E^*$ and $g=(\sum_i|f_i|^q)^{1/q}$.

Let $E$ be $p$-convex with constant $M$, and $0<\varepsilon<1$. Choose $x_i\in E$ with
$\|x_i\|\leq1$ and $f_i(x_i)\geq(1-\varepsilon)\|f_i\|$, and $a_i\geq0$ with
$(\sum_ia_i^p)^{1/p}\leq1$ and $\sum_ia_i\|f_i\|=(\sum_i\|f_i\|^q)^{1/q}$. By
{prf:ref}`lem-dual-p-sums`(2)

$$
 (1-\varepsilon)\Bigl(\sum_i\|f_i\|^q\Bigr)^{1/q}\leq\sum_if_i(a_ix_i)
 \leq\|g\|\,\Bigl\|\Bigl(\sum_i|a_ix_i|^p\Bigr)^{1/p}\Bigr\|\leq M\|g\| .
$$

So $E^*$ is $q$-concave with constant $M$.

Let $E$ be $p$-concave with constant $M$. Let $y_1,\dots,y_n\in E$ be such that the norm of
$(\sum_i|y_i|^p)^{1/p}$ is at most $1$. By Hölder's inequality

$$
 \sum_if_i(y_i)\leq\Bigl(\sum_i\|f_i\|^q\Bigr)^{1/q}\Bigl(\sum_i\|y_i\|^p\Bigr)^{1/p}
 \leq M\Bigl(\sum_i\|f_i\|^q\Bigr)^{1/q} .
$$

By {prf:ref}`lem-dual-p-sums`(3) the left-hand sides have the supremum $\|g\|$, so $E^*$ is
$q$-convex with constant $M$.

For the converse implications apply these statements to $E^*$: if $E^*$ is $q$-concave with
constant $M$, then $E^{**}$ is $p$-convex with constant $M$, and if $E^*$ is $q$-convex with
constant $M$, then $E^{**}$ is $p$-concave with constant $M$. By
{prf:ref}`thm-dual-banach-lattice`(5) and {prf:ref}`thm-homogeneous-calculus`(2) these properties
pass to $E$.
:::

(sec-positive-contractions)=
## Eigenvectors of positive contractions

:::{prf:definition} Positive contractions
:label: def-positive-contraction

Let $\mathbb{T}=\{\lambda\in\mathbb{C}:|\lambda|=1\}$. A *positive contraction* on a real
or complex Banach lattice $E$ is a positive linear map $T\colon E\to E$ with $\|T\|\leq1$. In
[](#sec-positive-contractions) the dimension of a vector space is an element of
$\{0,1,2,\dots,\infty\}$, where $\infty$ is the dimension of every infinite-dimensional space.
:::

Let $E$ be a complex Banach lattice, $T\colon E\to E$ a positive linear map,
$\lambda\in\mathbb{T}$, and $k\in\mathbb{Z}$. If $T$ is a lattice homomorphism, then

$$
 \dim\ker(\lambda-T)\leq\dim\ker(\lambda^k-T)
$$

({prf:ref}`lem-phase-powers`). So if $\lambda$ is an eigenvalue of $T$, then all powers of
$\lambda$ are eigenvalues as well. We show here that the inequality holds for every positive
contraction $T$ if $E$ is monotonically complete and has the Fatou property, for example if $E$
is the dual of a Banach lattice or a KB-space ({prf:ref}`prop-monotonically-complete`).

The inequality holds in other cases as well. Let $T$ be a positive linear map with spectral
radius $1$ ({prf:ref}`def-spectrum`). If $T$ is power bounded, that is, $\sup_n\|T^n\|<\infty$,
the inequality holds for all $\lambda\in\mathbb{T}$ when $E$ is a KB-space, and when $E=L^*$ for
a Banach lattice $L$ and $T$ is the adjoint of a bounded linear map on $L$
({prf:ref}`cor-order-continuous-power-bounded`). It also holds if the norm of $E$ is order
continuous and the averages $\frac1n\sum_{j=0}^{n-1}T^j$ converge pointwise, and if every orbit
$\{T^nx:n\geq0\}$ is relatively weakly compact; these two cases are not treated here. All these
statements are about eigenvectors. An element of the spectrum need not be an eigenvalue.

:::{prf:theorem} Fixed spaces of positive contractions
:label: thm-fixed-space-lattice

Let $E$ be a monotonically complete Banach lattice with the Fatou property, let $(T_i)_{i\in I}$
be a family of positive contractions on $E$ that commute with each other, and let
$F=\{x\in E:T_ix=x\text{ for all }i\in I\}$.

1. Let $G$ be a non-empty subset of $F$ that has a supremum $g$ in $E$. Then $G$ has a supremum $g'$ in the ordered vector space $F$, and
   $g\leq g'$ and $\|g'\|\leq\|g\|$. If $g\geq0$, then $\|g'\|=\|g\|$.
1. With the order and the norm of $E$ the space $F$ is a Banach lattice. It is monotonically complete and has the Fatou property.
1. The elements of $E_{\mathbb{C}}$ that are fixed by the complex-linear extensions of all $T_i$ are the elements of $F_{\mathbb{C}}=F+iF$,
   and the norm of the complex Banach lattice $F_{\mathbb{C}}$ is the norm of $E_{\mathbb{C}}$.
:::

:::{prf:proof}
(1) Let $H$ be the set of the upper bounds $h$ of $G$ in $E$ such that $h\leq u$ for every upper
bound $u\in F$ of $G$, $T_ih\geq h$ for all $i$, and $\|h\|\leq\|g\|$. For $x\in G$ we have
$T_ig\geq T_ix=x$, so $T_ig\geq g$ and $g\in H$. If $h\in H$, then $T_ih\in H$: we have
$T_ih\geq h$ and $\|T_ih\|\leq\|h\|$, if $u\in F$ is an upper bound of $G$ then
$T_ih\leq T_iu=u$, and $T_jT_ih=T_iT_jh\geq T_ih$.

Every non-empty chain $C\subseteq H$ has an upper bound in $H$. Indeed, let $h_0\in C$. The
elements $h-h_0$ with $h\in C$ and $h\geq h_0$ form an increasing norm bounded net in $E_+$, so
$C$ has a supremum $c$ in $E$. Clearly $c$ is an upper bound of $G$, $c\leq u$ for every upper
bound $u\in F$ of $G$, and $T_ic\geq T_ih\geq h$ for $h\in C$, so $T_ic\geq c$. The net
$(h^+\vee c^-)_{h\in C}$ is increasing with supremum $c^+\vee c^-=|c|$. Since $c^-\leq h^-$, we
have $h^+\vee c^-\leq|h|$. By the Fatou property $\|c\|=\sup_h\|h^+\vee c^-\|\leq\|g\|$. So
$c\in H$.

By Zorn's lemma $H$ has a maximal element $g'$. Since $T_ig'\in H$ and $T_ig'\geq g'$, we have
$T_ig'=g'$ for all $i$. So $g'\in F$, and $g'$ is the supremum of $G$ in $F$. Since $g'$ is an
upper bound of $G$, it satisfies $g\leq g'$, and if $g\geq0$, then $\|g\|\leq\|g'\|$.

(2) Let $x\in F$. By (1) the set $\{x,-x\}$ has a supremum $|x|_F$ in $F$, with $|x|_F\geq|x|$
and $\|\,|x|_F\,\|=\|x\|$. So any two elements $x,y\in F$ have the supremum
$\frac12(x+y+|x-y|_F)$ in $F$, and $F$ is a vector lattice. If $|x|_F\leq|y|_F$, then
$\|x\|=\|\,|x|_F\,\|\leq\|\,|y|_F\,\|=\|y\|$. Since $F$ is closed in $E$, it is a Banach
lattice. An increasing norm bounded net $(x_i)$ in $F_+$ has a supremum $g\geq0$ in $E$, and
hence a supremum $g'$ in $F$ with $\|g'\|=\|g\|=\sup_i\|x_i\|$, by (1) and the Fatou property of
$E$.

(3) The first statement is clear. Let $x,y\in F$. In $E$ and in $F$ the modulus of $x+iy$ is the
supremum of the elements $(\cos\theta)x+(\sin\theta)y$ with $0\leq\theta\leq2\pi$, which belong
to $F$. By (1) the two suprema have the same norm.
:::

:::{prf:example}
:label: ex-fixed-space-not-sublattice

Let $E=\mathbb{R}^3$ with the maximum norm and $T(a,b,c)=(\frac12(b+c),c,b)$. This is a positive
contraction, and $T^2(a,b,c)=(\frac12(b+c),b,c)$ has the fixed space $F=\{(a,b,c):2a=b+c\}$. The
element $x=(0,1,-1)$ of $F$ satisfies $Tx=-x$. Its modulus in $E$ is $(0,1,1)$, which does not
belong to $F$, and its modulus in $F$ is $(1,1,1)$. So $F$ is a Banach lattice, but not a vector
sublattice of $E$.
:::

:::{prf:lemma}
:label: lem-bounded-functions-lattice

Let $E$ be a monotonically complete Banach lattice with the Fatou property and $\Gamma$ a
non-empty set. The space $\ell^\infty(\Gamma,E)$ of the bounded functions $b\colon\Gamma\to E$,
with the pointwise order and the norm $\|b\|=\sup_{g\in\Gamma}\|b(g)\|$, is a Banach lattice. It
is monotonically complete and has the Fatou property.
:::

:::{prf:proof}
The first statement is in {prf:ref}`ex-banach-lattices`. Let $(b_i)$ be an increasing net of
positive elements with $\|b_i\|\leq M$. For every $g$ the net $(b_i(g))$ has a supremum $b(g)$
in $E$, and $\|b(g)\|=\sup_i\|b_i(g)\|\leq M$. So $b$ is the supremum of the net in
$\ell^\infty(\Gamma,E)$, and $\|b\|=\sup_g\sup_i\|b_i(g)\|=\sup_i\|b_i\|$.
:::

A positive linear map $T$ need not be a lattice homomorphism, and need not be invertible. Both
defects disappear on the space of its bounded two-sided trajectories, that is, of the bounded
sequences $(y_n)_{n\in\mathbb{Z}}$ with $y_{n+1}=Ty_n$ for all $n\in\mathbb{Z}$. We define this
space for commuting families of maps as well, so that the same argument applies to one-parameter
semigroups.

:::{prf:definition}
:label: def-character-eigenspace

Let $G$ be an abelian group, written additively, and $S$ a subset of $G$ with $S+S\subseteq S$
and $G=\{s-t:s,t\in S\}$. A *representation* of $S$ by positive contractions on a complex
Banach lattice $E$ is a family $(T_s)_{s\in S}$ of positive contractions on $E$ with
$T_{s+t}=T_sT_t$ for $s,t\in S$. For a homomorphism $\chi\colon G\to\mathbb{T}$ let

$$
 E_\chi=\{x\in E:T_sx=\chi(s)x\text{ for all }s\in S\},
$$

and for $k\in\mathbb{Z}$ let $\chi^k$ be the homomorphism $g\mapsto\chi(g)^k$. A *bounded
trajectory* of $(T_s)$ is a bounded function $y\colon G\to E$ with $y(g+s)=T_sy(g)$ for all
$g\in G$ and $s\in S$.
:::

For example, a positive contraction $T$ gives the representation $T_n=T^n$ of $S=\mathbb{N}$,
with $G=\mathbb{Z}$. If $\chi(n)=\lambda^n$ with $\lambda\in\mathbb{T}$, then
$E_\chi=\ker(\lambda-T)$.

:::{prf:proposition} The lattice of bounded trajectories
:label: prop-bounded-trajectories

Let $E$ be a monotonically complete complex Banach lattice with the Fatou property, and let
$(T_s)_{s\in S}$ be a representation as in {prf:ref}`def-character-eigenspace`. With the
pointwise order and the supremum norm, the space $F$ of the bounded trajectories of $(T_s)$ is a
monotonically complete complex Banach lattice with the Fatou property. For $s\in S$ the formula
$(V_sy)(g)=y(g+s)$ defines an isometric lattice isomorphism $V_s$ of $F$ onto $F$. If
$\chi\colon G\to\mathbb{T}$ is a homomorphism, then $y\mapsto y(0)$ is an isometric linear map
of $\{y\in F:V_sy=\chi(s)y\text{ for all }s\in S\}$ onto $E_\chi$.
:::

:::{prf:proof}
Let $E_0$ be the real part of $E$. The lattice operations of $\ell^\infty(G,E_0)$ are pointwise,
so $\ell^\infty(G,E)$ is a complex Banach lattice with the real part $\ell^\infty(G,E_0)$. For
$s\in S$ and $b\in\ell^\infty(G,E)$ let $(R_sb)(g)=T_sb(g-s)$. The maps $R_s$ are positive
contractions, they commute because $T_sT_t=T_{s+t}=T_tT_s$, and their common fixed space is $F$.
So the first statement follows from {prf:ref}`lem-bounded-functions-lattice` for $E_0$ and
{prf:ref}`thm-fixed-space-lattice`, applied to the maps $R_s$ on $\ell^\infty(G,E_0)$. If
$y\in F$ and $t\in G$, then $g\mapsto y(g+t)$ is a bounded trajectory, because $G$ is abelian.
So $V_s$ is a bijection of $F$ onto $F$. It preserves the norm, and $V_s$ and $V_s^{-1}$ are
positive, so $V_s$ is a lattice isomorphism ({prf:ref}`prop-lattice-homomorphisms`).

Let $y\in F$ with $V_sy=\chi(s)y$ for all $s\in S$. Then $y(g+s)=\chi(s)y(g)$ for $g\in G$ and
$s\in S$. Every $g\in G$ is of the form $s-t$ with $s,t\in S$, and
$\chi(t)y(g)=y(s)=\chi(s)y(0)$, so $y(g)=\chi(g)y(0)$. Hence $\|y\|=\|y(0)\|$, and
$T_sy(0)=y(s)=\chi(s)y(0)$, so $y(0)\in E_\chi$. Conversely, let $x\in E_\chi$ and
$y(g)=\chi(g)x$. Then $y(g+s)=\chi(g)\chi(s)x=T_sy(g)$ and $y(g+s)=\chi(s)y(g)$, so $y$ belongs
to $F$ and to the space in question, and $y(0)=x$.
:::

The moduli in $F$ are not the pointwise moduli in general: if $T$ and $x$ are as in
{prf:ref}`ex-fixed-space-not-sublattice`, then $((-1)^nx)_{n\in\mathbb{Z}}$ is a bounded
trajectory of $T$, and the constant sequence with the value $|x|=(0,1,1)$ is not.

In an ultrapower of $E$ one cannot speak in the same way of the elements on which the extension
of $T$ agrees with the shift of sequences, because for a free ultrafilter the shift is not well
defined on the ultrapower. The set $N$ of the even numbers or the set $N$ of the odd numbers
belongs to the ultrafilter. A sequence that is $0$ on $N$ and constant and nonzero outside $N$
represents $0$, and its shift does not.

A power bounded positive linear map on a dual Banach lattice that has a positive preadjoint acts
as a lattice isomorphism on a subspace that contains its eigenvectors for the eigenvalues in
$\mathbb{T}$ and is a Banach lattice for an equivalent norm.

:::{prf:lemma} Powers of the phase
:label: lem-phase-powers

Let $B$ be a complex Banach lattice, $(V_i)_{i\in I}$ a family of lattice homomorphisms
$B\to B$, and $\lambda_i\in\mathbb{T}$ for $i\in I$. Then

$$
 \dim\bigcap_{i\in I}\ker(\lambda_i-V_i)\leq\dim\bigcap_{i\in I}\ker(\lambda_i^k-V_i)\qquad(k\in\mathbb{Z}) .
$$
:::

:::{prf:proof}
Let $\varphi\colon\mathbb{C}\to\mathbb{C}$ be the function with $\varphi(0)=0$ and
$\varphi(\zeta)=|\zeta|(\zeta/|\zeta|)^k$ for $\zeta\neq0$. With $\mathbb{C}=\mathbb{R}^2$ its
real part $\varphi_1$ and its imaginary part $\varphi_2$ are continuous and positively
homogeneous. For $z=x+iy\in B$ with $x$ and $y$ in the real part of $B$ let
$\varphi(z)=\varphi_1(x,y)+i\varphi_2(x,y)$, in the sense of
{prf:ref}`thm-homogeneous-calculus`. By that theorem $V\varphi(z)=\varphi(Vz)$ for every
lattice homomorphism $V$, and $\varphi(\lambda z)=\lambda^k\varphi(z)$ for
$\lambda\in\mathbb{T}$, because $\varphi(\lambda\zeta)=\lambda^k\varphi(\zeta)$ for
$\zeta\in\mathbb{C}$. So if $V_iz=\lambda_iz$ for all $i$, then
$V_i\varphi(z)=\varphi(\lambda_iz)=\lambda_i^k\varphi(z)$ for all $i$.

Let $z_1,\dots,z_m$ be linearly independent elements of the first space, where $m\geq1$, and let
$Z$ be their linear span and $u=|z_1|+\dots+|z_m|$. By
{prf:ref}`prop-complex-banach-lattice`(3) the elements $z\in B$ with $|z|\leq nu$ for
some $n\in\mathbb{N}$ are the continuous complex functions on a compact space $K$, and
$\varphi(z)$ is the function $t\mapsto\varphi(z(t))$, by
{prf:ref}`thm-homogeneous-calculus`(2) for the inclusion of these elements in $B$ and for the
evaluations at the points of $K$. An element of $Z$ that vanishes at all points of $K$ is $0$,
so the evaluations at points of $K$ span the dual space of $Z$. Hence there are
$t_1,\dots,t_m\in K$ such that the evaluations at these points are a basis of the dual space of
$Z$, and there is a basis $w_1,\dots,w_m$ of $Z$ with $w_j(t_j)=1$ and $w_j(t_i)=0$ for
$i\neq j$. Since $\varphi(1)=1$ and $\varphi(0)=0$, the elements
$\varphi(w_1),\dots,\varphi(w_m)$ have the same values at these points. So they are linearly
independent, and they belong to the second space.
:::

:::{prf:theorem} Dimensions of eigenspaces of powers
:label: thm-peripheral-dimension

Let $E$ be a monotonically complete complex Banach lattice with the Fatou property, let
$(T_s)_{s\in S}$ be a representation of $S$ by positive contractions on $E$ as in
{prf:ref}`def-character-eigenspace`, and let $\chi\colon G\to\mathbb{T}$ be a
homomorphism. Then $\dim E_\chi\leq\dim E_{\chi^k}$ for every $k\in\mathbb{Z}$.
:::

:::{prf:proof}
Let $F$ and $V_s$ be as in {prf:ref}`prop-bounded-trajectories`. By this proposition the
space $E_\chi$ is isomorphic to $\bigcap_{s\in S}\ker(\chi(s)-V_s)$, and the space $E_{\chi^k}$
is isomorphic to $\bigcap_{s\in S}\ker(\chi(s)^k-V_s)$. Apply {prf:ref}`lem-phase-powers` to
the family $(V_s)_{s\in S}$ in $F$.
:::

For $k=0$ the space $E_{\chi^k}$ is the common fixed space of the maps $T_s$.
{prf:ref}`thm-peripheral-dimension` does not require that $s\mapsto T_s$ is continuous.

:::{prf:definition} One-parameter semigroups
:label: def-c0-semigroup

Let $X$ be a Banach space. A *$C_0$-semigroup* on $X$ is a strongly continuous semigroup
$(T_s)_{s\geq0}$ in the sense of {prf:ref}`def-strongly-continuous-semigroup`, that is, a
family of bounded linear maps $X\to X$ such that $T_0=\mathrm{id}$, $T_{s+t}=T_sT_t$ for
$s,t\geq0$, and $T_sx\to x$ as $s\to0$ for every $x\in X$. Then $s\mapsto T_sx$ is continuous on
$[0,\infty)$ for every $x\in X$ ({prf:ref}`prop-semigroup-orbits-continuous`). The *generator*
of the semigroup is the linear map $A\colon D(A)\to X$ of {prf:ref}`def-semigroup-generator`,
where $D(A)$ is the space of the $x\in X$ for which the limit
$Ax=\lim_{s\to0}\frac1s(T_sx-x)$ exists.
:::

:::{prf:corollary} Peripheral eigenvalues of positive contractions
:label: cor-peripheral-eigenvalues

Let $E$ be a monotonically complete complex Banach lattice with the Fatou property, and
$k\in\mathbb{Z}$.

1. Let $T$ be a positive contraction on $E$. If $\lambda\in\mathbb{T}$, then $\dim\ker(\lambda-T)\leq\dim\ker(\lambda^k-T)$. In particular,
   if $T$ has an eigenvalue in $\mathbb{T}$, then $1$ is an eigenvalue of $T$.
1. Let $A$ be the generator of a $C_0$-semigroup of positive contractions on $E$. If $\beta\in\mathbb{R}$, then
   $\dim\ker(i\beta-A)\leq\dim\ker(ik\beta-A)$.
:::

:::{prf:proof}
(1) Apply {prf:ref}`thm-peripheral-dimension` to $S=\mathbb{N}$, $G=\mathbb{Z}$, $T_n=T^n$,
and $\chi(n)=\lambda^n$. The second statement is the case $k=0$.

(2) Let $(T_s)_{s\geq0}$ be the semigroup. Apply {prf:ref}`thm-peripheral-dimension` to
$S=[0,\infty)$, $G=\mathbb{R}$, and $\chi(s)=e^{i\beta s}$. We have to show that
$E_\chi=\ker(i\beta-A)$; the same is then true for $k\beta$ in place of $\beta$. If
$T_sx=e^{i\beta s}x$ for all $s\geq0$, then $x\in D(A)$ and $Ax=i\beta x$. Conversely, let
$Ax=i\beta x$. The contractions $U_s=e^{-i\beta s}T_s$ satisfy $U_{s+t}=U_sU_t$ and

$$
 \lim_{s\to0}\frac1s(U_sx-x)=Ax-i\beta x=0 .
$$

For $s>0$ and $n\in\mathbb{N}$ we have $U_sx-x=\sum_{j=0}^{n-1}U_{js/n}(U_{s/n}x-x)$, so
$\|U_sx-x\|\leq n\|U_{s/n}x-x\|$. For $n\to\infty$ this tends to $0$, so $U_sx=x$, that is,
$T_sx=e^{i\beta s}x$.
:::

The second statement in (1) can be made more precise: if
$Tx=\lambda x$, then $|x|\leq T|x|$, and $T$ has a fixed vector $f\geq|x|$ with $\|f\|=\|x\|$.

:::{prf:corollary} Order continuous power bounded maps
:label: cor-order-continuous-power-bounded

Let $E$ be a monotonically complete complex Banach lattice with the Fatou property, and let $T$
be a positive linear map on $E$ such that $\sup_n\|T^n\|<\infty$ and the restriction of $T$ to
the real part of $E$ is order continuous. Then $\dim\ker(\lambda-T)\leq\dim\ker(\lambda^k-T)$
for $\lambda\in\mathbb{T}$ and $k\in\mathbb{Z}$.
:::

:::{prf:proof}
For $x$ in the real part of $E$ let $\|x\|'=\sup_{n\geq0}\|T^n|x|\,\|$. This is a lattice norm,
and it is equivalent to the norm of $E$, since $\|x\|\leq\|x\|'\leq\sup_{n\geq0}\|T^n\|\,\|x\|$.
Since $T^n|Tx|\leq T^{n+1}|x|$, we have $\|Tx\|'\leq\|x\|'$. So $T$ is a contraction for the new
norm, also on $E$ with the norm $\|\,|z|\,\|'$
({prf:ref}`prop-complex-banach-lattice`(2)). The same nets are bounded for both norms, so
$E$ is monotonically complete for the new norm. If $0\leq x_i\uparrow x$, then
$T^nx_i\uparrow T^nx$ for every $n$, because $T$ is order continuous, so

$$
 \|x\|'=\sup_n\sup_i\|T^nx_i\|=\sup_i\sup_n\|T^nx_i\|=\sup_i\|x_i\|'
$$

by the Fatou property of $E$. Apply {prf:ref}`cor-peripheral-eigenvalues`(1) to the new
norm.
:::

On a KB-space every positive linear map $T$ is order continuous: if $x_i\downarrow0$, then
$\|x_i\|\to0$ by {prf:ref}`prop-monotonically-complete`(3), so $\|Tx_i\|\to0$ and
$Tx_i\downarrow0$. Let $R$ be a bounded linear map on a Banach lattice $L$ whose adjoint $T$ is
positive. Then $R$ is positive ({prf:ref}`thm-dual-banach-lattice`(4)), and $T$ is order
continuous: if $f_i\downarrow0$ in $L^*$, then $f_i(y)\to0$ for all $y\in L_+$
({prf:ref}`thm-riesz-kantorovich`), so $(Tf_i)(x)=f_i(Rx)\to0$ for $x\in L_+$. So
{prf:ref}`cor-order-continuous-power-bounded` applies to every power bounded positive linear
map on a KB-space, and to every power bounded positive linear map on a dual Banach lattice that is
an adjoint.

:::{prf:example}
:label: ex-peripheral-eigenvalues-fail

In both examples $-1$ is an eigenvalue of $T$ and $1=(-1)^2$ is not. All functions are
complex-valued.

(1) *In {prf:ref}`cor-peripheral-eigenvalues`(1) monotone completeness cannot be
omitted.* Let $E$ be the space $c_0$ on the index set $\{-2,-1,0,1,2,\dots\}$, which has an
order continuous norm, hence the Fatou property. The positive contraction $T$ with

$$
\begin{aligned}
 (Tf)(-2)&=f(-1), & (Tf)(-1)&=f(-2),\\
 (Tf)(0)&=\tfrac12(f(-2)+f(-1)), & (Tf)(n)&=f(n-1)\quad(n\geq1)
\end{aligned}
$$

maps $E$ into $E$. If $f(-2)=1$, $f(-1)=-1$, and $f(n)=0$ for $n\geq0$, then $Tf=-f$. If $Tf=f$,
then all values of $f$ are equal, so $f=0$. There is also
an example of a positive contraction on a space $C(K)$ that has the eigenvalue $i$ and not the
eigenvalue $-1$.

(2) *Contractions cannot be replaced by power bounded maps*.
Let $\mathbb{N}_0=\{0,1,2,\dots\}$, and let $E$ be the space of the bounded functions on the
disjoint union of $\{-2,-1\}$ and $\mathbb{N}_0\times\mathbb{N}_0$, which is monotonically
complete and has the Fatou property ({prf:ref}`lem-bounded-functions-lattice`). Let
$\mathcal{U}$ be a free ultrafilter on $\mathbb{N}_0$, and

$$
\begin{aligned}
 (Tf)(-2)&=f(-1), & (Tf)(k,0)&=2\lim_{m\to\mathcal{U}}f(k-1,m)\quad(k\geq1),\\
 (Tf)(-1)&=f(-2), & (Tf)(k,j)&=f(k,j-1)\quad(j\geq1),\\
 (Tf)(0,0)&=\tfrac12(f(-2)+f(-1)).
\end{aligned}
$$

Let $n\geq1$. If $m\geq n$, then $(T^nf)(k,m)=f(k,m-n)$. If $j<n$ and $k\geq1$, then

$$
\begin{aligned}
 (T^nf)(k,j)&=(T^{n-j}f)(k,0)=2\lim_{m\to\mathcal{U}}(T^{n-j-1}f)(k-1,m)\\
 &=2\lim_{m\to\mathcal{U}}f(k-1,m-n+j+1) .
\end{aligned}
$$

The values of $T^nf$ at the remaining points are at most $\|f\|$ in modulus. So $\|T^n\|\leq2$
for all $n$. As in (1), $-1$ is an eigenvalue of $T$. If $Tf=f$ and $a=f(-2)$, then $f(-1)=a$,
and $f(k,j)=2^ka$ for all $k$ and $j$ by induction on $k$. Since $f$ is bounded, $a=0$ and
$f=0$. By {prf:ref}`cor-order-continuous-power-bounded` the map $T$ is not order
continuous.
:::

% history

The order structure of a dual space was studied before the notion of a vector lattice was fixed.
At the congress in Bologna in 1928 F. Riesz decomposed the bounded linear functionals on the
continuous functions of an interval without representing them by integrals: a set of functionals
with a common majorant has a least one {cite:p}`Riesz1930`. A paper of 1940 treats positive
additive maps on a domain in which $f_1+f_2=g_1+g_2$ implies a common refinement, and shows that
sets of such maps have greatest minorants and, if they are majorised, least majorants
{cite:p}`Riesz1940`. Kantorovich had meanwhile, in notes of 1935 and 1936 that are collected in
a paper of 1937, defined the vector spaces with an order in which every bounded set has a
supremum, and also those that carry a norm {cite:p}`Kantorovich1937`.
{prf:ref}`thm-riesz-kantorovich` is named after both.

The representation theorems date from 1940 and 1941. M. Krein and S. Krein characterised the
space of the continuous functions on a compact Hausdorff space by its order and unit
{cite:p}`KreinKrein1940`, and Kakutani obtained {prf:ref}`thm-kakutani-am` in a paper on
abstract $(M)$-spaces {cite:p}`Kakutani1941M`. Kakutani also represented the abstract
$(L)$-spaces, which are the AL-spaces, as spaces $L^1(\mu)$ and deduced an ergodic theorem
{cite:p}`Kakutani1941`. Bohnenblust had in 1940 characterised, among the separable spaces, the
$L^p$-spaces with $p<\infty$, the space $c_0$, and the finite-dimensional AM-spaces
$\mathbb{R}^n$ by the condition that the norm of a sum of two disjoint elements depends only on
their norms {cite:p}`Bohnenblust1940`. {prf:ref}`thm-abstract-lp` is attributed to Kakutani,
Bohnenblust, and Nakano, whose paper on normed partially ordered modules is of 1941
{cite:p}`Nakano1941`. The definitions of AM- and AL-spaces that are used here are those of
Schaefer {cite:p}`Schaefer1974`; Aliprantis and Burkinshaw (Definition 4.20, Theorems 4.27 and
4.29 of {cite}`AliprantisBurkinshaw2006`) and Lindenstrauss and Tzafriri (Definition 1.b.1 and
Remark 1 after Theorem 1.b.6 of {cite}`LindenstraussTzafriri1979`) require the identities for
disjoint elements only.

Youdine showed in 1939 that an identity in the lattice and vector operations that holds for real numbers holds in every vector lattice in
which no sequence of positive elements converges to a negative one {cite:p}`Youdine1939`. The calculus of
{prf:ref}`thm-homogeneous-calculus`, which contains all continuous homogeneous functions, is attributed to Youdine and Krivine (Section 1 of
{cite}`LaustsenTroitsky2020`); Krivine's paper is of 1974 and concerns factorisation theorems {cite:p}`Krivine1974`. It introduced
$p$-convexity and $p$-concavity, for operators and under other names, and Maurey extended the definition in the same seminar
{cite:p}`Maurey1974`; see (Remark 3.3 of {cite}`GarciaSanchez2026`) for the changes of terminology. The passage from one exponent to another
in [](#sec-p-convex-lattices) is (Proposition 1.d.5 of {cite}`LindenstraussTzafriri1979`). For parts (2) and (4) of
{prf:ref}`thm-homogeneous-calculus` see also Jardón-Sánchez, Laustsen, Taylor, Tradacete, and Troitsky (Corollaries 2.3 and 2.5 of
{cite}`JardonSanchezEtAl2022`). Meyer-Nieberg characterised topological and order properties of Banach lattices by disjoint sequences in
1973 {cite:p}`MeyerNieberg1973`. The $k$-disjoint sequences in the proof of {prf:ref}`lem-disjoint-sequences` are due to Fremlin; the proof
is that of Aliprantis and Burkinshaw (Theorem 4.12 of {cite}`AliprantisBurkinshaw2006`). The basic theory follows the books of Meyer-Nieberg
{cite:p}`MeyerNieberg1991`, Aliprantis and Burkinshaw {cite:p}`AliprantisBurkinshaw2006`, Lindenstrauss and Tzafriri
{cite:p}`LindenstraussTzafriri1979`, and Schaefer. The two characterisations of KB-spaces after {prf:ref}`thm-kb-space` are in (Theorem 4.60
of {cite}`AliprantisBurkinshaw2006`).

Aliprantis and Burkinshaw attribute {prf:ref}`thm-order-continuity-ell-infinity` to a paper of Lozanovskii and Mekler of 1967
{cite:p}`LozanovskiiMekler1967` and to the paper of Meyer-Nieberg of 1973 {cite:p}`MeyerNieberg1973`; the proof here is the one in their
book (Theorem 4.51, pp. 227–228 of {cite}`AliprantisBurkinshaw2006`), which also contains {prf:ref}`cor-separable-order-continuous-norm`
(Corollary 4.52, p. 228 of {cite}`AliprantisBurkinshaw2006`). If a Banach lattice has a closed vector sublattice that is lattice isomorphic
to $\ell^\infty$, then for every $\varepsilon>0$ there are such a sublattice $F$ and a lattice isomorphism $T\colon\ell^\infty\to F$ with
$\|T\|\,\|T^{-1}\|\leq1+\varepsilon$. This was shown by Chen in 2006 (Theorem 3 of {cite}`Chen2006`).

In Schaefer's book of 1974 the atoms of an Archimedean vector lattice are the positive elements whose principal ideal has dimension one
(Exercise II.7, p. 143 of {cite}`Schaefer1974`), and the minimal ideals of $C(K)$ are described by the isolated points of $K$ (Section II.3,
Example 2, p. 67 of {cite}`Schaefer1974`). Aliprantis and Burkinshaw call such elements discrete vectors, and they use the word atom for the
condition of {prf:ref}`prop-atoms-disjoint-elements` (Section 2.2, Exercise 5, p. 111 of {cite}`AliprantisBurkinshaw2006`). Their book also
contains {prf:ref}`cor-real-homomorphisms-continuous-functions` (Theorem 2.33 of {cite}`AliprantisBurkinshaw2006`), and it shows that the
formula of {prf:ref}`lem-character-ideal-extension` gives the smallest positive extension of a positive operator on an ideal, if there is a
positive extension (Theorem 1.30 of {cite}`AliprantisBurkinshaw2006`). For closed ideals of Banach lattices,
{prf:ref}`lem-character-ideal-extension`(1) is in a preprint of Lupini of 2026 on projective Banach lattices (Lemma 2.2 of
{cite}`LupiniRenormings2026`), which has not been refereed. The uniqueness in part (2) is not stated there.

On eigenvectors of positive maps, the book of Arendt and others of 1986 has a statement similar to {prf:ref}`lem-phase-powers`, with the
moduli in place of the elements $\varphi(z)$ (Lemma C-III.3.11 of {cite}`ArendtEtAl1986`), and it shows for bounded semigroups of positive
maps on KB-spaces that with $i\beta$ all numbers $ik\beta$ are eigenvalues of the generator (Corollary C-III.4.3 of {cite}`ArendtEtAl1986`).
A paper of Glück of 2016 compares the dimensions for powers of $\lambda$. {prf:ref}`lem-phase-powers` for one lattice homomorphism of a
Dedekind complete space is from this paper (Proposition 3.1 and Lemma A.4 of {cite}`Gluck2016`), as are the cases listed at the beginning of
[](#sec-positive-contractions) (Theorems 5.1, 5.2, 5.3, and 5.5 of {cite}`Gluck2016`), where for KB-spaces and for adjoints a condition
weaker than power boundedness suffices. A preprint of Glück of 2021 contains {prf:ref}`thm-fixed-space-lattice`, the fixed vector $f\geq|x|$
(Theorem 3.1 and Remark 3.2(e) of {cite}`Gluck2021`), the inequality for positive contractions and roots of unity $\lambda$ (Corollary 3.3
of {cite}`Gluck2021`), and, for semigroups of positive contractions, the statement that all $ik\beta$ are eigenvalues with $i\beta$, with
the suggestion that the dimensions can be compared as well (Corollary 3.5 of {cite}`Gluck2021`). It asks whether the inequality holds for
all $\lambda\in\mathbb{T}$ (Open Problem 3.4 of {cite}`Gluck2021`). A preprint of Lupini of 2026, posted on Zenodo, answers this question
{cite:p}`LupiniPeripheral2026`. It states {prf:ref}`prop-bounded-trajectories` for $S=\mathbb{N}$ and $G=\mathbb{Z}$,
{prf:ref}`lem-phase-powers` for families of lattice isomorphisms, and {prf:ref}`thm-peripheral-dimension` for a single contraction and for
strongly continuous representations of $[0,\infty)$, where it argues with the fixed space of a single map $T_s$; the argument for other $S$
and $G$ is the same as for $S=\mathbb{N}$. Neither preprint has been refereed. The examples at the end of the section are related to
examples in both papers of Glück (Example 6.2 of {cite}`Gluck2016`), (Examples 4.1 and 4.3 of {cite}`Gluck2021`).

Bounded trajectories were used before by Arveson for completely positive maps (Definition 3.3
and the proof of Theorem 3.2 of {cite}`Arveson2007`) and by Arveson and Størmer for positive
unital maps (Theorem 2.5 and the construction after it of {cite}`ArvesonStormer2007`). In 1993
Martínez had treated positive contractions on abstract $L^p$-spaces with $p<\infty$ through the
elements of an ultrapower on which the extension of $T$ agrees with the shift (Definition 1.2
and Theorem 1.3 of {cite}`Martinez1993`); the remark after {prf:ref}`prop-bounded-trajectories`
concerns this construction. The statement given there on power bounded maps with a positive
preadjoint is from a preprint of Bihlmaier of 2023 (Theorems 2.2 and 3.1 of
{cite}`Bihlmaier2023`). For the spectrum in place of the eigenvalues, Dobrick states in a
preprint of 2026 that a positive operator with spectral radius $1$ whose spectrum contains
$\lambda\in\mathbb{T}$ has all powers of $\lambda$ in its spectrum (Theorem 1.2 of
{cite}`Dobrick2026`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the files `Mathlib/Order/Defs/Lattice.lean` (by Johannes Hölzl);
`Mathlib/Algebra/Order/Monoid/Defs.lean` (by Jeremy Avigad, Leonardo de Moura, Mario Carneiro, Johannes Hölzl, and Yuyang Zhao); `Defs.lean`
(by Yaël Dillies) and `PositiveLinearMap.lean` (by Frédéric Dupuis) of the directory `Mathlib/Algebra/Order/Module`; `Lattice.lean` and
`PosPart.lean` (by Christopher Hoskin and Yaël Dillies) of the directory `Mathlib/Algebra/Order/Group`;
`Mathlib/Algebra/Order/Group/Unbundled/Abs.lean` (by Jeremy Avigad, Leonardo de Moura, Mario Carneiro, and Johannes Hölzl);
`Mathlib/Analysis/Normed/Order/Lattice.lean` (by Christopher Hoskin); `Mathlib/Topology/Order/MonotoneConvergence.lean` (by Heather Macbeth
and Yury Kudryashov); `Mathlib/MeasureTheory/Function/LpOrder.lean` (by Rémy Degenne); `Mathlib/Topology/ContinuousMap/Bounded/Normed.lean`
(by Sébastien Gouëzel, Mario Carneiro, Yury Kudryashov, and Heather Macbeth); and `Mathlib/Topology/ContinuousMap/StoneWeierstrass.lean` (by
Kim Morrison and Heather Macbeth). Mathlib treats lattice ordered groups, in multiplicative and in additive notation, and has no name for
vector lattices or Banach lattices. The extension of a positive functional from the nonnegative functions to all functions, on the space of
the continuous functions with compact support, is in `Mathlib/Topology/ContinuousMap/CompactlySupported.lean` (by Yoh Tanimoto), and the
points of a compact Hausdorff space as the characters of its algebra of continuous functions are in
`Mathlib/Topology/ContinuousMap/Ideals.lean` (by Jireh Loreaux). Spaces without isolated points are the perfect spaces of
`Mathlib/Topology/Perfect.lean` (by Felix Weilacher). The other links point to Tau Ceti: to `TauCeti/Analysis/Normed/Order/OrderUnit.lean`
for order units, the norm of an order unit, and positive linear maps between spaces with such norms; to
`TauCeti/MeasureTheory/Integral/RieszMarkovKakutani/Signed.lean` for the positive part of an order bounded functional on the continuous
functions with compact support; to `TauCeti/Analysis/Convex/Cone/PositiveDual.lean` for the statement that the positive continuous
functionals determine the order; and to `TauCeti/Analysis/Semigroups/Basic.lean` and `TauCeti/Analysis/Semigroups/Generator/Basic.lean` for
the $C_0$-semigroups. Lattice homomorphisms between vector lattices, atoms of vector lattices, the representation theorems, and order
continuous norms were not found in either library.
