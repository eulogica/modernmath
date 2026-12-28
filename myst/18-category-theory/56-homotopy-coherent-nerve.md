(sec-homotopy-coherent-nerve)=
# The homotopy coherent nerve

The homotopy coherent nerve turns a simplicial category into a simplicial set. Its simplices are the diagrams that commute up to homotopies, where these homotopies are part of the data and are themselves compatible up to higher homotopies. If the simplicial sets of morphisms are Kan complexes, then the homotopy coherent nerve is a quasicategory.

For example, a simplex of dimension two of the homotopy coherent nerve of a small simplicial category of topological spaces consists of continuous maps $f\colon X\to Y$, $g\colon Y\to Z$, and $l\colon X\to Z$ and of a homotopy from $l$ to $g\circ f$. The Kan complexes give the quasicategory of spaces, which has the same role for quasicategories as the category of sets has for categories.

This page contains the following statements.

* {prf:ref}`def-simplicial-thickening` introduces the simplicial thickening of a linearly ordered set, and {prf:ref}`prop-simplicial-thickening-cubes` describes it by cubes.
* {prf:ref}`def-homotopy-coherent-nerve` introduces the homotopy coherent nerve, and {prf:ref}`prop-coherent-nerve-low-dimensions` describes its simplices of low dimension.
* {prf:ref}`thm-coherent-nerve-extensions` describes the extensions of simplicial maps from horns and boundaries.
* {prf:ref}`thm-coherent-nerve-quasicategory` shows that the homotopy coherent nerve of a locally Kan simplicial category is a quasicategory.
* {prf:ref}`thm-coherent-nerve-homotopy-category` computes its homotopy category and its isomorphisms.
* {prf:ref}`prop-quasicategory-of-spaces` treats the quasicategories that belong to Kan complexes and to topological spaces.

We use the notation of {prf:ref}`def-simplicial-set`. An edge $e$ of a simplicial set leads from the vertex $d_1e$ to the vertex $d_0e$. A locally small category is regarded as a simplicial category with constant simplicial sets of morphisms ({prf:ref}`prop-simplicial-category-examples`(4)). The simplices of the nerve $NP$ of a partially ordered set $P$ are the monotone maps $[m]\to P$, which are written as sequences $S_0\leq\dots\leq S_m$ in $P$.

## The simplicial thickening of a linearly ordered set

:::{prf:definition} Simplicial thickening
:label: def-simplicial-thickening

Let $Q$ be a linearly ordered set. For $p\leq q$ in $Q$ let $P_Q(p,q)$ be the set of the subsets $S$ of $\{r\in Q\mid p\leq r\leq q\}$ with $p\in S$ and $q\in S$, ordered by inclusion. The *simplicial thickening* of $Q$ is the simplicial category $\mathfrak C[Q]$ whose objects are the elements of $Q$, with

$$
\operatorname{Map}_{\mathfrak C[Q]}(p,q)=\begin{cases}N(P_Q(p,q))&\text{if }p\leq q,\\\varnothing&\text{otherwise.}\end{cases}
$$

For $p\leq q\leq r$ the composition is the nerve of the monotone map $P_Q(q,r)\times P_Q(p,q)\to P_Q(p,r)$, $(T,S)\mapsto S\cup T$. The identity of $p$ is the vertex $\{p\}$.

For a monotone map $u\colon Q\to R$ let $\mathfrak C[u]\colon\mathfrak C[Q]\to\mathfrak C[R]$ be the simplicial functor with $p\mapsto u(p)$ that is given on the simplicial sets of morphisms by the nerves of the maps $S\mapsto u(S)$. For $Q=[n]$ we write $\mathfrak C[n]$.
:::

The union of sets is associative, and $\{p\}\cup S=S$ for $S\in P_Q(p,q)$. So $\mathfrak C[Q]$ is a simplicial category. The image under $u$ of a union is the union of the images, so $\mathfrak C[u]$ is a simplicial functor. Clearly $\mathfrak C[vu]=\mathfrak C[v]\,\mathfrak C[u]$, and $\mathfrak C$ is a functor from linearly ordered sets to simplicial categories. If $u$ is the inclusion of a subset $R'$ of $R$, then $\mathfrak C[u]$ is injective on simplices, and we regard $\mathfrak C[R']$ as a part of $\mathfrak C[R]$.

:::{prf:proposition} Cubes in the simplicial thickening
:label: prop-simplicial-thickening-cubes

Let $p\leq q$ be elements of a linearly ordered set $Q$, and let $I$ be the set of the $r\in Q$ with $p<r<q$. We assume that $I$ is finite.

1. There is an isomorphism $\operatorname{Map}_{\mathfrak C[Q]}(p,q)\cong\Delta[1]^I$. It sends a chain $S_0\subseteq\dots\subseteq S_m$ to the family $(x_r)_{r\in I}$ of the monotone maps $x_r\colon[m]\to[1]$ with $x_r(i)=1$ if and only if $r\in S_i$.
1. Let $r\in I$. The composition is an isomorphism from $\operatorname{Map}_{\mathfrak C[Q]}(r,q)\times\operatorname{Map}_{\mathfrak C[Q]}(p,r)$ to the simplicial subset of $\operatorname{Map}_{\mathfrak C[Q]}(p,q)$ that corresponds to the face $\{x\mid x_r=1\}$ of the cube. The inverse sends $(S_i)$ to the pair of the chains $(S_i\cap[r,q])$ and $(S_i\cap[p,r])$.
1. The simplicial set $\operatorname{Map}_{\mathfrak C[Q]}(p,q)$ is contractible.

Here $[p,r]=\{s\in Q\mid p\leq s\leq r\}$ and $[r,q]=\{s\in Q\mid r\leq s\leq q\}$.
:::

:::{prf:proof}
(1) The rule $S\mapsto S\cap I$ is an isomorphism from $P_Q(p,q)$ to the partially ordered set of all subsets of $I$ if $p<q$, and this partially ordered set is isomorphic to $[1]^I$ by the characteristic functions. If $p=q$, then $I=\varnothing$ and $P_Q(p,q)$ has one element. The nerve turns products into products by {prf:ref}`prop-nerve-preorders`(3), and $N[1]=\Delta[1]$.

(2) The map $(T,S)\mapsto S\cup T$ is an isomorphism from $P_Q(r,q)\times P_Q(p,r)$ to the partially ordered set of the elements of $P_Q(p,q)$ that contain $r$, and its inverse is $S\mapsto(S\cap[r,q],S\cap[p,r])$. We take nerves.

(3) The partially ordered set $P_Q(p,q)$ has the smallest element $\{p,q\}$, which is an initial object of the corresponding category. So the nerve is contractible by {prf:ref}`prop-natural-transformation-homotopy`(3).
:::

## The homotopy coherent nerve

:::{prf:definition} Homotopy coherent nerve
:label: def-homotopy-coherent-nerve

Let $\mathcal C$ be a small simplicial category. The *homotopy coherent nerve*, or *simplicial nerve*, of $\mathcal C$ is the simplicial set $N_\Delta\mathcal C$ whose $n$-simplices are the simplicial functors $\mathfrak C[n]\to\mathcal C$, where $\theta^*F=F\circ\mathfrak C[\theta]$ for a monotone map $\theta\colon[m]\to[n]$. A simplicial functor $G\colon\mathcal C\to\mathcal D$ gives the simplicial map $N_\Delta G\colon N_\Delta\mathcal C\to N_\Delta\mathcal D$, $F\mapsto G\circ F$.
:::

:::{prf:proposition} Simplices of low dimension
:label: prop-coherent-nerve-low-dimensions

Let $\mathcal C$ be a small simplicial category.

1. The vertices of $N_\Delta\mathcal C$ are the objects of $\mathcal C$. The edges of $N_\Delta\mathcal C$ from $x$ to $y$ are the morphisms $x\to y$ of the underlying category $\mathcal C_0$. The degenerate edge of $x$ is $1_x$.
1. Let $f\colon x\to y$, $g\colon y\to z$, and $l\colon x\to z$ be morphisms of $\mathcal C_0$. The $2$-simplices $w$ of $N_\Delta\mathcal C$ with $d_2w=f$, $d_0w=g$, and $d_1w=l$ correspond to the homotopies from $l$ to $g\circ f$, that is, to the edges of $\operatorname{Map}_{\mathcal C}(x,z)$ from $l$ to $g\circ f$.
1. There is an injective simplicial map $N(\mathcal C_0)\to N_\Delta\mathcal C$ that is the identity on vertices and edges. If the simplicial sets $\operatorname{Map}_{\mathcal C}(x,y)$ are constant, then it is an isomorphism. So the homotopy coherent nerve of a small category is its nerve.

:::

:::{prf:proof}
(1) The simplicial category $\mathfrak C[0]$ has one object and only the degenerate simplices of its identity as morphisms. In $\mathfrak C[1]$ there is in addition the simplicial set $\operatorname{Map}(0,1)\cong\Delta[0]$ with the vertex $\{0,1\}$. So a simplicial functor $F\colon\mathfrak C[1]\to\mathcal C$ is given by the objects $F(0)$ and $F(1)$ and by a vertex of $\operatorname{Map}_{\mathcal C}(F(0),F(1))$. The simplicial functor $\mathfrak C[1]\to\mathfrak C[0]$ sends $\{0,1\}$ to the identity.

(2) By {prf:ref}`prop-simplicial-thickening-cubes`(1) the simplicial set $\operatorname{Map}_{\mathfrak C[2]}(0,2)$ is isomorphic to $\Delta[1]$. Its edge from the vertex $\{0,2\}$ to the vertex $\{0,1,2\}$ is the only nondegenerate one, and $\{0,1,2\}$ is the composite of $\{1,2\}$ and $\{0,1\}$. So a simplicial functor $F\colon\mathfrak C[2]\to\mathcal C$ is given by three objects, by the values $f$, $g$, and $l$ on $\{0,1\}$, $\{1,2\}$, and $\{0,2\}$, and by an edge from $l$ to $g\circ f$. The faces of $F$ are its restrictions to $\mathfrak C[S]$ for the subsets $S$ of $[2]$ with two elements.

(3) There is a simplicial functor $\pi\colon\mathfrak C[n]\to[n]$ to the category $[n]$ that is the identity on objects and sends all simplices of $\operatorname{Map}(p,q)$ to the morphism $p\to q$. It is compatible with monotone maps. The simplicial functors from the category $[n]$ to $\mathcal C$ are the functors $[n]\to\mathcal C_0$ by {prf:ref}`prop-simplicial-category-examples`(4). So $x\mapsto x\circ\pi$ is a simplicial map $N(\mathcal C_0)\to N_\Delta\mathcal C$. By (1) and {prf:ref}`prop-nerve-faces-degeneracies` it is the identity on vertices and edges, and it is injective because $\pi$ is surjective on morphisms. Let the simplicial sets of morphisms of $\mathcal C$ be constant. In the simplicial sets $\operatorname{Map}_{\mathfrak C[n]}(p,q)$ with $p\leq q$ there is an edge from the vertex $\{p,q\}$ to every vertex, so they are connected, and by {prf:ref}`prop-simplicial-connected-components`(2) every simplicial map from them to a constant simplicial set is constant. Hence every simplicial functor $\mathfrak C[n]\to\mathcal C$ factors through $\pi$, and the map is an isomorphism.
:::

:::{prf:theorem} Extensions to a simplex of the homotopy coherent nerve
:label: thm-coherent-nerve-extensions

Let $\mathcal C$ be a small simplicial category, and let $n\geq2$. Let $A$ be the boundary $\partial\Delta[n]$ or a horn $\Lambda_k[n]$ with $0<k<n$, and let $g\colon A\to N_\Delta\mathcal C$ be a simplicial map with the values $x_0,\dots,x_n$ on the vertices. Let $I=\{1,\dots,n-1\}$, and let $W=\operatorname{Map}_{\mathfrak C[n]}(0,n)$, which we identify with $\Delta[1]^I$. For $q\in I$ let

$$
C_q=\{x\in W\mid x_q=1\},\qquad D_q=\{x\in W\mid x_q=0\}.
$$

Let $W_A$ be the union of all $C_q$ and all $D_q$ with $q\in I$ if $A=\partial\Delta[n]$, and the union of all $C_q$ with $q\in I$ and all $D_q$ with $q\in I\setminus\{k\}$ if $A=\Lambda_k[n]$. Then $g$ determines a simplicial map $a_g\colon W_A\to\operatorname{Map}_{\mathcal C}(x_0,x_n)$ such that the following holds. The extensions of $g$ to a simplicial map $\Delta[n]\to N_\Delta\mathcal C$ correspond bijectively to the extensions of $a_g$ to a simplicial map $W\to\operatorname{Map}_{\mathcal C}(x_0,x_n)$. The bijection sends an $n$-simplex $F\colon\mathfrak C[n]\to\mathcal C$ to its values on $\operatorname{Map}_{\mathfrak C[n]}(0,n)$.
:::

:::{prf:proof}
*The data of $g$.* Let $\mathcal S$ be the set of the nonempty subsets $S$ of $[n]$ with $\Delta[S]\subseteq A$. By {prf:ref}`prop-boundary-union-of-facets`(1) a nonempty set $S$ belongs to $\mathcal S$ if and only if $S\neq[n]$ in the case of the boundary, and $S\cup\{k\}\neq[n]$ in the case of the horn. By {prf:ref}`prop-simplex-faces`(2) and {prf:ref}`prop-simplicial-yoneda` the restriction of $g$ to $\Delta[S]$ is a simplicial functor $G_S\colon\mathfrak C[S]\to\mathcal C$, and $G_T$ is the restriction of $G_S$ if $T\subseteq S$. An $n$-simplex $F\colon\mathfrak C[n]\to\mathcal C$ extends $g$ if and only if its restriction to $\mathfrak C[S]$ is $G_S$ for all $S\in\mathcal S$. All $G_S$ send $p\in S$ to $x_p$.

Let $p\leq q$ in $[n]$ with $(p,q)\neq(0,n)$, and let $[p,q]$ be the set of the integers between $p$ and $q$. This set belongs to $\mathcal S$, because it does not contain $0$ if $p>0$ and does not contain $n$ if $q<n$, and $k$ is different from $0$ and $n$ in the case of the horn. Let

$$
G_{pq}\colon\operatorname{Map}_{\mathfrak C[n]}(p,q)\longrightarrow\operatorname{Map}_{\mathcal C}(x_p,x_q)
$$

be the map that is given by $G_{[p,q]}$. We need two properties of these maps.

(i) If $p\leq q\leq r$ and $(p,r)\neq(0,n)$, then $G_{pr}(T\circ S)=G_{qr}(T)\circ G_{pq}(S)$ for simplices $S$ of $\operatorname{Map}_{\mathfrak C[n]}(p,q)$ and $T$ of $\operatorname{Map}_{\mathfrak C[n]}(q,r)$ of the same dimension. Indeed, $G_{[p,r]}$ is a simplicial functor, and its restrictions to $\mathfrak C[[p,q]]$ and $\mathfrak C[[q,r]]$ are $G_{[p,q]}$ and $G_{[q,r]}$.

(ii) If $S\in\mathcal S$, $p,q\in S$, and $(p,q)\neq(0,n)$, then $G_S$ and $G_{pq}$ agree on $\operatorname{Map}_{\mathfrak C[S]}(p,q)$. Indeed, the simplices of this simplicial set are chains of subsets of $S\cap[p,q]$, and the restrictions of $G_S$ and of $G_{[p,q]}$ to $\mathfrak C[S\cap[p,q]]$ are equal.

*Extensions of $g$.* Let $F\colon\mathfrak C[n]\to\mathcal C$ be a simplicial functor that extends $g$, and let $a\colon W\to\operatorname{Map}_{\mathcal C}(x_0,x_n)$ be the map that is given by $F$. For $(p,q)\neq(0,n)$ the values of $F$ on $\operatorname{Map}_{\mathfrak C[n]}(p,q)$ are given by $G_{pq}$. The map $a$ has the following properties, where $q\in I$.

- (a) For a simplex $S=(S_0\subseteq\dots\subseteq S_m)$ of $C_q$ we have $a(S)=G_{qn}(S\cap[q,n])\circ G_{0q}(S\cap[0,q])$.
- (b) If $[n]\setminus\{q\}\in\mathcal S$, then $a$ agrees on $D_q$ with $G_{[n]\setminus\{q\}}$.

Here $S\cap[q,n]$ is the chain of the sets $S_i\cap[q,n]$. Property (a) follows from {prf:ref}`prop-simplicial-thickening-cubes`(2), and (b) holds because $D_q$ consists of the chains of sets that do not contain $q$, so that $D_q=\operatorname{Map}_{\mathfrak C[[n]\setminus\{q\}]}(0,n)$. We have $[n]\setminus\{q\}\in\mathcal S$ for all $q\in I$ in the case of the boundary and for all $q\in I\setminus\{k\}$ in the case of the horn. So (a) and (b) prescribe the values of $a$ on $W_A$.

Conversely, let $a\colon W\to\operatorname{Map}_{\mathcal C}(x_0,x_n)$ be a simplicial map with the properties (a) and (b). Let $F$ be given by $p\mapsto x_p$, by the maps $G_{pq}$ for $(p,q)\neq(0,n)$, and by $a$. It is compatible with the identities. It is compatible with the composition for $p\leq q\leq r$ by (i) if $(p,r)\neq(0,n)$ and by (a) and {prf:ref}`prop-simplicial-thickening-cubes`(2) if $p=0$, $r=n$, and $q\in I$. For $q=0$ and $q=n$ there is nothing to show. So $F$ is a simplicial functor. We show that it extends $g$. Let $S\in\mathcal S$. By (ii) the functors $F$ and $G_S$ agree on $\operatorname{Map}_{\mathfrak C[S]}(p,q)$ for $(p,q)\neq(0,n)$. Let $0,n\in S$. There is an element $q$ of $[n]\setminus S$, with $q\neq k$ in the case of the horn. Then $q\in I$, $S\subseteq[n]\setminus\{q\}$, and $[n]\setminus\{q\}\in\mathcal S$. By (b) the map $a$ agrees on $\operatorname{Map}_{\mathfrak C[S]}(0,n)\subseteq D_q$ with $G_{[n]\setminus\{q\}}$ and hence with $G_S$.

*Construction of $a_g$.* It remains to show that the values that are prescribed by (a) and (b) on the simplicial subsets $C_q$ and $D_q$ agree on the intersections. Then they define the simplicial map $a_g$ on $W_A$ by {prf:ref}`prop-simplicial-union-colimit`(2). Let $S$ be a simplex of $W$, and let $q,r\in I$.

Let $S$ belong to $C_q$ and to $C_r$ with $q<r$. By (i) we have

$$
\begin{aligned}
G_{qn}(S\cap[q,n])\circ G_{0q}(S\cap[0,q])&=G_{rn}(S\cap[r,n])\circ G_{qr}(S\cap[q,r])\circ G_{0q}(S\cap[0,q])\\
&=G_{rn}(S\cap[r,n])\circ G_{0r}(S\cap[0,r]).
\end{aligned}
$$

If $S$ belongs to $D_q$ and to $D_r$, then the restrictions of $G_{[n]\setminus\{q\}}$ and of $G_{[n]\setminus\{r\}}$ to $\mathfrak C[[n]\setminus\{q,r\}]$ are equal. Let $S$ belong to $C_q$ and to $D_r$. Then $q\neq r$, and in $\mathfrak C[[n]\setminus\{r\}]$ the simplex $S$ is the composite of $S\cap[q,n]$ and $S\cap[0,q]$. By (ii) the value of $G_{[n]\setminus\{r\}}$ on $S$ is $G_{qn}(S\cap[q,n])\circ G_{0q}(S\cap[0,q])$.
:::

:::{prf:theorem} Homotopy coherent nerve of a locally Kan simplicial category
:label: thm-coherent-nerve-quasicategory

Let $\mathcal C$ be a small simplicial category that is locally Kan. Then the homotopy coherent nerve $N_\Delta\mathcal C$ is a quasicategory.
:::

:::{prf:proof}
Let $0<k<n$, and let $g\colon\Lambda_k[n]\to N_\Delta\mathcal C$ be a simplicial map. We use the notation of {prf:ref}`thm-coherent-nerve-extensions`. Let $Y=\Delta[1]^{I\setminus\{k\}}$, and let $B\subseteq Y$ be the simplicial subset of the simplices $y$ for which at least one component $y_q$ is a constant map. Then $W=\Delta[1]\times Y$, where the first factor belongs to the index $k$. A simplex $(t,y)$ belongs to $W_A$ if and only if $t$ is the constant map with the value $1$ or $y$ belongs to $B$. So with the vertex $\{1\}\subseteq\Delta[1]$ we have

$$
W_A=(\{1\}\times Y)\cup(\Delta[1]\times B).
$$

The inclusion $\{1\}\to\Delta[1]$ is the horn inclusion $\Lambda_1[1]\to\Delta[1]$, and it is anodyne. By {prf:ref}`thm-anodyne-pushout-product` the inclusion $W_A\to W$ is an anodyne extension. Since $\operatorname{Map}_{\mathcal C}(x_0,x_n)$ is a Kan complex, $a_g$ has an extension to $W$. So $g$ has an extension to $\Delta[n]$.
:::

:::{prf:theorem} Homotopy category of the homotopy coherent nerve
:label: thm-coherent-nerve-homotopy-category

Let $\mathcal C$ be a small simplicial category.

1. There is an isomorphism of categories $h(N_\Delta\mathcal C)\cong\pi_0\mathcal C$ that is the identity on objects and sends the class of an edge $f$ to the class of the morphism $f$ of $\mathcal C_0$.
1. Let $\mathcal C$ be locally Kan. Two morphisms $f,f'\colon x\to y$ are homotopic in the quasicategory $N_\Delta\mathcal C$ ({prf:ref}`prop-homotopic-edges`) if and only if there is a homotopy from $f$ to $f'$ in $\mathcal C$. A morphism of $N_\Delta\mathcal C$ is an isomorphism of the quasicategory if and only if it is a homotopy equivalence of $\mathcal C$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-coherent-nerve-low-dimensions`(2) a $2$-simplex $w$ of $N_\Delta\mathcal C$ with $d_2w=f$, $d_0w=g$, and $d_1w=l$ gives an edge from $l$ to $g\circ f$, so that $[l]=[g][f]$ in $\pi_0\mathcal C$. A degenerate edge is an identity. Hence $[f]\mapsto[f]$ defines a functor $h(N_\Delta\mathcal C)\to\pi_0\mathcal C$.

Conversely let $R\colon\mathcal C_0\to h(N_\Delta\mathcal C)$ be the identity on objects, and let it send a morphism $f$ to the class of the edge $f$. The degenerate edge of $g\circ f$ in $\operatorname{Map}_{\mathcal C}(x,z)$ gives a $2$-simplex with $d_2w=f$, $d_0w=g$, and $d_1w=g\circ f$. So $R$ is a functor. Let $h$ be a homotopy from $f$ to $f'$, where $f,f'\colon x\to y$. Since $f'=f'\circ1_x$, there is a $2$-simplex with $d_2w=1_x$, $d_0w=f'$, and $d_1w=f$ that belongs to $h$. So $R(f)=R(f')$. By {prf:ref}`prop-simplicial-category-homotopy-category`(1) the functor $R$ induces a functor $\pi_0\mathcal C\to h(N_\Delta\mathcal C)$ with $[f]\mapsto[f]$. The two functors are inverse to each other, because the category $h(N_\Delta\mathcal C)$ is generated by the classes of edges.

(2) By {prf:ref}`thm-coherent-nerve-quasicategory` the simplicial set $N_\Delta\mathcal C$ is a quasicategory. By {prf:ref}`thm-homotopy-category-inner-horns`(1) the edges $f$ and $f'$ are homotopic if and only if they have the same class in $h(N_\Delta\mathcal C)$. By (1) this means that $[f]=[f']$ in $\pi_0\mathcal C$, and we apply {prf:ref}`prop-simplicial-category-homotopy-category`(2). The second statement follows from (1) and the definitions.
:::

:::{prf:proposition} Quasicategories of spaces
:label: prop-quasicategory-of-spaces

1. Let $\mathcal K$ be a set of Kan complexes, for example the set of all Kan complexes in a Grothendieck universe. We regard it as a full simplicial subcategory of the simplicial category of simplicial sets. Then $N_\Delta\mathcal K$ is a quasicategory. Its objects are the elements of $\mathcal K$, its morphisms are the simplicial maps between them, and its isomorphisms are the homotopy equivalences. The $2$-simplices $w$ with $d_2w=f$, $d_0w=g$, and $d_1w=l$ correspond to the homotopies from $l$ to $g\circ f$. The homotopy category of $N_\Delta\mathcal K$ is the category of the elements of $\mathcal K$ and the homotopy classes of simplicial maps.
1. Let $\mathcal T$ be a set of topological spaces, regarded as a full simplicial subcategory of the simplicial category of topological spaces. Then $N_\Delta\mathcal T$ is a quasicategory whose isomorphisms are the homotopy equivalences of topological spaces.

:::

:::{prf:proof}
The simplicial categories $\mathcal K$ and $\mathcal T$ are locally Kan by {prf:ref}`prop-simplicial-category-examples`. So the statements follow from {prf:ref}`thm-coherent-nerve-quasicategory` and {prf:ref}`thm-coherent-nerve-homotopy-category`, from {prf:ref}`prop-coherent-nerve-low-dimensions`, and from {prf:ref}`prop-simplicial-category-homotopy-examples`.
:::

The quasicategory $N_\Delta\mathcal K$ for the Kan complexes in a universe is called the *quasicategory of spaces*. Its morphisms from $K$ to $L$ are the vertices of the Kan complex $\mathbf{Hom}(K,L)$.

% history

Vogt studied diagrams of topological spaces that commute up to coherent homotopies. Cordier
described them by simplicial categories and introduced the homotopy coherent nerve in 1982 (pp. 93
and 111 of {cite}`Cordier1982`). The definition uses the simplicial categories $\mathfrak C[n]$,
whose geometric realisations are topological categories that Leitch had considered (p. 97 of
{cite}`Cordier1982`). The order of the sets $P_Q(p,q)$ is the one of Cordier and Lurie, and a
$2$-simplex is a homotopy from $l$ to $g\circ f$ (Definition 1.1.5.1 and Example 1.1.5.8 of
{cite}`Lurie2009`). In Kerodon the sets are ordered by reverse inclusion, so that a $2$-simplex is
a homotopy from $g\circ f$ to $l$ (Notation 2.4.3.1, Remark 2.4.3.6, and Example 2.4.3.10 of
{cite}`Kerodon`). With this order Kerodon contains {prf:ref}`thm-coherent-nerve-extensions` and,
for locally Kan simplicial categories, {prf:ref}`thm-coherent-nerve-homotopy-category`
(Corollaries 2.4.5.10 and 2.4.6.13 and Proposition 2.4.6.9 of {cite}`Kerodon`). Cordier and Porter
showed in 1986 that the homotopy coherent nerve of a locally Kan simplicial category is a weak Kan
complex, and they used this to simplify the proof of a theorem of Vogt on categories of homotopy
coherent diagrams and to generalise it (Theorems 2.1 and 4.7 of {cite}`CordierPorter1986`). Riehl
gives a proof with a description of $\mathfrak C$ by necklaces (Section 16.4 of
{cite}`Riehl2014`).

Lurie shows that the functor $\mathfrak C$ extends to a functor from simplicial sets to simplicial
categories that is left adjoint to $N_\Delta$, and that the two functors form a Quillen
equivalence. So simplicial categories and quasicategories have equivalent homotopy theories
(Theorem 2.2.5.1 of {cite}`Lurie2009`). The quasicategory of spaces is introduced in Definition
1.2.16.1 of {cite}`Lurie2009`.

% formalisation-note

In Mathlib, the simplicial thickening of a linearly ordered set and the homotopy coherent nerve are defined by Dagur Asgeirsson in `AlgebraicTopology/SimplicialNerve.lean`, where the homotopy coherent nerve is called the simplicial nerve. The descriptions of its vertices and edges and {prf:ref}`thm-coherent-nerve-quasicategory` are listed there as projects. No result about it is formalised there.
