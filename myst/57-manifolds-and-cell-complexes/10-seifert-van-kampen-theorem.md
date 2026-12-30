(sec-seifert-van-kampen-theorem)=
# The Seifert–van Kampen theorem

The Seifert–van Kampen theorem computes the fundamental group of a space that is the union of open sets with path-connected intersections from the fundamental groups of these sets. If two open sets have a simply connected intersection, for instance, the fundamental group of their union is the free product of the two fundamental groups. The theorem has a simpler form for the fundamental groupoid, in which nothing has to be assumed about the intersections. We prove this form first and derive the others from it.

This page contains the following statements.

* {prf:ref}`thm-van-kampen-groupoid`: functors on the fundamental groupoids of the members of a cover that agree on the intersections define a functor on the fundamental groupoid of the space.
* {prf:ref}`lem-groupoid-functors-to-groups`: functors from a fundamental groupoid to a group.
* {prf:ref}`thm-seifert-van-kampen`: the Seifert–van Kampen theorem for families of sets.
* {prf:ref}`cor-seifert-van-kampen-two-sets`: the case of two sets, and presentations.
* {prf:ref}`cor-simply-connected-unions`: unions of simply connected sets, and suspensions.
* {prf:ref}`def-wedge-of-spaces` and {prf:ref}`thm-fundamental-group-wedge`: wedges, and the free group of a wedge of circles.
* {prf:ref}`thm-fundamental-group-gluing-cylinders`: the fundamental group after cylinders or intervals have been glued to a space, and HNN extensions.
* {prf:ref}`thm-fundamental-group-graph`: maximal trees, and the fundamental group of a graph.
* {prf:ref}`thm-fundamental-group-attaching-cells`: the fundamental group after cells of dimension at least $2$ have been attached.
* {prf:ref}`cor-fundamental-group-skeletons`: the fundamental group of a CW complex is that of its $2$-skeleton.
* {prf:ref}`thm-groups-as-fundamental-groups`: every group is a fundamental group, and the finitely presented groups are the fundamental groups of the finite complexes.
* {prf:ref}`ex-fundamental-groups-of-surfaces`: polygons whose sides are glued together, and closed surfaces.
* {prf:ref}`ex-torus-knot-groups`: complements of circles and of torus knots.

Paths, their concatenations, and the fundamental groupoid $\Pi(X)$ are those of [](#sec-fundamental-groupoid). In $\gamma\cdot\delta$ the path $\gamma$ is traversed first, $\overline{\gamma}$ is the reversed path, and $c_x$ is the constant path at $x$. For a path $\gamma$ and $0\le a<b\le1$ we write $\gamma_{[a,b]}$ for the path $s\mapsto\gamma((1-s)a+sb)$. If $x\in A\subseteq X$ and $\alpha$ is a loop at $x$ in $A$, its class in $\pi_1(A,x)$ is mapped to its class in $\pi_1(X,x)$ by the homomorphism that the inclusion induces, which need not be injective. The normal closure of a subset $R$ of a group is denoted by $\langle\langle R\rangle\rangle$, and the free group on a set $S$ by $F(S)$. Presentations $\langle S\mid R\rangle$ are those of {prf:ref}`def-finitely-presented-group`. The free product $*_{i\in I}G_i$ of groups is the case of a trivial amalgamated subgroup in {prf:ref}`def-amalgam-hnn`. Homomorphisms $\psi_i\colon G_i\to H$ to a group $H$ have exactly one common extension to a homomorphism $*_{i\in I}G_i\to H$.

A group $H$ is regarded as a category with one object, whose morphisms are the elements of $H$ and in which the composite of $h$ followed by $k$ is $hk$. So a functor $F\colon\Pi(X)\to H$ assigns to every path $\gamma$ in $X$ an element $F(\gamma)\in H$ that depends only on the homotopy class of $\gamma$, such that $F(\gamma\cdot\delta)=F(\gamma)F(\delta)$ whenever $\gamma\cdot\delta$ is defined. Then $F(c_x)=1$ and $F(\overline{\gamma})=F(\gamma)^{-1}$, and $[\alpha]\mapsto F(\alpha)$ is a homomorphism $\pi_1(X,x)\to H$ for every $x\in X$, the *restriction* of $F$ to $\pi_1(X,x)$. We write $F(\gamma)$ for $F([\gamma])$ also for functors to other categories.

## Fundamental groupoids of unions

:::{prf:theorem} Van Kampen theorem for fundamental groupoids
:label: thm-van-kampen-groupoid

Let $X$ be a topological space and $(U_i)_{i\in I}$ a family of subsets of $X$ whose interiors cover $X$. Let $\mathcal C$ be a category and, for every $i\in I$, let $F_i\colon\Pi(U_i)\to\mathcal C$ be a functor. Suppose that for all $i,j\in I$ the functors $F_i$ and $F_j$ agree on $\Pi(U_i\cap U_j)$, that is, $F_i(y)=F_j(y)$ for every point $y$ of $U_i\cap U_j$ and $F_i(\gamma)=F_j(\gamma)$ for every path $\gamma$ in $U_i\cap U_j$. Then there is exactly one functor $F\colon\Pi(X)\to\mathcal C$ with $F(y)=F_i(y)$ for $y\in U_i$ and $F(\gamma)=F_i(\gamma)$ for every path $\gamma$ in $U_i$, for all $i\in I$.
:::

:::{prf:proof}
Put $F(y)=F_i(y)$ for $y\in U_i$. This does not depend on $i$. Call a path $\gamma$ in $X$ *small* if its image is contained in some $U_i$, and then put $F(\gamma)=F_i(\gamma)$. This does not depend on $i$ either, because $F_i$ and $F_j$ agree on $\Pi(U_i\cap U_j)$. Two small paths that are homotopic in one of the sets $U_i$ have the same value. If $\gamma$ is a small path and $0\le a<b<c\le1$, then $\gamma_{[a,c]}$ is homotopic to $\gamma_{[a,b]}\cdot\gamma_{[b,c]}$ in the same set $U_i$, since the two paths differ by a reparametrisation ({prf:ref}`prop-path-homotopy-operations`(4)). So $F(\gamma_{[a,c]})=F(\gamma_{[b,c]})\circ F(\gamma_{[a,b]})$.

Let $\gamma$ be any path in $X$. By {prf:ref}`thm-lebesgue-number`, applied to the inverse images of the interiors of the sets $U_i$, there is a subdivision $0=t_0<\dots<t_n=1$ such that all paths $\gamma_{[t_{k-1},t_k]}$ are small. We call it admissible for $\gamma$ and define

$$
F(\gamma)=F(\gamma_{[t_{n-1},t_n]})\circ\dots\circ F(\gamma_{[t_0,t_1]}).
$$

By the formula above, the value does not change if a point is added to the subdivision. Any two admissible subdivisions have a common refinement, so $F(\gamma)$ does not depend on the subdivision, and for small paths the definition agrees with the earlier one. If $\gamma\cdot\delta$ is defined, a subdivision of $[0,1]$ that contains $\frac12$ and is admissible for $\gamma\cdot\delta$ consists of admissible subdivisions for $\gamma$ and for $\delta$. So $F(\gamma\cdot\delta)=F(\delta)\circ F(\gamma)$. Moreover $F(c_y)$ is the identity morphism of $F(y)$.

Let $h\colon[0,1]\times[0,1]\to X$ be a homotopy relative to $\{0,1\}$ from a path $\gamma$ to a path $\gamma'$. By {prf:ref}`thm-lebesgue-number` there is a subdivision $0=t_0<\dots<t_n=1$ such that $h$ maps every square $[t_{k-1},t_k]\times[t_{l-1},t_l]$ into some set $U_i$. Let $\beta_{k,l}$ be the path $s\mapsto h((1-s)t_{k-1}+st_k,t_l)$ for $1\le k\le n$ and $0\le l\le n$, and let $\nu_{k,l}$ be the path $s\mapsto h(t_k,(1-s)t_{l-1}+st_l)$ for $0\le k\le n$ and $1\le l\le n$. By {prf:ref}`lem-homotopy-square` the paths $\beta_{k,l-1}\cdot\nu_{k,l}$ and $\nu_{k-1,l}\cdot\beta_{k,l}$ are homotopic in one of the sets $U_i$, so

$$
F(\nu_{k,l})\circ F(\beta_{k,l-1})=F(\beta_{k,l})\circ F(\nu_{k-1,l}).
$$

Let $B_l=F(\beta_{n,l})\circ\dots\circ F(\beta_{1,l})$, which is the value of $F$ at the path $s\mapsto h(s,t_l)$. If we apply the formula successively for $k=n,n-1,\dots,1$, we obtain $F(\nu_{n,l})\circ B_{l-1}=B_l\circ F(\nu_{0,l})$. The paths $\nu_{0,l}$ and $\nu_{n,l}$ are constant, so $B_{l-1}=B_l$. Hence $F(\gamma)=B_0=B_n=F(\gamma')$.

So $F$ is a functor on $\Pi(X)$ with the required properties. It is the only one, because by {prf:ref}`prop-path-homotopy-operations`(4) every path $\gamma$ is homotopic to a concatenation of the paths $\gamma_{[t_{k-1},t_k]}$ for an admissible subdivision, and the values at small paths and at points are prescribed.
:::

In other words, $\Pi(X)$ is the colimit of the groupoids $\Pi(U_i)$ and $\Pi(U_i\cap U_j)$. For two sets it is a pushout. To pass from groupoids to groups we need the following description of the functors with values in a group.

:::{prf:lemma} Functors to groups
:label: lem-groupoid-functors-to-groups

Let $X$ be a path-connected space, $x\in X$, and $H$ a group.

1. For every $y\in X$ let $\delta_y$ be a path from $x$ to $y$ and $h_y\in H$, with $\delta_x=c_x$ and $h_x=1$. For every homomorphism $\psi\colon\pi_1(X,x)\to H$ there is exactly one functor $F\colon\Pi(X)\to H$ whose restriction to $\pi_1(X,x)$ is $\psi$ and which satisfies $F(\delta_y)=h_y$ for all $y\in X$. For a path $\gamma$ from $y$ to $z$ its value is $F(\gamma)=h_y^{-1}\,\psi([\delta_y\cdot\gamma\cdot\overline{\delta_z}])\,h_z$.
1. For every map $\kappa\colon X\to H$ the assignment $\gamma\mapsto\kappa(\gamma(0))^{-1}\kappa(\gamma(1))$ is a functor $\Pi(X)\to H$. A functor $F\colon\Pi(X)\to H$ has this form if and only if its restriction to $\pi_1(X,x)$ is trivial. This holds for all $F$ if $X$ is simply connected.

:::

:::{prf:proof}
(1) Let $\gamma$ be a path from $y$ to $z$. It is homotopic to $\overline{\delta_y}\cdot(\delta_y\cdot\gamma\cdot\overline{\delta_z})\cdot\delta_z$, so a functor with the required properties has the value in the statement. Conversely, define $F$ by this formula. The value depends only on the class of $\gamma$. If $\varepsilon$ is a path from $z$ to $w$, then $[\delta_y\cdot\gamma\cdot\overline{\delta_z}][\delta_z\cdot\varepsilon\cdot\overline{\delta_w}]=[\delta_y\cdot\gamma\cdot\varepsilon\cdot\overline{\delta_w}]$, and so $F(\gamma)F(\varepsilon)=F(\gamma\cdot\varepsilon)$. For a loop $\alpha$ at $x$ we have $F(\alpha)=\psi([\alpha])$, since $\delta_x$ is constant and $h_x=1$. Finally $F(\delta_y)=h_x^{-1}\psi([c_x\cdot\delta_y\cdot\overline{\delta_y}])h_y=h_y$.

(2) The first assertion is clear. A functor of this form is trivial on loops. Conversely, let $F$ be trivial on $\pi_1(X,x)$, choose paths $\delta_y$ from $x$ to $y$ with $\delta_x=c_x$, and put $\kappa(y)=F(\delta_y)$. By the formula in (1), $F(\gamma)=\kappa(y)^{-1}\kappa(z)$ for every path $\gamma$ from $y$ to $z$.
:::

## Fundamental groups of unions

:::{prf:theorem} Seifert–van Kampen theorem
:label: thm-seifert-van-kampen

Let $X$ be a topological space, $x\in X$, and $(U_i)_{i\in I}$ a nonempty family of subsets of $X$ that contain $x$ and whose interiors cover $X$. For a loop $\omega$ at $x$ in $U_i$ let $[\omega]_i$ be its class in $\pi_1(U_i,x)$.

1. If $U_i\cap U_j$ is path-connected for all $i,j\in I$, then $X$ is path-connected, and $\pi_1(X,x)$ is generated by the images of the groups $\pi_1(U_i,x)$.
1. Let $U_i\cap U_j\cap U_k$ be path-connected for all $i,j,k\in I$, and let $\psi_i\colon\pi_1(U_i,x)\to H$ be homomorphisms to a group $H$ such that $\psi_i([\omega]_i)=\psi_j([\omega]_j)$ for all $i,j\in I$ and all loops $\omega$ at $x$ in $U_i\cap U_j$. Then there is exactly one homomorphism $\psi\colon\pi_1(X,x)\to H$ with $\psi([\omega])=\psi_i([\omega]_i)$ for all $i\in I$ and all loops $\omega$ at $x$ in $U_i$.
1. Under the assumption of (2) on the sets $U_i$, the inclusions induce an isomorphism

   $$
   \Bigl(\mathop{*}_{i\in I}\pi_1(U_i,x)\Bigr)\Big/N\longrightarrow\pi_1(X,x),
   $$

   where $N$ is the normal closure of the set of all elements $[\omega]_i[\omega]_j^{-1}$ with $i,j\in I$ and a loop $\omega$ at $x$ in $U_i\cap U_j$.

:::

:::{prf:proof}
(1) For $i=j$ the assumption says that every $U_i$ is path-connected. The union $X$ of these sets is path-connected, since all of them contain $x$. Let $\gamma$ be a loop at $x$ in $X$. By {prf:ref}`thm-lebesgue-number` there are a subdivision $0=t_0<\dots<t_n=1$ and indices $i(1),\dots,i(n)$ such that $\gamma([t_{k-1},t_k])\subseteq U_{i(k)}$ for all $k$. For $0<k<n$ choose a path $\varepsilon_k$ from $x$ to $\gamma(t_k)$ in $U_{i(k)}\cap U_{i(k+1)}$, and let $\varepsilon_0=\varepsilon_n=c_x$. Then $\gamma$ is homotopic to the concatenation of the loops $\varepsilon_{k-1}\cdot\gamma_{[t_{k-1},t_k]}\cdot\overline{\varepsilon_k}$, and the $k$-th of them is a loop in $U_{i(k)}$.

(2) The homomorphism is unique by (1), whose assumption follows from that of (2) with $k=j$. For every $y\in X$ choose an index $i(y)$ with $y\in U_{i(y)}$ and a path $\gamma_y$ from $x$ to $y$ in $U_{i(y)}$, with $\gamma_x=c_x$. For $i\in I$ and $y\in U_i$ choose a path $\delta^i_y$ from $x$ to $y$ in $U_i\cap U_{i(y)}$, with $\delta^i_x=c_x$. By {prf:ref}`lem-groupoid-functors-to-groups`(1) there is a functor $F_i\colon\Pi(U_i)\to H$ whose restriction to $\pi_1(U_i,x)$ is $\psi_i$ and with

$$
F_i(\delta^i_y)=\psi_{i(y)}([\delta^i_y\cdot\overline{\gamma_y}]_{i(y)})\qquad(y\in U_i).
$$

The same formula holds for every path $\delta$ from $x$ to $y$ in $U_i\cap U_{i(y)}$ in the place of $\delta^i_y$. Indeed $\omega=\delta\cdot\overline{\delta^i_y}$ is a loop at $x$ in $U_i\cap U_{i(y)}$, and so

$$
F_i(\delta)=\psi_i([\omega]_i)F_i(\delta^i_y)=\psi_{i(y)}([\omega]_{i(y)})\,\psi_{i(y)}([\delta^i_y\cdot\overline{\gamma_y}]_{i(y)})=\psi_{i(y)}([\delta\cdot\overline{\gamma_y}]_{i(y)}).
$$

We show that $F_i$ and $F_j$ agree on $\Pi(U_i\cap U_j)$. Let $\gamma$ be a path in $U_i\cap U_j$ from $y$ to $z$. Choose a path $\delta$ from $x$ to $y$ in $U_i\cap U_j\cap U_{i(y)}$ and a path $\varepsilon$ from $x$ to $z$ in $U_i\cap U_j\cap U_{i(z)}$. By the last formula $F_i(\delta)=F_j(\delta)$ and $F_i(\varepsilon)=F_j(\varepsilon)$, since the right-hand side does not depend on $i$. The path $\delta\cdot\gamma\cdot\overline{\varepsilon}$ is a loop at $x$ in $U_i\cap U_j$, so $F_i$ and $F_j$ have the same value at it by the assumption on $\psi_i$ and $\psi_j$. Hence $F_i(\gamma)=F_j(\gamma)$.

By {prf:ref}`thm-van-kampen-groupoid` there is a functor $F\colon\Pi(X)\to H$ that extends all functors $F_i$. Its restriction to $\pi_1(X,x)$ is the required homomorphism.

(3) Let $P$ be the free product and $\Phi\colon P\to\pi_1(X,x)$ the homomorphism induced by the inclusions. It is surjective by (1), and $N\subseteq\ker\Phi$. Apply (2) to the group $H=P/N$ and to the homomorphisms $\psi_i\colon\pi_1(U_i,x)\to P\to P/N$, which satisfy the condition in (2) by the definition of $N$. We obtain a homomorphism $\psi\colon\pi_1(X,x)\to P/N$ such that $\psi\circ\Phi$ agrees with the projection $P\to P/N$ on the factors of $P$, and hence on $P$. So $\ker\Phi\subseteq N$.
:::

The assumption on the intersections of two sets cannot be omitted in (1). The circle is the union of two open arcs, which are simply connected, but its fundamental group is not trivial. The assumption on the intersections of three sets is needed in (3), as the example after {prf:ref}`thm-fundamental-group-graph` shows. For two sets it is contained in the assumption that the two sets and their intersection are path-connected.

:::{prf:corollary} Seifert–van Kampen theorem for two sets
:label: cor-seifert-van-kampen-two-sets

Let $U$ and $V$ be subsets of a topological space $X$ whose interiors cover $X$. Suppose that $U$, $V$, and $U\cap V$ are path-connected, and let $x\in U\cap V$. Let $i\colon\pi_1(U\cap V,x)\to\pi_1(U,x)$ and $j\colon\pi_1(U\cap V,x)\to\pi_1(V,x)$ be induced by the inclusions, and let $T$ be a generating set of $\pi_1(U\cap V,x)$.

1. The inclusions induce an isomorphism from $(\pi_1(U,x)*\pi_1(V,x))/N$ onto $\pi_1(X,x)$, where $N$ is the normal closure of the set of the elements $i(\omega)j(\omega)^{-1}$ with $\omega\in T$.
1. Let $\pi_1(U,x)=\langle S\mid R\rangle$ and $\pi_1(V,x)=\langle S'\mid R'\rangle$ with disjoint sets $S$ and $S'$. For $\omega\in T$ let $u_\omega\in F(S)$ and $v_\omega\in F(S')$ represent $i(\omega)$ and $j(\omega)$. Then

   $$
   \pi_1(X,x)=\langle S\cup S'\mid R\cup R'\cup\{u_\omega v_\omega^{-1}\mid\omega\in T\}\rangle.
   $$

   So $\pi_1(X,x)$ is finitely presented if $\pi_1(U,x)$ and $\pi_1(V,x)$ are finitely presented and $\pi_1(U\cap V,x)$ is finitely generated.
1. If $U\cap V$ is simply connected, then $\pi_1(X,x)$ is the free product of $\pi_1(U,x)$ and $\pi_1(V,x)$. If $i$ and $j$ are injective, then $\pi_1(X,x)$ is the amalgamated free product of $\pi_1(U,x)$ and $\pi_1(V,x)$ along $\pi_1(U\cap V,x)$.
1. If $V$ is simply connected, then the homomorphism $\pi_1(U,x)\to\pi_1(X,x)$ is surjective, and its kernel is the normal closure of $i(T)$. If in addition $U\cap V$ is simply connected, it is an isomorphism.

:::

:::{prf:proof}
All intersections of three of the sets $U$ and $V$ are $U$, $V$, or $U\cap V$, so {prf:ref}`thm-seifert-van-kampen` applies to the family with the members $U$ and $V$. It gives (1) with the normal closure $N'$ of all elements $i(\omega)j(\omega)^{-1}$ in the place of $N$. The set of the $\omega\in\pi_1(U\cap V,x)$ with $i(\omega)N=j(\omega)N$ is a subgroup that contains $T$. So it is the whole group, and $N'=N$. The group with the presentation in (2) has the same universal property as the quotient in (1). Homomorphisms from it to a group $H$ correspond to pairs of homomorphisms $\pi_1(U,x)\to H$ and $\pi_1(V,x)\to H$ that agree on the elements $i(\omega)$ and $j(\omega)$ for $\omega\in T$. The two groups are therefore isomorphic, by an isomorphism that respects the generators. The assertions (3) and (4) are special cases of (1). For (4) note that $\pi_1(V,x)$ is trivial, so that $N$ is the normal closure of $i(T)$ in $\pi_1(U,x)$.
:::

:::{prf:corollary} Unions of simply connected sets
:label: cor-simply-connected-unions

1. Let $(U_i)_{i\in I}$ be a nonempty family of simply connected subsets of a topological space $X$ whose interiors cover $X$ and that have a common point. If all sets $U_i\cap U_j$ are path-connected, then $X$ is simply connected.
1. Let $Y$ be a nonempty path-connected space. Its *suspension* $\Sigma Y$, the quotient space of $Y\times[-1,1]$ in which $Y\times\{1\}$ is identified to a point $p_+$ and $Y\times\{-1\}$ to a point $p_-$, is simply connected.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-seifert-van-kampen`(1) the space $X$ is path-connected, and its fundamental group is generated by images of trivial groups.

(2) Let $q\colon Y\times[-1,1]\to\Sigma Y$ be the quotient map. The sets $U_+=\Sigma Y\setminus\{p_-\}$ and $U_-=\Sigma Y\setminus\{p_+\}$ are open and cover $\Sigma Y$. The map $((y,s),t)\mapsto q(y,(1-t)s+t)$ from $(Y\times(-1,1])\times[0,1]$ to $U_+$ is compatible with the identifications. The restriction of $q$ to the inverse image $Y\times(-1,1]$ of the open set $U_+$ is a quotient map onto $U_+$, and so is its product with the identity map of $[0,1]$ ({prf:ref}`thm-quotient-map-product`). So we obtain a homotopy from the identity map of $U_+$ to a constant map. Hence $U_+$ is contractible, and so is $U_-$. Contractible spaces are simply connected ({prf:ref}`prop-simply-connected-permanence`). The set $U_+\cap U_-=q(Y\times(-1,1))$ is path-connected, as a continuous image of a path-connected space. So (1) applies.
:::

The sphere $S^{n+1}$ is homeomorphic to the suspension of $S^n$. So (2) shows again that $S^n$ is simply connected for $n\ge2$ ({prf:ref}`thm-spheres-connected`).

:::{prf:definition} Wedge
:label: def-wedge-of-spaces

Let $(X_i)_{i\in I}$ be a family of topological spaces with points $x_i\in X_i$. The *wedge* $\bigvee_{i\in I}X_i$ is the quotient space of the topological sum of the spaces $X_i$ and of a point $*$ in which all points $x_i$ are identified with $*$. The point $*$ is its *base point*. For two spaces one writes $X_1\vee X_2$.
:::

The canonical maps $X_i\to\bigvee_{i\in I}X_i$ are embeddings. Indeed, let $O$ be an open subset of $X_i$. If $x_i\notin O$, the image of $O$ is open, and if $x_i\in O$, the union of the image of $O$ and of the images of all spaces $X_j$ with $j\ne i$ is open. We regard the spaces $X_i$ as subspaces of the wedge. Then $X_i\cap X_j=\{*\}$ for $i\ne j$.

:::{prf:theorem} Fundamental group of a wedge
:label: thm-fundamental-group-wedge

Let $(X_i)_{i\in I}$ be path-connected spaces with points $x_i\in X_i$. Suppose that every $x_i$ has an open neighbourhood $V_i$ in $X_i$ for which there is a continuous map $h_i\colon V_i\times[0,1]\to V_i$ with $h_i(v,0)=v$, $h_i(v,1)=x_i$, and $h_i(x_i,t)=x_i$ for all $v\in V_i$ and $t\in[0,1]$. Then the inclusions induce an isomorphism

$$
\mathop{*}_{i\in I}\pi_1(X_i,x_i)\to\pi_1\Bigl(\bigvee_{i\in I}X_i,*\Bigr).
$$

In particular, for a set $S$ and circles $S^1_s=S^1$ with the base point $1$, the fundamental group of $\bigvee_{s\in S}S^1_s$ is a free group. The classes of the loops $t\mapsto e^{2\pi it}$ in the circles $S^1_s$ form a basis.
:::

:::{prf:proof}
If $I$ is empty, both groups are trivial. Let $I$ be nonempty, $W=\bigvee_{i\in I}X_i$, $C=\bigcup_{k\in I}V_k$, and $U_i=X_i\cup C$. The sets $C$ and $U_i$ are open in $W$, because their inverse images in the topological sum are open. They are unions of path-connected sets that contain $*$, where a point $v$ of $V_k$ is joined to $*$ by the path $t\mapsto h_k(v,t)$. For $i\ne j$ we have $U_i\cap U_j=C$. So all intersections of two or three of the sets $U_i$ are path-connected.

The restriction of the quotient map to the inverse image of $C$ is a quotient map onto $C$, and it remains one after taking the product with $[0,1]$ ({prf:ref}`thm-quotient-map-product`). So the maps $h_k$ define a continuous map $C\times[0,1]\to C$, which is a homotopy from the identity map to a constant map. Hence $\pi_1(C,*)$ is trivial. In the same way the maps $h_k$ for $k\ne i$ and the map $(y,t)\mapsto y$ on $X_i\times[0,1]$ define a homotopy on $U_i$ relative to $X_i$ from the identity map to a map $U_i\to X_i\subseteq U_i$. So the inclusion $X_i\to U_i$ is a homotopy equivalence and induces an isomorphism $\pi_1(X_i,x_i)\to\pi_1(U_i,*)$ ({prf:ref}`thm-fundamental-group-homotopy`). In {prf:ref}`thm-seifert-van-kampen`(3) the normal subgroup $N$ is trivial, since a loop in $U_i\cap U_j=C$ with $i\ne j$ is null-homotopic in $C$.

For a circle one can take $V_s=S^1\setminus\{-1\}$, which is homeomorphic to an open interval. The group $\pi_1(S^1,1)$ is infinite cyclic, generated by the class of $t\mapsto e^{2\pi it}$ ({prf:ref}`thm-fundamental-group-circle`).
:::

## Gluing cylinders and intervals

:::{prf:theorem} Gluing cylinders to a space
:label: thm-fundamental-group-gluing-cylinders

Let $X$ be a path-connected space and $(A_j)_{j\in J}$ a family of nonempty path-connected spaces. For $j\in J$ let $f_j,g_j\colon A_j\to X$ be continuous maps. Let $Z$ be the quotient space of the topological sum of $X$ and of the spaces $A_j\times[0,1]$ in which $(a,0)$ is identified with $f_j(a)$ and $(a,1)$ with $g_j(a)$, for all $j\in J$ and $a\in A_j$. Let $q_j\colon A_j\times[0,1]\to Z$ be the canonical map. Let $x\in X$. For every $j\in J$ choose a point $a_j\in A_j$ and paths $\alpha_j$ from $x$ to $f_j(a_j)$ and $\beta_j$ from $x$ to $g_j(a_j)$ in $X$. Let $\tau_j$ be the path $s\mapsto q_j(a_j,s)$. For $\omega\in\pi_1(A_j,a_j)$, represented by a loop $\alpha$, let

$$
f_j^\sharp(\omega)=[\alpha_j\cdot(f_j\circ\alpha)\cdot\overline{\alpha_j}],\qquad g_j^\sharp(\omega)=[\beta_j\cdot(g_j\circ\alpha)\cdot\overline{\beta_j}]
$$

in $\pi_1(X,x)$.

1. The space $X$ is a closed subspace of $Z$, and there is an isomorphism

   $$
   \bigl(\pi_1(X,x)*F(\{t_j\mid j\in J\})\bigr)/N\to\pi_1(Z,x)
   $$

   that is induced by the inclusion on $\pi_1(X,x)$ and sends $t_j$ to $[\alpha_j\cdot\tau_j\cdot\overline{\beta_j}]$. Here $N$ is the normal closure of the elements $t_jg_j^\sharp(\omega)t_j^{-1}f_j^\sharp(\omega)^{-1}$, where $j\in J$ and $\omega$ runs through a generating set of $\pi_1(A_j,a_j)$.
1. If $Z$ is obtained from $X$ by attaching $1$-cells $e_j$, that is, if every $A_j$ is a point, then $\pi_1(Z,x)$ is the free product of $\pi_1(X,x)$ and of the free group with the basis $[\alpha_j\cdot\tau_j\cdot\overline{\beta_j}]$, $j\in J$.
1. If $J=\{j\}$ has one element and $f_j^\sharp$ and $g_j^\sharp$ are injective, then $\pi_1(Z,x)$ is the HNN extension of $(A,\pi_1(X,x),\theta)$ in the sense of {prf:ref}`def-amalgam-hnn`, where $A$ is the image of $g_j^\sharp$ and $\theta=f_j^\sharp\circ(g_j^\sharp)^{-1}\colon A\to\pi_1(X,x)$.

:::

:::{prf:proof}
The canonical map $X\to Z$ is injective, and it maps a closed set $B\subseteq X$ onto a closed set, whose inverse images in $A_j\times[0,1]$ are the closed sets $f_j^{-1}(B)\times\{0\}\cup g_j^{-1}(B)\times\{1\}$. So $X$ is a closed subspace of $Z$. Let $V=Z\setminus X$, and let $U$ be the complement of the closed set $\bigcup_jq_j(A_j\times\{\frac12\})$ in $Z$. The sets $U$ and $V$ are open and cover $Z$. The set $V$ is homeomorphic to the sum of the spaces $A_j\times(0,1)$. For $0\le t\le1$ let $r_t\colon U\to U$ be the identity on $X$, and let

$$
r_t(q_j(a,s))=\begin{cases}q_j(a,(1-t)s)&\text{if }0\le s<\frac12,\\q_j(a,(1-t)s+t)&\text{if }\frac12<s\le1.\end{cases}
$$

By {prf:ref}`thm-quotient-map-product` the map $(u,t)\mapsto r_t(u)$ is continuous. So $r=r_1$ is a retraction of $U$ onto $X$, and it is homotopic to the identity map of $U$ relative to $X$.

*Relations.* Let $\alpha$ be a loop at $a_j$ in $A_j$. Apply {prf:ref}`thm-fundamental-groupoid-functor`(2) to the homotopy $q_j$ from $f_j$ to $g_j$, regarded as maps from $A_j$ to $Z$. It shows that $(f_j\circ\alpha)\cdot\tau_j$ is homotopic to $\tau_j\cdot(g_j\circ\alpha)$. So for $T_j=[\alpha_j\cdot\tau_j\cdot\overline{\beta_j}]$ and $\omega=[\alpha]$ the equation $f_j^\sharp(\omega)=T_jg_j^\sharp(\omega)T_j^{-1}$ holds in $\pi_1(Z,x)$. Let $Q$ be the quotient in (1). We obtain a homomorphism $\Phi\colon Q\to\pi_1(Z,x)$. Since $f_j^\sharp$ and $g_j^\sharp$ are homomorphisms, the relation $f_j^\sharp(\omega)=t_jg_j^\sharp(\omega)t_j^{-1}$ holds in $Q$ for all $\omega\in\pi_1(A_j,a_j)$.

*Generators.* We show that $\Phi$ is surjective. Let $\gamma$ be a loop at $x$ in $Z$. By {prf:ref}`thm-lebesgue-number` there is a subdivision $0=t_0<\dots<t_n=1$ such that every set $\gamma([t_{k-1},t_k])$ is contained in $U$ or in $V$. We choose one with the smallest possible $n$. Then $\gamma(t_k)\in U\cap V$ for $0<k<n$, because otherwise the two parts of $\gamma$ on both sides of $t_k$ would lie in the same one of the sets $U$ and $V$, and $t_k$ could be omitted. So $[\gamma]$ is a composite in $\Pi(Z)$ of classes of paths in $U$ and of paths in $V$ whose end points lie in $U$.

Let $\sigma$ be such a path in $V$. It lies in one of the sets $q_j(A_j\times(0,1))$, and $\sigma=q_j\circ(\sigma_1,\sigma_2)$ with paths $\sigma_1$ in $A_j$ and $\sigma_2$ in $(0,1)$ from $s$ to $s'$, where $s$ and $s'$ are different from $\frac12$. By {prf:ref}`prop-path-homotopy-operations`(5) the class of $\sigma$ is determined by the class of $\sigma_1$ and by $s$ and $s'$. If $s$ and $s'$ lie on the same side of $\frac12$, then $\sigma$ is homotopic to a path in $U$. If $s<\frac12<s'$, let $\varepsilon$ be a path in $A_j$ from $\sigma_1(0)$ to $a_j$. Then $\sigma$ is homotopic to the concatenation of a path in $U$ over $\varepsilon$ from the height $s$ to the height $\frac14$, of the path $(\tau_j)_{[1/4,3/4]}$, and of a path in $U$ over $\overline{\varepsilon}\cdot\sigma_1$ from the height $\frac34$ to the height $s'$. The path $(\tau_j)_{[1/4,3/4]}$ is homotopic to a concatenation of paths in $U$ and of $\tau_j$. If $s>\frac12>s'$, we apply this to the reversed path.

So $[\gamma]$ is a composite of classes of paths in $U$ and of classes $[\tau_j]$ and $[\overline{\tau_j}]$. For $u\in U$ let $\rho_u$ be the path $t\mapsto r_t(u)$ from $u$ to $r(u)$. By {prf:ref}`thm-fundamental-groupoid-functor`(2) a path $\sigma$ in $U$ from $u$ to $v$ is homotopic to $\rho_u\cdot(r\circ\sigma)\cdot\overline{\rho_v}$. The path $\rho_u$ is constant if $u\in X$. In the composite for $[\gamma]$ the classes of the paths $\overline{\rho_v}$ and $\rho_v$ at the end points of successive factors cancel. So $[\gamma]$ is a composite of classes of paths in $X$ and of classes $[\tau_j]^{\pm1}$. Every point $y$ of $X$ is the end point of a path $\varepsilon_y$ in $X$ that begins at $x$. We choose $\varepsilon_x=c_x$ and insert $\overline{\varepsilon_y}\cdot\varepsilon_y$ at the end points of successive factors. Then $[\gamma]$ becomes a product of classes of loops at $x$ in $X$ and of elements $[\varepsilon_y\cdot\tau_j\cdot\overline{\varepsilon_z}]^{\pm1}$ with $y=f_j(a_j)$ and $z=g_j(a_j)$. Finally $[\varepsilon_y\cdot\tau_j\cdot\overline{\varepsilon_z}]=[\varepsilon_y\cdot\overline{\alpha_j}]\,T_j\,[\beta_j\cdot\overline{\varepsilon_z}]$, so $[\gamma]$ lies in the image of $\Phi$.

*Injectivity.* Let $H$ be a group, $\psi\colon\pi_1(X,x)\to H$ a homomorphism, and let $h_j\in H$ for $j\in J$ be elements with

$$
\psi(f_j^\sharp(\omega))=h_j\,\psi(g_j^\sharp(\omega))\,h_j^{-1}\qquad(\omega\in\pi_1(A_j,a_j)).
$$

We construct a homomorphism $\pi_1(Z,x)\to H$ that extends $\psi$ and maps $T_j$ to $h_j$ for all $j$. For $H=Q$, for the canonical homomorphism $\psi$, and for $h_j=t_j$ this gives a homomorphism $\Psi\colon\pi_1(Z,x)\to Q$ such that $\Psi\circ\Phi$ is the identity on the generators of $Q$. So $\Phi$ is injective, and (1) follows.

By {prf:ref}`lem-groupoid-functors-to-groups`(1) there is a functor $G\colon\Pi(X)\to H$ whose restriction to $\pi_1(X,x)$ is $\psi$. Let $F_U(\gamma)=G(r\circ\gamma)$ for every path $\gamma$ in $U$. This is a functor $\Pi(U)\to H$. Put $k_j=G(\alpha_j)^{-1}h_jG(\beta_j)$. For a loop $\alpha$ at $a_j$ in $A_j$ with the class $\omega$ we have $G(f_j\circ\alpha)=G(\alpha_j)^{-1}\psi(f_j^\sharp(\omega))G(\alpha_j)$ and $G(g_j\circ\alpha)=G(\beta_j)^{-1}\psi(g_j^\sharp(\omega))G(\beta_j)$. So the assumption on $h_j$ gives

$$
G(f_j\circ\alpha)=k_j\,G(g_j\circ\alpha)\,k_j^{-1}.
$$

For $y\in A_j$ choose a path $\varepsilon_y$ in $A_j$ from $a_j$ to $y$, with $\varepsilon_{a_j}$ constant, and let $\kappa_j(y)=G(f_j\circ\varepsilon_y)^{-1}\,k_j\,G(g_j\circ\varepsilon_y)$. If $\gamma$ is a path in $A_j$ from $y$ to $z$, the last formula for the loop $\varepsilon_y\cdot\gamma\cdot\overline{\varepsilon_z}$ says that

$$
G(f_j\circ\gamma)=\kappa_j(y)\,G(g_j\circ\gamma)\,\kappa_j(z)^{-1}.
$$

Define $\lambda\colon V\to H$ by $\lambda(q_j(y,s))=1$ for $0<s\le\frac12$ and $\lambda(q_j(y,s))=\kappa_j(y)$ for $\frac12<s<1$. For a path $\gamma=q_j\circ(\gamma_1,\gamma_2)$ in $V$ from $u$ to $v$ let $F_V(\gamma)=\lambda(u)^{-1}\,G(f_j\circ\gamma_1)\,\lambda(v)$. This is a functor $\Pi(V)\to H$.

The functors $F_U$ and $F_V$ agree on $\Pi(U\cap V)$. Indeed a path $\gamma=q_j\circ(\gamma_1,\gamma_2)$ in $U\cap V$ from $q_j(y,s)$ to $q_j(z,s')$ stays on one side of the height $\frac12$. If $\gamma_2$ has values less than $\frac12$, then $r\circ\gamma=f_j\circ\gamma_1$, and both functors have the value $G(f_j\circ\gamma_1)$. If the values are greater than $\frac12$, then $r\circ\gamma=g_j\circ\gamma_1$, and $F_V(\gamma)=\kappa_j(y)^{-1}G(f_j\circ\gamma_1)\kappa_j(z)=G(g_j\circ\gamma_1)=F_U(\gamma)$.

By {prf:ref}`thm-van-kampen-groupoid` there is a functor $F\colon\Pi(Z)\to H$ that extends $F_U$ and $F_V$. On the loops in $X$ at $x$ it agrees with $\psi$. The paths $(\tau_j)_{[0,1/4]}$ and $(\tau_j)_{[3/4,1]}$ lie in $U$, and their composites with $r$ are constant. So $F(\tau_j)=F_V((\tau_j)_{[1/4,3/4]})=\kappa_j(a_j)=k_j$. Hence $F(\alpha_j\cdot\tau_j\cdot\overline{\beta_j})=G(\alpha_j)k_jG(\beta_j)^{-1}=h_j$.

The assertion (2) is the case of (1) in which all groups $\pi_1(A_j,a_j)$ are trivial, and (3) follows from (1) and the definition of HNN extensions.
:::

A *graph* is a CW complex whose cells have dimension at most $1$. If $e$ is a $1$-cell with the characteristic map $\Phi_e\colon[-1,1]\to X$, we also write $e$ for the path $s\mapsto\Phi_e(2s-1)$ from $\Phi_e(-1)$ to $\Phi_e(1)$.

:::{prf:theorem} Fundamental group of a graph
:label: thm-fundamental-group-graph

Let $X$ be a graph that is a nonempty connected space, and let $x$ be a $0$-cell of $X$.

1. There is a subcomplex $T$ of $X$ that contains all $0$-cells and for which there is a homotopy relative to $\{x\}$ from the identity map of $T$ to the constant map with the value $x$. In particular $X$ is path-connected.
1. Let $T$ be as in (1). For every $1$-cell $e$ of $X$ that is not contained in $T$ let $\alpha_e$ and $\beta_e$ be paths in $T$ from $x$ to $\Phi_e(-1)$ and to $\Phi_e(1)$. Then $\pi_1(X,x)$ is a free group with the basis $[\alpha_e\cdot e\cdot\overline{\beta_e}]$, where $e$ runs through these $1$-cells.
1. If $X$ has finitely many cells, $V$ of dimension $0$ and $E$ of dimension $1$, then $\pi_1(X,x)$ is a free group of rank $1-V+E$.

A subcomplex $T$ as in (1) is called a *maximal tree* of $X$.
:::

:::{prf:proof}
(1) For a $0$-cell $v$ let $d(v)$ be the smallest $k\ge0$ for which there are $0$-cells $x=v_0,v_1,\dots,v_k=v$ such that $v_{l-1}$ and $v_l$ are the two end points of a $1$-cell for $1\le l\le k$. If there are no such cells, let $d(v)=\infty$. The end points of a $1$-cell both have a finite value of $d$ or both have the value $\infty$. So the $0$-cells $v$ with $d(v)<\infty$, with the $1$-cells that have such end points, form a subcomplex, and the other cells form a subcomplex too. Subcomplexes are closed ({prf:ref}`prop-cw-subcomplexes`). Since $X$ is connected, the second one is empty.

For every $0$-cell $v\ne x$ choose a $1$-cell $e_v$ that has the end points $v$ and a $0$-cell $v'$ with $d(v')=d(v)-1$. For $k\ge0$ let $T_k$ be the union of the $0$-cells $v$ with $d(v)\le k$ and of the cells $e_v$ with $1\le d(v)\le k$. The sets $T_k$ and $T=\bigcup_kT_k$ are subcomplexes of $X$, and $T_0=\{x\}$. For $k\ge1$ and $d(v)=k$ the closed cell $\overline{e_v}$ is homeomorphic to $[0,1]$ by a homeomorphism that sends $v$ to $0$ and $v'$ to $1$. The formula $(s,t)\mapsto(1-t)s+t$ in these coordinates defines a homotopy $g^k\colon T_k\times[0,1]\to T_k$ relative to $T_{k-1}$ from the identity map to a retraction of $T_k$ onto $T_{k-1}$. It is continuous, because its restrictions to the products of the closed cells with $[0,1]$ are continuous ({prf:ref}`prop-cw-basic`(4)).

Define $h$ on $T_k\times[0,1]$ as follows. We have $h(y,t)=y$ for $0\le t\le2^{-k}$. In the intervals $[2^{-l},2^{-l+1}]$ for $l=k,k-1,\dots,1$ we apply the homotopies $g^l$ one after the other, that is, $h(y,t)=g^l(h(y,2^{-l}),2^lt-1)$ for $2^{-l}\le t\le2^{-l+1}$. Since $g^k$ is constant on $T_{k-1}$, the maps for different $k$ agree, and they define a map $h\colon T\times[0,1]\to T$. It is continuous, since its restrictions to the products of the closed cells with $[0,1]$ are continuous. We have $h(y,0)=y$, $h(y,1)=x$, and $h(x,t)=x$. Every point of $X$ can be joined to a $0$-cell in a closed cell, so $X$ is path-connected.

(2) By {prf:ref}`ex-relative-cw-complexes`(3) and {prf:ref}`thm-cw-decomposition`(1) the space $X$ is obtained from $T$ by attaching the $1$-cells that are not contained in $T$. In {prf:ref}`thm-fundamental-group-gluing-cylinders`(2) this means that every $A_j$ is a point and that $X$ is the space $Z$ for the space $T$ in the place of $X$. The group $\pi_1(T,x)$ is trivial by (1) and {prf:ref}`prop-simply-connected-permanence`. So the assertion follows.

(3) The rank of a free group does not depend on the basis, so we can use the tree $T$ that was constructed in the proof of (1). The cells $e_v$ are different from each other. If $e_v=e_w$ with $v\ne w$, then $w=v'$ and $v=w'$, and $d(w)=d(v)-1$ and $d(v)=d(w)-1$, a contradiction. So $T$ contains $V-1$ cells of dimension $1$, and $E-(V-1)$ cells remain.
:::

The graph with two $0$-cells and three $1$-cells $e_1$, $e_2$, $e_3$ that join them shows that the condition on the intersections of three sets is needed in {prf:ref}`thm-seifert-van-kampen`(3). Its fundamental group is free of rank $2$. Let $U_i$ be the complement of the midpoint of $e_i$. The sets $U_i$ are homotopy equivalent to circles, and the sets $U_i\cap U_j$ for $i\ne j$ are contractible. The quotient in the theorem would be the free product of three infinite cyclic groups. But $U_1\cap U_2\cap U_3$ is not path-connected.

## Attaching cells of dimension at least two

:::{prf:theorem} Attaching cells
:label: thm-fundamental-group-attaching-cells

Let $n\ge2$, and let the space $Y$ be obtained from a topological space $X$ by attaching $n$-cells with the attaching maps $\varphi_j\colon S^{n-1}\to X$, $j\in J$.

1. Every path in $Y$ whose end points lie in $X$ is homotopic in $Y$ to a path in $X$.
1. Let $X$ be path-connected and $x\in X$. The homomorphism $i_*\colon\pi_1(X,x)\to\pi_1(Y,x)$ induced by the inclusion is surjective. If $n\ge3$, it is an isomorphism.
1. Let $n=2$, and let $X$ and $x$ be as in (2). For $j\in J$ let $\omega_j$ be the loop $s\mapsto\varphi_j(e^{2\pi is})$, and choose a path $\alpha_j$ in $X$ from $x$ to $\varphi_j(1)$. The kernel of $i_*$ is the normal closure of the set of the elements $[\alpha_j\cdot\omega_j\cdot\overline{\alpha_j}]$ with $j\in J$.

:::

:::{prf:proof}
Let $\Phi_j\colon D^n\to Y$ be the characteristic maps and $E^n=D^n\setminus S^{n-1}$. Let $V=Y\setminus X$, and let $U$ be the complement of the closed set $\{\Phi_j(0)\mid j\in J\}$ in $Y$. The sets $U$ and $V$ are open and cover $Y$. The set $V$ is homeomorphic to the sum of the open discs $V_j=\Phi_j(E^n)$, and $U\cap V$ is the sum of the sets $V_j^\circ=\Phi_j(E^n\setminus\{0\})$. For $t\in[0,1]$ let $r_t\colon U\to U$ be the identity map on $X$, and let $r_t(\Phi_j(z))=\Phi_j((1-t)z+tz/\|z\|)$ for $z\in D^n\setminus\{0\}$. By {prf:ref}`thm-quotient-map-product` the map $(u,t)\mapsto r_t(u)$ is continuous. So $r=r_1$ is a retraction of $U$ onto $X$, which is homotopic to the identity map of $U$ relative to $X$.

(1) Let $\gamma$ be a path in $Y$ with end points in $X$. By {prf:ref}`thm-lebesgue-number` there is a subdivision of $[0,1]$ such that $\gamma$ maps every one of its intervals into $U$ or into $V$. We choose one with the smallest number of points. Then $\gamma$ maps every inner point of the subdivision into $U\cap V$. Otherwise the two neighbouring intervals would be mapped into the same one of the sets $U$ and $V$, and the point could be omitted. The end points of $\gamma$ lie in $X\subseteq U$. So a part $\sigma$ of $\gamma$ in $V$ is a path in one of the sets $V_j$ with end points in $V_j^\circ$. Since $n\ge2$, the set $E^n\setminus\{0\}$ is path-connected, and there is a path $\sigma'$ in $V_j^\circ$ with the same end points. The convex set $E^n$ is simply connected, so $\sigma$ and $\sigma'$ are homotopic. Hence $\gamma$ is homotopic to a path $\gamma'$ in $U$. The path $r\circ\gamma'$ lies in $X$, and it is homotopic to $\gamma'$ relative to $\{0,1\}$, because the maps $r_t$ are the identity on $X$.

(2) and (3). By (1) the homomorphism $i_*$ is surjective. Let $N$ be the normal closure in (3) if $n=2$, and let $N$ be trivial if $n\ge3$. The loop $\omega_j$ is null-homotopic in $Y$, since $\Phi_j$ extends $\varphi_j$ to the simply connected space $D^2$. So $N\subseteq\ker i_*$. Let $H=\pi_1(X,x)/N$ and let $\psi\colon\pi_1(X,x)\to H$ be the projection. We construct a homomorphism $\Psi\colon\pi_1(Y,x)\to H$ with $\Psi\circ i_*=\psi$. Then $\ker i_*\subseteq N$, and the proof is complete.

By {prf:ref}`lem-groupoid-functors-to-groups`(1) there is a functor $G\colon\Pi(X)\to H$ whose restriction to $\pi_1(X,x)$ is $\psi$. Let $F_U(\gamma)=G(r\circ\gamma)$ for every path $\gamma$ in $U$. This is a functor on $\Pi(U)$. We claim that $F_U(\gamma)=1$ for every loop $\gamma$ in $V_j^\circ$. For $n\ge3$ the space $E^n\setminus\{0\}$ is homeomorphic to $\mathbb{R}^n\setminus\{0\}$, and so it is simply connected ({prf:ref}`ex-punctured-euclidean-space`). For $n=2$ let $\Phi_j(\varrho e^{2\pi i\vartheta})$ with $0<\varrho<1$ and $0\le\vartheta<1$ be the end point of $\gamma$. By {prf:ref}`ex-punctured-euclidean-space` and {prf:ref}`thm-fundamental-group-circle` the fundamental group of $V_j^\circ$ at this point is generated by the class of the loop $s\mapsto\Phi_j(\varrho e^{2\pi i(\vartheta+s)})$, so it is enough to consider this loop. Its composite with $r$ is the loop $s\mapsto\varphi_j(e^{2\pi i(\vartheta+s)})$. By {prf:ref}`lem-homotopy-square`, applied to the map $(s,t)\mapsto\varphi_j(e^{2\pi i(t\vartheta+s)})$, it is homotopic to $\overline{\eta}\cdot\omega_j\cdot\eta$ with $\eta(t)=\varphi_j(e^{2\pi it\vartheta})$. Moreover $G(\omega_j)=G(\alpha_j)^{-1}\psi([\alpha_j\cdot\omega_j\cdot\overline{\alpha_j}])G(\alpha_j)=1$. So $F_U(\gamma)=G(\eta)^{-1}G(\omega_j)G(\eta)=1$.

By {prf:ref}`lem-groupoid-functors-to-groups`(2), applied to the path-connected spaces $V_j^\circ$, there is a map $\kappa\colon U\cap V\to H$ with $F_U(\gamma)=\kappa(\gamma(0))^{-1}\kappa(\gamma(1))$ for every path $\gamma$ in $U\cap V$. Extend $\kappa$ to $V$ by $\kappa(\Phi_j(0))=1$, and let $F_V(\gamma)=\kappa(\gamma(0))^{-1}\kappa(\gamma(1))$ for every path $\gamma$ in $V$. This is a functor on $\Pi(V)$ that agrees with $F_U$ on $\Pi(U\cap V)$. By {prf:ref}`thm-van-kampen-groupoid` there is a functor $F\colon\Pi(Y)\to H$ that extends $F_U$ and $F_V$. Let $\Psi$ be its restriction to $\pi_1(Y,x)$. For a loop $\alpha$ at $x$ in $X$ we have $\Psi(i_*[\alpha])=F_U(\alpha)=G(\alpha)=\psi([\alpha])$.
:::

:::{prf:corollary} Fundamental group of a CW complex
:label: cor-fundamental-group-skeletons

Let $X$ be a CW complex that is a nonempty connected space, with the skeletons $X_n$, and let $x$ be a $0$-cell. Then $X$ and $X_n$ for $n\ge1$ are path-connected. The homomorphism $\pi_1(X_1,x)\to\pi_1(X,x)$ is surjective, and $\pi_1(X_n,x)\to\pi_1(X,x)$ is an isomorphism for $n\ge2$.
:::

:::{prf:proof}
Suppose that $X_1$ is not connected. Then it is the disjoint union of two nonempty subcomplexes, since each closed cell is connected. If $X_{n-1}$ with $n\ge2$ is the disjoint union of two nonempty subcomplexes, then the connected set $\Phi_e(S^{n-1})$ is contained in one of them for every $n$-cell $e$. So $X_n$ is the disjoint union of two nonempty subcomplexes that contain those of $X_{n-1}$. By induction $X$ is the disjoint union of two nonempty subcomplexes. They are closed ({prf:ref}`prop-cw-subcomplexes`), which contradicts the connectedness of $X$. So $X_1$ is connected, and it is path-connected by {prf:ref}`thm-fundamental-group-graph`(1). Every point of $X$ can be joined to a point of a skeleton of smaller dimension in a closed cell, and so to a point of $X_1$. Hence $X$ and the spaces $X_n$ are path-connected.

For $n\ge2$ the space $X_n$ is obtained from $X_{n-1}$ by attaching $n$-cells ({prf:ref}`thm-cw-decomposition`(1)). By {prf:ref}`thm-fundamental-group-attaching-cells` the homomorphism $\pi_1(X_{n-1},x)\to\pi_1(X_n,x)$ is surjective, and for $n\ge3$ it is an isomorphism. A compact subset of $X$ is contained in some skeleton $X_m$ ({prf:ref}`prop-cw-basic`(2)). So every loop at $x$ in $X$ is a loop in some $X_m$, and if a loop in $X_n$ is null-homotopic in $X$, it is null-homotopic in some $X_m$ with $m\ge n$. The assertions follow.
:::

:::{prf:theorem} Groups as fundamental groups
:label: thm-groups-as-fundamental-groups

1. Let $X$ be the presentation complex of a presentation $\langle S\mid R\rangle$ of a group $G$, and let $v$ be its $0$-cell. There is an isomorphism $G\to\pi_1(X,v)$ that sends every generator $s\in S$ to the class of the loop $s$ of $X$. So every group is isomorphic to the fundamental group of a connected CW complex of dimension at most $2$ with one $0$-cell.
1. A group is finitely presented if and only if it is isomorphic to the fundamental group of a finite connected CW complex.

:::

:::{prf:proof}
(1) The $1$-skeleton $X_1$ has the single $0$-cell $v$. In {prf:ref}`thm-fundamental-group-graph` we have $T=\{v\}$, so $\pi_1(X_1,v)$ is the free group on the classes of the loops $s\in S$, and we identify it with $F(S)$. The $2$-cell for $r\in R$ is attached along a loop at $v$ that represents $r$. By {prf:ref}`thm-fundamental-group-attaching-cells`, with constant paths $\alpha_j$, the homomorphism $F(S)\to\pi_1(X,v)$ is surjective with the kernel $\langle\langle R\rangle\rangle$. Every group has a presentation, for instance with $S=G$ and with the kernel of $F(G)\to G$ as the set of relators.

(2) The presentation complex of a finite presentation is finite. Conversely, let $X$ be a finite connected CW complex. It has a $0$-cell $x$. By {prf:ref}`thm-fundamental-group-graph` the group $\pi_1(X_1,x)$ is free of finite rank. The $2$-skeleton is obtained from $X_1$ by attaching finitely many $2$-cells, so $\pi_1(X_2,x)$ is the quotient of $\pi_1(X_1,x)$ by the normal closure of a finite set. By {prf:ref}`cor-fundamental-group-skeletons` this group is isomorphic to $\pi_1(X,x)$.
:::

## Surfaces and knots

:::{prf:example} Polygons with glued sides
:label: ex-fundamental-groups-of-surfaces

Let $m\ge1$, and let $w=s_1^{\varepsilon_1}\cdots s_m^{\varepsilon_m}$ with $\varepsilon_k\in\{1,-1\}$ be a freely reduced word in the letters of a finite set $S$ in which every letter occurs. We regard the disc $D^2$ as a polygon with the vertices $v_k=e^{2\pi ik/m}$ for $0\le k\le m$, where $v_m=v_0$, and with the $m$ arcs between $v_{k-1}$ and $v_k$ as sides. The $k$-th side is parametrised by $\lambda_k(t)=e^{2\pi i(k-1+t)/m}$ if $\varepsilon_k=1$ and by $\lambda_k(t)=e^{2\pi i(k-t)/m}$ if $\varepsilon_k=-1$. Let $X_w$ be the quotient space of $D^2$ in which $\lambda_k(t)$ is identified with $\lambda_l(t)$ for all $t\in[0,1]$ whenever $s_k=s_l$. Suppose that these identifications make all vertices equal. Then the image of $S^1$ in $X_w$ is a graph with one $0$-cell and one loop for each letter, and $X_w$ is the presentation complex of $\langle S\mid w\rangle$. Indeed the canonical map from $D^2$ to the presentation complex is a surjective continuous map from a compact space to a Hausdorff space, and it makes the same identifications. So $\pi_1(X_w)\cong\langle S\mid w\rangle$ by {prf:ref}`thm-groups-as-fundamental-groups`.

1. For $w=aba^{-1}b^{-1}$ the opposite sides of a square are identified by translations, and $X_w$ is the torus. Its fundamental group is $\langle a,b\mid aba^{-1}b^{-1}\rangle\cong\mathbb{Z}^2$, in agreement with {prf:ref}`cor-fundamental-group-torus`. For $w=aa$ opposite points of the boundary of the disc are identified. The space $X_w$ is the real projective plane, and its fundamental group has order $2$, in agreement with {prf:ref}`cor-projective-space-fundamental-group`.
1. For $g\ge1$ let $M_g=X_w$ with

   $$
   w=a_1b_1a_1^{-1}b_1^{-1}\cdots a_gb_ga_g^{-1}b_g^{-1}.
   $$

   Consider four successive sides with the letters $a$, $b$, $a^{-1}$, $b^{-1}$ and with the vertices $u_0,\dots,u_4$. The identification of the first and the third side gives $u_0\sim u_3$ and $u_1\sim u_2$, and that of the second and the fourth gives $u_1\sim u_4$ and $u_2\sim u_3$. So all vertices become equal. The space $M_g$ is called the *closed orientable surface of genus $g$*, and

   $$
   \pi_1(M_g)\cong\langle a_1,b_1,\dots,a_g,b_g\mid a_1b_1a_1^{-1}b_1^{-1}\cdots a_gb_ga_g^{-1}b_g^{-1}\rangle.
   $$

   The largest abelian quotient of this group is $\mathbb{Z}^{2g}$. One puts $M_0=S^2$, whose fundamental group is trivial.
1. For $g\ge1$ let $N_g=X_w$ with $w=a_1a_1\cdots a_ga_g$. Two successive sides with the letter $a$ and the vertices $u_0,u_1,u_2$ give $u_0\sim u_1\sim u_2$, so all vertices become equal. The space $N_g$ is called the *closed non-orientable surface of genus $g$*, and $\pi_1(N_g)\cong\langle a_1,\dots,a_g\mid a_1^2\cdots a_g^2\rangle$. The largest abelian quotient is $\mathbb{Z}^g/2(1,\dots,1)\mathbb{Z}\cong\mathbb{Z}^{g-1}\oplus\mathbb{Z}/2\mathbb{Z}$.
1. For $w=abab^{-1}$ the space $X_w$ is the *Klein bottle*. All vertices $u_0,\dots,u_3$ of the square become equal, since the letter $a$ gives $u_0\sim u_2$ and $u_1\sim u_3$ and the letter $b$ gives $u_1\sim u_0$. Its fundamental group is $\langle a,b\mid abab^{-1}\rangle$. With $c=ab$ and $d=b^{-1}$ the relator $abab^{-1}=c\cdot cb^{-1}\cdot b^{-1}$ becomes $c^2d^2$, so this group is isomorphic to $\pi_1(N_2)$.

The largest abelian quotients show that no two of the spaces $M_g$ for $g\ge0$ and $N_g$ for $g\ge1$ are homotopy equivalent.
:::

:::{prf:example} Complements of circles and of torus knots
:label: ex-torus-knot-groups

Let $S^3=\{(z,w)\in\mathbb{C}^2\mid|z|^2+|w|^2=1\}$. We remove a closed curve $K$ from $S^3$.

1. Let $K$ be the great circle $\{(z,w)\in S^3\mid w=0\}$. In $S^3\setminus K$ we have $w\ne0$, and

   $$
   ((z,w),t)\mapsto\frac{((1-t)z,w)}{\|((1-t)z,w)\|}
   $$

   is a homotopy from the identity map to a retraction onto the circle $\{z=0\}$, relative to this circle. So $\pi_1(S^3\setminus K)$ is infinite cyclic.
1. Let $p,q\ge1$ be coprime integers, and let $K_{p,q}$ be the image of $s\mapsto\frac1{\sqrt2}(e^{2\pi iqs},e^{2\pi ips})$, a *torus knot*. We claim that

   $$
   \pi_1(S^3\setminus K_{p,q})\cong\langle a,b\mid a^p=b^q\rangle.
   $$

   A point $\frac1{\sqrt2}(\zeta,\eta)$ with $|\zeta|=|\eta|=1$ lies in $K_{p,q}$ if and only if $\zeta^p=\eta^q$. Indeed, choose integers $m$ and $n$ with $mp+nq=1$. If $\zeta^p=\eta^q$, then for $\xi=\zeta^n\eta^m$ we have $\xi^q=\zeta^{nq}\zeta^{mp}=\zeta$ and $\xi^p=\eta^{nq}\eta^{mp}=\eta$, and the converse is clear. Let

   $$
   W=\{(z,w)\in S^3\mid z\ne0,\ w\ne0,\ (z/|z|)^p\ne(w/|w|)^q\}.
   $$

   The sets $U=\{|z|<|w|\}\cup W$ and $V=\{|z|>|w|\}\cup W$ are open, their union is $S^3\setminus K_{p,q}$, and $U\cap V=W$. For $(z,w)\in U$ we have $w\ne0$. The homotopy in (1) maps $U\times[0,1]$ into $U$. For $t<1$ it does not change $z/|z|$ and $w/|w|$ and makes the quotient $|z|/|w|$ smaller, and for $t=1$ its values lie in $\{z=0\}$. So $U$ is homotopy equivalent to the circle $\{z=0\}$, and in the same way $V$ is homotopy equivalent to the circle $\{w=0\}$.
   
   The space $W$ is homeomorphic to the product of the open interval of the values of $|z|$ and of $\{(\zeta,\eta)\in S^1\times S^1\mid\zeta^p\ne\eta^q\}$. The map $(\zeta,\eta)\mapsto(\zeta^p\eta^{-q},\zeta^n\eta^m)$ is a homeomorphism of $S^1\times S^1$ onto itself, with the inverse map $(\mu,\xi)\mapsto(\mu^m\xi^q,\mu^{-n}\xi^p)$. So the second factor is homeomorphic to $(S^1\setminus\{1\})\times S^1$. Hence $W$ is path-connected, and $\pi_1(W)$ is infinite cyclic, generated by the class of a loop on which $\zeta=\mu^me^{2\pi iqs}$ and $\eta=\mu^{-n}e^{2\pi ips}$ with a constant $\mu\ne1$. In $U$ this loop is homotopic to a loop that runs $p$ times around the circle $\{z=0\}$, and in $V$ to a loop that runs $q$ times around the circle $\{w=0\}$. The groups $\pi_1(U)$ and $\pi_1(V)$ are infinite cyclic, so {prf:ref}`cor-seifert-van-kampen-two-sets`(2) gives the claim.
1. If $p,q\ge2$, the group $\langle a,b\mid a^p=b^q\rangle$ is not abelian. It has a homomorphism to the group of the permutations of $\{1,\dots,p+q-1\}$ that maps $a$ to the cycle $(1\,2\,\cdots\,p)$ and $b$ to the cycle $(p\ \,p+1\,\cdots\,p+q-1)$, since the $p$-th power of the first and the $q$-th power of the second are trivial. The two cycles do not commute. If the second is applied first, $p$ is mapped to $p+1$ by the composite, and if the first is applied first, $p$ is mapped to $1$. So no homeomorphism of $S^3$ maps $K_{p,q}$ onto a great circle.
1. Let $K$ be a closed curve in $\mathbb{R}^3$, and regard $S^3$ as $\mathbb{R}^3\cup\{\infty\}$ by a stereographic projection. If $S^3\setminus K$ is path-connected, the inclusion $\mathbb{R}^3\setminus K\to S^3\setminus K$ induces an isomorphism of the fundamental groups. To see this, let $U=\mathbb{R}^3\setminus K$, and let $V$ be the union of $\{\infty\}$ and of the complement of a closed ball around $0$ that contains $K$. Then $V$ is homeomorphic to $\mathbb{R}^3$, with $\infty$ corresponding to $0$, and $U\cap V$ is homeomorphic to $\mathbb{R}^3\setminus\{0\}$. So $V$ and $U\cap V$ are simply connected ({prf:ref}`ex-punctured-euclidean-space`). The set $U$ is path-connected. For a path in $S^3\setminus K$ with end points in $U$ can be divided into parts in $U$ and parts in $V$ whose end points lie in $U$, and every part in $V$ can be replaced by a path in the path-connected set $U\cap V$. Now apply {prf:ref}`cor-seifert-van-kampen-two-sets`(4).

:::

% history

According to Gramain's account of the theorem and its history (p. 238 of {cite}`Gramain1992`),
Seifert proved the theorem for two sets in 1931, for subcomplexes of a simplicial complex, in his
work on three-dimensional closed spaces {cite:p}`Seifert1931`. Van Kampen found it again in 1933
as a special case of a more general theorem {cite:p}`VanKampen1933` (p. 238 of
{cite}`Gramain1992`). In that theorem several closed subsets of a space, which are homeomorphic to
each other, are identified. Van Kampen needed it to compute the fundamental group of the
complement of an algebraic curve in the complex projective plane, a question that Zariski had
asked (p. 239 of {cite}`Gramain1992`). Part (1) of
{prf:ref}`thm-fundamental-group-gluing-cylinders` is a version of this theorem for cylinders, in
which no local condition on the spaces is needed.

Crowell stated the theorem in 1959 for a family of path-connected open sets that is closed under
finite intersections, as a direct limit of groups {cite:p}`Crowell1959`. He attributes the
formulation with direct limits to Fox and says that his proof was distilled from an earlier proof
of Fox. The theorem for fundamental groupoids is attributed by tom Dieck (Theorem 2.6.1, p. 45 of
{cite}`tomDieck2008`) to Brown's paper of 1967 {cite:p}`Brown1967`. Brown's book develops the
theory with groupoids throughout and treats the fundamental group of a cell complex in this way
(6.7.2 and Section 9.1 of {cite}`Brown2006`). The proof of {prf:ref}`thm-van-kampen-groupoid` is
that of tom Dieck's book, for families of sets. The step from groupoids to groups for families,
with the condition on the intersections of three sets, takes the place of the subdivision of a
square into bricks in Hatcher's proof {cite:p}`Hatcher2002`. The theorem for two sets, the
attaching of a $2$-cell, wedges of circles, and polygons with glued sides are treated in Munkres'
book {cite:p}`Munkres2000`.

HNN extensions were introduced by Higman, B. H. Neumann, and H. Neumann in 1949 as a construction
in group theory {cite:p}`HigmanNeumannNeumann1949`. Presentation complexes and small cancellation
theory are treated on [](#sec-small-cancellation). That the fundamental groups of the closed
orientable surfaces of genus at least $2$ act on the hyperbolic plane is shown in
{prf:ref}`ex-surface-groups`.

% formalisation-note

The theorem for fundamental groupoids and the main parts of the Seifert–van Kampen theorem are formalised in Tau Ceti, by the Tau Ceti contributors, in the folder `TauCeti/AlgebraicTopology`. The gluing of functors is in `FundamentalGroupoid/Glue.lean`. In the folder `FundamentalGroup`, the generation by the subgroups is in `CoverGeneration.lean`, the kernel is in the folder `VanKampen`, and wedges of spaces are in `WedgeSum.lean`. The complex with one vertex that belongs to a presentation is in the file `PresentationComplex.lean` of the folder `ClassifyingSpace`. The attaching of cells and the skeletons of a CW complex are treated for all homotopy groups in the folder `Homotopy`, in the files `CellAttachment.lean` and `Relative/Skeleton.lean`. Part (3) of {prf:ref}`thm-fundamental-group-attaching-cells` for arbitrary attaching maps, the results on cylinders and graphs, and the examples were not found in Mathlib or in Tau Ceti at the commits used here.
