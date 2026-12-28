(sec-dense-functors)=
# Dense functors and categories of presheaves

A functor into a category is dense if every object of the category is, in a canonical way, a colimit of values of the functor.
For example, the inclusion into the category of sets of a set with one element is dense, because every set is the coproduct of its elements. The
Yoneda embedding of a small category is dense too: every presheaf is a canonical colimit of representable presheaves.

It follows that the category of presheaves on a small category $\mathcal C$ is the free cocompletion of $\mathcal C$: a functor from $\mathcal C$ to a cocomplete category
extends, uniquely up to isomorphism, to a functor on presheaves that preserves colimits.

This page contains the following statements.

* {prf:ref}`def-dense-functor` describes dense functors.
* {prf:ref}`prop-dense-characterisation` characterises dense functors by Kan extensions and by hom-sets.
* {prf:ref}`def-presheaf-elements` describes the category of elements of a presheaf.
* {prf:ref}`thm-density` expresses every presheaf as a colimit of representable presheaves.
* {prf:ref}`thm-free-cocompletion` describes the free cocompletion of a small category.
* {prf:ref}`prop-presheaf-functoriality` describes the functors between categories of presheaves given by a functor.
* {prf:ref}`thm-slice-of-presheaves` describes the slices of a category of presheaves.
* {prf:ref}`ex-dense-functors` describes dense subcategories of sets, modules, and abelian groups.

:::{prf:definition} Dense functor
:label: def-dense-functor

Let $K\colon\mathcal M\to\mathcal C$ be a functor. For an object $c$ of $\mathcal C$, let $P_c\colon K\downarrow c\to\mathcal M$ be the projection $(m,u)\mapsto m$, where
$u\colon Km\to c$. The *canonical cone* under $KP_c$ has nadir $c$ and the component $u$ at $(m,u)$. The functor $K$ is *dense* if for every object
$c$ of $\mathcal C$ the canonical cone is a colimit cone, so that

$$
c\cong\mathrm{colim}\bigl(K\downarrow c\xrightarrow{\;P_c\;}\mathcal M\xrightarrow{\;K\;}\mathcal C\bigr).
$$

If the category $K\downarrow c$ is not small, cones and colimits over it are defined as for small diagrams. A subcategory is *dense* if its inclusion is a dense functor.
:::

:::{prf:proposition} Characterisations of dense functors
:label: prop-dense-characterisation

Let $K\colon\mathcal M\to\mathcal C$ be a functor from a small category to a locally small category. The following conditions are equivalent.

1. The functor $K$ is dense.
1. The identity functor $1_{\mathcal C}$, with the identity transformation of $K$, is a pointwise left Kan extension of $K$ along $K$.
1. The functor $\mathcal C\to\mathbf{Set}^{\mathcal M^{\mathrm{op}}}$ that sends $c$ to $\mathcal C(K-,c)$ is fully faithful.
:::

:::{prf:proof}
In {prf:ref}`def-pointwise-kan-extension` for $T=K$, $L=1_{\mathcal C}$, and $\eta=1_K$, the component at $(m,u)$ of the cone under $KP_c$ is $u$. So it is the canonical cone, and the
first two conditions are equivalent.

A natural transformation $\beta\colon\mathcal C(K-,c)\Rightarrow\mathcal C(K-,x)$ is a family of morphisms $\beta_m(u)\colon Km\to x$, indexed by the objects $(m,u)$ of
$K\downarrow c$, with $\beta_m(u\circ Kf)=\beta_{m'}(u)\circ Kf$ for all $f\colon m\to m'$ and $u\colon Km'\to c$. This is the same thing as a cone under $KP_c$ with nadir $x$. The natural transformation
given by a morphism $g\colon c\to x$ corresponds to the cone with components $gu$, that is, to the composite of the canonical cone with $g$. Hence the maps

$$
\mathcal C(c,x)\to\mathrm{Nat}\bigl(\mathcal C(K-,c),\mathcal C(K-,x)\bigr)
$$

are bijective for all $c$ and $x$ if and only if all the canonical cones are colimit cones.
:::

:::{prf:definition} Category of elements of a presheaf
:label: def-presheaf-elements

Let $\mathcal C$ be a small category, and let $y\colon\mathcal C\to\mathbf{Set}^{\mathcal C^{\mathrm{op}}}$ be the Yoneda embedding, with $yc=\mathcal C(-,c)$. Let $P$ be a presheaf on
$\mathcal C$, that is, a functor $\mathcal C^{\mathrm{op}}\to\mathbf{Set}$. The *category of elements* $\int P$ of $P$ has as objects the pairs $(c,a)$ with $a\in Pc$, and a morphism
$(c,a)\to(c',a')$ is a morphism $f\colon c\to c'$ of $\mathcal C$ with $Pf(a')=a$. It is the opposite of the category of elements that {prf:ref}`def-universal-element` assigns to $P$ as a functor on
$\mathcal C^{\mathrm{op}}$.

For $a\in Pc$, the natural transformation $yc\Rightarrow P$ that corresponds to $a$ in the Yoneda lemma, {prf:ref}`thm-yoneda`, is written $\hat a$. It sends
$h\colon b\to c$ to $Ph(a)$. For $f\colon c\to c'$ and $a'\in Pc'$ the composite of $yf$ and $\hat a'$ corresponds to $Pf(a')$. So $(c,a)\mapsto(c,\hat a)$ is an isomorphism of categories from $\int P$ to the comma category
$y\downarrow P$.
:::

:::{prf:theorem} Density of the Yoneda embedding
:label: thm-density

Let $\mathcal C$ be a small category and $P$ a presheaf on $\mathcal C$. The natural transformations $\hat a\colon yc\Rightarrow P$, for $(c,a)$ in
$\int P$, form a colimit cone under the diagram $\int P\to\mathbf{Set}^{\mathcal C^{\mathrm{op}}}$ that sends $(c,a)$ to $yc$. Thus

$$
P\cong\mathrm{colim}_{(c,a)\in\int P}\,yc,
$$

and the Yoneda embedding is a dense functor.
:::

:::{prf:proof}
Let $Q$ be a presheaf. By the Yoneda lemma, {prf:ref}`thm-yoneda`, a cone under the diagram with nadir $Q$ is a family of elements $q_{(c,a)}\in Qc$, indexed by the objects of $\int P$, such that
$Qf(q_{(c',a')})=q_{(c,a)}$ for every morphism $f\colon(c,a)\to(c',a')$ of $\int P$. Here $a=Pf(a')$. So, if $\tau_c\colon Pc\to Qc$ sends $a$ to $q_{(c,a)}$, the
condition says that $Qf\circ\tau_{c'}=\tau_c\circ Pf$ for every $f\colon c\to c'$. Thus cones with nadir $Q$ correspond bijectively to natural
transformations $\tau\colon P\Rightarrow Q$. The component at $(c,a)$ of the cone of $\tau$ is the natural transformation $yc\Rightarrow Q$ that corresponds to $\tau_c(a)$, which is
$\tau\circ\hat a$. So every cone factors uniquely through the cone with components $\hat a$. The last statement follows from the isomorphism $\int P\cong y\downarrow P$ of {prf:ref}`def-presheaf-elements`.
:::

:::{prf:theorem} Free cocompletion of a small category
:label: thm-free-cocompletion

Let $\mathcal C$ be a small category, $\mathcal E$ a locally small cocomplete category, and $A\colon\mathcal C\to\mathcal E$ a functor.

1. The functor $A$ has a pointwise left Kan extension $A_!\colon\mathbf{Set}^{\mathcal C^{\mathrm{op}}}\to\mathcal E$ along the Yoneda embedding, with values

   $$
   A_!P=\mathrm{colim}_{(c,a)\in\int P}\,Ac ,
   $$

   and $A_!y\cong A$.
1. The functor $A_!$ is left adjoint to the functor $\mathcal E\to\mathbf{Set}^{\mathcal C^{\mathrm{op}}}$ that sends $x$ to $\mathcal E(A-,x)$.
1. Composition with $y$ is an equivalence from the category of cocontinuous functors $\mathbf{Set}^{\mathcal C^{\mathrm{op}}}\to\mathcal E$ and natural transformations to
   $\mathcal E^{\mathcal C}$. In particular, $A_!$ is, up to isomorphism, the only cocontinuous functor $L$ with $Ly\cong A$.
:::

:::{prf:proof}
Since $y\downarrow P\cong\int P$ is a small category, the first part follows from {prf:ref}`cor-kan-existence`, and from {prf:ref}`prop-kan-fully-faithful` because $y$ is fully faithful.

For the second part, a morphism $A_!P\to x$ is a cone with nadir $x$ under the diagram $(c,a)\mapsto Ac$ on $\int P$. This is a family of morphisms $g_c(a)\colon Ac\to x$, for $a\in Pc$, with
$g_{c'}(a')\circ Af=g_c(Pf(a'))$ for all $f\colon c\to c'$ and $a'\in Pc'$. So it is a natural transformation $P\Rightarrow\mathcal E(A-,x)$. This bijection is natural in $x$ and, by the construction of $A_!$ on morphisms, in
$P$.

By {prf:ref}`thm-adjoints-preserve-limits` the left adjoint $A_!$ is cocontinuous. Let $L\colon\mathbf{Set}^{\mathcal C^{\mathrm{op}}}\to\mathcal E$ be any cocontinuous functor. It sends the colimit
cones of {prf:ref}`thm-density` to colimit cones, so the morphisms $L\hat a\colon Lyc\to LP$ form a colimit cone for every $P$. This says that $L$, with the identity transformation of $Ly$, is a pointwise left Kan extension of $Ly$ along $y$. By
{prf:ref}`thm-pointwise-kan` it is a left Kan extension, so for every functor $L'\colon\mathbf{Set}^{\mathcal C^{\mathrm{op}}}\to\mathcal E$ the map
$\mathrm{Nat}(L,L')\to\mathrm{Nat}(Ly,L'y)$ given by composition with $y$ is bijective. Therefore composition with $y$ is fully faithful on cocontinuous functors. It is essentially surjective, because $A_!y\cong A$ for every
$A$. So it is an equivalence by {prf:ref}`thm-equivalence-criterion`.
:::

:::{prf:proposition} Functors between categories of presheaves
:label: prop-presheaf-functoriality

Let $F\colon\mathcal C\to\mathcal D$ be a functor between small categories, and let
$F^*\colon\mathbf{Set}^{\mathcal D^{\mathrm{op}}}\to\mathbf{Set}^{\mathcal C^{\mathrm{op}}}$ send $Q$ to $QF^{\mathrm{op}}$.

1. The functor $F^*$ has a left adjoint $F_!$ and a right adjoint $F_*$, given by the left and the right Kan extension along $F^{\mathrm{op}}$.
1. The functor $F_!$ extends $F$: there is an isomorphism $F_!(yc)\cong y(Fc)$, natural in $c$, where $y$ denotes the Yoneda embeddings of $\mathcal C$ and of $\mathcal D$.
1. If $F$ is fully faithful, then so are $F_!$ and $F_*$.
:::

:::{prf:proof}
The category of sets is complete and cocomplete ({prf:ref}`ex-limits`), so the first part is {prf:ref}`cor-kan-existence`. For a presheaf $Q$ on $\mathcal D$ there are bijections

$$
\mathrm{Nat}(F_!(yc),Q)\cong\mathrm{Nat}(yc,F^*Q)\cong Q(Fc)\cong\mathrm{Nat}(y(Fc),Q),
$$

natural in $Q$ and in $c$. The first is the adjunction and the other two are the Yoneda lemma. So the second part follows from the uniqueness of representing objects, {prf:ref}`cor-representing-object-unique`.

Let $F$ be fully faithful. By {prf:ref}`prop-kan-fully-faithful` the unit $P'\Rightarrow F^*F_!P'$ is an isomorphism for every presheaf $P'$ on $\mathcal C$. The composite

$$
\mathrm{Nat}(P,P')\to\mathrm{Nat}(P,F^*F_!P')\cong\mathrm{Nat}(F_!P,F_!P')
$$

of composition with the unit and the adjunction is therefore bijective, and it sends $\tau$ to $F_!\tau$ by the naturality of the unit. So $F_!$ is fully faithful. The argument for $F_*$ is dual, with the counit
$F^*F_*P\Rightarrow P$.
:::

:::{prf:theorem} Slices of a category of presheaves
:label: thm-slice-of-presheaves

Let $P$ be a presheaf on a small category $\mathcal C$. There is an equivalence of categories

$$
\mathbf{Set}^{\mathcal C^{\mathrm{op}}}/P\simeq\mathbf{Set}^{(\int P)^{\mathrm{op}}} .
$$

It sends $q\colon Q\Rightarrow P$ to the presheaf $(c,a)\mapsto q_c^{-1}(a)$, and it sends $\hat a\colon yc\Rightarrow P$ to the presheaf represented by $(c,a)$.
In particular, $\mathbf{Set}^{\mathcal C^{\mathrm{op}}}/yx\simeq\mathbf{Set}^{(\mathcal C/x)^{\mathrm{op}}}$ for every object $x$ of $\mathcal C$.
:::

:::{prf:proof}
Let $q\colon Q\Rightarrow P$ be a natural transformation. For a morphism $f\colon(c,a)\to(c',a')$ of $\int P$ and $b\in q_{c'}^{-1}(a')$, naturality gives
$q_c(Qf(b))=Pf(a')=a$. So $Qf$ restricts to a map $q_{c'}^{-1}(a')\to q_c^{-1}(a)$, and the fibres form a presheaf $\Phi(q)$ on $\int P$. A morphism over $P$ maps fibres to
fibres, so $\Phi$ is a functor.

Conversely, for a presheaf $R$ on $\int P$ let

$$
(\Psi R)(c)=\coprod_{a\in Pc}R(c,a),
$$

with the map to $Pc$ that sends the elements of $R(c,a)$ to $a$. For $f\colon c\to c'$ and $a'\in Pc'$ the morphism $f\colon(c,Pf(a'))\to(c',a')$ of $\int P$ gives a map
$R(c',a')\to R(c,Pf(a'))$. These maps make $\Psi R$ a presheaf on $\mathcal C$ over $P$, and $\Psi$ is a functor. The fibre of $\Psi R$ over $a$ is $R(c,a)$, and a set over $Pc$ is the disjoint
union of its fibres. Hence $\Phi\Psi$ and $\Psi\Phi$ are naturally isomorphic to the identity functors.

The fibre of $\hat a\colon yc\Rightarrow P$ over $(b,e)$ is the set of the morphisms $h\colon b\to c$ with $Ph(a)=e$, which are the morphisms $(b,e)\to(c,a)$ of $\int P$. Finally, the category
of elements of $yx$ is $\mathcal C/x$.
:::

:::{prf:example} Dense subcategories of sets and of modules
:label: ex-dense-functors

1. A set with one element, as a subcategory of the category of sets, is dense. Its comma category over a set $X$ has the elements of $X$ as objects, and only identities as
   morphisms, and $X$ is the coproduct of its elements.
1. Let $R$ be a ring. The full subcategory of the category of left $R$-modules with the single object $R\oplus R$ is dense. Morphisms $R\oplus R\to M$ correspond to pairs in $M\times M$, and endomorphisms of
   $R\oplus R$ act on them as matrices. Let $\beta\colon M\times M\to N\times N$ be compatible with this action. The matrices that project to one coordinate and that exchange the
   coordinates show that $\beta(m,n)=(g(m),g(n))$ for a map $g\colon M\to N$. The other matrices show that $g(m+n)=g(m)+g(n)$ and $g(rm)=rg(m)$. So $\beta$ is given by the unique homomorphism $g$, and
   {prf:ref}`prop-dense-characterisation` applies.
1. The full subcategory of the category of abelian groups with the single object $\mathbb Z$ is not dense. A natural transformation between the functors given by $M$ and $N$ is a map $g\colon M\to N$ with
   $g(km)=kg(m)$ for all integers $k$. Let $g\colon\mathbb Z^2\to\mathbb Z$ send $(m,0)$ to $m$ and all other elements to $0$. This map satisfies the condition and is not
   additive, because $g(1,0)+g(0,1)=1$ and $g(1,1)=0$.
:::

% history

Isbell introduced dense functors in 1960 under the name left adequate. He defined them by the third condition of {prf:ref}`prop-dense-characterisation`, for full subcategories, and gave as
examples a single point in the category of sets and a free algebra on $n$ generators in a category of algebras with $n$-ary operations (pp. 541–542 of {cite}`Isbell1960`).
Mac Lane notes that his definition of density by colimits agrees with Isbell's notion (Notes to Chapter X, p. 250 of {cite}`MacLane1998`).

Kan's paper on adjoint functors of 1958 already contains the adjunction of {prf:ref}`thm-free-cocompletion`. He defined the tensor product of a presheaf of sets
and a functor as a colimit over the category of elements of the presheaf, and he proved that a category has all small colimits if and only if, for every small category, the resulting hom functor with values in presheaves has a left adjoint
(Section 14, Theorem 14.1 of {cite}`Kan1958`). The seminar SGA 4, in the enlarged edition of 1972, contains {prf:ref}`thm-density`, the three functors of {prf:ref}`prop-presheaf-functoriality`, and
{prf:ref}`thm-slice-of-presheaves` (Exposé I, Propositions 3.4, 5.1, 5.4, 5.6, and 5.11 of {cite}`ArtinGrothendieckVerdier1972`).

Kashiwara and Schapira characterise the extension by its preservation of colimits (Proposition 2.7.1 of {cite}`KashiwaraSchapira2006`) and derive the equivalence of
{prf:ref}`thm-free-cocompletion` (Corollary 2.7.4 of {cite}`KashiwaraSchapira2006`). They also prove {prf:ref}`thm-slice-of-presheaves` (Lemma 1.4.12 of {cite}`KashiwaraSchapira2006`). {prf:ref}`thm-density` is in the books of Mac Lane
(Section III.7, Theorem 1 of {cite}`MacLane1998`), Borceux (Theorem 2.15.6 of {cite}`Borceux1994Vol1`), and Riehl, who calls it the density theorem and describes the adjunction of
{prf:ref}`thm-free-cocompletion` (Theorem 6.5.7 and Remark 6.5.9 of {cite}`Riehl2016`).

% formalisation-note

In Mathlib, the category of elements of a functor is defined by Kim Morrison and Joël Riou in `Mathlib/CategoryTheory/Elements.lean`. Dense functors are defined by Joël Riou in `Mathlib/CategoryTheory/Functor/KanExtension/Dense.lean`, and
`DenseIff.lean` in the same directory contains the characterisations. The density of the Yoneda embedding, the extension of functors to presheaves, and the functor $F_!$ are in
`DenseAtYoneda.lean`, `RestrictedYoneda.lean`, and `Yoneda.lean` in that directory, by Joël Riou and Bhavik Mehta. The slices of a category of presheaves are in
`Mathlib/CategoryTheory/Comma/Presheaf/Basic.lean`, by Markus Himmel. The links do not cover {prf:ref}`ex-dense-functors`.
