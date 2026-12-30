(sec-t-structures)=
# t-structures

A t-structure on a triangulated category consists of two subcategories that play the roles of the complexes with cohomology in degrees at most $0$ and at least $0$. It gives truncation functors, and every object is an extension of a truncation from above by a truncation from below. The example that motivates the definition is the derived category of an abelian category with the canonical truncations.

This page contains the following statements.

* {prf:ref}`def-t-structure` introduces t-structures, and {prf:ref}`prop-translates-of-a-t-structure` contains first consequences.
* {prf:ref}`thm-truncation-functors` constructs the truncation functors.
* {prf:ref}`thm-orthogonality-for-t-structures` characterises the two subcategories by orthogonality.
* {prf:ref}`thm-composition-of-truncations` is about composites of truncation functors.
* {prf:ref}`def-bounded-objects-of-a-t-structure` and {prf:ref}`prop-bounded-objects-of-a-t-structure` are about bounded objects.
* {prf:ref}`thm-t-structure-of-a-torsion-theory` constructs a t-structure from a torsion theory, and {prf:ref}`ex-t-structures` contains other examples.

We use the notation of [](#sec-triangulated-categories). We identify a full subcategory with its class of objects, and all subcategories on this page are closed under isomorphisms.

## Definition and truncation functors

:::{prf:definition} t-structure
:label: def-t-structure

Let $\mathcal C$ be a pretriangulated category. A *t-structure* on $\mathcal C$ is a pair $(\mathcal C^{\le0},\mathcal C^{\ge0})$ of full subcategories that are closed under isomorphisms and have the following properties, where for $n\in\mathbb Z$ the subcategories $\mathcal C^{\le n}$ and $\mathcal C^{\ge n}$ consist of the objects $X$ with $X[n]\in\mathcal C^{\le0}$ and with $X[n]\in\mathcal C^{\ge0}$, respectively.

1. If $X\in\mathcal C^{\le0}$ and $Y\in\mathcal C^{\ge1}$, then $\mathcal C(X,Y)=0$.
1. We have $\mathcal C^{\le0}\subseteq\mathcal C^{\le1}$ and $\mathcal C^{\ge1}\subseteq\mathcal C^{\ge0}$.
1. For every object $X$ of $\mathcal C$ there is a distinguished triangle $A\to X\to B\to A[1]$ with $A\in\mathcal C^{\le0}$ and $B\in\mathcal C^{\ge1}$.

:::

:::{prf:proposition} Translates and duals
:label: prop-translates-of-a-t-structure

Let $\mathcal C$ be a pretriangulated category with a t-structure, and let $m$ and $n$ be integers.

1. We have $X[m]\in\mathcal C^{\le n}$ if and only if $X\in\mathcal C^{\le n+m}$, and $X[m]\in\mathcal C^{\ge n}$ if and only if $X\in\mathcal C^{\ge n+m}$. If $m\le n$, then $\mathcal C^{\le m}\subseteq\mathcal C^{\le n}$ and $\mathcal C^{\ge n}\subseteq\mathcal C^{\ge m}$.
1. If $X\in\mathcal C^{\le m}$, $Y\in\mathcal C^{\ge n}$, and $m<n$, then $\mathcal C(X,Y)=0$.
1. For every object $X$ there is a distinguished triangle $A\to X\to B\to A[1]$ with $A\in\mathcal C^{\le n}$ and $B\in\mathcal C^{\ge n+1}$.
1. The pair $(\mathcal C^{\le n},\mathcal C^{\ge n})$ is a t-structure on $\mathcal C$, and the pair $((\mathcal C^{\ge0})^{\mathrm{op}},(\mathcal C^{\le0})^{\mathrm{op}})$ is a t-structure on $\mathcal C^{\mathrm{op}}$.

:::

:::{prf:proof}
(1) The first assertion follows from $X[m][n]\cong X[n+m]$. The second one follows from the second axiom by shifts and induction.

(2) We have $\mathcal C(X,Y)\cong\mathcal C(X[m],Y[m])$ with $X[m]\in\mathcal C^{\le0}$ and $Y[m]\in\mathcal C^{\ge n-m}\subseteq\mathcal C^{\ge1}$.

(3) We choose a triangle for $X[n]$ as in the third axiom and shift it by $-n$. The signs of {prf:ref}`prop-shifts-of-distinguished-triangles` can be moved to the third arrow by an isomorphism of triangles, and they do not change the objects.

(4) The first assertion follows from (1)–(3). For the second one, the shift of $\mathcal C^{\mathrm{op}}$ by $1$ is the shift of $\mathcal C$ by $-1$. So the subcategories with the indices $1$ for the opposite pair are $(\mathcal C^{\ge-1})^{\mathrm{op}}$ and $(\mathcal C^{\le-1})^{\mathrm{op}}$, and the axioms follow from (1), (2), and from (3) for $n=-1$.
:::

:::{prf:theorem} Truncation functors
:label: thm-truncation-functors

Let $\mathcal C$ be a pretriangulated category with a t-structure, and let $n$ be an integer.

1. The inclusion $\mathcal C^{\le n}\to\mathcal C$ has a right adjoint $\tau^{\le n}$ with the counit $\iota_n\colon\tau^{\le n}X\to X$, and the inclusion $\mathcal C^{\ge n}\to\mathcal C$ has a left adjoint $\tau^{\ge n}$ with the unit $\pi_n\colon X\to\tau^{\ge n}X$.
1. For every object $X$ there is a unique arrow $\delta$ for which

   $$
   \tau^{\le n}X\xrightarrow{\;\iota_n\;}X\xrightarrow{\;\pi_{n+1}\;}\tau^{\ge n+1}X\xrightarrow{\;\delta\;}(\tau^{\le n}X)[1]
   $$

   is a distinguished triangle. This triangle is natural in $X$.
1. Every distinguished triangle $A\to X\to B\to A[1]$ with $A\in\mathcal C^{\le n}$ and $B\in\mathcal C^{\ge n+1}$ has a unique isomorphism to the triangle in (2) that is the identity on $X$.

:::

:::{prf:proof}
Let $A\to X\to B\to A[1]$ be a triangle as in (3). For $T\in\mathcal C^{\le n}$ we have $\mathcal C(T,B)=0$ and $\mathcal C(T,B[-1])=0$, since $B[-1]\in\mathcal C^{\ge n+2}$. So $\mathcal C(T,A)\to\mathcal C(T,X)$ is bijective. For $T\in\mathcal C^{\ge n+1}$ we have $\mathcal C(A,T)=0$ and $\mathcal C(A[1],T)=0$, since $A[1]\in\mathcal C^{\le n-1}$. So $\mathcal C(B,T)\to\mathcal C(X,T)$ is bijective. Hence $A\to X$ is universal among the arrows from objects of $\mathcal C^{\le n}$ to $X$, and $X\to B$ is universal among the arrows from $X$ to objects of $\mathcal C^{\ge n+1}$. By {prf:ref}`prop-translates-of-a-t-structure`(3) such triangles exist for all $X$ and $n$, and (1) follows from {prf:ref}`prop-adjoint-universal-arrows`.

Let $A'\to X'\to B'\to A'[1]$ be a triangle of the same form for an object $X'$, and let $f\colon X\to X'$ be an arrow. There are unique arrows $a\colon A\to A'$ and $b\colon B\to B'$ for which the first two squares commute. There is a morphism $(a,f,c)$ of distinguished triangles, and $c=b$ by the uniqueness of $b$. So $(a,f,b)$ is a morphism of triangles. For $f=1_X$ it is an isomorphism. This proves (3), and we may take $A=\tau^{\le n}X$ and $B=\tau^{\ge n+1}X$. If $\delta$ and $\delta'$ are two arrows as in (2), then $(1,1,1)$ is a morphism between the two triangles, and so $\delta=\delta'$. The case of a general $f$ shows that the triangle is natural.
:::

:::{prf:theorem} Orthogonality
:label: thm-orthogonality-for-t-structures

Let $\mathcal C$ be a pretriangulated category with a t-structure, and let $n$ be an integer.

1. For an object $X$ the following conditions are equivalent: $X\in\mathcal C^{\le n}$; $\iota_n\colon\tau^{\le n}X\to X$ is an isomorphism; $\tau^{\ge n+1}X=0$; $\mathcal C(X,Y)=0$ for all $Y\in\mathcal C^{\ge n+1}$. For an object $Y$ the following conditions are equivalent: $Y\in\mathcal C^{\ge n+1}$; $\pi_{n+1}\colon Y\to\tau^{\ge n+1}Y$ is an isomorphism; $\tau^{\le n}Y=0$; $\mathcal C(X,Y)=0$ for all $X\in\mathcal C^{\le n}$.
1. Let $X\to Y\to Z\to X[1]$ be a distinguished triangle. If $X$ and $Z$ belong to $\mathcal C^{\le n}$, then so does $Y$, and if $X$ and $Z$ belong to $\mathcal C^{\ge n}$, then so does $Y$. Both classes contain the retracts and the finite direct sums of their objects.
1. Let $X\xrightarrow{f}Y\xrightarrow{g}Z\to X[1]$ be a distinguished triangle. If $Z\in\mathcal C^{\ge n+1}$, then $\tau^{\le n}f$ is an isomorphism. If $X\in\mathcal C^{\le n-1}$, then $\tau^{\ge n}g$ is an isomorphism.
1. For an arrow $f\colon X\to Y$ the arrow $\tau^{\le n}f$ is an isomorphism if and only if the third object of a distinguished triangle with the first arrow $f\iota_n\colon\tau^{\le n}X\to Y$ belongs to $\mathcal C^{\ge n+1}$.

:::

:::{prf:proof}
(1) If $X\in\mathcal C^{\le n}$, then $\iota_n$ is an isomorphism by the universal property, and the converse is clear. The arrow $\iota_n$ is an isomorphism if and only if $\tau^{\ge n+1}X=0$ by the triangle in {prf:ref}`thm-truncation-functors`(2) and {prf:ref}`thm-isomorphisms-of-distinguished-triangles`. The last condition holds for $X\in\mathcal C^{\le n}$. If it holds, then $\pi_{n+1}=0$, and $1_{\tau^{\ge n+1}X}$ and $0$ have the same composite with $\pi_{n+1}$. So $\tau^{\ge n+1}X=0$ by the universal property. The second list is dual to the first one.

(2) The functors $\mathcal C(-,T)$ and $\mathcal C(T,-)$ are exact on the triangle, and they are additive. So the assertions follow from (1).

(3) Let $T\in\mathcal C^{\le n}$. We have $\mathcal C(T,Z)=0$ and $\mathcal C(T,Z[-1])=0$, and so $\mathcal C(T,X)\to\mathcal C(T,Y)$ is bijective. Hence $f\iota_n\colon\tau^{\le n}X\to Y$ is universal among the arrows from objects of $\mathcal C^{\le n}$ to $Y$. The second assertion is dual.

(4) We have $f\iota_n=\iota_n\,\tau^{\le n}f$. If $\tau^{\le n}f$ is an isomorphism, then the third object is isomorphic to $\tau^{\ge n+1}Y$. If the third object belongs to $\mathcal C^{\ge n+1}$, then $\tau^{\le n}X\to Y$ is universal by {prf:ref}`thm-truncation-functors`(3), and so $\tau^{\le n}f$ is an isomorphism.
:::

:::{prf:theorem} Composition of truncations
:label: thm-composition-of-truncations

Let $\mathcal C$ be a triangulated category with a t-structure, let $a$ and $b$ be integers, and let $X$ be an object of $\mathcal C$.

1. If $a\le b$, then the canonical arrows $\tau^{\le a}\tau^{\le b}X\to\tau^{\le a}X$ and $\tau^{\ge b}X\to\tau^{\ge b}\tau^{\ge a}X$ are isomorphisms.
1. If $X\in\mathcal C^{\ge a}$, then $\tau^{\le b}X\in\mathcal C^{\ge a}$. If $X\in\mathcal C^{\le b}$, then $\tau^{\ge a}X\in\mathcal C^{\le b}$.
1. There is a unique arrow $\varphi_X\colon\tau^{\ge a}\tau^{\le b}X\to\tau^{\le b}\tau^{\ge a}X$ for which the composite

   $$
   \tau^{\le b}X\to\tau^{\ge a}\tau^{\le b}X\xrightarrow{\;\varphi_X\;}\tau^{\le b}\tau^{\ge a}X\to\tau^{\ge a}X
   $$

   is $\pi_a\iota_b$. It is a natural isomorphism. Both objects are zero for $a>b$.
1. Let $a\le b$. There are natural distinguished triangles

   $$
   \begin{gathered}
   \tau^{\le a-1}X\to\tau^{\le b}X\to\tau^{\ge a}\tau^{\le b}X\to(\tau^{\le a-1}X)[1],\\
   \tau^{\ge a}\tau^{\le b}X\to\tau^{\ge a}X\to\tau^{\ge b+1}X\to(\tau^{\ge a}\tau^{\le b}X)[1].
   \end{gathered}
   $$

:::

:::{prf:proof}
(1) This follows from the universal properties, because $\mathcal C^{\le a}\subseteq\mathcal C^{\le b}$ and $\mathcal C^{\ge b}\subseteq\mathcal C^{\ge a}$.

(2) Let $X\in\mathcal C^{\ge a}$. If $b<a$, then $\tau^{\le b}X=0$. If $b\ge a$, then $(\tau^{\ge b+1}X)[-1]$ belongs to $\mathcal C^{\ge b+2}\subseteq\mathcal C^{\ge a}$, and $\tau^{\le b}X$ is an extension of $X$ by this object. So the first assertion follows from {prf:ref}`thm-orthogonality-for-t-structures`(2). The second one is dual.

(3) and (4) The arrow $\pi_a\iota_b\colon\tau^{\le b}X\to\tau^{\ge a}X$ factors uniquely through $\tau^{\le b}X\to\tau^{\ge a}\tau^{\le b}X$. The object $\tau^{\ge a}\tau^{\le b}X$ belongs to $\mathcal C^{\le b}$ by (2), and so the arrow $\tau^{\ge a}\tau^{\le b}X\to\tau^{\ge a}X$ factors uniquely through $\tau^{\le b}\tau^{\ge a}X$. This gives $\varphi_X$, and the uniqueness shows that it is natural. If $a>b$, then both objects are zero by {prf:ref}`thm-orthogonality-for-t-structures`(1).

Let $a\le b$. The first triangle in (4) is the triangle of {prf:ref}`thm-truncation-functors` for $\tau^{\le b}X$ and $n=a-1$, with (1). We apply the octahedron axiom to $\tau^{\le a-1}X\to\tau^{\le b}X\to X$. The third objects for the two arrows and for the composite are $\tau^{\ge a}\tau^{\le b}X$, $\tau^{\ge b+1}X$, and $\tau^{\ge a}X$. So we obtain the second triangle in (4), in which the first arrow is the factorisation of $\pi_a\iota_b$. Its first object belongs to $\mathcal C^{\le b}$, and its third object belongs to $\mathcal C^{\ge b+1}$. By {prf:ref}`thm-truncation-functors`(3) the first arrow is universal, and so $\varphi_X$ is an isomorphism. The same theorem shows that the second triangle is natural.
:::

:::{prf:definition} Bounded objects
:label: def-bounded-objects-of-a-t-structure

Let $\mathcal C$ be a pretriangulated category with a t-structure. We write

$$
\mathcal C^+=\bigcup_n\mathcal C^{\ge n},\qquad\mathcal C^-=\bigcup_n\mathcal C^{\le n},\qquad\mathcal C^b=\mathcal C^+\cap\mathcal C^-.
$$

The objects of these subcategories are *bounded below*, *bounded above*, and *bounded*, respectively. The t-structure is *bounded* if $\mathcal C^b=\mathcal C$. It is *non-degenerate* if every object of $\bigcap_n\mathcal C^{\le n}$ and every object of $\bigcap_n\mathcal C^{\ge n}$ is a zero object.
:::

:::{prf:proposition} Properties of bounded objects
:label: prop-bounded-objects-of-a-t-structure

Let $\mathcal C$ be a pretriangulated category with a t-structure.

1. The subcategories $\mathcal C^+$, $\mathcal C^-$, and $\mathcal C^b$ are thick subcategories of $\mathcal C$, and the truncation functors map each of them to itself.
1. A bounded t-structure is non-degenerate.

:::

:::{prf:proof}
(1) The first assertion follows from {prf:ref}`prop-translates-of-a-t-structure`(1) and {prf:ref}`thm-orthogonality-for-t-structures`(2). For $X\in\mathcal C^+$ the object $\tau^{\ge n+1}X$ belongs to $\mathcal C^+$ for every $n$, and so does $\tau^{\le n}X$ by the triangle of {prf:ref}`thm-truncation-functors`. The case of $\mathcal C^-$ is dual.

(2) If $X$ belongs to all $\mathcal C^{\le n}$ and to $\mathcal C^{\ge m}$ for some $m$, then $\mathcal C(X,X)=0$. The other case is dual.
:::

## Examples

:::{prf:theorem} t-structure of a torsion theory
:label: thm-t-structure-of-a-torsion-theory

Let $(\mathcal T,\mathcal F)$ be a torsion theory in an abelian category $\mathcal A$ such that for every object $A$ there is an exact sequence $0\to T\to A\to F\to0$ with $T\in\mathcal T$ and $F\in\mathcal F$. The following subcategories form a t-structure on $\mathrm D(\mathcal A)$.

$$
\begin{aligned}
\mathrm D^{\le0}&=\{X\mid H^0(X)\in\mathcal T\text{ and }H^k(X)=0\text{ for all }k>0\},\\
\mathrm D^{\ge0}&=\{X\mid H^{-1}(X)\in\mathcal F\text{ and }H^k(X)=0\text{ for all }k<-1\}.
\end{aligned}
$$

:::

:::{prf:proof}
The subcategory $\mathrm D^{\ge1}$ consists of the objects $Y$ with $H^0(Y)\in\mathcal F$ and $H^k(Y)=0$ for all $k<0$, and $\mathrm D^{\le1}$ consists of the objects $X$ with $H^1(X)\in\mathcal T$ and $H^k(X)=0$ for all $k>1$. This gives the second axiom. For $X\in\mathrm D^{\le0}$ and $Y\in\mathrm D^{\ge1}$ we have $\mathrm{Hom}(X,Y)\cong\mathrm{Hom}_{\mathcal A}(H^0(X),H^0(Y))=0$ by {prf:ref}`thm-objects-in-the-derived-category`(1).

Let $X$ be an object of $\mathrm D(\mathcal A)$, and let $X'=\tau^{\le0}X$ be its canonical truncation. We choose an exact sequence $0\to T\to H^0(X)\to F\to0$ as in the hypothesis. Let $p\colon X'\to F[0]$ be the composite of $X'\to H^0(X)[0]$ with the morphism to $F[0]$, and let $A\xrightarrow{u}X'\xrightarrow{p}F[0]\to A[1]$ be a distinguished triangle. The long exact sequence shows that $H^k(A)=0$ for $k>0$ and $H^0(A)\cong T$. So $A\in\mathrm D^{\le0}$. The octahedron axiom for $A\xrightarrow{u}X'\to X$ gives distinguished triangles $A\to X\to B\to A[1]$ and $F[0]\to B\to\tau^{\ge1}X\to F[1]$. So $H^k(B)=0$ for $k<0$ and $H^0(B)\cong F$. Hence $B\in\mathrm D^{\ge1}$.
:::

:::{prf:example} t-structures
:label: ex-t-structures

1. Let $\mathcal A$ be an abelian category. The subcategories

   $$
   \begin{aligned}
   \mathrm D^{\le0}&=\{X\mid H^k(X)=0\text{ for all }k>0\},\\
   \mathrm D^{\ge0}&=\{X\mid H^k(X)=0\text{ for all }k<0\}
   \end{aligned}
   $$

   form a t-structure on $\mathrm D(\mathcal A)$ by {prf:ref}`thm-truncations-in-the-derived-category`. It is called the *natural t-structure*. Its truncation functors are the canonical truncations, and it is non-degenerate. The bounded objects are the objects of $\mathrm D^b(\mathcal A)$. This is the case $\mathcal T=\mathcal A$ of {prf:ref}`thm-t-structure-of-a-torsion-theory`.
1. Let $\mathcal S$ be a thick subcategory of a triangulated category $\mathcal C$ whose inclusion has a right adjoint. The pair $(\mathcal S,\mathcal S^\perp)$ is a t-structure on $\mathcal C$ with $\mathcal C^{\le n}=\mathcal S$ and $\mathcal C^{\ge n}=\mathcal S^\perp$ for all $n$, by {prf:ref}`thm-bousfield-localisation-of-triangulated-categories`. The triangle of {prf:ref}`thm-truncation-functors` is the localisation triangle. If $\mathcal C$ has a non-zero object, then the t-structure is degenerate.

:::

% history

Beilinson, Bernstein, and Deligne introduce t-structures in their work on perverse sheaves, in which the category of perverse sheaves is obtained from a t-structure on a derived category of sheaves (Section 1.3 of {cite}`BeilinsonBernsteinDeligne1982`). The definition, the truncation functors, and the results on their composites are from this work.

Bondal and Van den Bergh state the t-structure of a torsion theory on the bounded derived category (Section 5.4 of {cite}`BondalVandenBergh2003`). Parra and Vitória describe the heart of this t-structure (Section 5.1 of {cite}`ParraVitoria2019`), and they refer for its construction to the work of Happel, Reiten, and Smalø on tilting in abelian categories {cite:p}`HappelReitenSmalo1996`. They consider t-structures as a special case of torsion pairs in triangulated categories (Section 2.4 of {cite}`ParraVitoria2019`).

% formalisation-note

In Mathlib, Joël Riou formalises t-structures in the directory `Mathlib/CategoryTheory/Triangulated/TStructure`. The structure is defined with two families of subcategories that are indexed by the integers. The truncation functors in Mathlib are $\tau^{<n}$ and $\tau^{\ge n}$. The subcategories $\mathcal C^+$, $\mathcal C^-$, and $\mathcal C^b$ are triangulated by instances without names in `TruncLTGE.lean`. The links do not cover {prf:ref}`prop-bounded-objects-of-a-t-structure`, {prf:ref}`thm-t-structure-of-a-torsion-theory`, and part (2) of {prf:ref}`ex-t-structures`.
