(sec-joins-of-categories)=
# Joins of categories

The join of two categories contains both of them side by side, with exactly one morphism from every object of the first category to every object of the second. For example, the join of two ordered sets is their ordinal sum, in which every element of the first set lies below every element of the second.

The join with a category that has only one morphism adds a terminal object or an initial object to a category. A functor on this larger category is a diagram with a cone under it or over it, so joins describe cones and slice categories by functors. The nerve of a join is given by a simple formula, which is the model for the join of simplicial sets.

This page contains the following statements.

* {prf:ref}`def-join-of-categories` introduces joins. {prf:ref}`thm-functors-out-of-a-join` and {prf:ref}`prop-functors-into-a-join` describe the functors from a join and into a join.
* {prf:ref}`prop-functoriality-of-joins` treats functoriality, associativity, and opposite categories.
* {prf:ref}`prop-joins-and-final-functors` determines when the inclusions of the two categories are final or initial.
* {prf:ref}`prop-joins-and-cones` describes cones, colimits, and slice categories by joins.
* {prf:ref}`prop-nerve-of-a-join` describes the nerve of a join.
* {prf:ref}`ex-joins-of-categories` contains joins of ordered sets, commutative squares, and orbits of group actions.

In what follows, $\mathcal C$, $\mathcal D$, and $\mathcal E$ are categories. The category with one object and one morphism is denoted by $\mathbf1$, and $[n]$ is the ordered set $\{0<1<\dots<n\}$, regarded as a category.

## Functors on a join

:::{prf:definition} Join
:label: def-join-of-categories

The *join* $\mathcal C\star\mathcal D$ is the category whose objects are the objects of $\mathcal C$ and the objects of $\mathcal D$, regarded as different from each other, with

$$
(\mathcal C\star\mathcal D)(x,y)=
\begin{cases}
\mathcal C(x,y)&\text{for }x,y\text{ in }\mathcal C,\\
\mathcal D(x,y)&\text{for }x,y\text{ in }\mathcal D,\\
\{*\}&\text{for }x\text{ in }\mathcal C\text{ and }y\text{ in }\mathcal D,\\
\emptyset&\text{for }x\text{ in }\mathcal D\text{ and }y\text{ in }\mathcal C.
\end{cases}
$$

The composition extends those of $\mathcal C$ and $\mathcal D$, and it is determined in the other cases, since a set with one element is the only possible target. The inclusions $i\colon\mathcal C\to\mathcal C\star\mathcal D$ and $j\colon\mathcal D\to\mathcal C\star\mathcal D$ are fully faithful functors. The unique morphisms $e_{c,d}\colon c\to d$ for $c$ in $\mathcal C$ and $d$ in $\mathcal D$ form a natural transformation $e\colon i\,\mathrm{pr}_1\Rightarrow j\,\mathrm{pr}_2$ of functors on $\mathcal C\times\mathcal D$.

The categories $\mathcal C^{\triangleright}=\mathcal C\star\mathbf1$ and $\mathcal C^{\triangleleft}=\mathbf1\star\mathcal C$ are obtained from $\mathcal C$ by adding a terminal object and an initial object.
:::

:::{prf:theorem} Functors on a join
:label: thm-functors-out-of-a-join

1. Let $F\colon\mathcal C\to\mathcal E$ and $G\colon\mathcal D\to\mathcal E$ be functors and let $\alpha\colon F\,\mathrm{pr}_1\Rightarrow G\,\mathrm{pr}_2$ be a natural transformation of functors on $\mathcal C\times\mathcal D$. Then there is a unique functor $H\colon\mathcal C\star\mathcal D\to\mathcal E$ with $Hi=F$, $Hj=G$, and $H(e_{c,d})=\alpha_{c,d}$ for all $c$ and $d$. Every functor on $\mathcal C\star\mathcal D$ is of this form.
1. Let $H$ and $H'$ be functors $\mathcal C\star\mathcal D\to\mathcal E$. The natural transformations $H\Rightarrow H'$ correspond to the pairs of natural transformations $\beta\colon Hi\Rightarrow H'i$ and $\gamma\colon Hj\Rightarrow H'j$ with

   $$
   H'(e_{c,d})\,\beta_c=\gamma_d\,H(e_{c,d})
   $$

   for all $c$ and $d$. A natural transformation $H\Rightarrow H'$ is an isomorphism if and only if $\beta$ and $\gamma$ are isomorphisms.

:::

:::{prf:proof}
(1) The morphisms of $\mathcal C\star\mathcal D$ are those of $\mathcal C$, those of $\mathcal D$, and the morphisms $e_{c,d}$. So $H$ is unique. The rule preserves the composites within $\mathcal C$ and within $\mathcal D$. The remaining composites are $e_{c',d}\circ f=e_{c,d}$ for $f\colon c\to c'$ and $g\circ e_{c,d}=e_{c,d'}$ for $g\colon d\to d'$. They are preserved, since $\alpha_{c',d}\,F(f)=\alpha_{c,d}$ and $G(g)\,\alpha_{c,d}=\alpha_{c,d'}$ is the naturality of $\alpha$. For a functor $H$ on the join, the morphisms $H(e_{c,d})$ are natural, because $e$ is.

(2) A family of morphisms $Hx\to H'x$ is natural if and only if it is natural for the morphisms of $\mathcal C$, for those of $\mathcal D$, and for the morphisms $e_{c,d}$. The last statement is clear, since a natural transformation is an isomorphism if and only if its components are isomorphisms.
:::

:::{prf:proposition} Functors into a join
:label: prop-functors-into-a-join

Let $q\colon\mathcal C\star\mathcal D\to[1]$ be the functor with $qi=0$ and $qj=1$. For a functor $p\colon\mathcal E\to[1]$ let $\mathcal E_0$ and $\mathcal E_1$ be the full subcategories of $\mathcal E$ on the objects with $p=0$ and with $p=1$. Then

$$
H\mapsto\bigl(qH,\ H|_{\mathcal E_0},\ H|_{\mathcal E_1}\bigr)
$$

is a bijection from the functors $H\colon\mathcal E\to\mathcal C\star\mathcal D$ to the triples of a functor $p\colon\mathcal E\to[1]$, a functor $\mathcal E_0\to\mathcal C$, and a functor $\mathcal E_1\to\mathcal D$.
:::

:::{prf:proof}
Let a triple be given. A morphism of $\mathcal E$ is a morphism of $\mathcal E_0$, or a morphism of $\mathcal E_1$, or it goes from an object of $\mathcal E_0$ to an object of $\mathcal E_1$. In the last case its image in the join is determined. So the triple comes from at most one $H$. The rule preserves composites, since for a composite from $\mathcal E_0$ to $\mathcal E_1$ there is only one possible value.
:::

:::{prf:proposition} Functoriality, associativity, and opposites
:label: prop-functoriality-of-joins

1. For functors $F\colon\mathcal C\to\mathcal C'$ and $G\colon\mathcal D\to\mathcal D'$ there is a unique functor $F\star G\colon\mathcal C\star\mathcal D\to\mathcal C'\star\mathcal D'$ that extends $F$ and $G$, and natural transformations $\beta\colon F\Rightarrow F'$ and $\gamma\colon G\Rightarrow G'$ give a natural transformation $\beta\star\gamma\colon F\star G\Rightarrow F'\star G'$ with the components of $\beta$ and $\gamma$. These rules preserve all compositions and identities. So for fixed $\mathcal D$ the join is a $2$-functor
   $\mathcal C\mapsto\mathcal C\star\mathcal D$ from $\mathbf{Cat}$ to $\mathbf{Cat}$ if $\mathcal D$ is small, and similarly in the second variable.
1. The functor $F\star G$ is faithful, or full, or essentially surjective, if and only if $F$ and $G$ both have this property. In particular, $F\star G$ is an equivalence if and only if $F$ and $G$ are equivalences.
1. There are isomorphisms of categories

   $$
   (\mathcal C\star\mathcal D)\star\mathcal E\cong\mathcal C\star(\mathcal D\star\mathcal E),\qquad\emptyset\star\mathcal C\cong\mathcal C\cong\mathcal C\star\emptyset,\qquad(\mathcal C\star\mathcal D)^{\mathrm{op}}\cong\mathcal D^{\mathrm{op}}\star\mathcal C^{\mathrm{op}}
   $$

   that are the identity on the objects and morphisms of $\mathcal C$, $\mathcal D$, and $\mathcal E$.

:::

:::{prf:proof}
(1) This follows from {prf:ref}`thm-functors-out-of-a-join`, since the condition on $e_{c,d}$ holds for every choice of $\beta$ and $\gamma$. Two functors on the join that agree on $\mathcal C$ and $\mathcal D$ and have values in a join as above are equal, so the composites are preserved.

(2) The maps of $F\star G$ on the morphisms from an object of $\mathcal C$ to an object of $\mathcal D$, and in the opposite direction, are bijective. In a join, an object of the first category is not isomorphic to an object of the second. This proves the first claim. The second claim follows from it and from {prf:ref}`thm-equivalence-criterion`.

(3) In the first and the last case both categories have the same objects and, up to the unique morphisms between objects of different categories, the same morphisms. The second case is clear.
:::

## Cones and nerves

:::{prf:proposition} Final and initial inclusions
:label: prop-joins-and-final-functors

1. For an object $d$ of $\mathcal D$ the comma category $i\downarrow d$ is isomorphic to $\mathcal C$, and for an object $c$ of $\mathcal C$ the comma category $c\downarrow j$ is isomorphic to $\mathcal D$.
1. The inclusion $j\colon\mathcal D\to\mathcal C\star\mathcal D$ is final if and only if $\mathcal D$ is connected or $\mathcal C$ is empty. The inclusion $i\colon\mathcal C\to\mathcal C\star\mathcal D$ is initial if and only if $\mathcal C$ is connected or $\mathcal D$ is empty.
1. The inclusion $i$ is final if and only if $\mathcal D$ is empty, and $j$ is initial if and only if $\mathcal C$ is empty.

:::

:::{prf:proof}
(1) An object of $i\downarrow d$ is an object $c$ of $\mathcal C$ with the unique morphism $c\to d$, and every morphism of $\mathcal C$ is compatible with these morphisms. The other case is the same.

(2) For an object $d$ of $\mathcal D$ the category $d\downarrow j$ is the coslice category of $\mathcal D$ under $d$, which has an initial object and is connected. For an object $c$ of $\mathcal C$ the category $c\downarrow j$ is isomorphic to $\mathcal D$ by (1). This proves the first claim, and the second one follows by passage to opposite categories.

(3) If $\mathcal D$ has an object $d$, then $d\downarrow i$ is empty, so it is not connected. If $\mathcal D$ is empty, then $i$ is an isomorphism. The other case follows by passage to opposite categories.
:::

:::{prf:proposition} Cones, colimits, and slices
:label: prop-joins-and-cones

Let $\mathcal C$ and $\mathcal D$ be small categories.

1. Let $F\colon\mathcal C\to\mathcal E$ be a functor. The functors $\mathcal C^{\triangleright}\to\mathcal E$ that extend $F$ correspond to the cones under $F$, and the functors $\mathcal C^{\triangleleft}\to\mathcal E$ that extend $F$ correspond to the cones over $F$.
1. A cone under $F$ is a colimit cone if and only if the corresponding functor $\bar F\colon\mathcal C^{\triangleright}\to\mathcal E$, with the identity of $F$, is a left Kan extension of $F$ along $i\colon\mathcal C\to\mathcal C^{\triangleright}$.
1. Let $G\colon\mathcal D\to\mathcal E$ be a functor, and let $\mathcal E/G$ be the category whose objects are the cones over $G$ and whose morphisms are the morphisms between the summits that are compatible with the cones. The functors $\mathcal C\star\mathcal D\to\mathcal E$ that extend $G$ correspond to the functors $\mathcal C\to\mathcal E/G$. In particular, for an object $x$ of $\mathcal E$ the functors $\mathcal C^{\triangleright}\to\mathcal E$ that send the added object to $x$ correspond to the functors
   $\mathcal C\to\mathcal E/x$.

:::

:::{prf:proof}
(1) This is {prf:ref}`thm-functors-out-of-a-join`(1) for $\mathcal D=\mathbf1$. A natural transformation $F\,\mathrm{pr}_1\Rightarrow G\,\mathrm{pr}_2$ on $\mathcal C\times\mathbf1$ is a natural transformation from $F$ to a constant functor. The second claim is similar.

(2) Let $\bar F$ belong to the cone $(\lambda_c\colon Fc\to z)$, and let $S\colon\mathcal C^{\triangleright}\to\mathcal E$ be a functor with the cone $(\mu_c\colon Sc\to s)$. By {prf:ref}`thm-functors-out-of-a-join`(2) the natural transformations $\bar F\Rightarrow S$ are the pairs of a natural transformation $\beta\colon F\Rightarrow Si$ and a morphism $m\colon z\to s$ with $m\lambda_c=\mu_c\beta_c$ for all $c$. So $(\bar F,1_F)$ is a left Kan extension if and only if for all $S$ and $\beta$ there is a unique $m$ with this property. If $\lambda$ is a colimit cone, then
this holds, since $(\mu_c\beta_c)$ is a cone under $F$. Conversely, let $(\nu_c\colon Fc\to s)$ be a cone under $F$. For the constant functor $S$ with value $s$ and for $\beta=\nu$ we obtain a unique $m$ with $m\lambda_c=\nu_c$.

(3) By {prf:ref}`thm-functors-out-of-a-join`(1) an extension of $G$ is a functor $F\colon\mathcal C\to\mathcal E$ with morphisms $\alpha_{c,d}\colon Fc\to Gd$ that are natural in $c$ and $d$. The naturality in $d$ says that $(\alpha_{c,d})_d$ is a cone over $G$ with the summit $Fc$, and the naturality in $c$ says that $F(f)$ is a morphism of cones for every $f$. For $\mathcal D=\mathbf1$ and $G=x$ the category $\mathcal E/G$ is $\mathcal E/x$.
:::

:::{prf:proposition} Nerve of a join
:label: prop-nerve-of-a-join

Let $\mathcal C$ and $\mathcal D$ be small categories.

1. There is an isomorphism $[m]\star[n]\cong[m+n+1]$ for all $m,n\geq0$.
1. For every $n\geq0$ there is a bijection

   $$
   N(\mathcal C\star\mathcal D)_n\cong N(\mathcal C)_n\sqcup N(\mathcal D)_n\sqcup\coprod_{k+l=n-1}N(\mathcal C)_k\times N(\mathcal D)_l,
   $$

   where $k,l\geq0$. It sends a functor $x\colon[n]\to\mathcal C\star\mathcal D$ to $x$ itself, or to its restrictions to $\{0,\dots,k\}$ and $\{k+1,\dots,n\}$, where $k$ is the last element with a value in $\mathcal C$.

:::

:::{prf:proof}
(1) The isomorphism is the inclusion of $\{0,\dots,m\}$ on $[m]$ and $r\mapsto m+1+r$ on $[n]$.

(2) By {prf:ref}`prop-functors-into-a-join` a functor $x\colon[n]\to\mathcal C\star\mathcal D$ is a functor $p\colon[n]\to[1]$ with functors on the two parts of $[n]$. The functors $p$ are the two constant ones and those with $p(r)=0$ exactly for $r\leq k$, where $0\leq k<n$. For the last ones the two parts are isomorphic to $[k]$ and $[n-1-k]$.
:::

:::{prf:example} Ordered sets, squares, and orbits
:label: ex-joins-of-categories

1. The join of two ordered sets $P$ and $Q$, regarded as categories, is the ordered set $P\sqcup Q$ in which every element of $P$ is smaller than every element of $Q$. The joins $\mathbb N\star\mathbf1$ and $\mathbf1\star\mathbb N$ are different: the first one has a greatest element, and the second one is isomorphic to $\mathbb N$. So $\mathcal C\star\mathcal D$ and $\mathcal D\star\mathcal C$ need not be equivalent.
1. Let $D\{a,b\}$ be the category with two objects and only identity morphisms. Then $\mathbf1\star D\{a,b\}$ is the shape of the diagrams $a\leftarrow\bullet\to b$, whose colimits are pushouts, and $\mathbf1\star D\{a,b\}\star\mathbf1$ is the shape of the commutative squares. By {prf:ref}`prop-joins-and-cones` a commutative square is a pushout square if and only if it is a left Kan extension of its restriction to $\mathbf1\star D\{a,b\}$.
1. Let $G$ be a group, regarded as a category $BG$ with one object. A functor $(BG)^{\triangleright}\to\mathbf{Set}$ is a set $X$ with an action of $G$ and with a map from $X$ to a set that is constant on the orbits. It is a left Kan extension of its restriction to $BG$ if and only if this map induces a bijection from the set of orbits. The inclusion $BG\to(BG)^{\triangleright}$ is initial, and it is not final.

:::

% history

Lurie defines the join of two categories as a preparation for the join of simplicial sets, which is compatible with the nerve, and he describes slice categories by functors on a join (Sections 1.2.8 and 1.2.9 of {cite}`Lurie2009`). In the same place he attributes to Joyal the theorem that the join of two quasicategories is a quasicategory and the definition of slices of quasicategories by joins (Proposition 1.2.8.3 and Section 1.2.9 of {cite}`Lurie2009`). The proofs on this page use only the definition of the join.

% formalisation-note

In Mathlib, joins of categories are by Robin Carlier in the folder `Mathlib/CategoryTheory/Join`. The file `Mathlib/CategoryTheory/Join/Basic.lean` contains the definition, the functors and natural transformations on a join, and the functoriality, and three other files contain the pseudofunctors, the opposite categories, and the final and initial inclusions. The categories with an added terminal or initial object are defined separately, by Joseph Tooby-Smith and Adam Topaz in `Mathlib/CategoryTheory/WithTerminal/Basic.lean`. Mathlib states only that the inclusion of $\mathcal D$ is final if $\mathcal D$ is connected, and that the inclusion of $\mathcal C$ is initial if $\mathcal C$ is connected. The links do not cover
{prf:ref}`prop-functors-into-a-join`, {prf:ref}`prop-functoriality-of-joins`(2) except for one implication of its last sentence, the first two isomorphisms in its part (3), {prf:ref}`prop-joins-and-cones`(2), {prf:ref}`prop-nerve-of-a-join`, and {prf:ref}`ex-joins-of-categories`.
