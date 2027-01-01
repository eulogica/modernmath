(sec-surjections-between-lattices)=
# Equivariant surjections between lattices

An equivariant surjection between two lattices over a finite group is a surjective homomorphism that commutes with the action of the group;
an algorithm decides whether there is one, also when congruences, values on a sublattice, and a polynomial inequation are prescribed.

The kernel of such a surjection $f\colon M\to A$ is a lattice of rank $\operatorname{rank}M-\operatorname{rank}A$. By the Jordan–Zassenhaus
theorem there are only finitely many such lattices up to isomorphism, and there are only finitely many classes of extensions of $A$ by each
of them. So one can compute finitely many surjections $p\colon D\to A$ such that every surjection from $M$ onto $A$ is $p\circ U$ for one of
them and an isomorphism $U\colon M\to D$. A congruence for $f$ then becomes a condition on the residue of $U$ modulo an integer, and the
residues of the isomorphisms are found by the algorithm for simultaneous conjugacy in arithmetic groups ([](#sec-integral-matrix-groups)).
The isomorphisms with a given residue are the maps $U_0\circ V$, where $V$ runs through an arithmetic group whose generators can be
computed, and a polynomial of a given degree vanishes at all of them as soon as it vanishes at finitely many of them, which a closure
computation finds.

For example, let $Q$ be the trivial group. Then the lattices are the free abelian groups of finite rank, and every homomorphism commutes
with the action. A homomorphism $\mathbb{Z}^2\to\mathbb{Z}^2$ with the matrix $F$ is surjective if and only if $\det F=\pm1$
({prf:ref}`cor-invertible-matrices`(1)). The matrix

$$
\begin{pmatrix}2&5\\5&13\end{pmatrix}
$$

has determinant $1$ and is congruent modulo $5$ to the diagonal matrix with the entries $2$ and $3$. Every matrix that is congruent modulo
$5$ to the diagonal matrix with the entries $2$ and $1$ has a determinant congruent to $2$ modulo $5$, so it is not $\pm1$, and none of
these matrices gives a surjection, although the residue is invertible over $\mathbb{Z}/5\mathbb{Z}$. For a nontrivial group the residues
that occur depend on the isomorphisms between lattices, and {prf:ref}`prop-surjection-residues` decides the question in general.

This page contains, as its main results, the reduction of the equivariant surjections from $M$ onto $A$ to finitely many surjections and the
isomorphisms of lattices ({prf:ref}`prop-surjection-types`); algorithms that decide whether there is an equivariant surjection with
prescribed residues ({prf:ref}`prop-surjection-residues`), with a prescribed image of a class in the second cohomology
({prf:ref}`prop-surjection-prescribed-class`), with prescribed values on finitely many elements and a description of all such surjections
({prf:ref}`thm-relative-surjection`), with in addition a polynomial that does not vanish ({prf:ref}`thm-relative-surjection-polynomial`);
and an algorithm for equivariant maps that take prescribed values and map a given sublattice onto the target
({prf:ref}`thm-designated-generation-lattices`). These results are used on the page on epimorphisms onto virtually abelian groups
([](#sec-epimorphisms-virtually-abelian)).

It also contains algorithms of integral linear algebra for solutions, kernels, saturations, and intersections
({prf:ref}`lem-integral-linear-algebra`); a list of the isomorphisms between two lattices modulo an integer, with generators of the group of
automorphisms that are trivial modulo this integer ({prf:ref}`lem-isomorphism-residues`); the reduction of the surjections with prescribed
values on a sublattice to surjections between quotient lattices ({prf:ref}`lem-relative-surjections`), with an example
({prf:ref}`ex-relative-surjection`); and a finite set of points of a finitely generated matrix group that detects every polynomial of
bounded degree that does not vanish on the group ({prf:ref}`lem-polynomial-orbit-span`).

**Conventions.** On this page $Q$ is a finite group with identity $1$, and $m=|Q|$ is its order. Lattices over $Q$, $Q$-maps, sublattices,
and saturated subgroups are those of {prf:ref}`def-lattice-over-finite-group`, and $S^{\mathrm{sat}}$ is the saturation of a subgroup $S$
({prf:ref}`lem-saturated-sublattices`(3)). For $Q$-lattices $M$ and $A$, $\operatorname{Hom}_Q(M,A)$ is the group of $Q$-maps from $M$ to
$A$, and $\operatorname{Aut}_Q(M)$ is the group of isomorphisms of $Q$-lattices from $M$ onto $M$. We often write $pU$ for the composite
$p\circ U$. Vectors are columns, and $M_{s,r}(R)$ is the set of matrices over $R$ with $s$ rows and $r$ columns. Let $u\geq1$ be an integer.
The residue modulo $u$ of a matrix in $M_{s,r}(\mathbb{Z})$ is the matrix in $M_{s,r}(\mathbb{Z}/u\mathbb{Z})$ of the residue classes of its
entries ({prf:ref}`def-integers-modulo-n`). Two homomorphisms $f,f'\colon M\to A$ of abelian groups are congruent modulo $u$, written
$f\equiv f'\pmod u$, if $f(x)-f'(x)\in uA$ for all $x\in M$. If $M$ and $A$ are free of finite rank, this holds if and only if the matrices
of $f$ and $f'$ in any bases have the same residue modulo $u$, because the $j$-th column of the matrix of $f-f'$ is the coordinate vector of
the value of $f-f'$ at the $j$-th basis vector, and $uA$ consists of the elements whose coordinates lie in $u\mathbb{Z}$. Congruence modulo
$u$ implies congruence modulo every divisor of $u$. The degree of a monomial is the sum of its exponents, and a statement $\deg F\leq d$
about a polynomial includes the polynomial $0$.

As on the page on integral matrix groups ([](#sec-integral-matrix-groups)), integers, rational numbers, matrices, and finite lists of such
objects are coded by natural numbers, an algorithm that computes something is a computable function in the sense of
{prf:ref}`def-computable-function`, and an algorithm decides a question if it computes the answer. A finite group is given by its
multiplication table, and a $Q$-lattice by its matrices in a basis ({prf:ref}`def-lattice-over-finite-group`(2)). Elements of a $Q$-lattice
are given by their coordinates in this basis, homomorphisms between $Q$-lattices by their matrices in these bases, a residue modulo $u$ by a
matrix with entries in $\{0,1,\dots,u-1\}$, and a polynomial with rational coefficients by its coefficients. The matrix and the residue of a
homomorphism between given $Q$-lattices refer to the given bases. For a homomorphism $f\colon M\to A$ between $Q$-lattices of ranks $n$ and
$r$, for $y\in\mathbb{Z}^b$, and for a polynomial $F$ in $rn+b$ variables, $F(f,y)$ is the value of $F$ at the $rn$ entries of the matrix of
$f$, in a fixed order, and the $b$ entries of $y$.

(sec-integral-linear-algebra-lattices)=
## Integral linear algebra

The algorithms of this page solve linear equations over the integers, compute kernels, and compute saturations. The searches below terminate
because the objects they look for exist by the theory of the Hermite normal form.

:::{prf:lemma} Algorithms of integral linear algebra
:label: lem-integral-linear-algebra

There are algorithms for the following tasks.

1. Given a matrix $Y\in M_{p,q}(\mathbb{Z})$ and a vector $w\in\mathbb{Z}^p$, decide whether $Yx=w$ for some $x\in\mathbb{Z}^q$, and compute
   such an $x$ if there is one.
1. Given $Y\in M_{p,q}(\mathbb{Z})$, compute a basis of the group $\{x\in\mathbb{Z}^q:Yx=0\}$.
1. Given vectors $g_1,\dots,g_l\in\mathbb{Z}^n$, with $l\geq0$, that generate a subgroup $S$, compute the rank $s$ of $S$, a basis of $S$,
   the index $[S^{\mathrm{sat}}:S]$, and a matrix $W\in M_n(\mathbb{Z})$ with $\det W=\pm1$ whose first $s$ columns form a basis of
   $S^{\mathrm{sat}}$.
1. Given finite sets of generators of two subgroups $S_1$ and $S_2$ of $\mathbb{Z}^n$, compute a finite set of generators of $S_1\cap S_2$.

Let $Q$ be a finite group, let $\rho\colon Q\to\operatorname{GL}_n(\mathbb{Z})$ be a homomorphism, let $S$ be a sublattice of
$\mathbb{Z}^n_\rho$ of rank $s$, and let $W$ be as in (3), with the columns $w_1,\dots,w_n$. Then $S^{\mathrm{sat}}$ is a sublattice, the
images of $w_{s+1},\dots,w_n$ form a basis of the $Q$-lattice $\mathbb{Z}^n_\rho/S^{\mathrm{sat}}$, and in this basis the matrix of $q\in Q$
is the matrix of the entries of $W^{-1}\rho(q)W$ in the last $n-s$ rows and the last $n-s$ columns.
:::

:::{prf:proof}
The rank of an integral or rational matrix is the largest size of a square submatrix with nonzero determinant
({prf:ref}`prop-rank-and-minors`), so it can be computed. An integral matrix $X\in M_q(\mathbb{Z})$ with $\det X=\pm1$ is invertible in
$M_q(\mathbb{Z})$, and its columns are linearly independent ({prf:ref}`cor-invertible-matrices`).

(1) Let $r$ be the rank of $Y$. If $r=0$, then $Y=0$, and there is a solution if and only if $w=0$; then $x=0$ is one. Let $r\geq1$. The
algorithm computes the largest absolute value $\Delta$ of an $r$-minor of $Y$ and the largest absolute value $\Delta_w$ of an $r$-minor of
the matrix $(Y\;w)$. By {prf:ref}`prop-integral-linear-systems`(4), if $Yx=w$ has a solution in $\mathbb{Z}^q$, then it has one whose
entries have absolute value at most $\Delta_w+(q-r)\Delta$. The algorithm tests the finitely many vectors with entries in this range.

(2) Let $r$ be the rank of $Y$. The algorithm runs through all matrices $X\in M_q(\mathbb{Z})$, in the order of their code numbers, until it
finds one with $\det X=\pm1$ such that the last $q-r$ columns of $YX$ are $0$. Such a matrix exists by
{prf:ref}`thm-hermite-normal-form`(2), which gives $X$ with $YX=(H\;0)$, where $H$ has $r$ columns. So the search terminates
({prf:ref}`prop-computable-set-closure`(5)). The output is the family of the last $q-r$ columns $x_{r+1},\dots,x_q$ of $X$. They lie in the
kernel $K=\{x:Yx=0\}$, and they are linearly independent. Let $x\in K$, and let $z=X^{-1}x\in\mathbb{Z}^q$. The columns of $YX$ span the
same space as those of $Y$, since $X$ is invertible, so $YX$ has rank $r$; as its last $q-r$ columns are $0$, its first $r$ columns are
linearly independent. From $0=Yx=YXz$ we get $z_1=\dots=z_r=0$, and so $x=\sum_{j>r}z_jx_j$. Hence $x_{r+1},\dots,x_q$ is a basis of $K$.

(3) Let $G\in M_{n,l}(\mathbb{Z})$ be the matrix with the columns $g_1,\dots,g_l$. Its column space over $\mathbb{Q}$ is $\mathbb{Q}S$, so
its rank is $s=\dim\mathbb{Q}S=\operatorname{rank}S$ ({prf:ref}`lem-saturated-sublattices`(1)). The algorithm runs through all matrices
$W\in M_n(\mathbb{Z})$ until it finds one with $\det W=\pm1$ such that for $j\leq s$ the matrix $(G\;w_j)$ has rank $s$, that is,
$w_j\in\mathbb{Q}S$. Such a matrix exists. Indeed, $S^{\mathrm{sat}}$ is saturated of rank $s$ ({prf:ref}`lem-saturated-sublattices`(3)), so
$\mathbb{Z}^n=S^{\mathrm{sat}}\oplus T$ for a subgroup $T$, which is free as a subgroup of $\mathbb{Z}^n$
({prf:ref}`lem-saturated-sublattices`(1),(2)). A basis of $S^{\mathrm{sat}}$ followed by a basis of $T$ is a basis of $\mathbb{Z}^n$; the
matrix $W$ with these columns defines a bijection $x\mapsto Wx$ of $\mathbb{Z}^n$, so $\det W=\pm1$ by
{prf:ref}`cor-invertible-matrices`(1), and its first $s$ columns lie in $S^{\mathrm{sat}}\subseteq\mathbb{Q}S$. So the search terminates.
Let $W$ be the matrix found. Its first $s$ columns lie in $\mathbb{Z}^n\cap\mathbb{Q}S=S^{\mathrm{sat}}$ and are linearly independent, so
they form a basis of the space $\mathbb{Q}S$ of dimension $s$. Let $x\in S^{\mathrm{sat}}$ and $z=W^{-1}x\in\mathbb{Z}^n$. Since
$x\in\mathbb{Q}S$ is a rational combination of $w_1,\dots,w_s$ and $w_1,\dots,w_n$ is a basis of $\mathbb{Q}^n$, we have $z_j=0$ for $j>s$.
So $w_1,\dots,w_s$ is a basis of $S^{\mathrm{sat}}$.

For the index, the vectors $W^{-1}g_i$ have their last $n-s$ entries equal to $0$; let $Z\in M_{s,l}(\mathbb{Z})$ be the matrix of their
first $s$ entries. The isomorphism $\mathbb{Z}^s\to S^{\mathrm{sat}}$, $z\mapsto\sum_{j\leq s}z_jw_j$, maps $Z\mathbb{Z}^l$ onto $S$, so
$[S^{\mathrm{sat}}:S]=[\mathbb{Z}^s:Z\mathbb{Z}^l]$. The matrix $Z$ has rank $s$, and by {prf:ref}`prop-integral-linear-systems`(3) this
index is the nonnegative generator of the ideal generated by the $s$-minors of $Z$, that is, their greatest common divisor; for $s=0$ it is
$1$. For a basis of $S$, the algorithm runs through all matrices $X\in M_{l,s}(\mathbb{Z})$ until the columns of $GX$ generate $S$, which it
tests by applying (1) to $GX$ and each $g_i$. A basis of $S$ has $s$ elements ({prf:ref}`lem-saturated-sublattices`(1)), each an integral
combination of the $g_i$, so the search terminates. The $s$ columns of $GX$ generate $S$, so they span $\mathbb{Q}S$, which has dimension
$s$; hence they are linearly independent, and they form a basis of $S$.

(4) Let $G_1\in M_{n,l_1}(\mathbb{Z})$ and $G_2\in M_{n,l_2}(\mathbb{Z})$ have the given generators as columns. By (2) the algorithm
computes a basis $(y_1,z_1),\dots,(y_t,z_t)$ of the kernel of $(G_1\;{-G_2})$, with $y_i\in\mathbb{Z}^{l_1}$ and $z_i\in\mathbb{Z}^{l_2}$,
and it outputs $G_1y_1,\dots,G_1y_t$. These vectors are equal to $G_2z_i$, so they lie in $S_1\cap S_2$. Conversely, if $x=G_1y=G_2z$, then
$(y,z)$ lies in the kernel, so $(y,z)=\sum_ic_i(y_i,z_i)$ with $c_i\in\mathbb{Z}$, and $x=\sum_ic_iG_1y_i$.

For the last assertion, $S^{\mathrm{sat}}$ is a saturated sublattice by {prf:ref}`lem-saturated-sublattices`(6), and the quotient is a
$Q$-lattice. The columns $w_1,\dots,w_n$ form a basis of $\mathbb{Z}^n$, and $\mathbb{Z}^n=S^{\mathrm{sat}}\oplus T'$, where $T'$ is
generated by $w_{s+1},\dots,w_n$; so the images of $w_{s+1},\dots,w_n$ form a basis of the quotient. Let $X(q)=W^{-1}\rho(q)W$. Then
$qw_j=\rho(q)w_j=\sum_iX(q)_{ij}w_i$. In the quotient the images of $w_1,\dots,w_s$ are $0$, so for $j>s$ the image of $qw_j$ is the sum
over $i>s$ of $X(q)_{ij}$ times the image of $w_i$.
:::

(sec-surjection-types)=
## Surjections up to isomorphism of the source

The kernel of an equivariant surjection is a lattice of known rank, and the surjection is an extension of the target by its kernel. Since
there are finitely many kernels and finitely many extensions, the surjections fall into finitely many classes, and congruence conditions
reduce to the residues of isomorphisms of lattices.

:::{prf:proposition} Surjections up to isomorphism of the source
:label: prop-surjection-types

Let $Q$ be a finite group, and let $M$ and $A$ be $Q$-lattices of ranks $n$ and $r$.

1. There is an algorithm that computes from $Q$, $M$, and $A$ a finite list of pairs $(D_1,p_1),\dots,(D_N,p_N)$, where $D_i$ is a
   $Q$-lattice of rank $n$ and $p_i\colon D_i\to A$ is a surjective $Q$-map, with the following property: a homomorphism $f\colon M\to A$ is
   a surjective $Q$-map if and only if $f=p_i\circ U$ for some $i$ and some isomorphism $U\colon M\to D_i$ of $Q$-lattices. If $n<r$, the
   list is empty.
1. The surjective $Q$-maps from $M$ to $A$ form at most $N$ orbits under the action of the group $\operatorname{Aut}_Q(M)$ of isomorphisms
   of $Q$-lattices from $M$ onto $M$ by $(V,f)\mapsto f\circ V^{-1}$.
:::

:::{prf:proof}
(1) Let $f\colon M\to A$ be a surjective homomorphism, and let $K$ be its kernel. Since $A$ is torsion-free, $K$ is saturated
({prf:ref}`lem-saturated-sublattices`(5)), and $M/K$ is free of rank $n-\operatorname{rank}K$ by {prf:ref}`lem-saturated-sublattices`(2).
Since $M/K\cong A$, we get $r=n-\operatorname{rank}K$ ({prf:ref}`prop-rank-of-free-modules`(1)). So there is no surjective homomorphism if
$n<r$, and the algorithm then gives the empty list.

Let $n\geq r$ and $s=n-r$. By {prf:ref}`thm-jordan-zassenhaus`(1) the algorithm computes homomorphisms $\rho_1,\dots,\rho_k\colon
Q\to\operatorname{GL}_s(\mathbb{Z})$ such that every $Q$-lattice of rank $s$ is isomorphic to one of the lattices
$C_j=\mathbb{Z}^s_{\rho_j}$. For each $j$ it computes, by {prf:ref}`prop-extensions-of-lattices`(5), a finite list of crossed homomorphisms
$c$ such that every extension of $A$ by $C_j$ is equivalent to one of the extensions $E_c$, given by $0\to
C_j\xrightarrow{i}D_c\xrightarrow{p}A\to0$ with $p(x,y)=y$, together with the matrices of $D_c$. The output consists of the pairs $(D_c,p)$
for all $j$ and all $c$ in these lists. Each $D_c$ is a $Q$-lattice of rank $r+s=n$ by {prf:ref}`prop-extensions-of-lattices`(1), and each
$p$ is a surjective $Q$-map. The cases $r=0$ and $s=0$ are included.

If $f=p\circ U$ for such a pair and an isomorphism $U$, then $f$ is a surjective $Q$-map. Conversely, let $f\colon M\to A$ be a surjective
$Q$-map, and let $K$ be its kernel. It is a sublattice, since $f(qx)=qf(x)$, and it has rank $s$ by the first paragraph, so it is a
$Q$-lattice of rank $s$. Hence there is an isomorphism $\varphi\colon C_j\to K$ of $Q$-lattices for some $j$. Let $\iota\colon K\to M$ be
the inclusion. The sequence

$$
0\to C_j\xrightarrow{\;\iota\circ\varphi\;}M\xrightarrow{\;f\;}A\to0
$$

is exact, so it is an extension of $A$ by $C_j$, and it is equivalent to $E_c$ for some $c$ in the list for $j$. Since the inverse of an
equivalence is an equivalence, there is an isomorphism $U\colon M\to D_c$ of $\mathbb{Z}Q$-modules with $U\circ\iota\circ\varphi=i$ and
$p\circ U=f$ ({prf:ref}`def-lattice-over-finite-group`(6)). This is the required representation of $f$.

(2) If $f$ is a surjective $Q$-map and $V\in\operatorname{Aut}_Q(M)$, then $f\circ V^{-1}$ is a surjective $Q$-map, so the group acts. If
$f=p_iU$ and $f'=p_iU'$ with isomorphisms $U,U'\colon M\to D_i$, then $f'=f\circ(U^{-1}U')$, and $U^{-1}U'\in\operatorname{Aut}_Q(M)$; so
$f$ and $f'$ lie in the same orbit. By (1) every surjective $Q$-map is of the form $p_iU$ for some $i$, so there are at most $N$ orbits.
:::

:::{prf:lemma} Isomorphisms of lattices modulo an integer
:label: lem-isomorphism-residues

Let $Q$ be a finite group, let $M$ and $D$ be $Q$-lattices of the same rank $n\geq0$, let $u\geq1$ be an integer, and let

$$
\Gamma=\{V\in\operatorname{Aut}_Q(M):V\equiv\mathrm{id}_M\pmod u\},
$$

where $\operatorname{Aut}_Q(M)$ is the group of isomorphisms of $Q$-lattices from $M$ onto $M$.

1. There is an algorithm that computes from $Q$, $M$, $D$, and $u$ a finite list of isomorphisms $M\to D$ of $Q$-lattices such that every
   isomorphism $M\to D$ of $Q$-lattices is congruent modulo $u$ to exactly one element of the list.
1. If $U_0\colon M\to D$ is an isomorphism of $Q$-lattices, then the isomorphisms $U\colon M\to D$ of $Q$-lattices with $U\equiv U_0\pmod u$
   are exactly the maps $U_0\circ V$ with $V\in\Gamma$.
1. There is an algorithm that computes from $Q$, $M$, and $u$ a finite set of generators of $\Gamma$, given by their matrices in the basis
   of $M$.
:::

:::{prf:proof}
For $n=0$ the groups $M$ and $D$ are $0$, there is exactly one homomorphism $M\to D$, it is an isomorphism, and $\Gamma$ is trivial; the
list that consists of this map has the property of (1), and the empty set generates $\Gamma$. Let $n\geq1$, and let $\rho(q)$ and
$\sigma(q)$ be the matrices of $q\in Q$ in the given bases of $M$ and $D$. By {prf:ref}`lem-matrices-of-lattices`(2) the isomorphisms $M\to
D$ of $Q$-lattices are the matrices $U\in\operatorname{GL}_n(\mathbb{Z})$ with $U\rho(q)=\sigma(q)U$ for all $q\in Q$, and
$\operatorname{Aut}_Q(M)$ consists of the $V\in\operatorname{GL}_n(\mathbb{Z})$ with $V\rho(q)=\rho(q)V$ for all $q$. Two of these maps are
congruent modulo $u$ if and only if their matrices have the same residue. So $\Gamma$ is the group of the $V\in\Gamma_n(u)$ with
$V\rho(q)=\rho(q)V$ for all $q$, where $\Gamma_n(u)$ is the principal congruence subgroup of level $u$
({prf:ref}`def-principal-congruence-subgroup`). The group $\Gamma_n(u)$ is explicitly given in the sense of {prf:ref}`def-arithmetic-group`,
as a subgroup of $\operatorname{GL}_n(\mathbb{Z})$, by the empty list of polynomials, the bound $u^{n^2}$ for its index
({prf:ref}`prop-sln-residually-finite`(1)), and the algorithm that reduces the entries of a matrix modulo $u$. The inverse of a matrix in
$\operatorname{GL}_n(\mathbb{Z})$ has integral entries ({prf:ref}`cor-invertible-matrices`(1)).

(2) Let $V\in\Gamma$. Then $U_0V$ is an isomorphism of $Q$-lattices, and $U_0V-U_0=U_0(V-1_n)$ has all its entries in $u\mathbb{Z}$.
Conversely, let $U$ be an isomorphism with $U\equiv U_0\pmod u$, and let $V=U_0^{-1}U$. Then $V\in\operatorname{Aut}_Q(M)$, and
$V-1_n=U_0^{-1}(U-U_0)$ has all its entries in $u\mathbb{Z}$; so $V\in\Gamma$ and $U=U_0V$.

(1) First the algorithm computes, for every residue $R$ modulo $u$ of a matrix in $\operatorname{GL}_n(\mathbb{Z})$, a matrix
$U_R\in\operatorname{GL}_n(\mathbb{Z})$ with the residue $R$. Let $X$ be the set of the transvections $E_{ij}(1)$ and $E_{ij}(-1)$ with
$i\neq j$ together with the matrix $D_n(-1)$. By {prf:ref}`prop-integral-elementary-matrices`(2), every matrix in
$\operatorname{GL}_n(\mathbb{Z})$ is a product of elements of $X$, with the empty product $1_n$. The algorithm starts with the list $(1_n)$.
It takes the elements of the list one after the other and multiplies each of them from the right by each element of $X$; it appends a
product to the list if its residue is not the residue of an element of the list. Since there are at most $u^{n^2}$ residues, it stops after
finitely many steps. At the end the set of the residues of the elements of the list contains the residue of $1_n$ and is closed under
multiplication from the right by the residues of the elements of $X$, so it contains the residues of all products of elements of $X$, that
is, of all matrices in $\operatorname{GL}_n(\mathbb{Z})$. The elements of the list are the matrices $U_R$.

Next, for each $U_R$, the algorithm decides by {prf:ref}`cor-simultaneous-conjugacy`, applied to the group $\Gamma_n(u)$ and to the matrices
$B_q=\rho(q)$ and $C_q=U_R^{-1}\sigma(q)U_R$ for $q\in Q$, whether there is $V\in\Gamma_n(u)$ with $VB_qV^{-1}=C_q$ for all $q$, and
computes such a $V$ if there is one. In this case it puts $U_RV$ into the output. Then $U_RV\in\operatorname{GL}_n(\mathbb{Z})$ and
$(U_RV)\rho(q)(U_RV)^{-1}=U_RC_qU_R^{-1}=\sigma(q)$, so $U_RV$ is an isomorphism of $Q$-lattices, and its residue is $R$, since
$V\equiv1_n\pmod u$. The elements of the output have pairwise different residues. Let $U\colon M\to D$ be an isomorphism of $Q$-lattices,
with the residue $R$. Then $V'=U_R^{-1}U$ lies in $\Gamma_n(u)$ and satisfies $V'\rho(q)V'^{-1}=U_R^{-1}\sigma(q)U_R$ for all $q$, so the
test for $U_R$ succeeds, and the output contains an isomorphism with the residue $R$, which is congruent to $U$ modulo $u$.

(3) By {prf:ref}`cor-generators-of-centralisers`, applied to the explicitly given group $\Gamma_n(u)$ and to the matrices $\rho(q)$ for
$q\in Q$, the algorithm computes a finite set of generators of the group of the $V\in\Gamma_n(u)$ with $V\rho(q)=\rho(q)V$ for all $q$,
which is $\Gamma$.
:::

Items (1) and (3) rest, through {prf:ref}`cor-simultaneous-conjugacy` and {prf:ref}`cor-generators-of-centralisers`, on theorems on
arithmetic groups that are stated without proof on the page on integral matrix groups ([](#sec-integral-matrix-groups)). So do all
algorithms below that decide whether there is a surjection, since they use this lemma.

:::{prf:proposition} Surjections with prescribed residues
:label: prop-surjection-residues

There is an algorithm for the following task. The input consists of a finite group $Q$, of $Q$-lattices $M$ and $A$ of ranks $n$ and $r$, of
an integer $u\geq1$, and of a finite set $\Pi\subseteq M_{r,n}(\mathbb{Z}/u\mathbb{Z})$. The algorithm decides whether there is a surjective
$Q$-map $f\colon M\to A$ whose matrix has its residue modulo $u$ in $\Pi$, and it computes such an $f$ if there is one.
:::

:::{prf:proof}
The algorithm computes the pairs $(D_i,p_i)$ of {prf:ref}`prop-surjection-types`(1), and for each $i$ the list of isomorphisms $U\colon M\to
D_i$ of {prf:ref}`lem-isomorphism-residues`(1) for the modulus $u$. For each $i$ and each $U$ in the list for $i$ it computes the residue of
the matrix of $p_iU$. If one of these residues lies in $\Pi$, it gives the corresponding map $p_iU$, which is a surjective $Q$-map;
otherwise it answers that there is no such map. Suppose that $f$ is a surjective $Q$-map with its residue in $\Pi$. By
{prf:ref}`prop-surjection-types`(1), $f=p_iU'$ for some $i$ and some isomorphism $U'\colon M\to D_i$, and $U'\equiv U\pmod u$ for some $U$
in the list for $i$. Then $p_iU'-p_iU=p_i(U'-U)$ takes its values in $p_i(uD_i)\subseteq uA$, so $p_iU\equiv f\pmod u$, and the residue of
$p_iU$ lies in $\Pi$. So the answer of the algorithm is correct. For $n<r$ the list of pairs is empty, and the answer is negative, as it
must be.
:::

:::{prf:proposition} Surjections with a prescribed image of a cohomology class
:label: prop-surjection-prescribed-class

There is an algorithm for the following task. The input consists of a finite group $Q$, of $Q$-lattices $M$ and $A$, and of $2$-cocycles
$\alpha\colon Q\times Q\to M$ and $\beta\colon Q\times Q\to A$, that is, of functions with

$$
q\gamma(t,v)-\gamma(qt,v)+\gamma(q,tv)-\gamma(q,t)=0\qquad(q,t,v\in Q)
$$

for $\gamma=\alpha$ and $\gamma=\beta$. The algorithm decides whether there is a surjective $Q$-map $f\colon M\to A$ with
$f_*[\alpha]=[\beta]$ in $H^2(Q;A)$, where $f_*$ is induced by $\gamma\mapsto f\circ\gamma$, and it computes such an $f$ if there is one.
:::

:::{prf:proof}
Let $m=|Q|$, let $n$ and $r$ be the ranks of $M$ and $A$, and let $\rho_M(q)$ and $\rho_A(q)$ be the matrices of $q\in Q$. For each $R\in
M_{r,n}(\mathbb{Z}/m\mathbb{Z})$ let $R_0\in M_{r,n}(\mathbb{Z})$ be the matrix with entries in $\{0,\dots,m-1\}$ and the residue $R$. By
{prf:ref}`lem-matrices-of-lattices`(2) the $Q$-maps with the residue $R$ are the matrices $R_0+mX$ with $X\in M_{r,n}(\mathbb{Z})$ and
$(R_0+mX)\rho_M(q)=\rho_A(q)(R_0+mX)$ for all $q\in Q$. This is a system of linear equations with integral coefficients for the entries of
$X$, and {prf:ref}`lem-integral-linear-algebra`(1) decides whether it has a solution and computes one, which gives a $Q$-map $f_R$ with the
residue $R$ if there is one. In this case the algorithm decides whether $(f_R)_*[\alpha]=[\beta]$ by
{prf:ref}`prop-cohomology-lattice-computable`(3), with $k=2$. Let $\Pi$ be the set of the $R$ for which $f_R$ exists and this test succeeds.
If $f$ is a $Q$-map with the residue $R$, then $f\equiv f_R\pmod m$, and $f_*[\alpha]=(f_R)_*[\alpha]$ by
{prf:ref}`lem-congruent-maps-cohomology`, since $A$ is torsion-free. So a $Q$-map $f$ satisfies $f_*[\alpha]=[\beta]$ if and only if its
residue modulo $m$ lies in $\Pi$. The algorithm of {prf:ref}`prop-surjection-residues`, applied to $M$, $A$, $u=m$, and $\Pi$, gives the
answer and a map.
:::

(sec-relative-surjections)=
## Surjections with prescribed values

A $Q$-map that extends a given map $h$ on a sublattice $S$ is determined on the saturation $T$ of $S$, and it maps $T$ into a saturated
sublattice $B$ of the target. It is surjective if and only if the induced map between the quotients $M/T$ and $A/B$ is surjective and a
condition modulo the index of $h(T)$ in $B$ holds. Averaging over the group lifts the surjections between the quotients.

:::{prf:lemma} Surjections that extend a map on a sublattice
:label: lem-relative-surjections

Let $Q$ be a finite group of order $m$, let $M$ and $A$ be $Q$-lattices, let $S$ be a sublattice of $M$, and let $h\colon S\to A$ be a
$Q$-map such that some $Q$-map from $M$ to $A$ extends $h$. Let $T=S^{\mathrm{sat}}\subseteq M$, let $\bar M=M/T$, and let $\pi\colon
M\to\bar M$ be the quotient map.

1. All $Q$-maps from $M$ to $A$ that extend $h$ agree on $T$; let $h_T\colon T\to A$ be their common restriction. Let
   $B=h_T(T)^{\mathrm{sat}}\subseteq A$, let $\bar A=A/B$, let $\delta\colon A\to\bar A$ be the quotient map, and let $e=[B:h_T(T)]$. Then
   $T$ and $B$ are saturated sublattices, $\bar M$ and $\bar A$ are $Q$-lattices, and $e$ is a positive integer. Every $Q$-map $f\colon M\to
   A$ that extends $h$ induces a $Q$-map $\bar f\colon\bar M\to\bar A$ with $\bar f\circ\pi=\delta\circ f$, and $f$ is surjective if and
   only if $\bar f$ is surjective and $f(M)+eA=A$.
1. Let $\sigma\colon\bar A\to A$ be a homomorphism with $\delta\circ\sigma=\mathrm{id}_{\bar A}$; there is one, since $\bar A$ is free. For
   a $Q$-map $v\colon\bar M\to\bar A$ let

   $$
     w_v=\sum_{q\in Q}q\circ\sigma\circ v\circ q^{-1}\colon\bar M\to A,
   $$

   where $q$ and $q^{-1}$ act on $A$ and on $\bar M$. Then $w_v$ is a $Q$-map, $\delta\circ w_v=mv$, and $w_{v+v'}=w_v+w_{v'}$.
1. Let $c\geq1$ be a multiple of $e$, let $\ell=cm$, and let $f_0\colon M\to A$ be a $Q$-map that extends $h$ and satisfies $f_0(M)+eA=A$.
   Let $g\colon\bar M\to\bar A$ be a surjective $Q$-map with $g\equiv\bar f_0\pmod\ell$, and let $z\colon\bar M\to A$ be a $Q$-map with
   values in $B$. Then there is exactly one $Q$-map $v\colon\bar M\to\bar A$ with $\ell v=g-\bar f_0$, and

   $$
     f=f_0+c\,(w_v+z)\circ\pi
   $$

   is a surjective $Q$-map that extends $h$ and satisfies $f\equiv f_0\pmod c$ and $\bar f=g$. Conversely, every surjective $Q$-map
   $f'\colon M\to A$ that extends $h$ and satisfies $f'\equiv f_0\pmod\ell$ is obtained in this way from $g=\bar{f'}$ and exactly one $z$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-saturated-sublattices`(3) and (6), $T=S^{\mathrm{sat}}$ is a saturated sublattice of $M$, and $\bar M$ is a
$Q$-lattice. Let $f$ and $f'$ be $Q$-maps that extend $h$, and let $x\in T$. Then $kx\in S$ for some integer $k\geq1$, so
$k(f(x)-f'(x))=h(kx)-h(kx)=0$, and $f(x)=f'(x)$ since $A$ is torsion-free. The image $h_T(T)=f(T)$ is a sublattice of $A$, because
$qf(x)=f(qx)$. By {prf:ref}`lem-saturated-sublattices`(3) and (6), $B$ is a saturated sublattice, $\bar A$ is a $Q$-lattice, and $B/h_T(T)$
is finite; so $e\geq1$. Since $\delta(f(T))=\delta(h_T(T))=0$, the map $\delta\circ f$ vanishes on $T$ and induces a homomorphism $\bar f$
with $\bar f(\pi(x))=\delta(f(x))$; it is a $Q$-map, because $\bar f(q\pi(x))=\delta(f(qx))=q\delta(f(x))$.

If $f$ is surjective, then so is $\delta\circ f=\bar f\circ\pi$, hence so is $\bar f$, and $f(M)+eA=A$. Conversely, let $\bar f$ be
surjective and $f(M)+eA=A$. Then $\delta\circ f$ is surjective, so $A=f(M)+B$. The group $B/h_T(T)$ has order $e$, so $e$ annihilates it by
{prf:ref}`thm-lagrange`(3), and $eB\subseteq h_T(T)=f(T)\subseteq f(M)$. Hence $eA=ef(M)+eB\subseteq f(M)$, and $A=f(M)+eA=f(M)$.

(2) A homomorphism $\sigma$ exists: it suffices to choose for each element of a basis of $\bar A$ a preimage under $\delta$. By
{prf:ref}`prop-averaging-lattices`(1), applied to $\sigma\circ v\in\operatorname{Hom}_{\mathbb{Z}}(\bar M,A)$, the map
$w_v=\operatorname{Av}(\sigma\circ v)$ is a $Q$-map, $v\mapsto w_v$ is additive, and, since $\delta$ is a $Q$-map, $\delta\circ
w_v=\operatorname{Av}(\delta\circ\sigma\circ v)=\operatorname{Av}(v)=mv$, because $v$ is a $Q$-map.

(3) Since $\bar A$ is torsion-free, there is for each $y\in\bar M$ exactly one $v(y)\in\bar A$ with $\ell v(y)=g(y)-\bar f_0(y)$; the map
$v$ is additive, and $\ell v(qy)=q\ell v(y)$ gives $v(qy)=qv(y)$. The map $f$ is a $Q$-map. It agrees with $f_0$ on $S\subseteq T$, since
$\pi$ vanishes on $T$, so it extends $h$. Its values differ from those of $f_0$ by elements of $cA$, so $f\equiv f_0\pmod c$; since $e$
divides $c$, this gives $f(M)+eA=f_0(M)+eA=A$. By (2) and $\delta\circ z=0$,

$$
\delta\circ f=\bar f_0\circ\pi+c\,mv\circ\pi=(\bar f_0+\ell v)\circ\pi=g\circ\pi,
$$

so $\bar f=g$, since $\pi$ is surjective. As $g$ is surjective, $f$ is surjective by (1).

Conversely, let $f'$ be a surjective $Q$-map that extends $h$ and satisfies $f'\equiv f_0\pmod\ell$, and let $g=\bar{f'}$. By (1), $g$ is
surjective. For $y=\pi(x)$ we have $g(y)-\bar f_0(y)=\delta(f'(x)-f_0(x))\in\delta(\ell A)=\ell\bar A$, so $g\equiv\bar f_0\pmod\ell$. Let
$v$ be the map with $\ell v=g-\bar f_0$, and let $f''=f_0+cw_v\circ\pi$. By the computation above, $\delta\circ f''=g\circ\pi=\delta\circ
f'$, so $f'-f''$ takes its values in $B$. Both $f'$ and $f''$ restrict to $h_T$ on $T$ by (1). The values of $f'-f_0$ lie in $\ell
A\subseteq cA$, so those of $f'-f''$ lie in $cA$. Since $A$ is torsion-free, $f'-f''=ck$ for a unique homomorphism $k\colon M\to A$, which
is a $Q$-map and vanishes on $T$. Its values lie in $B$, since $ck(x)\in B$ and $B$ is saturated. So $k=z\circ\pi$ for a unique $Q$-map
$z\colon\bar M\to A$ with values in $B$, and $f'=f_0+c(w_v+z)\circ\pi$. If also $f'=f_0+c(w_v+z')\circ\pi$, then $cz\circ\pi=cz'\circ\pi$,
so $z=z'$.
:::

Both conditions in (1) are needed. For $S=0$ the second condition holds for every $f$, and the first says that $f$ is surjective; the next
example shows that the second condition cannot be dropped, even when $\bar A=0$.

:::{prf:example} The condition modulo the index
:label: ex-relative-surjection

Let $Q$ be the trivial group, let $M=\mathbb{Z}^2$ and $A=\mathbb{Z}$, let $S=\mathbb{Z}s$ with $s=(2,0)^{\mathsf T}$, and let $h(s)=4$. The
homomorphisms that extend $h$ are the maps $f_y$ with $f_y\bigl((x_1,x_2)^{\mathsf T}\bigr)=2x_1+yx_2$ and $y\in\mathbb{Z}$. In the notation
of {prf:ref}`lem-relative-surjections`, $T=\mathbb{Z}(1,0)^{\mathsf T}$, $h_T(T)=2\mathbb{Z}$, $B=\mathbb{Z}$, $e=2$, $\bar A=0$, and $\bar
M\cong\mathbb{Z}$. Every induced map $\bar f_y$ is the zero map onto $\bar A=0$, which is surjective, and the criterion of
{prf:ref}`lem-relative-surjections`(1) says that $f_y$ is surjective if and only if $f_y(M)+2\mathbb{Z}=\mathbb{Z}$, that is, if and only if
$y$ is odd. Indeed $f_y(M)=2\mathbb{Z}+y\mathbb{Z}$. With $f_0=f_1$, $c=e=2$, and $\ell=2$, the maps of
{prf:ref}`lem-relative-surjections`(3) are $f_1+2z\circ\pi$ with $z\colon\bar M\to\mathbb{Z}$, that is, the maps $f_y$ with $y$ odd.
:::

:::{prf:theorem} Surjections with prescribed values on finitely many elements
:label: thm-relative-surjection

There is an algorithm for the following task. The input consists of a finite group $Q$ of order $m$, of $Q$-lattices $M$ and $A$ of ranks
$n$ and $r$, of an integer $k\geq0$, of elements $s_1,\dots,s_k\in M$ and $a_1,\dots,a_k\in A$, of an integer $u\geq1$, and of a finite set
$\Pi\subseteq M_{r,n}(\mathbb{Z}/u\mathbb{Z})$.

1. The algorithm decides whether there is a surjective $Q$-map $f\colon M\to A$ with $f(s_j)=a_j$ for $j=1,\dots,k$ whose matrix has its
   residue modulo $u$ in $\Pi$, and it computes such an $f$ if there is one.
1. Suppose that some $Q$-map from $M$ to $A$ maps $s_j$ to $a_j$ for all $j$. Let $S$ be the sublattice of $M$ generated by $s_1,\dots,s_k$,
   that is, the subgroup generated by the elements $qs_j$ with $q\in Q$ and $1\leq j\leq k$, and let $h\colon S\to A$ be the restriction of
   such a map. Let $T$, $B$, $\bar M$, $\bar A$, $\pi$, $\delta$, and $e$ be as in {prf:ref}`lem-relative-surjections`(1), and let $c=ue$
   and $\ell=cm$. Then the algorithm also computes bases of $T$ and of $B$, the matrices of $\bar M$ and $\bar A$ in bases, the integer $e$,
   a homomorphism $\sigma$ as in {prf:ref}`lem-relative-surjections`(2), and a finite set $\Phi$ of $Q$-maps $f_0\colon M\to A$ that extend
   $h$, have their residue modulo $u$ in $\Pi$, and satisfy $f_0(M)+eA=A$, such that a homomorphism $f\colon M\to A$ is a map as in (1) if
   and only if it is a surjective $Q$-map that extends $h$ and is congruent modulo $\ell$ to an element of $\Phi$. The maps as in (1) are
   exactly the maps

   $$
     f_0+c\,(w_v+z)\circ\pi,
   $$

   where $f_0\in\Phi$, where $g\colon\bar M\to\bar A$ is a surjective $Q$-map with $g\equiv\bar f_0\pmod\ell$, where $v$ is the $Q$-map with
   $\ell v=g-\bar f_0$ and $w_v$ is as in {prf:ref}`lem-relative-surjections`(2), and where $z\colon\bar M\to A$ is a $Q$-map with values in
   $B$.
:::

:::{prf:proof}
Let $\rho_M(q)$ and $\rho_A(q)$ be the matrices of $q\in Q$. A $Q$-map vanishes at $s_1,\dots,s_k$ if and only if it vanishes on $S$, since
$f(qs_j)=qf(s_j)$.

*Step 1: the $Q$-maps with the prescribed values.* By {prf:ref}`lem-matrices-of-lattices`(2) these are the matrices $F\in
M_{r,n}(\mathbb{Z})$ with $F\rho_M(q)=\rho_A(q)F$ for all $q\in Q$ and $Fs_j=a_j$ for all $j$, a system of linear equations for the entries
of $F$. {prf:ref}`lem-integral-linear-algebra`(1) decides whether it has a solution. If it has none, there is no map as in (1), and the
algorithm says so. Otherwise it gives a solution $f_*$, and {prf:ref}`lem-integral-linear-algebra`(2), applied to the same system with $a_j$
replaced by $0$, gives a basis $k_1,\dots,k_N$ of the group of $Q$-maps that vanish on $S$. The $Q$-maps that extend $h=f_*|_S$ are the maps
$f_*+\sum_ic_ik_i$ with $c_i\in\mathbb{Z}$.

*Step 2: the quotients.* The sublattice $S$ is generated by the vectors $\rho_M(q)s_j$. By {prf:ref}`lem-integral-linear-algebra`(3) and its
last assertion, the algorithm computes a matrix $W_M$ whose first $t=\operatorname{rank}S$ columns $w_1,\dots,w_t$ form a basis of $T$, and
the matrices of $\bar M$ in the basis formed by the images of the remaining columns. The group $h_T(T)$ is generated by
$f_*(w_1),\dots,f_*(w_t)$; applied to these vectors, the same lemma gives the rank $t'$ of $B$, a matrix $W_A$ whose first $t'$ columns
$w'_1,\dots,w'_{t'}$ form a basis of $B$, the matrices of $\bar A$ in the basis formed by the images of $w'_{t'+1},\dots,w'_r$, and the
index $e$. The homomorphism $\sigma$ maps the image of $w'_{t'+j}$ to $w'_{t'+j}$, so $\delta\circ\sigma=\mathrm{id}$. In these bases the
coordinates of $\pi(x)$ are the last $n-t$ entries of $W_M^{-1}x$, those of $\delta(x)$ are the last $r-t'$ entries of $W_A^{-1}x$, and so
the matrix of $\bar f$ can be computed from that of $f$.

*Step 3: the set $\Phi$.* Let $c=ue$ and $\ell=cm$. For each $(c_1,\dots,c_N)\in\{0,1,\dots,\ell-1\}^N$ the algorithm forms
$f_0=f_*+\sum_ic_ik_i$, and it puts $f_0$ into $\Phi$ if the residue of its matrix modulo $u$ lies in $\Pi$ and $f_0(M)+eA=A$. The second
condition holds if and only if each standard basis vector of $\mathbb{Z}^r$ is an integral combination of the columns of the matrix of $f_0$
and of $e$ times the standard basis vectors, which {prf:ref}`lem-integral-linear-algebra`(1) decides.

*Step 4: the decision.* For each $f_0\in\Phi$ the algorithm of {prf:ref}`prop-surjection-residues`, applied to $\bar M$, $\bar A$, the
modulus $\ell$, and the residue of the matrix of $\bar f_0$, decides whether there is a surjective $Q$-map $g\colon\bar M\to\bar A$ with
$g\equiv\bar f_0\pmod\ell$. If it finds one for some $f_0$, the algorithm computes $v=(g-\bar f_0)/\ell$, the map $w_v$, and
$f=f_0+cw_v\circ\pi$, and gives $f$. If it finds none, it answers that there is no map as in (1).

*Correctness.* We first prove the characterisation in (2). Let $f$ be a map as in (1). It extends $h$, so $f=f_*+\sum_ic'_ik_i$ with
$c'_i\in\mathbb{Z}$; let $c_i\in\{0,\dots,\ell-1\}$ with $c_i\equiv c'_i\pmod\ell$, and let $f_0=f_*+\sum_ic_ik_i$. Then $f\equiv
f_0\pmod\ell$. Since $u$ and $e$ divide $\ell$, the residue of $f_0$ modulo $u$ is that of $f$, and $f_0(M)+eA=f(M)+eA=A$; so $f_0\in\Phi$.
Conversely, a surjective $Q$-map that extends $h$ and is congruent modulo $\ell$ to some $f_0\in\Phi$ maps $s_j$ to $h(s_j)=a_j$, and its
residue modulo $u$ is that of $f_0$, which lies in $\Pi$. The description of the maps as in (1) follows: by
{prf:ref}`lem-relative-surjections`(3), applied to each $f_0\in\Phi$, every map $f_0+c(w_v+z)\circ\pi$ is a surjective $Q$-map that extends
$h$ and is congruent to $f_0$ modulo $c$, hence modulo $u$, so it is a map as in (1); and every map as in (1) is congruent modulo $\ell$ to
some $f_0\in\Phi$, and then it has this form by the second part of {prf:ref}`lem-relative-surjections`(3).

If the algorithm gives a map $f=f_0+cw_v\circ\pi$, then $f$ is a map as in (1), by the description with $z=0$. If there is a map $f'$ as in
(1), then $f'\equiv f_0\pmod\ell$ for some $f_0\in\Phi$, and $\bar{f'}$ is a surjective $Q$-map congruent to $\bar f_0$ modulo $\ell$ by
{prf:ref}`lem-relative-surjections`(3). So Step 4 finds a map $g$ for this $f_0$ or for an earlier one, and the algorithm gives a map. Hence
its answer is correct.
:::

For $k=0$ the sublattice $S$ is $0$, the theorem reduces to {prf:ref}`prop-surjection-residues`, and $T=0$, $B=0$, $e=1$.

(sec-polynomial-conditions-surjections)=
## A polynomial that does not vanish

The surjections with a prescribed residue form finitely many families $p\,U_0V$, where $V$ runs through an arithmetic group with known
generators. A polynomial of degree at most $d$ vanishes on such a group as soon as it vanishes at finitely many of its elements, which can
be computed.

:::{prf:lemma} Polynomials on a finitely generated matrix group
:label: lem-polynomial-orbit-span

There is an algorithm for the following task. The input consists of integers $n\geq1$ and $d\geq0$, of a finite set
$X\subseteq\operatorname{GL}_n(\mathbb{Q})$, and of a polynomial $R$ with rational coefficients in $n^2$ variables, of degree at most $d$.
Let $\Gamma$ be the subgroup of $\operatorname{GL}_n(\mathbb{Q})$ generated by $X$, and let $R(V)$ be the value of $R$ at the entries of
$V$. The algorithm computes elements $V_1=1_n,V_2,\dots,V_N$ of $\Gamma$, each as a product of elements of $X$ and their inverses, where $N$
is at most the number of monomials of degree at most $d$ in $n^2$ variables, such that every polynomial with rational coefficients in $n^2$
variables of degree at most $d$ that vanishes at $V_1,\dots,V_N$ vanishes at every element of $\Gamma$. In particular, it decides whether
$R(V)\neq0$ for some $V\in\Gamma$, and it computes such a $V$ if there is one.
:::

:::{prf:proof}
Let $\mathcal{M}$ be the set of the monomials of degree at most $d$ in the variables $x_{ij}$, $1\leq i,j\leq n$, and let
$N_d=|\mathcal{M}|$. For $V\in M_n(\mathbb{Q})$ let $\varepsilon(V)\in\mathbb{Q}^{\mathcal{M}}$ be the vector of the values $\mu(V)$ of the
monomials $\mu\in\mathcal{M}$. If $P=\sum_\mu r_\mu\mu$ has degree at most $d$, then $P(V)=\sum_\mu r_\mu\varepsilon(V)_\mu$ is a linear
form in $\varepsilon(V)$.

Let $Y\in M_n(\mathbb{Q})$. Each entry of the product $VY$ is a linear form in the entries of $V$, so for each $\mu\in\mathcal{M}$ the
function $V\mapsto\mu(VY)$ is given by a polynomial of degree at most $\deg\mu\leq d$ in the entries of $V$, say
$\sum_{\nu\in\mathcal{M}}a_{\mu\nu}\nu$ with $a_{\mu\nu}\in\mathbb{Q}$. Let
$\lambda_Y\colon\mathbb{Q}^{\mathcal{M}}\to\mathbb{Q}^{\mathcal{M}}$ be the linear map with $\lambda_Y(t)_\mu=\sum_\nu a_{\mu\nu}t_\nu$.
Then $\lambda_Y(\varepsilon(V))=\varepsilon(VY)$ for all $V\in M_n(\mathbb{Q})$.

The algorithm computes the inverses of the elements of $X$ ({prf:ref}`cor-invertible-matrices`(1)) and starts with the list $(V_1)$,
$V_1=1_n$. The vector $\varepsilon(1_n)$ is not $0$, because the monomial $1$ belongs to $\mathcal{M}$ and has the value $1$. The algorithm
takes the elements of the list one after the other, and for the current element $V_i$ and each $Y\in X\cup X^{-1}$ it computes
$\varepsilon(V_iY)$; if this vector is not a linear combination of the vectors $\varepsilon(V)$ of the elements $V$ of the list, which it
decides by comparing ranks ({prf:ref}`prop-rank-and-minors`), it appends $V_iY$ to the list. The vectors $\varepsilon(V)$ of the elements of
the list are linearly independent, so the list has at most $N_d$ elements, and the algorithm stops when it has treated all of them. Let
$V_1,\dots,V_N$ be the final list and $E$ the span of $\varepsilon(V_1),\dots,\varepsilon(V_N)$. Each $V_i$ is a product of elements of
$X\cup X^{-1}$, so it lies in $\Gamma$. For every $i$ and every $Y\in X\cup X^{-1}$ we have $\varepsilon(V_iY)\in E$, so
$\lambda_Y(E)\subseteq E$. Every $V\in\Gamma$ is a product $Y_1\cdots Y_t$ of elements of $X\cup X^{-1}$ ({prf:ref}`def-generating-set` and
the remarks after it), and by induction on $t$, $\varepsilon(Y_1\cdots Y_t)=\lambda_{Y_t}(\varepsilon(Y_1\cdots Y_{t-1}))\in E$, starting
from $\varepsilon(1_n)=\varepsilon(V_1)$.

Let $P$ be a polynomial of degree at most $d$ that vanishes at $V_1,\dots,V_N$, and let $V\in\Gamma$. Then
$\varepsilon(V)=\sum_ic_i\varepsilon(V_i)$ with $c_i\in\mathbb{Q}$, and $P(V)=\sum_ic_iP(V_i)=0$, because $P(V)$ is a linear form in
$\varepsilon(V)$. Finally the algorithm computes $R(V_1),\dots,R(V_N)$; it gives the first $V_i$ with $R(V_i)\neq0$, and if there is none,
it answers that $R$ vanishes on $\Gamma$.
:::

:::{prf:theorem} Surjections with prescribed values and a polynomial inequation
:label: thm-relative-surjection-polynomial

There is an algorithm for the following task. The input consists of a finite group $Q$, of $Q$-lattices $M$ and $A$ of ranks $n$ and $r$, of
an integer $k\geq0$, of elements $s_1,\dots,s_k\in M$ and $a_1,\dots,a_k\in A$, of an integer $u\geq1$, of a finite set $\Pi\subseteq
M_{r,n}(\mathbb{Z}/u\mathbb{Z})$, of an integer $b\geq0$, and of a polynomial $F$ with rational coefficients in $rn+b$ variables. The
algorithm decides whether there are a surjective $Q$-map $f\colon M\to A$ with $f(s_j)=a_j$ for $j=1,\dots,k$, whose matrix has its residue
modulo $u$ in $\Pi$, and a vector $y\in\mathbb{Z}^b$ with $F(f,y)\neq0$, where $F(f,y)$ is the value of $F$ at the entries of the matrix of
$f$ and of $y$. It computes such $f$ and $y$ if there are.
:::

:::{prf:proof}
Let $m=|Q|$. If $F=0$, the answer is negative. Let $F\neq0$, and let $d$ be its degree. The $Q$-maps $M\to A$ that map $s_j$ to $a_j$ for
all $j$ are the integral solutions of a system of linear equations for the entries of their matrices
({prf:ref}`lem-matrices-of-lattices`(2)), and {prf:ref}`lem-integral-linear-algebra`(1) decides whether there is one; if not, the answer is
negative. Otherwise it computes the data of {prf:ref}`thm-relative-surjection`(2): $T$, $B$, the $Q$-lattices $\bar M$ and $\bar A$ of ranks
$\bar n$ and $\bar r$, the maps $\pi$ and $\delta$, the integers $e$, $c=ue$, and $\ell=cm$, the homomorphism $\sigma$, and the set $\Phi$.
By {prf:ref}`lem-integral-linear-algebra`(2) it computes a basis $z_1,\dots,z_\kappa$ of the group of $Q$-maps $\bar M\to A$ with values in
$B$: with the matrices $\rho_{\bar M}(q)$ and $\rho_A(q)$ of $q\in Q$ on $\bar M$ and $A$ and the matrix $\Delta$ of $\delta$, these are the
integral matrices $Z$ with $Z\rho_{\bar M}(q)=\rho_A(q)Z$ for all $q$ and $\Delta Z=0$, a system of linear equations. By
{prf:ref}`thm-relative-surjection`(2), the pairs $(f,y)$ in question are the pairs with

$$
f=f_0+c\,\Bigl(w_v+\sum_{i=1}^\kappa\zeta_iz_i\Bigr)\circ\pi,\qquad y\in\mathbb{Z}^b,\qquad F(f,y)\neq0,
$$

where $f_0\in\Phi$, $g$ is a surjective $Q$-map $\bar M\to\bar A$ with $g\equiv\bar f_0\pmod\ell$, $\ell v=g-\bar f_0$, and
$\zeta\in\mathbb{Z}^\kappa$. The algorithm treats the elements $f_0\in\Phi$ one after the other.

*The maps $g$.* By {prf:ref}`prop-surjection-types`(1) the algorithm computes pairs $(E_1,p_1)$, …, $(E_t,p_t)$ for $\bar M$ and $\bar A$,
and for each $j$ by {prf:ref}`lem-isomorphism-residues`(1) a list of isomorphisms $\bar M\to E_j$ for the modulus $\ell$. Let $\Lambda$ be
the set of the pairs $(j,U_0)$ with $U_0$ in the list for $j$ and $p_jU_0\equiv\bar f_0\pmod\ell$. By {prf:ref}`lem-isomorphism-residues`(3)
it computes a finite set of generators of $\Gamma=\{V\in\operatorname{Aut}_Q(\bar M):V\equiv\mathrm{id}\pmod\ell\}$. The surjective $Q$-maps
$g$ with $g\equiv\bar f_0\pmod\ell$ are exactly the maps $p_jU_0V$ with $(j,U_0)\in\Lambda$ and $V\in\Gamma$. Indeed, such a map is a
surjective $Q$-map, and $p_jU_0V\equiv p_jU_0\equiv\bar f_0\pmod\ell$, since $U_0V\equiv U_0\pmod\ell$. Conversely, a surjective $Q$-map $g$
is $p_jU$ for some $j$ and some isomorphism $U$ ({prf:ref}`prop-surjection-types`(1)), and $U\equiv U_0\pmod\ell$ for some $U_0$ in the list
for $j$; then $p_jU_0\equiv p_jU=g\equiv\bar f_0\pmod\ell$, so $(j,U_0)\in\Lambda$, and $U=U_0V$ with $V\in\Gamma$ by
{prf:ref}`lem-isomorphism-residues`(2).

*The polynomial.* Fix $(j,U_0)\in\Lambda$, and write $V\in\Gamma$ by its matrix in the basis of $\bar M$. The matrix of $g=p_jU_0V$ has
entries that are linear forms in the entries of $V$, so the matrix of $v=(g-\bar f_0)/\ell$ has entries of degree at most $1$ in them, with
rational coefficients. The matrix of $w_v$ is $\sum_q\rho_A(q)\Sigma\,v\,\rho_{\bar M}(q)^{-1}$, where $\Sigma$ is the matrix of $\sigma$
and $v$ stands for its matrix, so its entries are linear forms in the entries of $v$. Hence the entries of the matrix of $f$ are polynomials
of degree at most $1$ with rational coefficients in the $\bar n^2$ entries of $V$ and in $\zeta_1,\dots,\zeta_\kappa$, and
$G(V,\zeta,y)=F(f,y)$ is a polynomial with rational coefficients in $\bar n^2+\kappa+b$ variables, of degree at most $d$, which the
algorithm computes.

*A finite grid.* Let $Y_d=\{0,1,\dots,d\}^{\kappa+b}$. There are $V\in\Gamma$ and $x\in\mathbb{Z}^{\kappa+b}$ with $G(V,x)\neq0$ if and only
if there are $V\in\Gamma$ and $x\in Y_d$ with $G(V,x)\neq0$. Indeed, if $G(V_1,x_1)\neq0$, then the polynomial $x\mapsto G(V_1,x)$ is not
$0$, its degree in each variable is at most $d<|\{0,\dots,d\}|$, and by {prf:ref}`lem-polynomial-vanishing-grid`, over the integral domain
$\mathbb{Q}$, it does not vanish on $Y_d$.

*The search.* If $\bar n=0$, then $\bar M=0$, $\Gamma$ consists of the identity, and $G$ does not depend on $V$; the algorithm evaluates $G$
on $Y_d$. If $\bar n\geq1$, then for each $x\in Y_d$ it applies {prf:ref}`lem-polynomial-orbit-span` to the computed generators of
$\Gamma\subseteq\operatorname{GL}_{\bar n}(\mathbb{Z})$, to $d$, and to the polynomial $V\mapsto G(V,x)$. If it finds $V$ and $x=(\zeta,y)$
with $G(V,x)\neq0$ for some $f_0\in\Phi$ and some $(j,U_0)\in\Lambda$, it gives $y$ and the map $f$ above, with $g=p_jU_0V$. If it finds
none, it answers that there are no such $f$ and $y$. By the description of the pairs $(f,y)$, of the maps $g$, and by the finite grid, the
answer is correct.
:::

Several inequations $F_1(f,y)\neq0,\dots,F_t(f,y)\neq0$ can be imposed at once, by applying the theorem to the product $F_1\cdots F_t$,
since a product of rational numbers is not $0$ if and only if no factor is $0$. For $F=1$ and $b=0$ the theorem is item (1) of
{prf:ref}`thm-relative-surjection`.

:::{prf:theorem} Equivariant maps that map a sublattice onto the target
:label: thm-designated-generation-lattices

There is an algorithm for the following task. The input consists of a finite group $Q$, of $Q$-lattices $L$ and $A$ of ranks $n$ and $r$, of
elements $x_1,\dots,x_l\in L$, $s_1,\dots,s_k\in L$, and $a_1,\dots,a_k\in A$, with $l,k\geq0$, of an integer $u\geq1$, of a finite set
$\Pi\subseteq M_{r,n}(\mathbb{Z}/u\mathbb{Z})$, of an integer $b\geq0$, and of a polynomial $F$ with rational coefficients in $rn+b$
variables. Let $M$ be the sublattice of $L$ generated by $x_1,\dots,x_l$, that is, the subgroup generated by the elements $qx_i$ with $q\in
Q$. The algorithm decides whether there are a $Q$-map $\varphi\colon L\to A$ with $\varphi(s_j)=a_j$ for $j=1,\dots,k$ and $\varphi(M)=A$,
whose matrix has its residue modulo $u$ in $\Pi$, and a vector $y\in\mathbb{Z}^b$ with $F(\varphi,y)\neq0$. It computes such $\varphi$ and
$y$ if there are.
:::

:::{prf:proof}
Let $S$ be the sublattice of $L$ generated by $s_1,\dots,s_k$, let $T=M\cap S$ and $U=M+S$, let $\bar U=U^{\mathrm{sat}}$ be the saturation
of $U$ in $L$, let $d=[\bar U:U]$, which is finite by {prf:ref}`lem-saturated-sublattices`(3), let $m=|Q|$, and let $K=udm$. The groups $T$
and $U$ are sublattices, and so is $\bar U$ by {prf:ref}`lem-saturated-sublattices`(6). By {prf:ref}`lem-integral-linear-algebra`(3) and (4)
the algorithm computes generators of $T$, a basis $\mu_1,\dots,\mu_{n'}$ of $M$, the index $d$, and a matrix $W$ whose first $\bar
u=\operatorname{rank}\bar U$ columns $w_1,\dots,w_{\bar u}$ form a basis of $\bar U$. By {prf:ref}`lem-integral-linear-algebra`(1) it
computes the matrices of $M$ in the basis $\mu_1,\dots,\mu_{n'}$, the coordinates of the generators of $T$ in this basis, and, for each
$j\leq\bar u$, elements $x'_j\in M$, with their coordinates in this basis, and $s'_j\in S$ with $dw_j=x'_j+s'_j$; these exist since $d$
annihilates $\bar U/U$ ({prf:ref}`thm-lagrange`(3)).

*An averaging operator.* For a homomorphism $v\colon M\to A$ let $\tilde v\colon L\to A$ be the homomorphism with $\tilde v(w_j)=v(x'_j)$
for $j\leq\bar u$ and $\tilde v(w_j)=0$ for $j>\bar u$, and let

$$
E(v)=\sum_{q\in Q}q\circ\tilde v\circ q^{-1}\colon L\to A.
$$

By {prf:ref}`prop-averaging-lattices`(1), $E(v)$ is a $Q$-map, and $E$ is additive; the entries of the matrix of $E(v)$ are integral linear
forms in those of the matrix of $v$, which the algorithm computes. Let $v$ be a $Q$-map that vanishes on $T$. The formula $v_U(x+s)=v(x)$,
for $x\in M$ and $s\in S$, defines a map on $U$, since $x+s=x'+s'$ implies $x-x'\in M\cap S=T$; it is a $Q$-map that vanishes on $S$ and
agrees with $v$ on $M$. For $j\leq\bar u$ we have $\tilde v(w_j)=v(x'_j)=v_U(dw_j)$, so $\tilde v(y)=v_U(dy)$ for all $y\in\bar U$. For
$y\in\bar U$ and $q\in Q$ also $q^{-1}y\in\bar U$, and $q\tilde v(q^{-1}y)=qv_U(dq^{-1}y)=v_U(dy)$; hence $E(v)(y)=mv_U(dy)$. In particular

$$
E(v)(x)=dm\,v(x)\quad(x\in M),\qquad E(v)(s)=0\quad(s\in S).
$$

*Representatives.* For each $R\in M_{r,n}(\mathbb{Z}/K\mathbb{Z})$ whose entries, reduced modulo $u$, give an element of $\Pi$, the
algorithm decides whether there is a $Q$-map $L\to A$ with the residue $R$ that maps $s_j$ to $a_j$ for all $j$, and it chooses one,
$\varphi_R$. Indeed, if $R_0$ is the integral matrix with entries in $\{0,\dots,K-1\}$ and the residue $R$, these maps are the matrices
$R_0+KX$, with $X$ integral, that satisfy a system of linear equations ({prf:ref}`lem-matrices-of-lattices`(2)), and
{prf:ref}`lem-integral-linear-algebra`(1) decides whether it has a solution. Let $\Psi$ be the set of the chosen maps. If $\Psi$ is empty,
the answer is negative.

*Claim A.* Let $\varphi_R\in\Psi$, let $g\colon M\to A$ be a surjective $Q$-map that agrees with $\varphi_R$ on $T$ and satisfies
$g\equiv\varphi_R|_M\pmod K$, and let $z\colon L\to A$ be a $Q$-map that vanishes on $U$. Then

$$
\varphi=\varphi_R+u\,E\bigl((g-\varphi_R|_M)/K\bigr)+uz
$$

is a $Q$-map with $\varphi(s_j)=a_j$ for all $j$ and $\varphi|_M=g$, so $\varphi(M)=A$, and $\varphi\equiv\varphi_R\pmod u$, so its residue
modulo $u$ lies in $\Pi$. Indeed, $v=(g-\varphi_R|_M)/K$ is a $Q$-map $M\to A$, since $A$ is torsion-free, and it vanishes on $T$. On $S$
the map $\varphi$ agrees with $\varphi_R$, since $E(v)$ and $z$ vanish there; on $M$ it is $\varphi_R|_M+udmv=g$.

*Claim B.* Every $Q$-map $\varphi'\colon L\to A$ with $\varphi'(s_j)=a_j$ for all $j$, with $\varphi'(M)=A$, and with its residue modulo $u$
in $\Pi$, is of the form of Claim A. Indeed, let $R$ be the residue of $\varphi'$ modulo $K$; its reduction modulo $u$ lies in $\Pi$, and
$\varphi'$ is a $Q$-map with the residue $R$ and the prescribed values, so $\varphi_R\in\Psi$ exists and $\varphi'\equiv\varphi_R\pmod K$.
The restriction $g=\varphi'|_M$ is a surjective $Q$-map, it agrees with $\varphi_R$ on $T\subseteq S$, and $g\equiv\varphi_R|_M\pmod K$. Let
$v=(g-\varphi_R|_M)/K$. The $Q$-map $\varphi'-\varphi_R-uE(v)$ vanishes on $M$, where it is $g-\varphi_R|_M-udmv=0$, and on $S$, and its
values lie in $uA$, since $u$ divides $K$. So it is $uz$ for a $Q$-map $z\colon L\to A$, since $A$ is torsion-free, and $z$ vanishes on $M$
and on $S$, hence on $U$.

*The search.* For each $\varphi_R\in\Psi$ the algorithm computes, by {prf:ref}`lem-integral-linear-algebra`(2), a basis $z_1,\dots,z_t$ of
the group of $Q$-maps $L\to A$ that vanish on the generators of $U$. It writes the matrix of a homomorphism $g\colon M\to A$ in the bases
$\mu_1,\dots,\mu_{n'}$ and of $A$. The matrix of

$$
\varphi=\varphi_R+u\,E\bigl((g-\varphi_R|_M)/K\bigr)+u\sum_{i=1}^t\zeta_iz_i
$$

has entries that are polynomials of degree at most $1$ with rational coefficients in the entries of the matrix of $g$ and in
$\zeta\in\mathbb{Z}^t$. Substituting them into $F$ gives a polynomial $G_R$ with rational coefficients in $rn'+t+b$ variables with
$G_R(g,(\zeta,y))=F(\varphi,y)$. The algorithm applies {prf:ref}`thm-relative-surjection-polynomial` to $M$, with the basis
$\mu_1,\dots,\mu_{n'}$, to $A$, to the generators of $T$ and their values under $\varphi_R$, to the modulus $K$ and the residue of the
matrix of $\varphi_R|_M$, and to $G_R$ with $t+b$ auxiliary variables. If for some $\varphi_R$ it obtains $g$ and $(\zeta,y)$, it gives $y$
and the map $\varphi$ above, which has the required properties by Claim A and satisfies $F(\varphi,y)=G_R(g,(\zeta,y))\neq0$. Otherwise it
answers that there are no such $\varphi$ and $y$; this is correct by Claim B, since a pair $(\varphi',y)$ with the required properties
gives, for its $\varphi_R$, the map $g=\varphi'|_M$ and the coordinates $\zeta$ of $z$, with $G_R(g,(\zeta,y))=F(\varphi',y)\neq0$.
:::

% history

The finiteness theorem of Jordan and Zassenhaus for lattices over a finite group and the classification of the extensions of lattices by a
first cohomology group are treated, with their history, on the page on lattices over finite groups ([](#sec-lattices-over-finite-groups)).
Together they show that the equivariant surjections from one lattice onto another fall into finitely many classes under the automorphisms of
the source.

In 1980 Grunewald and Segal gave algorithms for explicitly given arithmetic groups: one decides whether two vectors of a rational
representation lie in the same orbit, and another computes a finite set of generators (Algorithms A and B, pp. 532–533 of
{cite}`GrunewaldSegal1980`). They deduced that the simultaneous conjugacy of finitely many rational matrices under such a group is decidable
(Corollary 1, p. 534 of {cite}`GrunewaldSegal1980`), and that it is decidable whether two modules over a finitely generated ring that are
finitely generated as abelian groups are isomorphic (Corollary 4, pp. 535–536 of {cite}`GrunewaldSegal1980`); the second result contains the
decidability of the isomorphism of two lattices over a finite group. They also state, without proof, that it can be undecidable whether an
orbit of $\operatorname{GL}_{13}(\mathbb{Z})$ in a rational representation meets a given rational subspace (p. 533 of
{cite}`GrunewaldSegal1980`). Their algorithms enter this page through {prf:ref}`cor-simultaneous-conjugacy` and
{prf:ref}`cor-generators-of-centralisers`.

That the Hermite normal form of an integral matrix gives a basis of the group generated by its columns and a basis of its kernel, as in
{prf:ref}`lem-integral-linear-algebra`, is explained in the textbook of Cohen (Section 2.4.3, pp. 73–74 of {cite}`Cohen1993`). The other
results of this page are taken from a preprint of Lupini on epimorphisms onto finitely generated virtually abelian groups
{cite:p}`LupiniEpimorphism2026`, which has not been refereed; there they serve to decide whether a finitely presented group maps onto a
virtually abelian group given by a finite presentation (Theorem 1.1, p. 3 of {cite}`LupiniEpimorphism2026`).
{prf:ref}`prop-surjection-types` is (Proposition 3.4, p. 13 of {cite}`LupiniEpimorphism2026`), with the finiteness of the number of orbits
(Section 1.3, p. 5 of {cite}`LupiniEpimorphism2026`); {prf:ref}`lem-isomorphism-residues`(1) is (Lemma 4.2, p. 14 of
{cite}`LupiniEpimorphism2026`); {prf:ref}`prop-surjection-prescribed-class` and {prf:ref}`prop-surjection-residues` are (Propositions 4.3
and 4.4, pp. 15–16 of {cite}`LupiniEpimorphism2026`); {prf:ref}`thm-relative-surjection` and {prf:ref}`lem-relative-surjections` are
(Proposition 4.5 and its proof, pp. 16–18 of {cite}`LupiniEpimorphism2026`); {prf:ref}`thm-relative-surjection-polynomial` and
{prf:ref}`lem-polynomial-orbit-span` are (Proposition 5.2 and its proof, pp. 20–22 of {cite}`LupiniEpimorphism2026`); and
{prf:ref}`thm-designated-generation-lattices` is (Proposition 5.4, p. 24 of {cite}`LupiniEpimorphism2026`). The preprint computes the
generators of the group $\Gamma$ of {prf:ref}`lem-isomorphism-residues` by Algorithm B of Grunewald and Segal (proof of Proposition 5.2, p.
21 of {cite}`LupiniEpimorphism2026`).

The proofs here follow the preprint, with these changes. {prf:ref}`lem-isomorphism-residues` allows the rank $0$ and every modulus $u\geq1$,
where the preprint assumes a positive rank and $u\geq2$, so that {prf:ref}`prop-surjection-residues` and
{prf:ref}`thm-relative-surjection-polynomial` use the modulus itself, where the preprint uses twice the modulus.
{prf:ref}`prop-surjection-prescribed-class` is deduced from {prf:ref}`prop-surjection-residues`. {prf:ref}`lem-polynomial-orbit-span` works
with the values of the monomials where the preprint works with tensor powers of matrices, and the proof of
{prf:ref}`thm-designated-generation-lattices` uses the index of $U$ in its saturation where the preprint uses the exponent of the quotient.
The algorithms of {prf:ref}`lem-integral-linear-algebra` are written out here; the preprint refers to integral linear algebra and the Smith
normal form.

% formalisation-note

In Lean, Tau Ceti proves in `TauCeti/LinearAlgebra/Matrix/HermiteNormalForm/Existence.lean` and
`TauCeti/LinearAlgebra/Matrix/HermiteNormalForm/Decomposition.lean`, by the Tau Ceti contributors, that for every integral matrix $Y$ there
are a matrix $H$ in Hermite normal form, with as many columns as the rank of $Y$, and an invertible integral matrix $X$ such that $YX$ is
$H$ followed by zero columns; this is the existence on which the search in {prf:ref}`lem-integral-linear-algebra`(2) rests. Mathlib proves
in `Mathlib/RepresentationTheory/Maschke.lean`, by Kim Morrison, that the sum over a finite group of the conjugates of a linear map between
representations is equivariant, which is the first claim of {prf:ref}`lem-relative-surjections`(2). The algorithms of this page, the
classification of the surjections, the residues of isomorphisms, and the polynomial conditions are not covered by these declarations.
