(sec-sesquilinear-forms)=
# Sesquilinear and reflexive forms, adjoints, and isometries

A sesquilinear form on a module is a function of two vectors that is linear in the first variable and, up to an automorphism of the ring
of scalars, linear in the second variable. If the automorphism is the identity, this is a bilinear form; if it is complex conjugation, the
inner product of a complex Hilbert space is an example. A form tells which vectors are orthogonal. If a linear map is applied to the first
variable, one can often apply another map to the second variable instead, the adjoint. The linear maps that preserve the form are its
isometries. For example, let $h(x,y)=x_1\overline{y_1}-x_2\overline{y_2}$ on $\mathbb{C}^2$. The adjoint of the map whose matrix has the
rows $(a,b)$ and $(c,d)$ has the matrix with the rows $(\bar a,-\bar c)$ and $(-\bar b,\bar d)$, and the map is an isometry if and only if
the second matrix is the inverse of the first.

Over a commutative ring some properties that are equivalent for forms on a finite-dimensional vector space have to be kept apart. The form
$2xy$ on $\mathbb{Z}$ is nondegenerate, but the linear form $x\mapsto x$ is not of the form $x\mapsto2xy$ with $y\in\mathbb{Z}$.

This page contains sesquilinear forms ({prf:ref}`def-sesquilinear-form`) and the types of forms for which orthogonality is a
symmetric relation ({prf:ref}`def-reflexive-form`); the matrices of forms, with criteria for nondegenerate and for perfect forms
({prf:ref}`prop-matrices-of-sesquilinear-forms`); the theorem that a reflexive form over a field is symmetric, alternating, or a
multiple of a Hermitian form if its radical does not have codimension $1$ ({prf:ref}`thm-classification-of-reflexive-forms`);
orthogonal complements ({prf:ref}`thm-orthogonal-complements-of-sesquilinear-forms`); adjoints
({prf:ref}`def-adjoint-of-a-linear-map-for-forms`) and isometries ({prf:ref}`def-isometry-of-forms`) with their rules
({prf:ref}`prop-adjoints-and-isometries-of-forms`); the Cauchy–Schwarz inequality for forms with values in an ordered ring
({prf:ref}`thm-cauchy-schwarz-for-nonnegative-forms`); and examples ({prf:ref}`ex-sesquilinear-forms`).

**Conventions.** On this page $R$ is a commutative ring with unit element, $\sigma\colon R\to R$ is an automorphism of the ring
$R$, $K$ is a field, and $M$ and $N$ are modules over $R$. If no other assumption is stated, a result holds for all such rings and
modules. A map $f\colon M\to N$ is *$\sigma$-semilinear* if it is additive and $f(ax)=\sigma(a)f(x)$ for all $a\in R$ and $x\in M$.
For a matrix $A$ with entries in $R$, the matrix $\sigma(A)$ has the entries $\sigma(a_{ij})$, and $A^{\mathsf T}$ is the transpose. Since
$\sigma$ is a homomorphism, $\sigma(AB)=\sigma(A)\sigma(B)$ and $\det\sigma(A)=\sigma(\det A)$. Elements of $R^n$ are columns, and
matrices of linear maps are as on the page Matrices of linear maps and the rank ([](#sec-matrices-of-linear-maps)). The convention
on the two variables is the one for inner products on the page Hilbert spaces ([](#sec-hilbert-spaces)). Over a noncommutative ring
one has to take an anti-automorphism for $\sigma$; this page needs determinants, and for a commutative ring the two notions agree.

(sec-sesquilinear-forms-and-types)=
## Sesquilinear forms and their types

:::{prf:definition} Sesquilinear forms
:label: def-sesquilinear-form

A *$\sigma$-sesquilinear form* on $M$ is a map $h\colon M\times M\to R$ that is additive in each variable and satisfies

$$
h(ax,by)=a\,\sigma(b)\,h(x,y)\quad(a,b\in R,\ x,y\in M).
$$

So $h$ is linear in the first variable and $\sigma$-semilinear in the second one, and for $\sigma=\mathrm{id}$ it is a bilinear form. For
a submodule $N$ of $M$ the submodules

$$
N^\perp=\{y\in M:h(x,y)=0\text{ for all }x\in N\}\quad\text{and}\quad{}^\perp N=\{x\in M:h(x,y)=0\text{ for all }y\in N\}
$$

of $M$ are the *right* and the *left orthogonal complement* of $N$, and $h|_N$ is the restriction of $h$ to $N\times N$. The
form $h$ is

1. *left separating* if ${}^\perp M=\{0\}$, *right separating* if $M^\perp=\{0\}$, and *nondegenerate* if it is both;
1. *perfect* if both maps

   $$
   M\to M^*,\ y\mapsto h(\,\cdot\,,y)\qquad\text{and}\qquad M\to M^*,\ x\mapsto\sigma^{-1}\circ h(x,\,\cdot\,)
   $$

   are bijective.

If $b_1,\dots,b_n$ is a basis of $M$, then $G=(h(b_i,b_j))\in M_n(R)$ is the *matrix* of $h$ with respect to this basis.
:::

The first map in (2) is $\sigma$-semilinear with the kernel $M^\perp$, and the second map is $\sigma^{-1}$-semilinear with the kernel
${}^\perp M$. So $h$ is right separating if and only if the first map is injective, $h$ is left separating if and only if the second map
is injective, and every perfect form is nondegenerate. For $\sigma=\mathrm{id}$ a perfect form is a perfect pairing of $M$ with itself
({prf:ref}`def-perfect-pairing`), and the nondegenerate forms on a vector space are those of
{prf:ref}`def-nondegenerate-bilinear-form`. Perfect forms are also called unimodular.

:::{prf:definition} Reflexive, alternating, and Hermitian forms
:label: def-reflexive-form

Let $h$ be a $\sigma$-sesquilinear form on $M$.

1. The form $h$ is *reflexive* if $h(x,y)=0$ implies $h(y,x)=0$ for all $x,y\in M$.
1. The form $h$ is *alternating* if $h(x,x)=0$ for all $x\in M$.
1. Let $\sigma^2=\mathrm{id}$. The form $h$ is *Hermitian* if $h(y,x)=\sigma(h(x,y))$ for all $x,y\in M$, and
   *skew-Hermitian* if $h(y,x)=-\sigma(h(x,y))$ for all $x,y\in M$. For $\sigma=\mathrm{id}$ these are the *symmetric* and the
   *skew-symmetric* forms.

If $h$ is reflexive, then $N^\perp={}^\perp N$ for every submodule $N$ of $M$, and this submodule is the *orthogonal complement* of
$N$. In this case $x,y\in M$ are *orthogonal* if $h(x,y)=0$, and $\operatorname{rad}h=M^\perp={}^\perp M$ is the *radical* of
$h$.
:::

A reflexive form is left separating if and only if it is right separating, and if and only if its radical is $\{0\}$. The word reflexive
has nothing to do with reflexive modules ({prf:ref}`def-dual-module`).

(sec-matrices-of-sesquilinear-forms)=
## Matrices of forms

:::{prf:proposition} Matrices of sesquilinear forms
:label: prop-matrices-of-sesquilinear-forms

Let $M$ be free with the basis $b_1,\dots,b_n$, and let $h$ be a $\sigma$-sesquilinear form on $M$ with the matrix $G$.

1. If $x,y\in M$ have the coordinate columns $\xi,\eta\in R^n$, then $h(x,y)=\xi^{\mathsf T}G\,\sigma(\eta)$. This gives a bijection
   between the $\sigma$-sesquilinear forms on $M$ and the matrices in $M_n(R)$. If $\sigma^2=\mathrm{id}$, then $h$ is Hermitian if and
   only if $G^{\mathsf T}=\sigma(G)$, and skew-Hermitian if and only if $G^{\mathsf T}=-\sigma(G)$.
1. Let $f\colon N\to M$ and $g\colon N'\to M$ be linear maps with the matrices $A$ and $B$, where $N$ and $N'$ are free with finite
   bases. If $x\in N$ and $y\in N'$ have the coordinate columns $\xi$ and $\eta$, then

   $$
   h(f(x),g(y))=\xi^{\mathsf T}\bigl(A^{\mathsf T}G\,\sigma(B)\bigr)\sigma(\eta).
   $$

   In particular, let $b'$ be another basis of $M$ with $n$ elements, and let $P$ be the matrix whose columns are the coordinates of the
   elements of $b'$ with respect to $b_1,\dots,b_n$. Then $h$ has the matrix $P^{\mathsf T}G\,\sigma(P)$ with respect to $b'$.
1. The following are equivalent: $h$ is left separating; $h$ is right separating; for $c\in R$ the equation $c\det G=0$ implies $c=0$.
   The form $h$ is perfect if and only if $\det G$ is a unit. So over a field the forms with $\det G\neq0$ are the nondegenerate forms, and
   they are perfect.
1. Let $k$ be a $\sigma$-sesquilinear form on a free module $L$ with a basis $(e_i)_{i\in I}$, where the set $I$ may be infinite, and
   let $k(e_i,e_j)=0$ for $i\neq j$. The following are equivalent: $k$ is left separating; $k$ is right separating; for $i\in I$ and
   $c\in R$ the equation $c\,k(e_i,e_i)=0$ implies $c=0$.
:::

:::{prf:proof}
(1) From $x=\sum_i\xi_ib_i$ and $y=\sum_j\eta_jb_j$ we get
$h(x,y)=\sum_{i,j}\xi_i\,\sigma(\eta_j)\,h(b_i,b_j)=\xi^{\mathsf T}G\,\sigma(\eta)$. For every matrix $G\in M_n(R)$ this formula defines a
$\sigma$-sesquilinear form, and its matrix is $G$. Now let $\sigma^2=\mathrm{id}$. Then $h'(x,y)=\sigma(h(y,x))$ is a
$\sigma$-sesquilinear form with the matrix $\sigma(G)^{\mathsf T}$. The form $h$ is Hermitian if and only if $h=h'$, that is,
$G=\sigma(G)^{\mathsf T}$, and skew-Hermitian if and only if $h=-h'$.

(2) By {prf:ref}`thm-matrices-and-linear-maps`(2) the coordinates of $f(x)$ and $g(y)$ are $A\xi$ and $B\eta$. So (1) gives
$h(f(x),g(y))=(A\xi)^{\mathsf T}G\,\sigma(B\eta)=\xi^{\mathsf T}A^{\mathsf T}G\,\sigma(B)\,\sigma(\eta)$. By
{prf:ref}`prop-change-of-basis`(1), $P$ is the matrix of $\mathrm{id}_M$ with respect to $b'$ and $b_1,\dots,b_n$, so the last
statement is the case $f=g=\mathrm{id}_M$.

(3) An element $y$ with the coordinates $\eta$ is in $M^\perp$ if and only if $h(b_i,y)=0$ for all $i$, that is, $G\,\sigma(\eta)=0$. An
element $x$ with the coordinates $\xi$ is in ${}^\perp M$ if and only if $h(x,b_j)=0$ for all $j$, that is, $G^{\mathsf T}\xi=0$. Since
$\sigma$ is bijective on $R^n$ and $\det G^{\mathsf T}=\det G$, the first statement follows from a property of an arbitrary matrix
$A\in M_n(R)$: there is $\zeta\in R^n$ with $\zeta\neq0$ and $A\zeta=0$ if and only if there is $c\in R$ with $c\neq0$ and $c\det A=0$.

If $\zeta\neq0$ and $A\zeta=0$, then $\det(A)\,\zeta=\operatorname{adj}(A)A\zeta=0$, and we take for $c$ a coordinate of $\zeta$ that is
not $0$. Conversely, let $c\neq0$ and $c\det A=0$. Let $r$ be the largest number for which $A$ has an $r$-minor $\delta$ with
$c\delta\neq0$. There is such a number, since $1$ is the only $0$-minor, and $r<n$. Let $\delta$ belong to the set $I$ of rows and the set
$J$ of columns. We choose a column $l\notin J$ and write $J\cup\{l\}=\{j_1<\dots<j_{r+1}\}$. For $1\leq s\leq r+1$ let $\delta_s$ be the
$r$-minor of $A$ for the rows in $I$ and the columns $j_1,\dots,j_{r+1}$ without $j_s$. Let $\zeta\in R^n$ have the coordinates
$\zeta_{j_s}=(-1)^{1+s}c\,\delta_s$, and $\zeta_j=0$ for $j\notin J\cup\{l\}$. The coordinate of $\zeta$ at $l$ is $\pm c\delta\neq0$. By
{prf:ref}`thm-laplace-expansion` the $i$-th coordinate of $A\zeta$ is

$$
c\sum_{s=1}^{r+1}(-1)^{1+s}a_{ij_s}\delta_s=c\det A_i,
$$

where the first row of $A_i\in M_{r+1}(R)$ is $(a_{ij_1},\dots,a_{ij_{r+1}})$ and the other rows are those of $A$ with the indices in $I$,
restricted to the columns in $J\cup\{l\}$. If $i\in I$, then $A_i$ has two equal rows and $\det A_i=0$. If $i\notin I$, then $\det A_i$
is, up to the sign, an $(r+1)$-minor of $A$, and $c\det A_i=0$ by the choice of $r$. So $A\zeta=0$.

A linear form $\varphi$ on $M$ is given by the column $(\varphi(b_i))_i$, and every column in $R^n$ occurs. In these coordinates the first
map of {prf:ref}`def-sesquilinear-form`(2) is $\eta\mapsto G\,\sigma(\eta)$, and the second one is
$\xi\mapsto\sigma^{-1}(G^{\mathsf T}\xi)$. Since $\sigma$ is bijective on $R^n$, both maps are bijective if and only if multiplication by
$G$ and by $G^{\mathsf T}$ is bijective on $R^n$. By {prf:ref}`cor-invertible-matrices`(1) this means that $\det G$ is a unit.

(4) For $x=\sum_i\xi_ie_i$ and $y=\sum_i\eta_ie_i$ we have $k(x,e_j)=\xi_j\,k(e_j,e_j)$ and $k(e_j,y)=\sigma(\eta_j)\,k(e_j,e_j)$. If the
third condition holds and $x\in{}^\perp L$ or $y\in L^\perp$, then all coordinates of $x$ or of $y$ are $0$. If $c\neq0$ and
$c\,k(e_j,e_j)=0$, then $ce_j$ is a nonzero element of ${}^\perp L$, and $\sigma^{-1}(c)e_j$ is a nonzero element of $L^\perp$.
:::

For $\sigma=\mathrm{id}$ the formula in (1) and the last statement of (2) are {prf:ref}`prop-gram-matrix`(1) and (2), the criterion
for symmetric and skew-symmetric forms is {prf:ref}`prop-gram-matrix`(3), and for vector spaces (3) is the equivalence of the five
conditions in {prf:ref}`thm-nondegenerate-bilinear-forms`. The equivalence of left and right separating forms in (3) needs a finite
basis: it fails for free modules of infinite rank and for finitely generated modules that are not free, by
{prf:ref}`ex-sesquilinear-forms`(3). If $\sigma^2=\mathrm{id}$, then the condition $G^{\mathsf T}=\sigma(G)$ in (1) says that $G$ is
Hermitian in the sense of {prf:ref}`def-hermitian-matrix` for the involution $\sigma$. The form $(x,y)\mapsto y^*Ax$ on $R^n$, where
$y^*=\sigma(y)^{\mathsf T}$, has the matrix $A^{\mathsf T}$ with respect to the standard basis.

(sec-classification-of-reflexive-forms)=
## Reflexive forms

Symmetric and alternating bilinear forms are reflexive. The next theorem shows that over a field there are few other reflexive forms.

:::{prf:theorem} Reflexive forms over fields
:label: thm-classification-of-reflexive-forms

Let $h$ be a $\sigma$-sesquilinear form on $M$.

1. If $h$ is alternating, then $h(y,x)=-h(x,y)$ for all $x,y\in M$. Alternating, Hermitian, and skew-Hermitian forms are reflexive.
1. If $R$ is an integral domain, $\sigma\neq\mathrm{id}$, and $h$ is alternating, then $h=0$.
1. Let $R=K$, let $h$ be reflexive, and let $\dim(M/\operatorname{rad}h)\geq2$. Then $\sigma^2=\mathrm{id}$. If $\sigma=\mathrm{id}$,
   then $h$ is symmetric or alternating. If $\sigma\neq\mathrm{id}$, then there is $c\in K$ with $c\neq0$ such that $ch$ is Hermitian.
1. Let $R=K$. The reflexive forms $h$ with $\dim(M/\operatorname{rad}h)=1$ are the maps
   $h(x,y)=\lambda\,\varphi(x)\,\sigma(\varphi(y))$, where $\varphi\neq0$ is a linear form on $M$ and $\lambda\in K$, $\lambda\neq0$. If
   $\sigma^2=\mathrm{id}$, then $\lambda^{-1}h$ is Hermitian.
:::

:::{prf:proof}
(1) If $h$ is alternating, then $0=h(x+y,x+y)=h(x,y)+h(y,x)$. In all three cases $h(y,x)$ is $-h(x,y)$ or $\pm\sigma(h(x,y))$, so it is
$0$ if $h(x,y)=0$.

(2) Let $x,y\in M$ and $a\in R$. By (1) we have $h(y,ax)=-h(ax,y)=-a\,h(x,y)$ and $h(y,ax)=\sigma(a)\,h(y,x)=-\sigma(a)\,h(x,y)$. So
$(a-\sigma(a))\,h(x,y)=0$. Since $R$ is an integral domain and $\sigma(a)\neq a$ for some $a$, we get $h(x,y)=0$.

(3) For $y\in M$ we consider the linear forms $\varphi_y(x)=h(x,y)$ and $\psi_y(x)=\sigma^{-1}(h(y,x))$ on $M$. Since $h$ is reflexive,
they have the same kernel. If $y\notin\operatorname{rad}h$, then $\varphi_y\neq0$, and there is $e\in M$ with $\varphi_y(e)=1$. The
element $x-\varphi_y(x)e$ is in the kernel of $\varphi_y$ for every $x\in M$, so $\psi_y=n(y)\varphi_y$ with $n(y)=\psi_y(e)\in K$. This
number is not $0$, and it is determined by $y$.

We show that $n$ is constant. Let $y,z\in M$ be not in $\operatorname{rad}h$. First let $\varphi_y$ and $\varphi_z$ be linearly
independent. Then $\varphi_{y+z}=\varphi_y+\varphi_z\neq0$, so $y+z\notin\operatorname{rad}h$, and

$$
n(y+z)(\varphi_y+\varphi_z)=\psi_{y+z}=\psi_y+\psi_z=n(y)\varphi_y+n(z)\varphi_z.
$$

Hence $n(y)=n(y+z)=n(z)$. Now let $\varphi_y$ and $\varphi_z$ be linearly dependent, so that they are multiples of each other. Let
$y_1,y_2\in M$ be linearly independent modulo $\operatorname{rad}h$. If $a\varphi_{y_1}+b\varphi_{y_2}=0$, then
$\sigma^{-1}(a)y_1+\sigma^{-1}(b)y_2\in\operatorname{rad}h$ and $a=b=0$. So $\varphi_{y_1}$ and $\varphi_{y_2}$ are linearly independent,
and one of them, say $\varphi_w$, is not a multiple of $\varphi_y$. By the first case $n(y)=n(w)=n(z)$.

Let $\mu=\sigma(n(y))$ for the elements $y\notin\operatorname{rad}h$. Then

$$
h(y,x)=\mu\,\sigma(h(x,y))\quad(x,y\in M),
$$

since both sides are $0$ if $y\in\operatorname{rad}h$. If we use this formula twice, we get $h(x,y)=\mu\,\sigma(\mu)\,\sigma^2(h(x,y))$.
The form $h\neq0$ takes all values in $K$, since $h(ax,y)=a\,h(x,y)$. The value $1$ gives $\mu\,\sigma(\mu)=1$, and then $\sigma^2(a)=a$
for all $a\in K$.

If $\sigma=\mathrm{id}$, then $\mu^2=1$ and $\mu=\pm1$. For $\mu=1$ the form is symmetric. For $\mu=-1$ we have $2h(x,x)=0$ for all
$x\in M$. So $h$ is alternating if the characteristic of $K$ is not $2$, and otherwise $-1=1$ and $h$ is symmetric.

If $\sigma\neq\mathrm{id}$, let $c=a+\sigma(\mu)\sigma(a)$ with $a\in K$. Then $\mu c=\mu a+\sigma(a)=\sigma(c)$, so
$ch(y,x)=c\mu\,\sigma(h(x,y))=\sigma(ch(x,y))$, and $ch$ is Hermitian. We can choose $a$ with $c\neq0$: otherwise $a=1$ gives
$\sigma(\mu)=-1$, and then $a-\sigma(a)=0$ for all $a\in K$, in contradiction to $\sigma\neq\mathrm{id}$.

(4) Let $h(x,y)=\lambda\,\varphi(x)\,\sigma(\varphi(y))$. This is a $\sigma$-sesquilinear form. Its value $h(x,y)$ is $0$ if and only if
$\varphi(x)=0$ or $\varphi(y)=0$, so it is reflexive with the radical $\ker\varphi$, and $M/\ker\varphi$ has the dimension $1$.
Conversely, let $h$ be reflexive and $\dim(M/\operatorname{rad}h)=1$. We choose $e\in M$ with $e\notin\operatorname{rad}h$. Every $x\in M$
is in exactly one way the sum of $\varphi(x)e$ with $\varphi(x)\in K$ and an element of $\operatorname{rad}h$, and $\varphi$ is a linear
form. So $h(x,y)=\varphi(x)\,\sigma(\varphi(y))\,h(e,e)$, and $\lambda=h(e,e)\neq0$ since $h\neq0$. If $\sigma^2=\mathrm{id}$, then
$\sigma(\varphi(x)\,\sigma(\varphi(y)))=\varphi(y)\,\sigma(\varphi(x))$, so $\lambda^{-1}h$ is Hermitian.
:::

The hypothesis on the dimension in (3) is needed for the conclusion $\sigma^2=\mathrm{id}$, by {prf:ref}`ex-sesquilinear-forms`(5). In
characteristic $2$ an alternating bilinear form is also symmetric. If $\sigma^2=\mathrm{id}\neq\sigma$ and $h$ is skew-Hermitian on a
vector space over $K$, then $(a-\sigma(a))h$ is Hermitian for every $a\in K$, and $a-\sigma(a)\neq0$ for some $a$. So in this case the
skew-Hermitian forms are multiples of Hermitian forms.

(sec-orthogonal-complements-of-sesquilinear-forms)=
## Orthogonal complements

:::{prf:theorem} Orthogonal complements for sesquilinear forms
:label: thm-orthogonal-complements-of-sesquilinear-forms

Let $h$ be a $\sigma$-sesquilinear form on $M$, and let $N$ be a submodule of $M$.

1. If the map $N\to N^*$, $y\mapsto h(\,\cdot\,,y)|_N$, is bijective, for instance if $h|_N$ is perfect, then $M=N\oplus N^\perp$:
   every element of $M$ is in exactly one way the sum of an element of $N$ and an element of $N^\perp$.
1. If $h$ is reflexive and $M=N\oplus N^\perp$, then $h(x+u,y+v)=h(x,y)+h(u,v)$ for $x,y\in N$ and $u,v\in N^\perp$, and
   $\operatorname{rad}h=\operatorname{rad}(h|_N)\oplus\operatorname{rad}(h|_{N^\perp})$. So $h$ is nondegenerate if and only if $h|_N$ and
   $h|_{N^\perp}$ are.
1. Let $R=K$, and let $N$ have finite dimension; the dimension of $M$ may be infinite. Then

   $$
   \dim(M/N^\perp)=\dim N-\dim(N\cap{}^\perp M)\qquad\text{and}\qquad{}^\perp(N^\perp)=N+{}^\perp M.
   $$

   The following are equivalent: $h|_N$ is nondegenerate; $N\cap N^\perp=\{0\}$; $M=N\oplus N^\perp$.
1. Let $R$ be an integral domain, and let $(v_i)_{i\in I}$ be a family in $M$ with $h(v_i,v_j)=0$ for $i\neq j$ and $h(v_i,v_i)\neq0$
   for all $i$. Then the family is linearly independent. If moreover $R=K$, the set $I$ is finite, and $N$ is generated by the $v_i$, then
   $M=N\oplus N^\perp$, and the component in $N$ of $z\in M$ is $\sum_{i\in I}\sigma^{-1}\bigl(h(v_i,z)\,h(v_i,v_i)^{-1}\bigr)v_i$.
:::

:::{prf:proof}
(1) Let $z\in M$. The restriction of the linear form $x\mapsto h(x,z)$ to $N$ is equal to $h(\,\cdot\,,y)|_N$ for exactly one $y\in N$.
This equality means that $h(x,z-y)=0$ for all $x\in N$. So there is exactly one $y\in N$ with $z-y\in N^\perp$.

(2) Since $h$ is reflexive, $h(x,v)=0$ and $h(u,y)=0$, and the formula follows. The restrictions of $h$ to $N$ and to $N^\perp$ are
reflexive. An element $y+v$ with $y\in N$ and $v\in N^\perp$ is in $\operatorname{rad}h$ if and only if $h(x,y)+h(u,v)=0$ for all $x\in N$
and $u\in N^\perp$. With $u=0$ and with $x=0$ we see that this means $y\in\operatorname{rad}(h|_N)$ and
$v\in\operatorname{rad}(h|_{N^\perp})$.

(3) The map $\psi\colon M\to M^*$, $\psi(x)=\sigma^{-1}\circ h(x,\,\cdot\,)$, is $\sigma^{-1}$-semilinear with the kernel ${}^\perp M$.
The image of a subspace is a subspace, since $\sigma^{-1}$ is bijective, and $\psi$ sends a basis of a complement of $N\cap{}^\perp M$ in
$N$ to a basis of $\Phi=\psi(N)$. So $\dim\Phi=\dim N-\dim(N\cap{}^\perp M)$. The common zeros of the elements of $\Phi$ are the elements
of $N^\perp$, so $N^\perp=\Phi_0$ in the notation of {prf:ref}`def-dual-annihilator`. By
{prf:ref}`thm-finite-codimension-duality`(1) we have $\dim(M/N^\perp)=\dim\Phi$, and a linear form on $M$ that vanishes on $N^\perp$ is
an element of $\Phi$. Now $x\in{}^\perp(N^\perp)$ means that $\psi(x)$ vanishes on $N^\perp$, that is, $\psi(x)\in\psi(N)$, and this means
$x\in N+{}^\perp M$.

The subspace $N\cap N^\perp$ is the right orthogonal complement of $N$ for the form $h|_N$. So $N\cap N^\perp=\{0\}$ means that $h|_N$ is
right separating. By {prf:ref}`prop-matrices-of-sesquilinear-forms`(3) this is the case if and only if $h|_N$ is nondegenerate, and
then $h|_N$ is perfect and (1) gives $M=N\oplus N^\perp$. Conversely, $M=N\oplus N^\perp$ implies $N\cap N^\perp=\{0\}$.

(4) If $\sum_ia_iv_i=0$ with $a_i\in R$, almost all of them $0$, then $0=h(\sum_ia_iv_i,v_j)=a_j\,h(v_j,v_j)$, so $a_j=0$ for all
$j\in I$. Now let $R=K$, let $I$ be finite, and let $y$ be the given sum. Then $h(v_j,y)=h(v_j,z)\,h(v_j,v_j)^{-1}h(v_j,v_j)=h(v_j,z)$ for
all $j\in I$, so $z-y\in N^\perp$. By {prf:ref}`prop-matrices-of-sesquilinear-forms`(4) the form $h|_N$ is nondegenerate, and
$M=N\oplus N^\perp$ by (3).
:::

If $h$ is nondegenerate and $M$ has finite dimension, then (3) says that $\dim N+\dim N^\perp=\dim M$ and ${}^\perp(N^\perp)=N$; for
symmetric and alternating bilinear forms this is {prf:ref}`thm-bilinear-orthogonal-complement`. If $h$ is reflexive, then
$(N^\perp)^\perp=N+\operatorname{rad}h$. In (3) the space $N$ must have finite dimension: by {prf:ref}`ex-bilinear-forms`(3) the space
$M=K[t]$ with the form $\sum_ia_ib_i$ has a subspace $N\neq M$ of codimension $1$ with $N^\perp=\{0\}$, so that $h|_N$ is nondegenerate,
but $M\neq N\oplus N^\perp$ and $(N^\perp)^\perp\neq N$.

(sec-adjoints-and-isometries-of-forms)=
## Adjoints and isometries

:::{prf:definition} Adjoint of a linear map for forms
:label: def-adjoint-of-a-linear-map-for-forms

Let $h$ and $k$ be $\sigma$-sesquilinear forms on $M$ and on $N$, and let $f\colon M\to N$ be linear. A map $g\colon N\to M$ is an
*adjoint* of $f$ with respect to $h$ and $k$ if

$$
k(f(x),y)=h(x,g(y))\quad\text{for all }x\in M\text{ and }y\in N.
$$

If $f$ has exactly one adjoint, it is denoted by $f^*$. An endomorphism $f$ of $M$ is *self-adjoint* for $h$ if $h(f(x),y)=h(x,f(y))$
for all $x,y\in M$, and *skew-adjoint* if $h(f(x),y)=-h(x,f(y))$ for all $x,y\in M$.
:::

For bounded operators and the inner products of Hilbert spaces this is the adjoint of {prf:ref}`def-hilbert-adjoint`. The transpose
of a linear map, which is a map $N^*\to M^*$, is denoted by $f^*$ on other pages ({prf:ref}`def-dual-module`). The two are related:
let $D_h\colon M\to M^*$ be the map $y\mapsto h(\,\cdot\,,y)$, and let $f'$ be the transpose of $f$. Then $g$ is an adjoint of $f$ if and
only if $D_h\circ g=f'\circ D_k$.

:::{prf:definition} Isometries of forms
:label: def-isometry-of-forms

Let $h$ and $k$ be $\sigma$-sesquilinear forms on $M$ and on $N$. An *isometry* from $h$ to $k$ is a linear map $f\colon M\to N$ with

$$
k(f(x),f(y))=h(x,y)\quad\text{for all }x,y\in M.
$$

It need not be injective or surjective. The forms $h$ and $k$ are *isometric* if there is a bijective isometry from $h$ to $k$. The
bijective isometries from $h$ to $h$ form a group under composition, the *isometry group* of $h$.
:::

An isometry of quadratic forms is bijective by definition ({prf:ref}`def-quadratic-form`). If $2$ is invertible in $R$, then the
bijective isometries from a symmetric bilinear form $B$ to a symmetric bilinear form $B'$ are the isometries of the quadratic forms
$B(x,x)$ and $B'(x,x)$, by {prf:ref}`prop-quadratic-and-bilinear-forms`(3).

:::{prf:proposition} Rules for adjoints and isometries
:label: prop-adjoints-and-isometries-of-forms

Let $h$ and $k$ be $\sigma$-sesquilinear forms on $M$ and on $N$, and let $f\colon M\to N$ be linear.

1. If $h$ is right separating, then $f$ has at most one adjoint, and an adjoint of $f$ is linear. If the map $M\to M^*$,
   $y\mapsto h(\,\cdot\,,y)$, is bijective, for instance if $h$ is perfect, then $f$ has exactly one adjoint.
1. Let $h$, $k$, and a form $l$ on a module $P$ be right separating $\sigma$-sesquilinear forms. If $f,f'\colon M\to N$ and
   $g\colon N\to P$ are linear maps that have adjoints, and $a\in R$, then

   $$
   (f+f')^*=f^*+f'^*,\qquad(af)^*=\sigma^{-1}(a)f^*,\qquad(g\circ f)^*=f^*\circ g^*.
   $$

   If $\sigma^2=\mathrm{id}$, and $h$ and $k$ are both Hermitian or both skew-Hermitian, then $f$ is the adjoint of $f^*$.
1. Let $M$ and $N$ be free with finite bases, let $G$ and $H$ be the matrices of $h$ and $k$, let $A$ be the matrix of $f$, and let
   $A'$ be the matrix of a linear map $g\colon N\to M$. Then $g$ is an adjoint of $f$ if and only if $A^{\mathsf T}H=G\,\sigma(A')$. If $G$
   is invertible, then $f^*$ has the matrix $\sigma^{-1}(G^{-1}A^{\mathsf T}H)$.
1. Let $f$ be an isometry from $h$ to $k$. If $h$ is left or right separating, then $f$ is injective. If $h$ is right separating and
   $f$ has the adjoint $f^*$, then $f^*\circ f=\mathrm{id}_M$. Conversely, a linear map $f$ that has an adjoint $g$ with
   $g\circ f=\mathrm{id}_M$ is an isometry.
1. In the situation of (3), $f$ is an isometry from $h$ to $k$ if and only if $A^{\mathsf T}H\,\sigma(A)=G$. If $M$ is free with a
   finite basis and $h$ is nondegenerate, then every isometry $u$ from $h$ to $h$ is bijective, and $\det(u)\,\sigma(\det u)=1$.
1. If $f$ is a bijective isometry from $h$ to $k$, then $u\mapsto f\circ u\circ f^{-1}$ is an isomorphism from the isometry group of
   $h$ to the isometry group of $k$. If $a\in R$ is a unit, then $h$ and $ah$ have the same isometry group.
1. Let $R$ be an integral domain, let $\sigma^2=\mathrm{id}$, and let $h$ and $k$ be Hermitian. Suppose that $\sigma\neq\mathrm{id}$ or
   $2\neq0$ in $R$. If $k(f(x),f(x))=h(x,x)$ for all $x\in M$, then $f$ is an isometry from $h$ to $k$.
:::

:::{prf:proof}
(1) Let $g$ and $g'$ be adjoints of $f$. Then $h(x,g(y)-g'(y))=0$ for all $x\in M$, so $g(y)=g'(y)$. For $y,y'\in N$ and $b,b'\in R$ we
have

$$
\begin{aligned}
h(x,g(by+b'y'))&=\sigma(b)\,k(f(x),y)+\sigma(b')\,k(f(x),y')\\
&=h(x,b\,g(y)+b'g(y'))
\end{aligned}
$$

for all $x\in M$, so $g$ is linear. If $y\mapsto h(\,\cdot\,,y)$ is bijective, then $h$ is right separating, and for every $y\in N$ the
linear form $x\mapsto k(f(x),y)$ on $M$ is $h(\,\cdot\,,g(y))$ for some $g(y)\in M$. The map $g$ is an adjoint of $f$.

(2) By (1) it suffices to check that the maps on the right are adjoints. This follows from

$$
\begin{aligned}
k((f+f')(x),y)&=h(x,f^*(y))+h(x,f'^*(y)),\\
k(af(x),y)&=a\,h(x,f^*(y))=h(x,\sigma^{-1}(a)f^*(y)),\\
l(g(f(x)),z)&=k(f(x),g^*(z))=h(x,f^*(g^*(z)))
\end{aligned}
$$

for $x\in M$, $y\in N$, and $z\in P$. In the last statement let $\varepsilon=1$ if the forms are Hermitian and $\varepsilon=-1$ if they
are skew-Hermitian. Then $h(f^*(y),x)=\varepsilon\,\sigma(h(x,f^*(y)))=\varepsilon\,\sigma(k(f(x),y))=k(y,f(x))$.

(3) Let $\xi$ and $\eta$ be the coordinates of $x\in M$ and $y\in N$. By {prf:ref}`prop-matrices-of-sesquilinear-forms`(2), applied
to $k$ and the maps $f$ and $\mathrm{id}_N$ and to $h$ and the maps $\mathrm{id}_M$ and $g$, we have
$k(f(x),y)=\xi^{\mathsf T}A^{\mathsf T}H\,\sigma(\eta)$ and $h(x,g(y))=\xi^{\mathsf T}G\,\sigma(A')\,\sigma(\eta)$. These are equal for
all $x$ and $y$ if and only if the two matrices are equal. If $G$ is invertible, then $h$ is perfect by
{prf:ref}`prop-matrices-of-sesquilinear-forms`(3), so $f^*$ exists by (1), and the equation can be solved for $A'$.

(4) If $f(z)=0$, then $h(z,y)=k(f(z),f(y))=0$ and $h(y,z)=k(f(y),f(z))=0$ for all $y\in M$, so $z=0$ if $h$ is left or right separating.
If $g$ is an adjoint of $f$, then $k(f(x),f(y))=h(x,g(f(y)))$ for all $x,y\in M$. So $f$ is an isometry if $g\circ f=\mathrm{id}_M$, and
the converse holds if $h$ is right separating.

(5) By {prf:ref}`prop-matrices-of-sesquilinear-forms`(2) the form $(x,y)\mapsto k(f(x),f(y))$ on $M$ has the matrix
$A^{\mathsf T}H\,\sigma(A)$, which gives the first statement. Let $u$ be an isometry from $h$ to $h$ with the matrix $A$, and let
$d=\det u=\det A$. The equation $A^{\mathsf T}G\,\sigma(A)=G$ gives $(d\,\sigma(d)-1)\det G=0$. By
{prf:ref}`prop-matrices-of-sesquilinear-forms`(3) we get $d\,\sigma(d)=1$. So $d$ is a unit, and $u$ is bijective by
{prf:ref}`prop-determinant-endomorphism`(3).

(6) If $f$ and $f'$ are bijective isometries from $h$ to $k$ and from $k$ to $l$, then $f'\circ f$ and $f^{-1}$ are isometries from $h$ to
$l$ and from $k$ to $h$. So $u\mapsto f\circ u\circ f^{-1}$ maps the isometry group of $h$ to that of $k$. This map is a homomorphism of
groups, and $v\mapsto f^{-1}\circ v\circ f$ is its inverse. If $a$ is a unit, then $ah(u(x),u(y))=ah(x,y)$ is equivalent to
$h(u(x),u(y))=h(x,y)$.

(7) The map $e(x,y)=k(f(x),f(y))-h(x,y)$ is a Hermitian $\sigma$-sesquilinear form on $M$, and it is alternating. If
$\sigma\neq\mathrm{id}$, then $e=0$ by {prf:ref}`thm-classification-of-reflexive-forms`(2). If $\sigma=\mathrm{id}$, then
$e(x,y)=e(y,x)=-e(x,y)$ by {prf:ref}`thm-classification-of-reflexive-forms`(1), so $2e(x,y)=0$, and $e=0$ since $R$ is an integral
domain with $2\neq0$.
:::

For matrices (6) says the following: if $G'=P^{\mathsf T}G\,\sigma(P)$ with an invertible matrix $P\in M_n(R)$, then $A\mapsto P^{-1}AP$
is an isomorphism from the group of the invertible matrices $A\in M_n(R)$ with $A^{\mathsf T}G\,\sigma(A)=G$ to the group of those with
$A^{\mathsf T}G'\sigma(A)=G'$. For nonnegative forms on real and complex spaces (7) is {prf:ref}`prop-polarization`(3). If
$\sigma\neq\mathrm{id}$, then (7) holds for all $\sigma$-sesquilinear forms $h$ and $k$ and without the condition $\sigma^2=\mathrm{id}$,
by the same proof. If $\sigma=\mathrm{id}$ and $2=0$ in $R$, then (7) is false: for a symmetric and alternating form $h=k\neq0$ the map
$f=0$ satisfies the hypothesis. If $h$ is right separating but $y\mapsto h(\,\cdot\,,y)$ is not surjective, then an adjoint need not
exist. For the form $\sum_ia_ib_i$ on $K[t]$ the map $f(p)=p(1)$, with the constant polynomial $p(1)$ as its value, has no adjoint $g$:
the coefficient of $t^i$ in $g(1)$ would be $h(t^i,g(1))=h(f(t^i),1)=1$ for every $i$.

(sec-cauchy-schwarz-for-nonnegative-forms)=
## The Cauchy–Schwarz inequality

If $\sigma^2=\mathrm{id}$ and $h$ is a Hermitian form, then $h(x,x)$ is in the subring $\{a\in R:\sigma(a)=a\}$ of $R$. If this subring is
ordered, one can ask whether $h(x,x)\geq0$. Examples are an ordered field with $\sigma=\mathrm{id}$, the field $\mathbb{C}$ with complex
conjugation, and the subrings $\mathbb{Z}$ and $\mathbb{Z}[i]$ of these fields.

:::{prf:theorem} Cauchy–Schwarz inequality for nonnegative forms
:label: thm-cauchy-schwarz-for-nonnegative-forms

Let $R$ be an integral domain with $\sigma^2=\mathrm{id}$, let the subring $R_0=\{a\in R:\sigma(a)=a\}$ be an ordered ring, and let $h$ be
a Hermitian $\sigma$-sesquilinear form on $M$ with $h(x,x)\geq0$ for all $x\in M$. Let $x,y\in M$.

1. The elements $h(x,y)\,\sigma(h(x,y))$ and $h(x,x)\,h(y,y)$ of $R_0$ satisfy

   $$
   h(x,y)\,\sigma(h(x,y))\leq h(x,x)\,h(y,y).
   $$
1. We have $h(x,x)=0$ if and only if $x\in\operatorname{rad}h$. So $h$ is nondegenerate if and only if $h(z,z)>0$ for all $z\in M$ with
   $z\neq0$.
1. Equality holds in (1) if and only if there are $a,b\in R$, not both $0$, with $ax+by\in\operatorname{rad}h$. So if $h$ is
   nondegenerate, equality holds if and only if $ax+by=0$ for some $a,b\in R$ that are not both $0$.
1. Let $\sigma=\mathrm{id}$, and let $B$ be a bilinear form on $M$, not necessarily symmetric, with $B(z,z)\geq0$ for all $z\in M$.
   Then $B(x,y)\,B(y,x)\leq B(x,x)\,B(y,y)$.
:::

:::{prf:proof}
In the ordered ring $R_0$ a product of two positive elements is positive, since $R$ has no zero divisors, and a sum of two positive
elements is positive, so that $2c\leq0$ implies $c\leq0$ and $2c=0$ implies $c=0$.

(1) Let $\alpha=h(x,x)$, $\beta=h(x,y)$, and $\gamma=h(y,y)$, so $h(y,x)=\sigma(\beta)$. For $z=\sigma(\beta)x-\alpha y$ we get

$$
\begin{aligned}
h(z,z)&=\beta\,\sigma(\beta)\,\alpha-\alpha\,\beta\,\sigma(\beta)-\alpha\,\beta\,\sigma(\beta)+\alpha^2\gamma\\
&=\alpha\,(\alpha\gamma-\beta\,\sigma(\beta)).
\end{aligned}
$$

This is not negative. If $\alpha>0$, then $\alpha\gamma-\beta\,\sigma(\beta)\geq0$. If $\gamma>0$, we exchange $x$ and $y$. If
$\alpha=\gamma=0$, then $0\leq h(x-\beta y,x-\beta y)=-2\beta\,\sigma(\beta)$, so $\beta\,\sigma(\beta)\leq0=\alpha\gamma$.

(2) If $x\in\operatorname{rad}h$, then $h(x,x)=0$. Conversely, let $h(x,x)=0$, let $y\in M$, and let $\beta=h(x,y)$. Then
$\beta\,\sigma(\beta)\leq0$ by (1). First suppose that there is $z\in M$ with $h(z,z)>0$. Then
$\beta\,\sigma(\beta)\,h(z,z)=h(\beta z,\beta z)\geq0$, so $\beta\,\sigma(\beta)$ is not negative. Hence $\beta\,\sigma(\beta)=0$ and
$\beta=0$. Now suppose that $h(z,z)=0$ for all $z\in M$, so that $h$ is alternating. If $\sigma\neq\mathrm{id}$, then $h=0$ by
{prf:ref}`thm-classification-of-reflexive-forms`(2). If $\sigma=\mathrm{id}$, then $\beta=h(y,x)=-\beta$ by
{prf:ref}`thm-classification-of-reflexive-forms`(1), so $2\beta=0$ and $\beta=0$. In all cases $h(x,y)=0$ for all $y\in M$, that is,
$x\in\operatorname{rad}h$. The form $h$ is reflexive by {prf:ref}`thm-classification-of-reflexive-forms`(1), so it is nondegenerate if
and only if $\operatorname{rad}h=\{0\}$.

(3) We use the notation of (1). Let $\alpha\gamma=\beta\,\sigma(\beta)$. If $\alpha=0$, then $x\in\operatorname{rad}h$ by (2), and we take
$a=1$ and $b=0$. If $\alpha\neq0$, then $h(z,z)=0$, so $z=\sigma(\beta)x-\alpha y\in\operatorname{rad}h$ by (2), and the coefficient of
$y$ is not $0$. Conversely, let $ax+by\in\operatorname{rad}h$. Then $a\alpha+b\,\sigma(\beta)=h(ax+by,x)=0$ and
$a\beta+b\gamma=h(ax+by,y)=0$. Hence

$$
\begin{aligned}
a\,(\alpha\gamma-\beta\,\sigma(\beta))&=\gamma\,(a\alpha+b\,\sigma(\beta))-\sigma(\beta)\,(a\beta+b\gamma)=0,\\
b\,(\alpha\gamma-\beta\,\sigma(\beta))&=\alpha\,(a\beta+b\gamma)-\beta\,(a\alpha+b\,\sigma(\beta))=0,
\end{aligned}
$$

and $\alpha\gamma=\beta\,\sigma(\beta)$ if $a\neq0$ or $b\neq0$.

(4) Let $\alpha=B(x,x)$, $\beta=B(x,y)$, $\beta'=B(y,x)$, and $\gamma=B(y,y)$. For $z=\beta x-\alpha y$ the same computation gives
$0\leq B(z,z)=\alpha\,(\alpha\gamma-\beta\beta')$. So the inequality holds if $\alpha>0$, and by exchanging $x$ and $y$ also if
$\gamma>0$. If $\alpha=\gamma=0$, then $0\leq B(x\pm y,x\pm y)=\pm(\beta+\beta')$, so $\beta'=-\beta$ and $\beta\beta'=-\beta^2\leq0$.
:::

For real and complex vector spaces (1), and (3) for nondegenerate forms, are {prf:ref}`prop-cauchy-schwarz`. The proof above uses
no division and no square roots, which need not exist in $R$. The condition that the values $h(x,x)$ are not negative is also a condition
on $\sigma$: if $h(z,z)>0$ for some $z\in M$, then $a\,\sigma(a)\,h(z,z)=h(az,az)\geq0$, so $a\,\sigma(a)\geq0$ for all $a\in R$.

(sec-examples-of-sesquilinear-forms)=
## Examples

:::{prf:example} Sesquilinear forms with special properties
:label: ex-sesquilinear-forms

1. Let $B$ be the bilinear form on $K^2$ whose matrix $G$ has the rows $(1,1)$ and $(0,1)$. It is nondegenerate, and it is not
   reflexive: $B(e_2,e_1)=0$ and $B(e_1,e_2)=1$. For $N=Ke_1$ the right orthogonal complement is $N^\perp=K(e_1-e_2)$, and the left one is
   ${}^\perp N=Ke_2$. We have ${}^\perp(N^\perp)=N$, but $(N^\perp)^\perp=Ke_2\neq N$. Let $f$ be the linear map with $f(e_1)=e_1$ and
   $f(e_2)=0$. By {prf:ref}`prop-adjoints-and-isometries-of-forms`(3) the matrix of $f^*$ has the rows $(1,1)$ and $(0,0)$, and the
   matrix of $(f^*)^*$ has the rows $(0,0)$ and $(1,1)$, so $(f^*)^*\neq f$.
1. The form $h(x,y)=2xy$ on $\mathbb{Z}$ is nondegenerate, but it is not perfect, since the determinant $2$ of its matrix is not a unit
   of $\mathbb{Z}$. The same formula on $\mathbb{Q}$ defines a perfect form.
1. Let $L$ be the vector space over $K$ with the basis $e_0,e_1,e_2,\dots$, and let $k$ be the bilinear form with $k(e_{j+1},e_j)=1$
   for $j\geq0$ and $k(e_i,e_j)=0$ for $i\neq j+1$. It is right separating, since $k(e_{j+1},y)$ is the coordinate of $y$ at $e_j$. It is
   not left separating, since $k(e_0,y)=0$ for all $y\in L$. The same happens for finitely generated modules that are not free. Let
   $S=K[s,t]/(s^2,st,t^2)$, let $M=K^2$ be the module over $S$ on which $s$ and $t$ act as $0$, and let $h(x,y)=(x_1s+x_2t)\,y_1\in S$.
   This is a bilinear form over $S$, since the products of $s$ and $t$ with $s$ and $t$ are $0$ in $S$. If $h(x,(1,0))=0$, then
   $x_1s+x_2t=0$ and $x=0$, so $h$ is left separating. But $h(x,(0,1))=0$ for all $x\in M$, so $h$ is not right separating.
1. On $K^2$ with $K=\mathbb{F}_4$ and $\sigma(a)=a^2$ we consider the form $h(x,y)=x_1y_1^2+x_2y_2^2$. It is Hermitian, its matrix is
   $1_2$, and it is nondegenerate. Since $a^3=1$ for $a\neq0$, we have $h(x,x)=1$ if exactly one coordinate of $x$ is not $0$, and
   $h(x,x)=0$ otherwise. For the subspace $N$ generated by $e_1+e_2$ we get $h(e_1+e_2,y)=(y_1+y_2)^2$ and $N^\perp=N$, so $h|_N=0$. An
   isometry $u$ from $h$ to $h$ sends $e_1$ and $e_2$ to multiples of two different vectors of the basis $e_1,e_2$, with factors that are
   not $0$: this follows from $h(u(e_i),u(e_i))=1$ and $h(u(e_1),u(e_2))=0$. All maps of this type are isometries, so the isometry group of
   $h$ has $2\cdot3^2=18$ elements.
1. Let $K=\mathbb{F}_8$ and $\sigma(a)=a^2$. The form $h(x,y)=xy^2$ on the vector space $K$ is reflexive, but
   $\sigma^2\neq\mathrm{id}$. So the hypothesis $\dim(M/\operatorname{rad}h)\geq2$ cannot be omitted in
   {prf:ref}`thm-classification-of-reflexive-forms`(3).
1. For $h(x,y)=x_1\overline{y_1}-x_2\overline{y_2}$ on $\mathbb{C}^2$ the matrix $A$ with the rows $(\frac53,\frac43i)$ and
   $(-\frac43i,\frac53)$ is the matrix of an isometry from $h$ to $h$. By {prf:ref}`prop-adjoints-and-isometries-of-forms`(3) the
   matrix of its adjoint has the rows $(\frac53,-\frac43i)$ and $(\frac43i,\frac53)$, and this is $A^{-1}$.
:::

% history

Hermite introduced Hermitian forms for the arithmetic of the numbers $a+bi$ with integers $a$ and $b$, as he says in a note of 1855
(p. 481 of the reprint of {cite}`Hermite1855`). In his second memoir on quadratic forms, of 1854, he studied the forms
$Avv_0+Bvw_0+B_0wv_0+Cww_0$, where $v_0$ and $w_0$ are the complex conjugates of $v$ and $w$, the coefficients $A$ and $C$ are real, and
$B$ and $B_0$ are conjugate. He replaced $v$ and $w$ by linear expressions with complex coefficients, and $v_0$ and $w_0$ by the conjugate
expressions, and found that $BB_0-AC$ is multiplied by the product of the determinants of the two substitutions
(pp. 237–239 of the reprint of {cite}`Hermite1854Second`). For $n=2$ this follows from the formula for a change of the basis in
{prf:ref}`prop-matrices-of-sesquilinear-forms`(2) by taking determinants. The note of 1855 contains the definition for $n$ pairs of
conjugate variables and the statement that the equation $\det(G-\theta1_n)=0$, where $G$ is a complex matrix with
$G^{\mathsf T}=\overline G$, has only real roots (pp. 479–481 of the reprint of {cite}`Hermite1855`).

In his book of 1957 Artin asks for which bilinear forms $h(x,y)=0$ implies $h(y,x)=0$, and he finds the symmetric and the alternating
forms. An appendix contains the answer for forms that belong to an anti-automorphism of a skew field, if the dimension modulo the radical
is at least $2$ (Chapter III, Section 2, pp. 110–114 of {cite}`Artin1957`). The same proof for bilinear forms is in the notes of Conrad
(Theorem 1.17, pp. 4–5 of {cite}`ConradBilinearForms`), which also treat the adjoint with respect to a nondegenerate bilinear form
(Section 3, pp. 20–24 of {cite}`ConradBilinearForms`).

Knapp treats bilinear forms over fields, Hermitian and skew-Hermitian forms over the complex numbers, and the groups of matrices that
preserve a form (Chapter VI, Sections 1, 4, and 5, pp. 249–252 and 258–262 of {cite}`Knapp2016a`); the Schwarz inequality and the adjoint for
inner product spaces are in an earlier chapter of his book (Chapter III, Propositions 3.1 and 3.13, pp. 92 and 100 of {cite}`Knapp2016a`).
Garrett considers Hermitian and skew-Hermitian forms over division algebras with an involution, with the same convention on the variables
as on this page (Section 7.2, pp. 106–109 of {cite}`Garrett1997`). Bayer-Fluckiger, First, and Moldovan study sesquilinear forms over
arbitrary rings with an involution, which need not be Hermitian; in their paper the first variable is the semilinear one
(Section 1, p. 2 of {cite}`BayerFluckigerFirstMoldovan2014`). The criterion for separating forms in
{prf:ref}`prop-matrices-of-sesquilinear-forms`(3) is a case of McCoy's theorem, which says when a matrix over a commutative ring
defines an injective map (Chapter II, Theorem 5.22(2), p. 51 of {cite}`LombardiQuitte2024`). The notes of Conrad are expository notes that have
not been refereed.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra`. Semilinear forms in two
variables, reflexive forms, separating forms, adjoints, and the Cauchy–Schwarz inequality are in `SesquilinearForm/Basic.lean`
(by Andreas Swerdlow), orthogonal complements in `SesquilinearForm/Orthogonal.lean` (by Moritz Doll, Christopher Hoskin, and
Martin Winter) and in `BilinearForm/Orthogonal.lean` (by Andreas Swerdlow and Kexing Ying), and the matrices in
`Matrix/SesquilinearForm.lean` (by Anne Baanen, Kexing Ying, and Moritz Doll). The criterion for Hermitian forms is in
`SesquilinearForm/Star.lean` (by Etienne Marion), perfect pairings are in `PerfectPairing/Basic.lean` (by Oliver Nash
and Yaël Dillies), and the uniqueness and the existence of the adjoint for bilinear forms are in `BilinearForm/Properties.lean`
(by Andreas Swerdlow and Kexing Ying). The kernel of a matrix whose determinant is a zero divisor is in
`Matrix/Nonsingular.lean` (by Junyan Xu), and isometries are in `BilinearForm/Isometry.lean` and
`BilinearForm/IsometryEquiv.lean` (by Sahan Wijetunga). In Mathlib a Hermitian form $B$ is semilinear in the first variable, so
that $(x,y)\mapsto B(y,x)$ is a Hermitian form in the sense of this page. The definition of an adjoint pair in Mathlib is stated for forms
that are semilinear in the second variable, as on this page. Many of the results are proved there only for bilinear forms. The
Cauchy–Schwarz inequality is proved for bilinear forms over an ordered commutative ring, and in `Matrix/PosDef.lean` (by
Alexander Bentkamp and Mohanad Ahmed) for positive definite matrices over a commutative ring with an involution. A part of the results for
semilinear forms is in Tau Ceti (by the Tau Ceti contributors), in the directory `TauCeti/LinearAlgebra`: dimensions of
complements, adjoints, and isometry groups in the folder `SesquilinearForm`, the change of the basis for semilinear variables in
`BilinearMap/GramCongruence.lean`, and the formulas for isometries of bilinear forms in `BilinearForm/Isometry.lean`.
The classification of reflexive forms over fields was not found in either library.
