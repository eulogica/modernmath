(sec-free-groupoids)=
# Free groupoids

The free groupoid on a quiver is obtained by adding a formal inverse to every arrow and by composing arrows without any relations except those that hold in every groupoid. For example, the free groupoid on a quiver with one vertex and one loop is the
infinite cyclic group, whose elements are the powers of the loop.

A category can be made into a groupoid in the same way: every morphism receives an inverse, and the composites that exist in the category are kept. The result is the localisation of the category at all its morphisms.

This page contains the following statements.

* {prf:ref}`def-free-groupoid` constructs the free groupoid on a quiver, and {prf:ref}`thm-free-groupoid` gives its universal property.
* {prf:ref}`thm-free-groupoid-normal-form` shows that every morphism of a free groupoid is represented by exactly one reduced path.
* {prf:ref}`def-free-groupoid-on-category` constructs the free groupoid on a category, and {prf:ref}`thm-free-groupoid-on-category` gives its universal property.
* {prf:ref}`ex-free-groupoids` describes free groupoids on some quivers and categories.

Paths and free categories are treated on [](#sec-paths-in-quivers), and quotient categories on [](#sec-quotient-categories). The composition $pq$ of paths, with $p$ first, is the morphism $q\circ p$ of the free category.

:::{prf:definition} Free groupoid on a quiver
:label: def-free-groupoid

Let $Q$ be a quiver, and let $Q^{\pm}$ be its symmetrification. It has two arrows $a^+\colon v\to w$ and $a^-\colon w\to v$ for every arrow $a\colon v\to w$ of $Q$. Let $\sim$ be the congruence on the free category $\mathrm{Pa}(Q^{\pm})$ that is generated
by the relations

$$
a^+a^-\sim1_v\quad\text{and}\quad a^-a^+\sim1_w\qquad\text{for every arrow $a\colon v\to w$ of $Q$}
$$

between paths. The *free groupoid* on $Q$ is the quotient category $\mathrm{Gpd}(Q)=\mathrm{Pa}(Q^{\pm})/{\sim}$. The class of a path $p$ is denoted by $[p]$. The morphism of quivers $\eta_Q$ from $Q$ to the underlying quiver of $\mathrm{Gpd}(Q)$ is the
identity on vertices and sends $a$ to $[a^+]$.
:::

The objects of $\mathrm{Gpd}(Q)$ are the vertices of $Q$. Every morphism is a composite of morphisms $[a^+]$ and $[a^-]$, and these are inverse to each other by the relations. So $\mathrm{Gpd}(Q)$ is a groupoid. If the inverse of $p$ is computed in this way, the
arrows of $p$ are taken in the opposite order, and $a^+$ and $a^-$ are exchanged.

:::{prf:theorem} Universal property of the free groupoid
:label: thm-free-groupoid

Let $Q$ be a quiver.

1. Let $\mathcal G$ be a groupoid. Let $\varphi$ assign an object $\varphi(v)$ of $\mathcal G$ to every vertex $v$ of $Q$ and a morphism $\varphi(a)\colon\varphi(v)\to\varphi(w)$ to every arrow $a\colon v\to w$ of $Q$. There is exactly one functor
   $\widehat\varphi\colon\mathrm{Gpd}(Q)\to\mathcal G$ with $\widehat\varphi(v)=\varphi(v)$ for every vertex $v$ and $\widehat\varphi([a^+])=\varphi(a)$ for every arrow $a$.
1. For every morphism of quivers $f\colon Q\to R$ there is exactly one functor $\mathrm{Gpd}(f)\colon\mathrm{Gpd}(Q)\to\mathrm{Gpd}(R)$ with $\mathrm{Gpd}(f)\,\eta_Q=\eta_Rf$. With these functors, $\mathrm{Gpd}$ is left adjoint to the functor that
   sends a small groupoid to its underlying quiver.
:::

:::{prf:proof}
Put $\varphi(a^+)=\varphi(a)$ and $\varphi(a^-)=\varphi(a)^{-1}$. By {prf:ref}`thm-free-category` there is a functor $\mathrm{Pa}(Q^{\pm})\to\mathcal G$ with these values. It sends the paths $a^+a^-$ and $a^-a^+$ to identities. So it factors through
the quotient by {prf:ref}`thm-quotient-universal`, and this gives $\widehat\varphi$. Let $\psi$ be another functor with the required values. It preserves inverses, so $\psi([a^-])=\varphi(a)^{-1}$. Hence $\psi$ and $\widehat\varphi$ have
the same composite with the quotient functor by the uniqueness in {prf:ref}`thm-free-category`, and they are equal by the uniqueness in {prf:ref}`thm-quotient-universal`.

For the second part, apply the first part to $\varphi=\eta_Rf$. The uniqueness implies that $\mathrm{Gpd}$ preserves identities and composites. The first part is a bijection between the functors $\mathrm{Gpd}(Q)\to\mathcal G$ and the morphisms from $Q$ to the
underlying quiver of a small groupoid $\mathcal G$. It is given by composition with $\eta_Q$, so it is natural in $\mathcal G$, and it is natural in $Q$ by the definition of $\mathrm{Gpd}(f)$.
:::

A path in $Q^{\pm}$ is *reduced* if it does not contain two consecutive arrows of the form $a^+a^-$ or $a^-a^+$. Trivial paths are reduced.

:::{prf:theorem} Reduced paths
:label: thm-free-groupoid-normal-form

Let $Q$ be a quiver. For every morphism $g$ of $\mathrm{Gpd}(Q)$ there is exactly one reduced path $p$ in $Q^{\pm}$ with $g=[p]$. In particular, $\eta_Q$ is injective on arrows, and $[a^+]$ is not an identity for any arrow $a$ of $Q$.
:::

:::{prf:proof}
Write $\bar e$ for the reversal of an arrow $e$ of $Q^{\pm}$, so that $\overline{a^+}=a^-$ and $\overline{a^-}=a^+$. If a path is not reduced, then two consecutive arrows of the form $e\bar e$ can be deleted without changing its class. Each deletion shortens
the path. So every morphism is represented by a reduced path.

For the uniqueness, fix a vertex $v$. For a vertex $w$ let $R_w$ be the set of the reduced paths from $v$ to $w$. For an arrow $e\colon w\to w'$ of $Q^{\pm}$ define a map $T_e\colon R_w\to R_{w'}$ as follows. If $p=p'\bar e$ for some path $p'$, put
$T_e(p)=p'$. Otherwise put $T_e(p)=pe$, which is reduced. The maps $T_e$ and $T_{\bar e}$ are inverse to each other. Indeed, if $p=p'\bar e$, then $p'$ does not end with $e$, since $p$ is reduced. So $T_{\bar e}(p')=p'\bar e=p$. If $p$ does not end with
$\bar e$, then $T_{\bar e}(pe)=p$. This shows that $T_{\bar e}T_e=1$, and the same argument for $\bar e$ gives $T_eT_{\bar e}=1$.

So $w\mapsto R_w$ and $a\mapsto T_{a^+}$ are the values of an assignment from $Q$ to the core of the category of sets, which is a groupoid. By {prf:ref}`thm-free-groupoid` there is a functor $T$ from $\mathrm{Gpd}(Q)$ to this groupoid with
$T(w)=R_w$ and $T([a^+])=T_{a^+}$. Then $T([a^-])=T_{a^+}^{-1}=T_{a^-}$. Let $p$ be a reduced path from $v$ to $w$ with the arrows $e_1,\dots,e_n$. Its initial parts are reduced, and no $e_{i+1}$ is the reversal of $e_i$. So $T([p])$ sends the trivial path $1_v$
successively to $e_1$, to $e_1e_2$, and finally to $p$. Hence $p$ is determined by $[p]$.

The paths $a^+$ of length $1$ and the trivial paths are reduced and different from each other. This gives the last statement.
:::

:::{prf:definition} Free groupoid on a category
:label: def-free-groupoid-on-category

Let $\mathcal C$ be a small category, and let $Q$ be its underlying quiver. Let $\approx$ be the congruence on $\mathrm{Gpd}(Q)$ that is generated by the relations

$$
\eta_Q(1_X)\approx1_X\quad\text{and}\quad\eta_Q(gf)\approx\eta_Q(g)\,\eta_Q(f)
$$

for all objects $X$ and all morphisms $f\colon X\to Y$ and $g\colon Y\to Z$ of $\mathcal C$. The *free groupoid* on $\mathcal C$ is the quotient category $\mathrm{Gpd}(\mathcal C)=\mathrm{Gpd}(Q)/{\approx}$. The functor
$\lambda_{\mathcal C}\colon\mathcal C\to\mathrm{Gpd}(\mathcal C)$ is the identity on objects and sends $f$ to the class of $\eta_Q(f)$.
:::

The relations say that $\lambda_{\mathcal C}$ is a functor. A quotient of a groupoid by a congruence is a groupoid, because a functor preserves inverses.

:::{prf:theorem} Universal property of the free groupoid on a category
:label: thm-free-groupoid-on-category

Let $\mathcal C$ be a small category.

1. Let $\mathcal G$ be a groupoid. For every functor $F\colon\mathcal C\to\mathcal G$ there is exactly one functor $\widehat F\colon\mathrm{Gpd}(\mathcal C)\to\mathcal G$ with $\widehat F\lambda_{\mathcal C}=F$.
1. For functors $H,K\colon\mathrm{Gpd}(\mathcal C)\to\mathcal G$ to a groupoid, every natural transformation $H\lambda_{\mathcal C}\Rightarrow K\lambda_{\mathcal C}$ is given by the components of exactly one natural transformation $H\Rightarrow K$.
1. The functor $\lambda_{\mathcal C}$ is a localisation of $\mathcal C$ at the class of all its morphisms.
1. The category of small groupoids is a reflective and coreflective full subcategory of the category of small categories. The reflector is $\mathcal C\mapsto\mathrm{Gpd}(\mathcal C)$, and the right adjoint of the inclusion is
   $\mathcal C\mapsto\mathrm{core}(\mathcal C)$.
:::

:::{prf:proof}
Let $Q$ be the underlying quiver of $\mathcal C$. By {prf:ref}`thm-free-groupoid`, the values of $F$ on objects and morphisms are those of exactly one functor $\Phi\colon\mathrm{Gpd}(Q)\to\mathcal G$ with $\Phi\eta_Q=F$. Since $F$ is a functor, $\Phi$ sends
the two sides of each relation in {prf:ref}`def-free-groupoid-on-category` to equal morphisms. So it factors uniquely through the quotient by {prf:ref}`thm-quotient-universal`. This proves the first part.

For the second part, let $\alpha\colon H\lambda_{\mathcal C}\Rightarrow K\lambda_{\mathcal C}$ be a natural transformation. The categories $\mathcal C$ and $\mathrm{Gpd}(\mathcal C)$ have the same objects. The equation $\alpha_Y\,Hu=Ku\,\alpha_X$ holds for the
morphisms $u=\lambda_{\mathcal C}(f)$. If it holds for $u$, then it holds for $u^{-1}$, and if it holds for two morphisms, then it holds for their composite. Every morphism of $\mathrm{Gpd}(\mathcal C)$ is a composite of morphisms $\lambda_{\mathcal C}(f)$ and
their inverses. So $\alpha$ is natural for all of them.

For the third part, let $W$ be the class of all morphisms of $\mathcal C$, let $\mathcal C[W^{-1}]$ be the category of {prf:ref}`def-categorical-localisation`, and let $\lambda'\colon\mathcal C\to\mathcal C[W^{-1}]$ be the canonical functor. All its
morphisms are composites of the invertible morphisms $\lambda'(s)$ and their inverses, so $\mathcal C[W^{-1}]$ is a groupoid. By the first part there is a functor $\Phi\colon\mathrm{Gpd}(\mathcal C)\to\mathcal C[W^{-1}]$ with
$\Phi\lambda_{\mathcal C}=\lambda'$. The evaluation functor $\overline\lambda\colon\mathcal C[W^{-1}]\to\mathrm{Gpd}(\mathcal C)$ satisfies $\overline\lambda\lambda'=\lambda_{\mathcal C}$. So $\overline\lambda\Phi\lambda_{\mathcal C}=\lambda_{\mathcal C}$, and
$\overline\lambda\Phi=1$ by the uniqueness in the first part. The functor $\Phi\overline\lambda$ is the identity on the morphisms $\lambda'(s)$, hence on their inverses and on all morphisms. So $\overline\lambda$ is an isomorphism of categories, and
$\lambda_{\mathcal C}$ is a localisation.

For the last part, the functors between two small groupoids are the functors between them as categories, so the subcategory is full. By the first part, composition with $\lambda_{\mathcal C}$ is a bijection from the functors
$\mathrm{Gpd}(\mathcal C)\to\mathcal G$ to the functors $\mathcal C\to\mathcal G$, for every small groupoid $\mathcal G$, and it is natural in $\mathcal G$. So $\mathrm{Gpd}$ becomes a left adjoint of the inclusion. The right adjoint is given by
{prf:ref}`prop-core-of-a-category`.
:::

:::{prf:example} Free groupoids on some quivers and categories
:label: ex-free-groupoids

1. Let $Q$ have one vertex and the set $X$ of loops. Then $\mathrm{Gpd}(Q)$ has one object, so it is a group. Its elements are the reduced words in the letters $x^+$ and $x^-$ for $x\in X$, and it is the free group on $X$. For a set with one element
   this is the infinite cyclic group.
1. Let $Q$ have two vertices $0$ and $1$ and one arrow $0\to1$. The reduced paths are the two trivial paths, $a^+$, and $a^-$. So $\mathrm{Gpd}(Q)$ is the codiscrete groupoid $\Delta(\{0,1\})$.
1. A monoid $M$ is a category with one object. The free groupoid on this category is a group $G$ with a homomorphism $M\to G$ through which every homomorphism from $M$ to a group factors uniquely. For the additive monoid of the natural numbers,
   $G$ is the group of the integers.
1. Let $\mathcal C$ be a small category with an initial object $0$, and let $i_X\colon0\to X$ be the unique morphism. Every morphism $f\colon X\to Y$ satisfies $fi_X=i_Y$, so $\lambda_{\mathcal C}(f)=\lambda_{\mathcal C}(i_Y)\lambda_{\mathcal C}(i_X)^{-1}$.
   It follows that $\lambda_{\mathcal C}(i_Y)\lambda_{\mathcal C}(i_X)^{-1}$ is the only morphism $X\to Y$ of $\mathrm{Gpd}(\mathcal C)$. So $\mathrm{Gpd}(\mathcal C)$ is codiscrete.
:::

% history

The construction of the free groupoid by paths, with the relations that delete an arrow followed by its inverse, is in the book of Higgins, together with the universal property and the reduced paths (Chapter 4, Propositions 8, 9,
and $9'$ of {cite}`Higgins1971`). Higgins states the result on reduced paths without details, refers to the methods used for free groups, and suggests in an exercise the argument in which arrows act on the set of reduced paths (Chapter 4, Exercise 1 of {cite}`Higgins1971`). The locators
refer to the edition of 1971.

Riehl describes the left adjoint of the inclusion of groupoids in categories as the functor that formally inverts all morphisms (Example 4.1.15 of {cite}`Riehl2016`).

% formalisation-note

In Mathlib, the free groupoid on a quiver is constructed by Rémi Bottinelli in `Mathlib/CategoryTheory/Groupoid/FreeGroupoid.lean`, and the free groupoid on a category by Joseph Hua in
`Mathlib/CategoryTheory/Groupoid/FreeGroupoidOfCategory.lean`. Reduced paths, {prf:ref}`thm-free-groupoid-normal-form`, are not covered by the links.
