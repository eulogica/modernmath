(sec-pseudo-elements)=
# Pseudo-elements

A pseudo-element of an object $A$ of an abelian category is a morphism to $A$, up to a relation that identifies two morphisms when they agree after composition with epimorphisms. Pseudo-elements replace elements in proofs of diagram lemmas. Morphisms act on them, and the action detects zero morphisms, monomorphisms, epimorphisms, and exact sequences. The pseudo-elements of $A$ correspond to the subobjects of $A$, and this explains which rules hold and which rules fail.

This page contains the following statements.

* {prf:ref}`def-pseudo-element` introduces pseudo-elements, and {prf:ref}`thm-pseudo-elements-and-subobjects` identifies them with subobjects.
* {prf:ref}`thm-rules-for-pseudo-elements` describes the properties of morphisms and sequences that are detected by pseudo-elements.
* {prf:ref}`prop-differences-of-pseudo-elements` is a substitute for the difference of two elements, and {prf:ref}`prop-pseudo-elements-of-pullbacks` is about pullbacks.
* {prf:ref}`ex-pseudo-elements` shows that pseudo-elements do not determine morphisms and do not have sums.

Throughout, $\mathcal A$ is an abelian category ({prf:ref}`def-abelian-category`). The generalised elements of {prf:ref}`def-generalised-element` are morphisms to $A$ without any identification.

:::{prf:definition} Pseudo-element
:label: def-pseudo-element

Let $A$ be an object of $\mathcal A$. Two morphisms $x\colon X\to A$ and $y\colon Y\to A$ are *pseudo-equal* if there are an object $Z$ and epimorphisms $p\colon Z\to X$ and $q\colon Z\to Y$ with $xp=yq$. A *pseudo-element* of $A$ is a class of pseudo-equal morphisms to $A$. We write $x\in^*A$ for a pseudo-element with the representative $x$. The class of the zero morphisms is written $0$. For a morphism $f\colon A\to B$ the pseudo-element $f(x)$ of $B$ is the class of $fx$.
:::

If $xp=yq$, then $fxp=fyq$. So $f(x)$ is well defined, once pseudo-equality is known to be an equivalence relation. This is part of the following theorem. The rules $(gf)(x)=g(f(x))$ and $f(0)=0$ are clear.

:::{prf:theorem} Pseudo-elements and subobjects
:label: thm-pseudo-elements-and-subobjects

Two morphisms $x\colon X\to A$ and $y\colon Y\to A$ are pseudo-equal if and only if they have the same image. So pseudo-equality is an equivalence relation, and $x\mapsto\mathrm{im}(x)$ is a bijection from the pseudo-elements of $A$ to the subobjects of $A$. The pseudo-element $0$ corresponds to the subobject $0$. For a morphism $f\colon A\to B$, the map $x\mapsto f(x)$ corresponds to the map that takes a subobject $U$ of $A$ to its image $f(U)$ in $B$.
:::

:::{prf:proof}
Composition with an epimorphism does not change the image of a morphism. So if $xp=yq$ with epimorphisms $p$ and $q$, then $x$ and $y$ have the same image. Conversely, let $I$ be the image of both morphisms, and let $x'\colon X\to I$ and $y'\colon Y\to I$ be the epimorphisms with the composites $x$ and $y$. Let $Z$ be the pullback of $x'$ and $y'$. The projections $p\colon Z\to X$ and $q\colon Z\to Y$ are epimorphisms by {prf:ref}`thm-squares-and-exact-sequences`, and $xp=yq$. So $x$ and $y$ are pseudo-equal. The other assertions follow, because every subobject is the image of a monomorphism that represents it, and the image of $fx$ is the image of the restriction of $f$ to the image of $x$.
:::

:::{prf:theorem} Rules for pseudo-elements
:label: thm-rules-for-pseudo-elements

Let $f\colon A\to B$ and $g\colon B\to C$ be morphisms of $\mathcal A$.

1. The morphism $f$ is zero if and only if $f(x)=0$ for all $x\in^*A$.
1. The following conditions are equivalent: $f$ is a monomorphism; for $x\in^*A$, $f(x)=0$ implies $x=0$; for $x,y\in^*A$, $f(x)=f(y)$ implies $x=y$.
1. The morphism $f$ is an epimorphism if and only if for every $y\in^*B$ there is $x\in^*A$ with $f(x)=y$.
1. The sequence $A\xrightarrow{f}B\xrightarrow{g}C$ is exact if and only if $gf=0$ and for every $y\in^*B$ with $g(y)=0$ there is $x\in^*A$ with $f(x)=y$.

:::

:::{prf:proof}
A morphism is pseudo-equal to a zero morphism if and only if it is zero, because its image is zero.

(1) If $f\neq0$, then $f(1_A)\neq0$.

(2) Let $f$ be a monomorphism. If $fxp=fyq$ with epimorphisms $p$ and $q$, then $xp=yq$. So the third condition holds. It implies the second one, since $f(0)=0$. If the second condition holds, then the kernel $k$ of $f$ satisfies $f(k)=0$. So $k=0$, and $f$ is a monomorphism.

(3) Let $f$ be an epimorphism and let $y\colon Y\to B$ be a morphism. In the pullback of $f$ and $y$ the projection to $Y$ is an epimorphism, and the projection $x$ to $A$ satisfies $f(x)=y$. Conversely, suppose that $f(x)=1_B$ for some $x$. Then $fxp=q$ with epimorphisms $p$ and $q$, and so $f$ is an epimorphism.

(4) Let the sequence be exact, and let $g(y)=0$, so that $gy=0$. By {prf:ref}`prop-generalised-elements`(3) there are an epimorphism $q$ and a morphism $x$ with $yq=fx$. So $f(x)=y$. Conversely, suppose that the condition holds, and let $k\colon K\to B$ be a kernel of $g$. There is $x$ with $f(x)=k$, that is, $fxp=kq$ with epimorphisms $p$ and $q$. So the image of $f$ contains the image of $kq$, which is $K$. It is contained in $K$ because $gf=0$.
:::

:::{prf:proposition} Differences
:label: prop-differences-of-pseudo-elements

Let $f\colon A\to B$ be a morphism of $\mathcal A$, and let $x,y\in^*A$ with $f(x)=f(y)$. There is $z\in^*A$ with $f(z)=0$ such that for every morphism $g\colon A\to D$ we have $g(z)=g(x)$ if $g(y)=0$, and $g(z)=g(y)$ if $g(x)=0$.
:::

:::{prf:proof}
Let $x$ and $y$ be represented by $x\colon X\to A$ and $y\colon Y\to A$. There are epimorphisms $p\colon Z\to X$ and $q\colon Z\to Y$ with $fxp=fyq$. Let $z=xp-yq$. Then $fz=0$. If $g(y)=0$, then $gy=0$ and $gz=gxp$, which is pseudo-equal to $gx$. If $g(x)=0$, then $gz=-gyq$, and this morphism has the same image as $gy$.
:::

:::{prf:proposition} Pseudo-elements of a pullback
:label: prop-pseudo-elements-of-pullbacks

Let $P$ be the pullback of $f\colon A\to C$ and $g\colon B\to C$, with the projections $p_A$ and $p_B$. For all $x\in^*A$ and $y\in^*B$ with $f(x)=g(y)$ there is $z\in^*P$ with $p_A(z)=x$ and $p_B(z)=y$.
:::

:::{prf:proof}
There are epimorphisms $p$ and $q$ with the same source $Z$ and with $fxp=gyq$. The morphism $z\colon Z\to P$ with $p_Az=xp$ and $p_Bz=yq$ represents a pseudo-element with the required properties.
:::

The pseudo-element $z$ of {prf:ref}`prop-pseudo-elements-of-pullbacks` is not unique in general. This is shown in part (3) of the following example.

:::{prf:example} Limits of the method
:label: ex-pseudo-elements

1. For a ring $R$, two homomorphisms $x\colon X\to A$ and $y\colon Y\to A$ of $R$-modules are pseudo-equal if and only if $x(X)=y(Y)$. An element $a$ of $A$ gives the pseudo-element of the homomorphism $R\to A$ with $1\mapsto a$, which corresponds to the submodule generated by $a$. So the elements $a$ and $-a$ give the same pseudo-element.
1. The morphisms $f$ and $-f$ act in the same way on pseudo-elements. So a morphism is not determined by its action. A diagram that commutes on pseudo-elements need not commute.
1. Let $\mathcal A$ be the category of vector spaces over a field $k$ with at least three elements, and let $\lambda\in k$ be different from $0$ and $1$. The product $k\oplus k$ is the pullback of $k\to0\leftarrow k$. The homomorphisms $t\mapsto(t,t)$ and $t\mapsto(t,\lambda t)$ from $k$ to $k\oplus k$ represent different pseudo-elements, since their images are different lines. Both have the image $1_k$ under both projections.
1. Pseudo-elements cannot be added. For the pseudo-element $x$ of $1_k$ in (3), the sums $1_k+1_k$ and $1_k+(-1_k)$ of representatives of $x$ are not pseudo-equal if $2\neq0$ in $k$. {prf:ref}`prop-differences-of-pseudo-elements` is used in place of the difference.

:::

% history

Borceux works with pseudo-elements (Section 1.9 of {cite}`Borceux1994Vol2`) and uses them to prove the diagram lemmas (Section 1.10 of {cite}`Borceux1994Vol2`). The rules on this page are the ones in the file of Mathlib on pseudo-elements, which refers to this book. Bergman mentions the generalised members of Mac Lane's book and embedding theorems as two ways to chase elements in a general abelian category (Section 1 of {cite}`Bergman2012`). A counterexample in Mathlib, on which {prf:ref}`ex-pseudo-elements`(3) is modelled, was written to correct the assertion that the pseudo-element of a pullback is unique. Its documentation credits a discussion on MathOverflow.

% formalisation-note

In Mathlib, pseudo-elements are in `Mathlib/CategoryTheory/Abelian/Pseudoelements.lean`, by Markus Himmel, and the counterexample is in `Counterexamples/Pseudoelement.lean`, by Riccardo Brasca. The links do not cover the comparison with subobjects for general abelian categories. For modules Mathlib has one direction of it.
