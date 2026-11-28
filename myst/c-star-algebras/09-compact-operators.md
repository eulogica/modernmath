(sec-compact-operators)=
# Compact operators and finite-dimensional C*-algebras

The C*-algebras of compact operators are the simplest infinite-dimensional
C*-algebras, and their representation theory is as simple as that of matrix
algebras: every representation is a direct sum of copies of the identity
representation. The same analysis classifies the finite-dimensional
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
:::

:::{prf:proposition}
:label: prop-calkin

If $H$ is a separable infinite-dimensional Hilbert space, then
$\mathcal{K}(H)$ is the only ideal of $B(H)$ other than $0$ and $B(H)$, and
the *Calkin algebra* $Q(H)=B(H)/\mathcal{K}(H)$ is a simple C*-algebra
(1.5.15 of {cite}`Pedersen2018`; Exercise I.14 of {cite}`Davidson1996`).
:::
