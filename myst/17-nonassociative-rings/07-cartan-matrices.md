(sec-cartan-matrices-root-systems)=
# Cartan matrices and irreducible root systems

The Cartan matrix of a root system is the matrix of the integers that describe how the reflections
of the simple roots act on the simple roots. Although it is a small amount of data, it determines
a reduced root system up to isomorphism, so that questions on reduced root systems become
questions on matrices. If $\alpha_1,\dots,\alpha_n$ are the simple roots, then the entries of the
Cartan matrix are the numbers $\langle\alpha_i,\alpha_j^\vee\rangle$. For example, the vertices of
a regular hexagon form a root system with two simple roots at the angle $\frac{2\pi}{3}$, and the
Cartan matrix is
$$
A=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
$$

The Cartan matrix also shows how a root system decomposes. Every root system is, in exactly one
way, a union of mutually orthogonal irreducible root systems. A non-empty root system is
irreducible if and only if the graph whose edges join the pairs of simple roots with a non-zero
Cartan integer is connected. For an irreducible root system the symmetric bilinear form that is
invariant under the Weyl group is unique up to a factor, and a reduced irreducible root system
contains roots of at most two lengths.

This page contains the following statements.

* {prf:ref}`def-root-system-cartan-matrix` and {prf:ref}`prop-root-system-cartan-matrix`: Cartan matrices, Dynkin diagrams, and their properties.
* {prf:ref}`thm-cartan-matrix-determines-root-system`: a reduced root system is determined by its Cartan matrix, and the automorphisms of a root system.
* {prf:ref}`def-irreducible-root-system`, {prf:ref}`thm-root-system-decomposition`, and {prf:ref}`prop-irreducible-root-system-criteria`: irreducible root systems, the decomposition into irreducible components, and criteria for irreducibility.
* {prf:ref}`prop-invariant-forms-irreducible` and {prf:ref}`thm-root-lengths`: invariant bilinear forms, and the lengths of roots.
* {prf:ref}`ex-rank-two-root-systems`: the reduced root systems of rank $2$.
* {prf:ref}`ex-classical-cartan-matrices`: the Cartan matrices of the classical root systems.

**Conventions.** $K$ is a field of characteristic $0$, and $\Phi$ is a root system in a vector space $V$ over $K$ ({prf:ref}`def-root-system`) with the Weyl group $W$. The form $B_\Phi$ is the canonical bilinear form of {prf:ref}`thm-root-system-canonical-form`, and $V_{\mathbb{Q}}$ is the set of the linear combinations of roots with
rational coefficients. We use that $B_\Phi(\alpha,\alpha)>0$ and $\langle x,\alpha^\vee\rangle=2B_\Phi(x,\alpha)/B_\Phi(\alpha,\alpha)$ for $x\in V$ and $\alpha\in\Phi$. In particular $\langle\alpha,\beta^\vee\rangle=0$ if and only if $\langle\beta,\alpha^\vee\rangle=0$ for roots $\alpha$ and $\beta$, and in this case the roots are called *orthogonal*. Bases are those of
{prf:ref}`def-root-system-base`.

## The Cartan matrix

:::{prf:definition} Cartan matrices and Dynkin diagrams
:label: def-root-system-cartan-matrix

Let $\Delta$ be a base of a root system $\Phi$. The *Cartan matrix* of $\Phi$ with respect to $\Delta$ is the matrix $(\langle\alpha,\beta^\vee\rangle)_{\alpha,\beta\in\Delta}$. If $\Delta=\{\alpha_1,\dots,\alpha_n\}$, then we write it as $(a_{ij})$ with $a_{ij}=\langle\alpha_i,\alpha_j^\vee\rangle$. The *Dynkin diagram* of $\Phi$ with
respect to $\Delta$ has the elements of $\Delta$ as its vertices. Two different vertices $\alpha$ and $\beta$ are joined by $\langle\alpha,\beta^\vee\rangle\langle\beta,\alpha^\vee\rangle$ edges. If this number is greater than $1$, then an arrow on the edges points to $\beta$ in the case $\langle\beta,\alpha^\vee\rangle=-1$, that is, to the shorter of the two roots.
:::

The arrow is well defined, because by {prf:ref}`thm-two-roots` the product of the two integers is $0$, $1$, $2$, or $3$, and because $B_\Phi(\beta,\beta)/B_\Phi(\alpha,\alpha)=\langle\beta,\alpha^\vee\rangle/\langle\alpha,\beta^\vee\rangle$. So the Dynkin diagram and the Cartan matrix determine each other. With the other usual convention the Cartan matrix is the transpose of this one.

:::{prf:proposition} Properties of the Cartan matrix
:label: prop-root-system-cartan-matrix

Let $(a_{ij})$ be the Cartan matrix of a root system $\Phi$ with respect to the base $\{\alpha_1,\dots,\alpha_n\}$.

1. We have $a_{ii}=2$. For $i\neq j$ the number $a_{ij}$ is one of $0$, $-1$, $-2$, and $-3$, we have $a_{ij}a_{ji}\in\{0,1,2,3\}$, and $a_{ij}=0$ if and only if $a_{ji}=0$.
1. Let $d_j=\frac12B_\Phi(\alpha_j,\alpha_j)$. The matrix $(a_{ij}d_j)$ is symmetric, rational, and positive definite, and $\det(a_{ij})>0$.
1. The Cartan matrices of $\Phi$ with respect to two bases differ only by the same permutation of the rows and of the columns. The same holds for the Cartan matrices of two isomorphic root systems.

:::

:::{prf:proof}
(1) This follows from {prf:ref}`prop-simple-roots`(1) and {prf:ref}`thm-two-roots`(1).

(2) We have $a_{ij}d_j=B_\Phi(\alpha_i,\alpha_j)$. So the matrix is that of the restriction of $B_\Phi$ to $V_{\mathbb{Q}}$ with respect to a basis, and it is positive definite by {prf:ref}`thm-root-system-canonical-form`(2). The determinant of a positive definite real symmetric matrix is positive, since it is the product of the eigenvalues. It is $\det(a_{ij})\cdot d_1\cdots d_n$ with
$d_j>0$.

(3) By {prf:ref}`prop-root-system-coroots`(1) an isomorphism $g$ from $\Phi$ to $\Phi'$ takes the base $\Delta$ to a base $g(\Delta)$ of $\Phi'$ with $\langle g(\alpha),g(\beta)^\vee\rangle=\langle\alpha,\beta^\vee\rangle$. For two bases $\Delta$ and $\Delta'$ of $\Phi$, {prf:ref}`thm-weyl-group-simple-reflections`(3) gives $w\in W$ with
$w(\Delta)=\Delta'$.
:::

:::{prf:theorem} The Cartan matrix determines the root system
:label: thm-cartan-matrix-determines-root-system

Let $\Phi$ and $\Phi'$ be reduced root systems in vector spaces $V$ and $V'$ over $K$, and let $\Delta$ and $\Delta'$ be bases of them.

1. Let $\varphi\colon\Delta\to\Delta'$ be a bijection with $\langle\varphi(\alpha),\varphi(\beta)^\vee\rangle=\langle\alpha,\beta^\vee\rangle$ for all $\alpha,\beta\in\Delta$. The linear map $f\colon V\to V'$ that extends $\varphi$ is an isomorphism from $\Phi$ to $\Phi'$.
1. $\Phi$ and $\Phi'$ are isomorphic if and only if their Cartan matrices are equal for suitable numberings of $\Delta$ and $\Delta'$.
1. Let $E$ be the group of all $g\in\operatorname{Aut}(\Phi)$ with $g(\Delta)=\Delta$. Restriction to $\Delta$ is an isomorphism from $E$ to the group of all permutations of $\Delta$ that preserve the Cartan matrix. The group $\operatorname{Aut}(\Phi)$ is the semidirect product of its normal subgroup $W$ and of $E$.

:::

:::{prf:proof}
(1) The map $f$ exists and is an isomorphism of vector spaces by {prf:ref}`prop-linear-maps-on-a-basis`, because $\Delta$ and $\Delta'$ are bases of $V$ and $V'$. For $\alpha,\beta\in\Delta$ we have
$$
f(s_\alpha(\beta))=\varphi(\beta)-\langle\beta,\alpha^\vee\rangle\varphi(\alpha)=\varphi(\beta)-\langle\varphi(\beta),\varphi(\alpha)^\vee\rangle\varphi(\alpha)=s_{\varphi(\alpha)}(f(\beta)).
$$
So $f\circ s_\alpha\circ f^{-1}=s_{\varphi(\alpha)}$ for all $\alpha\in\Delta$. By {prf:ref}`thm-weyl-group-simple-reflections`(1) the group $f\circ W\circ f^{-1}$ is the Weyl group $W'$ of $\Phi'$. Since $\Phi$ is reduced, all its roots are indivisible. So by part (2) of the same theorem every root of $\Phi$ is $w(\alpha)$ with $w\in W$ and $\alpha\in\Delta$, and the same holds for $\Phi'$. So
$f(\Phi)=\Phi'$.

(2) This follows from (1) and {prf:ref}`prop-root-system-cartan-matrix`(3).

(3) The first claim follows from (1) with $\Phi'=\Phi$ and $\Delta'=\Delta$, and from the fact that a linear map is determined by its values on $\Delta$. By {prf:ref}`prop-root-system-weyl-group` the subgroup $W$ is normal. By {prf:ref}`cor-weyl-group-simply-transitive`(1) we have $W\cap E=\{1\}$. For $g\in\operatorname{Aut}(\Phi)$ the set $g(\Delta)$ is a base, so there is $w\in W$ with
$w(g(\Delta))=\Delta$. Hence $g=w^{-1}(wg)\in WE$.
:::

The theorem is not true without the assumption that the root systems are reduced. A root system and the set of its indivisible roots have the same bases by {prf:ref}`prop-indivisible-roots`, and hence the same Cartan matrix. For example, the root systems $A_1$ and $BC_1$ have the Cartan matrix $(2)$, and they are not isomorphic, because they have two and four elements.

## Irreducible root systems

:::{prf:definition} Irreducible root systems and direct sums
:label: def-irreducible-root-system

A root system $\Phi$ is *irreducible* if it is not empty and is not the union of two disjoint non-empty subsets $\Phi_1$ and $\Phi_2$ with $\langle\alpha,\beta^\vee\rangle=0$ for all $\alpha\in\Phi_1$ and $\beta\in\Phi_2$. Let $\Phi_i$ be a root system in $V_i$ for $i=1,\dots,r$. The *direct sum* of $\Phi_1,\dots,\Phi_r$ is the union of these sets in the vector space
$V_1\oplus\dots\oplus V_r$.
:::

The direct sum is a root system. The coroot of $\alpha\in\Phi_i$ is the form that is equal to $\alpha^\vee$ on $V_i$ and to $0$ on the other summands. Its reflection acts on $V_i$ as before, and it is the identity on the other summands.

:::{prf:theorem} Decomposition into irreducible root systems
:label: thm-root-system-decomposition

Let $\Phi$ be a root system in $V$. Consider the graph with the vertex set $\Phi$ in which two different roots $\alpha$ and $\beta$ are joined by an edge if $\langle\alpha,\beta^\vee\rangle\neq0$. Let $\Phi_1,\dots,\Phi_r$ be its connected components, and let $V_i$ be the subspace that is spanned by $\Phi_i$.

1. $V$ is the direct sum of $V_1,\dots,V_r$. Each $\Phi_i$ is an irreducible root system in $V_i$, and $\Phi$ is the direct sum of $\Phi_1,\dots,\Phi_r$. In particular $\Phi$ is irreducible if and only if the graph is connected and not empty.
1. Let $V$ be the direct sum of subspaces $U_1,\dots,U_n$ with $\Phi\subseteq U_1\cup\dots\cup U_n$. Every $U_j$ is the sum of some of the subspaces $V_i$. So the decomposition into irreducible root systems is unique.
1. Restriction to the subspaces, $w\mapsto(w|_{V_1},\dots,w|_{V_r})$, is an isomorphism from $W(\Phi)$ to $W(\Phi_1)\times\dots\times W(\Phi_r)$.
1. If $\Delta$ is a base of $\Phi$, then $\Delta\cap\Phi_i$ is a base of $\Phi_i$ for every $i$. Conversely, if $\Delta_i$ is a base of $\Phi_i$ for every $i$, then $\Delta_1\cup\dots\cup\Delta_r$ is a base of $\Phi$.

:::

:::{prf:proof}
(1) If $\alpha\in\Phi_i$ and $\beta\in\Phi_j$ with $i\neq j$, then $\langle\alpha,\beta^\vee\rangle=0$, and $B_\Phi(\alpha,\beta)=0$. Let $V_{i,\mathbb{Q}}$ be the set of the linear combinations of the elements of $\Phi_i$ with rational coefficients. These subspaces of $V_{\mathbb{Q}}$ are orthogonal to each other for the positive definite form $B_\Phi$, and they span $V_{\mathbb{Q}}$. So $V_{\mathbb{Q}}$ is their direct sum. The union of bases of the
spaces $V_{i,\mathbb{Q}}$ is a basis of $V_{\mathbb{Q}}$, and by {prf:ref}`thm-root-system-canonical-form`(3) it is a basis of $V$. Hence $V$ is the direct sum of the subspaces $V_i$.

Let $\alpha,\beta\in\Phi_i$, and let $\gamma=s_\alpha(\beta)$. If $\langle\beta,\alpha^\vee\rangle=0$, then $\gamma=\beta\in\Phi_i$. Otherwise $\langle\gamma,\alpha^\vee\rangle=-\langle\beta,\alpha^\vee\rangle\neq0$, so $\gamma$ is equal to $\alpha$ or joined to it, and $\gamma\in\Phi_i$. So $\Phi_i$ is a root system in $V_i$, and the coroots are the restrictions of the
coroots for $\Phi$. The coroot of an element of $\Phi_i$ vanishes on $V_j$ for $j\neq i$. So $\Phi$ is the direct sum of the root systems $\Phi_i$. Since $\Phi_i$ is connected, it is not a union of two disjoint non-empty subsets as in {prf:ref}`def-irreducible-root-system`. If $r\geq2$, then $\Phi$ is such a union.

(2) Let $\alpha\in\Phi\cap U_j$ and $\beta\in\Phi\cap U_k$ with $j\neq k$. The root $s_\beta(\alpha)=\alpha-\langle\alpha,\beta^\vee\rangle\beta$ lies in one of the subspaces $U_1,\dots,U_n$, and this is only possible if $\langle\alpha,\beta^\vee\rangle=0$. So every connected component $\Phi_i$ is contained in one of these subspaces. Since $V$ is their direct sum and is spanned by $\Phi$, each $U_j$ is spanned by
$\Phi\cap U_j$, and hence it is the sum of the subspaces $V_i$ with $\Phi_i\subseteq U_j$.

(3) Let $\alpha\in\Phi_i$. The reflection $s_\alpha$ is the identity on $V_j$ for $j\neq i$, and its restriction to $V_i$ is the reflection of $\alpha$ for $\Phi_i$. So the map is defined, its image contains the generators of the product, and it is injective because $V$ is the sum of the subspaces $V_i$.

(4) Let $\Delta$ be a base of $\Phi$. Since every element of $\Delta$ lies in one of the summands $V_i$, the set $\Delta\cap\Phi_i=\Delta\cap V_i$ is a basis of $V_i$, and the coefficients of a root $\beta\in\Phi_i$ at the elements of $\Delta\setminus V_i$ are $0$. So $\Delta\cap\Phi_i$ is a base of $\Phi_i$. The converse is clear.
:::

The root systems $\Phi_i$ are the *irreducible components* of $\Phi$.

:::{prf:proposition} Criteria for irreducibility
:label: prop-irreducible-root-system-criteria

Let $\Phi$ be a non-empty root system in $V$ with a base $\Delta$. The following are equivalent.

1. $\Phi$ is irreducible.
1. If $U$ is a subspace of $V$ with $w(U)\subseteq U$ for all $w\in W$, then $U=0$ or $U=V$.
1. The Dynkin diagram of $\Phi$ is connected. That is, $\Delta$ is not the union of two disjoint non-empty subsets $\Delta_1$ and $\Delta_2$ with $\langle\alpha,\beta^\vee\rangle=0$ for all $\alpha\in\Delta_1$ and $\beta\in\Delta_2$.

:::

:::{prf:proof}
Suppose that (1) holds, and let $U$ be as in (2). Let $\alpha$ be a root that does not lie in $U$. For $x\in U$ we have $\langle x,\alpha^\vee\rangle\alpha=x-s_\alpha(x)\in U$, so $\langle x,\alpha^\vee\rangle=0$. Hence $\langle\beta,\alpha^\vee\rangle=0$ for all $\beta\in\Phi\cap U$ and $\alpha\in\Phi\setminus U$. By (1) one of these sets is empty. If $\Phi\subseteq U$, then
$U=V$. If $\Phi\cap U=\emptyset$, then all coroots vanish on $U$, and $U=0$ because the coroots span $V^*$ by {prf:ref}`thm-root-system-canonical-form`(4).

Suppose that (3) does not hold, and let $U$ be the subspace that is spanned by $\Delta_1$. Then $U\neq0$ and $U\neq V$. For $\alpha\in\Delta_1$ we have $s_\alpha(U)\subseteq U$, and for $\alpha\in\Delta_2$ the reflection $s_\alpha$ is the identity on $U$. Since $W$ is generated by the simple reflections ({prf:ref}`thm-weyl-group-simple-reflections`), $U$ is a counterexample to (2). So (2) implies (3).

Suppose that (1) does not hold, and let $\Phi=\Phi_1\cup\Phi_2$ as in {prf:ref}`def-irreducible-root-system`. If $\Delta\subseteq\Phi_1$, then a root $\beta\in\Phi_2$ satisfies $\langle\alpha,\beta^\vee\rangle=0$ for all elements $\alpha$ of the basis $\Delta$, so $\beta^\vee=0$, which is impossible. For the same reason $\Delta$ is not contained in $\Phi_2$. So the sets $\Delta\cap\Phi_1$ and
$\Delta\cap\Phi_2$ show that (3) does not hold. Hence (3) implies (1).
:::

:::{prf:proposition} Invariant bilinear forms
:label: prop-invariant-forms-irreducible

Let $\Phi$ be an irreducible root system in $V$, and let $B$ be a symmetric bilinear form on $V$ with $B(w(x),w(y))=B(x,y)$ for all $w\in W$ and $x,y\in V$. There is $c\in K$ with $B=cB_\Phi$.
:::

:::{prf:proof}
Let $\alpha\in\Phi$ and $c_\alpha=B(\alpha,\alpha)/B_\Phi(\alpha,\alpha)$. By {prf:ref}`prop-linear-reflections`(4), $2B(x,\alpha)=\langle x,\alpha^\vee\rangle B(\alpha,\alpha)$ for $x\in V$, and the same equation holds for $B_\Phi$. So $B(x,\alpha)=c_\alpha B_\Phi(x,\alpha)$. If $\alpha$ and $\beta$ are roots with $\langle\alpha,\beta^\vee\rangle\neq0$, then $B_\Phi(\alpha,\beta)\neq0$ and
$$
c_\alpha B_\Phi(\beta,\alpha)=B(\beta,\alpha)=B(\alpha,\beta)=c_\beta B_\Phi(\alpha,\beta).
$$
So $c_\alpha=c_\beta$. By {prf:ref}`thm-root-system-decomposition`(1) any two roots are connected by a path of such pairs. Hence all numbers $c_\alpha$ are equal to one number $c$, and $B=cB_\Phi$ because the roots span $V$.
:::

In particular, for an irreducible root system in a real vector space the scalar products that are invariant under $W$ are the positive multiples of $B_\Phi$. So the quotient of the lengths of two roots does not depend on the choice of the invariant scalar product.

:::{prf:theorem} Lengths of roots
:label: thm-root-lengths

Let $\Phi$ be an irreducible root system in $V$, and let $q(\alpha)=B_\Phi(\alpha,\alpha)$ for $\alpha\in\Phi$.

1. For $\alpha\in\Phi$ the roots $w(\alpha)$ with $w\in W$ span $V$. For every $\beta\in\Phi$ there is $w\in W$ with $\langle w(\alpha),\beta^\vee\rangle\neq0$.
1. Let $\alpha,\beta\in\Phi$. There is $w\in W$ with $w(\alpha)=\beta$ if and only if $q(\alpha)=q(\beta)$.
1. Let $\Phi$ be reduced. The function $q$ has at most two values on $\Phi$. If it has two values, then the quotient of the larger and the smaller one is $2$ or $3$.

:::

:::{prf:proof}
(1) The span of the roots $w(\alpha)$ is not $0$, and it is mapped to itself by $W$. So it is $V$ by {prf:ref}`prop-irreducible-root-system-criteria`. If $\langle w(\alpha),\beta^\vee\rangle$ were $0$ for all $w\in W$, then $\beta^\vee$ would be $0$.

(2) Since $B_\Phi$ is invariant, $q(w(\alpha))=q(\alpha)$. Conversely, let $q(\alpha)=q(\beta)$. By (1) we may replace $\alpha$ by $w(\alpha)$ for some $w\in W$ such that $\langle\alpha,\beta^\vee\rangle\neq0$. We may also replace $\alpha$ by $-\alpha=s_\alpha(\alpha)$, and so assume that $\langle\alpha,\beta^\vee\rangle>0$. If $\alpha$ and $\beta$ are proportional, then $\alpha=\beta$.
Otherwise $\langle\alpha,\beta^\vee\rangle=\langle\beta,\alpha^\vee\rangle$ because $q(\alpha)=q(\beta)$, and by {prf:ref}`thm-two-roots`(1) both numbers are $1$. Hence
$$
s_\alpha s_\beta s_\alpha(\beta)=s_\alpha s_\beta(\beta-\alpha)=s_\alpha(-\beta-(\alpha-\beta))=s_\alpha(-\alpha)=\alpha.
$$

(3) Let $\alpha$ and $\beta$ be roots with $q(\alpha)<q(\beta)$. By (1) we may replace $\alpha$ by $w(\alpha)$ such that $\langle\alpha,\beta^\vee\rangle\neq0$. The roots are not proportional, because $\Phi$ is reduced. So $q(\beta)/q(\alpha)=\langle\beta,\alpha^\vee\rangle/\langle\alpha,\beta^\vee\rangle$, and this is $2$ or $3$ by {prf:ref}`thm-two-roots`(1). If $q$ had three values
$q_1<q_2<q_3$, then $q_3/q_1=(q_3/q_2)(q_2/q_1)\geq4$, a contradiction.
:::

If $q$ has two values on a reduced irreducible root system, then the roots with the larger value are called *long*, and the others are called *short*.

## Examples

:::{prf:example} The reduced root systems of rank $2$
:label: ex-rank-two-root-systems

Let $\Phi$ be a reduced root system of rank $2$ with the base $\{\alpha_1,\alpha_2\}$, let $a=\langle\alpha_1,\alpha_2^\vee\rangle$ and $b=\langle\alpha_2,\alpha_1^\vee\rangle$. By {prf:ref}`prop-root-system-cartan-matrix`(1) we can number the simple roots such that $(a,b)$ is one of $(0,0)$, $(-1,-1)$, $(-1,-2)$, and $(-1,-3)$. By
{prf:ref}`thm-cartan-matrix-determines-root-system` there is at most one root system for each case, up to isomorphism.

1. The case $(0,0)$ is the direct sum $A_1\times A_1$ of two root systems of rank $1$. In the notation of {prf:ref}`ex-classical-root-systems`, the case $(-1,-1)$ is $A_2$, and the case $(-1,-2)$ is $B_2$ with $\alpha_1=e_2$ and $\alpha_2=e_1-e_2$.
1. The case $(-1,-3)$ is the root system $G_2$. It consists of the vectors
   $$
   \pm(e_i-e_j)\ \ (1\leq i<j\leq3)\quad\text{and}\quad\pm(2e_i-e_j-e_k)\ \ (\{i,j,k\}=\{1,2,3\})
   $$
   in the plane of all $x\in K^3$ with $x_1+x_2+x_3=0$. To see that it is a root system we use {prf:ref}`thm-euclidean-root-systems`(1) with $(x,y)=\sum_ix_iy_i$. For $\alpha=e_i-e_j$ the number $2(\beta,\alpha)/(\alpha,\alpha)$ is $\beta_i-\beta_j$, and the reflection interchanges two coordinates. For $\alpha=2e_i-e_j-e_k$ and $\beta_1+\beta_2+\beta_3=0$ the number is
   $2\cdot3\beta_i/6=\beta_i$, and the reflection takes $\beta$ to the vector that arises from $-\beta$ if the $j$-th and the $k$-th coordinate are interchanged. So both reflections map the set to itself. The roots $\alpha_1=e_1-e_2$ and $\alpha_2=-2e_1+e_2+e_3$ form a base with the positive roots
   $$
   \alpha_1,\ \alpha_2,\ \alpha_1+\alpha_2,\ 2\alpha_1+\alpha_2,\ 3\alpha_1+\alpha_2,\ 3\alpha_1+2\alpha_2,
   $$
   and $\langle\alpha_1,\alpha_2^\vee\rangle=-1$ and $\langle\alpha_2,\alpha_1^\vee\rangle=-3$.
1. The root systems $A_1\times A_1$, $A_2$, $B_2$, and $G_2$ have $4$, $6$, $8$, and $12$ roots. By {prf:ref}`thm-weyl-group-coxeter` their Weyl groups are the dihedral groups with $4$, $6$, $8$, and $12$ elements. All of them except $A_1\times A_1$ are irreducible.

:::

:::{prf:example} Cartan matrices of the classical root systems
:label: ex-classical-cartan-matrices

Let $\alpha_1,\dots,\alpha_n$ be the simple roots in the order of {prf:ref}`ex-classical-bases`(1), and let $a_{ij}=\langle\alpha_i,\alpha_j^\vee\rangle$.

1. For $A_n$ we have $a_{ij}=-1$ if $|i-j|=1$, and $a_{ij}=0$ if $|i-j|\geq2$.
1. The matrices for $B_n$ and $C_n$ with $n\geq2$ differ from that of $A_n$ only in one place. For $B_n$ we have $a_{n-1,n}=-2$ and $a_{n,n-1}=-1$. For $C_n$ we have $a_{n-1,n}=-1$ and $a_{n,n-1}=-2$. So the two matrices are transposes of each other. For $n=3$ they are
   $$
   A_{B_3}=\begin{pmatrix}2&-1&0\\-1&2&-2\\0&-1&2\end{pmatrix}\quad\text{and}\quad A_{C_3}=\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-2&2\end{pmatrix}.
   $$
1. For $D_n$ with $n\geq3$ the first $n-1$ simple roots have the Cartan matrix of $A_{n-1}$. The root $\alpha_n=e_{n-1}+e_n$ satisfies $a_{n-2,n}=a_{n,n-2}=-1$, and it is orthogonal to all other roots $\alpha_i$ with $i<n$.
1. By {prf:ref}`prop-irreducible-root-system-criteria` the root systems $A_n$ with $n\geq1$, $B_n$ and $C_n$ with $n\geq2$, and $D_n$ with $n\geq3$ are irreducible. The root system $D_2$ is isomorphic to $A_1\times A_1$. By {prf:ref}`thm-cartan-matrix-determines-root-system` we have $B_2\cong C_2$ and $D_3\cong A_3$. For $n\geq3$ the root systems $B_n$ and $C_n$ are not isomorphic,
   because $B_n$ has $2n$ short roots and $2n(n-1)$ long roots, and $C_n$ has $2n$ long roots and $2n(n-1)$ short roots.
1. The root system $BC_n$ has the same base and the same Cartan matrix as $B_n$, but it is not reduced.

:::

% history

According to Bourbaki's historical note, Killing and Cartan reduced the classification of root
systems to that of certain matrices with integral coefficients, which were later called Cartan
matrices, and van der Waerden showed that the classification of the complex semisimple Lie
algebras is equivalent to that of the reduced root systems (Historical Note to Chapters IV to VI,
pp. 250–252 of {cite}`BourbakiLie2002`). In the introduction to the second part of his memoir
Killing considers $l$ roots of a Lie algebra of rank $l$ of which all roots are linear
combinations, and the integers $a_{\iota\kappa}$ that belong to them. He describes how a system of
such integers is simple or decomposes into simple systems: one starts from an index, adds all
indices that are joined to it by integers different from $0$, and repeats this step. The result
that he states is that there are four forms for every $l$ and special simple groups for
$l=2,4,6,7,8$ (p. 3 of {cite}`Killing1888b`). Van der Waerden reduces the classification of the
simple Lie groups to that of certain indecomposable finite sets of vectors in a Euclidean space
(pp. 448–449 of {cite}`VanDerWaerden1933`). He finds four infinite series and five exceptional
groups (§ 20, p. 461 of {cite}`VanDerWaerden1933`).

The result of the classification is that an irreducible reduced root system is isomorphic to one
of the root systems $A_n$, $B_n$, $C_n$, and $D_n$ of {prf:ref}`ex-classical-cartan-matrices` or
to one of five exceptional ones, which are called $E_6$, $E_7$, $E_8$, $F_4$, and $G_2$. Serre
describes them and states the theorem (Chapter V, Sections 14 to 16 of {cite}`Serre1987Lie`). It
is not proved here.

The proof of {prf:ref}`thm-cartan-matrix-determines-root-system` is that of Serre (Chapter V,
Section 11 of {cite}`Serre1987Lie`). The results on invariant forms and on the lengths of roots
follow Bourbaki (Chapter VI, § 1, nos. 2 to 4 of {cite}`BourbakiLie2002`). Humphreys gives the
construction of the classical root systems with their simple roots (Section 2.10 of
{cite}`Humphreys1990`).

% formalisation-note

In Mathlib the Cartan matrix of a base and {prf:ref}`thm-cartan-matrix-determines-root-system`(1) are in `Mathlib/LinearAlgebra/RootSystem/CartanMatrix.lean`,
irreducible root pairings are in `Mathlib/LinearAlgebra/RootSystem/Irreducible.lean`, the lengths of roots are in `Mathlib/LinearAlgebra/RootSystem/Finite/Lemmas.lean`, and the roots of $G_2$ are in `Mathlib/LinearAlgebra/RootSystem/Finite/G2.lean`,
all by Oliver Nash. There a root pairing is irreducible if no submodule of $M$ or of $N$ except $0$ and the whole module is mapped to itself by all reflections. The matrices of
{prf:ref}`ex-classical-cartan-matrices` are in `Mathlib/LinearAlgebra/Matrix/Cartan/Basic.lean`, by Oliver Nash and Jonathan Reich. For every finite Cartan matrix a reduced root system with a base that
has this Cartan matrix is constructed in `Mathlib/LinearAlgebra/Matrix/Cartan/Realisation.lean`, by Oliver Nash.

The automorphism group as a semidirect product, the decomposition into irreducible root systems, and the uniqueness of the invariant form were not found in Mathlib, but they are in Tau Ceti, by the Tau Ceti contributors, in the files `Weyl/BasedAut.lean`, `Component/Basic.lean`, `Component/Pairing.lean`, and
`InvariantForm/UniqueScale.lean` of the folder `TauCeti/LinearAlgebra/RootSystem`. The classification of the Cartan matrices is in the folder `FiniteType` there.
Part (2) of {prf:ref}`thm-root-lengths` was found in Tau Ceti only for the root systems whose roots all have the same length.
