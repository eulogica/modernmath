(sec-abstract-simplicial-complexes)=
# Abstract simplicial complexes

An abstract simplicial complex is a collection of nonempty finite sets that contains every nonempty subset of its members. It is a combinatorial description of a space that is made of points, segments, triangles, tetrahedra, and simplices of higher dimensions, which are glued along common faces.

For example, the sets $\{0\}$, $\{1\}$, $\{2\}$, $\{0,1\}$, $\{0,2\}$, and $\{1,2\}$ form an abstract simplicial complex, which describes the boundary of a triangle. If we add the set $\{0,1,2\}$, then we obtain the complex of the full triangle.

This page contains the following statements.

* {prf:ref}`def-abstract-simplicial-complex` introduces abstract simplicial complexes and simplicial maps, and {prf:ref}`ex-abstract-simplicial-complexes` contains examples.
* {prf:ref}`prop-lattice-simplicial-complexes` shows that the complexes on a fixed set of vertices form a complete lattice.
* {prf:ref}`def-ordered-simplicial-complex` associates a simplicial set to a complex whose simplices are ordered, and it introduces the order complex of a partially ordered set. {prf:ref}`prop-ordered-simplicial-complex` describes the simplices of this simplicial set.
* {prf:ref}`def-realisation-simplicial-complex` introduces the geometric realisation of a complex, and {prf:ref}`thm-realisation-simplicial-complex` compares it with the realisation of a simplicial set.
* {prf:ref}`def-geometric-simplicial-complex` and {prf:ref}`prop-geometric-simplicial-complexes` treat complexes in a real vector space.
* {prf:ref}`def-barycentric-subdivision` introduces the barycentric subdivision, and {prf:ref}`thm-barycentric-subdivision` shows that it does not change the realisation.
* {prf:ref}`def-nerve-of-a-family` introduces the nerve of a family of sets. {prf:ref}`prop-contiguous-maps` on contiguous maps is used in {prf:ref}`prop-nerve-of-coverings` on nerves of coverings.

The empty set is not a simplex on this page. Other conventions add it to every complex. We use the notation $\Delta[n]$, $|K|$, and $NP$ for the standard simplex, the realisation of a simplicial set, and the nerve of a partially ordered set. The standard simplex $\Delta^n$ is the set of the points $(t_0,\dots,t_n)$ of $\mathbb R^{n+1}$ with $t_i\geq0$ for all $i$ and $t_0+\dots+t_n=1$.

## Complexes and simplicial maps

:::{prf:definition} Abstract simplicial complexes and simplicial maps
:label: def-abstract-simplicial-complex

An *abstract simplicial complex* is a set $K$ of nonempty finite sets such that every nonempty subset of a member of $K$ is a member of $K$. The members of $K$ are its *simplices*. A simplex $x$ with $n+1$ elements has the *dimension* $n$, and it is also called an $n$-simplex. The nonempty subsets of $x$ are the *faces* of $x$. The union $V(K)$ of the simplices is the set of the *vertices* of $K$, so that $v$ is a vertex if and only if $\{v\}\in K$. The maximal simplices with respect to inclusion are the *facets* of $K$.

A *subcomplex* of $K$ is a subset of $K$ that is an abstract simplicial complex. A *complex with vertices in a set $V$* is an abstract simplicial complex $K$ with $V(K)\subseteq V$, and it is a *complex on $V$* if $V(K)=V$.

Let $K$ and $L$ be abstract simplicial complexes. A *simplicial map* $f\colon K\to L$ is a map $f\colon V(K)\to V(L)$ such that $f(x)\in L$ for every $x\in K$. For a map $f\colon V(K)\to W$ to a set $W$ let $f(K)=\{f(x)\mid x\in K\}$ be the *image* of $K$.
:::

The composite of two simplicial maps is a simplicial map, and so the abstract simplicial complexes form a category. If $K$ is an abstract simplicial complex and $f\colon V(K)\to W$ is a map to a set $W$, then the image $f(K)$ is an abstract simplicial complex, because a nonempty subset of $f(x)$ is the image of a nonempty subset of $x$. A map $f\colon V(K)\to V(L)$ is a simplicial map if and only if $f(K)$ is a subcomplex of $L$.

:::{prf:example} Examples of complexes
:label: ex-abstract-simplicial-complexes

1. The nonempty finite subsets of a set $V$ form a complex on $V$. For $V=\{0,\dots,n\}$ this is the complex of the faces of an $n$-dimensional simplex, and the sets different from $V$ form the complex of its boundary.
1. Let $G$ be a graph with the set of vertices $V$. The sets $\{v\}$ for $v\in V$ and the edges of $G$ form a complex on $V$. In this way the graphs correspond to the complexes whose simplices have dimension at most $1$.

:::

:::{prf:proposition} The lattice of complexes
:label: prop-lattice-simplicial-complexes

Let $V$ be a set.

1. The complexes with vertices in $V$ form a complete lattice for the order by inclusion: every set of such complexes has a least upper bound, namely its union, and a greatest lower bound, which for a nonempty set is its intersection. The least complex is empty, and the greatest one consists of all nonempty finite subsets of $V$.
1. The complexes on $V$ also form a complete lattice for the order by inclusion. The least of them is $\{\{v\}\mid v\in V\}$. If $K$ is a complex with vertices in $V$, then $K\cup\{\{v\}\mid v\in V\}$ is the least complex on $V$ that contains $K$.
1. Let $f\colon V\to W$ be a map. If $K\subseteq L$ are complexes with vertices in $V$, then $f(K)\subseteq f(L)$. For every family $(K_i)$ of complexes with vertices in $V$ we have $f(\bigcup_iK_i)=\bigcup_if(K_i)$.

:::

:::{prf:proof}
(1) Let $S$ be a set of complexes with vertices in $V$. If a set $x$ belongs to some $K\in S$, then so do its nonempty subsets. So the union of $S$ is a complex, and it is the least upper bound. If $S$ is nonempty and $x$ belongs to all $K\in S$, then so do the nonempty subsets of $x$. So the intersection of $S$ is a complex, and it is the greatest lower bound. The complex of all nonempty finite subsets of $V$ is the greatest element, and hence the greatest lower bound of the empty set.

(2) A complex $K$ with vertices in $V$ is a complex on $V$ if and only if it contains $D=\{\{v\}\mid v\in V\}$. The set $D$ is a complex. So the complexes on $V$ are the elements $K\geq D$ of the complete lattice in (1). The greatest lower bound of a set of such elements in the lattice of (1) is again $\geq D$, and so is the least upper bound of a nonempty set. The least upper bound of the empty set is $D$. The least element that contains $K$ and $D$ is $K\cup D$.

(3) Both assertions follow from the definition $f(K)=\{f(x)\mid x\in K\}$.
:::

## The simplicial set of an ordered complex

:::{prf:definition} Ordered simplicial complex
:label: def-ordered-simplicial-complex

A *local ordering* of an abstract simplicial complex $K$ is a relation $\leq$ on $V(K)$ whose restriction to every simplex of $K$ is a total order. The pair $(K,\leq)$ is an *ordered simplicial complex*. Let $N(K,\leq)$ be the simplicial set whose $n$-simplices are the maps $y\colon[n]\to V(K)$ such that $y([n])\in K$ and $y(i)\leq y(j)$ for $0\leq i\leq j\leq n$, with $\theta^*(y)=y\circ\theta$ for monotone maps $\theta\colon[m]\to[n]$.

Let $P$ be a partially ordered set. The *order complex* $\operatorname{Ch}(P)$ of $P$ is the abstract simplicial complex of the nonempty finite subsets of $P$ that are totally ordered. The order of $P$ is a local ordering of $\operatorname{Ch}(P)$.

A simplicial map $f\colon K\to L$ between ordered simplicial complexes is *order-preserving* if $f(v)\leq f(w)$ for all vertices $v\leq w$ of $K$ with $\{v,w\}\in K$.
:::

The simplicial set is well defined, because $y(\theta([m]))$ is a nonempty subset of the simplex $y([n])$. Every complex has a local ordering. For example, we can choose a total order on $V(K)$.

:::{prf:proposition} Simplices of an ordered complex
:label: prop-ordered-simplicial-complex

Let $(K,\leq)$ and $(L,\leq)$ be ordered simplicial complexes.

1. An $n$-simplex $y$ of $N(K,\leq)$ is nondegenerate if and only if the map $y$ is injective. The rule $y\mapsto y([n])$ is a bijection from the set of the nondegenerate $n$-simplices of $N(K,\leq)$ to the set of the $n$-dimensional simplices of $K$.
1. The rule $f\mapsto(y\mapsto f\circ y)$ is a bijection from the set of the order-preserving simplicial maps $K\to L$ to the set of the simplicial maps $N(K,\leq)\to N(L,\leq)$.
1. For a partially ordered set $P$ we have $N(\operatorname{Ch}(P),\leq)=NP$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-degeneracy-via-elementary-degeneracies` the simplex $y$ is degenerate if and only if $y=z\circ\sigma$ for an elementary degeneracy $\sigma\colon[n]\to[n-1]$, that is, if and only if $y(i)=y(i+1)$ for some $i$. The set $y([n])$ is totally ordered and $y$ is monotone. So this holds if and only if $y$ is not injective. A simplex $x\in K$ of dimension $n$ is a totally ordered set with $n+1$ elements, so there is exactly one monotone bijection $[n]\to x$.

(2) If $f$ is an order-preserving simplicial map, then $f\circ y$ is a simplex of $N(L,\leq)$, and $y\mapsto f\circ y$ is compatible with the maps $\theta^*$. The $0$-simplices of $N(K,\leq)$ are the vertices of $K$. So $f$ is determined by the simplicial map. Conversely, let $g\colon N(K,\leq)\to N(L,\leq)$ be a simplicial map, and let $f$ be its value on the $0$-simplices. A simplex $z$ of $N(L,\leq)$ is determined by its vertices $z(i)$, which are the values of $z$ under the maps $[0]\to[n]$. So $g(y)=f\circ y$ for all $y$. For $x\in K$ let $y\colon[n]\to x$ be the monotone bijection. Then $f(x)=g(y)([n])\in L$. If $v\leq w$ and $\{v,w\}\in K$, then we apply this to the $1$-simplex with the vertices $v$ and $w$ and obtain $f(v)\leq f(w)$.

(3) The $n$-simplices of both simplicial sets are the monotone maps $[n]\to P$, by {prf:ref}`prop-nerve-preorders`(1), since the image of such a map is totally ordered.
:::

## The geometric realisation

:::{prf:definition} Realisation of a complex
:label: def-realisation-simplicial-complex

Let $K$ be an abstract simplicial complex. The *geometric realisation* $|K|$ is the set of the maps $t\colon V(K)\to[0,1]$ such that the *support* $\{v\mid t(v)\neq0\}$ is a simplex of $K$ and $\sum_vt(v)=1$. The numbers $t(v)$ are the *barycentric coordinates* of the point $t$. For $x\in K$ let $|x|$ be the set of the points $t\in|K|$ whose support is contained in $x$, with the topology for which $|x|\to\mathbb R^x$, $t\mapsto t|_x$ is a homeomorphism onto its image. A set $A\subseteq|K|$ is closed if and only if $A\cap|x|$ is closed in $|x|$ for every $x\in K$.
:::

If we number the elements of an $n$-dimensional simplex $x$, then $|x|$ is homeomorphic to the standard simplex $\Delta^n$. For $x,y\in K$ we have $|x|\cap|y|=|x\cap y|$ if $x\cap y\neq\varnothing$, and otherwise $|x|\cap|y|=\varnothing$.

:::{prf:theorem} Properties of the realisation
:label: thm-realisation-simplicial-complex

Let $K$ be an abstract simplicial complex.

1. Every $|x|$ with $x\in K$ is a closed subspace of $|K|$. A map from $|K|$ to a topological space is continuous if and only if its restriction to $|x|$ is continuous for every $x\in K$.
1. Let $\leq$ be a local ordering of $K$. For a simplex $y\colon[n]\to V(K)$ of $N(K,\leq)$ and a point $t\in\Delta^n$ let $q(y,t)\in|K|$ be the point with the coordinates $q(y,t)(v)=\sum_{y(i)=v}t_i$. Then $[y,t]\mapsto q(y,t)$ is a homeomorphism $|N(K,\leq)|\to|K|$.
1. The space $|K|$ is a CW complex. Its cells are the sets $\{t\in|K|\mid t\text{ has the support }x\}$ for $x\in K$, and the dimension of the cell is the dimension of $x$. In particular $|K|$ is a Hausdorff space. If $K$ is finite, then $|K|$ is compact.
1. A simplicial map $f\colon K\to L$ induces a continuous map $|f|\colon|K|\to|L|$ by $|f|(t)(w)=\sum_{f(v)=w}t(v)$. In this way the realisation is a functor.

:::

:::{prf:proof}
(1) Let $A\subseteq|x|$ be closed for the topology of $|x|$. For $x'\in K$ the set $A\cap|x'|$ is a closed subset of $|x\cap x'|$, or it is empty. The topology of $|x\cap x'|$ is induced by the topologies of $|x|$ and of $|x'|$, and $|x\cap x'|$ is closed in $|x'|$. So $A\cap|x'|$ is closed in $|x'|$. Hence $A$ is closed in $|K|$. So $|x|$ is a closed subspace of $|K|$ with the given topology. The second assertion follows from the definition of the closed sets of $|K|$.

(2) For a monotone map $\theta\colon[m]\to[n]$ and $t\in\Delta^m$ we have $q(y\circ\theta,t)=q(y,\theta_*(t))$, by the formula for $\theta_*$ in {prf:ref}`prop-realisation-standard-simplex`(1). So $q$ gives a map $\bar q\colon|N(K,\leq)|\to|K|$. By {prf:ref}`thm-realisation-cw-complex` every point of $|N(K,\leq)|$ is $[y,t]$ for exactly one pair of a nondegenerate simplex $y$ and an interior point $t$. By {prf:ref}`prop-ordered-simplicial-complex`(1) these simplices $y$ correspond to the simplices $x=y([n])$ of $K$, and then $t\mapsto q(y,t)$ is a bijection from the interior of $\Delta^n$ to the set of the points with the support $x$. So $\bar q$ is bijective.

Let $A\subseteq|K|$. By the definition of a CW complex the set $\bar q^{-1}(A)$ is closed if and only if for every nondegenerate $y$ the set of the $t\in\Delta^n$ with $q(y,t)\in A$ is closed. The map $t\mapsto q(y,t)$ is a homeomorphism from $\Delta^n$ to $|x|$ for $x=y([n])$. So this holds if and only if $A\cap|x|$ is closed for every $x\in K$, that is, if and only if $A$ is closed. Hence $\bar q$ is a homeomorphism.

(3) We choose a local ordering and apply (2) and {prf:ref}`thm-realisation-cw-complex`. If $K$ is finite, then $|K|$ is a finite union of compact subspaces.

(4) The support of $|f|(t)$ is the image under $f$ of the support of $t$, so $|f|(t)\in|L|$. The restriction of $|f|$ to $|x|$ is a continuous map to $|f(x)|$. By (1) the map $|f|$ is continuous. The equation $|g\circ f|=|g|\circ|f|$ follows from the formula.
:::

## Complexes in a vector space

:::{prf:definition} Geometric simplicial complex
:label: def-geometric-simplicial-complex

Let $E$ be a real vector space. For a set $x\subseteq E$ let $\operatorname{conv}(x)$ be its convex hull. A *geometric simplicial complex* in $E$ is an abstract simplicial complex $K$ with vertices in $E$ such that

1. every simplex $x\in K$ is an affinely independent set, and
1. $\operatorname{conv}(x)\cap\operatorname{conv}(y)\subseteq\operatorname{conv}(x\cap y)$ for all $x,y\in K$.

The *underlying space* of $K$ is the union of the sets $\operatorname{conv}(x)$ for $x\in K$.
:::

:::{prf:proposition} Geometric and abstract complexes
:label: prop-geometric-simplicial-complexes

Let $E$ be a real vector space.

1. Let $K$ be a geometric simplicial complex in $E$, and let $x,y\in K$. Then $\operatorname{conv}(x)\cap\operatorname{conv}(y)$ is empty, or it is equal to $\operatorname{conv}(x\cap y)$ and $x\cap y$ is a simplex of $K$. We have $\operatorname{conv}(x)\subseteq\operatorname{conv}(y)$ if and only if $x\subseteq y$.
1. Let $K$ be a geometric simplicial complex in $E$. The map $|K|\to E$, $t\mapsto\sum_vt(v)v$ is injective, and its image is the underlying space of $K$. If $K$ is finite and $E=\mathbb R^m$, then this map is a homeomorphism from $|K|$ to the underlying space.
1. Let $K$ be an abstract simplicial complex with vertices in $E$ such that $V(K)$ is affinely independent. Then $K$ is a geometric simplicial complex.
1. Every abstract simplicial complex $K$ is isomorphic to a geometric simplicial complex in the vector space $\mathbb R^{(V(K))}$ of the maps $V(K)\to\mathbb R$ with finite support.

:::

:::{prf:proof}
By {prf:ref}`thm-convex-hull-combinations` the points of $\operatorname{conv}(x)$ for a finite set $x$ are the sums $\sum_{v\in x}t_vv$ with $t_v\geq0$ and $\sum_{v\in x}t_v=1$. If $x$ is affinely independent, then the numbers $t_v$ are determined by the point.

(1) The set $\operatorname{conv}(x\cap y)$ is contained in $\operatorname{conv}(x)$ and in $\operatorname{conv}(y)$. So the condition in the definition gives $\operatorname{conv}(x)\cap\operatorname{conv}(y)=\operatorname{conv}(x\cap y)$. If this set is nonempty, then $x\cap y$ is a nonempty subset of $x$, and hence a simplex. If $\operatorname{conv}(x)\subseteq\operatorname{conv}(y)$, then $\operatorname{conv}(x)=\operatorname{conv}(x\cap y)$. A point $v\in x$ is the sum with $t_v=1$, so by uniqueness $v\in x\cap y$. Hence $x\subseteq y$. The converse is clear.

(2) The image is the underlying space. Let $s$ and $t$ be points of $|K|$ with the supports $x$ and $y$ and with the same image $p$. Then $p\in\operatorname{conv}(x)\cap\operatorname{conv}(y)=\operatorname{conv}(x\cap y)$. So $p$ is a sum $\sum_{v\in x\cap y}r_vv$ as above. Since $x$ is affinely independent, the coefficients of $s$ are the numbers $r_v$, and likewise for $t$. So $s=t$. If $E=\mathbb R^m$, then the map is continuous, by {prf:ref}`thm-realisation-simplicial-complex`(1). If $K$ is finite, then $|K|$ is compact, and the assertion follows from {prf:ref}`thm-compact-to-hausdorff`.

(3) Subsets of an affinely independent set are affinely independent. Let $p\in\operatorname{conv}(x)\cap\operatorname{conv}(y)$. We write $p$ as a sum with coefficients on $x$ and as a sum with coefficients on $y$. The set $x\cup y$ is affinely independent, so the coefficients agree. They vanish outside $x\cap y$. Hence $p\in\operatorname{conv}(x\cap y)$.

(4) For $v\in V(K)$ let $e_v$ be the map with $e_v(v)=1$ and $e_v(w)=0$ for $w\neq v$. The vectors $e_v$ are linearly independent, and hence they are affinely independent. So the image of $K$ under the injective map $v\mapsto e_v$ is a geometric simplicial complex by (3).
:::

## Barycentric subdivision

:::{prf:definition} Barycentric subdivision
:label: def-barycentric-subdivision

Let $K$ be an abstract simplicial complex. The *barycentric subdivision* $K'$ of $K$ is the order complex $\operatorname{Ch}(K)$ of the set $K$ with the order by inclusion. So its simplices are the nonempty finite sets $\{x_0,\dots,x_k\}$ of simplices of $K$ with $x_0\subsetneq x_1\subsetneq\dots\subsetneq x_k$. For a simplicial map $f\colon K\to L$ let $f'\colon K'\to L'$ be the simplicial map $x\mapsto f(x)$.

The *barycentre* of a simplex $x\in K$ is the point $b_x\in|K|$ with $b_x(v)=1/n_x$ for $v\in x$ and $b_x(v)=0$ for $v\notin x$, where $n_x$ is the number of the elements of $x$.
:::

:::{prf:theorem} Realisation of the barycentric subdivision
:label: thm-barycentric-subdivision

Let $K$ be an abstract simplicial complex. The map

$$
h\colon|K'|\to|K|,\qquad h(t)=\sum_{x\in K}t(x)b_x
$$

is a homeomorphism. For every simplex $x\in K$ it maps the union of the sets $|c|$ for the simplices $c$ of $K'$ that consist of faces of $x$ onto $|x|$.
:::

:::{prf:proof}
Let $c=\{x_0,\dots,x_k\}$ be a simplex of $K'$ with $x_0\subsetneq\dots\subsetneq x_k$, and let $n_j$ be the number of the elements of $x_j$. Let $t\in|K'|$ be a point with the support $c$, and let $c_j=t(x_j)/n_j>0$. A vertex $v\in x_j$ with $v\notin x_{j-1}$, where $x_{-1}=\varnothing$, has the coordinate

$$
h(t)(v)=c_j+c_{j+1}+\dots+c_k.
$$

The coordinates of the vertices outside $x_k$ are $0$, and the sum of all coordinates is $\sum_jn_jc_j=\sum_jt(x_j)=1$. So $h(t)$ is a point of $|K|$ with the support $x_k$.

*The map $h$ is bijective.* Let $s\in|K|$, and let $r_0>r_1>\dots>r_k>0$ be the different nonzero values of $s$. The sets $x_j=\{v\mid s(v)\geq r_j\}$ are nonempty subsets of the support of $s$, and $x_0\subsetneq\dots\subsetneq x_k$. Let $r_{k+1}=0$, $c_j=r_j-r_{j+1}>0$, and $t(x_j)=n_jc_j$. By the formula above the point $t$ satisfies $h(t)=s$, and $\sum_jt(x_j)=\sum_vs(v)=1$. Conversely, if $h(t)=s$, then the formula shows that the sets $x_j$ in the support of $t$ and the numbers $c_j$ are obtained from $s$ in this way. So $t$ is determined by $s$.

*The map $h$ is continuous.* Its restriction to $|c|$ is the restriction of a linear map to $|x_k|$. So we can apply {prf:ref}`thm-realisation-simplicial-complex`(1).

*The map $h$ is closed.* Let $x\in K$. The support of $h(t)$ is the greatest element of the support of $t$. So $h^{-1}(|x|)$ is the union of the sets $|c|$ for the simplices $c$ of $K'$ that consist of faces of $x$. There are only finitely many such $c$. This proves the last assertion. If $A\subseteq|K'|$ is closed, then $h(A)\cap|x|$ is the union of the finitely many sets $h(A\cap|c|)$, which are compact. So $h(A)\cap|x|$ is closed in the Hausdorff space $|x|$ for every $x$, and $h(A)$ is closed.
:::

By {prf:ref}`prop-ordered-simplicial-complex`(3) and {prf:ref}`thm-realisation-simplicial-complex`(2) the space $|K|$ is therefore homeomorphic to the realisation of the nerve of the partially ordered set of the simplices of $K$. So every space $|K|$ is homeomorphic to the realisation of the nerve of a partially ordered set. The homeomorphism $h$ is not natural. For example, let $K$ be the complex of all nonempty subsets of $\{0,1,2\}$, let $L$ be the complex of all nonempty subsets of $\{0,1\}$, and let $f\colon K\to L$ be the simplicial map with $f(0)=0$ and $f(1)=f(2)=1$. The barycentre of $\{0,1,2\}$ has the image $\frac13e_0+\frac23e_1$ under $|f|$, but $f'$ maps the vertex $\{0,1,2\}$ of $K'$ to the vertex $\{0,1\}$ of $L'$, and the barycentre of $\{0,1\}$ is $\frac12e_0+\frac12e_1$.

## Nerves of families of sets

:::{prf:definition} Nerve of a family of sets
:label: def-nerve-of-a-family

The *nerve* of a family of sets $\mathcal U=(U_i)_{i\in I}$ is the abstract simplicial complex $N(\mathcal U)$ of the nonempty finite sets $x\subseteq I$ with $\bigcap_{i\in x}U_i\neq\varnothing$. Its vertices are the elements $i\in I$ with $U_i\neq\varnothing$.
:::

:::{prf:proposition} Contiguous simplicial maps
:label: prop-contiguous-maps

Two simplicial maps $f,g\colon K\to L$ between abstract simplicial complexes are *contiguous* if $f(x)\cup g(x)\in L$ for every $x\in K$. If $f$ and $g$ are contiguous, then

$$
H\colon|K|\times[0,1]\to|L|,\qquad H(t,r)=(1-r)|f|(t)+r|g|(t)
$$

is a homotopy from $|f|$ to $|g|$.
:::

:::{prf:proof}
Let $x$ be the support of $t$. The support of $H(t,r)$ is contained in the simplex $f(x)\cup g(x)$ of $L$. So $H(t,r)$ is a point of $|L|$. By {prf:ref}`thm-realisation-simplicial-complex`(1) the map from the sum of the spaces $|x|$ to $|K|$ is a quotient map. The space $[0,1]$ is locally compact, so by {prf:ref}`thm-quotient-map-product`(1) it is enough to show that the restriction of $H$ to $|x|\times[0,1]$ is continuous for every $x\in K$. This restriction is given by polynomials in the coordinates, and its values are in the closed subspace $|f(x)\cup g(x)|$.
:::

:::{prf:proposition} Nerves of coverings
:label: prop-nerve-of-coverings

1. Let $K$ be an abstract simplicial complex. For a vertex $v$ let $\operatorname{st}(v)=\{t\in|K|\mid t(v)>0\}$ be its *open star*. The open stars form an open covering of $|K|$, and the nerve of the family $(\operatorname{st}(v))_{v\in V(K)}$ is $K$.
1. Let $\mathcal U=(U_i)_{i\in I}$ and $\mathcal W=(W_j)_{j\in J}$ be families of sets, and let $\varphi\colon J\to I$ be a map with $W_j\subseteq U_{\varphi(j)}$ for every $j\in J$. Then $\varphi$ gives a simplicial map $N(\mathcal W)\to N(\mathcal U)$. If $\psi\colon J\to I$ is another map with this property, then the maps $|\varphi|$ and $|\psi|$ from $|N(\mathcal W)|$ to $|N(\mathcal U)|$ are homotopic.

:::

:::{prf:proof}
(1) The map $|K|\to[0,1]$, $t\mapsto t(v)$ is continuous by {prf:ref}`thm-realisation-simplicial-complex`(1). So $\operatorname{st}(v)$ is open. The sum of the coordinates of a point is $1$, so every point is in an open star. Let $x$ be a nonempty finite set of vertices. If $x\in K$, then the barycentre of $x$ is in the intersection of the sets $\operatorname{st}(v)$ with $v\in x$. Conversely, if $t$ is a point of this intersection, then $x$ is contained in the support of $t$, and hence $x\in K$.

(2) Let $x\in N(\mathcal W)$, and let $p$ be a point of the intersection of the sets $W_j$ with $j\in x$. Then $p\in U_{\varphi(j)}$ and $p\in U_{\psi(j)}$ for all $j\in x$. So $\varphi(x)$, $\psi(x)$, and $\varphi(x)\cup\psi(x)$ belong to $N(\mathcal U)$. The assertion on the homotopy follows from {prf:ref}`prop-contiguous-maps`.
:::

% history

Fritsch and Piccinini write that the abstract notion of a simplicial complex appeared with full
clarity for the first time in a paper of Alexandroff from 1925, and that Alexandroff also
introduced the nerve of a covering. They also report that the different topologies on a simplicial
complex were compared by Dowker in 1952. The first example of two complexes that have homeomorphic
realisations, but no isomorphic subdivisions, was given by Milnor in 1961 (Notes to Chapter 3 of
{cite}`FritschPiccinini1990`).

Eilenberg and Steenrod introduced the word contiguous for a relation between simplicial maps that
takes the place of homotopy (Definition VI.3.1, p. 164 of {cite}`EilenbergSteenrod1952`).

The local orderings are used to define the simplicial homology of a complex, and Hatcher describes
how a simplicial complex becomes in this way a $\Delta$-complex (p. 107 of {cite}`Hatcher2002`).
The nerves of the open coverings of a space are used in the definition of the Čech cohomology
(Section 3.3, p. 257 of {cite}`Hatcher2002`). The Čech nerve of a map on [](#sec-cech-nerves)
is a simplicial object that also contains the degenerate simplices.

% formalisation-note

In Mathlib, abstract simplicial complexes and their lattices are in the folder `SimplicialComplex` of `AlgebraicTopology`, by Bolton Bailey. Geometric simplicial complexes are in the folder `SimplicialComplex` of `Analysis/Convex`. The file `Basic.lean` is by Yaël Dillies and Bhavik Mehta. The complex on a set of affinely independent points is in the file `AffineIndependentUnion.lean`, by Bolton Bailey. The realisation of an abstract complex as a topological space, the barycentric subdivision, and the nerves of families of sets are not in Mathlib at the commit used here.
