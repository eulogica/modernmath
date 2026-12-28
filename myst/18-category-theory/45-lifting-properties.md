(sec-lifting-properties)=
# Lifting properties and weak factorisation systems

A lifting property says that certain commutative squares have a diagonal. A class of morphisms that is defined by a lifting property is closed under many constructions, and often
it suffices to test the property on a small set of squares.

For example, a map $p\colon X\to Y$ of sets is surjective if and only if every map from a one-point set to $Y$ is the composite of $p$ and a map to $X$. Then much more is true: if $A$ is a subset of $B$, and if $u\colon A\to X$ and $v\colon B\to Y$ are maps such that $p\circ u$ is the restriction of $v$, then
$u$ extends to a map $h\colon B\to X$ with $p\circ h=v$. One chooses the values of $h$ outside $A$ one at a time. So the inclusion of the empty set into a point generates all injective maps, as far as lifting is concerned.

This page contains the following statements.

* {prf:ref}`def-lifting-property` introduces lifting properties.
* {prf:ref}`prop-lifting-galois` gives their formal properties.
* {prf:ref}`prop-lifting-adjunction` transports them along an adjunction.
* {prf:ref}`def-retract-morphism` and {prf:ref}`def-transfinite-composition` introduce retracts of morphisms and transfinite compositions.
* {prf:ref}`prop-lifting-closure` lists the constructions that preserve a lifting property.
* {prf:ref}`prop-retract-argument` is the retract argument.
* {prf:ref}`def-weak-factorisation-system` introduces weak factorisation systems, and {prf:ref}`prop-weak-factorisation-criterion` characterises them.
* {prf:ref}`def-relative-cell-complex` introduces relative cell complexes, and {prf:ref}`prop-relative-cell-complexes` gives their basic properties.
* {prf:ref}`def-permits-small-object-argument` states a condition of smallness.
* {prf:ref}`thm-small-object-argument` is the small object argument, and {prf:ref}`cor-small-object-argument-retracts` describes the class of morphisms that a set generates.
* {prf:ref}`def-pushout-product` introduces pushout-products and pullback-homs, and {prf:ref}`prop-pushout-product-lifting` relates their lifting properties.

All limits and colimits in question are small, and we write composites from right to left. All categories are locally small, and we write $\mathcal C(A,B)$ for the set of morphisms from $A$ to $B$ in a category $\mathcal C$.

## Lifting properties

:::{prf:definition} Lifting property
:label: def-lifting-property

Let $i\colon A\to B$ and $p\colon X\to Y$ be morphisms of a category $\mathcal C$. The morphism $i$ has the *left lifting property* with respect to $p$, and $p$ has the *right lifting property* with respect to $i$, if for every commutative square

$$
\begin{array}{ccc}
A&\xrightarrow{\;u\;}&X\\
{\scriptstyle i}\downarrow&&\downarrow{\scriptstyle p}\\
B&\xrightarrow{\;v\;}&Y
\end{array}
$$

there is a morphism $h\colon B\to X$ with $hi=u$ and $ph=v$. Such an $h$ is a *lift* in the square.

For a class $\mathcal I$ of morphisms of $\mathcal C$ let $\operatorname{llp}(\mathcal I)$ be the class of the morphisms that have the left lifting property with respect to every element of $\mathcal I$, and let $\operatorname{rlp}(\mathcal I)$ be the class of the morphisms that have the right lifting property with respect to every element of $\mathcal I$.
:::

:::{prf:proposition} Formal properties of lifting
:label: prop-lifting-galois

Let $\mathcal I$ and $\mathcal J$ be classes of morphisms of a category $\mathcal C$.

1. A morphism $i$ has the left lifting property with respect to $p$ in $\mathcal C$ if and only if $p$ has the left lifting property with respect to $i$ in the opposite category $\mathcal C^{\mathrm{op}}$.
1. We have $\mathcal I\subseteq\operatorname{llp}(\mathcal J)$ if and only if $\mathcal J\subseteq\operatorname{rlp}(\mathcal I)$. If $\mathcal I\subseteq\mathcal J$, then $\operatorname{llp}(\mathcal J)\subseteq\operatorname{llp}(\mathcal I)$ and $\operatorname{rlp}(\mathcal J)\subseteq\operatorname{rlp}(\mathcal I)$.
1. We have $\mathcal I\subseteq\operatorname{llp}(\operatorname{rlp}(\mathcal I))$ and $\mathcal I\subseteq\operatorname{rlp}(\operatorname{llp}(\mathcal I))$. Moreover $\operatorname{rlp}(\operatorname{llp}(\operatorname{rlp}(\mathcal I)))=\operatorname{rlp}(\mathcal I)$ and $\operatorname{llp}(\operatorname{rlp}(\operatorname{llp}(\mathcal I)))=\operatorname{llp}(\mathcal I)$.
1. An isomorphism has both lifting properties with respect to every morphism. A morphism that has the left lifting property with respect to itself is an isomorphism.

:::

:::{prf:proof}
Part (1) holds because a commutative square in $\mathcal C$ is a commutative square in $\mathcal C^{\mathrm{op}}$ with the two vertical morphisms exchanged, and a lift in one is a lift in the other.
Both conditions in (2) say that every element of $\mathcal I$ has the left lifting property with respect to every element of $\mathcal J$. The other statements in (2) are clear from the definition.

If we apply (2) to $\operatorname{rlp}(\mathcal I)\subseteq\operatorname{rlp}(\mathcal I)$ and to $\operatorname{llp}(\mathcal I)\subseteq\operatorname{llp}(\mathcal I)$, we obtain the two inclusions in (3). The first of them, applied to $\operatorname{llp}(\mathcal I)$ in place of $\mathcal I$, gives
$\operatorname{llp}(\mathcal I)\subseteq\operatorname{llp}(\operatorname{rlp}(\operatorname{llp}(\mathcal I)))$. The second inclusion and (2) give the opposite inclusion. The equality for $\operatorname{rlp}$ is proved in the same way.

For (4) consider the square in {prf:ref}`def-lifting-property`. If $i$ is an isomorphism, then $h=ui^{-1}$ is a lift, since $pui^{-1}=vii^{-1}=v$. The other case follows by (1). If a morphism $f\colon A\to B$ has the left lifting property with respect to itself, then the square with $i=p=f$, $u=1_A$, and $v=1_B$ has a lift $h$. So $hf=1_A$ and $fh=1_B$.
:::

:::{prf:proposition} Lifting and adjunctions
:label: prop-lifting-adjunction

Let $F\colon\mathcal C\to\mathcal D$ be a functor with a right adjoint $G\colon\mathcal D\to\mathcal C$. Let $i$ be a morphism of $\mathcal C$ and $p$ a morphism of $\mathcal D$. Then $F(i)$ has the left lifting property with respect to $p$ if and only if $i$ has the left lifting property with respect to $G(p)$.
:::

:::{prf:proof}
Let $i\colon A\to B$ and $p\colon X\to Y$. We write $f\mapsto f^\sharp$ for the bijections $\mathcal D(FC,Z)\to\mathcal C(C,GZ)$ of the adjunction. By naturality $(f\circ F(i))^\sharp=f^\sharp\circ i$ and $(p\circ f)^\sharp=G(p)\circ f^\sharp$. Hence morphisms $u\colon FA\to X$ and $v\colon FB\to Y$ satisfy $pu=vF(i)$ if and only if $G(p)u^\sharp=v^\sharp i$. In this way the squares from $F(i)$ to $p$ correspond bijectively to the squares from $i$ to $G(p)$. For the same reason $h\colon FB\to X$ is a lift in the first square if and only if $h^\sharp$ is a lift in the second one.
:::

## Closure properties

:::{prf:definition} Retracts of objects and morphisms
:label: def-retract-morphism

Let $\mathcal C$ be a category. An object $X$ is a *retract* of an object $Y$ if there are morphisms $s\colon X\to Y$ and $r\colon Y\to X$ with $rs=1_X$. A morphism $f\colon A\to B$ is a *retract* of a morphism $g\colon A'\to B'$ if there is a commutative diagram

$$
\begin{array}{ccccc}
A&\xrightarrow{\;s\;}&A'&\xrightarrow{\;r\;}&A\\
{\scriptstyle f}\downarrow&&{\scriptstyle g}\downarrow&&\downarrow{\scriptstyle f}\\
B&\xrightarrow{\;s'\;}&B'&\xrightarrow{\;r'\;}&B
\end{array}
$$

with $rs=1_A$ and $r's'=1_B$. A class $\mathcal I$ of morphisms is *closed under retracts* if it contains every retract of an element of $\mathcal I$.
:::

A functor takes retracts of objects and of morphisms to retracts, since it preserves commutative diagrams and identities.

:::{prf:definition} Transfinite composition
:label: def-transfinite-composition

Let $\lambda$ be an ordinal with $\lambda>0$. We regard it as a category with one morphism $\alpha\to\beta$ for $\alpha\leq\beta<\lambda$. A *$\lambda$-sequence* in a category $\mathcal C$ is a functor $X\colon\lambda\to\mathcal C$, $\alpha\mapsto X_\alpha$, such that for every limit ordinal $\gamma<\lambda$ the object $X_\gamma$, with the morphisms $X_\alpha\to X_\gamma$ for $\alpha<\gamma$, is a colimit of the objects $X_\alpha$ with $\alpha<\gamma$. If $X_\lambda$ is a colimit of $X$, then the canonical morphism $X_0\to X_\lambda$ is a *composition* of the $\lambda$-sequence.

Let $\mathcal I$ be a class of morphisms of $\mathcal C$. A morphism is a *transfinite composition* of elements of $\mathcal I$ if it is a composition of a $\lambda$-sequence $X$, for some $\lambda$, such that $X_\alpha\to X_{\alpha+1}$ belongs to $\mathcal I$ whenever $\alpha+1<\lambda$. The class $\mathcal I$ is *closed under transfinite composition* if it contains all these morphisms.
:::

If $\lambda=\mu+1$ is a successor ordinal, then we can take $X_\lambda=X_\mu$. So the transfinite compositions with $\lambda=1$ are the isomorphisms, those with $\lambda=2$ include the elements of $\mathcal I$, and those with $\lambda=3$ include the composites of two elements of $\mathcal I$. In particular, a class that is closed under transfinite composition contains all isomorphisms and is closed under composition.

:::{prf:proposition} Closure properties of lifting
:label: prop-lifting-closure

Let $\mathcal I$ be a class of morphisms of a category $\mathcal C$. The class $\operatorname{llp}(\mathcal I)$ has the following properties.

1. It is closed under transfinite composition. In particular, it contains the isomorphisms and is closed under composition.
1. It is closed under pushouts: if $i\colon A\to B$ belongs to it and

   $$
   \begin{array}{ccc}
   A&\xrightarrow{\;a\;}&A'\\
   {\scriptstyle i}\downarrow&&\downarrow{\scriptstyle i'}\\
   B&\xrightarrow{\;b\;}&B'
   \end{array}
   $$

   is a pushout, then $i'$ belongs to it.
1. It is closed under coproducts: if $i_s\colon A_s\to B_s$, for $s$ in a set $S$, belong to it and the coproducts exist, then $\coprod_si_s\colon\coprod_sA_s\to\coprod_sB_s$ belongs to it.
1. It is closed under retracts.

The class $\operatorname{rlp}(\mathcal I)$ contains the isomorphisms and is closed under composition, pullbacks, products, and retracts.
:::

:::{prf:proof}
We fix an element $p\colon E\to D$ of $\mathcal I$.

(1) Let $X$ be a $\lambda$-sequence with colimit $X_\lambda$ such that $X_\alpha\to X_{\alpha+1}$ has the left lifting property with respect to $p$ whenever $\alpha+1<\lambda$. We write $x_{\alpha\beta}\colon X_\alpha\to X_\beta$ for the morphisms with $\alpha\leq\beta\leq\lambda$. Let $u\colon X_0\to E$ and $v\colon X_\lambda\to D$ satisfy $pu=vx_{0\lambda}$. By transfinite recursion ({prf:ref}`thm-transfinite-induction`) we choose morphisms $h_\alpha\colon X_\alpha\to E$ for $\alpha<\lambda$ such that $h_0=u$, $ph_\alpha=vx_{\alpha\lambda}$, and $h_\beta x_{\alpha\beta}=h_\alpha$ for $\alpha\leq\beta$. Given $h_\alpha$, let $h_{\alpha+1}$ be a lift in the square

$$
\begin{array}{ccc}
X_\alpha&\xrightarrow{\;h_\alpha\;}&E\\
\downarrow&&\downarrow{\scriptstyle p}\\
X_{\alpha+1}&\xrightarrow{\;vx_{\alpha+1,\lambda}\;}&D
\end{array}
$$

For a limit ordinal $\gamma<\lambda$ let $h_\gamma$ be the morphism that the $h_\alpha$ with $\alpha<\gamma$ induce on the colimit $X_\gamma$. Then $ph_\gamma=vx_{\gamma\lambda}$, since both sides agree after composition with every $x_{\alpha\gamma}$. All the $h_\alpha$ together induce a morphism $h\colon X_\lambda\to E$ with $hx_{0\lambda}=u$, and for the same reason $ph=v$.

(2) Let $u\colon A'\to E$ and $v\colon B'\to D$ satisfy $pu=vi'$. Then $p(ua)=vi'a=(vb)i$, so there is $h\colon B\to E$ with $hi=ua$ and $ph=vb$. By the universal property of the pushout there is $h'\colon B'\to E$ with $h'i'=u$ and $h'b=h$. The morphisms $ph'$ and $v$ agree after composition with $i'$ and with $b$, so they are equal.

(3) A square from $\coprod_si_s$ to $p$ is a family of squares from the $i_s$ to $p$, and lifts in the latter together form a lift in the former.

(4) Let $f$ be a retract of $g$, with the notation of {prf:ref}`def-retract-morphism`, and let $g$ have the left lifting property with respect to $p$. Let $u\colon A\to E$ and $v\colon B\to D$ satisfy $pu=vf$. Then $p(ur)=vfr=(vr')g$. So there is $h\colon B'\to E$ with $hg=ur$ and $ph=vr'$. The morphism $hs'\colon B\to E$ is a lift, since $hs'f=hgs=urs=u$ and $phs'=vr's'=v$.

The last statement follows from these properties for the opposite category, by {prf:ref}`prop-lifting-galois`(1), since pullbacks and products in $\mathcal C$ are pushouts and coproducts in $\mathcal C^{\mathrm{op}}$.
:::

## Weak factorisation systems

:::{prf:proposition} Retract argument
:label: prop-retract-argument

Let $f=pi$ be a morphism of a category, with $i\colon A\to B$ and $p\colon B\to C$.

1. If $f$ has the left lifting property with respect to $p$, then $f$ is a retract of $i$, by a diagram as in {prf:ref}`def-retract-morphism` in which the morphisms between the domains are identities.
1. If $f$ has the right lifting property with respect to $i$, then $f$ is a retract of $p$, by a diagram in which the morphisms between the codomains are identities.

:::

:::{prf:proof}
In (1) the square with $i\colon A\to B$ on top, $1_C$ at the bottom, $f$ on the left, and $p$ on the right commutes. A lift is a morphism $h\colon C\to B$ with $hf=i$ and $ph=1_C$. So the diagram

$$
\begin{array}{ccccc}
A&\xrightarrow{\;1\;}&A&\xrightarrow{\;1\;}&A\\
{\scriptstyle f}\downarrow&&{\scriptstyle i}\downarrow&&\downarrow{\scriptstyle f}\\
C&\xrightarrow{\;h\;}&B&\xrightarrow{\;p\;}&C
\end{array}
$$

commutes, and it shows that $f$ is a retract of $i$. Part (2) is (1) for the opposite category, by {prf:ref}`prop-lifting-galois`(1).
:::

:::{prf:definition} Weak factorisation system
:label: def-weak-factorisation-system

A *weak factorisation system* in a category $\mathcal C$ is a pair $(\mathcal L,\mathcal R)$ of classes of morphisms such that $\mathcal L=\operatorname{llp}(\mathcal R)$, $\mathcal R=\operatorname{rlp}(\mathcal L)$, and every morphism $f$ of $\mathcal C$ has a factorisation $f=pi$ with $i\in\mathcal L$ and $p\in\mathcal R$.

A *functorial factorisation* assigns to every morphism $f\colon X\to Y$ a factorisation $X\xrightarrow{i_f}Ef\xrightarrow{p_f}Y$ of $f$, and to every pair of morphisms $a\colon X\to X'$ and $b\colon Y\to Y'$ with $ga=bf$, where $g\colon X'\to Y'$, a morphism $E(a,b)\colon Ef\to Eg$ with $E(a,b)i_f=i_ga$ and $p_gE(a,b)=bp_f$. This assignment has to respect identities and composites of commutative squares.
:::

:::{prf:proposition} Criterion for weak factorisation systems
:label: prop-weak-factorisation-criterion

Let $\mathcal L$ and $\mathcal R$ be classes of morphisms of a category $\mathcal C$ such that every element of $\mathcal L$ has the left lifting property with respect to every element of $\mathcal R$, and such that every morphism of $\mathcal C$ has a factorisation $pi$ with $i\in\mathcal L$ and $p\in\mathcal R$. Then $\operatorname{llp}(\mathcal R)$ is the class of the retracts of elements of $\mathcal L$, and $\operatorname{rlp}(\mathcal L)$ is the class of the retracts of elements of $\mathcal R$. So $(\mathcal L,\mathcal R)$ is a weak factorisation system if and only if both classes are closed under retracts.
:::

:::{prf:proof}
By assumption $\mathcal L\subseteq\operatorname{llp}(\mathcal R)$, and $\operatorname{llp}(\mathcal R)$ is closed under retracts by {prf:ref}`prop-lifting-closure`. Conversely, let $f\in\operatorname{llp}(\mathcal R)$ and $f=pi$ with $i\in\mathcal L$ and $p\in\mathcal R$. Then $f$ has the left lifting property with respect to $p$, so it is a retract of $i$ by {prf:ref}`prop-retract-argument`. This is the first statement. The second one follows in the same way, or from the first one for the opposite category, by {prf:ref}`prop-lifting-galois`(1). The last statement is a consequence, because a class is closed under retracts if and only if it is equal to the class of the retracts of its elements.
:::

## The small object argument

:::{prf:definition} Relative cell complex
:label: def-relative-cell-complex

Let $\mathcal C$ be a category with all small colimits and $\mathcal I$ a set of morphisms of $\mathcal C$. A morphism $f\colon X\to Y$ is obtained by *attaching $\mathcal I$-cells* if there are a set $S$, elements $i_s\colon A_s\to B_s$ of $\mathcal I$ for $s\in S$, and a pushout square

$$
\begin{array}{ccc}
\displaystyle\coprod_{s\in S}A_s&\longrightarrow&X\\
\downarrow&&\downarrow{\scriptstyle f}\\
\displaystyle\coprod_{s\in S}B_s&\longrightarrow&Y
\end{array}
$$

in which the left morphism is $\coprod_si_s$. A *relative $\mathcal I$-cell complex* is a transfinite composition of morphisms that are obtained by attaching $\mathcal I$-cells.
:::

:::{prf:proposition} Relative cell complexes
:label: prop-relative-cell-complexes

Let $\mathcal C$ be a category with all small colimits and $\mathcal I$ a set of morphisms of $\mathcal C$.

1. Every relative $\mathcal I$-cell complex belongs to $\operatorname{llp}(\operatorname{rlp}(\mathcal I))$.
1. Every pushout of a relative $\mathcal I$-cell complex is a relative $\mathcal I$-cell complex.
1. Every morphism that is obtained by attaching $\mathcal I$-cells is a transfinite composition of pushouts of elements of $\mathcal I$.

:::

:::{prf:proof}
(1) We have $\mathcal I\subseteq\operatorname{llp}(\operatorname{rlp}(\mathcal I))$ by {prf:ref}`prop-lifting-galois`(3), and this class is closed under coproducts, pushouts, and transfinite composition by {prf:ref}`prop-lifting-closure`.

(2) Let $X$ be a $\lambda$-sequence with colimit $X_\lambda$ whose morphisms $X_\alpha\to X_{\alpha+1}$ are obtained by attaching $\mathcal I$-cells, and let $X_0\to X_0'$ be a morphism. We form the pushouts $X_\alpha'$ of $X_\alpha$ and $X_0'$ under $X_0$, for $\alpha\leq\lambda$. Colimits commute with each other, so $X'$ is a $\lambda$-sequence with colimit $X'_\lambda$. The object $X'_{\alpha+1}$ is a pushout of $X_{\alpha+1}$ and $X'_\alpha$ under $X_\alpha$. If we compose this pushout square with the one that attaches cells to $X_\alpha$, then we obtain a pushout square that attaches the same cells to $X'_\alpha$. So the pushout $X_0'\to X_\lambda'$ of $X_0\to X_\lambda$ is a relative $\mathcal I$-cell complex.

(3) Let $f\colon X\to Y$ and $S$ be as in {prf:ref}`def-relative-cell-complex`. By {prf:ref}`thm-well-ordering` we may assume that $S$ is an ordinal $\lambda$. For $\alpha\leq\lambda$ let $X_\alpha$ be the pushout of $X$ and $\coprod_{s<\alpha}B_s$ under $\coprod_{s<\alpha}A_s$. Then $X_0=X$ and $X_\lambda=Y$, and for a limit ordinal $\gamma\leq\lambda$ the object $X_\gamma$ is the colimit of the $X_\alpha$ with $\alpha<\gamma$, since colimits commute with each other. For $\alpha<\lambda$ the morphism $X_\alpha\to X_{\alpha+1}$ is a pushout of $i_\alpha\colon A_\alpha\to B_\alpha$ along $A_\alpha\to X\to X_\alpha$. So $f$ is the composition of the $(\lambda+1)$-sequence of the $X_\alpha$ with $\alpha\leq\lambda$.
:::

:::{prf:definition} Sets that permit the small object argument
:label: def-permits-small-object-argument

Let $\mathcal C$ be a category with all small colimits, $\mathcal I$ a set of morphisms of $\mathcal C$, and $\kappa$ a regular cardinal, which we regard as an ordinal. The set $\mathcal I$ *permits the small object argument* with respect to $\kappa$ if the following holds for every element $A\to B$ of $\mathcal I$ and every $\kappa$-sequence $X$ with colimit $X_\kappa$ whose morphisms $X_\alpha\to X_{\alpha+1}$ are obtained by attaching $\mathcal I$-cells.

1. Every morphism $A\to X_\kappa$ has a factorisation $A\to X_\alpha\to X_\kappa$ for some $\alpha<\kappa$.
1. If two morphisms $A\to X_\alpha$ have the same composite with $X_\alpha\to X_\kappa$, then they have the same composite with $X_\alpha\to X_\beta$ for some $\beta$ with $\alpha\leq\beta<\kappa$.

In other words, the canonical map $\operatorname{colim}_{\alpha<\kappa}\mathcal C(A,X_\alpha)\to\mathcal C(A,X_\kappa)$ is bijective. The set $\mathcal I$ *permits the small object argument* if this holds for some regular cardinal $\kappa$.
:::

For example, if the functor $\mathcal C(A,-)$ preserves filtered colimits for the domain $A$ of every element of $\mathcal I$, then $\mathcal I$ permits the small object argument with respect to $\omega$.

:::{prf:theorem} Small object argument
:label: thm-small-object-argument

Let $\mathcal C$ be a category with all small colimits, and let $\mathcal I$ be a set of morphisms of $\mathcal C$ that permits the small object argument. There is a functorial factorisation $f=p_fi_f$ of the morphisms $f$ of $\mathcal C$ such that $i_f$ is a relative $\mathcal I$-cell complex and $p_f$ belongs to $\operatorname{rlp}(\mathcal I)$. So the pair $(\operatorname{llp}(\operatorname{rlp}(\mathcal I)),\operatorname{rlp}(\mathcal I))$ is a weak factorisation system.
:::

:::{prf:proof}
*One step.* Let $f\colon X\to Y$ be a morphism, and let $S(f)$ be the set of all commutative squares $\sigma$ from an element $i_\sigma\colon A_\sigma\to B_\sigma$ of $\mathcal I$ to $f$, with the horizontal morphisms $u_\sigma\colon A_\sigma\to X$ and $v_\sigma\colon B_\sigma\to Y$. We define $X^+$ by the pushout square

$$
\begin{array}{ccc}
\displaystyle\coprod_{\sigma\in S(f)}A_\sigma&\xrightarrow{\;(u_\sigma)\;}&X\\
\downarrow&&\downarrow{\scriptstyle j}\\
\displaystyle\coprod_{\sigma\in S(f)}B_\sigma&\xrightarrow{\;(w_\sigma)\;}&X^+
\end{array}
$$

and let $f^+\colon X^+\to Y$ be the morphism with $f^+j=f$ and $f^+w_\sigma=v_\sigma$ for all $\sigma$. So $j$ is obtained by attaching $\mathcal I$-cells, and

$$
w_\sigma i_\sigma=ju_\sigma\qquad\text{and}\qquad f^+w_\sigma=v_\sigma\qquad\text{for every }\sigma\in S(f).
$$

So every square in $S(f)$ has a lift after $X$ is enlarged to $X^+$. A commutative square from $f$ to $g$ gives a map $S(f)\to S(g)$ by composition, and so a morphism from the pushout for $f$ to the pushout for $g$. This is compatible with $j$ and $f^+$ and respects identities and composites.

*Iteration.* Let $\mathcal I$ permit the small object argument with respect to $\kappa$. By transfinite recursion ({prf:ref}`thm-transfinite-induction`) we define a $\kappa$-sequence $X$ and morphisms $f_\alpha\colon X_\alpha\to Y$ that are compatible with its morphisms. We start with $X_0=X$ and $f_0=f$, and we put $X_{\alpha+1}=(X_\alpha)^+$ and $f_{\alpha+1}=(f_\alpha)^+$. At a limit ordinal we take the colimit. Let $Ef$ be the colimit of the whole sequence, $i_f\colon X\to Ef$ the canonical morphism, and $p_f\colon Ef\to Y$ the morphism that the $f_\alpha$ induce. Then $f=p_fi_f$, the morphism $i_f$ is a relative $\mathcal I$-cell complex, and the construction is functorial, since every step is.

*Lifting.* Let $i\colon A\to B$ be an element of $\mathcal I$, and let $u\colon A\to Ef$ and $v\colon B\to Y$ satisfy $p_fu=vi$. By {prf:ref}`def-permits-small-object-argument` there are $\alpha<\kappa$ and $u'\colon A\to X_\alpha$ such that $u$ is the composite of $u'$ and $X_\alpha\to Ef$. Then $f_\alpha u'=p_fu=vi$, so $i$, $u'$, and $v$ form an element $\sigma$ of $S(f_\alpha)$. By the first step there is $w_\sigma\colon B\to X_{\alpha+1}$ such that $w_\sigma i$ is the composite of $u'$ and $X_\alpha\to X_{\alpha+1}$, and such that $f_{\alpha+1}w_\sigma=v$. The composite of $w_\sigma$ and $X_{\alpha+1}\to Ef$ is a lift. Hence $p_f\in\operatorname{rlp}(\mathcal I)$.

By {prf:ref}`prop-relative-cell-complexes`(1) the morphism $i_f$ belongs to $\operatorname{llp}(\operatorname{rlp}(\mathcal I))$, and $\operatorname{rlp}(\operatorname{llp}(\operatorname{rlp}(\mathcal I)))=\operatorname{rlp}(\mathcal I)$ by {prf:ref}`prop-lifting-galois`(3). This proves the last statement.
:::

:::{prf:corollary} Morphisms generated by a set
:label: cor-small-object-argument-retracts

Let $\mathcal C$ be a category with all small colimits, and let $\mathcal I$ be a set of morphisms of $\mathcal C$ that permits the small object argument.

1. A morphism $f$ belongs to $\operatorname{llp}(\operatorname{rlp}(\mathcal I))$ if and only if it is a retract of a relative $\mathcal I$-cell complex $g$. We can choose $g$ with the same domain as $f$ and the diagram such that its morphisms between the domains are identities.
1. The class $\operatorname{llp}(\operatorname{rlp}(\mathcal I))$ is the smallest class of morphisms that contains $\mathcal I$ and is closed under coproducts, pushouts, transfinite composition, and retracts.

:::

:::{prf:proof}
Let $f\in\operatorname{llp}(\operatorname{rlp}(\mathcal I))$, and let $f=p_fi_f$ be the factorisation of {prf:ref}`thm-small-object-argument`. Then $f$ has the left lifting property with respect to $p_f$, so it is a retract of $i_f$ as described, by {prf:ref}`prop-retract-argument`(1). The converse in (1) follows from {prf:ref}`prop-relative-cell-complexes`(1) and {prf:ref}`prop-lifting-closure`(4).

The class in (2) contains $\mathcal I$ and is closed under the four constructions, by {prf:ref}`prop-lifting-galois`(3) and {prf:ref}`prop-lifting-closure`. Every other class with these properties contains the relative $\mathcal I$-cell complexes and their retracts, so it contains $\operatorname{llp}(\operatorname{rlp}(\mathcal I))$ by (1).
:::

## Pushout-products

:::{prf:definition} Pushout-product and pullback-hom
:label: def-pushout-product

Let $\mathcal A$, $\mathcal B$, and $\mathcal C$ be categories, where $\mathcal C$ has pushouts and $\mathcal B$ has pullbacks. Let $\otimes\colon\mathcal A\times\mathcal B\to\mathcal C$ and $\operatorname{hom}\colon\mathcal A^{\mathrm{op}}\times\mathcal C\to\mathcal B$ be functors. Let $i\colon A\to B$ be a morphism of $\mathcal A$, $j\colon K\to L$ a morphism of $\mathcal B$, and $p\colon X\to Y$ a morphism of $\mathcal C$.

The *pushout-product* of $i$ and $j$ is the morphism

$$
i\mathbin{\square}j\colon(A\otimes L)\sqcup_{A\otimes K}(B\otimes K)\longrightarrow B\otimes L
$$

that is given by $i\otimes1_L$ and $1_B\otimes j$. The *pullback-hom* of $i$ and $p$ is the morphism

$$
\langle i,p\rangle\colon\operatorname{hom}(B,X)\longrightarrow\operatorname{hom}(A,X)\times_{\operatorname{hom}(A,Y)}\operatorname{hom}(B,Y)
$$

that is given by $\operatorname{hom}(i,1_X)$ and $\operatorname{hom}(1_B,p)$.
:::

:::{prf:proposition} Lifting against a pushout-product
:label: prop-pushout-product-lifting

In the situation of {prf:ref}`def-pushout-product` let there be bijections

$$
\mathcal C(A\otimes K,X)\cong\mathcal B(K,\operatorname{hom}(A,X))
$$

that are natural in the objects $A$ of $\mathcal A$, $K$ of $\mathcal B$, and $X$ of $\mathcal C$. Then $i\mathbin{\square}j$ has the left lifting property with respect to $p$ if and only if $j$ has the left lifting property with respect to $\langle i,p\rangle$.
:::

:::{prf:proof}
We write $f\mapsto f^\sharp$ for the given bijections. A commutative square from $i\mathbin{\square}j$ to $p$ consists of morphisms $a\colon B\otimes K\to X$, $b\colon A\otimes L\to X$, and $v\colon B\otimes L\to Y$ such that

$$
a(i\otimes1_K)=b(1_A\otimes j),\qquad pa=v(1_B\otimes j),\qquad pb=v(i\otimes1_L).
$$

By naturality these equations are equivalent to

$$
\operatorname{hom}(i,1_X)a^\sharp=b^\sharp j,\qquad\operatorname{hom}(1_B,p)a^\sharp=v^\sharp j,\qquad\operatorname{hom}(1_A,p)b^\sharp=\operatorname{hom}(i,1_Y)v^\sharp.
$$

The third equation says that $b^\sharp$ and $v^\sharp$ form a morphism from $L$ to the pullback $\operatorname{hom}(A,X)\times_{\operatorname{hom}(A,Y)}\operatorname{hom}(B,Y)$. The other two say that this morphism and $a^\sharp\colon K\to\operatorname{hom}(B,X)$ form a commutative square from $j$ to $\langle i,p\rangle$. So the squares of the two kinds correspond bijectively to each other.

A lift in the first square is a morphism $h\colon B\otimes L\to X$ with $h(1_B\otimes j)=a$, $h(i\otimes1_L)=b$, and $ph=v$. By naturality this means that $h^\sharp j=a^\sharp$, $\operatorname{hom}(i,1_X)h^\sharp=b^\sharp$, and $\operatorname{hom}(1_B,p)h^\sharp=v^\sharp$, that is, that $h^\sharp$ is a lift in the second square.
:::

% history

Lifting properties with respect to a class of maps are part of the definition of a model category
in Quillen's book of 1967, where a map with a lifting property is recognised as a retract of a
factor of itself (Section I.5, Proposition 2 of {cite}`Quillen1967`). In the same book Quillen
factors maps of topological spaces by attaching cells for all the squares that have to be filled,
countably many times. He remarks that this works whenever a class of maps is characterised by the
right lifting property with respect to a set of maps whose domains are sequentially small, and he
calls it the small object argument (Section II.3, Lemma 3 and the remark after it of
{cite}`Quillen1967`).

Hovey presents the transfinite form of the argument, with cell complexes indexed by ordinals
(Section 2.1 of {cite}`Hovey1999`). The section says that its results were learned from works of
other authors. Weak factorisation systems, with their relation to adjunctions in two variables,
are treated by Riehl (Sections 11.1, 11.2, and 12.2 of {cite}`Riehl2014`) and by Cisinski (Section
2.1 of {cite}`Cisinski2019`). Lurie treats the lifting properties and the classes of morphisms
that they define (Section 1.5.4 of {cite}`Kerodon`).

% formalisation-note

In Mathlib, lifting properties are treated in the folders `CategoryTheory/LiftingProperties` and `CategoryTheory/MorphismProperty`. The definition is by Jakob Scholbach and Joël Riou, and the classes that are defined by a lifting property are by Jack McKoen and Joël Riou. Joël Riou also formalised transfinite compositions, weak factorisation systems, relative cell complexes, and the small object argument, the last one in the folder `CategoryTheory/SmallObject`. Pushout-products and pullback-homs are by Joël Riou and Jack McKoen, and their lifting property for adjunctions in two variables is by Joël Riou. Relative cell complexes there are indexed by well-ordered sets instead of ordinals.
