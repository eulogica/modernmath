(sec-topological-groupoids)=
# Topological groupoids and their cohomology

A groupoid records symmetries that are defined only between specified points:
group actions, equivalence relations, and local symmetries all give groupoids,
and topological groupoids serve as geometric models of many operator algebras.
The first cohomology of a groupoid measures the obstruction to writing a
function on its arrows, additive along composition, as the difference of a
potential evaluated at the two ends of each arrow. For the groupoid of a single
homeomorphism this is the classical cohomological equation of topological
dynamics, which the Gottschalk–Hedlund theorem solves for bounded data
over a minimal system; the theorem extends to minimal groupoids.
This section collects these notions; the cohomological length of
[](#sec-cohomological-length-groupoids) measures how the coboundaries
sit inside the space of cocycles.

:::{prf:definition} Groupoids
:label: def-groupoid

A *groupoid* is a small category in which every morphism is an
isomorphism ({prf:ref}`def-special-morphisms`). Concretely, it is a set
$G$, whose elements are the *arrows*, with a subset
$G^{(2)}\subseteq G\times G$ of *composable pairs*, a product
$(\gamma,\delta)\mapsto\gamma\delta$ on $G^{(2)}$, and an inverse
$\gamma\mapsto\gamma^{-1}$ on $G$ that satisfy the associativity and inverse
laws. The *range* and *source* of $\gamma$ are
$r(\gamma)=\gamma\gamma^{-1}$ and $s(\gamma)=\gamma^{-1}\gamma$; they lie in the
set $G^{(0)}$ of *units*, and $(\gamma,\delta)$ is composable exactly when
$s(\gamma)=r(\delta)$. For a unit $x$, the *isotropy group* at $x$ is
$\{\gamma\in G:r(\gamma)=s(\gamma)=x\}$, and the *orbit* of $x$ is
$r(s^{-1}(x))$. The groupoid is *principal* if $(r,s)\colon G\to
G^{(0)}\times G^{(0)}$ is injective, that is, if every isotropy group is
trivial, and *transitive* if $(r,s)$ is onto. Elsewhere the source map is also denoted by
$d$.
:::

:::{prf:example} Basic groupoids
:label: ex-groupoids

A group is a groupoid with a single unit, and a set is a groupoid in which every
arrow is a unit. If a group $H$ acts on a set $X$ on the left, the
*transformation groupoid* $X\rtimes H$ has arrows $(x,h)$ from $x$ to $hx$,
composition $(hx,k)(x,h)=(x,kh)$, and unit space $X$; its orbits are the orbits of
the action, and it is principal exactly when the action is free. Elsewhere right actions are used. The
graph $R\subseteq X\times X$ of an equivalence relation is a principal groupoid
with $(x,y)(y,z)=(x,z)$ and $(x,y)^{-1}=(y,x)$, whose units form the diagonal,
identified with $X$; conversely $(r,s)$ identifies every principal groupoid with
the graph of an equivalence relation on its units.
:::

:::{prf:definition} Topological and étale groupoids
:label: def-topological-groupoid

A *topological groupoid* is a groupoid $G$ with a topology for which the
inverse is continuous on $G$ and the product is continuous on $G^{(2)}$, with the
topology induced from $G\times G$; then the inverse is a homeomorphism, $r$ and
$s$ are continuous, and $G^{(0)}$ carries the subspace topology. Since inversion exchanges $r$ and
$s$, the range map is open exactly when the source map is. A topological
groupoid is *locally compact Polish* if its topology is locally compact and
Polish. It is *étale* if its range map, equivalently its source map, is a
local homeomorphism; then both maps are open.
Elsewhere a locally compact groupoid is called *$r$-discrete* if its unit space
is open; with a Haar system its range and source maps are then local
homeomorphisms.
A topological groupoid is *minimal* if $\varnothing$ and $G^{(0)}$ are the
only open subsets of $G^{(0)}$ that are unions of orbits. An étale groupoid is *effective* if the
interior of $\{\gamma\in G:r(\gamma)=s(\gamma)\}$ is $G^{(0)}$, and
*topologically principal* if the units with trivial isotropy group are
dense in $G^{(0)}$.
:::

:::{prf:proposition}
:label: prop-effective-topologically-principal

Let $G$ be an étale groupoid. If $G$ is Hausdorff and topologically principal,
then it is effective. If $G$ is second countable and effective and $G^{(0)}$ is a
Baire space, then $G$ is topologically principal.
:::

:::{prf:definition} Continuous cohomology
:label: def-groupoid-cohomology

Let $G$ be a topological groupoid and $M$ a topological abelian group. For
$n\geq1$ let $G^{(n)}$ be the space of composable $n$-tuples
$(\gamma_1,\ldots,\gamma_n)$, with $s(\gamma_i)=r(\gamma_{i+1})$, and the
topology induced from $G^n$, and put $G^{(0)}$ in degree zero. The
*continuous $n$-cochains* are the continuous maps $C^n(G;M)=C(G^{(n)},M)$,
with $(d^0b)(\gamma)=b(r(\gamma))-b(s(\gamma))$ and, for $n\geq1$,

$$
(d^nb)(\gamma_1,\ldots,\gamma_{n+1})=b(\gamma_2,\ldots,\gamma_{n+1})
+\sum_{i=1}^{n}(-1)^ib(\gamma_1,\ldots,\gamma_i\gamma_{i+1},\ldots,\gamma_{n+1})
+(-1)^{n+1}b(\gamma_1,\ldots,\gamma_n).
$$

The *cocycles* $Z^n(G;M)$ form the kernel of $d^n$, the *coboundaries* $B^n(G;M)$ the image of
$d^{n-1}$ (with $B^0=0$), and $H^n(G;M)=Z^n(G;M)/B^n(G;M)$ is the *continuous cohomology* of $G$
with coefficients in $M$. Elsewhere $G$ may also act non-trivially on its coefficients, and the
sign in degree zero is the opposite one. The same complex of Borel cochains on the composable
tuples gives a cohomology of Borel groupoids.

In degree zero, $H^0(G;M)$ consists of the continuous functions on $G^{(0)}$
that are constant on orbits. A continuous $1$-cocycle is a continuous
homomorphism $c\colon G\to M$, that is, $c(\gamma\delta)=c(\gamma)+c(\delta)$,
and the $1$-coboundaries are the maps $b\circ r-b\circ s$ with $b\colon
G^{(0)}\to M$ continuous. For the circle group $\mathbb{T}$,
written multiplicatively, the coboundaries are the maps
$\gamma\mapsto u(r(\gamma))\overline{u(s(\gamma))}$ with $u\colon
G^{(0)}\to\mathbb{T}$ continuous.
:::

:::{prf:example} The cohomological equation
:label: ex-cohomological-equation

Let $T$ be a homeomorphism of a topological space $X$ and let
$G=X\rtimes_T\mathbb{Z}$ be the transformation groupoid of the action $(n,x)\mapsto
T^nx$ of $\mathbb{Z}$, with the product topology. Every continuous real
$1$-cocycle $c$ on $G$ is determined by its *generator*
$g(x)=c(x,1)$: for $n\geq0$,

$$
c(x,n)=\sum_{k=0}^{n-1}g(T^kx),\qquad c(x,-n)=-c(T^{-n}x,n).
$$

Conversely every $g\in C(X,\mathbb{R})$ generates a continuous cocycle in this way,
and $c$ is a coboundary $b\circ r-b\circ s$ if and only if $g=b\circ T-b$.
Thus $H^1(G;\mathbb{R})$ is the quotient of $C(X,\mathbb{R})$ by the continuous
solutions of the cohomological equation $g=b\circ T-b$, and $c$ is bounded if and
only if the Birkhoff sums of $g$ are uniformly bounded.
:::

:::{prf:proof}

The arrow $(x,n)$ goes from $x$ to $T^nx$, and
$(T^nx,m)(x,n)=(x,m+n)$. The cocycle identity gives $c(x,m+n)=c(T^nx,m)+c(x,n)$;
with $m=1$ and induction it gives the first formula, and with $m=-n$ it gives
$0=c(x,0)=c(T^nx,-n)+c(x,n)$, which is the second after replacing $x$ by
$T^{-n}x$. Conversely, the displayed formulas define a continuous function on
$X\times\mathbb{Z}$ satisfying the same identity. Finally
$(b\circ r-b\circ s)(x,1)=b(Tx)-b(x)$, and a cocycle is determined by its
generator.
:::

:::{prf:theorem} Gottschalk–Hedlund theorem
:label: thm-gottschalk-hedlund

Let $Y$ be a compact topological space, let $\theta$ be a homeomorphism of $Y$
such that $Y$ is the closure of every orbit of $\theta$, and let $f\colon
Y\to\mathbb{R}$ be continuous. Then $f=g\circ\theta-g$ for a continuous function
$g\colon Y\to\mathbb{R}$ if and only if the sums
$\sum_{\nu=0}^{n-1}f(\theta^\nu y)$ are bounded on $Y\times\{1,2,\ldots\}$.
:::

:::{prf:theorem} Bounded cocycles on minimal groupoids
:label: thm-renault-bounded-cocycles

Let $G$ be a minimal topological groupoid with nonempty compact unit space and
open range and source maps, and let $A$ be a topological abelian group without nontrivial
compact subgroups. For a continuous $1$-cocycle $c\colon G\to A$ the following
are equivalent:

1. $c=g\circ r-g\circ s$ for a continuous function $g\colon G^{(0)}\to A$;
2. $c(s^{-1}(x))$ is relatively compact for some unit $x$;
3. $c(G)$ is relatively compact.

In particular every bounded continuous real $1$-cocycle on such a groupoid is a
coboundary. This is a groupoid form of {prf:ref}`thm-gottschalk-hedlund`. The unit space must be nonempty: for the
empty groupoid, (1) and (3) hold and (2) fails.
:::

% history

Brandt introduced groupoids in 1926, after meeting them in the composition of quaternary
quadratic forms. They were systems of finitely many elements with a product that is defined for
certain pairs only {cite:p}`Brandt1926`. The notions of topological and of Lie groupoid were
introduced by Ehresmann for the needs of differential topology and geometry
{cite:p}`Ehresmann1959`, and Mackey brought groupoids with a measure into ergodic theory in
1966, under the name of virtual groups {cite:p}`Mackey1966`.

Westman developed a cohomology theory for groupoids that extends that of groups, in a paper of
1969 on Borel groupoids {cite:p}`Westman1969`. Renault took it over in the book of 1980 on the
C*-algebras of locally compact groupoids, whose introduction gives the preceding account of the
subject {cite:p}`Renault1980`. The definitions of this entry follow that book. There a groupoid
may act on its coefficients, and the coboundary in degree zero has the opposite sign. The book
uses the name $r$-discrete groupoid. For étale groupoids the text also uses the notes of Sims
{cite:p}`Sims2020`. The relation between effective and topologically principal groupoids is from
the paper of Renault of 2008 on Cartan subalgebras {cite:p}`Renault2008`.

{prf:ref}`thm-gottschalk-hedlund` is in the book of Gottschalk and Hedlund of 1955 on
topological dynamics (14.11 of {cite}`GottschalkHedlund1955`). Renault proved the form for
minimal groupoids in 2012, with values in a group without non-trivial compact subgroups, and
extended it to cocycles with values in bundles of Hilbert spaces {cite:p}`Renault2012`.
