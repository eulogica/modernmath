(sec-homotopy-category-model-category)=
# The homotopy category of a model category

The homotopy category of a model category is obtained by inverting the weak equivalences. It is equivalent to the category whose objects are those that are both cofibrant and fibrant and whose morphisms are the homotopy classes of morphisms, so its morphisms can be computed without paths of formal inverses.

For example, if the weak equivalences are the isomorphisms, then the homotopy category is the category itself. If every morphism is a weak equivalence, then all objects become isomorphic in the homotopy category, and there is exactly one morphism between any two of them.

This page contains the following statements.

* {prf:ref}`def-homotopy-category-model` introduces the homotopy category.
* {prf:ref}`prop-homotopic-morphisms-localisation` shows that homotopic morphisms have the same image in it.
* {prf:ref}`def-bifibrant-homotopy-category` introduces the category of homotopy classes of morphisms between bifibrant objects, and {prf:ref}`thm-bifibrant-localisation` shows that it is a localisation.
* {prf:ref}`thm-homotopy-category-replacements` compares the homotopy category with those of the cofibrant, the fibrant, and the bifibrant objects.
* {prf:ref}`thm-homotopy-category-morphisms` describes the morphisms from a cofibrant object to a fibrant object, and {prf:ref}`cor-homotopy-category-locally-small` shows that the homotopy category of a locally small model category is locally small.
* {prf:ref}`thm-weak-equivalences-saturated` shows that a morphism is a weak equivalence if and only if it becomes an isomorphism.

We work in a model category $\mathcal C$, and we write composites from right to left. A functor *inverts* a class of morphisms if it takes the elements of the class to isomorphisms. The full subcategories $\mathcal C_{\mathrm c}$, $\mathcal C_{\mathrm f}$, and $\mathcal C_{\mathrm{cf}}$ on the cofibrant, the fibrant, and the bifibrant objects are those of {prf:ref}`def-cofibrant-fibrant-object`. A morphism in one of them is a weak equivalence if it is one in $\mathcal C$. The relations $\sim_\ell$ and $\sim_r$ of left and right homotopy are those of {prf:ref}`def-homotopy-model-category`. For morphisms from a cofibrant object $A$ to a fibrant object $X$ they coincide by {prf:ref}`prop-left-right-homotopy`. In this case we write $\sim$ for both, $\pi(A,X)$ for the set of the homotopy classes, and $[f]$ for the class of $f$.

## Definition and homotopic morphisms

:::{prf:definition} Homotopy category of a model category
:label: def-homotopy-category-model

Let $\mathcal A$ be one of the categories $\mathcal C$, $\mathcal C_{\mathrm c}$, $\mathcal C_{\mathrm f}$, and $\mathcal C_{\mathrm{cf}}$ for a model category $\mathcal C$. The *homotopy category* of $\mathcal A$ is the localisation $\gamma_{\mathcal A}\colon\mathcal A\to\operatorname{Ho}(\mathcal A)$ of $\mathcal A$ at the weak equivalences that is given by {prf:ref}`thm-existence-of-categorical-localisation`. We write $\gamma$ for $\gamma_{\mathcal C}$.
:::

So every functor $F\colon\mathcal A\to\mathcal E$ that inverts the weak equivalences is $\overline F\gamma_{\mathcal A}$ for a unique functor $\overline F\colon\operatorname{Ho}(\mathcal A)\to\mathcal E$. By {prf:ref}`prop-equivalence-of-categorical-localisations`, any other localisation of $\mathcal A$ at the weak equivalences is equivalent to $\operatorname{Ho}(\mathcal A)$.

:::{prf:proposition} Homotopic morphisms in the homotopy category
:label: prop-homotopic-morphisms-localisation

Let $\mathcal A$ be one of the categories $\mathcal C$, $\mathcal C_{\mathrm c}$, $\mathcal C_{\mathrm f}$, and $\mathcal C_{\mathrm{cf}}$, and let $F\colon\mathcal A\to\mathcal E$ be a functor that inverts the weak equivalences of $\mathcal A$. If $f$ and $g$ are morphisms $A\to X$ of $\mathcal A$ with $f\sim_\ell g$ or $f\sim_rg$, then $F(f)=F(g)$.
:::

:::{prf:proof}
Let $f\sim_\ell g$. We claim that there is a left homotopy $h\colon I\to X$ from $f$ to $g$ on a cylinder object $(I,i_0,i_1,\pi)$ for $A$ such that $I$ is an object of $\mathcal A$. There is nothing to prove for $\mathcal A=\mathcal C$. If $\mathcal A=\mathcal C_{\mathrm c}$, then we take a good cylinder object, by {prf:ref}`prop-homotopy-relations`(1), and $I$ is cofibrant by {prf:ref}`prop-cylinder-objects`(2). In the other two cases $X$ is fibrant, so we can take a very good cylinder object. Then $I$ is fibrant, because $A$ is fibrant, and $I$ is cofibrant too if $A$ is.

The morphism $F(\pi)$ is an isomorphism, and $F(\pi)F(i_0)=1=F(\pi)F(i_1)$. Hence $F(i_0)=F(i_1)$, and $F(f)=F(h)F(i_0)=F(h)F(i_1)=F(g)$. The statement for $f\sim_rg$ is dual ({prf:ref}`prop-opposite-model-category`).
:::

## Bifibrant objects

:::{prf:definition} Category of homotopy classes of bifibrant objects
:label: def-bifibrant-homotopy-category

Let $\mathcal C$ be a model category. The category $\pi\mathcal C_{\mathrm{cf}}$ has the bifibrant objects of $\mathcal C$ as its objects and the homotopy classes in $\pi(X,Y)$ as its morphisms from $X$ to $Y$. The composite is given by $[g][f]=[gf]$. This is well defined, since homotopy is an equivalence relation that is compatible with composition on both sides by {prf:ref}`prop-homotopy-relations`(2) and (3) and {prf:ref}`prop-left-right-homotopy`(3). The *quotient functor* $P\colon\mathcal C_{\mathrm{cf}}\to\pi\mathcal C_{\mathrm{cf}}$ is the identity on objects, and it takes $f$ to $[f]$.
:::

A morphism between bifibrant objects is a homotopy equivalence if and only if its class is an isomorphism of $\pi\mathcal C_{\mathrm{cf}}$.

:::{prf:theorem} Localisation of the category of bifibrant objects
:label: thm-bifibrant-localisation

Let $\mathcal C$ be a model category. The quotient functor $P\colon\mathcal C_{\mathrm{cf}}\to\pi\mathcal C_{\mathrm{cf}}$ inverts the weak equivalences. Every functor $F\colon\mathcal C_{\mathrm{cf}}\to\mathcal E$ that inverts the weak equivalences is equal to $\overline FP$ for a unique functor $\overline F\colon\pi\mathcal C_{\mathrm{cf}}\to\mathcal E$. In particular, $P$ is a localisation of $\mathcal C_{\mathrm{cf}}$ at the weak equivalences.
:::

:::{prf:proof}
A weak equivalence between bifibrant objects is a homotopy equivalence by {prf:ref}`thm-whitehead-model-categories`, so its class is an isomorphism. Let $F$ be a functor that inverts the weak equivalences. Homotopic morphisms have the same image under $F$ by {prf:ref}`prop-homotopic-morphisms-localisation`. So we can put $\overline F(X)=F(X)$ and $\overline F([f])=F(f)$. This is a functor with $\overline FP=F$, and it is the only one, since $P$ is bijective on objects and surjective on morphisms.

Let $Q\colon\mathcal C_{\mathrm{cf}}\to\operatorname{Ho}(\mathcal C_{\mathrm{cf}})$ be the localisation of {prf:ref}`thm-existence-of-categorical-localisation`. The universal properties give functors $\overline P\colon\operatorname{Ho}(\mathcal C_{\mathrm{cf}})\to\pi\mathcal C_{\mathrm{cf}}$ and $\overline Q$ in the other direction with $\overline PQ=P$ and $\overline QP=Q$. Then $\overline P\,\overline QP=P$ and $\overline Q\,\overline PQ=Q$, so $\overline P$ and $\overline Q$ are inverse to each other by the uniqueness statements. Since $\overline P$ is the evaluation functor of {prf:ref}`def-categorical-localisation`, $P$ is a localisation.
:::

:::{prf:theorem} Homotopy categories of cofibrant and fibrant objects
:label: thm-homotopy-category-replacements

Let $\mathcal C$ be a model category. The inclusion functors $\mathcal C_{\mathrm{cf}}\to\mathcal C_{\mathrm c}\to\mathcal C$ and $\mathcal C_{\mathrm{cf}}\to\mathcal C_{\mathrm f}\to\mathcal C$ induce equivalences of categories

$$
\operatorname{Ho}(\mathcal C_{\mathrm{cf}})\to\operatorname{Ho}(\mathcal C_{\mathrm c})\to\operatorname{Ho}(\mathcal C)
\qquad\text{and}\qquad
\operatorname{Ho}(\mathcal C_{\mathrm{cf}})\to\operatorname{Ho}(\mathcal C_{\mathrm f})\to\operatorname{Ho}(\mathcal C).
$$

Consequently, the functor $\pi\mathcal C_{\mathrm{cf}}\to\operatorname{Ho}(\mathcal C)$ that takes $X$ to $\gamma(X)$ and $[f]$ to $\gamma(f)$ is an equivalence of categories.
:::

:::{prf:proof}
By duality ({prf:ref}`prop-opposite-model-category`) it suffices to consider the inclusion $\iota\colon\mathcal A\to\mathcal B$ in the two cases $\mathcal C_{\mathrm c}\subseteq\mathcal C$ and $\mathcal C_{\mathrm{cf}}\subseteq\mathcal C_{\mathrm f}$. Let $J\colon\operatorname{Ho}(\mathcal A)\to\operatorname{Ho}(\mathcal B)$ be the functor with $J\gamma_{\mathcal A}=\gamma_{\mathcal B}\iota$.

For every object $X$ of $\mathcal B$ we choose a cofibrant replacement $p_X\colon X'\to X$. By {prf:ref}`prop-cofibrant-fibrant-objects`(3) the object $X'$ belongs to $\mathcal A$. For every morphism $f\colon X\to Y$ of $\mathcal B$ there is a morphism $f'\colon X'\to Y'$ with $p_Yf'=fp_X$, by part (4) of the same proposition. Let $f''$ be another one. Since $p_Yf'=p_Yf''$, we have $f'\sim_\ell f''$ by {prf:ref}`prop-weak-equivalences-homotopy-classes`(1) and {prf:ref}`prop-homotopy-relations`(3). Hence $\gamma_{\mathcal A}(f')=\gamma_{\mathcal A}(f'')$ by {prf:ref}`prop-homotopic-morphisms-localisation`. So $\gamma_{\mathcal A}(f')$ depends only on $f$. If $g\colon Y\to Z$ is another morphism of $\mathcal B$, then $g'f'$ is a possible choice for $(gf)'$, and $1_{X'}$ is a possible choice for $(1_X)'$. Therefore $X\mapsto X'$ and $f\mapsto\gamma_{\mathcal A}(f')$ define a functor $R\colon\mathcal B\to\operatorname{Ho}(\mathcal A)$. It inverts the weak equivalences, since $f'$ is a weak equivalence if $f$ is one. So $R=\overline R\gamma_{\mathcal B}$ for a functor $\overline R\colon\operatorname{Ho}(\mathcal B)\to\operatorname{Ho}(\mathcal A)$.

The isomorphisms $\gamma_{\mathcal B}(p_X)$ form a natural isomorphism $J\overline R\gamma_{\mathcal B}\cong\gamma_{\mathcal B}$, because $p_Yf'=fp_X$. For $X$ in $\mathcal A$ the morphism $p_X$ belongs to $\mathcal A$, and the isomorphisms $\gamma_{\mathcal A}(p_X)$ form a natural isomorphism $\overline RJ\gamma_{\mathcal A}=R\iota\cong\gamma_{\mathcal A}$ for the same reason. By {prf:ref}`thm-categorical-localisation-universal-property` they are induced by natural isomorphisms $J\overline R\cong1$ and $\overline RJ\cong1$. So $J$ is an equivalence.

For the last statement, the functor $\overline Q\colon\pi\mathcal C_{\mathrm{cf}}\to\operatorname{Ho}(\mathcal C_{\mathrm{cf}})$ that takes $[f]$ to $\gamma_{\mathcal C_{\mathrm{cf}}}(f)$ is an isomorphism of categories, as the proof of {prf:ref}`thm-bifibrant-localisation` shows. The functor in question is the composite of $\overline Q$ and the equivalence $\operatorname{Ho}(\mathcal C_{\mathrm{cf}})\to\operatorname{Ho}(\mathcal C)$.
:::

## Morphisms in the homotopy category

:::{prf:theorem} Morphisms in the homotopy category of a model category
:label: thm-homotopy-category-morphisms

Let $A$ be a cofibrant object and $X$ a fibrant object of a model category $\mathcal C$. The map

$$
\pi(A,X)\to\operatorname{Ho}(\mathcal C)(\gamma(A),\gamma(X)),\qquad[f]\mapsto\gamma(f),
$$

is well defined and bijective. So every morphism $\gamma(A)\to\gamma(X)$ is $\gamma(f)$ for a morphism $f\colon A\to X$, and $\gamma(f)=\gamma(g)$ if and only if $f\sim g$.
:::

:::{prf:proof}
The map is well defined by {prf:ref}`prop-homotopic-morphisms-localisation`. If $A$ and $X$ are bifibrant, then it is bijective, because the equivalence $\pi\mathcal C_{\mathrm{cf}}\to\operatorname{Ho}(\mathcal C)$ of {prf:ref}`thm-homotopy-category-replacements` is fully faithful ({prf:ref}`thm-equivalence-criterion`).

In general let $j\colon A\to A'$ be a fibrant replacement and $p\colon X'\to X$ a cofibrant replacement. By {prf:ref}`prop-cofibrant-fibrant-objects`(3) the objects $A'$ and $X'$ are bifibrant. In the commutative diagram

$$
\begin{array}{ccc}
\pi(A',X')&\longrightarrow&\operatorname{Ho}(\mathcal C)(\gamma(A'),\gamma(X'))\\
\downarrow&&\downarrow\\
\pi(A,X)&\longrightarrow&\operatorname{Ho}(\mathcal C)(\gamma(A),\gamma(X))
\end{array}
$$

the left map takes $[k]$ to $[pkj]$ and the right map takes $u$ to $\gamma(p)u\gamma(j)$. The right map is bijective, since $\gamma(p)$ and $\gamma(j)$ are isomorphisms. The left map is the composite of $p_*\colon\pi(A',X')\to\pi(A',X)$ and $j^*\colon\pi(A',X)\to\pi(A,X)$, which are bijective by {prf:ref}`prop-weak-equivalences-homotopy-classes`. Here left and right homotopy classes agree by {prf:ref}`prop-left-right-homotopy`(3), since $A$ and $A'$ are cofibrant and $X$ and $X'$ are fibrant. The upper map is bijective by the first case, and so is the lower one.
:::

:::{prf:corollary} Size of the homotopy category
:label: cor-homotopy-category-locally-small

Let $X$ and $Y$ be objects of a model category $\mathcal C$, let $X'\to X$ be a cofibrant replacement, and let $Y\to Y'$ be a fibrant replacement. Then there is a bijection

$$
\operatorname{Ho}(\mathcal C)(\gamma(X),\gamma(Y))\cong\pi(X',Y').
$$

In particular, if the morphisms between any two objects of $\mathcal C$ form a set, then the same is true for $\operatorname{Ho}(\mathcal C)$.
:::

:::{prf:proof}
The morphisms $\gamma(X')\to\gamma(X)$ and $\gamma(Y)\to\gamma(Y')$ are isomorphisms. So the left side is in bijection with $\operatorname{Ho}(\mathcal C)(\gamma(X'),\gamma(Y'))$, which is in bijection with $\pi(X',Y')$ by {prf:ref}`thm-homotopy-category-morphisms`. The set $\pi(X',Y')$ is a quotient of $\mathcal C(X',Y')$.
:::

:::{prf:theorem} Saturation of the weak equivalences
:label: thm-weak-equivalences-saturated

A morphism $f$ of a model category is a weak equivalence if and only if $\gamma(f)$ is an isomorphism in the homotopy category.
:::

:::{prf:proof}
Let $f\colon X\to Y$ be a morphism. By {prf:ref}`prop-cofibrant-fibrant-objects` there are cofibrant replacements $X'\to X$ and $Y'\to Y$ and a morphism $f'\colon X'\to Y'$ over $f$. There are also fibrant replacements $X'\to X''$ and $Y'\to Y''$ and a morphism $f''\colon X''\to Y''$ under $f'$. The objects $X''$ and $Y''$ are bifibrant, and $f$ is a weak equivalence if and only if $f''$ is one. The two commutative squares and the isomorphisms that $\gamma$ assigns to the replacements show that $\gamma(f)$ is an isomorphism if and only if $\gamma(f'')$ is one.

By {prf:ref}`thm-homotopy-category-replacements` the functor $\pi\mathcal C_{\mathrm{cf}}\to\operatorname{Ho}(\mathcal C)$ is an equivalence. It is fully faithful ({prf:ref}`thm-equivalence-criterion`), so $\gamma(f'')$ is an isomorphism if and only if $[f'']$ is one. This means that $f''$ is a homotopy equivalence. By {prf:ref}`thm-whitehead-model-categories` it is equivalent that $f''$ is a weak equivalence.
:::

% history

Quillen introduced the homotopy category of a model category in 1967 as the localisation at the
weak equivalences. A theorem in the same section states that the localisations of a model category
and of its full subcategories of cofibrant and of fibrant objects exist, and that the homotopy
category is equivalent to the category of homotopy classes of morphisms between objects that are
cofibrant and fibrant (Section I.1, Theorem 1 of {cite}`Quillen1967`). That the weak equivalences
are the morphisms that become isomorphisms is proved there for closed model categories (Section
I.5, Proposition 1 of {cite}`Quillen1967`).

Goerss and Jardine construct the homotopy category by replacing every object by one that is
fibrant and cofibrant (Section II.1, pp. 74–75 of {cite}`GoerssJardine2009`). Hovey collects the
results in one theorem, which is called there the fundamental theorem about model categories
(Theorem 1.2.10 of {cite}`Hovey1999`). Cisinski points out that the comparison with the cofibrant
objects is immediate if the factorisations are functorial, and refers to Quillen for the general
case (Theorem 2.2.15 of {cite}`Cisinski2019`).

% formalisation-note

In Mathlib, the homotopy category of a model category is treated in the folder `AlgebraicTopology/ModelCategory` by Joël Riou, in the files `CofibrantObjectHomotopy.lean`, `FibrantObjectHomotopy.lean`, `BifibrantObjectHomotopy.lean`, and `FundamentalLemma.lean`. The statements there are about an arbitrary localisation at the weak equivalences. For the cofibrant objects Mathlib also has the quotient category by the right homotopy relation, together with an adjunction to the category of homotopy classes of bifibrant objects, and for the fibrant objects it has the quotient category by the left homotopy relation. The saturation of the weak equivalences is not formalised in Mathlib.
