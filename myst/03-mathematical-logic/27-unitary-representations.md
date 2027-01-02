(sec-unitary-representations)=
# Classification of unitary representations

The representations of a countable group on a separable Hilbert space form a
Polish space on which the unitary group acts by conjugation, and unitary
equivalence of representations is the orbit equivalence relation. For the free
group on countably many generators the action is generically turbulent, and the
irreducible representations cannot be classified by countable structures.

:::{prf:definition} Spaces of representations
:label: def-representation-space

Let $U_\infty$ be the unitary group of an infinite-dimensional separable Hilbert
space $H$, a Polish group ({prf:ref}`ex-polish-groups`). For a countable group
$G$, $\mathrm{Rep}(G,U_\infty)$ is the set of homomorphisms $\rho\colon G\to U_\infty$,
a closed subset of the product $U_\infty^G$, and $U_\infty$ acts on it by
$(T\cdot\rho)(g)=T\circ\rho(g)\circ T^{-1}$. Two representations in the same orbit
are *unitarily equivalent*. This makes
$\mathrm{Rep}(G,U_\infty)$ a Polish $U_\infty$-space. A representation $\rho$ is *irreducible* if
no closed subspace of $H$ other than $0$ and $H$ is invariant under all the
operators $\rho(g)$.
:::

:::{prf:lemma}
:label: lem-free-group-representations

Let $F_\infty$ be the free group on countably many generators.

1. Comeagre many $\rho\in\mathrm{Rep}(F_\infty,U_\infty)$ are irreducible.
1. Every orbit of $\mathrm{Rep}(F_\infty,U_\infty)$ is meagre.
1. Some $\rho\in\mathrm{Rep}(F_\infty,U_\infty)$ has a dense orbit and, for all
   $\tau$ in its orbit, all open $U\ni\tau$, and all open neighbourhoods $V$ of the
   identity in $U_\infty$, the local orbit $O(\tau,U,V)$ is somewhere dense.
:::

:::{prf:theorem} Irreducible representations of the free group
:label: thm-irreducible-representations

Unitary equivalence of irreducible representations of $F_\infty$ does not admit
classification by countable structures.
:::

:::{prf:proof}
By {prf:ref}`lem-free-group-representations`(1), the irreducible representations
contain an invariant dense $G_\delta$ set $C_0$. By (2) and (3), condition (5) of
{prf:ref}`thm-generic-turbulence-equivalences` holds, so some invariant dense
$G_\delta$ set $C_1$ is a turbulent Polish $U_\infty$-space. Then $C_0\cap C_1$ is an
invariant dense $G_\delta$ set, a turbulent Polish $U_\infty$-space consisting of
irreducible representations, and {prf:ref}`thm-hjorth-turbulence` applies.
:::

:::{prf:remark}
:label: rem-representations-abelian-by-finite

More generally, the
irreducible representations of a countable group $G$, up to unitary equivalence,
admit classification by countable structures if and only if $G$ is
abelian-by-finite. Only the case of $F_\infty$ is proved here. For $G=\mathbb{Z}$ and all representations,
unitary equivalence is conjugacy of unitary operators, which is not classifiable
by countable structures
({prf:ref}`thm-unitary-conjugacy-turbulent`).
:::

% history

Hjorth calls the representation theory of infinite groups the area in which the division into
smooth and non-smooth classification problems received perhaps its first clear formulation
(Section 1.1 of {cite}`Hjorth2000`). The quotient Borel structure on the set of irreducible
representations up to unitary equivalence is named after Mackey, who introduced it in 1957, for
separable Banach $*$-algebras and for separable locally compact groups (pp. 149 and 154 of
{cite}`Mackey1957`; p. 51 of {cite}`Effros1965`). The paper proves that the structure for a group
is the one that comes from its algebra of integrable functions (Theorem 9.1 and its corollary, p.
155 of {cite}`Mackey1957`). In 1960 Dixmier gave the representations
of a separable $C^*$-algebra on a fixed separable Hilbert space the topology of pointwise
convergence, and showed that they and the irreducible ones among them form Polish spaces, on
which the unitary group acts by homeomorphisms with unitary equivalence as its orbit equivalence
relation (pp. 5–9 of {cite}`Dixmier1960Structures`). Theorems of Glimm of 1961 on
$C^*$-algebras {cite:p}`Glimm1961` and of Thoma on discrete groups together show that unitary
equivalence of the irreducible representations of a countable group is smooth exactly when the
group is abelian-by-finite; Thomas states them in this form (Theorem 1.1 of
{cite}`Thomas2015`). Thoma's theorem is that a discrete group is of type I if and
only if it is abelian-by-finite; Thoma proved it for countable groups in 1964 (Satz 6, p. 132 of
{cite}`Thoma1964`), and for all discrete groups in 1968 (p. 190 of {cite}`Thoma1968`).

Building on Thoma's work, Hjorth proved that for all other countable groups classification by
countable structures fails too, since the unitary group acts turbulently on an invariant set of
irreducible representations. This is the general theorem of
{prf:ref}`rem-representations-abelian-by-finite`. The proof was in a typed note of 1997, and the
book of 2000 states the theorem and proves it for the free group $F_\infty$ (Theorems 1.6 and 5.9
of {cite}`Hjorth2000`). Kechris's book of 2010 contains a proof of the general theorem (Theorem
H.9 of {cite}`Kechris2010`). Conjugacy of unitary operators, the case of all representations of
$\mathbb{Z}$, was treated by Kechris and Sofronidis {cite:p}`KechrisSofronidis2001`.

Later work passed from groups to $C^*$-algebras. Kerr, Li, and Pichot gave in 2010 criteria for
the turbulence of spaces of representations of a separable $C^*$-algebra, and extended Hjorth's
argument to the irreducible representations of every such algebra that is not of type I (Theorem
2.8 of {cite}`KerrLiPichot2010`). Farah proved independently that equivalence of pure states of
a separable $C^*$-algebra is either smooth or not classifiable by countable structures
{cite:p}`Farah2012`. Thomas compared the irreducible representations of different groups, and
proved that for any two countable amenable groups that are not abelian-by-finite the relations
of unitary equivalence have the same Borel complexity {cite:p}`Thomas2015`.

The text follows the fifth chapter of Hjorth's book.