(sec-homological-dimension)=
# Homological dimension

The projective dimension of an object $A$ of an abelian category is the largest $n$ for which there is a nonzero group $\mathrm{Ext}^n(A,B)$. If there are enough projective objects, then it is the length of a shortest projective resolution. The definition by Ext groups also makes sense in categories without projective objects. The supremum of the projective dimensions of all objects is the global dimension of the category.

This page contains the following statements.

* {prf:ref}`def-projective-dimension` and {prf:ref}`thm-characterisations-of-projective-dimension` introduce the projective and the injective dimension of an object.
* {prf:ref}`thm-projective-dimension-and-exact-sequences` and {prf:ref}`prop-projective-dimension-of-direct-sums` compare the dimensions of the objects of a short exact sequence and of direct sums.
* {prf:ref}`thm-projective-dimension-and-resolutions` is about the length of resolutions.
* {prf:ref}`def-global-dimension`, {prf:ref}`prop-global-dimension`, and {prf:ref}`thm-global-dimension-and-quotients-of-a-generator` are about the global dimension.
* {prf:ref}`thm-hereditary-categories` and {prf:ref}`thm-complexes-in-hereditary-categories` treat categories of global dimension at most $1$ and their complexes.
* {prf:ref}`ex-homological-dimension` contains examples.

Throughout, $\mathcal A$ is an abelian category ({prf:ref}`def-abelian-category`), and $\mathrm{Ext}^n$ denotes the Ext groups of {prf:ref}`def-ext-groups`. The dimensions are elements of the ordered set $\{-\infty\}\cup\mathbb N\cup\{\infty\}$, with $-\infty\pm1=-\infty$ and $\infty\pm1=\infty$. In formulas with $\operatorname{pd}(A)-1$ the value $-1$ is allowed.

## The dimension of an object

:::{prf:definition} Projective and injective dimension
:label: def-projective-dimension

Let $A$ be an object of $\mathcal A$. The *projective dimension* $\operatorname{pd}(A)$ is the supremum of the integers $n\ge0$ for which there is an object $B$ with $\mathrm{Ext}^n(A,B)\neq0$. The *injective dimension* $\operatorname{id}(A)$ is the supremum of the integers $n\ge0$ for which there is an object $B$ with $\mathrm{Ext}^n(B,A)\neq0$. The supremum of the empty set is $-\infty$.
:::

So $\operatorname{pd}(A)\le n$ if and only if $\mathrm{Ext}^i(A,B)=0$ for all objects $B$ and all $i>n$. The injective dimension of $A$ is its projective dimension in $\mathcal A^{\mathrm{op}}$. So every statement on the projective dimension has a dual one on the injective dimension. If $A\neq0$, then $\mathrm{Ext}^0(A,A)=\mathcal A(A,A)\neq0$. So $\operatorname{pd}(A)=-\infty$ if and only if $A=0$.

:::{prf:theorem} Characterisation of the projective dimension
:label: thm-characterisations-of-projective-dimension

Let $A$ be an object of $\mathcal A$ and let $n\ge0$. The following conditions are equivalent.

1. We have $\operatorname{pd}(A)\le n$.
1. We have $\mathrm{Ext}^{n+1}(A,B)=0$ for all objects $B$ of $\mathcal A$.
1. The functor $\mathrm{Ext}^n(A,-)$ is right exact.

In particular, $\operatorname{pd}(A)\le0$ if and only if $A$ is projective.
:::

:::{prf:proof}
(1) implies (2) by definition, and (2) implies (3) by the long exact sequence of {prf:ref}`thm-long-exact-sequences-of-ext`(1).

(3) implies (2). Let $\alpha\in\mathrm{Ext}^{n+1}(A,B)$. By {prf:ref}`thm-higher-extensions`(1) there is a monomorphism $i\colon B\to N$ with $i\circ\alpha=0$. Let $C$ be its cokernel. By the long exact sequence there is an element $\beta\in\mathrm{Ext}^n(A,C)$ with $\partial(\beta)=\alpha$. By (3) $\beta$ is the image of an element of $\mathrm{Ext}^n(A,N)$, and so $\alpha=\partial(\beta)=0$.

(2) implies (1). It suffices to show that (2) for $n$ implies (2) for $n+1$. Let $\alpha\in\mathrm{Ext}^{n+2}(A,B)$. As before, $\alpha=\partial(\beta)$ for an element $\beta\in\mathrm{Ext}^{n+1}(A,C)$, and this group is zero.

The last statement is {prf:ref}`thm-projective-objects-and-ext`.
:::

:::{prf:theorem} Dimensions in a short exact sequence
:label: thm-projective-dimension-and-exact-sequences

Let $0\to A'\to A\to A''\to0$ be an exact sequence in $\mathcal A$.

1. We have the inequalities

   $$
   \begin{aligned}
   \operatorname{pd}(A)&\le\max\bigl(\operatorname{pd}(A'),\operatorname{pd}(A'')\bigr),\\
   \operatorname{pd}(A'')&\le\max\bigl(\operatorname{pd}(A),\operatorname{pd}(A')+1\bigr),\\
   \operatorname{pd}(A')&\le\max\bigl(\operatorname{pd}(A),\operatorname{pd}(A'')-1\bigr).
   \end{aligned}
   $$
1. If $A$ is projective and $A''$ is not projective, then $\operatorname{pd}(A'')=\operatorname{pd}(A')+1$.

:::

:::{prf:proof}
(1) For every object $B$ the sequence

$$
\begin{aligned}
\mathrm{Ext}^{n-1}(A',B)&\to\mathrm{Ext}^n(A'',B)\to\mathrm{Ext}^n(A,B)\\
&\to\mathrm{Ext}^n(A',B)\to\mathrm{Ext}^{n+1}(A'',B)
\end{aligned}
$$

is exact. If two of the terms with a common neighbour vanish, then so does the neighbour, and this gives the three inequalities.

(2) We have $\operatorname{pd}(A)\le0$ and $\operatorname{pd}(A'')\ge1$ by {prf:ref}`thm-characterisations-of-projective-dimension`. Moreover, $A'\neq0$, because otherwise $A''\cong A$ is projective. So the second inequality gives $\operatorname{pd}(A'')\le\operatorname{pd}(A')+1$, and the third one gives $\operatorname{pd}(A')\le\operatorname{pd}(A'')-1$.
:::

:::{prf:proposition} Retracts and direct sums
:label: prop-projective-dimension-of-direct-sums

1. If $A$ is a retract of $B$, then $\operatorname{pd}(A)\le\operatorname{pd}(B)$. We have $\operatorname{pd}(A\oplus B)=\max(\operatorname{pd}(A),\operatorname{pd}(B))$.
1. Suppose that $\mathcal A$ has enough projectives and that coproducts of the shape $J$ exist and are exact in $\mathcal A$. Then $\operatorname{pd}(\coprod_{j\in J}A_j)=\sup_{j\in J}\operatorname{pd}(A_j)$ for every family $(A_j)_{j\in J}$ of objects.

:::

:::{prf:proof}
(1) If $A$ is a retract of $B$, then $\mathrm{Ext}^n(A,C)$ is a retract of $\mathrm{Ext}^n(B,C)$. The groups $\mathrm{Ext}^n(A\oplus B,C)$ are the products of $\mathrm{Ext}^n(A,C)$ and $\mathrm{Ext}^n(B,C)$.

(2) The inequality $\ge$ follows from (1). If all $A_j$ are zero, there is nothing to show. Conversely, let $\operatorname{pd}(A_j)\le n$ for all $j$ and an integer $n\ge0$. By {prf:ref}`thm-projective-dimension-and-resolutions` the objects $A_j$ have projective resolutions of length $n$. Their coproduct is a projective resolution of $\coprod_jA_j$ of length $n$, because coproducts of projective objects are projective.
:::

:::{prf:theorem} Projective dimension and resolutions
:label: thm-projective-dimension-and-resolutions

Let $A$ be an object of $\mathcal A$ and let $n\ge0$.

1. Let $0\to K\to P_{n-1}\to\cdots\to P_0\to A\to0$ be an exact sequence with projective objects $P_i$, where $K=A$ for $n=0$. Then $\operatorname{pd}(A)\le n$ if and only if $K$ is projective.
1. If $\mathcal A$ has enough projectives, then $\operatorname{pd}(A)\le n$ if and only if there is a projective resolution $P$ of $A$ with $P_i=0$ for all $i>n$. In this case $\mathrm L_iF(A)=0$ for every additive functor $F$ from $\mathcal A$ to an abelian category and all $i>n$.

:::

:::{prf:proof}
(1) Let $K_0=A$, and let $K_{i+1}$ be the kernel of the epimorphism $P_i\to K_i$. So $K_n=K$. By {prf:ref}`cor-dimension-shifting` $\mathrm{Ext}^1(K,B)\cong\mathrm{Ext}^{n+1}(A,B)$ for every object $B$. These groups vanish for all $B$ if and only if $K$ is projective, by {prf:ref}`thm-projective-objects-and-ext`, and if and only if $\operatorname{pd}(A)\le n$, by {prf:ref}`thm-characterisations-of-projective-dimension`.

(2) If $\mathcal A$ has enough projectives, then there is an exact sequence as in (1). So the first statement follows from (1). The second one holds, because $\mathrm L_iF(A)$ is the homology of the complex $F(P)$ in degree $i$.
:::

## The global dimension

:::{prf:definition} Global dimension
:label: def-global-dimension

The *global dimension* $\operatorname{gldim}(\mathcal A)$ is the supremum of the integers $n\ge0$ for which there are objects $A$ and $B$ of $\mathcal A$ with $\mathrm{Ext}^n(A,B)\neq0$. If $\mathcal A$ is not zero and the supremum is finite, then it is the homological dimension of {prf:ref}`def-projective-injective`. The category $\mathcal A$ is *semisimple* if $\operatorname{gldim}(\mathcal A)\le0$, and it is *hereditary* if $\operatorname{gldim}(\mathcal A)\le1$.
:::

:::{prf:proposition} Characterisations of the global dimension
:label: prop-global-dimension

We have

$$
\operatorname{gldim}(\mathcal A)=\sup_A\operatorname{pd}(A)=\sup_A\operatorname{id}(A),
$$

where $A$ runs through the objects of $\mathcal A$. For $n\ge0$ we have $\operatorname{gldim}(\mathcal A)\le n$ if and only if $\mathrm{Ext}^{n+1}(A,B)=0$ for all objects $A$ and $B$. The category $\mathcal A$ is semisimple if and only if every short exact sequence in $\mathcal A$ splits, and if and only if every object is projective.
:::

:::{prf:proof}
The first statement is clear from the definitions. The second one follows from {prf:ref}`thm-characterisations-of-projective-dimension`. For $n=0$ the same theorem shows that $\mathcal A$ is semisimple if and only if every object is projective. By {prf:ref}`thm-projective-objects-in-abelian-categories` this means that all short exact sequences split.
:::

:::{prf:theorem} Global dimension and quotients of a generator
:label: thm-global-dimension-and-quotients-of-a-generator

Let $\mathcal A$ be a Grothendieck category with a generator $G$, and let $n\ge0$.

1. An object $A$ of $\mathcal A$ satisfies $\operatorname{id}(A)\le n$ if and only if $\mathrm{Ext}^{n+1}(G/U,A)=0$ for all subobjects $U$ of $G$.
1. The global dimension of $\mathcal A$ is the supremum of the numbers $\operatorname{pd}(G/U)$ for the subobjects $U$ of $G$.

For the category of left modules over a ring $R$ and $G=R$ the objects $G/U$ are the cyclic modules.
:::

:::{prf:proof}
(1) The condition is necessary. Let $n=0$ and suppose that $\mathrm{Ext}^1(G/U,A)=0$ for all $U$. By the long exact sequence every morphism $U\to A$ extends to $G$. So $A$ is injective by {prf:ref}`thm-baer-criterion-in-grothendieck-categories`, and $\operatorname{id}(A)\le0$. Let $n\ge1$. There is an exact sequence $0\to A\to I\to A_1\to0$ with an injective object $I$ ({prf:ref}`thm-grothendieck-injectives`). By {prf:ref}`cor-dimension-shifting` $\mathrm{Ext}^n(X,A_1)\cong\mathrm{Ext}^{n+1}(X,A)$ for all objects $X$. So the statement for $A$ and $n$ follows from the statement for $A_1$ and $n-1$.

(2) Let $s$ be the supremum. We have $s\le\operatorname{gldim}(\mathcal A)$. If $s\le n$ for an integer $n\ge0$, then $\operatorname{id}(A)\le n$ for all objects $A$ by (1), and so $\operatorname{gldim}(\mathcal A)\le n$ by {prf:ref}`prop-global-dimension`. If $s=-\infty$, then $G=0$ and $\mathcal A=0$.
:::

## Hereditary categories

:::{prf:theorem} Hereditary abelian categories
:label: thm-hereditary-categories

The first two of the following conditions are equivalent. If $\mathcal A$ has enough projectives, then all three are equivalent.

1. The category $\mathcal A$ is hereditary.
1. For every object $A$ the functor $\mathrm{Ext}^1(A,-)$ is right exact.
1. Every subobject of a projective object is projective.

:::

:::{prf:proof}
The equivalence of (1) and (2) follows from {prf:ref}`thm-characterisations-of-projective-dimension` with $n=1$ and {prf:ref}`prop-global-dimension`. If $\mathcal A$ is hereditary and $U$ is a subobject of a projective object $P$, then the exact sequence $0\to U\to P\to P/U\to0$ and {prf:ref}`thm-projective-dimension-and-resolutions`(1) show that $U$ is projective. Conversely, suppose that (3) holds, and let $A$ be an object. If $P\to A$ is an epimorphism with a projective object $P$ and the kernel $U$, then $U$ is projective, and so $\operatorname{pd}(A)\le1$ by the same theorem.
:::

:::{prf:theorem} Complexes in a hereditary category
:label: thm-complexes-in-hereditary-categories

Let $\mathcal A$ be a hereditary abelian category, and let $X$ and $Y$ be complexes in $\mathcal A$.

1. The complex $X$ is isomorphic in $\mathrm D(\mathcal A)$ to the complex with the objects $H^n(X)$ and with zero differentials. If $X$ is bounded, then this complex is the finite direct sum $\bigoplus_nH^n(X)[-n]$.
1. If $X$ and $Y$ are bounded, then there is an isomorphism of abelian groups

   $$
   \mathrm{Hom}_{\mathrm D(\mathcal A)}(X,Y)\cong\bigoplus_{n\in\mathbb Z}\Bigl(\mathcal A\bigl(H^n(X),H^n(Y)\bigr)\oplus\mathrm{Ext}^1\bigl(H^n(X),H^{n-1}(Y)\bigr)\Bigr).
   $$

:::

:::{prf:proof}
(1) Let $n$ be an integer, and let $B^n$ be the image of $d^{n-1}\colon X^{n-1}\to X^n$. The functor $\mathrm{Ext}^1(H^n(X),-)$ is right exact, and so the class of the extension $0\to B^n\to Z^n(X)\to H^n(X)\to0$ is the image of the class of an extension

$$
0\to X^{n-1}\xrightarrow{u}E\to H^n(X)\to0
$$

under the epimorphism $X^{n-1}\to B^n$. This means that there is a morphism $v\colon E\to Z^n(X)$ that is compatible with $X^{n-1}\to B^n$ and with the identity of $H^n(X)$. Let $C_n$ be the complex with the differential $u\colon X^{n-1}\to E$ in the degrees $n-1$ and $n$ and with zero objects in the other degrees. It has the cohomology $H^n(X)$ in degree $n$, and it has no other cohomology. The epimorphism $E\to H^n(X)$ gives a quasi-isomorphism $C_n\to H^n(X)[-n]$. The identity of $X^{n-1}$ and the morphism $E\to Z^n(X)\to X^n$ give a morphism of complexes $C_n\to X$, which induces an isomorphism on $H^n$. In every degree at most two of the complexes $C_n$ are not zero, and so their direct sum $C$ exists. Its cohomology is the direct sum of the cohomology of the complexes $C_n$. So the morphism $C\to X$ is a quasi-isomorphism. The morphisms $C_n\to H^n(X)[-n]$ give a quasi-isomorphism from $C$ to the complex with the objects $H^n(X)$ and with zero differentials.

(2) By (1) we can assume that $X=\bigoplus_mA_m[-m]$ and $Y=\bigoplus_nB_n[-n]$ with finitely many nonzero objects $A_m=H^m(X)$ and $B_n=H^n(Y)$. We have $\mathrm{Hom}_{\mathrm D(\mathcal A)}(A_m[-m],B_n[-n])=\mathrm{Ext}^{m-n}(A_m,B_n)$. This group is zero unless $m-n\in\{0,1\}$.
:::

:::{prf:example} Categories of small and of infinite dimension
:label: ex-homological-dimension

1. The category of vector spaces over a field is semisimple.
1. Subgroups of free abelian groups are free. So $\mathbf{Ab}$ is hereditary, and its global dimension is $1$, because $\mathrm{Ext}^1(\mathbb Z/2,\mathbb Z)\neq0$. Every complex of abelian groups is isomorphic in the derived category to its cohomology, considered as a complex with zero differentials. This isomorphism is not natural, since by {prf:ref}`thm-complexes-in-hereditary-categories`(2) there are nonzero morphisms that are zero on cohomology.
1. Let $\mathcal A$ be the category of finite abelian groups. It has no nonzero projective object ({prf:ref}`ex-projective-objects`), but its global dimension is $1$. An extension of finite abelian groups is finite, and so the groups $\mathrm{Ext}^1$ of $\mathcal A$ and of $\mathbf{Ab}$ agree. Hence the functors $\mathrm{Ext}^1(A,-)$ are right exact on $\mathcal A$, and $\mathcal A$ is hereditary. Every nonzero object has the projective dimension $1$.
1. The $\mathbb Z/4$-module $\mathbb Z/2$ has infinite projective dimension. It is not projective, since it is not a direct summand of a free module. In the exact sequence $0\to\mathbb Z/2\to\mathbb Z/4\to\mathbb Z/2\to0$ the module in the middle is projective. So $d=\operatorname{pd}(\mathbb Z/2)$ satisfies $d=d+1$ and $d\ge1$ by {prf:ref}`thm-projective-dimension-and-exact-sequences`(2), and $d=\infty$.

:::

% history

Cartan and Eilenberg study the dimension of modules, with the equivalence of the conditions on Ext groups and on resolutions (Chapter VI, Proposition 2.1 of {cite}`CartanEilenberg1956`). Chen and Krause define the projective and the global dimension of an abelian category by Ext groups, and prove the characterisation of {prf:ref}`thm-characterisations-of-projective-dimension` without the assumption that there are projective objects (Section 1.5 of {cite}`ChenKrause2010`). Kanda defines the injective and the global dimension in the same way, and shows that the global dimension of a locally noetherian Grothendieck category is the global dimension of its category of noetherian objects (Proposition 2.8 of {cite}`Kanda2021`). Both texts give other values to the dimensions of zero objects than this page. The description of the derived category of a hereditary abelian category is taken from the notes of Krause (Section 1.6 of {cite}`Krause2007`). The statement on cyclic modules is in the Stacks Project. Its proof uses a lemma on unions of well-ordered families of submodules, for which the Stacks Project refers to a paper of Auslander (Tags 0D1U and 065T of {cite}`StacksProject`).

% formalisation-note

In Mathlib, the projective and the injective dimension are in the files `Mathlib/CategoryTheory/Abelian/Projective/Dimension.lean`, by Joël Riou and Nailin Guan, and `Mathlib/CategoryTheory/Abelian/Injective/Dimension.lean`, by Nailin Guan. The links cover the definition, the inequalities for short exact sequences, and retracts and direct sums of two objects. The characterisation by resolutions of finite length is in `Mathlib/CategoryTheory/ObjectProperty/HasFiniteResolution/Projective.lean`, by Yongle Hu, and the criterion for the injective dimension of modules by the quotients of the ring is in `Mathlib/Algebra/Category/ModuleCat/Ext/Baer.lean`, by Nailin Guan. The links do not cover the global dimension and the statements on hereditary categories.
