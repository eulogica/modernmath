(sec-borsuk-ulam)=
# The Borsuk–Ulam theorem

The Borsuk–Ulam theorem says that every continuous map from the sphere of dimension $n$ to the Euclidean space of dimension $n$
takes the same value at two opposite points. For example, if the temperature and the pressure on the surface of the Earth are
continuous functions, then at every moment there are two opposite points where both of them agree. The theorem is a statement on
free actions of the group with two elements, and it has a generalisation to all finite groups: a highly connected space with an action of a
nontrivial finite group has no equivariant map to a free complex of small dimension.

This page contains the following statements.

- {prf:ref}`thm-cellular-chain-complex`: the cellular chain complex of a finite CW complex.
- {prf:ref}`def-lefschetz-number`: Lefschetz numbers.
- {prf:ref}`prop-lefschetz-number`: Lefschetz numbers are integers that are computed on chains, and the Lefschetz number of a
  null-homotopic map is $1$.
- {prf:ref}`thm-equivariant-lefschetz`: the Lefschetz number of an equivariant map on a free complex is divisible by the order of the
  group.
- {prf:ref}`thm-dold`: the Borsuk–Ulam theorem for finite groups.
- {prf:ref}`cor-borsuk-ulam`: the classical Borsuk–Ulam theorem and its version for closed coverings of a sphere.
- {prf:ref}`lem-cyclic-shift-sphere`: the sphere of the reduced regular representation of a cyclic group of prime order.
- {prf:ref}`thm-orbit-coincidence`: coincidences of a map to a Euclidean space along the orbits of a cyclic group.

These theorems are used in [](#sec-torsion-fixed-points) to find fixed points in compact spaces on which a topological group acts. Homotopies
and CW complexes are defined in [](#sec-homotopy-groups), and $G$-CW complexes in [](#sec-equivariant-cw-complexes).

## Lefschetz numbers

A *chain complex* $C$ is a sequence of abelian groups $C_k$, for $k\geq0$, with homomorphisms $\partial_k\colon C_k\to C_{k-1}$ for $k\geq1$ such that
$\partial_k\circ\partial_{k+1}=0$. Its *homology groups* are the groups $H_k(C)=\ker\partial_k/\operatorname{im}\partial_{k+1}$, where $\partial_0=0$. A *chain map* $C\to C'$ is a
sequence of homomorphisms $C_k\to C'_k$ that commute with the homomorphisms $\partial_k$, and it induces homomorphisms $H_k(C)\to H_k(C')$. If the groups $C_k$ are
finitely generated and free, then $C\otimes\mathbb{Q}$ is the complex of the vector spaces $C_k\otimes\mathbb{Q}$.

:::{prf:theorem} Cellular chain complex
:label: thm-cellular-chain-complex

To every finite CW complex $K$ one can associate a chain complex $C(K)$ and to every continuous map $f\colon K\to M$ of finite CW complexes with $f(K_n)\subseteq M_n$ for all $n$ a
chain map $f_*\colon C(K)\to C(M)$, such that the following holds. The theorem is given here without proof.

1. The group $C_k(K)$ is free abelian, with a basis that consists of one element $[e]$ for every cell $e$ of dimension $k$.
2. One has $(\mathrm{id}_K)_*=\mathrm{id}$ and $(f\circ g)_*=f_*\circ g_*$.
3. If $f\colon K\to M$ is a homeomorphism that maps every cell of $K$ onto a cell of $M$, then $f_*[e]=\pm[f(e)]$ for every cell $e$.
4. If $f$ and $g$ are homotopic, they induce the same homomorphisms $H_k(C(K)\otimes\mathbb{Q})\to H_k(C(M)\otimes\mathbb{Q})$.
:::

Recall that a continuous map $f\colon K\to M$ with $f(K_n)\subseteq M_n$ for all $n$ is called cellular, and that every continuous map $K\to M$ is homotopic to a cellular map
({prf:ref}`thm-cw-attaching`(ii)).

:::{prf:definition} Lefschetz number
:label: def-lefschetz-number

Let $K$ be a finite CW complex and $f\colon K\to K$ a continuous map. Let $g\colon K\to K$ be a cellular map that is homotopic to $f$. The *Lefschetz number* of $f$ is

$$
L(f)=\sum_{k\geq0}(-1)^k\operatorname{tr}\bigl(g_*\mid H_k(C(K)\otimes\mathbb{Q})\bigr).
$$

By {prf:ref}`thm-cellular-chain-complex`(iv) it does not depend on the choice of $g$, and homotopic maps have the same Lefschetz number.
:::

:::{prf:proposition} Computation of Lefschetz numbers
:label: prop-lefschetz-number

Let $K$ be a finite CW complex.

1. If $g\colon K\to K$ is cellular, then $L(g)=\sum_{k\geq0}(-1)^k\operatorname{tr}(g_*\mid C_k(K))$. In particular the Lefschetz number of every continuous map $K\to K$ is an
   integer.
2. If $K$ is not empty and $f\colon K\to K$ is null-homotopic, then $L(f)=1$.
:::

:::{prf:proof}
(i) Let $C_k=C_k(K)\otimes\mathbb{Q}$, let $Z_k$ be the kernel of $\partial_k$ on $C_k$, and let $B_k$ be the image of $\partial_{k+1}$. The map $g_*$ preserves these subspaces. The trace is additive: if
an endomorphism of a finite-dimensional vector space preserves a subspace, its trace is the sum of the traces on the subspace and on the quotient. Since $\partial_k$ induces an isomorphism of $C_k/Z_k$ onto $B_{k-1}$ that
commutes with $g_*$, where $B_{-1}=0$, and since $H_k=Z_k/B_k$, we get

$$
\operatorname{tr}(g_*\mid C_k)=\operatorname{tr}(g_*\mid B_{k-1})+\operatorname{tr}(g_*\mid B_k)+\operatorname{tr}(g_*\mid H_k).
$$

In the alternating sum over $k$ the traces on the spaces $B_k$ cancel. The trace of $g_*$ on the free abelian group $C_k(K)$ is an integer.

(ii) Let $f$ be homotopic to the constant map with value $x$. The map from a one-point complex to $K$ with value $x$ is homotopic to a cellular map, so there is a path from $x$ to a cell $v$ of dimension $0$. So $f$ is homotopic to the
constant map $c$ with value $v$. We have $c=i\circ r$, where $r\colon K\to\{v\}$ and $i\colon\{v\}\to K$ are cellular. On homology with rational coefficients
$\operatorname{tr}(i_*r_*)=\operatorname{tr}(r_*i_*)$, and $r\circ i$ is the identity of the one-point complex, whose homology is $\mathbb{Q}$ in degree $0$ and vanishes in the other degrees. So $L(f)=1$.
:::

:::{prf:theorem} Lefschetz numbers of equivariant maps
:label: thm-equivariant-lefschetz

Let $G$ be a finite group, $K$ a finite free $G$-CW complex, and $h\colon K\to K$ a $G$-map. Then the integer $L(h)$ is divisible by the order of $G$.
:::

:::{prf:proof}
By {prf:ref}`thm-equivariant-cellular-approximation` we may assume that $h$ is cellular. The elements of $G$ act on $K$ by homeomorphisms that permute the cells, so $G$ acts on $C_k(K)$, and $h_*$ commutes
with this action. Let $e_1,\dots,e_r$ be cells that represent the orbits of cells of dimension $k$, each of them once. Since the complex is free, the cells $ge_i$ with $g\in G$ and $1\leq i\leq r$ are distinct, and
they are all the cells of dimension $k$. By {prf:ref}`thm-cellular-chain-complex`(iii) the elements $g_*[e_i]$ form a basis of $C_k(K)$. Let $c_i$ be the coefficient of $[e_i]$ in $h_*[e_i]$ for this basis. The coefficient of
$g_*[e_i]$ in $h_*g_*[e_i]=g_*h_*[e_i]$ is $c_i$ as well, since $g_*$ permutes the basis. So the trace of $h_*$ on $C_k(K)$ is $|G|(c_1+\dots+c_r)$. The assertion follows from
{prf:ref}`prop-lefschetz-number`(i).
:::

## Theorems of Borsuk–Ulam type

:::{prf:theorem} Borsuk–Ulam theorem for finite groups
:label: thm-dold

Let $G$ be a finite group with more than one element, let $n\geq0$, let $X$ be an $n$-connected $G$-space, and let $Y$ be a finite free $G$-CW complex of dimension at most $n$. Then there is no $G$-map $X\to Y$.
:::

:::{prf:proof}
Suppose that $f\colon X\to Y$ is a $G$-map. Since $X$ is not empty, $Y$ is not empty. By {prf:ref}`cor-maps-from-free-complexes`(i) there is a $G$-map $\gamma\colon Y\to X$, and $\gamma$ is null-homotopic by
{prf:ref}`cor-contractible-cw`(i). So the $G$-map $h=f\circ\gamma\colon Y\to Y$ is null-homotopic, and $L(h)=1$ by {prf:ref}`prop-lefschetz-number`(ii). But $L(h)$ is divisible by $|G|>1$ by
{prf:ref}`thm-equivariant-lefschetz`.
:::

:::{prf:corollary} Borsuk–Ulam theorem
:label: cor-borsuk-ulam

Let $m$ and $n$ be integers with $n\geq0$.

1. If $m>n$, there is no continuous map $f\colon S^m\to S^n$ with $f(-x)=-f(x)$ for all $x\in S^m$.
2. For every continuous map $f\colon S^n\to\mathbb{R}^n$ there is a point $x\in S^n$ with $f(x)=f(-x)$.
3. If $S^n$ is the union of closed sets $A_1,\dots,A_{n+1}$, then one of these sets contains two points $x$ and $-x$.
:::

:::{prf:proof}
(i) The group $C_2$ acts on both spheres by $x\mapsto-x$. The sphere $S^m$ is $n$-connected by {prf:ref}`thm-spheres-connected`, and $S^n$ is a finite free $C_2$-CW complex of dimension $n$ by
{prf:ref}`ex-free-cyclic-spheres`(i). Apply {prf:ref}`thm-dold`.

(ii) For $n=0$ there is nothing to prove. Let $n\geq1$. If $f(x)\neq f(-x)$ for all $x$, then $x\mapsto(f(x)-f(-x))/\|f(x)-f(-x)\|$ is a map $S^n\to S^{n-1}$ as in (i), which does not exist.

(iii) If $n=0$, the set $A_1$ is $S^0$. Let $n\geq1$. If some $A_i$ is empty, it can be replaced by a set with one point. Let $d_i(x)$ be the distance of $x$ from $A_i$. By (ii) there is $x\in S^n$ with $d_i(x)=d_i(-x)$ for $1\leq i\leq n$. If one of
these numbers is $0$, then $x$ and $-x$ are in the closed set $A_i$. Otherwise neither $x$ nor $-x$ is in $A_1\cup\dots\cup A_n$, so both are in $A_{n+1}$.
:::

:::{prf:lemma} Sphere of the reduced regular representation
:label: lem-cyclic-shift-sphere

Let $p$ be a prime number, $C_p$ a cyclic group of order $p$ with generator $a$, and $m\geq1$. Let $C_p$ act on

$$
V=\bigl\{(v_j)_{j\in\mathbb{Z}/p}\in(\mathbb{R}^m)^p:\textstyle\sum_jv_j=0\bigr\}
$$

by $(av)_j=v_{j+1}$, and let $S(V)$ be the set of the vectors of length $1$ in $V$.

1. If $p=2$, the $C_2$-space $S(V)$ is isomorphic to $S^{m-1}$ with the action $ax=-x$. If $p$ is odd and $n=m(p-1)/2$, it is isomorphic to $S^{2n-1}\subseteq\mathbb{C}^n$ with an action
   $a(z_1,\dots,z_n)=(\zeta^{q_1}z_1,\dots,\zeta^{q_n}z_n)$, where $\zeta=e^{2\pi i/p}$ and $q_1,\dots,q_n\in\{1,\dots,\frac{p-1}2\}$.
2. The $C_p$-space $S(V)$ is isomorphic to a finite free $C_p$-CW complex of dimension $m(p-1)-1$.
3. Let $X$ be a $C_p$-space and $F\colon X\to\mathbb{R}^m$ a continuous map with $F(ax)\neq F(x)$ for every $x\in X$. Then there is a $C_p$-map $X\to S(V)$.
:::

:::{prf:proof}
(i) If $p=2$, then $V=\{(v,-v):v\in\mathbb{R}^m\}$, and $v\mapsto(v,-v)/\sqrt2$ is an isomorphism of $S^{m-1}$ onto $S(V)$. Let $p$ be odd. For $v\in V$ and $k\in\mathbb{Z}/p$ let $\hat v_k=\sum_j\zeta^{-jk}v_j\in\mathbb{C}^m$. Then
$v_j=\frac1p\sum_k\zeta^{jk}\hat v_k$. We have $\hat v_0=0$, and $\hat v_{-k}$ is the complex conjugate of $\hat v_k$. So the linear map

$$
T\colon V\to(\mathbb{C}^m)^{(p-1)/2},\qquad Tv=(\hat v_k)_{1\leq k\leq(p-1)/2},
$$

is injective. Both spaces have real dimension $m(p-1)$, so $T$ is bijective. Moreover $\widehat{(av)}_k=\sum_j\zeta^{-jk}v_{j+1}=\zeta^k\hat v_k$. Hence $T$ is an isomorphism of $C_p$-spaces onto
$(\mathbb{C}^m)^{(p-1)/2}=\mathbb{C}^n$, where $a$ multiplies every coordinate by one of the numbers $\zeta^k$ with $1\leq k\leq\frac{p-1}2$. This action preserves the length of vectors, so $v\mapsto Tv/\|Tv\|$ is an isomorphism of
$S(V)$ onto $S^{2n-1}$. Its inverse is $z\mapsto T^{-1}z/\|T^{-1}z\|$.

(ii) This follows from (i) and {prf:ref}`ex-free-cyclic-spheres`.

(iii) For $x\in X$ let $u(x)=(F(a^{j+1}x)-F(a^jx))_{j\in\mathbb{Z}/p}$. The sum of the components of $u(x)$ is $0$, the component with index $0$ is not $0$, and
$u(ax)_j=F(a^{j+2}x)-F(a^{j+1}x)=u(x)_{j+1}$. So $x\mapsto u(x)/\|u(x)\|$ is a $C_p$-map from $X$ to $S(V)$.
:::

:::{prf:theorem} Coincidences along orbits
:label: thm-orbit-coincidence

Let $p$ be a prime number, $C_p$ a cyclic group of order $p$ with generator $a$, and $m\geq1$. Let $X$ be a $C_p$-space that is $(m(p-1)-1)$-connected, for instance a weakly contractible one. For every continuous map $F\colon X\to\mathbb{R}^m$ there is a point $x\in X$ with
$F(ax)=F(x)$.
:::

:::{prf:proof}
Otherwise there is a $C_p$-map from $X$ to a finite free $C_p$-CW complex of dimension $m(p-1)-1$, by {prf:ref}`lem-cyclic-shift-sphere`. This contradicts {prf:ref}`thm-dold`.
:::

For $p=2$ and $X=S^m$ with $ax=-x$ this is {prf:ref}`cor-borsuk-ulam`(ii). The theorem does not say that the action of $C_p$ on $X$ is free. If it is not, a point $x$ with $ax=x$ satisfies the conclusion for every $F$.

% history

Borsuk presented the classical theorem, without proofs, at the International Congress of Mathematicians in Zürich in 1932, and published it with proofs
in 1933 (p. 177 of {cite}`Borsuk1933`). The paper shows first that a continuous map $f\colon S^n\to S^n$ with $f(-x)=-f(x)$ for all $x$ is essential: every
map in its component of the space of continuous maps $S^n\to S^n$ is surjective. The statements (ii) and (iii) of {prf:ref}`cor-borsuk-ulam` are
deduced from this (Sätze I–III, p. 178 of {cite}`Borsuk1933`), and the deduction of (ii) contains (i) for $m=n+1$, to which the general case reduces by
restriction to a sphere of dimension $n+1$ (p. 188 of {cite}`Borsuk1933`). Borsuk says that (ii) had been conjectured by Ulam (p. 178 of {cite}`Borsuk1933`), and
that (iii) is also in a treatise of Lusternik and Schnirelmann of 1930, with a different proof (p. 190 of {cite}`Borsuk1933`).

Dold gave in 1983 a short proof for free actions of all finite groups {cite:p}`Dold1983`, and remarked that the domain can be any
$n$-connected space with a free action, and that the range can be any paracompact space of dimension at most $n$ with a free action. The text follows Dold's argument, with cellular chains in the place of fixed point indices. The facts on cellular
chains are taken from the book of tom Dieck {cite:p}`tomDieck2008`, which also contains several equivalent forms of the classical theorem.

{prf:ref}`thm-orbit-coincidence` is taken from the proof of a theorem on fixed points in a manuscript of Codenotti, Geiß, and Lupini of December 2026, which has not been refereed {cite:p}`CodenottiGeissLupini2026`.
