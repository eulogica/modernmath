---
description: "The unitary group U(n) consists of the n-by-n complex matrices that preserve the inner product. See the circle group U(1), unitary representations, and the unitary dual."
---

(sec-unitary-duals)=
# Unitary groups, representations, and the unitary dual

For $n\geq1$, the *unitary group* $U(n)$ consists of the complex $n\times n$
matrices that preserve the usual inner product on $\mathbb{C}^n$. These are
the matrices $u$ with $u^*u=uu^*=1$, where $u^*$ is the conjugate transpose
of $u$. The group operation is matrix multiplication. In particular, $U(1)$
is the [circle group](#sec-circle-group) of complex numbers of modulus one.

More generally, the unitary group $U(H)$ of a complex Hilbert space $H$ consists of
the surjective linear maps of $H$ to itself that preserve its inner product, with
composition as the group operation. A *unitary representation* of a topological group
on $H$ is a homomorphism from the group to $U(H)$ that is continuous for the strong
operator topology ({prf:ref}`def-unitary-representation`). For example, integers
$k_1,\dots,k_n$ give the unitary representation
$z\mapsto\operatorname{diag}(z^{k_1},\dots,z^{k_n})$ of the circle group on
$\mathbb{C}^n$. The strong operator topology on $U(H)$ is discussed among the
examples on the page about [Polish groups](#sec-polish-groups).

For the matrix groups $U(n)$ and $SU(n)$ and their orthogonal and symplectic analogues, see the page on
[unitary, orthogonal, and symplectic groups](#sec-unitary-orthogonal-and-symplectic-groups).

This page contains:

- {prf:ref}`def-unitary-representation`: unitary representations, irreducibility, and
  equivalence;
- {prf:ref}`def-group-cstar-algebra`: the group C*-algebra;
- {prf:ref}`thm-unitary-dual`: the unitary dual and the Fell topology;
- {prf:ref}`thm-frobenius-reciprocity`: Frobenius reciprocity for induced
  representations;
- {prf:ref}`thm-dual-products`: the dual of a product of groups.

A unitary representation of a locally compact group is the same thing as a
nondegenerate representation of its group C*-algebra. The dual of the group, the
set of its irreducible unitary representations up to equivalence, is therefore the
spectrum of a C*-algebra, and it carries the topology of that spectrum, which can be
described through weak containment. This page fixes these notions and collects the
facts on restriction, induction, and products of groups that are used for Moore
groups in [](#sec-moore-groups) and [](#sec-ranks-moore-groups).

:::{prf:definition} Unitary representations
:label: def-unitary-representation

Let $G$ be a topological group. A *unitary representation* of $G$ is a pair
$(\pi,H_\pi)$ of a complex Hilbert space $H_\pi$ and a homomorphism $\pi$ from $G$ to
the unitary group $U(H_\pi)$ that is continuous for the strong operator topology; on
$U(H_\pi)$ the strong and the weak operator topologies coincide. The
*dimension* $\dim\pi$ of $\pi$ is the Hilbert dimension of $H_\pi$. The closed
subspaces of $H_\pi$ invariant under $\pi(G)$ give the *subrepresentations* of
$\pi$, and $\pi$ is *irreducible* if $H_\pi\neq0$ and its only closed invariant
subspaces are $0$ and $H_\pi$; two unitary representations are *equivalent* if a
unitary operator between their spaces intertwines them. The set of equivalence classes of irreducible
unitary representations of $G$ is written $\widehat G$; we write $\pi$ also for the
class of $\pi$. If $\rho$ is irreducible and $\pi$ is finite-dimensional,
$m(\rho,\pi)$ is the *multiplicity* of $\rho$ in $\pi$, the number of summands
equivalent to $\rho$ in a decomposition of $\pi$ into irreducible representations.
:::

:::{prf:definition} Group C*-algebras
:label: def-group-cstar-algebra

Let $G$ be a locally compact group with a left Haar measure $ds$. A unitary
representation $\pi$ of $G$ defines a representation
$\pi(f)=\int_Gf(s)\pi(s)\,ds$ of the Banach $*$-algebra $L^1(G)$, and the
*group C*-algebra* $C^*(G)$ is the completion of $L^1(G)$ for the norm
$\|f\|_*=\sup_\pi\|\pi(f)\|$, the supremum over the unitary representations of $G$. If $G$ is second countable,
then $C^*(G)$ is separable. The group $G$ is *of
type I* if $C^*(G)$ is of type I ({prf:ref}`def-type-i-continuous-trace`); for separable C*-algebras the definitions of type I in use agree with postliminality.
:::

:::{prf:theorem} The dual of a locally compact group
:label: thm-unitary-dual

Let $G$ be a locally compact group.

1. The extension $\pi\mapsto(f\mapsto\pi(f))$ is a bijection from the unitary
   representations of $G$ onto the nondegenerate representations of $C^*(G)$ on the same
   spaces, which preserves closed invariant subspaces, irreducibility, and equivalence. Thus
   $\widehat G$ is the set of classes of irreducible representations of $C^*(G)$.
2. A unitary representation $\pi$ of $G$ is *weakly contained* in a set $S$ of
   unitary representations if $\ker\pi\supseteq\bigcap_{\sigma\in S}\ker\sigma$ as
   ideals of $C^*(G)$. The sets

   $\{\pi\in\widehat G:\pi\text{ is weakly contained
     in }S\}$, for $S\subseteq\widehat G$, are the closures of a topology on $\widehat G$,
   the *Fell topology*; it is the inverse
   image of the Jacobson topology under the kernel map
   $\widehat G\to\operatorname{Prim}(C^*(G))$. If $G$ is second countable and of type I, the
   kernel map is a homeomorphism.
3. The representation $\pi$ is weakly contained in $S$ if and only if every function
   $s\mapsto\langle\pi(s)\xi,\xi\rangle$ of positive type associated with $\pi$ is a limit,
   uniformly on compact subsets of $G$, of finite sums of functions of positive type
   associated with members of $S$; elsewhere this is taken as the definition of weak
   containment.
4. If $\pi$ is weakly contained in $S$ and $H$ is a closed subgroup of $G$, then
   $\pi|_H$ is weakly contained in $\{\sigma|_H:\sigma\in S\}$.
5. If $G$ is abelian, its irreducible unitary representations are its characters, and the Fell
   topology of $\widehat G$ is the topology of
   the dual group ({prf:ref}`def-dual-group`).

:::

:::{prf:theorem} Frobenius reciprocity
:label: thm-frobenius-reciprocity

Let $G$ be a second countable locally compact group and $K$ a closed subgroup of $G$
such that $G/K$ carries a finite $G$-invariant measure, for instance an open subgroup
of finite index. If $L$ is an irreducible unitary representation of $K$ and $M$ a
finite-dimensional irreducible unitary representation of $G$, then the unitary representation
$\operatorname{Ind}_K^GL$ of $G$ induced from $L$ contains $M$ exactly as many
times as $M|_K$ contains $L$. If $K$ is open of
finite index, then $\dim\operatorname{Ind}_K^GL=[G:K]\dim L$.
:::

:::{prf:theorem} Duals of products
:label: thm-dual-products

Let $G_1$ and $G_2$ be locally compact groups. Then
$C^*(G_1\times G_2)\cong C^*(G_1)\otimes_{\max}C^*(G_2)$,
and the map $(\pi_1,\pi_2)\mapsto\pi_1\otimes\pi_2$ from
$\widehat{G_1}\times\widehat{G_2}$ to $(G_1\times G_2)^\wedge$ is injective, continuous,
and relatively open. If $G_1$ or
$G_2$ is of type I, it is surjective, hence a homeomorphism.
:::

% history

Peter and Weyl decomposed the representations of compact Lie groups in 1927
{cite:p}`PeterWeyl1927`, and the measure of Haar extended their theory to all compact groups
with a countable basis {cite:p}`Haar1933`. Unitary representations of infinite dimension came
into view in quantum mechanics: Wigner determined irreducible ones of the inhomogeneous Lorentz
group in 1939 {cite:p}`Wigner1939`, in a paper that Hewitt and Ross name as the first they know
to deal with such representations explicitly (Notes to Section 22 of {cite}`HewittRoss1979`).
The general theory began in 1943 with the theorem of Gelfand and Raikov that every locally
compact group has enough irreducible unitary representations to separate its points
{cite:p}`GelfandRaikov1943`. In the late 1940s Segal studied the algebra $L^1(G)$ of such a
group and its representations {cite:p}`Segal1947Group`, and Godement the functions of positive
type, by means of which Godement also defined a topology on the set of irreducible unitary
representations {cite:p}`Godement1948`.

The topology of {prf:ref}`thm-unitary-dual` was described by Fell in 1960 {cite:p}`Fell1960`.
The equivalence theorem of that paper, which had been found independently by Takenouchi,
compares the kernels of representations of a C*-algebra with the positive functionals associated
with them. Fell deduced from it that the topology which the dual of a group inherits from its
group C*-algebra is the one of Godement, and introduced weak containment. A second paper treated
weak containment for induced representations {cite:p}`Fell1962Induced`. The text follows Fell
and the book of Dixmier {cite:p}`Dixmier1977`, where weak containment is defined by kernels as
here, while Bekka, de la Harpe, and Valette define it by functions of positive type
{cite:p}`BekkaHarpeValette2008`. The two operator topologies on the unitary group are compared
in the book of Blackadar {cite:p}`Blackadar2006`, and C*-algebras of type I are treated by
Pedersen {cite:p}`Pedersen2018`; the notation for multiplicities is that of Archbold and Kaniuth
{cite:p}`ArchboldKaniuth1999`.

Mackey extended the induction of representations from finite groups to locally compact groups
with a countable basis {cite:p}`Mackey1952`, and generalised the Frobenius reciprocity theorem
to them in 1953 {cite:p}`Mackey1953`, two years after another generalisation by Mautner
{cite:p}`Mautner1951`. {prf:ref}`thm-frobenius-reciprocity` is due to Moore {cite:p}`Moore1962`.
It keeps the classical form of the statement, under the assumption of an invariant measure on
the quotient, and Moore used it again in the study of the groups whose irreducible
representations are all finite-dimensional {cite:p}`Moore1972`. The account of products in
{prf:ref}`thm-dual-products` is taken from Choi {cite:p}`Choi2023`.
