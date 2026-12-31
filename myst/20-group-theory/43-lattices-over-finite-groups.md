(sec-lattices-over-finite-groups)=
# Lattices over finite groups

A lattice over a finite group is a free abelian group of finite rank on which the group acts by automorphisms; in a basis it is a
homomorphism from the group to the invertible integral matrices, and a change of basis conjugates these matrices.

Over the rational numbers every invariant subspace of a representation of a finite group has an invariant complement. Over the integers this
fails, and the extensions of one lattice by another are classified by a first cohomology group. Two lattices can also become isomorphic
after localisation at every prime without being isomorphic. What remains is finiteness: by the Jordan–Zassenhaus theorem there are only
finitely many lattices of each rank up to isomorphism, and a list of them can be computed.

For example, let the group $C_2=\{1,t\}$ of order $2$ act on $\mathbb{Z}^2$ by $t(a,b)=(b,a)$. A subgroup $\mathbb{Z}v$ with $v=(a,b)\neq0$
is invariant if and only if $tv=\pm v$, that is, if and only if $a=\pm b$. The invariant subgroup $\mathbb{Z}(1,1)$ has no invariant
complement: such a complement would be $\mathbb{Z}(c,-c)$ for some integer $c$, and $\mathbb{Z}(1,1)+\mathbb{Z}(c,-c)$ lies in
$\mathbb{Z}(1,1)+\mathbb{Z}(1,-1)$, which has index $2$ in $\mathbb{Z}^2$. Over $\mathbb{Q}$ the invariant lines $\mathbb{Q}(1,1)$ and
$\mathbb{Q}(1,-1)$ span $\mathbb{Q}^2$. In the language of this page, the sequence $0\to\mathbb{Z}(1,1)\to\mathbb{Z}^2\to\mathbb{Z}\to0$, in
which the second map is $(a,b)\mapsto a-b$ and $t$ acts on the last group by $-1$, is an extension that does not split.

This page contains, as its main results, the Jordan–Zassenhaus theorem for lattices over finite groups, with an algorithm that lists the
lattices of a given rank ({prf:ref}`thm-jordan-zassenhaus`); the existence of bases with small matrices for all lattices and for all
extensions ({prf:ref}`prop-small-lattice-models`); the classification of the extensions of lattices by the first cohomology group
({prf:ref}`prop-extensions-of-lattices`); and the computation of the first and second cohomology groups of a lattice, with bounds for their
orders ({prf:ref}`prop-cohomology-lattice-computable`).

It also contains the definitions of lattices, sublattices, saturated subgroups, extensions, and local isomorphism
({prf:ref}`def-lattice-over-finite-group`); the description of lattices and of their maps by matrices ({prf:ref}`lem-matrices-of-lattices`);
saturated subgroups and saturations ({prf:ref}`lem-saturated-sublattices`); averaging over the group, with complements up to finite index
and an invariant integral quadratic form ({prf:ref}`prop-averaging-lattices`); the fact that maps which agree modulo the order of the group
induce the same maps on cohomology ({prf:ref}`lem-congruent-maps-cohomology`); a sublattice of small index spanned by vectors of minimal
length ({prf:ref}`lem-short-vector-sublattice`); the decomposition of a lattice by central idempotents of the rational group algebra
({prf:ref}`prop-lattice-rational-components`); and two lattices for the cyclic group of order $23$ that are locally isomorphic but not
isomorphic ({prf:ref}`ex-locally-isomorphic-lattices`).

**Conventions.** On this page $Q$ is a finite group with identity $1$, and $m=|Q|$ is its order. A $\mathbb{Z}Q$-module is an abelian group
with an action of $Q$ by automorphisms ({prf:ref}`def-g-module`, with $k=\mathbb{Z}$). The cohomology groups $H^n(Q;M)$ are those of
{prf:ref}`def-group-homology`; they are built from the groups $C^n(Q;M)$ of all functions $Q^n\to M$, and in the lowest degrees

$$
\begin{aligned}
(\delta^0x)(q)&=qx-x,\qquad(\delta^1b)(q,t)=qb(t)-b(qt)+b(q),\\
(\delta^2\gamma)(q,t,u)&=q\gamma(t,u)-\gamma(qt,u)+\gamma(q,tu)-\gamma(q,t).
\end{aligned}
$$

The elements of the kernel of $\delta^k$ are the $k$-cocycles, and two $k$-cocycles are cohomologous if their difference is a coboundary. A
$Q$-map $f\colon M\to N$ induces homomorphisms $f_*\colon H^n(Q;M)\to H^n(Q;N)$, given on cochains by $u\mapsto f\circ u$
({prf:ref}`prop-group-homology-functoriality`(2), with the identity of $Q$). Vectors in $\mathbb{Z}^n$, $\mathbb{Q}^n$, and $\mathbb{R}^n$
are columns, $M_{s,r}(R)$ is the set of matrices over $R$ with $s$ rows and $r$ columns, $A^{\mathsf T}$ is the transpose of $A$, and $|x|$
is the Euclidean norm of $x\in\mathbb{R}^n$. As on the page on integral matrix groups ([](#sec-integral-matrix-groups)), integers, rational
numbers, matrices, and finite lists of such objects are coded by natural numbers, an algorithm that computes something is a computable
function in the sense of {prf:ref}`def-computable-function`, and an algorithm decides a question if it computes the answer. A finite group
is given to an algorithm by its multiplication table, a $Q$-lattice by its matrices in a basis
({prf:ref}`def-lattice-over-finite-group`(2)), and a homomorphism between free abelian groups with bases by its matrix.

(sec-lattices-and-sublattices)=
## Lattices and sublattices

:::{prf:definition} Lattices over a finite group
:label: def-lattice-over-finite-group

Let $Q$ be a finite group.

1. A *$Q$-lattice* is a $\mathbb{Z}Q$-module $L$ whose additive group is a free abelian group of finite rank; the *rank* of $L$ is the rank
   of this group, which is the number of elements of each of its bases ({prf:ref}`prop-rank-of-free-modules`(1)). The zero module is a
   $Q$-lattice of rank $0$. A *$Q$-map* is a homomorphism of $\mathbb{Z}Q$-modules, and $\operatorname{Hom}_Q(A,C)$ is the group of $Q$-maps
   from $A$ to $C$.
1. Let $L$ be a $Q$-lattice with a basis $b_1,\dots,b_n$. The *matrix* of $q\in Q$ in this basis is the matrix $\rho(q)\in M_n(\mathbb{Z})$
   with

   $$
     qb_j=\sum_{i=1}^n\rho(q)_{ij}b_i\qquad(j=1,\dots,n).
   $$

   For a homomorphism $\rho\colon Q\to\operatorname{GL}_n(\mathbb{Z})$ let $\mathbb{Z}^n_\rho$ be the group $\mathbb{Z}^n$ with the action
   $qx=\rho(q)x$. The matrix of a homomorphism $f\colon A\to C$ between free abelian groups with bases $a_1,\dots,a_r$ and $c_1,\dots,c_s$
   is the matrix $F\in M_{s,r}(\mathbb{Z})$ with $f(a_j)=\sum_iF_{ij}c_i$.
1. A subgroup $S$ of a free abelian group $L$ of finite rank is *saturated* if every $x\in L$ with $kx\in S$ for some integer $k\geq1$ lies
   in $S$. A *sublattice* of a $Q$-lattice $L$ is a subgroup $S$ of $L$ with $qS\subseteq S$ for all $q\in Q$.
1. For $\mathbb{Z}Q$-modules $A$ and $C$ the group $Q$ acts on $\operatorname{Hom}_{\mathbb{Z}}(A,C)$ by $(qT)(x)=qT(q^{-1}x)$, as in
   {prf:ref}`def-g-module`.
1. Let $L$ be a free abelian group of finite rank, and let $L_{\mathbb{Q}}=L\otimes_{\mathbb{Z}}\mathbb{Q}$, a vector space over
   $\mathbb{Q}$ through the second factor. If $b_1,\dots,b_n$ is a basis of $L$, then by {prf:ref}`thm-tensor-product-free-modules`(1) every
   element of $L_{\mathbb{Q}}$ is $\sum_ib_i\otimes r_i$ with unique numbers $r_i\in\mathbb{Q}$. So the elements $b_i\otimes1$ form a basis
   of $L_{\mathbb{Q}}$, and $x\mapsto x\otimes1$ is injective. We regard $L$ as a subgroup of $L_{\mathbb{Q}}$ in this way; then every
   element of $L_{\mathbb{Q}}$ is $x/k$ with $x\in L$ and an integer $k\geq1$. For a subgroup $S$ of $L$ let $\mathbb{Q}S$ be the subspace
   of $L_{\mathbb{Q}}$ that is spanned by $S$. For a prime $\ell$ let $\mathbb{Z}_{(\ell)}=\{a/b:a,b\in\mathbb{Z},\ \ell\nmid b\}$ and

   $$
     \mathbb{Z}_{(\ell)}L=\{x/k:x\in L,\ k\geq1,\ \ell\nmid k\}\subseteq L_{\mathbb{Q}}.
   $$

   If $L$ is a $Q$-lattice, then $Q$ acts on $L_{\mathbb{Q}}$ by the $\mathbb{Q}$-linear maps $q\otimes\mathrm{id}_{\mathbb{Q}}$
   ({prf:ref}`prop-tensor-product-of-maps`), which extend the action on $L$.
1. Let $A$ and $C$ be $\mathbb{Z}Q$-modules. An *extension* of $A$ by $C$ is an exact sequence

   $$
     0\to C\xrightarrow{\;i\;}D\xrightarrow{\;p\;}A\to0
   $$

   of $\mathbb{Z}Q$-modules and $Q$-maps. Two extensions $(D,i,p)$ and $(D',i',p')$ of $A$ by $C$ are *equivalent* if there is an
   isomorphism $\varphi\colon D\to D'$ of $\mathbb{Z}Q$-modules with $\varphi\circ i=i'$ and $p'\circ\varphi=p$. The extension *splits* if
   there is a $Q$-map $s\colon A\to D$ with $p\circ s=\mathrm{id}_A$.
1. Two $Q$-lattices $M$ and $N$ are *locally isomorphic* if for every prime $\ell$ there is a $\mathbb{Q}$-linear bijection $F\colon
   M_{\mathbb{Q}}\to N_{\mathbb{Q}}$ with $F(qv)=qF(v)$ for all $q\in Q$ and $v\in M_{\mathbb{Q}}$ and with
   $F(\mathbb{Z}_{(\ell)}M)=\mathbb{Z}_{(\ell)}N$.
:::

Isomorphic $Q$-lattices are locally isomorphic: the map $f\otimes\mathrm{id}_{\mathbb{Q}}$ of an isomorphism $f$ is a bijection $F$ as in
(7) for every prime $\ell$. {prf:ref}`ex-locally-isomorphic-lattices` shows that the converse fails.

:::{prf:lemma} Matrices of lattices and of $Q$-maps
:label: lem-matrices-of-lattices

Let $Q$ be a finite group.

1. Let $L$ be a $Q$-lattice with a basis $b_1,\dots,b_n$, and let $\rho(q)$ be the matrix of $q\in Q$ in this basis. Then $\rho\colon
   Q\to\operatorname{GL}_n(\mathbb{Z})$ is a homomorphism, and the map that takes $\sum_jx_jb_j$ to $(x_1,\dots,x_n)^{\mathsf T}$ is an
   isomorphism of $\mathbb{Z}Q$-modules from $L$ onto $\mathbb{Z}^n_\rho$. Conversely, for every homomorphism $\rho\colon
   Q\to\operatorname{GL}_n(\mathbb{Z})$ the module $\mathbb{Z}^n_\rho$ is a $Q$-lattice of rank $n$, and $\rho(q)$ is the matrix of $q$ in
   the standard basis.
1. Let $A$ and $C$ be $Q$-lattices with bases, of ranks $r$ and $s$, and let $\rho_A(q)$ and $\rho_C(q)$ be the matrices of $q\in Q$ in
   these bases. A homomorphism $f\colon A\to C$ with the matrix $F\in M_{s,r}(\mathbb{Z})$ in these bases is a $Q$-map if and only if
   $F\rho_A(q)=\rho_C(q)F$ for all $q\in Q$. In particular, for homomorphisms $\rho,\sigma\colon Q\to\operatorname{GL}_n(\mathbb{Z})$ the
   $Q$-lattices $\mathbb{Z}^n_\rho$ and $\mathbb{Z}^n_\sigma$ are isomorphic if and only if there is a matrix
   $U\in\operatorname{GL}_n(\mathbb{Z})$ with $U\rho(q)U^{-1}=\sigma(q)$ for all $q\in Q$.
1. In the situation of (2) the group $\operatorname{Hom}_{\mathbb{Z}}(A,C)$, with the action of {prf:ref}`def-lattice-over-finite-group`(4),
   is a $Q$-lattice of rank $rs$. If $T\in\operatorname{Hom}_{\mathbb{Z}}(A,C)$ has the matrix $F$, then $qT$ has the matrix
   $\rho_C(q)F\rho_A(q)^{-1}$. A homomorphism $T\colon A\to C$ is a $Q$-map if and only if $qT=T$ for all $q\in Q$.
:::

:::{prf:proof}
(1) For $q,t\in Q$ and every $j$,

$$
(qt)b_j=q\Bigl(\sum_k\rho(t)_{kj}b_k\Bigr)=\sum_i\Bigl(\sum_k\rho(q)_{ik}\rho(t)_{kj}\Bigr)b_i,
$$

so $\rho(qt)=\rho(q)\rho(t)$, and $\rho(1)=1_n$. Hence $\rho(q)\rho(q^{-1})=\rho(q^{-1})\rho(q)=1_n$, and
$\rho(q)\in\operatorname{GL}_n(\mathbb{Z})$. If $x=\sum_jx_jb_j$, then $qx=\sum_i\bigl(\sum_j\rho(q)_{ij}x_j\bigr)b_i$, so the coordinate
vector of $qx$ is $\rho(q)$ times that of $x$. The coordinate map is an isomorphism of groups, and so it is an isomorphism of
$\mathbb{Z}Q$-modules onto $\mathbb{Z}^n_\rho$. Conversely, if $\rho$ is a homomorphism, then $\rho(qt)x=\rho(q)(\rho(t)x)$ and
$\rho(1)x=x$, and every $\rho(q)$ is an automorphism of $\mathbb{Z}^n$. So $\mathbb{Z}^n_\rho$ is a $\mathbb{Z}Q$-module whose group is free
of rank $n$, and $qe_j=\rho(q)e_j=\sum_i\rho(q)_{ij}e_i$ for the standard basis vectors $e_j$.

(2) By (1) we may compute in coordinates, where $f$ is the map $x\mapsto Fx$. Then $f(qx)=F\rho_A(q)x$ and $qf(x)=\rho_C(q)Fx$ for
$x\in\mathbb{Z}^r$. These agree for all $x$ if and only if $F\rho_A(q)=\rho_C(q)F$, as one sees with the standard basis vectors. A
homomorphism $\mathbb{Z}^n\to\mathbb{Z}^n$, $x\mapsto Ux$, is bijective if and only if $U\in\operatorname{GL}_n(\mathbb{Z})$: if it is
bijective, then its inverse is a homomorphism $x\mapsto Vx$ with $UV=VU=1_n$, and the converse is clear. So an isomorphism
$\mathbb{Z}^n_\rho\to\mathbb{Z}^n_\sigma$ is the same as a matrix $U\in\operatorname{GL}_n(\mathbb{Z})$ with $U\rho(q)=\sigma(q)U$ for all
$q\in Q$.

(3) The map that takes a homomorphism to its matrix is an isomorphism of groups from $\operatorname{Hom}_{\mathbb{Z}}(A,C)$ onto
$M_{s,r}(\mathbb{Z})$, which is free with the $rs$ matrix units as a basis. For $q,t\in Q$ we have
$(q(tT))(x)=q\bigl(tT(t^{-1}q^{-1}x)\bigr)=((qt)T)(x)$, further $1T=T$ and $q(T+T')=qT+qT'$. So $\operatorname{Hom}_{\mathbb{Z}}(A,C)$ is a
$Q$-lattice of rank $rs$. In coordinates $qT$ is the composition of $x\mapsto\rho_A(q^{-1})x=\rho_A(q)^{-1}x$, of $T$, and of
$y\mapsto\rho_C(q)y$, so its matrix is $\rho_C(q)F\rho_A(q)^{-1}$. The last claim is {prf:ref}`prop-invariants-coinvariants`(1).
:::

:::{prf:lemma} Saturated subgroups and sublattices
:label: lem-saturated-sublattices

Let $L$ be a free abelian group of finite rank $n$, and let $S$ be a subgroup of $L$.

1. The group $S$ is free of rank at most $n$. Every basis of $S$ is a basis of the vector space $\mathbb{Q}S\subseteq L_{\mathbb{Q}}$, so
   the rank of $S$ is $\dim_{\mathbb{Q}}\mathbb{Q}S$.
1. The subgroup $S$ is saturated if and only if $L/S$ is torsion-free. In this case $L/S$ is free of rank $n-\operatorname{rank}S$, and
   $L=S\oplus T$ for a subgroup $T$ of $L$.
1. The set $S^{\mathrm{sat}}=\{x\in L:kx\in S\text{ for some integer }k\geq1\}$ is equal to $L\cap\mathbb{Q}S$. It is the smallest saturated
   subgroup of $L$ that contains $S$, it has the same rank as $S$, and $S^{\mathrm{sat}}/S$ is finite.
1. For every subspace $W$ of $L_{\mathbb{Q}}$ the subgroup $L\cap W$ is saturated, and $\mathbb{Q}(L\cap W)=W$. The maps $W\mapsto L\cap W$
   and $S\mapsto\mathbb{Q}S$ are mutually inverse bijections between the subspaces of $L_{\mathbb{Q}}$ and the saturated subgroups of $L$.
1. The kernel of a homomorphism from $L$ to a torsion-free abelian group is saturated.
1. Let $L$ be a $Q$-lattice for a finite group $Q$. If $S$ is a sublattice, then $\mathbb{Q}S$ is invariant under $Q$ and $S^{\mathrm{sat}}$
   is a sublattice. If $W$ is a subspace of $L_{\mathbb{Q}}$ that is invariant under $Q$, then $L\cap W$ is a saturated sublattice. If $S$
   is a saturated sublattice, then $L/S$, with the action $q(x+S)=qx+S$, is a $Q$-lattice of rank $n-\operatorname{rank}S$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-subgroups-free-abelian-group`(1) the group $S$ is free and has a basis with at most $n$ elements. Let $s_1,\dots,s_k$
be a basis of $S$. If $\sum_ir_is_i=0$ with $r_i\in\mathbb{Q}$, choose an integer $N\geq1$ with $Nr_i\in\mathbb{Z}$ for all $i$. Then
$\sum_i(Nr_i)s_i$ is an element of $L$ that is $0$ in $L_{\mathbb{Q}}$, hence $0$ in $L$, and so $Nr_i=0$ for all $i$. So the $s_i$ are
linearly independent over $\mathbb{Q}$, and they span $\mathbb{Q}S$. Hence $k=\dim_{\mathbb{Q}}\mathbb{Q}S$; for $S=L$ this is $n$.

(2) If $S$ is saturated and $k(x+S)=0$ in $L/S$ with $k\geq1$, then $kx\in S$, so $x\in S$; hence $L/S$ is torsion-free. Conversely, if
$L/S$ is torsion-free and $kx\in S$ with $k\geq1$, then $k(x+S)=0$, so $x\in S$. Now let $S$ be saturated. Then $L/S$ is a finitely
generated torsion-free abelian group, hence free ({prf:ref}`cor-torsion-free-and-projective-modules-over-pid`(2)). Choose $y_1,\dots,y_l\in
L$ whose classes form a basis of $L/S$, and let $T=\mathbb{Z}y_1+\dots+\mathbb{Z}y_l$. For $x\in L$ write $x+S=\sum_ia_i(y_i+S)$; then
$x-\sum_ia_iy_i\in S$, so $L=S+T$. If $\sum_ia_iy_i\in S$, then $\sum_ia_i(y_i+S)=0$ and all $a_i$ are $0$. So $S\cap T=0$, the $y_i$ form a
basis of $T$, and a basis of $S$ together with $y_1,\dots,y_l$ is a basis of $L$. By (1), applied to $L$, we get $l=n-\operatorname{rank}S$.

(3) If $kx\in S$ with $k\geq1$, then $x=(kx)/k\in\mathbb{Q}S$. Conversely, if $x\in L\cap\mathbb{Q}S$, then $x=\sum_ir_is_i$ with $s_i\in S$
and $r_i\in\mathbb{Q}$, and $kx\in S$ for a common denominator $k$ of the $r_i$. So $S^{\mathrm{sat}}=L\cap\mathbb{Q}S$, and in particular
$S^{\mathrm{sat}}$ is a subgroup. It is saturated: if $kx\in S^{\mathrm{sat}}$ with $k\geq1$, then $k'kx\in S$ for some $k'\geq1$. It
contains $S$. If $S'\supseteq S$ is saturated and $kx\in S$, then $kx\in S'$ and $x\in S'$; so $S^{\mathrm{sat}}\subseteq S'$. Since
$S\subseteq S^{\mathrm{sat}} \subseteq\mathbb{Q}S$, we have $\mathbb{Q}S^{\mathrm{sat}}=\mathbb{Q}S$, and by (1) the two groups have the
same rank. Finally, $S^{\mathrm{sat}}$ is generated by finitely many elements $x_1,\dots,x_k$ by (1), and $k_jx_j\in S$ for some integers
$k_j\geq1$. Every element of $S^{\mathrm{sat}}/S$ is then the class of some $\sum_ja_jx_j$ with $0\leq a_j<k_j$, so $S^{\mathrm{sat}}/S$ is
finite.

(4) If $x\in L$ and $kx\in L\cap W$ with $k\geq1$, then $x=(kx)/k\in W$; so $L\cap W$ is saturated. We have $\mathbb{Q}(L\cap W)\subseteq
W$. Conversely, every $w\in W$ is $x/k$ with $x\in L$ and $k\geq1$, and $x=kw\in L\cap W$; so $w\in\mathbb{Q}(L\cap W)$. Hence
$\mathbb{Q}(L\cap W)=W$. If $S$ is saturated, then $L\cap\mathbb{Q}S=S^{\mathrm{sat}}=S$ by (3). So the two maps are inverse to each other.

(5) Let $f\colon L\to A$ be a homomorphism into a torsion-free abelian group. If $kx\in\ker f$ with $k\geq1$, then $kf(x)=0$, and so
$f(x)=0$.

(6) The maps $q\otimes\mathrm{id}_{\mathbb{Q}}$ are $\mathbb{Q}$-linear and extend the action of $q$ on $L$, so they map $\mathbb{Q}S$ onto
$\mathbb{Q}(qS)$. If $S$ is a sublattice, then $\mathbb{Q}(qS)\subseteq\mathbb{Q}S$, and $S^{\mathrm{sat}}=L\cap\mathbb{Q}S$ is a sublattice
by (3). In the same way $L\cap W$ is a sublattice for every invariant subspace $W$, and it is saturated by (4). If $S$ is a saturated
sublattice, then $q(x+S)=qx+S$ is well defined and makes $L/S$ a $\mathbb{Z}Q$-module, which is free of rank $n-\operatorname{rank}S$ by
(2).
:::

The sum of the conjugates of a homomorphism over the group is a $Q$-map. Over $\mathbb{Q}$ this gives invariant complements (compare
{prf:ref}`thm-maschke`); over $\mathbb{Z}$ it gives complements up to an index that divides a power of $m$, and an invariant integral
quadratic form.

:::{prf:proposition} Averaging over the group
:label: prop-averaging-lattices

Let $Q$ be a finite group of order $m$, and let $A$ and $C$ be $\mathbb{Z}Q$-modules. For $T\in\operatorname{Hom}_{\mathbb{Z}}(A,C)$ let

$$
\operatorname{Av}(T)=\sum_{q\in Q}qT,\qquad\text{where }(qT)(x)=qT(q^{-1}x).
$$

1. The map $\operatorname{Av}(T)$ is a $Q$-map, $\operatorname{Av}\colon\operatorname{Hom}_{\mathbb{Z}}(A,C)\to\operatorname{Hom}_Q(A,C)$ is
   a homomorphism, and $\operatorname{Av}(T)=mT$ for every $Q$-map $T$. If $R\colon C\to C'$ and $P\colon A'\to A$ are $Q$-maps of
   $\mathbb{Z}Q$-modules, then $\operatorname{Av}(R\circ T\circ P)=R\circ\operatorname{Av}(T)\circ P$.
1. Let $p\colon C\to A$ be a $Q$-map and $\sigma\colon A\to C$ a homomorphism with $p\circ\sigma=\mathrm{id}_A$. Then
   $p\circ\operatorname{Av}(\sigma)=m\,\mathrm{id}_A$. Let $i\colon A\to C$ be a $Q$-map and $\tau\colon C\to A$ a homomorphism with
   $\tau\circ i=\mathrm{id}_A$. Then $\operatorname{Av}(\tau)\circ i=m\,\mathrm{id}_A$.
1. Let $L$ be a $Q$-lattice of rank $n$, and let $S$ be a saturated sublattice of rank $s$. Then there is a saturated sublattice $T$ of $L$
   with $S\cap T=0$, $mL\subseteq S+T$, and $\operatorname{rank}T=n-s$, such that the index $[L:S+T]$ divides $m^s$.
1. Let $\rho\colon Q\to\operatorname{GL}_n(\mathbb{Z})$ be a homomorphism, and let

   $$
     G=\sum_{q\in Q}\rho(q)^{\mathsf T}\rho(q).
   $$

   Then $G\in M_n(\mathbb{Z})$ is symmetric, $\rho(q)^{\mathsf T}G\rho(q)=G$ for all $q\in Q$, and $x^{\mathsf T}Gx\geq|x|^2$ for all
   $x\in\mathbb{R}^n$; in particular $G$ is positive definite if $n\geq1$. The form $B(x,y)=x^{\mathsf T}Gy$ on $\mathbb{Z}^n_\rho$ takes
   integral values, $B(qx,qy)=B(x,y)$ for all $q\in Q$, and $B(x,x)\geq1$ for $x\neq0$.
:::

:::{prf:proof}
(1) For $t\in Q$ we have $t\operatorname{Av}(T)=\sum_q(tq)T=\operatorname{Av}(T)$, because $tq$ runs through $Q$ when $q$ does. So
$\operatorname{Av}(T)$ is invariant, hence a $Q$-map by {prf:ref}`prop-invariants-coinvariants`(1). The map $\operatorname{Av}$ is additive
because each map $T\mapsto qT$ is. If $T$ is a $Q$-map, then $qT=T$ for all $q$ and $\operatorname{Av}(T)=mT$. For $Q$-maps $R$ and $P$,

$$
(q(R\circ T\circ P))(x)=qR\bigl(T(P(q^{-1}x))\bigr)=R\bigl(qT(q^{-1}P(x))\bigr)=\bigl(R\circ(qT)\circ P\bigr)(x),
$$

and summing over $q$ gives the last claim.

(2) By (1), $p\circ\operatorname{Av}(\sigma)=\operatorname{Av}(p\circ\sigma)=\operatorname{Av}(\mathrm{id}_A)=m\,\mathrm{id}_A$, and in the
same way $\operatorname{Av}(\tau)\circ i=\operatorname{Av}(\tau\circ i)=m\,\mathrm{id}_A$.

(3) By {prf:ref}`lem-saturated-sublattices`(2) we have $L=S\oplus T_0$ for a subgroup $T_0$. Let $\tau\colon L\to S$ be the projection with
kernel $T_0$, so that $\tau(x)=x$ for $x\in S$, and let $\tau'=\operatorname{Av}(\tau)\colon L\to S$. By (2), applied to the inclusion $S\to
L$, we have $\tau'(x)=mx$ for $x\in S$. Let $T=\ker\tau'$. It is a sublattice, since $\tau'$ is a $Q$-map, and it is saturated by
{prf:ref}`lem-saturated-sublattices`(5), since $S$ is torsion-free. If $x\in S\cap T$, then $mx=\tau'(x)=0$, so $x=0$. For $x\in L$ the
element $\tau'(x)$ lies in $S$, so $\tau'(\tau'(x))=m\tau'(x)$ and $\tau'(mx-\tau'(x))=0$; hence $mx=\tau'(x)+(mx-\tau'(x))\in S+T$.

Since $mL\subseteq S+T$, every element of $L_{\mathbb{Q}}$ is in $\mathbb{Q}S+\mathbb{Q}T$. If $v\in\mathbb{Q}S\cap\mathbb{Q}T$, then $kv\in
S\cap T=0$ for some integer $k\geq1$, so $v=0$. Thus $L_{\mathbb{Q}}=\mathbb{Q}S\oplus\mathbb{Q}T$, and
{prf:ref}`lem-saturated-sublattices`(1) gives $n=s+\operatorname{rank}T$. Consider the homomorphism $\varphi\colon L\to S/mS$,
$x\mapsto\tau'(x)+mS$. It maps $S+T$ to $0$, since $\tau'(y+z)=my$ for $y\in S$ and $z\in T$. If $\varphi(x)=0$, then $\tau'(x)=my$ for some
$y\in S$, so $\tau'(x-y)=0$ and $x\in y+T\subseteq S+T$. Hence $\ker\varphi=S+T$, and $L/(S+T)$ is isomorphic to a subgroup of $S/mS$, which
has $m^s$ elements. By {prf:ref}`thm-lagrange` the index $[L:S+T]$ divides $m^s$.

(4) The matrix $G$ is integral and symmetric. For $t\in Q$,

$$
\rho(t)^{\mathsf T}G\rho(t)=\sum_{q\in Q}(\rho(q)\rho(t))^{\mathsf T}\rho(q)\rho(t)=\sum_{q\in Q}\rho(qt)^{\mathsf T}\rho(qt)=G,
$$

because $qt$ runs through $Q$ when $q$ does. For $x\in\mathbb{R}^n$ we have $x^{\mathsf T}Gx=\sum_q|\rho(q)x|^2\geq|\rho(1)x|^2=|x|^2$. So
$G$ is positive definite if $n\geq1$. The form $B$ is integral on $\mathbb{Z}^n$, invariant by the identity just shown, and
$B(x,x)\geq|x|^2\geq1$ for $0\neq x\in\mathbb{Z}^n$.
:::

For the example at the beginning of the page, with $S=\mathbb{Z}(1,1)$ and $T_0=\mathbb{Z}(1,0)$, the projection is $\tau(a,b)=(b,b)$, the
average is $\operatorname{Av}(\tau)(a,b)=(a+b,a+b)$, and its kernel is $T=\mathbb{Z}(1,-1)$; the index $[L:S+T]$ is $2$. For item (4)
compare the invariant inner product of {prf:ref}`prop-finite-orthogonal-lattice`(1); here the form is integral on the lattice.

(sec-cohomology-of-lattices)=
## Cohomology of lattices

The order of $Q$ annihilates the cohomology groups in positive degrees ({prf:ref}`thm-homology-finite-groups`(1)). For a lattice the
formulas below make this explicit in degrees $1$ and $2$, give bounds for the orders of the groups, and turn the computation of the groups
into a finite search.

:::{prf:proposition} Cohomology of lattices in degrees one and two
:label: prop-cohomology-lattice-computable

Let $Q$ be a finite group of order $m$, let $L$ be a $Q$-lattice of rank $n$, and let $R\subseteq L$ be a set that contains exactly one
element of each coset of $mL$ in $L$, for instance the set of elements whose coordinates in a basis lie in $\{0,1,\dots,m-1\}$.

1. For a $1$-cocycle $c$ let $a_c=\sum_{t\in Q}c(t)$. Then $mc(q)=a_c-qa_c$ for all $q\in Q$. For a $2$-cocycle $\gamma$ let
   $b_\gamma(q)=\sum_{u\in Q}\gamma(q,u)$. Then $m\gamma=\delta^1b_\gamma$.
1. Let $a\in R$ with $a-qa\in mL$ for all $q\in Q$. Then $c_a(q)=(a-qa)/m$ defines a $1$-cocycle, and every $1$-cocycle is cohomologous to
   $c_a$ for some such $a$. Let $b\colon Q\to L$ be a function with $b(1)=0$, with $b(q)\in R$ for $q\neq1$, and with $(\delta^1b)(q,t)\in
   mL$ for all $q,t\in Q$. Then $\gamma_b=\frac1m\delta^1b$ is a normalised $2$-cocycle, and every $2$-cocycle is cohomologous to $\gamma_b$
   for some such $b$. In particular,

   $$
     |H^1(Q;L)|\leq m^n\qquad\text{and}\qquad|H^2(Q;L)|\leq m^{n(m-1)}\leq m^{mn}.
   $$
1. There is an algorithm for the following task. The input consists of a finite group $Q$, of a homomorphism $\rho\colon
   Q\to\operatorname{GL}_n(\mathbb{Z})$, of a number $k\in\{1,2\}$, and of a function $\gamma\colon Q^k\to\mathbb{Z}^n$. The algorithm
   decides whether $\gamma=\delta^{k-1}\beta$ for some $\beta\in C^{k-1}(Q;\mathbb{Z}^n_\rho)$, and it computes such a $\beta$ if there is
   one. In particular, it decides whether two $k$-cocycles are cohomologous, and, for a $Q$-map
   $f\colon\mathbb{Z}^n_\rho\to\mathbb{Z}^{n'}_{\rho'}$ given by its matrix and $k$-cocycles $\alpha$ of $\mathbb{Z}^n_\rho$ and $\beta$ of
   $\mathbb{Z}^{n'}_{\rho'}$, whether $f_*[\alpha]=[\beta]$.
1. There is an algorithm that computes from $Q$, $\rho$, and $k\in\{1,2\}$ as in (3) a finite list of $k$-cocycles of $\mathbb{Z}^n_\rho$,
   normalised if $k=2$, which contains exactly one cocycle of every class in $H^k(Q;\mathbb{Z}^n_\rho)$.
:::

:::{prf:proof}
(1) The cocycle identity $c(qt)=c(q)+qc(t)$, summed over $t\in Q$, gives $a_c=mc(q)+qa_c$, because $qt$ runs through $Q$ when $t$ does. In
the same way, summing $0=(\delta^2\gamma)(q,t,u)=q\gamma(t,u)-\gamma(qt,u)+\gamma(q,tu)-\gamma(q,t)$ over $u\in Q$ gives
$0=qb_\gamma(t)-b_\gamma(qt)+b_\gamma(q)-m\gamma(q,t)$, that is, $m\gamma=\delta^1b_\gamma$.

(2) Since $L$ is torsion-free, $c_a(q)$ is a well defined element of $L$. We have $c_a(q)+qc_a(t)=(a-qa+qa-qta)/m=c_a(qt)$, so $c_a$ is a
$1$-cocycle. Let $c$ be a $1$-cocycle, and write $a_c=ma'+a$ with $a\in R$ and $a'\in L$. By (1),

$$
a-qa=a_c-qa_c-m(a'-qa')=m\bigl(c(q)+qa'-a'\bigr),
$$

so $a-qa\in mL$ and $c_a=c+\delta^0a'$; thus $c$ and $c_a$ are cohomologous.

Let $b$ be as stated. Then $\gamma_b$ is a well defined function $Q^2\to L$, and $m\,\delta^2\gamma_b=\delta^2\delta^1b$. This is $0$: when
$(\delta^1b)(x,y)=xb(y)-b(xy)+b(x)$ is inserted into the formula for $(\delta^2\delta^1b)(q,t,u)$, each of the six terms $qtb(u)$, $qb(tu)$,
$qb(t)$, $b(qtu)$, $b(qt)$, and $b(q)$ occurs once with each sign. So $\gamma_b$ is a $2$-cocycle. It is normalised, since
$(\delta^1b)(q,1)=qb(1)=0$ and $(\delta^1b)(1,t)=b(1)=0$. Every class in $H^2(Q;L)$ contains a normalised cocycle $\gamma$
({prf:ref}`lem-normalised-cocycles`(2)). Then $b_\gamma(1)=\sum_u\gamma(1,u)=0$. For $q\neq1$ write $b_\gamma(q)=mb'(q)+b(q)$ with $b(q)\in
R$ and $b'(q)\in L$, and put $b(1)=b'(1)=0$. By (1), $\delta^1b=\delta^1b_\gamma-m\,\delta^1b'=m(\gamma-\delta^1b')$. So
$(\delta^1b)(q,t)\in mL$ for all $q,t$, and $\gamma_b=\gamma-\delta^1b'$ is cohomologous to $\gamma$.

The set $R$ has $|L/mL|=m^n$ elements, and there are $m^{n(m-1)}$ functions $b$ with $b(1)=0$ and $b(q)\in R$ for $q\neq1$. Every class in
$H^1$ contains some $c_a$, and every class in $H^2$ some $\gamma_b$. This gives the bounds.

(3) If $n=0$, every cochain is $0$ and is a coboundary. Let $n\geq1$. We identify $C^j(Q;\mathbb{Z}^n_\rho)$ with $\mathbb{Z}^{nm^j}$ by
listing the values of a function at the elements of $Q^j$ in a fixed order. Then $\delta^{k-1}$ is given by an integral matrix $D$ with
$nm^k$ rows and $N=nm^{k-1}$ columns, which is computed from the matrices $\rho(q)$ and the multiplication table by the formulas in the
conventions. The task is to decide whether the system $D\beta=\gamma$ has an integral solution. Let $M\geq1$ be an integer that bounds the
absolute values of all entries of $D$ and $\gamma$, and let $r\leq N$ be the rank of $D$. By {prf:ref}`prop-integral-linear-systems`(4) and
(5), if there is a solution, then there is one whose entries have absolute value at most

$$
(\sqrt rM)^r+(N-r)(\sqrt rM)^r\leq(N+1)(NM)^N=E .
$$

The algorithm tests the finitely many vectors $\beta\in\mathbb{Z}^N$ whose entries lie in $\{-E,\dots,E\}$, and it returns the first
solution found, or the answer that there is none. Two $k$-cocycles are cohomologous if and only if their difference is a coboundary.
Finally, $f_*[\alpha]$ is the class of the cocycle $f\circ\alpha$ ({prf:ref}`prop-group-homology-functoriality`(2)), whose values are
computed with the matrix of $f$; so $f_*[\alpha]=[\beta]$ if and only if $f\circ\alpha-\beta$ is a coboundary.

(4) By {prf:ref}`lem-matrices-of-lattices`(1) we may work with $L=\mathbb{Z}^n_\rho$ and with the set $R$ of vectors with entries in
$\{0,\dots,m-1\}$. For $k=1$ the algorithm lists all $a\in R$, keeps those for which every entry of $a-\rho(q)a$ is divisible by $m$ for all
$q$, and forms the cocycles $c_a$. For $k=2$ it lists all functions $b$ with $b(1)=0$ and $b(q)\in R$ for $q\neq1$, keeps those for which
every entry of every value of $\delta^1b$ is divisible by $m$, and forms the cocycles $\gamma_b$. By (2) this finite list meets every class.
The algorithm then runs through the list and deletes each cocycle that is cohomologous to an earlier one that was kept, using (3).
:::

The bound for $H^1$ is attained for the example at the beginning of the page: there the group $H^1(C_2;\mathbb{Z})$, with $t$ acting on
$\mathbb{Z}$ by $-1$, has two elements, the classes of $c_0=0$ and of $c_1$, where $c_1(t)=(1-(-1))/2=1$; the cocycle $c_1$ is not of the
form $q\mapsto qx-x$, since $tx-x=-2x$ is even.

:::{prf:lemma} Congruent maps on cohomology
:label: lem-congruent-maps-cohomology

Let $Q$ be a finite group of order $m$, let $M$ be a $\mathbb{Z}Q$-module, let $A$ be a $\mathbb{Z}Q$-module whose additive group is
torsion-free, and let $f,f'\colon M\to A$ be $Q$-maps with $f(x)-f'(x)\in mA$ for all $x\in M$. Then the maps $f_*$ and $f'_*$ from
$H^n(Q;M)$ to $H^n(Q;A)$ are equal for every $n\geq1$.
:::

:::{prf:proof}
For $x\in M$ there is a unique $h(x)\in A$ with $f(x)-f'(x)=mh(x)$, because $A$ is torsion-free. The map $h$ is additive, and
$mh(qx)=f(qx)-f'(qx)=q\bigl(f(x)-f'(x)\bigr)=mqh(x)$, so $h(qx)=qh(x)$; thus $h$ is a $Q$-map. For an $n$-cocycle $u$ we have $f\circ
u-f'\circ u=m(h\circ u)$, where $h\circ u$ is a cocycle by {prf:ref}`prop-group-homology-functoriality`(2). So $f_*[u]-f'_*[u]=m\,h_*[u]$,
and this is $0$ by {prf:ref}`thm-homology-finite-groups`(1), since $n\geq1$.
:::

The lemma fails in degree $0$: for the trivial group, $m=1$, every two maps are congruent modulo $m$, and $H^0(Q;M)=M$; so the identity of
$\mathbb{Z}$ and the zero map induce different maps on $H^0$.

(sec-extensions-of-lattices)=
## Extensions of lattices

An extension of a lattice by a lattice splits as a sequence of abelian groups, and the action on the middle term is determined by a crossed
homomorphism into the lattice of homomorphisms.

:::{prf:proposition} Extensions of lattices
:label: prop-extensions-of-lattices

Let $Q$ be a finite group of order $m$, let $A$ and $C$ be $Q$-lattices of ranks $r$ and $s$, and let
$H=\operatorname{Hom}_{\mathbb{Z}}(A,C)$, with the action $(qT)(x)=qT(q^{-1}x)$.

1. For a function $c\colon Q\to H$ let $D_c=C\times A$ with

   $$
     q(x,y)=\bigl(qx+c(q)(qy),\,qy\bigr)\qquad(q\in Q,\ x\in C,\ y\in A).
   $$

   This is an action of $Q$ by automorphisms if and only if $c$ is a crossed homomorphism. In this case $D_c$ is a $Q$-lattice of rank
   $r+s$, the maps $i(x)=(x,0)$ and $p(x,y)=y$ form an extension $E_c$ of $A$ by $C$, and in bases of $C$ and $A$, and the basis of $D_c$
   formed by their images, the matrices of $D_c$ are

   $$
     \begin{pmatrix}\rho_C(q)&F_c(q)\rho_A(q)\\0&\rho_A(q)\end{pmatrix},
   $$

   where $F_c(q)$ is the matrix of $c(q)$.
1. Let $c,c'\in\mathrm{Der}(Q,H)$. For $T\in H$ the map $\varphi_T(x,y)=(x+Ty,y)$ is an equivalence from $E_c$ to $E_{c'}$ if and only if
   $c'(q)=c(q)-(qT-T)$ for all $q\in Q$, and every equivalence from $E_c$ to $E_{c'}$ is of this form. So $E_c$ and $E_{c'}$ are equivalent
   if and only if $c$ and $c'$ have the same class in $H^1(Q;H)$. The extension $E_c$ splits if and only if $c$ is principal.
1. Every extension $0\to C\xrightarrow{i}D\xrightarrow{p}A\to0$ of $\mathbb{Z}Q$-modules is equivalent to $E_c$ for some
   $c\in\mathrm{Der}(Q,H)$: if $\sigma\colon A\to D$ is a homomorphism with $p\circ\sigma=\mathrm{id}_A$, one can take
   $c(q)=i^{-1}\circ(q\sigma-\sigma)$. In particular $D$ is a $Q$-lattice of rank $r+s$.
1. Taking $c$ to $E_c$ induces a bijection from $H^1(Q;H)$ onto the set of equivalence classes of extensions of $A$ by $C$, which maps $0$
   to the class of the split extensions. There are at most $m^{rs}$ equivalence classes.
1. There is an algorithm that computes from a finite group $Q$ and homomorphisms $\rho_A\colon Q\to\operatorname{GL}_r(\mathbb{Z})$ and
   $\rho_C\colon Q\to\operatorname{GL}_s(\mathbb{Z})$ a finite list of crossed homomorphisms $c$ from $Q$ to $H$, for
   $A=\mathbb{Z}^r_{\rho_A}$ and $C=\mathbb{Z}^s_{\rho_C}$, together with the matrices of $D_c$, such that every extension of $A$ by $C$ is
   equivalent to $E_c$ for exactly one $c$ in the list.
:::

:::{prf:proof}
(1) Each map $(x,y)\mapsto q(x,y)$ is additive. We have $1(x,y)=(x+c(1)y,y)$, and for $q,t\in Q$, using $q(c(t)(z))=(qc(t))(qz)$,

$$
\begin{aligned}
q\bigl(t(x,y)\bigr)&=\bigl(qtx+(qc(t))(qty)+c(q)(qty),\,qty\bigr),\\
(qt)(x,y)&=\bigl(qtx+c(qt)(qty),\,qty\bigr).
\end{aligned}
$$

Since $qty$ runs through $A$ when $y$ does, the formula defines an action if and only if $c(1)=0$ and $c(qt)=c(q)+qc(t)$ for all $q,t$. The
second condition implies the first, with $q=t=1$, and it says that $c$ is a crossed homomorphism. Then every element of $Q$ acts
bijectively, with the inverse given by its inverse. The group $C\times A$ is free of rank $r+s$; the maps $i$ and $p$ are $Q$-maps, $i$ is
injective, $p$ is surjective, and $\ker p=C\times0=i(C)$. The matrices follow from the formula for $q(x,y)$ in coordinates, with the matrix
$F_c(q)\rho_A(q)$ for $y\mapsto c(q)(qy)$.

(2) The map $\varphi_T$ is an isomorphism of groups, with the inverse $\varphi_{-T}$, and $\varphi_T\circ i=i$ and $p\circ\varphi_T=p$. We
have $\varphi_T(q(x,y))=(qx+c(q)(qy)+T(qy),qy)$ and $q\varphi_T(x,y)=(qx+(qT)(qy)+c'(q)(qy),qy)$ in $D_{c'}$. These agree for all $x,y$ if
and only if $c(q)+T=qT+c'(q)$ for all $q$. If $\varphi\colon D_c\to D_{c'}$ is an equivalence, then $\varphi(x,0)=(x,0)$, and
$p(\varphi(0,y))=y$, so $\varphi(0,y)=(Ty,y)$ for some $T\in H$; hence $\varphi=\varphi_T$. Since $c'-c=-\delta^0T$ is the general principal
crossed homomorphism, $E_c$ and $E_{c'}$ are equivalent if and only if $c'-c$ is principal, that is, if and only if $c$ and $c'$ have the
same class in $H^1(Q;H)=\mathrm{Der}(Q,H)/\mathrm{PDer}(Q,H)$ ({prf:ref}`thm-group-homology-degree-one`(1)). Finally, a homomorphism
$s\colon A\to D_c$ with $p\circ s=\mathrm{id}_A$ has the form $s(y)=(Ty,y)$ with $T\in H$. It is a $Q$-map if and only if
$(qT)(qy)+c(q)(qy)=T(qy)$ for all $q$ and $y$, that is, if and only if $c(q)=T-qT$ for all $q$. So $E_c$ splits if and only if $c$ is
principal.

(3) Since $A$ is free, there is a homomorphism $\sigma$ with $p\circ\sigma=\mathrm{id}_A$: choose $\sigma$ on a basis. For $q\in Q$ the
homomorphism $q\sigma\colon y\mapsto q\sigma(q^{-1}y)$ satisfies $p(q\sigma(q^{-1}y))=qq^{-1}y=y$. So $p\circ(q\sigma-\sigma)=0$, the image
of $q\sigma-\sigma$ lies in $i(C)$, and $c(q)=i^{-1}\circ(q\sigma-\sigma)$ is an element of $H$. Let $\psi\colon C\times A\to D$ be the map
$\psi(x,y)=i(x)+\sigma(y)$. It is an isomorphism of groups: every $z\in D$ is $(z-\sigma p(z))+\sigma p(z)$ with $z-\sigma p(z)\in\ker
p=i(C)$, and if $\sigma(y)\in i(C)$, then $y=p\sigma(y)=0$. For $q\in Q$,

$$
\begin{aligned}
q\psi(x,y)&=i(qx)+(q\sigma)(qy)=i(qx)+\sigma(qy)+i\bigl(c(q)(qy)\bigr)\\
&=\psi\bigl(qx+c(q)(qy),\,qy\bigr).
\end{aligned}
$$

So the action of $Q$ on $D$, carried over to $C\times A$ by $\psi$, is given by the formula of (1). By (1) the function $c$ is a crossed
homomorphism, $\psi\colon D_c\to D$ is an isomorphism of $\mathbb{Z}Q$-modules, and $\psi\circ i_c=i$ and $p\circ\psi=p_c$ for the maps
$i_c$ and $p_c$ of $E_c$. So the extension is equivalent to $E_c$, and $D$ is a $Q$-lattice of rank $r+s$.

(4) By (2) the class of $E_c$ depends only on the class of $c$ in $H^1(Q;H)$, and different classes give inequivalent extensions; by (3)
every extension is reached. The class $0$ is that of the principal crossed homomorphisms, and by (2) they give exactly the split extensions.
By {prf:ref}`lem-matrices-of-lattices`(3) the group $H$ is a $Q$-lattice of rank $rs$, so $|H^1(Q;H)|\leq m^{rs}$ by
{prf:ref}`prop-cohomology-lattice-computable`(2).

(5) By {prf:ref}`lem-matrices-of-lattices`(3), in the basis of $H$ formed by the matrix units, the matrix of $q$ is that of the linear map
$F\mapsto\rho_C(q)F\rho_A(q^{-1})$ of $M_{s,r}(\mathbb{Z})$, and it is computed from $\rho_A$ and $\rho_C$. The $1$-cocycles of $H$ are the
crossed homomorphisms, since $(\delta^1c)(q,t)=qc(t)-c(qt)+c(q)$. The algorithm of {prf:ref}`prop-cohomology-lattice-computable`(4), with
$k=1$, lists one crossed homomorphism in each class of $H^1(Q;H)$, and the matrices of $D_c$ are given by (1). By (4) the list has the
required property.
:::

In the example at the beginning of the page, $A=\mathbb{Z}$ with $t$ acting by $-1$ and $C=\mathbb{Z}$ with the trivial action, so
$H\cong\mathbb{Z}$ with $t$ acting by $-1$, and $H^1(C_2;H)$ has two elements. The class $0$ belongs to $C\times A$ with the action
$t(x,y)=(x,-y)$, and the other class to the extension $0\to\mathbb{Z}(1,1)\to\mathbb{Z}^2\to\mathbb{Z}\to0$ described there.

(sec-jordan-zassenhaus-theorem)=
## The Jordan–Zassenhaus theorem

The proof of the Jordan–Zassenhaus theorem on this page finds, in every lattice, a saturated sublattice that is spanned up to a bounded
index by vectors of minimal length for an invariant form. It has a basis with small matrices, and the lattice is built from such pieces by
extensions.

:::{prf:lemma} Vectors of minimal length span a sublattice of small index
:label: lem-short-vector-sublattice

Let $d\geq1$, let $G\in M_d(\mathbb{Z})$ be symmetric and positive definite, and let $B(x,y)=x^{\mathsf T}Gy$ for $x,y\in\mathbb{R}^d$. Let
$\mu$ be the smallest value of $B(x,x)$ for $0\neq x\in\mathbb{Z}^d$. Let $v_1,\dots,v_d\in\mathbb{Z}^d$ be linearly independent vectors
with $B(v_i,v_i)=\mu$, let $V\in M_d(\mathbb{Z})$ be the matrix with the columns $v_i$, and let $L_0=\mathbb{Z}v_1+\dots+\mathbb{Z}v_d$.

1. We have $\mu^d\leq d^d\det G$.
1. The index $I=[\mathbb{Z}^d:L_0]$ is equal to $|\det V|$, and $1\leq I\leq d^{d/2}$.
1. Every $w\in\mathbb{Z}^d$ with $B(w,w)=\mu$ can be written as $w=\sum_ia_iv_i$ with $a_i\in\mathbb{Q}$, $Ia_i\in\mathbb{Z}$, and
   $|a_i|\leq d^{d/2}/I$ for all $i$.
:::

The smallest value $\mu$ exists, because the numbers $B(x,x)$ for $0\neq x\in\mathbb{Z}^d$ are positive integers.

:::{prf:proof}
(1) By {prf:ref}`thm-characterisations-of-positive-definite-matrices`(2) there is an invertible matrix $P\in M_d(\mathbb{R})$ with
$G=P^{\mathsf T}P$, and $\det G=(\det P)^2>0$. Let $c=|\det P|^{1/d}$. By {prf:ref}`thm-minkowski-linear-forms`, applied to the lattice
$\mathbb{Z}^d$ of covolume $1$, to the matrix $P$, and to $c_1=\dots=c_d=c$, there is $0\neq u\in\mathbb{Z}^d$ with $|(Pu)_i|\leq c$ for all
$i$. Then $\mu\leq B(u,u)=|Pu|^2\leq dc^2$, and so $\mu^d\leq d^dc^{2d}=d^d\det G$.

(2) The columns of $V$ are linearly independent, so $\det V\neq0$ ({prf:ref}`cor-invertible-matrices`(2)), and $I=|\det V|$ by
{prf:ref}`lem-subgroups-free-abelian-group`(3); in particular $I\geq1$. The matrix $V^{\mathsf T}GV$ has the entries $B(v_i,v_j)$, and it is
positive semidefinite, because $x^{\mathsf T}V^{\mathsf T}GVx=B(Vx,Vx)\geq0$. By {prf:ref}`thm-hadamard-determinant-inequality`(1),
{prf:ref}`thm-determinant-product`, and $\det V^{\mathsf T}=\det V$ ({prf:ref}`prop-determinant-transpose`),

$$
I^2\det G=\det(V^{\mathsf T}GV)\leq\prod_{i=1}^dB(v_i,v_i)=\mu^d\leq d^d\det G .
$$

So $I^2\leq d^d$.

(3) Let $a=V^{-1}w\in\mathbb{Q}^d$. For each $i$ let $V_i$ be the matrix $V$ with its $i$-th column replaced by $w$. By
{prf:ref}`thm-cramers-rule`(1), $(\det V)a_i=\det V_i$, which is an integer; so $Ia_i=\pm\det V_i\in\mathbb{Z}$. The columns of $V_i$ are
vectors $x$ with $B(x,x)=\mu$, so the argument of (2) gives $(\det V_i)^2\det G\leq\mu^d\leq d^d\det G$. Hence $|\det V_i|\leq d^{d/2}$ and
$|a_i|=|\det V_i|/I\leq d^{d/2}/I$.
:::

:::{prf:proposition} Lattices with small matrices
:label: prop-small-lattice-models

Let $Q$ be a finite group of order $m$.

1. Let $A$ and $C$ be $Q$-lattices with bases, of ranks $r$ and $s$, and let $K\geq1$ be an integer that bounds the absolute values of all
   entries of the matrices $\rho_A(q)$ and $\rho_C(q)$ for $q\in Q$. Then every extension of $A$ by $C$ is equivalent to an extension $E_c$
   as in {prf:ref}`prop-extensions-of-lattices`(1) with $c(q)=(T-qT)/m$, where $T\in\operatorname{Hom}_{\mathbb{Z}}(A,C)$ has a matrix, also
   called $T$, with entries in $\{0,1,\dots,m-1\}$. The matrices of $D_c$ are then

   $$
     \begin{pmatrix}\rho_C(q)&\frac1m\bigl(T\rho_A(q)-\rho_C(q)T\bigr)\\0&\rho_A(q)\end{pmatrix},
   $$

   and all their entries have absolute value at most $(r+s)K$.
1. Every $Q$-lattice of rank $n\geq1$ has a basis in which all entries of the matrices of all elements of $Q$ have absolute value at most
   $n^{n^2+2}$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-extensions-of-lattices`(3) the extension is equivalent to $E_{c_0}$ for a crossed homomorphism $c_0$ from $Q$ to
$H=\operatorname{Hom}_{\mathbb{Z}}(A,C)$. By {prf:ref}`prop-cohomology-lattice-computable`(1), applied to the $Q$-lattice $H$, we have
$mc_0(q)=a-qa$ with $a=\sum_tc_0(t)\in H$. Write $a=mT'+T$, where $T',T\in H$ and the matrix of $T$ has entries in $\{0,\dots,m-1\}$. Then
$m(c_0(q)+qT'-T')=T-qT$. So $c(q)=(T-qT)/m$ lies in $H$, and $c=c_0+\delta^0T'$ is a crossed homomorphism with the same class as $c_0$. By
{prf:ref}`prop-extensions-of-lattices`(2) the extensions $E_{c_0}$ and $E_c$ are equivalent. By {prf:ref}`lem-matrices-of-lattices`(3) the
matrix of $c(q)$ is $(T-\rho_C(q)T\rho_A(q)^{-1})/m$, and {prf:ref}`prop-extensions-of-lattices`(1) gives the matrices of $D_c$. An entry of
$T\rho_A(q)-\rho_C(q)T$ is a sum of $r$ products of an entry of $T$ and an entry of $\rho_A(q)$ and of $s$ such products with $\rho_C(q)$,
so its absolute value is at most $(r+s)(m-1)K$. Hence the entries of the upper right block have absolute value at most $(r+s)K$, and so do
those of the diagonal blocks.

(2) For $d\geq1$ let $\kappa(d)=d^{(d^2+d+3)/2}$ and $\beta(d)=d^{d^2+2}$.

*Step 1: a saturated sublattice with small matrices.* Let $J$ be a $Q$-lattice of rank $n\geq1$. We show that $J$ has a saturated sublattice
$L\neq0$, of some rank $d$, with a basis in which all entries of the matrices of all elements of $Q$ have absolute value at most
$\kappa(d)$. By {prf:ref}`lem-matrices-of-lattices`(1) we may assume $J=\mathbb{Z}^n_\rho$. Let $G$ and $B$ be as in
{prf:ref}`prop-averaging-lattices`(4), let $\mu$ be the smallest value of $B(x,x)$ for $0\neq x\in\mathbb{Z}^n$, and let $v\in\mathbb{Z}^n$
be a vector with $B(v,v)=\mu$. Let $W$ be the subspace of $\mathbb{Q}^n=J_{\mathbb{Q}}$ spanned by the vectors $qv$ with $q\in Q$. It is
invariant under $Q$, since $t(qv)=(tq)v$, and it has a basis $v_1,\dots,v_d$ consisting of vectors of the form $qv$; here $d\geq1$, since
$v\neq0$. By {prf:ref}`lem-saturated-sublattices`(4) and (6) the group $L=J\cap W$ is a saturated sublattice, and $\mathbb{Q}L=W$, so $L$
has rank $d$ by {prf:ref}`lem-saturated-sublattices`(1).

Let $P\in M_{n,d}(\mathbb{Z})$ be a matrix whose columns form a basis of $L$, and let $G_L=P^{\mathsf T}GP\in M_d(\mathbb{Z})$. The columns
of $P$ are linearly independent over $\mathbb{Q}$, so $P$ has a $d\times d$ submatrix with a determinant different from $0$
({prf:ref}`prop-rank-and-minors`), and hence $Px\neq0$ for every $0\neq x\in\mathbb{R}^d$ ({prf:ref}`cor-invertible-matrices`(2)). So
$x^{\mathsf T}G_Lx=(Px)^{\mathsf T}G(Px)>0$ for such $x$, and $G_L$ is symmetric and positive definite. For $y\in\mathbb{Z}^d$ we have
$y^{\mathsf T}G_Ly=B(Py,Py)$. Since $L\subseteq J$, the smallest value of $y^{\mathsf T}G_Ly$ for $0\neq y\in\mathbb{Z}^d$ is at least
$\mu$, and it is $\mu$, since $v\in L$. Every vector $qv$ lies in $L$, and $B(qv,qv)=B(v,v)=\mu$. Let $w_i\in\mathbb{Z}^d$ be the coordinate
vector of $v_i$ with respect to the columns of $P$. By {prf:ref}`lem-short-vector-sublattice`, applied to $G_L$ and to $w_1,\dots,w_d$, the
subgroup $L_0=\mathbb{Z}v_1+\dots+\mathbb{Z}v_d$ has an index $I=[L:L_0]$ with $1\leq I\leq d^{d/2}$, and for all $q\in Q$ and $j$,

$$
qv_j=\sum_{i=1}^d\sigma(q)_{ij}v_i\qquad\text{with }I\sigma(q)_{ij}\in\mathbb{Z}\text{ and }|\sigma(q)_{ij}|\leq d^{d/2}/I,
$$

because $qv_j$ is again of the form $tv$.

Let $\chi\colon W\to\mathbb{Q}^d$ be the isomorphism that takes $v_i$ to the $i$-th standard basis vector. Then $\chi(qx)=\sigma(q)\chi(x)$
for $x\in W$, and $\Lambda=\chi(L)$ contains $\mathbb{Z}^d=\chi(L_0)$ with index $I$. By {prf:ref}`thm-lagrange`, $I$ annihilates
$\Lambda/\mathbb{Z}^d$, so $I\mathbb{Z}^d\subseteq I\Lambda\subseteq\mathbb{Z}^d$. Let $H\in M_d(\mathbb{Z})$ be the Hermite normal form of
$I\Lambda$ ({prf:ref}`thm-hermite-normal-form`(1)); its columns $h_1,\dots,h_d$ form a basis of $I\Lambda$. By
{prf:ref}`prop-integral-linear-systems`(3), with $c=I$, all entries of $H$ lie in $\{0,\dots,I\}$, and $\det
H=[\mathbb{Z}^d:I\Lambda]\geq1$. The vectors $u_j=\chi^{-1}(I^{-1}h_j)$ form a basis of $L$, and the matrix of $q$ in this basis is

$$
\tau(q)=H^{-1}\sigma(q)H=\frac1{\det H}\operatorname{adj}(H)\,\sigma(q)\,H
$$

({prf:ref}`thm-adjugate-inverse`), because $\sigma(q)(I^{-1}H)=(I^{-1}H)\tau(q)$. If $d=1$, then
$\tau(q)\in\operatorname{GL}_1(\mathbb{Z})=\{1,-1\}$, and its entry has absolute value $1=\kappa(1)$. Let $d\geq2$. Each entry of
$\operatorname{adj}(H)$ is, up to sign, the determinant of a $(d-1)\times(d-1)$ matrix with entries in $\{0,\dots,I\}$
({prf:ref}`def-adjugate`); its columns have norm at most $\sqrt{d-1}\,I$, so by {prf:ref}`thm-hadamard-determinant-inequality`(2) the entry
has absolute value at most $(d-1)^{(d-1)/2}I^{d-1}$. An entry of $\operatorname{adj}(H)\sigma(q)H$ is a sum of $d^2$ products of three
entries, so

$$
|\tau(q)_{ij}|\leq d^2(d-1)^{(d-1)/2}I^{d-1}\cdot\frac{d^{d/2}}I\cdot I\leq d^2\,d^{(d-1)/2}\,d^{d(d-1)/2}\,d^{d/2}=\kappa(d),
$$

where we used $I\leq d^{d/2}$ and $\det H\geq1$.

*Step 2: induction.* We show by induction on $n\geq1$ that every $Q$-lattice $J$ of rank $n$ has a basis with all entries of all matrices
bounded by $\beta(n)$. Let $L$ and $d$ be as in Step 1. If $d=n$, then $J/L$ is torsion-free of rank $0$ by
{prf:ref}`lem-saturated-sublattices`(2), so $L=J$, and $\kappa(n)\leq\beta(n)$, since $n^2+n+3\leq2n^2+4$. Let $d<n$. Then $n\geq2$, and
$J/L$ is a $Q$-lattice of rank $n-d\geq1$ ({prf:ref}`lem-saturated-sublattices`(6)), which by induction has a basis with entries bounded by
$\beta(n-d)$. The sequence $0\to L\to J\to J/L\to0$ is an extension of $J/L$ by $L$. By (1), with $K=\max(\kappa(d),\beta(n-d))$, it is
equivalent to an extension $E_c$ whose middle term has matrices with entries bounded by $nK$; the isomorphism from $D_c$ onto $J$ carries
the basis of $D_c$ formed by the images of the bases of $L$ and $J/L$ to a basis of $J$ with the same matrices. We have $d\leq n-1$ and
$n-d\leq n-1$, the functions $\kappa$ and $\beta$ are increasing, and $\frac12\bigl((n-1)^2+(n-1)+3\bigr)\leq(n-1)^2+2$; so
$K\leq(n-1)^{(n-1)^2+2}\leq n^{(n-1)^2+2}$, and

$$
nK\leq n^{(n-1)^2+3}=n^{n^2-2n+4}\leq n^{n^2+2}=\beta(n).
$$
:::

:::{prf:theorem} Jordan–Zassenhaus theorem for lattices over finite groups
:label: thm-jordan-zassenhaus

Let $Q$ be a finite group of order $m$, and let $n\geq0$ be an integer.

1. There is an algorithm that computes from $Q$ and $n$ a finite list of homomorphisms $\rho_1,\dots,\rho_N\colon
   Q\to\operatorname{GL}_n(\mathbb{Z})$ such that every $Q$-lattice of rank $n$ is isomorphic to $\mathbb{Z}^n_{\rho_i}$ for some $i$.
1. There are only finitely many isomorphism classes of $Q$-lattices of rank $n$. For $n\geq1$ there are at most
   $\bigl(2n^{n^2+2}+1\bigr)^{n^2(m-1)}$ of them.
1. There is an algorithm that computes from $Q$ and $n$ a list as in (1) whose entries $\mathbb{Z}^n_{\rho_i}$ are pairwise not isomorphic.
:::

:::{prf:proof}
(1) For $n=0$ the list consists of the unique homomorphism into the trivial group $\operatorname{GL}_0(\mathbb{Z})$, and every $Q$-lattice
of rank $0$ is $0$. Let $n\geq1$ and $\beta=n^{n^2+2}$. The algorithm runs through all functions $\rho$ that assign to every $q\in Q$ a
matrix in $M_n(\mathbb{Z})$ with entries in $\{-\beta,\dots,\beta\}$, and $1_n$ to the identity. It keeps those with
$\rho(qt)=\rho(q)\rho(t)$ for all $q,t\in Q$, which it checks with the multiplication table. These are homomorphisms into
$\operatorname{GL}_n(\mathbb{Z})$, since $\rho(q)\rho(q^{-1})=\rho(q^{-1})\rho(q)=1_n$. Let $J$ be a $Q$-lattice of rank $n$. By
{prf:ref}`prop-small-lattice-models`(2) it has a basis in which its matrices $\rho(q)$ have entries in $\{-\beta,\dots,\beta\}$, so $\rho$
is in the list, and $J\cong\mathbb{Z}^n_\rho$ by {prf:ref}`lem-matrices-of-lattices`(1).

(2) For $n\geq1$ the list in the proof of (1) has at most $(2\beta+1)^{n^2(m-1)}$ entries.

(3) For $n=0$ the list of (1) has one entry. Let $n\geq1$. By {prf:ref}`lem-matrices-of-lattices`(2),
$\mathbb{Z}^n_\rho\cong\mathbb{Z}^n_\sigma$ if and only if there is $U\in\operatorname{GL}_n(\mathbb{Z})=\Gamma_n(1)$
({prf:ref}`def-principal-congruence-subgroup`) with $U\rho(q)U^{-1}=\sigma(q)$ for all $q\in Q$. By {prf:ref}`cor-simultaneous-conjugacy`,
applied to the matrices $\rho(q)$ and $\sigma(q)$ for $q\in Q$ and to $\Gamma_n(1)$, this can be decided. The algorithm computes the list of
(1) and deletes every entry that is isomorphic to an earlier entry that was kept.
:::

The bound in (2) is crude: for the trivial group, for instance, there is exactly one class in every rank. The list of (1) usually contains
many isomorphic entries, and (3) removes them with the algorithm for simultaneous conjugacy of {prf:ref}`cor-simultaneous-conjugacy`, which
rests on a theorem on arithmetic groups that is stated without proof on that page.

(sec-rational-components-lattices)=
## Rational components and local isomorphism

A central idempotent of the rational group algebra cuts a lattice into a lattice in each component. The denominators are bounded by the
order of the group.

:::{prf:proposition} Rational components of a lattice
:label: prop-lattice-rational-components

Let $Q$ be a finite group of order $m$. An element $c$ of the group algebra $\mathbb{Q}Q$ is a *central idempotent* if $c^2=c$ and $cx=xc$
for all $x\in\mathbb{Q}Q$. The algebra $\mathbb{Q}Q$ acts on $M_{\mathbb{Q}}$, for a $Q$-lattice $M$, by $(\sum_gx_gg)v=\sum_gx_ggv$.

1. For every central idempotent $c$ of $\mathbb{Q}Q$ we have $mc\in\mathbb{Z}Q$.
1. Let $c_1,\dots,c_k$ be central idempotents of $\mathbb{Q}Q$ with $c_ic_j=0$ for $i\neq j$ and $c_1+\dots+c_k=1$, and let $M$ be a
   $Q$-lattice of rank $n$. Then each $c_iM=\{c_ix:x\in M\}$ is a $Q$-lattice of rank $\dim_{\mathbb{Q}}c_iM_{\mathbb{Q}}$, the sum of the
   subgroups $c_iM$ of $M_{\mathbb{Q}}$ is direct, and

   $$
     M\subseteq c_1M\oplus\dots\oplus c_kM\subseteq\frac1mM .
   $$
1. In the situation of (2) let $N$ be a $Q$-lattice and $f\colon M\to N$ a $Q$-map, and let
   $f_{\mathbb{Q}}=f\otimes\mathrm{id}_{\mathbb{Q}}$. Then $f_{\mathbb{Q}}(c_iM)\subseteq c_iN$ for every $i$. If $F\colon M_{\mathbb{Q}}\to
   N_{\mathbb{Q}}$ is a $\mathbb{Q}$-linear bijection with $F(qv)=qF(v)$ for all $q$ and $v$, and
   $F(\mathbb{Z}_{(\ell)}M)=\mathbb{Z}_{(\ell)}N$ for a prime $\ell$, then $F(\mathbb{Z}_{(\ell)}c_iM)=\mathbb{Z}_{(\ell)}c_iN$ for every
   $i$, where $\mathbb{Z}_{(\ell)}c_iM=\{x/k:x\in c_iM,\ k\geq1,\ \ell\nmid k\}\subseteq M_{\mathbb{Q}}$, and in the same way for $N$. In
   particular, if $M$ and $N$ are isomorphic, or locally isomorphic, then so are $c_iM$ and $c_iN$ for every $i$.
:::

:::{prf:proof}
(1) For $x\in\mathbb{Q}Q$ let $\lambda_x\colon\mathbb{Q}Q\to\mathbb{Q}Q$ be the map $y\mapsto xy$. For $h\in Q$ the map $\lambda_h$ permutes
the basis $Q$ of $\mathbb{Q}Q$, and $hg=g$ only for $h=1$; so in this basis $\operatorname{tr}\lambda_h$ is $m$ if $h=1$ and $0$ otherwise.
By linearity, $\operatorname{tr}\lambda_x=mx_1$ for $x=\sum_gx_gg$. Let $c=\sum_gc_gg$ and $g\in Q$. The coefficient of $1$ in $cg^{-1}$ is
$c_g$, so $mc_g=\operatorname{tr}\lambda_{cg^{-1}}$.

Let $V=c\,\mathbb{Q}Q$. The image of $\lambda_{cg^{-1}}=\lambda_{g^{-1}}\circ\lambda_c$ lies in $V$, so by
{prf:ref}`prop-trace-and-image-in-a-submodule`, over the field $\mathbb{Q}$, the trace of $\lambda_{cg^{-1}}$ is that of its restriction to
$V$. For $v=cy\in V$ we have $cg^{-1}v=g^{-1}c^2y=g^{-1}v$, so this restriction is the restriction of $\lambda_{g^{-1}}$ to $V$. The group
$\Lambda=V\cap\mathbb{Z}Q$ is a saturated subgroup of $\mathbb{Z}Q$ with $\mathbb{Q}\Lambda=V$ ({prf:ref}`lem-saturated-sublattices`(4),
with $L=\mathbb{Z}Q$ and $L_{\mathbb{Q}}=\mathbb{Q}Q$), so a basis of $\Lambda$ is a basis of $V$ ({prf:ref}`lem-saturated-sublattices`(1)).
The map $\lambda_{g^{-1}}$ maps $\mathbb{Z}Q$ into itself and $V$ into $V$, since $g^{-1}cy=cg^{-1}y$; so it maps $\Lambda$ into $\Lambda$,
and its matrix in a basis of $\Lambda$ is integral. Hence $mc_g=\operatorname{tr}\bigl(\lambda_{g^{-1}}|_V\bigr)\in\mathbb{Z}$ for every
$g$.

(2) By (1) the element $mc_i$ lies in $\mathbb{Z}Q$, so it maps $M$ into $M$, and $c_iM=\frac1m(mc_i)M\subseteq\frac1mM$. Since $c_i$ is
central, $qc_ix=c_iqx$, so $c_iM$ is invariant under $Q$. It is a subgroup of the free abelian group $\frac1mM\cong M$ of rank $n$, so it is
free of finite rank ({prf:ref}`lem-subgroups-free-abelian-group`(1)). A basis of $c_iM$ is linearly independent over $\mathbb{Q}$, as one
sees by clearing denominators, and it spans $\mathbb{Q}c_iM=c_iM_{\mathbb{Q}}$; so $c_iM$ is a $Q$-lattice of rank
$\dim_{\mathbb{Q}}c_iM_{\mathbb{Q}}$. The $\mathbb{Q}$-linear map from $(c_iM)_{\mathbb{Q}}$ to $M_{\mathbb{Q}}$ that takes $b\otimes1$ to
$b$, for the elements $b$ of a basis of $c_iM$, is therefore a bijection onto $c_iM_{\mathbb{Q}}$, and it takes $x\otimes1$ to $x$ for every
$x\in c_iM$; we identify $(c_iM)_{\mathbb{Q}}$ with $c_iM_{\mathbb{Q}}$ by it. If $\sum_iy_i=0$ with $y_i\in c_iM_{\mathbb{Q}}$, then
$c_jy_i=0$ for $i\neq j$ and $c_jy_j=y_j$, since $c_jc_i=0$ and $c_j^2=c_j$; multiplying by $c_j$ gives $y_j=0$. So the sum is direct. Every
$x\in M$ is $1x=\sum_ic_ix$, and each $c_iM$ lies in $\frac1mM$.

(3) The map $f_{\mathbb{Q}}$ is $\mathbb{Q}$-linear and satisfies $f_{\mathbb{Q}}(qv)=qf_{\mathbb{Q}}(v)$
({prf:ref}`prop-tensor-product-of-maps`), so $f_{\mathbb{Q}}(xv)=xf_{\mathbb{Q}}(v)$ for $x\in\mathbb{Q}Q$. Hence
$f_{\mathbb{Q}}(c_ix)=c_if(x)\in c_iN$ for $x\in M$. In the same way $F(c_iv)=c_iF(v)$, and since
$\mathbb{Z}_{(\ell)}c_iM=c_i\mathbb{Z}_{(\ell)}M$, we get
$F(\mathbb{Z}_{(\ell)}c_iM)=c_iF(\mathbb{Z}_{(\ell)}M)=c_i\mathbb{Z}_{(\ell)}N=\mathbb{Z}_{(\ell)}c_iN$. Since $F$ and $F^{-1}$ commute with
$c_i$, the map $F$ restricts to a bijection from $c_iM_{\mathbb{Q}}$ onto $c_iN_{\mathbb{Q}}$, which by the identification of (2) are
$(c_iM)_{\mathbb{Q}}$ and $(c_iN)_{\mathbb{Q}}$. So $c_iM$ and $c_iN$ are locally isomorphic if $M$ and $N$ are. If $f$ is an isomorphism,
then $f_{\mathbb{Q}}$ maps $c_iM$ onto $c_iN$, by the same argument for $f^{-1}$.
:::

Families as in (2) exist: compare {prf:ref}`thm-maschke` and {prf:ref}`thm-wedderburn-artin`, by which $\mathbb{Q}Q$ is a product of simple
algebras; the identities of the factors are central idempotents with the properties of (2). For the example at the beginning of the page,
one can take $c_1=\frac12(1+t)$ and $c_2=\frac12(1-t)$, and $c_1\mathbb{Z}^2\oplus
c_2\mathbb{Z}^2=\mathbb{Z}(\frac12,\frac12)\oplus\mathbb{Z}(\frac12,-\frac12)$ contains $\mathbb{Z}^2$ with index $2$.

:::{prf:example} Locally isomorphic lattices that are not isomorphic
:label: ex-locally-isomorphic-lattices

Let $Q$ be the cyclic group of order $23$ with a generator $t$, let $\zeta=e^{2\pi i/23}$, and let $M=\mathbb{Z}[\zeta]\subseteq\mathbb{C}$,
with the action $tx=\zeta x$. Let

$$
R=\{1,2,3,4,6,8,9,12,13,16,18\},\qquad\omega=1+\sum_{a\in R}\zeta^a,\qquad N=2M+\omega M .
$$

Then $M$ and $N$ are $Q$-lattices of rank $22$ that are locally isomorphic but not isomorphic.
:::

:::{prf:proof}
*The lattices.* By {prf:ref}`thm-littlewood-cyclotomic-polynomials`, $x^{23}-1=(x-1)\Phi_{23}$ with $\Phi_{23}$ irreducible over
$\mathbb{Q}$, so $\Phi_{23}=1+x+\dots+x^{22}$. The numbers $\zeta^k$ with $1\leq k\leq22$ are roots of $\Phi_{23}$, since $\zeta^k\neq1$ and
$(\zeta^k)^{23}=1$. By {prf:ref}`prop-minimal-polynomial`(2) the polynomial $\Phi_{23}$ is the minimal polynomial of $\zeta$, and by
{prf:ref}`thm-simple-algebraic-extension`(1) the numbers $1,\zeta,\dots,\zeta^{21}$ form a basis of $\mathbb{Q}(\zeta)$ over $\mathbb{Q}$.
Since $\zeta^{23}=1$ and $\zeta^{22}=-(1+\zeta+\dots+\zeta^{21})$, they span $M$ over $\mathbb{Z}$. So $M$ is free of rank $22$.
Multiplication by $\zeta$ is an automorphism of $M$, with the inverse given by $\zeta^{22}$, so $M$ is a $Q$-lattice. The elements
$\zeta^k\otimes1$ with $0\leq k\leq21$ form a basis of $M_{\mathbb{Q}}$ ({prf:ref}`def-lattice-over-finite-group`(5)), and we identify
$M_{\mathbb{Q}}$ with $\mathbb{Q}(\zeta)$ by the $\mathbb{Q}$-linear bijection that takes $\zeta^k\otimes1$ to $\zeta^k$. It takes
$x\otimes1$ to $x$ for every $x\in M$, since both sides are additive in $x$ and agree on a basis of $M$. So $\mathbb{Z}_{(\ell)}M$ becomes
$\{x/k:x\in M,\ \ell\nmid k\}$, and $t$, which takes $x\otimes1$ to $\zeta x\otimes1$, acts by multiplication by $\zeta$, as both maps are
$\mathbb{Q}$-linear and the elements $x\otimes1$ span $M_{\mathbb{Q}}$. The numbers $\zeta,\zeta^2,\dots,\zeta^{22}$ also form a basis of
$M$, since multiplication by $\zeta$ is an automorphism of $M$.

*Squares modulo $23$.* The set $R$ consists of the residues of $1^2,2^2,\dots,11^2$ modulo $23$. It is the image of the homomorphism
$x\mapsto x^2$ of the group $(\mathbb{Z}/23\mathbb{Z})^\times$ of order $22$, whose kernel is $\{1,-1\}$; so $R$ is a subgroup of index $2$.
Let $R'$ be its complement in $\{1,\dots,22\}$. Then $aR=R$ and $aR'=R'$ for $a\in R$, and $aR=R'$ and $aR'=R$ for $a\in R'$, where products
are taken modulo $23$. The residue $22=-1$ lies in $R'$.

*The number $\omega$.* Let $\eta=\sum_{a\in R}\zeta^a$ and $\eta'=\sum_{b\in R'}\zeta^b$. Then $\eta+\eta'=\sum_{k=1}^{22}\zeta^k=-1$. For a
residue $u$ let $n(u)$ be the number of pairs $(a,b)\in R\times R'$ with $a+b\equiv u$. Since $-a\in R'$ for $a\in R$, we have $n(0)=11$.
For $r\in R$ the map $(a,b)\mapsto(ra,rb)$, and for $r\in R'$ the map $(a,b)\mapsto(rb,ra)$, is a bijection of $R\times R'$ that multiplies
$a+b$ by $r$; so $n(ru)=n(u)$, and $n$ is constant on the $22$ nonzero residues. As there are $121$ pairs, this constant is $(121-11)/22=5$.
Hence

$$
\eta\eta'=\sum_{u}n(u)\zeta^u=11+5\sum_{k=1}^{22}\zeta^k=6 .
$$

Since $\omega=1+\eta=-\eta'$ and $1-\omega=-\eta$, we get $\omega(1-\omega)=\eta\eta'=6$, that is, $\omega^2=\omega-6$; hence also
$\omega^3=\omega^2-6\omega=-5\omega-6$. The numbers $\omega$ and $1-\omega$ lie in $M$.

*$N$ is a $Q$-lattice.* The group $N$ is a subgroup of $M$ with $\zeta N\subseteq N$ and $2M\subseteq N$. So $[M:N]$ is finite, and $N$ is
free of rank $22$ ({prf:ref}`lem-subgroups-free-abelian-group`(1) and (2)); it is a $Q$-lattice. Since $2M\subseteq N$, we have
$\mathbb{Q}N=\mathbb{Q}(\zeta)$, so a basis of $N$ is a basis of $\mathbb{Q}(\zeta)$ ({prf:ref}`lem-saturated-sublattices`(1), with $L=M$),
and we identify $N_{\mathbb{Q}}$ with $\mathbb{Q}(\zeta)$ as for $M$, by the $\mathbb{Q}$-linear bijection that takes $b\otimes1$ to $b$ for
the elements $b$ of a basis of $N$.

*Local isomorphism.* Let $\beta\in M$ with $\beta\neq0$ and $\beta M\subseteq N$, let $k\geq1$ be an integer with $kN\subseteq\beta M$, and
let $\ell$ be a prime that does not divide $k$. Let $F\colon\mathbb{Q}(\zeta)\to\mathbb{Q}(\zeta)$ be multiplication by $\beta$. It is
$\mathbb{Q}$-linear and bijective, it commutes with multiplication by $\zeta$, and $F$ maps $\mathbb{Z}_{(\ell)}M$ onto $\{y/k':y\in\beta
M,\ \ell\nmid k'\}$, which lies in $\mathbb{Z}_{(\ell)}N$. Conversely, every $x/k'$ with $x\in N$ and $\ell\nmid k'$ is equal to
$(kx)/(kk')$ with $kx\in\beta M$ and $\ell\nmid kk'$. Hence $F(\mathbb{Z}_{(\ell)}M)=\mathbb{Z}_{(\ell)}N$. For $\beta=2$ we can take $k=2$,
since $N\subseteq M$; this settles all odd primes $\ell$. The number $\omega$ is not $0$, since $\omega(1-\omega)=6$, and $3N=6M+3\omega
M=\omega(1-\omega)M+3\omega M\subseteq\omega M$; so for $\beta=\omega$ we can take $k=3$, which settles $\ell=2$. So $M$ and $N$ are locally
isomorphic.

*$N$ is not of the form $\alpha M$.* Let $f\colon M\to N$ be an isomorphism of $\mathbb{Z}Q$-modules, and let $\alpha=f(1)$. Then
$f(\zeta^k)=f(t^k1)=\zeta^k\alpha$ for all $k$, so $f(x)=x\alpha$ for $x\in M$, and $N=\alpha M$ with $\alpha\neq0$. For subgroups $X,Y,Z$
of $\mathbb{C}$ let $XYZ$ be the subgroup generated by the products $xyz$ with $x\in X$, $y\in Y$, $z\in Z$. As $M$ is a ring with $1$, we
have $(\alpha M)(\alpha M)(\alpha M)=\alpha^3M$. On the other hand, a product of three elements of $N=2M+\omega M$ is a sum of elements of
$8M$, $4\omega M$, $2\omega^2M$, and $\omega^3M$, and conversely $8x=2\cdot2\cdot(2x)$, $4\omega x=2\cdot2\cdot(\omega x)$,
$2\omega^2x=2\cdot\omega\cdot(\omega x)$, and $\omega^3x=\omega\cdot\omega\cdot(\omega x)$ for $x\in M$ are such products. So
$NNN=8M+4\omega M+2\omega^2M+\omega^3M$. With $\omega^2=\omega-6$ one checks

$$
\begin{aligned}
8&=(\omega-2)(-1-\omega),&4\omega&=(\omega-2)(3-\omega),\\
2\omega^2&=(\omega-2)(\omega+3),&\omega^3&=(\omega-2)(2\omega-3),
\end{aligned}
$$

and $\omega-2=-4\cdot8-2\cdot(2\omega^2)-\omega^3$. The first four identities give $NNN\subseteq(\omega-2)M$, and the last one gives
$\omega-2\in NNN$, hence $(\omega-2)M\subseteq NNN$, since $NNN$ is closed under multiplication by $M$. So $\alpha^3M=(\omega-2)M$. There
are $u,u'\in M$ with $\alpha^3=(\omega-2)u$ and $\omega-2=\alpha^3u'$, and then $uu'=1$.

*Conjugates.* For $1\leq a\leq22$ the number $\zeta^a$ is a root of the minimal polynomial $\Phi_{23}$ of $\zeta$. By
{prf:ref}`prop-simple-extension-homomorphisms` there is a unique field homomorphism $\sigma_a\colon\mathbb{Q}(\zeta)\to\mathbb{C}$ with
$\sigma_a(\zeta)=\zeta^a$. Its image lies in $\mathbb{Q}(\zeta)$, and it is an injective $\mathbb{Q}$-linear map of this space of dimension
$22$ into itself, hence a bijection. By uniqueness, $\sigma_a\sigma_b=\sigma_{ab}$, where $ab$ is taken modulo $23$. The map $\sigma_a$
takes $\zeta^k$ to $\zeta^{ak}$, so it permutes the basis $\zeta,\dots,\zeta^{22}$ of $M$. An element $y=\sum_{k=1}^{22}g_k\zeta^k$ of $M$,
with $g_k\in\mathbb{Z}$, therefore satisfies $\sigma_b(y)=y$ for all $b\in R$ if and only if $g_{bk}=g_k$ for all $b\in R$ and all $k$, that
is, if and only if $k\mapsto g_k$ is constant on $R$ and on $R'$; in this case
$y\in\mathbb{Z}\eta+\mathbb{Z}\eta'=\mathbb{Z}+\mathbb{Z}\omega$. Moreover $\sigma_a(\eta)=\eta$ for $a\in R$ and $\sigma_a(\eta)=\eta'$ for
$a\in R'$, so $\sigma_a(\omega)=\omega$ for $a\in R$ and $\sigma_a(\omega)=1-\omega$ for $a\in R'$.

For $y\in M$ let $\pi(y)=\prod_{a\in R}\sigma_a(y)\in M$. For $b\in R$ we have $\sigma_b(\pi(y))=\prod_{a\in R}\sigma_{ba}(y)=\pi(y)$,
because $bR=R$; so $\pi(y)\in\mathbb{Z}+\mathbb{Z}\omega$. The map $\pi$ is multiplicative, and $\pi(\omega-2)=(\omega-2)^{11}$.

*The quadratic subfield.* Since $\omega^2=\omega-6$, the set $\mathbb{Z}+\mathbb{Z}\omega$ is a ring and $\mathbb{Q}+\mathbb{Q}\omega$ is
closed under multiplication. For $z\in\mathbb{Q}(\zeta)$ let $\bar z=\sigma_{22}(z)$. Since $22\in R'$, we have
$\overline{x+y\omega}=x+y(1-\omega)$ for $x,y\in\mathbb{Q}$, so $z\mapsto\bar z$ maps $\mathbb{Q}+\mathbb{Q}\omega$ into itself. Let
$\nu(z)=z\bar z$ for $z\in\mathbb{Q}+\mathbb{Q}\omega$. Since $\sigma_{22}$ is a field homomorphism, $\nu$ is multiplicative, and for
$x,y\in\mathbb{Q}$, using $\omega(1-\omega)=6$,

$$
\nu(x+y\omega)=x^2+xy+6y^2=\tfrac14\bigl((2x+y)^2+23y^2\bigr).
$$

So $\nu(z)>0$ for $z\neq0$, and $\mathbb{Q}+\mathbb{Q}\omega$ is a field, with $z^{-1}=\bar z/\nu(z)$. If $z=x+y\omega$ with
$x,y\in\mathbb{Z}$ has an inverse in $\mathbb{Z}+\mathbb{Z}\omega$, then $\nu(z)\nu(z^{-1})=1$ with nonnegative integers $\nu(z)$ and
$\nu(z^{-1})$; so $\nu(z)=1$, which forces $y=0$ and $x=\pm1$. Thus $\pm1$ are the only invertible elements of
$\mathbb{Z}+\mathbb{Z}\omega$.

*The contradiction.* Let $\gamma=\pi(\alpha)$, which is not $0$. Since $\pi(u)\pi(u')=\pi(1)=1$ with
$\pi(u),\pi(u')\in\mathbb{Z}+\mathbb{Z}\omega$, we have $\pi(u)=e$ with $e\in\{1,-1\}$. Hence
$\gamma^3=\pi(\alpha^3)=\pi(\omega-2)\pi(u)=e(\omega-2)^{11}$. The element $\varepsilon=e(\omega-2)^4/\gamma$ of the field
$\mathbb{Q}+\mathbb{Q}\omega$ satisfies $\varepsilon^3=e^3(\omega-2)^{12}/\bigl(e(\omega-2)^{11}\bigr)=\omega-2$. So
$\nu(\varepsilon)^3=\nu(\omega-2)=4-2+6=8$, and since $\nu(\varepsilon)$ is rational, $\nu(\varepsilon)=2$. If $\varepsilon=x+y\omega$, then
$\theta=\varepsilon+\bar\varepsilon=2x+y$ is rational, and

$$
\theta^3-6\theta=\theta^3-3\nu(\varepsilon)\theta=\varepsilon^3+\bar\varepsilon^3=(\omega-2)+(1-\omega-2)=-3 .
$$

Write $\theta=p/q$ with coprime integers $p$ and $q\geq1$. Then $p^3-6pq^2+3q^3=0$, so $q$ divides $p^3$ and $q=1$, and then $p$ divides
$3$. But $\theta^3-6\theta+3$ takes the values $-2$, $8$, $12$, and $-6$ at $\theta=1,-1,3,-3$. This contradiction shows that $M$ and $N$
are not isomorphic.
:::

The same computation in the ring $\mathbb{Z}+\mathbb{Z}\omega$ shows that the cube of the ideal generated by $2$ and $\omega$ is principal;
compare {prf:ref}`ex-class-numbers`(3), where the class number of $\mathbb{Q}(\sqrt{-23})$ is found to be $3$. The proof above shows that
this ideal does not become principal in $\mathbb{Z}[\zeta]$: the lattice $N$ is the ideal of $\mathbb{Z}[\zeta]$ that it generates.

% history

According to the account of Hofmann (p. 53 of {cite}`Hofmann2016`), the finiteness theorem goes back to a memoir of Jordan of 1880, who used
reduced forms to prove a finiteness theorem for the classes of quadratic forms under integral changes of variables; this theorem implies the
case of the group ring $\mathbb{Z}G$ of a finite group $G$. By the same account, Bieberbach streamlined the proof for $\mathbb{Z}G$, still
with quadratic forms and motivated by the work on space groups; Speiser proved the cases of cyclic groups and of absolutely irreducible
representations without quadratic forms; and Zassenhaus proved the whole theorem for $\mathbb{Z}G$ in this way and extended it to group
rings over orders in algebraic number fields {cite:p}`Zassenhaus1938`, (p. 53 of {cite}`Hofmann2016`).

The general form, for lattices over orders in semisimple algebras over global fields, is due to Swan and Evans, again by the account of
Hofmann (p. 53 of {cite}`Hofmann2016`). Reiner's book on maximal orders, which first appeared in 1975, proves it as Theorem 26.4 and follows
their treatment (p. 224 and Theorem 26.4, p. 228 of {cite}`Reiner2003`). The book is also the source used here for lattices over orders, for
pure sublattices and their correspondence with subspaces, as in {prf:ref}`lem-saturated-sublattices` (pp. 44–45 and 129 of
{cite}`Reiner2003`), for extensions of modules and their equivalence (Section 2d, pp. 18–20 of {cite}`Reiner2003`), and for local
isomorphism: two lattices over an order that are locally isomorphic are said there to be in the same genus (Section 27, p. 232 of
{cite}`Reiner2003`).

Gaschütz gave a proof for $\mathbb{Z}G$ by Schur's lemma and Minkowski's theorem on linear forms, with an explicit bound for the index in
the case of an irreducible representation {cite:p}`Gaschutz2006`, (p. 53 of {cite}`Hofmann2016`). Hofmann generalised this approach to group
rings over Dedekind domains whose field of fractions is a global field; for number fields and irreducible representations he gives an
explicit constant (Theorem 10.8, p. 55 of {cite}`Hofmann2016`), and the averaging of {prf:ref}`prop-averaging-lattices`(1) is one of his
lemmas (Lemma 10.3, p. 54 of {cite}`Hofmann2016`). Marseglia gave an algorithm that computes representatives of the isomorphism classes of
the lattices of full rank in a given module over a commutative order in a product of number fields, and he describes one of its steps as an
effective version of the theorem for commutative orders (Main Theorem 1, p. 2, Theorem 3.2, p. 6, and Remark 3.3, p. 7 of
{cite}`Marseglia2025`).

The algorithmic and quantitative results of this page are taken from a preprint of Lupini on epimorphisms onto finitely generated virtually
abelian groups {cite:p}`LupiniEpimorphism2026`, which has not been refereed: the computation of the cohomology groups in
{prf:ref}`prop-cohomology-lattice-computable` (Lemma 3.1, p. 11 of {cite}`LupiniEpimorphism2026`), with the bound $m^{mn}$ (Section 11, p.
71 of {cite}`LupiniEpimorphism2026`); {prf:ref}`lem-congruent-maps-cohomology` in degree $2$ (Lemma 4.1, p. 14 of
{cite}`LupiniEpimorphism2026`); {prf:ref}`prop-extensions-of-lattices` (Lemma 3.2, p. 11 of {cite}`LupiniEpimorphism2026`); the algorithm of
{prf:ref}`thm-jordan-zassenhaus`(1), with the argument of {prf:ref}`lem-short-vector-sublattice` (Lemma 3.3 and its proof, pp. 12–13 of
{cite}`LupiniEpimorphism2026`); {prf:ref}`prop-small-lattice-models`, with bounds for the number of binary digits (Lemma 11.2, p. 41 of
{cite}`LupiniEpimorphism2026`); items (1) and (2) of {prf:ref}`prop-lattice-rational-components` (proof of Theorem 11.4, pp. 42–43 of
{cite}`LupiniEpimorphism2026`); and {prf:ref}`ex-locally-isomorphic-lattices` (p. 49 of {cite}`LupiniEpimorphism2026`). The statements are
proved here in full. The explicit constants of {prf:ref}`prop-small-lattice-models`, the bound $m^{n(m-1)}$, the factor $1/I$ in the
coordinate bound of {prf:ref}`lem-short-vector-sublattice`(3), the proof of {prf:ref}`prop-lattice-rational-components`(1) by traces, and
the elementary proof that the lattices of {prf:ref}`ex-locally-isomorphic-lattices` are not isomorphic are given here in place of the
arguments of the preprint.

% formalisation-note

In Lean, Mathlib proves in `Mathlib/RepresentationTheory/Maschke.lean`, by Kim Morrison, that the sum over a finite group of the conjugates
of a linear map between representations over a commutative ring is equivariant, and that the conjugates of a retraction of an equivariant
map are again retractions; this is the first part of {prf:ref}`prop-averaging-lattices`. Saturated subgroups, and the fact that the kernel
of a homomorphism into a torsion-free group is saturated, are in `Mathlib/GroupTheory/Subgroup/Saturated.lean`, by Johan Commelin. The
isotypic components of a module, and for semisimple modules their independence and the fact that they span the module, are in
`Mathlib/RingTheory/SimpleModule/Isotypic.lean` by Junyan Xu; they are related to the decomposition of
{prf:ref}`prop-lattice-rational-components` over $\mathbb{Q}$, but central idempotents and lattices are not treated there. Tau Ceti contains
steps of the classical proof of the Jordan–Zassenhaus theorem: the reduction from an order to an overorder in
`TauCeti/RingTheory/IntegralOrder/Lattice.lean`, the finiteness of the number of classes of modules of bounded dimension over a semisimple
algebra in `TauCeti/RingTheory/Semisimple/BoundedDimension.lean`, and in `TauCeti/RepresentationTheory/Lattice.lean` an injective
intertwining map with finite cokernel between two lattices with equivalent rational representations; these files are by the Tau Ceti
contributors. The Jordan–Zassenhaus theorem itself, the algorithms, the bounds, the cohomology of lattices, and the example are not covered
by the linked declarations.
