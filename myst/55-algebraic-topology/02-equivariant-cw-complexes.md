(sec-equivariant-cw-complexes)=
# Equivariant CW complexes

An equivariant CW complex is a space with a continuous action of a topological group that is built from orbits times discs, attached by
maps that commute with the action. For example, the group with two elements acts on the sphere $S^n$ by $x\mapsto-x$, and the sphere is
built from two points, two open arcs, two open half-spheres, and so on, where the action exchanges the two cells of each dimension. Maps that commute with the action are
constructed on such a complex by choosing them on one cell of each orbit.

This page contains the following statements.

- {prf:ref}`def-equivariant-map`: $G$-spaces, $G$-maps, fixed point sets, and $G$-homotopies.
- {prf:ref}`def-g-cw-complex`: $G$-CW complexes.
- {prf:ref}`prop-g-cw-discrete`: for a discrete group they are CW complexes, and so are their orbit spaces.
- {prf:ref}`ex-free-cyclic-spheres`: spheres with free actions of finite cyclic groups.
- {prf:ref}`thm-equivariant-extension`: a $G$-map on a subcomplex extends if the fixed point sets of the target are sufficiently connected.
- {prf:ref}`cor-maps-from-free-complexes`: maps from free $G$-CW complexes.
- {prf:ref}`thm-equivariant-cellular-approximation`: $G$-maps are homotopic to cellular ones.
- {prf:ref}`thm-free-g-approximation`: for every space with an action of a discrete group there is a weak homotopy equivalence to it from a free
  $G$-CW complex.
- {prf:ref}`cor-universal-free-space`: contractible spaces with a free action.
- {prf:ref}`thm-illman-triangulation`: smooth manifolds with a smooth action of a compact Lie group are $G$-CW complexes.

These constructions are used in [](#sec-borsuk-ulam) for theorems of Borsuk–Ulam type and in [](#sec-infinite-loop-spaces). Actions of compact Lie groups on discs, which
are made into $G$-CW complexes by {prf:ref}`thm-illman-triangulation`, are used in [](#sec-inductive-limits). Actions are left actions, and $e$ is the identity of a group.
The disc $D^k$, the sphere $S^{k-1}$, and CW complexes are as in [](#sec-homotopy-groups).

## Definitions and examples

:::{prf:definition} $G$-space
:label: def-equivariant-map

Let $G$ be a topological group. A *$G$-space* is a topological space $X$ with a continuous action $G\times X\to X$, $(g,x)\mapsto gx$. A
*$G$-map* between $G$-spaces is a continuous map $f$ with $f(gx)=gf(x)$ for all $g\in G$ and $x\in X$. For a subgroup $H$ of $G$ let
$X^H=\{x\in X:hx=x\text{ for every }h\in H\}$. A *$G$-homotopy* between two $G$-maps $X\to Y$ is a homotopy $h$ between them such that every map $h_t$ is a $G$-map. The action
is *free* if $gx\neq x$ for all $x\in X$ and all $g\in G$ different from $e$.
:::

:::{prf:definition} $G$-CW complex
:label: def-g-cw-complex

Let $G$ be a Hausdorff topological group. A *$G$-CW complex* is a $G$-space $K$ with $G$-invariant subspaces $K_0\subseteq K_1\subseteq\cdots$ whose union is $K$, such that the following
holds, where $K_{-1}=\emptyset$.

1. For every $n\geq0$ there are a family $(H_j)_{j\in J_n}$ of closed subgroups of $G$ and $G$-maps
   $\varphi_j\colon G/H_j\times S^{n-1}\to K_{n-1}$, where $G$ acts on $G/H_j\times D^n$ by $g(xH_j,s)=(gxH_j,s)$, such that $K_n$ is the quotient of the topological sum of
   $K_{n-1}$ and of the spaces $G/H_j\times D^n$ in which every point of $G/H_j\times S^{n-1}$ is identified with its image under $\varphi_j$.
2. A set $A\subseteq K$ is closed if $A\cap K_n$ is closed in $K_n$ for every $n$.

The image of $G/H_j\times(D^n\setminus S^{n-1})$ in $K$ is a *cell of type $G/H_j$ and dimension $n$*, and the map $\Phi_j\colon G/H_j\times D^n\to K$ is its characteristic map. A *subcomplex* is a
closed $G$-invariant subspace $L$ that is a union of cells such that $\Phi_j(G/H_j\times D^n)\subseteq L$ for each of these cells. The complex is *finite* if it has finitely many cells, its
*dimension* is the supremum of the dimensions of the cells, and it is *free* if all its cells are of type $G/\{e\}$.
:::

A $G$-map $\varphi\colon G/H\times S^{n-1}\to X$ to a $G$-space is determined by the continuous map $s\mapsto\varphi(eH,s)$ from $S^{n-1}$ to $X^H$, and every continuous map $\psi\colon S^{n-1}\to X^H$ arises in
this way, from the map $(gH,s)\mapsto g\psi(s)$. The same holds for $D^n$ in the place of $S^{n-1}$. If $G$ is the trivial group, $G$-CW complexes are the CW complexes of
{prf:ref}`def-cw-complex`.

:::{prf:proposition} Discrete groups
:label: prop-g-cw-discrete

Let $G$ be a discrete group and $K$ a $G$-CW complex.

1. The space $K$ is a CW complex whose cells of dimension $n$ are the sets $\Phi_j(\{gH_j\}\times(D^n\setminus S^{n-1}))$, and $G$ permutes the cells. If $G$ and the complex $K$ are finite, the CW complex is finite.
2. The orbit space $K/G$ is a CW complex with one cell of dimension $n$ for every cell of dimension $n$ of the $G$-CW complex $K$.
3. If the complex $K$ is free, the action of $G$ on $K$ is free.
:::

:::{prf:proof}
(i) Since $G/H_j$ is discrete, $G/H_j\times D^n$ is a topological sum of discs. So $K_n$ is obtained from $K_{n-1}$ by attaching discs along continuous maps $S^{n-1}\to K_{n-1}$, and the assertion follows by
induction from {prf:ref}`thm-cw-attaching`(i).

(ii) The projection $K_n\to K_n/G$ is an open map, and the orbit space of $G/H_j\times D^n$ is $D^n$. So $K_n/G$ is the quotient of the topological sum of $K_{n-1}/G$ and discs $D^n$ in which $s\in S^{n-1}$ is
identified with the orbit of $\varphi_j(eH_j,s)$. A set $A\subseteq K/G$ is closed if its intersections with the sets $K_n/G$ are closed, because the same holds in $K$. Now apply
{prf:ref}`thm-cw-attaching`(i) again.

(iii) Every point $x$ of $K$ has the form $\Phi_j(h,s)$ with $h\in G$ and $s\in D^n\setminus S^{n-1}$, where $(h,s)$ is determined by $x$. Since $g\Phi_j(h,s)=\Phi_j(gh,s)$, the equation $gx=x$ implies $g=e$.
:::

:::{prf:example} Free actions of cyclic groups on spheres
:label: ex-free-cyclic-spheres

(i) Let $C_2=\{e,a\}$ act on $S^n$ by $ax=-x$. Identify $S^{k-1}$ with the set of the points of $S^k$ whose last coordinate is $0$. The open half-spheres of $S^k\setminus S^{k-1}$ are exchanged by $a$. So $S^k$ is obtained from
$S^{k-1}$ by attaching one cell $C_2\times D^k$, whose characteristic map sends $(e,s)$ to $(s,\sqrt{1-\|s\|^2})$. Hence $S^n$ is a free $C_2$-CW complex with one cell of each dimension $0,1,\dots,n$.

(ii) Let $m\geq2$ and let $C_m$ be a cyclic group of order $m$ with generator $a$. Let $n\geq1$, and let $q_1,\dots,q_n$ be integers that are coprime to $m$. Put $\zeta=e^{2\pi i/m}$. The group $C_m$ acts freely on
$S^{2n-1}=\{z\in\mathbb{C}^n:\|z\|=1\}$ by

$$
a(z_1,\dots,z_n)=(\zeta^{q_1}z_1,\dots,\zeta^{q_n}z_n).
$$

This is a free $C_m$-CW complex with one cell of each dimension $0,1,\dots,2n-1$. To see this, identify $S^{2k-1}$ with the set of the points of $S^{2n-1}$ with $z_{k+1}=\dots=z_n=0$. Let $k\geq1$, where $S^{-1}=\emptyset$. The points of
$S^{2k-1}\setminus S^{2k-3}$ are those with $z_k\neq0$. The number $\zeta^{q_k}$ is a primitive $m$-th root of unity, so $a$ permutes cyclically the $m$ points and the $m$ open arcs into which the $m$-th roots of unity divide the circle, and the action of
$C_m$ on the set of these points, and on the set of these arcs, is free and transitive. The set of the points of $S^{2k-1}\setminus S^{2k-3}$ for which $z_k/|z_k|$ is an $m$-th root of unity is one free cell of dimension $2k-2$, with characteristic map

$$
(e,s)\mapsto\bigl(s,\sqrt{1-\|s\|^2},0,\dots,0\bigr),\qquad s\in D^{2k-2}\subseteq\mathbb{C}^{k-1}.
$$

The other points of $S^{2k-1}\setminus S^{2k-3}$ form one free cell of dimension $2k-1$. For its characteristic map, let $B$ be the set of the $(s,\theta)\in D^{2k-2}\times[0,2\pi/m]$, which is homeomorphic to $D^{2k-1}$, and let $\overline B$ be the quotient of $B$ in which
$(s,\theta)$ and $(s,\theta')$ are identified if $\|s\|=1$. The space $\overline B$ is also homeomorphic to $D^{2k-1}$, by a map that sends the image of the boundary of $B$ to the sphere, and the map
$(s,\theta)\mapsto(s,e^{i\theta}\sqrt{1-\|s\|^2},0,\dots,0)$ on $B$ defines a map on $\overline B$, which is the characteristic map on $\{e\}\times D^{2k-1}$.
:::

## Extension of equivariant maps

:::{prf:theorem} Extension of $G$-maps
:label: thm-equivariant-extension

Let $G$ be a Hausdorff topological group, $L$ a subcomplex of a $G$-CW complex $K$, and $X$ a $G$-space. Suppose that for every cell of $K$ of type $G/H$ and dimension $n$ that is not contained in $L$ the space $X^H$ is not empty and, if $n\geq1$,
it is $(n-1)$-connected. Then every $G$-map $L\to X$ extends to a $G$-map $K\to X$.
:::

:::{prf:proof}
We extend a $G$-map $f$ to the subspaces $L\cup K_n$ by induction on $n$, where $K_{-1}=\emptyset$. Let $f$ be defined on $L\cup K_{n-1}$, and let $\Phi\colon G/H\times D^n\to K$ be the characteristic map of a cell of dimension $n$ that is not contained in $L$. The map
$s\mapsto f(\Phi(eH,s))$ is a continuous map from $S^{n-1}$ to $X^H$. By assumption and by {prf:ref}`prop-extension-over-discs` it has a continuous extension $F\colon D^n\to X^H$. For $n=0$ this is a point of $X^H$. The $G$-map
$(gH,s)\mapsto gF(s)$ on $G/H\times D^n$ agrees with $f\circ\Phi$ on $G/H\times S^{n-1}$, so we can define $f$ on the cell by $f(\Phi(gH,s))=gF(s)$. The $G$-map on $L\cup K_n$ that is obtained in this way is continuous, since $L\cup K_n$ has the quotient
topology of the topological sum of $L\cup K_{n-1}$ and of the spaces $G/H\times D^n$ for these cells. Indeed, let $A\subseteq L\cup K_n$ have closed inverse images in these spaces. Then $A\cap L$ and $A\cap K_{n-1}$ are closed in $K$. For a cell of dimension $n$ in $L$ the inverse image of $A$ under the characteristic map is that of $A\cap L$, so it is closed as well. Hence $A\cap K_n$ is closed in $K_n$, and
$A=(A\cap L)\cup(A\cap K_n)$ is closed. The map on $K$ is continuous by (ii) of {prf:ref}`def-g-cw-complex`.
:::

:::{prf:corollary} Maps from free complexes
:label: cor-maps-from-free-complexes

Let $G$ be a discrete group, $K$ a free $G$-CW complex, and $X$ a $G$-space. Suppose that $X$ is weakly contractible, or that $X$ is $n$-connected and the dimension of $K$ is at most $n+1$, where $n\geq0$.

1. There is a $G$-map $K\to X$, and every $G$-map from a subcomplex of $K$ to $X$ extends to $K$.
2. If $X$ is weakly contractible, or if the dimension of $K$ is at most $n$, any two $G$-maps $K\to X$ are $G$-homotopic.
:::

:::{prf:proof}
(i) This is {prf:ref}`thm-equivariant-extension`, since $X^{\{e\}}=X$. For the first assertion take the empty subcomplex.

(ii) The space $K\times[0,1]$, with the action on the first factor, is a free $G$-CW complex. Its cells are the products of the cells of $K$ with $\{0\}$, $\{1\}$, and $(0,1)$. The cells outside the subcomplex $K\times\{0,1\}$ have dimension at most $n+1$. Apply (i) to the $G$-map
on $K\times\{0,1\}$ that is given by the two maps.
:::

:::{prf:theorem} Cellular $G$-maps
:label: thm-equivariant-cellular-approximation

Let $G$ be a discrete group and $f\colon K\to M$ a $G$-map between $G$-CW complexes. Then $f$ is $G$-homotopic to a cellular $G$-map, that is, to a $G$-map $g$ with $g(K_n)\subseteq M_n$ for every $n$. The theorem is given here without proof.
:::

## Approximation by free complexes

:::{prf:theorem} Approximation by free complexes
:label: thm-free-g-approximation

Let $G$ be a discrete group and $X$ a $G$-space. There are a free $G$-CW complex $K$ and a $G$-map $\kappa\colon K\to X$ that is a weak homotopy equivalence.
:::

:::{prf:proof}
Let $f\colon M\to X$ be a continuous map and $n\geq0$. We say that $f$ has property $(n)$ if for all $q$ with $0\leq q\leq n$ and all continuous maps $u\colon S^{q-1}\to M$ and $v\colon D^q\to X$ with $v=f\circ u$ on $S^{q-1}$ there is a continuous extension
$\tilde u\colon D^q\to M$ of $u$ such that $f\circ\tilde u$ is homotopic to $v$ relative to $S^{q-1}$.

*Construction.* We construct free $G$-CW complexes $K_0\subseteq K_1\subseteq\cdots$, where $K_n$ has dimension at most $n$ and is a subcomplex of $K_{n+1}$, and $G$-maps $\kappa_n\colon K_n\to X$ that extend one another. Let $K_{-1}=\emptyset$. Given $\kappa_{n-1}$, let $J$ be the set of the pairs
$(u,v)$ of continuous maps $u\colon S^{n-1}\to K_{n-1}$ and $v\colon D^n\to X$ with $v=\kappa_{n-1}\circ u$ on $S^{n-1}$. Let $K_n$ be obtained from $K_{n-1}$ by attaching for every $(u,v)\in J$ a free cell $G\times D^n$ along the $G$-map $(g,s)\mapsto gu(s)$, and let $\kappa_n$ map the
point $(g,s)$ of this cell to $gv(s)$. For $n=0$ this means that $K_0$ is the discrete space $G\times X$ and that $\kappa_0(g,x)=gx$.

*The map $\kappa_n$ has property $(n)$.* We use induction on $n$. Let $0\leq q\leq n$, and let $u\colon S^{q-1}\to K_n$ and $v\colon D^q\to X$ be as above. The sphere $S^{q-1}$ is a CW complex of dimension at most $n-1$. By {prf:ref}`thm-cw-attaching`(ii) there is a homotopy $(u_t)$ from $u$ to a map
$u_1$ with values in the skeleton $K_{n-1}$ of $K_n$. The homotopy $(\kappa_n\circ u_t)$ extends to a homotopy $(v_t)$ from $v$ to a map $v_1$ on $D^q$ ({prf:ref}`thm-cw-homotopy-extension`). There is an extension $\tilde u_1\colon D^q\to K_n$ of $u_1$ such that $\kappa_n\circ\tilde u_1$ is homotopic to $v_1$ relative to
$S^{q-1}$. If $q<n$, this holds by induction, already with values in $K_{n-1}$. If $q=n$, then $(u_1,v_1)\in J$, and the map $s\mapsto(e,s)$ to the corresponding cell is an extension of $u_1$ with $\kappa_n\circ\tilde u_1=v_1$. The maps $u_{1-t}$ on the sphere of radius $1$ and $\tilde u_1$ on the disc give an extension of $u$:
let $\tilde u(s)=\tilde u_1(2s)$ if $\|s\|\leq\frac12$ and $\tilde u(s)=u_{2-2\|s\|}(s/\|s\|)$ otherwise. Then $\kappa_n\circ\tilde u$ is homotopic relative to $S^{q-1}$ to the map that is formed in the same way from $v_1$ and $\kappa_n\circ u_{2-2\|s\|}=v_{2-2\|s\|}$. The latter is $w_1$ for the homotopy $(w_t)_{0\leq t\leq1}$ on $D^q$ with
$w_t(s)=v_t((1+t)s)$ if $(1+t)\|s\|\leq1$ and $w_t(s)=v_{(1+t)(1-\|s\|)}(s/\|s\|)$ if $(1+t)\|s\|\geq1$. Both formulas give $v_t(s/\|s\|)$ if $(1+t)\|s\|=1$. Since $w_0=v$ and $w_t=v$ on $S^{q-1}$ for every $t$, the map $w_1$ is homotopic to $v$ relative to $S^{q-1}$.

*Conclusion.* Let $K$ be the union of the complexes $K_n$, a free $G$-CW complex, and let $\kappa\colon K\to X$ be the $G$-map that extends the maps $\kappa_n$. Every compact subset of $K$ is contained in some $K_n$ ({prf:ref}`prop-cw-basic`(ii)), so $\kappa$ has property $(n)$ for every $n$. We show that it is a weak homotopy
equivalence. Let $z\in K$. For $n\geq1$ let $v\colon D^n\to X$ be continuous with $v=\kappa(z)$ on $S^{n-1}$. With the constant map $u=z$ we obtain $\tilde u\colon D^n\to K$ with $\tilde u=z$ on $S^{n-1}$ whose composition with $\kappa$ is homotopic to $v$ relative to $S^{n-1}$. So $\pi_n(K,z)\to\pi_n(X,\kappa(z))$ is surjective.
Let $w\colon[0,1]^n\to K$ be continuous with $w=z$ on the boundary, and let $\kappa\circ w$ be homotopic to the constant map relative to the boundary. The homotopy is a continuous map on $[0,1]^{n+1}$ whose restriction to the boundary is the composition of $\kappa$ with a map $u$ to $K$, which is $w$ on one face and $z$ on the others. The extension of $u$ to
$[0,1]^{n+1}$ is a homotopy from $w$ to a constant map, relative to $\partial[0,1]^n$. So the homomorphism is injective. For $n=0$, property $(0)$ says that every point of $X$ is joined by a path to a point of $\kappa(K)$, and property $(1)$ says that two points of $K$ lie in the same path component if their images do.
:::

:::{prf:corollary} Universal free spaces
:label: cor-universal-free-space

Let $G$ be a discrete group. There is a contractible free $G$-CW complex $EG$. Every free $G$-CW complex has a $G$-map to $EG$, and any two such maps are $G$-homotopic. If $G$ is finite, the orbit space $BG=EG/G$ is a path-connected CW complex, its fundamental group is
isomorphic to $G$, and $\pi_n(BG)$ is trivial for $n\geq2$.
:::

:::{prf:proof}
Apply {prf:ref}`thm-free-g-approximation` to a space with one point. The complex $K$ is weakly contractible, and it is a CW complex, so it is contractible ({prf:ref}`cor-contractible-cw`(ii)). Let $EG=K$. The second statement is {prf:ref}`cor-maps-from-free-complexes`. Let $G$ be
finite. By {prf:ref}`prop-g-cw-discrete` the space $BG$ is a CW complex and the action of $G$ on $EG$ is free. The homotopy groups are given by {prf:ref}`thm-covering-homotopy`.
:::

## Smooth actions of compact Lie groups

:::{prf:theorem} Smooth $G$-manifolds
:label: thm-illman-triangulation

Let $G$ be a compact Lie group and $M$ a smooth manifold, Hausdorff and second countable, with or without boundary, with a smooth action of $G$. Then the $G$-space $M$ has the structure of a $G$-CW complex. The theorem is given here without proof.
:::

% history

Whitehead introduced CW complexes in 1949 {cite:p}`Whitehead1949`. Bredon developed equivariant obstruction theory for finite groups in lecture notes of 1967 on equivariant cohomology ({cite}`Bredon1967`; pp. 121 and 161 of {cite}`tomDieck1987`), and Illman studied equivariant singular homology and cohomology for actions of compact Lie groups in 1972 ({cite}`Illman1972`; p. 161 of {cite}`tomDieck1987`). In the
book of tom Dieck of 1987 the notion of a $G$-CW complex is attributed to Matumoto and Illman (Section II.1 of {cite}`tomDieck1987`). Illman proved in 1983 that smooth manifolds with smooth actions of compact Lie groups have equivariant triangulations {cite:p}`Illman1983`.

The text follows tom Dieck for the definitions and the extension of maps. The proof of {prf:ref}`thm-free-g-approximation` is the usual construction of approximations by CW complexes (Theorem 8.6.1 of {cite}`tomDieck2008`), carried out with free orbits of cells. The spheres of {prf:ref}`ex-free-cyclic-spheres` are used by
Codenotti, Geiß, and Lupini in a manuscript of December 2026 on fixed points in flows, which has not been refereed (Example 2.4 of {cite}`CodenottiGeissLupini2026`).
