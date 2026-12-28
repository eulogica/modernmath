(sec-quasicategories)=
# Quasicategories

A quasicategory is a simplicial set in which every inner horn can be extended to a simplex. It behaves like a category whose composition is defined only up to homotopy: the vertices are the objects, the edges are the morphisms, and the simplices of dimension two show which edges are composites of two others.

For example, the nerve of a small category is a quasicategory, in which two composable morphisms have exactly one composite. The singular simplicial set of a topological space is a quasicategory as well. There the morphisms are the paths, and a composite of two paths is any path that is homotopic to their concatenation relative to the end points.

This page contains the following statements.

* {prf:ref}`def-quasicategory` introduces quasicategories, and {prf:ref}`prop-quasicategory-properties` gives their elementary properties.
* {prf:ref}`thm-nerve-inner-horns` characterises the nerves of categories as the simplicial sets in which the extensions exist and are unique.
* {prf:ref}`def-quasicategory-isomorphism` introduces the isomorphisms in a quasicategory, and {prf:ref}`prop-quasicategory-isomorphisms` describes them by simplices of dimension two.
* {prf:ref}`def-walking-isomorphism` and {prf:ref}`prop-walking-isomorphism` treat the category with one isomorphism between two objects, and its nerve.

We use the notation of {prf:ref}`def-simplicial-set`. An *inner horn* is a horn $\Lambda_k[n]$ with $0<k<n$, so that $n\geq2$. An edge $e$ of a simplicial set leads from the vertex $d_1e$ to the vertex $d_0e$. For an edge $e$ of $X$ we write $[e]$ for the morphism of the homotopy category $hX$ that it represents ({prf:ref}`def-homotopy-category-simplicial-set`).

## Quasicategories

:::{prf:definition} Quasicategory
:label: def-quasicategory

A *quasicategory* is a simplicial set $X$ such that for all integers $0<k<n$ every simplicial map $\Lambda_k[n]\to X$ has an extension $\Delta[n]\to X$. The vertices of $X$ are called its *objects*, and its edges are called its *morphisms*. Let $e$ be a morphism from $x$ to $y$ and $e'$ a morphism from $y$ to $z$. A morphism $c$ from $x$ to $z$ is a *composite* of $e$ and $e'$ if there is $w\in X_2$ with $d_2w=e$, $d_0w=e'$, and $d_1w=c$.
:::

By {prf:ref}`thm-boundary-horn-maps` the simplicial maps $\Lambda_1[2]\to X$ correspond to the pairs of edges $e$ and $e'$ with $d_0e=d_1e'$. So any two composable morphisms of a quasicategory have a composite. Quasicategories satisfy the assumption of {prf:ref}`prop-homotopic-edges` and {prf:ref}`thm-homotopy-category-inner-horns`. Therefore the morphisms of $hX$ are the homotopy classes $[e]$ of the edges $e$, and an edge $c$ from $x$ to $z$ is a composite of $e$ and $e'$ if and only if $[c]=[e']\circ[e]$. In particular, any two composites of $e$ and $e'$ are homotopic.

:::{prf:proposition} Elementary properties of quasicategories
:label: prop-quasicategory-properties

1. A simplicial set $X$ is a quasicategory if and only if the following holds for all integers $0<k<n$. If $(x_j)_{j\neq k}$ is a family of $(n-1)$-simplices of $X$, indexed by the elements $j\neq k$ of $[n]$, such that $d_ix_j=d_{j-1}x_i$ for all $i<j$ in $[n]\setminus\{k\}$, then there is $x\in X_n$ with $d_jx=x_j$ for all $j\neq k$.
1. Every Kan complex is a quasicategory. In particular the singular simplicial set $\operatorname{Sing}T$ of a topological space $T$ is a quasicategory.
1. A simplicial set $X$ is a quasicategory if and only if $X^{\mathrm{op}}$ is a quasicategory.
1. Products and coproducts of quasicategories are quasicategories, and so are small filtered colimits of quasicategories in $\mathbf{sSet}$.

:::

:::{prf:proof}
(1) This is {prf:ref}`thm-boundary-horn-maps`, applied to the horn $\Lambda_k[n]$.

(2) The first statement is clear from the definitions, and the second one follows from {prf:ref}`prop-singular-kan`.

(3) By {prf:ref}`prop-opposite-standard-simplices` the simplicial maps $\Lambda_k[n]\to X^{\mathrm{op}}$ and their extensions to $\Delta[n]$ correspond to the simplicial maps $\Lambda_{n-k}[n]\to X$ and their extensions to $\Delta[n]$. We have $0<k<n$ if and only if $0<n-k<n$.

(4) Let $0<k<n$. A simplicial map from $\Lambda_k[n]$ to a product is given by its components, and extensions of the components give an extension of the map.

By {prf:ref}`prop-boundary-union-of-facets`(1) the horn $\Lambda_k[n]$ contains the face of $\Delta[n]$ that is spanned by a nonempty subset $S$ of $[n]$ if $S\cup\{k\}\neq[n]$. In particular it contains all vertices, and it contains the edges from $i-1$ to $i$ for $1\leq i\leq n$. For $n=2$ this is clear since $k=1$, and for $n\geq3$ it holds because $\{i-1,i,k\}\neq[n]$. So $\Lambda_k[n]$ is connected. Let $X$ be the coproduct of quasicategories $X_t$ with $t$ in a set $T$. The composite of a simplicial map $\Lambda_k[n]\to X$ and the map from $X$ to the constant simplicial set with the value $T$ is constant by {prf:ref}`prop-simplicial-connected-components`(2). So the map $\Lambda_k[n]\to X$ has its values in one $X_t$, and it has an extension.

The horn $\Lambda_k[n]$ is a finite simplicial set by {prf:ref}`prop-finite-simplicial-sets`. By {prf:ref}`thm-finite-simplicial-sets-compact` every simplicial map from it to the colimit of a filtered diagram of simplicial sets $X_s$ factors through one of the $X_s$. If the $X_s$ are quasicategories, then this gives an extension.
:::

:::{prf:theorem} Nerves and unique extensions
:label: thm-nerve-inner-horns

A simplicial set $X$ is isomorphic to the nerve of a small category if and only if for all integers $0<k<n$ every simplicial map $\Lambda_k[n]\to X$ has exactly one extension $\Delta[n]\to X$. In particular, the nerve of every small category is a quasicategory.
:::

:::{prf:proof}
*Nerves.* Let $X=N\mathcal C$ and $0<k<n$, and let $g\colon\Lambda_k[n]\to N\mathcal C$ be a simplicial map. By {prf:ref}`prop-boundary-union-of-facets`(1) the horn $\Lambda_k[n]$ contains the face spanned by a nonempty set $S\subseteq[n]$ if and only if $S\cup\{k\}\neq[n]$. So it contains the spine $\operatorname{Sp}[n]$. This is clear for $n=2$, since then $k=1$, and for $n\geq3$ we have $\{i-1,i,k\}\neq[n]$. By {prf:ref}`thm-nerve-segal-condition` and {prf:ref}`prop-spine-maps` there is exactly one simplex $x\colon\Delta[n]\to N\mathcal C$ that agrees with $g$ on $\operatorname{Sp}[n]$. So $g$ has at most one extension. It remains to show that $x$ agrees with $g$ on $\Lambda_k[n]$. By {prf:ref}`prop-maps-to-nerve` it is enough to show that $x$ and $g$ have the same value on every edge of $\Lambda_k[n]$.

For $n=2$ all nondegenerate edges of $\Lambda_1[2]$ belong to the spine. Let $n\geq3$. Then $\Lambda_k[n]$ contains the edge from $i$ to $j$ for all $i<j$ in $[n]$. We use induction on $j-i$. The case $j-i=1$ is clear. Let $j-i\geq2$. We choose $l$ with $i<l<j$, and we choose $l=k$ if $i<k<j$. Then $\{i,j,l,k\}\neq[n]$. Indeed, if $k<i$, then $0$ is not in this set, and if $k>j$, then $n$ is not in it. In all other cases the set has three elements. So $\Lambda_k[n]$ contains the face spanned by $\{i,l,j\}$, and by {prf:ref}`prop-nerve-faces-degeneracies`(3) the value of $g$ on the edge from $i$ to $j$ is the composite in $\mathcal C$ of its values on the edges from $i$ to $l$ and from $l$ to $j$. The same is true for $x$, and the claim follows by induction.

*Unique extensions.* Let $X$ be a simplicial set such that all the extensions exist and are unique. For edges $a$ and $b$ of $X$ with $d_0a=d_1b$ let $w(a,b)$ be the unique $2$-simplex with $d_2w(a,b)=a$ and $d_0w(a,b)=b$, and let $b\circ a=d_1w(a,b)$. We show that the vertices and the edges of $X$ form a category $\mathcal C$ with this composition and the identities $s_0x$. For an edge $e$ from $x$ to $y$ the simplices $s_0e$ and $s_1e$ have the faces

$$
\begin{aligned}
d_2s_0e&=s_0x,&d_0s_0e&=e,&d_1s_0e&=e,\\
d_2s_1e&=e,&d_0s_1e&=s_0y,&d_1s_1e&=e.
\end{aligned}
$$

So $e\circ s_0x=e$ and $s_0y\circ e=e$. Let $e_1$, $e_2$, and $e_3$ be composable edges. The $2$-simplices

$$
x_0=w(e_2,e_3),\qquad x_2=w(e_1,e_3\circ e_2),\qquad x_3=w(e_1,e_2)
$$

satisfy $d_0x_2=e_3\circ e_2=d_1x_0$, $d_0x_3=e_2=d_2x_0$, and $d_2x_3=e_1=d_2x_2$. By {prf:ref}`thm-boundary-horn-maps` they define a simplicial map $\Lambda_1[3]\to X$, so there is $x\in X_3$ with $d_jx=x_j$ for $j\neq1$. Let $v=d_1x$. Then

$$
d_2v=d_1x_3=e_2\circ e_1,\qquad d_0v=d_0x_0=e_3,\qquad d_1v=d_1x_2=(e_3\circ e_2)\circ e_1.
$$

Therefore $v=w(e_2\circ e_1,e_3)$ and $e_3\circ(e_2\circ e_1)=(e_3\circ e_2)\circ e_1$.

By {prf:ref}`prop-maps-to-nerve` there is a simplicial map $u\colon X\to N\mathcal C$ that is the identity on vertices and edges. We show by induction on $n$ that $u$ is bijective on $n$-simplices. This is clear for $n\leq1$. Let $n\geq2$. In $X$ and in $N\mathcal C$ every simplicial map from $\Lambda_1[n]$ has exactly one extension to $\Delta[n]$. By {prf:ref}`thm-boundary-horn-maps` the $n$-simplices of both simplicial sets correspond, by their faces, to the families $(x_j)_{j\neq1}$ of $(n-1)$-simplices with $d_ix_j=d_{j-1}x_i$ for $i<j$ in $[n]\setminus\{1\}$. The map $u$ is bijective on simplices of the dimensions $n-1$ and $n-2$. So it gives a bijection between these families, and it is bijective on $n$-simplices.
:::

## Isomorphisms

:::{prf:definition} Isomorphisms in a quasicategory
:label: def-quasicategory-isomorphism

1. Let $e$ be an edge from $x$ to $y$ in a simplicial set $X$. *Inverse data* for $e$ consist of an edge $e'$ from $y$ to $x$ and of simplices $w,w'\in X_2$ with

   $$
     \begin{aligned}
     d_2w&=e,&d_0w&=e',&d_1w&=s_0x,\\
     d_2w'&=e',&d_0w'&=e,&d_1w'&=s_0y.
     \end{aligned}
   $$
1. A morphism $e$ of a quasicategory $X$ is an *isomorphism* if $[e]$ is an isomorphism of the category $hX$. Two objects of $X$ are *isomorphic* if there is an isomorphism from one to the other.

:::

So inverse data show that $s_0x$ is a composite of $e$ and $e'$ and that $s_0y$ is a composite of $e'$ and $e$. A simplicial map sends inverse data for $e$ to inverse data for the image of $e$. If $(e',w,w')$ are inverse data for $e$, then $(e,w',w)$ are inverse data for $e'$.

:::{prf:proposition} Properties of isomorphisms in a quasicategory
:label: prop-quasicategory-isomorphisms

Let $e$ be a morphism from $x$ to $y$ in a quasicategory $X$.

1. The following properties are equivalent.
   1. The morphism $e$ is an isomorphism.
   1. There are inverse data for $e$.
   1. There are $w,w'\in X_2$ with $d_2w=e$, $d_1w=s_0x$, $d_0w'=e$, and $d_1w'=s_0y$.
1. The degenerate edges of $X$ are isomorphisms. An edge that is homotopic to an isomorphism ({prf:ref}`prop-homotopic-edges`) is an isomorphism. If $c$ is a composite of $e$ and $e'$ and two of the morphisms $e$, $e'$, and $c$ are isomorphisms, then so is the third.
1. Let $f\colon X\to Y$ be a simplicial map to a quasicategory $Y$. If $e$ is an isomorphism, then so is $f(e)$.
1. If $X$ is a Kan complex, then every morphism of $X$ is an isomorphism. If $X$ is the nerve of a small category $\mathcal C$, then the isomorphisms of the quasicategory $X$ are the isomorphisms of $\mathcal C$.

:::

:::{prf:proof}
(1) Let $e$ be an isomorphism. By {prf:ref}`thm-homotopy-category-inner-horns`(1) the inverse of $[e]$ is of the form $[e']$ with an edge $e'$ from $y$ to $x$. The equalities $[e'][e]=1_x=[s_0x]$ and $[e][e']=1_y=[s_0y]$ and part (2) of the same theorem give simplices $w$ and $w'$ that complete $e'$ to inverse data. Clearly (b) implies (c). If (c) holds, then $[d_0w][e]=1_x$ and $[e][d_2w']=1_y$. So the morphism $[e]$ has a left inverse and a right inverse, and it is an isomorphism.

(2) A degenerate edge $s_0x$ represents the identity $1_x$, and homotopic edges represent the same morphism. We have $[c]=[e'][e]$, and in a category, if two of the morphisms $f$, $g$, and $gf$ are isomorphisms, then so is the third.

(3) The functor $hf\colon hX\to hY$ sends $[e]$ to $[f(e)]$, and functors preserve isomorphisms by {prf:ref}`prop-functors-preserve-isomorphisms`.

(4) If $X$ is a Kan complex, then $hX$ is a groupoid by {prf:ref}`thm-kan-fundamental-groupoid`(1). By {prf:ref}`cor-categories-reflective-in-simplicial-sets`(1) there is an isomorphism $h(N\mathcal C)\cong\mathcal C$ that sends $[f]$ to $f$.
:::

:::{prf:definition} Walking isomorphism
:label: def-walking-isomorphism

The *walking isomorphism* is the category $\mathbb I$ with two objects $0$ and $1$ and with exactly one morphism from every object to every object. Its nerve is denoted by $J=N\mathbb I$. For $n\geq0$ and $a_0,\dots,a_n\in\{0,1\}$ we write $(a_0,\dots,a_n)$ for the $n$-simplex of $J$ that is the functor $[n]\to\mathbb I$ with $i\mapsto a_i$.
:::

In $\mathbb I$ the morphism from $0$ to $1$ and the morphism from $1$ to $0$ are inverse to each other, since their composites are the only morphisms from $0$ to $0$ and from $1$ to $1$.

:::{prf:proposition} Diagrams on the walking isomorphism
:label: prop-walking-isomorphism

1. For every category $\mathcal C$ the rule that sends a functor $F\colon\mathbb I\to\mathcal C$ to the morphism $F(0\to1)$ is a bijection between the functors $\mathbb I\to\mathcal C$ and the isomorphisms of $\mathcal C$.
1. The $n$-simplices of $J$ are the sequences $(a_0,\dots,a_n)$ of elements of $\{0,1\}$. Exactly two of them are nondegenerate, namely the sequences without equal neighbours. The simplicial set $J$ is a Kan complex.
1. Let $g\colon J\to X$ be a simplicial map to a simplicial set $X$, and let $e=g(0,1)$. The edge $g(1,0)$ and the simplices $g(0,1,0)$ and $g(1,0,1)$ are inverse data for $e$. If $X$ is a quasicategory, then $e$ is an isomorphism.
1. Let $\mathcal C$ be a small category. The rule $g\mapsto g(0,1)$ is a bijection between the simplicial maps $J\to N\mathcal C$ and the isomorphisms of $\mathcal C$.

:::

:::{prf:proof}
(1) The morphism $0\to1$ of $\mathbb I$ is an isomorphism, so its image under a functor is an isomorphism by {prf:ref}`prop-functors-preserve-isomorphisms`. A functor $F$ sends the morphism $1\to0$ to the inverse of $F(0\to1)$, and it is determined by $F(0\to1)$. Conversely, an isomorphism $f\colon x\to y$ of $\mathcal C$ defines a functor with $0\mapsto x$ and $1\mapsto y$ that sends the four morphisms of $\mathbb I$ to $1_x$, $1_y$, $f$, and $f^{-1}$.

(2) The first statement is {prf:ref}`prop-nerve-preorders`(2). By {prf:ref}`prop-nerve-faces-degeneracies`(4) a sequence is degenerate if and only if it has two equal neighbours. Since $\mathbb I$ is a groupoid, $J$ is a Kan complex by {prf:ref}`prop-nerve-groupoid-kan`.

(3) The faces of a simplex of $J$ are obtained by omitting one term of the sequence. So

$$
d_2(0,1,0)=(0,1),\quad d_0(0,1,0)=(1,0),\quad d_1(0,1,0)=(0,0)=s_0(0),
$$

and the corresponding equalities hold for $(1,0,1)$. We apply $g$. The last statement is {prf:ref}`prop-quasicategory-isomorphisms`(1).

(4) By {prf:ref}`thm-nerve-fully-faithful` the simplicial maps $J=N\mathbb I\to N\mathcal C$ correspond to the functors $\mathbb I\to\mathcal C$, and we apply (1).
:::

% history

Boardman and Vogt introduced the condition on inner horns in 1973 as the restricted Kan condition.
They showed that the morphisms up to homotopy between algebras over a PROP are the edges of a
simplicial class with this property, and they constructed its fundamental category, whose
morphisms are the homotopy classes of edges (Definition 4.8, Theorem 4.9, and Proposition 4.12 of
{cite}`BoardmanVogt1973`). Cordier and Porter speak of weak Kan complexes (Section 2, p. 74 of
{cite}`CordierPorter1986`). Joyal gave these simplicial sets the name quasi-categories and
extended a large part of category theory to them. His lectures treat the nerve, the homotopy
category, and the isomorphisms in a quasicategory in the first chapter (Definition 1.5,
Propositions 1.7 and 1.14, and Definition 1.12 of {cite}`Joyal2008`). Lurie calls them
$\infty$-categories and characterises nerves by the uniqueness of the extensions (Proposition
1.1.2.2 and Definition 1.1.2.4 of {cite}`Lurie2009`). Cisinski's book also speaks of
$\infty$-categories. It characterises nerves in the same way and shows that the isomorphisms are
the morphisms with an inverse (Proposition 1.4.13, Definition 1.5.1, and Corollary 1.6.8 of
{cite}`Cisinski2019`). Riehl obtains products of quasicategories from the closure properties of
lifting problems (Section 15.2 of {cite}`Riehl2014`). The elementary theory is explained in detail
in Sections 1.3.4 and 1.4 of {cite}`Kerodon`.

By a theorem of Joyal a quasicategory is a Kan complex if and only if its homotopy category is a
groupoid (Proposition 1.2.5.1 of {cite}`Lurie2009`; Corollary 1.1.15 of {cite}`RiehlVerity2022`).
It follows that every isomorphism in a quasicategory $X$ is the value on $(0,1)$ of a simplicial
map $J\to X$, which is a converse of {prf:ref}`prop-walking-isomorphism`(3) (Corollary 1.1.16 of
{cite}`RiehlVerity2022`).

% formalisation-note

In Mathlib, quasicategories are defined in `Quasicategory/Basic.lean`, by Johan Commelin. The nerve of a category is shown to be a quasicategory, by the Segal condition, in `StrictSegal.lean` and `Nerve.lean` of the same folder. Inverse data are formalised in `SimplicialSet/CompStruct.lean` and the nerve of the walking isomorphism in `SimplicialSet/CoherentIso.lean`. All these files belong to the folder `AlgebraicTopology`. That every edge of a Kan complex has inverse data is shown by Joël Riou in `FundamentalGroupoid.lean`, in the folder of Kan complexes. The uniqueness in {prf:ref}`thm-nerve-inner-horns`, the characterisation of nerves in the same theorem, and parts (1) and (2) of {prf:ref}`prop-quasicategory-isomorphisms` are not formalised there.
