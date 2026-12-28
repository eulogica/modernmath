(sec-affine-independence-and-barycentric-coordinates)=
# Affine independence and barycentric coordinates

An affine combination of points is a sum of multiples of the points whose coefficients have the sum $1$, and this condition makes the
result independent of the choice of an origin. If every point of a space is an affine combination of given points in exactly one way, the
coefficients are its barycentric coordinates. For example, let

$$
P=\{x\in\mathbb{R}^3:x_1+x_2+x_3=1\}.
$$

The unit vectors $e_1,e_2,e_3$ are points of this plane, and every $x\in P$ is the affine combination $x_1e_1+x_2e_2+x_3e_3$. So the
barycentric coordinates of $x$ with respect to $e_1,e_2,e_3$ are $x_1,x_2,x_3$. The coordinate $x_1$ is $0$ on the line through $e_2$ and
$e_3$, and the triangle with the vertices $e_1,e_2,e_3$ consists of the points without negative coordinates.

This page contains affine combinations ({prf:ref}`def-affine-combination`), with their relation to affine spans and to affine maps
({prf:ref}`prop-affine-combinations-and-affine-maps`); affinely independent families of points
({prf:ref}`def-affinely-independent-family`), with criteria ({prf:ref}`prop-criteria-for-affine-independence`); affine bases
({prf:ref}`def-affine-basis`), and over a field the relation with the dimension and with collinear and coplanar points
({prf:ref}`prop-affine-independence-and-dimension`); barycentric coordinates and the affine maps with given values on an affine
basis ({prf:ref}`thm-barycentric-coordinates`); the change of the affine basis, with matrices and determinants
({prf:ref}`thm-matrices-of-barycentric-coordinates`); and simplices with their faces ({prf:ref}`def-simplices-in-affine-spaces`),
which over an ordered field are described by the signs of the coordinates ({prf:ref}`prop-closed-and-open-simplices`).

**Conventions.** On this page $R$ is a ring with unit element, which need not be commutative and may be the zero ring, and modules
are left modules over $R$. The letter $K$ stands for a field. Affine spaces, the notation $p+v$ and $q-p$ for points and vectors, affine
maps $f$ with their linear parts $\vec f$, affine subspaces $S$ with their directions $\operatorname{dir}(S)$, and the affine span
$\operatorname{aff}(X)$ are those of [](#sec-affine-spaces). In particular an affine space is not empty,
$\operatorname{aff}(\emptyset)=\emptyset$, and the ring $R$ is an affine space over itself. Linearly independent families and bases of a
module are those of [](#sec-invariant-basis-number): the coefficients of a linear combination are $0$ for all but finitely many
indices. The elements of $R^n$ are written as rows here, and $e_1,\dots,e_n$ are the rows of the unit matrix.

(sec-affine-combinations)=
## Affine combinations

:::{prf:definition} Affine combination
:label: def-affine-combination

Let $P$ be an affine space over the module $V$, and let $(p_i)_{i\in I}$ be a family of points of $P$. A *family of weights* is a
family $(w_i)_{i\in I}$ in $R$ with $w_i=0$ for all but finitely many $i$, and its sum $\sum_{i\in I}w_i$ is the sum of its nonzero
members. For $o,o'\in P$ we have $p_i-o'=(p_i-o)-(o'-o)$, and therefore

$$
\sum_{i\in I}w_i(p_i-o')=\sum_{i\in I}w_i(p_i-o)-\Bigl(\sum_{i\in I}w_i\Bigr)(o'-o).
$$

1. If $\sum_iw_i=1$, then the point $o+\sum_iw_i(p_i-o)$ is the same for all $o\in P$. It is the *affine combination* of the
   points $p_i$ with the weights $w_i$ and is denoted by $\sum_{i\in I}w_ip_i$.
1. If $\sum_iw_i=0$, then the vector $\sum_iw_i(p_i-o)$ is the same for all $o\in P$. It is denoted by $\sum_{i\in I}w_ip_i$ as well.
:::

In (1) the point $o'+\sum_iw_i(p_i-o')$ is $o'+\sum_iw_i(p_i-o)-(o'-o)$, which is $o+\sum_iw_i(p_i-o)$. For finitely many points $p,q,s$ we
write $w_1p+w_2q+w_3s$. So $1q+(-1)p$ is the vector $q-p$, and for $r\in R$ we have

$$
p+r(q-p)=(1-r)p+rq,\qquad p+r(q-s)=1p+rq+(-r)s .
$$

If the points are elements of a module, which is an affine space over itself, then $o=0$ shows that $\sum_iw_ip_i$ is the usual sum in both
cases. For the points of a Euclidean affine space the definition in (1) is that of {prf:ref}`prop-affine-combinations`(1). For an
ordered field, weights $w_i\geq0$ with the sum $1$, and points of a vector space it gives the convex combinations of
{prf:ref}`def-convex-combination`. Over the zero ring an affine space has only one point and $0$ is the only vector, and as $1=0$
both (1) and (2) apply.

:::{prf:proposition} Affine combinations, affine spans, and affine maps
:label: prop-affine-combinations-and-affine-maps

Let $P$ and $P'$ be affine spaces over the modules $V$ and $V'$, and let $(p_i)_{i\in I}$ be a family of points of $P$.

1. Let $w=(w_i)_{i\in I}$ and $w'=(w'_i)_{i\in I}$ be families of weights with the sum $1$, let $u=(u_i)_{i\in I}$ be one with the sum
   $0$, and let $r\in R$. Then

   $$
   \sum_iw_ip_i+\sum_iu_ip_i=\sum_i(w_i+u_i)p_i,\qquad\sum_iw_ip_i-\sum_iw'_ip_i=\sum_i(w_i-w'_i)p_i,\qquad
   r\sum_iu_ip_i=\sum_i(ru_i)p_i.
   $$
1. For $j\in J$ let $q_j=\sum_im_{ji}p_i$ be an affine combination with the weights $(m_{ji})_{i\in I}$, and let $(u_j)_{j\in J}$ be a
   family of weights with the sum $1$ or $0$. Then the elements $\sum_ju_jm_{ji}$ with $i\in I$ form a family of weights with the same sum
   as $(u_j)$, and

   $$
   \sum_{j\in J}u_jq_j=\sum_{i\in I}\Bigl(\sum_{j\in J}u_jm_{ji}\Bigr)p_i.
   $$
1. Let $I\neq\emptyset$ or $R\neq0$. Then the affine span of the family $(p_i)_{i\in I}$ is the set of its affine combinations
   $\sum_iw_ip_i$ with $\sum_iw_i=1$, and the direction of the affine span is the set of the vectors $\sum_iu_ip_i$ with $\sum_iu_i=0$.
1. A subset $S$ of $P$ is an affine subspace if and only if it contains all affine combinations of every nonempty finite family of
   points of $S$.
1. A map $f\colon P\to P'$ is affine if and only if

   $$
   f\Bigl(\sum_iw_iq_i\Bigr)=\sum_iw_if(q_i)
   $$

   for all families $(q_i)$ of points of $P$ and all families of weights $(w_i)$ with the sum $1$. In this case
   $\vec f\bigl(\sum_iu_iq_i\bigr)=\sum_iu_if(q_i)$ for all families of weights $(u_i)$ with the sum $0$.
:::

:::{prf:proof}
(1) Let $o\in P$. Then

$$
\sum_iw_ip_i+\sum_iu_ip_i=o+\sum_iw_i(p_i-o)+\sum_iu_i(p_i-o)=o+\sum_i(w_i+u_i)(p_i-o),
$$

which is the first equation. The other two follow in the same way.

(2) Only finitely many $u_j$ are not $0$, so $\sum_ju_jm_{ji}$ is $0$ for all but finitely many $i$, and
$\sum_i\sum_ju_jm_{ji}=\sum_ju_j\sum_im_{ji}=\sum_ju_j$. For $o\in P$ we have $q_j-o=\sum_im_{ji}(p_i-o)$, and hence
$\sum_ju_j(q_j-o)=\sum_i\bigl(\sum_ju_jm_{ji}\bigr)(p_i-o)$. This is the claim if the sum of the $u_j$ is $0$, and if it is $1$, we add $o$.

(3) If $I=\emptyset$ and $R\neq0$, then no family of weights has the sum $1$, and $\operatorname{aff}(\emptyset)=\emptyset$ has the
direction $0$. Let $k\in I$. With $o=p_k$ the affine combinations are the points $p_k+\sum_{i\neq k}w_i(p_i-p_k)$. Here the weights $w_i$
with $i\neq k$ are arbitrary, because $w_k=1-\sum_{i\neq k}w_i$ makes the sum equal to $1$. So the affine combinations form the set $p_k+W$,
where $W$ is the submodule that is generated by the vectors $p_i-p_k$. By {prf:ref}`prop-affine-span`(1) this set is the affine span,
with the direction $W$. In the same way the vectors in (2) of {prf:ref}`def-affine-combination` are the elements of $W$.

(4) If $S$ is an affine subspace, then it contains the affine span of every family of its points, and hence by (3) the affine combinations
of every nonempty family. The converse holds because $p+r(q-s)=1p+rq+(-r)s$ for $p,q,s\in S$ and $r\in R$.

(5) Let $f$ be affine, and let $o\in P$. If $\sum_iw_i=1$, then

$$
f\Bigl(o+\sum_iw_i(q_i-o)\Bigr)=f(o)+\sum_iw_i\vec f(q_i-o)=f(o)+\sum_iw_i\bigl(f(q_i)-f(o)\bigr)=\sum_iw_if(q_i),
$$

and if $\sum_iu_i=0$, then $\vec f\bigl(\sum_iu_i(q_i-o)\bigr)=\sum_iu_i(f(q_i)-f(o))$. Conversely, let $f$ satisfy the condition. Let
$p\in P$, and let $g(v)=f(p+v)-f(p)$ for $v\in V$. For $u,v\in V$ and $r\in R$ we have

$$
p+rv=(1-r)p+r(p+v),\qquad p+(u+v)=1(p+u)+1(p+v)+(-1)p .
$$

We apply $f$ and write the affine combinations in $P'$ with the point $f(p)$ in the place of $o$. This gives $f(p+rv)=f(p)+rg(v)$ and
$f(p+(u+v))=f(p)+g(u)+g(v)$. So $g$ is linear. As $f(q)=f(p)+g(q-p)$ for all $q\in P$, the map $f$ is affine by
{prf:ref}`prop-linear-parts-of-affine-maps`(1).
:::

By (4) and (5), affine subspaces and affine maps can also be defined by affine combinations. It is not enough to consider two points at a
time: over the field $\mathbb{F}_2$ with two elements, the affine combinations of two points $p$ and $q$ are only $p$ and $q$, so every map
preserves them. But an affine map from $\mathbb{F}_2^2$ to $\mathbb{F}_2$ cannot have the value $1$ at exactly one point, because
$e_1+e_2=1e_1+1e_2+(-1)0$. If there is an element $r\in R$ such that $r$ and $1-r$ are units, then two points are enough for affine
subspaces, by {prf:ref}`prop-affine-subspaces-and-directions`(5).

(sec-affine-independence)=
## Affine independence

:::{prf:definition} Affinely independent family
:label: def-affinely-independent-family

Let $P$ be an affine space. A family $(p_i)_{i\in I}$ of points of $P$ is *affinely independent* if every family of weights
$(u_i)_{i\in I}$ in $R$ with $\sum_iu_i=0$ and $\sum_iu_ip_i=0$ satisfies $u_i=0$ for all $i\in I$. Otherwise it is *affinely
dependent*. A subset of $P$ is affinely independent if the family of its elements is affinely independent.
:::

The empty family and every family with one member are affinely independent. In a vector space over a field the definition is that of
{prf:ref}`def-affine-independent`, and by item (1) of the next proposition it agrees in Euclidean affine spaces with
{prf:ref}`def-euclidean-lines`(4).

:::{prf:proposition} Criteria for affine independence
:label: prop-criteria-for-affine-independence

Let $(p_i)_{i\in I}$ be a family of points of an affine space $P$.

1. Let $k\in I$. The family $(p_i)_{i\in I}$ is affinely independent if and only if the family of the vectors $p_i-p_k$ with
   $i\in I\setminus\{k\}$ is linearly independent. In particular the second property is the same for all $k\in I$.
1. The family is affinely independent if and only if the weights of its affine combinations are unique: if $(w_i)$ and $(w'_i)$ are
   families of weights with the sum $1$ and $\sum_iw_ip_i=\sum_iw'_ip_i$, then $w_i=w'_i$ for all $i\in I$.
1. If the family is affinely independent, then so is $(p_i)_{i\in J}$ for every subset $J$ of $I$. Let $f\colon P\to P'$ be an affine map
   to an affine space $P'$. If $(f(p_i))_{i\in I}$ is affinely independent, then $(p_i)_{i\in I}$ is affinely independent. The converse holds
   if $f$ is injective.
1. Let $R\neq0$, let $(p_i)_{i\in I}$ be affinely independent, and for $J\subseteq I$ let $A_J$ be the affine span of $(p_i)_{i\in J}$.
   An affine combination $\sum_iw_ip_i$ is in $A_J$ if and only if $w_i=0$ for all $i\in I\setminus J$. In particular $p_i\in A_J$ if and
   only if $i\in J$, the points $p_i$ are distinct, and $A_J\cap A_{J'}=A_{J\cap J'}$ for $J,J'\subseteq I$.
:::

:::{prf:proof}
(1) Let $(u_i)_{i\in I}$ be a family of weights with the sum $0$. With $o=p_k$ in {prf:ref}`def-affine-combination` we have
$\sum_iu_ip_i=\sum_{i\neq k}u_i(p_i-p_k)$. Every family of weights $(u_i)_{i\neq k}$ occurs here, with $u_k=-\sum_{i\neq k}u_i$, and all
$u_i$ are $0$ if this holds for $i\neq k$. So the two conditions are the same.

(2) Let the family be affinely independent, and let $\sum_iw_ip_i=\sum_iw'_ip_i$. Then $\sum_i(w_i-w'_i)p_i=0$ by
{prf:ref}`prop-affine-combinations-and-affine-maps`(1), so $w_i=w'_i$ for all $i$. Conversely, let the weights be unique, and let
$\sum_iu_i=0$ and $\sum_iu_ip_i=0$. If $k\in I$, let $w_k=1$ and $w_i=0$ for $i\neq k$. By the same item,
$\sum_i(w_i+u_i)p_i=\sum_iw_ip_i$, so $u_i=0$ for all $i$. If $I=\emptyset$, there is nothing to show.

(3) A family of weights $(u_i)_{i\in J}$ becomes one on $I$ with $u_i=0$ for $i\in I\setminus J$. This gives the first statement. If
$\sum_iu_i=0$, then $\sum_iu_if(p_i)=\vec f\bigl(\sum_iu_ip_i\bigr)$ by {prf:ref}`prop-affine-combinations-and-affine-maps`(5). So
$\sum_iu_ip_i=0$ implies $\sum_iu_if(p_i)=0$, which gives the second statement. If $f$ is injective, then $\vec f$ is injective by
{prf:ref}`prop-linear-parts-of-affine-maps`(3), and the two equations are equivalent.

(4) By {prf:ref}`prop-affine-combinations-and-affine-maps`(3) the elements of $A_J$ are the affine combinations $\sum_iw'_ip_i$ with
$w'_i=0$ for $i\in I\setminus J$. The weights are unique by (2), and this gives the first statement. The weights of $p_i$ are $1$ at $i$ and
$0$ elsewhere, and $1\neq0$, so $p_i\in A_J$ if and only if $i\in J$. If $p_i=p_k$, then $p_i\in A_{\{k\}}$ and $i=k$. The last statement
follows from the first one, because the points of $A_J$ are affine combinations of the $p_i$.
:::

Two points $p$ and $q$ are affinely independent if and only if $r(q-p)=0$ implies $r=0$ for $r\in R$. Over a field this means that
$p\neq q$, but over $\mathbb{Z}/4\mathbb{Z}$ the distinct points $0$ and $2$ of $\mathbb{Z}/4\mathbb{Z}$ are affinely dependent, with the
weights $2$ and $2$. In $\mathbb{F}_2^2$ every three of the four points $0,e_1,e_2,e_1+e_2$ are affinely independent, and the four points
are affinely dependent, with all weights equal to $1$.

(sec-affine-bases)=
## Affine bases and the dimension

:::{prf:definition} Affine basis and barycentric coordinates
:label: def-affine-basis

An *affine basis* of an affine space $P$ is an affinely independent family $(p_i)_{i\in I}$ of points of $P$ whose affine span is $P$.
As $P\neq\emptyset$, the index set $I$ is not empty. So by {prf:ref}`prop-affine-combinations-and-affine-maps`(3) and
{prf:ref}`prop-criteria-for-affine-independence`(2) there is for every $p\in P$ exactly one family of weights
$(\lambda_i(p))_{i\in I}$ in $R$ with

$$
\sum_{i\in I}\lambda_i(p)=1\qquad\text{and}\qquad p=\sum_{i\in I}\lambda_i(p)p_i.
$$

The elements $\lambda_i(p)$ are the *barycentric coordinates* of $p$ with respect to the affine basis, and the maps
$\lambda_i\colon P\to R$ are its *coordinate functions*. A subset of $P$ is an affine basis if the family of its elements is one.
:::

In $R^n$ the points $0,e_1,\dots,e_n$ form an affine basis. The barycentric coordinates of $x=(x_1,\dots,x_n)$ are $1-x_1-\dots-x_n$ at $0$
and $x_i$ at $e_i$. By {prf:ref}`prop-criteria-for-affine-independence`(4), the affine span of a subfamily $(p_i)_{i\in J}$ of an
affine basis is for $R\neq0$ the set of the points $p$ with $\lambda_i(p)=0$ for all $i\in I\setminus J$.

:::{prf:proposition} Affine independence and the dimension
:label: prop-affine-independence-and-dimension

Let $P$ be an affine space over a vector space $V$ over the field $K$.

1. Let $n\geq0$ and $p_0,\dots,p_n\in P$. Then $\dim\operatorname{aff}(\{p_0,\dots,p_n\})\leq n$, and equality holds if and only if
   $(p_0,\dots,p_n)$ is affinely independent.
1. Let $A\subseteq X\subseteq P$, and let $A$ be affinely independent. There is an affinely independent set $B$ with
   $A\subseteq B\subseteq X$ and $\operatorname{aff}(B)=\operatorname{aff}(X)$. In particular $P$ has an affine basis, every affinely
   independent subset of $P$ is contained in an affine basis, and every subset of $P$ with the affine span $P$ contains one.
1. If $(p_i)_{i\in I}$ is an affine basis of $P$, then $|I|=\dim P+1$. If $\dim P=n$ is finite and $p_0,\dots,p_n\in P$, then
   $(p_0,\dots,p_n)$ is an affine basis if it is affinely independent, and also if its affine span is $P$.
1. Points of $P$ are called *collinear* if they are contained in an affine subspace of dimension at most $1$, and *coplanar* if
   they are contained in one of dimension at most $2$. Three points $p,q,s$ are collinear if and only if $(p,q,s)$ is affinely dependent, and
   four points are coplanar if and only if they form an affinely dependent family. If $p\neq q$, then $\operatorname{aff}(\{p,q\})$ is the
   only line that contains $p$ and $q$, and a point $x$ is collinear with $p$ and $q$ if and only if $x=(1-r)p+rq$ for some $r\in K$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-affine-span`(1) the direction of the affine span is generated by the $n$ vectors $p_i-p_0$ with
$i=1,\dots,n$. So its dimension is at most $n$, with equality if and only if these vectors are linearly independent. This is the condition
of {prf:ref}`prop-criteria-for-affine-independence`(1).

(2) If $X=\emptyset$, let $B=\emptyset$. Otherwise we may assume that there is a point $p\in A$, because a set with one element is affinely
independent. Let $W$ be the subspace of $V$ that is generated by the vectors $x-p$ with $x\in X$. The set $\{a-p:a\in A,\,a\neq p\}$ is
linearly independent by {prf:ref}`prop-criteria-for-affine-independence`(1). By {prf:ref}`thm-existence-of-bases` it is contained
in a basis $C$ of $W$ that consists of vectors $x-p$ with $x\in X$. Let $B=\{p\}\cup\{p+c:c\in C\}$. As $0\notin C$, the set $B$ is affinely
independent by the same proposition, and $\operatorname{aff}(B)=p+W=\operatorname{aff}(X)$ by {prf:ref}`prop-affine-span`(1). The
other statements are the cases $X=P$ and $A=\emptyset$.

(3) Let $k\in I$. By {prf:ref}`prop-criteria-for-affine-independence`(1) and {prf:ref}`prop-affine-span`(1) the vectors
$p_i-p_k$ with $i\neq k$ are distinct and form a basis of $V$, so $|I\setminus\{k\}|=\dim V$. Let $\dim P=n$ be finite. If
$(p_0,\dots,p_n)$ is affinely independent, then the direction of its affine span $S$ has the dimension $n$ by (1), so it is $V$ by
{prf:ref}`prop-dimension-of-subspaces`(3), and $S=P$. If its affine span is $P$, then it is affinely independent by (1).

(4) If a nonempty set $X$ of points is contained in an affine subspace $S$, then
$\operatorname{dir}(\operatorname{aff}(X))\subseteq\operatorname{dir}(S)$. So $X$ is contained in an affine subspace of dimension at most
$d$ if and only if $\dim\operatorname{aff}(X)\leq d$. For three points and $d=1$, and for four points and $d=2$, this holds by (1) if and
only if the points are affinely dependent. Let $p\neq q$. Then $(p,q)$ is affinely independent, so $L=\operatorname{aff}(\{p,q\})$ is a line
by (1). If $S$ is an affine subspace of dimension at most $1$ that contains $p$ and $q$, then
$\operatorname{dir}(L)\subseteq\operatorname{dir}(S)$, so the directions are equal by {prf:ref}`prop-dimension-of-subspaces`(3), and
$S=L$ by {prf:ref}`prop-affine-subspaces-and-directions`(2). By {prf:ref}`prop-affine-combinations-and-affine-maps`(3) the
points of $L$ are the points $(1-r)p+rq$ with $r\in K$.
:::

For points of a Euclidean affine space the word collinear has the same meaning in {prf:ref}`def-euclidean-lines`(3). If $\dim P=n$ is
finite, then an affinely independent family in $P$ has at most $n+1$ members. This is {prf:ref}`lem-affine-independent-card` for the
vectors $p_i-o$ with a point $o\in P$.

(sec-barycentric-coordinates)=
## Barycentric coordinates

:::{prf:theorem} Barycentric coordinates and affine maps
:label: thm-barycentric-coordinates

Let $P$ be an affine space over the module $V$.

1. Let $(p_i)_{i\in I}$ be a family of points of $P$, and let $k\in I$. The family is an affine basis of $P$ if and only if the vectors
   $p_i-p_k$ with $i\in I\setminus\{k\}$ form a basis of $V$. In this case let $v=\sum_{i\neq k}c_i(p_i-p_k)$ be a vector. The barycentric
   coordinates of $p_k+v$ are $c_i$ for $i\neq k$ and $1-\sum_{i\neq k}c_i$ for $i=k$. So $P$ has an affine basis if and only if $V$ is a
   free module.
1. Let $(p_i)_{i\in I}$ be an affine basis of $P$ with the coordinate functions $\lambda_i$. Then $\lambda_i(p_i)=1$ and
   $\lambda_i(p_j)=0$ for $j\neq i$. The maps $\lambda_i\colon P\to R$ are affine, and for every affine combination of points $q_j$ of $P$

   $$
   \lambda_i\Bigl(\sum_ju_jq_j\Bigr)=\sum_ju_j\lambda_i(q_j).
   $$
1. Let $(p_i)_{i\in I}$ be an affine basis of $P$ with the coordinate functions $\lambda_i$, and let $(q_i)_{i\in I}$ be a family of
   points of an affine space $P'$. There is exactly one affine map $f\colon P\to P'$ with $f(p_i)=q_i$ for all $i\in I$, and

   $$
   f(p)=\sum_{i\in I}\lambda_i(p)q_i\qquad(p\in P).
   $$

   The map $f$ is injective if and only if $(q_i)_{i\in I}$ is affinely independent, it is surjective if and only if the affine span of
   $(q_i)_{i\in I}$ is $P'$, and it is an affine isomorphism if and only if $(q_i)_{i\in I}$ is an affine basis of $P'$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-criteria-for-affine-independence`(1) the family is affinely independent if and only if the vectors $p_i-p_k$
are linearly independent. By {prf:ref}`prop-affine-span`(1) its affine span is $p_k+W$, where $W$ is the submodule that is generated
by these vectors, and $p_k+W=P$ if and only if $W=V$. For $w_i=c_i$ if $i\neq k$ and $w_k=1-\sum_{i\neq k}c_i$ we have
$\sum_iw_ip_i=p_k+\sum_{i\neq k}c_i(p_i-p_k)=p_k+v$. If $V$ has a basis $(b_i)_{i\in I'}$, and $p\in P$, then $p$ and the points $p+b_i$
form an affine basis.

(2) The first statement holds because the weights are unique. Let $x=\sum_ju_jq_j$ with $\sum_ju_j=1$. As
$q_j=\sum_i\lambda_i(q_j)p_i$, we have $x=\sum_i\bigl(\sum_ju_j\lambda_i(q_j)\bigr)p_i$ by
{prf:ref}`prop-affine-combinations-and-affine-maps`(2), so $\lambda_i(x)=\sum_ju_j\lambda_i(q_j)$. By item (5) of the same
proposition $\lambda_i$ is affine.

(3) Two affine maps with the given values at the points $p_i$ are equal by {prf:ref}`prop-affine-span`(4). Let $f$ be defined by the
formula. Then $f(p_i)=q_i$. Let $x=\sum_ju_jx_j$ be an affine combination of points of $P$. By (2) and
{prf:ref}`prop-affine-combinations-and-affine-maps`(2) we have

$$
f(x)=\sum_i\Bigl(\sum_ju_j\lambda_i(x_j)\Bigr)q_i=\sum_ju_jf(x_j),
$$

so $f$ is affine by item (5) of the same proposition. If $f$ is injective, then $(q_i)$ is affinely independent by
{prf:ref}`prop-criteria-for-affine-independence`(3). Conversely, let $(q_i)$ be affinely independent, and let $f(p)=f(p')$. Then
$\lambda_i(p)=\lambda_i(p')$ for all $i$ by {prf:ref}`prop-criteria-for-affine-independence`(2), so $p=p'$. By
{prf:ref}`prop-images-of-affine-subspaces`(2) the image $f(P)$ is the affine span of $(q_i)$. The last statement follows.
:::

So the affine automorphisms of $P$ act on the affine bases of $P$ with the index set $I$, and for every two of these bases exactly one
automorphism takes the first to the second. If $R$ is commutative and not the zero ring and $P$ has an affine basis with $n+1$ members, then
all its affine bases have $n+1$ members, by (1) and {prf:ref}`prop-bases-of-free-modules`(1). The affine space $\mathbb{Q}$ over the
$\mathbb{Z}$-module $\mathbb{Q}$ has no affine basis, because this module is not free.

:::{prf:theorem} Change of the affine basis, matrices, and determinants
:label: thm-matrices-of-barycentric-coordinates

Let $P$ be an affine space with an affine basis $(p_j)_{j\in J}$, where $J$ is finite, and let $\lambda(x)=(\lambda_j(x))_{j\in J}\in R^J$
be the row of the barycentric coordinates of $x\in P$. Let $(q_i)_{i\in I}$ be a finite nonempty family of points of $P$, and let $M$ be the
matrix with the entries $\lambda_j(q_i)$ and the rows $\lambda(q_i)$, for $i\in I$ and $j\in J$.

1. The sum of the entries of every row of $M$ is $1$. If $w=(w_i)_{i\in I}$ is a row in $R^I$ with $\sum_iw_i=1$, then
   $\lambda\bigl(\sum_iw_iq_i\bigr)=wM$.
1. The family $(q_i)_{i\in I}$ is affinely independent if and only if the rows of $M$ are linearly independent in the left module $R^J$.
   Its affine span is $P$ if and only if the rows of $M$ generate $R^J$. It is an affine basis if and only if there is a matrix $N$, with
   rows indexed by $J$ and columns indexed by $I$, such that $MN$ and $NM$ are unit matrices. In this case let $\mu(x)\in R^I$ be the row of
   the barycentric coordinates of $x\in P$ with respect to $(q_i)_{i\in I}$. Then

   $$
   \lambda(x)=\mu(x)M,\qquad\mu(x)=\lambda(x)N,
   $$

   and the rows of $N$ are the rows $\mu(p_j)$.
1. Let $R$ be commutative, and let $I=J=\{0,\dots,n\}$. For $x\in P$ let $M_i(x)$ be the matrix that arises from $M$ when the row
   $\lambda(q_i)$ is replaced by $\lambda(x)$. If $x=\sum_iw_iq_i$ with $\sum_iw_i=1$, then

   $$
   \det(M)w_i=\det M_i(x)\qquad(i=0,\dots,n).
   $$

   The family $(q_i)$ is an affine basis if and only if $\det M$ is a unit of $R$. If $R$ is an integral domain, then $(q_i)$ is affinely
   independent if and only if $\det M\neq0$.
1. Let $R$ be commutative, let $P=R^n$ with $n\geq0$, and let $(p_0,\dots,p_n)=(0,e_1,\dots,e_n)$. For $q_0,\dots,q_n\in R^n$ let $Q$ be
   the matrix with the rows $(1,q_{i1},\dots,q_{in})$, and let $D$ be the matrix with the $n$ rows $q_i-q_0$, where $1\leq i\leq n$. Then
   $\det M=\det Q=\det D$. So for a field $R$ the points $q_0,\dots,q_n$ are affinely independent if and only if $\det Q\neq0$.
:::

:::{prf:proof}
(1) The first statement is the equation $\sum_j\lambda_j(q_i)=1$, and the second one is {prf:ref}`thm-barycentric-coordinates`(2).

(2) Let $c$ be the column with all entries $1$ and the index set $J$. By (1) the entries of $Mc$ are all equal to $1$, so
$\sum_iw_i=(wM)c$ for every row $w\in R^I$. If $\sum_iw_i=0$, then $\sum_iw_iq_i=\sum_j(wM)_jp_j$ by
{prf:ref}`prop-affine-combinations-and-affine-maps`(2). As $(p_j)$ is affinely independent, this vector is $0$ if and only if $wM=0$.
And $wM=0$ implies $\sum_iw_i=(wM)c=0$. So $(q_i)$ is affinely independent if and only if $wM=0$ implies $w=0$.

Let the rows of $M$ generate $R^J$, and let $x\in P$. There is a row $w$ with $wM=\lambda(x)$. Then $\sum_iw_i=\lambda(x)c=1$, so
$x=\sum_iw_iq_i$ by (1), and $x$ is in the affine span of $(q_i)$. Conversely, let this affine span be $P$. Then every $p_j$ is an affine
combination of the $q_i$ by {prf:ref}`prop-affine-combinations-and-affine-maps`(3), since $I\neq\emptyset$. So by (1) the row
$\lambda(p_j)$, which has the entry $1$ at $j$ and $0$ elsewhere, is $wM$ for some $w$, and the rows of $M$ generate $R^J$.

If there is a matrix $N$ as in the statement, then $wM=0$ implies $w=wMN=0$, and every row $y\in R^J$ is $(yN)M$. So $(q_i)$ is an affine
basis. Conversely, let $(q_i)$ be an affine basis, and let $N$ be the matrix with the rows $\mu(p_j)$. By (1) we have $\lambda(x)=\mu(x)M$,
and by (1) for the two bases in the other order, $\mu(x)=\lambda(x)N$. Hence $\lambda(x)=\lambda(x)NM$ and $\mu(x)=\mu(x)MN$ for all
$x\in P$. With $x=p_j$ and $x=q_i$ we see that $NM$ and $MN$ are unit matrices. A matrix $N$ with these properties is unique.

(3) Let $x=\sum_iw_iq_i$. By (1) the column $w^{\mathsf T}$ is a solution of $M^{\mathsf T}w^{\mathsf T}=\lambda(x)^{\mathsf T}$. As a
matrix and its transpose have the same determinant ({prf:ref}`prop-determinant-transpose`), the equation is Cramer's rule
({prf:ref}`thm-cramers-rule`(1)). The other statements follow from (2) and {prf:ref}`cor-invertible-matrices`, applied to $M$ and to
$M^{\mathsf T}$.

(4) The row $\lambda(q_i)$ is $(1-q_{i1}-\dots-q_{in},q_{i1},\dots,q_{in})$. If the other columns of $M$ are added to the first one, $Q$
arises. If the first row of $Q$ is subtracted from the other rows, they become $(0,q_i-q_0)$. By
{prf:ref}`prop-determinant-rules`(1) and (3) the determinants of $M$, $Q$, and $D$ are equal. The last statement follows from (3).
:::

By (3) the coordinates with respect to an affine basis $(q_i)$ are the quotients $\mu_i(x)=\det M_i(x)/\det M$. For example, let $2$ be a
unit of the commutative ring $R$, let $(p_0,p_1,p_2)$ be an affine basis of $P$, and let $q_i$ be the affine combination of the other two
points with the weights $\frac12$ and $\frac12$. Then

$$
M=\frac12\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix},\qquad\det M=\frac14,\qquad
N=\begin{pmatrix}-1&1&1\\1&-1&1\\1&1&-1\end{pmatrix}.
$$

So $(q_0,q_1,q_2)$ is an affine basis, and $\mu_0(x)=-\lambda_0(x)+\lambda_1(x)+\lambda_2(x)$. Over $\mathbb{Z}$ the points $0$ and $2$ of
$\mathbb{Z}$ are affinely independent, but they are not an affine basis, since the determinant is $2$.

(sec-simplices-in-affine-spaces)=
## Simplices

:::{prf:definition} Simplices and their faces
:label: def-simplices-in-affine-spaces

Let $P$ be an affine space, and let $n\geq0$. An *$n$-simplex* in $P$ is an affinely independent family $(p_0,\dots,p_n)$ of points of
$P$, its *vertices*. For a subset $J$ of $\{0,\dots,n\}$ with $m+1\geq1$ elements the family $(p_j)_{j\in J}$, numbered in the order
of the indices, is an $m$-simplex by {prf:ref}`prop-criteria-for-affine-independence`(3). It is a *face* of the simplex. If
$n\geq1$, the face with all vertices except $p_i$ is the face *opposite* $p_i$.

If $R=K$ is an ordered field, the *closed simplex* with the vertices $p_0,\dots,p_n$ is the set

$$
[p_0,\dots,p_n]=\Bigl\{\sum_{i=0}^nw_ip_i:w_i\in K,\ \sum_{i=0}^nw_i=1,\ w_i\geq0\text{ for all }i\Bigr\},
$$

and the *open simplex* $[p_0,\dots,p_n]^\circ$ is the set of the points $\sum_iw_ip_i$ with $\sum_iw_i=1$ and $w_i>0$ for all $i$.
:::

In Euclidean affine spaces and for $n\geq1$ these are the simplices of {prf:ref}`def-euclidean-simplex`, and the face opposite a
vertex is the facet opposite it. For $n=1$ the closed simplex is the segment $\{p_0+t(p_1-p_0):0\leq t\leq1\}$ and the open simplex is the
segment without its endpoints. For $n=0$ both are equal to $\{p_0\}$.

:::{prf:proposition} Closed and open simplices
:label: prop-closed-and-open-simplices

Let $K$ be an ordered field, let $P$ be an affine space over a vector space over $K$, and let $(p_0,\dots,p_n)$ be an $n$-simplex in $P$.

1. Every point $x=\sum_iw_ip_i$ of $[p_0,\dots,p_n]$ is in the open simplex of exactly one face, the one with the vertices $p_i$ for
   which $w_i\neq0$. Let $n\geq1$. Then $x$ is in the closed simplex of the face opposite $p_i$ if and only if $w_i=0$. So the set of the
   points of $[p_0,\dots,p_n]$ that are not in $[p_0,\dots,p_n]^\circ$ is the union of the closed simplices of the faces opposite the
   vertices.
1. Let $f\colon P\to P'$ be an affine map to an affine space $P'$ such that $(f(p_0),\dots,f(p_n))$ is affinely independent, for example
   an injective affine map. Then $f$ maps $[p_0,\dots,p_n]$ bijectively to $[f(p_0),\dots,f(p_n)]$ and $[p_0,\dots,p_n]^\circ$ bijectively to
   $[f(p_0),\dots,f(p_n)]^\circ$.
1. If $P$ is a vector space over $K$, then $[p_0,\dots,p_n]$ is the convex hull $\operatorname{conv}_K(\{p_0,\dots,p_n\})$.
1. Let $\dim P=n$, so that $(p_0,\dots,p_n)$ is an affine basis of $P$, with the coordinate functions $\lambda_0,\dots,\lambda_n$. For
   signs $\varepsilon_0,\dots,\varepsilon_n\in\{1,-1\}$ there is a point $x\in P$ with $\varepsilon_i\lambda_i(x)>0$ for all $i$ if and only
   if the $\varepsilon_i$ are not all $-1$. So the signs of the coordinates divide the set of the points $x$ with $\lambda_i(x)\neq0$ for
   all $i$ into $2^{n+1}-1$ nonempty disjoint sets. One of them is $[p_0,\dots,p_n]^\circ$, where all coordinates are positive.
:::

:::{prf:proof}
By {prf:ref}`prop-criteria-for-affine-independence`(2) the weights $w_i$ of a point $x=\sum_iw_ip_i$ are unique.

(1) Let $J$ be the set of the $i$ with $w_i\neq0$. It is not empty, because the sum of the $w_i$ is $1$. So $x$ is in the open simplex of
the face with the vertices $p_i$ for $i\in J$. If $x$ is in the open simplex of the face with the vertices $p_i$ for $i\in J'$, then $w_i>0$
for $i\in J'$ and $w_i=0$ for the other $i$, so $J'=J$. Let $n\geq1$. The points of the closed simplex of the face opposite $p_i$ are the
affine combinations with $w_i=0$ and $w_j\geq0$ for $j\neq i$. The point $x$ is not in the open simplex if and only if $w_i=0$ for some $i$.

(2) By {prf:ref}`prop-affine-combinations-and-affine-maps`(5) we have $f(x)=\sum_iw_if(p_i)$. The weights are unique for both
families. If $f$ is injective, then the points $f(p_i)$ are affinely independent by
{prf:ref}`prop-criteria-for-affine-independence`(3).

(3) The points of the closed simplex are convex combinations of $p_0,\dots,p_n$, so they are in the convex hull by
{prf:ref}`thm-convex-hull-combinations`. By the same theorem a point of the convex hull is a sum $\sum_{t\in T}v_tz_t$ with a finite set
$T$, points $z_t\in\{p_0,\dots,p_n\}$, and convex weights $v_t$. Let $w_i$ be the sum of the $v_t$ with $z_t=p_i$. As the $p_i$ are
distinct, the point is $\sum_iw_ip_i$, and $w_i\geq0$ and $\sum_iw_i=1$.

(4) By {prf:ref}`prop-affine-independence-and-dimension`(3) the family is an affine basis. As $\sum_i\lambda_i(x)=1$, the coordinates
of $x$ are not all negative. Let $\varepsilon_k=1$. Let $w_i=\frac{\varepsilon_i}{n+1}$ for $i\neq k$ and $w_k=1-\sum_{i\neq k}w_i$. Then
$w_k\geq1-\frac n{n+1}>0$, so $x=\sum_iw_ip_i$ has the property. There are $2^{n+1}-1$ families of signs that are not all $-1$.
:::

For $n=1$ the two points divide the line into three parts. For $n=2$ the three lines through two of the vertices divide the plane into seven
parts, and for $n=3$ the four planes through three of the vertices divide the space into fifteen parts, one of which is the open simplex.

% history

The barycentric calculus is the subject of a book of Möbius from 1827. He starts from points with coefficients, which may be negative, and
proves that finitely many points whose coefficients do not have the sum $0$ have exactly one barycentre. He characterises it by parallel
lines through the points: if they are cut by any plane, then the sum of the products of the coefficients and the segments on the lines is
the product of the sum of the coefficients and the segment for the barycentre (Section 8, pp. 9–11 of {cite}`Moebius1827`). If the sum of the
coefficients is $0$, he obtains a direction instead of a point, apart from an exceptional case
(Sections 9 and 10, pp. 11–13 of {cite}`Moebius1827`). It is the direction of the vector in {prf:ref}`def-affine-combination`(2), which
is $0$ in the exceptional case. He combines the equations of several systems of points with coefficients
(Section 12, pp. 14–15 of {cite}`Moebius1827`), and he shows that a relation between three points that are not on a line, or between four points
that are not in a plane, has only the coefficients $0$ (Section 27, pp. 30–31 of {cite}`Moebius1827`).

Möbius then determines the position of a point by the ratios of its coefficients with respect to two, three, or four fixed points, which he
calls fundamental points (Sections 28–33, pp. 32–38 of {cite}`Moebius1827`). For him the coefficients are the coordinates only up to a common
factor. In the plane they are to each other as the areas of the triangles that the point forms with two of the fundamental points, and in
the space as the volumes of pyramids, all with signs (Sections 23 and 25, pp. 26–29 of {cite}`Moebius1827`). This corresponds to the quotients
of determinants in {prf:ref}`thm-matrices-of-barycentric-coordinates`(3). He also finds the equation between the coefficients of three
points of a plane that holds if the points are on a line (Section 43, p. 51 of {cite}`Moebius1827`). It says that the determinant of the
coefficients is $0$, as in the last statement of {prf:ref}`thm-matrices-of-barycentric-coordinates`(3). By the signs and the absolute
values of the coefficients he distinguishes the three parts of a line, the seven parts of the plane, and the fifteen parts of the space
(Sections 30, 32, and 34, pp. 33–42 of {cite}`Moebius1827`). He changes the fundamental points by substitution, with the midpoints of the
sides of a triangle as the example (Sections 35 and 36, pp. 42–43 of {cite}`Moebius1827`).

In 1844 Grassmann showed that a sum of multiples of the vectors from a point $\varrho$ to given points does not depend on $\varrho$ if the
sum of the coefficients is $0$ (Section 94, pp. 131–133 of {cite}`Grassmann1844`). For him the sum of the multiples of the points is then a
vector, and otherwise it is a multiple of a point, which he determines with an arbitrary point $\varrho$
(Sections 98 and 99, pp. 137–139 of {cite}`Grassmann1844`), as in {prf:ref}`def-affine-combination`. He remarks that Möbius does not
have the sum as one quantity if the coefficients have the sum $0$ (Section 104, p. 146 of {cite}`Grassmann1844`). In 1862 he computed in the
same way with the points of the space (No. 222, pp. 146–147 of {cite}`Grassmann1862`).

In a book of Gallier from 1999 affine combinations, affine independence, affine frames, and barycentric coordinates are treated for real
vector spaces, and affine subspaces and affine maps are defined by affine combinations
(Sections 2.4–2.7, pp. 22–43 of {cite}`Gallier1999`). An exercise there decides by the determinant of the barycentric coordinates whether
three points are collinear or four points are coplanar (Section 2.10, Problem 4, p. 49 of {cite}`Gallier1999`). The book is cited here by the
pages of the electronic version of the author. The same subject is treated in the manuscript of Gallier and Quaintance, which has not been
refereed (Sections 24.4–24.7, pp. 818–843 of {cite}`GallierQuaintance2026`). In a problem they describe affine independence and affine maps
in $\mathbb{R}^n$ by vectors with an additional coordinate $1$ (Problem 6.11, pp. 215–217 of {cite}`GallierQuaintance2026`). Loomis and
Sternberg have the definition of affine independence by sums with the coefficient sum $0$, and several properties of affine spans, in
exercises (Chapter 1, Exercise 4.14, p. 56, and Chapter 2, Exercises 2.14–2.18, pp. 80–81 of {cite}`LoomisSternberg1990`). Boyd and
Vandenberghe define the simplex with affinely independent vertices in $\mathbb{R}^n$ as their convex hull
(Section 2.2.4, pp. 32–33 of {cite}`BoydVandenberghe2004`).

% formalisation-note

Mathlib has affine combinations in `Mathlib/LinearAlgebra/AffineSpace/Combination.lean`, affinely independent families in
`Mathlib/LinearAlgebra/AffineSpace/Independent.lean`, collinear and coplanar points in
`Mathlib/LinearAlgebra/AffineSpace/FiniteDimensional.lean`, and simplices in
`Mathlib/LinearAlgebra/AffineSpace/Simplex/Basic.lean`, all by Joseph Myers. Affine bases with their coordinates and matrices are
in `Mathlib/LinearAlgebra/AffineSpace/Basis.lean` and `Mathlib/LinearAlgebra/AffineSpace/Matrix.lean`, by Oliver Nash.
The definitions are for modules over any ring, as on this page. An affine combination there has weights on a finite set of indices, and it
is defined for all weights with the help of an arbitrarily chosen point; most lemmas assume that the sum of the weights is $1$. Collinear
and coplanar sets are defined by the dimension of the space that is generated by the differences. The interior of a simplex consists of the
affine combinations with weights strictly between $0$ and $1$, so that a simplex with one vertex has an empty interior, while the open
simplex of this page is then the vertex. The rule for determinants when one point is replaced, the isomorphism between two affine bases, and
the description of the affine span of a part of an affine basis by vanishing coordinates are in the files `Matrix.lean` and
`Basis.lean` in the folder `TauCeti/LinearAlgebra/AffineSpace` (by the Tau Ceti contributors).
