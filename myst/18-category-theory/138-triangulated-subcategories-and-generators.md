(sec-triangulated-subcategories-and-generators)=
# Triangulated subcategories and generators

A triangulated subcategory is a full subcategory of a triangulated category that is closed under shifts and under extensions in distinguished triangles. For example, the acyclic complexes form a triangulated subcategory of the homotopy category of complexes in an abelian category. A class of objects generates a triangulated category if every object is a direct summand of an iterated extension of finite direct sums of shifts of objects of the class.

This page contains the following statements.

* {prf:ref}`def-triangulated-subcategory` introduces triangulated and thick subcategories, and {prf:ref}`thm-triangulated-structure-of-a-subcategory` contains their basic properties.
* {prf:ref}`prop-operations-on-triangulated-subcategories` is about intersections, inverse images, and images, and {prf:ref}`prop-kernels-are-thick-subcategories` about kernels of functors.
* {prf:ref}`def-extension-product` introduces the product of two classes of objects by extensions. {prf:ref}`thm-extension-product-is-associative` contains its properties.
* {prf:ref}`def-generation-in-steps` introduces generation in steps, and {prf:ref}`thm-thick-closure` describes the smallest thick subcategory that contains a class of objects.
* {prf:ref}`def-classical-and-strong-generators` introduces classical and strong generators. {prf:ref}`prop-classical-generators-are-strong` compares them.
* {prf:ref}`ex-generators-of-derived-categories` is about the derived category of a field.

We use the notation of [](#sec-triangulated-categories). We identify a full subcategory of a category $\mathcal C$ with its class of objects.

## Triangulated subcategories

:::{prf:definition} Triangulated subcategory and thick subcategory
:label: def-triangulated-subcategory

Let $\mathcal C$ be a pretriangulated category. A *triangulated subcategory* of $\mathcal C$ is a full subcategory $\mathcal S$ with the following properties.

1. It contains the zero objects, and every object that is isomorphic to an object of $\mathcal S$ belongs to $\mathcal S$.
1. If $X$ belongs to $\mathcal S$, then so does $X[n]$ for every $n\in\mathbb Z$.
1. If $X\to Y\to Z\to X[1]$ is a distinguished triangle and $X$ and $Z$ belong to $\mathcal S$, then so does $Y$.

A triangulated subcategory $\mathcal S$ is *thick* if every retract of an object of $\mathcal S$ belongs to $\mathcal S$.
:::

A retract $X$ of an object $Y$ of a pretriangulated category is a direct summand, $Y\cong X\oplus X'$, by {prf:ref}`prop-weak-kernels-in-triangulated-categories`. The thick subcategories of an additive category in the sense of {prf:ref}`def-thick-subcategory` are a different notion.

:::{prf:theorem} Triangulated structure of a subcategory
:label: thm-triangulated-structure-of-a-subcategory

Let $\mathcal S$ be a triangulated subcategory of a pretriangulated category $\mathcal C$.

1. If two of the objects $X$, $Y$, and $Z$ in a distinguished triangle $X\to Y\to Z\to X[1]$ belong to $\mathcal S$, then so does the third.
1. Finite direct sums of objects of $\mathcal S$ belong to $\mathcal S$.
1. With the shifts of $\mathcal C$ and the distinguished triangles of $\mathcal C$ whose objects belong to $\mathcal S$, the category $\mathcal S$ is pretriangulated, and the inclusion $\mathcal S\to\mathcal C$ is a triangulated functor. If $\mathcal C$ is a triangulated category, then so is $\mathcal S$.
1. A functor $F\colon\mathcal B\to\mathcal S$ on a pretriangulated category that commutes with shifts is triangulated if and only if its composite with the inclusion is triangulated.

:::

:::{prf:proof}
(1) By rotation the triangles $Z[-1]\to X\to Y\to Z[-1][1]$ and $Y\to Z\to X[1]\to Y[1]$ with suitable arrows are distinguished. So $X$ belongs to $\mathcal S$ if $Y$ and $Z$ do, and $Z$ belongs to $\mathcal S$ if $X$ and $Y$ do.

(2) The object $X\oplus Z$ is part of a distinguished triangle $X\to X\oplus Z\to Z\to X[1]$.

(3) The shifts restrict to $\mathcal S$ by {prf:ref}`prop-operations-on-commutation-structures`(4). By (1) every arrow of $\mathcal S$ is the first arrow of a distinguished triangle with objects in $\mathcal S$. The other axioms hold in $\mathcal S$, because $\mathcal S$ is a full subcategory. The octahedron axiom follows from {prf:ref}`thm-transfer-of-triangulated-structures`(1).

(4) This is a case of {prf:ref}`prop-properties-of-triangulated-functors`(4).
:::

:::{prf:proposition} Operations on triangulated subcategories
:label: prop-operations-on-triangulated-subcategories

Let $\mathcal C$ and $\mathcal D$ be pretriangulated categories.

1. The intersection of a family of triangulated subcategories of $\mathcal C$ is a triangulated subcategory. It is thick if all of them are thick.
1. Let $F\colon\mathcal C\to\mathcal D$ be a triangulated functor and let $\mathcal S$ be a triangulated subcategory of $\mathcal D$. The objects $X$ of $\mathcal C$ with $FX\in\mathcal S$ form a triangulated subcategory $F^{-1}(\mathcal S)$, which is thick if $\mathcal S$ is.
1. Let $F\colon\mathcal C\to\mathcal D$ be a full triangulated functor and let $\mathcal S$ be a triangulated subcategory of $\mathcal C$. The objects of $\mathcal D$ that are isomorphic to $FX$ for an object $X$ of $\mathcal S$ form a triangulated subcategory of $\mathcal D$.

:::

:::{prf:proof}
(1) and (2) follow from the definitions.

(3) Only the third condition of {prf:ref}`def-triangulated-subcategory` needs a proof. Let $FX\to Y\to FZ\xrightarrow{h}(FX)[1]$ be a distinguished triangle with $X$ and $Z$ in $\mathcal S$. As $F$ is full and commutes with shifts, $h$ corresponds to $F(h')$ for an arrow $h'\colon Z\to X[1]$. There is a distinguished triangle $X\to Y'\to Z\xrightarrow{h'}X[1]$, and $Y'$ belongs to $\mathcal S$. The two triangles with the third arrow $h$ are isomorphic by {prf:ref}`prop-comparison-of-distinguished-completions` and rotation. So $Y\cong FY'$.
:::

:::{prf:proposition} Kernels of functors
:label: prop-kernels-are-thick-subcategories

Let $\mathcal C$ be a pretriangulated category.

1. If $F\colon\mathcal C\to\mathcal D$ is a triangulated functor, then the objects $X$ of $\mathcal C$ with $FX=0$ form a thick subcategory of $\mathcal C$. It is called the *kernel* of $F$.
1. If $H\colon\mathcal C\to\mathcal A$ is a homological functor, then the objects $X$ of $\mathcal C$ with $H^n(X)=0$ for all $n\in\mathbb Z$ form a thick subcategory of $\mathcal C$. It is called the *kernel* of $H$.

:::

:::{prf:proof}
(1) The zero objects form a thick subcategory of $\mathcal D$. For if $X$ and $Z$ are zero objects in a distinguished triangle, then the zero morphism to the triangle of zero objects shows that $Y$ is a zero object. So we may apply {prf:ref}`prop-operations-on-triangulated-subcategories`(2).

(2) The first two conditions follow from the definition of $H^n$. The third one follows from the long exact sequence of {prf:ref}`thm-long-exact-sequence-of-a-homological-functor`. A retract of a zero object is a zero object.
:::

## Extensions and generators

:::{prf:definition} Product by extensions
:label: def-extension-product

Let $\mathcal P$ and $\mathcal Q$ be classes of objects of a pretriangulated category $\mathcal C$. The class $\mathcal P*\mathcal Q$ consists of the objects $X$ for which there is a distinguished triangle

$$
P\longrightarrow X\longrightarrow Q\longrightarrow P[1]
$$

with $P\in\mathcal P$ and $Q\in\mathcal Q$.
:::

The class $\mathcal P*\mathcal Q$ is closed under isomorphisms, and it does not change if we replace $\mathcal P$ and $\mathcal Q$ by the classes of all objects that are isomorphic to their elements. A full subcategory $\mathcal S$ that is closed under isomorphisms and shifts and contains the zero objects is a triangulated subcategory if and only if $\mathcal S*\mathcal S\subseteq\mathcal S$.

:::{prf:theorem} Properties of the product by extensions
:label: thm-extension-product-is-associative

Let $\mathcal P$, $\mathcal Q$, and $\mathcal R$ be classes of objects of a pretriangulated category $\mathcal C$. Let $\mathrm{smd}(\mathcal P)$ be the class of all retracts of objects of $\mathcal P$.

1. If $\mathcal C$ is a triangulated category, then $(\mathcal P*\mathcal Q)*\mathcal R=\mathcal P*(\mathcal Q*\mathcal R)$.
1. If $\mathcal P$ and $\mathcal Q$ are closed under finite direct sums or under shifts, then so is $\mathcal P*\mathcal Q$. If $\mathcal Q$ contains a zero object, then $\mathcal P\subseteq\mathcal P*\mathcal Q$, and if $\mathcal P$ contains a zero object, then $\mathcal Q\subseteq\mathcal P*\mathcal Q$.
1. We have $\mathrm{smd}(\mathcal P)*\mathrm{smd}(\mathcal Q)\subseteq\mathrm{smd}(\mathcal P*\mathcal Q)$.

:::

:::{prf:proof}
(1) Let $X$ belong to the left-hand side. So there are distinguished triangles $U\xrightarrow{u}X\to R\to U[1]$ and $P\xrightarrow{p}U\to Q\to P[1]$ with $P\in\mathcal P$, $Q\in\mathcal Q$, and $R\in\mathcal R$. The octahedron axiom for the arrows $p$ and $u$ gives distinguished triangles $P\xrightarrow{up}X\to V\to P[1]$ and $Q\to V\to R\to Q[1]$. So $X$ belongs to the right-hand side. The other inclusion follows from this one for the opposite category, because the distinguished triangles of $\mathcal C^{\mathrm{op}}$ are the opposites of those of $\mathcal C$ and the product for $\mathcal C^{\mathrm{op}}$ is $\mathcal Q*\mathcal P$.

(2) Finite direct sums and shifts of distinguished triangles are distinguished by {prf:ref}`prop-sums-in-pretriangulated-categories` and {prf:ref}`prop-shifts-of-distinguished-triangles`. The triangles $P\xrightarrow{1}P\to0\to P[1]$ and $0\to Q\xrightarrow{1}Q\to0[1]$ are distinguished.

(3) Let $X\to E\to Y\to X[1]$ be a distinguished triangle with $X\in\mathrm{smd}(\mathcal P)$ and $Y\in\mathrm{smd}(\mathcal Q)$. There are objects $X'$ and $Y'$ with $X\oplus X'\in\mathcal P$ and $Y\oplus Y'\in\mathcal Q$, up to isomorphism. The direct sum of the given triangle with the triangles $X'\to X'\to0\to X'[1]$ and $0\to Y'\to Y'\to0[1]$ is distinguished, and so $E\oplus X'\oplus Y'$ belongs to $\mathcal P*\mathcal Q$.
:::

:::{prf:definition} Generation in steps
:label: def-generation-in-steps

Let $\mathcal P$ be a class of objects of a pretriangulated category $\mathcal C$. Let $\langle\mathcal P\rangle_1$ be the class of all retracts of finite direct sums of objects $P[n]$ with $P\in\mathcal P$ and $n\in\mathbb Z$, and let

$$
\langle\mathcal P\rangle_{k+1}=\mathrm{smd}\bigl(\langle\mathcal P\rangle_1*\langle\mathcal P\rangle_k\bigr)\quad\text{for }k\ge1,\qquad\langle\mathcal P\rangle=\bigcup_{k\ge1}\langle\mathcal P\rangle_k .
$$

:::

:::{prf:theorem} Smallest thick subcategory
:label: thm-thick-closure

Let $\mathcal P$ be a class of objects of a triangulated category $\mathcal C$.

1. We have $\langle\mathcal P\rangle_k\subseteq\langle\mathcal P\rangle_{k+1}$ and $\mathrm{smd}(\langle\mathcal P\rangle_j*\langle\mathcal P\rangle_k)=\langle\mathcal P\rangle_{j+k}$ for all $j,k\ge1$.
1. The class $\langle\mathcal P\rangle$ is a thick subcategory of $\mathcal C$. It is contained in every thick subcategory that contains $\mathcal P$.

:::

:::{prf:proof}
(1) The empty sum is a zero object. So $0\in\langle\mathcal P\rangle_1$, and the first assertion follows from {prf:ref}`thm-extension-product-is-associative`(2). We write $\mathcal P_k$ for $\langle\mathcal P\rangle_k$, and we prove the second assertion by induction on $j$. For $j=1$ it is the definition. We have $\mathrm{smd}(\mathrm{smd}(\mathcal Q))=\mathrm{smd}(\mathcal Q)$ for every class $\mathcal Q$. So {prf:ref}`thm-extension-product-is-associative`(3) shows that $\mathrm{smd}(\mathrm{smd}(\mathcal Q)*\mathrm{smd}(\mathcal R))=\mathrm{smd}(\mathcal Q*\mathcal R)$. With the associativity we obtain

$$
\begin{aligned}
\mathrm{smd}(\mathcal P_{j+1}*\mathcal P_k)&=\mathrm{smd}\bigl(\mathcal P_1*\mathcal P_j*\mathcal P_k\bigr)=\mathrm{smd}\bigl(\mathcal P_1*\mathrm{smd}(\mathcal P_j*\mathcal P_k)\bigr)\\
&=\mathrm{smd}(\mathcal P_1*\mathcal P_{j+k})=\mathcal P_{j+k+1}.
\end{aligned}
$$

(2) By {prf:ref}`thm-extension-product-is-associative`(2) every class $\mathcal P_k$ is closed under shifts, and it is closed under retracts by definition. So $\langle\mathcal P\rangle$ has these properties, and it contains the zero objects. By (1) we have $\langle\mathcal P\rangle*\langle\mathcal P\rangle\subseteq\langle\mathcal P\rangle$. So $\langle\mathcal P\rangle$ is a thick subcategory. A thick subcategory that contains $\mathcal P$ contains $\mathcal P_1$ and, by induction, every $\mathcal P_k$.
:::

:::{prf:definition} Classical and strong generators
:label: def-classical-and-strong-generators

Let $\mathcal C$ be a triangulated category. A class $\mathcal P$ of objects of $\mathcal C$ is a *classical generator* of $\mathcal C$ if $\langle\mathcal P\rangle=\mathcal C$, and it is a *strong generator* if $\langle\mathcal P\rangle_k=\mathcal C$ for some $k\ge1$. An object $G$ is a classical or strong generator if the class $\{G\}$ is one.
:::

:::{prf:proposition} Comparison of generators
:label: prop-classical-generators-are-strong

Let $\mathcal C$ be a triangulated category.

1. Every strong generator is a classical generator.
1. Let $\mathcal P$ be a classical generator. If $X$ is an object with $\mathcal C(P,X[n])=0$ for all $P\in\mathcal P$ and $n\in\mathbb Z$, then $X=0$.
1. If $\mathcal C$ has a strong generator that is an object, then every classical generator that is an object is a strong generator.
1. Let $F,F'\colon\mathcal C\to\mathcal D$ be triangulated functors to a pretriangulated category, and let $\tau\colon F\to F'$ be a natural transformation that commutes with shifts. If $\tau_P$ is an isomorphism for every element $P$ of a classical generator, then $\tau$ is an isomorphism.

:::

:::{prf:proof}
(1) This follows from the definitions.

(2) The functor $\mathcal C(-,X)$ is cohomological by {prf:ref}`thm-representable-functors-are-homological`. So the objects $Y$ with $\mathcal C(Y,X[n])=0$ for all $n$ form a thick subcategory by {prf:ref}`prop-kernels-are-thick-subcategories`(2). It contains $\mathcal P$, and hence it contains $X$. So $1_X=0$.

(3) Let $\langle G\rangle_k=\mathcal C$ and let $E$ be a classical generator. There is an integer $m$ with $G\in\langle E\rangle_m$. Then $\langle G\rangle_1\subseteq\langle E\rangle_m$, and $\langle G\rangle_k\subseteq\langle E\rangle_{km}$ by {prf:ref}`thm-thick-closure`(1).

(4) The objects $X$ for which $\tau_X$ is an isomorphism form a thick subcategory. They are closed under shifts since $\tau$ commutes with shifts. For the third condition we apply {prf:ref}`thm-isomorphisms-of-distinguished-triangles` to the morphism $F(T)\to F'(T)$ for a distinguished triangle $T$. A retract of an isomorphism is an isomorphism.
:::

:::{prf:example} Generators of derived categories
:label: ex-generators-of-derived-categories

1. Let $\mathcal A$ be an abelian category. The complexes $A[0]$ with $A\in\mathcal A$ form a classical generator of $\mathrm D^b(\mathcal A)$. For let $X$ be an object of $\mathrm D^b(\mathcal A)$ whose cohomology is concentrated in $k$ degrees with $k\ge1$. By {prf:ref}`thm-truncations-in-the-derived-category`(3) there is a distinguished triangle whose third object is $H^n(X)[-n]$ for the highest of these degrees and whose first object has cohomology in $k-1$ degrees. By induction $X\in\langle\mathcal A\rangle_k$.
1. Let $\mathcal A$ be the category of finite-dimensional vector spaces over a field $K$. Every complex $X$ in $\mathcal A$ is the direct sum of the complexes $H^n(X)[-n]$ and of contractible complexes. So every object of $\mathrm D^b(\mathcal A)$ is isomorphic to a finite direct sum of complexes $K[n]$, and $K$ is a strong generator with $\langle K\rangle_1=\mathrm D^b(\mathcal A)$.
1. Let $\mathcal A$ be as in (2). The objects $X$ of $\mathrm D^b(\mathcal A)$ for which $\sum_n\dim H^n(X)$ is even form a triangulated subcategory, because the Euler characteristic $\sum_n(-1)^n\dim H^n$ is additive for distinguished triangles. It is not thick, since it contains $K\oplus K$ but not $K$.
1. Let $\mathcal A$ be an abelian category. The acyclic complexes form a thick subcategory of $\mathrm K(\mathcal A)$. It is the kernel of the homological functor $H^0$ and also the kernel of $\mathrm K(\mathcal A)\to\mathrm D(\mathcal A)$.

:::

% history

Verdier defines full triangulated subcategories and calls such a subcategory saturated if it contains the direct summands of its objects (Chapter II, Sections 2.1.5–2.1.6 of {cite}`Verdier1996`). Bondal and Van den Bergh use the name epaisse, and they report that Rickard proved the equivalence of this condition with an earlier definition by Verdier (Section 2.1 of {cite}`BondalVandenBergh2003`). Krause calls such subcategories thick, and notes that the kernel of an exact functor is an example (Section 4.5 of {cite}`Krause2010`). Yekutieli uses the name saturated for the same condition (Definition 5.3.19 of {cite}`Yekutieli2020`). The Stacks Project explains the different names (Tag 05RB of {cite}`StacksProject`).

Beilinson, Bernstein, and Deligne introduce the product of classes of objects by extensions, and they prove that it is associative (Lemma 1.3.10 of {cite}`BeilinsonBernsteinDeligne1982`). Bondal and Van den Bergh define strong generators with this product (Definition 2.2.3 of {cite}`BondalVandenBergh2003`). They show that the bounded derived category of coherent sheaves on a smooth proper variety has a strong generator. Rouquier defines the dimension of a triangulated category as the smallest integer $d$ for which there is an object $G$ with $\langle G\rangle_{d+1}=\mathcal C$ (Definition 3.1 of {cite}`Rouquier2008`).

% formalisation-note

In Mathlib, Joël Riou formalises triangulated subcategories in `Mathlib/CategoryTheory/Triangulated/Subcategory.lean`. The file contains also the product by extensions. Generators are in `Generators.lean` by Justus Springer in the same directory. The first step of the generation has the index $0$ in Mathlib and the index $1$ on this page. The operations of {prf:ref}`prop-operations-on-triangulated-subcategories`, with the intersection of two subcategories, are instances without names in `Subcategory.lean`. The links do not cover this proposition, part (1) of {prf:ref}`prop-kernels-are-thick-subcategories`, parts (2)–(4) of {prf:ref}`prop-classical-generators-are-strong`, and the examples.
