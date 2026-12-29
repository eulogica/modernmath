(sec-left-derived-functors)=
# Resolutions and left derived functors

The left derived functors of an additive functor $F$ are computed by a projective resolution of an object, that is, by an exact sequence of projective objects that ends in the object. They measure how far $F$ is from an exact functor. This page constructs resolutions in abelian categories with enough projectives, compares them, and proves the basic properties of left derived functors.

This page contains the following statements.

* {prf:ref}`def-projective-resolution-of-an-object` and {prf:ref}`thm-comparison-of-projective-resolutions` are about resolutions and the morphisms between them. By {prf:ref}`cor-functor-of-projective-resolutions` a resolution is a functor to the homotopy category.
* {prf:ref}`thm-horseshoe-lemma` constructs a resolution of an extension.
* {prf:ref}`def-left-derived-functors` and {prf:ref}`thm-properties-of-left-derived-functors` introduce left derived functors.
* {prf:ref}`thm-universal-property-of-the-zeroth-left-derived-functor` is the universal property of $\mathrm L_0F$, and {prf:ref}`prop-left-derived-functors-and-natural-transformations` is about natural transformations.
* {prf:ref}`thm-acyclic-resolutions` computes derived functors by acyclic resolutions.
* {prf:ref}`ex-left-derived-functors` contains examples.

Throughout, $\mathcal A$ and $\mathcal B$ are abelian categories ({prf:ref}`def-abelian-category`). For a complex $X$ we write $X_n=X^{-n}$ and $H_n(X)=H^{-n}(X)$. So the differentials are morphisms $d_n\colon X_n\to X_{n-1}$.

## Projective resolutions

:::{prf:definition} Projective and injective resolutions
:label: def-projective-resolution-of-an-object

Let $A$ be an object of $\mathcal A$. A *projective resolution* of $A$ is a complex $P$ of projective objects with $P_n=0$ for $n<0$ and a morphism $\varepsilon\colon P_0\to A$ such that the sequence

$$
\cdots\to P_2\xrightarrow{d_2}P_1\xrightarrow{d_1}P_0\xrightarrow{\varepsilon}A\to0
$$

is exact. Then $\varepsilon$ defines a quasi-isomorphism $P\to A[0]$. An *injective resolution* of $A$ is a projective resolution of $A$ in $\mathcal A^{\mathrm{op}}$. So it is given by an exact sequence $0\to A\to I^0\to I^1\to\cdots$ with injective objects $I^n$.
:::

Every object of $\mathcal A$ has a projective resolution if and only if $\mathcal A$ has enough projectives. Indeed, if $\mathcal A$ has enough projectives, then we choose an epimorphism $\varepsilon\colon P_0\to A$ with the kernel $K_1$, an epimorphism $P_1\to K_1$ with the kernel $K_2$, and so on, with projective objects $P_n$. The converse is clear. For modules this is {prf:ref}`prop-free-resolutions`, and {prf:ref}`thm-injective-resolutions-of-complexes` contains the corresponding statement for complexes and injective objects.

:::{prf:theorem} Comparison of projective resolutions
:label: thm-comparison-of-projective-resolutions

Let $f\colon A\to B$ be a morphism of $\mathcal A$. Let $P$ be a complex of projective objects with $P_n=0$ for $n<0$, let $\varepsilon\colon P_0\to A$ be a morphism with $\varepsilon d_1=0$, and let $\cdots\to Q_1\to Q_0\xrightarrow{\eta}B\to0$ be an exact sequence.

1. There is a morphism of complexes $\varphi\colon P\to Q$ with $\eta\varphi_0=f\varepsilon$, and every two such morphisms are homotopic.
1. Two projective resolutions of the same object $A$ are homotopy equivalent. There is exactly one homotopy class of homotopy equivalences between them that are compatible with the morphisms to $A$.

:::

:::{prf:proof}
(1) Let $Q_{-1}=B$ and $d_0=\eta$ on $Q_0$. We use the following fact. Let $n\ge0$, let $R$ be a projective object, and let $g\colon R\to Q_{n-1}$ be a morphism with $d_{n-1}g=0$, where the condition is empty for $n=0$. Then $g$ factors through the image of $d_n\colon Q_n\to Q_{n-1}$ by exactness, and as $R$ is projective, there is a morphism $h\colon R\to Q_n$ with $d_nh=g$.

For $g=f\varepsilon$ we obtain $\varphi_0$. If $\varphi_0,\dots,\varphi_{n-1}$ are constructed, then $g=\varphi_{n-1}d_n$ satisfies $d_{n-1}g=0$, since $d_{n-1}\varphi_{n-1}d_n=\varphi_{n-2}d_{n-1}d_n=0$ for $n\ge2$, and $\eta\varphi_0d_1=f\varepsilon d_1=0$ for $n=1$. So there is a morphism $\varphi_n$ with $d_n\varphi_n=\varphi_{n-1}d_n$.

Let $\varphi$ and $\varphi'$ be two such morphisms, and let $\psi=\varphi-\varphi'$. Then $\eta\psi_0=0$. We construct morphisms $s_n\colon P_n\to Q_{n+1}$ with $\psi_n=d_{n+1}s_n+s_{n-1}d_n$, where $s_{-1}=0$. If $s_0,\dots,s_{n-1}$ are constructed, then $g=\psi_n-s_{n-1}d_n$ satisfies

$$
d_ng=\psi_{n-1}d_n-(\psi_{n-1}-s_{n-2}d_{n-1})d_n=0
$$

for $n\ge1$, and $\eta g=\eta\psi_0=0$ for $n=0$. So there is a morphism $s_n$ with $d_{n+1}s_n=g$.

(2) Let $P$ and $P'$ be projective resolutions of $A$. By (1) there are morphisms $P\to P'$ and $P'\to P$ that are compatible with the identity of $A$. Their composites and the identities of $P$ and of $P'$ are compatible with the identity of $A$ as well. So they are homotopic. The uniqueness is part of (1).
:::

:::{prf:corollary} Resolutions as a functor
:label: cor-functor-of-projective-resolutions

Let $\mathcal A$ have enough projectives, and choose a projective resolution $P(A)$ for every object $A$ of $\mathcal A$. There is a unique way to make $A\mapsto P(A)$ a functor $\mathcal A\to\mathrm K(\mathcal A)$ for which the morphisms $\varepsilon_A\colon P(A)\to A[0]$ are natural in $A$. This functor is additive and fully faithful, and $H_0(P(A))\cong A$. For every projective resolution $Q$ of $A$ there is a unique isomorphism $P(A)\cong Q$ in $\mathrm K(\mathcal A)$ that is compatible with the morphisms to $A$.
:::

:::{prf:proof}
For a morphism $f\colon A\to B$ let $P(f)$ be the homotopy class of the morphisms $\varphi$ in {prf:ref}`thm-comparison-of-projective-resolutions`(1). By the uniqueness, $P$ is an additive functor. Every morphism of complexes $\varphi\colon P(A)\to P(B)$ induces a morphism $f=H_0(\varphi)\colon A\to B$ with $\varepsilon_B\varphi_0=f\varepsilon_A$. So $\varphi$ belongs to $P(f)$, and $P$ is full. As $H_0(P(f))=f$, it is faithful. The last statement is {prf:ref}`thm-comparison-of-projective-resolutions`(2).
:::

:::{prf:theorem} Horseshoe lemma
:label: thm-horseshoe-lemma

Let $0\to A'\xrightarrow{i}A\xrightarrow{p}A''\to0$ be an exact sequence in $\mathcal A$, and let $P'$ and $P''$ be projective resolutions of $A'$ and of $A''$. There is a projective resolution $P$ of $A$ with $P_n=P'_n\oplus P''_n$ such that the inclusions and the projections form an exact sequence of complexes $0\to P'\to P\to P''\to0$ that is compatible with the morphisms $i$ and $p$.
:::

:::{prf:proof}
Let $\varepsilon'$ and $\varepsilon''$ be the morphisms of $P'_0$ and of $P''_0$. As $P''_0$ is projective, there is a morphism $g\colon P''_0\to A$ with $pg=\varepsilon''$. Let $\varepsilon\colon P'_0\oplus P''_0\to A$ be the morphism with the components $i\varepsilon'$ and $g$. The morphisms $\varepsilon'$, $\varepsilon$, and $\varepsilon''$ form a morphism of short exact sequences. So $\varepsilon$ is an epimorphism by the five lemma. By the snake lemma the kernels form an exact sequence $0\to K'\to K\to K''\to0$. The complexes $P'$ and $P''$ without the terms in degree $0$ are, up to the numbering, projective resolutions of $K'$ and $K''$. So we can repeat the construction with this sequence, and we obtain $P$ by induction.
:::

## Left derived functors

:::{prf:definition} Left derived functors
:label: def-left-derived-functors

Let $\mathcal A$ have enough projectives, let $A\mapsto P(A)$ be the functor of {prf:ref}`cor-functor-of-projective-resolutions`, and let $F\colon\mathcal A\to\mathcal B$ be an additive functor. For $n\ge0$ the *$n$th left derived functor* of $F$ is the functor

$$
\mathrm L_nF\colon\mathcal A\to\mathcal B,\qquad\mathrm L_nF(A)=H_n\bigl(F(P(A))\bigr).
$$

The morphism $F(\varepsilon)\colon F(P(A)_0)\to F(A)$ is zero on the image of $F(P(A)_1)$. So it induces a morphism $\mathrm L_0F(A)\to F(A)$, which is natural in $A$. An object $A$ is *$F$-acyclic* if $\mathrm L_nF(A)=0$ for all $n\ge1$ and $\mathrm L_0F(A)\to F(A)$ is an isomorphism.
:::

An additive functor maps homotopic morphisms of complexes to homotopic ones, and homotopic morphisms induce the same morphisms on homology ({prf:ref}`prop-homotopies-of-complexes`). So $\mathrm L_nF$ is a functor, and $\mathrm L_nF(A)\cong H_n(F(Q))$ for every projective resolution $Q$ of $A$. By {prf:ref}`thm-existence-of-right-derived-functors`(5) we have $\mathrm L_nF(A)\cong H_n(\mathrm LF(A[0]))$ for the derived functor $\mathrm LF$ on $\mathrm D^-(\mathcal A)$. Dually, let $\mathcal A$ have enough injectives. The *right derived functors* $\mathrm R^nF$ of $F$ are computed by injective resolutions, and they are the functors of {prf:ref}`def-higher-derived-functors`.

:::{prf:theorem} Properties of left derived functors
:label: thm-properties-of-left-derived-functors

Let $\mathcal A$ have enough projectives, and let $F\colon\mathcal A\to\mathcal B$ be an additive functor.

1. The functors $\mathrm L_nF$ are additive. Projective objects are $F$-acyclic.
1. For every exact sequence $0\to A'\to A\to A''\to0$ in $\mathcal A$ there is a natural long exact sequence

   $$
   \begin{aligned}
   \cdots\to\mathrm L_1F(A')&\to\mathrm L_1F(A)\to\mathrm L_1F(A'')\\
   &\to\mathrm L_0F(A')\to\mathrm L_0F(A)\to\mathrm L_0F(A'')\to0 .
   \end{aligned}
   $$
1. The functor $\mathrm L_0F$ is right exact. The morphism $\mathrm L_0F\to F$ is an isomorphism if and only if $F$ is right exact.
1. Suppose that $F$ is right exact. Then $F$ is exact if and only if $\mathrm L_1F=0$, and in this case $\mathrm L_nF=0$ for all $n\ge1$.

:::

:::{prf:proof}
(1) The functor $A\mapsto P(A)$ and homology are additive. A projective object $A$ has the projective resolution with $P_0=A$ and $P_n=0$ for $n\neq0$.

(2) The category $\mathcal A^{\mathrm{op}}$ has enough injectives, and the objects $\mathrm L_nF(A)$ are the values of the $n$th right derived functor of $F\colon\mathcal A^{\mathrm{op}}\to\mathcal B^{\mathrm{op}}$. So the statement is the dual of {prf:ref}`thm-higher-derived-functors`(2). The sequence can also be obtained as follows. Let $0\to P'\to P\to P''\to0$ be the exact sequence of resolutions in {prf:ref}`thm-horseshoe-lemma`. In each degree it splits, and so $0\to F(P')\to F(P)\to F(P'')\to0$ is an exact sequence of complexes. Its long exact homology sequence ({prf:ref}`thm-long-exact-cohomology-sequence`) has the stated form.

(3) By (2) the functor $\mathrm L_0F$ is right exact. So $F$ is right exact if $\mathrm L_0F\cong F$. Conversely, let $F$ be right exact. The sequence $F(P_1)\to F(P_0)\to F(A)\to0$ is exact, and so $\mathrm L_0F(A)\cong F(A)$.

(4) If $F$ is exact, then the complex $F(P)$ is exact in all degrees $n\ge1$. If $\mathrm L_1F=0$ and $F$ is right exact, then $F$ is exact by (2) and (3).
:::

:::{prf:theorem} Universal property of the zeroth left derived functor
:label: thm-universal-property-of-the-zeroth-left-derived-functor

Let $\mathcal A$ have enough projectives, let $F\colon\mathcal A\to\mathcal B$ be an additive functor, and let $G\colon\mathcal A\to\mathcal B$ be a right exact functor. For every natural transformation $\beta\colon G\to F$ there is exactly one natural transformation $\tilde\beta\colon G\to\mathrm L_0F$ whose composite with $\mathrm L_0F\to F$ is $\beta$. So the right exact functors form a coreflective subcategory of the category of additive functors $\mathcal A\to\mathcal B$, and $\mathrm L_0$ is the coreflector.
:::

:::{prf:proof}
The natural transformation $\beta$ induces a natural transformation $\mathrm L_0G\to\mathrm L_0F$ that is compatible with $\beta$, and $\mathrm L_0G\cong G$ by {prf:ref}`thm-properties-of-left-derived-functors`(3). This gives $\tilde\beta$. Let $\gamma\colon G\to\mathrm L_0F$ be another natural transformation with this property. For a projective object $P$ the morphism $\mathrm L_0F(P)\to F(P)$ is an isomorphism, and so $\gamma_P=\tilde\beta_P$. For an object $A$ and an epimorphism $P\to A$ with a projective object $P$, the morphism $G(P)\to G(A)$ is an epimorphism. So $\gamma_A=\tilde\beta_A$.
:::

:::{prf:proposition} Natural transformations
:label: prop-left-derived-functors-and-natural-transformations

Let $\mathcal A$ have enough projectives.

1. A natural transformation $\alpha\colon F\to G$ of additive functors $\mathcal A\to\mathcal B$ induces natural transformations $\mathrm L_n\alpha\colon\mathrm L_nF\to\mathrm L_nG$ with $\mathrm L_n(1)=1$ and $\mathrm L_n(\beta\alpha)=\mathrm L_n\beta\,\mathrm L_n\alpha$. If $\alpha_P$ is an isomorphism for every projective object $P$, then all $\mathrm L_n\alpha$ are isomorphisms. In particular, $\mathrm L_n(\mathrm L_0F)\cong\mathrm L_nF$.
1. Let $F'\to F\to F''$ be natural transformations of additive functors such that the sequence $0\to F'(P)\to F(P)\to F''(P)\to0$ is exact for every projective object $P$. Then there is a long exact sequence

   $$
   \cdots\to\mathrm L_1F''(A)\to\mathrm L_0F'(A)\to\mathrm L_0F(A)\to\mathrm L_0F''(A)\to0
   $$

   that is natural in $A$.
1. If $E\colon\mathcal B\to\mathcal C$ is an exact functor to an abelian category, then $\mathrm L_n(EF)\cong E\,\mathrm L_nF$.

:::

:::{prf:proof}
(1) The components $\alpha_{P_n}$ form a morphism of complexes $F(P)\to G(P)$, which is compatible with the morphisms that are induced by a morphism of resolutions. The last statement is the case of $\mathrm L_0F\to F$, by {prf:ref}`thm-properties-of-left-derived-functors`(1).

(2) This is the long exact homology sequence of the exact sequence of complexes $0\to F'(P)\to F(P)\to F''(P)\to0$ for a projective resolution $P$ of $A$.

(3) An exact functor commutes with the homology of complexes ({prf:ref}`thm-exact-functors-and-homology`).
:::

:::{prf:theorem} Acyclic resolutions
:label: thm-acyclic-resolutions

Let $\mathcal A$ have enough projectives, and let $F\colon\mathcal A\to\mathcal B$ be a right exact functor.

1. Let $0\to K\to Q\to A\to0$ be an exact sequence with an $F$-acyclic object $Q$. Then $\mathrm L_1F(A)$ is the kernel of $F(K)\to F(Q)$, and $\mathrm L_{n+1}F(A)\cong\mathrm L_nF(K)$ for all $n\ge1$.
1. Let $\cdots\to Q_1\to Q_0\to A\to0$ be an exact sequence with $F$-acyclic objects $Q_n$. Then $\mathrm L_nF(A)\cong H_n(F(Q))$ for all $n\ge0$.

:::

:::{prf:proof}
(1) This follows from the long exact sequence of {prf:ref}`thm-properties-of-left-derived-functors`(2).

(2) Let $K_0=A$, and let $K_{n+1}$ be the kernel of the epimorphism $Q_n\to K_n$. The sequence $F(Q_{n+1})\to F(Q_n)\to F(K_n)\to0$ is exact, because $F$ is right exact. So $H_0(F(Q))\cong F(A)$, and for $n\ge1$ the object $H_n(F(Q))$ is the kernel of the morphism $F(K_n)\to F(Q_{n-1})$. By (1) this kernel is $\mathrm L_1F(K_{n-1})\cong\mathrm L_nF(K_0)$.
:::

:::{prf:example} Left derived functors
:label: ex-left-derived-functors

1. Let $M$ be a right module over a ring $R$. The functor $M\otimes_R-$ from left $R$-modules to abelian groups is right exact, and its left derived functors are the functors $\mathrm{Tor}_n^R(M,-)$. This is {prf:ref}`thm-balance-of-tor`, because $\mathrm{Tor}_n^R(M,N)$ is defined by a resolution of $M$.
1. Let $m\ge2$ be an integer, and let $F(A)=A/mA$ for abelian groups $A$. A free resolution $0\to P_1\to P_0\to A\to0$ and the multiplication by $m$ give by the snake lemma an exact sequence

   $$
   0\to A[m]\to P_1/mP_1\to P_0/mP_0\to A/mA\to0,
   $$

   where $A[m]=\{a\in A\mid ma=0\}$. So $\mathrm L_1F(A)\cong A[m]$ and $\mathrm L_nF=0$ for $n\ge2$.
1. The functor $G(A)=A[m]$ is left exact and not zero, and $G(P)=0$ for every free abelian group $P$. So $\mathrm L_nG=0$ for all $n\ge0$. The morphism $\mathrm L_0G\to G$ is not an isomorphism.

:::

% history

Cartan and Eilenberg define the derived functors of additive functors on modules by projective and injective resolutions (Chapter V of {cite}`CartanEilenberg1956`). Weibel's book proves the comparison theorem and the long exact sequence of left derived functors, and it contains the computation by acyclic resolutions as an exercise (Theorems 2.2.6 and 2.4.6 and Exercise 2.4.3 of {cite}`Weibel1994`). The Stacks Project constructs projective resolutions of complexes that are bounded above, and of short exact sequences of such complexes, and it compares morphisms from complexes of projective objects (Tags 0646, 0649, 064A, and 064C of {cite}`StacksProject`). The construction by derived categories is on [](#sec-k-injective-complexes).

% formalisation-note

In Mathlib, projective resolutions are in the files `Mathlib/CategoryTheory/Preadditive/Projective/Resolution.lean` and `Mathlib/CategoryTheory/Abelian/Projective/Resolution.lean`, by Markus Himmel, Kim Morrison, Jakob von Raumer, and Joël Riou. The left derived functors are in `Mathlib/CategoryTheory/Abelian/LeftDerived.lean`, by Kim Morrison, Riccardo Brasca, Adam Topaz, Jujian Zhang, and Joël Riou. The links do not cover the horseshoe lemma, the long exact sequences, the universal property of $\mathrm L_0F$, and acyclic resolutions.
