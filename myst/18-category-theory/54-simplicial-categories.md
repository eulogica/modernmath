(sec-simplicial-categories)=
# Simplicial categories

In a simplicial category the morphisms between two objects are the vertices of a simplicial set, whose edges are the homotopies between them and whose simplices of higher dimension are homotopies between homotopies. The composition is strictly associative and is defined for the simplices of all dimensions.

For example, topological spaces form a simplicial category in which the edges from one continuous map to another are the homotopies in the usual sense. Simplicial sets form another one, whose simplicial sets of morphisms are the function complexes. In both cases the notion of homotopy equivalence can be expressed in terms of the simplicial category.

This page contains the following statements.

* {prf:ref}`def-simplicial-category` introduces simplicial categories and simplicial functors.
* {prf:ref}`prop-simplicial-category-levels` describes a simplicial category by its categories of $n$-simplices.
* {prf:ref}`prop-simplicial-category-examples` contains the examples of simplicial objects, topological spaces, and ordinary categories.
* {prf:ref}`def-simplicial-category-homotopy` introduces homotopies and the homotopy category, and {prf:ref}`prop-simplicial-category-homotopy-category` gives its universal property.
* {prf:ref}`thm-simplicial-category-homotopy-equivalences` characterises the homotopy equivalences.
* {prf:ref}`prop-simplicial-category-homotopy-examples` describes the homotopies in the examples.

We use the notation of {prf:ref}`def-simplicial-set`. For a vertex $x$ of a simplicial set $X$ and $n\geq0$ we also write $x$ for the degenerate $n$-simplex $\sigma^*x$, where $\sigma$ is the map $[n]\to[0]$. An edge $e$ leads from the vertex $d_1e$ to the vertex $d_0e$. For a set $S$ let $\underline S$ be the constant simplicial set with $\underline S_n=S$ for all $n$.

## Simplicial categories and simplicial functors

:::{prf:definition} Simplicial category
:label: def-simplicial-category

A *simplicial category* $\mathcal C$ consists of a class of objects, of a simplicial set $\operatorname{Map}_{\mathcal C}(x,y)$ for any two objects $x$ and $y$, of a vertex $1_x$ of $\operatorname{Map}_{\mathcal C}(x,x)$ for every object $x$, and of simplicial maps

$$
\operatorname{Map}_{\mathcal C}(y,z)\times\operatorname{Map}_{\mathcal C}(x,y)\longrightarrow\operatorname{Map}_{\mathcal C}(x,z),\qquad(g,f)\longmapsto g\circ f,
$$

for any three objects. It is required that $h\circ(g\circ f)=(h\circ g)\circ f$ and $f\circ1_x=f=1_y\circ f$ for simplices $f$, $g$, and $h$ of the same dimension for which the composites are defined.

The *underlying category* $\mathcal C_0$ of $\mathcal C$ has the same objects as $\mathcal C$. Its morphisms from $x$ to $y$ are the vertices of $\operatorname{Map}_{\mathcal C}(x,y)$. The simplicial category $\mathcal C$ is *locally Kan* if all simplicial sets $\operatorname{Map}_{\mathcal C}(x,y)$ are Kan complexes. It is *small* if its objects form a set.

A *simplicial functor* $F\colon\mathcal C\to\mathcal D$ between simplicial categories consists of an object $Fx$ of $\mathcal D$ for every object $x$ of $\mathcal C$, and of simplicial maps $\operatorname{Map}_{\mathcal C}(x,y)\to\operatorname{Map}_{\mathcal D}(Fx,Fy)$, $f\mapsto Ff$, such that $F(g\circ f)=Fg\circ Ff$ and $F1_x=1_{Fx}$.
:::

If a class of objects of $\mathcal C$ is given, then these objects and the simplicial sets $\operatorname{Map}_{\mathcal C}(x,y)$ between them form a simplicial category. It is called the *full simplicial subcategory* of $\mathcal C$ on these objects.

:::{prf:proposition} Categories of simplices
:label: prop-simplicial-category-levels

1. Let $\mathcal C$ be a simplicial category. For every $n\geq0$ there is a category $\mathcal C_n$ with the same objects as $\mathcal C$, whose morphisms from $x$ to $y$ are the $n$-simplices of $\operatorname{Map}_{\mathcal C}(x,y)$. A monotone map $\theta\colon[m]\to[n]$ gives a functor $\theta^*\colon\mathcal C_n\to\mathcal C_m$, which is the identity on objects.
1. The rule $\mathcal C\mapsto([n]\mapsto\mathcal C_n)$ is an isomorphism from the category of small simplicial categories and simplicial functors to the category of those simplicial objects of $\mathbf{Cat}$ for which all categories have the same objects and all functors $\theta^*$ are the identity on objects.
1. Let $a\colon x'\to x$ and $b\colon y\to y'$ be morphisms of $\mathcal C_0$. The rule $f\mapsto b\circ f\circ a$ is a simplicial map $\operatorname{Map}_{\mathcal C}(x,y)\to\operatorname{Map}_{\mathcal C}(x',y')$. So $\operatorname{Map}_{\mathcal C}$ is a functor $\mathcal C_0^{\mathrm{op}}\times\mathcal C_0\to\mathbf{sSet}$.

:::

:::{prf:proof}
(1) The axioms of a category for $\mathcal C_n$ are the equations in {prf:ref}`def-simplicial-category` for simplices of dimension $n$. The composition is a simplicial map, and $\theta^*$ sends the degenerate $n$-simplex $1_x$ to the degenerate $m$-simplex $1_x$. So $\theta^*$ is a functor.

(2) Let $[n]\mapsto\mathcal C_n$ be a simplicial object of $\mathbf{Cat}$ of this kind. For fixed objects $x$ and $y$ the sets $\mathcal C_n(x,y)$ and the maps $\theta^*$ form a simplicial set. Since the $\theta^*$ are functors, the compositions of the categories $\mathcal C_n$ form simplicial maps, and the identity of $x$ in $\mathcal C_n$ is the degenerate simplex that belongs to the identity of $x$ in $\mathcal C_0$. So we obtain a simplicial category, and this construction is inverse to the one in the proposition. In the same way a simplicial functor $\mathcal C\to\mathcal D$ is the same as a family of functors $\mathcal C_n\to\mathcal D_n$ that is compatible with the functors $\theta^*$.

(3) The composition is a simplicial map and $\theta^*$ preserves the degenerate simplices that belong to the vertices $a$ and $b$. So $\theta^*(b\circ f\circ a)=b\circ\theta^*f\circ a$. The functoriality follows from the associativity and from the rule for the vertices $1_x$.
:::

:::{prf:proposition} Examples of simplicial categories
:label: prop-simplicial-category-examples

1. Let $\mathcal A$ be a locally small category. The simplicial objects of $\mathcal A$ are the objects of a simplicial category. An $n$-simplex of $\operatorname{Map}(X,Y)$ is a family $f$ of morphisms $f_\varphi\colon X_m\to Y_m$ of $\mathcal A$, for all $m\geq0$ and all monotone maps $\varphi\colon[m]\to[n]$, such that $\theta^*f_\varphi=f_{\varphi\theta}\theta^*$ for all monotone maps $\theta\colon[l]\to[m]$. The operators and the composition are given by

   $$
     (\alpha^*f)_\varphi=f_{\alpha\varphi},\qquad(g\circ f)_\varphi=g_\varphi f_\varphi.
   $$

   The underlying category is the category of simplicial objects of $\mathcal A$.
1. For simplicial sets $X$ and $Y$ the simplicial set $\operatorname{Map}(X,Y)$ of (1) is isomorphic to the function complex $\mathbf{Hom}(X,Y)$. A family $(f_\varphi)$ corresponds to the simplicial map $f\colon X\times\Delta[n]\to Y$ with $f(x,\varphi)=f_\varphi(x)$, and the composition is given by $(g\circ f)(x,\varphi)=g(f(x,\varphi),\varphi)$. The full simplicial subcategory of $\mathbf{sSet}$ on the Kan complexes is locally Kan.
1. The topological spaces are the objects of a locally Kan simplicial category with

   $$
     \begin{aligned}
     \operatorname{Map}(X,Y)_n&=\{f\colon X\times\Delta^n\to Y\mid f\text{ is continuous}\},\\
     (g\circ f)(x,t)&=g(f(x,t),t),
     \end{aligned}
   $$

   where $\theta^*f=f\circ(\mathrm{id}_X\times\theta_*)$ for a monotone map $\theta\colon[m]\to[n]$. The underlying category is the category of topological spaces and continuous maps.
1. Every locally small category $\mathcal C$ is a locally Kan simplicial category with $\operatorname{Map}(x,y)=\underline{\mathcal C(x,y)}$. For a simplicial category $\mathcal D$ the simplicial functors from $\mathcal C$ to $\mathcal D$ are the functors $\mathcal C\to\mathcal D_0$.

:::

:::{prf:proof}
(1) Let $f$ be an $n$-simplex and $\alpha\colon[k]\to[n]$. For $\varphi\colon[m]\to[k]$ and $\theta\colon[l]\to[m]$ we have $\theta^*f_{\alpha\varphi}=f_{\alpha\varphi\theta}\theta^*$, so $\alpha^*f$ is a $k$-simplex. Clearly $\operatorname{Map}(X,Y)$ is a simplicial set. The equation $\theta^*g_\varphi f_\varphi=g_{\varphi\theta}\theta^*f_\varphi=g_{\varphi\theta}f_{\varphi\theta}\theta^*$ shows that $g\circ f$ is an $n$-simplex. The composition is compatible with the operators $\alpha^*$ and associative, and the family of the identities of the objects $X_m$ is the vertex $1_X$. For $n=0$ there is exactly one map $\varphi\colon[m]\to[0]$ for every $m$. So a vertex is a family of morphisms $f_m\colon X_m\to Y_m$ with $\theta^*f_m=f_l\theta^*$, that is, a morphism of simplicial objects.

(2) Let $f_\varphi\colon X_m\to Y_m$ be maps for all $\varphi\in\Delta[n]_m$ and all $m$. The map $(x,\varphi)\mapsto f_\varphi(x)$ from $X\times\Delta[n]$ to $Y$ is simplicial if and only if $\theta^*(f_\varphi(x))=f_{\varphi\theta}(\theta^*x)$ for all $x$, $\varphi$, and $\theta$. This is the condition in (1). The operators and the composition correspond to each other by definition. If $Y$ is a Kan complex, then so is $\mathbf{Hom}(X,Y)$ by {prf:ref}`thm-function-complex-fibrations`(4).

(3) The axioms of a simplicial category are easily checked, and $\Delta^0$ is a point. Let $n\geq1$ and $0\leq k\leq n$, and let $\Delta^n_k$ be the union of the faces $\{t\in\Delta^n\mid t_j=0\}$ with $j\neq k$. By {prf:ref}`thm-boundary-horn-maps` a simplicial map $\Lambda_k[n]\to\operatorname{Map}(X,Y)$ is given by continuous maps $f_j\colon X\times\Delta^{n-1}\to Y$ for $j\neq k$ with $d_if_j=d_{j-1}f_i$ for $i<j$. We regard $f_j$ as a map on the closed subset $\{(x,t)\mid t_j=0\}$ of $X\times\Delta^n$. The condition says that $f_i$ and $f_j$ agree where $t_i=t_j=0$. So these maps define a continuous map $f\colon X\times\Delta^n_k\to Y$. The proof of {prf:ref}`prop-singular-kan` contains a continuous map $r\colon\Delta^n\to\Delta^n_k$ that is the identity on $\Delta^n_k$. The map $(x,t)\mapsto f(x,r(t))$ is an $n$-simplex of $\operatorname{Map}(X,Y)$ that extends the given map on the horn.

(4) The first statement is clear except for the Kan condition. We show that every horn $\Lambda_k[n]$ is connected. This is clear for $n=1$, since then the horn has only one vertex. For $n\geq2$ it contains for every $i\neq k$ the edge of $\Delta[n]$ that joins $i$ and $k$, by {prf:ref}`prop-boundary-union-of-facets`(1). So by {prf:ref}`prop-simplicial-connected-components`(2) every simplicial map from $\Lambda_k[n]$ to a constant simplicial set $\underline S$ is constant, and it has an extension to $\Delta[n]$. A simplicial map $\underline S\to K$ is determined by the images of the vertices, which are arbitrary. Hence a simplicial functor from $\mathcal C$ to $\mathcal D$ is the same as a functor $\mathcal C\to\mathcal D_0$.
:::

## Homotopies and homotopy equivalences

:::{prf:definition} Homotopy category of a simplicial category
:label: def-simplicial-category-homotopy

Let $\mathcal C$ be a simplicial category, and let $f$ and $g$ be morphisms from $x$ to $y$ in $\mathcal C_0$. A *homotopy* from $f$ to $g$ is an edge $h$ of $\operatorname{Map}_{\mathcal C}(x,y)$ with $d_1h=f$ and $d_0h=g$. The morphisms $f$ and $g$ are *homotopic* if they belong to the same connected component of $\operatorname{Map}_{\mathcal C}(x,y)$. The component of $f$ is denoted by $[f]$.

The *homotopy category* $\pi_0\mathcal C$ has the same objects as $\mathcal C$. Its morphisms from $x$ to $y$ are the elements of $\pi_0(\operatorname{Map}_{\mathcal C}(x,y))$, and the composition $[g][f]=[g\circ f]$ is induced by the composition of $\mathcal C$ and the bijection $\pi_0(K\times L)\cong\pi_0(K)\times\pi_0(L)$ for simplicial sets $K$ and $L$. A morphism $f$ of $\mathcal C_0$ is a *homotopy equivalence* if $[f]$ is an isomorphism of $\pi_0\mathcal C$.
:::

So $f$ and $g$ are homotopic if and only if they are joined by a finite chain of homotopies, each of which may be passed in both directions. A morphism $f\colon x\to y$ is a homotopy equivalence if and only if there is a morphism $g\colon y\to x$ such that $gf$ is homotopic to $1_x$ and $fg$ is homotopic to $1_y$.

:::{prf:proposition} Universal property of the homotopy category
:label: prop-simplicial-category-homotopy-category

Let $\mathcal C$ be a simplicial category.

1. The homotopy category $\pi_0\mathcal C$ is a category, and $f\mapsto[f]$ is a full functor $\mathcal C_0\to\pi_0\mathcal C$ that is the identity on objects. Let $F$ be a functor from $\mathcal C_0$ to a category $\mathcal A$. There is a functor $\overline F\colon\pi_0\mathcal C\to\mathcal A$ with $\overline F[f]=Ff$ for all $f$ if and only if $Ff=Fg$ whenever there is a homotopy from $f$ to $g$. In this case $\overline F$ is unique.
1. If $\mathcal C$ is locally Kan, then two morphisms $f,g\colon x\to y$ of $\mathcal C_0$ are homotopic if and only if there is a homotopy from $f$ to $g$.
1. Let $h$ be a homotopy from $f$ to $g$, where $f,g\colon x\to y$, and let $a\colon x'\to x$ and $b\colon y\to y'$ be morphisms of $\mathcal C_0$. Then $b\circ h\circ a$ is a homotopy from $bfa$ to $bga$.
1. A simplicial functor $F\colon\mathcal C\to\mathcal D$ sends homotopies to homotopies. It induces a functor $\pi_0F\colon\pi_0\mathcal C\to\pi_0\mathcal D$ and sends homotopy equivalences to homotopy equivalences.

:::

:::{prf:proof}
(1) The composition of $\pi_0\mathcal C$ is well defined by {prf:ref}`prop-simplicial-connected-components`(4), and the axioms of a category follow from those for $\mathcal C_0$. The functor $\mathcal C_0\to\pi_0\mathcal C$ is full by definition. By {prf:ref}`prop-simplicial-connected-components`(1) a map on the vertices of $\operatorname{Map}_{\mathcal C}(x,y)$ factors through the set of connected components if and only if it has the same value on $d_1h$ and $d_0h$ for all edges $h$. This gives the condition for $\overline F$. The functor $\overline F$ is unique, and it is compatible with the composition because $F$ is.

(2) This is {prf:ref}`prop-homotopy-function-complex`(2).

(3) This follows from {prf:ref}`prop-simplicial-category-levels`(3).

(4) A simplicial functor gives simplicial maps between the simplicial sets of morphisms, so it sends homotopies to homotopies. By (1) it induces a functor $\pi_0F$. A functor preserves isomorphisms by {prf:ref}`prop-functors-preserve-isomorphisms`.
:::

:::{prf:theorem} Characterisation of homotopy equivalences
:label: thm-simplicial-category-homotopy-equivalences

Let $f\colon x\to y$ be a morphism of the underlying category of a simplicial category $\mathcal C$. The following properties are equivalent.

1. The morphism $f$ is a homotopy equivalence.
1. For every object $z$ the simplicial map $\operatorname{Map}_{\mathcal C}(z,x)\to\operatorname{Map}_{\mathcal C}(z,y)$, $u\mapsto f\circ u$, is a homotopy equivalence of simplicial sets.
1. For every object $z$ the map $\pi_0(\operatorname{Map}_{\mathcal C}(z,x))\to\pi_0(\operatorname{Map}_{\mathcal C}(z,y))$, $[u]\mapsto[f\circ u]$, is bijective.
1. For every object $z$ the simplicial map $\operatorname{Map}_{\mathcal C}(y,z)\to\operatorname{Map}_{\mathcal C}(x,z)$, $u\mapsto u\circ f$, is a homotopy equivalence of simplicial sets.
1. For every object $z$ the map $\pi_0(\operatorname{Map}_{\mathcal C}(y,z))\to\pi_0(\operatorname{Map}_{\mathcal C}(x,z))$, $[u]\mapsto[u\circ f]$, is bijective.

:::

:::{prf:proof}
Let $\mathcal H$ be the category of {prf:ref}`prop-simplicial-homotopy-composition`(3), whose objects are the simplicial sets and whose morphisms are the homotopy classes of simplicial maps. For an object $z$ let $M_z\colon\mathcal C_0\to\mathcal H$ be the functor with $M_z(x)=\operatorname{Map}_{\mathcal C}(z,x)$ that sends $f$ to the class of $u\mapsto f\circ u$. This is a functor by {prf:ref}`prop-simplicial-category-levels`(3). Let $h$ be a homotopy from $f$ to $g$, where $f,g\colon x\to y$. The simplicial map

$$
\operatorname{Map}_{\mathcal C}(z,x)\times\Delta[1]\longrightarrow\operatorname{Map}_{\mathcal C}(z,y),\qquad(u,\tau)\longmapsto\tau^*h\circ u,
$$

is a homotopy from $u\mapsto f\circ u$ to $u\mapsto g\circ u$, since $d_1h=f$ and $d_0h=g$. Hence $M_z(f)=M_z(g)$, and by {prf:ref}`prop-simplicial-category-homotopy-category`(1) the functor $M_z$ factors through $\pi_0\mathcal C$. So if $[f]$ is an isomorphism, then $M_z(f)$ is an isomorphism of $\mathcal H$. This shows that (1) implies (2).

Let $k$ be a homotopy from a simplicial map $p\colon K\to L$ to a simplicial map $q\colon K\to L$. For a vertex $v$ of $K$ the edge $k(v,\mathrm{id}_{[1]})$ leads from $p(v)$ to $q(v)$. So $\pi_0(p)=\pi_0(q)$. Therefore the functor $\pi_0$ of {prf:ref}`prop-simplicial-connected-components`(1) factors through $\mathcal H$, and by {prf:ref}`prop-functors-preserve-isomorphisms` it sends homotopy equivalences to bijections. This shows that (2) implies (3).

Property (3) says that the composition with $[f]$ is a bijection from the set of morphisms $z\to x$ to the set of morphisms $z\to y$ of $\pi_0\mathcal C$, for every object $z$. By {prf:ref}`prop-special-morphisms`(1) this is the case if and only if $[f]$ is an isomorphism. So (1), (2), and (3) are equivalent. The equivalence of (1), (4), and (5) is proved in the same way, with the homotopy $(u,\tau)\mapsto u\circ\tau^*h$.
:::

:::{prf:proposition} Homotopies in the examples
:label: prop-simplicial-category-homotopy-examples

1. In the simplicial category of simplicial sets the homotopies from $f$ to $g$ are the homotopies of {prf:ref}`def-simplicial-homotopy`, the homotopy category is the category of simplicial sets and homotopy classes of simplicial maps, and the homotopy equivalences are those of {prf:ref}`def-simplicial-homotopy-equivalence`. Two simplicial maps $f,g\colon X\to Y$ are homotopic in the sense of {prf:ref}`def-simplicial-category-homotopy` if and only if they are related by the equivalence relation that is generated by the homotopies. If $Y$ is a Kan complex, then this holds if and only if there is a homotopy from $f$ to $g$.
1. In the simplicial category of topological spaces the homotopies from $f\colon X\to Y$ to $g\colon X\to Y$ correspond to the homotopies $H\colon X\times[0,1]\to Y$ from $f$ to $g$. The homotopy equivalences are the homotopy equivalences of topological spaces.
1. Let $\mathcal C$ be a locally small category, regarded as a simplicial category with constant simplicial sets of morphisms. Then $\pi_0\mathcal C=\mathcal C$, and the homotopy equivalences are the isomorphisms.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-simplicial-category-examples`(2) we have $\operatorname{Map}(X,Y)=\mathbf{Hom}(X,Y)$. So the first statement is {prf:ref}`prop-homotopy-function-complex`(1) for $A=\varnothing$. Hence the homotopy category is the category of {prf:ref}`prop-simplicial-homotopy-composition`(3), and its isomorphisms are the classes of the homotopy equivalences. By {prf:ref}`def-simplicial-connected-components` the connected components of $\mathbf{Hom}(X,Y)$ are the classes of the equivalence relation that is generated by the edges, and the statement for a Kan complex $Y$ is {prf:ref}`prop-homotopy-function-complex`(3).

(2) We identify $\Delta^1$ with $[0,1]$ by $t\mapsto t_1$. For an edge $h\colon X\times\Delta^1\to Y$ of $\operatorname{Map}(X,Y)$ the vertex $d_1h$ is the restriction to the point with $t_1=0$, and $d_0h$ is the restriction to the point with $t_1=1$. This gives the first statement. The simplicial category is locally Kan. So by {prf:ref}`prop-simplicial-category-homotopy-category`(2) the morphisms $f$ and $g$ are homotopic in the sense of {prf:ref}`def-simplicial-category-homotopy` if and only if they are homotopic continuous maps, and the second statement follows.

(3) Every edge of a constant simplicial set is degenerate, so the connected components are the vertices.
:::

% history

Quillen defined simplicial categories in 1967, in order to study model categories with function
complexes. His definition is equivalent to the one that is given here, and the examples of
simplicial sets and of the simplicial objects of a category are treated in the same place (Section
II.1 of {cite}`Quillen1967`). The simplicial category of topological spaces is introduced in
Section II.3 of {cite}`Quillen1967`. The definition of Goerss and Jardine requires in addition
that products and powers of objects with simplicial sets exist (Definition II.2.1 of
{cite}`GoerssJardine2009`). Cordier and Porter call a simplicial category locally Kan if its
simplicial sets of morphisms are Kan complexes, and they name topological spaces, Kan complexes,
and chain complexes as examples (p. 66 of {cite}`CordierPorter1986`). Simplicial categories are
described by diagrams of categories with a common set of objects in Section 3.6 of
{cite}`Riehl2014` and Digression 1.2.4 of {cite}`RiehlVerity2022`. The term is also used for all
simplicial objects of the category of categories, and the simplicial categories of this page are
then called simplicially enriched categories (Warning 2.4.1.2 of {cite}`Kerodon`). Lurie uses
simplicial categories and topological categories as models for the theory of $\infty$-categories
and characterises the homotopy equivalences by the spaces of morphisms (Section 1.1.4 and
Proposition 1.2.4.1 of {cite}`Lurie2009`).

% formalisation-note

In Mathlib, simplicial categories are defined by Joël Riou in the folder `AlgebraicTopology/SimplicialCategory`, as categories that are enriched over simplicial sets and whose morphisms are identified with the vertices. The simplicial category of the simplicial objects of a category is constructed in `SimplicialObject.lean`. The simplicial category of topological spaces and the homotopies in a simplicial category are not formalised there.
