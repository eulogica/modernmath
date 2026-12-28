---
description: "The Hodge star of an oriented Euclidean space maps exterior powers of degree k to degree n − k; in dimension three it gives the vector product."
---

(sec-volume-forms-and-the-hodge-star)=
# Volume forms and the Hodge star

The Hodge star of an oriented Euclidean space of dimension $n$ is a linear map from the exterior power of degree $k$ to the exterior power
of degree $n-k$, which in dimension three takes the product $x\wedge y$ to the vector product $x\times y$. If $(e_1,\dots,e_n)$ is an
orthonormal basis of the given orientation, then the star takes the product of some of the vectors $e_i$ to the product of the other ones,
with a sign. In the plane this gives $\star e_1=e_2$ and $\star e_2=-e_1$. So the star of the vectors of a plane is the rotation by a right
angle, and its square is $-1$. In dimension three the square of the star is $1$.

The star depends on two data. One of them is a bilinear form $B$ on a module $M$. It induces bilinear forms on the exterior powers
$\Lambda^k(M)$, whose values are determinants. The other one is a volume form, that is, an isomorphism $\nu$ from $\Lambda^n(M)$ to the
ring of scalars, where $n$ is the rank of $M$. It turns the exterior product $\Lambda^k(M)\times\Lambda^{n-k}(M)\to\Lambda^n(M)$ into a
pairing with values in the ring. The star compares the pairing with the induced form. This makes sense for free modules of finite rank over
every commutative ring and for every nondegenerate form, symmetric or not. The rules for the star contain a constant $\Delta$, the value of
the induced form at the generator $\nu^{-1}(1)$ of $\Lambda^n(M)$. For a suitable $\nu$ it is $1$ in a Euclidean space, and $-1$ in
Minkowski space.

This page contains the bilinear forms that a bilinear form induces on the exterior powers
({prf:ref}`prop-bilinear-form-on-exterior-powers`); volume forms and the constant $\Delta$ ({prf:ref}`def-volume-form`), their
relation with Gram determinants ({prf:ref}`prop-volume-forms-and-gram-determinants`), and the question when $\Delta$ can be made
equal to $1$ or $-1$ ({prf:ref}`prop-normalised-volume-forms`); the perfect pairing of exterior powers of complementary degrees
({prf:ref}`thm-pairing-of-complementary-exterior-powers`); the Hodge star ({prf:ref}`def-hodge-star`), its values on a basis
({prf:ref}`prop-hodge-star-on-bases`), its relation with the exterior product, with the induced forms, and with its inverse
({prf:ref}`thm-identities-of-the-hodge-star`), and its behaviour under a change of the data
({prf:ref}`prop-hodge-star-and-change-of-data`); and the cases of dimension two and three
({prf:ref}`prop-hodge-star-in-dimensions-two-and-three`) and of Minkowski space ({prf:ref}`ex-hodge-star-of-minkowski-space`).

Orientations of modules are treated on [](#sec-rays-and-orientations). The star of alternating forms, and so that of differential
forms at a point, is the star of the dual module $M^*$, because for a module $M$ with a finite basis $\Lambda^k(M^*)$ is the module of the
alternating forms in $k$ variables on $M$ by {prf:ref}`thm-exterior-algebra-of-the-dual-and-alternating-forms`(3).

**Conventions.** All rings are commutative and have a unit element, $R$ is such a ring, and modules are modules over $R$. The
exterior powers and the exterior product are as on [](#sec-exterior-algebra), so that $\Lambda^0(M)=R$ and $\Lambda^1(M)=M$. An empty
exterior product is $1\in\Lambda^0(M)$, the determinant of the matrix with no rows is $1$, and $\operatorname{Alt}^0(M)=R$. If
$(e_1,\dots,e_n)$ is a basis of $M$ and $H=\{i_1<\dots<i_k\}$ is a subset of $\{1,\dots,n\}$, then $e_H=e_{i_1}\wedge\dots\wedge e_{i_k}$.
These elements form a basis of $\Lambda^k(M)$ by {prf:ref}`thm-exterior-power-basis`. If $R\neq0$, then the number $n$ is determined by
$M$. If $R=0$, then all modules and all scalars are $0$, every $n$ is allowed, and all statements below are true for trivial reasons.

(sec-bilinear-forms-on-exterior-powers)=
## Bilinear forms on exterior powers

:::{prf:proposition} Bilinear forms on exterior powers
:label: prop-bilinear-form-on-exterior-powers

Let $B$ be a bilinear form on a module $M$, and let $k\geq0$. A bilinear form $C$ on a module $N$ with a
finite basis is called *nondegenerate* if the linear map $N\to N^*$, $x\mapsto C(x,\,\cdot\,)$, is bijective.

1. There is exactly one bilinear form $B_k$ on $\Lambda^k(M)$ with

   $$
   B_k(x_1\wedge\dots\wedge x_k,\;y_1\wedge\dots\wedge y_k)=\det\bigl(B(x_i,y_j)\bigr)_{1\leq i,j\leq k}
   $$

   for all $x_1,\dots,x_k,y_1,\dots,y_k\in M$. It is called the form *induced* by $B$ on $\Lambda^k(M)$. In particular $B_0(r,s)=rs$
   for $r,s\in R$, and $B_1=B$.
1. If $B$ is symmetric, then so is $B_k$. If $B$ is skew-symmetric, then $B_k(b,a)=(-1)^kB_k(a,b)$ for all $a,b\in\Lambda^k(M)$. Let
   $f\colon M\to M'$ be a linear map and $B'$ a bilinear form on $M'$ with $B'(f(x),f(y))=B(x,y)$ for all $x,y\in M$. Then
   $B'_k(\Lambda^k(f)a,\Lambda^k(f)b)=B_k(a,b)$ for all $a,b\in\Lambda^k(M)$.
1. Let $M$ have a basis $(e_1,\dots,e_n)$, and let $G=(B(e_i,e_j))$ be the matrix of $B$. For subsets $H$ and $L$ of $\{1,\dots,n\}$ with
   $k$ elements, $B_k(e_H,e_L)=\det(G_{H,L})$, where $G_{H,L}$ is the matrix of the entries of $G$ in the rows of $H$ and the columns of $L$.
   In particular, if $B(e_i,e_j)=0$ for $i\neq j$ and $q_i=B(e_i,e_i)$, then $B_k(e_H,e_H)=\prod_{i\in H}q_i$, and $B_k(e_H,e_L)=0$ for
   $H\neq L$.
1. Let $M$ and $G$ be as in (3). The form $B$ is nondegenerate if and only if $\det G$ is a unit of $R$. If $B$ is nondegenerate, then so
   is $B_k$. Conversely, if $1\leq k\leq n$ and $B_k$ is nondegenerate, then so is $B$.
1. Let $R$ be an ordered field, and let $B$ be symmetric with $B(x,x)>0$ for all $x\in M$ with $x\neq0$. Then $B_k(a,a)>0$ for all
   $a\in\Lambda^k(M)$ with $a\neq0$.
:::

:::{prf:proof}
(1) The products $x_1\wedge\dots\wedge x_k$ generate the module $\Lambda^k(M)$, so there is at most one such form. For $k=0$ let
$B_0(r,s)=rs$. Let $k\geq1$, let $\beta\colon M\to M^*$ be the linear map with $\beta(x)=B(x,\,\cdot\,)$, and let
$\langle\cdot,\cdot\rangle$ be the bilinear map $\Lambda^k(M^*)\times\Lambda^k(M)\to R$ of
{prf:ref}`prop-exterior-power-duality`. Then

$$
B_k(a,b)=\langle\Lambda^k(\beta)a,\,b\rangle\qquad(a,b\in\Lambda^k(M))
$$

is a bilinear form, and its value at $(x_1\wedge\dots\wedge x_k,\,y_1\wedge\dots\wedge y_k)$ is $\det(\beta(x_i)(y_j))=\det(B(x_i,y_j))$.

(2) Both sides of each identity are bilinear in $a$ and $b$, so we can suppose that $a=x_1\wedge\dots\wedge x_k$ and
$b=y_1\wedge\dots\wedge y_k$. A matrix and its transpose have the same determinant, so $\det(B(x_j,y_i))=\det(B(x_i,y_j))=B_k(a,b)$. If $B$
is symmetric, the left side is $\det(B(y_i,x_j))=B_k(b,a)$. If $B$ is skew-symmetric, then $B(y_i,x_j)=-B(x_j,y_i)$ for all $i$ and $j$, and
$B_k(b,a)=\det(B(y_i,x_j))=(-1)^k\det(B(x_j,y_i))$. The last identity holds because
$\Lambda^k(f)(x_1\wedge\dots\wedge x_k)=f(x_1)\wedge\dots\wedge f(x_k)$.

(3) The first statement is (1) for the vectors $e_i$ with $i\in H$ and $e_j$ with $j\in L$. Let $G$ be a diagonal matrix. Then $G_{H,H}$ is
diagonal with the entries $q_i$ for $i\in H$. If $H\neq L$, then there is an element $i\in H$ that is not in $L$, and the row of $i$ in
$G_{H,L}$ is $0$.

(4) Let $\beta$ be as in the proof of (1), and let $(e_1^*,\dots,e_n^*)$ be the dual basis. Then $\beta(e_i)=\sum_jB(e_i,e_j)e_j^*$, so the
matrix of $\beta$ for these bases is $G^{\mathsf T}$. It is invertible if and only if $\det G^{\mathsf T}=\det G$ is a unit
({prf:ref}`cor-invertible-matrices`(1)). This is the first statement.

Let $\beta$ be bijective. For $k=0$ the form $B_0$ is nondegenerate, because every linear map $R\to R$ is the multiplication by exactly one
element of $R$. For $k\geq1$ the map $\Lambda^k(\beta)$ is bijective with the inverse $\Lambda^k(\beta^{-1})$, and
$\varphi\mapsto\langle\varphi,\,\cdot\,\rangle$ is an isomorphism from $\Lambda^k(M^*)$ to $\Lambda^k(M)^*$ by
{prf:ref}`prop-exterior-power-duality`. The map $a\mapsto B_k(a,\,\cdot\,)$ is the composite of these two maps.

Let $1\leq k\leq n$, let $B_k$ be nondegenerate, and suppose that $\det G$ is not a unit. Then $\det G$ lies in a maximal ideal
$\mathfrak m$ of $R$ ({prf:ref}`cor-maximal-ideals-exist`). Let $K=R/\mathfrak m$, let $\overline G$ be the matrix of the residue
classes of the entries of $G$, and let $C$ be the bilinear form on $K^n$ with the matrix $\overline G$ for the standard basis. By (3) the
matrix of $C_k$ consists of the residue classes of the entries of the matrix of $B_k$. The determinant of the latter is a unit by the first
statement, applied to $B_k$. So the determinant of the matrix of $C_k$ is not $0$, and $C_k$ is nondegenerate. On the other hand
$\det\overline G=0$. By {prf:ref}`cor-invertible-matrices`(2), applied to $\overline G^{\mathsf T}$, there is a vector $v_1\neq0$ in
$K^n$ with $C(v_1,y)=0$ for all $y\in K^n$. We extend it to a basis $(v_1,\dots,v_n)$ of $K^n$ ({prf:ref}`thm-existence-of-bases`). The
element $v_1\wedge\dots\wedge v_k$ belongs to a basis of $\Lambda^k(K^n)$, so it is not $0$. But
$C_k(v_1\wedge\dots\wedge v_k,\,\cdot\,)=0$, because the first row of each determinant in (1) is $0$. This is a contradiction.

(5) The element $a$ is a linear combination of finitely many products of $k$ vectors. Let $W$ be the subspace of $M$ that is spanned by all
these vectors, let $\iota\colon W\to M$ be the inclusion, and let $C$ be the restriction of $B$ to $W$. Then $a=\Lambda^k(\iota)a'$ with
some $a'\in\Lambda^k(W)$, and $a'\neq0$. By (2) we have $B_k(a,a)=C_k(a',a')$. An ordered field has characteristic $0$. So by
{prf:ref}`thm-orthogonal-bases` the space $W$ has a basis $(w_1,\dots,w_m)$ with $C(w_i,w_j)=0$ for $i\neq j$, and
$q_i=C(w_i,w_i)>0$. If $a'=\sum_Ht_Hw_H$ with $t_H\in R$, then (3) gives $C_k(a',a')=\sum_Ht_H^2\prod_{i\in H}q_i$. This is positive,
because the squares of nonzero elements are positive and some $t_H$ is not $0$.
:::

Over a field a bilinear form on a space of finite dimension is nondegenerate in this sense if and only if it is so in the sense of
{prf:ref}`def-nondegenerate-bilinear-form`, by {prf:ref}`thm-nondegenerate-bilinear-forms`. Over $\mathbb{Z}$ the condition is
much stronger than the condition that $B(x,\,\cdot\,)\neq0$ for all $x\neq0$: it says that $\det G=\pm1$. The bound in the last statement
of (4) is necessary, because $B_0$ is always nondegenerate, and so is the form $B_k$ on the zero module $\Lambda^k(M)$ for $k>n$.

By (2) and (5), an inner product on a real vector space $E$ induces inner products on all $\Lambda^k(E)$. By (3), if $(e_1,\dots,e_n)$ is an
orthonormal basis of $E$, then the elements $e_H$ form an orthonormal basis of $\Lambda^k(E)$. The square of the norm of
$x_1\wedge\dots\wedge x_k$ is the Gram determinant $\det(\langle x_i,x_j\rangle)$.

(sec-volume-forms)=
## Volume forms

:::{prf:definition} Volume forms
:label: def-volume-form

Let $M$ be a module that has a basis with $n$ elements. A *volume form* on $M$ is an isomorphism $\nu\colon\Lambda^n(M)\to R$ of
$R$-modules. We put $e_\nu=\nu^{-1}(1)$. This element is a basis of $\Lambda^n(M)$, and $a=\nu(a)e_\nu$ for all $a\in\Lambda^n(M)$. We also
put

$$
\omega_\nu(x_1,\dots,x_n)=\nu(x_1\wedge\dots\wedge x_n)\qquad(x_1,\dots,x_n\in M).
$$

This is an alternating form in $n$ variables. For $n=0$ it is the constant $\nu(1)$.

Let $B$ be a bilinear form on $M$, and let $B_n$ be the form induced by $B$ on $\Lambda^n(M)$. The *discriminant* of $B$ with respect
to $\nu$ is the element

$$
\Delta_\nu(B)=B_n(e_\nu,e_\nu)
$$

of $R$.
:::

For a basis $b=(b_1,\dots,b_n)$ of $M$ there is a volume form $\nu$ with $\nu(b_1\wedge\dots\wedge b_n)=1$. Then $\omega_\nu$ is the
determinant form $\det_b$ of {prf:ref}`thm-determinant-alternating-form`(3), and $\Delta_\nu(B)$ is the determinant of the matrix of $B$
with respect to $b$. So if $B$ is the trace form of a finite field extension, then $\Delta_\nu(B)$ is the discriminant of $b$ in
{prf:ref}`def-trace-form-discriminant`. Often the form $\omega_\nu$ is called a volume form; it contains the same information as
$\nu$, by item (1) of the following proposition. Over an ordered domain a volume form determines an orientation of $M$, namely the ray
$[\omega_\nu]$, and every orientation arises in this way ({prf:ref}`prop-orientations-and-the-highest-exterior-power`(3)).

:::{prf:proposition} Volume forms and Gram determinants
:label: prop-volume-forms-and-gram-determinants

Let $M$ be a module that has a basis with $n$ elements, let $\nu$ be a volume form on $M$, let $B$ be a bilinear form on $M$, and let
$\Delta=\Delta_\nu(B)$.

1. Let $\omega$ be an alternating form on $M$ in $n$ variables, and let $(b_1,\dots,b_n)$ be a basis of $M$. There is a volume form
   $\nu'$ with $\omega=\omega_{\nu'}$ if and only if $\omega(b_1,\dots,b_n)$ is a unit of $R$. In this case $\nu'$ is determined by $\omega$.
   The volume forms on $M$ are the maps $u\nu$ with units $u$ of $R$, and $u$ is determined by $u\nu$.
1. If $f$ is an endomorphism of $M$, then $\nu(\Lambda^n(f)a)=\det(f)\,\nu(a)$ for all $a\in\Lambda^n(M)$.
1. For all $a,b\in\Lambda^n(M)$ and all $x_1,\dots,x_n,y_1,\dots,y_n\in M$ we have

   $$
   B_n(a,b)=\Delta\,\nu(a)\,\nu(b),\qquad
   \det\bigl(B(x_i,y_j)\bigr)=\Delta\;\omega_\nu(x_1,\dots,x_n)\;\omega_\nu(y_1,\dots,y_n).
   $$

   In particular $\det G=\Delta\,\omega_\nu(b_1,\dots,b_n)^2$ if $G$ is the matrix of $B$ with respect to a basis $(b_1,\dots,b_n)$ of $M$.
   The form $B$ is nondegenerate if and only if $\Delta$ is a unit of $R$.
1. For every unit $u$ of $R$ we have $e_{u\nu}=u^{-1}e_\nu$ and $\Delta_{u\nu}(B)=u^{-2}\Delta$.
:::

:::{prf:proof}
Let $(b_1,\dots,b_n)$ be a basis of $M$. The element $e=b_1\wedge\dots\wedge b_n$ is a basis of $\Lambda^n(M)$, by
{prf:ref}`thm-determinant-top-exterior-power` for $n\geq1$ and because $e=1$ for $n=0$.

(1) There is exactly one linear map $\widehat\omega\colon\Lambda^n(M)\to R$ with
$\widehat\omega(x_1\wedge\dots\wedge x_n)=\omega(x_1,\dots,x_n)$ for all $x_1,\dots,x_n\in M$. For $n\geq1$ this is
{prf:ref}`thm-exterior-algebra-universal-property`(3), and for $n=0$ it is the multiplication by the constant $\omega$. So
$\omega=\omega_{\nu'}$ means that $\nu'=\widehat\omega$. This map is an isomorphism if and only if the image $\omega(b_1,\dots,b_n)$ of the
basis element $e$ is a basis of $R$, that is, a unit. If $u$ is a unit, then $u\nu$ is a volume form, and $u=(u\nu)(e_\nu)$ is determined by
it. If $\nu'$ is any volume form, then $\nu'(a)=\nu(a)\nu'(e_\nu)$ for all $a\in\Lambda^n(M)$, and $\nu'(e_\nu)$ is a unit, because
$\nu'\nu^{-1}$ is an automorphism of the module $R$.

(2) For $n\geq1$ the map $\Lambda^n(f)$ is the multiplication by $\det f$ ({prf:ref}`thm-determinant-top-exterior-power`(2)). For $n=0$
it is the identity, and $\det f=1$.

(3) We have $a=\nu(a)e_\nu$ and $b=\nu(b)e_\nu$, which gives the first formula. The second one is the case of $a=x_1\wedge\dots\wedge x_n$
and $b=y_1\wedge\dots\wedge y_n$, and the third one is the case $x_i=y_i=b_i$. Since $\omega_\nu(b_1,\dots,b_n)=\nu(e)$ is a unit, $\Delta$
is a unit if and only if $\det G$ is, that is, if and only if $B$ is nondegenerate
({prf:ref}`prop-bilinear-form-on-exterior-powers`(4)).

(4) We have $(u\nu)(u^{-1}e_\nu)=1$, so $e_{u\nu}=u^{-1}e_\nu$, and $B_n(u^{-1}e_\nu,u^{-1}e_\nu)=u^{-2}\Delta$.
:::

So the class of $\Delta_\nu(B)$ modulo the squares of units depends only on $B$. In a Euclidean space the second formula in (3) says that
the square of $\omega_\nu(x_1,\dots,x_n)$ is the Gram determinant of $x_1,\dots,x_n$, if $\nu$ is chosen with $\Delta_\nu(B)=1$. So for
$n\geq1$ the absolute value of $\omega_\nu(x_1,\dots,x_n)$ is the volume of the parallelepiped with the edges $x_1,\dots,x_n$
({prf:ref}`prop-volume-in-euclidean-vector-spaces`(3)). The next proposition says when such a choice is possible.

:::{prf:proposition} Normalised volume forms
:label: prop-normalised-volume-forms

Let $M$ be a module with a basis $(b_1,\dots,b_n)$, let $B$ be a nondegenerate bilinear form on $M$, and let $G=(B(b_i,b_j))$.

1. Let $d$ be a unit of $R$. There is a volume form $\nu$ on $M$ with $\Delta_\nu(B)=d$ if and only if $\det G=ds^2$ for some unit $s$ of
   $R$. If $\nu$ is one of these volume forms, then all of them are the maps $u\nu$ with $u\in R$ and $u^2=1$.
1. Let $R$ be an ordered domain ({prf:ref}`def-ray`), let $o$ be an orientation of $M$, and suppose that $\det G=s^2$ or
   $\det G=-s^2$ for some unit $s$ of $R$. Then there is exactly one volume form $\nu$ on $M$ such that $\Delta_\nu(B)\in\{1,-1\}$ and the
   ray $[\omega_\nu]$ is $o$. If $(c_1,\dots,c_n)$ is a basis of $M$ with the orientation $o$ and with $\det(B(c_i,c_j))\in\{1,-1\}$, then
   $\omega_\nu(c_1,\dots,c_n)=1$. The assumption on $\det G$ is satisfied if $R=\mathbb{Z}$, and if $R$ is an ordered field in which every
   positive element is a square, such as $\mathbb{R}$.
1. Let $R=\mathbb{R}$, let $B$ be an inner product on $M$, and let $\nu$ be the volume form in (2). Then $\Delta_\nu(B)=1$, and
   $\omega_\nu(c_1,\dots,c_n)=1$ for every orthonormal basis $(c_1,\dots,c_n)$ of $M$ with the orientation $o$.
1. Let $R$ be a field and let $B$ be alternating. Then there is a volume form $\nu$ on $M$ with $\Delta_\nu(B)=1$, and $\nu$ and $-\nu$
   are the only ones (they are equal in characteristic $2$).
:::

:::{prf:proof}
(1) If $\nu$ is a volume form with $\Delta_\nu(B)=d$, then $\det G=ds^2$ with the unit $s=\omega_\nu(b_1,\dots,b_n)$, by
{prf:ref}`prop-volume-forms-and-gram-determinants`(3). Conversely let $\det G=ds^2$ with a unit $s$. By
{prf:ref}`prop-volume-forms-and-gram-determinants`(1) there is a volume form $\nu$ with $\omega_\nu(b_1,\dots,b_n)=s$, and then
$ds^2=\Delta_\nu(B)s^2$, so $\Delta_\nu(B)=d$. For a unit $u$ we have $\Delta_{u\nu}(B)=u^{-2}d$ by item (4) of that proposition, and this
is $d$ if and only if $u^2=1$.

(2) By (1) there is a volume form $\nu_0$ with $\Delta_{\nu_0}(B)\in\{1,-1\}$. Every volume form is $u\nu_0$ with a unit $u$, and its
discriminant is $u^{-2}\Delta_{\nu_0}(B)$. If this is $1$ or $-1$, then $u^2=\pm1$. As $u^2>0$, we get $u^2=1$, so $(u-1)(u+1)=0$ and
$u=\pm1$, because $R$ is an integral domain. So $\nu_0$ and $-\nu_0$ are the only volume forms with discriminant $1$ or $-1$. Their
orientations $[\omega_{\nu_0}]$ and $[-\omega_{\nu_0}]$ are different by
{prf:ref}`prop-orientations-and-the-highest-exterior-power`(3), and $M$ has exactly two orientations by
{prf:ref}`thm-two-orientations`(1). So exactly one of the two has the orientation $o$. Let $\nu$ be this one, and let $c=(c_1,\dots,c_n)$
be a basis as in (2). Then $\det(B(c_i,c_j))=\Delta_\nu(B)\,\omega_\nu(c_1,\dots,c_n)^2$, so $\omega_\nu(c_1,\dots,c_n)^2=\pm1$, and as
before $\omega_\nu(c_1,\dots,c_n)=\pm1$. This number is positive by {prf:ref}`thm-two-orientations`(2), since the ray of $\omega_\nu$ is
the orientation of $c$. So it is $1$.

The units of $\mathbb{Z}$ are $1$ and $-1$, so $\det G=\pm1$ for $R=\mathbb{Z}$, and we can take $s=1$. In an ordered field $\det G$ or
$-\det G$ is positive.

(3) {prf:ref}`prop-bilinear-form-on-exterior-powers`(5) gives $\Delta_\nu(B)=B_n(e_\nu,e_\nu)>0$. For an orthonormal basis the matrix
$(B(c_i,c_j))$ is the unit matrix, so (2) applies.

(4) By {prf:ref}`thm-alternating-bilinear-forms` we have $\det G=s^2$ with $s\in R$, and $s\neq0$ because $\det G$ is a unit. So (1)
applies with $d=1$, and $u^2=1$ implies $u=\pm1$ in a field.
:::

A square root of $\pm\det G$ is needed here, and it need not exist. For the form $B(x,y)=x_1y_1+2x_2y_2$ on $\mathbb{Q}^2$ the discriminants
$\Delta_\nu(B)$ are the numbers $2t^2$ with $t\in\mathbb{Q}$ and $t\neq0$. None of them is $1$ or $-1$, because neither $2$ nor $-2$ is a
square in $\mathbb{Q}$. Over $\mathbb{C}$ every nondegenerate form has a volume form with discriminant $1$, but there is no order that
distinguishes $\nu$ from $-\nu$. Therefore the star is defined below for every volume form, without a normalisation.

(sec-complementary-degrees-and-the-star)=
## Complementary degrees and the star

:::{prf:theorem} Pairing of complementary degrees
:label: thm-pairing-of-complementary-exterior-powers

Let $M$ be a module with a basis $(e_1,\dots,e_n)$, let $\nu$ be a volume form on $M$, and let $k,l\geq0$ be integers with $k+l=n$.

1. For a subset $H=\{i_1<\dots<i_k\}$ of $\{1,\dots,n\}$ let $H^c$ be its complement in $\{1,\dots,n\}$, and let

   $$
   \varepsilon(H)=(-1)^{(i_1-1)+(i_2-2)+\dots+(i_k-k)}.
   $$

   Then $e_H\wedge e_{H^c}=\varepsilon(H)\,e_1\wedge\dots\wedge e_n$, and $e_H\wedge e_L=0$ for every other subset $L$ of $\{1,\dots,n\}$
   with $l$ elements. Moreover $\varepsilon(H)\,\varepsilon(H^c)=(-1)^{kl}$.
1. The map $\Lambda^k(M)\times\Lambda^l(M)\to R$, $(a,c)\mapsto\nu(a\wedge c)$, is a perfect pairing, and
   $\nu(c\wedge a)=(-1)^{kl}\,\nu(a\wedge c)$ for all $a\in\Lambda^k(M)$ and $c\in\Lambda^l(M)$.
:::

:::{prf:proof}
(1) We move the factors $e_{i_k},e_{i_{k-1}},\dots,e_{i_1}$ of $e_H$, in this order, to their places among the factors of $e_{H^c}$. The
factor $e_{i_r}$ has to pass the factors $e_j$ with $j\in H^c$ and $j<i_r$. There are $i_r-r$ of them, because $r-1$ of the $i_r-1$ numbers
below $i_r$ are in $H$. Each exchange of two neighbours changes the sign ({prf:ref}`prop-exterior-product-rules`(1)), and this gives
the first formula. If $L$ has $l$ elements and is not $H^c$, then $L$ and $H$ have an element in common, because $H^c$ has $l$ elements too.
So a factor occurs twice in $e_H\wedge e_L$, and the product is $0$. For the last formula, $\varepsilon(H)\,\varepsilon(H^c)$ is $-1$ to the
power

$$
\frac{n(n+1)}2-\frac{k(k+1)}2-\frac{l(l+1)}2=kl.
$$

(2) The formula for the exchange is {prf:ref}`prop-exterior-product-rules`(2). Let $w=\nu(e_1\wedge\dots\wedge e_n)$, which is a unit
by {prf:ref}`prop-volume-forms-and-gram-determinants`(1). By (1) the linear map $a\mapsto\nu(a\wedge\,\cdot\,)$ from $\Lambda^k(M)$
to $\Lambda^l(M)^*$ takes $e_H$ to $\varepsilon(H)w$ times the element with the index $H^c$ of the dual basis of the basis $(e_L)$ of
$\Lambda^l(M)$. So it takes a basis to a basis and is bijective. If we exchange $k$ and $l$, the same argument shows that
$c\mapsto\nu(c\wedge\,\cdot\,)$ is bijective, and $\nu(\,\cdot\,\wedge c)=(-1)^{kl}\nu(c\wedge\,\cdot\,)$.
:::

:::{prf:definition} Hodge star
:label: def-hodge-star

Let $M$ be a module that has a basis with $n$ elements, let $B$ be a nondegenerate bilinear form on $M$, and let $\nu$ be a volume form
on $M$. Let $k,l\geq0$ be integers with $k+l=n$, and let $B_l$ be the form induced by $B$ on $\Lambda^l(M)$. For $a\in\Lambda^k(M)$ the
*Hodge star* of $a$ is the element $\star a$ of $\Lambda^l(M)$ with

$$
B_l(\star a,c)=\nu(a\wedge c)\qquad\text{for all }c\in\Lambda^l(M).
$$

It exists and is unique, because $B_l$ is nondegenerate ({prf:ref}`prop-bilinear-form-on-exterior-powers`(4)). The map
$\star\colon\Lambda^k(M)\to\Lambda^l(M)$ is also called the Hodge star, and it is written $\star_{B,\nu}$ if the data have to be named.
:::

The star is an isomorphism of $R$-modules: it is the composite of the isomorphism $a\mapsto\nu(a\wedge\,\cdot\,)$ from $\Lambda^k(M)$ to
$\Lambda^l(M)^*$ of {prf:ref}`thm-pairing-of-complementary-exterior-powers`(2) with the inverse of the isomorphism
$d\mapsto B_l(d,\,\cdot\,)$. The form $B$ need not be symmetric, and then the order of the arguments in the definition matters.

:::{prf:proposition} Values of the star on a basis
:label: prop-hodge-star-on-bases

Let $M$, $B$, $\nu$, $k$, and $l$ be as in {prf:ref}`def-hodge-star`, let $\Delta=\Delta_\nu(B)$, and let $(b_1,\dots,b_n)$ be a basis
of $M$. For a subset $H$ of $\{1,\dots,n\}$ with $k$ elements let $H^c$ and $\varepsilon(H)$ be as in
{prf:ref}`thm-pairing-of-complementary-exterior-powers`.

1. There are unique elements $b'_1,\dots,b'_n$ of $M$ with $B(b'_i,b_i)=1$ and $B(b'_i,b_j)=0$ for $i\neq j$. They form a basis of $M$.
   We have $B_k(b'_H,b_H)=1$, and $B_k(b'_H,b_L)=0$ for every other subset $L$ of $\{1,\dots,n\}$ with $k$ elements.
1. We have $\star b_H=\varepsilon(H)\,\omega_\nu(b_1,\dots,b_n)\,b'_{H^c}$.
1. If $B(b_i,b_j)=0$ for $i\neq j$, then the elements $q_i=B(b_i,b_i)$ are units of $R$, and

   $$
   \star b_H=\varepsilon(H)\,\omega_\nu(b_1,\dots,b_n)\,\Bigl(\,\prod_{j\in H^c}q_j\Bigr)^{-1}b_{H^c}.
   $$
1. We have $\star1=\Delta^{-1}e_\nu$ for $1\in\Lambda^0(M)$, and $\star a=\nu(a)$ for $a\in\Lambda^n(M)$. In particular $\star e_\nu=1$.
:::

:::{prf:proof}
(1) The elements $b'_i$ are the inverse images of the elements of the dual basis of $(b_1,\dots,b_n)$ under the isomorphism
$x\mapsto B(x,\,\cdot\,)$. The value $B_k(b'_H,b_L)$ is the determinant of the matrix $(B(b'_i,b_j))$ with $i\in H$ and $j\in L$. For $L=H$
this is the unit matrix, and for $L\neq H$ it has a row that is $0$.

(2) Let $w=\omega_\nu(b_1,\dots,b_n)$, and let $L$ be a subset of $\{1,\dots,n\}$ with $l$ elements. By (1), applied to $l$, the value of
$B_l(\varepsilon(H)w\,b'_{H^c},\,b_L)$ is $\varepsilon(H)w$ for $L=H^c$ and $0$ otherwise. By
{prf:ref}`thm-pairing-of-complementary-exterior-powers`(1) the value of $\nu(b_H\wedge b_L)$ is the same. The elements $b_L$ form a basis
of $\Lambda^l(M)$.

(3) The product of all $q_i$ is the determinant of the matrix of $B$, which is a unit. So every $q_i$ is a unit, and $b'_i=q_i^{-1}b_i$.

(4) For $k=0$ and $c\in\Lambda^n(M)$ we have $B_n(\Delta^{-1}e_\nu,c)=\nu(e_\nu)\nu(c)=\nu(1\wedge c)$ by
{prf:ref}`prop-volume-forms-and-gram-determinants`(3). For $k=n$ and $c\in R$ we have $B_0(\nu(a),c)=\nu(a)c=\nu(a\wedge c)$.
:::

If $(e_1,\dots,e_n)$ is an orthonormal basis of a Euclidean space and $\nu(e_1\wedge\dots\wedge e_n)=1$, then
$\star e_H=\varepsilon(H)e_{H^c}$. If $H$ consists of the first $k$ indices, the sign is $1$.
Over a field the basis $(b'_1,\dots,b'_n)$ in {prf:ref}`prop-hodge-star-on-bases`(1) is the dual basis for $B$ in
{prf:ref}`thm-nondegenerate-bilinear-forms`.

:::{prf:theorem} Identities for the Hodge star
:label: thm-identities-of-the-hodge-star

Let $M$, $B$, $\nu$, $k$, and $l$ be as in {prf:ref}`def-hodge-star`, and let $\Delta=\Delta_\nu(B)$, which is a unit of $R$. Let
$a,b\in\Lambda^k(M)$.

1. We have $\Delta\;a\wedge\star b=B_k(a,b)\,e_\nu$, that is, $\Delta\,\nu(a\wedge\star b)=B_k(a,b)$.
1. We have $\Delta\,B_l(\star a,\star b)=B_k(a,b)$.
1. There is exactly one endomorphism $A$ of $M$ with $B(Ax,y)=B(y,x)$ for all $x,y\in M$. It is an automorphism, and

   $$
   \Delta\,\star\star a=(-1)^{kl}\,\Lambda^k(A)a,
   $$

   where the first star that is applied to $a$ maps $\Lambda^k(M)$ to $\Lambda^l(M)$, and the second one maps $\Lambda^l(M)$ to
   $\Lambda^k(M)$.
1. If $B$ is symmetric, then $\Delta\,\star\star a=(-1)^{kl}a$. If $B$ is skew-symmetric, then $\Delta\,\star\star a=a$.
:::

:::{prf:proof}
(1) Let $(b_1,\dots,b_n)$ be a basis of $M$, let $(b'_1,\dots,b'_n)$ be the basis with $B(b'_i,b_j)=0$ for $i\neq j$ and $B(b'_i,b_i)=1$ in
{prf:ref}`prop-hodge-star-on-bases`(1), and let $w=\omega_\nu(b_1,\dots,b_n)$ and $w'=\omega_\nu(b'_1,\dots,b'_n)$. The matrix
$(B(b'_i,b_j))$ is the unit matrix, so $1=\Delta w'w$ by {prf:ref}`prop-volume-forms-and-gram-determinants`(3). Both sides of the
second formula in (1) are bilinear in $a$ and $b$. So it suffices to consider $a=b'_H$ and $b=b_L$, where $H$ and $L$ are subsets of
$\{1,\dots,n\}$ with $k$ elements. By {prf:ref}`prop-hodge-star-on-bases`(2) and
{prf:ref}`thm-pairing-of-complementary-exterior-powers`(1), applied to the basis $(b'_1,\dots,b'_n)$, we have

$$
\nu(b'_H\wedge\star b_L)=\varepsilon(L)\,w\;\nu(b'_H\wedge b'_{L^c})=
\begin{cases}\varepsilon(L)^2\,w\,w'=\Delta^{-1}&\text{if }H=L,\\0&\text{if }H\neq L.\end{cases}
$$

This is $\Delta^{-1}B_k(b'_H,b_L)$ by {prf:ref}`prop-hodge-star-on-bases`(1).

(2) By the definition of $\star a$, with $c=\star b$, we have $B_l(\star a,\star b)=\nu(a\wedge\star b)$, and we apply (1).

(3) Let $(b_1,\dots,b_n)$ be a basis of $M$ and let $G$ be the matrix of $B$ with respect to it. The linear map
$M\to M^*$, $x\mapsto B(\,\cdot\,,x)$, takes $b_j$ to $\sum_iB(b_i,b_j)b_i^*$, where $(b_1^*,\dots,b_n^*)$ is the dual basis. So its matrix
is $G$, whose determinant is a unit, and it is bijective. The condition on $A$ says that the composite of $A$ with the isomorphism
$x\mapsto B(x,\,\cdot\,)$ is this map. Hence $A$ exists, is unique, and is bijective. We have

$$
B_k(\Lambda^k(A)a,\,b)=B_k(b,a)\qquad(a,b\in\Lambda^k(M)).
$$

Indeed for $a=x_1\wedge\dots\wedge x_k$ and $b=y_1\wedge\dots\wedge y_k$ the left side is $\det(B(Ax_i,y_j))=\det(B(y_j,x_i))$, and this is
the determinant of the transpose of the matrix $(B(y_i,x_j))$. For $c\in\Lambda^k(M)$ we get, from the definition of the star of $\star a$,
{prf:ref}`thm-pairing-of-complementary-exterior-powers`(2), and (1),

$$
\begin{aligned}
\Delta\,B_k(\star\star a,c)&=\Delta\,\nu(\star a\wedge c)=(-1)^{kl}\,\Delta\,\nu(c\wedge\star a)\\
&=(-1)^{kl}B_k(c,a)=(-1)^{kl}B_k(\Lambda^k(A)a,c).
\end{aligned}
$$

Since $B_k$ is nondegenerate, this proves (3).

(4) If $B$ is symmetric, then $A$ is the identity. If $B$ is skew-symmetric, then $Ax=-x$, so $\Lambda^k(A)a=(-1)^ka$, and the sign in (3)
is $(-1)^{kl+k}=(-1)^{k(l+1)}$. If $n=k+l$ is even, then $k(l+1)$ is even, because $l+1$ is even if $k$ is odd. If $n$ is odd, then
$G^{\mathsf T}=-G$ gives $\det G=(-1)^n\det G=-\det G$, so $2\det G=0$. As $\det G$ is a unit, $2=0$ in $R$, and signs do not matter.
:::

Let $E$ be an oriented Euclidean space of dimension $n$ with the inner product $\langle\cdot,\cdot\rangle$, and let $\nu$ be the volume form
of {prf:ref}`prop-normalised-volume-forms`(3). Then $\Delta=1$. So the star is an isometry from $\Lambda^k(E)$ to $\Lambda^{n-k}(E)$,
and

$$
a\wedge\star b=\langle a,b\rangle\,e_\nu,\qquad\star\star a=(-1)^{k(n-k)}a .
$$

The sign is $1$ for all $k$ if $n$ is odd, and it is $(-1)^k$ if $n$ is even. More generally let $B$ be a nondegenerate symmetric form on a
real vector space, let $q$ be the number of the vectors $b_i$ with $B(b_i,b_i)<0$ in an orthogonal basis $(b_1,\dots,b_n)$, and let
$\Delta=\pm1$. Then $\Delta=(-1)^q$ by {prf:ref}`prop-volume-forms-and-gram-determinants`(3), and $\star\star a=(-1)^{k(n-k)+q}a$.

The symmetry of $B$ is needed for the sign in the first formula of (4). Let $2\neq0$ in $R$, let $B$ be the alternating form on $R^2$ with
$B(e_1,e_2)=1$, and let $\nu(e_1\wedge e_2)=1$. Then $\Delta=1$ and $B(x,y)=\omega_\nu(x,y)$. So in degree $1$ the star is the identity, and
$\Delta\,\star\star x=x$ for all $x\in R^2$, though $(-1)^{kl}=-1$ for $k=l=1$.

**Other conventions.** For the same $B$ and $\nu$, other conditions than that in {prf:ref}`def-hodge-star` give other maps
from $\Lambda^k(M)$ to $\Lambda^l(M)$. If $B$ is symmetric, then each of the following ones is a multiple of the map $\star$ on this page.

1. The condition $a\wedge\star'b=B_k(a,b)\,e_\nu$ for all $a\in\Lambda^k(M)$ gives $\star'=\Delta\star$. This is item (1) of
   {prf:ref}`thm-identities-of-the-hodge-star`. The two maps agree if $\Delta=1$, and they have opposite signs for the Minkowski form in
   {prf:ref}`ex-hodge-star-of-minkowski-space`.
1. The condition $\star''a\wedge b=B_k(a,b)\,e_\nu$ for all $b\in\Lambda^k(M)$ gives the inverse of the star from $\Lambda^l(M)$ to
   $\Lambda^k(M)$, because $B_k(\star c,b)=\nu(c\wedge b)$ for $c\in\Lambda^l(M)$. If $B$ is symmetric, then $\star''=(-1)^{kl}\Delta\star$
   by {prf:ref}`thm-identities-of-the-hodge-star`(4).
1. The condition $B_l(\star'''a,c)=\nu(c\wedge a)$ for all $c\in\Lambda^l(M)$ gives $\star'''=(-1)^{kl}\star$.

The conditions in (1) and (2) define maps also if $B$ is degenerate, by {prf:ref}`thm-pairing-of-complementary-exterior-powers`(2). In
the Euclidean plane the first condition gives the same map as on this page, with $\star e_1=e_2$ and $\star e_2=-e_1$. The second and the
third one give $e_1\mapsto-e_2$ and $e_2\mapsto e_1$ in degree $1$, which is the rotation in the opposite direction. In the Euclidean space
of dimension three all four maps are equal, since $kl$ is even if $k+l=3$.

:::{prf:proposition} Change of the data
:label: prop-hodge-star-and-change-of-data

Let $M$, $B$, $\nu$, $k$, and $l$ be as in {prf:ref}`def-hodge-star`.

1. If $u$ is a unit of $R$, then $\star_{B,u\nu}=u\,\star_{B,\nu}$. In particular $\star_{B,-\nu}=-\star_{B,\nu}$.
1. Let $T$ be an automorphism of $M$, and let $C(x,y)=B(Tx,y)$ for $x,y\in M$. Then $C$ is a nondegenerate bilinear form,
   every nondegenerate bilinear form on $M$ arises from exactly one $T$, and $\star_{C,\nu}=\Lambda^l(T)^{-1}\circ\star_{B,\nu}$ on
   $\Lambda^k(M)$. In particular $\star_{uB,\nu}=u^{-l}\,\star_{B,\nu}$ for a unit $u$ of $R$. If $n=2k$, then the pairs $(uB,u^k\nu)$ and
   $(B,\nu)$ give the same star on $\Lambda^k(M)$.
1. Let $h\colon M\to M'$ be an isomorphism of modules, let $B'$ be a nondegenerate bilinear form and $\nu'$ a volume form on $M'$, and
   let $B(x,y)=B'(h(x),h(y))$ for $x,y\in M$ and $\nu=\nu'\circ\Lambda^n(h)$. Then
   $\Lambda^l(h)\circ\star_{B,\nu}=\star_{B',\nu'}\circ\Lambda^k(h)$. In particular, if $h$ is an automorphism of $M$ with
   $B(h(x),h(y))=B(x,y)$ for all $x,y\in M$, then $\det(h)^2=1$, and

   $$
   \star_{B,\nu}(\Lambda^k(h)a)=\det(h)\,\Lambda^l(h)(\star_{B,\nu}a)\qquad(a\in\Lambda^k(M)).
   $$
1. Let $M=M_1\oplus M_2$, where $M_1$ and $M_2$ have bases with $n_1$ and $n_2$ elements and $n=n_1+n_2$. Suppose that
   $B(x_1+x_2,y_1+y_2)=C(x_1,y_1)+D(x_2,y_2)$ for $x_i,y_i\in M_i$, with bilinear forms $C$ on $M_1$ and $D$ on $M_2$. Then $C$ and
   $D$ are nondegenerate. Let $\nu_1$ and $\nu_2$ be volume forms on $M_1$ and $M_2$, and regard $\Lambda(M_1)$ and $\Lambda(M_2)$ as
   subalgebras of $\Lambda(M)$. There is exactly one volume form on $M$ with the value $1$ at $e_{\nu_1}\wedge e_{\nu_2}$. Let $\nu$ be this
   volume form. For $a_1\in\Lambda^{k_1}(M_1)$ and $a_2\in\Lambda^{k_2}(M_2)$ with $k_1+k_2=k$ and $l_1=n_1-k_1$ we have

   $$
   \star_{B,\nu}(a_1\wedge a_2)=(-1)^{k_2l_1}\,(\star_{C,\nu_1}a_1)\wedge(\star_{D,\nu_2}a_2).
   $$
1. Let $R'$ be a commutative $R$-algebra and $M'=R'\otimes_RM$, and identify $\Lambda^j(M')$ with $R'\otimes_R\Lambda^j(M)$ for every
   $j$ as in {prf:ref}`prop-exterior-algebra-direct-sum`(2). Let $B'$ be the bilinear form on $M'$ with
   $B'(1\otimes x,1\otimes y)=B(x,y)1_{R'}$ for $x,y\in M$, and let $\nu'$ be the volume form on $M'$ with $\nu'(1\otimes a)=\nu(a)1_{R'}$
   for $a\in\Lambda^n(M)$. Then $B'$ is nondegenerate, and $\star_{B',\nu'}(1\otimes a)=1\otimes\star_{B,\nu}a$ for $a\in\Lambda^k(M)$.
:::

:::{prf:proof}
We use that the element $\star a$ is determined by the values $B_l(\star a,c)$ with $c\in\Lambda^l(M)$.

(1) We have $B_l(u\star_{B,\nu}a,\,c)=u\,\nu(a\wedge c)$.

(2) The map $x\mapsto C(x,\,\cdot\,)$ is the composite of $T$ with the isomorphism $\beta\colon x\mapsto B(x,\,\cdot\,)$. So $C$ is
nondegenerate, and a nondegenerate form $C$ arises exactly from the composite $T$ of $x\mapsto C(x,\,\cdot\,)$ with $\beta^{-1}$. For
products $d$ and $c$ of $l$ vectors, and so for all $c,d\in\Lambda^l(M)$, we have $C_l(d,c)=B_l(\Lambda^l(T)d,c)$. Hence

$$
C_l\bigl(\Lambda^l(T)^{-1}\star_{B,\nu}a,\;c\bigr)=B_l(\star_{B,\nu}a,c)=\nu(a\wedge c).
$$

If $T$ is the multiplication by $u$, then $\Lambda^l(T)$ is the multiplication by $u^l$. The last statement follows from this and (1), since
$u^k\cdot u^{-l}=1$ if $k=l$.

(3) Every element of $\Lambda^l(M')$ is $\Lambda^l(h)c$ with $c\in\Lambda^l(M)$, and

$$
B'_l\bigl(\Lambda^l(h)\star_{B,\nu}a,\;\Lambda^l(h)c\bigr)=B_l(\star_{B,\nu}a,c)
=\nu(a\wedge c)=\nu'\bigl(\Lambda^k(h)a\wedge\Lambda^l(h)c\bigr)
$$

by {prf:ref}`prop-bilinear-form-on-exterior-powers`(2) and because $\Lambda(h)$ is a homomorphism of algebras. This is the first
statement. In the special case let $M'=M$, $B'=B$, and let $\nu'$ be the given volume form $\nu$ on $M$. Then
$\nu'\circ\Lambda^n(h)=\det(h)\nu'$ by {prf:ref}`prop-volume-forms-and-gram-determinants`(2). So the first statement and (1) say that
$\Lambda^l(h)\circ\det(h)\star_{B,\nu'}=\star_{B,\nu'}\circ\Lambda^k(h)$. If $G$ and $P$ are the matrices of $B$ and $h$ with respect to a
basis of $M$, then $P^{\mathsf T}GP=G$, so $\det(h)^2\det G=\det G$, and $\det G$ is a unit.

(4) The homomorphism $\Lambda(M_i)\to\Lambda(M)$ is injective, because the projection $M\to M_i$ gives a left inverse. Let
$b=(b_1,\dots,b_{n_1})$ be a basis of $M_1$ and $c=(c_1,\dots,c_{n_2})$ a basis of $M_2$. The matrix of $B$ with respect to the basis
$(b_1,\dots,b_{n_1},c_1,\dots,c_{n_2})$ of $M$ consists of the matrices $G_1$ of $C$ and $G_2$ of $D$ on the diagonal and of zeros. So
its determinant is $\det(G_1)\det(G_2)$. This is a unit, so $\det G_1$ and $\det G_2$ are units, and $C$ and $D$ are nondegenerate. Let
$w_1$ and $w_2$ be the values of $\omega_{\nu_1}$ and $\omega_{\nu_2}$ at the bases $b$ and $c$. Then

$$
b_1\wedge\dots\wedge b_{n_1}\wedge c_1\wedge\dots\wedge c_{n_2}=w_1w_2\;e_{\nu_1}\wedge e_{\nu_2}.
$$

The left side is a basis of $\Lambda^n(M)$, and $w_1$ and $w_2$ are units, so $e_{\nu_1}\wedge e_{\nu_2}$ is a basis of $\Lambda^n(M)$. This
gives $\nu$, and $\omega_\nu$ has the value $w_1w_2$ at the basis $(b_1,\dots,b_{n_1},c_1,\dots,c_{n_2})$ of $M$. The basis that belongs to
it by {prf:ref}`prop-hodge-star-on-bases`(1) consists of the bases $b'$ and $c'$ that belong to $b$ and $c$. It suffices to consider
$a_1=b_H$ and $a_2=c_L$, where $H$ has $k_1$ and $L$ has $k_2$ elements. The product $b_H\wedge c_L$ belongs to the subset
$H'=H\cup\{n_1+j:j\in L\}$ of $\{1,\dots,n\}$. The exponent that defines $\varepsilon(H')$ is the sum of the exponents for $H$ and for $L$
and of $n_1-k_1$ for each of the $k_2$ elements of $L$. So $\varepsilon(H')=(-1)^{k_2l_1}\varepsilon(H)\varepsilon(L)$. By
{prf:ref}`prop-hodge-star-on-bases`(2)

$$
\star_{B,\nu}(b_H\wedge c_L)=(-1)^{k_2l_1}\,\varepsilon(H)\,\varepsilon(L)\,w_1\,w_2\;b'_{H^c}\wedge c'_{L^c}
=(-1)^{k_2l_1}(\star_{C,\nu_1}b_H)\wedge(\star_{D,\nu_2}c_L).
$$

(5) The map $\nu'$ is $\mathrm{id}\otimes\nu$, so it is an isomorphism. Let $(b_1,\dots,b_n)$ be a basis of $M$ and $(b'_1,\dots,b'_n)$ the
basis in {prf:ref}`prop-hodge-star-on-bases`(1). The elements $1\otimes b_i$ form a basis of $M'$. The determinant of the matrix of
$B'$ with respect to it is the image of a unit of $R$, so it is a unit of $R'$, and $B'$ is nondegenerate. The basis that belongs to
$(1\otimes b_1,\dots,1\otimes b_n)$ consists of the elements $1\otimes b'_i$, and the value of $\omega_{\nu'}$ at
$(1\otimes b_1,\dots,1\otimes b_n)$ is the image of $\omega_\nu(b_1,\dots,b_n)$. So the statement for $a=b_H$ follows from
{prf:ref}`prop-hodge-star-on-bases`(2), and both sides are linear in $a$.
:::

(sec-hodge-star-in-small-dimensions)=
## Dimensions two, three, and four

:::{prf:proposition} The star in dimensions two and three
:label: prop-hodge-star-in-dimensions-two-and-three

1. Let $M$ be a module with a basis of two elements, $B$ a nondegenerate bilinear form and $\nu$ a volume form on $M$, and
   $\Delta=\Delta_\nu(B)$. Let $J\colon M\to M$ be the star in degree $1$. For all $x,y\in M$

   $$
   \begin{aligned}
   &B(Jx,y)=\omega_\nu(x,y),\qquad B(Jx,x)=0,\qquad\Delta\,B(Jx,Jy)=B(x,y),\\
   &B(x,x)\,B(y,y)-B(x,y)\,B(y,x)=\Delta\,\omega_\nu(x,y)^2 .
   \end{aligned}
   $$

   If $B$ is symmetric, then $\Delta\,J(J(x))=-x$ for all $x\in M$.
1. In (1) let $(e_1,e_2)$ be a basis of $M$ with $B(e_1,e_1)=B(e_2,e_2)=1$, $B(e_1,e_2)=B(e_2,e_1)=0$, and $\omega_\nu(e_1,e_2)=1$. Then
   $\Delta=1$, $Je_1=e_2$, and $Je_2=-e_1$.
1. Let $(e_1,e_2,e_3)$ be the standard basis of $R^3$, let $x\cdot y$ and $x\times y$ be the products in {prf:ref}`ex-cross-product`,
   let $B(x,y)=x\cdot y$, and let $\nu(e_1\wedge e_2\wedge e_3)=1$. Then $\Delta_\nu(B)=1$, we have $\star\star=1$ in all degrees, and

   $$
   \star e_1=e_2\wedge e_3,\qquad\star e_2=-e_1\wedge e_3,\qquad\star e_3=e_1\wedge e_2.
   $$

   For all $x,y,z,w\in R^3$ we have $\star(x\wedge y)=x\times y$ and $\star(x\times y)=x\wedge y$, and

   $$
   (x\times y)\cdot z=\det(x,y,z),\qquad(x\times y)\cdot(z\times w)=(x\cdot z)(y\cdot w)-(x\cdot w)(y\cdot z).
   $$

   If $h$ is an automorphism of $R^3$ with $h(x)\cdot h(y)=x\cdot y$ for all $x,y\in R^3$, then $h(x)\times h(y)=\det(h)\,h(x\times y)$.
:::

:::{prf:proof}
(1) The first formula is the definition of the star, and $\omega_\nu(x,x)=0$. The third one is
{prf:ref}`thm-identities-of-the-hodge-star`(2). The fourth one is {prf:ref}`prop-volume-forms-and-gram-determinants`(3) for
$x_1=y_1=x$ and $x_2=y_2=y$. The last statement is {prf:ref}`thm-identities-of-the-hodge-star`(4) with $k=l=1$.

(2) We have $\Delta=1$ by {prf:ref}`prop-volume-forms-and-gram-determinants`(3). By {prf:ref}`prop-hodge-star-on-bases`(3) we
have $Je_1=\varepsilon(\{1\})e_2=e_2$ and $Je_2=\varepsilon(\{2\})e_1=-e_1$.

(3) The matrix of $B$ is the unit matrix, so $\Delta_\nu(B)=1$. As $k+l=3$, the product $kl$ is even, and $\star\star=1$ by
{prf:ref}`thm-identities-of-the-hodge-star`(4). The values of $\star e_i$ are given by {prf:ref}`prop-hodge-star-on-bases`(3),
since $\varepsilon(\{i\})=(-1)^{i-1}$. The formula $(x\times y)\cdot z=\det(x,y,z)$ is the expansion of the determinant by its third column
({prf:ref}`thm-laplace-expansion`). By the definition of the star and {prf:ref}`thm-determinant-top-exterior-power`(1)

$$
\star(x\wedge y)\cdot z=\nu(x\wedge y\wedge z)=\det(x,y,z)=(x\times y)\cdot z\qquad(z\in R^3),
$$

so $\star(x\wedge y)=x\times y$. We apply the star to this equation and get $\star(x\times y)=x\wedge y$. By
{prf:ref}`thm-identities-of-the-hodge-star`(2) with $k=2$ the number $(x\times y)\cdot(z\times w)$ is $B_2(x\wedge y,z\wedge w)$, and
this is the determinant on the right side. The last statement is {prf:ref}`prop-hodge-star-and-change-of-data`(3) for $a=x\wedge y$.
:::

In the Euclidean plane with the usual orientation, $J$ is the rotation by a right angle that takes $e_1$ to $e_2$, and $\omega_\nu(x,y)$ is
the area of the parallelogram with the sides $x$ and $y$, with a sign ({prf:ref}`prop-volume-in-euclidean-vector-spaces`(3)). The
formula with the squares in (1) becomes $\langle x,y\rangle^2+\omega_\nu(x,y)^2=\langle x,x\rangle\langle y,y\rangle$. In dimension three
the star identifies $\Lambda^2(\mathbb{R}^3)$ with $\mathbb{R}^3$. This identification depends on the orientation, and by the last statement
of (3) the vector product changes its sign under reflections, while $x\wedge y$ does not depend on any choice.

:::{prf:example} The star of Minkowski space
:label: ex-hodge-star-of-minkowski-space

Let $V=\mathbb{R}^4$ with the standard basis, written $(e_0,e_1,e_2,e_3)$, let

$$
B(x,y)=-x_0y_0+x_1y_1+x_2y_2+x_3y_3,
$$

and let $\nu$ be the volume form with $\nu(e_0\wedge e_1\wedge e_2\wedge e_3)=1$. Write $e_{ij}=e_i\wedge e_j$ and
$e_{ijm}=e_i\wedge e_j\wedge e_m$.

1. We have $\Delta_\nu(B)=-1$. On $\Lambda^k(V)$ we have $\star\star=-1$ for $k=0,2,4$ and $\star\star=1$ for $k=1,3$.
1. In degree $1$ we have $\star e_0=e_{123}$, $\star e_1=e_{023}$, $\star e_2=-e_{013}$, and $\star e_3=e_{012}$. In degree $2$

   $$
   \begin{aligned}
   \star e_{01}&=e_{23},&\star e_{02}&=-e_{13},&\star e_{03}&=e_{12},\\
   \star e_{23}&=-e_{01},&\star e_{13}&=e_{02},&\star e_{12}&=-e_{03}.
   \end{aligned}
   $$
1. The space $\Lambda^2(V)$, of dimension $6$ over $\mathbb{R}$, is a complex vector space of dimension $3$ with $(s+ti)a=sa+t\star a$
   for $s,t\in\mathbb{R}$. No $a\in\Lambda^2(V)$ with $a\neq0$ satisfies $\star a=ta$ with a real number $t$.
1. For every real number $c>0$ the form $cB$ with the volume form $c^2\nu$, whose discriminant is again $-1$, has the same star on
   $\Lambda^2(V)$ as $B$ and $\nu$.
1. If $B$ is replaced by the inner product $x_0y_0+x_1y_1+x_2y_2+x_3y_3$, then $\star\star=1$ on $\Lambda^2(V)$, and $\Lambda^2(V)$ is
   the direct sum of the spaces of the elements $a$ with $\star a=a$ and with $\star a=-a$. They have the bases

   $$
   (e_{01}+e_{23},\;e_{02}-e_{13},\;e_{03}+e_{12})\qquad\text{and}\qquad(e_{01}-e_{23},\;e_{02}+e_{13},\;e_{03}-e_{12}).
   $$
:::

:::{prf:proof}
(1) The determinant of the matrix of $B$ is $-1$, and $\Delta_\nu(B)$ is equal to it by
{prf:ref}`prop-volume-forms-and-gram-determinants`(3). By {prf:ref}`thm-identities-of-the-hodge-star`(4) we have
$\star\star=-(-1)^{k(4-k)}$, and $k(4-k)$ is even if and only if $k$ is even.

(2) We use {prf:ref}`prop-hodge-star-on-bases`(3) with $b_i=e_{i-1}$. The product of the numbers $q_j$ for the complement is $-1$ if
$e_0$ is one of the vectors of the complement, and $1$ otherwise. In degree $1$ the signs $\varepsilon$ for $e_0,e_1,e_2,e_3$ are
$1,-1,1,-1$. In degree $2$ they are $1,-1,1$ for $e_{01},e_{02},e_{03}$ and $1,-1,1$ for $e_{12},e_{13},e_{23}$.

(3) The equation $\star\star=-1$ in (1) says that the multiplication by $i$ has the square $-1$, so $\Lambda^2(V)$ is a complex vector
space, and its dimension over $\mathbb{C}$ is $6/2=3$. If $\star a=ta$ with a real number $t$, then $-a=\star\star a=t^2a$, so $(t^2+1)a=0$
and $a=0$.

(4) This is {prf:ref}`prop-hodge-star-and-change-of-data`(2) with $k=2$. The determinant of the matrix of $cB$ is $-c^4$, and
$(c^2\nu)(e_0\wedge e_1\wedge e_2\wedge e_3)=c^2$. So the discriminant is $-1$ by
{prf:ref}`prop-volume-forms-and-gram-determinants`(3).

(5) Now $\star e_H=\varepsilon(H)e_{H^c}$. So $\star e_{01}=e_{23}$, $\star e_{02}=-e_{13}$, and $\star e_{03}=e_{12}$, and since
$\star\star=1$ by {prf:ref}`thm-identities-of-the-hodge-star`(4), also $\star e_{23}=e_{01}$, $\star e_{13}=-e_{02}$, and
$\star e_{12}=e_{03}$. Hence the elements of the first list satisfy $\star a=a$, and those of the second list satisfy $\star a=-a$. Together
they are a basis of $\Lambda^2(V)$, and an element $a$ with $\star a=a$ and $\star a=-a$ is $0$.
:::

With the convention $a\wedge\star'b=B_k(a,b)\,e_\nu$ all signs in (2) are reversed, since $\star'=-\star$. If the form $-B$ is used instead
of $B$, with the same $\nu$, then the star does not change in degree $2$, and it changes its sign in the degrees $1$ and $3$, by
{prf:ref}`prop-hodge-star-and-change-of-data`(2) with $u=-1$.

% history

In 1862 Grassmann defined the complement of a product $E$ of some of the original units. The product of all units is $1$, and the complement
is the product $E'$ of the other units with the sign for which its product with $E$ is $1$. He extended the definition to all quantities by
linearity (Nos. 89 and 90, pp. 57–58 of {cite}`Grassmann1862`). He writes $|A$ for the complement of $A$ and proves that $||A=(-1)^{qr}A$ if $A$
has degree $q$ and its complement has degree $r$ (No. 92, p. 59 of {cite}`Grassmann1862`). He defines the inner product of two units as the
product of the first one and the complement of the second one, and proves that the same rule holds for any two quantities (Nos. 137 and 138, p. 107 of {cite}`Grassmann1862`). For two quantities of the same degree it is a number. It is $1$ for two equal products of units and $0$ for
two different ones, and it is symmetric (Nos. 141, 142, and 144, p. 109 of {cite}`Grassmann1862`). The inner product of a quantity with itself is
the sum of the squares of its coefficients (No. 146, p. 110 of {cite}`Grassmann1862`). From this he deduces that the inner product of two
products of $m$ factors is the determinant of the inner products of the factors (No. 175, p. 130 of {cite}`Grassmann1862`). So he starts from the
Euclidean case of {prf:ref}`thm-identities-of-the-hodge-star`(1) and arrives at the formula that defines the induced form on this page.
In space the complement of a segment is a plane area perpendicular to it, and the complement of the complement of a segment $a$ is $a$; he
remarks that in the plane it is $-a$ (Nos. 335 and 336, p. 210 of {cite}`Grassmann1862`).

For the equations of electrodynamics Minkowski introduced in 1908 the dual matrix $f^*$ of an alternating matrix $f$ with four rows. Its
entries are $f^*_{12}=f_{34}$, $f^*_{13}=f_{42}$, $f^*_{14}=f_{23}$, and so on (Vol. II, no. XXX, Section 11, (35), p. 376 of {cite}`Minkowski1911`). As he uses an imaginary time coordinate, the quadratic form of the metric is a sum of four squares, and $f^*$ is
given by the formula for the star in degree $2$ for such a sum. Scholz describes the use of such complements in the theory of relativity. He
remarks that Minkowski did not mention Grassmann, and that Sommerfeld explained the connection in 1910 (Section 2.2, pp. 12–13 of {cite}`Scholz2024`).

Hodge used the star for differential forms on Riemannian manifolds. In a paper of 1935, on manifolds of dimension $2m$, the coefficients $P$
of a harmonic integral $\phi$ of degree $p$ give a second tensor $P^*$ and a second integral $\phi^*$, and $(\phi^*)^*=(-1)^p\phi$
(pp. 260–261 of {cite}`Hodge1935`). In 1936 he defined the form $P^*$ associated with a form $P$ of degree $p$ in any dimension $n$, by a
formula in coordinates that agrees with {prf:ref}`def-hodge-star`, and stated that $(P^*)^*=(-1)^{p(n-p)}P$ (p. 485 of {cite}`Hodge1936`).
According to Scholz, the name of the Hodge star came into use in the years after 1936 (Section 3.4, p. 30 of {cite}`Scholz2024`).

A star for alternating forms is in a note of Ehresmann and Libermann of 1949. For a differential form $\Omega$ of degree $2$ and of rank
$2n$ on a manifold of dimension $2n$ they define the adjoint of a differential form by a contraction of $\Omega^n/n!$, and they state that
the square of this map is $1$ (p. 697 of {cite}`EhresmannLibermann1949`). Libermann took this up in 1955
(Section 4, (8) and (9), p. 206 of {cite}`Libermann1955`). For the adjoint with respect to a Riemannian metric she refers to a definition of
de Rham, and she gives the relation of the two adjoints for a metric that is compatible with $\Omega$
(Section 4, (11) and (12), p. 207 of {cite}`Libermann1955`). Tseng and Yau report that Brylinski introduced the symplectic star again
(p. 2 of {cite}`TsengYau2012`). They define it by the condition $a\wedge\star'b=B_k(a,b)\,e_\nu$ for the form that is inverse to $\omega$ and the
volume form $\omega^n/n!$, and state that its square is $1$ ((2.6), pp. 8–9 of {cite}`TsengYau2012`).

The texts used here choose different conditions for the star. Loomis and Sternberg use the condition of {prf:ref}`def-hodge-star` for
nondegenerate symmetric forms on real vector spaces (Chapter 7, Section 9, (9.2), p. 320 of {cite}`LoomisSternberg1990`), and so do Gallier and
Quaintance for Euclidean spaces (Proposition 34.15, p. 1250 of {cite}`GallierQuaintance2026`). In a course of Guillemin the star is given by the
first condition in the list of other conventions above, for nondegenerate forms on real vector spaces that need not be symmetric. One of the
examples there is that of an alternating form in dimension two, for which the star is the identity in degree $1$
(Lectures 21 and 22 of {cite}`Guillemin2005`). Kramer and Stroppel use the second condition of that list. They treat nondegenerate symmetric and
hermitian forms over arbitrary fields and an arbitrary isomorphism from the highest exterior power to the field, and they compute the square
of the star. In characteristic $2$ they assume that a symmetric form has an orthogonal basis, which excludes the alternating forms. For
symmetric forms it is the multiplication by $(-1)^{kl}\Delta$ (Sections 1.1, 1.2, 1.4, and 1.10, pp. 2–6 of {cite}`KramerStroppel2023`); this
agrees with {prf:ref}`thm-identities-of-the-hodge-star`(4), because $\star''=(-1)^{kl}\Delta\star$. In an introduction to a formulation
of the general theory of relativity, Krasnov uses that the star of bivectors of a space-time has the square $-1$ and is invariant under
conformal changes of the metric. There a bivector with complex coefficients is called self-dual if its star is its multiple by $i$
(p. 3 of {cite}`Krasnov2011`). Two of the texts have not been refereed: the book of Gallier and Quaintance is a manuscript, and the notes of
Guillemin's course were prepared by a student in the class.

% formalisation-note

The formalisation links to Mathlib on this page point to the files `BilinForm.lean`, `WedgePairing.lean`,
`HodgeStar.lean`, and `Orientation.lean` of the directory `Mathlib/LinearAlgebra/ExteriorPower` (by Kirill
Kondrashov and Oliver Nash), to the files `ExteriorPower.lean` (by Justus Springer), `Orientation.lean` (by Joseph Myers
and Heather Macbeth), and `TwoDim.lean` (by Heather Macbeth) of the directory `Mathlib/Analysis/InnerProductSpace`, and
to `Mathlib/LinearAlgebra/CrossProduct.lean` (by Martin Dvorak, Kyle Miller, and Eric Wieser). The Hodge star of Mathlib is the
star of this page: it is defined for a finite free module, a bilinear form for which $x\mapsto B(x,\,\cdot\,)$ is bijective, and an
isomorphism from the highest exterior power to the ring, by the same condition. The file of the star names the identity in
{prf:ref}`thm-identities-of-the-hodge-star`(2) and the identity $\Delta\,\star\star a=(-1)^{kl}a$ as tasks that are still open there. It
does not mention that the second one needs an assumption such as the symmetry of $B$. It can fail for alternating forms: by
{prf:ref}`thm-identities-of-the-hodge-star`(4) the sign is $1$ for them in all degrees, and so the identity is false in odd degrees $k$
if $2\neq0$ in $R$ and $\Lambda^k(M)\neq0$. The example after that theorem has $k=1$. For an oriented module Mathlib has the volume form
`exteriorPower.volOfOrientation`. This is an arbitrary choice among the volume forms that give the orientation, so neither it nor the
star `exteriorPower.hodgeStarOfOrientation`, which is private to its file, is normalised as in
{prf:ref}`prop-normalised-volume-forms`. The normalised form of a Euclidean space is `Orientation.volumeForm`, which is
defined separately, as an alternating form. In dimension two the rotation `Orientation.rightAngleRotation` is defined by the same
condition as the map $J$ on this page.

Tau Ceti (by the Tau Ceti contributors) continues this in two ways. For an oriented Euclidean space, the files in
`TauCeti/Analysis/InnerProductSpace/HodgeStar` take the star of Mathlib for the inner product and the normalised volume form. They
prove the rules for $\star$ in this case, where $\Delta=1$: the values on an orthonormal basis, the identities in items (1), (2), and (4) of
{prf:ref}`thm-identities-of-the-hodge-star`, the change of the orientation, and the behaviour under isometries. They also have the star
of alternating forms, and the files in `TauCeti/Geometry/Manifold/Riemannian/HodgeStar` have that of the differential forms on an
oriented Riemannian manifold. Over any commutative ring, the file `Volume.lean` of the directory
`TauCeti/LinearAlgebra/ExteriorPower` has the discriminant $\Delta_\nu(B)$, and `ExteriorStar.lean` has the map
$\star''$ in the list of other conventions above, with its values on an orthogonal basis and the proof that it is the inverse of the star of
Mathlib. Both files treat forms that are linear in the second variable and semilinear in the first one, for any endomorphism of the ring, so
hermitian forms are included. The explicit formula for the sign $\varepsilon(H)$ is in `TauCeti/Order/Hom/PowersetCard.lean`, and
the behaviour of the vector product under orthogonal matrices is in `TauCeti/LinearAlgebra/Matrix/CrossProduct.lean`. In neither
library were declarations found for the identities of the star with a general constant $\Delta$, for item (3) of
{prf:ref}`thm-identities-of-the-hodge-star`, for the star of an orthogonal sum, for the star after an extension of scalars other than
that from $\mathbb{R}$ to $\mathbb{C}$, and for Minkowski space.
