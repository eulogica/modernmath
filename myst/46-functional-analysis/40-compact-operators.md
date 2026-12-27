(sec-compact-operators)=
# Compact operators and finite-dimensional C*-algebras

The C*-algebras of compact operators are the simplest infinite-dimensional
C*-algebras, and their representation theory is as simple as that of matrix
algebras: every representation is a direct sum of copies of the identity
representation, and every automorphism of $M_n$ or of $\mathcal{K}$ is
implemented by a unitary. Glimm's
lemma describes the states of an algebra of operators that meets the compact
operators trivially. The same analysis classifies the finite-dimensional
C*-algebras, the building blocks of the AF algebras of
[](#sec-af-algebras).

We write $\mathcal{K}(H)$ for the C*-algebra of compact operators on $H$,
which is $M_n$ when $\dim H=n$, and $\mathcal{K}=\mathcal{K}(\ell^2)$.

:::{prf:lemma}
:label: lem-minimal-projection

Every non-zero C*-algebra $A$ of compact operators contains a minimal
projection $e$, and $eAe=\mathbb{C}e$. If $\pi$ is a non-zero representation
of $A$, there is a minimal projection $e$ of $A$ with $\pi(e)\neq0$, and
$\pi(e)$ has rank one when $\pi$ is irreducible.
:::

:::{prf:lemma}
:label: lem-irreducible-compact

The only irreducible C*-subalgebra of $\mathcal{K}(H)$ is $\mathcal{K}(H)$
itself.
:::

:::{prf:proof}
An irreducible C*-subalgebra $A$ contains a rank-one projection $e=\xi\xi^*$
by {prf:ref}`lem-minimal-projection`. By
{prf:ref}`cor-topological-algebraic`, for all vectors $x,y$ there are
$a,b\in A$ with $a\xi=x$ and $b\xi=y$, so $A$ contains $aeb^*=xy^*$. Hence $A$
contains every rank-one operator, and these span a dense subspace of
$\mathcal{K}(H)$.
:::

:::{prf:corollary}
:label: cor-compacts-simple

The C*-algebra $\mathcal{K}(H)$ is simple. An irreducible C*-subalgebra of
$B(H)$ that contains a non-zero compact operator contains $\mathcal{K}(H)$.
:::

:::{prf:corollary}
:label: cor-representations-compacts

Every irreducible representation of $M_n$ or of $\mathcal{K}$ is unitarily
equivalent to the identity representation.
:::

:::{prf:theorem}
:label: thm-compact-representations

Let $A$ be a non-degenerate C*-subalgebra of $\mathcal{K}(H)$. Every
non-degenerate representation of $A$ is a direct sum of irreducible representations, each
unitarily equivalent to a subrepresentation of the identity representation.
:::

:::{prf:theorem}
:label: thm-compact-structure

Let $A$ be a C*-subalgebra of $\mathcal{K}(H)$. There are Hilbert spaces
$H_i$, $i\geq1$, and integers $k_i\geq1$ such that, up to unitary equivalence,
$H=H_0\oplus\bigoplus_{i\geq1}H_i^{(k_i)}$ and
$A=0\oplus\bigoplus_{i\geq1}\mathcal{K}(H_i)^{(k_i)}$, where $H^{(k)}$ is
the direct sum of $k$ copies of $H$ and $T^{(k)}$ that of $k$ copies of $T$. Here $H_0$ is the common null space of
$A$.
:::

:::{prf:theorem}
:label: thm-finite-dimensional

Every finite-dimensional C*-algebra is $*$-isomorphic to a direct sum
$M_{n_1}\oplus\cdots\oplus M_{n_k}$ of full matrix algebras; in particular it
is unital. Every unital $*$-homomorphism
between two such algebras is determined, up to unitary equivalence, by the
matrix of multiplicities with which each summand of the first is embedded in
each summand of the second.
Compare the Wedderburn–Molien theorem, {prf:ref}`cor-wedderburn-algebras`.
:::

:::{prf:proposition}
:label: prop-calkin

If $H$ is a separable infinite-dimensional Hilbert space, then
$\mathcal{K}(H)$ is the only ideal of $B(H)$ other than $0$ and $B(H)$, and
the *Calkin algebra* $Q(H)=B(H)/\mathcal{K}(H)$ is a simple C*-algebra.
:::

:::{prf:corollary}
:label: cor-automorphisms-compacts

Every automorphism of $M_n$ has the form $\mathrm{Ad}\,u\colon a\mapsto
uau^*$ for a unitary $u$ in $M_n$, and every automorphism of $\mathcal{K}$ has
the form $\mathrm{Ad}\,U$ for a unitary $U$ in $B(\ell^2)$.
Compare the Skolem–Noether theorem, {prf:ref}`thm-skolem-noether`.
:::

:::{prf:proof}
An automorphism $\alpha$ of $M_n$ is a unital $*$-homomorphism of $M_n$ into
itself, and comparing dimensions shows that it embeds $M_n$ in $M_n$ with
multiplicity one, as the identity map does. By
{prf:ref}`thm-finite-dimensional` it is unitarily equivalent to the
identity: $\alpha=\mathrm{Ad}\,u$ for a unitary $u$ of $M_n$. In the case of
$\mathcal{K}$, if $e$ is a unit vector
and $\alpha(ee^*)=ff^*$, then $Ux=\alpha(xe^*)f$ defines a unitary $U$ with
$\alpha=\mathrm{Ad}\,U$.
:::

:::{prf:lemma} Glimm's lemma
:label: lem-glimm-vector-states

Let $A$ be a separable C*-subalgebra of $B(H)$ and $\varphi$ a state of $A$
that vanishes on $A\cap\mathcal{K}(H)$. Then there is a sequence of unit
vectors $x_n\in H$ converging weakly to $0$ such that the vector states
$a\mapsto\langle ax_n,x_n\rangle$ converge to $\varphi$ in the weak*
topology. In particular, if
$A\cap\mathcal{K}(H)=0$, every state of $A$ is a weak* limit of vector
states.
:::

% history

The ideals of $B(H)$ were first studied for their own sake by Calkin in 1941. The paper observes
that, for a separable space $H$, every two-sided ideal other than $B(H)$ consists of compact
operators, and that every non-zero one contains the operators of finite rank; this gives
{prf:ref}`prop-calkin` {cite:p}`Calkin1941`. Most of the paper is about the quotient by the
compact operators, now called the Calkin algebra: Calkin gave it a norm and represented it
faithfully by operators on a larger Hilbert space. Calkin also noted that $B(H)$ has further
ideals when $H$ is not separable.

Naimark showed in 1948 that the algebra of compact operators has only one irreducible
representation up to unitary equivalence {cite:p}`Naimark1948`, as Kaplansky recalls (Section 2
of {cite}`Kaplansky1951Structure`). The structure of the algebras of compact operators
({prf:ref}`thm-compact-structure`) grew out of Kaplansky's work on dual rings, in which every
closed one-sided ideal is the annihilator of its annihilator. In 1949 Kaplansky determined the
dual C*-algebras: they are the sums, with coefficients that vanish at infinity, of the algebras
of all compact operators on Hilbert spaces (Theorem 8.3 of {cite}`Kaplansky1949Normed`). In the
paper of 1951 that introduced the CCR algebras Kaplansky showed that these are exactly the
C*-algebras with a faithful representation by compact operators (Theorem 2.1 of
{cite}`Kaplansky1951Structure`).

That a finite-dimensional C*-algebra is a direct sum of matrix algebras was already standard
when Bratteli founded the theory of AF algebras on it in 1972. The description of the unital
inclusions between such algebras by their multiplicities, in {prf:ref}`thm-finite-dimensional`,
is the first step of that paper (Proposition 1.7 of {cite}`Bratteli1972`).

Glimm proved {prf:ref}`lem-glimm-vector-states` in 1960, in a paper on the extension of the
Stone–Weierstrass theorem to C*-algebras {cite:p}`Glimm1960StoneWeierstrass`; Davidson remarks
that the context was different (Chapter II, Notes and Remarks of {cite}`Davidson1996`).

The text follows Section I.10 of Davidson's book {cite:p}`Davidson1996`, and its Chapters II,
III, and V for Glimm's lemma, the finite-dimensional algebras, and the automorphisms. The
simplicity of the Calkin algebra is also in Pedersen's book (1.5.15 of {cite}`Pedersen2018`),
and Dixmier's book treats the representations and the isomorphisms of the algebras of compact
operators on arbitrary Hilbert spaces (Section 4.1 of {cite}`Dixmier1977`).

% formalisation-note

In Mathlib, the file `Mathlib/Analysis/Normed/Operator/ContinuousAlgEquiv.lean` by Monica Omar shows
that every continuous automorphism of $B(H)$ is given by a unitary. Two results are formalised in
Tau Ceti by the Tau Ceti contributors: {prf:ref}`prop-calkin` is in
`TauCeti/Analysis/CStarAlgebra/Calkin.lean`, and the assertion of {prf:ref}`thm-finite-dimensional`
on multiplicities is in the folder
`TauCeti/Analysis/CStarAlgebra/FiniteDimensional/MultiplicityMatrix`. That every finite-dimensional
C*-algebra is a direct sum of matrix algebras, and the results on the algebras of compact operators
and their representations, were not found in Mathlib or in Tau Ceti.
