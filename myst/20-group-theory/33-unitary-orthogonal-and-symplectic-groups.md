(sec-unitary-orthogonal-and-symplectic-groups)=
# Unitary, orthogonal, and symplectic groups

The unitary, orthogonal, and symplectic groups consist of the invertible matrices that preserve the standard Hermitian form, the standard
symmetric form, and the standard alternating form.

For example, a rotation of the plane about the origin and a reflection in a line through the origin preserve the lengths of vectors. Their
matrices form the orthogonal group of size $2$ over the real numbers, and the determinant, which is $1$ for rotations and $-1$ for
reflections, tells the two kinds apart. A real matrix of size $2$ preserves the oriented area $x_1y_2-x_2y_1$ if and only if its
determinant is $1$. The oriented area is an alternating form, so the symplectic group of this size is the special linear group. For larger
sizes the symplectic group is smaller than the special linear group, but its elements still have the determinant $1$, over every
commutative ring. If $2$ is a zero divisor in the ring, the matrices $A$ with $A^{\mathsf T}A=1$ can be fewer than the matrices that
preserve the sum of the squares.

For the role of the complex unitary group in continuous representations on Hilbert spaces, see the page on
[unitary representations and the unitary dual](#sec-unitary-duals).

This page contains the definitions of the groups of matrices ({prf:ref}`def-classical-groups`) and of the orthogonal group of a
quadratic form ({prf:ref}`def-orthogonal-group-of-a-quadratic-form`); rules for the elements of these groups, their determinants, and
the compact groups among them ({prf:ref}`prop-rules-for-classical-groups`); the description of the groups over commutative rings as
isometry groups of forms ({prf:ref}`prop-isometry-groups-of-standard-forms`); block matrices in the symplectic group
({prf:ref}`prop-symplectic-block-matrices`); the Pfaffian and the proof that symplectic matrices have the determinant $1$
({prf:ref}`thm-determinant-of-symplectic-matrices`); the order of the symplectic groups over finite fields
({prf:ref}`thm-orders-of-symplectic-groups`); the reflections in the orthogonal group of a quadratic form
({prf:ref}`prop-reflections-of-quadratic-forms`) and the theorem that they generate this group over a field in which $2\neq0$
({prf:ref}`thm-cartan-dieudonne`); and examples ({prf:ref}`ex-small-classical-groups`).

**Conventions.** Rings have a unit element, and the ring $\{0\}$ is allowed. The letter $R$ denotes a commutative ring, $K$ a
field, and $n\geq0$ an integer. An *involution* of a ring $S$ is an additive map $s\mapsto\bar s$ from $S$ to $S$ with
$\overline{st}=\bar t\,\bar s$ and $\bar{\bar s}=s$ for all $s,t\in S$. The identity is an involution of $S$ if and only if $S$ is
commutative. An element $a$ of $R$ is *not a zero divisor* if $ar=0$ implies $r=0$ for all $r\in R$. The elements of $R^n$ are
columns, on which matrices act from the left, and $1_n$ is the unit matrix. For a homomorphism of rings $\varphi$ and a matrix $A$ the
entries of the matrix $\varphi(A)$ are the images of the entries of $A$. Sesquilinear forms are linear in the first and semilinear in the
second variable, as on the page [](#sec-sesquilinear-forms).

(sec-classical-groups-definitions)=
## The groups

:::{prf:definition} Unitary, orthogonal, and symplectic groups
:label: def-classical-groups

1. Let $S$ be a ring with an involution $s\mapsto\bar s$, and let $A^*$ be the conjugate transpose of a matrix $A$. The *unitary
   group* $\operatorname{U}_n(S)$ is the group of the matrices $A\in M_n(S)$ with $A^*A=AA^*=1_n$. If $S$ is commutative, then the
   *special unitary group* $\operatorname{SU}_n(S)$ is the subgroup of the matrices $A\in\operatorname{U}_n(S)$ with $\det A=1$.
1. Let $R$ be a commutative ring. The *orthogonal group* $\operatorname{O}_n(R)$ is the group of the matrices $A\in M_n(R)$ with
   $A^{\mathsf T}A=1_n$, and the *special orthogonal group* $\operatorname{SO}_n(R)$ is the subgroup of the matrices
   $A\in\operatorname{O}_n(R)$ with $\det A=1$.
1. Let $R$ be a commutative ring, and let

   $$
   J_n=\begin{pmatrix}0&1_n\\-1_n&0\end{pmatrix}\in M_{2n}(R).
   $$

   The *symplectic group* $\operatorname{Sp}_{2n}(R)$ is the group of the matrices $A\in M_{2n}(R)$ with $A^{\mathsf T}J_nA=J_n$.

The multiplication of these groups is the multiplication of matrices.
:::

{prf:ref}`prop-rules-for-classical-groups`(1) shows that these sets of matrices are groups. For a commutative ring $S$ each of the
equations $A^*A=1_n$ and $AA^*=1_n$ implies the other one by {prf:ref}`cor-invertible-matrices`(1), and for the identity as involution
$\operatorname{U}_n(S)=\operatorname{O}_n(S)$. The group $\operatorname{U}_n(S)$ depends on the involution, although the notation does not
show this. The group $\operatorname{U}_n(\mathbb{C})$ for the complex conjugation and the group $\operatorname{O}_n(\mathbb{R})$ consist of
the unitary and the orthogonal matrices of {prf:ref}`def-unitary-matrix`. They are also written $\operatorname{U}(n)$ and
$\operatorname{O}(n)$, and similarly $\operatorname{SU}(n)$ and $\operatorname{SO}(n)$. The group in (3) does not change if $J_n$ is
replaced by $-J_n$; it is also written $\operatorname{Sp}_n(R)$. The unitary group $\operatorname{U}_n(\mathbb{H})$ of the quaternions with
$\alpha\mapsto\bar\alpha$ as involution ({prf:ref}`ex-quaternions`) is often written $\operatorname{Sp}(n)$, and it is a different
group.

:::{prf:definition} Orthogonal group of a quadratic form
:label: def-orthogonal-group-of-a-quadratic-form

Let $Q$ be a quadratic form on an $R$-module $M$. The *orthogonal group* $\operatorname{O}(Q)$ is the group of the isometries from $Q$
to $Q$, that is, of the bijective linear maps $f\colon M\to M$ with $Q(f(x))=Q(x)$ for all $x\in M$, with the composition as
multiplication. If $M$ has a finite basis and $2$ is not a zero divisor in $R$, then the *special orthogonal group*
$\operatorname{SO}(Q)$ is the subgroup of the maps $f\in\operatorname{O}(Q)$ with $\det f=1$.
:::

The definition of $\operatorname{O}(Q)$ needs no condition on $M$ or on $R$. In particular it also holds over a field of characteristic
$2$. This page does not define $\operatorname{SO}(Q)$ if $2$ is a zero divisor, because the condition $\det f=1$ can then hold for all
elements of $\operatorname{O}(Q)$: if $2=0$ in $R$ and the polar form of $Q$ is nondegenerate, then all elements of $\operatorname{O}(Q)$
have the determinant $1$ by {prf:ref}`thm-determinant-of-symplectic-matrices`(4).

:::{prf:proposition} Rules for unitary, orthogonal, and symplectic matrices
:label: prop-rules-for-classical-groups

Let $S$ be a ring with an involution $s\mapsto\bar s$, and let $R$ be a commutative ring.

1. The sets $\operatorname{U}_n(S)$, $\operatorname{O}_n(R)$, and $\operatorname{Sp}_{2n}(R)$ are groups under the multiplication of
   matrices. The inverse of $A$ is $A^*$ in the first group, $A^{\mathsf T}$ in the second one, and $-J_nA^{\mathsf T}J_n$ in the third one.
   If $S$ is commutative, then $\operatorname{SU}_n(S)$ is a normal subgroup of $\operatorname{U}_n(S)$. Also $\operatorname{SO}_n(R)$ is a
   normal subgroup of $\operatorname{O}_n(R)$.
1. If $S$ is commutative and $A\in\operatorname{U}_n(S)$, then $A^{\mathsf T}$ and the matrix $\bar A$ with the entries
   $\overline{a_{ij}}$ are in $\operatorname{U}_n(S)$. If $A\in\operatorname{O}_n(R)$, then $A^{\mathsf T}\in\operatorname{O}_n(R)$. If
   $A\in\operatorname{Sp}_{2n}(R)$, then $A^{\mathsf T}\in\operatorname{Sp}_{2n}(R)$.
1. Let $\varphi\colon S\to S'$ be a homomorphism of rings with involution, that is, $\varphi(\bar s)=\overline{\varphi(s)}$ for
   $s\in S$. Then $A\mapsto\varphi(A)$ is a homomorphism from $\operatorname{U}_n(S)$ to $\operatorname{U}_n(S')$, and if $S$ and $S'$ are
   commutative, it takes $\operatorname{SU}_n(S)$ into $\operatorname{SU}_n(S')$. Every homomorphism of commutative rings $R\to R'$ gives in
   the same way homomorphisms from $\operatorname{O}_n(R)$, $\operatorname{SO}_n(R)$, and $\operatorname{Sp}_{2n}(R)$ to the corresponding
   groups over $R'$. For example, $\operatorname{O}_n(\mathbb{R})=\operatorname{U}_n(\mathbb{C})\cap M_n(\mathbb{R})$.
1. Let $S$ be commutative. Then $\operatorname{U}_1(S)=\{u\in S:u\bar u=1\}$. The determinant is a homomorphism from
   $\operatorname{U}_n(S)$ to $\operatorname{U}_1(S)$ with the kernel $\operatorname{SU}_n(S)$, and it is surjective if $n\geq1$. If
   $A\in\operatorname{O}_n(R)$, then $\det(A)^2=1$. If $R$ is an integral domain with $2\neq0$ and $n\geq1$, then $\operatorname{SO}_n(R)$
   has the index $2$ in $\operatorname{O}_n(R)$. If $R$ is an integral domain with $2=0$, then
   $\operatorname{SO}_n(R)=\operatorname{O}_n(R)$.
1. If $A\in\operatorname{U}_m(S)$ and $B\in\operatorname{U}_n(S)$ with $m\geq0$, then $(A\otimes B)^*(A\otimes B)$ and
   $(A\otimes B)(A\otimes B)^*$ are unit matrices. So $A\otimes B$ is an element of $\operatorname{U}_{mn}(S)$ for every order of the $mn$
   pairs of indices.
1. Let $n\geq1$. The groups $\operatorname{U}_n(\mathbb{C})$, $\operatorname{SU}_n(\mathbb{C})$, $\operatorname{O}_n(\mathbb{R})$, and
   $\operatorname{SO}_n(\mathbb{R})$ are compact in the topology that $M_n(\mathbb{C})$ induces on them, and
   $\operatorname{GL}_n(\mathbb{C})$ induces the same topology. The group $\operatorname{Sp}_{2n}(\mathbb{R})$ is not compact in the
   topology that $M_{2n}(\mathbb{R})$ induces on it.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-hermitian-matrices`(1) we have $(AB)^*=B^*A^*$ and $A^{**}=A$. So for $A,B\in\operatorname{U}_n(S)$
we get $(AB)^*AB=B^*A^*AB=1_n$ and $AB(AB)^*=ABB^*A^*=1_n$, and $A^*$ is in $\operatorname{U}_n(S)$ and is the inverse of $A$. If
$A\in M_n(R)$ and $A^{\mathsf T}A=1_n$, then $A$ is invertible with the inverse $A^{\mathsf T}$ by
{prf:ref}`cor-invertible-matrices`(1). So $\operatorname{O}_n(R)$ is the group $\operatorname{U}_n(R)$ for the identity as involution.
The groups $\operatorname{SU}_n(S)$ and $\operatorname{SO}_n(R)$ are normal subgroups, because they are the kernels of the restrictions of
the determinant, which is multiplicative by {prf:ref}`thm-determinant-product`.

Write $J=J_n$. Then $J^2=-1_{2n}$ and $J^{\mathsf T}=-J=J^{-1}$. Let $A\in\operatorname{Sp}_{2n}(R)$. Then

$$
(-JA^{\mathsf T}J)A=-J(A^{\mathsf T}JA)=-J^2=1_{2n},
$$

so $A$ is invertible with the inverse $-JA^{\mathsf T}J$ by {prf:ref}`cor-invertible-matrices`(1). If we multiply $A^{\mathsf T}JA=J$
from the left by $(A^{-1})^{\mathsf T}$ and from the right by $A^{-1}$, we get $J=(A^{-1})^{\mathsf T}JA^{-1}$, so
$A^{-1}\in\operatorname{Sp}_{2n}(R)$. For $A,B\in\operatorname{Sp}_{2n}(R)$ we have $(AB)^{\mathsf T}JAB=B^{\mathsf T}JB=J$.

(2) Let $S$ be commutative and $A\in\operatorname{U}_n(S)$. Then the involution is a homomorphism of rings. We apply it to the entries of
$A^*A=1_n$. Since the matrix with the conjugate entries of $A^*$ is $A^{\mathsf T}=(\bar A)^*$, we get $(\bar A)^*\bar A=1_n$, so
$\bar A\in\operatorname{U}_n(S)$. By (1) its inverse $(\bar A)^*=A^{\mathsf T}$ is in $\operatorname{U}_n(S)$ too. For orthogonal matrices
the claim is part of (1). Let $A\in\operatorname{Sp}_{2n}(R)$. From $J^{\mathsf T}JJ=J$ we get $J\in\operatorname{Sp}_{2n}(R)$. By (1) we
have $A^{-1}=JA^{\mathsf T}J^{-1}$, so $A^{\mathsf T}=J^{-1}A^{-1}J$ is in $\operatorname{Sp}_{2n}(R)$.

(3) We have $\varphi(AB)=\varphi(A)\varphi(B)$ and $\varphi(A^*)=\varphi(A)^*$, and for commutative rings $\det\varphi(A)=\varphi(\det A)$
by {prf:ref}`prop-determinant-rules`(2). So the equations that define the groups are preserved. The matrix $J_n$ over $R$ goes to
the matrix $J_n$ over $R'$. For a real matrix $A$ we have $A^*=A^{\mathsf T}$, which gives the example.

(4) A matrix of size $1$ with the entry $u$ is in $\operatorname{U}_1(S)$ if and only if $\bar uu=1$. Let $A\in\operatorname{U}_n(S)$. We
have $\det(A^*)=\overline{\det A}$ by {prf:ref}`prop-determinant-transpose` and {prf:ref}`prop-determinant-rules`(2). So
$\overline{\det A}\det A=\det(A^*A)=1$. The kernel is $\operatorname{SU}_n(S)$ by definition. If $n\geq1$ and $u\bar u=1$, then the
diagonal matrix with the diagonal entries $u,1,\dots,1$ is in $\operatorname{U}_n(S)$ and has the determinant $u$. For
$A\in\operatorname{O}_n(R)$ this gives $\det(A)^2=1$. If $R$ is an integral domain, then $(\det A-1)(\det A+1)=0$ implies
$\det A\in\{1,-1\}$. If $n\geq1$, both values occur. For $2\neq0$ they are different, and for $2=0$ they are equal.

(5) The entry of $(A\otimes B)^*(A\otimes B)$ in the row $(j,l)$ and the column $(j',l')$ is

$$
\sum_{i,k}\overline{a_{ij}b_{kl}}\,a_{ij'}b_{kl'}=\sum_k\overline{b_{kl}}\Bigl(\sum_i\overline{a_{ij}}\,a_{ij'}\Bigr)b_{kl'}.
$$

The inner sum is the entry of $A^*A=1_m$ in the row $j$ and the column $j'$. So the entry is $0$ for $j\neq j'$, and for $j=j'$ it is the
entry of $B^*B=1_n$ in the row $l$ and the column $l'$. In the same way the entry of $(A\otimes B)(A\otimes B)^*$ in the row $(i,k)$ and
the column $(i',k')$ is

$$
\sum_{j,l}a_{ij}b_{kl}\,\overline{b_{k'l}}\,\overline{a_{i'j}}=\sum_ja_{ij}\Bigl(\sum_lb_{kl}\overline{b_{k'l}}\Bigr)\overline{a_{i'j}},
$$

which is $1$ for $(i,k)=(i',k')$ and $0$ otherwise.

(6) The entries of $A^*A$ and the determinant are continuous functions of $A\in M_n(\mathbb{C})$. So $\operatorname{U}_n(\mathbb{C})$ and
$\operatorname{SU}_n(\mathbb{C})$ are closed in $M_n(\mathbb{C})$. The set $M_n(\mathbb{R})$ is closed in $M_n(\mathbb{C})$ too, so by (3)
the groups $\operatorname{O}_n(\mathbb{R})$ and $\operatorname{SO}_n(\mathbb{R})$ are closed. For $A\in\operatorname{U}_n(\mathbb{C})$ the
$j$-th diagonal entry of $A^*A=1_n$ is $\sum_i|a_{ij}|^2=1$, so $|a_{ij}|\leq1$ for all $i$ and $j$. Hence the four sets are bounded in
$M_n(\mathbb{C})$, which is $\mathbb{R}^{2n^2}$ as a metric space, and they are compact by {prf:ref}`thm-heine-borel`(3). By
{prf:ref}`def-matrix-groups` the topology of $\operatorname{GL}_n(\mathbb{C})$ is induced by the map $A\mapsto(A,\det(A)^{-1})$ into
$M_n(\mathbb{C})\times\mathbb{C}$. On $\operatorname{U}_n(\mathbb{C})$ the function $\det(A)^{-1}=\overline{\det A}$ is continuous for the
topology induced by $M_n(\mathbb{C})$, so the two topologies on $\operatorname{U}_n(\mathbb{C})$ agree. For every real number $t>0$ the
diagonal matrix whose first $n$ diagonal entries are $t$ and whose last $n$ diagonal entries are $t^{-1}$ is in
$\operatorname{Sp}_{2n}(\mathbb{R})$. So $\operatorname{Sp}_{2n}(\mathbb{R})$ is not bounded, and it is not compact.
:::

The determinant of an orthogonal matrix can have more than two values if the ring is not an integral domain. The units of
$\mathbb{Z}/8\mathbb{Z}$ are the classes of $1$, $3$, $5$, and $7$, and their squares are $1$. So for $n\geq1$ the determinant takes all
four values on $\operatorname{O}_n(\mathbb{Z}/8\mathbb{Z})$, and the index of $\operatorname{SO}_n(\mathbb{Z}/8\mathbb{Z})$ is $4$. For
$S=\mathbb{C}$ item (4) says that $|\det A|=1$ for a unitary matrix; see also {prf:ref}`prop-orthonormal-change-of-basis`.

(sec-classical-groups-isometries)=
## The groups as isometry groups

:::{prf:proposition} Isometry groups of the standard forms
:label: prop-isometry-groups-of-standard-forms

Let $\sigma$ be an automorphism of $R$. For $G\in M_n(R)$ let

$$
\Gamma_\sigma(G)=\{A\in\operatorname{GL}_n(R):A^{\mathsf T}G\,\sigma(A)=G\},
$$

and write $\Gamma(G)$ if $\sigma=\mathrm{id}$.

1. Let $M$ be an $R$-module with a basis $b_1,\dots,b_n$, and let $h$ be a $\sigma$-sesquilinear form on $M$ with the matrix
   $G=(h(b_i,b_j))$. The map that sends a linear map to its matrix is an isomorphism from the isometry group of $h$ to $\Gamma_\sigma(G)$.
   If $h$ is nondegenerate, then every matrix $A\in M_n(R)$ with $A^{\mathsf T}G\,\sigma(A)=G$ is in $\Gamma_\sigma(G)$.
1. Let $\sigma^2=\mathrm{id}$. Then $\sigma$ is an involution of $R$, and $\Gamma_\sigma(1_n)$ is the group $\operatorname{U}_n(R)$ for
   this involution. Moreover $\Gamma(1_n)=\operatorname{O}_n(R)$, and $\Gamma(J_m)=\operatorname{Sp}_{2m}(R)$ if $n=2m$.
1. Let $P\in\operatorname{GL}_n(R)$ and $G'=P^{\mathsf T}G\,\sigma(P)$. Then $A\mapsto P^{-1}AP$ is an isomorphism from
   $\Gamma_\sigma(G)$ to $\Gamma_\sigma(G')$. If $u$ is a unit of $R$, then $\Gamma_\sigma(uG)=\Gamma_\sigma(G)$. If $h$ is a nondegenerate
   alternating bilinear form on a vector space of dimension $2m$ over a field $K$, then the isometry group of $h$ is isomorphic to
   $\operatorname{Sp}_{2m}(K)$.
1. Let $Q$ be a quadratic form on an $R$-module $N$, and let $P_Q$ be its polar form. Then $\operatorname{O}(Q)$ is a subgroup of the
   isometry group of $P_Q$. The two groups are equal if $2$ is not a zero divisor in $R$. If $f$ is an isometry from $Q$ to a quadratic form
   $Q'$ on a module $N'$, then $g\mapsto f\circ g\circ f^{-1}$ is an isomorphism from $\operatorname{O}(Q)$ to $\operatorname{O}(Q')$. If
   $\operatorname{SO}(Q)$ is defined, then so is $\operatorname{SO}(Q')$, and the isomorphism takes $\operatorname{SO}(Q)$ onto
   $\operatorname{SO}(Q')$.
1. Let $Q_n(x)=x_1^2+\dots+x_n^2$ for $x\in R^n$. For $A\in\operatorname{GL}_n(R)$ the map $x\mapsto Ax$ is in $\operatorname{O}(Q_n)$
   if and only if the matrix $C=A^{\mathsf T}A-1_n$ satisfies $c_{ii}=0$ and $2c_{ij}=0$ for all $i,j\in\{1,\dots,n\}$. In particular
   $x\mapsto Ax$ is in $\operatorname{O}(Q_n)$ if $A\in\operatorname{O}_n(R)$. If $2$ is not a zero divisor in $R$, then the converse holds,
   and the group of the matrices of the elements of $\operatorname{O}(Q_n)$ is $\operatorname{O}_n(R)$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-linear-groups-bases-and-homomorphisms`(2) the map $f\mapsto[f]_b^b$ is an isomorphism from
$\operatorname{GL}(M)$ to $\operatorname{GL}_n(R)$. By {prf:ref}`prop-adjoints-and-isometries-of-forms`(5) the map $f$ is an
isometry from $h$ to $h$ if and only if its matrix $A$ satisfies $A^{\mathsf T}G\,\sigma(A)=G$, and if $h$ is nondegenerate, then every
such map is bijective.

(2) A ring automorphism with $\sigma^2=\mathrm{id}$ is an involution, since $R$ is commutative. The conjugate transpose is
$A^*=\sigma(A^{\mathsf T})$. If we apply $\sigma$ to the entries of $A^{\mathsf T}\sigma(A)=1_n$, we get $A^*A=1_n$, and this step can be
reversed. The matrices with $A^*A=1_n$ are invertible, and they form the group $\operatorname{U}_n(R)$. For $\sigma=\mathrm{id}$ this is
$\operatorname{O}_n(R)$. The last statement is the definition of $\operatorname{Sp}_{2m}(R)$, whose elements are invertible by
{prf:ref}`prop-rules-for-classical-groups`(1).

(3) For $A\in\operatorname{GL}_n(R)$ and $B=P^{-1}AP$ we have

$$
B^{\mathsf T}G'\sigma(B)=P^{\mathsf T}A^{\mathsf T}(P^{-1})^{\mathsf T}P^{\mathsf T}G\,\sigma(P)\sigma(P)^{-1}\sigma(A)\sigma(P)
=P^{\mathsf T}\bigl(A^{\mathsf T}G\,\sigma(A)\bigr)\sigma(P).
$$

Since $P$ and $\sigma(P)$ are invertible, this is $G'$ if and only if $A^{\mathsf T}G\,\sigma(A)=G$. The equations for $G$ and for $uG$ are
equivalent. By {prf:ref}`thm-alternating-bilinear-forms` the space in the last statement has a basis $e_1,\dots,e_m,f_1,\dots,f_m$ with
$h(e_i,f_i)=1=-h(f_i,e_i)$ such that $h$ is $0$ at all other pairs of elements of the basis. The matrix of $h$ with respect to this basis
is $J_m$, so the statement follows from (1) and (2).

(4) Let $f\in\operatorname{O}(Q)$. By the definition of the polar form

$$
P_Q(f(x),f(y))=Q(f(x+y))-Q(f(x))-Q(f(y))=P_Q(x,y)
$$

for all $x,y\in N$. Conversely, let $f$ be a bijective isometry from $P_Q$ to $P_Q$. Since $P_Q(x,x)=Q(2x)-2Q(x)=2Q(x)$, we have
$2\bigl(Q(f(x))-Q(x)\bigr)=0$ for all $x\in N$. If $2$ is not a zero divisor, then $f\in\operatorname{O}(Q)$. For an isometry $f$ from $Q$
to $Q'$ the map $f\circ g\circ f^{-1}$ is bijective and preserves $Q'$ if $g\in\operatorname{O}(Q)$, and the inverse is
$g'\mapsto f^{-1}\circ g'\circ f$. A finite basis of $N$ goes to a finite basis of $N'$ under $f$, and $\det(f\circ g\circ f^{-1})=\det g$
by {prf:ref}`prop-determinant-endomorphism`(1).

(5) The matrix $C$ is symmetric, and for $x\in R^n$ we have

$$
Q_n(Ax)-Q_n(x)=x^{\mathsf T}Cx=\sum_ic_{ii}x_i^2+\sum_{i<j}2c_{ij}x_ix_j.
$$

This is a quadratic form in $x$, and by {prf:ref}`prop-quadratic-and-bilinear-forms`(2) it is $0$ if and only if all coefficients
$c_{ii}$ and $2c_{ij}$ with $i<j$ are $0$. If $C=0$, this holds. If $2$ is not a zero divisor, then $2c_{ij}=0$ implies $c_{ij}=0$.
:::

Item (2) describes the unitary groups of commutative rings only, because the sesquilinear forms of [](#sec-sesquilinear-forms) are
defined over commutative rings. For an arbitrary ring $S$ with an involution there is a description without these forms: an invertible
matrix $A\in M_n(S)$ is in $\operatorname{U}_n(S)$ if and only if $(Ax)^*(Ay)=x^*y$ for all columns $x,y\in S^n$. Indeed
$(Ax)^*(Ay)=x^*(A^*A)y$, and for the vectors of the standard basis these equations say that $A^*A=1_n$, which implies $AA^*=1_n$ for an
invertible matrix. For example, this applies to the group $\operatorname{U}_n(\mathbb{H})$ of the quaternions.

By (1) and (4), if $Q$ is a quadratic form on $K^n$ and $2\neq0$ in $K$, then the matrices of the elements of $\operatorname{O}(Q)$ are the
matrices $A\in\operatorname{GL}_n(K)$ with $A^{\mathsf T}GA=G$, where $G$ is the matrix of $P_Q$ or of the symmetric form $\frac12P_Q$.
{prf:ref}`ex-small-classical-groups`(4) shows that $\operatorname{O}_n(K)$, $\operatorname{O}(Q_n)$, and the isometry group of $P_{Q_n}$
can be three different groups if $2=0$ in $K$.

(sec-symplectic-matrices)=
## Symplectic matrices

:::{prf:proposition} Block matrices in the symplectic group
:label: prop-symplectic-block-matrices

Let $A,B,C,D\in M_n(R)$, and let

$$
X=\begin{pmatrix}A&B\\C&D\end{pmatrix}\in M_{2n}(R).
$$

1. The matrix $X$ is in $\operatorname{Sp}_{2n}(R)$ if and only if $A^{\mathsf T}C$ and $B^{\mathsf T}D$ are symmetric and
   $A^{\mathsf T}D-C^{\mathsf T}B=1_n$.
1. If $X\in\operatorname{Sp}_{2n}(R)$, then

   $$
   X^{-1}=\begin{pmatrix}D^{\mathsf T}&-B^{\mathsf T}\\-C^{\mathsf T}&A^{\mathsf T}\end{pmatrix}.
   $$
1. If $n=1$, then $X^{\mathsf T}J_1X=\det(X)J_1$, so $\operatorname{Sp}_2(R)=\operatorname{SL}_2(R)$. If $n\geq2$ and $R\neq\{0\}$, then
   $\operatorname{Sp}_{2n}(R)\neq\operatorname{SL}_{2n}(R)$.
:::

:::{prf:proof}
(1) Multiplication of the blocks gives

$$
X^{\mathsf T}J_nX=\begin{pmatrix}A^{\mathsf T}&C^{\mathsf T}\\B^{\mathsf T}&D^{\mathsf T}\end{pmatrix}\begin{pmatrix}C&D\\-A&-B\end{pmatrix}
=\begin{pmatrix}A^{\mathsf T}C-C^{\mathsf T}A&A^{\mathsf T}D-C^{\mathsf T}B\\
B^{\mathsf T}C-D^{\mathsf T}A&B^{\mathsf T}D-D^{\mathsf T}B\end{pmatrix}.
$$

The lower left block is $-(A^{\mathsf T}D-C^{\mathsf T}B)^{\mathsf T}$. So this matrix is $J_n$ if and only if
$A^{\mathsf T}C=C^{\mathsf T}A$, $B^{\mathsf T}D=D^{\mathsf T}B$, and $A^{\mathsf T}D-C^{\mathsf T}B=1_n$.

(2) By {prf:ref}`prop-rules-for-classical-groups`(1) the inverse is $-J_nX^{\mathsf T}J_n$, and

$$
X^{\mathsf T}J_n=\begin{pmatrix}-C^{\mathsf T}&A^{\mathsf T}\\-D^{\mathsf T}&B^{\mathsf T}\end{pmatrix},\qquad
-J_n\begin{pmatrix}-C^{\mathsf T}&A^{\mathsf T}\\-D^{\mathsf T}&B^{\mathsf T}\end{pmatrix}
=\begin{pmatrix}D^{\mathsf T}&-B^{\mathsf T}\\-C^{\mathsf T}&A^{\mathsf T}\end{pmatrix}.
$$

(3) For $n=1$ the blocks are elements of $R$, and the formula in the proof of (1) shows that $X^{\mathsf T}J_1X$ has the diagonal entries
$0$, the upper right entry $AD-CB=\det X$, and the lower left entry $-\det X$. This matrix is $J_1$ if and only if $\det X=1$. Let $n\geq2$
and $R\neq\{0\}$, and let $E\in M_n(R)$ have the entry $1$ in the first row and the second column and the entries $0$ elsewhere. For
$A=1_n+E$, $B=C=0$, and $D=1_n$ the matrix $X$ has the determinant $1$ by {prf:ref}`prop-determinant-rules`(3) and (4). But
$A^{\mathsf T}D-C^{\mathsf T}B=1_n+E^{\mathsf T}\neq1_n$, so $X$ is not symplectic by (1).
:::

By (1), for all $P\in\operatorname{GL}_n(R)$ and all symmetric matrices $T\in M_n(R)$ the matrices

$$
\begin{pmatrix}P&0\\0&(P^{-1})^{\mathsf T}\end{pmatrix},\qquad
\begin{pmatrix}1_n&T\\0&1_n\end{pmatrix},\qquad\begin{pmatrix}1_n&0\\T&1_n\end{pmatrix}
$$

are symplectic. The equation $A^{\mathsf T}J_nA=J_n$ gives $\det(A)^2=1$, since $\det J_n$ is a unit. The next theorem shows that the
determinant is $1$. It is about the matrices of alternating bilinear forms, which are the alternating matrices by
{prf:ref}`prop-gram-matrix`(3).

:::{prf:theorem} Pfaffian and the determinant of symplectic matrices
:label: thm-determinant-of-symplectic-matrices

Let $n\geq0$. A matrix $X\in M_n(R)$ is *alternating* if $X^{\mathsf T}=-X$ and all diagonal entries of $X$ are $0$.

1. If $n$ is odd, then $\det X=0$ for every commutative ring $R$ and every alternating matrix $X\in M_n(R)$. If $n=2m$ is even, then
   there is exactly one polynomial $\operatorname{Pf}_n$ with integer coefficients in the variables $t_{ij}$ for $1\leq i<j\leq n$ with the
   following two properties. For every commutative ring $R$ and every alternating matrix $X\in M_n(R)$ we have
   $\det X=\operatorname{Pf}_n(X)^2$, where $\operatorname{Pf}_n(X)$ is the value of the polynomial at $t_{ij}=x_{ij}$. For the block
   diagonal matrix $L_n\in M_n(\mathbb{Z})$ with $m$ diagonal blocks $J_1$ we have $\operatorname{Pf}_n(L_n)=1$. The element
   $\operatorname{Pf}_n(X)$ of $R$ is called the *Pfaffian* of $X$.
1. If $n$ is even, $X\in M_n(R)$ is alternating, and $A\in M_n(R)$, then $A^{\mathsf T}XA$ is alternating and

   $$
   \operatorname{Pf}_n(A^{\mathsf T}XA)=\det(A)\operatorname{Pf}_n(X).
   $$
1. Let $X\in M_n(R)$ be alternating, and let $A\in M_n(R)$ with $A^{\mathsf T}XA=X$. If $\det X$ is not a zero divisor in $R$, then
   $\det A=1$. In particular $\det A=1$ for every $A\in\operatorname{Sp}_{2m}(R)$ with $m\geq0$. If $h$ is a nondegenerate alternating
   bilinear form on a module with a finite basis, then every element of the isometry group of $h$ has the determinant $1$.
1. Let $2=0$ in $R$, and let $Q$ be a quadratic form on an $R$-module with a finite basis. If $P_Q$ is nondegenerate, then $\det f=1$
   for every $f\in\operatorname{O}(Q)$.
:::

:::{prf:proof}
(1) Let $\Lambda=\mathbb{Z}[t_{ij}:1\leq i<j\leq n]$, let $F$ be the field of fractions of $\Lambda$, and let $T\in M_n(\Lambda)$ be the
alternating matrix with the entries $t_{ij}$ for $i<j$. By {prf:ref}`prop-gram-matrix`(3) the bilinear form
$(x,y)\mapsto x^{\mathsf T}Ty$ on $F^n$ is alternating. If $\det T\neq0$, then this form is nondegenerate by
{prf:ref}`prop-matrices-of-sesquilinear-forms`(3), and by {prf:ref}`thm-alternating-bilinear-forms` the number $n$ is even. So
$\det T=0$ if $n$ is odd. Let $n$ be even. By the same theorem $\det T=p^2$ with $p\in F$. The ring $\Lambda$ is a unique factorisation
domain, because a polynomial ring in one variable over a unique factorisation domain is a unique factorisation domain. So it is integrally
closed by {prf:ref}`prop-integrally-closed-domains`(1). Since $p$ is a zero of the polynomial $Y^2-\det T$ with coefficients in
$\Lambda$, it follows that $p\in\Lambda$. The value of $\det T$ at the entries of $L_n$ is $\det L_n=\det(J_1)^m=1$, so the value of $p$
there is $1$ or $-1$. We replace $p$ by $-p$ if necessary, and then this value is $1$. Put $\operatorname{Pf}_n=p$.

For an alternating matrix $X\in M_n(R)$ over a commutative ring there is a homomorphism of rings $\Lambda\to R$ with
$t_{ij}\mapsto x_{ij}$. It maps the entries of $T$ to the entries of $X$, because $x_{ji}=-x_{ij}$ and $x_{ii}=0$. By
{prf:ref}`prop-determinant-rules`(2) it maps $\det T$ to $\det X$. So $\det X=0$ if $n$ is odd, and
$\det X=\operatorname{Pf}_n(X)^2$ if $n$ is even. If $p'\in\Lambda$ has the same two properties, then $p'^2=\det T=p^2$, so $p'=p$ or
$p'=-p$. The values of $p$ and $p'$ at the entries of $L_n$ are both $1$, so $p'=p$.

(2) The transpose of $A^{\mathsf T}XA$ is $-A^{\mathsf T}XA$. The $j$-th diagonal entry of $A^{\mathsf T}XA$ is $a^{\mathsf T}Xa$, where
$a$ is the $j$-th column of $A$. It is $0$, because $a^{\mathsf T}Xa$ is the sum of the terms $a_i(x_{ij}+x_{ji})a_j$ for $i<j$ and the
terms $x_{ii}a_i^2$. We first let the entries of $A$ be independent variables $s_{kl}$ for $1\leq k,l\leq n$, and $X=T$. We work in the
ring $\Lambda'=\Lambda[s_{kl}]$, which is an integral domain. By (1), {prf:ref}`thm-determinant-product`, and
{prf:ref}`prop-determinant-transpose`

$$
\operatorname{Pf}_n(A^{\mathsf T}TA)^2=\det(A^{\mathsf T}TA)=\det(A)^2\det(T)=\bigl(\det(A)\operatorname{Pf}_n(T)\bigr)^2.
$$

So $\operatorname{Pf}_n(A^{\mathsf T}TA)=\varepsilon\det(A)\operatorname{Pf}_n(T)$ with $\varepsilon\in\{1,-1\}$. If we put the entries of
$1_n$ in place of the variables $s_{kl}$, we get $\operatorname{Pf}_n(T)=\varepsilon\operatorname{Pf}_n(T)$ in $\Lambda$. Since
$\operatorname{Pf}_n(T)\neq0$ and $2\neq0$ in $\Lambda$, we have $\varepsilon=1$. For arbitrary $A$ and $X$ over $R$ the homomorphism
$\Lambda'\to R$ with $t_{ij}\mapsto x_{ij}$ and $s_{kl}\mapsto a_{kl}$ gives the formula in $R$.

(3) If $n$ is odd, then $\det X=0$ is not a zero divisor. This means that $R=\{0\}$, and then $\det A=1$. Let $n$ be even. If
$\operatorname{Pf}_n(X)\,r=0$ with $r\in R$, then $\det(X)\,r=0$ by (1), and $r=0$. By (2) we have
$(\det A-1)\operatorname{Pf}_n(X)=\operatorname{Pf}_n(A^{\mathsf T}XA)-\operatorname{Pf}_n(X)=0$, so $\det A=1$. The matrix $J_m$ is
alternating, and $\det J_m$ is a unit, because $J_m$ is invertible. The matrix $X$ of an alternating bilinear form $h$ on a module with a
finite basis is alternating. By {prf:ref}`prop-matrices-of-sesquilinear-forms`(3) the form $h$ is nondegenerate if and only if
$\det X$ is not a zero divisor. By {prf:ref}`prop-adjoints-and-isometries-of-forms`(5) the matrix $A$ of an element of the isometry
group of $h$ satisfies $A^{\mathsf T}XA=X$.

(4) We have $P_Q(x,x)=2Q(x)=0$ for all $x$, so $P_Q$ is alternating. By {prf:ref}`prop-isometry-groups-of-standard-forms`(4) the
element $f$ is in the isometry group of $P_Q$, and the statement follows from (3).
:::

For example, $\operatorname{Pf}_0=1$, $\operatorname{Pf}_2=t_{12}$, and $\operatorname{Pf}_4=t_{12}t_{34}-t_{13}t_{24}+t_{14}t_{23}$. The
matrices $J_m$ and $L_{2m}$ differ by a permutation of the basis, and $\operatorname{Pf}_{2m}(J_m)=(-1)^{m(m-1)/2}$. The fact that the
determinant of an alternating matrix over a field is a square is a part of {prf:ref}`thm-alternating-bilinear-forms`.

:::{prf:theorem} Order of the symplectic groups over finite fields
:label: thm-orders-of-symplectic-groups

Let $K$ be a finite field with $q$ elements, and let $B$ be a nondegenerate alternating bilinear form on a vector space $V$ of dimension
$2n$ over $K$. A *symplectic basis* of $V$ is a family $(e_1,f_1,\dots,e_n,f_n)$ in $V$ with $B(e_i,f_i)=1$,
$B(e_i,e_j)=B(f_i,f_j)=0$, and $B(e_i,f_j)=0$ for all $i,j\in\{1,\dots,n\}$, where $i\neq j$ in the last equation.

1. If $n\geq1$, then the number of the pairs $(e,f)\in V\times V$ with $B(e,f)=1$ is $(q^{2n}-1)q^{2n-1}$.
1. Every symplectic basis is a basis of $V$. For any two symplectic bases there is exactly one element of the isometry group of $B$ that
   takes the first one to the second one.
1. The order of $\operatorname{Sp}_{2n}(K)$ and of the isometry group of $B$, and also the number of the symplectic bases of $V$, is

   $$
   \prod_{i=1}^n(q^{2i}-1)q^{2i-1}=q^{n^2}\prod_{i=1}^n(q^{2i}-1).
   $$
:::

:::{prf:proof}
(1) For $e=0$ there is no such pair. Let $e\neq0$. Since $B$ is nondegenerate, $f\mapsto B(e,f)$ is a nonzero linear form on $V$. Its
kernel has dimension $2n-1$, and the set of the $f\in V$ with $B(e,f)=1$ is a coset of the kernel. So it has $q^{2n-1}$ elements. There are
$q^{2n}-1$ vectors $e\neq0$.

(2) Let $(e_1,f_1,\dots,e_n,f_n)$ be a symplectic basis. If $v=\sum_i(a_ie_i+b_if_i)=0$ with $a_i,b_i\in K$, then $a_i=B(v,f_i)=0$ and
$b_i=B(e_i,v)=0$ for all $i$. So the $2n$ vectors are linearly independent, and they form a basis of $V$. There is exactly one linear map
$g\colon V\to V$ that takes it to a second symplectic basis, and $g$ is bijective. The values of $B$ at the pairs of vectors of the two
bases agree, because $B$ is alternating. So $B(g(x),g(y))=B(x,y)$ for all $x,y\in V$.

(3) {prf:ref}`thm-alternating-bilinear-forms` shows that $V$ has a symplectic basis. By (2) the number of the symplectic bases is the
order of the isometry group of $B$, which is isomorphic to $\operatorname{Sp}_{2n}(K)$ by
{prf:ref}`prop-isometry-groups-of-standard-forms`(3). We count the symplectic bases by induction on $n$. For $n=0$ the empty family
is the only one, and the product is $1$. Let $n\geq1$. By (1) there are $(q^{2n}-1)q^{2n-1}$ pairs $(e_1,f_1)$ with $B(e_1,f_1)=1$. For
such a pair let $U=Ke_1+Kf_1$. The restriction of $B$ to $U$ is nondegenerate, since $B(ae_1+bf_1,f_1)=a$ and $B(e_1,ae_1+bf_1)=b$ for
$a,b\in K$, and $\dim U=2$. By {prf:ref}`thm-bilinear-orthogonal-complement`(3) the space $U^\perp$ has dimension $2n-2$, and the
restriction of $B$ to $U^\perp$ is nondegenerate. The families $(e_2,f_2,\dots,e_n,f_n)$ that complete the pair to a symplectic basis of
$V$ are the symplectic bases of $U^\perp$. By induction their number is $\prod_{i=1}^{n-1}(q^{2i}-1)q^{2i-1}$. The exponents satisfy
$\sum_{i=1}^n(2i-1)=n^2$.
:::

For $n=1$ this is the order $q(q^2-1)$ of $\operatorname{SL}_2(K)$ in {prf:ref}`thm-orders-of-linear-groups`(3).

(sec-orthogonal-reflections)=
## Reflections

:::{prf:proposition} Reflections in the orthogonal group
:label: prop-reflections-of-quadratic-forms

Let $Q$ be a quadratic form on an $R$-module $M$, and let $v\in M$ be such that $Q(v)$ is a unit of $R$. Let

$$
s_v\colon M\to M,\qquad s_v(x)=x-Q(v)^{-1}P_Q(x,v)\,v.
$$

1. The map $s_v$ is the reflection of $M$ with the vector $v$ and the linear form $x\mapsto Q(v)^{-1}P_Q(x,v)$. We have
   $s_v\in\operatorname{O}(Q)$, $s_v\circ s_v=\mathrm{id}_M$, $s_v(v)=-v$, and $s_v(x)=x$ for all $x\in M$ with $P_Q(x,v)=0$. If $a$ is a
   unit of $R$, then $s_{av}=s_v$.
1. If $g\in\operatorname{O}(Q)$, then $g\circ s_v\circ g^{-1}=s_{g(v)}$.
1. If $M$ has a finite basis, then $\det s_v=-1$. If $R$ is a field with $2\neq0$, the form $Q$ is nondegenerate, and $0<\dim M<\infty$,
   then the determinants of the elements of $\operatorname{O}(Q)$ are $1$ and $-1$, and the index of $\operatorname{SO}(Q)$ in
   $\operatorname{O}(Q)$ is $2$.
1. If $x,y\in M$ are such that $Q(x)=Q(y)$ and $Q(x-y)$ is a unit, then $s_{x-y}(x)=y$.
:::

:::{prf:proof}
(1) Let $c(x)=Q(v)^{-1}P_Q(x,v)$. This is a linear form, and $c(v)=2$, because $P_Q(v,v)=Q(2v)-2Q(v)=2Q(v)$. So $s_v$ is the reflection of
{prf:ref}`def-linear-reflection` with $v$ and $c$, and {prf:ref}`prop-linear-reflections`(1) gives
$s_v\circ s_v=\mathrm{id}_M$, $s_v(v)=-v$, and the statement on the vectors $x$ with $P_Q(x,v)=0$. In particular $s_v$ is bijective. For
$x\in M$ we have

$$
Q(x-c(x)v)=Q(x)-c(x)P_Q(x,v)+c(x)^2Q(v)=Q(x),
$$

since $c(x)Q(v)=P_Q(x,v)$. For a unit $a$ we have $Q(av)^{-1}P_Q(x,av)\,av=a^{-2}Q(v)^{-1}\,a\,P_Q(x,v)\,av=c(x)v$.

(2) By {prf:ref}`prop-linear-reflections`(2) the map $g\circ s_v\circ g^{-1}$ is the reflection with the vector $g(v)$ and the
linear form

$$
x\mapsto Q(v)^{-1}P_Q(g^{-1}(x),v)=Q(g(v))^{-1}P_Q(x,g(v)).
$$

(3) Let $u$ be the column of the coordinates of $v$ with respect to a finite basis, and let $w$ be the column of the values of $c$ at the
elements of the basis. The matrix of $s_v$ is $1-uw^{\mathsf T}$. By {prf:ref}`thm-matrix-determinant-lemma` its determinant is
$1-w^{\mathsf T}u=1-c(v)=-1$. Let $R$ be a field with $2\neq0$, and let $Q$ be nondegenerate with $0<\dim M<\infty$. If
$g\in\operatorname{O}(Q)$, then $g$ is in the isometry group of $P_Q$ by {prf:ref}`prop-isometry-groups-of-standard-forms`(4), so
$\det(g)^2=1$ by {prf:ref}`prop-adjoints-and-isometries-of-forms`(5), and $\det g\in\{1,-1\}$. Since $M\neq\{0\}$ and $Q$ is
nondegenerate, there is $v\in M$ with $Q(v)\neq0$, and $\det s_v=-1\neq1$.

(4) We have $Q(x-y)=Q(x)+Q(y)-P_Q(x,y)=2Q(x)-P_Q(x,y)=P_Q(x,x)-P_Q(x,y)=P_Q(x,x-y)$, and so $s_{x-y}(x)=x-(x-y)=y$.
:::

If $2$ is invertible in $R$, then $M$ is the direct sum of $Rv$ and the submodule of the $x$ with $P_Q(x,v)=0$, and $s_v$ is $-1$ on the
first and $1$ on the second summand. If $2=0$, then $s_v(v)=v$, and the formula for $s_v$ is still valid. For the quadratic form
$x\mapsto\langle x,x\rangle$ of a Euclidean space, $s_v$ is the reflection of {prf:ref}`def-euclidean-reflection` in the hyperplane
$\{x:\langle x,v\rangle=0\}$.

:::{prf:theorem} Generation of the orthogonal group by reflections
:label: thm-cartan-dieudonne

Let $K$ be a field in which $2\neq0$, and let $Q$ be a nondegenerate quadratic form on a vector space $V$ of finite dimension $n$ over $K$.

1. Every element of $\operatorname{O}(Q)$ is a product of at most $n$ reflections $s_v$ with $v\in V$ and $Q(v)\neq0$. The identity is
   the product of no reflections.
1. If $g\in\operatorname{O}(Q)$ is a product of $r$ such reflections, then $\dim\{x\in V:g(x)=x\}\geq n-r$ and $\det g=(-1)^r$. In
   particular $-\mathrm{id}_V$ is not a product of fewer than $n$ reflections, and $\operatorname{SO}(Q)$ consists of the products of an
   even number of reflections.
:::

:::{prf:proof}
Let $B=\frac12P_Q$ be the symmetric bilinear form with $B(x,x)=Q(x)$ ({prf:ref}`prop-quadratic-and-bilinear-forms`(3)). It is
nondegenerate, and $B(g(x),g(y))=B(x,y)$ for $g\in\operatorname{O}(Q)$ by {prf:ref}`prop-isometry-groups-of-standard-forms`(4).
Orthogonal complements are taken for $B$.

(2) For $Q(v)\neq0$ the elements of the hyperplane $\{x:B(x,v)=0\}$ are fixed by $s_v$. So the common kernel of $r$ linear forms, whose
dimension is at least $n-r$ by {prf:ref}`cor-dimension-formulas`, is fixed by a product of $r$ reflections. The formula for the
determinant follows from {prf:ref}`prop-reflections-of-quadratic-forms`(3). Since $2\neq0$, the map $-\mathrm{id}_V$ fixes only $0$,
so $r\geq n$ if it is a product of $r$ reflections. The last statement follows from (1) and $-1\neq1$.

(1) We use induction on $n$. For $n=0$ the group is trivial. Let $n\geq1$, suppose that the statement is true for the dimension $n-1$, and
let $g\in\operatorname{O}(Q)$. We distinguish three cases.

*First case: there is $a\in V$ with $Q(a)\neq0$ and $g(a)=a$.* Let $H$ be the orthogonal complement of $Ka$. By
{prf:ref}`thm-bilinear-orthogonal-complement` the space $V$ is the direct sum of $Ka$ and $H$, we have $\dim H=n-1$, and the restriction
of $B$ to $H$ is nondegenerate. Since $B(g(x),a)=B(g(x),g(a))=B(x,a)$, we have $g(H)=H$. By induction the restriction of $g$ to $H$ is a
product of $r\leq n-1$ reflections of $H$ with vectors $v_1,\dots,v_r\in H$. The reflections $s_{v_1},\dots,s_{v_r}$ of $V$ restrict to
these reflections of $H$, and they fix $a$, since $B(a,v_i)=0$. So $g=s_{v_1}\circ\dots\circ s_{v_r}$ is a product of at most $n-1$
reflections.

*Second case: there is $a\in V$ with $Q(a)\neq0$ and $Q(g(a)-a)\neq0$.* Let $s=s_{g(a)-a}$. Since $Q(g(a))=Q(a)$,
{prf:ref}`prop-reflections-of-quadratic-forms`(4) gives $s(g(a))=a$. By the first case $s\circ g$ is a product of at most $n-1$
reflections, so $g=s\circ(s\circ g)$ is a product of at most $n$ reflections.

*Third case: for every $a\in V$ with $Q(a)\neq0$ we have $g(a)\neq a$ and $Q(g(a)-a)=0$.* We first show that $n\geq3$. Since $B$ is
nondegenerate and $V\neq\{0\}$, there is $a\in V$ with $Q(a)\neq0$. Let $z=g(a)-a$. Then $z\neq0$ and $Q(z)=0$, so $z$ is not a multiple of
$a$, and $n\geq2$. From $Q(a)=Q(g(a))=Q(a+z)=Q(a)+2B(a,z)+Q(z)$ we get $B(a,z)=0$. If $n=2$, then $a$ and $z$ generate $V$, and $z$ is
orthogonal to both of them. This is impossible, because $B$ is nondegenerate.

Next we show that $Q(g(x)-x)=0$ for all $x\in V$. This is so if $Q(x)\neq0$ or $x=0$. Let $x\neq0$ and $Q(x)=0$. The orthogonal complement
$H$ of $Kx$ has dimension $n-1\geq2$. If $Q$ were $0$ on $H$, then $B$ would be $0$ on $H\times H$, and $H$ would be contained in
$H^\perp=Kx$, which is not possible. So there is $a\in H$ with $Q(a)\neq0$. For $c\in\{1,-1\}$ we have $Q(a+cx)=Q(a)\neq0$, so that

$$
0=Q\bigl(g(a+cx)-(a+cx)\bigr)=Q(g(a)-a)+2c\,B(g(a)-a,g(x)-x)+Q(g(x)-x).
$$

The first summand on the right is $0$. The sum of the two equations is $2Q(g(x)-x)=0$, so $Q(g(x)-x)=0$.

Let $W$ be the image of $g-\mathrm{id}_V$. We have shown that $Q$ is $0$ on $W$, so $B$ is $0$ on $W\times W$, and $W\subseteq W^\perp$.
Let $x\in W^\perp$ and $y\in V$. Then $B(g(x)-x,g(y)-y)=0$ and $B(x,g(y)-y)=0$. The sum of these equations is $B(g(x),g(y)-y)=0$, and
therefore $B(g(x),y)=B(g(x),g(y))=B(x,y)$. This holds for all $y\in V$, so $g(x)=x$. Hence $g$ is the identity on $W^\perp$. In the third
case this implies that $Q$ is $0$ on $W^\perp$, so $W^\perp\subseteq(W^\perp)^\perp=W$. So $W=W^\perp$, and $n=\dim W+\dim W^\perp=2\dim W$
is even. The map $g$ is the identity on $W$, and it induces the identity on $V/W$, because $g(y)-y\in W$ for all $y\in V$. By
{prf:ref}`prop-determinant-endomorphism`(4) we have $\det g=1$.

So every element of $\operatorname{O}(Q)$ in the third case has the determinant $1$, and if there is such an element, then $n$ is even. Let
$v\in V$ with $Q(v)\neq0$. Then $\det(s_v\circ g)=-1$, so $s_v\circ g$ belongs to one of the first two cases, and it is a product of
$r\leq n$ reflections. From $(-1)^r=-1$ we see that $r$ is odd. Since $n$ is even, $r\leq n-1$. So $g=s_v\circ(s_v\circ g)$ is a product of
at most $n$ reflections.
:::

The proof of (1) uses only the determinant formula of (2) and not its last statement. Item (1) can fail for a form over a field with two
elements, although its polar form is nondegenerate and the reflections are defined as before ({prf:ref}`ex-small-classical-groups`(5)).

(sec-classical-groups-examples)=
## Examples

:::{prf:example} Groups of small matrices
:label: ex-small-classical-groups

1. Let $S$ be a commutative ring with an involution. Then

   $$
   \operatorname{SU}_2(S)=\left\{\begin{pmatrix}a&-\bar b\\b&\bar a\end{pmatrix}:a,b\in S,\ a\bar a+b\bar b=1\right\}.
   $$

   In particular $\operatorname{SO}_2(R)$ consists of the matrices with the rows $(a,-b)$ and $(b,a)$ with $a,b\in R$ and $a^2+b^2=1$, and
   it is commutative.
1. Let $L$ be a field with $q^2$ elements, where $q$ is the order of a subfield, with the involution $\bar x=x^q$. Then
   $\operatorname{U}_1(L)$ has $q+1$ elements, $\operatorname{SU}_2(L)$ has $q(q^2-1)$ elements, and $\operatorname{U}_2(L)$ has
   $(q+1)q(q^2-1)$ elements.
1. The groups $\operatorname{SO}_2(\mathbb{F}_3)$, $\operatorname{O}_2(\mathbb{F}_3)$,
   $\operatorname{Sp}_2(\mathbb{F}_3)=\operatorname{SL}_2(\mathbb{F}_3)$, and $\operatorname{GL}_2(\mathbb{F}_3)$ have $4$, $8$, $24$, and
   $48$ elements. The group $\operatorname{Sp}_4(\mathbb{F}_2)$ has $720$ elements, and $\operatorname{SL}_4(\mathbb{F}_2)$ has $20160$
   elements.
1. Let $Q(x)=x_1^2+x_2^2+x_3^2$ on $\mathbb{F}_2^3$. The group $\operatorname{O}_3(\mathbb{F}_2)$ consists of the $6$ permutation
   matrices, $\operatorname{O}(Q)$ has $24$ elements, and the isometry group of $P_Q$ is $\operatorname{GL}_3(\mathbb{F}_2)$, which has
   $168$ elements.
1. Let $Q$ be the quadratic form $x\mapsto\det x$ on the vector space $M_2(\mathbb{F}_2)$ of dimension $4$, and let
   $a\in M_2(\mathbb{F}_2)$ have the rows $(0,1)$ and $(1,0)$. The polar form of $Q$ is nondegenerate, and the map $x\mapsto ax$ is in
   $\operatorname{O}(Q)$, but it is not a product of reflections $s_v$ with $Q(v)=1$.
:::

:::{prf:proof}
(1) Let $A\in M_2(S)$ have the rows $(a,c)$ and $(b,d)$ and the determinant $1$. Then $A^{-1}=\operatorname{adj}(A)$ has the rows $(d,-c)$
and $(-b,a)$ by {prf:ref}`cor-invertible-matrices`(1), and $A^*$ has the rows $(\bar a,\bar b)$ and $(\bar c,\bar d)$. So $A^*=A^{-1}$
if and only if $d=\bar a$ and $c=-\bar b$. In this case $\det A=a\bar a+b\bar b$. The product of the matrices in $\operatorname{SO}_2(R)$
that belong to $(a,b)$ and $(a',b')$ belongs to $(aa'-bb',ab'+ba')$, and this does not change when the two pairs are exchanged.

(2) Let $F$ be the subfield with $q$ elements. By {prf:ref}`thm-finite-field-order` the map $x\mapsto x^q$ is an automorphism of $L$
whose fixed elements are the elements of $F$, and its square is the identity. Hence $N(x)=x\bar x=x^{q+1}$ is in $F$ for $x\in L$, and $N$
is a homomorphism from $L^\times$ to $F^\times$. Its kernel $\operatorname{U}_1(L)$ has at most $q+1$ elements, because they are zeros of
the polynomial $X^{q+1}-1$. Since $L^\times$ has $(q+1)(q-1)$ elements and $F^\times$ has $q-1$ elements, the kernel has exactly $q+1$
elements and $N$ is surjective. By (1) we have to count the pairs $(a,b)\in L^2$ with $N(a)+N(b)=1$. If $N(a)=0$, then $a=0$ and there are
$q+1$ elements $b$. If $N(a)=1$, there are $q+1$ elements $a$, and $b=0$. For each of the $q-2$ other values of $N(a)$ there are $q+1$
elements $a$ and $q+1$ elements $b$. The number is

$$
2(q+1)+(q-2)(q+1)^2=(q+1)(q^2-q)=q(q^2-1).
$$

By {prf:ref}`prop-rules-for-classical-groups`(4) the order of $\operatorname{U}_2(L)$ is the product of the orders of
$\operatorname{SU}_2(L)$ and $\operatorname{U}_1(L)$.

(3) In $\mathbb{F}_3$ the equation $a^2+b^2=1$ holds exactly if one of $a$ and $b$ is $0$ and the other one is $1$ or $-1$. So
$\operatorname{SO}_2(\mathbb{F}_3)$ has $4$ elements by (1), and $\operatorname{O}_2(\mathbb{F}_3)$ has $8$ by
{prf:ref}`prop-rules-for-classical-groups`(4). The other orders are in {prf:ref}`thm-orders-of-linear-groups`
and {prf:ref}`thm-orders-of-symplectic-groups`, and $\operatorname{Sp}_2(\mathbb{F}_3)=\operatorname{SL}_2(\mathbb{F}_3)$ is
{prf:ref}`prop-symplectic-block-matrices`(3).

(4) A column $x$ of a matrix in $\operatorname{O}_3(\mathbb{F}_2)$ satisfies $x_1^2+x_2^2+x_3^2=1$, so it is one of the standard basis
vectors $e_1$, $e_2$, and $e_3$ or $e_1+e_2+e_3$. Two different columns $x$ and $y$ satisfy $x^{\mathsf T}y=0$. Since
$x^{\mathsf T}(e_1+e_2+e_3)=1$ for each of these four vectors $x$, the vector $e_1+e_2+e_3$ is not a column. So the columns are $e_1$,
$e_2$, and $e_3$ in some order, and all six orders occur. Since $c^2=c$ in $\mathbb{F}_2$, we have $Q(x)=x_1+x_2+x_3$. This is a nonzero
linear form, and $\operatorname{O}(Q)$ consists of the $g\in\operatorname{GL}(\mathbb{F}_2^3)$ that preserve it. Let $H$ be its kernel,
which has $4$ elements. The elements of $\operatorname{O}(Q)$ correspond to the bases $(y_1,y_2,y_3)$ of $\mathbb{F}_2^3$ with $Q(y_i)=1$
for all $i$, the images of $e_1$, $e_2$, and $e_3$. The four vectors with $Q(y)=1$ are $y_1+h$ with $h\in H$, and $y_1$, $y_1+h$, $y_1+h'$
form a basis if and only if $h$ and $h'$ are different and not $0$. So there are $4\cdot3\cdot2=24$ bases. The polar form of a linear form
is $0$, so every element of $\operatorname{GL}_3(\mathbb{F}_2)$ preserves it, and the order $168$ is in
{prf:ref}`thm-orders-of-linear-groups`(2).

(5) For $x\in M_2(\mathbb{F}_2)$ with the rows $(x_1,x_2)$ and $(x_3,x_4)$ we have $Q(x)=x_1x_4+x_2x_3$, so

$$
P_Q(x,y)=x_1y_4+x_4y_1+x_2y_3+x_3y_2,
$$

which is nondegenerate. The map $x\mapsto ax$ is bijective, and $\det(ax)=\det(a)\det(x)=\det x$ by {prf:ref}`thm-determinant-product`.
By {prf:ref}`ex-small-linear-groups`(2) the group $\operatorname{GL}_2(\mathbb{F}_2)$ is isomorphic to $S_3$. Let
$\varepsilon\colon\operatorname{GL}_2(\mathbb{F}_2)\to\{1,-1\}$ be the homomorphism that corresponds to the sign of permutations. It is
enough to prove that $\varepsilon(s_v(x))=\varepsilon(x)$ for all $v,x\in\operatorname{GL}_2(\mathbb{F}_2)$. Then every product $s$ of
reflections satisfies $\varepsilon(s(1_2))=1$, but $\varepsilon(a1_2)=-1$, since $a$ has order $2$ in a group isomorphic to $S_3$.

The adjugate of matrices of size $2$ is additive, and $x\operatorname{adj}(x)=\det(x)1_2$ by {prf:ref}`thm-adjugate-inverse`. So
$x\operatorname{adj}(v)+v\operatorname{adj}(x)=P_Q(x,v)1_2$. For $\det v=1$ we have $\operatorname{adj}(v)v=1_2$, and therefore

$$
s_v(x)=x+P_Q(x,v)v=x+x\operatorname{adj}(v)v+v\operatorname{adj}(x)v=v\operatorname{adj}(x)v,
$$

because $2=0$. If $x$ is invertible, then $\det x=1$ and $\operatorname{adj}(x)=x^{-1}$, so $s_v(x)=vx^{-1}v$ and
$\varepsilon(s_v(x))=\varepsilon(v)^2\varepsilon(x)^{-1}=\varepsilon(x)$.
:::

% history

Jordan studies the orthogonal substitutions modulo a prime number in his book of 1870. He defines them by the condition that they preserve
the sum of the squares, and he deduces that they form a group, that the inverse is the transposed substitution, and that the determinant is
$1$ or $-1$ modulo the prime (no. 196, pp. 155–156 of {cite}`Jordan1870`). For the prime $2$ the statement on the inverse is not true in
general ({prf:ref}`ex-small-classical-groups`(4)). For odd primes he expresses the order of the group by the numbers of solutions of the
congruences $x_1^2+\dots+x_k^2\equiv1$ (no. 201, p. 161 of {cite}`Jordan1870`). He also considers the substitutions that multiply an alternating
bilinear form in two sequences of $2n$ variables by a constant. According to Jordan, Hermite had to solve this problem in his work on the
transformation of abelian functions, and Jordan calls the group of these substitutions the abelian group
(no. 217, pp. 171–172 of {cite}`Jordan1870`). For the subgroup of the substitutions that do not change the form, which is the symplectic group
modulo $p$, he finds generators and the order, and he remarks that all its elements have the determinant $1$ because the generators have
this property (nos. 219–223, pp. 173–176 of {cite}`Jordan1870`).

Dickson's book of 1901 contains the same results for the symplectic groups over all finite fields; he calls them special abelian linear
groups (Sections 110–115, pp. 89–94 of {cite}`Dickson1901`). It also treats the unitary groups over finite fields, under the name of
hyperorthogonal groups, with the matrices of size $2$ as the first case (Sections 143 and 144, pp. 131–132 of {cite}`Dickson1901`). For the
orthogonal groups of the quadratic forms over finite fields in which $2\neq0$ he shows that equivalent forms have conjugate groups
(Section 169, p. 158 of {cite}`Dickson1901`). In an article of the same year he gives generators of determinant $1$ for the symplectic groups
over every field (Section 4, pp. 367–368 of {cite}`Dickson1901Arbitrary`).

Cayley proved in 1849 that the determinant of an alternating matrix of odd size is $0$ and that for even size it is the square of a
function that, as he says, Jacobi had treated in a paper on Pfaff's method of integration (pp. 411–412 of the reprint of {cite}`Cayley1849`).
Artin defines the Pfaffian by the argument with a unique factorisation domain that is used on this page, and he gives two proofs that
symplectic matrices over a field have the determinant $1$, one with generators and one with the Pfaffian
(Chapter III, Section 5, pp. 138–141 of {cite}`Artin1957`). The same argument for the Pfaffian, for matrices over every commutative ring, is in
notes of Conrad (Section 5, pp. 31–33 of {cite}`ConradBilinearForms`). Knapp defines the Pfaffian by a sum over permutations. In exercises he
shows that its square is the determinant (Chapter VI, Problems 23–28, pp. 299–300 of {cite}`Knapp2016a`) and that symplectic matrices over a
field have the determinant $1$ (Chapter VIII, Problems 40–43, pp. 449–450 of {cite}`Knapp2016a`). The sign in item (2) of
{prf:ref}`thm-determinant-of-symplectic-matrices` is found there for the complex numbers first, by an argument with connected sets. The
groups of matrices that preserve a form over a field are treated in the text of his book
(Chapter VI, Section 5, pp. 260–262 of {cite}`Knapp2016a`). Artin also determines the order of the symplectic groups over finite fields
(Chapter III, Section 6, pp. 146–147 of {cite}`Artin1957`). He counts the pairs of {prf:ref}`thm-orders-of-symplectic-groups`(1) and uses
the subgroup that fixes such a pair, whereas this page counts the symplectic bases.

Artin attributes the theorem that every isometry is a product of at most $n$ reflections to Élie Cartan and Dieudonné
(Chapter III, Section 4, pp. 129–130 of {cite}`Artin1957`). The proof on this page is his proof, with a shorter argument for spaces of
dimension $2$. Voight states the theorem under the names of Cartan and Dieudonné and refers to other books for the proof
(Theorem 4.5.7, p. 57 of {cite}`Voight2021`). He defines the orthogonal group of a quadratic form over an arbitrary field
(Definition 4.2.6, p. 49 of {cite}`Voight2021`). For fields in which $2\neq0$ he defines the special orthogonal group by the determinant and
writes the reflections with the polar form, as on this page (Definition 4.5.1 and 4.5.6, pp. 55–56 of {cite}`Voight2021`). The notes of Conrad
are expository notes that have not been refereed.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra`. The unitary and the orthogonal
groups of matrices are in `UnitaryGroup.lean` (by Shing Tak Lam), and the symplectic groups are in
`SymplecticGroup.lean` (by Matej Penciak, Moritz Doll, Fabien Clery, Seed Prover, and Huanyu Zheng). Mathlib's matrix $J$ is
$-J_n$ in the notation of this page, and the condition is $AJA^{\mathsf T}=J$ instead of $A^{\mathsf T}JA=J$; both choices give the same
group. The proof in Mathlib that symplectic matrices have the determinant $1$ reduces the statement to local rings and does not use the
Pfaffian. The other links are to Tau Ceti (by the Tau Ceti contributors, except for `Matrix/OrthogonalGroup/QuadraticForm.lean`
and `QuadraticForm/CartanDieudonne/SpecialOrthogonal.lean`, which are by Codex), most of them to the directory
`TauCeti/LinearAlgebra`. The orthogonal group of a quadratic form, the reflections, and the theorem on generation by reflections
are in the folder `QuadraticForm`, isometry groups are in `SesquilinearForm/IsometryGroup.lean` and
`BilinearForm/Isometry.lean`, the order of the symplectic groups is in `SymplecticGroup/Card.lean`, the Pfaffian is in
the folder `Matrix/Pfaffian`, the compactness and the topology of the unitary groups are in the folder
`TauCeti/Topology/Algebra`, and the order of the unitary group of size $1$ over a finite field is in
`TauCeti/FieldTheory/Finite/NormOne.lean`. In Tau Ceti the special orthogonal group of a quadratic form is defined by the
determinant over every commutative ring, and the Pfaffian is defined by a sum over perfect matchings.
