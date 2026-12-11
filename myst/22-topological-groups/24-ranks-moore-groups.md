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

(sec-proofs-ranks-moore-groups)=
## Proofs: Fell and Pedersen ranks of Moore groups

This subsection and the seven that follow reproduce, from the manuscript of
LogicArtificialis with Alessandro Codenotti and Francesco Milizia
{cite}`CodenottiLupiniMilizia2026`, in the version supplied by its authors on 4 December
2026, the proofs of the results stated above. The text is that of the manuscript, with
British spelling: its sections appear as subsections, its macros are expanded and its
labels renamed. Of its introduction only the definition of Moore groups and the remarks
around its main result are kept: its main result is
{prf:ref}`thm-la-mgr-classification`, which is not stated again, and the proof that the
manuscript gives of it is its proof; the sentence that reads off the possible ranks from
the theorem is left out. Its citations of
{cite}`LupiniPreliminary2026` refer to the current version of that preprint, and a sentence
pointing to other definitions of Fell spaces in an earlier version of it is left out. The
last subsection derives the other statements of [](#sec-ranks-moore-groups) from
those of the manuscript. Where the encyclopaedia requires every result to be proved or
sourced, the text is amended: the source of {prf:ref}`lem-mgr-equivalent-subalgebra`,
which the manuscript names in its text, is named in its header; the argument for
{prf:ref}`thm-mgr-pedersen-rank-bound`, which the manuscript gives after the proof of
{prf:ref}`thm-mgr-pedersen-length-bound`, is written as its proof;
{prf:ref}`lem-mgr-order-rank-bounds` receives a proof, marked as added; and the proof of
{prf:ref}`thm-la-mgr-classification` ends with the deduction, marked as added, of its
last assertion, which the manuscript states after the theorem.

(sec-mgr-introduction)=
## Moore groups

A locally compact group is a *Moore group* if all its irreducible unitary representations are finite dimensional. Compact groups and Abelian locally compact groups are basic examples, and finite extensions of groups in these classes provide many others.
The condition imposes strong restrictions on the group: Moore described such groups as inverse limits of finite extensions of groups with cocompact centre (Theorem 3 of {cite}`Moore1972`), and Robertson proved that every Moore group has a characteristic subgroup of finite index whose commutator subgroup has compact closure (Theorem 1 of {cite}`Robertson1969`).

The joint restriction of {prf:ref}`thm-la-mgr-classification` is stronger than the general inequality $\mathrm{rk}_\mathrm{F}(G)\leq\mathrm{rk}_\mathrm{P}(G)$, which is easy to prove ({prf:ref}`prop-mgr-fell-pedersen`).
By contrast, it has been shown in Corollaries 7.4 and 7.5 of {cite}`LupiniPreliminary2026` that there are separable C*-algebras without infinite-dimensional irreducible representations whose Fell or Pedersen ranks are arbitrarily high countable ordinals.

(sec-mgr-prerequisites)=
## Prerequisites

(sec-mgr-unitary-duals-of-groups-and-c-algebras)=
### Unitary duals of groups and C*-algebras

Let $G$ be a topological group.
A unitary representation $\pi$ of $G$ consists of a complex Hilbert space $\mathcal{H}_\pi$ with a continuous homomorphism $\pi\colon G \to U(\mathcal{H}_\pi)$, where $U(\mathcal{H}_\pi)$ is the group of unitary operators of $\mathcal{H}_\pi$. The topology considered on $U(\mathcal{H}_\pi)$ is the restriction of the strong (equivalently, weak) topology on the algebra of bounded linear operators on $\mathcal{H}_\pi$ (see, e.g., I.3.1.1 and I.3.2.9 of {cite}`Blackadar2006`).
The dimension of $\pi$ is $\dim(\pi) = \dim(\mathcal{H}_\pi)$, which is either a natural number or $\infty$.
Two unitary representations $\pi$, $\rho$ of a group $G$ are equivalent if there is a $G$-equivariant isomorphism between $\mathcal{H}_\pi$ and $\mathcal{H}_\rho$.
A subrepresentation of $\pi$ is given by a closed $G$-invariant subspace of $\mathcal{H}_\pi$; a unitary representation $\pi$ is irreducible if $\mathcal{H}_\pi \neq \{0\}$ and its only subrepresentations are $\mathcal{H}_\pi$ and $\{0\}$.
The unitary dual of $G$, denoted by $\widehat{G}$, is the set of equivalence classes of irreducible unitary representations of $G$.

All these notions, at least in the case where $G$ is a locally compact group, are special instances of analogous notions for C*-algebras; as a reference for representations of C*-algebras, the reader can consult, e.g., II.6 of {cite}`Blackadar2006`.
Henceforth, we assume that $G$ is (Hausdorff) locally compact, so that its representations can be identified with the nondegenerate representations of its (full) group C*-algebra $A = C^*(G)$; in particular the unitary duals $\widehat{G}$ and $\widehat{A}$ are naturally identified.

(sec-mgr-topology-on-duals)=
### Topology on duals

Let $A$ be a C*-algebra.
A (closed, two-sided) ideal of $A$ is *primitive* if it is the kernel of an irreducible representation of $A$; the set of primitive ideals is denoted by $\mathrm{Prim}(A)$ and is called the primitive dual of $A$.

Given a set of representations $\mathcal{S}$ of $A$, and a representation $\pi$ of $A$, we say that $\pi$ is weakly contained in $\mathcal{S}$ if $\ker(\pi)\supseteq\cap_{\sigma \in \mathcal{S}}\ker(\sigma)$, as ideals of $A$ (Theorem 1.2 and Section 3 of {cite}`Fell1960`).
This relation defines a closure operation and, thus, a topology, both on the unitary dual $\widehat{A}$ and the primitive dual $\mathrm{Prim}(A)$. The natural map $\widehat{A}\to\mathrm{Prim}(A)$ sending (an equivalence class of) an irreducible representation $\pi$ to its kernel is, by construction, continuous, surjective and open.

In turn, this gives a topology to $\widehat{G}$ for any locally compact group, by taking $A = C^*(G)$.
Weak containment of representations can be also defined in a purely group representation-theoretic way, avoiding the use of C*-algebras (see, e.g., Definition F.1.1 of {cite}`BekkaHarpeValette2008`).

(sec-mgr-type-i-and-preliminary-c-algebras)=
### Type I and preliminary C*-algebras

There is a class of C*-algebras for which the map $\widehat{A}\to\mathrm{Prim}(A)$ is also injective (hence, a homeomorphism): this is the class of Type I C*-algebras.
For separable C*-algebras, being Type I is actually equivalent to $\widehat{A}\to\mathrm{Prim}(A)$ being injective.
Type I C*-algebras are also known as postliminary (or postliminal) or GCR — see Section 9.1 of {cite}`Dixmier1977` or IV.1 of {cite}`Blackadar2006`.

If every irreducible representation of $A$ is finite dimensional, then $A$ is called preliminary (Section 1 of {cite}`LupiniPreliminary2026`) (such algebras have also been called FDI, for finite-dimensional irreducible); every preliminary C*-algebra is Type I.

A Moore group is a locally compact group whose irreducible unitary representations are all finite dimensional; thus, a locally compact group $G$ is Moore if and only if $C^*(G)$ is preliminary. In particular, in this case $A = C^*(G)$ is Type I, and we have natural identifications between $\widehat{G}$, $\widehat{A}$ and $\mathrm{Prim}(A)$.

(sec-mgr-weights)=
## Weighted spaces and ranks

In this section, mostly following (Sections 2–4 of {cite}`LupiniPreliminary2026`), we give the definitions concerning weighted spaces, their ranks, and the Pedersen and Fell ranks of (primitive duals of) C*-algebras that are needed here.
We also prove some lemmas and propositions that are used in subsequent sections.

(sec-mgr-fell-spaces-and-weights)=
### Fell spaces and weights

Recall that a Baire space is a topological space in which every countable union of closed subsets with empty interiors has empty interior.
The following notion is a weakening of the property of being a locally compact Polish space, in which the Hausdorff property is not enforced.

:::{prf:definition}
:label: def-mgr-fell-space

A Fell space is a $T_0$ topological space which is second countable (it has a countable basis of open subsets), locally compact (every point has a neighbourhood basis consisting of compact sets) and hereditarily Baire (every closed subspace is Baire, with respect to the subspace topology).
The space is not required to be Hausdorff.
:::

Both open and closed subsets of a Fell space are Fell themselves, when endowed with the subspace topology.
We use the term *weight* with the following definition.

:::{prf:definition} Definition 2.1 of {cite}`LupiniPreliminary2026`
:label: def-mgr-weight

A weight on a second countable topological space $X$ is a function $w\colon X\to\mathbb{N}\cup\{\infty\}$ such that, for every sequence $(x_i)_{i=0}^\infty$ in $X$,

$$
\sum_{x \in L} w(x) \le \liminf_{i\to\infty}w(x_i)
$$ (eq-mgr-weight)

where $L$ is the set of limits of $(x_i)_{i=0}^\infty$.
The support of $w$ is $\{x \in X \mid w(x) > 0\}$; we say that $w$ is finite if it has values in $\mathbb{N}$, and that $w$ is fully supported if its support is $X$.
:::

:::{prf:remark}
:label: rem-mgr-weight-sequences

Equivalently, one could impose the inequality {eq}`eq-mgr-weight` only on sequences whose accumulation points (i.e., limits of subsequences) are all limits.
Indeed, suppose that $w$ satisfies the inequality for such sequences, and let $(x_i)$ be any sequence. If $q = \liminf_i w(x_i)$ is infinite, the required inequality is automatic. Otherwise, pass to a subsequence on which $w$ is constantly $q$.
Then, pass to a further subsequence for which all accumulation points are limits (use that $X$ has a countable basis: extract subsequences so that $x_i$ either all belong to or are all outside the $n$-th basic open subset, and then extract a diagonal subsequence so that this assertion becomes true for all $n$).
Every limit of the original sequence remains a limit in the extracted subsequence. Applying the inequality to this subsequence proves {eq}`eq-mgr-weight` for the original sequence. The converse implication is immediate.
:::

It is clear from the definition that $w$ is lower semicontinuous; moreover, if $w$ is a finite weight on a space $X$, and $Y$ is any subspace of $X$, then the restriction $w_{\restriction Y}$ is a finite weight on $Y$.

:::{prf:definition} Definition 2.1 of {cite}`LupiniPreliminary2026`
:label: def-mgr-preliminary

A *preliminary space* $X$ is a Fell space endowed with a fully supported finite weight $w_X$.
:::

If $X$ is a preliminary space, then any open or closed subset of $X$ is again a preliminary space, endowed with the subspace topology and the restriction of $w_X$.
If $X$ is a preliminary space with a locally constant weight, then $X$ is Polish; see Lemma 2.2 of {cite}`LupiniPreliminary2026`.

We now define, following (Section 2 of {cite}`LupiniPreliminary2026`), a canonical stratification of a preliminary space $X$ into Polish subspaces.
Given any subspace $Y \subseteq X$, denote by $w_Y$ the restriction of the weight on $Y$, and by $Y_\mathrm{lc}$ the subset of $Y$ consisting of the points where $w_Y$ is locally constant.
Then, define recursively on ordinals:

- $\partial_0 X = X$;
- $\partial_{\alpha + 1} X = \partial_\alpha X \setminus (\partial_\alpha X)_\mathrm{lc}$;
- $\partial_\lambda X = \bigcap_{\alpha<\lambda} \partial_\alpha X$ for any limit ordinal $\lambda$.

This is a descending chain of closed subsets. If $Y = \partial_\alpha X$ is nonempty, the closed subsets $\{w_Y \le n\}$ cover the Baire space $Y$, so one of them contains a nonempty relatively open set $V$. Let $m$ be the maximum value of $w_Y$ on $V$. By lower semicontinuity, $V \cap \{w_Y > m-1\}$ is a nonempty relatively open set on which the weight is constant. Thus $Y_\mathrm{lc}$ is a nonempty open subset of $Y$.
The strata are $\sigma_\alpha X = \partial_\alpha X \setminus \partial_{\alpha+1} X = (\partial_\alpha X)_\mathrm{lc}$, and they are Polish.

The process exhausts $X$ at a countable stage (Lemma 2.3 of {cite}`LupiniPreliminary2026`): whenever $\partial_\alpha X$ is nonempty, select, from a countable basis, an open set $B_\alpha$ meeting $\partial_\alpha X$ but disjoint from $\partial_{\alpha+1} X$. If $\alpha < \beta$, then $B_\alpha$ misses $\partial_\beta X$, whereas $B_\beta$ meets it, so the sets $B_\alpha$ are distinct. Since the basis is countable, there can be only countably many nonempty strata.

:::{prf:definition}
:label: def-mgr-order-rank

Let $X$ be a preliminary space.
For every $x \in X$, we define:

- The order $o_X(x)$ to be the ordinal $\alpha$ such that $x \in \sigma_\alpha X$;
- The rank $r_X(x)$ to be the ordinal $\omega o_X(x) + w_X(x)$.

Then, we define the order and rank of $X$:

- The order $o(X)$ is the least $\alpha$ such that $\partial_\alpha X = \emptyset$.
  Equivalently, it is the least ordinal $\alpha$ such that $\alpha > o_X(x)$ for every $x \in X$;
- The rank is $r(X) = \sup\{r_X(x) \mid x \in X\}$.
  That is, $r(X)$ is the least ordinal $\alpha$ such that $\alpha \ge r_X(x)$ for every $x \in X$.

:::

It follows from the second countability assumption of $X$ that orders and ranks are countable ordinals.
Unless $X$ is empty, $o(X)$ and $r(X)$ are nonzero ordinals.

Moreover, if $o(X)$ is a limit ordinal, then $r(X) = \omega o(X)$.
If, instead, $o(X) = \beta + 1$ is a successor, then $r(X) = \omega \beta + \sup\{n<\omega \mid \sigma_\beta X \cap \{w_X = n\} \neq\emptyset \}.$
In particular, the order is determined by the rank, which additionally records the supremum of the values of $w_X$ on the last stratum, if there is one. In all cases, the following inequalities hold:

:::{prf:lemma}
:label: lem-mgr-order-rank-bounds

Let $X$ be a preliminary space.
Then, $r(X) \le \omega o(X)$.
If $o(X) = \beta + 1$, then $\omega \beta + 1 \le r(X) \le \omega(\beta+1)$.
:::

:::{prf:proof}

(Added for the encyclopaedia.) Let $x \in X$. Since $x \in \sigma_{o_X(x)} X \subseteq \partial_{o_X(x)} X$, the set $\partial_{o_X(x)} X$ is nonempty, and as the sets $\partial_\alpha X$ decrease and $\partial_{o(X)} X = \emptyset$, we have $o_X(x) < o(X)$. As the weight is finite, $w_X(x) < \omega$, so
$$r_X(x) = \omega o_X(x) + w_X(x) < \omega o_X(x) + \omega = \omega(o_X(x)+1) \le \omega o(X).$$
Taking the supremum over $x \in X$ gives $r(X) \le \omega o(X)$, which is $\omega(\beta+1)$ if $o(X) = \beta+1$.
In that case $\partial_\beta X \neq \emptyset$, by the minimality of $o(X)$, while $\partial_{\beta+1} X = \emptyset$, so $\sigma_\beta X = \partial_\beta X$ is nonempty.
For $x \in \sigma_\beta X$ we have $w_X(x) \ge 1$, because the weight is fully supported, and so $r(X) \ge r_X(x) = \omega\beta + w_X(x) \ge \omega\beta + 1$.
:::

The order and rank of any point can be computed inside any of its open neighbourhoods, as stated in the following lemma.

:::{prf:lemma}
:label: lem-mgr-open-restriction

Let $X$ be a preliminary space and $U \subseteq X$ be an open subset, which is a preliminary space with $w_U = {w_X}_{\restriction U}$.
Then, for every ordinal $\alpha$, $\partial_\alpha U = U \cap \partial_\alpha X$ and $\sigma_\alpha U = U \cap \sigma_\alpha X$.
In particular, $o_X(u) = o_U(u)$ and $r_X(u) = r_U(u)$ for every $u \in U$.
:::

:::{prf:proof}

This is proved by transfinite induction on $\alpha$.
:::

:::{prf:remark}
:label: rem-mgr-restriction

In the same spirit, suppose that $X$ is a preliminary space and that $Y \subseteq X$ is a subspace which is itself a Fell space, thus a preliminary space with $w_Y = {w_X}_{\restriction Y}$.
Then, $\partial_\alpha Y \subseteq \partial_\alpha X$ for every ordinal $\alpha$.
In particular, $r(Y) \le r(X)$.
:::

:::{prf:lemma}
:label: lem-mgr-neighbourhood-realises

Let $X$ be a preliminary space, $x \in X$.
Then, there is an open neighbourhood $U$ of $x$ such that $r_X(x) = r(U)$. Here, $U$ is a preliminary space with $w_U = {w_X}_{\restriction U}$.
:::

:::{prf:proof}

Let $\alpha = o_X(x)$ and $n = w_X(x)$.
Then, $x \in \sigma_\alpha X = (\partial_\alpha X)_\mathrm{lc}$, and the latter is an open subset of $\partial_\alpha X$.
Let $U$ be an open neighbourhood of $x$ in $X$ such that $U \cap \partial_\alpha X \subseteq \sigma_\alpha X \cap \{w_X = n\}$.
Then, every point in $U$ has order at most $\alpha$, and among those having order $\alpha$, the maximum weight is $n$.
Hence, $r(U) \le r_X(x)$.
On the other hand, by {prf:ref}`lem-mgr-open-restriction`, we have $r_X(x) = r_U(x)$, and by definition, $r_U(x) \le r(U)$, thus, $r_X(x) = r(U)$.
:::

If the weight has finite range, there are easy bounds on order and rank.

:::{prf:lemma}
:label: lem-mgr-finite-weight

Let $X$ be a preliminary space.
Suppose that the image of $w_X$ is contained in a finite set $\{v_1, \dots, v_N\} \subseteq \mathbb{N}$, where the numbers $v_1, \dots, v_N$ are listed in increasing order.
Then, $o(X) \le N$ and $r(X) \le \omega(N-1) + v_1$.
:::

:::{prf:proof}

The lower semicontinuity of the weight implies that, for any subspace $Y \subseteq X$, the subset $Y_\mathrm{lc}$ contains all the points of maximum weight among those in $Y$.
Applying this fact iteratively on $Y = \partial_i X$, we have that $\partial_N X = \emptyset$, and that $\partial_{N-1} X$ is either empty, or it only contains points of weight $v_1$.
The two assertions follow.
:::

:::{prf:lemma}
:label: lem-mgr-disjoint-open

Let $X$ be a preliminary space.
Suppose that $X$ is a disjoint union of open subsets, on each of which $w_X$ takes at most $N$ values, for some $N \in \mathbb{N}$.
Then, $o(X) \le N$.
:::

:::{prf:proof}

By {prf:ref}`lem-mgr-open-restriction`, it is enough to prove that the order of each of the open subsets $Y$ of the partition is at most $N$. This is a consequence of {prf:ref}`lem-mgr-finite-weight`.
:::

(sec-mgr-pedersen-rank-of-a-c-algebra)=
### Pedersen rank of a C*-algebra

For any separable C*-algebra $A$, the primitive dual $\mathrm{Prim}(A)$ is a Fell space, see Section 3 of {cite}`LupiniPreliminary2026`.
In particular, if $A$ is a separable Type I C*-algebra, then $\widehat{A} \cong \mathrm{Prim}(A)$ is a Fell space.

:::{prf:definition}
:label: def-mgr-pedersen-weight

Suppose that $A$ is separable and preliminary (in particular, it is Type I).
The *Pedersen weight* of $A$ is the function $w_A\colon\widehat A \to \mathbb{N}$ sending $[\pi]$ to $\dim(\pi)$.
It is a fully supported finite weight on $\widehat{A}$ (see Proposition 3.1 of {cite}`LupiniPreliminary2026`), making $\widehat{A}$ a preliminary space ({prf:ref}`def-mgr-preliminary`).
:::

:::{prf:definition} Definition 4.1 of {cite}`LupiniPreliminary2026`
:label: def-mgr-pedersen-rank

Let $A$ be a separable preliminary C*-algebra, and endow $\widehat{A}$ with the Pedersen weight. The *Pedersen length* of $A$ is $\ell_\mathrm{P}(A) = o(\widehat{A})$ and the *Pedersen rank* of $A$ is $\mathrm{rk}_\mathrm{P}(A) = r(\widehat{A})$.
We also set, for every $t \in \widehat{A}$, the Pedersen length and rank $\ell_\mathrm{P}(t,A) = o_{\widehat{A}}(t)$, $\mathrm{rk}_\mathrm{P}(t,A) = r_{\widehat{A}}(t)$.
:::

If $G$ is a second countable Moore group, then $A = C^*(G)$ is separable and preliminary, and we identify $\widehat{G}$ with $\widehat{A}$.
Then, $\widehat{G}$ becomes a preliminary space, and we have the Pedersen length $\ell_\mathrm{P}(G) = o(\widehat{G})$ and Pedersen rank $\mathrm{rk}_\mathrm{P}(G) = r(\widehat{G})$, as well as, for every $t \in \widehat{G}$, $\ell_\mathrm{P}(t,G) = o_{\widehat{G}}(t)$ and $\mathrm{rk}_\mathrm{P}(t,G) = r_{\widehat{G}}(t)$.

(sec-mgr-fell-rank-of-a-c-algebra)=
### Fell rank of a C*-algebra

Let $A$ be a separable Type I C*-algebra.

:::{prf:definition}
:label: def-mgr-element-weight

For every positive element $a \in A_+$, consider the function
$w_a\colon\widehat{A}\to\mathbb{N}\cup\{\infty\}$ sending $[\pi]$ to $\mathrm{rank}(\pi(a)) = \dim(\overline{\pi(a)\mathcal{H}_\pi})$.
This is a weight on $\widehat{A}$, see Proposition 3.1 of {cite}`LupiniPreliminary2026`.
:::

:::{prf:definition} Definition 3.2 of {cite}`LupiniPreliminary2026`
:label: def-mgr-local-section

Let $t \in \widehat{A}$.
A *positive local section* around $t$ is a pair $(U,a)$ where $U \subseteq \widehat{A}$ is an open neighbourhood of $t$ and $a \in A_+$ is such that ${w_a}_{\restriction U}$ is a fully supported finite weight on $U$.
We define the rank $r(U,a)$ as the rank of $U$, as a preliminary space endowed with the subspace topology and the restriction of $w_a$.
Analogously, $o(U,a)$ is its order.
:::

:::{prf:definition} Definition 4.5 of {cite}`LupiniPreliminary2026`
:label: def-mgr-fell-rank

For every $t \in \widehat{A}$, we define the Fell rank at $t$ as

$$
\mathrm{rk}_\mathrm{F}(t,A) = \inf\{r(U,a) \mid (U,a)\text{ positive local section around }t\},
$$

setting $\mathrm{rk}_\mathrm{F}(t,A) = \infty$ if there is no positive local section around $t$. Here, $\infty$ is an additional symbol, not an ordinal.
The Fell rank of $A$ is

$$
\mathrm{rk}_\mathrm{F}(A) = \sup\{\mathrm{rk}_\mathrm{F}(t,A) \mid t \in \widehat{A}\},
$$

 setting $\mathrm{rk}_\mathrm{F}(A) = \infty$ if there is a point $t$ with $\mathrm{rk}_\mathrm{F}(t,A) = \infty$.
:::

If $G$ is a locally compact second countable group, of Type I, then we have the corresponding notions $\mathrm{rk}_\mathrm{F}(t,G) = \mathrm{rk}_\mathrm{F}(t,A)$ and $\mathrm{rk}_\mathrm{F}(G) = \mathrm{rk}_\mathrm{F}(A)$, where $A = C^*(G)$ and $t \in \widehat{G}\cong\widehat{A}$.

The following lemma proves that, when computing the Fell rank at a point $t \in \widehat{A}$, we can equivalently consider the ranks *of $t$* in the local sections, instead of the ranks of the local sections.

:::{prf:lemma}
:label: lem-mgr-frank-equivalent

Let $A$ be a separable Type I C*-algebra.
Let $t \in \widehat{A}$.
Then, $\mathrm{rk}_\mathrm{F}(t,A) = \inf\{\omega o_{(U,a)}(t) + w_a(t) \mid (U,a) \text{ positive local section around }t\}$.
Here, $o_{(U,a)}(t)$ denotes the order of $t$ in the preliminary space $U$ with weight the restriction of $w_a$.
:::

:::{prf:proof}

Since $r(U,a) \ge \omega o_{(U,a)}(t) + w_a(t)$, we immediately have the inequality $\mathrm{rk}_\mathrm{F}(t,A) \ge \inf\{\omega o_{(U,a)}(t) + w_a(t) \mid (U,a) \text{ positive local section around }t\}$.

On the other hand, suppose that $(V,a)$ is a positive local section around $t$.
By {prf:ref}`lem-mgr-neighbourhood-realises`, $t$ has an open neighbourhood $U \subseteq V$ such that $r(U,a) = \omega o_{(U,a)}(t) + w_a(t)$. This implies the remaining inequality.
:::

The next lemma, taken from Lemma 3.3 of {cite}`LupiniPreliminary2026`, shows that the preliminary space associated to a positive local section $(U,a)$ is isomorphic to the unitary dual of a C*-algebra equipped with its Pedersen weight.

:::{prf:lemma} Lemma 3.3 of {cite}`LupiniPreliminary2026`
:label: lem-mgr-equivalent-subalgebra

Let $A$ be a separable Type I C*-algebra, and
let $(U,a)$ be a positive local section.
Let $I$ be the closed ideal of $A$ corresponding to $U \subseteq \mathrm{Prim}(A)\cong\widehat{A}$, and consider the subalgebra $B = I \cap \overline{aAa}$.
Then, $\widehat{B}$ is homeomorphic to $U$, with the Pedersen weight $w_B$ corresponding to ${w_a}_{\restriction U}$.
:::

:::{prf:remark}
:label: rem-mgr-subalgebra-weight

Let $B$ be the subalgebra of {prf:ref}`lem-mgr-equivalent-subalgebra`, and consider a positive element $b \in B_+ \subseteq A_+$.
According to {prf:ref}`def-mgr-element-weight`, this element gives a weight on $\widehat{A}$, but also a weight on $\widehat{B}\cong U$.
The latter is the restriction of the former, because for every $[\pi] \in U$ we have $\overline{\pi(b)\mathcal{H}_\pi} = \overline{\pi(b)\pi(B)\mathcal{H}_\pi}$.
:::

The following lemma provides an estimate for the Fell rank at a point $t \in \widehat{A}$; the key idea is that we can replace a given positive local section with another one assuming weight $1$ at $t$, without increasing its order or rank, see Lemma 4.7 of {cite}`LupiniPreliminary2026`.

:::{prf:lemma} Lemma 4.7 of {cite}`LupiniPreliminary2026`
:label: lem-mgr-frank-estimate

Let $A$ be a separable Type I C*-algebra.
Let $t \in \widehat{A}$ and $(U,a)$ be a positive local section around $t$.
Then, $\mathrm{rk}_\mathrm{F}(t,A) \le \omega o_{(U,a)}(t) + 1$.
:::

:::{prf:corollary} Corollary 4.8 of {cite}`LupiniPreliminary2026`
:label: cor-mgr-frank-form

Let $A$ be a separable Type I C*-algebra.
Suppose that $t \in \widehat{A}$ admits positive local sections.
Then, $\mathrm{rk}_\mathrm{F}(t,A)$ is of the form $\omega\alpha + 1$, for some ordinal $\alpha$.
:::

:::{prf:proof}

By {prf:ref}`lem-mgr-frank-estimate`, $\mathrm{rk}_\mathrm{F}(t,A)$ is a minimum of a set of ordinals of the same form.
:::

(sec-mgr-pedersenbound)=
## Upper bound for the Pedersen rank

The aim of this section is to prove the following result.

:::{prf:theorem}
:label: thm-mgr-pedersen-rank-bound

Let $G$ be a second countable Moore group.
Then, $\mathrm{rk}_\mathrm{P}(G) < \omega^2$.
:::

The main structural result about Moore groups that we use in the proof is the following theorem by Robertson.

:::{prf:theorem} Theorem 1 of {cite}`Robertson1969`
:label: thm-mgr-robertson

Let $G$ be a locally compact group.
Then, $G$ is Moore if and only if $G$ has a characteristic subgroup $H$ of finite index, admitting a monomorphism into a compact group, such that $[H,H]$ has compact closure in $H$.
:::

The other key ingredient is the following result of Pahor, which implies that the characteristic subgroup $H$ of {prf:ref}`thm-mgr-robertson` has a particularly nice unitary dual.

:::{prf:theorem} Corollary 4 of {cite}`Pahor1993`
:label: thm-mgr-pahor

Let $H$ be a locally compact second countable group, of Type I, admitting a compact normal subgroup $K$ such that $H/K$ is Abelian.
Then, $\widehat{H}$ is a disjoint union of open subsets where the dimension weight is constant; equivalently, $C^*(H)$ is a $c_0$-sum of homogeneous C*-algebras.
:::

Now, we can obtain an upper bound for the Pedersen length of a second countable Moore group.
In the proof, we use a basic property of weak containment between (not necessarily irreducible) representations: continuity of the restriction operation (Proposition F.3.4 of {cite}`BekkaHarpeValette2008`). This means that, if $H$ is a closed subgroup of $G$, and $\pi$ is a unitary representation of $G$ weakly contained in $\mathcal{S}$, a set of unitary representations of $G$, then $\pi_{\restriction H}$ is weakly contained in $\{\sigma_{\restriction H} \mid \sigma \in \mathcal{S}\}$.
More precisely, we use this fact in the following form, which we record separately for convenience.

:::{prf:lemma}
:label: lem-mgr-restriction-continuous

Let $G$ be a locally compact group, and $H$ be a closed subgroup of $G$.
Given a subset $X \subseteq \widehat{H}$, consider

$$
Y = \{[\pi] \in \widehat{G} \mid \pi_{\restriction H} \text{ is weakly contained in } X\}.
$$

Then, $Y$ is a closed subset of $\widehat{G}$.
:::

:::{prf:proof}

Suppose that $[\pi]$ lies in the closure of $Y$, which means that $\pi$ is weakly contained in a set of representatives for $Y$.
Then, $\pi_{\restriction H}$ is weakly contained in $\{\rho_{\restriction H} \mid [\rho] \in Y\}$.
By definition, for each $[\rho] \in Y$ the restriction $\rho_{\restriction H}$ is weakly contained in $X$.
By transitivity of weak containment, we obtain that $\pi_{\restriction H}$ is weakly contained in $X$, which means that $[\pi] \in Y$.
:::

:::{prf:theorem}
:label: thm-mgr-pedersen-length-bound

Let $G$ be a second countable Moore group.
Then, $\ell_\mathrm{P}(G) < \omega$.
:::

:::{prf:proof}

Let $H$ be the characteristic (hence, normal) subgroup given by {prf:ref}`thm-mgr-robertson`.
Up to substituting $H$ with its closure, we can assume that $H$ is closed (still satisfying the condition that $[H,H]$ has compact closure).
Being a finite-index subgroup of a Moore group, $H$ is itself Moore and in particular it is Type I (Proposition 2.1 and p. 402 of {cite}`Moore1972`).
Moreover, its subgroup $K = \overline{[H,H]}$ satisfies the hypotheses of {prf:ref}`thm-mgr-pahor`.
Therefore, if we write

$$
 \widehat{H} = \bigsqcup_{i=1}^\infty X_i
$$

where $X_i$ is the subset of equivalence classes of irreducible representations of dimension $i$, each $X_i$ is an open (and closed) subset of $\widehat{H}$ (some of them can be empty).

Consider the natural action of $G$ on $\widehat{H}$, given by composing representations with conjugations by elements of $G$.
This action leaves each $X_i$ invariant.

Now we decompose

$$
 \widehat{G} = \bigsqcup_{i=1}^\infty Y_i
$$

as follows.
Given an irreducible representation $\pi$ of $G$, consider $\pi_{\restriction H}$; the latter is equivalent to a finite sum of irreducible representations of $H$, all lying in the same $G$-orbit; in particular, they all have a common dimension $i$, and we put the equivalence class of $\pi$ in $Y_i$.
Notice that $[\pi] \in Y_i$ if and only if the restriction $\pi_{\restriction H}$ is weakly contained in (a set of representatives of) $X_i$; here, for the “if” direction, we are using that each $X_i$ is closed in $\widehat{H}$ (if $\pi_{\restriction H}$ is weakly contained in $X_i$, then the same is true for any of its irreducible subrepresentations; these subrepresentations then lie in $X_i$ because the latter is closed). The “only if” direction follows directly from the definitions.

Let $[\pi] \in Y_i$. We now prove that the dimension of $\pi$ is constrained to be in a finite set of natural numbers (which depends on $i$) of cardinality $[G:H]$.
Let $\rho$ be one of the irreducible subrepresentations of $\pi_{\restriction H}$; we have $\dim(\pi) = \dim(\pi_{\restriction H}) = M \cdot \dim(\rho) = M \cdot i$, for some $M \in \mathbb{N}$.
By Frobenius reciprocity (see, e.g., Section 4, p. 365 of {cite}`Moore1962`), the induced representation $\mathrm{Ind}_H^G(\rho)$ contains $\pi$; since $\mathrm{Ind}_H^G(\rho)$ has dimension $[G:H]\cdot \dim(\rho)$, we deduce that $[G:H] \cdot i \ge \dim(\pi) = M \cdot i$, therefore, $M \le [G:H]$.
Hence, $\dim(\pi) \in \{i, 2i, \dots, [G:H] \cdot i\}$.

In light of {prf:ref}`lem-mgr-disjoint-open`, to conclude we only need to prove that each $Y_i$ is an open subset of $\widehat{G}$, or, equivalently, that $\widehat{G}\setminus Y_i$ is closed.
This follows from {prf:ref}`lem-mgr-restriction-continuous`, applied to the set $X = \widehat{H}\setminus X_i$.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-mgr-pedersen-rank-bound`.* Now, the fact that $\mathrm{rk}_\mathrm{P}(G) < \omega^2$ ({prf:ref}`thm-mgr-pedersen-rank-bound`) follows readily from $\ell_\mathrm{P}(G) < \omega$ ({prf:ref}`thm-mgr-pedersen-length-bound`) and the fact that $\mathrm{rk}_\mathrm{P}(G) \le \omega\ell_\mathrm{P}(G)$ (a consequence of {prf:ref}`lem-mgr-order-rank-bounds`).
:::

(sec-mgr-fellconstraints)=
## Constraints for the Fell rank

We start by recording an easy constraint which holds, in general, for Fell ranks of C*-algebras, not necessarily coming from Moore groups.

:::{prf:proposition} Proposition 4.6 of {cite}`LupiniPreliminary2026`
:label: prop-mgr-fell-pedersen

Let $A$ be a separable preliminary C*-algebra.
For every $t \in \widehat{A}$, it holds $\mathrm{rk}_\mathrm{F}(t,A) \le \mathrm{rk}_\mathrm{P}(t,A)$.
In particular, $\mathrm{rk}_\mathrm{F}(A) \le \mathrm{rk}_\mathrm{P}(A)$.
:::

:::{prf:proof}

Let $h\in A_+$ be a *strictly positive* element of $A$, which exists because $A$ is separable (paragraph 3.10.6 of {cite}`Pedersen2018`).
It has the property that $\mathrm{rank}(\pi(h)) = \dim(\pi)$ for every irreducible representation $\pi$ of $A$, thus, $w_A = w_h$.
The inequality $\mathrm{rk}_\mathrm{F}(t,A) \le \mathrm{rk}_\mathrm{P}(t,A)$ follows from {prf:ref}`lem-mgr-frank-equivalent`, considering the positive local section $(\widehat{A},h)$.
The last assertion follows by taking the supremum over $t \in \widehat{A}$.
:::

In particular, for any second countable Moore group $G$, we have $\mathrm{rk}_\mathrm{F}(G) \le \mathrm{rk}_\mathrm{P}(G)$.
We will see in {prf:ref}`prop-mgr-fell-constraint` that this inequality can be refined further.

In the proof of {prf:ref}`prop-mgr-fell-constraint` below, we use a result of Archbold and Kaniuth (Theorem 2.1 of {cite}`ArchboldKaniuth1999`) about the *upper multiplicity* of irreducible representations of Moore groups.
One of the possible definitions of the upper multiplicity is given by the following characterisation.

:::{prf:theorem} Theorem 2.5 of {cite}`ArchboldSomersetSpielberg1997`
:label: thm-mgr-upper-multiplicity

Let $A$ be a C*-algebra, $k$ be a positive integer, and $[\pi] \in \widehat{A}$. The following conditions are equivalent:

- The upper multiplicity of $\pi$ is at most $k$;
- There exist $a \in A_+$ and an open neighbourhood $U$ of $[\pi] \in \widehat{A}$ such that $1 \le \mathrm{rank}(\sigma(a)) \le k$ for every $[\sigma] \in U$.

:::

In particular, we have the following estimate for Fell ranks of points.

:::{prf:proposition}
:label: prop-mgr-mu-rank

Let $A$ be a separable Type I C*-algebra, and $t = [\pi] \in \widehat{A}$.
If the upper multiplicity of $\pi$ is finite, equal to $M \in \mathbb{N}$, then $\mathrm{rk}_\mathrm{F}(t,A) \le \omega (M-1) + 1$.
:::

:::{prf:proof}

Take $U$ and $a$ given by {prf:ref}`thm-mgr-upper-multiplicity`, with $k = M$.
Then, $(U,a)$ is a positive local section around $t$, and $r(U,a) \le \omega (M-1) + 1$ by {prf:ref}`lem-mgr-finite-weight`.
:::

We know from {prf:ref}`thm-mgr-pedersen-rank-bound` that $\mathrm{rk}_\mathrm{F}(G) \le \mathrm{rk}_\mathrm{P}(G) < \omega^2$; then, {prf:ref}`cor-mgr-frank-form` implies that $\mathrm{rk}_\mathrm{F}(G) = \omega M + 1$ for some $M \in \mathbb{N}$.

:::{prf:proposition}
:label: prop-mgr-fell-constraint

Let $G$ be a second countable Moore group, with $\mathrm{rk}_\mathrm{F}(G) = \omega M + 1$.
Then, $\mathrm{rk}_\mathrm{P}(G) \ge \omega M + (M + 1)$.
:::

:::{prf:proof}

Following (p. 695 of {cite}`ArchboldKaniuth1999`), let $G_\mathrm{FC}$ be the subgroup of $G$ consisting of elements with relatively compact conjugacy classes; it is an open subgroup of finite index.
Consider any $t = [\pi] \in \widehat{G}$.
Then, Theorem 2.1 of {cite}`ArchboldKaniuth1999` states that the upper multiplicity of $\pi$ is equal to the multiplicity of $\pi$ in the induced representation $\mathrm{Ind}_{G_\mathrm{FC}}^G \sigma$, where $\sigma$ is an irreducible summand in $\pi_{\restriction G_\mathrm{FC}}$.
By Frobenius reciprocity (Section 4, p. 365 of {cite}`Moore1962`), the latter is equal to the multiplicity of $\sigma$ in $\pi_{\restriction G_\mathrm{FC}}$, which is at most $\dim(\pi)$.
Now, {prf:ref}`prop-mgr-mu-rank` implies that

$$
\mathrm{rk}_\mathrm{F}(t,G) \le \omega(\dim(\pi)-1)+1.
$$ (eq-mgr-bound-with-dim)

Fix $t = [\pi]$ such that $\mathrm{rk}_\mathrm{F}(t,G) = \omega M + 1$. Considering {eq}`eq-mgr-bound-with-dim`, we have $\dim(\pi) \ge M + 1$.

The pointwise estimate in {prf:ref}`prop-mgr-fell-pedersen` implies that $\omega M + 1 \le \mathrm{rk}_\mathrm{P}(t,G)$.
The latter, by definition, is $\mathrm{rk}_\mathrm{P}(t,G) = \omega \ell_\mathrm{P}(t,G) + \dim(\pi)$.
We deduce that $\mathrm{rk}_\mathrm{P}(t,G) \ge \omega M + \dim(\pi) \ge \omega M + (M + 1)$.
The conclusion follows, since $\mathrm{rk}_\mathrm{P}(G) = \sup\{\mathrm{rk}_\mathrm{P}(t,G) \mid t \in \widehat{G}\}$.
:::

(sec-mgr-realizations)=
## Realising all allowed rank pairs

In this section, we find second countable Moore groups realising all possible pairs of Fell and Pedersen ranks which are not excluded by {prf:ref}`thm-mgr-pedersen-rank-bound` and {prf:ref}`prop-mgr-fell-constraint`.
The strategy is to construct several specific groups with certain Fell and Pedersen ranks, and then to consider their direct products in order to exhaust all pairs of ranks allowed by the results of the previous sections.

(sec-mgr-direct-products)=
### Direct products

If $G$ and $L$ are locally compact groups, then the group C*-algebra of $G\times L$ is canonically isomorphic to the maximal tensor product of the group C*-algebras of $G$ and $L$:

$$
 C^*(G\times L) \cong C^*(G) \otimes_{\mathrm{max}} C^*(L).
$$

Moreover, if either $G$ or $L$ is Type I (here, we are only concerned about Moore groups, which are Type I), then there is a canonical homeomorphism $\widehat{G\times L} \cong \widehat{G} \times \widehat{L}$. For a reference of these facts see, e.g., Remark 2.14, Proposition A.1 and Remark A.3 of {cite}`Choi2023`.

:::{prf:lemma}
:label: lem-mgr-product-f

Let $G$ and $L$ be second countable Moore groups.
Then, $\mathrm{rk}_\mathrm{F}(G\times L) \ge \mathrm{rk}_\mathrm{F}(G)$.
If $\mathrm{rk}_\mathrm{F}(L) = 1$, then $\mathrm{rk}_\mathrm{F}(G\times L) = \mathrm{rk}_\mathrm{F}(G)$.
:::

:::{prf:proof}

Denote by $p:C^*(G\times L)\cong C^*(G) \otimes_{\mathrm{max}} C^*(L) \to C^*(G)$ the morphism induced by the identity on the $C^*(G)$ factor and the trivial representation $\mathrm{triv}_L:C^*(L) \to \mathbb{C}$.
Now, for any $[\pi] \in \widehat{G}$, and any $a \in C^*(G\times L)_+$, we have that $p(a) \in C^*(G)_+$ and $\mathrm{rank}((\pi\otimes\mathrm{triv}_L) (a)) = \mathrm{rank}(\pi(p(a)))$.

Let $(U,a)$ be a positive local section for $G\times L$, around a point of the form $([\pi],[\mathrm{triv}_L]) \in \widehat{G}\times\widehat{L} \cong \widehat{G\times L}$.
Consider $V = \{ t \in \widehat{G} \mid (t,[\mathrm{triv}_L]) \in U \}$.
Then, $(V, p(a))$ is a positive local section around $[\pi] \in \widehat{G}$, whose weight coincides with the weight $w_a$ restricted to $V\times\{[\mathrm{triv}_L]\} \cong V$.
It follows from {prf:ref}`rem-mgr-restriction` that $r(U,a) \ge r(V,p(a))$; thus, $r(U,a) \ge \mathrm{rk}_\mathrm{F}([\pi],G)$. This holds for all positive local sections around $([\pi],[\mathrm{triv}_L])$, hence, $\mathrm{rk}_\mathrm{F}(([\pi],[\mathrm{triv}_L]),G\times L) \ge \mathrm{rk}_\mathrm{F}([\pi],G)$, and this implies the first assertion of the statement, by taking the supremum over $[\pi] \in \widehat{G}$.

Suppose now that $\mathrm{rk}_\mathrm{F}(L) = 1$.
Given any point $([\pi],[\rho]) \in \widehat{G}\times\widehat{L}$, and a positive local section $(U,a)$ around $[\pi]$, there is a positive local section $(V,b)$ around $[\rho]$ with $r(V,b) = 1$, and we can consider $(U\times V, a\otimes b)$ which gives a positive local section around $([\pi],[\rho])$.
The weight on $U\times V$ is $(t,s) \mapsto w_a(t)w_b(s) = w_a(t)$.
It follows (e.g., by transfinite induction on ordinals $\alpha$) that $\partial_\alpha (U\times V) = (\partial_\alpha(U)) \times V$; in particular, $r(U\times V,a\otimes b) = r(U,a)$.
Therefore, $\mathrm{rk}_\mathrm{F}(([\pi],[\rho]),G\times L) \le \mathrm{rk}_\mathrm{F}([\pi],G)\le\mathrm{rk}_\mathrm{F}(G)$, proving the last assertion.
:::

The next result allows us to easily compute the Pedersen rank of the product of two Moore groups, if we know in advance the Pedersen ranks of the factors.

:::{prf:lemma}
:label: lem-mgr-product-p

Let $G$ and $L$ be second countable Moore groups.
Then, 

$$
\ell_\mathrm{P}((x,y),G\times L) = \ell_\mathrm{P}(x,G) + \ell_\mathrm{P}(y,L)
$$

 for every $(x,y) \in \widehat{G}\times\widehat{L}$.
:::

:::{prf:proof}

For simplicity, write $X = \widehat{G}$ and $Y = \widehat{L}$ to denote the two preliminary spaces, endowed with the Pedersen weights.
Hereafter, we will only use that $X$ and $Y$ are preliminary spaces in which all points have finite order, and that $X\times Y$ endowed with the product weight $w(x,y) = w_X(x)w_Y(y)$ is also a preliminary space.

We wish to show that $o((x,y),X\times Y) = o(x,X) + o(y,Y)$ for every $(x,y) \in X\times Y$.
This is implied by the observation that

$$
 \partial_k (X\times Y) = \bigcup_{i+j=k}\partial_i X \times \partial_j Y,
$$ (eq-mgr-sum)

which can be shown by induction on $k\in\mathbb{N}$ as follows.
For $k = 0$, this is just the equality $X\times Y = X\times Y$.
Suppose the equality holds for $k$; let us prove it for $k+1$.
That is, we have to prove that the restriction of $w$ on the right-hand side of {eq}`eq-mgr-sum` is locally constant exactly on the points lying in some $\sigma_i X \times \sigma_j Y$ with $i+j=k$.

Suppose $(x,y)$ is such a point.
Then, $x$ has an open neighbourhood $U$ in $X$ such that $w_X$ is constant on $U \cap \partial_i X$; in particular, $U$ does not intersect $\partial_{i+1}X$. We have an analogous neighbourhood $V$ of $y$ in $Y$, which does not intersect $\partial_{j+1}Y$.
Thus, among the product sets on the right-hand side of {eq}`eq-mgr-sum`, only $\partial_i X \times \partial_j Y$ can intersect $U\times V$ nontrivially, and we know that $w$ is constant on this intersection.

Suppose, on the other hand, that $(x,y) \in \sigma_i X \times \sigma_j Y$ with $i+j > k$.
Assume that $i > 0$ (the other case $j > 0$ is handled similarly).
Then, $(x,y) \in \partial_{i-1}X \times\partial_j Y \subseteq \partial_k(X\times Y)$ by inductive hypothesis.
But the restriction of $w$ on $\partial_{i-1}X \times\partial_j Y$ is locally constant only at points belonging to $\sigma_{i-1} X \times \sigma_j Y$.

This proves {eq}`eq-mgr-sum` for every $k \in \mathbb{N}$, from which it follows that

$$
 \sigma_k(X\times Y) = \bigcup_{i+j=k} \sigma_i X\times\sigma_j Y,
$$

which is equivalent to the statement we wanted to prove.
:::

(sec-mgr-examples-with-fell-rank-1)=
### Examples with Fell rank 1

In this subsection, we provide examples of Moore groups with Fell rank $1$ and arbitrary Pedersen rank below $\omega^2$.

If $G$ is a compact group, then its unitary dual is discrete; it follows that $\mathrm{rk}_\mathrm{P}(G) \le \omega$, equal to the supremum of the dimensions of irreducible unitary representations of $G$; since $\mathrm{rk}_\mathrm{F}(G) \le \mathrm{rk}_\mathrm{P}(G)$, we deduce that $\mathrm{rk}_\mathrm{F}(G) = 1$ from {prf:ref}`prop-mgr-fell-constraint`.

To obtain any finite Pedersen rank, we can consider suitable finite groups; for instance, define $\Gamma_k = (C_2)^k\rtimes C_k$, for any $k \ge 1$, where $C_k$ acts on $C_2^k$ by permuting cyclically its entries. Hereafter, $C_i$ denotes a cyclic group of order $i$.
Then, $\Gamma_k$ has irreducible representations of dimensions equal to the divisors of $k$; therefore, we obtain $\mathrm{rk}_\mathrm{P}(\Gamma_k) = k$.

To obtain Pedersen rank $\omega$, we may choose a non-Abelian compact connected Lie group, for instance $G = SU(2)$, which has irreducible representations of any finite dimension. We have $\mathrm{rk}_\mathrm{P}(SU(2)) = \omega$.

Now, we consider $G = D_\infty = \langle t, r | r^2, rtrt \rangle$, the infinite dihedral group.
Its irreducible representations can be described as follows: for every $u \in [0,\pi]$, there is a representation on $\mathbb{C}^2$ with

$$
\begin{aligned}
t = \begin{pmatrix}\exp(\iota u) & 0 \\ 0 & \exp(-\iota u) \end{pmatrix} & & r = \begin{pmatrix}0 & 1 \\ 1 & 0\end{pmatrix}.
\end{aligned}
$$

These are inequivalent irreducible representations for $u \in (0,\pi)$; for $u \in \{0,\pi\}$, instead, the representation splits into a direct sum of two one-dimensional distinct representations.
The unitary dual is homeomorphic to a non-Hausdorff segment whose endpoints are both doubled; the Pedersen weight is $2$ in the interior and is $1$ at the endpoints.
It follows that $\ell_\mathrm{P}(G) = 2$ and $\mathrm{rk}_\mathrm{P}(G) = \omega + 1$.
We deduce that $\mathrm{rk}_\mathrm{F}(G) = 1$ using {prf:ref}`prop-mgr-fell-constraint`.

To obtain higher Pedersen ranks, we can take direct products between the groups considered so far; the products have Fell rank $1$ because of {prf:ref}`lem-mgr-product-f`. In particular, we have (as follows from {prf:ref}`lem-mgr-product-p`):

- For any $m \ge 0$, $\mathrm{rk}_\mathrm{P}(D_\infty^m \times SU(2)) = \omega (m+1)$;
- For any $m \ge 0$ and $k \ge 1$, $\mathrm{rk}_\mathrm{P}(D_\infty^m \times \Gamma_k) = \omega m + k$.

(sec-mgr-higher-fell-ranks)=
### Higher Fell ranks

In this subsection we describe two families of Moore groups which allow us to find examples realising all the remaining pairs of Fell and Pedersen rank.
The new groups we construct are all semidirect products of the form $\mathbb{C}^k\rtimes F$, with $F$ a finite group.
Before discussing the specific constructions, we make a general analysis of this situation, in which we allow any locally compact second countable Abelian group $B$ in place of $\mathbb{C}^k$.
The cases we are mostly interested in are $B = \mathbb{C}^k$ and $B = \mathbb{F}_p^k$, where $\mathbb{F}_p = \mathbb{Z}/(p)$ is the field of cardinality $p$ (and $p$ is a prime number).

Suppose that $F$ is a finite group acting by automorphisms on $B$,
giving a semidirect product $G = B \rtimes F$. Such a group $G$ is Moore because it is virtually Abelian.
Let $X$ be the unitary dual of $B$; every $x \in X$ is represented by a character $\chi_x:B\to U(1)\subset\mathbb{C}$.
The group $F$ acts on $X$ as usual, with $\chi_{f\cdot x}(t) = (f\cdot\chi_x)(t) = \chi_x(f^{-1}tf)$ for every $f \in F$ and $t \in B$.

:::{prf:definition}
:label: def-mgr-lies-over

Let $x \in X$ and let $\pi$ be an irreducible representation of $G$. We say that $\pi$ (or $[\pi] \in \widehat{G}$) lies over $x$ if the restriction $\pi_{\restriction B}$ contains $\chi_x$ as an irreducible summand.
:::

If $\pi$ is a finite-dimensional representation of $G$, then we can decompose $\mathcal{H}_\pi = \bigoplus_x V_x$, where on each $V_x$ any $t \in B$ acts as $\pi(t)v = \chi_x(t)\cdot v$.
We have that $\pi(f)V_x = V_{f\cdot x}$ for every $f \in F$.
In particular, the dimension of $V_x$ is constant as $x$ varies in a $F$-orbit, and if $\pi$ is irreducible then there must be exactly one such orbit with $V_x \neq \{0\}$.
In particular, we have the following observation.

:::{prf:remark}
:label: rem-mgr-lies-over

For every $[\pi] \in \widehat{G}$ there is $x \in X$ such that $[\pi]$ lies over $x$.
Let $x_1,x_2 \in X$ and suppose that $[\pi] \in \widehat{G}$ lies over $x_1$. Then, $[\pi]$ lies over $x_2$ if and only if $x_2 = f\cdot x_1$ for some $f \in F$.
:::

We denote by $H_x < F$ the stabiliser of $x$ in $F$.
Then, keeping the notation introduced above, $H_x$ acts on $V_x$ giving an irreducible representation of $H_x$; call this representation $\sigma$.
Now, $\chi_x \otimes \sigma$ is an irreducible representation of $B\rtimes H_x$ (on the same space $V_x$), contained in $\pi_{\restriction B\rtimes H_x}$.
Moreover, $\mathrm{Ind}_{B\rtimes H_x}^G(\chi_x\otimes \sigma) = \pi$.

On the other hand, suppose that $x \in X$, let $H$ be a subgroup of $H_x$, and let $\sigma$ be a unitary representation of $H$.
Then, we can consider $\chi_x\otimes \sigma$, which is a representation of $B\rtimes H$, and the induced representation $\mathrm{Ind}_{B\rtimes H}^G(\chi_x\otimes \sigma)$, which we denote by $\pi_{x,\sigma}$.
If $\sigma$ is irreducible, then also $\chi_x\otimes\sigma$ is irreducible, and if moreover $H = H_x$ then also $\pi_{x,\sigma}$ is irreducible.
This can be seen, e.g., using Frobenius reciprocity, since if $H = H_x$ then $\mathrm{Hom}(\chi_x\otimes\sigma, {\pi_{x,\sigma}}_{\restriction B\rtimes H_x}) \cong \mathrm{Hom}(\chi_x\otimes\sigma, \chi_x\otimes\sigma)$.
All irreducible representations of $G$ are equivalent to representations of the form $\pi_{x,\sigma}$, with $\sigma$ an irreducible representation of $H_x$, by the preceding paragraph.
Notice that $\dim(\pi_{x,\sigma}) = [F:H]\dim(\sigma)$.

The following lemma describes how $\pi_{x,\sigma}$ decomposes when $\sigma$ is an irreducible representation of a proper subgroup $H<H_x$.

:::{prf:lemma}
:label: lem-mgr-decomposition

Let $x \in X$, let $H$ be a subgroup of $H_x$, and let $\sigma$ be an irreducible representation of $H$.
Then, for every irreducible representation $\rho$ of $H_x$, the multiplicity of $\pi_{x,\rho}$ in $\pi_{x,\sigma}$ is equal to the multiplicity of $\sigma$ in $\rho_{\restriction H}$.
:::

:::{prf:proof}

By Frobenius reciprocity, we have 

$$
\mathrm{Hom}(\pi_{x,\rho},\pi_{x,\sigma}) = \mathrm{Hom}({\pi_{x,\rho}}_{\restriction B\rtimes H}, \chi_x\otimes \sigma).
$$

The representation ${\pi_{x,\rho}}_{\restriction B\rtimes H}$ contains $\chi_x\otimes\rho_{\restriction H}$, corresponding to the subspace on which $B$ acts as $\chi_x$.
Therefore,

$$
\begin{aligned}
\mathrm{Hom}(\pi_{x,\rho},\pi_{x,\sigma}) &= \mathrm{Hom}(\chi_x\otimes\rho_{\restriction H}, \chi_x\otimes \sigma)\\
&= \mathrm{Hom}(\rho_{\restriction H}, \sigma),
\end{aligned}
$$

proving the assertion.
:::

The following auxiliary lemmas are used in the subsequent calculations of Pedersen and Fell ranks. Although we apply them only in the case $B = \mathbb{C}^k$, they hold in general.

:::{prf:lemma}
:label: lem-mgr-limits-lie-over

Let $[\pi_i] \to [\pi]$ be a converging sequence in $\widehat{G}$, and suppose that $[\pi_i]$ lies over some $x_i \in X$.
Then, the sequence $\{x_i\}$ has accumulation points in $X$ and, for any accumulation point $x$, $\pi$ lies over $x$.
:::

:::{prf:proof}

It is enough to prove that, if $\pi$ lies over some $x \in X$, then the distance from $x_i$ to $Fx$ tends to $0$.

We have an isomorphism $C^*(B) \cong C_0(X)$;
under this identification, for every $x \in X$ the representation $\chi_x:C^*(B) \to \mathbb{C}$ corresponds to the evaluation $\mathrm{ev}_x:C_0(X) \to \mathbb{C}$ sending a continuous function $p \in C_0(X)$ to $\mathrm{ev}_x(p) = p(x)$.

Let $h \in C_0(X)$ be a function which is $F$-invariant and whose support is contained in an arbitrarily small neighbourhood of the orbit $Fx$, with $h(x) = 1$.
Then, $h \in C_0(X) \cong C^*(B) \subset C^*(G)$, and for any irreducible representation $\rho$ of $G$ we have

$$
 \rho(h) = (\rho_{\restriction B})(h) = h(x)\mathrm{Id}
$$

for any $x \in X$ such that $\rho$ lies over $x$.

The set $\mathcal{O}_h = \{[\rho] \in \widehat{G}\mid \rho(h)\neq 0\}$ is open, because its complement is the hull of the closed ideal generated by $h$.
The convergence $[\pi_i] \to [\pi]$ now implies $\pi_i(h)\neq 0$ eventually, therefore $x_i$ is eventually contained in the support of $h$, proving the lemma.
:::

:::{prf:lemma}
:label: lem-mgr-lifting-limits

If $[\pi]\in\widehat{G}$ lies over $x$, and $\{x_i\}$ is a sequence in $X$ that converges to $x$, then there exists a sequence $\{[\pi_i]\}$ in $\widehat{G}$, with each $\pi_i$ lying over $x_i$, such that $[\pi_i]\to[\pi]$.
:::

:::{prf:proof}

Eventually, we have $H_{x_i}\le H_x$; without loss of generality we can assume this is the case for every $i$.
Also, there is only a finite number of possibilities for $H_{x_i}$, therefore, we can even assume that $H_{x_i} = H \le H_x$ does not depend on $i$ (this amounts to analysing separately a finite number of subsequences).

Write $\pi = \pi_{x,\sigma}$, for some irreducible representation $\sigma$ of $H_x$.
Select $\tau$ an irreducible constituent of $\sigma_{\restriction H}$,
and take $\pi_i = \pi_{x_i,\tau}$.

We have that the entries of the matrices of $\pi_{x_i,\tau}$ converge to the entries of $\pi_{x,\tau}$, as $i$ tends to infinity (after fixing a finite-dimensional Hilbert space for the representations).
Moreover, by {prf:ref}`lem-mgr-decomposition`, $\pi= \pi_{x,\sigma}$ is contained (thus, weakly contained) in $\pi_{x,\tau}$.
This implies that $[\pi_i] \to [\pi]$.
:::

Now, let us specialise the situation to the case in which $B = \mathbb{K}^k$, and $\mathbb{K}$ is either $\mathbb{C}$ or $\mathbb{F}_p$, with $p$ a prime number. We assume that $F$ acts on $B$ with $\mathbb{K}$-linear maps.
Denote by $M_f$ the matrix corresponding to $f \in F$, so that
$ftf^{-1} = M_ft$ for every $f \in F$ and $t \in B$ (the multiplication on the left-hand side is done in $G$).

In this situation, $X$ is canonically homeomorphic to $\mathbb{K}^k$ itself; the characters are $\chi_x(t) = e^{\iota\mathrm{Re}\langle x,t \rangle}$, where $\langle\cdot,\cdot\rangle$ is the canonical Hermitian product on $\mathbb{C}^k$, in the case $\mathbb{K}=\mathbb{C}$, and $\chi_x(t) = e^{\frac{2\pi\iota}{p}\langle x,t\rangle}$, with $\langle x,t\rangle= \sum x_it_i \in \mathbb{F}_p$, in the case $\mathbb{K}=\mathbb{F}_p$.

Under these identifications, the action of $F$ on $X$ is described as $f\cdot x = (M_f^{-1})^*x$, where the asterisk denotes the conjugate transpose in the complex case, and the transpose if $\mathbb{K} = \mathbb{F}_p$.
Every linear action of $F$ on $X$ can be realised in this way; in fact, when constructing the desired Moore groups below, we prescribe a linear action $F \curvearrowright X$, and the action on $B = \mathbb{C}^k$ is determined from it.

**The first family.** 
Let $m,k$ be positive integers, with $k > m$.
Here, we describe a group $A_{m,k}$ with Fell rank $\omega m + 1$ and Pedersen rank $\omega m + k$.
It is of the form $\mathbb{C}^k \rtimes F$, with $F$ a finite group, as in the previous paragraphs.

Fix a prime number $p$ such that $p \equiv 1 \mod k$; it exists by Dirichlet theorem.
Fix $r \in \mathbb{F}_p^\times$ an element of order $k$, and denote $N = \mathbb{F}_p^m$.
We define $F = N \rtimes C_{k^2}$, where $C_{k^2} = \langle b \rangle$ is a cyclic group of order $k^2$, generated by an element $b$ acting (linearly) on $N$ so that

$$
\begin{aligned}
 b(n_1,\dots,n_m)b^{-1} &= (rn_1, \dots, r^mn_m) & \text{in }F.
\end{aligned}
$$

Now, we define the action $F\curvearrowright X\cong\mathbb{C}^k$.
First, define auxiliary linear maps $v_j:N\to\mathbb{F}_p$, for $j \in \mathbb{Z}$, as follows:

$$
 v_j(n_1,\dots,n_m) = \sum_{i=1}^m r^{ij}n_i.
$$

Then, set $\lambda_j = v_j - v_{j+1}$.
Notice that, for every $j \in \mathbb{Z}$ and $n \in N$, it holds $v_j(bnb^{-1}) = v_{j+1}(n)$.
Hence, we also have $\lambda_j(bnb^{-1}) = \lambda_{j+1}(n)$.

:::{prf:remark}
:label: rem-mgr-span

The functionals $\lambda_j$ span the whole $N^*$. In fact, let $n \in N$ be such that $v_j(n)$ does not depend on $j$; then, the polynomial $P(T) = \sum_{i=1}^m n_i T^i$ outputs the same value when evaluated at $r^0, \dots, r^{k-1}$, which are $k>m$ distinct points, implying that $P(T)$ is constant and, therefore, that $n = 0$.
:::

Finally, we define the action of $F$ on $X$ by setting

$$
\begin{aligned}
n \cdot (x_0,\dots,x_{k-1}) &= (e^{\lambda_0(n)\frac{2\pi\iota}{p}}x_0,\dots, e^{\lambda_{k-1}(n)\frac{2\pi\iota}{p}}x_{k-1}) & n \in N\\
b \cdot (x_0, \dots, x_{k-1}) &= e^{\frac{2\pi\iota}{k^2}}(x_1,\dots,x_{k-1},x_0). &
\end{aligned}
$$

The fact that the definition of the action is well posed follows from the equality $\lambda_j(bnb^{-1}) = \lambda_{j+1}(n)$.
This completes the definition of the group $A_{m,k}$.

:::{prf:lemma}
:label: lem-mgr-stabiliser

Let $0 \neq x \in X$.
Then, $H_x$ (the stabiliser of $x$ in $F$) is contained in $N$. In particular, it is Abelian.
:::

:::{prf:proof}

We have to prove that an element $nb^s \in F$, with $s \in \mathbb{Z}$ not divisible by $k^2$, fixes only the point $0 \in X$.
Suppose that it fixes some $x = (x_0, \dots, x_{k-1})$.
Then, we have

$$
\begin{aligned}
e^{s\frac{2\pi\iota}{k^2}} (e^{\lambda_0(n)\frac{2\pi\iota}{p}}x_{s}, e^{\lambda_1(n)\frac{2\pi\iota}{p}}x_{s+1},\dots) = (x_0, x_1, \dots),
\end{aligned}
$$

where the indices for the coordinates of $x$ are interpreted modulo $k$.
Let $L$ be the smallest positive integer such that $sL$ is a multiple of $k$, i.e., $L = \frac{k}{\gcd(k,s)}$.
Then, for every $i \in \{0,\dots k-1\}$,

$$
 x_i =  e^{sL\frac{2\pi\iota}{k^2}}\cdot e^{(\lambda_i + \lambda_{i+s} + \dots + \lambda_{i+(L-1)s})(n)\frac{2\pi\iota}{p}} x_i.
$$

Since $k^2$ and $p$ are coprime, if $x_i \neq 0$ for some $i$ then both exponentials in the last formula must equal $1$; in particular, $sL$ should be divisible by $k^2$, but this is not the case.
:::

We deduce that, for $0 \neq x \in X$, the stabiliser is

$$
 H_x = \bigcap_{x_i\neq 0} \ker \lambda_i \le N.
$$ (eq-mgr-stabiliser)

For $0 \neq x \in X$, denote by $r(x) \in \{1,\dots, m\}$ the codimension of $H_x$ in $N$. Since all irreducible representations of $H_x$ have dimension $1$, any irreducible representation of $A_{m,k}$ lying over $x$ has dimension $k^2 p^{r(x)}$.

On the other hand, the irreducible representations of $A_{m,k}$ lying over $0$ correspond exactly to the irreducible representations of $F = H_0$.
To determine them, recall that $F = N \rtimes \langle b \rangle$, so that we can use the general theory presented before (with $\mathbb{K} = \mathbb{F}_p$).
The stabiliser in $\langle b \rangle$ of any point of $\widehat{N}$ is a subgroup containing $\langle b^k\rangle$; therefore, it has index at most $k$. Hence, every irreducible representation of $F$ has dimension at most $k$.
Consider the representation $\tau$ of $F$ of dimension $k$ (on the Hilbert space $\mathbb{C}^k$) defined by

$$
\begin{aligned}
(n \xi)_j &= e^{v_j(n)\frac{2\pi\iota}{p}}\xi_j & n\in N\\
(b \xi)_j &= \xi_{j+1}
\end{aligned}
$$

where the index $j$ is considered modulo $k$.
This representation is irreducible: it corresponds to the representation lying over the point $(1,\dots,1) \in \mathbb{F}_p^m \cong \widehat{N}$, whose stabiliser in $\langle b\rangle$ is $\langle b^k \rangle$, on which we consider the trivial representation.

:::{prf:proposition}
:label: prop-mgr-first-family-pedersen

$\mathrm{rk}_\mathrm{P}(A_{m,k}) = \omega m + k$.
:::

:::{prf:proof}

It follows from {eq}`eq-mgr-stabiliser` and {prf:ref}`rem-mgr-span` that, if $x \in X\setminus\{0\}$ has $r(x) < m$, then it is a limit of points $y \in X$ with $r(y)=r(x)+1$.
Moreover, $0 \in X$ is a limit of points $y \in X\setminus\{0\}$ with $r(y) = 1$.
It follows from {prf:ref}`lem-mgr-lifting-limits` that $\ell_\mathrm{P}(A_{m,k}) \ge m + 1$, and more precisely that $\partial_m\widehat{A_{m,k}}$ contains all representations lying over $0$.

On the other hand, every $x \in X\setminus\{0\}$ has a neighbourhood in $X$ containing only points $y$ with $r(y)\ge r(x)$.
By {prf:ref}`lem-mgr-limits-lie-over`, this implies that every $[\pi]$ lying over a point $x\in X\setminus\{0\}$ has order at most $m-r(x)$.
Thus $\partial_m \widehat{A_{m,k}}$ consists precisely of the classes of representations lying over $0$, thus is homeomorphic to $\widehat{F}$, which is discrete; all these points belong to the stratum $\sigma_m \widehat{A_{m,k}}$, and they have Pedersen weight at most $k$, with $[\tau]$ having weight exactly $k$. This proves that $\mathrm{rk}_\mathrm{P}(A_{m,k}) = \omega m + k$.
:::

:::{prf:proposition}
:label: prop-mgr-first-family-fell

$\mathrm{rk}_\mathrm{F}(A_{m,k}) = \omega m + 1$.
:::

:::{prf:proof}

Since $\mathrm{rk}_\mathrm{P}(A_{m,k}) = \omega m + k$, we know from {prf:ref}`prop-mgr-fell-pedersen` and {prf:ref}`cor-mgr-frank-form` that $\mathrm{rk}_\mathrm{F}(A_{m,k}) \le \omega m + 1$.
Let $(U,a)$ be a positive local section around $[\tau]$.
To prove the proposition, it is enough to show that
$[\tau] \in \partial_m U$, where $U$ is endowed with the weight $w_a$.

Given any $x \in X\setminus\{0\}$, consider the partition of $\{0, \dots, k-1\}$ in which two indices $j_1,j_2$ are put in the same set if and only if $v_{j_1}(n) = v_{j_2}(n)$ for every $n \in H_x$.
We call a set $C$ in this partition a *piece* over $x$.
If $C$ is a piece over $x$, we denote by $\chi_C:H_x\to U(1)$ the character of $H_x$ given by $\chi_C(n) = e^{v_j(n)\frac{2\pi\iota}{p}}$, where $j \in C$.
Notice that the multiplicity of $\chi_C$ in $\tau_{\restriction H_x}$ is equal to the cardinality $|C|$; by {prf:ref}`lem-mgr-decomposition`, it is also equal to the multiplicity of $\tau$ in $\pi_{0,\chi_C}$.

First, we prove that there exists a ball $W$ around $0 \in X$ such that, for every $x \in W\setminus\{0\}$ and any piece $C$ over $x$, we have $\pi_{x,\chi_C} \in U$ and $w_a(\pi_{x,\chi_C}) \ge |C|\cdot w_a(\tau)$.
By contradiction, suppose there is a sequence $x^{(i)}\to 0$ with pieces $C^{(i)}$ over $x^{(i)}$ which do not satisfy the condition.
We can assume, by finiteness, that $H = H_{x^{(i)}}$ and $C = C^{(i)}$ are constant.
Now, at the level of matrix entries (after fixing a common Hilbert space for the representations) $\pi_{x^{(i)},\chi_C}$ converges to $\pi_{0,\chi_C}$, and the latter contains $\tau$ with multiplicity $|C|$, proving that eventually $w_a(\pi_{x^{(i)},\chi_C}) \ge |C|\cdot w_a(\tau)$, by lower semicontinuity of matrix rank.
Moreover, $[\pi_{x^{(i)},\chi_C}] \to [\tau]$, so that eventually $\pi_{x^{(i)},\chi_C} \in U$.
This proves the existence of $W$.

We now claim that, for any $x \in W\setminus\{0\}$ and any piece $C$ over $x$, we have $[\pi_{x,\chi_C}] \in \partial_{m-r(x)}U$.
We proceed by downward induction on $r(x)$, with base case $r(x) = m$ being trivial.
If $r(x) < m$, then $H_x \neq\{0\}$, so by {prf:ref}`rem-mgr-span` $C$ cannot contain all indices: there must be $j \in C$ such that $j+1\not\in C$ (interpret the indices modulo $k$), corresponding to the fact that for the same $j$ the function $\lambda_j$ does not vanish on $H_x$. In particular, $x_j = 0$.
Now, define a sequence of points $x^{(i)}$ converging to $x$, obtained from $x$ just by changing the $j$-th coordinate to be small and nonzero.
Let $C^{(i)}$ be the piece over $x^{(i)}$ containing $j$. Notice that $C^{(i)}$ contains $C$ but is strictly bigger, since it also contains the piece over $x$ containing $j+1$, which we call $D$.
Up to passing to a subsequence, we can assume that $C'=C^{(i)}$ is constant.
At the level of matrix entries, $\pi_{x^{(i)},\chi_{C'}}$ converges to $\pi_{x,\chi_{C'}}$, and the latter contains both $\pi_{x,\chi_C}$ and $\pi_{x,\chi_D}$ (by {prf:ref}`lem-mgr-decomposition`).
This implies that $w_a(\pi_{x^{(i)},\chi_{C'}}) \ge w_a(\pi_{x,\chi_C}) + w_a(\pi_{x,\chi_D}) \ge w_a(\pi_{x,\chi_C}) + |D|\cdot w_a(\tau) > w_a(\pi_{x,\chi_C})$, for all sufficiently large $i$.
Moreover, by inductive hypothesis $[\pi_{x^{(i)},\chi_{C'}}] \in \partial_{m-r(x)-1}U$, and we deduce that $[\pi_{x,\chi_C}] \in \partial_{m-r(x)}U$, as claimed.

To conclude, notice that there is a sequence of points $x\in X\setminus\{0\}$, with $r(x) = 1$, converging to $0$, so that by {prf:ref}`lem-mgr-lifting-limits` there are representations in $\partial_{m-1}U$ that converge to $\tau$; in particular, consider $\pi_{x,\chi_C}$ with $C$ a piece with cardinality at least $2$, so that they have weight at least $2\cdot w_a(\tau)$.
This proves that $[\tau] \in \partial_m U$.
:::

**The second family.** 
Now, for every positive integer $m$, we construct a group $B_m$  with Pedersen rank $\omega(m+1) + 1$ and Fell rank $\omega m + 1$.
These groups are obtained through a small modification of the previous construction.

Let $k$ be a prime number bigger than $m$ (e.g., the smallest prime $k$ such that $k > m$). Thus, define $F$ and its action on $X\cong \mathbb{C}^k$ as before.
Then, add a summand $\mathbb{C}$ to $X$, and extend the action of $F$ on $X\oplus\mathbb{C}$ by letting $N$ act trivially on the new factor $\mathbb{C}$, and $b$ act on it as multiplication by $e^{\frac{2\pi\iota}{k}}$.
We set $B_m = \mathbb{C}^{k+1}\rtimes F$ with the corresponding dual action.

Let $\pi$ be an irreducible representation of $B_m$.
If $\pi$ lies over a point $(x,w) \in X\oplus\mathbb{C}$, with $x\neq 0$, then its dimension is, as before, equal to $k^2p^{r(x)}$, since the stabiliser of $(x,w)$ is still $H_x \le N$.
If $\pi$ lies over $(0,w)$, with $w\neq 0$, then it has dimension $k$, because the stabiliser of $(0,w)$ is the Abelian group $N\times\langle b^k \rangle$.
Instead, since the stabiliser of $(0,0)$ is $F$, the representations over it correspond to irreducible representations of $F$; these have dimensions $1$ and $k$ (recall that $k$ is prime).

:::{prf:proposition}
:label: prop-mgr-second-family

$\mathrm{rk}_\mathrm{P}(B_m) = \omega(m+1) + 1$ and $\mathrm{rk}_\mathrm{F}(B_m) = \omega m + 1$.
:::

:::{prf:proof}

Exactly as in the computation of $\mathrm{rk}_\mathrm{P}(A_{m,k})$, we have that a representation over $(x,w)$ with $x\neq 0$ lies in stratum number $m-r(x) \in \{0,\dots,m-1\}$.
Thus, $\partial_m\widehat{B_m}$ consists of the representations lying over points of the form $(0,w)$, which have dimensions $1$ and $k$.
The next step removes the representations having dimension $k$, leaving in the $(m+1)$-th stratum the one dimensional representations. Therefore, $\mathrm{rk}_\mathrm{P}(B_m) = \omega(m+1)+1$.

{prf:ref}`cor-mgr-frank-form` and {prf:ref}`prop-mgr-fell-constraint` imply that $\mathrm{rk}_\mathrm{F}(B_m) \le \omega m + 1$.
On the other hand, $\mathrm{rk}_\mathrm{F}(B_m) \ge \mathrm{rk}_\mathrm{F}(A_{m,k}) = \omega m + 1$, because $\widehat{B_m}$ contains $\widehat{A_{m,k}}$ as a closed subspace, corresponding to representations lying over $X\times\{0\}$ (and positive local sections for $B_m$ restrict to positive local sections for $A_{m,k}$, with the same weights), thus the inequality follows from {prf:ref}`rem-mgr-restriction`.
:::

**The remaining pairs.** 
All the remaining pairs of allowed Fell and Pedersen ranks are obtained by taking direct products of the groups considered so far. More precisely, we have, using {prf:ref}`lem-mgr-product-f` and {prf:ref}`lem-mgr-product-p`:

| parameters | group | $\mathrm{rk}_\mathrm{F}$ | $\mathrm{rk}_\mathrm{P}$ |
|---|---|---|---|
| $m\ge 1, k>m$ | $A_{m,k}$ | $\omega m + 1$ | $\omega m + k$ |
| $m\ge 1, k > m$ | $A_{m,k}\times SU(2)$ | $\omega m + 1$ | $\omega (m + 1)$ |
| $m\ge 1, n\ge 0$ | $B_m\times D_\infty^n\times SU(2)$ | $\omega m + 1$ | $\omega(m+n+2)$ |
| $m\ge 1, n\ge 0, k\ge 1$ | $B_m\times D_\infty^n\times \Gamma_k$ | $\omega m + 1$ | $\omega(m+n+1)+k$ |


(sec-mgr-derivations)=
## The results of [](#sec-ranks-moore-groups)

In the notation of this section, the Pedersen and Fell ranks of a second countable Moore
group are those of {prf:ref}`def-la-mgr-ranks`, and the positive local sections are
the local sections of {prf:ref}`def-la-spr-ranks`.

:::{prf:proof}

*Proof of {prf:ref}`thm-la-mgr-pedersen`.* The decomposition of $\widehat G$ into the open sets $Y_i$, with the dimensions in $Y_i$
taken in $\{i,2i,\ldots,[G:H]\,i\}$, is the one in the proof of
{prf:ref}`thm-mgr-pedersen-length-bound`, where {prf:ref}`lem-mgr-disjoint-open` gives
$\ell_P(G)\leq[G:H]$; the bound $\operatorname{rk}_P(G)<\omega^2$ is
{prf:ref}`thm-mgr-pedersen-rank-bound`.
:::

:::{prf:proof}

*Proof of {prf:ref}`prop-la-mgr-fell`.* Item (1) is {prf:ref}`prop-mgr-mu-rank`. In item (2), the bound on the Fell rank of
a point is {eq}`eq-mgr-bound-with-dim`, proved in the proof of
{prf:ref}`prop-mgr-fell-constraint`; the form of the Fell rank of $G$ is the
paragraph before {prf:ref}`prop-mgr-fell-constraint`, which uses
{prf:ref}`prop-mgr-fell-pedersen`, {prf:ref}`thm-mgr-pedersen-rank-bound` and
{prf:ref}`cor-mgr-frank-form`; and the lower bound on the Pedersen rank is
{prf:ref}`prop-mgr-fell-constraint`.
:::

:::{prf:proof}

*Proof of {prf:ref}`prop-la-mgr-products`.* Item (1) is {prf:ref}`lem-mgr-product-f`. In item (2), the irreducible representations of
$G\times L$ are the products $\pi\otimes\rho$, of dimension $\dim\pi\cdot\dim\rho$, by the
identification recalled in Subsection [](#sec-mgr-direct-products), and the formula for the
Pedersen lengths of points is {prf:ref}`lem-mgr-product-p`.
:::

:::{prf:proof}

*Proof of {prf:ref}`prop-la-mgr-fell-one`.* These are the computations of Subsection [](#sec-mgr-examples-with-fell-rank-1), which
use {prf:ref}`prop-mgr-fell-constraint` and {prf:ref}`prop-mgr-fell-pedersen` for the Fell ranks
and {prf:ref}`lem-mgr-product-f` and {prf:ref}`lem-mgr-product-p` for the products.
:::

:::{prf:proof}

*Proof of {prf:ref}`prop-la-mgr-higher`.* Item (1) is {prf:ref}`prop-mgr-first-family-pedersen`
and {prf:ref}`prop-mgr-first-family-fell`, and item (2) is
{prf:ref}`prop-mgr-second-family`. Item (3) is the table at the end of
Subsection [](#sec-mgr-higher-fell-ranks), obtained from these propositions, the groups of
Subsection [](#sec-mgr-examples-with-fell-rank-1) and
{prf:ref}`lem-mgr-product-f` and {prf:ref}`lem-mgr-product-p`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-la-mgr-classification`.* The manuscript proves {prf:ref}`thm-la-mgr-classification` in
Subsections [](#sec-mgr-pedersenbound) to [](#sec-mgr-realizations); we collect the
argument. If $G$ is a second countable Moore group, then $\mathrm{rk}_\mathrm{P}(G)<\omega^2$
by {prf:ref}`thm-mgr-pedersen-rank-bound`, $\mathrm{rk}_\mathrm{F}(G)=\omega m+1$ for an
integer $m\geq0$ by the paragraph before {prf:ref}`prop-mgr-fell-constraint`, and
$\mathrm{rk}_\mathrm{P}(G)\geq\omega m+(m+1)$ by {prf:ref}`prop-mgr-fell-constraint`.
Conversely, for $m=0$ every $\beta$ with $1\leq\beta<\omega^2$ is the Pedersen rank of a group
$D_\infty^n\times SU(2)$ or $D_\infty^n\times\Gamma_k$ of Fell rank $1$
(Subsection [](#sec-mgr-examples-with-fell-rank-1)). For $m\geq1$, an ordinal $\beta$ with
$\omega m+(m+1)\leq\beta<\omega^2$ is $\omega m+k$ with $k>m$, realised by $A_{m,k}$, or
$\omega(m+1)$, realised by $A_{m,k}\times SU(2)$, or $\omega(m+n+1)+l$ with $n\geq0$ and
$l\geq1$, realised by $B_m\times D_\infty^n\times\Gamma_l$, or $\omega(m+n+2)$ with $n\geq0$,
realised by $B_m\times D_\infty^n\times SU(2)$; the Fell rank of each of these groups is
$\omega m+1$ (Subsection [](#sec-mgr-higher-fell-ranks)).

(Added for the encyclopaedia.) By the case $m=0$, every ordinal $\beta$ with
$1\leq\beta<\omega^2$ is a Pedersen rank, and no other ordinal is, since
$\omega m+(m+1)\geq1$; every ordinal $\omega m+1$ with $m\geq0$ is a Fell rank, with
$\beta=\omega m+m+1$. This is the last assertion of the theorem.
:::


