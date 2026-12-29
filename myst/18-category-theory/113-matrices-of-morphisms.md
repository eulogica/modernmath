(sec-matrices-of-morphisms)=
# Matrices of morphisms

A morphism between finite direct sums in an additive category is the same thing as a matrix of morphisms between the summands, and composition is multiplication of matrices. So the methods of linear algebra apply. If one entry of a matrix is an isomorphism, then row and column operations remove its row and its column. The matrices also show that the addition of an additive category is determined by its products and coproducts.

This page contains the following statements.

* {prf:ref}`def-matrix-of-a-morphism` and {prf:ref}`prop-matrices-of-morphisms` introduce matrices and their calculus, and {prf:ref}`thm-recognition-of-direct-sums` contains criteria for direct sums.
* {prf:ref}`thm-gaussian-elimination` is Gaussian elimination for a matrix with an invertible entry, and {prf:ref}`thm-gaussian-elimination-for-complexes` is the corresponding statement for complexes. {prf:ref}`prop-columns-of-invertible-matrices` is about columns of invertible matrices.
* {prf:ref}`def-semiadditive-category` and {prf:ref}`thm-addition-from-biproducts` construct the addition of morphisms from the finite products and coproducts.
* {prf:ref}`thm-commutative-group-objects-and-additive-categories` describes additive categories by commutative group objects.
* {prf:ref}`ex-matrices-of-morphisms` contains examples from algebra.

Throughout, $\mathcal C$ is a preadditive category ({prf:ref}`def-additive-category`), unless something else is stated. A *kernel* of a morphism $f$ is an equaliser of $f$ and $0$, and a *cokernel* is a coequaliser of $f$ and $0$, also if $\mathcal C$ has no zero object.

## Direct sums and matrices

:::{prf:definition} Matrix of a morphism
:label: def-matrix-of-a-morphism

Let $A_1,\dots,A_n$ be objects of $\mathcal C$. A *direct sum* of these objects is an object $A$ with morphisms $s_j\colon A_j\to A$, the *injections*, and $p_j\colon A\to A_j$, the *projections*, such that

$$
p_js_j=1,\qquad p_is_j=0\ \text{ for }i\neq j,\qquad\sum_{j=1}^ns_jp_j=1_A .
$$

We write $A=A_1\oplus\dots\oplus A_n$. For $n=2$ this is a biproduct, and for $n=0$ it is a zero object. Let $B=B_1\oplus\dots\oplus B_m$ be another direct sum, with the injections $s_i'$ and the projections $p_i'$. The *matrix* of a morphism $f\colon A\to B$ is the family of the morphisms $f_{ij}=p'_ifs_j\colon A_j\to B_i$, where $i$ is the number of the row and $j$ is the number of the column.
:::

:::{prf:proposition} Calculus of matrices
:label: prop-matrices-of-morphisms

Let $A=\bigoplus_{j=1}^nA_j$, $B=\bigoplus_{i=1}^mB_i$, and $C=\bigoplus_{l=1}^qC_l$ be direct sums in $\mathcal C$.

1. The map $f\mapsto(f_{ij})$ is an isomorphism of groups $\mathcal C(A,B)\cong\prod_{i,j}\mathcal C(A_j,B_i)$. The inverse maps $(f_{ij})$ to $\sum_{i,j}s_i'f_{ij}p_j$.
1. If $f\colon A\to B$ and $g\colon B\to C$, then $(gf)_{lj}=\sum_{i=1}^mg_{li}f_{ij}$. The identity of $A$ has the matrix with the entries $1$ on the diagonal and $0$ elsewhere.
1. An additive functor $F\colon\mathcal C\to\mathcal D$ maps the direct sum $A$ to a direct sum of the objects $FA_j$, and $F(f)$ has the matrix $(F(f_{ij}))$.

:::

:::{prf:proof}
(1) We have $f=1_Bf1_A=\sum_{i,j}s_i'p_i'fs_jp_j=\sum_{i,j}s_i'f_{ij}p_j$. Conversely, the morphism $\sum_{i,j}s_i'f_{ij}p_j$ has the matrix $(f_{ij})$ by the equations for the injections and projections. The map is additive, because composition is bilinear.

(2) We have $(gf)_{lj}=p''_lg\bigl(\sum_is'_ip'_i\bigr)fs_j=\sum_ig_{li}f_{ij}$. The matrix of $1_A$ consists of the morphisms $p_is_j$.

(3) An additive functor preserves the equations of {prf:ref}`def-matrix-of-a-morphism`.
:::

We write a morphism $A_1\oplus A_2\to B_1\oplus B_2$ as a matrix with two rows and two columns, a morphism from an object to $B_1\oplus B_2$ as a column, and a morphism from $A_1\oplus A_2$ to an object as a row.

:::{prf:theorem} Recognition of direct sums
:label: thm-recognition-of-direct-sums

1. Let $s_j\colon A_j\to A$ and $p_j\colon A\to A_j$ be morphisms of $\mathcal C$, for $j=1,\dots,n$, with $p_js_j=1$ and $p_is_j=0$ for $i\ne j$. The following conditions are equivalent: these morphisms form a direct sum; the object $A$ with the $p_j$ is a product of the $A_j$; the object $A$ with the $s_j$ is a coproduct of the $A_j$. Every product and every coproduct of the $A_j$ is of this form for unique $s_j$ or unique $p_j$.
1. Let $n=2$ in (1). The morphisms form a direct sum if and only if $s_1$ is a kernel of $p_2$, and also if and only if $p_2$ is a cokernel of $s_1$.
1. Let $s\colon A_1\to A$ be a morphism with a left inverse $p$, so that $ps=1$, and let $q\colon A\to A_2$ be a cokernel of $s$. Then there is a unique morphism $t\colon A_2\to A$ with $qt=1$ and $pt=0$, and $A$ is a direct sum of $A_1$ and $A_2$ with the injections $s,t$ and the projections $p,q$. Dually, let $q\colon A\to A_2$ be a morphism with a right inverse $t$ and with a kernel $s\colon A_1\to A$. Then $A$ is a direct sum of $A_1$ and $A_2$ in the corresponding way.

:::

:::{prf:proof}
(1) Suppose that $\sum_js_jp_j=1$. For morphisms $x_j\colon X\to A_j$ the morphism $x=\sum_js_jx_j$ satisfies $p_ix=x_i$ for all $i$. If $x$ is any morphism with this property, then $x=\sum_js_jp_jx=\sum_js_jx_j$. So $A$ is a product. Conversely, let $A$ with the $p_j$ be a product. Then $p_i\sum_js_jp_j=p_i$ for all $i$, and hence $\sum_js_jp_j=1$. If a product $(A,(p_j))$ is given, then the equations $p_js_j=1$ and $p_is_j=0$ for $i\ne j$ determine unique morphisms $s_j$. The statements on coproducts are dual.

(2) In a direct sum $s_1$ is a kernel of $p_2$. Indeed, if $p_2x=0$, then $x=s_1p_1x$, and $s_1$ is a monomorphism. Conversely, let $s_1$ be a kernel of $p_2$. Since $p_2(1-s_2p_2)=0$, there is a morphism $u$ with $1-s_2p_2=s_1u$. Then $u=p_1s_1u=p_1-p_1s_2p_2=p_1$. So $s_1p_1+s_2p_2=1$. The second assertion is dual.

(3) We have $(1-sp)s=0$. So there is a unique morphism $t$ with $tq=1-sp$. Then $qtq=q-qsp=q$ and $ptq=p-psp=0$. The cokernel $q$ is an epimorphism, and hence $qt=1$ and $pt=0$. Together with $sp+tq=1$, $ps=1$, and $qs=0$ this shows that $A$ is a direct sum. If $t'$ is another morphism with $qt'=1$ and $pt'=0$, then $t'=(sp+tq)t'=t$. The second assertion is dual.
:::

## Gaussian elimination

:::{prf:theorem} Gaussian elimination
:label: thm-gaussian-elimination

Let $f=\begin{pmatrix}a&b\\c&d\end{pmatrix}\colon A_1\oplus A_2\to B_1\oplus B_2$ be a morphism of $\mathcal C$ for which $a\colon A_1\to B_1$ is an isomorphism.

1. We have

   $$
   \begin{pmatrix}1&0\\-ca^{-1}&1\end{pmatrix}\begin{pmatrix}a&b\\c&d\end{pmatrix}\begin{pmatrix}1&-a^{-1}b\\0&1\end{pmatrix}=\begin{pmatrix}a&0\\0&d-ca^{-1}b\end{pmatrix},
   $$

   and the first and the third factor are isomorphisms.
1. The morphism $f$ is an isomorphism if and only if $d-ca^{-1}b\colon A_2\to B_2$ is an isomorphism. In particular, if $f$ and $a$ are isomorphisms, then $A_2\cong B_2$.

:::

:::{prf:proof}
(1) The equation is a computation with {prf:ref}`prop-matrices-of-morphisms`. The inverses of the two factors are obtained by changing the signs of $-ca^{-1}$ and of $-a^{-1}b$.

(2) By (1) the morphism $f$ is an isomorphism if and only if the matrix on the right is invertible. This is the case if $a$ and $d-ca^{-1}b$ are isomorphisms. Conversely, let $g$ be an inverse of a diagonal matrix with the entries $a$ and $e$. The equations for the products of the matrices show that $g_{22}$ is an inverse of $e$.
:::

Two direct sums $A_1\oplus A_2$ and $A_1\oplus B_2$ can be isomorphic when $A_2$ and $B_2$ are not isomorphic ({prf:ref}`ex-matrices-of-morphisms`). So the assumption on the entry $a$ cannot be omitted.

:::{prf:theorem} Gaussian elimination for complexes
:label: thm-gaussian-elimination-for-complexes

Let $\mathcal A$ be an additive category, and let $X$ be a complex in $\mathcal A$. Let $n$ be an integer for which $X^n=A\oplus D$, $X^{n+1}=B\oplus E$, and

$$
d_X^{n-1}=\begin{pmatrix}\alpha\\\beta\end{pmatrix},\qquad d_X^n=\begin{pmatrix}\varphi&\delta\\\gamma&\varepsilon\end{pmatrix},\qquad d_X^{n+1}=\begin{pmatrix}\mu&\nu\end{pmatrix},
$$

where $\varphi\colon A\to B$ is an isomorphism. Then the sequence

$$
\cdots\to X^{n-2}\to X^{n-1}\xrightarrow{\;\beta\;}D\xrightarrow{\;\varepsilon-\gamma\varphi^{-1}\delta\;}E\xrightarrow{\;\nu\;}X^{n+2}\to X^{n+3}\to\cdots,
$$

in which the other differentials are those of $X$, is a complex $X'$. The complex $X$ is isomorphic to the direct sum of $X'$ and of a contractible complex, which is $\varphi\colon A\to B$ in the degrees $n$ and $n+1$ and $0$ in the other degrees. So $X$ and $X'$ are homotopy equivalent.
:::

:::{prf:proof}
Let

$$
P=\begin{pmatrix}1&\varphi^{-1}\delta\\0&1\end{pmatrix}\colon A\oplus D\to A\oplus D,\qquad Q=\begin{pmatrix}1&0\\-\gamma\varphi^{-1}&1\end{pmatrix}\colon B\oplus E\to B\oplus E.
$$

These are isomorphisms. We replace the differentials $d_X^{n-1}$, $d_X^n$, and $d_X^{n+1}$ by $Pd_X^{n-1}$, $Qd_X^nP^{-1}$, and $d_X^{n+1}Q^{-1}$. This gives a complex $Y$, and the identities in the other degrees together with $P$ and $Q$ form an isomorphism from $X$ to $Y$. By {prf:ref}`thm-gaussian-elimination` the matrix $d_Y^n$ is diagonal with the entries $\varphi$ and $\varepsilon-\gamma\varphi^{-1}\delta$. The second entry of the column $d_Y^{n-1}$ is $\beta$. The first entry becomes zero after composition with $\varphi$, because $d_Y^nd_Y^{n-1}=0$, and so it is zero. In the same way the second entry of the row $d_Y^{n+1}$ is $\nu$, and the first entry is zero, because $d_Y^{n+1}d_Y^n=0$. So $Y$ is the direct sum of $X'$ and the complex $\varphi\colon A\to B$. The latter is contractible, with the homotopy $\varphi^{-1}\colon B\to A$. So it is a zero object of the homotopy category ({prf:ref}`thm-homotopy-category-of-complexes`), and $X$ and $X'$ are isomorphic in the homotopy category.
:::

:::{prf:proposition} Columns of invertible matrices
:label: prop-columns-of-invertible-matrices

Let $f\colon\bigoplus_{j=1}^nA_j\to\bigoplus_{i=1}^mB_i$ be a morphism of $\mathcal C$ with a left inverse. If $A_j$ is not a zero object, then the column $(f_{ij})_{1\le i\le m}$ has a nonzero entry. Dually, if $f$ has a right inverse and $B_i$ is not a zero object, then the row $(f_{ij})_{1\le j\le n}$ has a nonzero entry.
:::

:::{prf:proof}
Let $gf=1$. By {prf:ref}`prop-matrices-of-morphisms` we have $\sum_ig_{ji}f_{ij}=1_{A_j}$. If all $f_{ij}$ in the column are zero, then $1_{A_j}=0$, and $A_j$ is a zero object.
:::

## The addition as a consequence of the direct sums

:::{prf:definition} Semiadditive category
:label: def-semiadditive-category

Let $\mathcal S$ be a category with a zero object in which every two objects $A$ and $B$ have a product $A\times B$ and a coproduct $A\sqcup B$. The canonical morphism $A\sqcup B\to A\times B$ has the components $1_A$, $0$, $0$, and $1_B$. The category $\mathcal S$ is *semiadditive* if all these morphisms are isomorphisms. We then identify $A\sqcup B$ with $A\times B$ and write $A\oplus B$, with the injections $s_1,s_2$ and the projections $p_1,p_2$. The *diagonal* $\Delta_A=(1_A,1_A)\colon A\to A\oplus A$ and the *codiagonal* $\nabla_B=[1_B,1_B]\colon B\oplus B\to B$ are given by the universal properties.
:::

:::{prf:theorem} Addition from direct sums
:label: thm-addition-from-biproducts

Let $\mathcal S$ be a semiadditive category.

1. There is a unique family of operations $+$ on the sets $\mathcal S(A,B)$ for which the zero morphisms are neutral elements and $h(f+g)=hf+hg$ and $(f+g)e=fe+ge$ hold whenever the composites are defined. It makes the sets $\mathcal S(A,B)$ commutative monoids, and

   $$
   f+g=\nabla_B\,(f,g)=[f,g]\,\Delta_A .
   $$
1. The category $\mathcal S$ is additive if and only if the endomorphism $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ of $A\oplus A$ is an isomorphism for every object $A$.

:::

:::{prf:proof}
(1) Let $f+_1g=[f,g]\Delta_A$ and $f+_2g=\nabla_B(f,g)$. We have $h[f,g]=[hf,hg]$ and $(f,g)e=(fe,ge)$. Hence $h(f+_1g)=hf+_1hg$ and $(f+_2g)e=fe+_2ge$. Moreover $[f,0]=fp_1$, since both sides have the same composites with $s_1$ and $s_2$. So $f+_10=fp_1\Delta_A=f$, and similarly $0$ is neutral on both sides for both operations.

Let $w,x,y,z\colon A\to B$, and let $M\colon A\oplus A\to B\oplus B$ be the morphism with $Ms_1=(w,x)$ and $Ms_2=(y,z)$. Then $p_1M=[w,y]$ and $p_2M=[x,z]$. So

$$
\nabla_BM=[w+_2x,y+_2z]\qquad\text{and}\qquad M\Delta_A=(w+_1y,x+_1z).
$$

We compute $\nabla_BM\Delta_A$ in both ways and find that

$$
(w+_2x)+_1(y+_2z)=(w+_1y)+_2(x+_1z).
$$

For $x=y=0$ this gives $w+_1z=w+_2z$. So the two operations are equal, and we write $+$ for them. For $x=0$ the equation says that $w+(y+z)=(w+y)+z$, and for $w=z=0$ it says that $x+y=y+x$. So the operation has all the stated properties.

Now let $+$ be any family of operations as in the statement. Then $p_1(s_1p_1+s_2p_2)=p_1$ and $p_2(s_1p_1+s_2p_2)=p_2$. So $s_1p_1+s_2p_2=1$, and $\nabla_B=\nabla_Bs_1p_1+\nabla_Bs_2p_2=p_1+p_2$. Hence $\nabla_B(f,g)=p_1(f,g)+p_2(f,g)=f+g$. This proves the uniqueness.

(2) In an additive category the inverse is $\begin{pmatrix}1&-1\\0&1\end{pmatrix}$. Conversely, let $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ be a right inverse. As $s_1p_1+s_2p_2=1$, morphisms between direct sums in $\mathcal S$ can be multiplied as matrices. The second row of the product gives $c=0$ and $d=1$, and then the first row gives $b+1=0$. So $1_A$ has the additive inverse $b$, and every $f\colon A\to B$ has the additive inverse $fb$. So the monoids $\mathcal S(A,B)$ are groups, and $\mathcal S$ is additive.
:::

:::{prf:theorem} Commutative group objects and additive categories
:label: thm-commutative-group-objects-and-additive-categories

1. Let $\mathcal A$ be an additive category. Every object $A$ of $\mathcal A$ has exactly one structure of a group object. Its multiplication is the codiagonal $A\oplus A\to A$, its inverse is $-1_A$, and it is commutative. Every morphism of $\mathcal A$ is a homomorphism of group objects. So the forgetful functor from the category of commutative group objects of $\mathcal A$ to $\mathcal A$ is an isomorphism of categories.
1. Let $\mathcal D$ be a category with finite products. The category of commutative group objects of $\mathcal D$ is additive.

:::

:::{prf:proof}
(1) The unit of a monoid $A$ is the only morphism $0\to A$. So the unit laws for a multiplication $\mu\colon A\oplus A\to A$ say that $\mu s_1=1$ and $\mu s_2=1$, that is, $\mu=p_1+p_2$. This $\mu$ defines the operation $\mu\,(x,y)=x+y$ on the sets $\mathcal A(X,A)$, which are commutative groups. By {prf:ref}`thm-group-objects-and-representable-functors` it is the multiplication of a commutative group object, and the inverse is $-1_A$. A morphism $f$ is a homomorphism, since $f(x+y)=fx+fy$.

(2) Let $G$ and $H$ be commutative group objects. By {prf:ref}`thm-group-objects-and-representable-functors` the morphisms $G\to H$ in $\mathcal D$ form a commutative group with $x\cdot y=\mu\,(x,y)$. The homomorphisms form a subgroup, because for commutative groups the product of two homomorphisms is a homomorphism. The composition of homomorphisms is bilinear by the same theorem. So the commutative group objects form a preadditive category. By {prf:ref}`prop-group-objects-basic`(4) this category has a zero object, and it has products of two objects, since a product of commutative group objects in $\mathcal D$ is a commutative group object. By {prf:ref}`thm-recognition-of-direct-sums` these products are direct sums.
:::

:::{prf:example} Matrices in algebra
:label: ex-matrices-of-morphisms

1. Let $R$ be a ring. The homomorphisms of right $R$-modules $R^n\to R^m$ are the matrices with $m$ rows and $n$ columns with entries in $R$, since the endomorphisms of the right module $R$ are the multiplications by elements of $R$ from the left. The composition is the usual multiplication of matrices.
1. Let $V$ be a vector space with a countable infinite basis over a field. Then $V\oplus V\cong V\cong V\oplus0$, but $V\not\cong0$. So a common summand cannot be cancelled in general. By {prf:ref}`thm-gaussian-elimination`, no isomorphism $V\oplus V\to V\oplus0$ has an isomorphism as its first entry.
1. The category of commutative monoids is semiadditive. The product of two monoids $M$ and $N$ is also their coproduct, where $[f,g](m,n)=f(m)g(n)$. It is not additive, because the additive monoid of the nonnegative integers has the endomorphisms $n\mapsto an$ for the integers $a\ge0$, and the identity has no additive inverse.
1. The category of all groups has a zero object, products, and coproducts. It is not semiadditive. The coproduct of $\mathbb Z$ with itself is the free group with two generators, and it is not isomorphic to the product $\mathbb Z\times\mathbb Z$, which is commutative.
1. By {prf:ref}`thm-commutative-group-objects-and-additive-categories`, the commutative topological groups with the continuous homomorphisms form an additive category, because they are the commutative group objects of the category of topological spaces.

:::

% history

Freyd starts from a definition of abelian categories without an addition, defines two additions by the diagonal and the codiagonal, and shows that they are equal and make the sets of morphisms abelian groups (Section 2.3 of {cite}`Freyd1964`). An exercise of the same book states the uniqueness of the addition for categories in which finite products and coproducts agree, and notes that in this generality the sets of morphisms are only commutative monoids (Exercise 2-A, p. 60 of {cite}`Freyd1964`). Another exercise treats groups in a category with finite products (Exercise 2-C, pp. 61–63 of {cite}`Freyd1964`). Lack proved that a category with finite products and coproducts is semiadditive as soon as there is any natural isomorphism between the coproduct and the product of two objects, and that the zero object need not be assumed (Theorem 5 of {cite}`Lack2012`), and Karvonen defined direct sums in an arbitrary category, without a zero object or an addition {cite:p}`Karvonen2020`. Krause lists the equivalence of direct sums, products, and coproducts for additive categories (Lemma 2.1 of {cite}`Krause2015`).

Bar-Natan stated Gaussian elimination for complexes over an additive category in order to compute Khovanov homology with a computer (Lemma 4.2 of {cite}`BarNatan2007`). There a complex is simplified step by step, by removing the isomorphisms that appear in the matrices of its differentials.

% formalisation-note

In Mathlib, the calculus of matrices, the recognition of direct sums, and Gaussian elimination for matrices are in `Mathlib/CategoryTheory/Preadditive/Biproducts.lean`, by Kim Morrison. The addition obtained from the direct sums is in `Mathlib/CategoryTheory/Preadditive/OfBiproducts.lean`, and commutative group objects of a preadditive category are in `Mathlib/CategoryTheory/Preadditive/CommGrp_.lean`, both by Markus Himmel. The links do not cover {prf:ref}`thm-gaussian-elimination-for-complexes`, the second parts of {prf:ref}`thm-addition-from-biproducts` and {prf:ref}`thm-commutative-group-objects-and-additive-categories`, and {prf:ref}`ex-matrices-of-morphisms`.
