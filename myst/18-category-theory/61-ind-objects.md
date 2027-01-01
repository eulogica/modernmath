(sec-ind-objects)=
# Ind-objects

An ind-object of a category is a filtered colimit of its objects that is formed freely, in the category of presheaves. For example, every vector space is the colimit of its finite-dimensional subspaces, and the ind-objects of the category of finite-dimensional vector spaces are, up to equivalence, all vector spaces.

The ind-objects of a category $\mathcal C$ form a category $\mathrm{Ind}(\mathcal C)$, which contains $\mathcal C$ as a full subcategory and has all small filtered colimits, and every functor from $\mathcal C$ to a category with small filtered colimits has an essentially unique extension to $\mathrm{Ind}(\mathcal C)$ that preserves them. The page describes how
to recognise ind-objects among presheaves, and which limits and colimits ind-objects have.

This page contains the following statements.

* {prf:ref}`def-ind-object` describes ind-objects and pro-objects.
* {prf:ref}`prop-ind-hom` describes the morphisms between ind-objects.
* {prf:ref}`lem-final-presentation` compares colimits of representable presheaves with final functors.
* {prf:ref}`thm-ind-object-recognition` characterises ind-objects by their categories of elements.
* {prf:ref}`thm-ind-filtered-colimits` shows that ind-objects are closed under filtered colimits.
* {prf:ref}`thm-ind-universal-property` describes the universal property of the category of ind-objects.
* {prf:ref}`lem-ind-parallel-morphisms` presents parallel morphisms of ind-objects over one index category.
* {prf:ref}`thm-ind-limits` describes limits of ind-objects.
* {prf:ref}`thm-ind-colimits` describes colimits of ind-objects.
* {prf:ref}`thm-ind-left-exact` characterises the ind-objects of a category with finite colimits.
* {prf:ref}`ex-ind-objects` describes the ind-objects of some categories.

In what follows, $\mathcal C$ is a locally small category. A presheaf on $\mathcal C$ is a functor $\mathcal C^{\mathrm{op}}\to\mathbf{Set}$, and $yc=\mathcal C(-,c)$ is the presheaf represented by an object $c$. Colimits of small diagrams of presheaves are computed at each object. For a presheaf $P$ let $\int P$ be its category of elements, as in {prf:ref}`def-presheaf-elements`. Its objects are the pairs
$(c,a)$ with $a\in Pc$, and a morphism $(c,a)\to(c',a')$ is a morphism $f\colon c\to c'$ with $Pf(a')=a$. For $a\in Pc$ let $\hat a\colon yc\Rightarrow P$ be the natural transformation that corresponds to $a$ under the Yoneda lemma, {prf:ref}`thm-yoneda`.

:::{prf:definition} Ind-object
:label: def-ind-object

An *ind-object* of $\mathcal C$ is a presheaf on $\mathcal C$ that is isomorphic to the colimit of a diagram $j\mapsto yc_j$ of presheaves, for a small filtered category $\mathcal J$ and a functor $\mathcal J\to\mathcal C$, $j\mapsto c_j$. The category $\mathrm{Ind}(\mathcal C)$ is the full subcategory of the category of presheaves on $\mathcal C$ whose objects are the ind-objects. The Yoneda embedding is a fully
faithful functor $y\colon\mathcal C\to\mathrm{Ind}(\mathcal C)$. Dually, the category of *pro-objects* of $\mathcal C$ is $\mathrm{Pro}(\mathcal C)=\mathrm{Ind}(\mathcal C^{\mathrm{op}})^{\mathrm{op}}$.
:::

:::{prf:proposition} Morphisms of ind-objects
:label: prop-ind-hom

Let $P=\mathrm{colim}_{i\in\mathcal I}\,yc_i$ and $Q=\mathrm{colim}_{j\in\mathcal J}\,yd_j$ be ind-objects, where $\mathcal I$ and $\mathcal J$ are small filtered categories. There is a bijection

$$
\mathrm{Ind}(\mathcal C)(P,Q)\cong\lim_{i\in\mathcal I^{\mathrm{op}}}\,\mathrm{colim}_{j\in\mathcal J}\,\mathcal C(c_i,d_j).
$$

In particular, the category $\mathrm{Ind}(\mathcal C)$ is locally small.
:::

:::{prf:proof}
Morphisms $P\to Q$ are cones with nadir $Q$ under the diagram $i\mapsto yc_i$. By the Yoneda lemma they correspond to the elements of $\lim_iQc_i$, and $Qc_i=\mathrm{colim}_j\,\mathcal C(c_i,d_j)$.
:::

:::{prf:lemma} Presentations of presheaves and final functors
:label: lem-final-presentation

Let $D\colon\mathcal J\to\mathcal C$ be a functor on a small category, let $P$ be a presheaf on $\mathcal C$, and let $(\hat a_j\colon yDj\Rightarrow P)_j$ be a cone, with $a_j\in P(Dj)$. The cone is a colimit cone if and only if the functor $\mathcal J\to\int P$ with $j\mapsto(Dj,a_j)$ is final.
:::

:::{prf:proof}
Let $K$ be the functor $j\mapsto(Dj,a_j)$. It is defined because $(\hat a_j)_j$ is a cone, which means that $PD\alpha(a_{j'})=a_j$ for $\alpha\colon j\to j'$. The cone is a colimit cone if and only if for every object $c$ of $\mathcal C$ the map

$$
\mathrm{colim}_j\,\mathcal C(c,Dj)\to Pc,\qquad u\mapsto Pu(a_j),
$$

is bijective. By {prf:ref}`lem-hom-colimit-components` its domain is the set of connected components of $c\downarrow D$. An object $(j,u)$ of this category has the value $a=Pu(a_j)$, and it is then an object of $(c,a)\downarrow K$. The value does not change along morphisms. So $c\downarrow D$ is the disjoint union of the categories $(c,a)\downarrow K$ for $a\in Pc$, and the map is bijective if and only if each of
these categories is connected.
:::

:::{prf:theorem} Recognition of ind-objects
:label: thm-ind-object-recognition

A presheaf $P$ on $\mathcal C$ is an ind-object if and only if its category of elements $\int P$ is filtered and finally small. If $\mathcal C$ is small, then $P$ is an ind-object if and only if $\int P$ is filtered, that is, if and only if $P$ is a flat functor on $\mathcal C^{\mathrm{op}}$.
:::

:::{prf:proof}
Let $P$ be the colimit of $yD$ for a functor $D\colon\mathcal J\to\mathcal C$ on a small filtered category. By {prf:ref}`lem-final-presentation` there is a final functor $\mathcal J\to\int P$. So $\int P$ is finally small, and it is filtered by {prf:ref}`thm-final-functor-filtered`.

Conversely, let $\int P$ be filtered and finally small. It is locally small, because $\mathcal C$ is. By {prf:ref}`prop-finally-small-filtered` it has a small full subcategory $\mathcal J$ that is filtered and whose inclusion is final. By {prf:ref}`lem-final-presentation`, $P$ is the colimit of the presheaves $yc$ for $(c,a)$ in $\mathcal J$.

If $\mathcal C$ is small, then $\int P$ is small, and hence finally small. The category of elements of $P$ as a functor on $\mathcal C^{\mathrm{op}}$ in the sense of {prf:ref}`def-flat-set-valued` is $(\int P)^{\mathrm{op}}$.
:::

:::{prf:theorem} Filtered colimits of ind-objects
:label: thm-ind-filtered-colimits

Let $(P_i)_{i\in\mathcal I}$ be a small filtered diagram of ind-objects of $\mathcal C$. Its colimit in the category of presheaves is an ind-object. So $\mathrm{Ind}(\mathcal C)$ has all small filtered colimits, and the inclusion into the category of presheaves preserves them.
:::

:::{prf:proof}
Let $P$ be the colimit. By {prf:ref}`thm-ind-object-recognition` the categories $\int P_i$ are filtered and finally small, and it suffices to show the same for $\int P$. The morphisms $P_i\Rightarrow P$ induce functors $\int P_i\to\int P$. Every element $a\in Pc$ is the image of an element of some $P_ic$, by the description of filtered colimits of sets in {prf:ref}`thm-filtered-colimits-finite-limits`.

The category $\mathcal I$ has an object $i$, and $\int P_i$ has an object, so $\int P$ has one. Two objects of $\int P$ are the images of objects of the same category $\int P_i$, since $\mathcal I$ is filtered. There they have morphisms to a common object. Let $f,g\colon(c,a)\to(c',a')$ be morphisms of $\int P$, and let $a'$ be the image of $a'_i\in P_ic'$. The elements $P_if(a'_i)$ and $P_ig(a'_i)$ of $P_ic$ have the same image $a$ in
$Pc$. So there is a morphism $i\to k$ such that they have the same image $a_k$ in $P_kc$. Let $a'_k$ be the image of $a'_i$ in $P_kc'$. Then $f$ and $g$ are morphisms $(c,a_k)\to(c',a'_k)$ of $\int P_k$, and there is a morphism $h$ from $(c',a'_k)$ with $hf=hg$. Its image in $\int P$ has the same property. So $\int P$ is filtered, by {prf:ref}`prop-filtered-characterisations`.

By {prf:ref}`prop-finally-small-filtered` there are sets $S_i$ of objects of $\int P_i$ such that every object of $\int P_i$ has a morphism to an element of $S_i$. The images of all the elements of the sets $S_i$ form a set of objects of $\int P$ with the same property. So $\int P$ is finally small by the same proposition.
:::

:::{prf:theorem} Universal property of ind-objects
:label: thm-ind-universal-property

Let $\mathcal D$ be a locally small category with small filtered colimits, and let $F\colon\mathcal C\to\mathcal D$ be a functor.

1. There is a functor $\widehat F\colon\mathrm{Ind}(\mathcal C)\to\mathcal D$ that preserves small filtered colimits, with an isomorphism $\widehat Fy\cong F$. Its value at an ind-object is $\widehat FP=\mathrm{colim}_{(c,a)\in\int P}\,Fc$, and $\widehat F(\mathrm{colim}_j\,yc_j)\cong\mathrm{colim}_j\,Fc_j$ for every small filtered diagram $(c_j)_j$ in $\mathcal C$.
1. For every functor $G\colon\mathrm{Ind}(\mathcal C)\to\mathcal D$ that preserves small filtered colimits, restriction along $y$ is a bijection from the natural transformations $\widehat F\Rightarrow G$ to the natural transformations $\widehat Fy\Rightarrow Gy$. So $\widehat F$ is unique up to isomorphism.
1. Suppose that $F$ is fully faithful and that for every object $c$ of $\mathcal C$ the functor $\mathcal D(Fc,-)$ preserves small filtered colimits. Then $\widehat F$ is fully faithful. If, moreover, every object of $\mathcal D$ is a small filtered colimit of objects of the form $Fc$, then $\widehat F$ is an equivalence.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-ind-object-recognition` and {prf:ref}`prop-finally-small-filtered` the category $\int P$ has a small filtered subcategory with a final inclusion, so the colimit $\widehat FP$ exists. A morphism $\widehat FP\to x$ is a cone $(g_{(c,a)}\colon Fc\to x)$ under the diagram $(c,a)\mapsto Fc$ on $\int P$. Such a cone is a natural transformation $P\Rightarrow\mathcal D(F-,x)$, which sends $a\in Pc$ to $g_{(c,a)}$. So there are bijections

$$
\mathcal D(\widehat FP,x)\cong\mathrm{Nat}\bigl(P,\mathcal D(F-,x)\bigr),
$$

natural in $x$, and $\widehat F$ becomes a functor such that they are natural in $P$. If $P$ is the colimit of a small filtered diagram $(P_i)_i$ of ind-objects, it is their colimit in the category of presheaves by {prf:ref}`thm-ind-filtered-colimits`. Then $\mathrm{Nat}(P,\mathcal D(F-,x))\cong\lim_i\mathrm{Nat}(P_i,\mathcal D(F-,x))$, and so $\widehat FP$ is the colimit of the objects $\widehat FP_i$. The category $\int yc$ has the terminal object
$(c,1_c)$, so $\widehat F(yc)\cong Fc$. The last formula follows, or it follows from {prf:ref}`lem-final-presentation`.

(2) Let $P$ be an ind-object and let $\mathcal J$ be a small filtered subcategory of $\int P$ with a final inclusion. By {prf:ref}`lem-final-presentation` the morphisms $\hat a\colon yc\to P$, for $(c,a)$ in $\mathcal J$, form a colimit cone, and $\widehat F$ and $G$ preserve this colimit. So a natural transformation $\beta\colon\widehat F\Rightarrow G$ is determined by its components at the objects $yc$. Conversely, let $\alpha\colon\widehat Fy\Rightarrow Gy$ be natural. The
morphisms $G\hat a\circ\alpha_c\colon\widehat Fyc\to GP$, for $(c,a)$ in $\int P$, form a cone under the diagram $(c,a)\mapsto\widehat Fyc$, whose colimit is $\widehat FP$. So there is a unique $\beta_P\colon\widehat FP\to GP$ with $\beta_P\circ\widehat F\hat a=G\hat a\circ\alpha_c$ for all $(c,a)$. For $\tau\colon P\to Q$ and $(c,a)$ in $\int P$, the composite $\tau\hat a$ is $\hat b$ with $b=\tau_c(a)$, and

$$
\beta_Q\circ\widehat F\tau\circ\widehat F\hat a=G\hat b\circ\alpha_c=G\tau\circ G\hat a\circ\alpha_c=G\tau\circ\beta_P\circ\widehat F\hat a .
$$

So $\beta$ is natural. For $P=yc$ and $\hat a=1_{yc}$ the definition gives $\beta_{yc}=\alpha_c$. If $\alpha$ is an isomorphism, the same construction for $\alpha^{-1}$, with $\widehat F$ and $G$ exchanged, gives an inverse of $\beta$.

(3) Let $P=\mathrm{colim}_iyc_i$ and $Q=\mathrm{colim}_jyd_j$ be small filtered colimits. By the first part and the hypotheses,

$$
\begin{aligned}
\mathcal D(\widehat FP,\widehat FQ)&\cong\lim_i\,\mathcal D(Fc_i,\mathrm{colim}_jFd_j)\\
&\cong\lim_i\,\mathrm{colim}_j\,\mathcal D(Fc_i,Fd_j)\cong\lim_i\,\mathrm{colim}_j\,\mathcal C(c_i,d_j).
\end{aligned}
$$

This is the set $\mathrm{Ind}(\mathcal C)(P,Q)$ by {prf:ref}`prop-ind-hom`, and the bijection is the map given by $\widehat F$. Indeed, if the component of a morphism $\tau\colon P\to Q$ at $i$ is represented by $u\colon c_i\to d_j$, then the component of $\widehat F\tau$ at $i$ is represented by $Fu$. If $x$ is the colimit of a small filtered diagram of objects of the form $Fc_j$, then the diagram is the image of a diagram $(c_j)_j$ in $\mathcal C$, since
$F$ is fully faithful, and $x\cong\widehat F(\mathrm{colim}_jyc_j)$. So $\widehat F$ is essentially surjective, and it is an equivalence by {prf:ref}`thm-equivalence-criterion`.
:::

:::{prf:lemma} Common presentations of parallel morphisms
:label: lem-ind-parallel-morphisms

Let $f_1,\dots,f_n\colon P\to Q$ be morphisms of ind-objects of $\mathcal C$. There are a small filtered category $\mathcal K$, functors $k\mapsto c_k$ and $k\mapsto d_k$ from $\mathcal K$ to $\mathcal C$, and natural transformations with components $\varphi_{m,k}\colon c_k\to d_k$, for $m=1,\dots,n$, together with isomorphisms $P\cong\mathrm{colim}_k\,yc_k$ and $Q\cong\mathrm{colim}_k\,yd_k$ under which $f_m$ is the colimit
of the morphisms $y\varphi_{m,k}$ for every $m$.
:::

:::{prf:proof}
Let $P=\mathrm{colim}_{i\in\mathcal I}yc_i$ and $Q=\mathrm{colim}_{j\in\mathcal J}yd_j$ be small filtered colimits, with the cones given by $a_i\in Pc_i$ and $b_j\in Qd_j$. By {prf:ref}`lem-final-presentation` the functors $\mathcal I\to\int P$ and $\mathcal J\to\int Q$ with $i\mapsto(c_i,a_i)$ and $j\mapsto(d_j,b_j)$ are final. Let

$$
L\colon\mathcal I\to\Bigl(\int Q\Bigr)^n,\ \ i\mapsto\bigl(c_i,f_m(a_i)\bigr)_{m},\quad R\colon\mathcal J\to\Bigl(\int Q\Bigr)^n,\quad j\mapsto\bigl(d_j,b_j\bigr)_{m}.
$$

The functor $R$ satisfies the two conditions of {prf:ref}`thm-final-functor-filtered`, because $\mathcal J\to\int Q$ does. For an object $(z_m)_m$ of $(\int Q)^n$ there are morphisms $z_m\to(d_{j_m},b_{j_m})$ and morphisms $j_m\to j$ of $\mathcal J$, so there is a morphism $(z_m)_m\to Rj$. For two morphisms $s,s'\colon(z_m)_m\to Rj$ there are morphisms $\gamma_m\colon j\to j_m$ of $\mathcal J$ whose images in $\int Q$ have the same composite with the
$m$-th components of $s$ and $s'$. By {prf:ref}`prop-filtered-characterisations` there are morphisms $j_m\to k$ whose composites with the morphisms $\gamma_m$ are all equal to one morphism $\gamma\colon j\to k$, and $R\gamma\circ s=R\gamma\circ s'$. So $R$ is final, and by {prf:ref}`thm-filtered-comma-final` the category $\mathcal K=L\downarrow R$ is filtered and its projections to $\mathcal I$ and to $\mathcal J$ are final. It is small.

An object of $\mathcal K$ is a triple $k=(i,j,(u_m)_m)$ of objects $i$ and $j$ and morphisms $u_m\colon c_i\to d_j$ with $Qu_m(b_j)=f_m(a_i)$. Let $c_k=c_i$, $d_k=d_j$, and $\varphi_{m,k}=u_m$. By the definition of morphisms in a comma category, $\varphi_m$ is natural. As the projections are final, $P$ is the colimit of the presheaves $yc_k$ and $Q$ is that of the presheaves $yd_k$, by {prf:ref}`thm-final-functor-colimits`. The equation
$Qu_m(b_j)=f_m(a_i)$ says that the composite $yc_k\to yd_k\to Q$ of $yu_m$ with the colimit cone is the composite $yc_k\to P\to Q$ of the colimit cone with $f_m$.
:::

:::{prf:theorem} Limits of ind-objects
:label: thm-ind-limits

1. If $\mathcal C$ has equalisers, then the equaliser in the category of presheaves of two parallel morphisms of ind-objects is an ind-object.
1. Let $A$ be a set. If $\mathcal C$ has products of all families indexed by $A$, then the product in the category of presheaves of a family of ind-objects indexed by $A$ is an ind-object.

So, if $\mathcal C$ has finite limits, or all small limits, then so does $\mathrm{Ind}(\mathcal C)$, and the inclusion into the category of presheaves and the functor $y\colon\mathcal C\to\mathrm{Ind}(\mathcal C)$ preserve them. In both cases, small filtered colimits commute with finite limits in $\mathrm{Ind}(\mathcal C)$.
:::

:::{prf:proof}
(1) Let $f,g\colon P\to Q$ be the colimits of the morphisms $y\varphi_k,y\psi_k\colon yc_k\to yd_k$ over a small filtered category, as in {prf:ref}`lem-ind-parallel-morphisms`. Let $e_k$ be the equaliser of $\varphi_k$ and $\psi_k$. The objects $e_k$ form a diagram in $\mathcal C$, and $ye_k$ is the equaliser of $y\varphi_k$ and $y\psi_k$, because representable functors preserve limits ({prf:ref}`prop-representables-preserve-limits`). Filtered colimits of
sets commute with equalisers by {prf:ref}`thm-filtered-colimits-finite-limits`. So the equaliser of $f$ and $g$ is $\mathrm{colim}_kye_k$.

(2) Let $P_a$ be the colimit of $j\mapsto yc_{a,j}$ over the small filtered category $\mathcal J_a$, for $a\in A$. By {prf:ref}`thm-filtered-colimits-products`, applied at each object of $\mathcal C$, the product of the presheaves $P_a$ is the colimit of

$$
\prod_{a\in A}yc_{a,j_a}\cong y\Bigl(\prod_{a\in A}c_{a,j_a}\Bigr)
$$

over the category $\prod_a\mathcal J_a$, which is small, and filtered by {prf:ref}`prop-filtered-constructions`.

By {prf:ref}`thm-limits-products-equalisers` all finite limits are obtained from finite products and equalisers, and all small limits from small products and equalisers. The limits and the filtered colimits in $\mathrm{Ind}(\mathcal C)$ are those of presheaves, by the first two parts and by {prf:ref}`thm-ind-filtered-colimits`. So they commute by {prf:ref}`thm-filtered-colimits-finite-limits`.
:::

:::{prf:theorem} Colimits of ind-objects
:label: thm-ind-colimits

If $\mathcal C$ has finite coproducts, then $\mathrm{Ind}(\mathcal C)$ has all small coproducts, and $y\colon\mathcal C\to\mathrm{Ind}(\mathcal C)$ preserves finite coproducts. If $\mathcal C$ has finite colimits, then $\mathrm{Ind}(\mathcal C)$ is cocomplete, and $y$ preserves finite colimits.
:::

:::{prf:proof}
Let $Z=\mathrm{colim}_kyz_k$ be an ind-object. As a functor $\mathcal C^{\mathrm{op}}\to\mathbf{Set}$ it sends the finite colimits that exist in $\mathcal C$ to limits. For $Zc=\mathrm{colim}_k\,\mathcal C(c,z_k)$, the functors $\mathcal C(-,z_k)$ have this property by {prf:ref}`prop-representables-preserve-limits`, and filtered colimits of sets commute with finite limits by {prf:ref}`thm-filtered-colimits-finite-limits`. By the Yoneda lemma this
means that $y$ preserves the finite colimits that exist in $\mathcal C$.

Let $\mathcal C$ have finite coproducts. Then $y$ sends the initial object to an initial object. Let $P=\mathrm{colim}_{i\in\mathcal I}yc_i$ and $Q=\mathrm{colim}_{j\in\mathcal J}yd_j$ be small filtered colimits, and let $W=\mathrm{colim}_{(i,j)}\,y(c_i\sqcup d_j)$, over the category $\mathcal I\times\mathcal J$, which is filtered by {prf:ref}`prop-filtered-constructions`. The projections of $\mathcal I\times\mathcal J$ are final, because they are
the projections of the comma category of the functors from $\mathcal I$ and $\mathcal J$ to the category with one morphism ({prf:ref}`thm-filtered-comma-final`). So, for an ind-object $Z$,

$$
\begin{aligned}
\mathrm{Nat}(W,Z)&\cong\lim_{(i,j)}Z(c_i\sqcup d_j)\cong\lim_{(i,j)}\bigl(Zc_i\times Zd_j\bigr)\\
&\cong\lim_iZc_i\times\lim_jZd_j\cong\mathrm{Nat}(P,Z)\times\mathrm{Nat}(Q,Z),
\end{aligned}
$$

naturally in $Z$, and $W$ is a coproduct of $P$ and $Q$ in $\mathrm{Ind}(\mathcal C)$. So $\mathrm{Ind}(\mathcal C)$ has finite coproducts. A small coproduct is the filtered colimit of the coproducts of the finite subfamilies, and it exists by {prf:ref}`thm-ind-filtered-colimits`.

Let $\mathcal C$ have finite colimits, and let $f,g\colon P\to Q$ be the colimits of $y\varphi_k,y\psi_k\colon yc_k\to yd_k$ over a small filtered category, as in {prf:ref}`lem-ind-parallel-morphisms`. Let $e_k$ be the coequaliser of $\varphi_k$ and $\psi_k$, and let $W=\mathrm{colim}_kye_k$. For an ind-object $Z$, the set $\mathrm{Nat}(W,Z)\cong\lim_kZe_k$ is the limit of the equalisers of the maps $Zd_k\rightrightarrows Zc_k$. Since limits commute with
limits ({prf:ref}`thm-interchange-limits`), it is the equaliser of the two maps from $\lim_kZd_k\cong\mathrm{Nat}(Q,Z)$ to $\lim_kZc_k\cong\mathrm{Nat}(P,Z)$ given by $f$ and $g$. So $W$ is a coequaliser of $f$ and $g$. By {prf:ref}`thm-limits-products-equalisers`, $\mathrm{Ind}(\mathcal C)$ is cocomplete.
:::

:::{prf:theorem} Ind-objects of a category with finite colimits
:label: thm-ind-left-exact

Let $\mathcal C$ be a small category with finite colimits. A presheaf on $\mathcal C$ is an ind-object if and only if it sends finite colimits in $\mathcal C$ to limits of sets.
:::

:::{prf:proof}
The category $\mathcal C^{\mathrm{op}}$ has finite limits. By {prf:ref}`thm-ind-object-recognition` the ind-objects are the flat functors $\mathcal C^{\mathrm{op}}\to\mathbf{Set}$, and by {prf:ref}`thm-flat-set-valued` these are the functors that preserve finite limits.
:::

:::{prf:example} Ind-objects of some categories
:label: ex-ind-objects

1. Let $\mathcal C$ be the category of finite sets and $F$ its inclusion into the category of all sets. For a finite set $X$ the functor $\mathbf{Set}(X,-)$ is a finite product of identity functors, so it preserves filtered colimits ({prf:ref}`thm-filtered-colimits-finite-limits`). Every set is the filtered colimit of its finite subsets. By {prf:ref}`thm-ind-universal-property` the category $\mathrm{Ind}(\mathcal C)$ is equivalent to the category of sets.
   In the same way the ind-objects of the category of finite-dimensional vector spaces over a field form a category that is equivalent to that of all vector spaces.
1. Let $E$ be an ordered set, viewed as a category with one morphism $p\to q$ if $p\leq q$. In the category of elements of a presheaf $P$ that is an ind-object, two elements of $Pp$ have morphisms to a common object $(q,b)$, and hence both are the image of $b$ under the map that belongs to $p\leq q$. So $Pp$ has at most one element, and $P$ is given by the set of the elements $p$ with $Pp\neq\emptyset$. The sets that occur are the ideals of
   $E$, that is, the nonempty subsets that contain with $p$ all $q\leq p$ and with $p$ and $q$ a common upper bound of $p$ and $q$. So $\mathrm{Ind}(E)$ is equivalent to the set of the ideals of $E$, ordered by inclusion, in which $p\in E$ corresponds to the ideal $\{q:q\leq p\}$.
1. The category of pro-objects of the category of finite groups is equivalent to the category of totally disconnected compact groups and continuous homomorphisms. A pro-object that is given by a cofiltered system of finite groups corresponds to its limit.
1. The inclusion of $\mathrm{Ind}(\mathcal C)$ into the category of presheaves does not preserve coproducts in general. Let $\mathcal C$ be the category of finite sets, and let $1$ be a set with one element. The coproduct of $y1$ and $y1$ in $\mathrm{Ind}(\mathcal C)$ is $y(1\sqcup1)$, by {prf:ref}`thm-ind-colimits`. The value of this presheaf at the empty set has one element, while the value of the coproduct of presheaves $y1\sqcup y1$ at the
   empty set has two elements.

:::

% history

Grothendieck introduced pro-objects in a talk of February 1960, as inverse systems indexed by directed sets, with the dual of the formula in {prf:ref}`prop-ind-hom` as the definition of the morphisms, and identified the opposite of the category that they form with the category of the functors that are filtered colimits of representable functors (Section 2 of {cite}`Grothendieck1960`). The talk also shows that these functors
preserve finite limits, and that the converse holds if all objects are artinian (Section 3 of {cite}`Grothendieck1960`). Its first example is the description of the pro-objects of the category of finite groups in {prf:ref}`ex-ind-objects`.

The Stacks Project takes the formula for the morphisms as a definition as well (Tags 05PW and 05PX of {cite}`StacksProject`), and proves an extension property like the one in {prf:ref}`thm-ind-universal-property` for a category with a small full subcategory of compact objects (Tag 0FWY of {cite}`StacksProject`). Kelly proves that on a small category with finite limits the functors to sets that preserve them are the filtered colimits
of representable functors, in a more general form for enriched categories (Theorem (6.11) of {cite}`Kelly1982`). The page defines ind-objects as presheaves, as Mathlib does, and proves the results on limits and colimits by presenting morphisms over a common index category.

% formalisation-note

In Mathlib, ind-objects are defined by Julia Himmel in `Mathlib/CategoryTheory/Limits/Indization/IndObject.lean`, with the recognition by categories of elements. The other files in this directory treat filtered colimits, presentations of parallel morphisms, equalisers, and products of ind-objects, and `Category.lean` describes the limits and colimits of the category of ind-objects. That filtered colimits commute with finite limits there is in `Mathlib/CategoryTheory/Abelian/GrothendieckAxioms/Indization.lean`. {prf:ref}`thm-ind-colimits` is proved in that file by instances without names, so there is no link to it. The links do not cover
{prf:ref}`thm-ind-universal-property` and {prf:ref}`ex-ind-objects` either.
