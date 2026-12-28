(sec-reedy-categories)=
# Reedy categories

A Reedy category is a category whose objects have degrees, with two classes of morphisms: apart from the identities, the morphisms of the first class lower the degree, and those of the second class raise it. Every morphism is, in exactly one way, a morphism of the first class followed by a morphism of the second class, and this makes it possible to argue by induction on the degree about diagrams that are indexed by such a category.

For example, consider the category of the finite ordered sets $[n]=\{0<1<\dots<n\}$ and the nondecreasing maps, with $n$ as the degree of $[n]$. Every nondecreasing map is a surjective one onto its image, followed by the inclusion of the image. So the simplex category is a Reedy category, in which the first class consists of the surjective maps and the second class of the injective maps.

This page contains the following statements.

* {prf:ref}`def-reedy-category` introduces Reedy categories and the degree of a morphism.
* {prf:ref}`prop-reedy-factorisation-minimal` characterises the factorisation by the minimality of a degree.
* {prf:ref}`prop-reedy-isomorphisms` shows that the isomorphisms of a Reedy category are identities.
* {prf:ref}`prop-reedy-opposite-product` treats opposite categories and products.
* {prf:ref}`prop-simplex-category-reedy` shows that the simplex category is a Reedy category.

We write composites from right to left.

:::{prf:definition} Reedy category
:label: def-reedy-category

Let $\mathcal R$ be a small category. A *Reedy structure* on $\mathcal R$ consists of a map $\deg$ from the set of objects of $\mathcal R$ to a well-ordered set, and of two classes $\mathcal R_-$ and $\mathcal R_+$ of morphisms that contain all identities and are closed under composition, such that the following conditions hold.

1. If $f\colon x\to y$ is a morphism in $\mathcal R_-$ that is not an identity, then $\deg y<\deg x$. If $f\colon x\to y$ is a morphism in $\mathcal R_+$ that is not an identity, then $\deg x<\deg y$.
1. For every morphism $f\colon x\to y$ there are a unique object $z$ and unique morphisms $e\colon x\to z$ in $\mathcal R_-$ and $m\colon z\to y$ in $\mathcal R_+$ with $f=me$.

A *Reedy category* is a small category with a Reedy structure. The factorisation $f=me$ is the *Reedy factorisation* of $f$, and the *degree* of $f$ is $\deg f=\deg z$.
:::

The Reedy factorisation of the identity of an object $x$ is $1_x=1_x1_x$, so the degree of $1_x$ is $\deg x$. More generally, a morphism $f\colon x\to y$ in $\mathcal R_-$ has the Reedy factorisation $f=1_yf$ and the degree $\deg y$, and a morphism $f\colon x\to y$ in $\mathcal R_+$ has the Reedy factorisation $f=f1_x$ and the degree $\deg x$.

:::{prf:proposition} Minimality of the Reedy factorisation
:label: prop-reedy-factorisation-minimal

Let $f\colon x\to y$ be a morphism of a Reedy category $\mathcal R$.

1. If $f=ba$ with morphisms $a\colon x\to w$ and $b\colon w\to y$, then $\deg f\leq\deg w$. Equality holds if and only if $f=ba$ is the Reedy factorisation of $f$.
1. We have $\deg f\leq\deg x$ and $\deg f\leq\deg y$. The morphism $f$ belongs to $\mathcal R_-$ if and only if $\deg f=\deg y$, and it belongs to $\mathcal R_+$ if and only if $\deg f=\deg x$.
1. If $g\colon y\to y'$ is a morphism, then $\deg(gf)\leq\deg f$ and $\deg(gf)\leq\deg g$.

:::

:::{prf:proof}
(1) Let $a=a_+a_-$ and $b=b_+b_-$ be the Reedy factorisations, through objects $u$ and $v$, and let $b_-a_+=c_+c_-$ be the Reedy factorisation of $b_-a_+\colon u\to v$, through an object $t$. Then

$$
f=(b_+c_+)(c_-a_-),
$$

where $c_-a_-\colon x\to t$ belongs to $\mathcal R_-$ and $b_+c_+\colon t\to y$ belongs to $\mathcal R_+$. So this is the Reedy factorisation of $f$, and $\deg f=\deg t$. Since $c_-\colon u\to t$ belongs to $\mathcal R_-$ and $a_+\colon u\to w$ belongs to $\mathcal R_+$, we have $\deg t\leq\deg u\leq\deg w$. Since $c_+\colon t\to v$ belongs to $\mathcal R_+$ and $b_-\colon w\to v$ belongs to $\mathcal R_-$, we also have $\deg t\leq\deg v\leq\deg w$.

Suppose that $\deg t=\deg w$. Then $\deg u=\deg w=\deg v$, so $a_+$ and $b_-$ are identities. Hence $a=a_-$ belongs to $\mathcal R_-$ and $b=b_+$ belongs to $\mathcal R_+$, and $f=ba$ is the Reedy factorisation. Conversely, if $f=ba$ is the Reedy factorisation, then $\deg f=\deg w$ by definition.

(2) We apply (1) to $f=f1_x$ and to $f=1_yf$. This gives the two inequalities. Moreover $\deg f=\deg y$ if and only if $f=1_yf$ is the Reedy factorisation, that is, if and only if $f$ belongs to $\mathcal R_-$. In the same way $\deg f=\deg x$ if and only if $f$ belongs to $\mathcal R_+$.

(3) Let $f=me$ be the Reedy factorisation, through an object $z$. Then $gf=(gm)e$ factors through $z$, so $\deg(gf)\leq\deg z=\deg f$ by (1). The other inequality follows in the same way from the Reedy factorisation of $g$.
:::

:::{prf:proposition} Isomorphisms in a Reedy category
:label: prop-reedy-isomorphisms

A morphism of a Reedy category that belongs to both $\mathcal R_-$ and $\mathcal R_+$ is an identity. Every isomorphism of a Reedy category is an identity. In particular, isomorphic objects are equal.
:::

:::{prf:proof}
If $f\colon x\to y$ is in both classes and is not an identity, then $\deg y<\deg x$ and $\deg x<\deg y$, which is impossible.

Let $f\colon x\to y$ be an isomorphism with inverse $g$. By {prf:ref}`prop-reedy-factorisation-minimal`(3) we have $\deg x=\deg(gf)\leq\deg f$ and $\deg y=\deg(fg)\leq\deg f$. By part (2) of the same proposition $\deg f\leq\deg x$ and $\deg f\leq\deg y$. So $\deg f=\deg x=\deg y$, and $f$ belongs to $\mathcal R_-$ and to $\mathcal R_+$. Hence it is an identity.
:::

:::{prf:proposition} Opposites and products of Reedy categories
:label: prop-reedy-opposite-product

1. If $\mathcal R$ is a Reedy category, then $\mathcal R^{\mathrm{op}}$ is a Reedy category with the same degrees of objects, with $(\mathcal R^{\mathrm{op}})_-=(\mathcal R_+)^{\mathrm{op}}$, and with $(\mathcal R^{\mathrm{op}})_+=(\mathcal R_-)^{\mathrm{op}}$.
1. If $\mathcal R$ and $\mathcal S$ are Reedy categories whose degrees are natural numbers, then $\mathcal R\times\mathcal S$ is a Reedy category with $\deg(x,y)=\deg x+\deg y$, in which a morphism $(f,g)$ belongs to $(\mathcal R\times\mathcal S)_-$ if $f\in\mathcal R_-$ and $g\in\mathcal S_-$, and it belongs to $(\mathcal R\times\mathcal S)_+$ if $f\in\mathcal R_+$ and $g\in\mathcal S_+$.

:::

:::{prf:proof}
(1) A morphism from $x$ to $y$ in $\mathcal R_+$ is a morphism from $y$ to $x$ in $\mathcal R^{\mathrm{op}}$. So the first condition for $\mathcal R^{\mathrm{op}}$ is the one for $\mathcal R$. A factorisation $f=me$ in $\mathcal R$ is a factorisation $f=em$ in $\mathcal R^{\mathrm{op}}$, so the second condition holds too.

(2) Both classes contain the identities and are closed under composition. If $(f,g)$ belongs to $(\mathcal R\times\mathcal S)_-$, then neither $f$ nor $g$ raises the degree. If moreover $(f,g)$ is not an identity, then $f$ or $g$ is not an identity, so it lowers the degree strictly, and so does $(f,g)$. The argument for the other class is the same. A factorisation of $(f,g)$ as in the second condition consists of one of $f$ and one of $g$. So it exists and is unique.
:::

:::{prf:proposition} The simplex category as a Reedy category
:label: prop-simplex-category-reedy

The simplex category $\Delta$ is a Reedy category with $\deg[n]=n$, in which $\Delta_-$ is the class of the surjective maps and $\Delta_+$ is the class of the injective maps. The degree of a nondecreasing map with $k+1$ values is $k$.
:::

:::{prf:proof}
The identities are bijective, and both classes are closed under composition. Let $f\colon[n]\to[m]$ be a nondecreasing map. If it is surjective, then $m\leq n$. If it is injective, then $n\leq m$. If $n=m$ and $f$ is injective or surjective, then it is a bijective nondecreasing map, so it is the identity. This proves the first condition. The second one is {prf:ref}`prop-simplex-category-image-factorisation`. If $f$ has $k+1$ values, then its image is isomorphic to $[k]$ as an ordered set, so the factorisation goes through $[k]$.
:::

By {prf:ref}`prop-reedy-opposite-product` the opposite category $\Delta^{\mathrm{op}}$, which indexes the simplicial objects, is a Reedy category too, and so is the product $\Delta\times\Delta$.

% history

Riehl and Verity say that Reedy was the first to use such a structure on certain small categories
in order to prove results on the homotopy theory of diagrams, and that the definition is due to
Daniel Kan (Section C.4 of {cite}`RiehlVerity2022`). In the manuscript in question Reedy
constructs a model structure on the category of the simplicial objects of a model category
(Theorem A of {cite}`Reedy1974`). Hovey takes the definition from an unfinished book by Dwyer,
Hirschhorn, and Kan, and uses it to construct a model structure on the category of diagrams that
are indexed by a Reedy category and have values in a model category (Definition 5.2.1 and Theorem
5.2.5 of {cite}`Hovey1999`). Riehl gives an introduction to these model structures (Chapter 14 of
{cite}`Riehl2014`). The degrees are elements of an ordinal in the definition of Hovey and
non-negative integers in that of Riehl.

The minimality of the factorisation is a lemma in the book of Riehl and Verity, who prove it
together with the connectedness of a category of factorisations (Lemma C.4.7 of
{cite}`RiehlVerity2022`). Riehl remarks that the definition is not invariant under equivalences of
categories, in contrast to the generalised Reedy categories of Berger and Moerdijk (Remark 14.2.2
of {cite}`Riehl2014`).

% formalisation-note

In Mathlib, Reedy structures are treated in the folder `AlgebraicTopology/Reedy` by Joël Riou, Nima Rasekh, and Aras Ergus. The Reedy structure on the simplex category is by Joël Riou and Julian Kuelshammer. The definition there does not require the category to be small. The Reedy model structure on a category of diagrams is listed as future work in the file `Basic.lean`, and products of Reedy categories are not treated there.
