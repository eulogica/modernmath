(sec-loop-spaces)=
# Loop spaces and higher homotopy groups

The loops at a point $x$ of a topological space $X$ are the points of a space $\Omega(X,x)$, the loop space, and the path components of this space are the elements of the fundamental group. The construction can be repeated. The $n$-fold loop space $\Omega^n(X,x)$ consists of the continuous maps from the cube $[0,1]^n$ to $X$ that send the boundary of the cube to $x$, and its path components are the elements of the homotopy group $\pi_n(X,x)$. So the homotopy groups of $X$ are the fundamental groups of the iterated loop spaces of $X$.

{prf:ref}`prop-loop-space-maps` describes the continuous maps into loop spaces and the operations on loops. The $m$-fold loop space of the $n$-fold loop space is the $(m+n)$-fold loop space ({prf:ref}`thm-iterated-loop-spaces`). {prf:ref}`prop-homotopy-classes-loop-spaces` translates homotopies into paths. Two multiplications on a set that have units and are compatible with each other agree and are commutative ({prf:ref}`thm-eckmann-hilton`). This gives the main result on the page, {prf:ref}`thm-homotopy-group-structure`: the product of $\pi_n(X,x)$ can be defined with any of the $n$ coordinates of the cube, and it is commutative if $n\ge2$. {prf:ref}`prop-homotopy-groups-functorial` treats induced homomorphisms and products. The multiplication of a loop space is studied further on [](#sec-h-spaces).

The homotopy groups are defined in {prf:ref}`def-homotopy-groups`, and concatenations $\gamma\cdot\delta$, reversed paths $\overline{\gamma}$, and constant paths $c_x$ are used as on [](#sec-fundamental-groupoid). For $n\ge0$ let $\partial[0,1]^n$ be the set of the points of $[0,1]^n$ that have at least one coordinate equal to $0$ or $1$. The cube $[0,1]^0$ is a point, and its boundary is empty. The cubes $[0,1]^n$ are compact Hausdorff spaces, so they are locally compact.

## Spaces of loops

:::{prf:definition} Loop space
:label: def-loop-space

Let $X$ be a topological space, $x\in X$, and $n\ge0$. An *$n$-dimensional loop* at $x$ is a continuous map $\alpha\colon[0,1]^n\to X$ with $\alpha(s)=x$ for every $s\in\partial[0,1]^n$. The *$n$-fold loop space* $\Omega^n(X,x)$ is the set of the $n$-dimensional loops at $x$ with the topology that is induced by the compact-open topology on the set of all continuous maps $[0,1]^n\to X$. Its base point is the map $c_x$ with the constant value $x$. The space $\Omega(X,x)=\Omega^1(X,x)$ is the *loop space* of $X$ at $x$. Its points are the loops at $x$.

Let $n\ge1$ and $1\le i\le n$. For $n$-dimensional loops $\alpha$ and $\beta$ at $x$ let
$$
(\alpha\cdot_i\beta)(s_1,\dots,s_n)=\begin{cases}\alpha(s_1,\dots,s_{i-1},2s_i,s_{i+1},\dots,s_n)&\text{if }s_i\le\tfrac12,\\
\beta(s_1,\dots,s_{i-1},2s_i-1,s_{i+1},\dots,s_n)&\text{if }s_i\ge\tfrac12,\end{cases}
$$
and let $\overline{\alpha}^{\,i}(s_1,\dots,s_n)=\alpha(s_1,\dots,s_{i-1},1-s_i,s_{i+1},\dots,s_n)$. For $s_i=\frac12$ both cases of the formula for $\alpha\cdot_i\beta$ give $x$. So $\alpha\cdot_i\beta$ is well defined, it is continuous by {prf:ref}`prop-pasting`, and $\alpha\cdot_i\beta$ and $\overline{\alpha}^{\,i}$ are $n$-dimensional loops at $x$. For $n=1$ they are the concatenation $\alpha\cdot\beta$ and the reversed loop $\overline{\alpha}$.
:::

The map that sends $\alpha$ to its value at the only point of $[0,1]^0$ is a homeomorphism of $\Omega^0(X,x)$ onto $X$, by part (1) of the next proposition. It sends $c_x$ to $x$.

:::{prf:proposition} Maps and operations on loop spaces
:label: prop-loop-space-maps

Let $X$ be a topological space, $x\in X$, and $n\ge0$.

1. Let $T$ be a topological space. A map $g\colon T\to\Omega^n(X,x)$ is continuous if and only if the map $T\times[0,1]^n\to X$, $(t,s)\mapsto g(t)(s)$, is continuous. In particular the evaluation map $\Omega^n(X,x)\times[0,1]^n\to X$, $(\alpha,s)\mapsto\alpha(s)$, is continuous.
1. If $f\colon X\to Y$ is a continuous map, then $\alpha\mapsto f\circ\alpha$ is a continuous map from $\Omega^n(X,x)$ to $\Omega^n(Y,f(x))$. If $m\ge0$ and $\varphi\colon[0,1]^m\to[0,1]^n$ is a continuous map with $\varphi(\partial[0,1]^m)\subseteq\partial[0,1]^n$, then $\alpha\mapsto\alpha\circ\varphi$ is a continuous map from $\Omega^n(X,x)$ to $\Omega^m(X,x)$.
1. For $n\ge1$ and $1\le i\le n$ the maps $(\alpha,\beta)\mapsto\alpha\cdot_i\beta$ and $\alpha\mapsto\overline{\alpha}^{\,i}$ are continuous.
1. Let $X=\prod_{j\in J}X_j$ be a product of topological spaces with projections $\mathrm{pr}_j$, and let $x=(x_j)_{j\in J}$. The map $\alpha\mapsto(\mathrm{pr}_j\circ\alpha)_{j\in J}$ is a homeomorphism of $\Omega^n(X,x)$ onto $\prod_{j\in J}\Omega^n(X_j,x_j)$.
1. Let $i\ne j$ be numbers between $1$ and $n$. For all $\alpha,\beta,\gamma,\delta\in\Omega^n(X,x)$ we have
   $$
   (\alpha\cdot_i\beta)\cdot_j(\gamma\cdot_i\delta)=(\alpha\cdot_j\gamma)\cdot_i(\beta\cdot_j\delta).
   $$
1. Let $1$ be the base point of the circle $S^1=\{z\in\mathbb{C}:|z|=1\}$, and let $q\colon[0,1]\to S^1$ be the map $s\mapsto e^{2\pi is}$. The map $\alpha\mapsto\alpha\circ q$ is a homeomorphism of the space $\operatorname{Map}_*(S^1,X)$ of the pointed maps from $S^1$ to $(X,x)$ onto $\Omega(X,x)$. So the loop space of {prf:ref}`def-loop-space` is that of {prf:ref}`def-pointed-mapping-space`.

:::

:::{prf:proof}
(1) The map $g$ is continuous if and only if it is continuous as a map into the space of all continuous maps $[0,1]^n\to X$ with the compact-open topology ({prf:ref}`prop-subspace-maps`(1)). The cube is a compact Hausdorff space ({prf:ref}`thm-heine-borel`(3)), so it is locally compact ({prf:ref}`prop-locally-compact-r1`), and the first assertion is {prf:ref}`thm-compact-open-curry`(2). The second is the case in which $g$ is the identity map.

(2) By (1) it suffices that the maps $(\alpha,s)\mapsto f(\alpha(s))$ and $(\alpha,s)\mapsto\alpha(\varphi(s))$ are continuous. They are composites of continuous maps, since the evaluation map is continuous ({prf:ref}`prop-continuous-composition` and {prf:ref}`prop-product-continuity`).

(3) The map $(\alpha,\beta,s)\mapsto(\alpha\cdot_i\beta)(s)$ is continuous on the closed sets that are defined by $s_i\le\frac12$ and by $s_i\ge\frac12$, because the evaluation map is continuous. So it is continuous ({prf:ref}`prop-pasting`), and (1) applies. The second assertion is a case of (2).

(4) The map is continuous by (2) and {prf:ref}`prop-product-continuity`. It is bijective, since the continuous maps $[0,1]^n\to X$ are the maps $s\mapsto(\alpha_j(s))_{j\in J}$ with continuous $\alpha_j\colon[0,1]^n\to X_j$. The inverse map is continuous by (1), because the map $((\alpha_j)_{j\in J},s)\mapsto(\alpha_j(s))_{j\in J}$ has continuous components.

(5) Both sides are given by $\alpha$ where $s_i\le\frac12$ and $s_j\le\frac12$, by $\beta$ where $s_i\ge\frac12$ and $s_j\le\frac12$, by $\gamma$ where $s_i\le\frac12$ and $s_j\ge\frac12$, and by $\delta$ where $s_i\ge\frac12$ and $s_j\ge\frac12$, in each case with the coordinates $s_i$ and $s_j$ replaced by $2s_i$ or $2s_i-1$ and by $2s_j$ or $2s_j-1$.

(6) The map $q$ is a continuous map of a compact space onto a Hausdorff space, so it is a quotient map, and the sets $q^{-1}(K)$ with $K\subseteq S^1$ compact are compact ({prf:ref}`thm-compact-to-hausdorff`(1) and (2)). The topologies of both spaces are induced by compact-open topologies ({prf:ref}`def-compact-open-topology`). Different points of $[0,1]$ have the same image only if they are $0$ and $1$. So the loops at $x$ are the maps $\alpha\circ q$ with $\alpha\in\operatorname{Map}_*(S^1,X)$ ({prf:ref}`prop-quotient-universal`), and $\alpha\mapsto\alpha\circ q$ is a bijection. Let $U\subseteq X$ be open. If $K\subseteq[0,1]$ is compact, then $q(K)$ is compact ({prf:ref}`prop-compact-sets`(3)), and $(\alpha\circ q)(K)\subseteq U$ if and only if $\alpha(q(K))\subseteq U$. If $K\subseteq S^1$ is compact, then $\alpha(K)\subseteq U$ if and only if $(\alpha\circ q)(q^{-1}(K))\subseteq U$. The sets of maps that are defined by such conditions generate the two topologies, so the bijection and its inverse are continuous.
:::

:::{prf:theorem} Iterated loop spaces
:label: thm-iterated-loop-spaces

Let $X$ be a topological space and $x\in X$.

1. Let $m,n\ge0$. For $\alpha\in\Omega^m(\Omega^n(X,x),c_x)$ let
   $$
   \widehat{\alpha}(s_1,\dots,s_{m+n})=\alpha(s_1,\dots,s_m)(s_{m+1},\dots,s_{m+n}).
   $$
   The map $\alpha\mapsto\widehat{\alpha}$ is a homeomorphism of $\Omega^m(\Omega^n(X,x),c_x)$ onto $\Omega^{m+n}(X,x)$. For $m\ge1$ and $1\le i\le m$ it sends $\alpha\cdot_i\beta$ to $\widehat{\alpha}\cdot_i\widehat{\beta}$ and $\overline{\alpha}^{\,i}$ to the loop $\overline{\widehat{\alpha}}^{\,i}$.
1. Let $n\ge1$ and $1\le i\le n$. For $\alpha\in\Omega^n(X,x)$ and $t\in[0,1]$ let
   $$
   \alpha^{(i)}(t)(s_1,\dots,s_{n-1})=\alpha(s_1,\dots,s_{i-1},t,s_i,\dots,s_{n-1}).
   $$
   The map $\alpha\mapsto\alpha^{(i)}$ is a homeomorphism of $\Omega^n(X,x)$ onto $\Omega(\Omega^{n-1}(X,x),c_x)$. It sends $\alpha\cdot_i\beta$ to $\alpha^{(i)}\cdot\beta^{(i)}$ and $\overline{\alpha}^{\,i}$ to the reversed loop of $\alpha^{(i)}$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-loop-space-maps`(1) the continuous maps $\alpha\colon[0,1]^m\to\Omega^n(X,x)$ correspond to the continuous maps $\beta\colon[0,1]^m\times[0,1]^n\to X$ with $\beta(s,s')=x$ for $s'\in\partial[0,1]^n$. The map $\alpha$ belongs to $\Omega^m(\Omega^n(X,x),c_x)$ if and only if moreover $\beta(s,s')=x$ for $s\in\partial[0,1]^m$. A point $(s,s')$ belongs to $\partial[0,1]^{m+n}$ if and only if $s\in\partial[0,1]^m$ or $s'\in\partial[0,1]^n$. So $\alpha\mapsto\widehat{\alpha}$ is a bijection onto $\Omega^{m+n}(X,x)$. It is continuous by {prf:ref}`prop-loop-space-maps`(1), because $(\alpha,s,s')\mapsto\alpha(s)(s')$ is a composite of evaluation maps. For the inverse map, apply {prf:ref}`prop-loop-space-maps`(1) twice: it suffices that $(\beta,s,s')\mapsto\beta(s,s')$ is continuous on $\Omega^{m+n}(X,x)\times[0,1]^m\times[0,1]^n$, and this is the evaluation map. The last assertion is clear from the definitions, since the first $m$ coordinates of $\widehat{\alpha}$ are those of $\alpha$.

(2) For $i=1$ this is the inverse of the homeomorphism in (1) for $1$ and $n-1$ in place of $m$ and $n$. In general let $\varphi$ be the homeomorphism of $[0,1]^n$ onto itself with $\varphi(t,s_1,\dots,s_{n-1})=(s_1,\dots,s_{i-1},t,s_i,\dots,s_{n-1})$. It maps the boundary onto itself, so $\alpha\mapsto\alpha\circ\varphi$ is a homeomorphism of $\Omega^n(X,x)$ onto itself by {prf:ref}`prop-loop-space-maps`(2), applied to $\varphi$ and to $\varphi^{-1}$. We have $\alpha^{(i)}=(\alpha\circ\varphi)^{(1)}$, $(\alpha\cdot_i\beta)\circ\varphi=(\alpha\circ\varphi)\cdot_1(\beta\circ\varphi)$, and the corresponding formula for the reversed loops, so the assertion follows from the case $i=1$.
:::

:::{prf:proposition} Homotopy classes and path components
:label: prop-homotopy-classes-loop-spaces

Let $X$ be a topological space, $x\in X$, and $n\ge0$.

1. Two $n$-dimensional loops at $x$ are homotopic relative to $\partial[0,1]^n$ if and only if they belong to the same path component of $\Omega^n(X,x)$. So for $n\ge1$ the elements of $\pi_n(X,x)$ are the path components of $\Omega^n(X,x)$.
1. Let $n\ge1$ and $1\le i\le n$, and let $\alpha^{(i)}$ be the loop of {prf:ref}`thm-iterated-loop-spaces`(2). Two $n$-dimensional loops $\alpha$ and $\beta$ at $x$ are homotopic relative to $\partial[0,1]^n$ if and only if $\alpha^{(i)}$ and $\beta^{(i)}$ are homotopic loops in $\Omega^{n-1}(X,x)$. So $[\alpha]\mapsto[\alpha^{(i)}]$ is a bijection of $\pi_n(X,x)$ onto $\pi_1(\Omega^{n-1}(X,x),c_x)$.
1. Let $m\ge1$, and let $\widehat{\alpha}$ be the loop of {prf:ref}`thm-iterated-loop-spaces`(1). The map $[\alpha]\mapsto[\widehat{\alpha}]$ is a bijection of $\pi_m(\Omega^n(X,x),c_x)$ onto $\pi_{m+n}(X,x)$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-loop-space-maps`(1), and after an exchange of the two factors, the paths from $\alpha$ to $\beta$ in $\Omega^n(X,x)$ correspond to the continuous maps $h\colon[0,1]^n\times[0,1]\to X$ with $h_0=\alpha$, $h_1=\beta$, and $h(s,t)=x$ for $s\in\partial[0,1]^n$ and $t\in[0,1]$. These are the homotopies relative to $\partial[0,1]^n$ from $\alpha$ to $\beta$.

(2) and (3) A homeomorphism maps path components onto path components ({prf:ref}`prop-path-components`(3)). So the assertions follow from {prf:ref}`thm-iterated-loop-spaces` and from (1), applied to $X$ and to the spaces $\Omega^{n-1}(X,x)$ and $\Omega^n(X,x)$ in place of $X$.
:::

## The group structure

:::{prf:theorem} Eckmann–Hilton theorem
:label: thm-eckmann-hilton

Let $M$ be a set with two operations $\bullet$ and $*$. Suppose that $\bullet$ has a two-sided unit $e$, that $*$ has a two-sided unit $e'$, and that
$$
(a\bullet b)*(c\bullet d)=(a*c)\bullet(b*d)
$$
for all $a,b,c,d\in M$. Then $e=e'$, the two operations are equal, and they are associative and commutative. In particular, if $M$ is a group for one of the operations, $M$ is an abelian group.
:::

:::{prf:proof}
For $a=d=e'$ and $b=c=e$ the assumption says that $e'*e'=e\bullet e$, so $e'=e$. For $b=c=e$ it says that $a*d=a\bullet d$. So the two operations are equal. For $a=d=e$ it says that $b*c=c\bullet b$, so the operation is commutative. For $c=e$ it says that $(a\bullet b)*d=a\bullet(b*d)$, so it is associative.
:::

:::{prf:theorem} Group structure on the homotopy groups
:label: thm-homotopy-group-structure

Let $X$ be a topological space, $x\in X$, and $n\ge1$.

1. Let $1\le i\le n$. The class of $\alpha\cdot_i\beta$ in $\pi_n(X,x)$ depends only on the classes of $\alpha$ and $\beta$. The set $\pi_n(X,x)$ is a group with the product $[\alpha][\beta]=[\alpha\cdot_i\beta]$. Its identity element is $[c_x]$, and the inverse of $[\alpha]$ is $[\overline{\alpha}^{\,i}]$.
1. The group structure in (1) does not depend on $i$. So it is the one of {prf:ref}`def-homotopy-groups`, where $i=1$.
1. If $n\ge2$, the group $\pi_n(X,x)$ is abelian.
1. Let $\alpha^{(i)}$ and $\widehat{\alpha}$ be as in {prf:ref}`thm-iterated-loop-spaces`. For $1\le i\le n$ the map $[\alpha]\mapsto[\alpha^{(i)}]$ is an isomorphism of $\pi_n(X,x)$ onto $\pi_1(\Omega^{n-1}(X,x),c_x)$. For $m\ge1$ the map $[\alpha]\mapsto[\widehat{\alpha}]$ is an isomorphism of $\pi_m(\Omega^n(X,x),c_x)$ onto $\pi_{m+n}(X,x)$.

:::

:::{prf:proof}
(1) The classes of the loops at a point of a space form a group for the concatenation, with the class of the constant loop as identity element and with the classes of the reversed loops as inverses ({prf:ref}`prop-path-homotopy-operations`(2) and {prf:ref}`prop-path-homotopy-laws`). Apply this to the space $\Omega^{n-1}(X,x)$ and the point $c_x$, and use the bijection $[\alpha]\mapsto[\alpha^{(i)}]$ of {prf:ref}`prop-homotopy-classes-loop-spaces`(2). By {prf:ref}`thm-iterated-loop-spaces`(2) it carries $\alpha\cdot_i\beta$, $c_x$, and $\overline{\alpha}^{\,i}$ to the concatenation, the constant loop, and the reversed loop.

(2) and (3) For $n=1$ there is only one $i$. Let $n\ge2$ and let $i\ne j$ be two of the numbers $1,\dots,n$. By (1) the class of $c_x$ is a two-sided unit for the two products on $\pi_n(X,x)$ that are defined with $i$ and with $j$, and by {prf:ref}`prop-loop-space-maps`(5) these products satisfy the assumption of {prf:ref}`thm-eckmann-hilton`. Hence they are equal and commutative. Two groups with the same product have the same identity element and the same inverses.

(4) The first map is an isomorphism by the proof of (1), and by (2) the product of $\pi_n(X,x)$ does not depend on $i$. The second map is bijective by {prf:ref}`prop-homotopy-classes-loop-spaces`(3), and it is a homomorphism because $\widehat{\alpha\cdot_1\beta}=\widehat{\alpha}\cdot_1\widehat{\beta}$ ({prf:ref}`thm-iterated-loop-spaces`(1)).
:::

For $n=1$ parts (2) and (3) of the following proposition are contained in {prf:ref}`thm-fundamental-group-homotopy` and {prf:ref}`prop-fundamental-group-products`.

:::{prf:proposition} Induced homomorphisms and products
:label: prop-homotopy-groups-functorial

Let $X$, $Y$, and $Z$ be topological spaces, $x\in X$, and $n\ge1$.

1. If $f\colon X\to Y$ is continuous, the map $f_*\colon\pi_n(X,x)\to\pi_n(Y,f(x))$, $[\alpha]\mapsto[f\circ\alpha]$, is a well-defined homomorphism; here $\alpha$ is an $n$-dimensional loop at $x$ ({prf:ref}`def-loop-space`). We have $(\mathrm{id}_X)_*=\mathrm{id}$ and $(g\circ f)_*=g_*\circ f_*$ for every continuous map $g\colon Y\to Z$.
1. If $f,g\colon X\to Y$ are homotopic relative to $\{x\}$, then $f_*=g_*$ on $\pi_n(X,x)$. In particular $\pi_n(X,x)$ is trivial if the identity map of $X$ is homotopic relative to $\{x\}$ to the constant map with value $x$.
1. Let $X=\prod_{j\in J}X_j$ be a product of topological spaces with projections $\mathrm{pr}_j$, and let $x=(x_j)_{j\in J}$. The homomorphisms $(\mathrm{pr}_j)_*$ are the components of an isomorphism of $\pi_n(X,x)$ onto $\prod_{j\in J}\pi_n(X_j,x_j)$.

:::

:::{prf:proof}
(1) If $\alpha$ and $\beta$ are homotopic relative to $\partial[0,1]^n$, then so are $f\circ\alpha$ and $f\circ\beta$ ({prf:ref}`prop-homotopy-operations`(2)). Moreover $f\circ(\alpha\cdot_1\beta)=(f\circ\alpha)\cdot_1(f\circ\beta)$. The other assertions are clear.

(2) An $n$-dimensional loop $\alpha$ at $x$ maps $\partial[0,1]^n$ into $\{x\}$. So $f\circ\alpha$ and $g\circ\alpha$ are homotopic relative to $\partial[0,1]^n$ by {prf:ref}`prop-homotopy-operations`(2). If $f$ is the identity map and $g$ is the constant map with value $x$, we get $[\alpha]=[c_x]$.

(3) By (1) the map is a homomorphism. The $n$-dimensional loops at $x$ in $X$ are the maps $s\mapsto(\alpha_j(s))_{j\in J}$, where $\alpha_j$ is an $n$-dimensional loop at $x_j$ in $X_j$ for every $j$ ({prf:ref}`prop-product-continuity`). So the map is surjective. It is injective by {prf:ref}`prop-homotopy-operations`(3): two such maps are homotopic relative to $\partial[0,1]^n$ if their components are.
:::

% history

The higher homotopy groups were defined twice. In a note for the International Congress of
Mathematicians in Zürich in 1932, \v{C}ech considers a point $a$ of a topological space $R$ and,
for a natural number $p$, the $p$-dimensional singular spheres in $R$ that contain $a$, that is,
the continuous images of an ordinary $p$-dimensional sphere. Two of them are considered as equal
if they can be deformed into each other in $R$ by a homotopy that keeps $a$ fixed. He states that
a multiplication can be defined that makes the set of these classes a group, and that this group
is Poincaré's group of paths for $p=1$ (p. 203 of {cite}`Cech1932b`).

Hurewicz gave a definition of a different form in 1935, in the first of his notes on the topology
of deformations. For a connected and locally contractible space $Y$ he takes the space of the
continuous maps from the $(n-1)$-dimensional sphere to $Y$ that send a given point to a given
point, and defines the $n$-th homotopy group of $Y$ as the fundamental group of this space. He
states that it does not depend on the choices, that the first homotopy group is the fundamental
group of $Y$, and that the $n$-th homotopy group is abelian for $n\ge2$ (Section 2 of
{cite}`Hurewicz1935`). This is the point of view of {prf:ref}`thm-homotopy-group-structure`(4). In
his second note he remarks that an equivalent definition had been given by \v{C}ech in 1932, and
that he learned from \v{C}ech that Dehn had known the homotopy groups even earlier but had not
mentioned them in print (p. 521 of {cite}`Hurewicz1935b`).

In the book of Hu, from 1959, the homotopy groups are defined with maps of cubes, and the $n$-th
homotopy group is identified with the fundamental group of the space of $(n-1)$-dimensional loops,
as in Hurewicz's definition. The commutativity is deduced from the fact that this space is an
H-space (Chapter IV, Section 2 of {cite}`Hu1959`). Spanier shows in 1966 that the loop space is a
functor of pointed spaces that preserves homotopies (Chapter 1, Section 5, Theorem 8 of
{cite}`Spanier1966`), and defines the homotopy groups as groups of homotopy classes of maps from
suspensions (Chapter 1, Section 6 of {cite}`Spanier1966`). Eckmann and Hilton studied
multiplications on the objects of a category in 1962 and proved that an operation that comes from
the source of a set of morphisms and one that comes from the target agree and are commutative
(Theorem 4.17 of {cite}`EckmannHilton1962`). {prf:ref}`thm-eckmann-hilton` contains the algebraic
core of the argument, in the form that it has in tom Dieck's book (Proposition 4.3.1 of
{cite}`tomDieck2008`), from which the text also takes the notation $\Omega^n$ (Section 6.1 of
{cite}`tomDieck2008`). Hatcher proves the commutativity with a picture, in which two cubes are
moved past each other (Section 4.1 of {cite}`Hatcher2002`), and remarks that the $n$-fold loop
space is the space of the maps of the $n$-dimensional cube that send the boundary to the base
point (Section 4.3, p. 396 of {cite}`Hatcher2002`).

% formalisation-note

The statements are formalised in Mathlib, in the file `Topology/Homotopy/HomotopyGroup.lean`, by Roberto Alvarez, and, for {prf:ref}`thm-eckmann-hilton`, in `GroupTheory/EckmannHilton.lean`, by Johan Commelin, Kenny Lau, and Robert Y. Lewis. There the coordinates of a cube are indexed by an arbitrary set, and the product of the homotopy groups has the opposite order. Of {prf:ref}`prop-loop-space-maps` the files contain the continuity of the evaluation map, a special case of (2), and (5). The files do not contain the compatibility with the operations in {prf:ref}`thm-iterated-loop-spaces`(1), {prf:ref}`prop-homotopy-classes-loop-spaces`(1) for $n\ge1$ and (3), the second isomorphism in {prf:ref}`thm-homotopy-group-structure`(4), or {prf:ref}`prop-homotopy-groups-functorial`. The criterion for the continuity of maps into a loop space and the continuity of the concatenation and of the reversal of loops, for $n=1$, are in `Topology/Path.lean`, by Patrick Massot, and the homomorphism $f_*$ for $n=1$ is in `AlgebraicTopology/FundamentalGroupoid/FundamentalGroup.lean`, by Mark Lavrentyev.
