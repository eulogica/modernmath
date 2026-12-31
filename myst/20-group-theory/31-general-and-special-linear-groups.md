(sec-general-and-special-linear-groups)=
# General and special linear groups

The general linear group of a module consists of its invertible linear maps, the special linear group consists of those with
determinant $1$, and the projective linear groups are the quotients of these groups by the scalar multiples of the identity.

For example, the columns of an invertible matrix of size $2$ over the field with two elements are two different nonzero vectors. There
are three nonzero vectors, so there are $3\cdot2=6$ such matrices, and they permute the three vectors in all six ways. The same count of
columns gives the orders of the general linear groups over all finite fields. Over an arbitrary commutative ring the determinant splits
an invertible matrix into a matrix of determinant $1$ and a unit. How the matrices of determinant $1$ lie among all matrices modulo the
scalars depends on the $n$-th powers and the $n$-th roots of unity in the ring.

This page contains the definition of the groups ({prf:ref}`def-general-and-special-linear-group`) and their dependence on bases and
on the ring ({prf:ref}`prop-linear-groups-bases-and-homomorphisms`); their centres ({prf:ref}`thm-centres-of-linear-groups`) and
the exact sequence of the determinant ({prf:ref}`thm-determinant-exact-sequence`); the isomorphisms between the algebras of
endomorphisms of two vector spaces ({prf:ref}`thm-isomorphisms-of-endomorphism-algebras`); the projective groups
({prf:ref}`def-projective-linear-groups`) and the comparison of $\operatorname{PSL}_n$ and $\operatorname{PGL}_n$
({prf:ref}`thm-projective-special-in-projective-general`); the orders of the groups over finite fields
({prf:ref}`thm-orders-of-linear-groups`), with examples ({prf:ref}`ex-small-linear-groups`); and polynomial identities that need to be
checked only for invertible matrices ({prf:ref}`prop-polynomial-identities-on-invertible-matrices`).

**Conventions.** Rings have a unit element, the letters $R$ and $S$ denote commutative rings, and $R^\times$ is the group of the
units of $R$. The ring $\{0\}$ is allowed. The letter $K$ denotes a field, and $n\geq0$ is an integer. The elements of $R^n$ are columns,
and matrices act on them from the left, so that the product of matrices corresponds to the composition of maps. The unit matrix is $1_n$.
The matrix of a linear map is that of {prf:ref}`def-matrix-of-a-linear-map`.

(sec-linear-groups-definitions)=
## The groups

:::{prf:definition} General and special linear groups
:label: def-general-and-special-linear-group

Let $R$ be a commutative ring, let $M$ be an $R$-module, and let $n\geq0$ be an integer.

1. The *general linear group* $\operatorname{GL}(M)$ is the group of the bijective linear maps from $M$ to $M$ with the
   composition as multiplication. In other words, it is the group of the units of the ring $\operatorname{End}_R(M)$. The general linear
   group $\operatorname{GL}_n(R)$ is the group of the units of the ring $M_n(R)$. It consists of the matrices $A\in M_n(R)$ for which
   $\det A$ is a unit of $R$.
1. The *special linear group* $\operatorname{SL}_n(R)$ is the subgroup of the matrices $A\in\operatorname{GL}_n(R)$ with
   $\det A=1$. If $M$ has a finite basis, then $\operatorname{SL}(M)$ is the subgroup of the maps $f\in\operatorname{GL}(M)$ with
   $\det f=1$.
1. For $u\in R^\times$ the map $u\,\mathrm{id}_M\in\operatorname{GL}(M)$ and the matrix $u1_n\in\operatorname{GL}_n(R)$ are called
   *scalar*. The scalar maps and the scalar matrices form subgroups.
1. For $n\geq1$ the group $\mu_n(R)=\{u\in R^\times:u^n=1\}$ is the group of the *$n$-th roots of unity* in $R$.
:::

For $n=0$ the ring $M_0(R)$ has one element, whose determinant is $1$, so $\operatorname{GL}_0(R)$ and $\operatorname{SL}_0(R)$ are
trivial. For $n=1$ we have $\operatorname{GL}_1(R)=R^\times$ and $\operatorname{SL}_1(R)=\{1\}$. If $R=\{0\}$, all these groups are
trivial. For a module $M$ without a finite basis this page does not define the determinant of an endomorphism, and it does not define
$\operatorname{SL}(M)$. If $R$ is a topological ring, then the groups of matrices carry the topologies of
{prf:ref}`def-matrix-groups`.

:::{prf:proposition} Bases and ring homomorphisms
:label: prop-linear-groups-bases-and-homomorphisms

Let $R$ be a commutative ring, let $M$ be an $R$-module, and let $n\geq0$.

1. If $t\colon M\to N$ is an isomorphism of $R$-modules, then $f\mapsto tft^{-1}$ is an isomorphism from $\operatorname{GL}(M)$ to
   $\operatorname{GL}(N)$. It takes $u\,\mathrm{id}_M$ to $u\,\mathrm{id}_N$ for $u\in R^\times$. If $M$ has a finite basis, it takes
   $\operatorname{SL}(M)$ onto $\operatorname{SL}(N)$.
1. If $b=(b_1,\dots,b_n)$ is a basis of $M$, then $f\mapsto[f]_b^b$ is an isomorphism from $\operatorname{GL}(M)$ to
   $\operatorname{GL}_n(R)$. It takes $\operatorname{SL}(M)$ onto $\operatorname{SL}_n(R)$ and $u\,\mathrm{id}_M$ to $u1_n$ for
   $u\in R^\times$. For another basis $b'$ with $n$ elements we have $[f]_{b'}^{b'}=P^{-1}[f]_b^bP$, where $P=[\mathrm{id}_M]_{b'}^b$ does
   not depend on $f$.
1. Let $\varphi\colon R\to S$ be a homomorphism of commutative rings, and for a matrix $A$ over $R$ let $\varphi(A)$ be the matrix
   whose entries are the images of the entries of $A$. Then $A\mapsto\varphi(A)$ is a homomorphism from $\operatorname{GL}_n(R)$ to
   $\operatorname{GL}_n(S)$. It satisfies $\det\varphi(A)=\varphi(\det A)$ and $\varphi(u1_n)=\varphi(u)1_n$ for $u\in R^\times$, and it
   takes $\operatorname{SL}_n(R)$ into $\operatorname{SL}_n(S)$. The identity of $R$ gives the identity of $\operatorname{GL}_n(R)$, and a
   composition of ring homomorphisms gives the composition of the homomorphisms of groups. If $\varphi$ is injective, then the homomorphism
   of groups is injective. If $\varphi$ is surjective, the homomorphism of groups need not be surjective: for $n\geq1$ the homomorphism
   from $\operatorname{GL}_n(\mathbb{Z})$ to $\operatorname{GL}_n(\mathbb{Z}/5\mathbb{Z})$ is not surjective.
1. If $R$ is the product of a family $(R_i)_{i\in I}$ of commutative rings, then the projections $R\to R_i$ give isomorphisms from
   $\operatorname{GL}_n(R)$ to $\prod_{i\in I}\operatorname{GL}_n(R_i)$ and from $\operatorname{SL}_n(R)$ to
   $\prod_{i\in I}\operatorname{SL}_n(R_i)$.
:::

:::{prf:proof}
(1) The map is multiplicative, and its inverse is $g\mapsto t^{-1}gt$. Since $t$ is linear, $t(u\,\mathrm{id}_M)t^{-1}=u\,\mathrm{id}_N$. By
{prf:ref}`prop-determinant-endomorphism`(1) we have $\det(tft^{-1})=\det f$ if $M$ has a finite basis.

(2) By {prf:ref}`thm-matrices-and-linear-maps`(4) the map $f\mapsto[f]_b^b$ is an isomorphism of algebras from
$\operatorname{End}_R(M)$ to $M_n(R)$. So it restricts to an isomorphism of the groups of units, and it takes $u\,\mathrm{id}_M$ to
$u1_n$. By {prf:ref}`def-determinant-endomorphism` $\det f=\det[f]_b^b$. The last statement is
{prf:ref}`prop-change-of-basis`(2).

(3) The entries of a product of matrices are sums of products of entries. So $A\mapsto\varphi(A)$ is a homomorphism of rings from $M_n(R)$
to $M_n(S)$, and it takes units to units. The formula for the determinant is {prf:ref}`prop-determinant-rules`(2). The statements
on the scalar matrices, the identity, compositions, and injective homomorphisms follow from the definition of $\varphi(A)$. The
determinant of an element of $\operatorname{GL}_n(\mathbb{Z})$ is $1$ or $-1$. So the diagonal matrix with the diagonal entries
$1,\dots,1,2$ over $\mathbb{Z}/5\mathbb{Z}$, whose determinant is $2$, is not in the image.

(4) The projections give an isomorphism of rings from $M_n(R)$ to $\prod_{i\in I}M_n(R_i)$, and an element of a product of rings is a unit
if and only if all its components are units. By (3) the components of $\det A$ are the determinants of the images of $A$. So $\det A=1$ if
and only if all these determinants are $1$.
:::

Some surjective ring homomorphisms do give surjective homomorphisms of special linear groups. An example is
{prf:ref}`prop-bianchi-congruence-index`, which also gives the order of $\operatorname{SL}_2$ over certain finite rings.
For the reduction of integral matrices of determinant $1$ modulo $m$ see also {prf:ref}`thm-reduction-special-linear`.

(sec-scalars-and-determinants)=
## Scalars and determinants

:::{prf:theorem} Centres of the general and special linear groups
:label: thm-centres-of-linear-groups

Let $R$ be a commutative ring.

1. Let $M$ be a free $R$-module with a finite or infinite basis. A linear map $f\colon M\to M$ commutes with every element of
   $\operatorname{GL}(M)$ if and only if $f=c\,\mathrm{id}_M$ for some $c\in R$. So the centre of the ring $\operatorname{End}_R(M)$ is
   $\{c\,\mathrm{id}_M:c\in R\}$, and the centre of $\operatorname{GL}(M)$ is the group $\{u\,\mathrm{id}_M:u\in R^\times\}$ of the scalar
   maps. If $M\neq0$, then $u\mapsto u\,\mathrm{id}_M$ is an isomorphism from $R^\times$ to this centre.
1. Let $n\geq1$. The centre of $\operatorname{GL}_n(R)$ is $\{u1_n:u\in R^\times\}$, and the centre of $\operatorname{SL}_n(R)$ is
   $\{u1_n:u\in\mu_n(R)\}$. The maps $u\mapsto u1_n$ are isomorphisms from $R^\times$ and from $\mu_n(R)$ to these centres.
1. Let $n\geq1$. If $R$ is an integral domain, then $\mu_n(R)$ is a finite cyclic group, and its order divides $n$. If $R$ is a finite
   field with $q$ elements, then the order of $\mu_n(R)$ is the greatest common divisor of $n$ and $q-1$.
1. Let $n\geq1$. If $R$ is the product of a family $(R_i)_{i\in I}$ of commutative rings, then $\mu_n(R)=\prod_{i\in I}\mu_n(R_i)$. For
   example $\mu_2(\mathbb{Z}\times\mathbb{Z})$ has the four elements $(\pm1,\pm1)$. Also $\mu_2(\mathbb{Z}/8\mathbb{Z})$ has four elements,
   the classes of $1$, $3$, $5$, and $7$. So the centres of $\operatorname{SL}_2(\mathbb{Z}\times\mathbb{Z})$ and
   $\operatorname{SL}_2(\mathbb{Z}/8\mathbb{Z})$ have order $4$, and they are not cyclic.
1. In (1) the hypothesis that $M$ is free cannot be omitted. The linear maps of the $\mathbb{Z}$-module $\mathbb{Q}$ are the
   multiplications by rational numbers. They commute with each other, but only the multiplications by integers have the form
   $c\,\mathrm{id}$ with $c\in\mathbb{Z}$. For the $\mathbb{Z}$-module $M=\mathbb{Z}/5\mathbb{Z}$, which has one generator, the group
   $\operatorname{GL}(M)$ is cyclic of order $4$, so it is its own centre, but only two of its elements are scalar.
:::

:::{prf:proof}
(1) The maps $c\,\mathrm{id}_M$ commute with all linear maps. Conversely let $f$ commute with every element of $\operatorname{GL}(M)$, and
let $(b_i)_{i\in I}$ be a basis of $M$. If $I$ is empty, then $M=0$ and $f=\mathrm{id}_M$. If $I=\{i\}$, then $f(b_i)=cb_i$ for some $c\in
R$, and $f=c\,\mathrm{id}_M$. Let $I$ have at least two elements, and for $j\in I$ let $b_j^*\colon M\to R$ be the linear map that takes
an element of $M$ to its coordinate at $b_j$. Let $i\neq j$. The map $x\mapsto x+b_j^*(x)b_i$ is in $\operatorname{GL}(M)$, because
$x\mapsto x-b_j^*(x)b_i$ is its inverse. Since $f$ commutes with it, $b_j^*(x)f(b_i)=b_j^*(f(x))b_i$ for every $x\in M$. For $x=b_j$ this
gives

$$
f(b_i)=c_jb_i\quad\text{with }c_j=b_j^*(f(b_j)).
$$

If we apply $b_i^*$, we get $c_i=c_jb_i^*(b_i)=c_j$. So all $c_j$ are equal to one element $c$, and $f(b_i)=cb_i$ for every $i\in I$. Hence
$f=c\,\mathrm{id}_M$.

An element of the centre of $\operatorname{End}_R(M)$ commutes with every element of $\operatorname{GL}(M)$, so it has this form. If
$M=0$, then $\operatorname{GL}(M)=\{\mathrm{id}_M\}$. Let $M\neq0$. Then the basis has an element $b_i$, and $R\neq0$. If
$c\,\mathrm{id}_M$ is bijective, then $b_i=cx$ for some $x\in M$, and $1=c\,b_i^*(x)$. So $c$ is a unit. If
$u\,\mathrm{id}_M=v\,\mathrm{id}_M$, then $ub_i=vb_i$ and $u=v$.

(2) By {prf:ref}`prop-commuting-with-transvections` the centres consist of the matrices $c1_n$ with $c\in R$ that the groups
contain. By {prf:ref}`prop-determinant-rules`(1) $\det(c1_n)=c^n$. Since $n\geq1$, this is a unit if and only if $c$ is a unit, and
it is $1$ if and only if $c\in\mu_n(R)$. The entries of $u1_n$ determine $u$.

(3) Let $R$ be an integral domain with the field of fractions $L$. The elements of $\mu_n(R)$ are zeros of the polynomial $X^n-1$, which
has at most $n$ zeros in $L$. So $\mu_n(R)$ is a finite subgroup of $L^\times$, and it is cyclic by
{prf:ref}`thm-finite-multiplicative-subgroups`. The order of a generator $u$ divides $n$, because $u^n=1$. Now let $R$ be a field with
$q$ elements, let $d$ be the greatest common divisor of $n$ and $q-1$, and let $g$ be a generator of the cyclic group $R^\times$ of order
$q-1$. For an integer $k$ we have $g^{kn}=1$ if and only if $q-1$ divides $kn$, that is, if and only if $(q-1)/d$ divides $k$. This holds
for $d$ of the classes of integers $k$ modulo $q-1$.

(4) The first statement holds because $u^n=1$ can be checked in the components. The squares of $1$, $3$, $5$, and $7$ are $1$ modulo $8$.
The rest follows from (2), since all elements of the groups $\mu_2(\mathbb{Z}\times\mathbb{Z})$ and $\mu_2(\mathbb{Z}/8\mathbb{Z})$ have
the square $1$.

(5) If $f\colon\mathbb{Q}\to\mathbb{Q}$ is additive and $m\neq0$ is an integer, then $mf(x/m)=f(x)$. So $f(rx)=rf(x)$ for every rational
number $r$, and $f(x)=f(1)x$. A linear map from $\mathbb{Z}/5\mathbb{Z}$ to itself is also the multiplication by the image of $1$. So
$\operatorname{GL}(M)$ is isomorphic to $(\mathbb{Z}/5\mathbb{Z})^\times$, which is cyclic of order $4$. The units of $\mathbb{Z}$ are $1$
and $-1$.
:::

:::{prf:theorem} Exact sequence of the determinant
:label: thm-determinant-exact-sequence

Let $R$ be a commutative ring, and let $n\geq1$. For $u\in R^\times$ let $D_n(u)\in M_n(R)$ be the diagonal matrix with the diagonal entries
$1,\dots,1,u$.

1. The determinant is a surjective homomorphism from $\operatorname{GL}_n(R)$ to $R^\times$ with the kernel $\operatorname{SL}_n(R)$. In
   other words, the sequence

   $$
   1\longrightarrow\operatorname{SL}_n(R)\longrightarrow\operatorname{GL}_n(R)\overset{\det}{\longrightarrow}R^\times\longrightarrow1
   $$

   is exact. The map $u\mapsto D_n(u)$ is an injective homomorphism from $R^\times$ to $\operatorname{GL}_n(R)$ with $\det D_n(u)=u$. Every
   $A\in\operatorname{GL}_n(R)$ has a unique decomposition $A=S\,D_n(u)$ with $S\in\operatorname{SL}_n(R)$ and $u\in R^\times$, and in it
   $u=\det A$. So $\operatorname{GL}_n(R)$ is the semidirect product of its normal subgroup $\operatorname{SL}_n(R)$ and the subgroup
   $\{D_n(u):u\in R^\times\}$.
1. The map $(S,u)\mapsto uS$ is a homomorphism from $\operatorname{SL}_n(R)\times R^\times$ to $\operatorname{GL}_n(R)$. Its kernel
   consists of the pairs $(u^{-1}1_n,u)$ with $u\in\mu_n(R)$. Its image consists of the matrices $A$ for which $\det A$ is the $n$-th power
   of a unit of $R$.
1. The group $\operatorname{GL}_n(R)$ is the direct product of its subgroups $\operatorname{SL}_n(R)$ and $\{u1_n:u\in R^\times\}$ if
   and only if the map $u\mapsto u^n$ from $R^\times$ to $R^\times$ is bijective. For a field with $q$ elements this holds if and only if
   $n$ and $q-1$ are coprime, and for $R=\mathbb{R}$ if and only if $n$ is odd.
1. There is no determinant for vector spaces $V$ of infinite dimension over $K$, in the following sense. Let $V=Kv\oplus H$ with
   $v\neq0$, let $u\in K^\times$, and let $d\in\operatorname{GL}(V)$ be the map with $d(v)=uv$ and $d(h)=h$ for $h\in H$. If $V$ has finite
   dimension, then $\det d=u$. If $V$ has infinite dimension, then every homomorphism from $\operatorname{GL}(V)$ to a commutative group
   takes $d$ to the unit element.
:::

:::{prf:proof}
(1) The determinant is multiplicative by {prf:ref}`thm-determinant-product`, and $\det D_n(u)=u$ by
{prf:ref}`prop-determinant-rules`(4). So it is a surjective homomorphism, and its kernel is $\operatorname{SL}_n(R)$ by definition.
We have $D_n(u)D_n(v)=D_n(uv)$. If $A=S\,D_n(u)$ with $\det S=1$, then $u=\det A$ and $S=A\,D_n(u)^{-1}$. Conversely, for $u=\det A$ this
matrix $S$ has the determinant $1$. The kernel $\operatorname{SL}_n(R)$ is normal, and the existence and the uniqueness of the
decomposition say that $\operatorname{GL}_n(R)$ is the semidirect product.

(2) The map is a homomorphism because scalar matrices commute with all matrices. We have $uS=1_n$ if and only if $S=u^{-1}1_n$, and
$\det(u^{-1}1_n)=u^{-n}$ is $1$ if and only if $u\in\mu_n(R)$. Moreover $\det(uS)=u^n$. Conversely, if $\det A=u^n$ with $u\in R^\times$,
then $u^{-1}A\in\operatorname{SL}_n(R)$ and $A=u(u^{-1}A)$.

(3) The elements of the two subgroups commute with each other. So $\operatorname{GL}_n(R)$ is their direct product if and only if they
generate it and their intersection is trivial. By (2) and (1) the first condition holds if and only if every unit of $R$ is the $n$-th
power of a unit. The intersection is $\{u1_n:u\in\mu_n(R)\}$, so it is trivial if and only if $u\mapsto u^n$ is injective on $R^\times$.
If $R$ is a field with $q$ elements, then $R^\times$ is finite, and the map is bijective if and only if it is injective. By
{prf:ref}`thm-centres-of-linear-groups`(3) this holds if and only if $n$ and $q-1$ are coprime. For $R=\mathbb{R}$ the map $x\mapsto
x^n$ on $\mathbb{R}^\times$ is bijective if $n$ is odd, and if $n$ is even it takes $1$ and $-1$ to $1$.

(4) Together with $v$ a basis of $H$ is a basis $B$ of $V$. If $B$ is finite, then the matrix of $d$ with respect to $B$ is diagonal with
one diagonal entry $u$ and the others $1$, so $\det d=u$. Let $B$ be infinite. Choose different elements $e_i\in B$ for $i\in\mathbb{Z}$
with $e_0=v$. Let $s$ be the linear map with $s(e_i)=e_{i+1}$ for every $i$, and let $h$ be the linear map with $h(e_i)=ue_i$ for $i\geq0$
and $h(e_i)=e_i$ for $i<0$; both maps fix the other elements of $B$. They are in $\operatorname{GL}(V)$ by
{prf:ref}`prop-linear-maps-on-a-basis`. The map $shs^{-1}$ takes $e_i$ to $ue_i$ for $i\geq1$ and to $e_i$ for $i\leq0$, and it
fixes the other elements of $B$. So $h(shs^{-1})^{-1}$ takes $e_0$ to $ue_0$ and fixes all other elements of $B$, that is,

$$
d=hsh^{-1}s^{-1}.
$$

A homomorphism to a commutative group takes every commutator to the unit element.
:::

By {prf:ref}`prop-linear-groups-bases-and-homomorphisms`(2) items (1) to (3) also hold for the groups $\operatorname{GL}(M)$ and
$\operatorname{SL}(M)$ of a module $M$ with a basis of $n\geq1$ elements. For $n=0$ the determinant is a homomorphism from the trivial
group to $R^\times$, so it is surjective only if $R^\times$ is trivial. Over a field, $\operatorname{SL}_n(K)$ is generated by
transvections ({prf:ref}`thm-special-linear-group-transvections`).

(sec-isomorphisms-of-endomorphism-algebras)=
## Isomorphisms of algebras of endomorphisms

:::{prf:theorem} Isomorphisms between algebras of endomorphisms
:label: thm-isomorphisms-of-endomorphism-algebras

Let $V$ and $W$ be vector spaces of finite or infinite dimension over the field $K$.

1. For every isomorphism of $K$-algebras $\Phi\colon\operatorname{End}_K(V)\to\operatorname{End}_K(W)$ there is an isomorphism of vector
   spaces $T\colon V\to W$ with

   $$
   \Phi(A)=TAT^{-1}\qquad\text{for all }A\in\operatorname{End}_K(V).
   $$

   If $T'\colon V\to W$ is another isomorphism of vector spaces, then it gives the same $\Phi$ if and only if $T'=cT$ for some $c\in
   K^\times$.
1. The map that takes $T\in\operatorname{GL}(V)$ to the automorphism $A\mapsto TAT^{-1}$ of the $K$-algebra $\operatorname{End}_K(V)$
   is a surjective homomorphism from $\operatorname{GL}(V)$ to the group of the automorphisms of the $K$-algebra $\operatorname{End}_K(V)$.
   Its kernel is the group $\{u\,\mathrm{id}_V:u\in K^\times\}$.
1. It is necessary to suppose that $\Phi$ is $K$-linear. For $n\geq1$ the complex conjugation of the entries is an automorphism of the
   ring $M_n(\mathbb{C})$ that is not of the form $A\mapsto TAT^{-1}$ with $T\in\operatorname{GL}_n(\mathbb{C})$.
:::

:::{prf:proof}
(1) If $V=0$, then $\operatorname{End}_K(W)$ is the ring $\{0\}$, so $W=0$ and $T=0$ is an isomorphism. Let $V\neq0$. Choose $w\in V$ with
$w\neq0$ and a linear map $\varphi\colon V\to K$ with $\varphi(w)=1$. For $x\in V$ let $E_x\in\operatorname{End}_K(V)$ be the map
$y\mapsto\varphi(y)x$. The map $x\mapsto E_x$ is linear, and $AE_x=E_{Ax}$ for every $A\in\operatorname{End}_K(V)$. Since $E_w(w)=w\neq0$,
we have $\Phi(E_w)\neq0$. So there is $z\in W$ with $\Phi(E_w)z\neq0$. Let

$$
T\colon V\to W,\qquad Tx=\Phi(E_x)z.
$$

Then $T$ is linear, $Tw\neq0$, and

$$
T(Ax)=\Phi(E_{Ax})z=\Phi(A)\Phi(E_x)z=\Phi(A)(Tx)\qquad\text{for }A\in\operatorname{End}_K(V)\text{ and }x\in V.
$$

The map $T$ is injective: if $x\neq0$, there is $A\in\operatorname{End}_K(V)$ with $Ax=w$, and $\Phi(A)(Tx)=Tw\neq0$ shows that $Tx\neq0$.
It is surjective: for $y\in W$ there is $C\in\operatorname{End}_K(W)$ with $C(Tw)=y$, and $C=\Phi(A)$ for some
$A\in\operatorname{End}_K(V)$, so $T(Aw)=C(Tw)=y$. Hence $T$ is an isomorphism, and $TA=\Phi(A)T$ is the assertion.

If $T'$ is another isomorphism, then $TAT^{-1}=T'AT'^{-1}$ for all $A$ if and only if $T^{-1}T'$ commutes with every
$A\in\operatorname{End}_K(V)$. By {prf:ref}`thm-centres-of-linear-groups`(1), applied to the vector space $V$, this holds if and only
if $T^{-1}T'=c\,\mathrm{id}_V$ with $c\in K^\times$.

(2) The map is a homomorphism. It is surjective by (1) with $W=V$, and its kernel is given by the second part of (1) with $T=\mathrm{id}_V$.

(3) The conjugation is compatible with sums and products of matrices. It takes $i1_n$ to $-i1_n$, whereas $T(i1_n)T^{-1}=i1_n$.
:::

For a vector space $V=W$ of finite dimension different from $0$, item (1) is a case of the Skolem–Noether theorem
({prf:ref}`thm-skolem-noether`), which treats all central simple algebras.

(sec-projective-linear-groups)=
## Projective linear groups

:::{prf:definition} Projective linear groups
:label: def-projective-linear-groups

Let $R$ be a commutative ring, and let $n\geq0$ be an integer.

1. The *projective general linear group* $\operatorname{PGL}_n(R)$ is the quotient of $\operatorname{GL}_n(R)$ by the group
   $\{u1_n:u\in R^\times\}$ of the scalar matrices.
1. The *projective special linear group* $\operatorname{PSL}_n(R)$ is the quotient of $\operatorname{SL}_n(R)$ by the group of the
   scalar matrices that it contains. For $n\geq1$ this is the group $\{u1_n:u\in\mu_n(R)\}$.
1. By {prf:ref}`thm-centres-of-linear-groups` these are the quotients of $\operatorname{GL}_n(R)$ and $\operatorname{SL}_n(R)$ by
   their centres. The class of a matrix $A$ is denoted by $[A]$. The inclusion of $\operatorname{SL}_n(R)$ in $\operatorname{GL}_n(R)$
   gives the *canonical homomorphism* $\iota\colon\operatorname{PSL}_n(R)\to\operatorname{PGL}_n(R)$, $\iota([A])=[A]$.
1. For a free $R$-module $M$ let $\operatorname{PGL}(M)$ be the quotient of $\operatorname{GL}(M)$ by the group of the scalar maps. If
   $M$ has a finite basis, let $\operatorname{PSL}(M)$ be the quotient of $\operatorname{SL}(M)$ by the group of the scalar maps that it
   contains.
:::

If $n\leq1$ or $R=\{0\}$, the groups $\operatorname{PGL}_n(R)$ and $\operatorname{PSL}_n(R)$ are trivial. By
{prf:ref}`prop-linear-groups-bases-and-homomorphisms` a basis of $M$ with $n$ elements gives isomorphisms from
$\operatorname{PGL}(M)$ to $\operatorname{PGL}_n(R)$ and from $\operatorname{PSL}(M)$ to $\operatorname{PSL}_n(R)$, and a homomorphism
$R\to S$ of commutative rings gives homomorphisms from $\operatorname{PGL}_n(R)$ to $\operatorname{PGL}_n(S)$ and from
$\operatorname{PSL}_n(R)$ to $\operatorname{PSL}_n(S)$. By {prf:ref}`thm-isomorphisms-of-endomorphism-algebras`(2) the group
$\operatorname{PGL}(V)$ of a vector space $V$ over $K$ is isomorphic to the group of the automorphisms of the $K$-algebra
$\operatorname{End}_K(V)$. The groups $\operatorname{PGL}_2(\mathbb{R})$ and $\operatorname{PSL}_2(\mathbb{R})$ act on the hyperbolic
plane ([](#sec-isometries-hyperbolic-plane)), and the groups $\operatorname{PSL}_2$ over rings of integers of imaginary quadratic
fields are the Bianchi groups ({prf:ref}`def-bianchi-group`).

:::{prf:theorem} The image of $\operatorname{PSL}_n$ in $\operatorname{PGL}_n$
:label: thm-projective-special-in-projective-general

Let $R$ be a commutative ring,
let $n\geq1$, and let $(R^\times)^n$ be the subgroup $\{v^n:v\in R^\times\}$ of $R^\times$. Let
$\iota\colon\operatorname{PSL}_n(R)\to\operatorname{PGL}_n(R)$ be the canonical homomorphism.

1. The homomorphism $\iota$ is injective. The class $[A]$ of $A\in\operatorname{GL}_n(R)$ is in its image if and only if
   $\det A\in(R^\times)^n$.
1. The map that takes $[A]$ to the class of $\det A$ is a surjective homomorphism from $\operatorname{PGL}_n(R)$ to
   $R^\times/(R^\times)^n$, and its kernel is the image of $\iota$. So this image is a normal subgroup, and the quotient of
   $\operatorname{PGL}_n(R)$ by it is isomorphic to $R^\times/(R^\times)^n$.
1. The following are equivalent: $\iota$ is an isomorphism; the homomorphism $A\mapsto[A]$ from $\operatorname{SL}_n(R)$ to
   $\operatorname{PGL}_n(R)$ is surjective; every unit of $R$ is the $n$-th power of a unit of $R$.
1. If $K$ is algebraically closed, then $\iota$ is an isomorphism for $R=K$. The index of the image of $\iota$ in
   $\operatorname{PGL}_n(R)$ is the greatest common divisor of $n$ and $q-1$ if $R$ is a field with $q$ elements. It is $1$ if
   $R=\mathbb{R}$ and $n$ is odd, and $2$ if $R=\mathbb{R}$ and $n$ is even. It is infinite if $R=\mathbb{Q}$ and $n\geq2$.
:::

:::{prf:proof}
(1) Let $A\in\operatorname{SL}_n(R)$. If $\iota([A])$ is the unit element, then $A=u1_n$ with $u\in R^\times$. This is a scalar matrix in
$\operatorname{SL}_n(R)$, so $[A]$ is the unit element of $\operatorname{PSL}_n(R)$. A class $[A]$ is in the image if and only if $A=uS$
for some $u\in R^\times$ and $S\in\operatorname{SL}_n(R)$. By {prf:ref}`thm-determinant-exact-sequence`(2) this holds if and only if
$\det A\in(R^\times)^n$.

(2) Since $\det(uA)=u^n\det A$, the class of $\det A$ in $R^\times/(R^\times)^n$ depends only on $[A]$. The map is a surjective
homomorphism, because the determinant is one by {prf:ref}`thm-determinant-exact-sequence`(1). Its kernel is the image of $\iota$ by
(1).

(3) The homomorphism from $\operatorname{SL}_n(R)$ to $\operatorname{PSL}_n(R)$ is surjective. So the homomorphism from
$\operatorname{SL}_n(R)$ to $\operatorname{PGL}_n(R)$ has the same image as $\iota$. By (1) and (2) $\iota$ is an isomorphism if and only
if it is surjective, and this holds if and only if $R^\times=(R^\times)^n$.

(4) By (2) the index is the order of $R^\times/(R^\times)^n$. If $K$ is algebraically closed and $u\in K^\times$, then $X^n-u$ has a zero
in $K$, and it is not $0$. If $R$ is a field with $q$ elements, then the kernel $\mu_n(R)$ of the surjective homomorphism $v\mapsto v^n$
from $R^\times$ to $(R^\times)^n$ has order $d$, the greatest common divisor of $n$ and $q-1$, by
{prf:ref}`thm-centres-of-linear-groups`(3). So $(R^\times)^n$ has $(q-1)/d$ elements, and its index is $d$. The $n$-th powers of the
nonzero real numbers are all nonzero real numbers if $n$ is odd, and the positive ones if $n$ is even. For $R=\mathbb{Q}$ and $n\geq2$ two
different prime numbers $p$ and $p'$ have different classes, because the exponent of $p$ in the factorisation of an $n$-th power of a
rational number is a multiple of $n$, but it is $1$ for $p/p'$. There are infinitely many prime numbers.
:::

For $n=0$ both groups are trivial, so $\iota$ is an isomorphism for every ring $R$.

(sec-linear-groups-over-finite-fields)=
## Finite fields

:::{prf:theorem} Orders of the linear groups over finite fields
:label: thm-orders-of-linear-groups

Let $K$ be a finite field with $q$ elements, and let $V$ be a vector space of finite dimension $n\geq0$ over $K$.

1. For every integer $k\geq0$ the number of the linearly independent families $(v_1,\dots,v_k)$ in $V$ is

   $$
   \prod_{i=0}^{k-1}(q^n-q^i),
   $$

   and this is also the number of the injective linear maps from $K^k$ to $V$. The number is $0$ if and only if $k>n$.
1. The order of $\operatorname{GL}(V)$ and of $\operatorname{GL}_n(K)$, and also the number of the ordered bases $(b_1,\dots,b_n)$ of
   $V$, is

   $$
   \prod_{i=0}^{n-1}(q^n-q^i)=q^{n(n-1)/2}\prod_{i=1}^n(q^i-1).
   $$
1. If $n\geq1$, then the groups $\operatorname{SL}_n(K)$ and $\operatorname{PGL}_n(K)$ have the same order, which is

   $$
   \frac{|\operatorname{GL}_n(K)|}{q-1}=q^{n(n-1)/2}\prod_{i=2}^n(q^i-1).
   $$
1. If $n\geq1$, then the order of $\operatorname{PSL}_n(K)$ is $|\operatorname{SL}_n(K)|/d$, where $d$ is the greatest common divisor
   of $n$ and $q-1$.
:::

:::{prf:proof}
(1) A vector space of dimension $m$ over $K$ has $q^m$ elements, which are determined by their $m$ coordinates. We use induction on $k$.
For $k=0$ there is one family, the empty one, and the empty product is $1$. Let $k\geq1$. A family $(v_1,\dots,v_k)$ is linearly
independent if and only if $(v_1,\dots,v_{k-1})$ is linearly independent and $v_k$ is not in the span $U$ of $v_1,\dots,v_{k-1}$.
One direction is {prf:ref}`lem-adding-a-vector`, and the other holds because no vector of a linearly independent family is in the span of
the others. If $k-1\leq n$, then for every linearly independent family $(v_1,\dots,v_{k-1})$ the span $U$ has
$q^{k-1}$ elements, and there are $q^n-q^{k-1}$ possibilities for $v_k$; for $k-1=n$ this number is $0$, since $U=V$. If $k-1>n$, then by
induction there are no linearly independent families $(v_1,\dots,v_{k-1})$, and the product contains the factor $q^n-q^n=0$. This proves
the formula. All its factors are different from $0$ if $k\leq n$.

By {prf:ref}`prop-linear-maps-on-a-basis` a linear map $f$ from $K^k$ to $V$ is determined by the family of the images of the
standard basis, this family can be prescribed, and $f$ is injective if and only if the family is linearly independent.

(2) By {prf:ref}`prop-dimension-of-subspaces`(2) the ordered bases of $V$ are the linearly independent families with $n$ elements.
Fix a basis $(b_1,\dots,b_n)$. By {prf:ref}`prop-linear-maps-on-a-basis` the map $f\mapsto(f(b_1),\dots,f(b_n))$ is a bijection
from $\operatorname{GL}(V)$ to the set of the ordered bases. By {prf:ref}`prop-linear-groups-bases-and-homomorphisms`(2)
$\operatorname{GL}(V)$ and $\operatorname{GL}_n(K)$ are isomorphic. Finally $q^n-q^i=q^i(q^{n-i}-1)$, and $0+1+\dots+(n-1)=n(n-1)/2$.

(3) By {prf:ref}`thm-determinant-exact-sequence`(1) $\operatorname{SL}_n(K)$ is the kernel of a surjective homomorphism from
$\operatorname{GL}_n(K)$ to the group $K^\times$, which has $q-1$ elements. Since $n\geq1$, there are $q-1$ scalar matrices in
$\operatorname{GL}_n(K)$. So both orders are $|\operatorname{GL}_n(K)|/(q-1)$ by {prf:ref}`thm-lagrange`(1), and the factor $q^1-1$ of
the product in (2) cancels.

(4) By {prf:ref}`thm-centres-of-linear-groups`(3) the group $\mu_n(K)$ has $d$ elements, and $\operatorname{PSL}_n(K)$ is the quotient of
$\operatorname{SL}_n(K)$ by the $d$ matrices $u1_n$ with $u\in\mu_n(K)$.
:::

For $n=0$ the groups $\operatorname{GL}_0(K)$, $\operatorname{SL}_0(K)$, $\operatorname{PGL}_0(K)$, and $\operatorname{PSL}_0(K)$ are
trivial.

:::{prf:example} Small linear groups
:label: ex-small-linear-groups

Let $\mathbb{F}_q$ be a field with $q$ elements.

1. For $q=2,3,4,5,7$ the order of $\operatorname{GL}_2(\mathbb{F}_q)$ is $6,48,180,480,2016$, the order of
   $\operatorname{SL}_2(\mathbb{F}_q)$ and of $\operatorname{PGL}_2(\mathbb{F}_q)$ is $6,24,60,120,336$, and the order of
   $\operatorname{PSL}_2(\mathbb{F}_q)$ is $6,12,60,60,168$. The group $\operatorname{GL}_3(\mathbb{F}_2)$ also has the order
   $(8-1)(8-2)(8-4)=168$.
1. The groups $\operatorname{GL}_2(\mathbb{F}_2)$, $\operatorname{SL}_2(\mathbb{F}_2)$, $\operatorname{PGL}_2(\mathbb{F}_2)$, and
   $\operatorname{PSL}_2(\mathbb{F}_2)$ coincide, since $1$ is the only unit of $\mathbb{F}_2$. The action of this group on the three
   nonzero vectors of $\mathbb{F}_2^2$ is an isomorphism to the symmetric group $S_3$: a matrix that fixes these vectors is $1_2$, and both
   groups have six elements.
1. If $K$ is a field whose characteristic is not $2$, then $-1_2$ is the only element of order $2$ in $\operatorname{SL}_2(K)$. Indeed,
   if $A^2=1_2$ and $\det A=1$, then {prf:ref}`thm-cayley-hamilton` gives $\operatorname{tr}(A)A=A^2+1_2=2\cdot1_2$. So
   $\operatorname{tr}(A)\neq0$, and $A=c1_2$ with $c^2=1$. In $\operatorname{PGL}_2(K)$ the classes of the matrices

   $$
   \begin{pmatrix}1&0\\0&-1\end{pmatrix}\qquad\text{and}\qquad\begin{pmatrix}0&1\\1&0\end{pmatrix}
   $$

   are different elements of order $2$. So $\operatorname{SL}_2(K)$ and $\operatorname{PGL}_2(K)$ are not isomorphic. For $K=\mathbb{F}_q$
   with an odd number $q$ they have the same order.
1. In the ring $\mathbb{Z}/8\mathbb{Z}$ the square of each of the four units is $1$. So the index of the image of
   $\operatorname{PSL}_2(\mathbb{Z}/8\mathbb{Z})$ in $\operatorname{PGL}_2(\mathbb{Z}/8\mathbb{Z})$ is $4$. Over a finite field the
   corresponding index is at most $2$.
:::

(sec-polynomial-identities-invertible-matrices)=
## Polynomial identities

:::{prf:proposition} Polynomial identities on invertible matrices
:label: prop-polynomial-identities-on-invertible-matrices

Let $n\geq0$ and $m\geq1$ be integers, and let $X_1,\dots,X_m$ be $n\times n$ matrices whose $mn^2$ entries are
independent variables. For a polynomial $f$ in these variables and for matrices $A_1,\dots,A_m$ of size $n$ let $f(A_1,\dots,A_m)$ be
the value that we get when the entries of $A_k$ are put in place of the entries of $X_k$ for $k=1,\dots,m$.

1. Let $K$ be an infinite field, and let $f$ have coefficients in $K$. If $f(A_1,\dots,A_m)=0$ for all
   $A_1,\dots,A_m\in\operatorname{GL}_n(K)$, then $f=0$.
1. Let $K$ be a field of characteristic $0$, and let $f$ have integer coefficients. If $f(A_1,\dots,A_m)=0$ for all
   $A_1,\dots,A_m\in\operatorname{GL}_n(K)$, then $f(A_1,\dots,A_m)=0$ for every commutative ring $R$ and all $A_1,\dots,A_m\in M_n(R)$.
   For example, $\operatorname{adj}(AB)=\operatorname{adj}(B)\operatorname{adj}(A)$ for all $A,B\in M_n(R)$.
1. Let $n\geq1$. Item (1) is false for every finite field, and it is false for the ring $\mathbb{Z}$ in place of $K$: the polynomial
   $\det(X_1)^2-1$ is not $0$, but it vanishes on $\operatorname{GL}_n(\mathbb{Z})$.
:::

:::{prf:proof}
We first show that for every nonzero polynomial $g$ in $N\geq0$ variables with coefficients in an infinite field $K$ there is a point of
$K^N$ at which the value of $g$ is not $0$. This is clear for $N=0$. For $N\geq1$ write $g=\sum_jg_jY^j$, where $Y$ is the last variable
and the $g_j$ are polynomials in the other $N-1$ variables. Some $g_j$ is not $0$, so by induction there is a point $a\in K^{N-1}$ with
$g_j(a)\neq0$. Then $g(a,Y)$ is a nonzero polynomial in $Y$ with coefficients in $K$. It has only finitely many zeros, and $K$ is
infinite.

(1) Suppose that $f\neq0$, and let $g=f\det(X_1)\cdots\det(X_m)$. The polynomial $\det(X_k)$ is not $0$, because its value at $1_n$ is
$1$. A product of nonzero polynomials over a field is not $0$, so $g\neq0$. By the first part there are matrices $A_1,\dots,A_m\in M_n(K)$
with

$$
f(A_1,\dots,A_m)\det(A_1)\cdots\det(A_m)\neq0.
$$

So all $A_k$ are in $\operatorname{GL}_n(K)$, but $f(A_1,\dots,A_m)\neq0$, a contradiction.

(2) A field of characteristic $0$ is infinite and contains $\mathbb{Z}$. So $f=0$ by (1), and all values of $f$ are $0$. For the example
consider the $n^2$ entries of $\operatorname{adj}(X_1X_2)-\operatorname{adj}(X_2)\operatorname{adj}(X_1)$, which are polynomials with
integer coefficients. If $A,B\in\operatorname{GL}_n(\mathbb{Q})$, then {prf:ref}`cor-invertible-matrices`(1) gives
$\operatorname{adj}(A)=\det(A)A^{-1}$, and so

$$
\operatorname{adj}(AB)=\det(AB)(AB)^{-1}=\det(B)B^{-1}\det(A)A^{-1}=\operatorname{adj}(B)\operatorname{adj}(A).
$$

(3) If $K$ has $q$ elements and $x$ is an entry of $X_1$, then $x^q-x$ is not $0$, but it vanishes on $M_n(K)$. The determinant of an
element of $\operatorname{GL}_n(\mathbb{Z})$ is $1$ or $-1$. The value of $\det(X_1)^2-1$ at the matrix $0$ is $-1$, since $n\geq1$.
:::

A similar argument compares $AB$ and $BA=A^{-1}(AB)A$ for an invertible matrix $A$ and gives another proof of
{prf:ref}`prop-characteristic-polynomials-of-products` for square matrices.

% history

Linear groups over $\mathbb{Z}/p\mathbb{Z}$ appear in the work of Galois on equations that can be solved by radicals. In the letter that he
wrote on 29 May 1832 the roots of a primitive equation of degree $p^\nu$ are indexed by $\nu$ integers modulo $p$. He states that the group
of all linear substitutions of the indices, translations included, has $p^\nu(p^\nu-1)(p^\nu-p)\cdots(p^\nu-p^{\nu-1})$ elements
(p. 28 of {cite}`Galois1897`). For $\nu=2$ a proof is in a manuscript that was published after his death, where he also speaks of linear groups
(pp. 57–58 of {cite}`Galois1897`). The letter also gives the orders $(p+1)p(p-1)$ of the group of the fractional linear substitutions
$k\mapsto(ak+b)/(ck+d)$ and, for an odd prime number $p$, $(p+1)p(p-1)/2$ of the subgroup for which $ad-bc$ is a quadratic residue
(p. 29 of {cite}`Galois1897`).

In 1870 Jordan studied the group of the linear substitutions of $n$ indices modulo an arbitrary integer $m$, which he called the linear
group of degree $m^n$. He wrote every linear substitution as a product of transvections and a substitution that multiplies only the last
index. He also showed that the linear expressions give a substitution if and only if their determinant is prime to $m$, and he computed the
order of the group for every $m$ (nos. 119–124, pp. 92–97 of {cite}`Jordan1870`). According to Jordan, the formula for a prime modulus was
discovered by Galois and proved by Betti (p. 97 of {cite}`Jordan1870`). He also considered the fractional substitutions in several variables
(nos. 315 and 316, pp. 227–228 of {cite}`Jordan1870`). Dickson treated the general, the special, and the fractional groups over all finite
fields in his book of 1901, with their orders (Sections 99, 103, and 108, pp. 77–78, 82, and 87 of {cite}`Dickson1901`). There he also wrote
every matrix as a product of transvections and a matrix $D_n(u)$, and he showed that only the scalar matrices commute with all
transvections, which Jordan had stated without a proof for a prime modulus and for matrices of determinant $1$ (Section 100, pp. 78–79 of {cite}`Dickson1901`), (no. 136, pp. 106–107 of {cite}`Jordan1870`). In a paper of the same year Dickson treated the general and the
special linear group over an arbitrary field, and he wrote every matrix in exactly one way as a product of a matrix of determinant $1$ and a
diagonal matrix that multiplies only the first variable (Section 3, pp. 364–367 of {cite}`Dickson1901Arbitrary`). In Artin's book of 1957 the
special linear group and its quotient by the centre are called the unimodular and the projective unimodular group. The book determines the
centres over skew fields and the orders over finite fields (p. 92, p. 151, Theorem 4.8, p. 163, Definition 4.2, p. 168, and Theorem 4.11, pp. 169–170 of {cite}`Artin1957`).

In 1942 Dieudonné described the isomorphisms between certain rings of endomorphisms of a vector space of any dimension over a skew field,
among them the automorphisms of the ring of all endomorphisms. They are the conjugations by semilinear bijections. He remarks that the
result is doubtless known for spaces of finite dimension, but that he knew no explicit statement of it (p. 48, and Theorem 5, pp. 69–71 of {cite}`Dieudonne1942`). For commutative rings $R$ in place of a field the automorphisms of the algebra $M_n(R)$ need not be inner. If
$R$ is a Dedekind ring, then by a theorem of Rosenberg and Zelinsky the group of the automorphisms of $M_n(R)$ modulo the inner ones is
isomorphic to the group of the ideal classes whose order divides $n$ (Theorem 15, p. 1116 of {cite}`RosenbergZelinsky1961`). So the group of
all automorphisms of the algebra $M_n(R)$ can be larger than $\operatorname{PGL}_n(R)$.

The definitions follow the books of Knapp (pp. 122 and 205 of {cite}`Knapp2016a`) and Weibel (Chapter III, Section 1 of {cite}`Weibel2013`) and the
notes of Milne (pp. 10, 21, 29, and 78 of {cite}`Milne2025`). In Weibel's book the splitting of the determinant gives the decomposition of the
group $K_1(R)$ of a commutative ring $R$ into the direct sum of $R^\times$ and a group $SK_1(R)$ (Chapter III, Example 1.1.1 of {cite}`Weibel2013`). Conrad compares the semidirect and the direct product for real matrices of odd size (Example 4.3, p. 8 of {cite}`ConradSemidirectProducts`), and he explains how to prove identities for matrices over all commutative rings by considering complex
invertible matrices (Section 2, pp. 2–4 of {cite}`ConradUniversalIdentities`). The texts of Milne and Conrad are course notes and expository
notes that have not been refereed.

% formalisation-note

The formalisation links to Mathlib on this page point mostly to the directory `Mathlib/LinearAlgebra`. The general linear group
of a module is in `GeneralLinearGroup/Basic.lean` (by Johan Commelin), the isomorphisms of algebras of endomorphisms are in
`GeneralLinearGroup/AlgEquiv.lean` (by Monica Omar), and the special linear group of a module is in
`SpecialLinearGroup.lean` (by Antoine Chambert-Loir). In its folder `Matrix` there are the special linear group with
its centre in `SpecialLinearGroup.lean` (by Anne Baanen, Wen Yang, and Nicola Falciola), the group $\operatorname{PSL}_n$ in
`ProjectiveSpecialLinearGroup.lean` (by Wen Yang), and the folder `GeneralLinearGroup` with the files
`Defs.lean` and `Basic.lean` (by Chris Birkbeck), `Card.lean` (by Chris Birkbeck, Inna Capdeboscq, Johan
Commelin, Thomas Lanard, and Peiran Wu), `Projective.lean` (by Yury G. Kudryashov and Edison Xie), and
`MvPolynomial.lean` (by Kim Morrison). The adjugate of a product is in `Matrix/Adjugate.lean` (by Anne Baanen), the
maps that commute with transvections are in `Center.lean` (by Antoine Chambert-Loir), and the roots of unity are in
`Mathlib/RingTheory/RootsOfUnity/Basic.lean` (by Johan Commelin). Mathlib defines $\operatorname{PGL}_n(R)$ and
$\operatorname{PSL}_n(R)$ as the quotients by the centres. For a module without a finite basis Mathlib's determinant is $1$, so there
$\operatorname{SL}(M)$ is defined and equal to $\operatorname{GL}(M)$. The centre of the ring of endomorphisms is in
`FreeModule/Basic.lean` (by Riccardo Brasca), the uniqueness of the linear isomorphism that gives an isomorphism of algebras of
endomorphisms is in `Mathlib/Algebra/Central/End.lean` (by Monica Omar), and the powers in a finite cyclic group are in
`Mathlib/GroupTheory/SpecificGroups/Cyclic.lean` (by Johannes Hölzl). The orders of the projective groups, the homomorphism
from $\operatorname{PGL}_n(R)$ to $R^\times/(R^\times)^n$, and the index over the real numbers are in Tau Ceti (by the Tau Ceti
contributors), in the folder `TauCeti/LinearAlgebra`.
