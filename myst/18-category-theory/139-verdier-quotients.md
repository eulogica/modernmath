(sec-verdier-quotients)=
# Verdier quotients

The Verdier quotient of a triangulated category by a triangulated subcategory is the localisation at the arrows whose cone belongs to the subcategory. It is again a triangulated category. For example, the derived category of an abelian category is the Verdier quotient of the homotopy category of complexes by the acyclic complexes.

This page contains the following statements.

* {prf:ref}`def-arrows-with-cone-in-a-subcategory` and {prf:ref}`thm-arrows-with-cone-in-a-subcategory` are about the arrows whose cone belongs to a subcategory.
* {prf:ref}`thm-localisation-of-triangulated-categories` is the localisation theorem for triangulated categories.
* {prf:ref}`def-verdier-quotient` introduces Verdier quotients. {prf:ref}`thm-properties-of-verdier-quotients` describes the kernel of the quotient functor and contains the universal property.
* {prf:ref}`thm-quotients-of-subcategories` compares the quotients of a subcategory and of the whole category.
* {prf:ref}`ex-verdier-quotients` is about derived categories.

We use the notation of [](#sec-triangulated-categories) and [](#sec-triangulated-subcategories-and-generators). We write $0$ for the zero objects.

## Arrows with cone in a subcategory

:::{prf:definition} Arrows with cone in a subcategory
:label: def-arrows-with-cone-in-a-subcategory

Let $\mathcal S$ be a triangulated subcategory of a pretriangulated category $\mathcal C$. We denote by $W_{\mathcal S}$ the class of the arrows $f\colon X\to Y$ of $\mathcal C$ for which there is a distinguished triangle $X\xrightarrow{f}Y\to Z\to X[1]$ with $Z\in\mathcal S$.

A class $W$ of arrows of $\mathcal C$ is *compatible with the triangulation* if it has the following properties.

1. If $f$ belongs to $W$, then so does $f[n]$ for every $n\in\mathbb Z$.
1. Let $T$ and $T'$ be distinguished triangles with the first arrows $f\colon X\to Y$ and $f'\colon X'\to Y'$, and let $a\colon X\to X'$ and $b\colon Y\to Y'$ be elements of $W$ with $bf=f'a$. There is an element $c$ of $W$ such that $(a,b,c)$ is a morphism $T\to T'$.

:::

By {prf:ref}`prop-comparison-of-distinguished-completions` the third object of a distinguished triangle is determined up to isomorphism by its first arrow $f$. So $f$ belongs to $W_{\mathcal S}$ if and only if $Z\in\mathcal S$ for every distinguished triangle of this form.

:::{prf:theorem} Properties of the arrows with cone in a subcategory
:label: thm-arrows-with-cone-in-a-subcategory

Let $\mathcal S$ be a triangulated subcategory of a pretriangulated category $\mathcal C$.

1. Isomorphisms belong to $W_{\mathcal S}$, and $f\in W_{\mathcal S}$ if and only if $f[n]\in W_{\mathcal S}$, for all $n\in\mathbb Z$. In a distinguished triangle $X\xrightarrow{f}Y\xrightarrow{g}Z\to X[1]$ we have $g\in W_{\mathcal S}$ if and only if $X\in\mathcal S$. If $s$ and $s'$ belong to $W_{\mathcal S}$, then so does $s\oplus s'$.
1. If $F\colon\mathcal D\to\mathcal C$ is a triangulated functor, then an arrow $f$ of $\mathcal D$ belongs to $W_{F^{-1}(\mathcal S)}$ if and only if $F(f)\in W_{\mathcal S}$. If $\mathcal S$ is the kernel of a triangulated functor $F$ or of a homological functor $H$ on $\mathcal C$, then $W_{\mathcal S}$ consists of the arrows $f$ for which $F(f)$ is an isomorphism or for which $H^n(f)$ is an isomorphism for every $n\in\mathbb Z$, respectively.
1. Let $\mathcal C$ be a triangulated category. If two of the arrows $f$, $g$, and $gf$ belong to $W_{\mathcal S}$, then so does the third. The class $W_{\mathcal S}$ admits a left and a right calculus of fractions, and it is compatible with the triangulation.

:::

:::{prf:proof}
(1) The third object for an isomorphism is a zero object, because the triangle is isomorphic to $X\xrightarrow{1}X\to0\to X[1]$. The other assertions follow from {prf:ref}`prop-shifts-of-distinguished-triangles`, from the rotated triangle $Y\xrightarrow{g}Z\to X[1]\to Y[1]$, and from {prf:ref}`prop-sums-in-pretriangulated-categories`(2).

(2) The first assertion follows from the definitions. For the second let $X\xrightarrow{f}Y\to Z\to X[1]$ be a distinguished triangle. By {prf:ref}`prop-criteria-from-long-exact-sequences`(3) all $H^n(f)$ are isomorphisms if and only if all $H^n(Z)$ are zero. The arrow $F(f)$ is an isomorphism if and only if $FZ=0$ by the argument in (1) and by {prf:ref}`thm-isomorphisms-of-distinguished-triangles` for the morphism $(F(f),1,0)$ to the triangle $FY\xrightarrow{1}FY\to0\to(FY)[1]$.

(3) The octahedron axiom gives a distinguished triangle whose objects are the third objects for $f$, $gf$, and $g$. So the first assertion follows from {prf:ref}`thm-triangulated-structure-of-a-subcategory`(1).

We verify the axioms of a left calculus of fractions. Let $s\colon Y\to A$ be an element of $W_{\mathcal S}$ and let $g\colon Y\to B$ be an arrow. There is a distinguished triangle $S\xrightarrow{u}Y\xrightarrow{s}A\to S[1]$ with $S\in\mathcal S$. Let $S\xrightarrow{gu}B\xrightarrow{b}P\to S[1]$ be a distinguished triangle. Then $b\in W_{\mathcal S}$ by (1). As $bgu=0$ and $s$ is a weak cokernel of $u$, there is an arrow $a\colon A\to P$ with $as=bg$. This is the square axiom. Let $u',v'\colon A\to B$ be arrows with $u's=v's$ for some $s\colon Y\to A$ in $W_{\mathcal S}$. In a distinguished triangle $Y\xrightarrow{s}A\xrightarrow{p}S\to Y[1]$ with $S\in\mathcal S$ the arrow $p$ is a weak cokernel of $s$, and so $u'-v'=wp$ for an arrow $w\colon S\to B$. Let $S\xrightarrow{w}B\xrightarrow{t}P\to S[1]$ be a distinguished triangle. Then $t\in W_{\mathcal S}$ and $t(u'-v')=twp=0$. This is the cancellation axiom. The axioms of a right calculus of fractions follow by duality from {prf:ref}`thm-opposite-triangulated-category`, because the opposite of a distinguished triangle of (1) shows that $(W_{\mathcal S})^{\mathrm{op}}$ is the class $W_{\mathcal S^{\mathrm{op}}}$ of $\mathcal C^{\mathrm{op}}$.

Let $T$, $T'$, $a$, and $b$ be as in {prf:ref}`def-arrows-with-cone-in-a-subcategory`(2) for $W=W_{\mathcal S}$, with the third objects $Z$ and $Z'$. Let $T''=(X\xrightarrow{bf}Y'\to Z''\to X[1])$ be a distinguished triangle. The octahedron axiom for $bf$ gives an arrow $c_1\colon Z\to Z''$ whose third object is the one for $b$, and such that $(1,b,c_1)$ is a morphism $T\to T''$. The octahedron axiom for $f'a=bf$ gives an arrow $c_2\colon Z''\to Z'$ such that $(a,1,c_2)$ is a morphism $T''\to T'$, and a distinguished triangle whose first object is the third object for $a$ and whose second arrow is $c_2$. So $c_1$ and $c_2$ belong to $W_{\mathcal S}$, and $c=c_2c_1$ has the required properties.
:::

## Localisation of triangulated categories

:::{prf:theorem} Localisation of triangulated categories
:label: thm-localisation-of-triangulated-categories

Let $\mathcal C$ be a pretriangulated category, and let $W$ be a class of arrows of $\mathcal C$ that admits a left calculus of fractions and is compatible with the triangulation. Let $L\colon\mathcal C\to\mathcal D$ be a localisation at $W$.

1. The category $\mathcal D$ is an additive category, $L$ is an additive functor, and $\mathcal D$ has an integer shift for which $L$ commutes with shifts. With this shift there is exactly one structure of a pretriangulated category on $\mathcal D$ for which $L$ is a triangulated functor. The distinguished triangles are the triangles that are isomorphic to $L(T)$ for a distinguished triangle $T$ in $\mathcal C$.
1. If $\mathcal C$ is a triangulated category, then so is $\mathcal D$.
1. Let $\mathcal E$ be a pretriangulated category. A functor $G\colon\mathcal D\to\mathcal E$ that commutes with shifts is triangulated if and only if $GL$ is triangulated. A functor $H\colon\mathcal D\to\mathcal A$ to an abelian category is homological if and only if $HL$ is homological.

:::

:::{prf:proof}
(1) We first show that $W$ is closed under finite direct sums. If $\varphi\colon Y\to Z$ is an isomorphism, then $0\to Y\xrightarrow{1}Y\to0[1]$ and $0\to Y\xrightarrow{\varphi}Z\to0[1]$ are distinguished triangles, and compatibility with the triangulation for the identities of $0$ and $Y$ shows that $\varphi\in W$. Let $s\colon X\to X'$ be an element of $W$ and let $Z$ be an object. There are distinguished triangles

$$
Z[-1]\xrightarrow{0}X\to X\oplus Z\to Z[-1][1],\qquad Z[-1]\xrightarrow{0}X'\to X'\oplus Z\to Z[-1][1]
$$

with the inclusions and the projections, up to the isomorphism $Z[-1][1]\cong Z$. So there is an element $c$ of $W$ that extends $1$ and $s$. Hence

$$
c=\begin{pmatrix}s&t\\0&1\end{pmatrix}=\begin{pmatrix}1&t\\0&1\end{pmatrix}\begin{pmatrix}s&0\\0&1\end{pmatrix}\colon X\oplus Z\to X'\oplus Z
$$

for some $t\colon Z\to X'$. The first factor is an isomorphism, and so $s\oplus1_Z\in W$. It follows that $s\oplus s'=(s\oplus1)(1\oplus s')$ belongs to $W$ for all $s,s'\in W$.

By {prf:ref}`cor-localisation-of-additive-categories` $\mathcal D$ is an additive category and $L$ is additive. By {prf:ref}`thm-induced-shifts` $\mathcal D$ has an integer shift for which $L$ commutes with shifts. The shift functors of $\mathcal D$ are equivalences, and hence they are additive by {prf:ref}`prop-additive-adjoint-functors`.

Call a triangle of $\mathcal D$ distinguished if it is isomorphic to $L(T)$ for a distinguished triangle $T$. By {prf:ref}`thm-normal-forms-in-categorical-localisation` every arrow $LX\to LY$ is $L(s)^{-1}L(f)$ with $s\in W$, and hence it is isomorphic to $L(f)$. As $L$ is essentially surjective, every arrow of $\mathcal D$ is isomorphic to an arrow $L(f)$. This gives the first axiom of a pretriangulated category. The rotation of $L(T)$ is isomorphic to $L$ applied to the rotation of $T$, and this gives the second axiom.

For the third axiom let $T_1$ and $T_2$ be distinguished triangles in $\mathcal C$ with the first arrows $f_i\colon X_i\to Y_i$, and let $\alpha\colon LX_1\to LX_2$ and $\beta\colon LY_1\to LY_2$ be arrows with $\beta L(f_1)=L(f_2)\alpha$. Write $\alpha=L(s)^{-1}L(a)$ with $a\colon X_1\to X'$ and $s\colon X_2\to X'$ in $W$. By the square axiom there are $f'\colon X'\to Y'$ and $t\colon Y_2\to Y'$ in $W$ with $f's=tf_2$. Write $L(t)\beta=L(t')^{-1}L(b)$ with $b\colon Y_1\to Y''$ and $t'\colon Y'\to Y''$ in $W$. We replace $f'$ by $t'f'$ and $t$ by $t't$. Now $L(t)\beta=L(b)$ and

$$
L(bf_1)=L(t)\beta L(f_1)=L(t)L(f_2)\alpha=L(f')L(s)\alpha=L(f'a).
$$

By {prf:ref}`thm-normal-forms-in-categorical-localisation` there is an element $r$ of $W$ with $rbf_1=rf'a$. We replace $b$, $f'$, and $t$ by $rb$, $rf'$, and $rt$. Then $bf_1=f'a$ and $tf_2=f's$. Let $T'$ be a distinguished triangle with the first arrow $f'$. There are a morphism $(a,b,c)\colon T_1\to T'$ and a morphism $(s,t,w)\colon T_2\to T'$ with $w\in W$. So $(\alpha,\beta,L(w)^{-1}L(c))$ is a morphism $L(T_1)\to L(T_2)$.

The functor $L$ is triangulated by construction. By {prf:ref}`prop-properties-of-triangulated-functors`(5) the distinguished triangles of every structure for which $L$ is triangulated are the triangles isomorphic to $L(T)$ for a distinguished triangle $T$. This gives the uniqueness.

(2) Let $\varphi\colon LX\to LY$ and $\psi\colon LY\to LZ$ be arrows of $\mathcal D$. Write $\varphi=L(s)^{-1}L(f)$ with $f\colon X\to Y'$ and $s\colon Y\to Y'$, and write $\psi L(s)^{-1}=L(t)^{-1}L(g)$ with $g\colon Y'\to Z'$ and $t\colon Z\to Z'$. Then $(\varphi,\psi)$ is isomorphic to $(L(f),L(g))$, and {prf:ref}`thm-transfer-of-triangulated-structures`(2) applies.

(3) This follows from {prf:ref}`prop-properties-of-triangulated-functors`(5) and {prf:ref}`prop-operations-on-homological-functors`(4).
:::

## Verdier quotients

:::{prf:definition} Verdier quotient
:label: def-verdier-quotient

Let $\mathcal S$ be a triangulated subcategory of a triangulated category $\mathcal C$. The *Verdier quotient* $\mathcal C/\mathcal S$ is the localisation of $\mathcal C$ at the class $W_{\mathcal S}$, with the structure of a triangulated category of {prf:ref}`thm-localisation-of-triangulated-categories`. The localisation functor $Q\colon\mathcal C\to\mathcal C/\mathcal S$ is called the *quotient functor*.
:::

For the existence of $\mathcal C/\mathcal S$ as a category with small hom-sets we refer to the conventions of {prf:ref}`thm-existence-of-categorical-localisation`.

:::{prf:theorem} Properties of Verdier quotients
:label: thm-properties-of-verdier-quotients

Let $\mathcal S$ be a triangulated subcategory of a triangulated category $\mathcal C$ with the quotient functor $Q\colon\mathcal C\to\mathcal C/\mathcal S$.

1. An arrow $f$ of $\mathcal C$ satisfies $Q(f)=0$ if and only if $f$ factors through an object of $\mathcal S$.
1. The kernel of $Q$ consists of the retracts of objects of $\mathcal S$. It is the smallest thick subcategory of $\mathcal C$ that contains $\mathcal S$. The arrow $Q(f)$ is an isomorphism if and only if the third object of a distinguished triangle with the first arrow $f$ belongs to this kernel.
1. Let $F\colon\mathcal C\to\mathcal E$ be a triangulated functor to a pretriangulated category with $FX=0$ for all $X\in\mathcal S$. There are a triangulated functor $\overline F\colon\mathcal C/\mathcal S\to\mathcal E$ and an isomorphism $\overline FQ\cong F$ that commutes with shifts, and they are unique up to a unique isomorphism.
1. Let $H\colon\mathcal C\to\mathcal A$ be a homological functor with $H(X)=0$ for all $X\in\mathcal S$. There are a homological functor $\overline H\colon\mathcal C/\mathcal S\to\mathcal A$ and an isomorphism $\overline HQ\cong H$, and they are unique up to a unique isomorphism.

:::

:::{prf:proof}
(1) For $X\in\mathcal S$ the arrow $0\to X$ belongs to $W_{\mathcal S}$, and so $QX=0$. Hence $Q(f)=0$ if $f$ factors through $X$. Conversely, let $f\colon X\to Y$ be an arrow with $Q(f)=0=Q(0)$. By {prf:ref}`thm-normal-forms-in-categorical-localisation` there is an element $s\colon Y\to Y'$ of $W_{\mathcal S}$ with $sf=0$. In a distinguished triangle $S\to Y\xrightarrow{s}Y'\to S[1]$ we have $S\in\mathcal S$, and $f$ factors through $S\to Y$, which is a weak kernel of $s$.

(2) We have $QX=0$ if and only if $Q(1_X)=0$. By (1) this means that $1_X$ factors through an object of $\mathcal S$, and so $X$ is a retract of an object of $\mathcal S$. The kernel of $Q$ is a thick subcategory by {prf:ref}`prop-kernels-are-thick-subcategories`, and every thick subcategory that contains $\mathcal S$ contains the retracts of its objects. The last assertion follows from {prf:ref}`thm-arrows-with-cone-in-a-subcategory`(2).

(3) The functor $F$ inverts $W_{\mathcal S}$ by {prf:ref}`thm-arrows-with-cone-in-a-subcategory`(2), because $\mathcal S$ is contained in the kernel of $F$. By the universal property of localisations there are $\overline F$ and an isomorphism $\overline FQ\cong F$, unique up to a unique isomorphism. By {prf:ref}`thm-induced-shifts`(2) there is exactly one commutation structure on $\overline F$ for which the isomorphism commutes with shifts, and $\overline F$ is triangulated by {prf:ref}`thm-localisation-of-triangulated-categories`(3). The unique isomorphism between two such pairs commutes with shifts by {prf:ref}`thm-induced-shifts`(3). Assertion (4) follows in the same way, since $H^n(X)=H(X[n])=0$ for all $X\in\mathcal S$ and $n\in\mathbb Z$.
:::

:::{prf:theorem} Quotients of subcategories
:label: thm-quotients-of-subcategories

Let $\mathcal A$ and $\mathcal B$ be triangulated subcategories of a triangulated category $\mathcal C$, and let $J\colon\mathcal A/(\mathcal A\cap\mathcal B)\to\mathcal C/\mathcal B$ be the functor that is induced by the inclusion of $\mathcal A$.

1. The following conditions are equivalent.
   1. Every arrow $B\to A$ with $B\in\mathcal B$ and $A\in\mathcal A$ factors through an object of $\mathcal A\cap\mathcal B$.
   1. For every element $s\colon X\to Y$ of $W_{\mathcal B}$ with $X\in\mathcal A$ there is an arrow $b\colon Y\to Z$ with $Z\in\mathcal A$ and $bs\in W_{\mathcal A\cap\mathcal B}$.
1. If the conditions in (1) hold, then $J$ is fully faithful. The same is true under the dual condition that every arrow $A\to B$ with $A\in\mathcal A$ and $B\in\mathcal B$ factors through an object of $\mathcal A\cap\mathcal B$.
1. If for every object $X$ of $\mathcal C$ there is an arrow $X\to A$ in $W_{\mathcal B}$ with $A\in\mathcal A$, then $J$ is an equivalence.

:::

:::{prf:proof}
(1) Assume (a), and let $s$ be as in (b). There is a distinguished triangle $B\xrightarrow{u}X\xrightarrow{s}Y\to B[1]$ with $B\in\mathcal B$. By (a) we have $u=wv$ with $v\colon B\to D$ and $w\colon D\to X$, where $D\in\mathcal A\cap\mathcal B$. Let $D\xrightarrow{w}X\xrightarrow{s'}Z\to D[1]$ be a distinguished triangle. Then $Z\in\mathcal A$ and $s'\in W_{\mathcal A\cap\mathcal B}$. As $s'u=s'wv=0$ and $s$ is a weak cokernel of $u$, there is an arrow $b$ with $bs=s'$.

Assume (b), and let $u\colon B\to X$ be an arrow with $B\in\mathcal B$ and $X\in\mathcal A$. Let $B\xrightarrow{u}X\xrightarrow{s}Y\to B[1]$ be a distinguished triangle. Then $s\in W_{\mathcal B}$, and there is an arrow $b$ with $s'=bs\in W_{\mathcal A\cap\mathcal B}$. In a distinguished triangle $D\to X\xrightarrow{s'}Z\to D[1]$ we have $D\in\mathcal A\cap\mathcal B$. Since $s'u=bsu=0$, the arrow $u$ factors through $D$.

(2) An arrow of $\mathcal A$ belongs to the class $W_{\mathcal A\cap\mathcal B}$ of the category $\mathcal A$ if and only if it belongs to $W_{\mathcal B}$, by {prf:ref}`thm-arrows-with-cone-in-a-subcategory`(2) for the inclusion. Let $L$ and $Q$ be the quotient functors of $\mathcal A$ and $\mathcal C$, so that $JL$ is isomorphic to the restriction of $Q$. For objects $X$ and $Y$ of $\mathcal A$ let $\varphi\colon QX\to QY$ be an arrow. It is $Q(s)^{-1}Q(f)$ with $f\colon X\to Y'$ and $s\colon Y\to Y'$ in $W_{\mathcal B}$. By (b) there is an arrow $b\colon Y'\to Z$ with $Z\in\mathcal A$ and $bs\in W_{\mathcal A\cap\mathcal B}$. So $\varphi=Q(bs)^{-1}Q(bf)$ is in the image of $J$. Hence $J$ is full. Let $f\colon X\to Y$ be an arrow of $\mathcal A$ with $Q(f)=0$. There is an element $s\colon Y\to Y'$ of $W_{\mathcal B}$ with $sf=0$, and an arrow $b$ as in (b) for $s$. Then $bsf=0$ and $bs\in W_{\mathcal A\cap\mathcal B}$ show that $L(f)=0$. Since every arrow of $\mathcal A/(\mathcal A\cap\mathcal B)$ is isomorphic to an arrow $L(f)$ and $J$ is additive, $J$ is faithful. The second assertion follows by duality from {prf:ref}`thm-opposite-triangulated-category`.

(3) The hypothesis implies that $J$ is essentially surjective. It also implies condition (b) in (1). For let $s\colon X\to Y$ be as in (b), and let $b\colon Y\to Z$ be an element of $W_{\mathcal B}$ with $Z\in\mathcal A$. Then $bs$ belongs to $W_{\mathcal B}$ by {prf:ref}`thm-arrows-with-cone-in-a-subcategory`(3), and it is an arrow of $\mathcal A$. So it belongs to $W_{\mathcal A\cap\mathcal B}$, as in the proof of (2). The assertion follows from (2) and {prf:ref}`thm-equivalence-criterion`.
:::

:::{prf:example} Verdier quotients
:label: ex-verdier-quotients

Let $\mathcal A$ be an abelian category.

1. Let $\mathcal N$ be the thick subcategory of the acyclic complexes in $\mathrm K(\mathcal A)$. The class $W_{\mathcal N}$ consists of the quasi-isomorphisms by {prf:ref}`thm-acyclic-complexes-in-the-homotopy-category`(1). So $\mathrm D(\mathcal A)=\mathrm K(\mathcal A)/\mathcal N$.
1. Let $X$ be an acyclic complex, let $Y$ be a complex with $Y^k=0$ for all $k<n$, and let $f\colon X\to Y$ be a morphism of $\mathrm K(\mathcal A)$. By {prf:ref}`thm-universal-property-of-truncations`(2) $f$ factors through $\tau^{\ge n}X$, which is acyclic and bounded below. The complexes that are homotopy equivalent to a bounded below complex form a triangulated subcategory of $\mathrm K(\mathcal A)$ by {prf:ref}`thm-bounded-homotopy-categories`(2), and the inclusion of $\mathrm K^+(\mathcal A)$ into it is an equivalence. So {prf:ref}`thm-quotients-of-subcategories` for this subcategory shows that the functor $\mathrm K^+(\mathcal A)/(\mathcal N\cap\mathrm K^+(\mathcal A))\to\mathrm D(\mathcal A)$ is fully faithful. Its values are, up to isomorphism, the objects of $\mathrm D^+(\mathcal A)$.

:::

% history

Verdier defines the quotient of a triangulated category by a triangulated subcategory in a thesis that was published in 1996 (Chapter II, Section 2.2 of {cite}`Verdier1996`). It contains the localisation theorem, the description of the kernel, the universal property, and the comparison with the quotients of subcategories. Verdier says that a subcategory with the condition of that comparison is right localising with respect to the subcategory $\mathcal B$.

Krause gives a short account of the theory, and describes its relation to Bousfield localisation (Sections 4.3–4.9 of {cite}`Krause2010`). The Stacks Project treats the localisation of pretriangulated categories and the case of a subcategory (Tags 05R6 and 05RI of {cite}`StacksProject`).

% formalisation-note

In Mathlib, Joël Riou formalises the localisation of triangulated categories in `Mathlib/CategoryTheory/Localization/Triangulated.lean`, and the arrows whose cone belongs to a subcategory in `Mathlib/CategoryTheory/Triangulated/Subcategory.lean`. The file `LocalizingSubcategory.lean` in the same directory contains the comparison of the quotients. Mathlib has no name for the quotient. The links do not cover parts (1) and (2) of {prf:ref}`thm-properties-of-verdier-quotients`, part (3) of {prf:ref}`thm-quotients-of-subcategories`, and the examples.
