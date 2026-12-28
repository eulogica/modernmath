(sec-projective-spaces)=
# Projective spaces and their subspaces

A projective space consists of the one-dimensional subspaces of a vector space, which are called its points, and the linear subspaces of
higher dimension give its lines, planes, and other subspaces.

For example, the points of the real projective plane are the lines through the origin of $\mathbb{R}^3$. The plane $x_3=1$ meets all of them
except those in the plane $x_3=0$. So the projective plane consists of the points $(x_1,x_2,1)$ of an ordinary plane and of one further
point for each direction in this plane. Two parallel lines of the ordinary plane have the same direction, and in the projective plane they
meet in the point that belongs to it. So any two lines of the projective plane meet, without an exception for parallel lines.
[](#sec-homogenisation-of-affine-spaces) completes every affine space over a field to a projective space in this way. In general the
dimension formula for linear subspaces decides when two subspaces of a projective space must have a common point.

This page contains:

* {prf:ref}`def-projective-space`: projective spaces, their dimension, and homogeneous coordinates;
* {prf:ref}`prop-projective-maps`: the maps that are given by injective linear maps;
* {prf:ref}`def-projective-subspace`: subspaces of projective spaces, in particular lines, planes, and hyperplanes;
* {prf:ref}`thm-projective-subspaces-and-linear-subspaces`: their correspondence with the linear subspaces, and spans;
* {prf:ref}`def-independent-points-and-frames`: independent points and frames;
* {prf:ref}`prop-independent-points`: characterisations of independence;
* {prf:ref}`thm-projective-dimension-formula`: the dimension formula, and intersections with hyperplanes;
* {prf:ref}`thm-veblen-young-axiom`: lines, their points, and the Veblen–Young axiom;
* {prf:ref}`prop-orthogonality-and-vector-product`: orthogonality, duality, and the vector product in the plane;
* {prf:ref}`thm-number-of-projective-subspaces`: the numbers of points and of subspaces over a finite field;
* {prf:ref}`thm-projective-linear-group-on-frames`: the action of the projective linear group on the frames;
* {prf:ref}`ex-small-projective-spaces`: small projective spaces, projective lines, and a space over the quaternions.

**Conventions.** The letter $K$ denotes a field, and $V$ and $W$ denote vector spaces over $K$, whose dimension can be infinite
unless the contrary is stated. We write $K^\times=K\setminus\{0\}$, and $Kv=\{cv:c\in K\}$ for $v\in V$. The subspaces of a vector space are
called *linear subspaces*, to distinguish them from the subspaces of a projective space. A family $(v_i)_{i\in I}$ in $V$ is
*linearly independent* if $\sum_{i\in F}c_iv_i=0$, with a finite set $F\subseteq I$ and $c_i\in K$, implies $c_i=0$ for every $i\in F$.
This means that the vectors $v_i$ are different from each other and form a linearly independent set
({prf:ref}`def-vector-space-basis`). A basis is also written as a family. Sums of the form $|K|+1$ are sums of cardinal numbers
({prf:ref}`def-cardinal-operations`). A field with $q$ elements is denoted by $\mathbb{F}_q$.

The dimension in {prf:ref}`def-dimension` is defined over fields, and the groups in {prf:ref}`def-projective-linear-groups`
are defined over commutative rings. So this page is about fields. If the same definitions are used for left vector spaces over a skew
field, then the following statements
are also true, with the same proofs: items (1) and (2) of {prf:ref}`prop-projective-maps`,
{prf:ref}`thm-projective-subspaces-and-linear-subspaces`, {prf:ref}`prop-independent-points`,
{prf:ref}`thm-projective-dimension-formula`, where the dual space in the proof of item (4) is a right vector space, and
{prf:ref}`thm-veblen-young-axiom`. But item (3) of {prf:ref}`prop-projective-maps` can fail if $V$ has dimension $1$, and the
uniqueness in {prf:ref}`thm-projective-linear-group-on-frames`(3) can fail, as {prf:ref}`ex-small-projective-spaces`(4) shows. By
{prf:ref}`thm-wedderburn-little` every finite skew field is a field.

(sec-projective-points-and-maps)=
## Points and maps

:::{prf:definition} Projective space
:label: def-projective-space

Let $V$ be a vector space over $K$. The *projective space* $\mathbb{P}(V)$ is the set of the one-dimensional linear subspaces of $V$,
which are called its *points*. For $v\in V$ with $v\neq0$ let $[v]=Kv\in\mathbb{P}(V)$ be the point that contains $v$.

If $V$ has finite dimension, then the *dimension* of $\mathbb{P}(V)$ is the integer $\dim\mathbb{P}(V)=\dim V-1$. Otherwise
$\mathbb{P}(V)$ has infinite dimension. A *projective line* is a projective space of dimension $1$, and a *projective plane over
$K$* is one of dimension $2$.

Let $V$ have finite dimension $n+1$ with $n\geq0$, and let $(b_0,\dots,b_n)$ be a basis of $V$. If $x_0,\dots,x_n\in K$ are not all $0$,
they are called *homogeneous coordinates* of the point $[x_0b_0+\dots+x_nb_n]$ with respect to this basis. We write
$\mathbb{P}^n(K)=\mathbb{P}(K^{n+1})$, and $[x_0,\dots,x_n]$ is the point of $\mathbb{P}^n(K)$ with the homogeneous coordinates
$x_0,\dots,x_n$ with respect to the standard basis.
:::

Every point $p$ is equal to $[v]$ for every vector $v\neq0$ in $p$, and $[v]=[w]$ if and only if $w=cv$ for some $c\in K^\times$. So
$\mathbb{P}(V)$ can also be regarded as the set of the orbits of the group $K^\times$ in $V\setminus\{0\}$. Homogeneous coordinates of a
point are determined up to a common factor in $K^\times$. The projective space of the zero space is empty and has the dimension $-1$. The
projective space of a one-dimensional space has one point.

The points of the plane over $K$ in {prf:ref}`thm-projective-plane-field` are the elements of $\mathbb{P}^2(K)$, and
{prf:ref}`prop-orthogonality-and-vector-product`(3) compares the lines. The page on Weierstrass equations
([](#sec-weierstrass-equations)) writes $(X:Y:Z)$ for the point $[X,Y,Z]$. If $E$ is a real vector space of finite dimension
$n+1\geq2$, then $\mathbb{P}(E)$ is the smooth manifold of {prf:ref}`prop-projective-space-smooth-structure`, and
$\mathbb{P}^n(\mathbb{R})$ is the space $\mathbb{RP}^n$ of {prf:ref}`ex-quotient-covering-maps`(4), because every line through the origin
of $\mathbb{R}^{n+1}$ meets the unit sphere in two opposite points. There is also the convention that $\mathbb{P}(V)$ is the set of the
linear subspaces $H$ of $V$ for which $V/H$ has dimension $1$. In the notation of this page that set corresponds to $\mathbb{P}(V^*)$, where
$V^*$ is the dual space.

:::{prf:proposition} Maps of projective spaces
:label: prop-projective-maps

Let $V$, $W$, and $X$ be vector spaces over $K$, and let $f\colon V\to W$, $g\colon V\to W$, and $h\colon W\to X$ be injective linear maps.

1. There is exactly one map $\mathbb{P}(f)\colon\mathbb{P}(V)\to\mathbb{P}(W)$ with $\mathbb{P}(f)([v])=[f(v)]$ for every $v\neq0$ in
   $V$. It takes a point $p$ to the image $f(p)$. It is injective, and it is bijective if and only if $f$ is bijective.
1. We have $\mathbb{P}(\mathrm{id}_V)=\mathrm{id}_{\mathbb{P}(V)}$ and $\mathbb{P}(hf)=\mathbb{P}(h)\,\mathbb{P}(f)$.
1. We have $\mathbb{P}(f)=\mathbb{P}(g)$ if and only if $g=cf$ for some $c\in K^\times$.
:::

:::{prf:proof}
(1) If $v\neq0$, then $f(v)\neq0$ and $f(Kv)=Kf(v)=[f(v)]$. So $p\mapsto f(p)$ is the only map with the required property. If $f(p)=f(p')$,
then $p=p'$, because $f$ is injective. If $f$ is surjective and $w\neq0$ is in $W$, then $w=f(v)$ with $v\neq0$ and
$[w]=\mathbb{P}(f)([v])$. Conversely let $\mathbb{P}(f)$ be surjective. For $w\neq0$ in $W$ there is a vector $v\neq0$ with $[w]=[f(v)]$, so
$w=cf(v)=f(cv)$ for some $c\in K$, and $f$ is surjective.

(2) This follows from (1), since $(hf)(p)=h(f(p))$ for every point $p$.

(3) If $g=cf$ with $c\in K^\times$, then $g(p)=cf(p)=f(p)$ for every point $p$. Conversely let $\mathbb{P}(f)=\mathbb{P}(g)$. If $v\neq0$,
then $f(v)\in f(Kv)=g(Kv)\subseteq g(V)$. So $f(V)\subseteq g(V)$, and there is exactly one map $t\colon V\to V$ with $f=gt$. It is linear
and injective, because $g$ and $f$ are. For every point $p$ we have $g(t(p))=f(p)=g(p)$, and so $t(p)=p$. By
{prf:ref}`prop-projective-action-on-lines`(1) there is $a\in K$ with $t=a\,\mathrm{id}_V$, that is, $f=ag$. If $V\neq0$, then
$a\neq0$ because $f$ is injective, and $g=a^{-1}f$. If $V=0$, then $f=g$.
:::

If $f$ is linear and not injective, the formula $[v]\mapsto[f(v)]$ defines a map only on the set of the points that are not contained in
the kernel of $f$. By (2) and (3) the maps $\mathbb{P}(f)$ with $f\in\operatorname{GL}(V)$ form a group of permutations of
$\mathbb{P}(V)$, which is isomorphic to the group $\operatorname{PGL}(V)$ of {prf:ref}`def-projective-linear-groups`.

(sec-subspaces-of-projective-spaces)=
## Subspaces

:::{prf:definition} Projective subspaces, lines, and hyperplanes
:label: def-projective-subspace

Let $V$ be a vector space over $K$. For a linear subspace $U$ of $V$ let

$$
\mathbb{P}(U)=\{[v]:v\in U,\ v\neq0\}\subseteq\mathbb{P}(V)
$$

be the set of the points that are contained in $U$. A *projective subspace* of $\mathbb{P}(V)$ is a set of the form $\mathbb{P}(U)$
with a linear subspace $U$ of $V$. As $U$ is the union of $\{0\}$ and of the points in $\mathbb{P}(U)$, it is determined by this set, and
the *dimension* of the projective subspace is the dimension of the projective space $\mathbb{P}(U)$.

The projective subspace of dimension $-1$ is the empty set, and those of dimension $0$ are the sets with one point. The *lines* and
the *planes* of $\mathbb{P}(V)$ are its projective subspaces of dimension $1$ and $2$. A *hyperplane* of $\mathbb{P}(V)$ is a
set $\mathbb{P}(H)$ with a linear subspace $H$ of $V$ for which $\dim(V/H)=1$. A line *passes through* the points that it contains. A
set of points is *collinear* if it is contained in a projective subspace of dimension at most $1$, and *coplanar* if it is
contained in one of dimension at most $2$.
:::

If $\mathbb{P}(V)$ has finite dimension $n$, then its hyperplanes are the projective subspaces of dimension $n-1$, by
{prf:ref}`cor-dimension-formulas`. The hyperplanes of a line are its points, and the hyperplanes of a plane are its lines.

:::{prf:theorem} Projective subspaces and linear subspaces
:label: thm-projective-subspaces-and-linear-subspaces

Let $V$ be a vector space over $K$.

1. The map $U\mapsto\mathbb{P}(U)$ is a bijection from the set of the linear subspaces of $V$ to the set of the projective subspaces of
   $\mathbb{P}(V)$. We have $U\subseteq U'$ if and only if $\mathbb{P}(U)\subseteq\mathbb{P}(U')$.
1. For a set $S\subseteq\mathbb{P}(V)$ the following are equivalent: $S$ is a projective subspace; for all $v,w\in V$ with $v\neq0$,
   $w\neq0$, $v+w\neq0$, and $[v],[w]\in S$ we have $[v+w]\in S$; for any two different points $p,q\in S$ the set $S$ contains all points
   that are contained in the linear subspace $p+q$.
1. If $(U_i)_{i\in I}$ is a family of linear subspaces of $V$, then $\bigcap_{i\in I}\mathbb{P}(U_i)=\mathbb{P}\bigl(\bigcap_{i\in
   I}U_i\bigr)$, where the empty intersections are $\mathbb{P}(V)$ and $V$. So for every set $S\subseteq\mathbb{P}(V)$ there is a smallest
   projective subspace $\langle S\rangle$ that contains $S$. It is called the *span* of $S$, and it is equal to
   $\mathbb{P}\bigl(\sum_{p\in S}p\bigr)$. In particular $\langle\mathbb{P}(U)\cup\mathbb{P}(U')\rangle=\mathbb{P}(U+U')$ for linear
   subspaces $U$ and $U'$. The map $S\mapsto\langle S\rangle$ is a closure operator on the set of the subsets of $\mathbb{P}(V)$.
1. Let $f\colon V\to W$ be an injective linear map to a vector space $W$. For linear subspaces $U$ of $V$ and $T$ of $W$ the
   image of $\mathbb{P}(U)$ under $\mathbb{P}(f)$ is $\mathbb{P}(f(U))$, and the preimage of $\mathbb{P}(T)$ is $\mathbb{P}(f^{-1}(T))$.
   For every set $S\subseteq\mathbb{P}(V)$ the image of $\langle S\rangle$ is the span of the image of $S$.
:::

:::{prf:proof}
(1) The map is surjective by definition. If $\mathbb{P}(U)\subseteq\mathbb{P}(U')$ and $v\neq0$ is in $U$, then $[v]\in\mathbb{P}(U')$, so
$v\in U'$. This gives $U\subseteq U'$, and the converse implication is clear. In particular the map is injective.

(2) If $S=\mathbb{P}(U)$ and $p,q\in S$, then $p+q\subseteq U$, so $S$ contains all points in $p+q$. If $S$ has the third property and $v$
and $w$ are as in the second one, then $[v+w]$ is contained in $[v]+[w]$. So $[v+w]\in S$ if $[v]\neq[w]$. If $[v]=[w]$, then
$[v+w]=[v]\in S$. Finally let $S$ have the second property, and let $U$ be the union of $\{0\}$ and of all points in $S$. Then $U$
contains the multiples of its elements. Let $v,w\in U$. If $v=0$, $w=0$, or $v+w=0$, then $v+w\in U$. Otherwise $[v],[w]\in S$, so
$[v+w]\in S$ and $v+w\in U$. So $U$ is a linear subspace. If $v\neq0$ is in $U$, then $v$ is in some $p\in S$, and $[v]=p$. So
$S=\mathbb{P}(U)$.

(3) For $v\neq0$ we have $[v]\in\mathbb{P}(U_i)$ for all $i$ if and only if $v\in U_i$ for all $i$. This is the first equation. If $T$ is
a linear subspace of $V$, then $S\subseteq\mathbb{P}(T)$ if and only if $p\subseteq T$ for every $p\in S$, that is, $\sum_{p\in
S}p\subseteq T$. By (1) the smallest projective subspace that contains $S$ is $\mathbb{P}\bigl(\sum_{p\in S}p\bigr)$. For
$S=\mathbb{P}(U)\cup\mathbb{P}(U')$ this sum is $U+U'$. If $S\subseteq S'$, then $\langle S'\rangle$ is a projective subspace that
contains $S$, so $\langle S\rangle\subseteq\langle S'\rangle$. Moreover $S\subseteq\langle S\rangle$, and the span of the projective
subspace $\langle S\rangle$ is $\langle S\rangle$.

(4) For $v\neq0$ in $V$ we have $[f(v)]\in\mathbb{P}(T)$ if and only if $f(v)\in T$, which gives the statement on preimages. The nonzero
vectors of $f(U)$ are the vectors $f(v)$ with $v\neq0$ in $U$, which gives the one on images. The last statement follows with (3), because
$f\bigl(\sum_{p\in S}p\bigr)=\sum_{p\in S}f(p)$.
:::

By (1) and (3) the projective subspaces of $\mathbb{P}(V)$, ordered by inclusion, form a complete lattice that is isomorphic to the
lattice of the linear subspaces of $V$. The third property in (2) says that $S$ contains every line that passes through two different
points of $S$.

(sec-independent-points)=
## Independent points

:::{prf:definition} Independent points and frames
:label: def-independent-points-and-frames

Let $V$ be a vector space over $K$.

1. A family $(p_i)_{i\in I}$ of points of $\mathbb{P}(V)$ is *independent* if for all vectors $v_i$ with $p_i=[v_i]$ for $i\in I$
   the family $(v_i)_{i\in I}$ is linearly independent.
1. Let $V$ have finite dimension $n+1$ with $n\geq0$. A *frame* of $\mathbb{P}(V)$ is a family $(p_0,\dots,p_{n+1})$ of $n+2$
   points such that each of the $n+2$ families that remain when one member is left out is independent.
:::

The empty family is independent, and so is every family with one member. By {prf:ref}`prop-independent-points`(4) a frame of a
projective line consists of three different points, and a frame of a projective plane consists of four points no three of which are
collinear. A space of dimension $0$ has only one point $a$, and its only frame is $(a,a)$.

:::{prf:proposition} Characterisations of independence
:label: prop-independent-points

Let $V$ and $W$ be vector spaces over $K$, and let $(p_i)_{i\in I}$ be a family of points of $\mathbb{P}(V)$.

1. The family is independent if $(v_i)_{i\in I}$ is linearly independent for one choice of vectors $v_i$ with $p_i=[v_i]$. If
   $f\colon V\to W$ is an injective linear map, then the family of the points $\mathbb{P}(f)(p_i)$ is independent if and only if
   $(p_i)_{i\in I}$ is independent.
1. The family is independent if and only if $p_i\notin\langle\{p_j:j\in I,\ j\neq i\}\rangle$ for every $i\in I$.
1. Let $I$ have $k\geq0$ elements. Then $\dim\langle\{p_i:i\in I\}\rangle\leq k-1$, and equality holds if and only if the family is
   independent.
1. Two points are independent if and only if they are different, three points are independent if and only if they are not collinear,
   and four points are independent if and only if they are not coplanar.
1. If $\mathbb{P}(V)$ has finite dimension $n$, then an independent family of points of $\mathbb{P}(V)$ has at most $n+1$ members, and
   it can be extended to an independent family with $n+1$ members. Every independent family with $n+1$ members spans $\mathbb{P}(V)$.
:::

:::{prf:proof}
Let $v_i$ be vectors with $p_i=[v_i]$ for $i\in I$.

(1) Other vectors with this property have the form $w_i=a_iv_i$ with $a_i\in K^\times$. If $(v_i)_{i\in I}$ is linearly independent and
$\sum_{i\in F}c_iw_i=0$, then $c_ia_i=0$ and hence $c_i=0$ for every $i\in F$. So $(w_i)_{i\in I}$ is linearly independent too. As $f$ is
injective, $\sum_{i\in F}c_if(v_i)=f\bigl(\sum_{i\in F}c_iv_i\bigr)$ is $0$ if and only if $\sum_{i\in F}c_iv_i=0$. So $(f(v_i))_{i\in I}$
is linearly independent if and only if $(v_i)_{i\in I}$ is.

(2) By {prf:ref}`thm-projective-subspaces-and-linear-subspaces`(3) the point $p_i$ is in the span of the points $p_j$ with $j\neq i$ if
and only if $v_i$ is a linear combination of finitely many vectors $v_j$ with $j\neq i$. In this case the family $(v_j)_{j\in I}$ is not
linearly independent. Conversely, if there is a relation $\sum_{j\in F}c_jv_j=0$ with $c_i\neq0$ for some $i\in F$, then it can be solved
for $v_i$.

(3) The span is $\mathbb{P}(U)$, where $U$ is the linear subspace that is spanned by the $k$ vectors $v_i$. So $\dim U\leq k$ by
{prf:ref}`prop-dimension-of-subspaces`(1). If the family is independent, then it is a basis of $U$ and $\dim U=k$. Conversely let
$\dim U=k$. By the same proposition a set that spans $U$ has at least $k$ elements. So the vectors $v_i$ are different from each other, and
by its item (2) they form a basis of $U$.

(4) By (3) a family of $k$ points is not independent if and only if it is contained in a projective subspace of dimension at most $k-2$. For
$k=2$ this means that the two points are equal, and for $k=3$ and $k=4$ it is the definition of collinear and of coplanar points.

(5) A linearly independent family in $V$ is contained in a basis of $V$ by {prf:ref}`thm-existence-of-bases`, and all bases have $n+1$
elements. A linearly independent family with $n+1$ members is a basis of $V$ by {prf:ref}`prop-dimension-of-subspaces`(2).
:::

(sec-dimensions-and-lines)=
## Dimensions and lines

:::{prf:theorem} Dimension formula for projective subspaces
:label: thm-projective-dimension-formula

Let $V$ be a vector space over $K$, and let $S$ and $T$ be projective subspaces of $\mathbb{P}(V)$ of finite dimension.

1. The dimension of $\langle S\cup T\rangle$ is finite, and

   $$
   \dim\langle S\cup T\rangle+\dim(S\cap T)=\dim S+\dim T.
   $$
1. If $\mathbb{P}(V)$ has finite dimension $n$, then $\dim(S\cap T)\geq\dim S+\dim T-n$. So $S$ and $T$ have a common point if
   $\dim S+\dim T\geq n$.
1. Let $H$ be a hyperplane of $\mathbb{P}(V)$ that does not contain $S$, where $\mathbb{P}(V)$ can have infinite dimension. Then
   $\dim(S\cap H)=\dim S-1$. In particular a line that is not contained in $H$ has exactly one point in common with $H$.
1. If $\mathbb{P}(V)$ has finite dimension $n$ and $\dim S=d$, then $S$ is the intersection of $n-d$ hyperplanes, and it is not the
   intersection of fewer hyperplanes. Here the intersection of no hyperplanes is $\mathbb{P}(V)$.
:::

:::{prf:proof}
Let $S=\mathbb{P}(U)$ and $T=\mathbb{P}(U')$ with linear subspaces $U$ and $U'$ of $V$.

(1) By {prf:ref}`thm-projective-subspaces-and-linear-subspaces`(3) we have $\langle S\cup T\rangle=\mathbb{P}(U+U')$ and $S\cap
T=\mathbb{P}(U\cap U')$. By {prf:ref}`cor-dimension-formulas` $\dim(U+U')+\dim(U\cap U')=\dim U+\dim U'$, and all these numbers are
finite. If we subtract $2$ from both sides, we get the formula.

(2) This follows from (1), because $\dim\langle S\cup T\rangle\leq n$ by {prf:ref}`prop-dimension-of-subspaces`(3).

(3) Let $H=\mathbb{P}(H')$ with $\dim(V/H')=1$. The restriction of the quotient map $V\to V/H'$ to $U$ has the kernel $U\cap H'$. Its
image is not $0$, because $U\not\subseteq H'$, and so it is $V/H'$. Now {prf:ref}`thm-rank-nullity` gives $\dim U=\dim(U\cap H')+1$.

(4) Let $U^0\subseteq V^*$ be the annihilator of $U$, that is, the space of the linear functionals on $V$ that vanish on $U$. By
{prf:ref}`thm-duality-subspaces-quotients`(3) it has the dimension $(n+1)-(d+1)=n-d$. Let $(\varphi_1,\dots,\varphi_{n-d})$ be a basis
of $U^0$. By {prf:ref}`prop-dual-annihilator-rules`(4) $U$ is the intersection of the kernels of $\varphi_1,\dots,\varphi_{n-d}$.
As $\varphi_i\neq0$, the image of $\varphi_i$ is $K$, so $\dim V=\dim\ker\varphi_i+1$, and $\mathbb{P}(\ker\varphi_i)$ is a hyperplane. So
$S$ is the intersection of $n-d$ hyperplanes. If $S$ is the intersection of $m$ hyperplanes, we start with $\mathbb{P}(V)$ and intersect
it with them one after the other. By (3) each step lowers the dimension by at most $1$, so $d\geq n-m$.
:::

By (2) any two lines of a projective plane have a common point, and so do a line and a plane of a projective space of dimension $3$.

:::{prf:theorem} Lines and the Veblen–Young axiom
:label: thm-veblen-young-axiom

Let $V$ be a vector space over $K$.

1. For any two different points $p$ and $q$ of $\mathbb{P}(V)$ there is exactly one line that passes through $p$ and $q$. It is the span
   $\langle\{p,q\}\rangle$. If $p=[v]$ and $q=[w]$, then its points are $[v]$ and the points $[w+cv]$ with $c\in K$, and these points are
   different from each other. So every line of $\mathbb{P}(V)$ has $|K|+1\geq3$ points.
1. Two different lines have at most one common point. They have a common point if and only if there is a plane that contains both of
   them, and this plane is then their span.
1. Let $a$, $b$, and $c$ be points that are not collinear. Let $d$ be a point of the line through $b$ and $c$, and let $e$ be a point
   of the line through $c$ and $a$, with $d\neq e$. Then the line through $d$ and $e$ and the line through $a$ and $b$ have a common point.
:::

:::{prf:proof}
(1) Let $p=[v]$ and $q=[w]$. By {prf:ref}`prop-independent-points`(3) and (4) the span $\langle\{p,q\}\rangle=\mathbb{P}(Kv+Kw)$ is
a line. If a line $\mathbb{P}(U)$ passes through $p$ and $q$, then $Kv+Kw\subseteq U$. Both spaces have dimension $2$, so they are equal
by {prf:ref}`prop-dimension-of-subspaces`(3). A nonzero vector $av+bw$ is in $[v]$ if $b=0$, and it is in $[w+b^{-1}av]$ if
$b\neq0$. Since $v$ and $w$ are linearly independent, $w+cv$ is not in $[v]$, and it is in $[w+c'v]$ only if $c=c'$. Every line
$\mathbb{P}(U)$ contains two different points, because $U$ has a basis with two elements. So it has $|K|+1$ points, and $|K|\geq2$.

(2) Let $L$ and $L'$ be two different lines. By (1) they have at most one common point, so $\dim(L\cap L')$ is $0$ or $-1$. By
{prf:ref}`thm-projective-dimension-formula`(1) $\dim\langle L\cup L'\rangle=2-\dim(L\cap L')$. If there is a common point, then
$\langle L\cup L'\rangle$ is a plane. If a plane contains both lines, then it contains $\langle L\cup L'\rangle$, so $\dim\langle L\cup
L'\rangle\leq2$ and $\dim(L\cap L')=0$. In this case both planes are equal by {prf:ref}`prop-dimension-of-subspaces`(3).

(3) The points $a$, $b$, and $c$ are independent by {prf:ref}`prop-independent-points`(4). So they are different from each other,
and their span $E$ is a plane. By (1) $E$ contains the line through any two of its points. So it contains $d$ and $e$, and hence the line
through $d$ and $e$ as well as the line through $a$ and $b$. If these lines are equal, they have common points. Otherwise they have one by
(2).
:::

Item (3) says that a line which meets two sides of a triangle in different points also meets the third side. In coordinates let $a=[x]$,
$b=[y]$, and $c=[z]$. If $d$ and $e$ are different from $c$, then $d=[y+\beta z]$ and $e=[x+\gamma z]$ with $\beta,\gamma\in K$, and

$$
\gamma(y+\beta z)-\beta(x+\gamma z)=\gamma y-\beta x,
$$

so $[\gamma y-\beta x]$ is a common point if $\beta$ and $\gamma$ are not both $0$. If $\beta=\gamma=0$, then $d=b$ and $e=a$, and the two
lines are equal. If $d=c$, then the line through $d$ and $e$ contains $a$, and if $e=c$, then it contains $b$. The statement of (3) uses
only points and lines. In this form it is one of the axioms of projective geometry, and it replaces the statement that any two lines in a
plane meet.

:::{prf:proposition} Orthogonality and the vector product
:label: prop-orthogonality-and-vector-product

Let $n\geq0$, and let $x\cdot y=\sum_{i=0}^nx_iy_i$ for $x,y\in K^{n+1}$. Two points $[x]$ and $[y]$ of $\mathbb{P}^n(K)$ are
*orthogonal* if $x\cdot y=0$. This does not depend on the choice of the vectors $x$ and $y$. For a set $S\subseteq\mathbb{P}^n(K)$
let $S^\perp$ be the set of the points that are orthogonal to all points of $S$, and for a point $p$ let $p^\perp=\{p\}^\perp$.

1. The map $S\mapsto S^\perp$ is a bijection from the set of the projective subspaces of $\mathbb{P}^n(K)$ to itself, which reverses
   inclusions. For every projective subspace $S$ we have $(S^\perp)^\perp=S$ and $\dim S+\dim S^\perp=n-1$. In particular $p\mapsto
   p^\perp$ is a bijection from the set of the points to the set of the hyperplanes, and $q\in p^\perp$ if and only if $p\in q^\perp$.
1. Let $n=2$, let the coordinates be numbered from $1$ to $3$, and let $x\times y$ be the vector product of $x,y\in K^3$. For two
   points $p=[x]$ and $q=[y]$ of $\mathbb{P}^2(K)$ we have $x\times y=0$ if and only if $p=q$. If $p\neq q$, then $[x\times y]$ is the only
   point that is orthogonal to $p$ and to $q$. So $[x\times y]^\perp$ is the line through $p$ and $q$, and $[x\times y]$ is the only common
   point of the lines $p^\perp$ and $q^\perp$.
1. The map $[y]\mapsto[y]^\perp$ is a bijection from the set of the lines of the projective plane in
   {prf:ref}`thm-projective-plane-field` to the set of the lines of $\mathbb{P}^2(K)$. A point $[x]$ lies on the line $[y]$ in the sense
   of that theorem if and only if $[x]\in[y]^\perp$. So the points and the lines of $\mathbb{P}^2(K)$ form a projective plane in the sense
   of {prf:ref}`def-projective-plane`.
:::

:::{prf:proof}
(1) The map $(x,y)\mapsto x\cdot y$ is a symmetric bilinear form on $K^{n+1}$. Its matrix with respect to the standard basis is the unit
matrix, so it is nondegenerate by {prf:ref}`thm-nondegenerate-bilinear-forms`. For $S=\mathbb{P}(U)$ we have
$S^\perp=\mathbb{P}(U^\perp)$, where $U^\perp$ is the orthogonal complement of $U$. By {prf:ref}`thm-bilinear-orthogonal-complement`(3)
$\dim U^\perp=n+1-\dim U$ and $(U^\perp)^\perp=U$. This gives $\dim S^\perp=n-1-\dim S$ and $(S^\perp)^\perp=S$. So $S\mapsto S^\perp$ is
its own inverse, and it reverses inclusions by its definition. It takes the subspaces of dimension $0$ to those of dimension $n-1$. The
last statement holds because $x\cdot y=y\cdot x$.

(2) The vector product is bilinear with $x\times x=0$, so $x\times y=0$ if $y=cx$ with $c\in K$. Conversely let $x\times y=0$. By the
identity in {prf:ref}`ex-cross-product` we have $0=z\times(x\times y)=(z\cdot y)x-(z\cdot x)y$ for every $z\in K^3$. If $x_i\neq0$ and
$z$ is the $i$-th vector of the standard basis, this says that $x_iy=y_ix$, and so $p=q$. The expression

$$
x\cdot(x\times y)=x_1(x_2y_3-x_3y_2)+x_2(x_3y_1-x_1y_3)+x_3(x_1y_2-x_2y_1)
$$

is $0$, because each product occurs once with each sign. Hence also $y\cdot(x\times y)=-y\cdot(y\times x)=0$.

Let $p\neq q$, and let $L=\mathbb{P}(Kx+Ky)$ be the line through $p$ and $q$. A vector that is orthogonal to $x$ and to $y$ is orthogonal
to all vectors in $Kx+Ky$. So $\{p,q\}^\perp=L^\perp$, and by (1) this set has dimension $2-1-1=0$. It contains $[x\times y]$, so it is
$\{[x\times y]\}$. Hence $L=(L^\perp)^\perp=[x\times y]^\perp$, and $p^\perp\cap q^\perp=\{p,q\}^\perp$ consists of the point $[x\times
y]$.

(3) The lines in {prf:ref}`thm-projective-plane-field` are the elements $[y]$ of $\mathbb{P}^2(K)$, and $[x]$ lies on $[y]$ if $x\cdot
y=0$, that is, $[x]\in[y]^\perp$. By (1) the map is a bijection onto the set of the lines of $\mathbb{P}^2(K)$. So the points and the
lines of $\mathbb{P}^2(K)$ form, up to the names of the lines, the configuration of the theorem, which is a projective plane.
:::

If $V$ is any vector space of dimension $3$ over $K$, then a basis gives a bijection from $\mathbb{P}^2(K)$ to $\mathbb{P}(V)$ that takes
lines to lines ({prf:ref}`thm-projective-subspaces-and-linear-subspaces`(4)). So the points and the lines of $\mathbb{P}(V)$ form a
projective plane too. By (1) a true statement about the inclusions between subspaces of $\mathbb{P}^n(K)$ remains true if all inclusions
are reversed and every dimension $d$ is replaced by $n-1-d$. This is called *duality*. Without coordinates,
$[\varphi]\mapsto\mathbb{P}(\ker\varphi)$ is a bijection from $\mathbb{P}(V^*)$ to the set of the hyperplanes of $\mathbb{P}(V)$ for every
vector space $V$, by {prf:ref}`thm-finite-codimension-duality`(2).

A point can be orthogonal to itself. Examples are $[1,i]$ in $\mathbb{P}^1(\mathbb{C})$ and $[1,1,1]$ in $\mathbb{P}^2(\mathbb{F}_3)$. In
$\mathbb{P}^n(\mathbb{R})$ no point is orthogonal to itself, because a sum of squares of real numbers is $0$ only if all of them are $0$.

(sec-projective-spaces-over-finite-fields)=
## Finite fields

:::{prf:theorem} Numbers of points and subspaces over a finite field
:label: thm-number-of-projective-subspaces

Let $K$ be a finite field with $q$ elements, let $n\geq-1$ be an integer, and let $V$ be a vector space of dimension $n+1$ over $K$,
so that $\dim\mathbb{P}(V)=n$. For integers $m\geq-1$ and $d$ with $-1\leq d\leq m$ let

$$
N_q(m,d)=\prod_{i=0}^d\frac{q^{m+1-i}-1}{q^{i+1}-1}.
$$

Let $d$ be an integer with $-1\leq d\leq n$.

1. The number of the projective subspaces of dimension $d$ of $\mathbb{P}(V)$ is

   $$
   N_q(n,d)=\prod_{i=0}^d\frac{q^{n+1}-q^i}{q^{d+1}-q^i}.
   $$

   In particular $\mathbb{P}(V)$ has $(q^{n+1}-1)/(q-1)=1+q+\dots+q^n$ points.
1. We have $N_q(n,d)=N_q(n,n-1-d)$.
1. Let $S$ be a projective subspace of $\mathbb{P}(V)$ of dimension $s\leq d$. The number of the projective subspaces of dimension $d$
   that contain $S$ is $N_q(n-s-1,d-s-1)$. In particular, if $n\geq1$, then $(q^n-1)/(q-1)$ lines pass through every point.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-projective-subspaces-and-linear-subspaces`(1) we have to count the linear subspaces of dimension $d+1$ in $V$.
Every linearly independent family of $d+1$ vectors in $V$ is a basis of exactly one such subspace, its span. By
{prf:ref}`thm-orders-of-linear-groups`(1) and (2) there are $\prod_{i=0}^d(q^{n+1}-q^i)$ of these families, and
$\prod_{i=0}^d(q^{d+1}-q^i)$ of them are bases of a given linear subspace of dimension $d+1$. So the number of the subspaces is the
quotient of these two products. In each fraction we cancel $q^i$. The numerators become $q^{n+1-i}-1$ and the denominators $q^{d+1-i}-1$,
and for $i=0,\dots,d$ these are the numbers $q^{i+1}-1$ in the opposite order. For $d=0$ we get the number of points, which is also
correct for $n=-1$.

(2) If $n=-1$, then $d=-1=n-1-d$. For $n\geq0$ we can suppose that $V=K^{n+1}$, by {prf:ref}`thm-classification-by-dimension`. By
{prf:ref}`prop-orthogonality-and-vector-product`(1) the map $S\mapsto S^\perp$ is a bijection from the set of the projective
subspaces of dimension $d$ to the set of those of dimension $n-1-d$. Now apply (1).

(3) Let $S=\mathbb{P}(U)$, so that $\dim U=s+1$. By {prf:ref}`prop-submodules-of-quotient-modules`(1) the linear subspaces of $V$
that contain $U$ correspond to the linear subspaces of $V/U$. By {prf:ref}`cor-dimension-formulas` those of dimension $d+1$
correspond to those of dimension $d-s$, and $\dim(V/U)=n-s$. By (1), applied to $V/U$, their number is $N_q(n-s-1,d-s-1)$. For $s=0$ and
$d=1$ this is $N_q(n-1,0)$.
:::

The number $N_q(n,d)$ is the *Gaussian binomial coefficient* with the upper index $n+1$ and the lower index $d+1$. If $q$ is regarded
as a real variable that tends to $1$, then $(q^a-1)/(q^b-1)$ tends to $a/b$ for positive integers $a$ and $b$, and so $N_q(n,d)$ tends to
the binomial coefficient $\binom{n+1}{d+1}$. The number of points is also in {prf:ref}`prop-projective-action-on-lines`(5). For
$n=2$ and $d=0,1$ the theorem gives the number $q^2+q+1$ of points and of lines of a projective plane of order $q$ in
{prf:ref}`thm-projective-plane-order`. If $K$ is infinite and $n\geq1$, there are infinitely many points.

(sec-projective-linear-groups-and-frames)=
## Projective linear groups and frames

:::{prf:theorem} The projective linear group and the frames
:label: thm-projective-linear-group-on-frames

Let $n\geq0$, and let $V$ and $W$ be vector spaces of dimension $n+1$ over $K$.

1. The group $\operatorname{PGL}(V)$ acts faithfully on $\mathbb{P}(V)$ by $[f]\cdot p=\mathbb{P}(f)(p)$, where $[f]$ is the class of
   $f\in\operatorname{GL}(V)$. If $(p_1,\dots,p_k)$ and $(p'_1,\dots,p'_k)$ are independent families of points of $\mathbb{P}(V)$, then
   there is $\gamma\in\operatorname{PGL}(V)$ with $\gamma\cdot p_i=p'_i$ for $1\leq i\leq k$. So for $-1\leq d\leq n$ the group permutes
   the projective subspaces of dimension $d$ transitively.
1. If $(b_0,\dots,b_n)$ is a basis of $V$, then $([b_0],\dots,[b_n],[b_0+\dots+b_n])$ is a frame of $\mathbb{P}(V)$. Every frame of
   $\mathbb{P}(V)$ comes from a basis in this way, and the basis is determined by the frame up to a common factor in $K^\times$.
1. Let $(p_0,\dots,p_{n+1})$ be a frame of $\mathbb{P}(V)$, and let $(p'_0,\dots,p'_{n+1})$ be a frame of $\mathbb{P}(W)$. Among the maps
   $\mathbb{P}(f)$ with a bijective linear map $f\colon V\to W$ there is exactly one that takes $p_i$ to $p'_i$ for $0\leq i\leq n+1$. In
   particular, for any two frames of $\mathbb{P}(V)$ exactly one element of $\operatorname{PGL}(V)$ takes the first one to the second one.
1. Let $n=1$. If $p_0,p_1,p_2$ are three different points of $\mathbb{P}(V)$, and $p'_0,p'_1,p'_2$ are also three different points of
   $\mathbb{P}(V)$, then there is exactly one $\gamma\in\operatorname{PGL}(V)$ with $\gamma\cdot p_i=p'_i$ for $i=0,1,2$.
1. If $K$ has $q$ elements, then the number of the frames of $\mathbb{P}(V)$ is the order of $\operatorname{PGL}(V)$, which is

   $$
   q^{n(n+1)/2}\prod_{i=2}^{n+1}(q^i-1).
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`prop-projective-maps` the map $f\mapsto\mathbb{P}(f)$ is a homomorphism from $\operatorname{GL}(V)$ to the group
of the permutations of $\mathbb{P}(V)$, and its kernel consists of the scalar maps. So $\operatorname{PGL}(V)$ acts faithfully. Let
$p_i=[v_i]$ and $p'_i=[v'_i]$ for $1\leq i\leq k$. By {prf:ref}`thm-existence-of-bases` the families $(v_1,\dots,v_k)$ and
$(v'_1,\dots,v'_k)$ can be extended to bases of $V$. By {prf:ref}`prop-linear-maps-on-a-basis` there is $f\in\operatorname{GL}(V)$
that takes the first basis to the second one. Its class takes $p_i$ to $p'_i$. By
{prf:ref}`thm-projective-subspaces-and-linear-subspaces`(4) the group permutes the projective subspaces of dimension $d$, and the last
statement follows because each of them is the span of $d+1$ independent points.

(2) Let $s=b_0+\dots+b_n$. For $0\leq j\leq n$ the vectors $s$ and $b_i$ with $i\neq j$ span $V$, because $b_j$ is the difference of $s$
and the sum of the $b_i$ with $i\neq j$. So these $n+1$ vectors form a basis of $V$ by {prf:ref}`prop-dimension-of-subspaces`(2),
and $(b_0,\dots,b_n)$ is a basis by assumption. By {prf:ref}`prop-independent-points`(1) the given points form a frame.

Conversely let $(p_0,\dots,p_{n+1})$ be a frame, and let $p_i=[v_i]$. The $n+1$ vectors $v_0,\dots,v_n$ are linearly independent, so they
form a basis of $V$, and $v_{n+1}=\sum_{i=0}^nc_iv_i$ with $c_i\in K$. If $c_j=0$ for some $j\leq n$, then $v_{n+1}$ would be a linear
combination of the other vectors $v_i$ with $i\neq j$, which contradicts the definition of a frame. So all $c_i$ are different from $0$,
and the basis of the vectors $b_i=c_iv_i$ has the required property. If $(b'_0,\dots,b'_n)$ is another basis with this property, then
$b'_i=a_ib_i$ for $0\leq i\leq n$ and $b'_0+\dots+b'_n=a(b_0+\dots+b_n)$ with $a_i,a\in K^\times$. As $(b_0,\dots,b_n)$ is a basis,
$a_i=a$ for every $i$.

(3) Let $(b_0,\dots,b_n)$ and $(b'_0,\dots,b'_n)$ be bases of $V$ and $W$ that belong to the two frames as in (2). The linear map $f$ with
$f(b_i)=b'_i$ for $0\leq i\leq n$ is bijective, and $\mathbb{P}(f)$ takes $p_i$ to $p'_i$ for $0\leq i\leq n+1$. Let $g\colon V\to W$ be
another bijective linear map for which $\mathbb{P}(g)$ has this property. Then the basis $(g(b_0),\dots,g(b_n))$ of $W$ also belongs to
the second frame. By (2) there is $a\in K^\times$ with $g(b_i)=ab'_i$ for every $i$, so $g=af$ and $\mathbb{P}(g)=\mathbb{P}(f)$.

(4) By {prf:ref}`prop-independent-points`(4) the frames of a projective line are the triples of different points. So this is (3).

(5) By (2) there is a frame, because $V$ has a basis. By (3) the map that takes $\gamma\in\operatorname{PGL}(V)$ to the image of this
frame under $\gamma$ is a bijection to the set of all frames. A basis of $V$ gives an isomorphism from $\operatorname{PGL}(V)$ to
$\operatorname{PGL}_{n+1}(K)$ by {prf:ref}`prop-linear-groups-bases-and-homomorphisms`(2), and the order of this group is in
{prf:ref}`thm-orders-of-linear-groups`(3).
:::

By (1) every pair of different points can be taken to every other such pair. For $n\geq2$ this is false for triples of different points,
because some of them are collinear and others are not. If $V$ has finite dimension, then the group $\operatorname{PSL}(V)$ also acts
faithfully on $\mathbb{P}(V)$, and it is transitive on the pairs of different points, by
{prf:ref}`prop-projective-action-on-lines`(1) and (2).

:::{prf:example} Small projective spaces and projective lines
:label: ex-small-projective-spaces

1. The plane $\mathbb{P}^2(\mathbb{F}_2)$ has $7$ points and $7$ lines, and every line has $3$ points. It is the plane of order $2$ in
   {prf:ref}`ex-projective-planes`(1). For example, $(1,0,0)\times(1,1,1)=(0,1,1)$ over $\mathbb{F}_2$. So the line through $[1,0,0]$
   and $[1,1,1]$ is given by $x_2+x_3=0$, and its third point is $[0,1,1]$. The plane has $2^3\cdot3\cdot7=168$ frames. So there are
   $168/24=7$ sets of four points no three of which are collinear. They are the complements of the $7$ lines. Indeed, if $\ell$ is a line,
   then every other line has a point on $\ell$ and only two points outside $\ell$.
1. The space $\mathbb{P}^3(\mathbb{F}_2)$ has $15$ points, $35$ lines, and $15$ planes. Through every point pass $7$ lines, and every
   line is contained in $3$ planes. Let $\ell$ be a line. Each of its $3$ points lies on $6$ other lines, and these $18$ lines are
   different from each other. So the other $35-1-18=16$ lines have no point in common with $\ell$. The space $\mathbb{P}^3(\mathbb{F}_3)$
   has $40$ points, $130$ lines, and $40$ planes, with $4$ points on every line and $13$ lines through every point.
1. The map $y\mapsto[y,1]$ is a bijection from $K$ to the set of the points of $\mathbb{P}^1(K)$ that are different from
   $\infty=[1,0]$. If we identify $y$ with $[y,1]$, then $\mathbb{P}^1(K)=K\cup\{\infty\}$. Let $a,b,c,d\in K$ with $ad-bc\neq0$. The class
   of the matrix with the rows $(a,b)$ and $(c,d)$ in $\operatorname{PGL}_2(K)$ acts by

   $$
   y\mapsto\frac{ay+b}{cy+d}\quad\text{for }y\in K\text{ with }cy+d\neq0,
   $$

   it takes $y$ to $\infty$ if $cy+d=0$, and it takes $\infty$ to $a/c$ if $c\neq0$ and to $\infty$ if $c=0$. There is exactly one such map
   that takes $\infty$, $0$, and $1$ to three given different points. For $K=\mathbb{F}_5$ there are $6\cdot5\cdot4=120$ possibilities for
   these points, and $\operatorname{PGL}_2(\mathbb{F}_5)$ has $120$ elements.
1. Let $\mathbb{H}$ be the skew field of the quaternions of {prf:ref}`ex-quaternions`, and for $v\neq0$ in the left vector space
   $\mathbb{H}^2$ let $[v]=\{hv:h\in\mathbb{H}\}$. The map $f\colon\mathbb{H}^2\to\mathbb{H}^2$, $f(x,y)=(xi,yi)$, is bijective and linear
   over $\mathbb{H}$. If $x$ and $y$ are real, then $f(x,y)=i(x,y)$. So the permutation $[v]\mapsto[f(v)]$ fixes the three points $[1,0]$,
   $[0,1]$, and $[1,1]$. But $f(1,j)=(i,ji)=i(1,-j)$, so it takes $[1,j]$ to $[1,-j]\neq[1,j]$. So for this skew field the uniqueness in
   {prf:ref}`thm-projective-linear-group-on-frames`(4) fails.
:::

% history

Möbius studied the maps between two planes that take lines to lines in 1827 and called this relation collineation. He showed that four
points no three of which lie on a line can be taken to four arbitrary points with the same property, and that this determines the map. He
also proved the corresponding theorem for five points of space, no four of which lie in a plane (Sections 217 to 224a, pp. 301–313 of {cite}`Moebius1827`). Von Staudt's book of 1847 treats points at infinity like the other points. In it the law of reciprocity
exchanges points and planes, and collineations are again determined by the images of four or five points (Nos. 57, 66, 123, 124, 130, and 133, pp. 24, 30–31, 61–62, 66, and 69 of {cite}`Staudt1847`). Grassmann proved the dimension formula for linear subspaces in his book of 1862.
There he remarks that the theorems up to this place are already, mostly in other forms, in his book of 1844 (Nos. 25 and 26, pp. 13–15 of {cite}`Grassmann1862`).

In 1906 Veblen and Bussey defined finite projective geometries by axioms on points and lines. Their third axiom is
{prf:ref}`thm-veblen-young-axiom`(3) for lines that contain none of the three points. They counted the points, and they constructed the
space of dimension $k$ over every finite field by homogeneous coordinates. They also proved that every finite projective geometry of
dimension greater than $2$ arises in this way (Sections 1, 2, and 4, pp. 241–244 and 247 of {cite}`VeblenBussey1906`). According to them, the
spaces over fields with a prime number of elements had been defined before by Fano in 1892, with axioms (Section 9, p. 258 of {cite}`VeblenBussey1906`). They also name Hessenberg. His note of 1903 is about planes. It defines points and lines by coordinates in an
arbitrary field, and it describes the finite planes over the field with $p$ elements, where $p$ is a prime number (Nos. 4, 6, and 8, pp. 37–39 of {cite}`Hessenberg1903`). For fields with a prime number of elements Veblen and Bussey determined the collineations by the images of
$k+2$ points and computed the order of their group (Section 6, pp. 250–251 of {cite}`VeblenBussey1906`). In 1908 Veblen and Young gave a
system of axioms for projective geometry that does not suppose that the number of points is finite. There item (3) of
{prf:ref}`thm-veblen-young-axiom` is stated as on this page (pp. 348–350 of {cite}`VeblenYoung1908`). Their textbook of 1910 begins with
axioms of this kind, and it contains the dimension formula, the theorems on frames of planes and spaces, and the formulas for the line
through two points of a plane (Sections 4, 6 to 8, 12, 35, 63, and 64, pp. 10–12, 16–19, 29–33, 96–97, and 174–180 of {cite}`VeblenYoung1910`). According to Cameron the axiom is also called the axiom of Veblen, or of Pasch. He remarks that the last
name is not strictly accurate, because Pasch's statement is about the order of the points in real projective space
(p. 3 of {cite}`Cameron2015`).

The numbers of subspaces are older than these geometries. In 1856 von Staudt denoted the number of the real points of a real line by
$n+1$, and he calculated with this expression as with a finite number, although a line has infinitely many points. He obtained $n^2+n+1$
points and as many lines in a plane, and $n^3+n^2+n+1$ points, as many planes, and $(n^2+1)(n^2+n+1)$ lines in the space (Nos. 133, 134, and 139, pp. 86–90 of {cite}`Staudt1856`). Hessenberg refers to this count for his finite planes (No. 8, p. 38 of {cite}`Hessenberg1903`). In 1897
Burnside counted the subgroups of each order in an abelian group in which every element except the identity has the same prime order $p$,
and he noted their symmetry (Sections 48 and 49, pp. 58–60 of {cite}`Burnside1897`). Such a group is a vector space over $\mathbb{F}_p$, and
its subgroups are the linear subspaces. The count for all finite fields, by the numbers of linearly independent families, is also in
Stanley's textbook (Proposition 1.7.2, p. 64 of {cite}`Stanley2012`).

The definition of projective subspaces by linear subspaces is in Artin's book of 1957, over skew fields (p. 86 of {cite}`Artin1957`). It is
followed by the fundamental theorem of projective geometry. This says that for vector spaces of equal finite dimension at least $3$ every
bijection between the sets of points that takes collinear points to collinear points is given by a semilinear map (Theorem 2.26, p. 88 of {cite}`Artin1957`). If the only automorphism of the field $K$ is the identity, as for $\mathbb{R}$ and for $\mathbb{F}_p$, then for such a
space $V$ every bijection of $\mathbb{P}(V)$ to itself with this property comes from $\operatorname{PGL}(V)$. Artin also proves that, over
a field, a map of $\mathbb{P}(V)$ to itself that is given by a linear bijection of $V$ is the identity if it fixes the points of a frame.
For spaces $V$ of dimension at least $2$ he shows that this is false over every skew field that is not commutative (Theorem 2.28, p. 98 of {cite}`Artin1957`).

The text of this page follows the book of Gallier (Sections 5.2 to 5.5 and 5.9, pp. 107–125 and 141–142 of {cite}`Gallier2011`), the
manuscript of Gallier and Quaintance (Section 11.3, pp. 427–429, and Sections 26.2 to 26.5, pp. 878–904 of {cite}`GallierQuaintance2026`),
and Cameron (Sections 1.2 to 1.4 and 2.1, pp. 3–15 and 17 of {cite}`Cameron2015`). The manuscript and Cameron's lecture notes, which he
published on the web, have not been refereed.

% formalisation-note

Most of the formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra/Projectivization`. Points
and maps are in `Basic.lean` (by Adam Topaz), subspaces and spans in `Subspace.lean` and independence in
`Independence.lean` (both by Michael Blyth), collinear points in `Collinear.lean` (by Edison Xie and Bhavik Mehta),
orthogonality and the vector product in `Constructions.lean` (by Thomas Browning), the number of points in
`Cardinality.lean` (by Judith Ludwig and Christian Merten), and the actions of the linear groups in `Action.lean` (by
David Loeffler and Antoine Chambert-Loir). The identification of the projective line with the field and one further point is in
`Mathlib/Topology/Compactification/OnePoint/ProjectiveLine.lean` (by Bjørn Kjos-Hanssen and Oliver Nash). The dimension formula
for linear subspaces is in `Mathlib/LinearAlgebra/FiniteDimensional/Lemmas.lean` (by Chris Hughes), and the uniqueness of the
point that is orthogonal to two different points is in `Mathlib/Combinatorics/Configuration.lean` (by Thomas Browning). Mathlib
defines the projective space over a skew field, as the set of the classes of nonzero vectors up to factors. The maps there are given by
injective semilinear maps for a homomorphism $\sigma$ of skew fields. For them injectivity can fail: the identity of $\mathbb{C}$,
regarded as a map from a real to a complex vector space, takes a projective line to one point. The declaration on injectivity supposes
that $\sigma$ has an inverse. A subspace is defined in Mathlib by the second condition of
{prf:ref}`thm-projective-subspaces-and-linear-subspaces`(2). The vector product of a point with itself is defined there as this point.
The Veblen–Young axiom and frames of spaces of dimension greater than $1$ were not found in Mathlib or in the library Tau Ceti, and the
dimension formula was found only for linear subspaces. Tau Ceti contains the number of the linear subspaces of each dimension, the kernel
of the action of the general linear group, and the action on three points of a projective line. The linked files are in its directories
`TauCeti/LinearAlgebra`, `TauCeti/RingTheory/Polynomial/GaussianBinomial`, and
`TauCeti/Topology/Compactification/OnePoint`. In `TauCeti/LinearAlgebra`, the file
`Projectivization/Basic.lean` is by Ralf Stephan and Zayn Blore, and `Dimension/Submodule.lean` is by Jon Crall,
Claude Fable 5, and Claude Opus 4.8. The other linked files are by the Tau Ceti contributors.
