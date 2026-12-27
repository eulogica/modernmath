(sec-bounded-cohomology-of-groups)=
# Bounded cohomology of groups

The bounded cohomology of a group $G$ is defined by the same complex of functions as its cohomology, with the additional condition that the functions are bounded. It carries a seminorm that comes from the supremum norm. The two theories are very different. The bounded cohomology of an amenable group vanishes for a large class of coefficients, while the second bounded cohomology of a free group of rank $2$ is a vector space of infinite dimension ([](#sec-quasimorphisms)).

This page contains

- the definition and basic properties of bounded cohomology, and the groups in degrees $0$ and $1$ ({prf:ref}`prop-bounded-cohomology-low-degree`);
- the injectivity of the map that a quotient of a group induces in degree $2$ ({prf:ref}`thm-bounded-cohomology-quotient`);
- relatively injective modules and strong resolutions, which compute bounded cohomology ({prf:ref}`thm-bounded-comparison-resolutions`);
- the computation from actions with amenable stabilisers ({prf:ref}`thm-amenable-action-bounded-cohomology`), and the characterisations of amenable groups ({prf:ref}`thm-bounded-cohomology-amenable`) and of finite groups ({prf:ref}`thm-bounded-cohomology-finite`).

Throughout, $G$ is a group and all vector spaces are real. We use the notions of [](#sec-homology-of-groups) and [](#sec-normed-chain-complexes), with $k=\mathbb{R}$. A *$G$-set* is a set on which $G$ acts from the left.

## Definition and basic properties

:::{prf:definition} Normed modules over a group
:label: def-normed-g-module

A *normed $G$-module* is an $\mathbb{R}G$-module $V$ with a norm such that $\|gv\|=\|v\|$ for all $g\in G$ and $v\in V$. It is a *Banach $G$-module* if it is complete. A *bounded $G$-map* is a bounded linear map between normed $G$-modules that is a $G$-map. The dual space $V^*$ of a normed $G$-module $V$ is a normed $G$-module with the action $(g\varphi)(v)=\varphi(g^{-1}v)$. A *dual normed $G$-module* is a normed $G$-module of the form $V^*$. The space $\mathbb{R}$ with the trivial action is a dual normed $G$-module.

Let $X$ be a non-empty $G$-set and $V$ a normed $G$-module. We write $\ell^\infty(X,V)$ for the normed $G$-module of all bounded functions $F\colon X\to V$ with the norm $\|F\|=\sup_{x\in X}\|F(x)\|$ and the action $(gF)(x)=gF(g^{-1}x)$.
:::

:::{prf:definition} Bounded cohomology of a group
:label: def-bounded-cohomology-group

Let $V$ be a normed $G$-module. For $n\ge0$ let $C_b^n(G;V)$ be the space of all bounded functions $f\colon G^n\to V$ with the norm $\|f\|=\sup_{x\in G^n}\|f(x)\|$. The differentials $\delta^n$ of the complex $C^\bullet(G;V)$ of {prf:ref}`def-group-homology` map $C_b^n(G;V)$ to $C_b^{n+1}(G;V)$, and $\|\delta^nf\|\le(n+2)\|f\|$. So $C_b^\bullet(G;V)$ is a normed cochain complex. Its cohomology $H_b^n(G;V)$, with the seminorm of {prf:ref}`def-homology-seminorm`, is the *bounded cohomology* of $G$ with coefficients in $V$. The inclusion of $C_b^\bullet(G;V)$ in $C^\bullet(G;V)$ induces linear maps

$$
c^n\colon H_b^n(G;V)\to H^n(G;V),
$$

which are the *comparison maps*.
:::

The comparison map is in general neither injective nor surjective. Like ordinary cohomology, bounded cohomology can be described by functions on $G^{n+1}$ that are compatible with the action. For a non-empty $G$-set $X$ and a normed $G$-module $V$ let

$$
\begin{aligned}
&d^n\colon\ell^\infty(X^{n+1},V)\to\ell^\infty(X^{n+2},V),\\
&(d^nF)(x_0,\dots,x_{n+1})=\sum_{i=0}^{n+1}(-1)^iF(x_0,\dots,\widehat{x_i},\dots,x_{n+1}),
\end{aligned}
$$

where $\widehat{x_i}$ means that $x_i$ is left out, and $G$ acts on $X^{n+1}$ by $g(x_0,\dots,x_n)=(gx_0,\dots,gx_n)$. These maps are bounded $G$-maps with $d^{n+1}\circ d^n=0$. So they form a cochain complex $\ell^\infty(X^{\bullet+1},V)$ of normed $G$-modules, and the invariant elements form a subcomplex $\ell^\infty(X^{\bullet+1},V)^G$.

:::{prf:proposition} Homogeneous cochains
:label: prop-homogeneous-bounded-cochains

Let $V$ be a normed $G$-module. For $F\in\ell^\infty(G^{n+1},V)^G$ let

$$
f(g_1,\dots,g_n)=F(1,g_1,g_1g_2,\dots,g_1g_2\cdots g_n).
$$

The maps $F\mapsto f$ form an isomorphism of cochain complexes from $\ell^\infty(G^{\bullet+1},V)^G$ onto $C_b^\bullet(G;V)$ that preserves the norms.
:::

:::{prf:proof}
A function $F\colon G^{n+1}\to V$ is invariant if and only if $F(gx)=gF(x)$ for all $g\in G$ and $x\in G^{n+1}$, that is, if and only if its linear extension to the module $S_n(G)$ of the standard resolution is a $G$-map. Under this identification the map $d^n$ corresponds to the composition with the differential of $S(G)$. So by {prf:ref}`thm-group-homology-resolutions`(1) the maps $F\mapsto f$ form an isomorphism from the complex of all invariant functions onto $C^\bullet(G;V)$. Every element of $G^{n+1}$ has the form $gx$ with $g\in G$ and $x=(1,g_1,g_1g_2,\dots,g_1\cdots g_n)$, and $\|F(gx)\|=\|F(x)\|$ for an invariant function $F$. So $F$ is bounded if and only if $f$ is bounded, and the suprema are the same.
:::

:::{prf:proposition} Functoriality
:label: prop-bounded-cohomology-functoriality

Let $\alpha\colon G\to H$ be a homomorphism of groups, $V$ a normed $G$-module, and $W$ a normed $H$-module. Let $f\colon W\to V$ be a bounded linear map with $f(\alpha(g)w)=gf(w)$ for all $g\in G$ and $w\in W$. The maps $u\mapsto f\circ u\circ(\alpha\times\cdots\times\alpha)$ form a bounded chain map $C_b^\bullet(H;W)\to C_b^\bullet(G;V)$. The induced maps

$$
(\alpha,f)^*\colon H_b^n(H;W)\to H_b^n(G;V)
$$

satisfy $\|(\alpha,f)^*\xi\|\le\|f\|\,\|\xi\|$. They are compatible with composition and with the comparison maps, and identity maps induce identity maps.
:::

:::{prf:proof}
The maps $u\mapsto f\circ u\circ(\alpha\times\cdots\times\alpha)$ form a chain map on the complexes of all functions by {prf:ref}`prop-group-homology-functoriality`(2). They map bounded functions to bounded functions and have norm at most $\|f\|$. The estimate for the seminorms follows from {prf:ref}`prop-homology-seminorm`(3), and the other claims hold already for the cochains.
:::

If $W$ is a normed $H$-module, then $G$ acts on it through $\alpha$, and we write $\alpha^*$ for the map $(\alpha,\mathrm{id})^*\colon H_b^n(H;W)\to H_b^n(G;W)$.

:::{prf:proposition} Long exact sequence
:label: prop-bounded-cohomology-exact-sequence

Let $0\to V'\xrightarrow{i}V\xrightarrow{p}V''\to0$ be an exact sequence of Banach $G$-modules and bounded $G$-maps. There is a long exact sequence

$$
\begin{aligned}
0\to H_b^0(G;V')\to\cdots\to H_b^n(G;V')&\to H_b^n(G;V)\to H_b^n(G;V'')\\
&\to H_b^{n+1}(G;V')\to\cdots.
\end{aligned}
$$
:::

:::{prf:proof}
We show that the sequence $0\to C_b^n(G;V')\to C_b^n(G;V)\to C_b^n(G;V'')\to0$ is exact for every $n$. The first map is injective. Let $u\in C_b^n(G;V)$ with $p\circ u=0$. The image of $i$ is the kernel of $p$. So it is closed, and $i$ has a bounded inverse on it by {prf:ref}`cor-inverse-mapping`(1). Hence $u=i\circ u'$ with $u'\in C_b^n(G;V')$. By the open mapping theorem there is a constant $K$ such that every $v''\in V''$ is the image of a $v\in V$ with $\|v\|\le K\|v''\|$. We choose such an element for every value of a function in $C_b^n(G;V'')$ and obtain a preimage in $C_b^n(G;V)$. The claim follows from {prf:ref}`thm-long-exact-homology-sequence`.
:::

:::{prf:proposition} Degrees zero and one
:label: prop-bounded-cohomology-low-degree

Let $V$ be a normed $G$-module.

1. We have $H_b^0(G;V)=V^G$, and the seminorm is the norm of $V$.
1. The space $H_b^1(G;V)$ is the quotient of the space of the bounded crossed homomorphisms from $G$ to $V$ by the space of the principal crossed homomorphisms. The comparison map $H_b^1(G;V)\to H^1(G;V)$ is injective.
1. If $G$ acts trivially on $V$, then $H_b^1(G;V)=0$.

:::

:::{prf:proof}
We have $C_b^0(G;V)=V=C^0(G;V)$, so (1) follows from {prf:ref}`prop-group-homology-degree-zero`. The $1$-cocycles are the crossed homomorphisms, and the $1$-coboundaries are the principal crossed homomorphisms $g\mapsto gv-v$ with $v\in V$ by {prf:ref}`thm-group-homology-degree-one`(1). These are bounded, since $\|gv-v\|\le2\|v\|$. This proves (2). If the action is trivial, a crossed homomorphism $D$ is a homomorphism from $G$ to the additive group of $V$. If it is bounded, then $n\|D(g)\|=\|D(g^n)\|$ is bounded in $n$, so $D(g)=0$. This proves (3).
:::

:::{prf:theorem} Quotients in degree two
:label: thm-bounded-cohomology-quotient

Let $\alpha\colon G\to H$ be a surjective homomorphism of groups. Then the map $\alpha^*\colon H_b^2(H;\mathbb{R})\to H_b^2(G;\mathbb{R})$ is injective.
:::

:::{prf:proof}
Let $c\colon H^2\to\mathbb{R}$ be a bounded cocycle with $\alpha^*[c]=0$. The cocycle condition for the elements $1,1,h$ gives $c(1,h)=c(1,1)$ for all $h\in H$. The coboundary of a constant function is constant with the same value. So we can subtract the coboundary of the constant $c(1,1)$ and assume that $c(1,h)=0$ for all $h\in H$.

By assumption there is a bounded function $b\colon G\to\mathbb{R}$ with

$$
c(\alpha(x),\alpha(y))=b(y)-b(xy)+b(x)\qquad(x,y\in G).
$$

Let $N$ be the kernel of $\alpha$. For $x\in N$ and $y\in G$ the left-hand side is zero, so $b(xy)=b(x)+b(y)$. In particular the restriction of $b$ to $N$ is a bounded homomorphism from $N$ to $\mathbb{R}$, and hence it is zero. So $b(xy)=b(y)$ for all $x\in N$ and $y\in G$. Since $\alpha$ is surjective, there is a bounded function $b'\colon H\to\mathbb{R}$ with $b=b'\circ\alpha$, and $c$ is the coboundary of $b'$. So $[c]=0$.
:::

## Relatively injective modules and strong resolutions

Bounded cohomology can be computed from resolutions, as ordinary cohomology can. In order to control the norms, one asks for extensions of maps only in situations in which a linear extension of norm at most $1$ exists.

:::{prf:definition} Relatively injective modules
:label: def-relatively-injective-module

A bounded $G$-map $\iota\colon A\to B$ of normed $G$-modules is *strongly injective* if there is a linear map $\sigma\colon B\to A$ with $\sigma\circ\iota=\mathrm{id}_A$ and $\|\sigma\|\le1$. The map $\sigma$ need not be a $G$-map. A normed $G$-module $L$ is *relatively injective* if for every strongly injective bounded $G$-map $\iota\colon A\to B$ and every bounded $G$-map $\theta\colon A\to L$ there is a bounded $G$-map $\bar\theta\colon B\to L$ with $\bar\theta\circ\iota=\theta$ and $\|\bar\theta\|\le\|\theta\|$.
:::

:::{prf:lemma} Means for actions with amenable stabilisers
:label: lem-equivariant-means

Let $S$ be a $G$-set such that the stabiliser of every point is an amenable group, and let $W$ be a normed $G$-module. There are linear maps $M_s\colon\ell^\infty(G,W^*)\to W^*$ for $s\in S$ with the following properties.

1. We have $\|M_s\|\le1$, and $M_s(F)=u$ if $F$ is the constant function with the value $u\in W^*$.
1. We have $M_{gs}(gF)=gM_s(F)$ for all $g\in G$, $s\in S$, and $F\in\ell^\infty(G,W^*)$.

:::

:::{prf:proof}
Let $R\subseteq S$ contain exactly one point of every orbit. For $r\in R$ let $m_r$ be an invariant mean on the stabiliser $G_r$, and let

$$
M_r(F)(w)=m_r\bigl(h\mapsto F(h)(w)\bigr)\qquad(F\in\ell^\infty(G,W^*),\ w\in W).
$$

Since $|F(h)(w)|\le\|F\|\,\|w\|$, this defines a functional $M_r(F)\in W^*$ of norm at most $\|F\|$, and $M_r$ satisfies (1). For $k\in G_r$ the invariance of $m_r$ gives

$$
\begin{aligned}
M_r(kF)(w)&=m_r\bigl(h\mapsto F(k^{-1}h)(k^{-1}w)\bigr)\\
&=m_r\bigl(h\mapsto F(h)(k^{-1}w)\bigr)=(kM_r(F))(w).
\end{aligned}
$$

For $s=gr$ with $g\in G$ and $r\in R$ let $M_s(F)=gM_r(g^{-1}F)$. If also $s=g'r$, then $g'=gk$ with $k\in G_r$, and $g'M_r(g'^{-1}F)=gkM_r(k^{-1}g^{-1}F)=gM_r(g^{-1}F)$. So $M_s$ is well defined, and (2) follows from the definition. For a constant function $F$ with the value $u$ the function $g^{-1}F$ is constant with the value $g^{-1}u$, so $M_s(F)=u$.
:::

:::{prf:proposition} Examples of relatively injective modules
:label: prop-relatively-injective-examples

1. Let $V$ be a normed $G$-module and $X$ a non-empty $G$-set, and let $G$ act on $G\times X$ by $g(h,x)=(gh,gx)$. Then $\ell^\infty(G\times X,V)$ is relatively injective. In particular $\ell^\infty(G^{n+1},V)$ is relatively injective for every $n\ge0$.
1. Let $V$ be a dual normed $G$-module and $S$ a non-empty $G$-set such that the stabiliser of every point is amenable. Then $\ell^\infty(S^{n+1},V)$ is relatively injective for every $n\ge0$.
1. The group $G$ is amenable if and only if every dual normed $G$-module is relatively injective, and if and only if the trivial $G$-module $\mathbb{R}$ is relatively injective.

:::

:::{prf:proof}
Let $\iota\colon A\to B$ be strongly injective with the map $\sigma$. For (1), let $\theta\colon A\to\ell^\infty(G\times X,V)$ be a bounded $G$-map, and define

$$
\bar\theta(b)(g,x)=\theta\bigl(g\sigma(g^{-1}b)\bigr)(g,x)\qquad(b\in B,\ g\in G,\ x\in X).
$$

This is linear in $b$ with $\|\bar\theta\|\le\|\theta\|$. If $b=\iota(a)$, then $g\sigma(g^{-1}b)=g\sigma(\iota(g^{-1}a))=a$, and hence $\bar\theta\circ\iota=\theta$. Let $h\in G$ and $g'=h^{-1}g$. Then

$$
\begin{aligned}
\bar\theta(hb)(g,x)&=\theta\bigl(hg'\sigma(g'^{-1}b)\bigr)(g,x)\\
&=h\,\theta\bigl(g'\sigma(g'^{-1}b)\bigr)(h^{-1}g,h^{-1}x)=(h\bar\theta(b))(g,x).
\end{aligned}
$$

So $\bar\theta$ is a $G$-map. For $n\ge1$ the case $X=G^n$ gives the module $\ell^\infty(G^{n+1},V)$, and for $n=0$ we take a set $X$ with one element.

For (2), let $V=W^*$, and let $M_s$ be the maps of {prf:ref}`lem-equivariant-means`. Put $X=S^{n+1}$, let $i\colon\ell^\infty(X,V)\to\ell^\infty(G\times X,V)$ be the map $i(F)(g,x)=F(x)$, and for $\Phi\in\ell^\infty(G\times X,V)$ and $x=(s_0,\dots,s_n)$ let

$$
\rho(\Phi)(x)=M_{s_0}\bigl(g\mapsto\Phi(g,x)\bigr).
$$

Then $\|i\|\le1$, $\|\rho\|\le1$, and $\rho\circ i=\mathrm{id}$, and $i$ is a $G$-map. For $h\in G$ the function $g\mapsto(h\Phi)(g,hx)=h\Phi(h^{-1}g,x)$ is the image of $g\mapsto\Phi(g,x)$ under $h$. So {prf:ref}`lem-equivariant-means`(2) gives $\rho(h\Phi)(hx)=h(\rho(\Phi)(x))$, which means that $\rho$ is a $G$-map. If $\theta\colon A\to\ell^\infty(X,V)$ is a bounded $G$-map, then by (1) there is an extension $\theta'\colon B\to\ell^\infty(G\times X,V)$ of $i\circ\theta$ with $\|\theta'\|\le\|\theta\|$, and $\rho\circ\theta'$ is the desired extension of $\theta$.

For (3), let $G$ be amenable and $V$ a dual normed $G$-module. If $S$ has one element, then $\ell^\infty(S,V)=V$, which is relatively injective by (2). It remains to show that $G$ is amenable if $\mathbb{R}$ is relatively injective. The inclusion $\iota\colon\mathbb{R}\to\ell^\infty(G)$ of the constant functions is strongly injective with $\sigma(f)=f(1)$. So there is a bounded $G$-map $\varphi\colon\ell^\infty(G)\to\mathbb{R}$ with $\varphi\circ\iota=\mathrm{id}$. This is an invariant functional with $\varphi(1)=1$, and $G$ is amenable by {prf:ref}`prop-invariant-functional-amenable`.
:::

:::{prf:definition} Strong resolutions
:label: def-strong-resolution

Let $V$ be a normed $G$-module. An *augmented $G$-complex* over $V$ is a sequence

$$
V\xrightarrow{\ \varepsilon\ }E^0\xrightarrow{d^0}E^1\xrightarrow{d^1}E^2\to\cdots
$$

of normed $G$-modules and bounded $G$-maps such that $\varepsilon$ is isometric, $d^0\circ\varepsilon=0$, and $d^{n+1}\circ d^n=0$ for all $n\ge0$. It is a *strong resolution* of $V$ if there are linear maps $k^0\colon E^0\to V$ and $k^n\colon E^n\to E^{n-1}$ for $n\ge1$ with $\|k^n\|\le1$ for all $n\ge0$ and

$$
\begin{aligned}
&k^0\circ\varepsilon=\mathrm{id},\qquad k^1\circ d^0+\varepsilon\circ k^0=\mathrm{id},\\
&k^{n+1}\circ d^n+d^{n-1}\circ k^n=\mathrm{id}\quad(n\ge1).
\end{aligned}
$$

The maps $k^n$ need not be $G$-maps. The spaces $(E^n)^G$ of the invariant elements form a normed cochain complex $(E^\bullet)^G$, whose cohomology carries the seminorm of {prf:ref}`def-homology-seminorm`. A *$G$-chain map* between augmented $G$-complexes consists of bounded $G$-maps in all degrees $n\ge0$ that commute with the differentials.
:::

:::{prf:proposition} Resolutions by bounded functions
:label: prop-strong-resolution-bounded-functions

Let $V$ be a normed $G$-module and $X$ a non-empty $G$-set. The complex $\ell^\infty(X^{\bullet+1},V)$ with the map $\varepsilon\colon V\to\ell^\infty(X,V)$ that sends $v$ to the constant function with the value $v$ is a strong resolution of $V$.
:::

:::{prf:proof}
The map $\varepsilon$ is an isometric $G$-map with $d^0\circ\varepsilon=0$. Choose a point $x\in X$, and let $k^0(F)=F(x)$ and

$$
k^n(F)(x_0,\dots,x_{n-1})=F(x,x_0,\dots,x_{n-1})\qquad(n\ge1).
$$

These maps have norm at most $1$, and $k^0\circ\varepsilon=\mathrm{id}$. For $F\in\ell^\infty(X^{n+1},V)$ we have

$$
\begin{aligned}
&k^{n+1}(d^nF)(x_0,\dots,x_n)=(d^nF)(x,x_0,\dots,x_n)\\
&\qquad=F(x_0,\dots,x_n)-\sum_{i=0}^n(-1)^iF(x,x_0,\dots,\widehat{x_i},\dots,x_n).
\end{aligned}
$$

The last sum is $(d^{n-1}k^nF)(x_0,\dots,x_n)$ for $n\ge1$ and $F(x)$ for $n=0$.
:::

:::{prf:theorem} Bounded cohomology from resolutions
:label: thm-bounded-comparison-resolutions

Let $V$ be a normed $G$-module and $E$ a strong resolution of $V$ with the augmentation $\varepsilon$.

1. Let $F$ be an augmented $G$-complex over a normed $G$-module $W$ with the augmentation $\eta$ such that all modules $F^n$ are relatively injective, and let $\varphi\colon V\to W$ be a bounded $G$-map. There is a $G$-chain map $f\colon E\to F$ with $f^0\circ\varepsilon=\eta\circ\varphi$. For every two such maps $f$ and $f'$ there are bounded $G$-maps $s^n\colon E^n\to F^{n-1}$ for $n\ge1$ with $f^0-f'^0=s^1\circ d^0$ and $f^n-f'^n=d^{n-1}\circ s^n+s^{n+1}\circ d^n$ for $n\ge1$.
1. If all modules $E^n$ are relatively injective, there are canonical isomorphisms $H_b^n(G;V)\cong H^n((E^\bullet)^G)$ for all $n$. They are bounded with bounded inverses for the seminorms.
1. There is a $G$-chain map $u\colon E\to\ell^\infty(G^{\bullet+1},V)$ with $\|u^n\|\le1$ for all $n$ such that $u^0(\varepsilon(v))$ is the constant function with the value $v$ for every $v\in V$. So in the situation of (2) the isomorphism $H^n((E^\bullet)^G)\to H_b^n(G;V)$ does not increase the seminorm.

:::

:::{prf:proof}
We write $E^{-1}=V$, $d^{-1}=\varepsilon$, $E^{-2}=0$, and $d^{-2}=0$, and similarly for $F$.

We first show the following claim. Let $n\ge0$, let $L$ be a relatively injective normed $G$-module, and let $\theta\colon E^{n-1}\to L$ be a bounded $G$-map with $\theta\circ d^{n-2}=0$. Then there is a bounded $G$-map $\bar\theta\colon E^n\to L$ with $\bar\theta\circ d^{n-1}=\theta$. The kernel $N$ of $d^{n-1}$ is a closed subspace that is invariant under $G$. So $A=E^{n-1}/N$ with the quotient norm is a normed $G$-module, and $d^{n-1}$ induces a bounded $G$-map $\iota\colon A\to E^n$. For $x\in E^{n-1}$ the element $k^n(d^{n-1}(x))-x$ is in the image of $d^{n-2}$, which is contained in $N$. So the composition $\sigma\colon E^n\to A$ of $k^n$ and the quotient map satisfies $\sigma\circ\iota=\mathrm{id}_A$ and $\|\sigma\|\le1$, and $\iota$ is strongly injective. The same formula shows that $N$ is the image of $d^{n-2}$. Hence $\theta$ vanishes on $N$ and induces a bounded $G$-map $A\to L$. Since $L$ is relatively injective, this map extends to $E^n$, which proves the claim.

For (1), let $f^{-1}=\varphi$. If $f^{n-1}$ is constructed, the map $\theta=d^{n-1}\circ f^{n-1}\colon E^{n-1}\to F^n$ satisfies $\theta\circ d^{n-2}=d^{n-1}\circ d^{n-2}\circ f^{n-2}=0$. The claim gives $f^n$ with $f^n\circ d^{n-1}=d^{n-1}\circ f^{n-1}$. Now let $f$ and $f'$ be two such maps, and let $g=f-f'$. Then $g^{-1}=0$. Let $s^0=0$. Suppose that $s^0,\dots,s^n$ are constructed with $g^{i}=d^{i-1}\circ s^i+s^{i+1}\circ d^i$ for $0\le i<n$. Let $\theta=g^n-d^{n-1}\circ s^n\colon E^n\to F^n$. For $n=0$ we have $\theta\circ\varepsilon=\eta\circ g^{-1}=0$. For $n\ge1$ we have

$$
\begin{aligned}
\theta\circ d^{n-1}&=d^{n-1}\circ g^{n-1}-d^{n-1}\circ s^n\circ d^{n-1}\\
&=d^{n-1}\circ(g^{n-1}-s^n\circ d^{n-1})=d^{n-1}\circ d^{n-2}\circ s^{n-1}=0.
\end{aligned}
$$

The claim gives $s^{n+1}\colon E^{n+1}\to F^n$ with $s^{n+1}\circ d^n=\theta$.

For (2), let $F=\ell^\infty(G^{\bullet+1},V)$. By {prf:ref}`prop-strong-resolution-bounded-functions` and {prf:ref}`prop-relatively-injective-examples`(1) this is a strong resolution of $V$ by relatively injective modules. By (1) there are $G$-chain maps $E\to F$ and $F\to E$ that extend the identity map of $V$, and their compositions are homotopic to the identity maps by $G$-maps. All these maps restrict to the invariant elements. So they induce isomorphisms $H^n((E^\bullet)^G)\cong H^n((F^\bullet)^G)$ that are inverse to each other, are bounded, and do not depend on the choices. The claim follows from {prf:ref}`prop-homogeneous-bounded-cochains`.

For (3), let $T_g^n(x)=gk^n(g^{-1}x)$ for $g\in G$ and $x\in E^n$. Since the differentials are $G$-maps, we have $T_g^{n+1}\circ d^n+d^{n-1}\circ T_g^n=\mathrm{id}$ for $n\ge0$ and $T_g^0\circ\varepsilon=\mathrm{id}$. Moreover $\|T_g^n\|\le1$ and $T_{hg}^n(hx)=hT_g^n(x)$. Let

$$
u^n(x)(g_0,\dots,g_n)=\bigl(T_{g_n}^0\circ T_{g_{n-1}}^1\circ\cdots\circ T_{g_0}^n\bigr)(x)\in V.
$$

Then $\|u^n\|\le1$, $u^n$ is a $G$-map, and $u^0(\varepsilon(v))(g_0)=v$. By definition $u^n(x)(g_0,\dots,g_n)=u^{n-1}(T_{g_0}^nx)(g_1,\dots,g_n)$ for $n\ge1$. We show by induction on $n\ge0$ that $u^n\circ d^{n-1}=d^{n-1}\circ u^{n-1}$, where $u^{-1}=\mathrm{id}_V$. The case $n=0$ is done. Let $n\ge1$ and $x\in E^{n-1}$. Then $T_{g_0}^n(d^{n-1}x)=x-d^{n-2}(T_{g_0}^{n-1}x)$, and by the induction hypothesis

$$
\begin{aligned}
&u^n(d^{n-1}x)(g_0,\dots,g_n)\\
&\quad=u^{n-1}(x)(g_1,\dots,g_n)-d^{n-2}\bigl(u^{n-2}(T_{g_0}^{n-1}x)\bigr)(g_1,\dots,g_n)\\
&\quad=u^{n-1}(x)(g_1,\dots,g_n)+\sum_{i=1}^n(-1)^iu^{n-1}(x)(g_0,\dots,\widehat{g_i},\dots,g_n).
\end{aligned}
$$

This is $(d^{n-1}u^{n-1}(x))(g_0,\dots,g_n)$. By (1) the map $u$ induces the isomorphism in (2), and the last claim follows from {prf:ref}`prop-homology-seminorm`(3).
:::

So among all strong resolutions by relatively injective modules, the complex $\ell^\infty(G^{\bullet+1},V)$ gives the smallest seminorm on $H_b^n(G;V)$.

A function $F$ on $G^{n+1}$ with values in a vector space is *alternating* if $F(g_{\pi(0)},\dots,g_{\pi(n)})=\operatorname{sgn}(\pi)F(g_0,\dots,g_n)$ for all permutations $\pi$ of $\{0,\dots,n\}$ and all $g_0,\dots,g_n\in G$. Such a function is zero at every point $(g_0,\dots,g_n)$ with two equal components.

:::{prf:proposition} Alternating cocycles
:label: prop-alternating-bounded-cocycles

Let $V$ be a normed $G$-module, let $\beta\in H_b^n(G;V)$, and let $\varepsilon>0$. There is an alternating function $F\in\ell^\infty(G^{n+1},V)^G$ that is a cocycle in the class $\beta$ and satisfies $\|F\|\le\|\beta\|+\varepsilon$.
:::

:::{prf:proof}
For $F\in\ell^\infty(G^{n+1},V)$ let

$$
(\operatorname{alt}F)(g_0,\dots,g_n)=\frac1{(n+1)!}\sum_\pi\operatorname{sgn}(\pi)F(g_{\pi(0)},\dots,g_{\pi(n)}).
$$

This is an alternating function with $\|\operatorname{alt}F\|\le\|F\|$, and $\operatorname{alt}$ is a $G$-map that is the identity for $n=0$. It commutes with the differentials. Let $F\in\ell^\infty(G^n,V)$ and $n\ge1$. In $\operatorname{alt}(dF)(g_0,\dots,g_n)$ we collect the terms in which $g_j$ is left out. They come from the permutations $\pi$ with $\pi(i)=j$ for the $n+1$ values of $i$. Such a $\pi$ is given by $i$ and by a bijection $\pi'$ from $\{0,\dots,n-1\}$ onto $\{0,\dots,n\}\setminus\{j\}$, and with the order on this set we have $\operatorname{sgn}(\pi)=(-1)^{i+j}\operatorname{sgn}(\pi')$. The sign of the differential is $(-1)^i$. So these terms have the sum

$$
\frac{n+1}{(n+1)!}\,(-1)^j\sum_{\pi'}\operatorname{sgn}(\pi')F(g_{\pi'(0)},\dots,g_{\pi'(n-1)}),
$$

and this is the term of $d(\operatorname{alt}F)(g_0,\dots,g_n)$ in which $g_j$ is left out. Hence $\operatorname{alt}$ is a $G$-chain map of the resolution $\ell^\infty(G^{\bullet+1},V)$ of $V$ that extends the identity map of $V$. By {prf:ref}`thm-bounded-comparison-resolutions`(1) it is homotopic to the identity map by bounded $G$-maps. So $F$ and $\operatorname{alt}F$ belong to the same class for every cocycle $F$ in $\ell^\infty(G^{n+1},V)^G$. If $F$ is a cocycle in the class $\beta$ with $\|F\|\le\|\beta\|+\varepsilon$, then $\operatorname{alt}F$ has the required properties.
:::

## Amenable groups

:::{prf:theorem} Actions with amenable stabilisers
:label: thm-amenable-action-bounded-cohomology

Let $S$ be a non-empty $G$-set such that the stabiliser of every point is amenable, and let $V$ be a dual normed $G$-module. Let $s\in S$. The maps

$$
\begin{aligned}
a^n&\colon\ell^\infty(S^{n+1},V)\to\ell^\infty(G^{n+1},V),\\
a^n(F)(g_0,\dots,g_n)&=F(g_0s,\dots,g_ns),
\end{aligned}
$$

form a $G$-chain map. It induces isometric isomorphisms $H^n(\ell^\infty(S^{\bullet+1},V)^G)\cong H_b^n(G;V)$ for all $n$, which do not depend on the choice of $s$.
:::

:::{prf:proof}
The complexes $\ell^\infty(S^{\bullet+1},V)$ and $\ell^\infty(G^{\bullet+1},V)$ are strong resolutions of $V$ by relatively injective modules, by {prf:ref}`prop-strong-resolution-bounded-functions` and {prf:ref}`prop-relatively-injective-examples`. The maps $a^n$ form a $G$-chain map that is compatible with the augmentations, and $\|a^n\|\le1$. By {prf:ref}`thm-bounded-comparison-resolutions` they induce the canonical isomorphisms, which do not depend on $s$. We construct a $G$-chain map $b$ in the other direction with $\|b^n\|\le1$ that is compatible with the augmentations. It then induces the inverse isomorphisms, and since neither map increases the seminorm, both are isometric.

Let $V=W^*$, and let $M_t$ for $t\in S$ be the maps of {prf:ref}`lem-equivariant-means`. For $F\in\ell^\infty(G^{n+1},V)$ let

$$
\begin{aligned}
&b^n(F)(s_0,\dots,s_n)\\
&\qquad=M_{s_0}\bigl(x_0\mapsto M_{s_1}\bigl(x_1\mapsto\cdots M_{s_n}(x_n\mapsto F(x_0,\dots,x_n))\cdots\bigr)\bigr).
\end{aligned}
$$

Then $\|b^n\|\le1$, and constant functions are mapped to constant functions with the same value. If a function does not depend on the variable $x_i$, the operator $M_{s_i}$ can be left out, by {prf:ref}`lem-equivariant-means`(1). So the maps $b^n$ commute with the differentials. For $g\in G$ we apply {prf:ref}`lem-equivariant-means`(2) successively to the variables $x_n,\dots,x_0$ and obtain $b^n(gF)(gs_0,\dots,gs_n)=g\bigl(b^n(F)(s_0,\dots,s_n)\bigr)$. So $b^n$ is a $G$-map.
:::

:::{prf:corollary} Amenable kernels
:label: cor-amenable-kernel-bounded-cohomology

Let $\alpha\colon G\to H$ be a surjective homomorphism whose kernel $N$ is amenable, and let $W$ be a dual normed $G$-module. The group $H$ acts on the space $W^N$ of the elements that are invariant under $N$. Let $j\colon W^N\to W$ be the inclusion. Then

$$
(\alpha,j)^*\colon H_b^n(H;W^N)\to H_b^n(G;W)
$$

is an isometric isomorphism for every $n$. In particular $\alpha^*\colon H_b^n(H;\mathbb{R})\to H_b^n(G;\mathbb{R})$ is an isometric isomorphism.
:::

:::{prf:proof}
The group $G$ acts on the set $S=H$ by $gh=\alpha(g)h$, and the stabiliser of every point is $N$. Let $F\in\ell^\infty(H^{n+1},W)^G$. For $x\in H^{n+1}$ and $g\in N$ we have $gx=x$, so $gF(x)=F(gx)=F(x)$. Hence the values of $F$ are in $W^N$, and $\ell^\infty(H^{n+1},W)^G=\ell^\infty(H^{n+1},W^N)^H$. By {prf:ref}`prop-homogeneous-bounded-cochains` the cohomology of this complex is $H_b^n(H;W^N)$. The isomorphism of {prf:ref}`thm-amenable-action-bounded-cohomology` for $s=1$ is induced by $F\mapsto F\circ(\alpha\times\cdots\times\alpha)$, so it is $(\alpha,j)^*$.
:::

:::{prf:theorem} Amenable groups and bounded cohomology
:label: thm-bounded-cohomology-amenable

For a group $G$ the following conditions are equivalent.

- (a) The group $G$ is amenable.
- (b) We have $H_b^n(G;V)=0$ for every dual normed $G$-module $V$ and every $n\ge1$.
- (c) We have $H_b^1(G;V)=0$ for every dual normed $G$-module $V$.

In particular $H_b^n(G;\mathbb{R})=0$ for every $n\ge1$ if $G$ is amenable.
:::

:::{prf:proof}
Assume (a), and let $S$ be a set with one element. By {prf:ref}`thm-amenable-action-bounded-cohomology` the space $H_b^n(G;V)$ is the cohomology in degree $n$ of the complex $\ell^\infty(S^{\bullet+1},V)^G$. Each of its spaces is $V^G$, and its differential $d^n$ is multiplication by $\sum_{i=0}^{n+1}(-1)^i$. This is zero for even $n$ and the identity for odd $n$. So the cohomology vanishes in all degrees $n\ge1$, and (b) holds. Clearly (b) implies (c).

Assume (c). Let $\mathbf{1}$ be the constant function on $G$ with the value $1$. By {prf:ref}`prop-subspace-quotient-duals` the space $V=\{\varphi\in\ell^\infty(G)^*:\varphi(\mathbf{1})=0\}$ is the dual of the Banach $G$-module $\ell^\infty(G)/\mathbb{R}\mathbf{1}$. Let $e\in\ell^\infty(G)^*$ be the evaluation $f\mapsto f(1)$. For $g\in G$ let $D(g)=ge-e$. Then $D(g)(\mathbf{1})=0$, so $D(g)\in V$, and $D(gh)=g(he-e)+(ge-e)=D(g)+gD(h)$. So $D$ is a bounded crossed homomorphism from $G$ to $V$. By (c) and {prf:ref}`prop-bounded-cohomology-low-degree`(2) there is a $\psi\in V$ with $ge-e=g\psi-\psi$ for all $g\in G$. Hence $e-\psi$ is an invariant functional on $\ell^\infty(G)$, and it is not zero, because $(e-\psi)(\mathbf{1})=1$. So $G$ is amenable by {prf:ref}`prop-invariant-functional-amenable`.
:::

The condition that the coefficients are dual modules cannot be left out, except for finite groups.

:::{prf:theorem} Finite groups and bounded cohomology
:label: thm-bounded-cohomology-finite

For a group $G$ the following conditions are equivalent.

- (a) The group $G$ is finite.
- (b) We have $H_b^n(G;V)=0$ for every normed $G$-module $V$ and every $n\ge1$.
- (c) We have $H_b^1(G;V)=0$ for every Banach $G$-module $V$.

:::

:::{prf:proof}
If $G$ is finite, all functions on $G^n$ are bounded, so $H_b^n(G;V)=H^n(G;V)$. This is zero for $n\ge1$ by {prf:ref}`thm-homology-finite-groups`(2). Clearly (b) implies (c).

Assume (c). Let $G$ act on $\ell^1(G)$ by $(gf)(x)=f(g^{-1}x)$, and let $V$ be the closed subspace of all $f\in\ell^1(G)$ with $\sum_{x\in G}f(x)=0$. It is a Banach $G$-module. Let $e\in\ell^1(G)$ be the characteristic function of $\{1\}$. For $g\in G$ let $D(g)=ge-e$. This is an element of $V$ with $\|D(g)\|\le2$, and $D(gh)=g(he-e)+(ge-e)=D(g)+gD(h)$. So $D$ is a bounded crossed homomorphism from $G$ to $V$. By (c) and {prf:ref}`prop-bounded-cohomology-low-degree`(2) there is a $\psi\in V$ such that $f=e-\psi$ is invariant. So $f$ is a constant function in $\ell^1(G)$ with $\sum_{x\in G}f(x)=1$, and $G$ is finite.
:::

% history

Johnson studied the cohomology of the Banach algebra $\ell^1(G)$ with coefficients in Banach modules in a memoir of 1972. For dual modules this is the cohomology of the complex of bounded functions on the powers of $G$. The memoir contains the theorem that a locally compact group is amenable if and only if the first cohomology with coefficients in every dual module vanishes, and it shows that $H_b^2(G;\mathbb{R})\ne0$ for a free group $G$ of rank $2$ (Theorem 2.5 and Proposition 2.8 of {cite}`Johnson1972`). Frigerio attributes the definition of bounded cohomology to Johnson and Trauber (Introduction of {cite}`Frigerio2017`). Bounded cohomology became a subject of its own with the paper of Gromov of 1982, which defines it for topological spaces and relates it to the volume of manifolds {cite:p}`Gromov1982`.

The description of bounded cohomology by resolutions goes back to a paper of Brooks. Ivanov developed it for trivial real coefficients, introduced relatively injective modules and strong resolutions, and proved that the seminorm of the standard resolution is the smallest one (Section 3 of {cite}`Ivanov1987`). The theory was extended by Noskov to more general coefficients (p. 1 of {cite}`Monod2001`) and by Burger and Monod to topological groups (Section 4.5 of {cite}`Frigerio2017`). The book of Monod develops it for topological groups and complex Banach modules {cite:p}`Monod2001`. Frigerio attributes {prf:ref}`thm-bounded-cohomology-quotient` to Bouarich. Monod credits Bouarich with a longer exact sequence, and writes that the injectivity was observed at the very beginnings of bounded cohomology (pp. 157 and 167 of {cite}`Monod2001`). The proof in the book of Frigerio uses homogeneous cocycles (Section 2.7 of {cite}`Frigerio2017`), and the proof given here avoids them. According to the same book, Huber proved that the map in this theorem is isometric. Ivanov proved {prf:ref}`cor-amenable-kernel-bounded-cohomology` for the coefficients $\mathbb{R}$ (Theorem (3.8.4) of {cite}`Ivanov1987`), a case that Monod reports as attributed to Trauber. The version for general dual modules is in the work of Noskov and of Monod (p. 253 of {cite}`Loeh2008`; Remark 8.5.4 of {cite}`Monod2001`).

The page follows Chapters 1–4 of the book of Frigerio {cite:p}`Frigerio2017`. A survey of the subject with many applications is in the lecture of Monod {cite:p}`Monod2006`.
% formalisation-note

The bounded cohomology of groups is not formalised in Mathlib or in Tau Ceti. Tau Ceti defines the bounded cohomology of a normed algebra with coefficients in a bimodule, in the folder `Analysis/Normed/Algebra/HochschildCohomology`, and it contains the theory of amenable Banach algebras, in the folder `Analysis/Normed/Algebra/Amenable`. For the algebra $\ell^1(G)$ this is the setting in which Johnson proved {prf:ref}`thm-bounded-cohomology-amenable`.
