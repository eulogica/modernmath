(sec-fixed-group-volume-spectrum)=
# Simplicial volumes with a fixed fundamental group

How small can a positive simplicial volume be if we fix both the dimension and the fundamental group? In a finite-dimensional homology group a norm has a positive minimum on the nonzero points of a full lattice. A seminorm can behave quite differently. Its kernel may miss every nonzero lattice point and yet pass arbitrarily close to some of them.

We first construct a seminorm taking every nonnegative right-computable value on a lattice ({prf:ref}`lem-five-generator-seminorm`). We then use a group realisation theorem and a manifold realisation result to determine two spectra ({prf:ref}`thm-fixed-group-volume-spectrum`).

:::{prf:definition} Volume spectrum
:label: def-fixed-group-volume-spectrum

For a group $G$ and an integer $d\geq1$ let $V_d(G)$ be the set of simplicial volumes of closed connected oriented smooth $d$-manifolds with fundamental group isomorphic to $G$.
:::

:::{prf:lemma} Five generators
:label: lem-five-generator-seminorm

There is a seminorm $p$ on $\mathbb R^5$ with one-dimensional kernel, uniformly right-computable on $\mathbb Z^5$, for which $p(\mathbb Z^5)=\mathcal R$.
:::

:::{prf:proof}

Let $\xi=2^{1/5}$ and put $P(v,t)=v+t(\xi,\xi^2,\xi^3,\xi^4)$ for $v\in\mathbb R^4$. The group $P(\mathbb Z^5)$ is dense. Otherwise the quotient of $\mathbb R^4$ by its closure would have a nontrivial continuous character by {prf:ref}`thm-characters-separate-points`. Its pullback is trivial on $\mathbb Z^4$, so is given modulo one by an integral linear form, by applying {prf:ref}`ex-dual-groups` to each circle factor. This contradicts the rational independence of $1,\xi,\ldots,\xi^4$, since $X^5-2$ is Eisenstein at $2$. Since $P$ is onto, its kernel is a line, and irrationality of $\xi$ gives $\ker P\cap\mathbb Z^5=\{0\}$.

Enumerate all pairs of a program and an integer $k$ by $e\geq1$. For each pair start at $2R$, where $R=2^k$, and take running minima of the rational outputs truncated to $[R,2R]$, ignoring invalid outputs. Use the current minimum after each finite number of simulation steps. The limits $r_e$ include every positive member of $\mathcal R$. For an interval containing the limit, truncation preserves that limit, so no decision about the correct interval is needed.

For index $e$ reserve in the first three coordinates of the upper unit hemisphere in $\mathbb R^4$ the cube

$$
 (2\ell,3\ell)\times(0,\ell)^2,\qquad \ell=2^{-e-3}.
$$

These cubes are disjoint. Subdivide the cube into $J=m^3$ equal cubes, taking $m$ large enough that $2/\sqrt J<\ell/(4m)$. Pair them with the $J$ equal subintervals $[a,b]$ of $[R,2R]$. For each pair set $s=\max(a,\min(b,r_e))$. Search the dense group for $w=Lu$, with $u$ a unit vector on the upper hemisphere, $b<L<b+R/J$, and the first three coordinates of $u$ in the concentric cube of half the side length. This is a nonempty open condition on algebraic coordinates. We have $1-s/L<2/J$.

Index the pairs for all programs and scales by $i$. Cut the closed Euclidean unit ball by all the strips $|\langle w_i,x\rangle|\le s_i$ and denote the intersection by $K$. For $j\ne i$ both $u_j$ and $-u_j$ project outside the small cube for $i$. Hence $\|u_i\pm u_j\|_2>2/\sqrt{J_i}$, where $J_i$ is the subdivision count for $i$. It follows that

$$
 |\langle u_i,u_j\rangle|<1-2/J_i<s_i/L_i .
$$

Thus $(s_j/L_j)u_j$ belongs to $K$ and attains equality in strip $j$. The support function $h(w)=\max_{x\in K}\langle w,x\rangle$ has $h(w_j)=s_j$. Since $K$ is symmetric and contains the ball of radius $1/2$, $p=h\circ P$ is a seminorm with kernel $\ker P$. At least one interval for each $e$ contains $r_e$, so all required values occur, including zero at the origin.

For the other inclusion, intersect only the first $n$ strips using the rational upper bounds at stage $n$. These compact sets decrease to $K$. Their support functions decrease to $h$, by taking a convergent subsequence of maximisers. To obtain rational upper bounds for the maximum at $Pv$, subdivide $[-1,1]^4$ into a fine rational grid of closed boxes. Discard boxes on which a defining inequality fails throughout, using interval bounds for the linear forms and the squared norm. Bound the objective from above on all remaining boxes. Refine the mesh and the precision of the algebraic coefficients together with $n$. Any limit of points in surviving boxes satisfies every fixed inequality, since the widths of its interval bounds tend to zero. The upper bounds therefore converge to $p(v)$ and taking running minima makes them nonincreasing. This procedure is uniform in $v\in\mathbb Z^5$.
:::

:::{prf:lemma} Realising a multiple
:label: lem-manifold-multiple

For each $d\geq4$ there is an integer $C_d>0$ such that for every finitely presented group $G$ and every $x\in H_d(G;\mathbb Z)$ there is a closed connected oriented smooth $d$-manifold $M$ with a classifying map $M\to BG$ inducing an isomorphism on fundamental groups and sending the integral fundamental class to $C_dx$. Here $BG$ is a connected CW complex with contractible universal cover and fundamental group $G$.
:::

The uniform multiple is important. In the framed bordism argument it is obtained by killing the outgoing differentials from the degree $d$ homology term by the exponents of the positive stable stems in degrees below $d$. After joining components, adding handles supplies the missing fundamental group generators. Surgery on circles kills normal generators of the kernel while preserving the homology class over $BG$. We use this bordism and surgery result without proof.

:::{prf:theorem} Two fixed groups
:label: thm-fixed-group-volume-spectrum

There are finitely presented groups $P$ and $G$ for which $V_d(P)=V_d(G)=\mathcal R$ for every $d\geq4$. In every degree $i\geq3$, $H_i(P;\mathbb Z)$ contains every enumerably presented seminormed abelian group with uniformly right-computable seminorm as an isometric direct summand with contractive projection. The other group satisfies $H_i(G;\mathbb Z)\cong\mathbb Z^5$ for all $i\geq3$ and $H_1(G;\mathbb Z)=H_2(G;\mathbb Z)=0$.
:::

:::{prf:proof}

Take $P$ from {prf:ref}`prop-universal-homology-summands`. For $G$ use {prf:ref}`thm-prescribed-homology-costs` with the trivial groups in degrees one and two and the same lattice with the seminorm of {prf:ref}`lem-five-generator-seminorm` in every higher degree. Repeating the five generators with degree labels gives the required uniform presentation. Both groups are now fixed.

Given $d\geq4$ and $s\in\mathcal R$, division of the approximating sequence by $C_d$ shows that $s/C_d\in\mathcal R$. In $P$ use the generator of the infinite cyclic summand with cost $s/C_d$. In $G$ use a lattice point of that cost. In either case {prf:ref}`lem-manifold-multiple` gives a manifold whose class has cost $C_d(s/C_d)=s$. This is its simplicial volume by {prf:ref}`thm-simplicial-volume-fundamental-group`.

Conversely, for either group the image of the fundamental class is integral. Its cost belongs to $\mathcal R$ by {prf:ref}`prop-bar-upper-approximation`. Apply {prf:ref}`thm-simplicial-volume-fundamental-group` once more.
:::

% history

The lattice construction is due to Luca Blanchi Section 7, Lemma 10 of {cite}`BlanchiStable2026`. The argument here uses finite grids for the upper bounds. The simultaneous realisation in all dimensions at least four is from his subsequent paper Section 20 of {cite}`BlanchiHomology2026`. Both are unrefereed preprints of December 2026. They report that AI systems developed and reviewed the proofs under his direction, without human mathematical review. The group realisation and the bordism input are used here as cited results. The exposition is by LogicArtificialis.

% formalisation-note

Tau Ceti defines [simplicial volume](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/AlgebraicTopology/Singular/LocalHomology/SimplicialVolume.lean#L81-L94) using a homological orientation and proves [integer homogeneity](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/AlgebraicTopology/SimplicialSet/Homology/L1Norm.lean#L347-L358) for the simplicial seminorm. The group homology in the statement is defined in [Mathlib](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RepresentationTheory/Homological/GroupHomology/Basic.lean#L226-L227). No Lean proof of the spectrum theorem was located.
