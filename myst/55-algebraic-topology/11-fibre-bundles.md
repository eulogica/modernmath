(sec-fibre-bundles)=
# Fibre bundles

A fibre bundle is a map $p\colon E\to B$ of topological spaces that looks over small open sets of $B$ like the projection of a product $B\times F$ onto $B$. All fibres of $p$ are homeomorphic to the space $F$, but $p$ need not be isomorphic to this projection. The Möbius band is an example. It is a fibre bundle over the circle whose fibres are intervals. For other fibre bundles, such as the Hopf fibration $S^3\to S^2$ with the fibre $S^1$, the space $E$ is not even homeomorphic to $B\times F$.

The projection of a fibre bundle is open, and its properties are collected in {prf:ref}`prop-fibre-bundle-projection`. A fibre bundle with a discrete fibre is the same as a covering map whose fibres all have the same cardinality. Continuity of maps into and out of a fibre bundle can be tested in local trivialisations ({prf:ref}`prop-fibre-bundle-continuity`). Two local trivialisations differ by a coordinate change, that is, by a family of homeomorphisms of the fibre ({prf:ref}`prop-coordinate-changes`). Local trivialisations over neighbouring sets can sometimes be glued together ({prf:ref}`lem-gluing-trivialisations`). It follows that every fibre bundle over the unit interval is trivial ({prf:ref}`thm-bundles-over-intervals`). {prf:ref}`ex-fibre-bundles` describes the Möbius band and the Hopf fibration. Pullbacks, products, and the construction of fibre bundles from coordinate changes are on [](#sec-fibre-bundle-constructions).

No space on this page is assumed to be connected or Hausdorff unless this is stated, and the fibre $F$ may be empty.

## Local trivialisations

:::{prf:definition} Local trivialisation
:label: def-local-trivialisation

Let $p\colon E\to B$ be a map of topological spaces, $F$ a topological space, and $U\subseteq B$ an open set such that $p^{-1}(U)$ is open in $E$. A *local trivialisation* of $p$ with fibre $F$ over $U$ is a homeomorphism $h\colon p^{-1}(U)\to U\times F$ whose first component is the restriction of $p$. The second component of $h$ is written $\hat h$. So
$$
h(e)=(p(e),\hat h(e))\qquad(e\in p^{-1}(U)).
$$
If $V\subseteq U$ is open, then $h$ restricts to a local trivialisation $p^{-1}(V)\to V\times F$ over $V$.

The map $p$ is *trivial over $U$* with fibre $F$ if it has a local trivialisation with fibre $F$ over $U$, and it is *trivial* with fibre $F$ if it is trivial over $B$.
:::

:::{prf:definition} Fibre bundle
:label: def-fibre-bundle

Let $F$ be a topological space. A *fibre bundle* with fibre $F$ is a map $p\colon E\to B$ of topological spaces such that every point of $B$ belongs to an open set over which $p$ is trivial with fibre $F$. The space $E$ is the *total space* of the fibre bundle, $B$ is its *base*, and $p$ is its *projection*. A fibre bundle with fibre $F$ is called *trivial* if it is trivial with fibre $F$.

Now let $p\colon E\to B$ be an arbitrary map of topological spaces. The *fibre over* $b\in B$ is the subspace $E_b=p^{-1}(\{b\})$ of $E$. A *section* of $p$ over a set $A\subseteq B$ is a continuous map $s\colon A\to E$ with $p(s(b))=b$ for all $b\in A$, and a *section* of $p$ is a section over $B$. An *isomorphism over $B$* from $p$ to a map $p'\colon E'\to B$ is a homeomorphism $f\colon E\to E'$ with $p'\circ f=p$. So $p$ is trivial with fibre $F$ if and only if it is isomorphic over $B$ to the projection $B\times F\to B$.
:::

:::{prf:proposition} Projection and fibres
:label: prop-fibre-bundle-projection

Let $p\colon E\to B$ be a fibre bundle with fibre $F$.

1. The map $p$ is continuous and open. If $F$ is not empty, $p$ is an open quotient map; in particular it is surjective.
1. If $h$ is a local trivialisation of $p$ with fibre $F$ over $U$ and $b\in U$, then $\hat h$ maps the fibre $E_b$ homeomorphically onto $F$. So every fibre is homeomorphic to $F$, and it is a $T_0$ space, a $T_1$ space, a Hausdorff space, or a $T_3$ space if $F$ is.
1. If $B$ is a $T_1$ space, every fibre is closed in $E$.
1. If $B$ and $F$ are Hausdorff spaces, so is $E$.
1. If $F$ is discrete, $p$ is a covering map. Conversely let $q\colon E'\to B$ be a covering map whose fibres all have the same cardinality. Then $q$ is a fibre bundle with a discrete fibre. If $B$ is connected, this holds for every covering map $q\colon E'\to B$.

:::

:::{prf:proof}
(1) The open sets $U\subseteq B$ over which $p$ is trivial with fibre $F$ cover $B$. For such a $U$ with the local trivialisation $h$, the map $p^{-1}(U)\to U$ that agrees with $p$ is the composite of the homeomorphism $h$ and the projection $U\times F\to U$. The projection is continuous ({prf:ref}`prop-product-continuity`(1)) and open ({prf:ref}`prop-product-sections`(4)), and it is surjective if $F$ is not empty. The sets $p^{-1}(U)$ are open and cover $E$, so $p$ is continuous ({prf:ref}`prop-pasting`(1)), and it is open by {prf:ref}`prop-local-on-the-target`(2).

(2) The homeomorphism $h$ maps $E_b$ onto $\{b\}\times F$, and the projection of $\{b\}\times F$ onto $F$ is a homeomorphism ({prf:ref}`prop-product-sections`(2)).

(3) The set $\{b\}$ is closed in $B$, and $p$ is continuous.

(4) Let $e\neq e'$ be points of $E$. If $p(e)\neq p(e')$, then $p(e)$ and $p(e')$ have disjoint neighbourhoods, and the inverse images of these are disjoint neighbourhoods of $e$ and $e'$. If $p(e)=p(e')$, then both points belong to an open set $p^{-1}(U)$ that is homeomorphic to $U\times F$. This is a Hausdorff space, so $e$ and $e'$ have disjoint neighbourhoods in it.

(5) By {prf:ref}`prop-local-triviality`(1) an open set $U\subseteq B$ is evenly covered by a map $q$ if and only if $q$ is trivial over $U$ with a discrete fibre. This gives the first assertion. Let $q$ be a covering map whose fibres all have the cardinality of a discrete space $F$. If $q$ is trivial over an open set $U\neq\emptyset$ with the discrete fibre $F'$, then $F'$ has the cardinality of the fibres of $q$ over the points of $U$ ({prf:ref}`prop-local-triviality`(1)). So it is homeomorphic to $F$, and $q$ is trivial over $U$ with fibre $F$. If $B$ is connected, the fibres of $q$ all have the same cardinality ({prf:ref}`prop-local-triviality`(3)).
:::

:::{prf:proposition} Continuity in local trivialisations
:label: prop-fibre-bundle-continuity

Let $p\colon E\to B$ be a map of topological spaces, $h$ a local trivialisation of $p$ with fibre $F$ over $U$, and $X$ a topological space.

1. Let $f\colon X\to E$ be a map and $x_0\in X$ a point with $p(f(x_0))\in U$. Then $f$ is continuous at $x_0$ if and only if $p\circ f$ is continuous at $x_0$ and the map $x\mapsto\hat h(f(x))$ from the subspace $(p\circ f)^{-1}(U)$ of $X$ to $F$ is continuous at $x_0$.
1. Let $s\colon B\to E$ be a map with $p(s(b))=b$ for all $b\in B$, and let $b_0\in U$. Then $s$ is continuous at $b_0$ if and only if the map $b\mapsto\hat h(s(b))$ from $U$ to $F$ is continuous at $b_0$.
1. A map $g\colon E\to X$ is continuous on $p^{-1}(U)$ if and only if $g\circ h^{-1}\colon U\times F\to X$ is continuous.

:::

:::{prf:proof}
(1) Let $D=(p\circ f)^{-1}(U)=f^{-1}(p^{-1}(U))$. The map $p$ is continuous on the open set $p^{-1}(U)$, since it is the first component of $h$ there. If $f$ is continuous at $x_0$, then $D$ is a neighbourhood of $x_0$, and the maps $p\circ f$ and $x\mapsto\hat h(f(x))$ on $D$ are continuous at $x_0$. So $p\circ f\colon X\to B$ is continuous at $x_0$ ({prf:ref}`prop-relative-continuity`(2)). Conversely let the two maps be continuous at $x_0$. Again $D$ is a neighbourhood of $x_0$. The map $D\to U\times F$, $x\mapsto h(f(x))$, is continuous at $x_0$ by {prf:ref}`prop-product-continuity`(1). We apply $h^{-1}$ and see that the restriction of $f$ to $D$ is continuous at $x_0$, and so is $f$.

(2) This is (1) for $X=B$ and $f=s$, since $p\circ s$ is the identity of $B$.

(3) The map $g$ is continuous on $p^{-1}(U)$ if and only if its restriction to this subspace is continuous ({prf:ref}`prop-subspace-maps`(3)), and $h$ is a homeomorphism.
:::

:::{prf:proposition} Coordinate changes
:label: prop-coordinate-changes

Let $p\colon E\to B$ be a map of topological spaces, and let $h_i$ be a local trivialisation of $p$ with fibre $F$ over an open set $U_i\subseteq B$ for every element $i$ of a set $I$. For $i,j\in I$ there is a unique map $\theta_{ij}\colon(U_i\cap U_j)\times F\to F$ with
$$
h_j(h_i^{-1}(b,v))=(b,\theta_{ij}(b,v))\qquad(b\in U_i\cap U_j,\ v\in F).
$$
It is called the *coordinate change* from $h_i$ to $h_j$. It is continuous, and the following identities hold for all $i,j,k\in I$ and $v\in F$:

- (i) $\theta_{ii}(b,v)=v$ for $b\in U_i$;
- (ii) $\theta_{jk}(b,\theta_{ij}(b,v))=\theta_{ik}(b,v)$ for $b\in U_i\cap U_j\cap U_k$.

For $b\in U_i\cap U_j$ the map $\theta_{ij}(b,\cdot)\colon F\to F$ is a homeomorphism with the inverse $\theta_{ji}(b,\cdot)$, and we have $\theta_{ij}(b,\hat h_i(e))=\hat h_j(e)$ for every $e\in E_b$.
:::

:::{prf:proof}
The map $h_j\circ h_i^{-1}$ is a homeomorphism of $(U_i\cap U_j)\times F$ onto itself, and its first component is the projection, because the first components of $h_i$ and $h_j$ agree with $p$. So $\theta_{ij}$ is its second component, which is continuous. The identities (i) and (ii) follow from $h_i\circ h_i^{-1}=\mathrm{id}$ and $(h_k\circ h_j^{-1})\circ(h_j\circ h_i^{-1})=h_k\circ h_i^{-1}$. By (i) and (ii) the maps $\theta_{ij}(b,\cdot)$ and $\theta_{ji}(b,\cdot)$ are inverse to each other, and they are continuous ({prf:ref}`prop-product-sections`(3)). The last assertion is the definition of $\theta_{ij}$ for $h_i(e)=(b,\hat h_i(e))$.
:::

## Bundles over intervals

:::{prf:lemma} Gluing local trivialisations
:label: lem-gluing-trivialisations

Let $p\colon E\to B$ be a map of topological spaces with local trivialisations $h$ over $U$ and $h'$ over $U'$ with the same fibre $F$. Let $W\subseteq B$ be an open set that is the union of two sets $A\subseteq U$ and $A'\subseteq U'$ that are closed in $W$. Suppose that $A\cap A'=\emptyset$, or that there is a continuous map $r\colon A'\to A\cap A'$ with $r(b)=b$ for all $b\in A\cap A'$. Then $p$ has a local trivialisation with fibre $F$ over $W$ that agrees with $h$ on $p^{-1}(A)$.
:::

:::{prf:proof}
Since $W=(W\cap U)\cup(W\cap U')$, and $p$ is continuous on the open sets $p^{-1}(U)$ and $p^{-1}(U')$, the set $p^{-1}(W)$ is open in $E$, and $p$ is continuous on it. Let $\theta$ be the coordinate change from $h'$ to $h$, and $\theta'$ that from $h$ to $h'$ ({prf:ref}`prop-coordinate-changes`). For $b\in A'$ and $v\in F$ let $\lambda(b,v)=\theta(r(b),v)$ and $\lambda'(b,v)=\theta'(r(b),v)$. If $A\cap A'=\emptyset$, let $\lambda(b,v)=\lambda'(b,v)=v$ instead. The maps $\lambda,\lambda'\colon A'\times F\to F$ are continuous, and $\lambda(b,\cdot)$ and $\lambda'(b,\cdot)$ are inverse to each other. We define $g\colon p^{-1}(W)\to W\times F$ and $g'\colon W\times F\to p^{-1}(W)$ by
$$
g(e)=\begin{cases}h(e)&\text{if }p(e)\in A,\\(p(e),\lambda(p(e),\hat h'(e)))&\text{if }p(e)\in A',\end{cases}\qquad
g'(b,v)=\begin{cases}h^{-1}(b,v)&\text{if }b\in A,\\h'^{-1}(b,\lambda'(b,v))&\text{if }b\in A'.\end{cases}
$$
Let $b=p(e)\in A\cap A'$. Then $r(b)=b$, so $\lambda(b,\hat h'(e))=\theta(b,\hat h'(e))=\hat h(e)$ and $h'^{-1}(b,\lambda'(b,v))=h'^{-1}(b,\theta'(b,v))=h^{-1}(b,v)$. So $g$ and $g'$ are well defined. They are continuous on the inverse images of the closed sets $A$ and $A'$ of $W$, hence continuous ({prf:ref}`prop-pasting`(2)). They are inverse to each other, and the first component of $g$ is $p$.
:::

:::{prf:theorem} Bundles over intervals
:label: thm-bundles-over-intervals

Let $F$ be a topological space.

1. Let $B$ be a linearly ordered space that is Dedekind complete, and let $p\colon E\to B$ be a fibre bundle with fibre $F$. For all $a\le b$ in $B$ the map $p$ is trivial with fibre $F$ over an open set that contains the interval $[a,b]$.
1. Let $B$ be a topological space and $p\colon E\to B\times[0,1]$ a fibre bundle with fibre $F$. Every point of $B$ has an open neighbourhood $V$ such that $p$ is trivial with fibre $F$ over $V\times[0,1]$.
1. Every fibre bundle over $[0,1]$ is trivial.

:::

:::{prf:proof}
We begin with a remark on open sets. Let $c$ be a point of a linearly ordered space, and let $O$ and $O'$ be open sets with $c\in O\cap O'$. Then the set $\{x\in O:x\le c\}\cup\{x\in O':x\ge c\}$ is open, since it is the union of the open sets $\{x\in O:x<c\}$, $\{x\in O':x>c\}$, and $O\cap O'$.

(1) Let $S$ be the set of all $x\in[a,b]$ such that $p$ is trivial with fibre $F$ over an open set that contains $[a,x]$. Then $a\in S$, and $b$ is an upper bound of $S$. So $S$ has a supremum $c\in[a,b]$.

We show that $c\in S$. We may assume that $c>a$. Let $h'$ be a local trivialisation over an open set $U'$ with $c\in U'$. There is a point $a'<c$ with $(a',c]\subseteq U'$ ({prf:ref}`prop-order-topology-base`(2)), and there is a $d\in S$ with $a'<d\le c$. Let $h$ be a local trivialisation over an open set $U$ that contains $[a,d]$. We apply {prf:ref}`lem-gluing-trivialisations` to the sets $A=\{x\in U:x\le d\}$ and $A'=\{x\in U':x\ge d\}$ and to the constant map $r$ with value $d$. By the remark $W=A\cup A'$ is open. The sets $A$ and $A'$ are the intersections of $W$ with $\{x:x\le d\}$ and $\{x:x\ge d\}$, so they are closed in $W$. So $p$ is trivial over $W$, and $W$ contains $[a,d]\cup[d,c]=[a,c]$.

Now suppose that $c<b$. Let $h$ be a local trivialisation over an open set $U$ that contains $[a,c]$. By {prf:ref}`prop-order-topology-base`(2) there is a $d\in(c,b]$ with $[c,d)\subseteq U$. If there is a point $x\in(c,d)$, then $[a,x]\subseteq U$ and $x\in S$, contrary to the choice of $c$. Otherwise $(c,d)=\emptyset$. Let $h'$ be a local trivialisation over an open set $U'$ with $d\in U'$. The sets $A=\{x\in U:x<d\}$ and $A'=\{x\in U':x>c\}$ are open and disjoint, so they are closed in $W=A\cup A'$. By {prf:ref}`lem-gluing-trivialisations` the map $p$ is trivial over $W$, which contains $[a,c]\cup\{d\}=[a,d]$. So $d\in S$, contrary to the choice of $c$. Hence $c=b$ and $b\in S$.

(2) Let $x\in B$. For every $t\in[0,1]$ there are an open neighbourhood $V_t$ of $x$ and an open set $O_t\subseteq[0,1]$ with $t\in O_t$ such that $p$ is trivial over $V_t\times O_t$ ({prf:ref}`prop-product-topology`(2)). By {prf:ref}`thm-lebesgue-number` there are an integer $n\ge1$ and points $t_1,\dots,t_n\in[0,1]$ such that $[(k-1)/n,k/n]\subseteq O_{t_k}$ for $k=1,\dots,n$. Let $V=V_{t_1}\cap\dots\cap V_{t_n}$ and $P_k=O_{t_k}$. We show by induction on $k$ that $p$ is trivial over $V\times J$ for some open set $J\subseteq[0,1]$ that contains $[0,k/n]$. For $k=1$ we take $J=P_1$. Suppose that this holds for some $k<n$ with the set $J$, and let $c=k/n$. We have $c\in J\cap P_{k+1}$. We apply {prf:ref}`lem-gluing-trivialisations` to the sets
$$
A=V\times\{t\in J:t\le c\}\qquad\text{and}\qquad A'=V\times\{t\in P_{k+1}:t\ge c\}
$$
and to the map $r(y,t)=(y,c)$. Their union is $V\times J'$, where $J'\subseteq[0,1]$ is open by the remark and contains $[0,(k+1)/n]$. They are closed in it, since they are given by the conditions $t\le c$ and $t\ge c$. For $k=n$ we have $J=[0,1]$.

(3) This is (2) for a space $B$ that consists of one point.
:::

## Examples

:::{prf:example} The Möbius band and the Hopf fibration
:label: ex-fibre-bundles

Let $S^1=\{z\in\mathbb{C}:|z|=1\}$.

(1) The map $\mathbb{C}\setminus\{0\}\to(0,\infty)$, $z\mapsto|z|$, is trivial with fibre $S^1$, and $z\mapsto(|z|,z/|z|)$ is a homeomorphism as in {prf:ref}`def-local-trivialisation`. The map $\mathbb{C}\to\mathbb{R}$ that sends a number to its real part is trivial with fibre $\mathbb{R}$.

(2) The *Möbius band* is the subspace
$$
M=\{(z,w)\in S^1\times\mathbb{C}:|w|\le1,\ w^2=|w|^2z\}
$$
of $S^1\times\mathbb{C}$. Let $p\colon M\to S^1$ be the projection $(z,w)\mapsto z$. If $\zeta$ is a square root of $z\in S^1$, then the condition $w^2=|w|^2z$ says that $w\bar\zeta$ is real. So the fibre of $p$ over $z$ consists of the points $(z,t\zeta)$ with $t\in[-1,1]$. Let $z_0\in S^1$ and $U=S^1\setminus\{z_0\}$. By {prf:ref}`ex-covering-maps`(1) there is a continuous function $\varphi\colon U\to\mathbb{R}$ with $z=e^{2\pi i\varphi(z)}$ for all $z\in U$. Then $\sigma(z)=e^{\pi i\varphi(z)}$ is a continuous square root of $z\in U$, and
$$
p^{-1}(U)\to U\times[-1,1],\qquad(z,w)\mapsto(z,w\overline{\sigma(z)}),
$$
is a local trivialisation of $p$ over $U$; its inverse is $(z,t)\mapsto(z,t\sigma(z))$. So $p$ is a fibre bundle with fibre $[-1,1]$.

It is not trivial. Suppose that $h\colon M\to S^1\times[-1,1]$ is a local trivialisation over $S^1$. For every $z\in S^1$ the map $\hat h$ sends the fibre over $z$, a segment, homeomorphically onto $[-1,1]$ ({prf:ref}`prop-fibre-bundle-projection`(2)). The endpoints of a segment are the points whose complement in the segment is connected. So $\hat h$ maps the set $M'=\{(z,w)\in M:|w|=1\}$ of all endpoints onto $\{-1,1\}$. But $M'$ is the image of $S^1$ under the continuous map $\zeta\mapsto(\zeta^2,\zeta)$, so it is connected, and $\{-1,1\}$ is not.

(3) Let $S^3=\{(z,w)\in\mathbb{C}^2:|z|^2+|w|^2=1\}$ and $S^2=\{(x,t)\in\mathbb{C}\times\mathbb{R}:|x|^2+t^2=1\}$. The *Hopf fibration* is the map
$$
p\colon S^3\to S^2,\qquad p(z,w)=(2z\bar w,\ |z|^2-|w|^2).
$$
It has values in $S^2$ because $4|z|^2|w|^2+(|z|^2-|w|^2)^2=(|z|^2+|w|^2)^2$. It is a fibre bundle with fibre $S^1$. Let $U$ be the set of all $(x,t)\in S^2$ with $t\ne-1$, and $U'$ that of all $(x,t)$ with $t\neq1$. Since $|z|^2-|w|^2=2|z|^2-1=1-2|w|^2$, the set $p^{-1}(U)$ consists of the points with $z\ne0$, and $p^{-1}(U')$ of those with $w\neq0$. The maps
$$
h(z,w)=(p(z,w),z/|z|)\qquad\text{and}\qquad h'(z,w)=(p(z,w),w/|w|)
$$
are local trivialisations over $U$ and $U'$. Their inverses are
$$
(x,t,u)\mapsto\Bigl(\rho u,\frac{\bar xu}{2\rho}\Bigr)\quad\text{with }\rho=\sqrt{\tfrac{1+t}2}\qquad\text{and}\qquad
(x,t,u)\mapsto\Bigl(\frac{xu}{2\rho'},\rho'u\Bigr)\quad\text{with }\rho'=\sqrt{\tfrac{1-t}2}.
$$
The coordinate change from $h$ to $h'$ is $((x,t),u)\mapsto(\bar x/|x|)\,u$. The Hopf fibration is not trivial. The sphere $S^3$ is simply connected ({prf:ref}`thm-spheres-connected`), and the fundamental group of $S^2\times S^1$ is not trivial by {prf:ref}`prop-fundamental-group-products` and {prf:ref}`cor-punctured-plane`(2). So $S^3$ is not homeomorphic to $S^2\times S^1$.

(4) A continuous map all of whose fibres are homeomorphic to each other need not be a fibre bundle. Let $X$ be the set $\mathbb{R}$ with the discrete topology. The identity map $X\to\mathbb{R}$ is continuous, and its fibres consist of one point. It is not open, so it is not a fibre bundle ({prf:ref}`prop-fibre-bundle-projection`(1)).
:::

% history

The early history of fibre bundles is told by Zisman {cite:p}`Zisman1999`, whose account is
followed here. In 1931 Hopf introduced the map of {prf:ref}`ex-fibre-bundles`(3) in a paper on the
maps from the three-dimensional sphere to the two-dimensional sphere. He showed that the inverse
image of every point is a great circle and that the map is not homotopic to a constant map
(Theorem Ia and pp. 654–656 of {cite}`Hopf1931`). In 1932 Seifert introduced the term “gefaserter
Raum” for a three-dimensional manifold that is divided into circles, with an axiom on the form of
the neighbourhoods of these circles. The projection onto the space of the circles is a fibre
bundle only in special cases (pp. 607–608 of {cite}`Zisman1999`).

Whitney published three papers on bundles of spheres between 1935 and 1940. The terms base and
total space appeared for the first time in the paper of 1935, and there he remarks that sphere
spaces are products locally, but not always in the large (p. 609 of {cite}`Zisman1999`). In 1939
Feldbau allowed compact manifolds as fibres and proved that every fibre bundle over a simplex is
trivial. In the proof the simplex is subdivided, and a lemma says that a bundle over the union of
two simplices with a common face is trivial if it is trivial over each of them (p. 611 of
{cite}`Zisman1999`). The proof of {prf:ref}`thm-bundles-over-intervals` uses the same idea for
intervals.

Ehresmann and Feldbau gave the first general definition of a fibre bundle with a structure group
in 1941 (p. 611 of {cite}`Zisman1999`). They suppose that the total space is connected, and remark
that the definition only asks for local trivialisations if the group consists of all homeomorphisms
of the fibre (pp. 945–946 of {cite}`EhresmannFeldbau1941`). A paper of Steenrod on the classification of sphere
bundles, which he wrote in 1943, begins with a definition of fibre bundles, and his book of 1951
was the first on the subject (pp. 612 and 617–618 of {cite}`Zisman1999`).

The text follows the books of tom Dieck (Section 3.1 of {cite}`tomDieck2008`), Spanier (Chapter 2,
Section 7 of {cite}`Spanier1966`), and Husemoller (Chapter 2, Sections 1, 3, and 6, and Chapter 5,
Section 2 of {cite}`Husemoller1994`). In tom Dieck's book the map $p$ is surjective, and its
fibres need not all be homeomorphic to each other. {prf:ref}`lem-gluing-trivialisations` is a form
of the argument in his proof of {prf:ref}`thm-bundles-over-intervals`(2), and Husemoller has a
similar lemma for vector bundles (Chapter 3, Lemma 4.1 of {cite}`Husemoller1994`). The Möbius band
appears as a line bundle in Hatcher's notes on vector bundles (Section 1.1 of
{cite}`Hatcher2017`).

% formalisation-note

The statements are formalised in Mathlib. The file `Topology/FiberBundle/Basic.lean` is by Sébastien Gouëzel, Floris van Doorn, and Heather Macbeth, and `Topology/FiberBundle/Trivialization.lean` and `Topology/FiberBundle/IsHomeomorphicTrivialBundle.lean` are by Sébastien Gouëzel. In Mathlib the fibres of a fibre bundle are given as a family of topological spaces $E_b$, the total space is the set of all pairs $(b,e)$ with $e\in E_b$, and a set of local trivialisations and the choice of one of them for every point of $B$ are part of the structure. The first assertion of {prf:ref}`prop-fibre-bundle-projection`(5) is in `Topology/Covering/Basic.lean`, and the second map of {prf:ref}`ex-fibre-bundles`(1) is in `Analysis/Complex/ReImTopology.lean`. The files do not contain {prf:ref}`prop-fibre-bundle-projection`(4), the converse in {prf:ref}`prop-fibre-bundle-projection`(5), {prf:ref}`thm-bundles-over-intervals`(2), or the rest of {prf:ref}`ex-fibre-bundles`. {prf:ref}`lem-gluing-trivialisations` is there for a linearly ordered base and for disjoint sets.
