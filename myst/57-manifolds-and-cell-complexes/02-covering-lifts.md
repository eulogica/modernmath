(sec-covering-lifts)=
# Lifting of paths and homotopies

Let $p\colon E\to X$ be a covering map. Every path in $X$ can be lifted to a path in $E$, and the lifted path is determined by its initial point. The same is true for homotopies. So the end point of a lifted path depends only on the initial point and on the homotopy class of the path in $X$. In this way the paths in $X$ act on the fibres of $p$, and the fundamental group of $X$ acts on the fibre over the base point. This connects the coverings of a space with its fundamental group.

Two lifts of a map on a connected space agree if they agree at one point ({prf:ref}`thm-uniqueness-of-lifts`). The existence of lifts is proved for paths in {prf:ref}`thm-path-lifting` and for homotopies in {prf:ref}`thm-homotopy-lifting`. {prf:ref}`thm-monodromy-theorem` is a variant for separated local homeomorphisms, where paths need not have lifts. The action of the paths on the fibres is a functor on the fundamental groupoid ({prf:ref}`thm-monodromy-functor`). A covering map induces an injective homomorphism of fundamental groups and isomorphisms of the higher homotopy groups. If both spaces are path-connected, the index of the image of the fundamental group is the number of sheets ({prf:ref}`thm-covering-fundamental-group`). A map on a path-connected and locally path-connected space can be lifted if and only if the homomorphism that it induces on the fundamental group has its values in this image ({prf:ref}`thm-lifting-criterion`).

Evenly covered sets, sheets, and fibres are defined on [](#sec-covering-maps). The concatenation $\gamma\cdot\delta$, the reversed path $\overline{\gamma}$, the constant path $c_x$, and the homotopy class $[\gamma]$ of a path are used as on [](#sec-fundamental-groupoid). The product in the fundamental group is $[\alpha][\beta]=[\alpha\cdot\beta]$. For a homotopy $h$ let $h_t(a)=h(a,t)$.

## Uniqueness and existence of lifts

:::{prf:definition} Lift
:label: def-lift

Let $p\colon E\to X$ be a map of topological spaces, and let $f\colon A\to X$ be a continuous map on a topological space $A$. A *lift* of $f$ through $p$ is a continuous map $g\colon A\to E$ with $p\circ g=f$.
:::

:::{prf:theorem} Uniqueness of lifts
:label: thm-uniqueness-of-lifts

Let $p\colon E\to X$ be a covering map, or more generally a map of topological spaces that is separated and locally injective. Let $A$ be a connected space and $f\colon A\to X$ a continuous map.

1. If two lifts of $f$ through $p$ agree at one point of $A$, they are equal.
1. If $f$ is constant, every lift of $f$ through $p$ is constant.

:::

:::{prf:proof}
(1) Covering maps are separated and locally injective ({prf:ref}`prop-covering-map-properties`(2)). So the set of the points at which the two lifts agree is open and closed in $A$ ({prf:ref}`prop-coincidence-of-lifts`). It is not empty, so it is $A$ ({prf:ref}`prop-connected-criteria`).

(2) Let $g$ be a lift of $f$ and $a\in A$. The constant map with the value $g(a)$ is also a lift of $f$, and it agrees with $g$ at $a$.
:::

:::{prf:lemma} Continuity of lifts
:label: lem-continuity-of-lifts

Let $p\colon E\to X$ be a local homeomorphism, $A$ a topological space, and $h\colon A\times[0,1]\to X$ a continuous map. Let $g\colon A\times[0,1]\to E$ be a map with $p\circ g=h$ for which $a\mapsto g(a,0)$ is continuous on $A$.

1. Let $a\in A$ be a point for which $t\mapsto g(a,t)$ is continuous on $[0,1]$. There are an open neighbourhood $N$ of $a$ and a continuous map $g'\colon N\times[0,1]\to E$ with $p(g'(b,t))=h(b,t)$, $g'(b,0)=g(b,0)$, and $g'(a,t)=g(a,t)$ for all $b\in N$ and $t\in[0,1]$.
1. If $p$ is separated and $t\mapsto g(a,t)$ is continuous on $[0,1]$ for every $a\in A$, then $g$ is continuous.

:::

:::{prf:proof}
(1) Every point $g(a,t)$ belongs to an open set $V\subseteq E$ that $p$ maps homeomorphically onto an open subset of $X$. By {prf:ref}`thm-lebesgue-number`, applied to the inverse images of these sets $V$ under $t\mapsto g(a,t)$, there are numbers $0=t_0<t_1<\dots<t_n=1$ and such open sets $V_1,\dots,V_n$ with $g(a,t)\in V_i$ for $t_{i-1}\le t\le t_i$. Let $s_i\colon p(V_i)\to V_i$ be the inverse of the homeomorphism $V_i\to p(V_i)$ that agrees with $p$.

We construct open neighbourhoods $A=N_0\supseteq N_1\supseteq\dots\supseteq N_n$ of $a$ and continuous maps $g_i\colon N_i\times[0,t_i]\to E$ with $p(g_i(b,t))=h(b,t)$, $g_i(b,0)=g(b,0)$, and $g_i(a,t)=g(a,t)$. Let $g_0(b,0)=g(b,0)$. Suppose that $g_{i-1}$ is constructed. The set of the points $b\in N_{i-1}$ with $g_{i-1}(b,t_{i-1})\in V_i$ is open and contains $a$. Since $h(a,t)\in p(V_i)$ for $t_{i-1}\le t\le t_i$, the point $a$ has an open neighbourhood $N'$ with $h(N'\times[t_{i-1},t_i])\subseteq p(V_i)$ ({prf:ref}`thm-tube-lemma`). Let $N_i$ be the intersection of these two open sets, and let
$$
g_i(b,t)=\begin{cases}g_{i-1}(b,t)&\text{if }0\le t\le t_{i-1},\\ s_i(h(b,t))&\text{if }t_{i-1}\le t\le t_i.\end{cases}
$$
For $t=t_{i-1}$ both cases give the point of $V_i$ that $p$ maps to $h(b,t)$. So $g_i$ is well defined, and it is continuous by {prf:ref}`prop-pasting`(2). We have $g_i(a,t)=g(a,t)$ for $t_{i-1}\le t\le t_i$, because $g(a,t)\in V_i$. The neighbourhood $N=N_n$ and the map $g'=g_n$ have the required properties.

(2) Let $a\in A$, and let $N$ and $g'$ be as in (1). For $b\in N$ the maps $t\mapsto g'(b,t)$ and $t\mapsto g(b,t)$ are lifts of the path $t\mapsto h(b,t)$, and they agree at $t=0$. A local homeomorphism is locally injective ({prf:ref}`prop-locally-injective-maps`(3)). So the two lifts are equal by {prf:ref}`thm-uniqueness-of-lifts`(1). Hence $g$ agrees with $g'$ on the open set $N\times[0,1]$ and is continuous there. These sets cover $A\times[0,1]$.
:::

:::{prf:theorem} Path lifting
:label: thm-path-lifting

Let $p\colon E\to X$ be a covering map, $\gamma$ a path in $X$, and $e\in E$ a point with $p(e)=\gamma(0)$.

1. There is exactly one lift $\Gamma\colon[0,1]\to E$ of $\gamma$ with $\Gamma(0)=e$.
1. Let $\Gamma$ be as in (1), and let $\delta$ be a path in $X$ with $\delta(0)=\gamma(1)$ and $\Delta$ its lift with $\Delta(0)=\Gamma(1)$. Then $\Gamma\cdot\Delta$ is the lift of $\gamma\cdot\delta$ with the initial point $e$, and $\overline{\Gamma}$ is the lift of $\overline{\gamma}$ with the initial point $\Gamma(1)$. If $\gamma$ is constant, $\Gamma$ is constant.
1. The map $p$ sends the path component of $e$ in $E$ onto the path component of $p(e)$ in $X$. In particular $p$ is surjective if $X$ is path-connected and $E$ is not empty.

:::

:::{prf:proof}
(1) There is at most one such lift by {prf:ref}`thm-uniqueness-of-lifts`(1). By {prf:ref}`thm-lebesgue-number` there are numbers $0=t_0<t_1<\dots<t_n=1$ and evenly covered open sets $U_1,\dots,U_n$ of $X$ with $\gamma([t_{i-1},t_i])\subseteq U_i$. Let $\Gamma(0)=e$, and suppose that $\Gamma$ is defined and continuous on $[0,t_{i-1}]$ with $p\circ\Gamma=\gamma$. The point $\Gamma(t_{i-1})$ belongs to a sheet $S$ over $U_i$. For $t\in[t_{i-1},t_i]$ let $\Gamma(t)$ be the point of $S$ that $p$ maps to $\gamma(t)$. Then $\Gamma$ is continuous on $[0,t_i]$ ({prf:ref}`prop-pasting`(2)). After $n$ steps $\Gamma$ is defined on $[0,1]$.

(2) The maps $\Gamma\cdot\Delta$ and $\overline{\Gamma}$ are paths ({prf:ref}`prop-paths`), and they are lifts of $\gamma\cdot\delta$ and $\overline{\gamma}$ with the given initial points. The last assertion is a case of {prf:ref}`thm-uniqueness-of-lifts`(2).

(3) The image of the path component of $e$ is contained in the path component of $p(e)$ ({prf:ref}`prop-path-components`(3)). If $\gamma$ is a path from $p(e)$ to $x$, the end point of its lift with the initial point $e$ belongs to the path component of $e$ and is mapped to $x$.
:::

:::{prf:theorem} Homotopy lifting
:label: thm-homotopy-lifting

Let $p\colon E\to X$ be a covering map, $A$ a topological space, $h\colon A\times[0,1]\to X$ a continuous map, and $g\colon A\to E$ a lift of $h_0$. There is exactly one lift $H\colon A\times[0,1]\to E$ of $h$ with $H_0=g$. For $a\in A$ the path $t\mapsto H(a,t)$ is the lift of $t\mapsto h(a,t)$ with the initial point $g(a)$.
:::

:::{prf:proof}
If $H$ is such a lift, $t\mapsto H(a,t)$ is a lift of $t\mapsto h(a,t)$ with the initial point $g(a)$. So $H$ is unique by {prf:ref}`thm-path-lifting`(1), and we can define $H$ by the last assertion. Then $p\circ H=h$ and $H_0=g$. A covering map is a separated local homeomorphism ({prf:ref}`prop-covering-map-properties`). So $H$ is continuous by {prf:ref}`lem-continuity-of-lifts`(2).
:::

:::{prf:theorem} Monodromy theorem
:label: thm-monodromy-theorem

Let $p\colon E\to X$ be a separated local homeomorphism, let $x,y\in X$, and let $h\colon[0,1]\times[0,1]\to X$ be a continuous map such that $h_t$ is a path from $x$ to $y$ for every $t\in[0,1]$. Let $e$ be a point of the fibre of $p$ over $x$, and suppose that $h_t$ has a lift $\Gamma_t$ through $p$ with $\Gamma_t(0)=e$ for every $t\in[0,1]$. Then the end point $\Gamma_t(1)$ does not depend on $t$, and $(s,t)\mapsto\Gamma_t(s)$ is a homotopy of paths from $\Gamma_0$ to $\Gamma_1$.
:::

:::{prf:proof}
Let $g(t,s)=\Gamma_t(s)$. We have $p(g(t,s))=h(s,t)$, the map $t\mapsto g(t,0)=e$ is constant, and $s\mapsto g(t,s)$ is continuous for every $t$. So $g$ is continuous by {prf:ref}`lem-continuity-of-lifts`(2). In particular $t\mapsto\Gamma_t(1)$ is a lift of the constant path $c_y$. It is constant by {prf:ref}`thm-uniqueness-of-lifts`(2), since local homeomorphisms are locally injective ({prf:ref}`prop-locally-injective-maps`(3)).
:::

If $p$ is a covering map, all the lifts in this theorem exist. For the analytic continuation of functions let $X$ be a nonempty open subset of $\mathbb{C}$. The points of $E$ are the germs of analytic functions at the points of $X$, and the lifts of a path are the continuations of germs along it. The projection of the space of germs to $X$ is a separated local homeomorphism, but it is not a covering map, because there are germs that cannot be continued along every path.

:::{prf:proposition} Lifts of homotopic maps
:label: prop-lifts-of-homotopic-maps

Let $p\colon E\to X$ be a covering map.

1. Let $A$ be a connected space, $S\subseteq A$, and let $f,g\colon A\to E$ be continuous maps that agree at some point of $S$. The maps $f$ and $g$ are homotopic relative to $S$ if and only if $p\circ f$ and $p\circ g$ are homotopic relative to $S$.
1. Let $\gamma$ and $\delta$ be homotopic paths in $X$, and let $e\in E$ be a point with $p(e)=\gamma(0)$. The lifts of $\gamma$ and $\delta$ with the initial point $e$ have the same end point, and they are homotopic.

:::

:::{prf:proof}
(1) If $f$ and $g$ are homotopic relative to $S$, so are $p\circ f$ and $p\circ g$ ({prf:ref}`prop-homotopy-operations`(2)). Conversely let $h$ be a homotopy relative to $S$ from $p\circ f$ to $p\circ g$, and let $H$ be its lift with $H_0=f$ ({prf:ref}`thm-homotopy-lifting`). For $a\in S$ the path $t\mapsto H(a,t)$ is a lift of a constant path, so it is constant with the value $f(a)$ ({prf:ref}`thm-uniqueness-of-lifts`(2)). The maps $H_1$ and $g$ are lifts of $p\circ g$. They agree at the point of $S$ at which $f$ and $g$ agree, so $H_1=g$ by {prf:ref}`thm-uniqueness-of-lifts`(1). Thus $H$ is a homotopy relative to $S$ from $f$ to $g$.

(2) Apply (1) to the two lifts, with $A=[0,1]$ and $S=\{0,1\}$. They agree at $0$.
:::

## The action on the fibres

:::{prf:definition} Monodromy
:label: def-monodromy

Let $p\colon E\to X$ be a covering map, let $\gamma$ be a path from $x$ to $y$ in $X$, and let $e$ be a point of the fibre $p^{-1}(\{x\})$. The end point of the lift of $\gamma$ with the initial point $e$ is denoted by $e\cdot[\gamma]$. It belongs to the fibre $p^{-1}(\{y\})$, and by {prf:ref}`prop-lifts-of-homotopic-maps`(2) it depends only on $e$ and on the homotopy class $[\gamma]$. The map $p^{-1}(\{x\})\to p^{-1}(\{y\})$, $e\mapsto e\cdot[\gamma]$, is called the *monodromy* of $p$ along $\gamma$.
:::

:::{prf:theorem} Monodromy functor
:label: thm-monodromy-functor

Let $p\colon E\to X$ be a covering map and $x,y\in X$.

1. We have $e\cdot[c_x]=e$ and $(e\cdot[\gamma])\cdot[\delta]=e\cdot[\gamma\cdot\delta]$ for every point $e$ of the fibre over $x$, every path $\gamma$ from $x$ to $y$, and every path $\delta$ in $X$ with $\delta(0)=y$. So the fibres of $p$ and the monodromy maps form a functor from the fundamental groupoid $\Pi(X)$ to the category of sets. The monodromy maps are bijective, and $\pi_1(X,x)$ acts on the fibre over $x$ from the right.
1. Let $e$ and $e'$ be points of the fibres over $x$ and $y$, and let $\gamma$ be a path from $x$ to $y$. Then $e\cdot[\gamma]=e'$ if and only if there is a path $\Gamma$ from $e$ to $e'$ in $E$ for which $p\circ\Gamma$ is homotopic to $\gamma$.
1. Two points of the fibre over $x$ belong to the same orbit of $\pi_1(X,x)$ if and only if they belong to the same path component of $E$.

:::

:::{prf:proof}
(1) The two formulas follow from {prf:ref}`thm-path-lifting`(2). They say that the monodromy maps form a functor, since the composite of $[\gamma]$ and $[\delta]$ in $\Pi(X)$ is $[\gamma\cdot\delta]$. All morphisms of $\Pi(X)$ are isomorphisms, so the monodromy maps are bijective. For loops at $x$ the formulas say that $\pi_1(X,x)$ acts from the right.

(2) If $e\cdot[\gamma]=e'$, the lift of $\gamma$ with the initial point $e$ is such a path $\Gamma$. Conversely $\Gamma$ is the lift of $p\circ\Gamma$ with the initial point $e$, so $e\cdot[p\circ\Gamma]=e'$, and $[p\circ\Gamma]=[\gamma]$.

(3) This is (2) for $y=x$.
:::

:::{prf:theorem} Coverings and homotopy groups
:label: thm-covering-fundamental-group

Let $p\colon E\to X$ be a covering map, let $e\in E$, and let $x=p(e)$.

1. If $\Gamma$ and $\Delta$ are paths in $E$ with the same end points and $p\circ\Gamma$ is homotopic to $p\circ\Delta$, then $\Gamma$ is homotopic to $\Delta$. In particular the homomorphism $p_*\colon\pi_1(E,e)\to\pi_1(X,x)$ is injective.
1. For $n\ge2$ the homomorphism $p_*\colon\pi_n(E,e)\to\pi_n(X,x)$ is an isomorphism.
1. The image $H=p_*\pi_1(E,e)$ is the stabiliser of $e$ for the action of $\pi_1(X,x)$ on the fibre over $x$. It consists of the classes of the loops at $x$ whose lifts with the initial point $e$ are loops. For $g\in\pi_1(X,x)$ we have $p_*\pi_1(E,e\cdot g)=g^{-1}Hg$.
1. The map $Hg\mapsto e\cdot g$ is a bijection from the set of the right cosets of $H$ in $\pi_1(X,x)$ onto the set of the points of the fibre over $x$ that belong to the path component of $e$ in $E$. So if $E$ and $X$ are path-connected, the number of sheets of $p$ is the index of $H$ in $\pi_1(X,x)$.
1. If $E$ is path-connected and $X$ is simply connected, $p$ is a homeomorphism.

:::

:::{prf:proof}
(1) This is {prf:ref}`prop-lifts-of-homotopic-maps`(1) for $A=[0,1]$ and $S=\{0,1\}$.

(2) Let $S=\partial[0,1]^n$. It is not empty, so $p_*$ is injective by {prf:ref}`prop-lifts-of-homotopic-maps`(1) for $A=[0,1]^n$. Let $\alpha\colon[0,1]^n\to X$ be a continuous map with the constant value $x$ on $S$. By {prf:ref}`thm-homotopy-lifting`, applied to $[0,1]^{n-1}\times[0,1]$, the map $\alpha$ has a lift $\beta\colon[0,1]^n\to E$ with $\beta(s_1,\dots,s_{n-1},0)=e$. The set $S$ is homeomorphic to the sphere $S^{n-1}$, which is path-connected since $n\ge2$ ({prf:ref}`thm-spheres-connected`). So $\beta$ is constant on $S$ with the value $e$ ({prf:ref}`thm-uniqueness-of-lifts`(2)). Hence $[\beta]\in\pi_n(E,e)$ and $p_*([\beta])=[\alpha]$.

(3) By {prf:ref}`thm-monodromy-functor`(2) we have $e\cdot[\gamma]=e$ for a loop $\gamma$ at $x$ if and only if $[\gamma]=[p\circ\Gamma]$ for a loop $\Gamma$ at $e$. So $H$ is the stabiliser of $e$. The second assertion is the definition of the action. The stabiliser of $e\cdot g$ is $g^{-1}Hg$, and it is $p_*\pi_1(E,e\cdot g)$ by the first assertion for the point $e\cdot g$.

(4) For $g,g'\in\pi_1(X,x)$ we have $e\cdot g=e\cdot g'$ if and only if $gg'^{-1}$ belongs to the stabiliser $H$ of $e$, that is, if $Hg=Hg'$. The orbit of $e$ is the given set by {prf:ref}`thm-monodromy-functor`(3). If $E$ is path-connected, this set is the fibre over $x$. If $X$ is path-connected, all fibres have the same cardinality, since the monodromy maps are bijective ({prf:ref}`thm-monodromy-functor`(1)).

(5) The group $\pi_1(X,x)$ is trivial. By (4) every fibre has exactly one point, so $p$ is bijective and hence a homeomorphism ({prf:ref}`prop-covering-map-properties`(5)).
:::

## Lifts of maps

:::{prf:lemma} Lifts along paths
:label: lem-lifts-along-paths

Let $p\colon E\to X$ be a local homeomorphism, let $A$ be a path-connected and locally path-connected space, and let $f\colon A\to X$ be a continuous map. Let $a\in A$ and $e\in E$ be points with $p(e)=f(a)$. Suppose that the following conditions hold.

- (a) For every path $\gamma$ in $A$ with $\gamma(0)=a$ the path $f\circ\gamma$ has a lift $\Gamma$ through $p$ with $\Gamma(0)=e$.
- (b) The end point $\Gamma(1)$ of every such lift depends only on the end point $\gamma(1)$ of $\gamma$, not on $\gamma$ or $\Gamma$.

Then $f$ has exactly one lift $F\colon A\to E$ through $p$ with $F(a)=e$.
:::

:::{prf:proof}
Let $F$ be such a lift. If $\gamma$ is a path from $a$ to $b$, then $F\circ\gamma$ is a lift of $f\circ\gamma$ with the initial point $e$. So $F(b)$ is the end point that belongs to $b$ by (a) and (b), and $F$ is unique. Conversely let $F(b)$ be this end point for every $b\in A$. Then $p\circ F=f$, and $F(a)=e$, since $c_e$ is a lift of $f\circ c_a$.

We show that $F$ is continuous. Let $b\in A$, and let $V$ be an open neighbourhood of $F(b)$ that $p$ maps homeomorphically onto an open set. Let $s\colon p(V)\to V$ be the inverse homeomorphism. Since $A$ is locally path-connected, $b$ has a path-connected neighbourhood $W$ with $f(W)\subseteq p(V)$. Let $\gamma$ be a path from $a$ to $b$ and $\Gamma$ a lift of $f\circ\gamma$ with $\Gamma(0)=e$, so that $\Gamma(1)=F(b)$. For $b'\in W$ let $\delta$ be a path from $b$ to $b'$ in $W$. The path $s\circ f\circ\delta$ is a lift of $f\circ\delta$ with the initial point $s(f(b))=F(b)$. So $\Gamma\cdot(s\circ f\circ\delta)$ is a path ({prf:ref}`prop-paths`), and it is a lift of $f\circ(\gamma\cdot\delta)$ with the initial point $e$, and its end point is $F(b')=s(f(b'))$. Hence $F$ agrees with $s\circ f$ on $W$, and it is continuous at $b$.
:::

:::{prf:theorem} Lifting criterion
:label: thm-lifting-criterion

Let $A$ be a path-connected and locally path-connected space, let $f\colon A\to X$ be a continuous map to a topological space $X$, and let $a\in A$.

1. Let $p\colon E\to X$ be a covering map and $e\in E$ a point with $p(e)=f(a)$. There is a lift $F$ of $f$ through $p$ with $F(a)=e$ if and only if
   $$
   f_*\pi_1(A,a)\subseteq p_*\pi_1(E,e),
   $$
   and then there is exactly one.
1. Let $A$ be simply connected, let $p\colon E\to X$ be a map of topological spaces that is a covering map over a set $B\subseteq X$ with $f(A)\subseteq B$, and let $e\in E$ be a point with $p(e)=f(a)$. There is exactly one lift $F$ of $f$ through $p$ with $F(a)=e$.

:::

:::{prf:proof}
(1) If $F$ is such a lift, then $f_*=p_*\circ F_*$ ({prf:ref}`prop-homotopy-groups-functorial`(1)), so the condition is satisfied. Conversely suppose that it is satisfied. The map $p$ is a local homeomorphism ({prf:ref}`prop-covering-map-properties`(1)). We verify the conditions of {prf:ref}`lem-lifts-along-paths`. Condition (a) follows from {prf:ref}`thm-path-lifting`(1). For (b) let $\gamma$ and $\delta$ be paths in $A$ from $a$ to the same point. The class of the loop $f\circ(\gamma\cdot\overline{\delta})$ belongs to $f_*\pi_1(A,a)$, so it fixes $e$ ({prf:ref}`thm-covering-fundamental-group`(3)). Thus $e\cdot[f\circ\gamma]\cdot[f\circ\overline{\delta}]=e$, and so $e\cdot[f\circ\gamma]=e\cdot[f\circ\delta]$ by {prf:ref}`thm-monodromy-functor`(1). This says that the lifts of $f\circ\gamma$ and $f\circ\delta$ with the initial point $e$ have the same end point.

(2) The map $p^{-1}(B)\to B$ that agrees with $p$ is a covering map ({prf:ref}`prop-covering-map-constructions`(3)). The lifts of $f$ through $p$ have their values in $p^{-1}(B)$, so they are the lifts of the map $A\to B$ that agrees with $f$ ({prf:ref}`prop-subspace-maps`(1)). Since $\pi_1(A,a)$ is trivial, the assertion follows from (1).
:::

% history

Poincaré was led to the fundamental group in 1895 by functions that are continued along paths. If
a point moves along a closed path in a manifold, the values of many-valued functions at its
initial point undergo a substitution. He obtains a group of substitutions in this way, and he
describes it as an image of the fundamental group (§12 of {cite}`Poincare1895`). This is the
action on a fibre in {prf:ref}`thm-monodromy-functor`.

Weyl used the lifting of curves in his book of 1913 for the definition of an unbounded covering
surface. He shows that two curves with the same end points that are sufficiently close to each
other have lifts with the same end point, and he calls a surface simply connected if it has no
unbranched and unbounded coverings with more than one sheet. He proves the monodromy theorem for
the analytic continuation of a function on a simply connected surface by means of a covering
surface that is constructed from the continuations of the function (§9, pp. 47–54 of
{cite}`Weyl1913`).

Later the lifting of homotopies was taken as the main property of a fibre space. Hu reports that
it was proved for several notions of fibre spaces, and that it was Serre who made it the
definition in 1950 (Chapter III, Section 1 of {cite}`Hu1959`). Spanier derives the relations
between coverings and fundamental groups from the lifting of homotopies and the uniqueness of the
lifts of paths (Chapter 2, Sections 2–4 of {cite}`Spanier1966`).

The text follows Section 1.3 of Hatcher's book {cite:p}`Hatcher2002` and Section 3.2 of tom
Dieck's {cite:p}`tomDieck2008`, where the action on the fibres is called fibre transport. The
lifting of paths and of homotopies of paths is also in the book of Munkres (Section 54 of
{cite}`Munkres2000`).

% formalisation-note

The statements are formalised in Mathlib, in the file `Topology/Homotopy/Lifting.lean`, by Junyan Xu; the uniqueness of lifts is in `Topology/Covering/Basic.lean`, by Thomas Browning. There the monodromy is a functor on the fundamental groupoid, and the action of the fundamental group on a fibre is a left action, since the product of the fundamental group in Mathlib is that of the opposite group. The files do not contain the assertion on the reversed path in {prf:ref}`thm-path-lifting`(2), {prf:ref}`thm-monodromy-functor`(3), parts (2) to (5) of {prf:ref}`thm-covering-fundamental-group`, or the necessity of the condition in {prf:ref}`thm-lifting-criterion`(1).
