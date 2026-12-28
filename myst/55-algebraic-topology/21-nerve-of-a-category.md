(sec-nerve-of-a-category)=
# Nerve of a category

The nerve of a category is a simplicial set that remembers the objects, the morphisms, and all the strings of composable
morphisms. No information is lost, so category theory becomes a part of the theory of simplicial sets.

For example, let $G$ be a group, viewed as a category with one object. An $n$-simplex of its nerve is an $n$-tuple $(g_1,\dots,g_n)$ of elements of $G$. The outer faces
drop $g_1$ or $g_n$, and the inner faces multiply two neighbouring elements. The edges are the elements of $G$, and a $2$-simplex with the edges $g$, $h$, and $k$ exists
if and only if $k$ is their product. So the multiplication table of $G$ can be read off from the triangles.

This page contains the following statements.

* {prf:ref}`def-nerve-category` introduces the nerve of a small category.
* {prf:ref}`prop-nerve-faces-degeneracies` describes its faces, its degeneracies, and its degenerate simplices.
* {prf:ref}`prop-nerve-preorders` treats the nerves of preordered sets, and among them those of standard simplices and their products.
* {prf:ref}`def-simplicial-spine` introduces the spine of a standard simplex and the Segal condition.
* {prf:ref}`prop-spine-maps` describes simplicial maps out of a spine.
* {prf:ref}`thm-nerve-segal-condition` characterises the simplicial sets that are nerves.
* {prf:ref}`prop-maps-to-nerve` describes simplicial maps into a nerve.
* {prf:ref}`thm-nerve-fully-faithful` shows that simplicial maps between nerves are the same as functors.
* {prf:ref}`def-coskeletal-simplicial-set` introduces coskeletal simplicial sets.
* {prf:ref}`prop-coskeletal-criteria` characterises them by extensions from skeleta.
* {prf:ref}`thm-segal-coskeletal` shows that nerves are $2$-coskeletal.

We view every preordered set $P$ as a category with exactly one morphism $x\to y$ if $x\leq y$, and with no morphism otherwise. So a monotone map is the same as a functor. This applies in particular to the ordered sets $[n]$.
We write $\mathbf{Cat}$ for the category of small categories and functors, and $\mathbf{sSet}$ for the category of simplicial sets.

:::{prf:definition} Nerve
:label: def-nerve-category

Let $\mathcal C$ be a small category. The *nerve* $N\mathcal C$ is the simplicial set whose $n$-simplices are the functors $[n]\to\mathcal C$, where $\theta^*x=x\circ\theta$ for a monotone map $\theta\colon[m]\to[n]$.
A functor $F\colon\mathcal C\to\mathcal D$ gives the simplicial map $NF\colon N\mathcal C\to N\mathcal D$, $x\mapsto F\circ x$. So the nerve is a functor $\mathbf{Cat}\to\mathbf{sSet}$.
:::

A functor $x\colon[n]\to\mathcal C$ is determined by the string

$$
x_0\xrightarrow{f_1}x_1\xrightarrow{f_2}\cdots\xrightarrow{f_n}x_n
$$

of the objects $x_i=x(i)$ and the morphisms $f_i=x(i-1\to i)$, and every string of $n$ composable morphisms belongs to a functor, with $x(i\to j)=f_j\circ\dots\circ f_{i+1}$ for $i\leq j$. So we also write
$(f_1,\dots,f_n)$ for this simplex if $n\geq1$. The vertices of $N\mathcal C$ are the objects of $\mathcal C$, and its edges are the morphisms.

:::{prf:proposition} Faces and degeneracies of the nerve
:label: prop-nerve-faces-degeneracies

Let $\mathcal C$ be a small category.

1. For a morphism $f\colon x\to y$ we have $d_1f=x$ and $d_0f=y$, and for an object $x$ we have $s_0x=1_x$.
1. For $n\geq1$ the degeneracy $s_i(f_1,\dots,f_n)$ with $0\leq i\leq n$ is obtained by inserting $1_{x_i}$ between $f_i$ and $f_{i+1}$. For $n\geq2$ the faces of $(f_1,\dots,f_n)$ are $d_0(f_1,\dots,f_n)=(f_2,\dots,f_n)$, $d_n(f_1,\dots,f_n)=(f_1,\dots,f_{n-1})$, and
   $d_i(f_1,\dots,f_n)=(f_1,\dots,f_{i+1}\circ f_i,\dots,f_n)$ for $0<i<n$.
1. Let $f$, $g$, and $h$ be morphisms of $\mathcal C$. There is a $2$-simplex $w$ of $N\mathcal C$ with $d_2w=f$, $d_0w=g$, and $d_1w=h$ if and only if $g\circ f$ is defined and equal to $h$. This $w$ is unique.
1. A simplex $(f_1,\dots,f_n)$ is degenerate if and only if one of the $f_i$ is an identity morphism.
1. The functors $x\mapsto x^{\mathrm{op}}$ define an isomorphism $(N\mathcal C)^{\mathrm{op}}\cong N(\mathcal C^{\mathrm{op}})$, which reverses strings.

:::

:::{prf:proof}
The face $d_i$ is the composition with $\delta_i$, which omits the object $x_i$. For $0<i<n$ the morphism from $x_{i-1}$ to $x_{i+1}$ is then
$x(i-1\to i+1)=f_{i+1}\circ f_i$. The degeneracy $s_i$ is the composition with $\sigma_i$, which repeats $x_i$, and the new morphism is $x(i\to i)=1_{x_i}$. This proves (1) and (2). In (3) the simplex $w$ must be $(f,g)$, and
$d_1(f,g)=g\circ f$. By {prf:ref}`prop-degeneracy-via-elementary-degeneracies` a simplex is degenerate if and only if it is $s_iz$ for some $i$ and $z$. By (1) and (2) this holds if and only if
$f_{i+1}$ is an identity morphism for some $i$, where $z$ is obtained by omitting it.

For (5), let $\rho\colon[n]\to[n]^{\mathrm{op}}$ be the isomorphism $i\mapsto n-i$. A functor $x\colon[n]\to\mathcal C$ gives the functor $x^{\mathrm{op}}\circ\rho\colon[n]\to\mathcal C^{\mathrm{op}}$, and every functor to
$\mathcal C^{\mathrm{op}}$ has this form for exactly one $x$. For a monotone map $\theta\colon[m]\to[n]$ and $\bar\theta(i)=n-\theta(m-i)$ we have $x^{\mathrm{op}}\circ\rho\circ\theta=(x\circ\bar\theta)^{\mathrm{op}}\circ\rho$, so
the operators agree by {prf:ref}`def-opposite-simplicial-set`.
:::

:::{prf:proposition} Nerves of preordered sets
:label: prop-nerve-preorders

1. Let $P$ be a preordered set. The $n$-simplices of $NP$ are the monotone maps $[n]\to P$. If $P$ is a partially ordered set, such a map $x$ is a nondegenerate simplex if and only if it is injective, and then
   $x(0)<x(1)<\dots<x(n)$.
1. If $S$ is a set and $P$ is $S$ with the preorder in which $x\leq y$ for all $x,y\in S$, then the $n$-simplices of $NP$ are all maps $[n]\to S$.
1. For small categories $\mathcal C$ and $\mathcal D$ we have $N(\mathcal C\times\mathcal D)\cong N\mathcal C\times N\mathcal D$.
1. We have $N[n]=\Delta[n]$ for $n\geq0$, and $N([p]\times[q])\cong\Delta[p]\times\Delta[q]$ for $p,q\geq0$, where $[p]\times[q]$ has the order of the components.

:::

:::{prf:proof}
A functor $[n]\to P$ is a monotone map. In a partially ordered set the morphism $x(i-1)\to x(i)$ is an identity if and only if $x(i-1)=x(i)$. So by {prf:ref}`prop-nerve-faces-degeneracies`(4) the simplex is nondegenerate if and only if
$x(i-1)\neq x(i)$ for all $i$. Then $x(0)<\dots<x(n)$, and $x$ is injective. This proves (1), and (2) is a special case. A functor to $\mathcal C\times\mathcal D$ is a pair of functors to
$\mathcal C$ and to $\mathcal D$, which proves (3). By definition $\Delta[n]$ consists of the monotone maps to $[n]$, and (4) follows from (3), since the category $[p]\times[q]$ is the product of the categories $[p]$ and $[q]$.
:::

:::{prf:definition} Spine and Segal condition
:label: def-simplicial-spine

Let $n\geq1$. The *spine* of $\Delta[n]$ is the simplicial subset $\operatorname{Sp}[n]=\bigcup_{1\leq i\leq n}\Delta[\{i-1,i\}]$. A *path* of length $n$ in a simplicial set $X$ is a sequence $(e_1,\dots,e_n)$ of edges
of $X$ with $d_0e_i=d_1e_{i+1}$ for $1\leq i<n$. Let $\varepsilon_i\colon[1]\to[n]$ be the map with the values $i-1$ and $i$. The *path of an $n$-simplex* $x\in X_n$ is $(\varepsilon_1^*x,\dots,\varepsilon_n^*x)$.

The simplicial set $X$ satisfies the *Segal condition* if for every $n\geq2$ each path of length $n$ in $X$ is the path of exactly one $n$-simplex.
:::

:::{prf:proposition} Maps out of a spine
:label: prop-spine-maps

Let $X$ be a simplicial set and $n\geq1$. The rule $f\mapsto(f(\varepsilon_1),\dots,f(\varepsilon_n))$ is a bijection between the simplicial maps $\operatorname{Sp}[n]\to X$ and the paths of length $n$ in $X$. So $X$ satisfies the
Segal condition if and only if every simplicial map $\operatorname{Sp}[n]\to X$ with $n\geq2$ has exactly one extension to $\Delta[n]$.
:::

:::{prf:proof}
By {prf:ref}`prop-simplex-faces`(2) and {prf:ref}`prop-simplicial-yoneda` a simplicial map $f_i\colon\Delta[\{i-1,i\}]\to X$ is the same as the edge $e_i=f_i(\varepsilon_i)$. By {prf:ref}`prop-simplex-faces`(1) the intersection of
$\Delta[\{i-1,i\}]$ and $\Delta[\{j-1,j\}]$ for $i<j$ is $\Delta[\{i\}]$ if $j=i+1$, and it is empty otherwise. The maps $f_i$ and $f_{i+1}$ agree on $\Delta[\{i\}]$ if and only if they have the same value at the vertex $i$, that is, $d_0e_i=d_1e_{i+1}$. So the first
claim follows from {prf:ref}`prop-simplicial-union-colimit`(2). The simplicial map $\Delta[n]\to X$ that belongs to $x\in X_n$ has the value $\varepsilon_i^*x$ at $\varepsilon_i$, which gives the second claim.
:::

:::{prf:theorem} Characterisation of nerves
:label: thm-nerve-segal-condition

1. The nerve of every small category satisfies the Segal condition.
1. Let $X$ be a simplicial set that satisfies the Segal condition. There is a small category $\mathcal C$ with the set of objects $X_0$ and the set of morphisms $X_1$ such that $e\in X_1$ is a morphism from $d_1e$ to $d_0e$, the identity
   of $x$ is $s_0x$, and $e'\circ e=d_1w$, where $w\in X_2$ is the simplex with $d_2w=e$ and $d_0w=e'$. The simplicial set $X$ is isomorphic to $N\mathcal C$ by a map that is the identity on vertices and edges.

So a simplicial set is isomorphic to the nerve of a small category if and only if it satisfies the Segal condition.
:::

:::{prf:proof}
A path of length $n$ in $N\mathcal C$ is a string of $n$ composable morphisms, and we have seen that it belongs to exactly one functor $[n]\to\mathcal C$. This proves (1).

For (2), the path of $w\in X_2$ is $(d_2w,d_0w)$, so the composite is defined for all $e$ and $e'$ with $d_0e=d_1e'$. Let $e$ be an edge from $x=d_1e$ to $y=d_0e$. By the simplicial identities ({prf:ref}`prop-simplicial-identities`) the simplex $s_0e$ has the faces
$d_2s_0e=s_0d_1e=s_0x$, $d_0s_0e=e$, and $d_1s_0e=e$, and the simplex $s_1e$ has the faces $d_2s_1e=e$, $d_0s_1e=s_0d_0e=s_0y$, and $d_1s_1e=e$. So $e\circ s_0x=e$ and $s_0y\circ e=e$. The composite $d_1w$ goes from $d_1d_1w=d_1d_2w=d_1e$ to
$d_0d_1w=d_0d_0w=d_0e'$.

For a simplex $x\in X_n$ and $0\leq i\leq j\leq n$ let $x_{ij}\in X_1$ be the pullback of $x$ along the map $[1]\to[n]$ with the values $i$ and $j$. The pullback of $x$ along the map $[2]\to[n]$ with the values $i\leq j\leq k$ is a $2$-simplex $w$ with
$d_2w=x_{ij}$, $d_0w=x_{jk}$, and $d_1w=x_{ik}$, so

$$
x_{jk}\circ x_{ij}=x_{ik}.
$$

Now let $(e_1,e_2,e_3)$ be a path, and let $x\in X_3$ be the simplex with this path. Then

$$
e_3\circ(e_2\circ e_1)=x_{23}\circ x_{02}=x_{03}=x_{13}\circ x_{01}=(e_3\circ e_2)\circ e_1.
$$

So $\mathcal C$ is a category. For $x\in X_n$ the vertices of $x$ and the edges $x_{ij}$ form a functor $\Phi(x)\colon[n]\to\mathcal C$, since $x_{ii}$ is degenerate and hence an identity. These functions $\Phi$ define a simplicial map
$X\to N\mathcal C$ that is the identity in the degrees $0$ and $1$. For $n\geq2$ the map $\Phi$ commutes with the passage from an $n$-simplex to its path. In $X$ and in $N\mathcal C$ this passage is a bijection onto the same set of paths. So $\Phi$ is bijective in every degree.
:::

:::{prf:proposition} Simplicial maps into a nerve
:label: prop-maps-to-nerve

Let $X$ be a simplicial set and $\mathcal C$ a small category. The simplicial maps $g\colon X\to N\mathcal C$ correspond bijectively to the pairs of functions that assign to every vertex $x$ of $X$ an object $u(x)$ and to every edge $e$ of $X$ a morphism
$u(e)\colon u(d_1e)\to u(d_0e)$ of $\mathcal C$ such that

$$
u(s_0x)=1_{u(x)}\quad(x\in X_0),\qquad u(d_1w)=u(d_0w)\circ u(d_2w)\quad(w\in X_2).
$$

Here $u$ consists of the components of $g$ in the degrees $0$ and $1$.
:::

:::{prf:proof}
The components of a simplicial map $g$ satisfy the conditions by {prf:ref}`prop-nerve-faces-degeneracies`. They determine $g$. Indeed, for $x\in X_n$ the functor $g(x)$ has the value $u(x_i)$ at $i$ and the value $u(x_{ij})$ at $i\to j$, where $x_i$ and $x_{ij}$ are
the pullbacks of $x$ along the maps $[0]\to[n]$ and $[1]\to[n]$ with the values $i$ and $i\leq j$.

Conversely, let $u$ satisfy the conditions. For $x\in X_n$ let $g(x)$ be given by these formulas. Since $x_{ii}=s_0x_i$, and since the pullback of $x$ along the map $[2]\to[n]$ with the values $i\leq j\leq k$ is a $2$-simplex with the faces $x_{ij}$, $x_{jk}$, and $x_{ik}$, the conditions say that $g(x)$ is a functor
$[n]\to\mathcal C$. For a monotone map $\theta$ we have $(\theta^*x)_{ij}=x_{\theta(i)\theta(j)}$, so $g(\theta^*x)=g(x)\circ\theta$.
:::

:::{prf:theorem} The nerve is fully faithful
:label: thm-nerve-fully-faithful

For small categories $\mathcal C$ and $\mathcal D$ the rule $F\mapsto NF$ is a bijection between the functors $\mathcal C\to\mathcal D$ and the simplicial maps $N\mathcal C\to N\mathcal D$.
:::

:::{prf:proof}
By {prf:ref}`prop-maps-to-nerve` a simplicial map $N\mathcal C\to N\mathcal D$ is the same as a pair of functions on the objects and on the morphisms of $\mathcal C$ that is compatible with domains, codomains, and identities and satisfies $u(d_1w)=u(d_0w)\circ u(d_2w)$ for all $2$-simplices $w$ of
$N\mathcal C$. By {prf:ref}`prop-nerve-faces-degeneracies`(3) the last condition says that $u(g\circ f)=u(g)\circ u(f)$ whenever $g\circ f$ is defined. So these pairs are the functors, and the simplicial map that belongs to $F$ is $NF$.
:::

:::{prf:definition} Coskeletal simplicial set
:label: def-coskeletal-simplicial-set

Let $n\geq0$. A simplicial set $X$ is *$n$-coskeletal* if for every $m>n$ each simplicial map $\partial\Delta[m]\to X$ has exactly one extension to $\Delta[m]$.
:::

:::{prf:proposition} Extensions from skeleta
:label: prop-coskeletal-criteria

Let $n\geq0$. For a simplicial set $X$ the following are equivalent.

1. $X$ is $n$-coskeletal.
1. For every simplicial set $K$ each simplicial map $\operatorname{sk}_nK\to X$ has exactly one extension to $K$.
1. For every $m\geq0$ each simplicial map $\operatorname{sk}_n\Delta[m]\to X$ has exactly one extension to $\Delta[m]$.

:::

:::{prf:proof}
Suppose that (1) holds, and let $g\colon\operatorname{sk}_nK\to X$ be a simplicial map. For $m>n$ the simplicial set $\operatorname{sk}_mK$ is a pushout of $\operatorname{sk}_{m-1}K$ and of a coproduct of copies of $\Delta[m]$ along the coproduct of their boundaries, by
{prf:ref}`thm-simplicial-skeletal-attachment`. So a simplicial map $\operatorname{sk}_{m-1}K\to X$ has exactly one extension to $\operatorname{sk}_mK$. By induction $g$ has exactly one extension to every $\operatorname{sk}_mK$ with $m\geq n$, and these extensions
fit together to a map on the union $K$ of the skeleta ({prf:ref}`prop-simplicial-skeletal-filtration`). So (2) holds, and (2) implies (3).

Suppose that (3) holds, and let $m>n$. Write $A=\operatorname{sk}_n\Delta[m]$. By {prf:ref}`prop-simplicial-dimension` the simplicial set $\Delta[m]$ has dimension $m>n$ and is not equal to $A$, so $A\subseteq\partial\Delta[m]$ by {prf:ref}`prop-boundary-union-of-facets`(2).
We claim that two simplicial maps $g,g'\colon\partial\Delta[m]\to X$ that agree on $A$ are equal. By {prf:ref}`prop-boundary-union-of-facets`(1) it is enough to compare them on a facet $F$. By {prf:ref}`prop-simplex-faces`(2) there is an isomorphism $\Delta[m-1]\cong F$, and it carries the $n$-skeleton of
$\Delta[m-1]$ to a simplicial subset of dimension at most $n$, which is contained in $A$ by {prf:ref}`prop-simplicial-dimension`(1). So $g$ and $g'$ agree on $F$ by the uniqueness in (3) for $\Delta[m-1]$.

Now let $g\colon\partial\Delta[m]\to X$ be a simplicial map. By (3) its restriction to $A$ has exactly one extension $h\colon\Delta[m]\to X$. By the claim the restriction of $h$ to $\partial\Delta[m]$ is $g$. An extension of $g$ is also an extension of its restriction to $A$, so it is equal to $h$. Hence (1) holds.
:::

:::{prf:theorem} Nerves are $2$-coskeletal
:label: thm-segal-coskeletal

Every simplicial set that satisfies the Segal condition is $2$-coskeletal. In particular the nerve of a small category is $2$-coskeletal.
:::

:::{prf:proof}
By {prf:ref}`thm-nerve-segal-condition` we may assume that the simplicial set is $N\mathcal C$ for a small category $\mathcal C$. Let $K$ be a simplicial set. By {prf:ref}`prop-simplicial-skeletal-filtration` the simplicial set $\operatorname{sk}_2K$ contains all simplices of $K$ of dimension at most $2$. By
{prf:ref}`prop-maps-to-nerve` a simplicial map to $N\mathcal C$ is given by functions on the vertices and on the edges with conditions that involve only the simplices of dimension at most $2$. So the restriction from $K$ to $\operatorname{sk}_2K$ is a bijection between the
simplicial maps to $N\mathcal C$, and the claim follows from {prf:ref}`prop-coskeletal-criteria`.
:::

% history

In a talk of February 1961 Grothendieck associated to a category the functor on finite ordered
sets that is now called its nerve. It is stated there that this construction is fully faithful and
that its values are the functors that turn certain amalgamated sums of ordered sets into fibre
products. The same talk uses the order in which any two elements are comparable in both
directions, in order to describe groupoids by functors on finite sets without an order (Section 4,
pp. 107–109, and Proposition 4.1 of {cite}`Grothendieck1961`).

Segal gave the nerve its name in 1968. The paper quotes the characterisation as a remark of
Grothendieck, notes that the nerve commutes with products, and calls the geometric realisation of
the nerve the classifying space of the category (Section 2, p. 106 of {cite}`Segal1968`).

Gabriel and Zisman construct a left adjoint of the nerve and deduce that the nerve is fully
faithful. They describe the nerve of an ordered set by its chains, and they note that a simplex of
it is nondegenerate if and only if it is injective (Corollary II.4.3 and Sections II.5.2–II.5.5 of
{cite}`GabrielZisman1967`).

Cisinski states the characterisation by the spines of the standard simplices, as the
Grothendieck–Segal condition, and describes the simplicial maps from an arbitrary simplicial set
to a nerve (Remark 1.4.8, Section 1.4.10, and Proposition 1.4.11 of {cite}`Cisinski2019`). The
faces and degeneracies of a nerve are written out in Section 1.1.2 of {cite}`Lurie2009`, and Riehl
notes that a simplex of a nerve is degenerate if and only if one of its morphisms is an identity
(proof of Lemma 17.2.5 of {cite}`Riehl2014`). In a later text Lurie describes the faces and
degeneracies again (Remarks 1.3.1.7–1.3.1.11 of {cite}`Kerodon`), proves that the nerve is fully
faithful (Proposition 1.3.3.1 of {cite}`Kerodon`), and characterises nerves by spines (Corollary
1.5.7.9 of {cite}`Kerodon`). The same book treats coskeletal simplicial sets and gives nerves as
examples (Section 3.5.3 of {cite}`Kerodon`).

% formalisation-note

In the `AlgebraicTopology/SimplicialSet` folder of Mathlib, Joël Riou treats the nerve in `Nerve.lean` and the nondegenerate simplices in the nerve of a partially ordered set in `NerveNondegenerate.lean`. Arnoud van der Leer describes the nerve of a set with the preorder of
{prf:ref}`prop-nerve-preorders`(2) in `NerveCodiscrete.lean`. Mario Carneiro, Emily Riehl, and Joël Riou treat paths and spines in `Path.lean`, coskeletal simplicial sets in `Coskeletal.lean`, and the full faithfulness of the nerve in `NerveAdjunction.lean`.
Together with Johan Commelin and Nick Ward they treat the Segal condition in `StrictSegal.lean`. It is stated there that nerves satisfy the condition and that a simplicial set with this condition is $2$-coskeletal. The construction of a category from the condition,
{prf:ref}`thm-nerve-segal-condition`(2), is not in Mathlib at the commit used here. Coskeletal simplicial sets are defined there by a right Kan extension.
