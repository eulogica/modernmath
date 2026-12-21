---
description: "The unitary group U(n) of unitary matrices and U(H) of a Hilbert space, unitary representations of topological groups, and the unitary dual."
---

(sec-unitary-duals)=
# Unitary groups, representations and the unitary dual

For $n\geq1$, the *unitary group* $U(n)$ is the group of unitary $n\times n$
matrices: the complex matrices $u$ with $u^*u=uu^*=1$, where $u^*$ is the conjugate
transpose of $u$, under matrix multiplication. These are the matrices of the linear
maps of $\mathbb{C}^n$ that preserve its inner product, and $U(1)$ is the circle
group.

More generally, the unitary group $U(H)$ of a complex Hilbert space $H$ consists of
the surjective linear maps of $H$ to itself that preserve its inner product, with
composition as the group operation. A *unitary representation* of a topological group
on $H$ is a homomorphism from the group to $U(H)$ that is continuous for the strong
operator topology ({prf:ref}`def-unitary-representation`). For example, integers
$k_1,\dots,k_n$ give the unitary representation
$z\mapsto\operatorname{diag}(z^{k_1},\dots,z^{k_n})$ of the circle group on
$\mathbb{C}^n$. The strong operator topology on $U(H)$ is discussed among the
examples in the entry on Polish groups ([](#sec-polish-groups)).

This entry contains:

- {prf:ref}`def-unitary-representation`: unitary representations, irreducibility and
  equivalence;
- {prf:ref}`def-group-cstar-algebra`: the group C*-algebra;
- {prf:ref}`thm-unitary-dual`: the unitary dual and the Fell topology;
- {prf:ref}`thm-frobenius-reciprocity`: Frobenius reciprocity for induced
  representations;
- {prf:ref}`thm-dual-products`: the dual of a product of groups.

A unitary representation of a locally compact group is the same thing as a
nondegenerate representation of its group C*-algebra. The dual of the group, the
set of its irreducible unitary representations up to equivalence, is therefore the
spectrum of a C*-algebra, and it carries the topology of that spectrum, which Fell
described through weak containment. This entry fixes these notions and collects the
facts on restriction, induction and products of groups that are used for Moore
groups in [](#sec-moore-groups) and [](#sec-ranks-moore-groups).

:::{prf:definition} Unitary representations
:label: def-unitary-representation

Let $G$ be a topological group. A *unitary representation* of $G$ is a pair
$(\pi,H_\pi)$ of a complex Hilbert space $H_\pi$ and a homomorphism $\pi$ from $G$ to
the unitary group $U(H_\pi)$ that is continuous for the strong operator topology; on
$U(H_\pi)$ the strong and the weak operator topologies coincide
(13.1.1 and 13.1.2 of {cite}`Dixmier1977`), I.3.2.9 of {cite}`Blackadar2006`. The
*dimension* $\dim\pi$ of $\pi$ is the Hilbert dimension of $H_\pi$. The closed
subspaces of $H_\pi$ invariant under $\pi(G)$ give the *subrepresentations* of
$\pi$, and $\pi$ is *irreducible* if $H_\pi\neq0$ and its only closed invariant
subspaces are $0$ and $H_\pi$; two unitary representations are *equivalent* if a
unitary operator between their spaces intertwines them
(13.1.3 and 13.1.4 of {cite}`Dixmier1977`). The set of equivalence classes of irreducible
unitary representations of $G$ is written $\widehat G$; we write $\pi$ also for the
class of $\pi$. If $\rho$ is irreducible and $\pi$ is finite-dimensional,
$m(\rho,\pi)$ is the *multiplicity* of $\rho$ in $\pi$, the number of summands
equivalent to $\rho$ in a decomposition of $\pi$ into irreducible representations
(p. 694 of {cite}`ArchboldKaniuth1999`).
:::

:::{prf:definition} Group C*-algebras
:label: def-group-cstar-algebra

Let $G$ be a locally compact group with a left Haar measure $ds$. A unitary
representation $\pi$ of $G$ defines a representation
$\pi(f)=\int_Gf(s)\pi(s)\,ds$ of the Banach $*$-algebra $L^1(G)$, and the
*group C*-algebra* $C^*(G)$ is the completion of $L^1(G)$ for the norm
$\|f\|_*=\sup_\pi\|\pi(f)\|$, the supremum over the unitary representations of $G$
(13.9.1 of {cite}`Dixmier1977`), Section 3 of {cite}`Fell1960`. If $G$ is second countable,
then $C^*(G)$ is separable (13.9.2 of {cite}`Dixmier1977`). The group $G$ is *of
type I* if $C^*(G)$ is of type I ({prf:ref}`def-type-i-continuous-trace`)
(13.9.4 of {cite}`Dixmier1977`); for separable C*-algebras the notions of type I of
{cite}`Dixmier1977` and {cite}`Pedersen2018` agree with postliminality
(9.1 of {cite}`Dixmier1977`).
:::

:::{prf:theorem} The dual of a locally compact group
:label: thm-unitary-dual

Let $G$ be a locally compact group.

1. The extension $\pi\mapsto(f\mapsto\pi(f))$ is a bijection from the unitary
   representations of $G$ onto the nondegenerate representations of $C^*(G)$ on the same
   spaces, which preserves closed invariant subspaces, irreducibility and equivalence
   (13.3.5 and 13.9.3 of {cite}`Dixmier1977`), Section 3 of {cite}`Fell1960`. Thus $\widehat G$
   is the set of classes of irreducible representations of $C^*(G)$.
2. A unitary representation $\pi$ of $G$ is *weakly contained* in a set $S$ of
   unitary representations if $\ker\pi\supseteq\bigcap_{\sigma\in S}\ker\sigma$ as
   ideals of $C^*(G)$ (Theorem 1.2 and Section 3 of {cite}`Fell1960`),
   18.1.3 of {cite}`Dixmier1977`. The sets 
   
   $\{\pi\in\widehat G:\pi\text{ is weakly contained
     in }S\}$
   
   , for $S\subseteq\widehat G$, are the closures of a topology on $\widehat G$,
   the *Fell topology* (Section 4 and Lemma 1.6 of {cite}`Fell1960`); it is the inverse
   image of the Jacobson topology under the kernel map
   $\widehat G\to\operatorname{Prim}(C^*(G))$
   (3.1.5 and 18.1.1 of {cite}`Dixmier1977`). If $G$ is second countable and of type I, the
   kernel map is a homeomorphism (3.1.6 and 9.1 of {cite}`Dixmier1977`).
3. The representation $\pi$ is weakly contained in $S$ if and only if every
   function $s\mapsto\langle\pi(s)\xi,\xi\rangle$ of positive type associated with $\pi$
   is a limit, uniformly on compact subsets of $G$, of finite sums of functions of
   positive type associated with members of $S$ (Theorem 1.3 of {cite}`Fell1960`),
   18.1.4 of {cite}`Dixmier1977`; this is the definition of weak containment in
   Definition F.1.1 of {cite}`BekkaHarpeValette2008`.
4. If $\pi$ is weakly contained in $S$ and $H$ is a closed subgroup of $G$, then
   $\pi|_H$ is weakly contained in $\{\sigma|_H:\sigma\in S\}$
   (Corollary to Theorem 1.3 of {cite}`Fell1960`),
   Proposition F.3.4 of {cite}`BekkaHarpeValette2008`.
5. If $G$ is abelian, its irreducible unitary representations are its characters
   (13.6.3 of {cite}`Dixmier1977`), and the Fell topology of $\widehat G$ is the topology of
   the dual group ({prf:ref}`def-dual-group`) (18.1.6 of {cite}`Dixmier1977`).

:::

:::{prf:theorem} Frobenius reciprocity; Moore
:label: thm-frobenius-reciprocity

Let $G$ be a second countable locally compact group and $K$ a closed subgroup of $G$
such that $G/K$ carries a finite $G$-invariant measure, for instance an open subgroup
of finite index. If $L$ is an irreducible unitary representation of $K$ and $M$ a
finite-dimensional irreducible unitary representation of $G$, then the representation
$\operatorname{Ind}_K^GL$ induced in the sense of Mackey contains $M$ exactly as many
times as $M|_K$ contains $L$ (Section 4, p. 365 of {cite}`Moore1962`). If $K$ is open of
finite index, then $\dim\operatorname{Ind}_K^GL=[G:K]\dim L$
(p. 403 of {cite}`Moore1972`).
:::

:::{prf:theorem} Duals of products
:label: thm-dual-products

Let $G_1$ and $G_2$ be locally compact groups. Then
$C^*(G_1\times G_2)\cong C^*(G_1)\otimes_{\max}C^*(G_2)$ (Remark A.3 of {cite}`Choi2023`),
and the map $(\pi_1,\pi_2)\mapsto\pi_1\otimes\pi_2$ from
$\widehat{G_1}\times\widehat{G_2}$ to $(G_1\times G_2)^\wedge$ is injective, continuous
and relatively open (Section 2.4 and Proposition A.1 of {cite}`Choi2023`). If $G_1$ or
$G_2$ is of type I, it is surjective, hence a homeomorphism
(Remark 2.14 of {cite}`Choi2023`).
:::
