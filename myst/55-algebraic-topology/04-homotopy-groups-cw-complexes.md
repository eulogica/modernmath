(sec-homotopy-groups)=
# Homotopy groups and CW complexes

The homotopy groups of a space classify the continuous maps from spheres to the space up to continuous
deformation. They all vanish if the space can be contracted to a point. For example, a nonempty convex subset of a
topological vector space is contractible, and the circle is not, because a loop that runs once around it cannot
be contracted. CW complexes are spaces that are built from discs of increasing dimensions, and continuous maps on
them are constructed on one disc after the other.

This page contains the following statements.

- {prf:ref}`def-homotopy`: homotopies, null-homotopic maps, and homotopy equivalences.
- {prf:ref}`def-contractible-space`: contractible spaces.
- {prf:ref}`def-homotopy-groups`: homotopy groups and weak homotopy equivalences.
- {prf:ref}`def-n-connected-space`: $n$-connected and weakly contractible spaces.
- {prf:ref}`prop-extension-over-discs`: a space is $n$-connected if and only if the maps from spheres of
  dimension at most $n$ extend over the discs that they bound.
- {prf:ref}`thm-spheres-connected`: the sphere $S^n$ is $(n-1)$-connected.
- {prf:ref}`thm-covering-homotopy`: coverings and homotopy groups.
- {prf:ref}`def-cw-complex`: CW complexes.
- {prf:ref}`prop-cw-basic`: continuous maps, compact subsets, subcomplexes, and products.
- {prf:ref}`thm-cw-homotopy-extension`: homotopies on a subcomplex extend to the complex.
- {prf:ref}`thm-cw-attaching`: cells can be attached to a CW complex, and maps of CW complexes are homotopic to cellular
  maps.
- {prf:ref}`thm-cw-extension`: maps from a subcomplex to a sufficiently connected space extend to the complex.
- {prf:ref}`cor-contractible-cw`: weakly contractible CW complexes are contractible.
- {prf:ref}`thm-unitary-group-strong-contractible`: the unitary group of an infinite-dimensional separable Hilbert space is
  contractible for the strong operator topology.
- {prf:ref}`thm-kuiper`: it is also contractible for the norm topology.

Spaces are not assumed to be Hausdorff unless this is stated. The disc $D^n$ is the set of the $x\in\mathbb{R}^n$ with
$\|x\|\leq1$, and the sphere $S^{n-1}$ is the set of the $x$ with $\|x\|=1$. So $D^0$ is a point and $S^{-1}$ is empty. The
boundary of the cube $[0,1]^n$ is $\partial[0,1]^n$. The spaces $[0,1]^n$ and $D^n$ are homeomorphic by a map that sends
$\partial[0,1]^n$ to $S^{n-1}$, and the product of two discs is homeomorphic to a disc in the same way.

## Homotopies and homotopy groups

:::{prf:definition} Homotopy
:label: def-homotopy

Let $X$ and $Y$ be topological spaces. A *homotopy* from a continuous map $f\colon X\to Y$ to a continuous map
$g\colon X\to Y$ is a continuous map $h\colon X\times[0,1]\to Y$ with $h(x,0)=f(x)$ and $h(x,1)=g(x)$ for every $x\in X$. One
writes $h_t(x)=h(x,t)$. If there is one, $f$ and $g$ are *homotopic*, and this is an equivalence relation. The homotopy is
*relative to* a subset $A\subseteq X$ if $h(a,t)=f(a)$ for all $a\in A$ and $t\in[0,1]$. A map is *null-homotopic* if it is
homotopic to a constant map. The map $f$ is a *homotopy equivalence* if there is a continuous map $f'\colon Y\to X$ such
that $f'\circ f$ and $f\circ f'$ are homotopic to the identity maps.
:::

:::{prf:definition} Contractible space
:label: def-contractible-space

A topological space is *contractible* if it is not empty and its identity map is null-homotopic.
:::

:::{prf:definition} Homotopy groups
:label: def-homotopy-groups

Let $X$ be a topological space and $x\in X$. For $n\geq1$ let $\pi_n(X,x)$ be the set of the continuous maps
$\alpha\colon[0,1]^n\to X$ with $\alpha(s)=x$ for every $s\in\partial[0,1]^n$, where two maps are identified if they are homotopic
relative to $\partial[0,1]^n$. The class of $\alpha\cdot\beta$, where

$$
(\alpha\cdot\beta)(s_1,\dots,s_n)=\begin{cases}\alpha(2s_1,s_2,\dots,s_n)&\text{if }s_1\leq\tfrac12,\\
\beta(2s_1-1,s_2,\dots,s_n)&\text{if }s_1\geq\tfrac12,\end{cases}
$$

depends only on the classes of $\alpha$ and $\beta$, and $\pi_n(X,x)$ is a group for this operation, whose identity is the class of the
constant map. It is abelian if $n\geq2$. The group $\pi_n(X,x)$ is the $n$-th *homotopy group* of $X$, and $\pi_1(X,x)$ is
the *fundamental group*. The set $\pi_0(X)$ is the set of the path components of $X$. A continuous map $f\colon X\to Y$ gives
homomorphisms $f_*\colon\pi_n(X,x)\to\pi_n(Y,f(x))$ and a map $f_*\colon\pi_0(X)\to\pi_0(Y)$. It is a
*weak homotopy equivalence* if all these maps, for $n\geq0$ and $x\in X$, are bijective.
:::

If $X$ is path-connected, the groups $\pi_n(X,x)$ for different points $x$ are isomorphic, and one writes $\pi_n(X)$ when only the
isomorphism class matters.

:::{prf:definition} Connectivity
:label: def-n-connected-space

Let $n\geq0$. A topological space $X$ is *$n$-connected* if it is path-connected and $\pi_k(X,x)$ is trivial for every $x\in X$ and
$1\leq k\leq n$. A $1$-connected space is called *simply connected*. The space $X$ is *weakly contractible* if it is
$n$-connected for every $n$.
:::

:::{prf:proposition} Extension over discs
:label: prop-extension-over-discs

Let $X$ be a nonempty topological space and $n\geq0$.

1. The space $X$ is $n$-connected if and only if for every $k$ with $0\leq k\leq n$ every continuous map $S^k\to X$ has a continuous
   extension $D^{k+1}\to X$.
2. Every contractible space is weakly contractible.
:::

:::{prf:proof}
(i) For $k=0$ the condition says that any two points of $X$ are joined by a path. Let $X$ be $n$-connected, let $1\leq k\leq n$, and let
$f\colon S^k\to X$ be continuous. There is a continuous surjection $q\colon[0,1]^k\to S^k$ that maps $\partial[0,1]^k$ to one point
$s$ and is injective elsewhere. Since $\pi_k(X,f(s))$ is trivial, there is a homotopy relative to $\partial[0,1]^k$ from $f\circ q$ to a
constant map. The map $q\times\mathrm{id}\colon[0,1]^k\times[0,1]\to S^k\times[0,1]$ is a quotient map, since it is a continuous
surjection from a compact space to a Hausdorff space. So the homotopy has the form $f_t\circ q$ for a homotopy $f_t$ from $f$ to a
constant map. The map $S^k\times[0,1]\to D^{k+1}$, $(y,t)\mapsto ty$, is a quotient map as well, and so $F(ty)=f_{1-t}(y)$ defines a
continuous extension $F\colon D^{k+1}\to X$ of $f$.

Conversely, suppose that the maps from spheres extend. Then $X$ is path-connected. Let $1\leq k\leq n$, and let
$\alpha\colon[0,1]^k\to X$ be continuous with $\alpha=x$ on $\partial[0,1]^k$. The map on the boundary of $[0,1]^k\times[0,1]$ that is
$\alpha(s)$ at $(s,0)$ and $x$ at the other points is continuous. Since this boundary is homeomorphic to $S^k$, the map extends to
$[0,1]^k\times[0,1]$. The extension is a homotopy relative to $\partial[0,1]^k$ from $\alpha$ to the constant map.

(ii) Let $h$ be a homotopy from the identity of $X$ to a constant map, and let $f\colon S^k\to X$ be continuous. As before,
$F(ty)=h_{1-t}(f(y))$ defines a continuous extension of $f$ to $D^{k+1}$. So $X$ is $k$-connected for every $k$, by (i).
:::

:::{prf:theorem} Connectivity of spheres
:label: thm-spheres-connected

Let $n\geq1$. The sphere $S^n$ is $(n-1)$-connected.
:::

:::{prf:proof}
Let $0\leq k<n$ and let $f\colon S^k\to S^n\subseteq\mathbb{R}^{n+1}$ be continuous. By {prf:ref}`thm-weierstrass-approximation`(ii)
there is a map $P\colon S^k\to\mathbb{R}^{n+1}$ with polynomial coordinates such that $\|f(x)-P(x)\|<1$ for every $x\in S^k$. Then
$(1-t)f(x)+tP(x)\neq0$ for $t\in[0,1]$, and

$$
(x,t)\mapsto\frac{(1-t)f(x)+tP(x)}{\|(1-t)f(x)+tP(x)\|}
$$

is a homotopy in $S^n$ from $f$ to $g=P/\|P\|$. The map $g$ satisfies a Lipschitz condition $\|g(x)-g(y)\|\leq L\|x-y\|$, because
it is the restriction of a continuously differentiable map on a neighbourhood of $S^k$ and $S^k$ is compact. There is a constant $C$ such that for every
$\varepsilon\in(0,1)$ the sphere $S^k$ is covered by at most $C\varepsilon^{-k}$ sets of diameter at most $\varepsilon$. So $g(S^k)$ is
covered by at most $C\varepsilon^{-k}$ sets of diameter at most $L\varepsilon$. The rotation-invariant probability measure of $S^n$ gives a set
of diameter at most $\delta$ at most the measure $C'\delta^n$, where $C'$ does not depend on the set or on $\delta$. So the measure of $g(S^k)$ is at most
$CC'L^n\varepsilon^{n-k}$, which tends to $0$ with $\varepsilon$, and $g$ is not surjective. Let $z\in S^n\setminus g(S^k)$. The space
$S^n\setminus\{z\}$ is homeomorphic to $\mathbb{R}^n$ by the stereographic projection, so it is contractible, and $g$ is null-homotopic. Hence there is a homotopy
from $f$ to a constant map, and as in the proof of {prf:ref}`prop-extension-over-discs` it gives an extension of $f$ to $D^{k+1}$.
:::

:::{prf:theorem} Coverings
:label: thm-covering-homotopy

Let $p\colon E\to B$ be a covering map, let $e\in E$, and let $b=p(e)$.

1. For every path $\gamma\colon[0,1]\to B$ with $\gamma(0)=b$ there is exactly one path $\tilde\gamma\colon[0,1]\to E$ with
   $\tilde\gamma(0)=e$ and $p\circ\tilde\gamma=\gamma$. If two paths in $B$ that start at $b$ are homotopic relative to $\{0,1\}$, the
   corresponding paths in $E$ have the same end point.
2. The homomorphism $p_*\colon\pi_n(E,e)\to\pi_n(B,b)$ is injective for $n=1$ and bijective for $n\geq2$. If $E$ is path-connected and $p$ is
   the projection onto the orbit space of a free action of a finite group $G$ by homeomorphisms of a Hausdorff space, then $p_*\pi_1(E,e)$ is a normal
   subgroup of $\pi_1(B,b)$, and $\pi_1(B,b)/p_*\pi_1(E,e)$ is isomorphic to $G$.
3. If a finite group $G$ acts freely and by homeomorphisms on a Hausdorff space $E$, the projection $E\to E/G$ is a covering map.
:::

:::{prf:proof}
Part (i) is {prf:ref}`thm-path-lifting`(1) and {prf:ref}`prop-lifts-of-homotopic-maps`(2). The first assertion of part (ii) is
{prf:ref}`thm-covering-fundamental-group`(1) and (2).

Now let $E$ be path-connected, let $p$ be the projection onto the orbit space of a free action of a finite group $G$ by homeomorphisms of $E$, and let
$\pi=\pi_1(B,b)$. The fibre of $p$ over $b$ is the orbit of $e$. So for every $\alpha\in\pi$ there is exactly one element $\varphi(\alpha)$ of $G$ with
$e\cdot\alpha=\varphi(\alpha)e$, where $e\cdot\alpha$ is defined as in {prf:ref}`def-monodromy`. If $\Gamma$ is a lift of a loop with the initial point
$e$ and $g\in G$, then $g\Gamma$ is a lift of the same loop with the initial point $ge$. Therefore $(ge)\cdot\alpha=g(e\cdot\alpha)$ for every
$\alpha\in\pi$, and
$$
e\cdot(\alpha\beta)=(e\cdot\alpha)\cdot\beta=(\varphi(\alpha)e)\cdot\beta=\varphi(\alpha)(e\cdot\beta)=\varphi(\alpha)\varphi(\beta)e\qquad(\alpha,\beta\in\pi)
$$
by {prf:ref}`thm-monodromy-functor`(1). So $\varphi$ is a homomorphism. It is surjective by {prf:ref}`thm-monodromy-functor`(3), because $E$ is path-connected.
Its kernel is the stabiliser of $e$, which is $p_*\pi_1(E,e)$ ({prf:ref}`thm-covering-fundamental-group`(3)). This proves part (ii).

For part (iii) let $x\in E$. The points $gx$ with $g\in G$ are distinct, so they have pairwise disjoint open neighbourhoods $U_g$
({prf:ref}`prop-hausdorff-finite-sets`(1)). The set
$U=\bigcap_{g\in G}g^{-1}U_g$ is an open neighbourhood of $x$ with $gU\subseteq U_g$ for every $g$, so its translates are pairwise disjoint. The
projection $p$ is open, since $p^{-1}(p(V))=\bigcup_ggV$ for every open $V$. So $p(U)$ is open, its inverse image is the disjoint union of
the open sets $gU$, and $p$ maps each of them homeomorphically onto $p(U)$.
:::

## CW complexes

:::{prf:definition} CW complex
:label: def-cw-complex

A *CW complex* is a Hausdorff space $K$ with a partition into subsets, the *cells* of $K$, and with a continuous map
$\Phi_e\colon D^k\to K$ for every cell $e$, its *characteristic map*, where $k\geq0$ is the *dimension* of $e$, such that the
following holds.

1. The map $\Phi_e$ restricts to a homeomorphism from $D^k\setminus S^{k-1}$ onto $e$, and $\Phi_e(S^{k-1})$ is contained in the union of
   finitely many cells of dimension less than $k$.
2. A set $A\subseteq K$ is closed if $\Phi_e^{-1}(A)$ is closed for every cell $e$.

The *$n$-skeleton* $K_n$ of $K$ is the union of the cells of dimension at most $n$. A *subcomplex* of $K$ is a union $L$ of cells such that
$\Phi_e(D^k)\subseteq L$ for every cell $e\subseteq L$. The complex is *finite* if it has finitely many cells, and the *dimension* of $K$ is the
supremum of the dimensions of its cells.
:::

The skeletons are subcomplexes, and $\Phi_e(D^k)$ is the closure of the cell $e$. The sphere $S^n$ is a CW complex with one cell of dimension $0$ and one
cell of dimension $n$. For $n\geq1$ the disc $D^n$ is a CW complex whose cells are those of $S^{n-1}$ and one more cell, of dimension $n$, with the identity as its
characteristic map. So $S^{n-1}$ is a subcomplex of $D^n$. The space $\mathbb{R}^\infty$ of
{prf:ref}`ex-k-omega-spaces` is a CW complex, whose cells are the products of points of $\mathbb{Z}$ and open intervals between adjacent points of
$\mathbb{Z}$, where almost all factors are $\{0\}$.

:::{prf:proposition} Elementary properties of CW complexes
:label: prop-cw-basic

Let $K$ be a CW complex.

1. A map $f$ from $K$ to a topological space is continuous if and only if $f\circ\Phi_e$ is continuous for every cell $e$.
2. Every compact subset of $K$ meets only finitely many cells and is contained in a finite subcomplex.
3. Every subcomplex $L$ of $K$ is closed, and with the subspace topology it is a CW complex with the characteristic maps of its cells.
4. Let $Q$ be a finite CW complex. Then $K\times Q$ is a CW complex, whose cells are the products of a cell $e$ of $K$ and a cell $e'$ of $Q$,
   with the characteristic maps $\Phi_e\times\Phi_{e'}$. A set $A\subseteq K\times Q$ is closed if $A\cap(C\times Q)$ is closed for every finite
   subcomplex $C$ of $K$.
:::

:::{prf:proof}
(i) If all $f\circ\Phi_e$ are continuous and $F$ is closed, then $\Phi_e^{-1}(f^{-1}(F))$ is closed for every $e$, so $f^{-1}(F)$ is closed by
{prf:ref}`def-cw-complex`(ii).

(ii) Let $C\subseteq K$ be compact, and let $D$ be a set that contains exactly one point of $C\cap e$ for every cell $e$ that meets $C$. Let $S\subseteq D$. For
every cell $e$ the set $\Phi_e(D^k)$ is contained in finitely many cells, so it contains only finitely many points of $S$, and $\Phi_e^{-1}(S)$ is closed. So
every subset of $D$ is closed in $K$. Hence $D$ is a discrete closed subset of $C$, and it is finite. This proves the first statement. By induction on
the dimension every cell $e$ is contained in a finite subcomplex, namely in the union of $e$ and of finite subcomplexes that contain the
finitely many cells that $\Phi_e(S^{k-1})$ meets. The second statement follows.

(iii) Let $A\subseteq L$ be a set such that $\Phi_f^{-1}(A)$ is closed for every cell $f\subseteq L$. Then $\Phi_f(\Phi_f^{-1}(A))$ is a compact subset of
$A$. Let $e$ be any cell of $K$, and let $f_1,\dots,f_r$ be the cells of $L$ that $\Phi_e(D^k)$ meets. Then $A\cap\Phi_e(D^k)$ is contained in the union of the
sets $\Phi_{f_i}(\Phi_{f_i}^{-1}(A))$, and $\Phi_e^{-1}(A)$ is the inverse image under $\Phi_e$ of this union. So it is closed. Hence $A$ is closed in $K$. With
$A=L$ we see that $L$ is closed, and in general that $L$ satisfies {prf:ref}`def-cw-complex`(ii).

(iv) The space $K\times Q$ is Hausdorff, and (i) of {prf:ref}`def-cw-complex` holds. Let $A\subseteq K\times Q$ be a set whose
inverse images under all maps $\Phi_e\times\Phi_{e'}$ are closed. Let $e$ be a cell of $K$ of dimension $k$. The inverse image of $A$ in $D^k\times Q$ is the
union, over the finitely many cells $e'$ of $Q$, of the images of the compact sets $(\Phi_e\times\Phi_{e'})^{-1}(A)$ under $\mathrm{id}\times\Phi_{e'}$. So it is
closed. By {prf:ref}`def-cw-complex`(ii) the map from the topological sum of the discs $D^k$, one for each cell $e$, to $K$ that is given by the maps $\Phi_e$ is a
quotient map. Its product with the identity of the compact Hausdorff space $Q$ is a quotient map ({prf:ref}`thm-quotient-map-product`(i)). So $A$ is closed. The last assertion follows, since the
set $\Phi_e(D^k)$ is contained in a finite subcomplex by (ii).
:::

:::{prf:theorem} Homotopy extension
:label: thm-cw-homotopy-extension

Let $L$ be a subcomplex of a CW complex $K$ and $X$ a topological space. Let $f\colon K\to X$ and $h\colon L\times[0,1]\to X$ be continuous
maps with $h(y,0)=f(y)$ for every $y\in L$. Then there is a continuous map $H\colon K\times[0,1]\to X$ with $H(y,0)=f(y)$ for $y\in K$ and $H=h$ on
$L\times[0,1]$. In particular, if two maps $L\to X$ are homotopic and one of them has a continuous extension to $K$, so has the other.
:::

:::{prf:proof}
Let $k\geq0$. There is a continuous map $r\colon D^k\times[0,1]\to(D^k\times\{0\})\cup(S^{k-1}\times[0,1])$ that is the identity on its image, namely the projection
from the point $(0,2)$ of $\mathbb{R}^k\times\mathbb{R}$. We define $H$ on $(L\cup K_k)\times[0,1]$ by induction on $k\geq-1$, where
$K_{-1}=\emptyset$. For $k=-1$ let $H=h$. Let $H$ be defined on $(L\cup K_{k-1})\times[0,1]$, and let $e$ be a cell of dimension $k$ that is not contained in $L$. The maps
$(s,0)\mapsto f(\Phi_e(s))$ on $D^k\times\{0\}$ and $(s,t)\mapsto H(\Phi_e(s),t)$ on $S^{k-1}\times[0,1]$ form a continuous map $u$ on
$(D^k\times\{0\})\cup(S^{k-1}\times[0,1])$ ({prf:ref}`prop-pasting`(ii)). Let $H(\Phi_e(s),t)=u(r(s,t))$ for $s\in D^k$. This defines $H$ on $K\times[0,1]$. It is
continuous by {prf:ref}`prop-cw-basic`(i) and (iv). For the last assertion take $H_1$.
:::

:::{prf:theorem} Attaching cells and cellular maps
:label: thm-cw-attaching

Let $K$ be a CW complex. The following statements are given here without proof.

1. Let $n\geq0$, and let $(\varphi_j)_{j\in J}$ be a family of continuous maps $\varphi_j\colon S^{n-1}\to K_{n-1}$. Let $K'$ be the quotient of the topological
   sum of $K$ and of the discs $D^n_j=D^n$ for $j\in J$, in which every $s\in S^{n-1}\subseteq D^n_j$ is identified with $\varphi_j(s)$. Then $K'$ is a CW complex that
   has $K$ as a subcomplex, and its other cells are the images of the sets $D^n_j\setminus S^{n-1}$, with the maps $D^n_j\to K'$ as characteristic
   maps. If $P_0\subseteq P_1\subseteq\cdots$ are CW complexes such that every one is a subcomplex of the next one, their union is a CW complex with the topology in which a set is closed
   if its intersection with every one of them is closed.
2. Let $f\colon K\to M$ be a continuous map to a CW complex $M$ whose restriction to a subcomplex $L$ of $K$ satisfies $f(L_n)\subseteq M_n$ for every $n$. Then $f$ is homotopic relative to $L$ to a
   *cellular* map, that is, to a continuous map $g$ with $g(K_n)\subseteq M_n$ for every $n$.
:::

:::{prf:theorem} Extension of maps
:label: thm-cw-extension

Let $L$ be a subcomplex of a CW complex $K$, and let $X$ be a topological space. Suppose that $X$ is weakly contractible, or that there is $n\geq0$ such that $X$ is $n$-connected and
every cell of $K$ that is not contained in $L$ has dimension at most $n+1$. Then every continuous map $L\to X$ has a continuous extension $K\to X$.
:::

:::{prf:proof}
We extend the map to $L\cup K_k$ by induction on $k\geq0$. On the cells of dimension $0$ outside $L$ we choose arbitrary values. Suppose that $f$ is defined on
$L\cup K_{k-1}$ with $k\geq1$, and let $e$ be a cell of dimension $k$ that is not contained in $L$. The map $f\circ\Phi_e\colon S^{k-1}\to X$ has a continuous extension $F_e\colon D^k\to X$ by
{prf:ref}`prop-extension-over-discs`. Let $f(\Phi_e(s))=F_e(s)$ for $s\in D^k$. The map on $K$ that is defined in this way is continuous
({prf:ref}`prop-cw-basic`(i)).
:::

:::{prf:corollary} Homotopies of maps on CW complexes
:label: cor-contractible-cw

Let $K$ be a nonempty CW complex.

1. If $n\geq0$, the dimension of $K$ is at most $n$, and $X$ is an $n$-connected space, then any two continuous maps $K\to X$ are homotopic. In particular every continuous map
   $K\to X$ is null-homotopic. The same holds for every $K$ if $X$ is weakly contractible.
2. If $K$ is weakly contractible, it is contractible.
:::

:::{prf:proof}
(i) The space $K\times[0,1]$ is a CW complex, where $[0,1]$ has the cells $\{0\}$, $\{1\}$, and $(0,1)$ ({prf:ref}`prop-cw-basic`(iv)). The cells outside the
subcomplex $K\times\{0,1\}$ have dimension at most $n+1$. So the map on $K\times\{0,1\}$ that is given by two maps $K\to X$ extends to $K\times[0,1]$ by
{prf:ref}`thm-cw-extension`.

(ii) Apply (i) to the identity of $K$ and a constant map.
:::

## Unitary groups of Hilbert spaces

:::{prf:theorem} Strong operator topology
:label: thm-unitary-group-strong-contractible

Let $H$ be an infinite-dimensional separable Hilbert space. The group $U(H)$ of its unitary operators is contractible for the strong operator topology.
:::

:::{prf:proof}
We may assume that $H=L^2([0,1])$. For $0<t\leq1$ let $P_t$ be the projection of $H$ onto the subspace of the functions that vanish outside $[0,t]$, and let
$V_t\colon H\to H$ be the isometry with $(V_tf)(x)=t^{-1/2}f(x/t)$ for $x\leq t$ and $(V_tf)(x)=0$ for $x>t$, whose image is $P_tH$. For $u\in U(H)$ let

$$
h(u,t)=V_tuV_t^*+(1-P_t)\quad(0<t\leq1),\qquad h(u,0)=1 .
$$

The operator $h(u,t)$ is unitary, since it is the direct sum of a unitary operator on $P_tH$ and the identity of the orthogonal complement. We have $V_1=1$, so $h(u,1)=u$. The functions
$t\mapsto V_tf$, $t\mapsto V_t^*f$, and $t\mapsto P_tf$ on $(0,1]$ are continuous for every $f\in H$. For the first two this is clear if $f$ is continuous with compact support in $(0,1)$, where
$(V_t^*f)(x)=t^{1/2}f(tx)$, and the general case follows because such functions are dense and the operators have norm at most $1$. The multiplication of operators is continuous for the strong
operator topology on sets of operators of norm at most $1$. So $h$ is continuous on $U(H)\times(0,1]$. For $f\in H$, $u\in U(H)$, and $0<t\leq1$ we have
$V_t^*f=V_t^*P_tf$, and so

$$
\|h(u,t)f-f\|=\|V_tuV_t^*P_tf-P_tf\|\leq2\|P_tf\| .
$$

This tends to $0$ with $t$, uniformly in $u$. So $h$ is continuous at the points $(u,0)$, and it is a homotopy from a constant map to the identity of $U(H)$.
:::

:::{prf:theorem} Norm topology
:label: thm-kuiper

Let $H$ be an infinite-dimensional separable real or complex Hilbert space. The group of its isometric linear bijections is contractible for the topology of the operator norm. The theorem is given
here without proof.
:::

% history

Poincaré introduced the fundamental group in 1895 {cite:p}`Poincare1895`. Whitehead introduced CW complexes in 1949, for the study of the homotopy types of
spaces {cite:p}`Whitehead1949`.

Dixmier and Douady proved in 1963 that the unitary group of a separable Hilbert space is contractible for the strong operator topology, in their study of continuous fields of Hilbert spaces
{cite:p}`DixmierDouady1963`. Kuiper proved the same for the norm topology in 1965 {cite:p}`Kuiper1965`.

The text follows the book of tom Dieck {cite:p}`tomDieck2008`. The proof given here for the connectivity of spheres uses approximation by polynomials.
