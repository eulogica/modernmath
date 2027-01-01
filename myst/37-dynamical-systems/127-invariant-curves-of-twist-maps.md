(sec-invariant-curves-of-twist-maps)=
# Invariant curves of twist maps

An invariant curve of a twist map of an annulus is a simple closed curve that the map takes onto itself. By Birkhoff's theorem, every such
curve that goes around an open annulus is the graph of a continuous function of the angular coordinate, if the twist map preserves an area.
For example, the twist map $(x,y)\mapsto(x+y,y)$, where the angular coordinate $x$ is taken modulo $1$, leaves every circle on which $y$ is
constant invariant. The map $(x,y)\mapsto(x+y+\varepsilon\sin(2\pi x),\ y+\varepsilon\sin(2\pi x))$ preserves the area as well, and for
$|\varepsilon|>\frac1\pi$ it has no invariant curve that goes around the annulus.

An invariant curve that goes around an open annulus divides it into two invariant parts, and so it is an obstacle that no orbit can cross.
On an invariant graph the twist map acts like a homeomorphism of a circle, and it has a rotation number there. If the points are moved
further the higher they lie, then the rotation number of a graph is at least as large as that of every invariant graph below it. If moreover
an area is preserved and the two graphs are disjoint, then it is larger. If the twist map and its inverse are continuously differentiable
and the twist is positive at every point, then the functions whose graphs are invariant are Lipschitz.

This page contains, as its main results, the theorem that disjoint invariant graphs have different rotation numbers if an area is preserved
({prf:ref}`thm-rotation-numbers-with-an-invariant-area`); the theorem that invariant graphs of monotone twist maps are Lipschitz
({prf:ref}`thm-invariant-graphs-are-lipschitz`); Birkhoff's theorem for invariant domains ({prf:ref}`thm-invariant-domains-of-twist-maps`);
and Birkhoff's theorem for invariant curves ({prf:ref}`thm-birkhoff-invariant-curve-theorem`).

It also contains the definition of rotational invariant curves of a map of an annulus, their parametrisations, and their behaviour under
conjugation ({prf:ref}`def-rotational-invariant-curve` and {prf:ref}`prop-parametrisations-of-rotational-invariant-curves` and
{prf:ref}`prop-conjugation-of-rotational-invariant-curves`); invariant graphs and the maps of the line that they carry
({prf:ref}`def-invariant-graph` and {prf:ref}`prop-dynamics-on-an-invariant-graph`); the rotation number of an invariant graph and the rules
for it ({prf:ref}`def-rotation-number-of-an-invariant-graph` and {prf:ref}`prop-rules-for-rotation-numbers-of-invariant-graphs`); the
uniqueness of the invariant graph with a given irrational rotation number, if an area is preserved
({prf:ref}`cor-invariant-graphs-with-the-same-rotation-number`), and an example that shows that this hypothesis is needed for disjoint
graphs ({prf:ref}`ex-disjoint-graphs-with-the-same-rotation-number`); two lemmas on open sets in the plane and the Jordan curve theorem,
which are used for Birkhoff's theorem ({prf:ref}`lem-vertical-segments-that-separate` and {prf:ref}`lem-points-accessible-from-below`, and
{prf:ref}`thm-jordan-curve-theorem`); and the example of the standard map, which has no rotational invariant curve if its parameter is large
({prf:ref}`ex-standard-map-without-invariant-curves`).

**Conventions.** The conventions are those of [](#sec-twist-maps). In particular $\ell>0$ is the period, $T(x,y)=(x+\ell,y)$ is the deck
translation of a strip $\mathbb{R}\times Y$, and $p\colon\mathbb{R}\times Y\to\mathbb{T}_\ell\times Y$ is the projection onto the annulus
over $Y$. An open interval is not empty, and it can be unbounded. We write $\mathbb{S}$ for the unit circle $\{z\in\mathbb{C}:|z|=1\}$, and
we identify $\mathbb{C}$ with $\mathbb{R}^2$. The second coordinate of a point of a strip is called its height.

(sec-ic-rotational)=
## Rotational invariant curves

:::{prf:definition} Rotational invariant curves
:label: def-rotational-invariant-curve

Let $\ell>0$, let $Y$ be a topological space, and let $f$ be a map of the annulus $\mathbb{T}_\ell\times Y$ to itself. A *rotational
invariant curve* of $f$ is a set $C\subseteq\mathbb{T}_\ell\times Y$ with $f(C)=C$ for which there is a homeomorphism of $\mathbb{S}$ onto
$C$ that is not null-homotopic as a map from $\mathbb{S}$ to $\mathbb{T}_\ell\times Y$.
:::

So $C$ is a simple closed curve, and in particular it is compact and not empty. If $Y$ is an open interval, then there are $c,c'\in Y$ with
$C\subseteq\mathbb{T}_\ell\times[c,c']$, because the height is a continuous function on the compact set $C$. If $Y$ is an interval, then the
condition on the homotopy says that $C$ goes around the annulus. It excludes, for example, a small invariant circle around a fixed point of
$f$.

:::{prf:proposition} Parametrisations
:label: prop-parametrisations-of-rotational-invariant-curves

Let $f$ be a map of the annulus $\mathbb{T}_\ell\times Y$ to itself, and let $C\subseteq\mathbb{T}_\ell\times Y$ be a set.

1. If $C$ is a rotational invariant curve of $f$, then no homeomorphism of $\mathbb{S}$ onto $C$ is null-homotopic as a map from
   $\mathbb{S}$ to $\mathbb{T}_\ell\times Y$.
1. Let $Y$ be a Hausdorff space. Then $C$ is a rotational invariant curve of $f$ if and only if $f(C)=C$ and $C$ is the image of an
   injective continuous map $\mathbb{S}\to\mathbb{T}_\ell\times Y$ that is not null-homotopic.
:::

:::{prf:proof}
(1) Let $e$ and $e'$ be homeomorphisms of $\mathbb{S}$ onto $C$. Then $e=e'\circ(e'^{-1}\circ e)$. If $e'$ is null-homotopic as a map to
$\mathbb{T}_\ell\times Y$, then so is $e$, by {prf:ref}`prop-null-homotopic-maps`(1).

(2) The space $\mathbb{T}_\ell\times Y$ is a Hausdorff space, and $\mathbb{S}$ is compact. So an injective continuous map from $\mathbb{S}$
to $\mathbb{T}_\ell\times Y$ is a homeomorphism onto its image ({prf:ref}`thm-compact-to-hausdorff`(2)).
:::

:::{prf:proposition} Conjugation
:label: prop-conjugation-of-rotational-invariant-curves

Let $f$ be a map of the annulus $\mathbb{T}_\ell\times Y$ to itself, let $e$ be a homeomorphism of $\mathbb{T}_\ell\times Y$ onto itself,
and let $C\subseteq\mathbb{T}_\ell\times Y$. Then $C$ is a rotational invariant curve of $f$ if and only if $e(C)$ is a rotational invariant
curve of $e\circ f\circ e^{-1}$.
:::

:::{prf:proof}
We have $(e\circ f\circ e^{-1})(e(C))=e(f(C))$, and so $f(C)=C$ if and only if $e(C)$ is invariant under $e\circ f\circ e^{-1}$. If $k$ is a
homeomorphism of $\mathbb{S}$ onto $C$, then $e\circ k$ is a homeomorphism of $\mathbb{S}$ onto $e(C)$, and every homeomorphism of
$\mathbb{S}$ onto $e(C)$ has this form. By {prf:ref}`prop-null-homotopic-maps`(1), applied with $e$ and with $e^{-1}$, the map $k$ is
null-homotopic if and only if $e\circ k$ is.
:::

(sec-ic-graphs)=
## Invariant graphs and rotation numbers

:::{prf:definition} Invariant graphs
:label: def-invariant-graph

Let $J$ be an open interval, and let $F$ be a homeomorphism of the strip $\mathbb{R}\times J$ onto itself that commutes with the deck
translation $T$. An *invariant graph* of $F$ is a continuous function $\psi\colon\mathbb{R}\to J$ with $\psi(x+\ell)=\psi(x)$ for all
$x\in\mathbb{R}$ such that $F$ maps the graph $\Gamma_\psi=\{(x,\psi(x)):x\in\mathbb{R}\}$ into itself.
:::

:::{prf:proposition} The map on an invariant graph
:label: prop-dynamics-on-an-invariant-graph

Let $J$ be an open interval, let $F$ be a homeomorphism of $\mathbb{R}\times J$ onto itself that commutes with $T$, let $f$ be the
homeomorphism of the annulus $\mathbb{T}_\ell\times J$ that it induces, and let $\psi$ be an invariant graph of $F$. Let
$G(x)=F_1(x,\psi(x))$ for $x\in\mathbb{R}$.

1. The map $G$ is a strictly increasing homeomorphism of $\mathbb{R}$ onto itself with $G(x+\ell)=G(x)+\ell$, and

   $$
   F^n(x,\psi(x))=\bigl(G^n(x),\psi(G^n(x))\bigr)\qquad\text{for all }x\in\mathbb{R}\text{ and }n\in\mathbb{Z}.
   $$

   In particular $F(\Gamma_\psi)=\Gamma_\psi$.
1. The set $p(\Gamma_\psi)$ is a rotational invariant curve of $f$.
:::

:::{prf:proof}
(1) Since $F(x,\psi(x))$ belongs to $\Gamma_\psi$, we have $F(x,\psi(x))=(G(x),\psi(G(x)))$. The map $G$ is continuous, and
$G(x+\ell)=G(x)+\ell$, because $F$ commutes with $T$ and $\psi$ has the period $\ell$. It is injective, because $F$ is. So
$x\mapsto\frac1\ell G(\ell x)$ is a strictly increasing homeomorphism of $\mathbb{R}$ onto itself by
{prf:ref}`prop-injective-continuous-maps-of-degree-one`, and so is $G$. Hence $F(\Gamma_\psi)=\Gamma_\psi$, and the formula for $F^n$
follows by induction for $n\geq0$ and, since $F^{-1}(G(x),\psi(G(x)))=(x,\psi(x))$, also for $n<0$.

(2) We have $f(p(\Gamma_\psi))=p(F(\Gamma_\psi))=p(\Gamma_\psi)$. By {prf:ref}`prop-periodic-maps`(1) there is a continuous map
$k\colon\mathbb{T}_\ell\to\mathbb{T}_\ell\times J$ with $k(\pi_\ell(x))=(\pi_\ell(x),\psi(x))$. It is injective, and its image is
$p(\Gamma_\psi)$. Its composition with the projection $\mathbb{T}_\ell\times J\to\mathbb{T}_\ell$ is the identity map of $\mathbb{T}_\ell$.
This map is not null-homotopic, because $\mathbb{T}_\ell$ is homeomorphic to $\mathbb{S}$ ({prf:ref}`thm-circle-isomorphism`), which is not
contractible ({prf:ref}`cor-punctured-plane`(3)). So $k$ is not null-homotopic ({prf:ref}`prop-null-homotopic-maps`(1)), and neither is its
composition with a homeomorphism $\mathbb{S}\to\mathbb{T}_\ell$. The claim follows from
{prf:ref}`prop-parametrisations-of-rotational-invariant-curves`(2).
:::

By (1) the map $x\mapsto\frac1\ell G(\ell x)$ is a monotone map of degree one. Its translation number is the average horizontal displacement
along the orbits on the graph, in multiples of the period.

:::{prf:definition} Rotation number of an invariant graph
:label: def-rotation-number-of-an-invariant-graph

In the situation of {prf:ref}`prop-dynamics-on-an-invariant-graph`, the *rotation number* $\varrho(\psi)$ of the invariant graph $\psi$ of
$F$ is the translation number of the map $x\mapsto\frac1\ell G(\ell x)$.
:::

If $F$ is replaced by the lift $T^m\circ F$ of the same homeomorphism of the annulus, then $\psi$ is still an invariant graph, and its
rotation number increases by $m$. So the class of $\varrho(\psi)$ modulo $1$ depends only on $f$ and the curve $p(\Gamma_\psi)$.

:::{prf:proposition} Rules for rotation numbers of invariant graphs
:label: prop-rules-for-rotation-numbers-of-invariant-graphs

Let $J$ be an open interval, let $F$ be a homeomorphism of $\mathbb{R}\times J$ onto itself that commutes with $T$, and let $\psi$ be an
invariant graph of $F$.

1. For $x\in\mathbb{R}$ and $n\in\mathbb{N}$ let $x_n$ be the first coordinate of $F^n(x,\psi(x))$. Then
   $|x_n-x-n\ell\,\varrho(\psi)|<\ell$. In particular $\frac1n(x_n-x)$ converges to $\ell\,\varrho(\psi)$ as $n\to\infty$.
1. Let $m\in\mathbb{Z}$ and $q\geq1$ be integers. We have $\varrho(\psi)=\frac mq$ if and only if there is $x\in\mathbb{R}$ with
   $F^q(x,\psi(x))=(x+m\ell,\psi(x))$.
1. Let $\psi'$ be another invariant graph of $F$. If $\psi(x)=\psi'(x)$ for some $x\in\mathbb{R}$, then $\varrho(\psi)=\varrho(\psi')$.
1. Let $F$ be a positive twist lift of $\mathbb{R}\times J$, and let $\psi'$ be another invariant graph of $F$. If $\psi(x)\leq\psi'(x)$ for
   all $x\in\mathbb{R}$, then $\varrho(\psi)\leq\varrho(\psi')$. If $\psi(x)<\psi'(x)$ for all $x\in\mathbb{R}$ and one of the numbers
   $\varrho(\psi)$ and $\varrho(\psi')$ is irrational, then $\varrho(\psi)<\varrho(\psi')$.
1. The function $\psi$ is also an invariant graph of $F^{-1}$, and its rotation number as an invariant graph of $F^{-1}$ is
   $-\varrho(\psi)$.
:::

:::{prf:proof}
Let $E(x)=\frac1\ell G(\ell x)$, so that $E^n(x)=\frac1\ell G^n(\ell x)$, and $\varrho(\psi)$ is the translation number of $E$.

(1) We have $x_n=G^n(x)=\ell E^n(\frac x\ell)$ by {prf:ref}`prop-dynamics-on-an-invariant-graph`(1), and $|E^n(z)-z-n\,\varrho(\psi)|<1$ for
all $z\in\mathbb{R}$ by {prf:ref}`prop-displacement-bound`(2).

(2) By {prf:ref}`thm-rational-translation-numbers` we have $\varrho(\psi)=\frac mq$ if and only if $E^q(z)=z+m$ for some $z$, that is,
$G^q(x)=x+m\ell$ for some $x$. By {prf:ref}`prop-dynamics-on-an-invariant-graph`(1) and the periodicity of $\psi$ this is equivalent to
$F^q(x,\psi(x))=(x+m\ell,\psi(x))$.

(3) This follows from (1), because the point $(x,\psi(x))$ lies on both graphs.

(4) Let $G'(x)=F_1(x,\psi'(x))$. If $\psi\leq\psi'$, then $G\leq G'$, because $F_1(x,\,\cdot\,)$ is increasing, and the claim follows from
{prf:ref}`prop-rules-for-translation-numbers`(4). If $\psi(x)<\psi'(x)$ for all $x$, then $G(x)<G'(x)$ for all $x$, and the claim follows
from {prf:ref}`thm-strict-comparison-of-translation-numbers`.

(5) By {prf:ref}`prop-dynamics-on-an-invariant-graph`(1) the map $F^{-1}$ takes $\Gamma_\psi$ onto itself, and the first coordinate of
$F^{-1}(x,\psi(x))$ is $G^{-1}(x)$. Since $\frac1\ell G^{-1}(\ell x)=E^{-1}(x)$, the rotation number is the translation number of $E^{-1}$,
which is $-\varrho(\psi)$ by {prf:ref}`prop-rules-for-translation-numbers`(3).
:::

If $F$ is a negative twist lift of $\mathbb{R}\times J$, then the inequalities between the rotation numbers in (4) are reversed. This
follows from (4) for $F^{-1}$ and from (5), because $F^{-1}$ is a positive twist lift
({prf:ref}`prop-inverse-of-a-twist-lift-of-an-open-strip`(3)).

A point $(x,y)$ with $F^q(x,y)=(x+m\ell,y)$ is called periodic of type $(m,q)$. So an invariant graph with an irrational rotation number
contains no periodic points of $f$, and one with the rotation number $\frac mq$ contains a periodic point of type $(m,q)$.

Two disjoint invariant graphs of a positive twist lift can have the same rational rotation number
({prf:ref}`ex-disjoint-graphs-with-the-same-rotation-number`). This is impossible if an area is preserved.

:::{prf:theorem} Rotation numbers and an invariant area
:label: thm-rotation-numbers-with-an-invariant-area

Let $J$ be an open interval, let $F$ be a positive twist lift of the open strip $\mathbb{R}\times J$ with the period $\ell$, and let $f$ be
the homeomorphism of the annulus $\mathbb{T}_\ell\times J$ that it induces. Suppose that $f$ preserves a measure $\nu$ on the Borel sets of
the annulus that is finite on compact sets and positive on nonempty open sets. Let $\psi$ and $\psi'$ be two different invariant graphs of
$F$.

1. If $\psi(x)<\psi'(x)$ for all $x\in\mathbb{R}$, then $\varrho(\psi)<\varrho(\psi')$.
1. If $\psi(x)=\psi'(x)$ for some $x\in\mathbb{R}$, then $\varrho(\psi)=\varrho(\psi')$, and this number is rational.
:::

:::{prf:proof}
*A measure on the strip.* For $k\in\mathbb{Z}$ let $D_k=[k\ell,(k+1)\ell)\times J$. The projection $p$ maps $D_k$ bijectively onto the
annulus, and the inverse of this map is a Borel map ({prf:ref}`thm-circle-topology`(3)). So $\mu(B)=\sum_{k\in\mathbb{Z}}\nu(p(B\cap D_k))$
defines a measure on the Borel sets of $\mathbb{R}\times J$. Let $B$ be a Borel set on which $p$ is injective. Then the sets $p(B\cap D_k)$
are pairwise disjoint, and $\mu(B)=\nu(p(B))$. Since $p\circ F=f\circ p$ and $p\circ T=p$, the map $p$ is also injective on $F(B)$ and on
$T(B)$, and $p(F(B))=f(p(B))$ and $p(T(B))=p(B)$. The map $f^{-1}$ preserves $\nu$ ({prf:ref}`prop-rules-for-measure-preserving-maps`(4)),
and so $\mu(F(B))=\mu(B)=\mu(T(B))$. These equations hold for all Borel sets $B$, because $B$ is the disjoint union of the sets $B\cap D_k$.
The measure $\mu$ is finite on $[s,s']\times[c,c']$ for $s<s'$ in $\mathbb{R}$ and $c<c'$ in $J$, because this set meets only finitely many
of the sets $D_k$. It is positive on nonempty open sets, because such a set contains a nonempty open set on which $p$ is injective, and $p$
is open ({prf:ref}`thm-circle-topology`(1) and {prf:ref}`prop-open-quotient-maps`(2)).

*The set between the graphs.* The complement of $\Gamma_\psi$ in the strip has two components, the set of the points above $\Gamma_\psi$ and
the set of the points below $\Gamma_\psi$. The homeomorphism $F$ maps $\Gamma_\psi$ onto itself, so it permutes the two components, and
since it preserves the ends, it maps each of them onto itself. The same holds for $\psi'$. So the open set
$\Omega=\{(u,v)\in\mathbb{R}\times J:\psi(u)<v<\psi'(u)\}$ satisfies $F(\Omega)=\Omega$. We also have $T(\Omega)=\Omega$. The functions
$\psi$ and $\psi'$ are continuous and periodic, and so their values lie in an interval $[c,c']$ with $c<c'$ in $J$. Let
$G(x)=F_1(x,\psi(x))$ and $G'(x)=F_1(x,\psi'(x))$. These maps are strictly increasing ({prf:ref}`prop-dynamics-on-an-invariant-graph`(1)).

(1) For $x\in\mathbb{R}$ let $\Omega_x$ be the set of the points of $\Omega$ whose first coordinate is less than $x$. Let $(u,v)\in\Omega$.
By the twist condition $G(u)<F_1(u,v)<G'(u)$. So $F_1(u,v)<G'(x)$ if $u<x$, and $F_1(u,v)>G(x)$ if $u\geq x$. Hence

$$
\Omega_{G(x)}\subseteq F(\Omega_x)\subseteq\Omega_{G'(x)}\qquad\text{for all }x\in\mathbb{R}.
$$

Each of the two differences contains a nonempty open set. For let $(x,v)\in\Omega$. Then $G(x)<F_1(x,v)<G'(x)$, and there is a neighbourhood
of $(x,v)$ in $\Omega$ whose points $z$ satisfy $G(x)<F_1(z)<G'(x)$. The images of those points $z$ whose first coordinate is less than $x$
lie in $F(\Omega_x)$ and not in $\Omega_{G(x)}$. The images of those whose first coordinate is greater than $x$ lie in $\Omega_{G'(x)}$ and
not in $F(\Omega_x)$.

For Borel sets $A$ and $B$ in the strip such that $\mu(A\setminus B)$ and $\mu(B\setminus A)$ are finite let
$d(A,B)=\mu(A\setminus B)-\mu(B\setminus A)$. This is the integral of the difference of the indicator functions of $A$ and $B$. So
$d(A,C)=d(A,B)+d(B,C)$, and $d(F(A),F(B))=d(A,B)=d(T(A),T(B))$. The set of the points of $\Omega$ whose first coordinate lies in a bounded
interval has finite measure. Therefore $d(A,B)$ is defined if each of the sets $A$ and $B$ is one of the sets $\Omega_x$ and $F(\Omega_x)$
with $x\in\mathbb{R}$. For $x,x'\in\mathbb{R}$ let $N(x,x')=d(\Omega_{x'},\Omega_x)$. Since the differences in the two inclusions have
positive measure, we have

$$
N(x,G(x))<d(F(\Omega_x),\Omega_x)<N(x,G'(x))\qquad\text{for all }x\in\mathbb{R}.
$$

The number in the middle does not depend on $x$. For it is equal to

$$
d(F(\Omega_x),F(\Omega_{x'}))+d(F(\Omega_{x'}),\Omega_{x'})+d(\Omega_{x'},\Omega_x),
$$

and the first and the last of these three numbers add up to $0$. Let $a$ be the number in the middle, and let $M=N(0,\ell)$. Then
$0<M<\infty$. We have $N(x,x')+N(x',x'')=N(x,x'')$, and $N(x+\ell,x'+\ell)=N(x,x')$, because $T(\Omega_x)=\Omega_{x+\ell}$. So
$N(x,x+\ell)=N(x,0)+N(0,\ell)+N(\ell,x+\ell)=M$, and $N(x,x+m\ell)=mM$ for all $x\in\mathbb{R}$ and $m\in\mathbb{Z}$.

If one of the numbers $\varrho(\psi)$ and $\varrho(\psi')$ is irrational, then the claim is
{prf:ref}`prop-rules-for-rotation-numbers-of-invariant-graphs`(4). Otherwise let $\varrho(\psi)=\frac mq$ and $\varrho(\psi')=\frac{m'}{q'}$
with integers $m$, $m'$, $q\geq1$, and $q'\geq1$. By {prf:ref}`prop-rules-for-rotation-numbers-of-invariant-graphs`(2) there are
$x,x'\in\mathbb{R}$ with $G^q(x)=x+m\ell$ and $(G')^{q'}(x')=x'+m'\ell$. We add the inequalities along the two orbits and obtain

$$
\begin{aligned}
mM&=N(x,x+m\ell)=\sum_{i=0}^{q-1}N\bigl(G^i(x),G^{i+1}(x)\bigr)<qa,\\
m'M&=N(x',x'+m'\ell)=\sum_{i=0}^{q'-1}N\bigl((G')^i(x'),(G')^{i+1}(x')\bigr)>q'a .
\end{aligned}
$$

So $\varrho(\psi)<\frac aM<\varrho(\psi')$.

(2) The two numbers are equal by {prf:ref}`prop-rules-for-rotation-numbers-of-invariant-graphs`(3). After an exchange of the names there is
a point at which $\psi$ is less than $\psi'$. Let $(s,s')$ be a connected component of the open set of all $u\in\mathbb{R}$ with
$\psi(u)<\psi'(u)$. It is a bounded interval, because the set of all $u$ with $\psi(u)=\psi'(u)$ is not empty and is invariant under the
translation by $\ell$. Let $O$ be the set of the points of $\Omega$ whose first coordinate lies in $(s,s')$. The set $\Omega$ is the
disjoint union of open and connected sets of this kind, and so $O$ is a connected component of $\Omega$
({prf:ref}`prop-components-clopen-partitions`(1)).

The sets $f^n(p(O))$ with $n\geq0$ have the same positive measure, and they are contained in the compact set $\mathbb{T}_\ell\times[c,c']$.
So they are not pairwise disjoint, and since $f$ is bijective, there is $r\geq1$ such that $f^r(p(O))$ meets $p(O)$. Hence $F^r(O)$ meets
$T^m(O)$ for some $m\in\mathbb{Z}$. Both sets are connected components of $\Omega$, and so $F^r(O)=T^m(O)$. The closure of $O$ in the strip
contains exactly two points that lie on both graphs, namely $z=(s,\psi(s))$ and $z'=(s',\psi(s'))$. The homeomorphism $F^r$ maps the closure
of $O$ onto the closure of $T^m(O)$ and the set $\Gamma_\psi\cap\Gamma_{\psi'}$ onto itself. So it maps the set of the two points $z$ and
$z'$ onto the set of the two points $T^m(z)$ and $T^m(z')$. The first coordinates of $F^r(z)$ and $F^r(z')$ are $G^r(s)$ and $G^r(s')$, and
$G^r(s)<G^r(s')$. Hence $F^r(z)=T^m(z)$, and $\varrho(\psi)=\frac mr$ by {prf:ref}`prop-rules-for-rotation-numbers-of-invariant-graphs`(2).
:::

The proof of (2) uses only that $F$ is a homeomorphism that commutes with $T$ and preserves the ends, and that $f$ preserves the measure. If
$F$ is a negative twist lift, then the inequality in (1) is reversed. This follows from (1) for $F^{-1}$, because $f^{-1}$ preserves the
measure as well, and from {prf:ref}`prop-rules-for-rotation-numbers-of-invariant-graphs`(5).

:::{prf:corollary} Invariant graphs with the same rotation number
:label: cor-invariant-graphs-with-the-same-rotation-number

Let $J$ be an open interval, and let $F$ be a positive twist lift of the open strip $\mathbb{R}\times J$ with the period $\ell$. Suppose
that the homeomorphism of the annulus that $F$ induces preserves a measure on the Borel sets of $\mathbb{T}_\ell\times J$ that is finite on
compact sets and positive on nonempty open sets. Then two invariant graphs of $F$ have the same rotation number if and only if they have a
common point. For every irrational number $\alpha$ there is at most one invariant graph of $F$ with the rotation number $\alpha$.
:::

:::{prf:proof}
Let $\psi$ and $\psi'$ be two different invariant graphs of $F$. If they have a common point, then their rotation numbers are equal and
rational by {prf:ref}`thm-rotation-numbers-with-an-invariant-area`(2). If they have no common point, then $\psi<\psi'$ on $\mathbb{R}$ or
$\psi>\psi'$ on $\mathbb{R}$, by the intermediate value theorem ({prf:ref}`thm-intermediate-value-order`), and their rotation numbers are
different by {prf:ref}`thm-rotation-numbers-with-an-invariant-area`(1).
:::

:::{prf:example} Disjoint graphs with the same rotation number
:label: ex-disjoint-graphs-with-the-same-rotation-number

Let $0<\varepsilon<\frac1{2\pi}$, and let

$$
F(x,y)=\bigl(x-\varepsilon(1-\cos(2\pi x))+2\varepsilon y,\ y\bigr).
$$

This is a monotone twist map of $\mathbb{R}\times\mathbb{R}$ with the period $1$. For $F$ commutes with $T$ and preserves the height. The
derivative of $F_1$ with respect to $x$ is $1-2\pi\varepsilon\sin(2\pi x)>0$. So $F$ is bijective
({prf:ref}`prop-injective-continuous-maps-of-degree-one`), and since $\det DF>0$, the inverse is of class $C^1$
({prf:ref}`cor-diffeomorphisms`). The derivative of $F_1$ with respect to $y$ is $2\varepsilon>0$.

The constant functions $0$ and $1$ are invariant graphs of $F$. The points $(0,0)$ and $(\frac12,1)$ are fixed points of $F$, and so both
graphs have the rotation number $0$ ({prf:ref}`prop-rules-for-rotation-numbers-of-invariant-graphs`(2)). So the hypothesis on the measure
cannot be left out in {prf:ref}`thm-rotation-numbers-with-an-invariant-area`(1), and the hypothesis that one of the rotation numbers is
irrational cannot be left out in {prf:ref}`prop-rules-for-rotation-numbers-of-invariant-graphs`(4).
:::

:::{prf:theorem} Invariant graphs are Lipschitz
:label: thm-invariant-graphs-are-lipschitz

Let $J$ be an open interval, let $F$ be a monotone twist map of $\mathbb{R}\times J$ with the period $\ell$, let $K$ be the first coordinate
of $F^{-1}$, and let $\psi$ be an invariant graph of $F$. Let $\kappa\geq0$ be a number such that

$$
\partial_xF_1(p)\leq\kappa\,\partial_yF_1(p)\quad\text{and}\quad
\partial_xK(p)\leq-\kappa\,\partial_yK(p)\qquad\text{for all }p\in\Gamma_\psi .
$$

Then the function $\psi$ is Lipschitz with the constant $\kappa$. Such a number $\kappa$ exists for every invariant graph of $F$.
:::

:::{prf:proof}
We have $\partial_yF_1>0$ by definition and $\partial_yK<0$ by {prf:ref}`prop-inverse-of-a-twist-lift-of-an-open-strip`(2). The four partial
derivatives are continuous, and they have the period $\ell$ in $x$, because $F$ and $F^{-1}$ commute with $T$. So the quotients
$\partial_xF_1/\partial_yF_1$ and $-\partial_xK/\partial_yK$ at the point $(x,\psi(x))$ are continuous functions of $x$ with the period
$\ell$. They are bounded, because $[0,\ell]$ is compact, and so a number $\kappa$ exists.

Let $\kappa$ be such a number, and let $x\in\mathbb{R}$ and $p=(x,\psi(x))$. We claim that

$$
\limsup_{t\downarrow0}\frac{\psi(x)-\psi(x+t)}t\leq\kappa .
$$

Suppose that this is false. Then there are $\kappa'>\kappa$ and positive numbers $t_n$ that converge to $0$ such that
$d_n=\psi(x)-\psi(x+t_n)\geq\kappa't_n$ for all $n$. The numbers $d_n$ are positive and converge to $0$. The map $G(x)=F_1(x,\psi(x))$ is
strictly increasing ({prf:ref}`prop-dynamics-on-an-invariant-graph`(1)), and $F_1$ is differentiable at $p$. Hence

$$
0<G(x+t_n)-G(x)=\partial_xF_1(p)\,t_n-\partial_yF_1(p)\,d_n+o(t_n+d_n).
$$

Here $\partial_xF_1(p)\,t_n\leq\kappa\,\partial_yF_1(p)\,t_n\leq\frac{\kappa}{\kappa'}\,\partial_yF_1(p)\,d_n$, and
$t_n\leq\frac1{\kappa'}d_n$. We divide by $d_n$ and obtain $0<\bigl(\frac\kappa{\kappa'}-1\bigr)\,\partial_yF_1(p)+o(1)$. This is false for
large $n$, because $\kappa<\kappa'$. So the claim holds. By {prf:ref}`lem-right-derivative-sign`, applied to the function
$x\mapsto-\psi(x)-\kappa x$, we have $\psi(x)-\psi(x')\leq\kappa(x'-x)$ for all $x<x'$.

The function $\psi$ is also an invariant graph of $F^{-1}$, and $K(x,\psi(x))=G^{-1}(x)$ is strictly increasing in $x$
({prf:ref}`prop-dynamics-on-an-invariant-graph`(1)). Suppose that the upper limit of $\frac1t(\psi(x+t)-\psi(x))$ for $t\downarrow0$ is
greater than $\kappa$. Then there are $\kappa'>\kappa$ and positive numbers $t_n$ that converge to $0$ such that
$d_n=\psi(x+t_n)-\psi(x)\geq\kappa't_n$, and

$$
0<G^{-1}(x+t_n)-G^{-1}(x)=\partial_xK(p)\,t_n+\partial_yK(p)\,d_n+o(t_n+d_n).
$$

Here $\partial_xK(p)\,t_n\leq-\frac\kappa{\kappa'}\,\partial_yK(p)\,d_n$, and the division by $d_n$ gives
$0<\bigl(1-\frac\kappa{\kappa'}\bigr)\,\partial_yK(p)+o(1)$. This is false for large $n$, because $\partial_yK(p)<0$. So
$\psi(x')-\psi(x)\leq\kappa(x'-x)$ for all $x<x'$, by the same lemma. Together this is the claim.
:::

The theorem needs no invariant area. The two conditions compare the graph at each of its points with two curves. The curve through $p$ that
$F$ maps into a vertical line has the slope $-\partial_xF_1(p)/\partial_yF_1(p)$ at $p$, and this has to be at least $-\kappa$. The image
under $F$ of the vertical line through $F^{-1}(p)$ has the slope $-\partial_xK(p)/\partial_yK(p)$ at $p$, and this has to be at most
$\kappa$. On a band $\mathbb{R}\times[c,c']$ with $c,c'\in J$ these slopes are bounded, by the periodicity. So all invariant graphs in the
band have a common Lipschitz constant.

(sec-ic-birkhoff)=
## Birkhoff's theorem

An invariant curve that goes around the annulus is the common boundary of two invariant domains. In the strip the lower one of them contains
all points of small height. Birkhoff's theorem is first proved for such domains. The proof considers the points of the domain that can be
reached from below on a vertical line. The rest of the domain consists of pieces that are attached to this set along vertical segments, on
the left or on the right. A twist map or its inverse takes the union of the pieces on one side into a proper part of itself, and this is
impossible if an area is preserved.

The first lemma is about the topology of the plane.

:::{prf:lemma} Vertical segments that separate
:label: lem-vertical-segments-that-separate

Let $K\subseteq\mathbb{R}^2$ be connected, and let $U\subseteq\mathbb{R}^2\setminus K$ be open. Let $x\in\mathbb{R}$ and $t_1<t_2$ be such
that $(x,t_1)$ and $(x,t_2)$ belong to $K$ and the segment $\sigma=\{x\}\times(t_1,t_2)$ is contained in $U$. Let
$B=(x-\delta,x+\delta)\times(s_1,s_2)$ with $\delta>0$ and $t_1\leq s_1<s_2\leq t_2$ be a rectangle that is contained in $U$. Then no path
in $U\setminus\sigma$ joins a point of $B$ whose first coordinate is less than $x$ to a point of $B$ whose first coordinate is greater than
$x$.
:::

:::{prf:proof}
Suppose that there is such a path. The two halves of $B\setminus\sigma$ are convex. So there are $s_1<s<s'<s_2$ and $0<\delta'<\delta$ and a
path $\alpha$ in $U\setminus\sigma$ from $z_+=(x+\delta',s)$ to $z_-=(x-\delta',s)$. Let $\beta$ be the straight path from $z_-$ to $z_+$,
and let $\beta'$ be the path that goes straight from $z_-$ to $(x,s')$ and then straight to $z_+$. Then $\gamma=\beta\cdot\alpha$ and
$\gamma'=\beta'\cdot\alpha$ are loops in $U$. Let $\tau=\{x\}\times[t_1,t_2]$. The loop $\gamma$ meets $\tau$ only at $(x,s)$, and $\gamma'$
meets $\tau$ only at $(x,s')$, because $\alpha$ avoids $\sigma$ and the end points of $\tau$ are not in $U$. Let $e_1=(x,t_1)$ and
$e_2=(x,t_2)$, and let $c=(x,t)$ with $s<t<s'$.

The winding number of a loop about a point is locally constant outside the loop ({prf:ref}`prop-winding-number-properties`(5)), and so it is
constant on connected sets that do not meet the loop ({prf:ref}`prop-locally-constant-connected`(1)). For the set $K$ this gives
$w(\gamma,e_1)=w(\gamma,e_2)$. For the segment from $c$ to $e_2$ it gives $w(\gamma,c)=w(\gamma,e_2)$, and for the segment from $e_1$ to $c$
it gives $w(\gamma',c)=w(\gamma',e_1)$.

Let $\delta_0=\beta'\cdot\overline{\beta}$, where $\overline{\beta}$ is the reversed path. This is a loop around the triangle with the
vertices $z_-$, $(x,s')$, and $z_+$. If $z$ is a point outside the three loops, then $\gamma'$ and $\delta_0\cdot\gamma$ are homotopic as
loops at $z_-$ in $\mathbb{R}^2\setminus\{z\}$, and so $w(\gamma',z)=w(\delta_0,z)+w(\gamma,z)$ by
{prf:ref}`prop-winding-number-properties`(1) and (3). For $z=e_1$ we have $w(\delta_0,e_1)=0$, because the vertical half-line below $e_1$
does not meet the triangle. Hence

$$
w(\delta_0,c)=w(\gamma',c)-w(\gamma,c)=w(\gamma',e_1)-w(\gamma,e_2)=w(\gamma,e_1)-w(\gamma,e_2)=0.
$$

But $c$ is an interior point of the triangle. Every half-line from $c$ meets the boundary of the triangle in exactly one point, and so the
direction from $c$ to $\delta_0(r)$ runs through the circle exactly once as $r$ increases from $0$ to $1$. So $w(\delta_0,c)$ is $1$ or
$-1$, a contradiction.
:::

:::{prf:lemma} Points accessible from below
:label: lem-points-accessible-from-below

Let $J$ be an open interval, and let $U\subseteq\mathbb{R}\times J$ be an open set such that $U$ and $K=(\mathbb{R}\times J)\setminus U$ are
connected. Suppose that there are $c_0,c_1\in J$ such that $U$ contains all points of $\mathbb{R}\times J$ of height less than $c_0$ and no
point of height at least $c_1$. Let $V$ be the set of the points $(x,y)\in U$ with $(x,t)\in U$ for all $t\in J$ with $t\leq y$. Then $V$ is
open and connected. Let $L$ be a connected component of $U\setminus V$. Then $L$ is closed in $U$, and there are a vertical segment
$\sigma=\{x\}\times(t_1,t_2)$ with $t_1<t_2$ and an open set $H$ such that $L$ is the disjoint union of $\sigma$ and $H$ and one of the
following two statements holds.

1. Every point of $\sigma$ has a neighbourhood $B\subseteq U$ such that the points of $B$ whose first coordinate is less than $x$ belong to
   $V$ and the other points of $B$ belong to $L$. In this case we say that $L$ lies to the right of $V$.
1. Every point of $\sigma$ has a neighbourhood $B\subseteq U$ such that the points of $B$ whose first coordinate is greater than $x$ belong
   to $V$ and the other points of $B$ belong to $L$. In this case we say that $L$ lies to the left of $V$.
:::

:::{prf:proof}
*The set $V$.* Let $(x,y)\in V$, and let $c\in J$ be less than $c_0$ and $y$. The compact segment $\{x\}\times[c,y]$ is contained in the
open set $U$. By the tube lemma ({prf:ref}`thm-tube-lemma`) there is $\delta>0$ such that $(x-\delta,x+\delta)\times[c,y+\delta)$ is
contained in $U$. The points of height less than $c$ belong to $U$ as well. So all points of $\mathbb{R}\times J$ with a first coordinate in
$(x-\delta,x+\delta)$ and a height less than $y+\delta$ belong to $V$, and $V$ is open. The points of height less than $c_0$ form a
connected subset of $V$, and every point of $V$ is joined to this subset by a vertical segment in $V$. So $V$ is connected.

*Trapezoids.* Let $z=(x_1,y_1)$ and $z'=(x_2,y_2)$ be points of $V$ with $x_1<x_2$ for which the segment $[z,z']$ is contained in $U$. Then
all points of $\mathbb{R}\times J$ on or below the segment, with a first coordinate in $[x_1,x_2]$, belong to $V$. For let $c\in J$ be less
than $c_0$, $y_1$, and $y_2$, and let $P$ be the closed trapezoid that is bounded by $[z,z']$, by the vertical segments from $z$ and from
$z'$ down to the height $c$, and by a horizontal segment at the height $c$. The frontier of $P$ is contained in $U$. The connected set $K$
contains the point $(x_2+1,c_1)$, which is not in $P$. If $K$ met $P$, it would meet the frontier of $P$
({prf:ref}`prop-connected-frontier`). So $P\subseteq U$, and the claim follows.

*Doors.* Let $z=(x,y)\in U\setminus V$ be a point of the closure of $V$. There is $t_0\in J$ with $t_0<y$ and $(x,t_0)\in K$. Let $\delta>0$
be such that $B'=(x-\delta,x+\delta)\times(y-\delta,y+\delta)$ is contained in $U$. Then $t_0\leq y-\delta$, and so no point of $B'$ with
the first coordinate $x$ belongs to $V$. If $B'$ contained a point of $V$ on each side of the vertical line through $x$, then the segment
between these two points would be contained in $B'\subseteq U$, and its point on this line would belong to $V$. So the points of $V\cap B'$
lie on one side of the line, say on the left. Choose one of them, with the first coordinate $x'$. There are points of $V\cap B'$ with first
coordinates arbitrarily close to $x$. We apply the claim on trapezoids to the first point and to these points. It follows that for every
$x''\in[x',x)$ some point of $B'$ with the first coordinate $x''$ belongs to $V$, and then all points of $B'$ with the first coordinate
$x''$ belong to $V$. Let $B$ be the set of the points of $B'$ whose first coordinate differs from $x$ by less than $x-x'$. The points of $B$
on the left of the vertical line through $x$ belong to $V$, and the other points of $B$ do not.

Let $\sigma$ be the connected component of $(\{x\}\times J)\cap U$ that contains $z$. We have $\sigma=\{x\}\times(t_1,t_2)$ with
$t_0\leq t_1<t_2\leq c_1$, and the two end points $(x,t_1)$ and $(x,t_2)$ belong to $K$. So $\sigma\cap V=\emptyset$. The points of $\sigma$
in the closure of $V$ form a closed subset of $\sigma$, and by the preceding paragraph this subset is open in $\sigma$, and so are its
subsets of the points for which $V$ lies on the left and on the right. Since $\sigma$ is connected, it is contained in the closure of $V$,
and $V$ lies on the same side for all points of $\sigma$. We call $\sigma$ a door. Different doors are disjoint, and the union of the doors
is the set of the points of $U\setminus V$ that belong to the closure of $V$.

*The set behind a door.* Let $\sigma$ be a door with $V$ on the left. The case with $V$ on the right is symmetric. For $z\in\sigma$ let
$B_z$ be a rectangle as above, so that its left half $B_z^-$ is contained in $V$ and its right half $B_z^+$ is disjoint from $V$. The
connected components of the open set $U\setminus\sigma$ are open and path-connected ({prf:ref}`thm-locally-path-connected-components`). Let
$W$ be the one that contains the connected set $V$. By {prf:ref}`lem-vertical-segments-that-separate` it does not meet the sets $B_z^+$. Let
$H=U\setminus(\sigma\cup W)$. The sets $B_z^+$ with $z\in\sigma$ are contained in $H$. Their union is connected, because $\sigma$ is
connected and $B_z^+$ and $B_{z'}^+$ have a common point if $B_z$ and $B_{z'}$ have a common point on $\sigma$. Let $H'$ be a component of
$U\setminus\sigma$. Since $U$ is connected and $H'$ is open and not equal to $U$, the closure of $H'$ contains a point of $U\setminus H'$.
This point does not belong to another component, and so it is a point $z\in\sigma$. Then $H'$ meets $B_z\setminus\sigma$, and it contains
$B_z^-$ or $B_z^+$. In the first case $H'=W$, and in the second case $H'$ contains all the sets $B_{z'}^+$ with $z'\in\sigma$. So there is
exactly one component different from $W$, and this is $H$. Let $L_\sigma=\sigma\cup H$. It is connected, because $\sigma$ is contained in
the closure of $H$. It is closed in $U$, because $W$ is open. It is disjoint from $V$, and it contains all points of $B_z$ that do not
belong to $V$.

*The components of $U\setminus V$.* The closure of $V$ does not meet $H$, because $H$ is open and disjoint from $V$. Let $\sigma'$ be
another door, and let $W'$ and $H'$ be the sets that belong to it. Since $\sigma'$ is contained in the closure of $V$, it does not meet $H$,
and in the same way $\sigma$ does not meet $H'$. So the connected set $H$ is contained in $W'$ or in $H'$. If $H\subseteq H'$, then $\sigma$
is contained in the closure of $H'$, and hence in $H'\cup\sigma'$, which is impossible. So $H\subseteq W'$, and
$L_\sigma\cap L_{\sigma'}=\emptyset$.

Every point of $U\setminus V$ belongs to one of the sets $L_\sigma$. This is clear for the points of the doors. Let $z\in U\setminus V$ not
belong to a door. Then $z$ is not in the closure of $V$. Let $\alpha\colon[0,1]\to U$ be a path from a point of $V$ to $z$, and let $r$ be
the greatest number for which $\alpha(r)$ is in the closure of $V$. Then $\alpha(r)\notin V$, because $V$ is open, and so $\alpha(r)$
belongs to a door $\sigma$. For $r'>r$ the point $\alpha(r')$ belongs neither to $V$ nor to $\sigma$, and for $r'$ close to $r$ it lies in
$B_{\alpha(r)}$, and therefore in $H$. Since $\alpha((r,1])$ is a connected subset of $U\setminus\sigma$, it is contained in $H$. So
$z\in L_\sigma$.

Hence $U\setminus V$ is the disjoint union of the connected sets $L_\sigma$. These are open in $U\setminus V$, because $H$ is open and
$L_\sigma$ contains the points of $B_z$ that do not belong to $V$, for $z\in\sigma$. So they are the connected components of $U\setminus V$
({prf:ref}`prop-components-clopen-partitions`), and they have the properties that are claimed for $L$.
:::

:::{prf:theorem} Birkhoff's theorem for invariant domains
:label: thm-invariant-domains-of-twist-maps

Let $J$ be an open interval, let $F$ be a positive or a negative twist lift of the open strip $\mathbb{R}\times J$ with the period $\ell$,
and let $f$ be the homeomorphism of the annulus $\mathbb{T}_\ell\times J$ that it induces. Let $U\subseteq\mathbb{R}\times J$ be an open set
with $T(U)=U$ and $F(U)=U$ such that $U$ and $(\mathbb{R}\times J)\setminus U$ are connected. Suppose that there are $c_0,c_1\in J$ such
that $U$ contains all points of height less than $c_0$ and no point of height at least $c_1$. Suppose further that one of the following two
conditions holds.

- (a) The map $f$ preserves a measure on the Borel sets of $\mathbb{T}_\ell\times J$ that is finite on compact sets and positive on nonempty
  open sets.
- (b) Every point of $p(U)$ is non-wandering for $f$.

Then there is a continuous function $\varphi\colon\mathbb{R}\to J$ with $\varphi(x+\ell)=\varphi(x)$ for all $x\in\mathbb{R}$ and
$U=\{(x,y)\in\mathbb{R}\times J:y<\varphi(x)\}$.
:::

:::{prf:proof}
The hypotheses on $f$ and $U$ hold for $f^{-1}$ and $U$ as well: if $f$ preserves a measure, then so does $f^{-1}$
({prf:ref}`prop-rules-for-measure-preserving-maps`(4)), and a point is non-wandering for $f$ if and only if it is non-wandering for $f^{-1}$
({prf:ref}`prop-invariance-of-the-non-wandering-set`(2)). If $F$ is a negative twist lift, then $F^{-1}$ is a positive one
({prf:ref}`prop-inverse-of-a-twist-lift-of-an-open-strip`(3)), and it induces $f^{-1}$. So we may assume that $F$ is a positive twist lift.

Let $K=(\mathbb{R}\times J)\setminus U$, and let $V$ be as in {prf:ref}`lem-points-accessible-from-below`. Let $\Lambda_-$ be the union of
the components of $U\setminus V$ that lie to the left of $V$, and let $\Lambda_+$ be the union of those that lie to the right. So $U$ is the
disjoint union of $V$, $\Lambda_-$, and $\Lambda_+$. Since $T(U)=U$, these three sets are invariant under $T$, and their images under $p$
are disjoint.

*Symmetry.* Let $R(x,y)=(-x,y)$ and $F'=R\circ F^{-1}\circ R$. This is a positive twist lift by
{prf:ref}`prop-inverse-of-a-twist-lift-of-an-open-strip`(1), and it induces $r\circ f^{-1}\circ r$, where $r(u,y)=(-u,y)$ on the annulus.
The hypotheses hold for $F'$ and $R(U)$ as well, because they hold for $f^{-1}$ and $U$. In (a) one takes the image of the measure under
$r$. The map $R$ takes $V$ to the corresponding set for $R(U)$, and it exchanges left and right. So every statement that is proved for all
$F$ and $U$ remains true if $F$ is replaced by $F^{-1}$ and left and right are exchanged.

*Step 1: we have $F(V)\cap\Lambda_-=\emptyset$ and $F^{-1}(V)\cap\Lambda_+=\emptyset$.* By symmetry it suffices to prove the first equation.
Suppose that $(u,v)\in V$ and that $F(u,v)$ belongs to a component $L$ of $U\setminus V$ to the left of $V$, with
$\sigma=\{x\}\times(t_1,t_2)$ and $H$ as in the lemma. The points $\eta(y)=F(u,y)$ with $y\in J$ and $y\leq v$ belong to $F(V)\subseteq U$.
If $y$ is close to the lower end of $J$, then the height of $\eta(y)$ is less than $c_0$, and $\eta(y)\in V$. Since $L$ is closed in $U$,
there is a least number $y_1$ with $\eta(y_1)\in L$. The set $H$ is open, and $\eta(y)\notin L$ for $y<y_1$. So $\eta(y_1)\in\sigma$, that
is, $F_1(u,y_1)=x$. For $y<y_1$ close to $y_1$ the point $\eta(y)$ lies in a neighbourhood $B$ of $\eta(y_1)$ as in statement (2) of the
lemma, and it does not belong to $L$. So its first coordinate is greater than $x$. But $F_1(u,y)<F_1(u,y_1)=x$, a contradiction.

*Step 2: we have $U=V$.* By symmetry it suffices to show that $\Lambda_-=\emptyset$. Let $L$ be a component of $U\setminus V$ to the left of
$V$, with $\sigma$ and $H$ as in the lemma. The set $F^{-1}(L)$ is a connected subset of $U$, and it is disjoint from $V$ by Step 1. So it
is contained in a component $L'$ of $U\setminus V$. Let $\sigma'$ and $H'$ be the sets that belong to $L'$. By
{prf:ref}`prop-inverse-of-a-twist-lift-of-an-open-strip`(1) the first coordinate of $F^{-1}$ is strictly decreasing along $\sigma$. So
$F^{-1}(\sigma)$ is not contained in the vertical segment $\sigma'$, and there is a point $z\in\sigma$ with $F^{-1}(z)\in H'$. The set
$F(H')$ is an open neighbourhood of $z$, and $z$ belongs to the closure of $V$. So $O=V\cap F(H')$ is a nonempty open set. We have
$F^{-1}(O)\subseteq H'\cap F^{-1}(V)$, and by Step 1 this shows that $L'$ does not lie to the right of $V$. So $L'\subseteq\Lambda_-$.

This holds for every component to the left of $V$, and therefore $F^{-1}(\Lambda_-)\subseteq\Lambda_-$. It follows that
$F^{-n}(O)\subseteq\Lambda_-$ for all $n\geq1$, whereas $O\subseteq V$. Let $C=p(O)$. This is a nonempty open subset of $p(U)$
({prf:ref}`thm-circle-topology`(1) and {prf:ref}`prop-open-quotient-maps`(2)). The set $f^{-n}(C)$ is contained in $p(\Lambda_-)$ for
$n\geq1$, and it is disjoint from $C$, because $p(V)\cap p(\Lambda_-)=\emptyset$. So the points of $C$ are wandering, in contradiction to
(b). For (a) we observe that the sets $f^{-n}(C)$ with $n\geq1$ are pairwise disjoint. They all have the same positive measure, and they are
contained in the compact set $\mathbb{T}_\ell\times[c_0,c_1]$, because the points of $U$ of height less than $c_0$ belong to $V$. This
contradicts the finiteness of the measure on compact sets. So there is no component to the left of $V$.

*Step 3: the function $\varphi$.* For $x\in\mathbb{R}$ let $\varphi(x)$ be the supremum of the numbers $y$ with $(x,y)\in U$. Then
$c_0\leq\varphi(x)\leq c_1$, and so $\varphi(x)\in J$. Since $U$ is open and $U=V$, we have $U=\{(x,y):y<\varphi(x)\}$. The period of
$\varphi$ is $\ell$, because $T(U)=U$. Let $x\in\mathbb{R}$. If $t<\varphi(x)$ and $t\in J$, then $(x,t)\in U$, and since $U$ is open,
$\varphi(x')>t$ for all $x'$ close to $x$. Suppose that $\varphi$ is not continuous at $x$. Then there are $b\in J$ with $b>\varphi(x)$ and
a sequence $(x_n)$ that converges to $x$ such that $\varphi(x_n)\geq b$ for all $n$. We may assume that all the $x_n$ are greater than $x$
or that all are less than $x$, and by symmetry it suffices to consider the first case.

Let $\varphi(x)<t<b$. Then $(x_n,t)\in U$, and $(x,s)\in K$ for all $s\in[\varphi(x),b]$. Let $k(s)$ be the first coordinate of
$F^{-1}(x,s)$. This is a strictly decreasing continuous function of $s$ by {prf:ref}`prop-inverse-of-a-twist-lift-of-an-open-strip`(1), and
so $k(t)$ is an interior point of the interval $k([\varphi(x),b])$. Let $(u_n,v_n)=F^{-1}(x_n,t)$. These points converge to $F^{-1}(x,t)$.
So for some $n$ there is $s\in[\varphi(x),b]$ with $u_n=k(s)$. Let $(u_n,w)=F^{-1}(x,s)$. This point belongs to $F^{-1}(K)=K$, and therefore
$w\geq\varphi(u_n)$. Since $F_1(u_n,v_n)=x_n>x=F_1(u_n,w)$ and $F_1(u_n,\,\cdot\,)$ is increasing, we have $v_n>w\geq\varphi(u_n)$. So
$(u_n,v_n)$ belongs to $K$. But $(u_n,v_n)=F^{-1}(x_n,t)$ belongs to $F^{-1}(U)=U$, a contradiction.
:::

The passage from curves to domains uses the Jordan curve theorem. The proof given here deduces it from the theorem for curves in the sphere,
which is used without proof.

:::{prf:theorem} Jordan curve theorem
:label: thm-jordan-curve-theorem

Let $\Gamma\subseteq\mathbb{C}$ be a set that is homeomorphic to $\mathbb{S}$. Then $\mathbb{C}\setminus\Gamma$ has exactly two connected
components. One of them is bounded, the other one is unbounded, and $\Gamma$ is the frontier of each of them.
:::

:::{prf:proof}
The theorem for the sphere says that the complement of a subset of the sphere $S^2$ that is homeomorphic to $\mathbb{S}$ has exactly two
connected components, and that the subset is the frontier of each of them. This is used here without proof. The sphere is homeomorphic to
the one-point compactification $\mathbb{C}^{+}=\mathbb{C}\cup\{\infty\}$ of the plane ({prf:ref}`thm-one-point-sphere`(2)). So
$\mathbb{C}^{+}\setminus\Gamma$ has exactly two connected components $W$ and $W'$, where $\infty\in W'$, and $\Gamma$ is the frontier of $W$
and of $W'$ in $\mathbb{C}^{+}$. The components are closed in $\mathbb{C}^{+}\setminus\Gamma$ ({prf:ref}`prop-connected-components`(2)), and
so they are also open.

The closure $W\cup\Gamma$ of $W$ in $\mathbb{C}^{+}$ is compact, and it does not contain $\infty$. So it is a compact subset of
$\mathbb{C}$. Hence $W$ is bounded, and $\Gamma$ is the frontier of $W$ in $\mathbb{C}$.

Let $W_\infty=W'\setminus\{\infty\}$. Since $W'$ is a neighbourhood of $\infty$, there is a number $s>0$ such that the set $N$ of all
$z\in\mathbb{C}$ with $|z|>s$ is contained in $W_\infty$. So $W_\infty$ is unbounded. Suppose that $W_\infty$ is the union of two disjoint
nonempty open sets $A$ and $B$. The connected set $N$ is contained in one of them, say in $A$ ({prf:ref}`prop-connected-subsets`(2)). Then
$A\cup\{\infty\}$ and $B$ are disjoint nonempty open subsets of $\mathbb{C}^{+}$ with the union $W'$, which is impossible, because $W'$ is
connected. So $W_\infty$ is connected. A point of $\Gamma$ belongs to the closure of $W'$ and has neighbourhoods that do not contain
$\infty$, and so it belongs to the closure of $W_\infty$. Hence $\Gamma$ is the frontier of $W_\infty$ in $\mathbb{C}$.

The sets $W$ and $W_\infty$ are connected, open, and disjoint, and their union is $\mathbb{C}\setminus\Gamma$. So they are the connected
components of $\mathbb{C}\setminus\Gamma$ ({prf:ref}`prop-components-clopen-partitions`(1)).
:::

:::{prf:theorem} Birkhoff's theorem on invariant curves
:label: thm-birkhoff-invariant-curve-theorem

Let $J$ be an open interval, let $F$ be a positive or a negative twist lift of the open strip $\mathbb{R}\times J$ with the period $\ell$,
and let $f$ be the homeomorphism of the annulus $\mathbb{T}_\ell\times J$ that it induces. Suppose that $f$ preserves a measure on the Borel
sets of the annulus that is finite on compact sets and positive on nonempty open sets, or that every point of the annulus is non-wandering
for $f$. Then the rotational invariant curves of $f$ are exactly the sets $p(\Gamma_\psi)$, where $\psi$ is an invariant graph of $F$. If
$F$ is a monotone twist map, then every such function $\psi$ is Lipschitz.
:::

:::{prf:proof}
If $\psi$ is an invariant graph, then $p(\Gamma_\psi)$ is a rotational invariant curve by {prf:ref}`prop-dynamics-on-an-invariant-graph`(2),
and $\psi$ is Lipschitz for a monotone twist map by {prf:ref}`thm-invariant-graphs-are-lipschitz`. Let $C$ be a rotational invariant curve
of $f$. Let $\lambda$ be a strictly increasing homeomorphism of $J$ onto $(0,\infty)$. The map

$$
\zeta(\pi_\ell(x),y)=\lambda(y)\,e^{2\pi ix/\ell}
$$

is a homeomorphism of the annulus $\mathbb{A}=\mathbb{T}_\ell\times J$ onto $\mathbb{C}\setminus\{0\}$. So $\Gamma=\zeta(C)$ is homeomorphic
to $\mathbb{S}$. Let $W_0$ be the bounded and $W_\infty$ the unbounded component of $\mathbb{C}\setminus\Gamma$
({prf:ref}`thm-jordan-curve-theorem`).

*We have $0\in W_0$.* Suppose that $0\in W_\infty$. Let $k$ be a homeomorphism of $\mathbb{S}$ onto $C$, and let $s$ be the greatest value
of $|\zeta(k(z))|$ for $z\in\mathbb{S}$. The set $W_\infty$ is open, connected, and unbounded. So it contains a path $\alpha$ from $0$ to a
point $q$ with $|q|>s$. Then $(z,t)\mapsto\zeta(k(z))-\alpha(t)$ is a homotopy in $\mathbb{C}\setminus\{0\}$ from $\zeta\circ k$ to the map
$z\mapsto\zeta(k(z))-q$. The values of the latter lie in the open disc with the centre $-q$ and the radius $|q|$. This disc is convex and
does not contain $0$, and so the map is null-homotopic in $\mathbb{C}\setminus\{0\}$ ({prf:ref}`thm-star-convex-contractible`(2)). Hence
$k=\zeta^{-1}\circ(\zeta\circ k)$ is null-homotopic in $\mathbb{A}$, which is impossible by
{prf:ref}`prop-parametrisations-of-rotational-invariant-curves`(1).

*The two domains.* Let $A_-=\zeta^{-1}(W_0)$ and $A_+=\zeta^{-1}(W_\infty)$. Since $0\in W_0$ and $W_0\cup\Gamma$ is bounded, there are
$c_0,c_1\in J$ such that $A_-$ contains all points of height less than $c_0$ and $A_+$ contains all points of height at least $c_1$. Every
point of $A_-$ is joined in $A_-$ to a point of height less than $c_0$: take a path in $W_0$ to $0$, and stop it at a point close to $0$
before it reaches $0$. Every point of $A_+$ is joined in $A_+$ to a point of height greater than $c_1$, because $W_\infty$ is path-connected
and unbounded. So $A_-$ and $A_+$ are connected, and they are the components of $\mathbb{A}\setminus C$. The homeomorphism $f$ takes
$\mathbb{A}\setminus C$ onto itself. Since $F$ preserves the ends, $f$ maps some points of $A_-$ into $A_-$. So $f(A_-)=A_-$.

Let $U=p^{-1}(A_-)$. The projection $p$ is a covering map ({prf:ref}`ex-quotient-covering-maps`(1) and
{prf:ref}`prop-covering-map-constructions`(5)). So every point of $U$ is joined in $U$ to a point of height less than $c_0$, by the lift of
a path in $A_-$ ({prf:ref}`thm-path-lifting`(1)), and the points of height less than $c_0$ form a connected set. Hence $U$ is connected. In
the same way $p^{-1}(A_+)$ is connected. By {prf:ref}`thm-jordan-curve-theorem` $C$ is contained in the closure of $A_+$. Since $p$ is open
({prf:ref}`thm-circle-topology`(1) and {prf:ref}`prop-open-quotient-maps`(2)) and continuous, $p^{-1}(C)$ is contained in the closure of
$p^{-1}(A_+)$. So $(\mathbb{R}\times J)\setminus U=p^{-1}(C)\cup p^{-1}(A_+)$ is connected ({prf:ref}`prop-connected-closure`). Moreover $U$
is open, $T(U)=U$, and $F(U)=U$, because $f(A_-)=A_-$. By {prf:ref}`thm-invariant-domains-of-twist-maps` there is a continuous function
$\varphi$ with the period $\ell$ such that $U$ is the set of the points below the graph of $\varphi$. The frontier of $U$ in
$\mathbb{R}\times J$ is the graph $\Gamma_\varphi$. Since $C$ is the frontier of $A_-$ in $\mathbb{A}$ and $p$ is open and continuous,
$p^{-1}(C)$ is the frontier of $U$. So $C=p(\Gamma_\varphi)$, and $F(\Gamma_\varphi)=\Gamma_\varphi$, because $F(U)=U$.
:::

By {prf:ref}`cor-invariant-measure-on-the-annulus` the theorem applies to every monotone twist map that is exact for a form $g\,dx$ whose
coefficient $g$ is of class $C^1$ and has a positive derivative $\partial_yg$ with the period $\ell$ in $x$. By
{prf:ref}`cor-invariant-graphs-with-the-same-rotation-number` such a map has at most one invariant graph with a given irrational rotation
number. {prf:ref}`thm-birkhoff-invariant-curve-theorem` also gives a simple criterion for the absence of rotational invariant curves.

:::{prf:example} The standard map without rotational invariant curves
:label: ex-standard-map-without-invariant-curves

Let $f_\varepsilon$ be the homeomorphism of the annulus $\mathbb{T}_1\times\mathbb{R}$ that is induced by the standard map
$S_\varepsilon(x,y)=(x+y+\varepsilon\sin(2\pi x),\ y+\varepsilon\sin(2\pi x))$.

1. For $\varepsilon=0$ the rotational invariant curves of $f_0$ are the circles $\mathbb{T}_1\times\{y\}$ with $y\in\mathbb{R}$. By
   {prf:ref}`thm-birkhoff-invariant-curve-theorem` they are given by the invariant graphs of $S_0$, because $S_0$ is exact for $y\,dx$
   ({prf:ref}`ex-exactness-of-the-standard-map`) and $f_0$ preserves a measure as in the theorem
   ({prf:ref}`cor-invariant-measure-on-the-annulus`). The constant functions are invariant graphs. Let $\psi$ be an invariant graph, and let
   $x\in\mathbb{R}$ and $y=\psi(x)$. The points $S_0^n(x,y)=(x+ny,y)$ lie on the graph. If $y$ is irrational, then the numbers $x+ny$ are
   dense modulo $1$ ({prf:ref}`thm-circle-dense-subgroups`(2)), and so $\psi$ is constant. If no value of $\psi$ is irrational, then $\psi$
   is constant as well, because its values form an interval.
1. If $|\varepsilon|>\frac1\pi$, then $f_\varepsilon$ has no rotational invariant curve. Suppose that there is one. As in (1)
   {prf:ref}`thm-birkhoff-invariant-curve-theorem` applies to $S_\varepsilon$, and so $S_\varepsilon$ has an invariant graph $\psi$. Let $G$
   be the increasing homeomorphism of {prf:ref}`prop-dynamics-on-an-invariant-graph`. For $x\in\mathbb{R}$ the numbers $G^{-1}(x)$, $x$, and
   $G(x)$ are the first coordinates of three successive points of an orbit, and by {prf:ref}`ex-generating-function-of-the-standard-map`

   $$
   G(x)+G^{-1}(x)=2x+\varepsilon\sin(2\pi x).
   $$

   The left-hand side is strictly increasing in $x$. The derivative of the right-hand side is $2+2\pi\varepsilon\cos(2\pi x)$, and this is
   negative at $x=0$ or at $x=\frac12$, because $\pi|\varepsilon|>1$. This is a contradiction.
1. Let $c\neq0$. The homeomorphism of $\mathbb{T}_1\times\mathbb{R}$ that is induced by the monotone twist map $(x,y)\mapsto(x+y,y+c)$
   preserves the area, and it has no rotational invariant curve, since it has no nonempty compact invariant set.
:::

% history

The theorem on invariant curves is in Birkhoff's memoir on the transformations of surfaces, which was printed in March 1920, in a volume of
the *Acta Mathematica* with the date 1922. The memoir considers an analytic transformation near a fixed point in the plane that preserves
the orientation and has an invariant integral $\iint Q\,du\,dv$, where $Q$ is an analytic function that is not zero at the fixed point
(Section 1, pp. 1–2 of {cite}`Birkhoff1920`). A closed curve is there the boundary of a simply connected domain (Section 42, p. 79 of
{cite}`Birkhoff1920`). In a neighbourhood of an elliptic fixed point in which the transformation turns every radial direction to one side
and its inverse turns it to the other side, every invariant curve that encloses the fixed point meets each radius in only one point, and
near each of its points it lies in an angle that does not contain the radial direction (Sections 44 and 48, pp. 85–86 and 92 of
{cite}`Birkhoff1920`). The second statement bounds the difference quotients along the curve. The proof considers the points inside the curve
that can be reached from the fixed point along a radius, and then the points that can be reached along curves which turn to one side only.
The memoir also attaches a rotation number to the curves, a notion that it ascribes to Poincaré (Sections 45 and 46, p. 88 of
{cite}`Birkhoff1920`). If two different invariant curves have a common point, then their rotation numbers are equal and rational multiples
of $2\pi$. If they are disjoint, then the outer one has the larger rotation number, provided that the angle of the rotation increases with
the radius (Section 46, pp. 89–91 of {cite}`Birkhoff1920`). The invariant integral makes this inequality strict in all cases.
{prf:ref}`thm-rotation-numbers-with-an-invariant-area` has these statements for twist lifts of open strips. Without an invariant area the
inequality is strict if one of the two numbers is irrational, as in {prf:ref}`prop-rules-for-rotation-numbers-of-invariant-graphs`(4).
Birkhoff's book of 1927 has a shorter form of the proof for the boundary of an invariant domain, together with the results on rotation
numbers (Chapter VIII, Section 5, pp. 221–225 of {cite}`Birkhoff1927`).

A paper of 1932 treats a whole annulus. It considers one-to-one analytic transformations of a closed annulus onto itself that preserve the
orientation and areas and turn every radial direction to its left, except possibly on the two boundary circles. It proves that an invariant
curve that divides the annulus into two parts and is not one of the boundary circles meets every radius exactly once, and so has an equation
$r=f(\theta)$ with a continuous function $f$ of period $2\pi$ (Sections 2 and 3, pp. 4–9 of {cite}`Birkhoff1932Curves`). The word curve has
a wide meaning there. It stands for a closed set that divides the plane into two simply connected domains such that each of its points is on
the frontier of one of them (p. 2 of {cite}`Birkhoff1932Curves`). Another paper of the same year states again the results for the
neighbourhood of a fixed point, among them that the difference quotients of $f$ are bounded and that a number that is not a rational
multiple of $2\pi$ is the rotation number of at most one invariant curve (p. 372 of {cite}`Birkhoff1932Regions`).

Katok's paper of 1982 has the Lipschitz condition without an invariant area. It treats twist homeomorphisms of $\mathbb{T}\times[0,1]$ and
closed invariant sets that are graphs of continuous functions on closed subsets of the circle, if a lift of the map preserves the order of
the first coordinates of their points. These functions have a common modulus of continuity, and they have a common Lipschitz constant if the
map is a diffeomorphism of class $C^1$ with $\partial F_1/\partial y>0$ (Propositions 1 and 2, pp. 186–187 of {cite}`Katok1982`). The proof
of {prf:ref}`thm-invariant-graphs-are-lipschitz` uses the same comparison for neighbouring points of a graph.

Herman's volume of 1983 begins with an account of Birkhoff's theory. It has the Lipschitz condition for the invariant graphs of
diffeomorphisms of class $C^1$ that turn the vertical by an angle with a positive lower bound (Chapter I, 2.2, pp. 7–9 of
{cite}`Herman1983`), and the comparison of the rotation numbers of two disjoint invariant graphs, with a strict inequality if one of them is
irrational or if the diffeomorphism preserves Lebesgue measure (Chapter I, 2.4.1–2.4.4, pp. 10–11 of {cite}`Herman1983`). The theorem on
invariant domains is proved for diffeomorphisms of $\mathbb{T}\times[0,\infty)$ that preserve a Radon measure whose support is the whole
annulus. The domain is supposed to be the interior of its closure (Chapter I, 3.1, p. 12 of {cite}`Herman1983`). The theorem on curves in
$\mathbb{T}\times\mathbb{R}$ is derived from it for diffeomorphisms that preserve the area, under a condition that allows one to change the
diffeomorphism far below the curve (Chapter I, 4.2, p. 25 of {cite}`Herman1983`). In an appendix to this chapter Fathi proves the theorem on
invariant domains for homeomorphisms of $\mathbb{T}\times[0,\infty)$ that preserve the orientation and deviate the verticals, for a domain
that consists of non-wandering points and is homeomorphic to $\mathbb{T}\times[0,\infty)$, with compact closure (p. 41 of
{cite}`Fathi1983`). The proof of {prf:ref}`thm-invariant-domains-of-twist-maps` is Fathi's, adapted to open strips. The decomposition of the
domain in {prf:ref}`lem-points-accessible-from-below` is the content of the first five lemmas there, and the two steps that exclude the
pieces on the two sides, and the proof that $\varphi$ is continuous, are in the rest of the appendix (pp. 42–46 of {cite}`Fathi1983`). That
a vertical segment cuts the domain into two parts follows there from the hypothesis that the domain is homeomorphic to
$\mathbb{T}\times[0,\infty)$ (p. 43 of {cite}`Fathi1983`); Herman uses the theorem of Jordan and Schoenflies (Chapter I, 3.5.2, p. 18 of
{cite}`Herman1983`). {prf:ref}`lem-vertical-segments-that-separate` takes the place of these arguments.

Mather's paper of 1984 states Birkhoff's theorem for diffeomorphisms of class $C^1$ of $\mathbb{T}\times\mathbb{R}$ that preserve the area,
the orientation, and the two ends and tilt the verticals to one side, for domains and for curves (Section 2, pp. 302–303 of
{cite}`Mather1984`), and applies it to the standard map $S_\varepsilon$. If $G$ is the map on an invariant graph, then
$G(x)+G^{-1}(x)=2x+\varepsilon\sin(2\pi x)$, and so the derivative of the right-hand side is positive (Sections 5–7, pp. 305–307 of
{cite}`Mather1984`). This is the argument of {prf:ref}`ex-standard-map-without-invariant-curves`(2). A comparison of the Lipschitz constants
of $G$ and $G^{-1}$ then gives more: there is no rotational invariant curve if $2\pi|\varepsilon|>\frac43$ (Section 1, p. 302, and Section
6, pp. 306–307 of {cite}`Mather1984`). Chenciner's report of 1985 states the theorem on invariant domains for twist maps of
$\mathbb{T}\times[0,1]$ and domains of non-wandering points, and adds that by Poincaré's recurrence theorem it applies to all invariant
domains if the map preserves the area (§ 2, Remark 2, p. 152 of {cite}`Chenciner1985`). The Jordan curve theorem for simple closed curves in
the sphere, from which {prf:ref}`thm-jordan-curve-theorem` is deduced here, is in the textbook of Munkres (Theorem 63.4, p. 390 of
{cite}`Munkres2000`).

% formalisation-note

Rotational invariant curves are formalised in Tau Ceti, by the Tau Ceti contributors, in the file
`TauCeti/Dynamics/Annulus/RotationalInvariantCurve.lean`, with the notion of a Jordan curve from `TauCeti/Topology/JordanCurve/Basic.lean`.
This covers {prf:ref}`def-rotational-invariant-curve` and {prf:ref}`prop-parametrisations-of-rotational-invariant-curves` and
{prf:ref}`prop-conjugation-of-rotational-invariant-curves`.

The Jordan curve theorem, {prf:ref}`thm-jordan-curve-theorem`, is formalised in Tau Ceti as well, in the files `Inside.lean` and
`JordanCurve.lean` of the folder `TauCeti/Analysis/Complex/PlaneSeparation`. The bounded component is given there as the filled hull of the
curve without the curve.

Invariant graphs, their rotation numbers, and the Lipschitz condition are formalised in Tau Ceti only for the billiard map of a strictly
convex table, the last two for a boundary curve of class $C^2$, in the files `RotationNumber.lean` and `InvariantGraph/Lipschitz.lean` of
the folder `TauCeti/Dynamics/Billiard`. Birkhoff's theorem on invariant curves and {prf:ref}`thm-rotation-numbers-with-an-invariant-area`
are not formalised in Tau Ceti or in Mathlib.
