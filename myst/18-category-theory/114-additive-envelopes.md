(sec-additive-envelopes)=
# Additive envelopes

Every preadditive category $\mathcal C$ is contained in an additive category $\mathrm{Mat}(\mathcal C)$, whose objects are the finite sequences of objects of $\mathcal C$ and whose morphisms are matrices. It is the universal additive category with a functor from $\mathcal C$. For a ring, considered as a preadditive category with one object, the category of matrices is the category of free modules of finite rank, and its Karoubi envelope is the category of finitely generated projective modules.

This page contains the following statements.

* {prf:ref}`def-additive-envelope` constructs the category of matrices, and {prf:ref}`thm-additive-envelope` contains its basic properties.
* {prf:ref}`thm-universal-property-of-the-additive-envelope` is the universal property. {prf:ref}`prop-additive-envelopes-and-functors` and {prf:ref}`cor-characterisation-of-the-additive-envelope` contain its consequences for functors and a characterisation.
* {prf:ref}`thm-matrices-over-a-ring` describes the category of matrices with entries in a ring.
* {prf:ref}`def-additive-karoubi-envelope` and {prf:ref}`thm-additive-karoubi-envelope` add the direct summands. {prf:ref}`thm-projectivisation` relates the direct summands of the powers of an object to projective modules over its endomorphism ring.
* {prf:ref}`thm-modules-over-additive-envelopes` shows that the modules over a category and over its envelopes are the same.
* {prf:ref}`ex-additive-envelopes` contains examples.

Throughout, $\mathcal C$ is a preadditive category ({prf:ref}`def-additive-category`). Matrices of morphisms are explained on [](#sec-matrices-of-morphisms).

## The category of matrices

:::{prf:definition} Additive envelope
:label: def-additive-envelope

The *additive envelope* $\mathrm{Mat}(\mathcal C)$ of $\mathcal C$ is the following category. Its objects are the finite sequences $(A_1,\dots,A_n)$ of objects of $\mathcal C$, with $n\ge0$. A morphism from $(A_1,\dots,A_n)$ to $(B_1,\dots,B_m)$ is a family $f=(f_{ij})$ of morphisms $f_{ij}\colon A_j\to B_i$ of $\mathcal C$, for $1\le i\le m$ and $1\le j\le n$. The composite with $g=(g_{li})\colon(B_i)\to(C_l)$ has the entries $(gf)_{lj}=\sum_ig_{li}f_{ij}$, and the identities are the matrices with the entries $1$ on the diagonal and $0$ elsewhere. The functor $J\colon\mathcal C\to\mathrm{Mat}(\mathcal C)$ maps $A$ to the sequence $(A)$ and a morphism to the matrix with this morphism as its only entry.
:::

The multiplication of matrices is associative, because composition in $\mathcal C$ is associative and bilinear. So this is a category.

:::{prf:theorem} Properties of the additive envelope
:label: thm-additive-envelope

1. With the addition of matrices $\mathrm{Mat}(\mathcal C)$ is an additive category. The functor $J$ is additive, full, and faithful.
1. The object $(A_1,\dots,A_n)$ of $\mathrm{Mat}(\mathcal C)$ is a direct sum of the objects $JA_1,\dots,JA_n$. More generally, the concatenation of two sequences is a direct sum of them.
1. If $\mathcal C$ is a $k$-linear category for a commutative ring $k$, then $\mathrm{Mat}(\mathcal C)$ is $k$-linear, and so is $J$.

:::

:::{prf:proof}
Matrices of the same size can be added, and composition is bilinear since it is bilinear in $\mathcal C$. So $\mathrm{Mat}(\mathcal C)$ is preadditive, or $k$-linear, and $J$ has the stated properties. The empty sequence is a zero object, because its only endomorphism is $0$. Let $A=(A_1,\dots,A_n)$ and $B=(B_1,\dots,B_m)$, and let $D=(A_1,\dots,A_n,B_1,\dots,B_m)$ be the concatenation. The block matrices

$$
\begin{pmatrix}1_A\\0\end{pmatrix}\colon A\to D,\quad\begin{pmatrix}0\\1_B\end{pmatrix}\colon B\to D,\quad\begin{pmatrix}1_A&0\end{pmatrix}\colon D\to A,\quad\begin{pmatrix}0&1_B\end{pmatrix}\colon D\to B
$$

satisfy the equations of {prf:ref}`def-matrix-of-a-morphism`. So $D$ is a direct sum of $A$ and $B$, and the category is additive. The first part of (2) follows by induction.
:::

:::{prf:theorem} Universal property of the additive envelope
:label: thm-universal-property-of-the-additive-envelope

Let $\mathcal D$ be an additive category. Composition with $J$ is an equivalence from the category of additive functors $\mathrm{Mat}(\mathcal C)\to\mathcal D$ to the category of additive functors $\mathcal C\to\mathcal D$. In particular, for every additive functor $F\colon\mathcal C\to\mathcal D$ there is an additive functor $\widetilde F\colon\mathrm{Mat}(\mathcal C)\to\mathcal D$ with $\widetilde FJ\cong F$. It is unique up to isomorphism, and

$$
\widetilde F(A_1,\dots,A_n)\cong FA_1\oplus\dots\oplus FA_n .
$$

:::

:::{prf:proof}
We choose a direct sum of $FA_1,\dots,FA_n$ in $\mathcal D$ for every sequence, where the direct sum of a sequence with one element is this element. Let $\widetilde F(f)$ be the morphism with the matrix $(F(f_{ij}))$. By {prf:ref}`prop-matrices-of-morphisms` this is an additive functor, and $\widetilde FJ=F$. So composition with $J$ is essentially surjective.

Let $G$ and $H$ be additive functors from $\mathrm{Mat}(\mathcal C)$ to $\mathcal D$, and let $\alpha\colon GJ\to HJ$ be a natural transformation. By {prf:ref}`thm-additive-envelope` the object $A=(A_1,\dots,A_n)$ is a direct sum of the $JA_j$, with injections $s_j$ and projections $p_j$. If $\tau\colon G\to H$ is a natural transformation that extends $\alpha$, then $\tau_AG(s_j)=H(s_j)\alpha_{A_j}$ for all $j$. Hence $\tau_A=\sum_jH(s_j)\alpha_{A_j}G(p_j)$, and so $\tau$ is unique. We define $\tau_A$ by this formula. For a morphism $f$ from $A$ to $B=(B_1,\dots,B_m)$, where $s_i'$ and $p_i'$ are the injections and projections of $B$, we have

$$
\begin{aligned}
H(f)\tau_A&=\sum_{i,j}H(s_i')H(Jf_{ij})\alpha_{A_j}G(p_j)\\
&=\sum_{i,j}H(s_i')\alpha_{B_i}G(Jf_{ij})G(p_j)=\tau_BG(f).
\end{aligned}
$$

So $\tau$ is natural, and $\tau_{JA}=\alpha_A$. This shows that composition with $J$ is full and faithful. So it is an equivalence by {prf:ref}`thm-equivalence-criterion`.
:::

:::{prf:proposition} Additive envelopes and functors
:label: prop-additive-envelopes-and-functors

Let $F\colon\mathcal C\to\mathcal D$ be an additive functor between preadditive categories.

1. The assignments $(A_j)\mapsto(FA_j)$ and $(f_{ij})\mapsto(F(f_{ij}))$ define an additive functor $\mathrm{Mat}(F)\colon\mathrm{Mat}(\mathcal C)\to\mathrm{Mat}(\mathcal D)$ with $\mathrm{Mat}(F)J=JF$. We have $\mathrm{Mat}(1_{\mathcal C})=1$ and $\mathrm{Mat}(GF)=\mathrm{Mat}(G)\,\mathrm{Mat}(F)$ for additive functors $G\colon\mathcal D\to\mathcal E$.
1. The functor $\mathrm{Mat}(F)$ is faithful or full if and only if $F$ is. If $F$ is an equivalence, then so is $\mathrm{Mat}(F)$.

:::

:::{prf:proof}
(1) An additive functor preserves the expressions $\sum_ig_{li}f_{ij}$.

(2) The map of $\mathrm{Mat}(F)$ on morphisms is a product of the maps of $F$ on the entries. If $F$ is essentially surjective, then every sequence $(D_j)$ in $\mathcal D$ is isomorphic to a sequence $(FA_j)$, by a diagonal matrix of isomorphisms.
:::

:::{prf:corollary} Characterisation of the additive envelope
:label: cor-characterisation-of-the-additive-envelope

Let $K\colon\mathcal C\to\mathcal E$ be a full and faithful additive functor to an additive category for which every object of $\mathcal E$ is a direct sum of finitely many objects $KA$ with $A$ in $\mathcal C$. Then the functor $\widetilde K\colon\mathrm{Mat}(\mathcal C)\to\mathcal E$ of {prf:ref}`thm-universal-property-of-the-additive-envelope` is an equivalence of categories. In particular, $J\colon\mathcal C\to\mathrm{Mat}(\mathcal C)$ is an equivalence if and only if $\mathcal C$ is an additive category.
:::

:::{prf:proof}
The functor $\widetilde K$ maps the matrix $(f_{ij})$ to the morphism with the matrix $(K(f_{ij}))$. So it is full and faithful by {prf:ref}`prop-matrices-of-morphisms`, and it is essentially surjective by assumption. If $\mathcal C$ is additive, we take for $K$ the identity functor. Then $\widetilde KJ=1$, and since $\widetilde K$ is an equivalence, so is $J$. Conversely, a preadditive category that is equivalent to an additive category by an additive functor is additive.
:::

:::{prf:theorem} Matrices over a ring
:label: thm-matrices-over-a-ring

Let $R$ be a ring, and let $\Sigma R$ be the preadditive category with one object and with $R$ as its ring of endomorphisms. The category $\mathrm{Mat}(\Sigma R)$ is isomorphic to the category $\mathrm{Mat}(R)$ whose objects are the natural numbers and whose morphisms from $n$ to $m$ are the matrices with $m$ rows and $n$ columns with entries in $R$. It is equivalent to the category of free right $R$-modules of finite rank.
:::

:::{prf:proof}
A sequence of objects of $\Sigma R$ is determined by its length, and the composition of $\mathrm{Mat}(\Sigma R)$ is the multiplication of matrices. The functor that maps the object of $\Sigma R$ to the right $R$-module $R$ and $r\in R$ to the multiplication by $r$ from the left is additive, full, and faithful. Every free right module of finite rank is a direct sum of finitely many copies of $R$. So the last assertion follows from {prf:ref}`cor-characterisation-of-the-additive-envelope`.
:::

## Direct summands

:::{prf:definition} Additive Karoubi envelope
:label: def-additive-karoubi-envelope

The *additive Karoubi envelope* of $\mathcal C$ is the Karoubi envelope $\mathrm{Kar}(\mathrm{Mat}(\mathcal C))$ of its additive envelope. We write $K\colon\mathcal C\to\mathrm{Kar}(\mathrm{Mat}(\mathcal C))$ for the composite of the canonical functors. If $\mathcal C$ is a $k$-linear category for a commutative ring $k$, then so is $\mathrm{Kar}(\mathrm{Mat}(\mathcal C))$, because the condition $e'fe=f$ on a morphism $f\colon(X,e)\to(X',e')$ is $k$-linear.
:::

:::{prf:theorem} Properties of the additive Karoubi envelope
:label: thm-additive-karoubi-envelope

1. The category $\mathrm{Kar}(\mathrm{Mat}(\mathcal C))$ is additive and idempotent complete, and $K$ is additive, full, and faithful. Every object is a direct summand of a direct sum of finitely many objects $KA$ with $A$ in $\mathcal C$.
1. Let $\mathcal D$ be an idempotent complete additive category. Composition with $K$ is an equivalence from the category of additive functors $\mathrm{Kar}(\mathrm{Mat}(\mathcal C))\to\mathcal D$ to the category of additive functors $\mathcal C\to\mathcal D$.
1. Let $L\colon\mathcal C\to\mathcal D$ be a full and faithful additive functor to an idempotent complete additive category for which every object of $\mathcal D$ is a direct summand of a direct sum of finitely many objects $LA$. Then the corresponding functor $\mathrm{Kar}(\mathrm{Mat}(\mathcal C))\to\mathcal D$ is an equivalence.

:::

:::{prf:proof}
(1) This is {prf:ref}`prop-karoubi-additive` together with {prf:ref}`thm-karoubi-envelope` and {prf:ref}`thm-additive-envelope`.

(2) By {prf:ref}`thm-karoubi-universal` composition with the canonical functor is an equivalence from the category of functors $\mathrm{Kar}(\mathrm{Mat}(\mathcal C))\to\mathcal D$ to the category of functors $\mathrm{Mat}(\mathcal C)\to\mathcal D$. A functor $G$ on the Karoubi envelope is additive if its restriction to $\mathrm{Mat}(\mathcal C)$ is. Indeed, let $f$ and $g$ be morphisms $(X,e)\to(X',e')$. The object $(X,e)$ is a retract of $X$, with $i\colon(X,e)\to X$ and $r\colon X\to(X,e)$ and $ri=1$, and similarly $(X',e')$ with $i'$ and $r'$. Then $i'fr$ and $i'gr$ are morphisms of $\mathrm{Mat}(\mathcal C)$, and

$$
\begin{aligned}
G(f+g)&=G(r')G(i'fr+i'gr)G(i)\\
&=G(r')\bigl(G(i'fr)+G(i'gr)\bigr)G(i)=G(f)+G(g).
\end{aligned}
$$

So the equivalence restricts to the additive functors. We combine it with {prf:ref}`thm-universal-property-of-the-additive-envelope`.

(3) The functor $\widetilde L\colon\mathrm{Mat}(\mathcal C)\to\mathcal D$ is full and faithful by {prf:ref}`prop-matrices-of-morphisms`, and every object of $\mathcal D$ is a retract of an object $\widetilde LA$. So the assertion follows from {prf:ref}`cor-karoubi-characterisation`.
:::

:::{prf:theorem} Projectivisation
:label: thm-projectivisation

Let $\mathcal D$ be an idempotent complete additive category, let $X$ be an object of $\mathcal D$, and let $R=\mathcal D(X,X)$. Let $\mathrm{add}\,X$ be the full subcategory of the direct summands of the objects $X^n$ for $n\ge0$. The functor $\mathcal D(X,-)$ is an equivalence from $\mathrm{add}\,X$ to the category of finitely generated projective right $R$-modules. In particular, the additive Karoubi envelope of $\Sigma R$ is equivalent to the category of finitely generated projective right $R$-modules.
:::

:::{prf:proof}
The group $\mathcal D(X,Y)$ is a right $R$-module by composition. A right $R$-module is finitely generated and projective if and only if it is a direct summand of a module $R^n$ ({prf:ref}`prop-projective-modules-are-direct-summands`). So these modules form an idempotent complete additive category, and so does $\mathrm{add}\,X$. Let $L$ be the functor from $\Sigma R$ to $\mathrm{add}\,X$ that maps the object to $X$, and let $L'$ be the functor from $\Sigma R$ to the category of finitely generated projective right $R$-modules that maps the object to $R$. Both satisfy the assumptions of {prf:ref}`thm-additive-karoubi-envelope`(3). So there are equivalences $\Phi$ and $\Phi'$ from $\mathrm{Kar}(\mathrm{Mat}(\Sigma R))$ to $\mathrm{add}\,X$ and to the category of finitely generated projective right $R$-modules, with $\Phi K\cong L$ and $\Phi'K\cong L'$. The functor $\mathcal D(X,-)$ is additive, and $\mathcal D(X,-)\Phi K\cong\mathcal D(X,-)L\cong L'\cong\Phi'K$. By {prf:ref}`thm-additive-karoubi-envelope`(2) we get $\mathcal D(X,-)\Phi\cong\Phi'$, and so $\mathcal D(X,-)$ is an equivalence.
:::

:::{prf:theorem} Modules over the envelopes
:label: thm-modules-over-additive-envelopes

Let $k$ be a commutative ring and let $\mathcal C$ be a small $k$-linear category. Restriction along the canonical functors defines equivalences

$$
\mathbf{Mod}\text{-}\mathrm{Kar}(\mathrm{Mat}(\mathcal C))\to\mathbf{Mod}\text{-}\mathrm{Mat}(\mathcal C)\to\mathbf{Mod}\text{-}\mathcal C.
$$

So two small $k$-linear categories with $k$-linearly equivalent additive Karoubi envelopes have equivalent categories of modules.
:::

:::{prf:proof}
A right module over $\mathcal C$ is a $k$-linear functor from $\mathcal C$ to the opposite category of $\mathbf{Mod}_k$. This is an additive category, and it is idempotent complete by {prf:ref}`prop-idempotents-additive`, since it is abelian. So {prf:ref}`thm-universal-property-of-the-additive-envelope` and {prf:ref}`thm-additive-karoubi-envelope`(2) give equivalences for the categories of additive functors. An additive functor on $\mathrm{Mat}(\mathcal C)$ or on $\mathrm{Kar}(\mathrm{Mat}(\mathcal C))$ is $k$-linear if and only if its restriction to $\mathcal C$ is $k$-linear. By {prf:ref}`prop-linear-functors`(1) it is enough to consider the endomorphisms $r1_X$ for $r\in k$. For a direct sum they have diagonal matrices, and for a retract $Y$ of $X$ with $ji=1_Y$, where $i\colon Y\to X$ and $j\colon X\to Y$, we have $r1_Y=j(r1_X)i$.
:::

:::{prf:example} Additive envelopes
:label: ex-additive-envelopes

1. Let $R$ be a ring and $n\ge1$. The ring $M_n(R)$ of matrices of size $n$ is the ring of endomorphisms of the right $R$-module $R^n$. Every finitely generated projective right $R$-module is a direct summand of a power of $R^n$. So by {prf:ref}`thm-projectivisation` the finitely generated projective right modules over $R$ and over $M_n(R)$ form equivalent categories. These are the additive Karoubi envelopes of $\Sigma R$ and $\Sigma M_n(R)$. By {prf:ref}`thm-modules-over-additive-envelopes` the categories of all right modules over $R$ and over $M_n(R)$ are equivalent too.
1. Let $k$ be a field. The additive envelope of $\Sigma k$ is the category of vector spaces of finite dimension, up to equivalence. It is idempotent complete, since the image of an idempotent endomorphism of a vector space of finite dimension is again a vector space of finite dimension.
1. Let $k$ be a field, and let $R=k\times k$. The module $k\times0$ is projective and not free. So the additive envelope of $\Sigma R$ is not idempotent complete.
1. Let $\mathcal C$ be a category. The additive envelope of the free $\mathbb Z$-linear category $\mathbb Z[\mathcal C]$ is an additive category with a functor from $\mathcal C$, and it is universal with this property. For a category whose objects are curves and whose morphisms are surfaces with these curves as boundary, complexes in such an envelope are used to define homology groups of knots.

:::

% history

In an exercise of a book of 1964, Freyd constructed the category of the rectilinear matrices of a preadditive category, noted that it has finite products, and stated that additive functors to additive categories extend to it, uniquely up to isomorphism (Exercise 2-A, p. 60 of {cite}`Freyd1964`). The next exercise adds the direct summands to an arbitrary category (Exercise 2-B, p. 61 of {cite}`Freyd1964`). For additive categories, Bühler describes this completion and its universal property in an exposition of exact categories (Section 6 of {cite}`Buhler2010`). Bar-Natan used the category of matrices for complexes of cobordisms, and noted that it is often called the additive closure (Definition 3.2 of {cite}`BarNatan2005`). Krause uses the equivalence of {prf:ref}`thm-projectivisation`, under the name projectivisation, to study decompositions into direct sums by means of projective modules (Proposition 2.3 of {cite}`Krause2015`).

% formalisation-note

In Mathlib, the additive envelope is in `Mathlib/CategoryTheory/Preadditive/Mat.lean`, by Kim Morrison. There an object is a family of objects indexed by a finite type, and the category of matrices over a ring has the finite types as its objects. The links do not cover the statements on direct summands and on modules.
