(sec-geometric-realisation-of-simplicial-sets)=
# Geometric realisation of simplicial sets

The geometric realisation of a simplicial set is a topological space with one cell for every nondegenerate simplex. The combinatorial data say how the
cells are glued together.

For example, the simplicial set $\Delta[1]/\partial\Delta[1]$, in which the two ends of an interval are identified, has one nondegenerate vertex and one nondegenerate edge. Its realisation is the circle. In the same way
$\Delta[2]/\partial\Delta[2]$ is realised by the sphere $S^2$, with one point and one cell of dimension $2$. In the other direction, every topological space has a singular simplicial set, which consists of all continuous maps
from standard simplices to the space. It is usually very large, but it is determined by the space, and it is the best simplicial set to compare with the space.

This page contains the following statements.

* {prf:ref}`prop-realisation-standard-simplex` identifies the realisation of $\Delta[n]$ with the topological simplex $\Delta^n$.
* {prf:ref}`thm-realisation-singular-adjunction` shows that the realisation is left adjoint to the singular simplicial set.
* {prf:ref}`prop-realisation-colimit` describes the realisation as a colimit of simplices and characterises it.
* {prf:ref}`prop-realisation-unions-of-faces` treats boundaries, horns, and other unions of faces.
* {prf:ref}`thm-realisation-cw-complex` shows that the realisation is a CW complex.
* {prf:ref}`cor-realisation-subcomplexes` describes its subcomplexes, its dimension, and its compactness.
* {prf:ref}`prop-realisation-connected-components` compares connected components.
* {prf:ref}`prop-singular-set-totally-disconnected` determines the singular simplicial set of a totally disconnected space.

We use the topological simplex $\Delta^n\subseteq\mathbb{R}^{n+1}$ with the vertices $e_0,\dots,e_n$ from {prf:ref}`def-singular-homology`, and the singular simplicial set $\operatorname{Sing}X$ and the geometric realisation $|K|$ from {prf:ref}`def-simplicial-set`. The *boundary* $\partial\Delta^n$
of $\Delta^n$ is the set of the points $t=(t_0,\dots,t_n)$ with $t_i=0$ for some $i$, and the other points are the *interior points*. We write $[y,t]$ for the point of $|K|$ that is represented by a simplex $y\in K_n$ and a point $t\in\Delta^n$. So
$[\theta^*y,t]=[y,\theta_*(t)]$ for every monotone map $\theta\colon[m]\to[n]$, $y\in K_n$, and $t\in\Delta^m$. We write $\mathbf{sSet}$ and $\mathbf{Top}$ for the categories of simplicial sets and of topological spaces.

## The adjunction

:::{prf:proposition} Realisation of standard simplices
:label: prop-realisation-standard-simplex

1. For a monotone map $\theta\colon[m]\to[n]$ the affine map $\theta_*\colon\Delta^m\to\Delta^n$ with $\theta_*(e_i)=e_{\theta(i)}$ is given by

   $$
   \theta_*(t)_j=\sum_{i\in\theta^{-1}(j)}t_i\qquad(0\leq j\leq n).
   $$

   It is continuous, and $[n]\mapsto\Delta^n$, $\theta\mapsto\theta_*$ is a functor from the simplex category to $\mathbf{Top}$.
1. For $n\geq0$ the map $\Delta^n\to|\Delta[n]|$, $t\mapsto[\mathrm{id}_{[n]},t]$ is a homeomorphism with the inverse $[\varphi,t]\mapsto\varphi_*(t)$. It is natural in $[n]$. In particular $|\Delta[0]|$ is a point, and $|\Delta[1]|$ is homeomorphic to
   $[0,1]$.

:::

:::{prf:proof}
(1) The formula defines an affine and continuous map with the correct values at the vertices. The affine maps $(\theta\circ\eta)_*$ and $\theta_*\circ\eta_*$ agree on the vertices, so they are equal.

(2) The maps $(\varphi,t)\mapsto\varphi_*(t)$ for the simplices $\varphi$ of $\Delta[n]$ are compatible with the identifications, since $(\varphi\circ\theta)_*(t)=\varphi_*(\theta_*(t))$. So they define a continuous map $a\colon|\Delta[n]|\to\Delta^n$ ({prf:ref}`prop-sum-topology` and {prf:ref}`prop-quotient-universal`). The map
$b\colon t\mapsto[\mathrm{id}_{[n]},t]$ is continuous, and $a\circ b$ is the identity. For a simplex $\varphi=\varphi^*(\mathrm{id}_{[n]})$ we have $[\varphi,t]=[\mathrm{id}_{[n]},\varphi_*(t)]$, so $b\circ a$ is the identity. For a monotone map $\theta\colon[m]\to[n]$ the map $|\Delta[m]|\to|\Delta[n]|$ that belongs to
$\theta$ sends $[\mathrm{id}_{[m]},t]$ to $[\theta,t]=[\mathrm{id}_{[n]},\theta_*(t)]$, which shows that $b$ is natural.
The map $t\mapsto t_1$ is a homeomorphism from $\Delta^1$ to $[0,1]$.
:::

:::{prf:theorem} Realisation and singular simplicial set
:label: thm-realisation-singular-adjunction

Let $K$ be a simplicial set and $X$ a topological space. The formula $p([y,t])=q(y)(t)$ gives a bijection between the continuous maps $p\colon|K|\to X$ and the simplicial maps
$q\colon K\to\operatorname{Sing}X$. It is natural in $K$ and $X$. So the functor $K\mapsto|K|$ from $\mathbf{sSet}$ to $\mathbf{Top}$ is left adjoint to the functor $X\mapsto\operatorname{Sing}X$. The unit
$\eta_K\colon K\to\operatorname{Sing}|K|$ and the counit $\varepsilon_X\colon|\operatorname{Sing}X|\to X$ are given by

$$
\eta_K(y)(t)=[y,t]\qquad\text{and}\qquad\varepsilon_X([\sigma,t])=\sigma(t).
$$

In particular the realisation preserves colimits, and $X\mapsto\operatorname{Sing}X$ preserves limits.
:::

:::{prf:proof}
By {prf:ref}`prop-sum-topology` and {prf:ref}`prop-quotient-universal` a continuous map $p\colon|K|\to X$ is the same as a family of continuous maps $q(y)\colon\Delta^n\to X$ for $n\geq0$ and $y\in K_n$ such that
$q(\theta^*y)(t)=q(y)(\theta_*(t))$ for all $\theta\colon[m]\to[n]$ and $t\in\Delta^m$. This condition says that $q(\theta^*y)=\theta^*(q(y))$ in $\operatorname{Sing}X$, that is, that $q$ is a simplicial map. For a simplicial map $f\colon L\to K$ and a continuous map $g\colon X\to Y$ the composite $g\circ p\circ|f|$
belongs to $\operatorname{Sing}(g)\circ q\circ f$, since $|f|([z,t])=[f(z),t]$. This is the naturality. The unit and the counit are the maps that belong to the identity maps of $|K|$ and of $\operatorname{Sing}X$. The last claim is {prf:ref}`thm-adjoints-preserve-limits`.
:::

:::{prf:proposition} The realisation as a colimit
:label: prop-realisation-colimit

1. Let $K$ be a simplicial set. The space $|K|$ is the colimit of the diagram $([n],y)\mapsto\Delta^n$, $\theta\mapsto\theta_*$ on the category of simplices of $K$, by the maps $t\mapsto[y,t]$.
1. Let $F\colon\mathbf{sSet}\to\mathbf{Top}$ be a functor that preserves small colimits, and suppose that there are homeomorphisms $F(\Delta[n])\cong\Delta^n$ that are natural in $[n]$. Then $F$ is isomorphic to the functor $K\mapsto|K|$.

:::

:::{prf:proof}
By {prf:ref}`prop-simplicial-set-colimit-of-simplices` the simplicial set $K$ is the colimit of the diagram $([n],y)\mapsto\Delta[n]$ on its category of simplices. A functor $F$ as in (2) preserves this colimit, so $F(K)$ is the colimit of the diagram $([n],y)\mapsto F(\Delta[n])\cong\Delta^n$. By
{prf:ref}`thm-realisation-singular-adjunction` and {prf:ref}`prop-realisation-standard-simplex` the realisation is such a functor. The map $\Delta[n]\to K$ that belongs to $y$ induces the map $[\mathrm{id}_{[n]},t]\mapsto[y,t]$, which gives (1). So $F(K)$ and $|K|$ are colimits of isomorphic diagrams, and there is a unique homeomorphism
$F(K)\cong|K|$ that is compatible with the maps from the spaces $\Delta^n$. A simplicial map $f\colon K\to L$ sends the simplex $y$ of $K$ to the simplex $f(y)$ of $L$. So $F(f)$ and $|f|$ are both determined by the condition that they send the copy of $\Delta^n$ that belongs to $y$ to the copy that belongs to $f(y)$ by the identity. Hence the homeomorphisms
$F(K)\cong|K|$ are natural.
:::

## Cells

:::{prf:proposition} Realisation of a union of faces
:label: prop-realisation-unions-of-faces

For $S\subseteq[n]$ let $\Delta^S$ be the set of the $t\in\Delta^n$ with $t_i=0$ for all $i\notin S$.

1. Let $S_1,\dots,S_r\subseteq[n]$, and let $L=\Delta[S_1]\cup\dots\cup\Delta[S_r]$. The map $|L|\to\Delta^n$, $[\varphi,t]\mapsto\varphi_*(t)$ is a homeomorphism onto the subspace $\Delta^{S_1}\cup\dots\cup\Delta^{S_r}$.
1. In particular $|\partial\Delta[n]|$ is homeomorphic to $\partial\Delta^n$, and hence to the sphere $S^{n-1}$.
1. Let $n\geq1$ and $0\leq k\leq n$. The space $|\Lambda_k[n]|$ is homeomorphic to the set of the $t\in\Delta^n$ with $t_i=0$ for some $i\neq k$. It is contractible.

:::

:::{prf:proof}
(1) We begin with one set $S=S_1$. If $S$ is empty, then $L$ and $\Delta^S$ are empty. Otherwise let $u\colon[d]\to[n]$ be the increasing injection with the image $S$. By {prf:ref}`prop-simplex-faces`(2) and {prf:ref}`prop-realisation-standard-simplex` the space $|\Delta[S]|$ is
homeomorphic to $\Delta^d$, and the map to $\Delta^n$ becomes $u_*$, which is a homeomorphism from $\Delta^d$ onto $\Delta^S$.

In general, by {prf:ref}`prop-simplicial-union-colimit`(2) and {prf:ref}`prop-simplex-faces`(1), the simplicial set $L$ is the colimit of the diagram of the simplicial sets $\Delta[S_i]$ and $\Delta[S_i]\cap\Delta[S_j]=\Delta[S_i\cap S_j]$ and of their inclusions. The realisation preserves this colimit by {prf:ref}`thm-realisation-singular-adjunction`. So $|L|$ is
the quotient space of the sum of the spaces $\Delta^{S_i}$ in which a point of $\Delta^{S_i}$ and a point of $\Delta^{S_j}$ are identified if they are the same point of $\Delta^{S_i\cap S_j}$. Since
$\Delta^{S_i\cap S_j}=\Delta^{S_i}\cap\Delta^{S_j}$, the continuous map from $|L|$ onto the union of the sets $\Delta^{S_i}$ is injective. The space $|L|$ is compact as a quotient of a finite sum of compact spaces ({prf:ref}`prop-compact-sets`), and $\Delta^n$ is a Hausdorff space. So the map is a homeomorphism onto its image by {prf:ref}`thm-compact-to-hausdorff`.

(2) and (3) By {prf:ref}`prop-boundary-union-of-facets`(1) we can apply (1) to the sets $[n]\setminus\{i\}$, for all $i$ and for all $i\neq k$. The radial projection from the point with equal coordinates maps $\partial\Delta^n$ homeomorphically onto a sphere of dimension $n-1$ in the affine space that
$\Delta^n$ spans. For the horn, let $h_s(t)=(1-s)t+se_k$ for $0\leq s\leq1$. If $t_i=0$ for some $i\neq k$, then $h_s(t)$ has the same property. So $h$ is a homotopy on the image of $|\Lambda_k[n]|$ from the identity map to a constant map.
:::

:::{prf:theorem} The realisation is a CW complex
:label: thm-realisation-cw-complex

Let $K$ be a simplicial set. The space $|K|$ is a CW complex. Its $n$-cells are the sets

$$
e_y=\{[y,t]:t\text{ is an interior point of }\Delta^n\}
$$

for the nondegenerate $n$-simplices $y$ of $K$, and the characteristic map of $e_y$ is $\Phi_y(t)=[y,t]$ for $t\in\Delta^n$, where $\Delta^n$ is identified with $D^n$ by a homeomorphism that maps $\partial\Delta^n$ onto $S^{n-1}$. The $n$-skeleton of $|K|$ is the image of $|\operatorname{sk}_nK|$. In particular every point of $|K|$ can be written as $[y,t]$ for exactly one pair of a nondegenerate simplex $y$ and an interior
point $t$ of $\Delta^n$, where $n$ is the dimension of $y$.
:::

:::{prf:proof}
Let $X_n=|\operatorname{sk}_nK|$ for $n\geq-1$, so that $X_{-1}=\varnothing$, and let $J_n$ be the set of the nondegenerate $n$-simplices of $K$. The realisation preserves colimits ({prf:ref}`thm-realisation-singular-adjunction`), and $|\partial\Delta[n]|\to|\Delta[n]|$ is the inclusion of
$\partial\Delta^n$ into $\Delta^n$ ({prf:ref}`prop-realisation-standard-simplex` and {prf:ref}`prop-realisation-unions-of-faces`). So {prf:ref}`thm-simplicial-skeletal-attachment` gives a pushout of topological spaces. It says that $X_n$ is the quotient space of the sum $Q_n$ of $X_{n-1}$ and of one copy
$\Delta^n_y$ of $\Delta^n$ for every $y\in J_n$, in which each point $s\in\partial\Delta^n_y$ is identified with its image $\varphi_y(s)=[y,s]$ in $X_{n-1}$. As a set, $X_n$ is therefore the disjoint union of $X_{n-1}$ and of the interiors of the simplices $\Delta^n_y$.
The map $X_{n-1}\to X_n$ is injective. If $F\subseteq X_{n-1}$ is closed, then the inverse image in $Q_n$ of the image of $F$ consists of $F$ and of the sets $\varphi_y^{-1}(F)$, which are closed in $\partial\Delta^n_y$ and hence in $\Delta^n_y$. So $X_{n-1}\to X_n$ is a homeomorphism onto a closed subspace. Thus $X_n$ is obtained from $X_{n-1}$ by attaching $n$-cells in the sense of
{prf:ref}`def-cw-decomposition`, with the characteristic maps $t\mapsto[y,t]$.

By {prf:ref}`prop-simplicial-skeletal-filtration` the simplicial set $K$ is the union of its skeleta $\operatorname{sk}_nK$, that is, their colimit ({prf:ref}`prop-simplicial-union-colimit`). So $|K|$ is the colimit of the sequence $X_{-1}\to X_0\to X_1\to\cdots$. As a set it is the union of the increasing sequence of the $X_n$, and a set $F\subseteq|K|$ is closed if and only if $F\cap X_n$ is closed in $X_n$ for every $n$. In particular a closed subset
of $X_n$ is closed in $X_m$ for all $m\geq n$, and hence in $|K|$. So the $X_n$ are closed subspaces of $|K|$, and the topology of $|K|$ is coherent with them ({prf:ref}`prop-coherent-criteria`).

Hence the $X_n$ form a CW decomposition of the pair $(|K|,\varnothing)$. By {prf:ref}`thm-cw-decomposition`(2) the space $|K|$ is a CW complex with the skeletons $X_n$ and with the cells and characteristic maps of the theorem. The last claim says that the cells form a partition of $|K|$ and that $\Phi_y$ is injective on the interior of $\Delta^n$.
:::

:::{prf:corollary} Subcomplexes, dimension, and compactness
:label: cor-realisation-subcomplexes

Let $K$ be a simplicial set.

1. If $L$ is a simplicial subset of $K$, then the map $|L|\to|K|$ is a homeomorphism onto a subcomplex. Every subcomplex of $|K|$ is the image of $|L|$ for exactly one simplicial subset $L$ of $K$.
1. Let $k\geq-1$. The CW complex $|K|$ has no cells of dimension greater than $k$ if and only if $K$ has dimension at most $k$.
1. The space $|K|$ is compact if and only if $K$ is finite.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-simplicial-subset-degeneracy` a simplex of $L$ is nondegenerate in $L$ if and only if it is nondegenerate in $K$. So by {prf:ref}`thm-realisation-cw-complex` the map $|L|\to|K|$ is a bijection from $|L|$ onto the union $Y$ of the cells $e_y$ for the nondegenerate simplices $y$ of $L$. For
such a $y$ the set $\Phi_y(\Delta^n)$ is the image of the corresponding set in $|L|$, so it is contained in $Y$, and $Y$ is a subcomplex. By {prf:ref}`prop-cw-basic` the subspace $Y$ is a CW complex with the characteristic maps $\Phi_y$. So a set is closed in $Y$ if and only if its inverse images under these maps $\Phi_y$ are closed, and the same holds for
$|L|$. Hence $|L|\to Y$ is a homeomorphism.

Now let $Y$ be a subcomplex of $|K|$, and let $L$ consist of the simplices $y\in K_n$, $n\geq0$, with $[y,t]\in Y$ for all $t\in\Delta^n$. Since $[\theta^*y,t]=[y,\theta_*(t)]$, this is a simplicial subset. A nondegenerate simplex $y$ belongs to $L$ if and only if $e_y\subseteq Y$, because $Y$ is a union of cells and contains
$\Phi_y(\Delta^n)$ if it contains $e_y$. So $Y$ is the image of $|L|$. By {prf:ref}`thm-eilenberg-zilber-lemma` a simplicial subset is determined by its nondegenerate simplices, so $L$ is unique.

(2) By {prf:ref}`thm-realisation-cw-complex` the $n$-cells of $|K|$ correspond to the nondegenerate $n$-simplices of $K$. (3) By {prf:ref}`prop-cw-compact-subsets` the space $|K|$ is compact if and only if it has only finitely many cells.
:::

## Connected components and discrete spaces

:::{prf:proposition} Connected components of the realisation
:label: prop-realisation-connected-components

Let $K$ be a simplicial set. The path components of $|K|$ are open, and they are the images of the spaces $|K_c|$ for the connected components $c\in\pi_0(K)$, where $K_c$ is the simplicial subset of the simplices with vertices in $c$. So the unit $\eta_K\colon K\to\operatorname{Sing}|K|$ induces a bijection from $\pi_0(K)$ onto the set of the path components of $|K|$. The space $|K|$ is connected if and only if
$K$ is connected.
:::

:::{prf:proof}
By {prf:ref}`prop-simplicial-connected-components`(3) the simplicial set $K$ is the coproduct of the $K_c$. The realisation preserves coproducts ({prf:ref}`thm-realisation-singular-adjunction`), so $|K|$ is the sum of the spaces $|K_c|$, and these are open and closed in $|K|$ ({prf:ref}`prop-sum-topology`). It remains to show that $|K|$ is
path-connected if $K$ is connected. Let $[y,t]$ be a point of $|K|$. The image of $\Delta^n$ under $t'\mapsto[y,t']$ is path-connected ({prf:ref}`prop-path-connected-spaces`), and it contains the points $[y,e_i]=[y_i,e_0]$ for the vertices $y_i$ of $y$. So every point of $|K|$ is joined to a point that belongs to a vertex of $K$, and the two points that belong to the
vertices $d_1e$ and $d_0e$ of an edge $e$ are joined to each other. Since $K$ is connected, any two vertices of $K$ are joined by a finite chain of edges. A connected space is not a sum of two nonempty spaces ({prf:ref}`prop-connected-sums`), and path-connected spaces are connected, which gives the last claim.
:::

:::{prf:proposition} Singular simplices of a totally disconnected space
:label: prop-singular-set-totally-disconnected

Let $X$ be a totally disconnected topological space. Every singular simplex of $X$ is constant. So $\operatorname{Sing}X$ is isomorphic to the constant simplicial set $\underline X$ with $\underline X_n=X$ for all $n$, in which all operators are the identity.
:::

:::{prf:proof}
The space $\Delta^n$ is convex, so it is path-connected and hence connected ({prf:ref}`prop-path-connected-spaces`). By {prf:ref}`prop-totally-disconnected-spaces`(4) every continuous map $\Delta^n\to X$ is constant. The operator $\theta^*$ sends the constant map $\Delta^n\to X$ with the value $x$ to the constant map $\Delta^m\to X$ with the value $x$.
:::

% history

Milnor defined the geometric realisation in 1957. Earlier constructions by Giever and Hu did not
use the degeneracies, and Milnor remarked that this makes a difference for products. The paper
proves that the realisation is a CW complex with one cell for each nondegenerate simplex, and that
it is compatible with the product of two countable simplicial sets (pp. 357–359 of
{cite}`Milnor1957`). Kan named the realisation, as the left adjoint of the singular functor, among
the first examples of adjoint functors (§1, pp. 294–295 of {cite}`Kan1958`).

Gabriel and Zisman obtain the singular functor and the realisation from a general construction of
adjoint functors on presheaves, and they describe how the realisation of a skeleton arises by
attaching simplices along their boundaries (Sections III.1.4 and III.1.5 of
{cite}`GabrielZisman1967`).

Goerss and Jardine define the realisation as a colimit over the category of simplices, derive the
adjunction from this description, and show by means of the skeletons that the result is a CW
complex (Section I.2 of {cite}`GoerssJardine2009`). Fritsch and Piccinini start from the unique
representation of the points by nondegenerate simplices and interior points, and they show that
subcomplexes correspond to simplicial subsets (Section 4.3 of {cite}`FritschPiccinini1990`).
Cisinski remarks that a functor on presheaves that preserves colimits is determined by its values
on the representable presheaves (Remark 1.1.11 of {cite}`Cisinski2019`). Hovey compares the
connected components of a Kan complex with the path components of its realisation (Lemma 3.4.3 of
{cite}`Hovey1999`), and Riehl notes the comparison for all simplicial sets (Example 8.3.8 of
{cite}`Riehl2014`). Lurie defines the realisation by its universal property, treats unions of
faces of a simplex, and compares the connected components of a simplicial set with those of its
realisation (Section 1.2.3 of {cite}`Kerodon`).

% formalisation-note

In the `AlgebraicTopology` folder of Mathlib, the file `TopologicalSimplex.lean` by Johan Commelin, Adam Topaz, and Joël Riou contains the functor that sends $[n]$ to the topological simplex. Johan Commelin, Kim Morrison, and Adam Topaz define the singular simplicial set and the realisation in `SingularSet.lean` and prove the adjunction, and they treat totally disconnected spaces there. The
realisation is defined as a left Kan extension, which is {prf:ref}`prop-realisation-colimit` in another form. The homeomorphisms of {prf:ref}`prop-realisation-standard-simplex` are in `SimplicialSet/TopAdj.lean`, by Joël Riou. The results of the second section on this page, on unions of faces and on cells, are not in Mathlib at the commit used here, and neither is {prf:ref}`prop-realisation-connected-components`.
