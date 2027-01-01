(sec-simple-objects)=
# Simple objects and chain conditions

A nonzero object of an abelian category is simple if it has no subobjects except zero and itself. By Schur's lemma a nonzero morphism between simple objects is an isomorphism. So the morphisms between finite direct sums of simple objects are given by matrices over division rings. Objects whose subobjects satisfy both chain conditions are built from finitely many simple objects, which are unique up to order and isomorphism.

This page contains the following statements.

* {prf:ref}`def-simple-object`, {prf:ref}`prop-characterisations-of-simple-objects`, {prf:ref}`thm-schurs-lemma-in-abelian-categories`, and {prf:ref}`cor-schurs-lemma-over-algebraically-closed-fields` are about simple objects and Schur's lemma.
* {prf:ref}`def-hom-orthogonal-family`, {prf:ref}`thm-matrices-for-hom-orthogonal-families`, and {prf:ref}`cor-multiplicities-in-hom-orthogonal-families` are about direct sums of objects with no morphisms between different summands.
* {prf:ref}`def-noetherian-object` introduces Noetherian and Artinian objects. {prf:ref}`thm-extensions-of-noetherian-objects` is about extensions, and {prf:ref}`prop-simple-subobjects-of-artinian-objects` is about simple subobjects.
* {prf:ref}`thm-objects-of-finite-length` is the Jordan–Hölder theorem.
* {prf:ref}`ex-simple-objects` contains modules, sheaves, and representations of groups.

Throughout, $\mathcal A$ is an abelian category ({prf:ref}`def-abelian-category`). We write $U\le X$ for a subobject of $X$ ({prf:ref}`def-subobject`), and $U\cap V$ and $U+V$ for the intersection and the union of two subobjects.

## Simple objects

:::{prf:definition} Simple object
:label: def-simple-object

An object $S$ of $\mathcal A$ is *simple* if $S\neq0$ and if $0$ and $S$ are the only subobjects of $S$.
:::

:::{prf:proposition} Characterisations of simple objects
:label: prop-characterisations-of-simple-objects

Let $S$ be an object of $\mathcal A$.

1. The following conditions are equivalent: $S$ is simple; a monomorphism $Y\to S$ is an isomorphism if and only if it is not zero; an epimorphism $S\to Z$ is an isomorphism if and only if it is not zero. So $S$ is simple in $\mathcal A$ if and only if it is simple in $\mathcal A^{\mathrm{op}}$.
1. If $S$ is simple and $S\cong X\oplus Y$, then $X=0$ or $Y=0$.
1. Let $X$ be an object of $\mathcal A$. A subobject $U\le X$ is simple if and only if it is a minimal nonzero subobject. The quotient $X/U$ is simple if and only if $U$ is a maximal subobject different from $X$.

:::

:::{prf:proof}
(1) The zero monomorphism to $S$ is an isomorphism if and only if $S=0$. So the second condition says that $S\neq0$ and that all nonzero subobjects are equal to $S$. By {prf:ref}`thm-subobjects-and-quotient-objects` the subobjects of $S$ correspond to the quotient objects of $S$, and so $S$ has exactly two subobjects if and only if it has exactly two quotient objects.

(2) The object $X$ is a subobject of $X\oplus Y$. If it is equal to $X\oplus Y$, then $Y=0$.

(3) The subobjects of $U$ are the subobjects of $X$ that are contained in $U$. By {prf:ref}`thm-subobjects-and-quotient-objects` the quotient objects of $X/U$ are the quotient objects of $X$ whose kernels contain $U$. So the second assertion follows from (1).
:::

:::{prf:theorem} Schur's lemma
:label: thm-schurs-lemma-in-abelian-categories

Let $S$ and $T$ be simple objects of $\mathcal A$, let $X$ be an object of $\mathcal A$, and let $f$ be a nonzero morphism.

1. If $f\colon S\to X$, then $f$ is a monomorphism. If $f\colon X\to S$, then $f$ is an epimorphism.
1. If $f\colon S\to T$, then $f$ is an isomorphism. So $\mathcal A(S,T)=0$ if $S$ and $T$ are not isomorphic.
1. The ring $\mathcal A(S,S)$ is a division ring.

:::

:::{prf:proof}
(1) The kernel of $f\colon S\to X$ is a subobject of $S$, and it is not $S$, because $f\neq0$. So it is $0$, and $f$ is a monomorphism by {prf:ref}`thm-abelian-properties`(3). Similarly the image of $f\colon X\to S$ is not $0$, and so it is $S$.

(2) By (1) the morphism is a monomorphism and an epimorphism.

(3) By (2) every nonzero element of the ring is invertible, and $1_S\neq0$ because $S\neq0$.
:::

:::{prf:corollary} Schur's lemma over algebraically closed fields
:label: cor-schurs-lemma-over-algebraically-closed-fields

Let $k$ be an algebraically closed field, let $\mathcal A$ be $k$-linear, and let $S$ and $T$ be simple objects such that $\mathcal A(S,S)$ has finite dimension over $k$.

1. Every endomorphism of $S$ is of the form $c1_S$ with $c\in k$. So $\mathcal A(S,S)$ has dimension $1$.
1. The dimension of $\mathcal A(S,T)$ is $1$ if $S\cong T$, and $0$ otherwise.

:::

:::{prf:proof}
(1) Let $f\in\mathcal A(S,S)$. The powers of $f$ are linearly dependent, since the dimension is finite. So there is a nonzero polynomial $P$ with $P(f)=0$. We may write $P(f)=(f-c_11_S)\cdots(f-c_n1_S)$, because $k$ is algebraically closed. As $\mathcal A(S,S)$ is a division ring by {prf:ref}`thm-schurs-lemma-in-abelian-categories`, one of the factors is $0$.

(2) If there is an isomorphism $S\to T$, then composition with it is an isomorphism $\mathcal A(S,S)\cong\mathcal A(S,T)$. Otherwise $\mathcal A(S,T)=0$ by {prf:ref}`thm-schurs-lemma-in-abelian-categories`.
:::

## Direct sums of objects without morphisms between them

:::{prf:definition} Hom-orthogonal family
:label: def-hom-orthogonal-family

Let $\mathcal C$ be an additive category. A family $(S_i)_{i\in I}$ of objects of $\mathcal C$ is *Hom-orthogonal* if $\mathcal C(S_i,S_j)=0$ for all $i\neq j$ in $I$.
:::

By {prf:ref}`thm-schurs-lemma-in-abelian-categories` a family of simple objects of $\mathcal A$ that are pairwise not isomorphic is Hom-orthogonal.

:::{prf:theorem} Matrices for Hom-orthogonal families
:label: thm-matrices-for-hom-orthogonal-families

Let $(S_i)_{i\in I}$ be a Hom-orthogonal family of objects of an additive category $\mathcal C$, and let $E_i=\mathcal C(S_i,S_i)$. For a function $m\colon I\to\mathbb N$ with $m(i)=0$ for all but finitely many $i$ let $S^m=\bigoplus_iS_i^{m(i)}$. Taking the entries of matrices defines isomorphisms of groups

$$
\mathcal C(S^m,S^n)\cong\prod_{i\in I}M_{n(i)\times m(i)}(E_i),
$$

where $M_{q\times p}(E)$ is the group of matrices with $q$ rows and $p$ columns with entries in $E$. They map identities to families of identity matrices, and composition to the multiplication of matrices for every $i$. In particular, the ring of endomorphisms of $S^m$ is isomorphic to $\prod_iM_{m(i)}(E_i)$. If $\mathcal C$ is $k$-linear, then the isomorphisms are $k$-linear.
:::

:::{prf:proof}
By {prf:ref}`prop-matrices-of-morphisms` a morphism $S^m\to S^n$ is a matrix, and all entries between a summand $S_i$ and a summand $S_j$ with $i\neq j$ are zero. The remaining entries form one block with $n(i)$ rows and $m(i)$ columns for every $i$. The product of matrices that consist of such blocks is formed block by block.
:::

:::{prf:corollary} Multiplicities
:label: cor-multiplicities-in-hom-orthogonal-families

In the situation of {prf:ref}`thm-matrices-for-hom-orthogonal-families`, suppose that the rings $E_i$ have the property that a matrix with $q$ rows and $p$ columns with entries in $E_i$ can be invertible only if $p=q$. If $S^m\cong S^n$, then $m=n$. The assumption holds if $\mathcal C$ is abelian and the $S_i$ are simple. So the number of summands isomorphic to a given simple object in a finite direct sum of simple objects does not depend on the decomposition.
:::

:::{prf:proof}
An isomorphism $S^m\to S^n$ corresponds to a family of invertible matrices with $n(i)$ rows and $m(i)$ columns. For simple objects $E_i$ is a division ring by {prf:ref}`thm-schurs-lemma-in-abelian-categories`, and an isomorphism between two vector spaces of finite dimension over a division ring exists only if the dimensions are equal.
:::

## Chain conditions

:::{prf:definition} Noetherian and Artinian objects
:label: def-noetherian-object

An object $X$ of $\mathcal A$ is *Noetherian* if every increasing sequence $U_0\le U_1\le\cdots$ of subobjects of $X$ becomes constant, and *Artinian* if every decreasing sequence $U_0\ge U_1\ge\cdots$ of subobjects of $X$ becomes constant. An abelian category is *Noetherian* or *Artinian* if it is equivalent to a small category and all its objects are Noetherian or Artinian.
:::

Equivalently, $X$ is Noetherian if every nonempty set of subobjects of $X$ has a maximal element, and Artinian if every nonempty set of subobjects of $X$ has a minimal element. By {prf:ref}`thm-subobjects-and-quotient-objects`, $X$ is Artinian in $\mathcal A$ if and only if it is Noetherian in $\mathcal A^{\mathrm{op}}$.

:::{prf:theorem} Extensions of Noetherian objects
:label: thm-extensions-of-noetherian-objects

Let $0\to X'\to X\xrightarrow{q}X''\to0$ be an exact sequence in $\mathcal A$. The object $X$ is Noetherian if and only if $X'$ and $X''$ are Noetherian. The object $X$ is Artinian if and only if $X'$ and $X''$ are Artinian. In particular, finite direct sums of Noetherian objects are Noetherian, and finite direct sums of Artinian objects are Artinian.
:::

:::{prf:proof}
By duality it is enough to consider Noetherian objects. Subobjects of $X'$ are subobjects of $X$. Subobjects of $X''$ correspond to the subobjects of $X$ that contain $X'$, by taking inverse images. So if $X$ is Noetherian, then $X'$ and $X''$ are Noetherian. Conversely, let $X'$ and $X''$ be Noetherian, and let $U_0\le U_1\le\cdots$ be subobjects of $X$. The sequences $U_n\cap X'$ and $q(U_n)$ become constant. For every $n$ the sequence

$$
0\to U_n\cap X'\to U_n\to q(U_n)\to0
$$

is exact. So for large $n$ the five lemma ({prf:ref}`thm-five-lemma`) shows that $U_n\to U_{n+1}$ is an isomorphism.
:::

:::{prf:proposition} Simple subobjects and quotients
:label: prop-simple-subobjects-of-artinian-objects

Every nonzero Artinian object has a simple subobject, and every nonzero Noetherian object has a simple quotient object.
:::

:::{prf:proof}
The set of nonzero subobjects of a nonzero Artinian object has a minimal element, and this subobject is simple by {prf:ref}`prop-characterisations-of-simple-objects`(3). The second assertion is dual.
:::

:::{prf:theorem} Objects of finite length and the Jordan–Hölder theorem
:label: thm-objects-of-finite-length

Let $X$ be an object of $\mathcal A$. A *composition series* of $X$ is a finite sequence $0=X_0\le X_1\le\dots\le X_n=X$ of subobjects for which the quotients $X_i/X_{i-1}$ are simple.

1. The object $X$ is Noetherian and Artinian if and only if it has a composition series.
1. Let $0=X_0\le\dots\le X_n=X$ and $0=Y_0\le\dots\le Y_m=X$ be composition series. Then $n=m$, and there is a permutation $\pi$ of $\{1,\dots,n\}$ with $X_i/X_{i-1}\cong Y_{\pi(i)}/Y_{\pi(i)-1}$ for all $i$. The number $n$ is the *length* of $X$.

:::

:::{prf:proof}
(1) Let $X$ be Noetherian and Artinian. If $X_i\le X$ is constructed and $X_i\neq X$, let $X_{i+1}$ be minimal among the subobjects that contain $X_i$ properly. Then $X_{i+1}/X_i$ is simple. Because $X$ is Noetherian, the construction ends after finitely many steps with $X_n=X$. Conversely, simple objects are Noetherian and Artinian, and the assertion follows from {prf:ref}`thm-extensions-of-noetherian-objects` by induction on $n$.

(2) We use induction on $n$. If $n=0$, then $X=0$ and $m=0$. Let $n>0$, let $S=X_1$, and let $j$ be the smallest index with $S\le Y_j$. As $S$ is simple and is not contained in $Y_{j-1}$, we have $S\cap Y_{j-1}=0$. So the morphism $S\to Y_j/Y_{j-1}$ is not zero, and it is an isomorphism by {prf:ref}`thm-schurs-lemma-in-abelian-categories`. Hence $S+Y_{j-1}=Y_j$. We consider the images of the $Y_l$ in $X/S$. For $l<j$ we have $S\cap Y_l=0$, and so the image of $Y_l$ is isomorphic to $Y_l$. The images of $Y_{j-1}$ and $Y_j$ are equal. For $l\ge j$ the image is $Y_l/S$, and $(Y_l/S)/(Y_{l-1}/S)\cong Y_l/Y_{l-1}$ for $l>j$ by {prf:ref}`thm-diagram-lemmas`. So the images of the $Y_l$ with $l\neq j$ form a composition series of $X/S$ with the quotients $Y_l/Y_{l-1}$ for $l\neq j$. The objects $X_i/S$ with $i\ge1$ form a composition series of $X/S$ with the quotients $X_i/X_{i-1}$ for $i\ge2$. By induction $n-1=m-1$, and the quotients agree up to a permutation. The remaining quotients $X_1/X_0=S$ and $Y_j/Y_{j-1}$ are isomorphic.
:::

:::{prf:example} Simple, Noetherian, and Artinian objects
:label: ex-simple-objects

1. In a category of modules over a ring, simple, Noetherian, and Artinian objects are the simple, Noetherian, and Artinian modules ({prf:ref}`def-semisimple-module` and {prf:ref}`def-chain-conditions`). The simple abelian groups are the cyclic groups of prime order.
1. The abelian group $\mathbb Z$ is Noetherian and has no simple subobject. The group $\mathbb Z[1/p]/\mathbb Z$ for a prime $p$ is Artinian and has no simple quotient. Its proper subgroups form an increasing sequence of finite cyclic groups with the union $\mathbb Z[1/p]/\mathbb Z$, and so it is not Noetherian.
1. The abelian groups of finite length are the finite abelian groups. The length of a finite abelian group is the number of prime factors of its order, counted with multiplicity.
1. The complex numbers form a simple representation of the cyclic group $C_3$ over $\mathbb R$, where a generator acts by the multiplication by $e^{2\pi i/3}$. Its endomorphisms are the multiplications by complex numbers. So the assumption in {prf:ref}`cor-schurs-lemma-over-algebraically-closed-fields` that the field is algebraically closed cannot be omitted.
1. On a topological space in which all points are closed, let $S$ be the sheaf that is $\mathbb Z/p$ at a point $x$ and $0$ at all other points. It is a simple object of the category of sheaves of abelian groups. Every simple sheaf is of this form, because a nonzero sheaf $F$ with a nonzero stalk $F_x$ has the quotient sheaf that is $F_x$ at $x$ and $0$ at all other points.

:::

% history

Gabriel's thesis defines simple, Noetherian, and Artinian objects of an abelian category, and states that Noetherian objects and Artinian objects are closed under subobjects, quotients, and extensions (p. 337 and Chapitre II, Section 4 of {cite}`Gabriel1962`). It calls an abelian category finite if it is Noetherian and Artinian, so that all its objects have finite length. The Stacks Project gives the proof of the Jordan–Hölder theorem that is used here (Tag 0FCK of {cite}`StacksProject`). The corresponding statements for modules are on the pages of ring theory ({prf:ref}`thm-schur` and {prf:ref}`prop-chain-conditions`).

% formalisation-note

In Mathlib, simple objects are in `Mathlib/CategoryTheory/Simple.lean` and Schur's lemma is in `Mathlib/CategoryTheory/Preadditive/Schur.lean`, both by Markus Himmel and Kim Morrison. Hom-orthogonal families are in `Mathlib/CategoryTheory/Preadditive/HomOrthogonal.lean`, by Kim Morrison. Artinian and Noetherian objects are in the directory `Mathlib/CategoryTheory/Subobject`, by Joël Riou, with a contribution of Kim Morrison on simple subobjects. The categories in which all objects have one of these properties are in `Mathlib/CategoryTheory/Noetherian.lean`, by Kim Morrison. The links do not cover the Jordan–Hölder theorem, and for {prf:ref}`thm-extensions-of-noetherian-objects` they contain only subobjects.
