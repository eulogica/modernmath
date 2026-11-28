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
which is $M_n$ when $\dim H=n$, and $\mathcal{K}=\mathcal{K}(\ell^2)$
(Section I.10 of {cite}`Davidson1996`).

:::{prf:lemma}
:label: lem-minimal-projection

Every non-zero C*-algebra $A$ of compact operators contains a minimal
projection $e$, and $eAe=\mathbb{C}e$. If $\pi$ is a non-zero representation
of $A$, there is a minimal projection $e$ of $A$ with $\pi(e)\neq0$, and
$\pi(e)$ has rank one when $\pi$ is irreducible
(Lemma I.10.1 of {cite}`Davidson1996`).
:::

:::{prf:lemma}
:label: lem-irreducible-compact

The only irreducible C*-subalgebra of $\mathcal{K}(H)$ is $\mathcal{K}(H)$
itself (Lemma I.10.2 of {cite}`Davidson1996`).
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
$B(H)$ that contains a non-zero compact operator contains $\mathcal{K}(H)$
(Corollaries I.10.3 and I.10.4 of {cite}`Davidson1996`).
:::

:::{prf:corollary}
:label: cor-representations-compacts

Every irreducible representation of $M_n$ or of $\mathcal{K}$ is unitarily
equivalent to the identity representation
(Corollary I.10.6 of {cite}`Davidson1996`).
:::

:::{prf:theorem}
:label: thm-compact-representations

Let $A$ be a non-degenerate C*-subalgebra of $\mathcal{K}(H)$. Every
non-degenerate representation of $A$ is a direct sum of irreducible representations, each
unitarily equivalent to a subrepresentation of the identity representation
(Theorem I.10.7 of {cite}`Davidson1996`).
:::

:::{prf:theorem}
:label: thm-compact-structure

Let $A$ be a C*-subalgebra of $\mathcal{K}(H)$. There are Hilbert spaces
$H_i$, $i\geq1$, and integers $k_i\geq1$ such that, up to unitary equivalence,
$H=H_0\oplus\bigoplus_{i\geq1}H_i^{(k_i)}$ and
$A=0\oplus\bigoplus_{i\geq1}\mathcal{K}(H_i)^{(k_i)}$, where $H^{(k)}$ is
the direct sum of $k$ copies of $H$ and $T^{(k)}$ that of $k$ copies of $T$
(Theorem I.10.8 of {cite}`Davidson1996`). Here $H_0$ is the common null space of
$A$.
:::

:::{prf:theorem}
:label: thm-finite-dimensional

Every finite-dimensional C*-algebra is $*$-isomorphic to a direct sum
$M_{n_1}\oplus\cdots\oplus M_{n_k}$ of full matrix algebras; in particular it
is unital (Theorem III.1.1 of {cite}`Davidson1996`). Every unital $*$-homomorphism
between two such algebras is determined, up to unitary equivalence, by the
matrix of multiplicities with which each summand of the first is embedded in
each summand of the second (Lemma III.2.1 of {cite}`Davidson1996`).
Compare the Wedderburn–Molien theorem, {prf:ref}`cor-wedderburn-algebras`.
:::

:::{prf:proposition}
:label: prop-calkin

If $H$ is a separable infinite-dimensional Hilbert space, then
$\mathcal{K}(H)$ is the only ideal of $B(H)$ other than $0$ and $B(H)$, and
the *Calkin algebra* $Q(H)=B(H)/\mathcal{K}(H)$ is a simple C*-algebra
(1.5.15 of {cite}`Pedersen2018`; Exercise I.12 of {cite}`Davidson1996`).
:::

:::{prf:corollary}
:label: cor-automorphisms-compacts

Every automorphism of $M_n$ has the form $\mathrm{Ad}\,u\colon a\mapsto
uau^*$ for a unitary $u$ in $M_n$, and every automorphism of $\mathcal{K}$ has
the form $\mathrm{Ad}\,U$ for a unitary $U$ in $B(\ell^2)$
(Lemma V.6.1 of {cite}`Davidson1996`).
Compare the Skolem–Noether theorem, {prf:ref}`thm-skolem-noether`.
:::

:::{prf:proof}
An automorphism $\alpha$ of $M_n$ is a unital $*$-homomorphism of $M_n$ into
itself, and comparing dimensions shows that it embeds $M_n$ in $M_n$ with
multiplicity one, as the identity map does. By
{prf:ref}`thm-finite-dimensional` it is unitarily equivalent to the
identity: $\alpha=\mathrm{Ad}\,u$ for a unitary $u$ of $M_n$. The case of
$\mathcal{K}$ is Lemma V.6.1 of {cite}`Davidson1996`: if $e$ is a unit vector
and $\alpha(ee^*)=ff^*$, then $Ux=\alpha(xe^*)f$ defines a unitary $U$ with
$\alpha=\mathrm{Ad}\,U$.
:::

:::{prf:lemma} Glimm's lemma
:label: lem-glimm-vector-states

Let $A$ be a separable C*-subalgebra of $B(H)$ and $\varphi$ a state of $A$
that vanishes on $A\cap\mathcal{K}(H)$. Then there is a sequence of unit
vectors $x_n\in H$ converging weakly to $0$ such that the vector states
$a\mapsto\langle ax_n,x_n\rangle$ converge to $\varphi$ in the weak*
topology (Lemma II.5.1 of {cite}`Davidson1996`). In particular, if
$A\cap\mathcal{K}(H)=0$, every state of $A$ is a weak* limit of vector
states. According to Davidson, Glimm proved this lemma in a different
context (Chapter II, Notes and Remarks of {cite}`Davidson1996`).
:::
