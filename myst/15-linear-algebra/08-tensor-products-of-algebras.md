(sec-tensor-products-of-algebras)=
# Extension of scalars and tensor products of algebras

Extension of scalars turns a module over a commutative ring $R$ into a module over a commutative
$R$-algebra $S$, in the way in which a real vector space is made into a complex one. For an
$R$-module $M$ the new module is the tensor product $S\otimes_RM$. The tensor product
$A\otimes_RB$ of two $R$-algebras is again an algebra, and if $A$ and $B$ are commutative, it is
their coproduct in the category of commutative $R$-algebras.

This page contains extension of scalars ({prf:ref}`def-extension-of-scalars`), its universal
property ({prf:ref}`thm-extension-of-scalars-universal-property`), and its behaviour with respect
to bases, tensor products, and flatness ({prf:ref}`prop-extension-of-scalars`). Examples are the
complexification of a real vector space and the torsion of an abelian group
({prf:ref}`ex-extension-of-scalars`). The second part contains the tensor product of algebras
({prf:ref}`def-tensor-product-of-algebras`), its universal property
({prf:ref}`thm-tensor-product-of-algebras-universal-property`), associativity and extension of
scalars for algebras ({prf:ref}`prop-tensor-product-of-algebras-isomorphisms`), and tensor
products with polynomial rings, matrix rings, and quotients
({prf:ref}`prop-tensor-products-of-standard-algebras`). Examples are tensor products of fields and
of the quaternions ({prf:ref}`ex-tensor-products-of-fields`).

**Conventions.** On this page $R$ is a commutative ring with unit element. An *algebra* over $R$, or $R$-algebra, is a ring $A$
with unit element together with a homomorphism of rings $R\to A$ whose values commute with all elements of $A$; it makes $A$ an $R$-module,
and the multiplication $A\times A\to A$ is $R$-bilinear. The zero ring is allowed. Homomorphisms of algebras are linear and preserve the
unit element. A *commutative $R$-algebra* is an $R$-algebra that is a commutative ring. If $S$ is a commutative $R$-algebra, then every
$S$-module $N$ is also an $R$-module, by $ax=(a\cdot1_S)x$ for $a\in R$ and $x\in N$; this is *restriction of scalars*. The symbol
$\otimes$ without a subscript means $\otimes_R$. Tensor products of modules and bases are as on [](#sec-tensor-products-of-modules).

(sec-extension-of-scalars)=
## Extension of scalars

:::{prf:definition} Extension of scalars
:label: def-extension-of-scalars

Let $S$ be a commutative $R$-algebra, let $L$ be an $S$-module, and let $M$ be an $R$-module. For $s\in S$ let $\mu_s\colon L\to L$ be the
multiplication by $s$. The $R$-module $L\otimes_RM$ is an $S$-module with $su=(\mu_s\otimes\mathrm{id}_M)(u)$, so that
$s(l\otimes x)=sl\otimes x$. For $L=S$ the $S$-module $S\otimes_RM$ is said to arise from $M$ by *extension of scalars* to $S$. If
$f\colon M\to M'$ is $R$-linear, then $\mathrm{id}_S\otimes f\colon S\otimes_RM\to S\otimes_RM'$ is $S$-linear.
:::

:::{prf:theorem} Universal property of extension of scalars
:label: thm-extension-of-scalars-universal-property

Let $S$ be a commutative $R$-algebra, $M$ an $R$-module, and $N$ an $S$-module. For every $R$-linear map $f\colon M\to N$ there is exactly
one $S$-linear map $\widehat f\colon S\otimes_RM\to N$ with $\widehat f(1\otimes x)=f(x)$ for all $x\in M$. It has the values
$\widehat f(s\otimes x)=sf(x)$. The map $f\mapsto\widehat f$ is an isomorphism
$$
\operatorname{Hom}_R(M,N)\cong\operatorname{Hom}_S(S\otimes_RM,N)
$$
of $S$-modules, natural in $M$ and $N$. So extension of scalars is left adjoint to restriction of scalars.
:::

:::{prf:proof}
The map $(s,x)\mapsto sf(x)$ is $R$-bilinear, so there is an $R$-linear map $\widehat f$ with $\widehat f(s\otimes x)=sf(x)$. It is
$S$-linear, since $\widehat f(s'(s\otimes x))=s'sf(x)$ and the pure tensors generate $S\otimes_RM$. An $S$-linear map with the values $f(x)$
at $1\otimes x$ has the value $sf(x)$ at $s\otimes x=s(1\otimes x)$, so there is only one. The map $f\mapsto\widehat f$ is $S$-linear, where
$(sf)(x)=sf(x)$, and its inverse takes $h$ to $x\mapsto h(1\otimes x)$. If $g\colon M'\to M$ is $R$-linear and $k\colon N\to N'$ is
$S$-linear, then $\widehat{kfg}$ and $k\widehat f(\mathrm{id}_S\otimes g)$ have the same values at $1\otimes x'$, so they are equal.
:::

:::{prf:proposition} Properties of extension of scalars
:label: prop-extension-of-scalars

Let $S$ be a commutative $R$-algebra, and let $M$ and $N$ be $R$-modules.

1. If $(e_i)_{i\in I}$ is a basis of $M$, then $(1\otimes e_i)_{i\in I}$ is a basis of the $S$-module $S\otimes_RM$. If $(e_i)_{i\in I}$
   generates $M$, then $(1\otimes e_i)_{i\in I}$ generates the $S$-module $S\otimes_RM$.
1. For every $S$-module $L$ there is an isomorphism of $S$-modules

   $$
   L\otimes_S(S\otimes_RM)\to L\otimes_RM,\qquad l\otimes(s\otimes x)\mapsto sl\otimes x.
   $$

   It is natural in $L$. In particular $T\otimes_S(S\otimes_RM)\cong T\otimes_RM$, as $T$-modules, for every commutative $S$-algebra $T$.
1. There is an isomorphism of $S$-modules
   $S\otimes_R(M\otimes_RN)\to(S\otimes_RM)\otimes_S(S\otimes_RN)$ with $s\otimes(x\otimes y)\mapsto s\bigl((1\otimes x)\otimes(1\otimes y)\bigr)$.
1. If $M$ is a flat $R$-module, then $S\otimes_RM$ is a flat $S$-module.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-tensor-product-free-modules`(1), with the factors exchanged ({prf:ref}`prop-tensor-product-isomorphisms`(1)),
every element of $S\otimes_RM$ has exactly one expression $\sum_is_i\otimes e_i=\sum_is_i(1\otimes e_i)$ with $s_i\in S$, almost all zero.
The second statement follows from {prf:ref}`thm-tensor-product-universal-property`(1).

(2) For $l\in L$ the $R$-linear map $x\mapsto l\otimes x$ from $M$ to the $S$-module $L\otimes_RM$ gives an $S$-linear map
$h_l\colon S\otimes_RM\to L\otimes_RM$ with $h_l(s\otimes x)=sl\otimes x$ by {prf:ref}`thm-extension-of-scalars-universal-property`. The
map $(l,u)\mapsto h_l(u)$ is $S$-bilinear, so it gives the $S$-linear map in the statement. The map $(l,x)\mapsto l\otimes(1\otimes x)$ is
$R$-bilinear, so it gives an $R$-linear map $L\otimes_RM\to L\otimes_S(S\otimes_RM)$. Since $l\otimes(s\otimes x)=sl\otimes(1\otimes x)$ in
$L\otimes_S(S\otimes_RM)$, the two maps are inverse to each other. If $L=T$ is an algebra, the map is $T$-linear, and the naturality in $L$
can be seen on the generators.

(3) The map $(x,y)\mapsto(1\otimes x)\otimes(1\otimes y)$ is $R$-bilinear, so {prf:ref}`thm-tensor-product-universal-property`(2)
and {prf:ref}`thm-extension-of-scalars-universal-property` give the $S$-linear map in the statement. For $y\in N$ let
$k_y\colon S\otimes_RM\to S\otimes_R(M\otimes_RN)$ be the $S$-linear map $\mathrm{id}_S\otimes(x\mapsto x\otimes y)$. The map $y\mapsto k_y$
is $R$-linear and has values in the $S$-module $\operatorname{Hom}_S(S\otimes_RM,S\otimes_R(M\otimes_RN))$, so it gives an $S$-linear map
$v\mapsto k_v$ on $S\otimes_RN$ with $k_{t\otimes y}(s\otimes x)=ts\otimes(x\otimes y)$. The map $(u,v)\mapsto k_v(u)$ is $S$-bilinear and
gives an $S$-linear map $(S\otimes_RM)\otimes_S(S\otimes_RN)\to S\otimes_R(M\otimes_RN)$. The two maps are inverse to each other, as one
sees on the elements $s\otimes(x\otimes y)$ and $(s\otimes x)\otimes(t\otimes y)=st\bigl((1\otimes x)\otimes(1\otimes y)\bigr)$.

(4) Let $f\colon L'\to L$ be an injective $S$-linear map. By (2) the map $f\otimes\mathrm{id}$ on $L'\otimes_S(S\otimes_RM)$ corresponds to
the map $f\otimes\mathrm{id}_M$ on $L'\otimes_RM$, which is injective since $M$ is flat over $R$.
:::

:::{prf:example} Complexification and torsion
:label: ex-extension-of-scalars

1. Let $K$ be a subfield of a field $L$, and let $V$ be a vector space over $K$. Then $\dim_L(L\otimes_KV)=\dim_KV$.
1. For a real vector space $V$ the complex vector space $\mathbb{C}\otimes_{\mathbb{R}}V$ is the *complexification* of $V$. Each of
   its elements can be written in exactly one way as $1\otimes x+i\otimes y$ with $x,y\in V$.
1. Let $M$ be an abelian group. The kernel of the homomorphism $M\to\mathbb{Q}\otimes_{\mathbb{Z}}M$, $x\mapsto1\otimes x$, consists of
   the elements of finite order.

:::

:::{prf:proof}
(1) follows from {prf:ref}`thm-existence-of-bases` and {prf:ref}`prop-extension-of-scalars`(1), and (2) from
{prf:ref}`thm-tensor-product-free-modules`(1) for the basis $(1,i)$ of $\mathbb{C}$ over $\mathbb{R}$. For (3) apply
{prf:ref}`prop-localisation-flat`(1) to the set of the nonzero integers, for which the ring of fractions is $\mathbb{Q}$.
:::

(sec-algebra-tensor-products)=
## Tensor products of algebras

:::{prf:definition} Tensor product of algebras
:label: def-tensor-product-of-algebras

Let $A$ and $B$ be $R$-algebras. The *tensor product of the algebras* $A$ and $B$ is the module $A\otimes B$ with the $R$-bilinear
multiplication for which
$$
(a\otimes b)(a'\otimes b')=aa'\otimes bb'\qquad(a,a'\in A,\ b,b'\in B).
$$
It exists: if $\rho_c$ denotes the multiplication from the right by $c$, then $(a',b')\mapsto\rho_{a'}\otimes\rho_{b'}$ is a bilinear map
from $A\times B$ to $\operatorname{Hom}_R(A\otimes B,A\otimes B)$ and gives a linear map $t'\mapsto\rho_{t'}$ on $A\otimes B$, and
$tt'=\rho_{t'}(t)$ has the stated values. It is determined by these values, since the pure tensors generate $A\otimes B$. For the same
reason it is associative and has the unit element $1\otimes1$, and $A\otimes B$ is an $R$-algebra.
:::

:::{prf:theorem} Universal property of the tensor product of algebras
:label: thm-tensor-product-of-algebras-universal-property

Let $A$ and $B$ be $R$-algebras.

1. The maps $\iota_A\colon A\to A\otimes B$, $a\mapsto a\otimes1$, and $\iota_B\colon B\to A\otimes B$, $b\mapsto1\otimes b$, are
   homomorphisms of algebras, and $\iota_A(a)\iota_B(b)=a\otimes b=\iota_B(b)\iota_A(a)$ for all $a\in A$ and $b\in B$.
1. Let $C$ be an $R$-algebra, and let $f\colon A\to C$ and $g\colon B\to C$ be homomorphisms of algebras with $f(a)g(b)=g(b)f(a)$ for all
   $a\in A$ and $b\in B$. There is exactly one homomorphism of algebras $h\colon A\otimes B\to C$ with $h\iota_A=f$ and $h\iota_B=g$. It has
   the values $h(a\otimes b)=f(a)g(b)$.
1. If $A$ and $B$ are commutative, then $A\otimes B$ is commutative, and it is the coproduct of $A$ and $B$ in the category of
   commutative $R$-algebras, with $\iota_A$ and $\iota_B$.

:::

:::{prf:proof}
(1) is clear from the multiplication of $A\otimes B$. (2) A homomorphism $h$ as in the statement satisfies
$h(a\otimes b)=h(\iota_A(a))h(\iota_B(b))=f(a)g(b)$, so there is at most one. The map $(a,b)\mapsto f(a)g(b)$ is bilinear, so there is a
linear map $h$ with these values. We have $h(1\otimes1)=1$, and
$$
h\bigl((a\otimes b)(a'\otimes b')\bigr)=f(a)f(a')g(b)g(b')=f(a)g(b)f(a')g(b')=h(a\otimes b)h(a'\otimes b').
$$
Since the pure tensors generate $A\otimes B$ and both sides are bilinear, $h$ is a homomorphism of algebras. (3) The pure tensors commute
with each other, so $A\otimes B$ is commutative. For commutative $C$ the condition in (2) always holds.
:::

:::{prf:proposition} Unit, symmetry, associativity, and extension of scalars
:label: prop-tensor-product-of-algebras-isomorphisms

Let $A$, $B$, $C$ be $R$-algebras, and let $S$ be a commutative $R$-algebra.

1. The isomorphisms $R\otimes A\cong A$, $A\otimes B\cong B\otimes A$, and $(A\otimes B)\otimes C\cong A\otimes(B\otimes C)$ of
   {prf:ref}`prop-tensor-product-isomorphisms`(1) are isomorphisms of algebras.
1. The $S$-module $S\otimes A$ is an $S$-algebra with $(s\otimes a)(s'\otimes a')=ss'\otimes aa'$. For every $S$-algebra $D$ and every
   homomorphism of $R$-algebras $f\colon A\to D$ there is exactly one homomorphism of $S$-algebras $\widehat f\colon S\otimes A\to D$ with
   $\widehat f(1\otimes a)=f(a)$ for all $a\in A$.

:::

:::{prf:proof}
(1) These linear maps preserve the unit element, and they preserve products of pure tensors, hence all products.

(2) The homomorphism $s\mapsto s\otimes1$ from $S$ to $S\otimes A$ has values that commute with all elements $s'\otimes a$. So $S\otimes A$
is an $S$-algebra, and its structure of an $S$-module is that of {prf:ref}`def-extension-of-scalars`. The values of the homomorphism
$S\to D$ commute with all elements of $D$. So {prf:ref}`thm-tensor-product-of-algebras-universal-property`(2) gives a homomorphism
$\widehat f$ with $\widehat f(s\otimes a)=sf(a)$, and it is $S$-linear. It is unique by
{prf:ref}`thm-extension-of-scalars-universal-property`.
:::

:::{prf:proposition} Polynomial rings, matrix rings, and quotients
:label: prop-tensor-products-of-standard-algebras

Let $A$ and $B$ be $R$-algebras.

1. For every set $I$ there is an isomorphism of algebras $A\otimes R[X_i:i\in I]\to A[X_i:i\in I]$ with $a\otimes f\mapsto af$, where the
   variables commute with each other and with the elements of $A$.
1. For $n\geq1$ there is an isomorphism of algebras $A\otimes M_n(R)\to M_n(A)$ with $a\otimes(c_{ij})\mapsto(ac_{ij})$. In particular
   $M_m(R)\otimes M_n(R)\cong M_{mn}(R)$ for $m,n\geq1$.
1. Let $J_A$ and $J_B$ be two-sided ideals of $A$ and $B$. The kernel of the surjective homomorphism $A\otimes B\to(A/J_A)\otimes(B/J_B)$
   is the two-sided ideal generated by the elements $a\otimes1$ with $a\in J_A$ and $1\otimes b$ with $b\in J_B$.

:::

:::{prf:proof}
(1) and (2) The maps $A\to A[X_i:i\in I]$ and $R[X_i:i\in I]\to A[X_i:i\in I]$ are homomorphisms with commuting values, and so are the maps
$A\to M_n(A)$, $a\mapsto a1_n$, and $M_n(R)\to M_n(A)$. So {prf:ref}`thm-tensor-product-of-algebras-universal-property`(2) gives the
homomorphisms in the statement. The monomials form a basis of $R[X_i:i\in I]$, and the matrix units $E_{ij}$, with the entry $1$ in place
$(i,j)$ and $0$ elsewhere, form a basis of $M_n(R)$. By {prf:ref}`thm-tensor-product-free-modules`(1) every element of the tensor product
has exactly one expression $\sum_ka_k\otimes u_k$, where the $u_k$ are the elements of this basis. Its image is the polynomial with the
coefficients $a_k$, or the matrix with the entries $a_k$. So the homomorphisms are bijective. For $A=M_m(R)$ we get $M_n(M_m(R))$, and this
is $M_{mn}(R)$, by the division of a matrix into blocks.

(3) By {prf:ref}`thm-tensor-product-right-exact`(2) the kernel is generated, as a module, by the elements $a\otimes b$ with $a\in J_A$ or
$b\in J_B$. These are the elements $(a\otimes1)(1\otimes b)$. So the kernel, which is a two-sided ideal, is generated by the elements in the
statement.
:::

By (1) and (3), if $\varphi\colon R\to S$ is the homomorphism of a commutative $R$-algebra $S$, then the tensor product
$S\otimes R[X_i:i\in I]/(f_j:j\in J)$ is $S[X_i:i\in I]/(f_j^\varphi:j\in J)$, where $f_j^\varphi$ arises from $f_j$ by applying $\varphi$
to the coefficients.

:::{prf:example} Tensor products of fields and quaternions
:label: ex-tensor-products-of-fields

1. There is an isomorphism of algebras from $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ to $\mathbb{C}\times\mathbb{C}$ with
   $z\otimes w\mapsto(zw,z\bar w)$. So the tensor product of two fields can have zero divisors.
1. Let $p$ be a prime number, let $L$ be a field of characteristic $p$, let $K$ be a subfield of $L$, and let $t\in L\setminus K$ with
   $t^p\in K$. Then $u=t\otimes1-1\otimes t$ is a nonzero element of $L\otimes_KL$ with $u^p=0$.
1. Let $\mathbb{H}$ be the algebra of the quaternions. There is an isomorphism of complex algebras
   $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\to M_2(\mathbb{C})$ with

   $$
   1\otimes i\mapsto\begin{pmatrix}i&0\\0&-i\end{pmatrix},\qquad1\otimes j\mapsto\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
   1\otimes k\mapsto\begin{pmatrix}0&i\\i&0\end{pmatrix}.
   $$

:::

:::{prf:proof}
(1) By {prf:ref}`thm-tensor-product-of-algebras-universal-property`(2) the map is a homomorphism of algebras. It is linear over
$\mathbb{C}$, where $\mathbb{C}$ acts on the first factor, and it takes the basis $(1\otimes1,1\otimes i)$ of
$\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ over $\mathbb{C}$ ({prf:ref}`prop-extension-of-scalars`(1)) to $((1,1),(i,-i))$, which is
a basis of $\mathbb{C}\times\mathbb{C}$.

(2) The elements $1$ and $t$ are linearly independent over $K$. If $u=0$, then $t\otimes1+(-1)\otimes t=0$, and $t=0$ and $-1=0$ by
{prf:ref}`cor-tensor-product-vector-spaces`(2), a contradiction. In a commutative ring in which $p\cdot1=0$ we have $(x-y)^p=x^p-y^p$. So
$u^p=t^p\otimes1-1\otimes t^p=0$, since $t^p\in K$.

(3) The three matrices $A_i$, $A_j$, $A_k$ satisfy $A_i^2=A_j^2=-1$ and $A_iA_j=A_k=-A_jA_i$. So the linear map
$\mathbb{H}\to M_2(\mathbb{C})$ with $1\mapsto1$, $i\mapsto A_i$, $j\mapsto A_j$, and $k\mapsto A_k$ is a homomorphism of real algebras: the
products of the basis elements $1,i,j,k$ follow from these relations. By {prf:ref}`prop-tensor-product-of-algebras-isomorphisms`(2)
it gives a homomorphism of complex algebras. The matrices $1$, $A_i$, $A_j$, $A_k$ form a basis of $M_2(\mathbb{C})$ over $\mathbb{C}$,
since $1$ and $A_i$ span the diagonal matrices, and $A_j$ and $A_k$ span the matrices with zero diagonal. So a basis is mapped to a basis.
:::

% history

In 1878 Clifford considered five anticommuting units and the products of an even number of them.
He showed that the algebra formed by these products is a compound of two algebras of quaternions
and that the units of one of them commute with those of the other (p. 356 of
{cite}`Clifford1878`). In the present terms this is a tensor product of two algebras. The paper is
described further on [](#sec-clifford-algebras).

Extension of scalars is treated here as in Section 4 of Chapter XVI of the book of Lang
{cite:p}`Lang2002`, in Chapter 2 of the book of Atiyah and Macdonald
{cite:p}`AtiyahMacdonald1969`, in Section A2.2 of the book of Eisenbud {cite:p}`Eisenbud1995`, and
in Section 4 of Chapter IV of the book of Lombardi and Quitté {cite:p}`LombardiQuitte2015`. The
tensor product of algebras that need not be commutative follows Section 3.9 of the book of
Jacobson {cite:p}`Jacobson1989` and Section 9.2 of the book of Pierce {cite:p}`Pierce1982`. Lang
and Matsumura {cite:p}`Matsumura1986` treat commutative algebras. The isomorphisms for polynomial
rings and matrix rings over an arbitrary commutative ring, and the example with an inseparable
extension, are in Section 1.7 of the book of Rowen {cite:p}`Rowen1991`. The algebras
$\mathbb{C}\otimes\mathbb{C}$ and $\mathbb{C}\otimes\mathbb{H}$ are computed in Chapter 12 of the
book of Husemoller {cite:p}`Husemoller1994`.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/RingTheory/TensorProduct` and to other files.
Tensor products of algebras are in `Basic` and `Maps` (by Kim Morrison and Johan Commelin) of this directory, and polynomial
rings in `MvPolynomial` (by Antoine Chambert-Loir). Polynomials in one variable over an algebra that need not be commutative are in
`Mathlib/RingTheory/PolynomialAlgebra` (by Kim Morrison), and matrix rings in `Mathlib/RingTheory/MatrixAlgebra` (by Kim
Morrison and Eric Wieser). Extension of scalars is in the files `Tower` (by Kim Morrison, Johan Commelin, and Eric Wieser) and
`Lift` (by Kim Morrison and Johan Commelin) of the directory `Mathlib/LinearAlgebra/TensorProduct`, and the adjunction in
`Mathlib/Algebra/Category/ModuleCat/ChangeOfRings` (by Jujian Zhang). The coproduct of commutative algebras is in
`Mathlib/Algebra/Category/CommAlgCat/Monoidal` (by Yaël Dillies, Christian Merten, Michał Mrugała, and Andrew Yang).

{prf:ref}`ex-tensor-products-of-fields` was not found in Mathlib, but the
larger part of it is in Tau Ceti (by the Tau Ceti contributors). The first part is
in `TauCeti/Algebra/AlgebraicGroup/DeligneTorus/Tautological.lean`, the example with nilpotent elements in `Reduced` and
`IsDomain` of the folder `TauCeti/RingTheory/TensorProduct`, and $\mathbb{C}\otimes\mathbb{H}$ in
`TauCeti/Algebra/CentralSimple/Quaternion.lean`. Real forms of complex vector spaces, as in
{prf:ref}`ex-extension-of-scalars`(2), are in `Conjugation` and `RealForm` of the folder
`TauCeti/LinearAlgebra/Complex`.
