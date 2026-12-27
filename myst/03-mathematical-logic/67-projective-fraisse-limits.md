(sec-projective-fraisse-limits)=
# Projective Fraïssé limits

A projective Fraïssé limit is a compact zero-dimensional metrizable space with closed relations that is approximated by a class of finite structures through surjective maps, any two of which differ by an automorphism if they go onto the same finite structure. So the finite structures are quotients of the limit, whereas the Fraïssé limits of [](#sec-fraisse-limits) contain them as substructures. For the class of nonempty finite sets without relations the limit is the Cantor space. For the class of finite paths the limit carries a closed equivalence relation with classes of at most two points, and its quotient by this relation is the pseudo-arc. In this way some properties of the pseudo-arc follow from combinatorial properties of finite paths.

This page contains

1. the definition of projective Fraïssé classes and limits ({prf:ref}`def-projective-fraisse-class` and {prf:ref}`def-projective-fraisse-limit`), and the description of the limits by an extension property ({prf:ref}`prop-projective-extension-property`);
1. the existence and uniqueness of the limits ({prf:ref}`thm-projective-fraisse-limit`), with the Cantor space as an example ({prf:ref}`ex-projective-limit-finite-sets`);
1. the amalgamation of finite paths ({prf:ref}`prop-finite-paths-class`);
1. the theorem that the limit of the finite paths has the pseudo-arc as a quotient ({prf:ref}`thm-projective-limit-pseudo-arc`), and that its automorphisms are dense in the homeomorphism group of the pseudo-arc ({prf:ref}`thm-projective-automorphisms-dense`).

On this page $L$ is a first-order language all of whose symbols are relation symbols of arity at least $1$.

(sec-projective-fraisse-classes)=
## Classes, limits, and the extension property

:::{prf:definition} Topological structure, epimorphism
:label: def-topological-structure

A *topological $L$-structure* is a nonempty compact zero-dimensional metrizable space $A$ with the structure of an $L$-structure such that for every relation symbol $R$ of arity $k$ the set $R^A$ is closed in $A^k$. Nonempty finite $L$-structures are topological $L$-structures with the discrete topology.

An *epimorphism* $\varphi\colon A\to B$ of topological $L$-structures is a continuous surjective map such that for every relation symbol $R$ of arity $k$

$$
R^B=\bigl\{(\varphi(a_1),\dots,\varphi(a_k)):(a_1,\dots,a_k)\in R^A\bigr\}.
$$

An *isomorphism* is an injective epimorphism, and an *automorphism* of $A$ is an isomorphism from $A$ to $A$.
:::

So the relations of $B$ are the images of the relations of $A$. Isomorphisms are homeomorphisms by {prf:ref}`thm-compact-to-hausdorff`, and their inverses are isomorphisms.

:::{prf:lemma} Compositions of epimorphisms
:label: lem-epimorphism-cancellation

Let $A$, $B$, and $C$ be topological $L$-structures, $\varphi\colon A\to B$ an epimorphism, and $\psi\colon B\to C$ a map. Then $\psi$ is an epimorphism if and only if $\psi\circ\varphi$ is an epimorphism.
:::

:::{prf:proof}
By {prf:ref}`thm-compact-to-hausdorff` the map $\varphi$ is a quotient map, so $\psi$ is continuous if and only if $\psi\circ\varphi$ is. The map $\psi$ is surjective if and only if $\psi\circ\varphi$ is. The image of $R^A$ under $\psi\circ\varphi$ is the image of $R^B$ under $\psi$.
:::

:::{prf:definition} Projective Fraïssé class
:label: def-projective-fraisse-class

A *projective Fraïssé class* is a nonempty class $\mathcal{F}$ of nonempty finite $L$-structures with the following properties.

1. Every finite $L$-structure isomorphic to a member of $\mathcal{F}$ belongs to $\mathcal{F}$, and $\mathcal{F}$ has only countably many isomorphism types.
1. (Joint projection property.) For all $D,E\in\mathcal{F}$ there are $G\in\mathcal{F}$ and epimorphisms from $G$ to $D$ and from $G$ to $E$.
1. (Projective amalgamation property.) For all $C,D,E\in\mathcal{F}$ and all epimorphisms $\varphi\colon D\to C$ and $\psi\colon E\to C$ there are $G\in\mathcal{F}$ and epimorphisms $\alpha\colon G\to D$ and $\beta\colon G\to E$ with $\varphi\circ\alpha=\psi\circ\beta$.

:::

:::{prf:definition} Projective Fraïssé limit
:label: def-projective-fraisse-limit

Let $\mathcal{F}$ be a class of nonempty finite $L$-structures. A topological $L$-structure $\mathbb{F}$ is *approximated by $\mathcal{F}$* if for every finite set $A$ and every map $f\colon\mathbb{F}\to A$ that is continuous for the discrete topology on $A$, there are $D\in\mathcal{F}$, an epimorphism $\varphi\colon\mathbb{F}\to D$, and a map $f'\colon D\to A$ with $f=f'\circ\varphi$. It is a *projective Fraïssé limit* of $\mathcal{F}$ if it is approximated by $\mathcal{F}$ and has the following properties.

1. (Projective universality.) For every $D\in\mathcal{F}$ there is an epimorphism from $\mathbb{F}$ to $D$.
1. (Projective ultrahomogeneity.) For every $D\in\mathcal{F}$ and all epimorphisms $\varphi,\psi\colon\mathbb{F}\to D$ there is an automorphism $\alpha$ of $\mathbb{F}$ with $\varphi\circ\alpha=\psi$.

:::

A finite partition of $\mathbb{F}$ into clopen sets is a continuous map to a finite set. So $\mathbb{F}$ is approximated by $\mathcal{F}$ if and only if for every finite partition of $\mathbb{F}$ into clopen sets there is an epimorphism from $\mathbb{F}$ to a member of $\mathcal{F}$ each of whose fibres is contained in a set of the partition. We say that such an epimorphism *refines* the partition.

:::{prf:lemma} Refining an epimorphism
:label: lem-refining-epimorphism

Let $\mathbb{F}$ be a topological $L$-structure that is approximated by a class $\mathcal{F}$ of nonempty finite $L$-structures, $\varphi\colon\mathbb{F}\to D$ an epimorphism to a finite $L$-structure, and $\mathcal{P}$ a finite partition of $\mathbb{F}$ into clopen sets. There are $E\in\mathcal{F}$ and epimorphisms $\psi\colon\mathbb{F}\to E$ and $\varrho\colon E\to D$ such that $\varphi=\varrho\circ\psi$ and $\psi$ refines $\mathcal{P}$.
:::

:::{prf:proof}
Let $f(x)$ be the pair of $\varphi(x)$ and the element of $\mathcal{P}$ that contains $x$. This is a continuous map to a finite set, so $f=f'\circ\psi$ for an epimorphism $\psi\colon\mathbb{F}\to E$ with $E\in\mathcal{F}$ and a map $f'$. Then $\psi$ refines $\mathcal{P}$. Let $\varrho(e)$ be the first component of $f'(e)$. Then $\varrho\circ\psi=\varphi$, and $\varrho$ is an epimorphism by {prf:ref}`lem-epimorphism-cancellation`.
:::

:::{prf:definition} Extension property
:label: def-projective-extension-property

Let $\mathcal{F}$ be a class of nonempty finite $L$-structures. A topological $L$-structure $\mathbb{F}$ has the *extension property* for $\mathcal{F}$ if for all $D,E\in\mathcal{F}$ and all epimorphisms $\varphi\colon\mathbb{F}\to D$ and $\varrho\colon E\to D$ there is an epimorphism $\psi\colon\mathbb{F}\to E$ with $\varrho\circ\psi=\varphi$.
:::

The next lemma is the projective form of the back-and-forth argument. Both structures are approximated by the same finite structures, which are refined alternately for one and for the other.

:::{prf:lemma} Back and forth
:label: lem-projective-back-and-forth

Let $\mathcal{F}$ be a class of nonempty finite $L$-structures, let $\mathbb{F}$ and $\mathbb{G}$ be topological $L$-structures that are approximated by $\mathcal{F}$, let $D\in\mathcal{F}$, and let $\varphi\colon\mathbb{F}\to D$ and $\gamma\colon\mathbb{G}\to D$ be epimorphisms. If $\mathbb{F}$ has the extension property for $\mathcal{F}$, there is an epimorphism $h\colon\mathbb{F}\to\mathbb{G}$ with $\gamma\circ h=\varphi$. If $\mathbb{G}$ has this property too, there is an isomorphism $h$ with $\gamma\circ h=\varphi$.
:::

:::{prf:proof}
A compact metrizable space has a countable base, so in a compact zero-dimensional metrizable space every clopen set is a finite union of sets of a countable base, and there are only countably many clopen sets. Let $(\mathcal{P}_n)_{n\in\mathbb{N}}$ and $(\mathcal{Q}_n)_{n\in\mathbb{N}}$ be sequences that contain all finite partitions of $\mathbb{F}$ and of $\mathbb{G}$ into clopen sets.

We construct structures $D_n\in\mathcal{F}$ and epimorphisms $\varrho_n\colon D_{n+1}\to D_n$, $\varphi_n\colon\mathbb{F}\to D_n$, and $\gamma_n\colon\mathbb{G}\to D_n$ with $\varphi_n=\varrho_n\circ\varphi_{n+1}$ and $\gamma_n=\varrho_n\circ\gamma_{n+1}$, starting with $D_0=D$, $\varphi_0=\varphi$, and $\gamma_0=\gamma$. For given $n$ {prf:ref}`lem-refining-epimorphism` provides $D_{n+1}$, $\varrho_n$, and $\gamma_{n+1}$ such that $\gamma_{n+1}$ refines $\mathcal{Q}_n$, and the extension property of $\mathbb{F}$ provides $\varphi_{n+1}$. If $\mathbb{G}$ has the extension property too, we proceed in this way only for even $n=2k$, with $\mathcal{Q}_k$ in the place of $\mathcal{Q}_n$. For odd $n=2k+1$ we exchange $\mathbb{F}$ and $\mathbb{G}$ and choose $D_{n+1}$, $\varrho_n$, and $\varphi_{n+1}$ first, such that $\varphi_{n+1}$ refines $\mathcal{P}_k$.

Let $x\in\mathbb{F}$. The sets $\gamma_n^{-1}(\{\varphi_n(x)\})$ are nonempty, clopen, and decreasing. Their intersection is not empty by {prf:ref}`prop-compact-intersections`, and it has only one element, because two different points of $\mathbb{G}$ belong to different sets of some partition $\mathcal{Q}_k$. Let $h(x)$ be this element. So $h(x)$ is the only point with $\gamma_n(h(x))=\varphi_n(x)$ for all $n$, and in particular $\gamma\circ h=\varphi$. We show that $h$ is an epimorphism.

For $y\in\mathbb{G}$ the decreasing clopen sets $\gamma_n^{-1}(\{\gamma_n(y)\})$ have the intersection $\{y\}$, so by compactness every open set that contains $y$ contains one of them. As $h^{-1}(\gamma_n^{-1}(\{e\}))=\varphi_n^{-1}(\{e\})$ is open for all $e\in D_n$, the map $h$ is continuous. Let $R$ be a relation symbol of arity $k$. For $x_1,\dots,x_k\in\mathbb{F}$ and $y_1,\dots,y_k\in\mathbb{G}$ consider the sets

$$
R^{\mathbb{G}}\cap\prod_{i=1}^k\gamma_n^{-1}(\{\varphi_n(x_i)\})\qquad\text{and}\qquad R^{\mathbb{F}}\cap\prod_{i=1}^k\varphi_n^{-1}(\{\gamma_n(y_i)\}).
$$

They are compact, and they decrease with $n$. If $(x_1,\dots,x_k)\in R^{\mathbb{F}}$, then $(\varphi_n(x_1),\dots,\varphi_n(x_k))\in R^{D_n}$, so the first sets are not empty, because $\gamma_n$ is an epimorphism. Their intersection contains only $(h(x_1),\dots,h(x_k))$, so this point belongs to $R^{\mathbb{G}}$. If $(y_1,\dots,y_k)\in R^{\mathbb{G}}$, the second sets are not empty in the same way, and a point $(x_1,\dots,x_k)$ of their intersection belongs to $R^{\mathbb{F}}$ and satisfies $\varphi_n(x_i)=\gamma_n(y_i)$ for all $n$, so $h(x_i)=y_i$. The same argument for one point $y$ and without a relation shows that $h$ is surjective.

In the second case different points of $\mathbb{F}$ have different images under some $\varphi_n$, so $h$ is injective, and it is an isomorphism.
:::

:::{prf:proposition} Limits and the extension property
:label: prop-projective-extension-property

Let $\mathcal{F}$ be a class of nonempty finite $L$-structures, and let $\mathbb{F}$ be a topological $L$-structure that is approximated by $\mathcal{F}$ and has an epimorphism to every member of $\mathcal{F}$.

1. $\mathbb{F}$ is a projective Fraïssé limit of $\mathcal{F}$ if and only if it has the extension property for $\mathcal{F}$.
1. If $\mathbb{F}$ is a projective Fraïssé limit of $\mathcal{F}$, there is an epimorphism from $\mathbb{F}$ to every topological $L$-structure that is approximated by $\mathcal{F}$.

:::

:::{prf:proof}
(1) Let $\mathbb{F}$ be a projective Fraïssé limit, and let $\varphi\colon\mathbb{F}\to D$ and $\varrho\colon E\to D$ be epimorphisms with $D,E\in\mathcal{F}$. There is an epimorphism $\chi\colon\mathbb{F}\to E$. By {prf:ref}`lem-epimorphism-cancellation` the map $\varrho\circ\chi$ is an epimorphism, so there is an automorphism $\alpha$ with $\varrho\circ\chi\circ\alpha=\varphi$. The map $\psi=\chi\circ\alpha$ is an epimorphism with $\varrho\circ\psi=\varphi$. Conversely let $\mathbb{F}$ have the extension property, and let $\varphi,\psi\colon\mathbb{F}\to D$ be epimorphisms with $D\in\mathcal{F}$. {prf:ref}`lem-projective-back-and-forth` with $\mathbb{G}=\mathbb{F}$ gives an automorphism $\alpha$ with $\varphi\circ\alpha=\psi$.

(2) Let $\mathbb{G}$ be approximated by $\mathcal{F}$. So there is an epimorphism $\gamma\colon\mathbb{G}\to D$ with $D\in\mathcal{F}$. There is also an epimorphism from $\mathbb{F}$ to $D$. By (1) and {prf:ref}`lem-projective-back-and-forth` there is an epimorphism from $\mathbb{F}$ to $\mathbb{G}$.
:::

:::{prf:theorem} Existence and uniqueness
:label: thm-projective-fraisse-limit

Every projective Fraïssé class has a projective Fraïssé limit, and any two projective Fraïssé limits of it are isomorphic.
:::

:::{prf:proof}
*Uniqueness.* Let $\mathbb{F}$ and $\mathbb{G}$ be projective Fraïssé limits of $\mathcal{F}$, and let $D\in\mathcal{F}$. There are epimorphisms from $\mathbb{F}$ and from $\mathbb{G}$ to $D$, and both structures have the extension property by {prf:ref}`prop-projective-extension-property`(1). So they are isomorphic by {prf:ref}`lem-projective-back-and-forth`.

*Existence.* Let $\mathcal{F}_0$ be a countable subset of a projective Fraïssé class $\mathcal{F}$ that contains a structure of every isomorphism type. We construct $D_n\in\mathcal{F}$ and epimorphisms $\varrho_n\colon D_{n+1}\to D_n$, starting with any $D_0\in\mathcal{F}$. Let $\varrho_{n,m}=\varrho_n\circ\dots\circ\varrho_{m-1}\colon D_m\to D_n$ for $n\le m$. We require that

- (a) for every $E\in\mathcal{F}_0$ there are $m\in\mathbb{N}$ and an epimorphism from $D_m$ to $E$;
- (b) for all $n\in\mathbb{N}$, $D,E\in\mathcal{F}_0$, and all epimorphisms $\varphi\colon D_n\to D$ and $\varrho\colon E\to D$ there are $m\ge n$ and an epimorphism $\psi\colon D_m\to E$ with $\varrho\circ\psi=\varphi\circ\varrho_{n,m}$.

Each of these conditions for a fixed $E$, or for fixed $n$, $D$, $E$, $\varphi$, and $\varrho$, can be satisfied with $m=k+1$ in every step $k\ge n$, in which $D_k$ is given and $D_{k+1}$ and $\varrho_k$ are chosen. For (a) we use the joint projection property for $D_k$ and $E$, and for (b) the projective amalgamation property for $\varphi\circ\varrho_{n,k}\colon D_k\to D$ and $\varrho$. There are only countably many conditions in (a), and for every $n$ countably many in (b). So we can arrange the steps such that every condition is treated in one of them.

Let $\mathbb{F}$ be the set of all sequences $(d_n)_{n\in\mathbb{N}}$ in $\prod_nD_n$ with $\varrho_n(d_{n+1})=d_n$ for all $n$, and let $\pi_n\colon\mathbb{F}\to D_n$ be the projections. The set $\mathbb{F}$ is closed in the product of the finite discrete spaces $D_n$, so it is compact, metrizable, and zero-dimensional. For a relation symbol $R$ of arity $k$ let $(x_1,\dots,x_k)\in R^{\mathbb{F}}$ if $(\pi_n(x_1),\dots,\pi_n(x_k))\in R^{D_n}$ for all $n$. This is a closed relation. The maps $\pi_n$ are epimorphisms. For if $(d_1,\dots,d_k)\in R^{D_n}$, then as the maps $\varrho_m$ are epimorphisms, there are successively for $m\ge n$ elements of $R^{D_m}$ that are mapped to each other and to $(d_1,\dots,d_k)$, and with their images for $m<n$ they form an element of $R^{\mathbb{F}}$. The surjectivity is proved in the same way.

The sets $\pi_n^{-1}(\{d\})$ form a base of $\mathbb{F}$, and those for $n+1$ refine those for $n$. Let $f\colon\mathbb{F}\to A$ be a continuous map to a finite set. By compactness there is $n$ such that $f$ is constant on the sets $\pi_n^{-1}(\{d\})$ with $d\in D_n$, so $f=f'\circ\pi_n$ for a map $f'\colon D_n\to A$. So $\mathbb{F}$ is approximated by $\mathcal{F}$. By (a) it has an epimorphism to every member of $\mathcal{F}$. Let $\varphi\colon\mathbb{F}\to D$ and $\varrho\colon E\to D$ be epimorphisms with $D,E\in\mathcal{F}$. We may assume that $D,E\in\mathcal{F}_0$. We have $\varphi=\varphi'\circ\pi_n$ for some $n$ and some map $\varphi'\colon D_n\to D$, which is an epimorphism by {prf:ref}`lem-epimorphism-cancellation`. By (b) there are $m\ge n$ and an epimorphism $\psi'\colon D_m\to E$ with $\varrho\circ\psi'=\varphi'\circ\varrho_{n,m}$. Then $\psi=\psi'\circ\pi_m$ is an epimorphism with $\varrho\circ\psi=\varphi'\circ\pi_n=\varphi$. So $\mathbb{F}$ has the extension property, and it is a projective Fraïssé limit of $\mathcal{F}$ by {prf:ref}`prop-projective-extension-property`(1).
:::

:::{prf:example} Finite sets and the Cantor space
:label: ex-projective-limit-finite-sets

Let $L$ have no symbols. The nonempty finite sets form a projective Fraïssé class, and its projective Fraïssé limit is the Cantor space $\{0,1\}^{\mathbb{N}}$. In particular every nonempty compact zero-dimensional metrizable space is a continuous image of the Cantor space.
:::

:::{prf:proof}
Epimorphisms are continuous surjective maps. If $\varphi\colon D\to C$ and $\psi\colon E\to C$ are surjective maps of finite sets, then $G=\{(d,e)\in D\times E:\varphi(d)=\psi(e)\}$ with the two projections has the property required for the amalgamation, and the case in which $C$ has one element is the joint projection property. Every nonempty compact zero-dimensional metrizable space $X$ is approximated by the finite sets, because a continuous map $f\colon X\to A$ to a finite set is a continuous surjective map onto $f(X)$, followed by an inclusion.

Every nonempty clopen subset of $\{0,1\}^{\mathbb{N}}$ is infinite, and so for every $n\ge1$ it is the union of $n$ disjoint nonempty clopen sets. Hence there is a continuous surjective map to every nonempty finite set. If $\varphi\colon\{0,1\}^{\mathbb{N}}\to D$ and $\varrho\colon E\to D$ are continuous surjective maps with $D$ and $E$ finite, we divide $\varphi^{-1}(\{d\})$ for every $d\in D$ into nonempty clopen sets $U_e$ with $e\in\varrho^{-1}(\{d\})$, and let $\psi$ have the value $e$ on $U_e$. So the extension property holds, and the claims follow from {prf:ref}`prop-projective-extension-property`.
:::

(sec-finite-paths)=
## Finite paths

From now on $L$ has only one symbol, a binary relation symbol $R$.

:::{prf:definition} Finite path
:label: def-finite-path

For $n\ge1$ let $[n]=\{1,\dots,n\}$ with the relation $R^{[n]}=\{(i,j):|i-j|\le1\}$. A *finite path* is an $L$-structure that is isomorphic to $[n]$ for some $n\ge1$.
:::

A surjective map $\varphi\colon[m]\to[n]$ is an epimorphism if and only if $|\varphi(i+1)-\varphi(i)|\le1$ for all $i<m$. The condition is clearly necessary. If it holds, $\varphi$ preserves $R$. The sequence $\varphi(1),\dots,\varphi(m)$ contains $1$ and $n$ and changes by at most $1$ in every step, so for every $j<n$ it passes from $j$ to $j+1$ or from $j+1$ to $j$, and every element of $R^{[n]}$ is an image of an element of $R^{[m]}$.

So an epimorphism from $[m]$ to $[n]$ is a walk along the path $[n]$ that visits all its elements and may pause and turn back. The amalgamation property says that two such walks along the same path can be synchronised.

:::{prf:proposition} Amalgamation of finite paths
:label: prop-finite-paths-class

The finite paths form a projective Fraïssé class.
:::

:::{prf:proof}
There are only countably many isomorphism types. As $[1]$ is the image of every finite path under an epimorphism, the projective amalgamation property implies the joint projection property. Let $\varphi\colon[m]\to[k]$ and $\psi\colon[n]\to[k]$ be epimorphisms. We may assume that $k\ge2$, because for $k=1$ we can take $G=[m+n]$, with $\alpha(i)=\min\{i,m\}$ and $\beta(i)=\max\{i-m,1\}$.

*Step 1. Maps with steps of length $1$.* Suppose that $\varphi(1)=\psi(1)=1$, $\varphi(m)=\psi(n)=k$, and that $|\varphi(i+1)-\varphi(i)|=1$ and $|\psi(j+1)-\psi(j)|=1$ for all $i<m$ and $j<n$. Consider the finite graph with the set of vertices

$$
W=\{(i,j)\in[m]\times[n]:\varphi(i)=\psi(j)\}
$$

in which $(i,j)$ and $(i',j')$ are joined by an edge if $|i-i'|=1$ and $|j-j'|=1$. Let $(i,j)\in W$ and $v=\varphi(i)$. Let $u^+$ and $u^-$ be the numbers of neighbours $i'\in\{i-1,i+1\}\cap[m]$ of $i$ with $\varphi(i')=v+1$ and with $\varphi(i')=v-1$, and let $w^+$ and $w^-$ be the corresponding numbers for $j$ and $\psi$. The degree of the vertex $(i,j)$ is $u^+w^++u^-w^-$. If $1<i<m$ and $1<j<n$, then $u^++u^-=2=w^++w^-$, so the degree is $0$, $2$, or $4$. If $i=1$, then $v=1$ and $(u^+,u^-)=(1,0)$. In this case $j\ne n$, since $\psi(n)=k\ne1$, and $(w^+,w^-)$ is $(1,0)$ if $j=1$ and $(2,0)$ if $j>1$. If $i=m$, then $v=k$ and $(u^+,u^-)=(0,1)$, and similarly $(w^+,w^-)$ is $(0,1)$ if $j=n$ and $(0,2)$ if $j<n$. The cases $j=1$ and $j=n$ are symmetric. So $(1,1)$ and $(m,n)$ are the only vertices with an odd degree. In every connected component of a finite graph the number of vertices with an odd degree is even, so these two vertices belong to the same component. Let $(\alpha(1),\beta(1)),\dots,(\alpha(N),\beta(N))$ be the vertices of a path from $(1,1)$ to $(m,n)$. Then $\alpha\colon[N]\to[m]$ and $\beta\colon[N]\to[n]$ change by $1$ in every step and take the first and the last value of $[m]$ and of $[n]$, so they are surjective and hence epimorphisms. By the definition of $W$ we have $\varphi\circ\alpha=\psi\circ\beta$.

*Step 2. Monotone maps.* Let $c\colon[m]\to[m']$ be a monotone epimorphism, and let $\alpha'\colon[N']\to[m']$ be an epimorphism. We show that there are a number $N$ and epimorphisms $\alpha\colon[N]\to[m]$ and $\gamma\colon[N]\to[N']$ with $c\circ\alpha=\alpha'\circ\gamma$. For $j\in[N']$ the set $J_j=c^{-1}(\{\alpha'(j)\})$ is an interval of $[m]$. If $\alpha'(j+1)\ne\alpha'(j)$, the intervals $J_j$ and $J_{j+1}$ are neighbouring, so there are $r_j\in J_j$ and $s_{j+1}\in J_{j+1}$ with $|r_j-s_{j+1}|=1$. If $\alpha'(j+1)=\alpha'(j)$, let $r_j=s_{j+1}$ be any element of $J_j$. For every $j\in[N']$ there is a finite sequence in $J_j$ that changes by at most $1$ in every step, contains all elements of $J_j$, starts with $s_j$ if $j>1$, and ends with $r_j$ if $j<N'$. We write these sequences one after another and obtain $\alpha$. Let $\gamma$ have the value $j$ on the terms of the sequence for $j$. These maps have the required properties.

*Step 3. The general case.* There is an epimorphism $\kappa\colon[m_1]\to[m]$ with $\varphi(\kappa(1))=1$ and $\varphi(\kappa(m_1))=k$: we go in steps of length $1$ from an element of $\varphi^{-1}(\{1\})$ to $1$, then to $m$, and then to an element of $\varphi^{-1}(\{k\})$. It is enough to amalgamate $\varphi\circ\kappa$ and $\psi$. So we may assume that $\varphi(1)=1$ and $\varphi(m)=k$, and in the same way that $\psi(1)=1$ and $\psi(n)=k$.

Let $c\colon[m]\to[m']$ be the monotone epimorphism with $c(1)=1$, and $c(i+1)=c(i)$ if and only if $\varphi(i+1)=\varphi(i)$. Then $\varphi=\varphi'\circ c$ for an epimorphism $\varphi'\colon[m']\to[k]$ that changes by $1$ in every step. In the same way $\psi=\psi'\circ e$ with a monotone epimorphism $e\colon[n]\to[n']$. By Step 1 there are epimorphisms $\alpha'\colon[N']\to[m']$ and $\beta'\colon[N']\to[n']$ with $\varphi'\circ\alpha'=\psi'\circ\beta'$. Step 2 for $c$ and $\alpha'$ gives epimorphisms $\alpha_1\colon[N_1]\to[m]$ and $\gamma_1\colon[N_1]\to[N']$ with $c\circ\alpha_1=\alpha'\circ\gamma_1$. Step 2 for $e$ and $\beta'\circ\gamma_1$ gives epimorphisms $\beta\colon[N]\to[n]$ and $\gamma_2\colon[N]\to[N_1]$ with $e\circ\beta=\beta'\circ\gamma_1\circ\gamma_2$. With $\alpha=\alpha_1\circ\gamma_2$ we have

$$
\varphi\circ\alpha=\varphi'\circ c\circ\alpha_1\circ\gamma_2=\varphi'\circ\alpha'\circ\gamma_1\circ\gamma_2=\psi'\circ\beta'\circ\gamma_1\circ\gamma_2=\psi'\circ e\circ\beta=\psi\circ\beta.
$$
:::

(sec-pseudo-arc-projective-limit)=
## The pseudo-arc as a quotient

:::{prf:theorem} The limit of the finite paths
:label: thm-projective-limit-pseudo-arc

Let $\mathbb{P}$ be the projective Fraïssé limit of the class of finite paths.

1. The relation $R^{\mathbb{P}}$ is an equivalence relation on $\mathbb{P}$, and each of its classes has at most two elements.
1. The quotient space $\mathbb{P}/R^{\mathbb{P}}$ is a pseudo-arc.

:::

:::{prf:proof}
We use that $\mathbb{P}$ has the extension property ({prf:ref}`prop-projective-extension-property`(1)) and that every finite partition of $\mathbb{P}$ into clopen sets is refined by an epimorphism to some $[n]$. So $(x,y)\in R^{\mathbb{P}}$ if and only if $|\varphi(x)-\varphi(y)|\le1$ for all $n$ and all epimorphisms $\varphi\colon\mathbb{P}\to[n]$. For if the last condition holds and $U$ and $V$ are clopen sets with $x\in U$ and $y\in V$, there is an epimorphism $\varphi$ that refines the partition generated by $U$ and $V$. As $(\varphi(x),\varphi(y))\in R^{[n]}$, there is $(x',y')\in R^{\mathbb{P}}$ with $\varphi(x')=\varphi(x)$ and $\varphi(y')=\varphi(y)$, and so $x'\in U$ and $y'\in V$. As $R^{\mathbb{P}}$ is closed, it contains $(x,y)$.

(1) By this description $R^{\mathbb{P}}$ is reflexive and symmetric. The remaining claims follow if we show that there are no three different points $x$, $y$, and $z$ with $(x,y),(y,z)\in R^{\mathbb{P}}$. Suppose that there are such points. Some epimorphism $\varphi\colon\mathbb{P}\to[n]$ has different values at them. Let $b=\varphi(y)$. By symmetry we may assume that $\varphi(x)=b-1$ and $\varphi(z)=b+1$. Let $\varrho\colon[n+1]\to[n]$ be the nondecreasing epimorphism with $\varrho(b)=\varrho(b+1)=b$, and let $\psi\colon\mathbb{P}\to[n+1]$ be an epimorphism with $\varrho\circ\psi=\varphi$. Then $\psi(x)=b-1$, $\psi(z)=b+2$, and $\psi(y)\in\{b,b+1\}$. So $|\psi(y)-\psi(z)|=2$ or $|\psi(x)-\psi(y)|=2$, a contradiction.

(2) Let $P=\mathbb{P}/R^{\mathbb{P}}$, and let $q\colon\mathbb{P}\to P$ be the quotient map. If $C\subseteq\mathbb{P}$ is closed, the set $q^{-1}(q(C))$ is the projection of the compact set $R^{\mathbb{P}}\cap(C\times\mathbb{P})$ to the second factor, so it is closed, and $q(C)$ is closed. Let $A$ and $B$ be two different equivalence classes. They are finite and disjoint, so there are disjoint open sets $U\supseteq A$ and $V\supseteq B$ in $\mathbb{P}$. The complements of $q(\mathbb{P}\setminus U)$ and of $q(\mathbb{P}\setminus V)$ are disjoint open sets that separate the two points of $P$. So $P$ is a compact Hausdorff space, and it is metrizable by {prf:ref}`thm-compact-metrizable`. Let $d$ be a metric that defines its topology.

For an epimorphism $\varphi\colon\mathbb{P}\to[n]$ and $i\in[n]$ let $P^\varphi_i=q(\varphi^{-1}(\{i\}))$. These are nonempty closed sets with union $P$, and

$$
P^\varphi_i\cap P^\varphi_j\ne\emptyset\quad\text{if and only if}\quad|i-j|\le1,
$$

because the left side says that there is $(x,y)\in R^{\mathbb{P}}$ with $\varphi(x)=i$ and $\varphi(y)=j$. For every $\varepsilon>0$ there is, by {prf:ref}`prop-locally-constant-approximation`(1), a finite partition of $\mathbb{P}$ into clopen sets whose images under $q$ have diameters less than $\varepsilon$. So there are $n$ and an epimorphism $\varphi\colon\mathbb{P}\to[n]$ such that all sets $P^\varphi_i$ have diameters less than $\varepsilon$. We call such an epimorphism *$\varepsilon$-fine*.

*$P$ is a nondegenerate continuum.* There is an epimorphism $\varphi\colon\mathbb{P}\to[3]$, and $P^\varphi_1$ and $P^\varphi_3$ are disjoint and not empty. Let $K\subseteq P$ be closed and $\varphi\colon\mathbb{P}\to[n]$ an epimorphism, and let $S=\{i:P^\varphi_i\cap K\ne\emptyset\}$. If $K$ is connected, $S$ is an interval of $[n]$: if $i\notin S$, then $K$ is the union of the disjoint closed sets $K\cap\bigcup_{j<i}P^\varphi_j$ and $K\cap\bigcup_{j>i}P^\varphi_j$, so one of them is empty. If $P$ is the union of disjoint nonempty closed sets $A$ and $B$, and $\varphi$ is $\varepsilon$-fine for some $\varepsilon$ smaller than the distance of $A$ and $B$, then every set $P^\varphi_i$ is contained in $A$ or in $B$, and $P^\varphi_i$ and $P^\varphi_{i+1}$ are contained in the same one. This is a contradiction. So $P$ is connected.

*$P$ is chainable.* Let $\varepsilon>0$, and let $\varphi\colon\mathbb{P}\to[n]$ be $\frac\varepsilon2$-fine. For small $r\in(0,\frac\varepsilon4)$ the open sets $V_i=\{a\in P:d(a,P^\varphi_i)<r\}$ have diameters less than $\varepsilon$ and satisfy $V_i\cap V_j=\emptyset$ if $|i-j|\ge2$. By {prf:ref}`lem-chain-from-cover` they form a chain.

*$P$ is hereditarily indecomposable.* Suppose that there are subcontinua $K$ and $K'$ of $P$ with a common point and points $a\in K\setminus K'$ and $b\in K'\setminus K$. Let $\varepsilon>0$ be such that $2\varepsilon$ is smaller than the distances of $a$ from $K'$ and of $b$ from $K$, and let $\varphi\colon\mathbb{P}\to[n]$ be $\varepsilon$-fine. By {prf:ref}`lem-crooked-walks`, after a shift of the index, there are $N\ge1$ and an epimorphism $\sigma\colon[N]\to[n]$ such that for all $u\le v$ in $[N]$ there are $c$ and $e$ with $u\le c\le e\le v$, $|\sigma(c)-\sigma(v)|\le1$, and $|\sigma(e)-\sigma(u)|\le1$. Let $\psi\colon\mathbb{P}\to[N]$ be an epimorphism with $\sigma\circ\psi=\varphi$. So $P^\psi_j\subseteq P^\varphi_{\sigma(j)}$ for $j\in[N]$. Let $S$ and $S'$ be the sets of all $j\in[N]$ such that $P^\psi_j$ meets $K$ and $K'$, respectively. They are intervals with a common element, so $S\cup S'$ is an interval. Let $u,v\in[N]$ with $a\in P^\psi_u$ and $b\in P^\psi_v$. By symmetry we may assume that $u\le v$. Let $c$ and $e$ be as above. The sets $P^\varphi_{\sigma(c)}$ and $P^\varphi_{\sigma(v)}$ have a common point, and the second one contains $b$. So all points of $P^\psi_c$ have distance less than $2\varepsilon$ from $b$, and $c\notin S$. In the same way $e\notin S'$. As $u\in S$ and $v\in S'$, the interval $S\cup S'$ contains $e$, so $e\in S$. As $u\le c\le e$ and $S$ is an interval, $c\in S$, a contradiction. By {prf:ref}`prop-hereditarily-indecomposable`(1) the continuum $P$ is hereditarily indecomposable.
:::

So epimorphisms from $\mathbb{P}$ to finite paths are a combinatorial form of fine chains in the pseudo-arc, and the extension property provides crooked refinements of these chains.

:::{prf:theorem} Automorphisms and homeomorphisms
:label: thm-projective-automorphisms-dense

Let $\mathbb{P}$ be the projective Fraïssé limit of the class of finite paths, $q\colon\mathbb{P}\to P$ the quotient map to the pseudo-arc $P=\mathbb{P}/R^{\mathbb{P}}$, and $d$ a metric that defines the topology of $P$. For every automorphism $\alpha$ of $\mathbb{P}$ there is exactly one homeomorphism $\bar\alpha\colon P\to P$ with $\bar\alpha\circ q=q\circ\alpha$. The map $\alpha\mapsto\bar\alpha$ is an injective homomorphism from the automorphism group of $\mathbb{P}$ to the homeomorphism group of $P$ ({prf:ref}`def-homeomorphism-group`). Its image is dense: for every homeomorphism $h\colon P\to P$ and every $\varepsilon>0$ there is an automorphism $\alpha$ of $\mathbb{P}$ with $d(\bar\alpha(a),h(a))<\varepsilon$ for all $a\in P$.
:::

:::{prf:proof}
Automorphisms of $\mathbb{P}$ preserve $R^{\mathbb{P}}$, so they induce homeomorphisms of the quotient, and $\alpha\mapsto\bar\alpha$ is a homomorphism. Let $\alpha$ be an automorphism that is not the identity, and suppose that $\bar\alpha$ is the identity. There is a nonempty clopen set $U$ with $\alpha(U)\cap U=\emptyset$. For $x\in U$ the points $x$ and $\alpha(x)$ are different and equivalent, so they form an equivalence class. Hence $U\cup\alpha(U)=q^{-1}(q(U))$, so $q(U)$ is a nonempty clopen subset of the connected space $P$, and $q(U)=P$. The restriction of $q$ to $U$ is injective, so $P$ is homeomorphic to $U$. But $U$ is zero-dimensional, and $P$ is connected and has more than one point, a contradiction.

Now let $h$ and $\varepsilon$ be as in the last claim. We use the sets $P^\varphi_i=q(\varphi^{-1}(\{i\}))$ and the fine epimorphisms of the proof of {prf:ref}`thm-projective-limit-pseudo-arc`. We may assume that $\varepsilon$ is smaller than the diameter of $P$. Let $\varphi\colon\mathbb{P}\to[n]$ be an epimorphism such that all sets $P^\varphi_i$ have diameters less than $\frac\varepsilon2$. So $n\ge2$. We first show that $P^\varphi_1\not\subseteq P^\varphi_2$. Let $\varrho\colon[n+1]\to[n]$ be the monotone epimorphism with $\varrho(1)=\varrho(2)=1$, let $\psi\colon\mathbb{P}\to[n+1]$ be an epimorphism with $\varrho\circ\psi=\varphi$, and let $x\in\mathbb{P}$ with $\psi(x)=1$. If $(x,x')\in R^{\mathbb{P}}$, then $\psi(x')\le2$ and $\varphi(x')=1$. So $q(x)$ belongs to $P^\varphi_1$, but not to $P^\varphi_2$. In the same way $P^\varphi_n\not\subseteq P^\varphi_{n-1}$.

Let $Q_i=h^{-1}(P^\varphi_i)$ for $i\in[n]$. These closed sets cover $P$, they satisfy $Q_i\cap Q_j=\emptyset$ for $|i-j|\ge2$, and there are points $a_1\in Q_1$ and $a_n\in Q_n$ that belong to no other set $Q_i$. So for small $r>0$ the open sets $O_i=\{a\in P:d(a,Q_i)<r\}$ satisfy $O_i\cap O_j=\emptyset$ for $|i-j|\ge2$, and $a_1$ belongs only to $O_1$ and $a_n$ only to $O_n$. As $h$ is uniformly continuous, we can choose $r$ also such that $d(h(a),P^\varphi_i)<\frac\varepsilon2$ for all $a\in O_i$. By {prf:ref}`thm-lebesgue-number` there is an epimorphism $\chi\colon\mathbb{P}\to[m]$ so fine that every set $P^\chi_j$ is contained in one of the sets $O_i$. Let $g(j)$ be an index with $P^\chi_j\subseteq O_{g(j)}$. As $P^\chi_j\cap P^\chi_{j+1}\ne\emptyset$, we have $|g(j)-g(j+1)|\le1$. If $a_1\in P^\chi_j$, then $g(j)=1$, and if $a_n\in P^\chi_j$, then $g(j)=n$. So $g\colon[m]\to[n]$ is surjective, and it is an epimorphism.

By projective ultrahomogeneity there is an automorphism $\alpha$ of $\mathbb{P}$ with $\varphi\circ\alpha=g\circ\chi$. Let $x\in\mathbb{P}$ and $i=g(\chi(x))$. Then $\bar\alpha(q(x))=q(\alpha(x))\in P^\varphi_i$. On the other hand $q(x)\in P^\chi_{\chi(x)}\subseteq O_i$, so $h(q(x))$ has distance less than $\frac\varepsilon2$ from a point of $P^\varphi_i$. Since $P^\varphi_i$ has a diameter less than $\frac\varepsilon2$, we obtain $d(\bar\alpha(q(x)),h(q(x)))<\varepsilon$.

This proves density in the topology of {prf:ref}`def-homeomorphism-group`. For if $f$ is a homeomorphism of $P$, $b\in P$, and $y=f^{-1}(b)$, then $d(f^{-1}(b),h^{-1}(b))=d(h^{-1}(h(y)),h^{-1}(f(y)))$. As $h^{-1}$ is uniformly continuous, this distance is small for all $b\in P$ if $d(f(a),h(a))$ is small for all $a\in P$.
:::

:::{prf:remark} Conjugacy classes
:label: rem-pseudo-arc-conjugacy

{prf:ref}`thm-projective-automorphisms-dense` reduces some questions on the homeomorphism group of the pseudo-arc $P$ to combinatorial questions on finite paths. There is a sequence $(h_n)_{n\in\mathbb{N}}$ of homeomorphisms of $P$ such that the sequences $(gh_ng^{-1})_{n\in\mathbb{N}}$, where $g$ is a homeomorphism of $P$, are dense in the product of countably many copies of this group. In particular the group has a dense conjugacy class. But not every homeomorphism of $P$ is conjugate to one of the homeomorphisms $\bar\alpha$, where $\alpha$ is an automorphism of $\mathbb{P}$. The proofs are left out here.
:::

% history

Irwin and Solecki introduced projective Fraïssé limits in 2006, as a dual form of the Fraïssé limits of model theory, which are the subject of [](#sec-fraisse-limits), and applied them to the pseudo-arc {cite:p}`IrwinSolecki2006`. The definitions, the lemmas on epimorphisms, and the theorem on existence and uniqueness are taken from there (Sections 2.1, 2.2, and 2.3 of {cite}`IrwinSolecki2006`). The languages considered there may also contain function symbols, which are interpreted by continuous functions, and this page admits only relation symbols. Irwin and Solecki point out that their classes, in contrast to those of model theory, are not required to have a hereditary property, because the classes to which they apply the theorem do not have it (p. 3083 of {cite}`IrwinSolecki2006`). The name extension property for the condition of {prf:ref}`def-projective-extension-property` is also used by Kwiatkowska (Proposition 1.2 of {cite}`Kwiatkowska2014`).

The amalgamation of finite paths and {prf:ref}`thm-projective-limit-pseudo-arc` are results of Irwin and Solecki, who consider the paths with at least two elements (Theorem 3.1, Lemma 4.1, and Theorem 4.2 of {cite}`IrwinSolecki2006`). Adjoining the one-element path leaves the limit unchanged. The unique map from the limit onto this path is an epimorphism, so universality and ultrahomogeneity hold for this extra target, and the original finite quotients still refine every clopen partition. The proofs given here differ from theirs: the amalgamation is derived from the fact that a finite graph has an even number of vertices with an odd degree, and the hereditary indecomposability of the quotient from the crooked walks of {prf:ref}`lem-crooked-walks`. Bartoš and Kubiś observe that Mioduszewski had already constructed the pseudo-arc as a Fraïssé limit in the early 1960s, without this terminology, from copies of the interval and piecewise linear maps (p. 2 of {cite}`BartosKubis2026`). Other continua have since been obtained as quotients of projective limits, among them the Lelek fan by Bartošová and Kwiatkowska {cite:p}`BartosovaKwiatkowska2015`, (p. 2 of {cite}`BartosKubis2026`).

The density assertion of {prf:ref}`thm-projective-automorphisms-dense` follows from a lemma of Irwin and Solecki on maps from the pseudo-arc onto chainable continua (Lemma 4.8 of {cite}`IrwinSolecki2006`), and Kwiatkowska used it in this form for the study of conjugacy classes (Section 2 of {cite}`Kwiatkowska2014`). That different automorphisms induce different homeomorphisms is also a special case of a result of Poór and Solecki (Proposition A.5 of {cite}`PoorSolecki2026`). An article of 2014 by Kwiatkowska, to which an erratum appeared in 2025, states that the homeomorphism group of the pseudo-arc has a dense conjugacy class, and attributes the result to unpublished work of Oppenheim (Theorem 2.1 of {cite}`Kwiatkowska2014`). The erratum replaces this result by a theorem on the involutions in the group, on which the group acts by conjugation with a dense orbit (Erratum, Theorem 2.1 of {cite}`Kwiatkowska2014`). It adds that it was not known whether this group or the automorphism group of the limit has a dense conjugacy class, and that all existing proofs seemed to have a flaw (Erratum, Remark 2.3, p. 489 of {cite}`Kwiatkowska2014`). The journal received the erratum on 14 December 2024 (Erratum, p. 487 of {cite}`Kwiatkowska2014`). Bice and Malicki submitted their preprint to arXiv on 29 December 2024. They write, with a reference to a revised version of the article, that all attempts to prove the existence of a dense conjugacy class with projective Fraïssé limits had been flawed until then, and prove it by another method (Section 1 and Theorem 4.19 of {cite}`BiceMalicki2024`). Poór and Solecki return to projective limits and prove the stronger statement on sequences of homeomorphisms in {prf:ref}`rem-pseudo-arc-conjugacy`, and also that some homeomorphisms are not conjugate to any that comes from an automorphism of the limit (Theorems 1.1 and 1.3 of {cite}`PoorSolecki2026`). The remark rests on these two works, which are preprints.
