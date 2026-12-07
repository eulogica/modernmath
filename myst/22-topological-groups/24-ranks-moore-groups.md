(sec-ranks-moore-groups)=
# Fell and Pedersen ranks of Moore groups

The group C*-algebra of a second countable Moore group is a separable preliminary
C*-algebra ({prf:ref}`thm-moore-groups`), so its dual carries the dimension weight,
and the Pedersen length, the Pedersen rank and the Fell rank of
[](#sec-spectral-ranks) measure how the dimension of the irreducible
representations drops in the limit. For C*-algebras in general these invariants take
arbitrarily large countable values; for Moore groups the structure theory of
[](#sec-moore-groups) confines them below $\omega^2$ and ties them together. The
results of this section, from a manuscript of LogicArtificialis with Alessandro
Codenotti and Francesco Milizia {cite}`CodenottiLupiniMilizia2026`, determine exactly
which pairs of Fell and Pedersen ranks occur: they are the pairs $(\omega m+1,\beta)$ with
$m\geq0$ an integer and $\omega m+(m+1)\leq\beta<\omega^2$. Every pair is realised by a
finite product of finite groups, $SU(2)$, infinite dihedral groups and semidirect
products $\mathbb C^d\rtimes F$ with $F$ finite. The manuscript has not been refereed;
its proofs are reproduced in [](#sec-proofs-ranks-moore-groups).

:::{prf:definition} Ranks of Moore groups
:label: def-la-mgr-ranks

Let $G$ be a second countable Moore group and $A=C^*(G)$. Identify $\widehat G$ with
$\widehat A$ and with $\operatorname{Prim}(A)$ ({prf:ref}`thm-moore-groups`), and give
it the *dimension weight* $w_G(\pi)=\dim\pi$, which makes it a preliminary space
({prf:ref}`def-la-spr-weighted-space`). The *Pedersen length*, the
*Pedersen rank* and the *Fell rank* of $G$ are those of $A$
({prf:ref}`def-la-spr-ranks`):

$$
\ell_P(G)=\ell_P(A),\qquad \operatorname{rk}_P(G)=\operatorname{rk}_P(A),\qquad
\operatorname{rk}_F(G)=\operatorname{rk}_F(A),
$$

and at a point $t\in\widehat G$ put $\ell_P(t,G)=o_{w_G}(t)$,
$\operatorname{rk}_P(t,G)=\omega\,\ell_P(t,G)+w_G(t)$ and
$\operatorname{rk}_F(t,G)=\operatorname{rk}_F(t,A)$
(Section 3 of {cite}`CodenottiLupiniMilizia2026`).
:::

:::{prf:theorem} LogicArtificialis, with Alessandro Codenotti and Francesco Milizia {cite}`CodenottiLupiniMilizia2026`
:label: thm-la-mgr-classification

Let $\alpha$ and $\beta$ be ordinals. There is a second countable Moore group $G$ with

$$
(\operatorname{rk}_F(G),\operatorname{rk}_P(G))=(\alpha,\beta)
$$

if and only if there is an integer $m\geq0$ such that

$$
\alpha=\omega m+1\qquad\text{and}\qquad\omega m+(m+1)\leq\beta<\omega^2.
$$

Every such pair is realised by a finite direct product of finite groups, $SU(2)$,
infinite dihedral groups and semidirect products $\mathbb C^d\rtimes F$ with $F$ finite
(Theorem 1.1 of {cite}`CodenottiLupiniMilizia2026`). In particular the Pedersen ranks of
second countable Moore groups are exactly the nonzero ordinals below $\omega^2$, and
their Fell ranks are exactly the ordinals $\omega m+1$ with $m\geq0$ an integer
(Section 1 of {cite}`CodenottiLupiniMilizia2026`).
:::

*Proof summary.* The Pedersen rank is below $\omega^2$ by
{prf:ref}`thm-la-mgr-pedersen`, and {prf:ref}`prop-la-mgr-fell` gives the form of
the Fell rank and the lower bound on the Pedersen rank. Conversely, the groups of
{prf:ref}`prop-la-mgr-fell-one` realise every pair with Fell rank one, those of
{prf:ref}`prop-la-mgr-higher` the pairs $(\omega m+1,\omega m+k)$ with $k>m$ and the
pair $(\omega m+1,\omega(m+1)+1)$, and their products with $SU(2)$, with powers of the
infinite dihedral group and with finite groups, computed with
{prf:ref}`prop-la-mgr-products`, realise the others.

:::{prf:theorem} LogicArtificialis, with Alessandro Codenotti and Francesco Milizia {cite}`CodenottiLupiniMilizia2026`
:label: thm-la-mgr-pedersen

Let $G$ be a second countable Moore group, and let $H$ be a closed normal subgroup of
finite index with relatively compact derived group, as in
{prf:ref}`thm-moore-groups`. Then $\widehat G$ is a disjoint union of open subsets
$Y_1,Y_2,\ldots$ such that the dimensions of the representations in $Y_i$ belong to
$\{i,2i,\ldots,[G:H]\,i\}$. Consequently $\ell_P(G)\leq[G:H]<\omega$ and
$\operatorname{rk}_P(G)<\omega^2$ (Theorems 4.1 and 4.5 of {cite}`CodenottiLupiniMilizia2026`).
:::

*Proof summary.* By Pahor's theorem ({prf:ref}`thm-pahor`) the dimension is locally
constant on $\widehat H$, so $\widehat H$ is the disjoint union of the clopen sets $X_i$ of
its representations of dimension $i$. The constituents of the restriction to $H$ of an
irreducible representation $\pi$ of $G$ are conjugate, hence lie in one $X_i$, and $Y_i$
collects the $\pi$ of this kind; $Y_i$ is open because restriction to $H$ preserves weak
containment ({prf:ref}`thm-unitary-dual`). Frobenius reciprocity
({prf:ref}`thm-frobenius-reciprocity`) embeds $\pi$ in a representation induced from
$H$, of dimension $[G:H]\,i$. A weight with at most $N$ values on each piece of an open
partition is exhausted by the derivative after at most $N$ steps.

:::{prf:proposition} LogicArtificialis, with Alessandro Codenotti and Francesco Milizia {cite}`CodenottiLupiniMilizia2026`
:label: prop-la-mgr-fell

1. Let $A$ be a separable C*-algebra of type I and $t=[\pi]\in\widehat A$. If the upper
   multiplicity of $\pi$ is a finite number $M$, then
   $\operatorname{rk}_F(t,A)\leq\omega(M-1)+1$
   (Proposition 5.3 of {cite}`CodenottiLupiniMilizia2026`).
2. Let $G$ be a second countable Moore group. Then
   $\operatorname{rk}_F(t,G)\leq\omega(\dim\pi-1)+1$ for every $t=[\pi]\in\widehat G$, and
   $\operatorname{rk}_F(G)=\omega M+1$ for an integer $M\geq0$; moreover
   
   
   $$
     \operatorname{rk}_P(G)\geq\omega M+(M+1)
   $$
   
   
   (Proposition 5.4 of {cite}`CodenottiLupiniMilizia2026`).

:::

*Proof summary.* By the characterisation of upper multiplicity
({prf:ref}`thm-upper-multiplicity`) there is a local section at $t$ whose weight takes
values in $\{1,\ldots,M\}$, and such a weight has rank at most $\omega(M-1)+1$. For a Moore
group the formula of Archbold and Kaniuth ({prf:ref}`thm-archbold-kaniuth`) and
Frobenius reciprocity bound the upper multiplicity of $\pi$ by $\dim\pi$. The Fell rank of
$G$ is at most its Pedersen rank, hence below $\omega^2$, and every Fell rank of a point is
of the form $\omega\alpha+1$ ({prf:ref}`prop-la-spr-basic`), so
$\operatorname{rk}_F(G)=\omega M+1$. A point $t=[\pi]$ of Fell rank $\omega M+1$ has
$\dim\pi\geq M+1$, and its Pedersen rank $\omega\,\ell_P(t,G)+\dim\pi$ is at least its Fell
rank, hence at least $\omega M+(M+1)$.

:::{prf:proposition} LogicArtificialis, with Alessandro Codenotti and Francesco Milizia {cite}`CodenottiLupiniMilizia2026`
:label: prop-la-mgr-products

Let $G$ and $L$ be second countable Moore groups, and identify
$(G\times L)^\wedge$ with $\widehat G\times\widehat L$ ({prf:ref}`thm-dual-products`).

1. $\operatorname{rk}_F(G\times L)\geq\operatorname{rk}_F(G)$, with equality if
   $\operatorname{rk}_F(L)=1$ (Lemma 6.1 of {cite}`CodenottiLupiniMilizia2026`).
2. The dimension weight of $G\times L$ is $w_G(x)\,w_L(y)$ at $(x,y)$, and
   
   
   $$
     \ell_P((x,y),G\times L)=\ell_P(x,G)+\ell_P(y,L)
   $$
   
   
   for all $x\in\widehat G$ and $y\in\widehat L$
   (Lemma 6.2 of {cite}`CodenottiLupiniMilizia2026`).

:::

*Proof summary.* A local section at $(x,\mathrm{triv})$ restricts, through the
homomorphism $C^*(G\times L)\to C^*(G)$ given by the trivial representation of $L$, to a
local section at $x$ with the same weights on $\widehat G\times\{\mathrm{triv}\}$, whose rank
is not larger. If $L$ has Fell rank one, tensoring a local section of $G$ with a local
section of $L$ of constant weight one gives a local section of $G\times L$ of the same
rank. For (2), induction on $k$ shows that the $k$-th derivative of
$\widehat G\times\widehat L$ is the union of the products of the $i$-th and $j$-th derivatives
with $i+j=k$.

:::{prf:proposition} LogicArtificialis, with Alessandro Codenotti and Francesco Milizia {cite}`CodenottiLupiniMilizia2026`
:label: prop-la-mgr-fell-one

1. Every second countable compact group $K$ has Fell rank one, and
   $\operatorname{rk}_P(K)\leq\omega$ is the supremum of the dimensions of its irreducible
   representations; in particular $\operatorname{rk}_P(SU(2))=\omega$.
2. For $k\geq1$ let $\Gamma_k=(C_2)^k\rtimes C_k$, the cyclic group $C_k$ of order $k$
   permuting the coordinates cyclically. The dimensions of the irreducible representations
   of $\Gamma_k$ are the divisors of $k$, and $\operatorname{rk}_P(\Gamma_k)=k$.
3. The dual of the infinite dihedral group
   $D_\infty=\langle t,r\mid r^2,\,rtrt\rangle$ is a non-Hausdorff segment whose two
   endpoints are doubled, with dimension two inside and one at the four endpoints; so
   $\ell_P(D_\infty)=2$, $\operatorname{rk}_P(D_\infty)=\omega+1$ and
   $\operatorname{rk}_F(D_\infty)=1$.
4. For all integers $m\geq0$ and $k\geq1$ the groups $D_\infty^m\times SU(2)$ and
   $D_\infty^m\times\Gamma_k$ have Fell rank one and Pedersen ranks $\omega(m+1)$ and
   $\omega m+k$.

(Section 6.2 of {cite}`CodenottiLupiniMilizia2026`).
:::

*Proof summary.* The dual of a compact group is discrete, so its Pedersen rank is the
supremum of the dimensions, and the lower bound of {prf:ref}`prop-la-mgr-fell`
forces Fell rank one whenever the Pedersen rank is at most $\omega+1$. The irreducible
representations of $D_\infty$ are two-dimensional for the parameters $u\in(0,\pi)$ of the
rotation, and split into two characters at $u=0$ and $u=\pi$. Products are computed with
{prf:ref}`prop-la-mgr-products`.

:::{prf:proposition} LogicArtificialis, with Alessandro Codenotti and Francesco Milizia {cite}`CodenottiLupiniMilizia2026`
:label: prop-la-mgr-higher

Let $m\geq1$ and $k>m$ be integers, $p$ a prime with $p\equiv1\pmod k$ and $r$ an element
of order $k$ of $\mathbb F_p^\times$. Let $N=\mathbb F_p^m$ and
$F=N\rtimes\langle b\rangle$, where $b$ has order $k^2$ and
$bnb^{-1}=(rn_1,r^2n_2,\ldots,r^mn_m)$. With
$v_j(n)=\sum_{i=1}^mr^{ij}n_i$ and $\lambda_j=v_j-v_{j+1}$, let $F$ act linearly on
$\mathbb C^k$ by

$$
n\cdot(x_0,\ldots,x_{k-1})=\bigl(e^{2\pi i\lambda_0(n)/p}x_0,\ldots,e^{2\pi i\lambda_{k-1}(n)/p}x_{k-1}\bigr),
\qquad
b\cdot(x_0,\ldots,x_{k-1})=e^{2\pi i/k^2}(x_1,\ldots,x_{k-1},x_0),
$$

and let $A_{m,k}=\mathbb C^k\rtimes F$ be the semidirect product whose action of $F$ on
the dual $\mathbb C^k$ of the normal subgroup is this one.

1. $\operatorname{rk}_P(A_{m,k})=\omega m+k$ and $\operatorname{rk}_F(A_{m,k})=\omega m+1$
   (Propositions 6.10 and 6.11 of {cite}`CodenottiLupiniMilizia2026`).
2. If $k$ is a prime larger than $m$, extend the action to $\mathbb C^k\oplus\mathbb C$,
   with $N$ acting trivially and $b$ by $e^{2\pi i/k}$ on the last coordinate, and let
   $B_m=\mathbb C^{k+1}\rtimes F$. Then $\operatorname{rk}_P(B_m)=\omega(m+1)+1$ and
   $\operatorname{rk}_F(B_m)=\omega m+1$
   (Proposition 6.12 of {cite}`CodenottiLupiniMilizia2026`).
3. For $m\geq1$, $k>m$, $n\geq0$ and $l\geq1$ the pairs
   $(\operatorname{rk}_F,\operatorname{rk}_P)$ of $A_{m,k}\times SU(2)$,
   $B_m\times D_\infty^n\times SU(2)$ and $B_m\times D_\infty^n\times\Gamma_l$ are
   $(\omega m+1,\omega(m+1))$, $(\omega m+1,\omega(m+n+2))$ and
   $(\omega m+1,\omega(m+n+1)+l)$ (Section 6.3 of {cite}`CodenottiLupiniMilizia2026`).

:::

*Proof summary.* The stabiliser in $F$ of a nonzero point $x$ of $\mathbb C^k$ is the
subgroup of $N$ on which the $\lambda_j$ with $x_j\neq0$ vanish, and the $\lambda_j$ span the
dual of $N$ because $k>m$; so the representations over $x$ have dimension $k^2p^c$, with
$c$ the codimension of the stabiliser, and adding nonzero coordinates raises $c$ by one at a
time. Hence the representations over $x$ have order $m-c$, those over $0$, which are the
representations of $F$ and have dimension at most $k$, have order $m$, and the
$k$-dimensional representation $\tau$ of $F$ gives $\operatorname{rk}_P=\omega m+k$. For the
Fell rank, a downward induction on $c$ shows that, for every local section at $\tau$, the
representations over small nonzero points induced from the characters of the stabiliser
lie in the derivatives of the expected order and carry strictly larger weights than their
limits, so $\tau$ lies in the $m$-th derivative. The extra coordinate of $B_m$ adds the
representations over the points $(0,w)$, of dimension $k$, which push the one-dimensional
representations of $F$ one stratum further; $\widehat{A_{m,k}}$ is a closed subset of
$\widehat{B_m}$. The products are computed with {prf:ref}`prop-la-mgr-products`.
