(sec-locally-finite-support)=
# Functions with locally finite support

The zeros and poles of a meromorphic function on an open subset $U$ of the complex plane, with their orders, are described by an integer-valued function on $U$ that vanishes outside a closed discrete subset of $U$. Such functions are called divisors. This page studies the functions on a topological space with this property, with values in any set that has a distinguished element $0$. The condition is that every point of $U$ has a neighbourhood in which the function is different from $0$
at only finitely many points.

For $T_1$ spaces the condition says that the set of the points where the function is not $0$ is closed and discrete in $U$, and for weakly locally compact spaces it says that this set has only finitely many points in every compact subset of $U$ ({prf:ref}`prop-locally-finite-support`). The condition is also useful for spaces that are not $T_1$ spaces, such as the sober spaces of algebraic geometry, where the functions correspond to algebraic cycles ({prf:ref}`ex-algebraic-cycles`). If the values belong to
a lattice-ordered abelian group, then so do these functions ({prf:ref}`prop-locally-finite-support-operations`). They can be restricted, glued, truncated, and pushed forward along suitable maps ({prf:ref}`thm-locally-finite-pushforward`).

Abelian groups are written additively, also if they are ordered. The results of [](#sec-l-groups) on lattice-ordered groups are used in this notation; in particular $a^+=a\vee0$ and $a^-=(-a)\vee0$ for an element $a$ of a lattice-ordered abelian group. Rings are associative and have a unit.

:::{prf:definition} Function with locally finite support
:label: def-locally-finite-support

Let $X$ be a topological space, $U\subseteq X$, and let $M$ be a set with a distinguished element $0$, for example an abelian group. For a function $D\colon X\to M$ we put
$$
S(D)=\{x\in X:D(x)\ne0\}.
$$
The function $D$ has *locally finite support within* $U$ if $S(D)\subseteq U$ and every point of $U$ has a neighbourhood $V$ in $X$ such that $V\cap S(D)$ is finite. The set of these functions is denoted by $L_U(X,M)$.

For $U=X$ we say that $D$ has *locally finite support*, and we write $L(X,M)$ for $L_X(X,M)$. So $D$ belongs to $L(X,M)$ if and only if the family $(\{x\})_{x\in S(D)}$ of subsets of $X$ is locally finite.
:::

The set $S(D)$ is the support of $D$ if no closure is taken. For real-valued continuous functions the support is usually the closure of this set, as on [](#sec-partitions-of-unity).

:::{prf:proposition} Criteria
:label: prop-locally-finite-support

Let $X$ be a topological space, $U\subseteq X$, let $M$ be a set with a distinguished element $0$, and let $D\colon X\to M$ be a function with $S(D)\subseteq U$.

1. The function $D$ belongs to $L_U(X,M)$ if and only if its restriction to the subspace $U$ belongs to $L(U,M)$. So the restriction of functions to $U$ is a bijection from $L_U(X,M)$ onto $L(U,M)$.
1. If $D\in L_U(X,M)$ and $K\subseteq U$ is compact, then $K\cap S(D)$ is finite. In particular $S(D)$ is finite if $U$ is compact. Conversely, if the subspace $U$ is weakly locally compact and $K\cap S(D)$ is finite for every compact set $K\subseteq U$, then $D\in L_U(X,M)$.
1. If $X$ is a $T_1$ space, the following are equivalent: $D\in L_U(X,M)$; $S(D)$ is a closed and discrete subset of the subspace $U$; the set $\{x\in X:D(x)=0\}$ is codiscrete within $U$. If they hold and $U$ is closed in $X$, then $S(D)$ is closed in $X$.

:::

:::{prf:proof}
(1) The neighbourhoods of a point $z\in U$ in the subspace $U$ are the sets $V\cap U$, where $V$ is a neighbourhood of $z$ in $X$, and $(V\cap U)\cap S(D)=V\cap S(D)$. Every function on $U$ is the restriction of exactly one function on $X$ that is $0$ on $X\setminus U$.

(2) By (1) we may assume that $U=X$. The first claim is {prf:ref}`prop-locally-finite-compact`(1) for the family $(\{x\})_{x\in S(D)}$. For the last claim let $V$ be a compact neighbourhood of a point $z\in U$ in $U$. By assumption $V\cap S(D)$ is finite.

(3) By (1), and since subspaces of $T_1$ spaces are $T_1$ spaces, the first two conditions are equivalent by {prf:ref}`prop-closed-discrete-subsets`(1). Since $S(D)$ is the set of the points of $U$ at which $D$ is not $0$, the first and the third condition are equivalent by {prf:ref}`prop-codiscrete-sets`(5). A closed subset of a closed subspace is closed in the whole space.
:::

:::{prf:proposition} Operations on the values
:label: prop-locally-finite-support-operations

Let $X$ be a topological space and $U\subseteq X$.

1. Let $M$, $M'$, and $N$ be sets with distinguished elements $0$, and let $\varphi\colon M\times M'\to N$ be a map with $\varphi(0,0)=0$. If $D\in L_U(X,M)$ and $E\in L_U(X,M')$, then the function $x\mapsto\varphi(D(x),E(x))$ belongs to $L_U(X,N)$. In particular, if $\psi\colon M\to N$ is a map with $\psi(0)=0$, then $\psi\circ D\in L_U(X,N)$ and $S(\psi\circ D)\subseteq S(D)$.
1. If $M$ is an abelian group, then $L_U(X,M)$ is a subgroup of the group of all functions $X\to M$.
1. Let $M$ be a partially ordered abelian group. With the order in which $D\le E$ if and only if $D(x)\le E(x)$ for all $x\in X$, $L_U(X,M)$ is a partially ordered abelian group. If $M$ is lattice-ordered, then so is $L_U(X,M)$, and for $D,E\in L_U(X,M)$ and $x\in X$
   $$
   (D\vee E)(x)=D(x)\vee E(x),\quad(D\wedge E)(x)=D(x)\wedge E(x),\quad D^+(x)=D(x)^+,\quad D^-(x)=D(x)^-.
   $$
1. Let $M$ be a lattice-ordered abelian group, $D,E\in L_U(X,M)$, and $n\in\mathbb{N}$. Then $D=D^+-D^-$ and $D^+\wedge D^-=0$. Moreover $(D+E)^+\le D^++E^+$, $(D+E)^-\le D^-+E^-$, $(nD)^+=nD^+$, and $(nD)^-=nD^-$.

:::

:::{prf:proof}
(1) If $\varphi(D(x),E(x))\ne0$, then $x\in S(D)\cup S(E)$. For $z\in U$ let $V$ and $W$ be neighbourhoods of $z$ such that $V\cap S(D)$ and $W\cap S(E)$ are finite. Then $V\cap W$ is a neighbourhood of $z$ that contains only finitely many points of $S(D)\cup S(E)$. For the second claim we apply this to $M'=\{0\}$ and $E=0$.

(2) The constant function $0$ belongs to $L_U(X,M)$, and (1) applies to the subtraction $M\times M\to M$.

(3) The order is compatible with the addition, because this holds at every point. If $M$ is lattice-ordered, the functions $x\mapsto D(x)\vee E(x)$ and $x\mapsto D(x)\wedge E(x)$ belong to $L_U(X,M)$ by (1), and they are the least upper bound and the greatest lower bound of $D$ and $E$. The last two equalities follow, since $D^+=D\vee0$ and $D^-=(-D)\vee0$.

(4) This is {prf:ref}`prop-positive-negative-parts` for the lattice-ordered group $L_U(X,M)$. The claims on $(D+E)^-$ and $(nD)^-$ follow from those on $(-D-E)^+$ and $(-nD)^+$, and the case $n=0$ is clear.
:::

:::{prf:proposition} Restriction and gluing
:label: prop-locally-finite-support-restriction

Let $X$ be a topological space, $V\subseteq U\subseteq X$, and $M$ an abelian group. For $D\in L_U(X,M)$ let $D|_V\colon X\to M$ be the function that is equal to $D$ on $V$ and to $0$ on $X\setminus V$.

1. The map $L_U(X,M)\to L_V(X,M)$, $D\mapsto D|_V$, is well defined and a group homomorphism. If $W\subseteq V$, then $(D|_V)|_W=D|_W$. If $M$ is partially ordered, the map preserves the order. If $M$ is lattice-ordered, it preserves least upper bounds and greatest lower bounds of two elements, and in particular $(D|_V)^+=D^+|_V$ and $(D|_V)^-=D^-|_V$.
1. Let $(U_i)_{i\in I}$ be a family of open sets with union $U$, and let $D_i\in L_{U_i}(X,M)$ for every $i\in I$ such that $D_i|_{U_i\cap U_j}=D_j|_{U_i\cap U_j}$ for all $i,j\in I$. There is exactly one $D\in L_U(X,M)$ with $D|_{U_i}=D_i$ for every $i\in I$.

So the groups $L_U(X,M)$, for the open subsets $U$ of $X$, with the restriction maps, form a sheaf of abelian groups on $X$.
:::

:::{prf:proof}
(1) We have $S(D|_V)=S(D)\cap V$. A point of $V$ has a neighbourhood that contains only finitely many points of $S(D)$, and hence of $S(D|_V)$. The other claims hold at every point of $X$.

(2) The function $D$ must be equal to $D_i$ on $U_i$ for every $i$, and to $0$ on $X\setminus U$. By assumption this defines a function $D\colon X\to M$. Let $z\in U_i$ and let $V$ be a neighbourhood of $z$ such that $V\cap S(D_i)$ is finite. As $U_i$ is open, $V\cap U_i$ is a neighbourhood of $z$, and $(V\cap U_i)\cap S(D)\subseteq V\cap S(D_i)$ is finite.
:::

:::{prf:proposition} Point functions
:label: prop-locally-finite-support-points

Let $X$ be a topological space, $U\subseteq X$, and $M$ an abelian group. For $x\in X$ and $m\in M$ let $m[x]\colon X\to M$ be the function with the value $m$ at $x$ and the value $0$ at all other points. We write $[x]$ for $1[x]\colon X\to\mathbb{Z}$.

1. If $x\in U$, then $m[x]\in L_U(X,M)$. If $D\in L_U(X,M)$ and $S(D)$ is finite, then $D=\sum_{x\in S(D)}D(x)[x]$.
1. If $U$ is compact, then $L_U(X,M)$ consists of all functions $D\colon X\to M$ for which $S(D)$ is a finite subset of $U$. In particular $L_U(X,\mathbb{Z})$ is then the free abelian group on $U$, with the basis $([x])_{x\in U}$.
1. Let $D\in L_U(X,\mathbb{Z})$ with $D\ge0$ and $D\neq0$. There is $x\in U$ with $[x]\le D$. So the functions $[x]$ with $x\in U$ are the minimal elements of $\{D\in L_U(X,\mathbb{Z}):D\ge0,\ D\ne0\}$.

:::

:::{prf:proof}
(1) The set $S(m[x])$ is contained in $\{x\}$. Both sides of the equation have the same value at every point.

(2) If $S(D)$ is a finite subset of $U$, then $D\in L_U(X,M)$. The converse is {prf:ref}`prop-locally-finite-support`(2). For $M=\mathbb{Z}$ it follows with (1) that every element of $L_U(X,\mathbb{Z})$ is a linear combination of functions $[x]$ with $x\in U$. Its coefficients are its values, so they are uniquely determined.

(3) Let $x\in S(D)$. Then $x\in U$ and $D(x)\ge1$, and hence $[x]\le D$. If $0\le E\le[x]$ and $E\ne0$, then $E(x)=1$ and $E$ is $0$ at all other points, so $E=[x]$. Therefore $[x]$ is minimal, and by the first claim there are no other minimal elements.
:::

:::{prf:proposition} Truncation
:label: prop-locally-finite-support-truncation

Let $X$ be a topological space, $U\subseteq X$, $M$ a totally ordered abelian group, and $m\in M$ with $m\ge0$. For $D\in L_U(X,M)$ let $D\wedge m$ be the function $x\mapsto\min(D(x),m)$.

1. We have $D\wedge m\in L_U(X,M)$ and $D\wedge m\le D$. If $D\ge0$, then $D\wedge m\ge0$. If $m>0$, then $S(D\wedge m)=S(D)$.
1. The map $D\mapsto D\wedge m$ preserves the order, and least upper bounds and greatest lower bounds of two elements. If $n\in M$ and $n\ge0$, then $(D\wedge m)\wedge n=D\wedge\min(m,n)$.

:::

:::{prf:proof}
Since $\min(0,m)=0$, {prf:ref}`prop-locally-finite-support-operations`(1) shows that $D\wedge m\in L_U(X,M)$. If $m>0$ and $a\in M$, then $\min(a,m)=0$ if and only if $a=0$. The other claims hold at every point, because $\min(a,m)\le a$, because the map $a\mapsto\min(a,m)$ from the totally ordered set $M$ to $M$ preserves the order and hence maxima and minima, and because $\min(\min(a,m),n)=\min(a,\min(m,n))$.
:::

For $M=\mathbb{Z}$ and $D\ge0$ the function $D\wedge1$ is the characteristic function of $S(D)$. If $D$ describes the zeros of a holomorphic function with their orders, then $D\wedge1$ describes the zeros without their orders.

:::{prf:definition} Pushforward
:label: def-locally-finite-pushforward

Let $f\colon X\to Y$ be a map between topological spaces. We say that $f$ has *property* (P) if every point of $Y$ has a neighbourhood $V$ such that $f^{-1}(V)$ is contained in a compact subset of $X$.

Let $f$ have property (P), and let $w\colon X\to R$ be a function to a ring $R$. The *pushforward* of $D\in L(X,R)$ along $f$ with the *weight* $w$ is the function
$$
f_*^wD\colon Y\to R,\qquad y\mapsto\sum_{x\in f^{-1}(y)}D(x)w(x).
$$
The sum is over the points $x\in f^{-1}(y)$ with $D(x)\ne0$. There are only finitely many of them by (P) and {prf:ref}`prop-locally-finite-support`(2). If $w(x)=1$ for all $x\in X$, we write $f_*D$ for $f_*^wD$.
:::

:::{prf:proposition} Maps with property (P)
:label: prop-locally-finite-pushforward-maps

Let $X$, $Y$, and $Z$ be topological spaces.

1. Every spectral map to a prespectral space, every proper map to a weakly locally compact space, and every map from a compact space has property (P).
1. If $f\colon X\to Y$ and $g\colon Y\to Z$ have property (P), then so has $g\circ f$.

:::

:::{prf:proof}
(1) In a prespectral space every point has a compact open neighbourhood $V$, and if $f$ is spectral, then $f^{-1}(V)$ is compact. If $f$ is proper and $V$ is a compact neighbourhood of $y\in Y$, then $f^{-1}(V)$ is compact by {prf:ref}`prop-proper-map-compact`. The last claim is clear.

(2) Let $z\in Z$. There are a neighbourhood $W$ of $z$ and a compact set $K\subseteq Y$ with $g^{-1}(W)\subseteq K$. The set $K$ is covered by the interiors of finitely many sets $V_1,\dots,V_n\subseteq Y$ for which there are compact sets $K_j\subseteq X$ with $f^{-1}(V_j)\subseteq K_j$. Hence
$$
(g\circ f)^{-1}(W)\subseteq f^{-1}(K)\subseteq K_1\cup\dots\cup K_n,
$$
and this union is compact by {prf:ref}`prop-compact-sets`(1).
:::

:::{prf:theorem} Pushforward of functions with locally finite support
:label: thm-locally-finite-pushforward

Let $f\colon X\to Y$ be a map between topological spaces with property (P), $R$ a ring, and $w\colon X\to R$ a function.

1. For every $D\in L(X,R)$ the pushforward $f_*^wD$ belongs to $L(Y,R)$, and $S(f_*^wD)\subseteq f(\{x\in S(D):w(x)\neq0\})$. The map $L(X,R)\to L(Y,R)$, $D\mapsto f_*^wD$, is a homomorphism of left $R$-modules.
1. We have $(\mathrm{id}_X)_*D=D$ for every $D\in L(X,R)$, if $\mathrm{id}_X$ has property (P). Let $g\colon Y\to Z$ be a map to a topological space with property (P) and $v\colon Y\to R$ a function. For every $D\in L(X,R)$
   $$
   g_*^v(f_*^wD)=(g\circ f)_*^uD,\qquad\text{where }u(x)=w(x)v(f(x))\text{ for }x\in X.
   $$
1. If $X$ is compact, then for every $D\in L(X,R)$
   $$
   \sum_{y\in Y}(f_*^wD)(y)=\sum_{x\in X}D(x)w(x),
   $$
   where both sums have only finitely many summands that are not $0$.

:::

:::{prf:proof}
(1) If $(f_*^wD)(y)\ne0$, there is $x\in f^{-1}(y)$ with $D(x)w(x)\neq0$. This proves the claim on $S(f_*^wD)$. Let $y\in Y$ and let $V$ be a neighbourhood of $y$ such that $f^{-1}(V)$ is contained in a compact set $K\subseteq X$. By {prf:ref}`prop-locally-finite-support`(2) the set $K\cap S(D)$ is finite. If $y'\in V\cap S(f_*^wD)$, then $y'=f(x)$ for some $x\in S(D)$, and $x\in f^{-1}(V)\subseteq K$. So $V\cap S(f_*^wD)$ is contained in the
finite set $f(K\cap S(D))$. For $D,E\in L(X,R)$ and $y\in Y$ the values of $f_*^wD$, $f_*^wE$, and $f_*^w(D+E)$ at $y$ do not change if the sums are taken over the finite set $f^{-1}(y)\cap(S(D)\cup S(E))$. So the map is additive, and it commutes with the multiplication by elements of $R$ from the left.

(2) The first claim is clear. Let $z\in Z$. The set $F$ of the points $x\in(g\circ f)^{-1}(z)$ with $D(x)\ne0$ is finite, because $g\circ f$ has property (P) by {prf:ref}`prop-locally-finite-pushforward-maps`(2). In the sum
$$
g_*^v(f_*^wD)(z)=\sum_{y\in g^{-1}(z)}\Bigl(\sum_{x\in f^{-1}(y)}D(x)w(x)\Bigr)v(y)
$$
only the points $y\in f(F)$ and $x\in F$ contribute. So it is a finite sum, and it is equal to $\sum_{x\in F}D(x)w(x)v(f(x))$.

(3) The set $S(D)$ is finite by {prf:ref}`prop-locally-finite-support`(2), and by (1) so is $S(f_*^wD)$. The right-hand side is the sum of the numbers $(f_*^wD)(y)$ over the finitely many points $y\in f(S(D))$.
:::

:::{prf:example} Zeros of holomorphic functions
:label: ex-locally-finite-support

1. Let $D\colon\mathbb{R}\to\mathbb{Z}$ be the function with $D(\frac1n)=1$ for every integer $n\ge1$ and with the value $0$ at all other points. It has locally finite support within $(0,\infty)$, and $S(D)$ is infinite. It does not have locally finite support within $\mathbb{R}$, because every neighbourhood of $0$ contains infinitely many points of $S(D)$.
1. Let $U\subseteq\mathbb{C}$ be open, and let $h\colon U\to\mathbb{C}$ be a holomorphic function that is not identically $0$ on any nonempty open subset of $U$. By the power series expansion of $h$ at $z\in U$ there are $k\in\mathbb{N}$ and a holomorphic function $g$ in a neighbourhood of $z$ with $g(z)\ne0$ and $h(t)=(t-z)^kg(t)$ for all $t$ near $z$. The number $k$ is the order $\operatorname{ord}_z(h)$ of $h$ at $z$. As $g$ has no zeros near $z$, the point $z$ has a neighbourhood in which
   $h$ has no other zeros. So the function $(h)\colon\mathbb{C}\to\mathbb{Z}$ with $(h)(z)=\operatorname{ord}_z(h)$ for $z\in U$ and $(h)(z)=0$ for $z\in\mathbb{C}\setminus U$ belongs to $L_U(\mathbb{C},\mathbb{Z})$, and $S((h))$ is the set of the zeros of $h$. If $h_1$ and $h_2$ are two such functions, then $(h_1h_2)=(h_1)+(h_2)$. For example, for $h(z)=\sin(\pi z)$ on $\mathbb{C}$ the function $(h)$ is $1$ at the integers and $0$ at all other points.
1. Let $n\ge1$ and let $f\colon\mathbb{C}\to\mathbb{C}$ be the map $z\mapsto z^n$. The inverse images of closed discs with centre $0$ are closed discs, so $f$ has property (P). We have $f_*[z]=[z^n]$ for every $z\in\mathbb{C}$. So if $a\in\mathbb{C}$ is not $0$ and $D$ is the sum of the functions $[z]$ for the $n$ solutions $z$ of $z^n=a$, then $f_*D=n[a]$.

:::

:::{prf:example} Algebraic cycles
:label: ex-algebraic-cycles

1. Let $X$ be a topological space. An open set $V\subseteq X$ meets the closure $\overline{\{x\}}$ of a point $x\in X$ if and only if $x\in V$. So for a function $D\colon X\to\mathbb{Z}$ we have $D\in L(X,\mathbb{Z})$ if and only if the family $(\overline{\{x\}})_{x\in S(D)}$ is locally finite. If $X$ is sober, then $x\mapsto\overline{\{x\}}$ is a bijection from $X$ onto the set of the irreducible closed subsets of $X$ ({prf:ref}`prop-sober-criteria`). Hence $L(X,\mathbb{Z})$ is
   isomorphic to the group of the formal sums $\sum_Zn_ZZ$ over the irreducible closed subsets $Z$ of $X$, with $n_Z\in\mathbb{Z}$, for which the family of the sets $Z$ with $n_Z\ne0$ is locally finite.
1. In algebraic geometry these sums, on suitable schemes $X$, are called *cycles*, and if only sets $Z$ of codimension $1$ occur, they are called *Weil divisors*. The pushforward of a cycle along a proper morphism $f\colon X\to Y$ is a pushforward as in {prf:ref}`def-locally-finite-pushforward`. Its weight at the point $x$ with $Z=\overline{\{x\}}$ is the degree of $Z$ over $f(Z)$ if these two sets have the same dimension, and $0$ otherwise.
1. Let $X=\mathbb{N}$ with the topology whose closed sets are $X$ and the finite subsets of $X\setminus\{0\}$. This is a compact space, since every nonempty open set has a finite complement. The function $[0]$ belongs to $L(X,\mathbb{Z})$, but $S([0])=\{0\}$ is not closed, because $\overline{\{0\}}=X$. So the hypothesis in {prf:ref}`prop-locally-finite-support`(3) that $X$ is a $T_1$ space cannot be omitted.

:::

% history

On a compact Riemann surface the divisors are the elements of the free abelian group on the
points. On open subsets of the surface one takes sums that are locally finite, and one obtains the
sheaf of divisors, which is isomorphic to the quotient of the sheaf of nonzero meromorphic
functions by the sheaf of holomorphic functions without zeros (Section 9 of {cite}`McMullen2026`).
In algebraic geometry, cycles and Weil divisors are defined as locally finite formal sums of
irreducible closed subsets on schemes that need not be compact, and the pushforward along proper
morphisms is functorial (Tags 02QR, 0BE2, 02R3, and 02R5 of {cite}`StacksProject`).

% formalisation-note

Functions with locally finite support are formalised in Mathlib, in the files `Topology/LocallyFinsupp.lean` by Stefan Kebekus and `Topology/LocallyFinsupp/Pushforward.lean` by Raphael Douglas Giles. The second file treats the pushforward along spectral maps to prespectral spaces, and names algebraic cycles as its purpose. The functoriality in {prf:ref}`thm-locally-finite-pushforward`(2) and the gluing in {prf:ref}`prop-locally-finite-support-restriction`(2) are not in these files.
