(sec-freyd-categories)=
# Freyd categories

The Freyd category of an additive category $\mathcal P$ has the morphisms of $\mathcal P$ as its objects. A morphism $\rho\colon R\to A$ is regarded as a presentation, by generators in $A$ and relations in $R$, of an object that would be the cokernel of $\rho$. In this way every additive category is embedded in a universal category with cokernels. For the category of free modules of finite rank over a ring one obtains the finitely presented modules. The Freyd category is abelian if and only if every morphism of $\mathcal P$ has a weak kernel.

This page contains the following statements.

* {prf:ref}`def-homotopy-of-morphisms-of-arrows` and {prf:ref}`prop-homotopies-of-morphisms-of-arrows` are about homotopies in an arrow category. {prf:ref}`def-freyd-category` introduces the Freyd category.
* {prf:ref}`thm-freyd-category-basic` contains the construction of cokernels, and {prf:ref}`thm-universal-property-of-the-freyd-category` is the universal property.
* {prf:ref}`thm-freyd-categories-and-finite-presentations` identifies Freyd categories with categories of finitely presented objects, in particular of finitely presented modules.
* {prf:ref}`def-weak-kernel` introduces weak kernels. By {prf:ref}`thm-abelian-freyd-categories` they exist if and only if the Freyd category is abelian, and {prf:ref}`thm-exact-functors-on-freyd-categories` describes the exact functors on it.
* {prf:ref}`ex-freyd-categories` contains rings, abelian categories, and triangulated categories.

Throughout, $\mathcal P$ is an additive category ({prf:ref}`def-additive-category`).

## Homotopies of morphisms of arrows

An object of the arrow category of $\mathcal P$ is a morphism $\rho\colon R\to A$ of $\mathcal P$, which we write as $(R\xrightarrow{\rho}A)$. A morphism to $(S\xrightarrow{\sigma}B)$ is a pair $(\beta,\alpha)$ of morphisms $\beta\colon R\to S$ and $\alpha\colon A\to B$ with $\alpha\rho=\sigma\beta$. The arrow category is additive. The addition is that of the components, and direct sums are formed componentwise.

:::{prf:definition} Homotopies in the arrow category
:label: def-homotopy-of-morphisms-of-arrows

Let $(\beta,\alpha)$ and $(\beta',\alpha')$ be morphisms from $(R\xrightarrow{\rho}A)$ to $(S\xrightarrow{\sigma}B)$. A *right homotopy* from the first to the second is a morphism $h\colon A\to S$ with $\alpha-\alpha'=\sigma h$. A *left homotopy* is a morphism $h\colon A\to S$ with $\beta-\beta'=h\rho$. The morphisms are *right homotopic* or *left homotopic* if such an $h$ exists.
:::

:::{prf:proposition} Calculus of homotopies
:label: prop-homotopies-of-morphisms-of-arrows

The morphisms of the arrow category of $\mathcal P$ that are right homotopic to $0$ form an ideal, and two morphisms are right homotopic if and only if their difference belongs to this ideal. The same holds for left homotopies. So both relations are congruences that are compatible with the addition.
:::

:::{prf:proof}
The second assertion is clear. Let $(\beta,\alpha)\colon(R\xrightarrow{\rho}A)\to(S\xrightarrow{\sigma}B)$ with $\alpha=\sigma h$. The morphisms with this property form a subgroup. For a morphism $(\delta,\gamma)$ from $(S\xrightarrow{\sigma}B)$ to $(T\xrightarrow{\tau}C)$ we have $\gamma\alpha=\gamma\sigma h=\tau(\delta h)$, and for a morphism $(\delta,\gamma)$ to $(R\xrightarrow{\rho}A)$ we have $\alpha\gamma=\sigma(h\gamma)$. So the composites are right homotopic to $0$. If instead $\beta=h\rho$, then $\delta\beta=(\delta h)\rho$ in the first case, and in the second case, for a morphism $(\delta,\gamma)$ from $(T\xrightarrow{\tau}C)$, we have $\beta\delta=h\rho\delta=(h\gamma)\tau$. The last assertion follows from {prf:ref}`prop-quotient-additive`.
:::

:::{prf:definition} Freyd category
:label: def-freyd-category

The *Freyd category* $\mathrm{Fr}(\mathcal P)$ of $\mathcal P$ is the quotient of the arrow category of $\mathcal P$ by the relation of right homotopy. The functor $E\colon\mathcal P\to\mathrm{Fr}(\mathcal P)$ maps $A$ to $(0\to A)$ and $\alpha$ to the class of $(0,\alpha)$.
:::

The class of a morphism $(\beta,\alpha)$ in $\mathrm{Fr}(\mathcal P)$ depends only on $\alpha$, because two morphisms with the same second component are right homotopic, with the homotopy $0$. We write $[\alpha]$ for it. So a morphism in $\mathrm{Fr}(\mathcal P)$ from $(R\xrightarrow{\rho}A)$ to $(S\xrightarrow{\sigma}B)$ is given by a morphism $\alpha\colon A\to B$ for which $\alpha\rho$ factors through $\sigma$, and $[\alpha]=0$ if and only if $\alpha$ factors through $\sigma$.

## Cokernels and the universal property

:::{prf:theorem} Properties of the Freyd category
:label: thm-freyd-category-basic

1. The category $\mathrm{Fr}(\mathcal P)$ is additive, and the functor $E$ is additive, full, and faithful.
1. If $\alpha\colon A\to B$ is an isomorphism of $\mathcal P$, then every morphism $[\alpha]\colon(R\xrightarrow{\rho}A)\to(S\xrightarrow{\sigma}B)$ is an epimorphism.
1. Every morphism of $\mathrm{Fr}(\mathcal P)$ has a cokernel. The cokernel of a morphism $[\alpha]\colon(R\xrightarrow{\rho}A)\to(S\xrightarrow{\sigma}B)$ is the morphism

   $$
   [1_B]\colon(S\xrightarrow{\sigma}B)\to\bigl(S\oplus A\xrightarrow{(\sigma\ \alpha)}B\bigr).
   $$
1. For every object $M=(R\xrightarrow{\rho}A)$ the morphism $[1_A]\colon EA\to M$ is a cokernel of $E\rho\colon ER\to EA$. For every object $P$ of $\mathcal P$, every morphism $EP\to M$ factors through $[1_A]$.

:::

:::{prf:proof}
(1) The first assertion follows from {prf:ref}`prop-quotient-additive`, since the arrow category is additive. A morphism from $(0\to A)$ to $(0\to B)$ in the arrow category is a morphism $A\to B$, and it is right homotopic to $0$ only if it is $0$.

(2) Let $[\gamma]\colon(S\xrightarrow{\sigma}B)\to(T\xrightarrow{\tau}C)$ with $[\gamma][\alpha]=0$. Then $\gamma\alpha=\tau h$ for a morphism $h$, and hence $\gamma=\tau(h\alpha^{-1})$. So $[\gamma]=0$.

(3) The morphism $[1_B]$ is defined, because $\sigma$ factors through $(\sigma\ \alpha)$, and it is an epimorphism by (2). Its composite with $[\alpha]$ is zero, because $\alpha$ factors through $(\sigma\ \alpha)$. Let $[\gamma]\colon(S\xrightarrow{\sigma}B)\to(T\xrightarrow{\tau}C)$ with $[\gamma][\alpha]=0$. Then $\gamma\sigma=\tau\delta$ and $\gamma\alpha=\tau h$ for morphisms $\delta\colon S\to T$ and $h\colon A\to T$. So $\gamma(\sigma\ \alpha)=\tau(\delta\ h)$, and $\gamma$ defines a morphism from $(S\oplus A\to B)$ to $(T\to C)$. Its composite with $[1_B]$ is $[\gamma]$.

(4) By (3) the cokernel of $E\rho$ is $[1_A]\colon EA\to(0\oplus R\to A)$, and the target is $M$. A morphism $EP\to M$ is given by a morphism $\alpha\colon P\to A$ of $\mathcal P$. So it is the composite of $E\alpha\colon EP\to EA$ with $[1_A]$.
:::

:::{prf:theorem} Universal property of the Freyd category
:label: thm-universal-property-of-the-freyd-category

Let $\mathcal D$ be an additive category in which every morphism has a cokernel. Composition with $E$ is an equivalence from the category of additive functors $\mathrm{Fr}(\mathcal P)\to\mathcal D$ that preserve cokernels to the category of additive functors $\mathcal P\to\mathcal D$. The functor $\overline F$ that corresponds to $F\colon\mathcal P\to\mathcal D$ maps $(R\xrightarrow{\rho}A)$ to the cokernel of $F\rho$.
:::

:::{prf:proof}
Let $F\colon\mathcal P\to\mathcal D$ be an additive functor. For every object $M=(R\xrightarrow{\rho}A)$ we choose a cokernel $\pi_M\colon FA\to\overline FM$ of $F\rho$. For a morphism $[\alpha]\colon M\to N$ with $N=(S\xrightarrow{\sigma}B)$ and $\alpha\rho=\sigma\beta$ we have $\pi_NF(\alpha)F(\rho)=\pi_NF(\sigma)F(\beta)=0$. So there is a unique morphism $\overline F[\alpha]$ with $\overline F[\alpha]\pi_M=\pi_NF(\alpha)$. If $\alpha=\sigma h$, then $\pi_NF(\alpha)=0$, and so $\overline F[\alpha]$ depends only on the class $[\alpha]$. This defines an additive functor $\overline F$ with $\overline FE\cong F$. It preserves cokernels. Indeed, by {prf:ref}`thm-freyd-category-basic`(3) we have to show that $\overline F[1_B]$ is a cokernel of $\overline F[\alpha]$, where the target of $[1_B]$ is $(S\oplus A\xrightarrow{(\sigma\ \alpha)}B)$. Morphisms from the cokernel of $(F\sigma\ F\alpha)$ to an object $D$ are the morphisms $u\colon FB\to D$ with $uF(\sigma)=0$ and $uF(\alpha)=0$. These are the morphisms $v\colon\overline FN\to D$ with $v\,\overline F[\alpha]=0$, because $\pi_M$ is an epimorphism.

Let $G$ and $H$ be additive functors that preserve cokernels, and let $\theta\colon GE\to HE$ be a natural transformation. By {prf:ref}`thm-freyd-category-basic`(4) the morphism $G[1_A]\colon GEA\to GM$ is a cokernel of $GE\rho$, and the same holds for $H$. So there is a unique morphism $\overline\theta_M\colon GM\to HM$ with $\overline\theta_MG[1_A]=H[1_A]\theta_A$. These morphisms are natural in $M$, since this can be checked after composition with the epimorphisms $G[1_A]$. So composition with $E$ is full, faithful, and essentially surjective, and {prf:ref}`thm-equivalence-criterion` applies.
:::

:::{prf:theorem} Finitely presented objects
:label: thm-freyd-categories-and-finite-presentations

Let $\mathcal A$ be an abelian category, and let $F\colon\mathcal P\to\mathcal A$ be a full and faithful additive functor such that for every object $P$ of $\mathcal P$ and every epimorphism $M\to N$ of $\mathcal A$, every morphism $FP\to N$ factors through $M\to N$. Then the functor $\overline F\colon\mathrm{Fr}(\mathcal P)\to\mathcal A$ of {prf:ref}`thm-universal-property-of-the-freyd-category` is full and faithful. The objects isomorphic to an object in its image are the objects $M$ of $\mathcal A$ for which there is an exact sequence $FR\to FA\to M\to0$ with $R$ and $A$ in $\mathcal P$.
:::

:::{prf:proof}
The description of the image is clear, because every morphism $FR\to FA$ is of the form $F\rho$. Let $M=(R\xrightarrow{\rho}A)$ and $N=(S\xrightarrow{\sigma}B)$, with the exact sequences

$$
FR\xrightarrow{F\rho}FA\xrightarrow{\pi_M}\overline FM\to0\qquad\text{and}\qquad FS\xrightarrow{F\sigma}FB\xrightarrow{\pi_N}\overline FN\to0 .
$$

Let $f\colon\overline FM\to\overline FN$ be a morphism. By assumption $f\pi_M=\pi_NF(\alpha)$ for a morphism $\alpha\colon A\to B$. Then $\pi_NF(\alpha\rho)=0$. So $F(\alpha\rho)$ factors through the image of $F\sigma$, which is the kernel of $\pi_N$. As $FS$ maps onto this image, the assumption gives a morphism $\beta\colon R\to S$ with $F(\alpha\rho)=F(\sigma\beta)$, and hence $\alpha\rho=\sigma\beta$. So $\alpha$ defines a morphism $[\alpha]\colon M\to N$ with $\overline F[\alpha]=f$. If $f=0$, then $\pi_NF(\alpha)=0$, and in the same way $\alpha$ factors through $\sigma$. So $[\alpha]=0$. This shows that $\overline F$ is full and faithful.
:::

If $\mathcal P$ is small, then the Yoneda functor $A\mapsto h_A$ from $\mathcal P$ to the category $\mathbf{Mod}\text{-}\mathcal P$ of additive functors $\mathcal P^{\mathrm{op}}\to\mathbf{Ab}$ satisfies the assumptions of {prf:ref}`thm-freyd-categories-and-finite-presentations`. Indeed, a morphism $h_P\to N$ is an element of $N(P)$ by the Yoneda lemma ({prf:ref}`thm-linear-yoneda`), and $M(P)\to N(P)$ is surjective for an epimorphism $M\to N$. So $\mathrm{Fr}(\mathcal P)$ is equivalent to the category of the *finitely presented* functors, which are the functors $M$ with an exact sequence $h_R\to h_A\to M\to0$.

## Weak kernels

:::{prf:definition} Weak kernel
:label: def-weak-kernel

Let $\alpha\colon A\to B$ be a morphism of $\mathcal P$. A *weak kernel* of $\alpha$ is a morphism $\kappa\colon K\to A$ with $\alpha\kappa=0$ such that every morphism $\tau\colon T\to A$ with $\alpha\tau=0$ is of the form $\tau=\kappa\upsilon$ for at least one $\upsilon\colon T\to K$. The category $\mathcal P$ *has weak kernels* if every morphism of $\mathcal P$ has a weak kernel.
:::

A kernel is a weak kernel for which $\upsilon$ is unique.

:::{prf:theorem} Abelian Freyd categories
:label: thm-abelian-freyd-categories

The Freyd category $\mathrm{Fr}(\mathcal P)$ is abelian if and only if $\mathcal P$ has weak kernels. In this case a kernel of a morphism $[\alpha]\colon(R\xrightarrow{\rho}A)\to(S\xrightarrow{\sigma}B)$ is obtained as follows. Let

$$
\begin{pmatrix}\kappa\\\lambda\end{pmatrix}\colon K\to A\oplus S\qquad\text{and}\qquad\begin{pmatrix}\mu\\\nu\end{pmatrix}\colon L\to K\oplus R
$$

be weak kernels of $(\alpha\ \,{-\sigma})\colon A\oplus S\to B$ and of $(\kappa\ \,{-\rho})\colon K\oplus R\to A$. Then $[\kappa]\colon(L\xrightarrow{\mu}K)\to(R\xrightarrow{\rho}A)$ is a kernel of $[\alpha]$.
:::

:::{prf:proof}
Suppose that $\mathrm{Fr}(\mathcal P)$ is abelian, and let $\alpha\colon A\to B$ be a morphism of $\mathcal P$. Let $m\colon M\to EA$ be a kernel of $E\alpha$, where $M=(R\xrightarrow{\rho}K)$. The composite of $m$ with $[1_K]\colon EK\to M$ is of the form $E\kappa$ with $\kappa\colon K\to A$, and $\alpha\kappa=0$. If $\tau\colon T\to A$ satisfies $\alpha\tau=0$, then $E\tau=mt$ for a morphism $t\colon ET\to M$, and by {prf:ref}`thm-freyd-category-basic`(4) we have $t=[1_K]E\upsilon$ for a morphism $\upsilon\colon T\to K$. So $E\tau=E(\kappa\upsilon)$, and $\tau=\kappa\upsilon$. Hence $\kappa$ is a weak kernel of $\alpha$.

Now suppose that $\mathcal P$ has weak kernels. First we verify the construction of the kernel. We have $\alpha\kappa=\sigma\lambda$ and $\kappa\mu=\rho\nu$. So $[\kappa]$ is a morphism as stated, and $[\alpha][\kappa]=0$. Let $[\tau]\colon(U\xrightarrow{\omega}T)\to(R\xrightarrow{\rho}A)$ be a morphism with $[\alpha][\tau]=0$. Then $\alpha\tau=\sigma h$ for a morphism $h\colon T\to S$, and so there is $\upsilon\colon T\to K$ with $\tau=\kappa\upsilon$ and $h=\lambda\upsilon$. Moreover $\tau\omega=\rho\delta$ for some $\delta\colon U\to R$. Then $\kappa(\upsilon\omega)=\rho\delta$, and so $\upsilon\omega$ factors through $\mu$. Hence $\upsilon$ defines a morphism $[\upsilon]\colon(U\xrightarrow{\omega}T)\to(L\xrightarrow{\mu}K)$ with $[\kappa][\upsilon]=[\tau]$. It remains to show that $[\kappa]$ is a monomorphism. If $[\kappa][\upsilon]=0$, then $\kappa\upsilon=\rho\delta$ for some $\delta$, and hence $\upsilon$ factors through $\mu$. So $[\upsilon]=0$.

The category $\mathrm{Fr}(\mathcal P)$ is additive and has cokernels by {prf:ref}`thm-freyd-category-basic`. By {prf:ref}`def-abelian-category` it remains to show that every monomorphism is a kernel and that every epimorphism is a cokernel. Let $[\alpha]$ be a monomorphism as above. We show that it is a kernel of its cokernel $[1_B]\colon(S\xrightarrow{\sigma}B)\to(S\oplus A\to B)$. Let $[\tau]\colon(U\xrightarrow{\omega}T)\to(S\xrightarrow{\sigma}B)$ be a morphism with $[1_B][\tau]=0$. Then $\tau=\sigma u+\alpha v$ for some $u\colon T\to S$ and $v\colon T\to A$, and $\tau\omega=\sigma\delta$ for some $\delta\colon U\to S$. So $\alpha v\omega=\sigma(\delta-u\omega)$. Thus $v\omega$ defines a morphism $EU\to(R\xrightarrow{\rho}A)$ whose composite with $[\alpha]$ is $0$. As $[\alpha]$ is a monomorphism, $v\omega$ factors through $\rho$. So $v$ defines a morphism $[v]\colon(U\xrightarrow{\omega}T)\to(R\xrightarrow{\rho}A)$, and $[\alpha][v]=[\tau]$ since $\tau-\alpha v=\sigma u$. The factorisation is unique because $[\alpha]$ is a monomorphism.

Let $[\alpha]$ be an epimorphism. Then its cokernel is $0$, and so $1_B$ factors through $(\sigma\ \alpha)$, say $1_B=\sigma u+\alpha v$. We show that $[\alpha]$ is a cokernel of its kernel $[\kappa]$. Let $[\gamma]\colon(R\xrightarrow{\rho}A)\to(T\xrightarrow{\tau}C)$ be a morphism with $[\gamma][\kappa]=0$, and let $\gamma\kappa=\tau h$. If a morphism $x\colon X\to A$ satisfies $\alpha x=\sigma y$ for some $y$, then $x$ factors through $\kappa$, and hence $\gamma x$ factors through $\tau$. We apply this to two morphisms. For $x=v\sigma$ we have $\alpha v\sigma=(1_B-\sigma u)\sigma=\sigma(1_S-u\sigma)$. So $\gamma v\sigma$ factors through $\tau$, and $\gamma v$ defines a morphism $[\gamma v]\colon(S\xrightarrow{\sigma}B)\to(T\xrightarrow{\tau}C)$. For $x=1_A-v\alpha$ we have $\alpha(1_A-v\alpha)=\alpha-(1_B-\sigma u)\alpha=\sigma u\alpha$. So $\gamma-\gamma v\alpha$ factors through $\tau$, which means that $[\gamma v][\alpha]=[\gamma]$. The factorisation is unique because $[\alpha]$ is an epimorphism.
:::

:::{prf:theorem} Exact functors on Freyd categories
:label: thm-exact-functors-on-freyd-categories

Suppose that $\mathcal P$ has weak kernels. Let $F\colon\mathcal P\to\mathcal A$ be an additive functor to an abelian category, and let $\overline F\colon\mathrm{Fr}(\mathcal P)\to\mathcal A$ be the corresponding functor. The functor $\overline F$ is exact if and only if for every morphism $\alpha\colon A\to B$ of $\mathcal P$ and every weak kernel $\kappa\colon K\to A$ of $\alpha$ the sequence $FK\xrightarrow{F\kappa}FA\xrightarrow{F\alpha}FB$ is exact.
:::

:::{prf:proof}
Let $\kappa$ be a weak kernel of $\alpha$. We show that $EK\to EA\to EB$ is exact. By the proof of {prf:ref}`thm-abelian-freyd-categories` the kernel $m\colon M\to EA$ of $E\alpha$ and a presentation $[1_{K'}]\colon EK'\to M$ give a weak kernel $\kappa'\colon K'\to A$ of $\alpha$ with $E\kappa'=m[1_{K'}]$. Since $\kappa'$ factors through $\kappa$, the image of $E\kappa$ contains the image of $E\kappa'$, which is $M$. It is contained in $M$ because $\alpha\kappa=0$. So the sequence is exact. If $\overline F$ is exact, it follows that $FK\to FA\to FB$ is exact.

Conversely, suppose that $F$ has the stated property. The functor $\overline F$ preserves cokernels, and we show that it preserves kernels. We use the notation of {prf:ref}`thm-abelian-freyd-categories`. The objects $\overline FM$ are the cokernels $\pi_A\colon FA\to\overline F(R\xrightarrow{\rho}A)$, $\pi_B$, and $\pi_K\colon FK\to\overline F(L\xrightarrow{\mu}K)$. By assumption the sequences

$$
FK\to FA\oplus FS\xrightarrow{(F\alpha\ {-F\sigma})}FB\qquad\text{and}\qquad FL\to FK\oplus FR\xrightarrow{(F\kappa\ {-F\rho})}FA
$$

are exact. We argue with generalised elements ({prf:ref}`prop-generalised-elements`), and after each step we pass to a refinement. Let $x$ be a generalised element of $\overline F(R\xrightarrow{\rho}A)$ with $\overline F[\alpha]x=0$. After a refinement $x=\pi_Aa$ with an element $a$ of $FA$. Then $\pi_BF(\alpha)a=0$, and so $F(\alpha)a=F(\sigma)s$ for some $s$. By the first exact sequence $a=F(\kappa)c$ for some $c$, and hence $x=\overline F[\kappa]\pi_Kc$. Now let $y$ be a generalised element of $\overline F(L\xrightarrow{\mu}K)$ with $\overline F[\kappa]y=0$, and let $y=\pi_Kc$. Then $F(\kappa)c=F(\rho)r$ for some $r$, and by the second exact sequence $c=F(\mu)l$ for some $l$. So $y=0$. This shows that $\overline F[\kappa]$ is a kernel of $\overline F[\alpha]$.
:::

:::{prf:example} Freyd categories
:label: ex-freyd-categories

1. Let $R$ be a ring, and let $\mathcal P$ be the category of free right $R$-modules of finite rank. By {prf:ref}`thm-freyd-categories-and-finite-presentations` $\mathrm{Fr}(\mathcal P)$ is equivalent to the category of the right $R$-modules $M$ with an exact sequence $R^m\to R^n\to M\to0$. These are the finitely presented right $R$-modules.
1. In the situation of (1), a morphism $R^n\to R^m$ has a weak kernel if and only if its kernel is a finitely generated module. So by {prf:ref}`thm-abelian-freyd-categories` the category of finitely presented right $R$-modules is abelian if and only if all kernels of homomorphisms $R^n\to R^m$ are finitely generated. This is the case if $R$ is right Noetherian.
1. Let $\mathcal A$ be an abelian category. It has kernels, so $\mathrm{Fr}(\mathcal A)$ is abelian. The identity functor of $\mathcal A$ corresponds to an exact functor $\mathrm{Fr}(\mathcal A)\to\mathcal A$, which maps a morphism to its cokernel, by {prf:ref}`thm-exact-functors-on-freyd-categories`.
1. Let $\mathcal T$ be an additive category with the structure of a pretriangulated category. Every morphism $g\colon Y\to Z$ belongs to a distinguished triangle $X\xrightarrow{f}Y\xrightarrow{g}Z\to X[1]$, and $f$ is a weak kernel of $g$ by {prf:ref}`thm-representable-exactness-for-triangles`. So $\mathrm{Fr}(\mathcal T)$ is abelian. By {prf:ref}`thm-exact-functors-on-freyd-categories`, the additive functors $F\colon\mathcal T\to\mathcal A$ to an abelian category that map distinguished triangles to exact sequences $FX\to FY\to FZ$ correspond to the exact functors $\mathrm{Fr}(\mathcal T)\to\mathcal A$.

:::

% history

Posur credits Freyd with the theorem that the Freyd category is abelian if and only if weak kernels exist, and reports that Freyd gave one proof by means of functor categories and a more elementary one (Section 3 of {cite}`Posur2021`). Posur's account contains explicit constructions of kernels and cokernels, which can be carried out by a computer.

For a triangulated category the Freyd category is the target of the universal functor to an abelian category that turns distinguished triangles into exact sequences. According to Krause it appears in the thesis of Verdier and in the work of Freyd on stable homotopy, and the description by functors with a finite presentation, which are called coherent there, goes back to Auslander (Appendix A, Notes of {cite}`Krause2010`).

% formalisation-note

In Mathlib, homotopies of morphisms of arrows and the Freyd category are in the directory `Mathlib/CategoryTheory/Preadditive/FreydCategory`, by Sophie Morel. The file `RightFreyd.lean` contains the category, the functor from the additive category, and the cokernels. Weak kernels are in `Mathlib/CategoryTheory/Limits/WeakLimits/WeakKernels.lean`, by the same author. The links do not cover the universal property, finitely presented objects, and the theorems on categories with weak kernels.
