(sec-representations)=
# Representations and irreducibility

A representation of a C*-algebra realises it by operators on a Hilbert space.
For C*-algebras there is only one notion of irreducibility: a representation
without closed invariant subspaces has no invariant subspaces at all, by
Kadison's transitivity theorem. Representations of an ideal extend uniquely
to the whole algebra.

:::{prf:definition} Representation
:label: def-representation

A *representation* of a C*-algebra $A$ on a Hilbert space $H$ is a
$*$-homomorphism $\pi\colon A\to B(H)$. It is *topologically
irreducible* if $\pi(A)$ has no closed invariant subspaces other than $0$ and
$H$, *algebraically irreducible* if it has no invariant linear subspaces
other than $0$ and $H$, and *non-degenerate* if $\pi(A)H$ is dense in
$H$. A vector $x$ is *cyclic* for
$\pi$ if $\pi(A)x$ is dense in $H$. Two representations $\pi_1$, $\pi_2$ are
*unitarily equivalent* if $\pi_2=U\pi_1(\cdot)U^*$ for a unitary
$U\colon H_1\to H_2$.
:::

:::{prf:lemma}
:label: lem-irreducible-commutant

A representation $\pi$ of a C*-algebra is topologically irreducible if and
only if its commutant $\pi(A)'$ consists of the scalar multiples of the
identity.
:::

:::{prf:proof}
A closed subspace is invariant under the self-adjoint set $\pi(A)$ if and only
if the projection onto it commutes with $\pi(A)$. If $\pi(A)'$ is larger than
the scalars, it is a von Neumann algebra containing a non-scalar self-adjoint,
hence a non-trivial projection ({prf:ref}`thm-projections-von-neumann`).
:::

:::{prf:theorem} Kadison's transitivity theorem
:label: thm-kadison-transitivity

Let $\pi$ be a topologically irreducible representation of a C*-algebra $A$
on $H$. For every $T\in B(H)$, every finite-dimensional subspace $K\subseteq H$,
and every $\varepsilon>0$ there is $a\in A$ such that $\pi(a)|_K=T|_K$ and
$\|a\|<\|T\|+\varepsilon$.
Compare the Jacobson density theorem, {prf:ref}`thm-jacobson-density`.
:::

:::{prf:proof}
By {prf:ref}`lem-irreducible-commutant` and the double commutant theorem,
the SOT-closure of $\pi(A)$ is $B(H)$. By Kaplansky's density theorem and
{prf:ref}`thm-homomorphisms`, for every $S\in B(H)$ and $\delta>0$ there is
$a\in A$ with $\|a\|\leq\|S|_K\|$ and $\|(\pi(a)-S)|_K\|<\delta$. Apply this first to $T$, then recursively to
the successive errors $T-\pi(a_0+\cdots+a_n)$ on $K$, with geometrically
decreasing tolerances; the series $a=\sum_na_n$ converges and satisfies
$\pi(a)|_K=T|_K$ and $\|a\|<\|T\|+\varepsilon$.
:::

:::{prf:corollary}
:label: cor-topological-algebraic

Every topologically irreducible representation of a C*-algebra is
algebraically irreducible. A
representation is therefore simply called *irreducible* when it has
these properties.
:::

:::{prf:proof}
Given unit vectors $x,y\in H$, {prf:ref}`thm-kadison-transitivity` gives
$a\in A$ with $\pi(a)x=y$; so every non-zero vector is cyclic, even
algebraically.
:::

:::{prf:lemma}
:label: lem-extension-from-ideal

Let $J$ be an ideal of a C*-algebra $A$ and $\pi$ a non-degenerate
representation of $J$ on $H$. Then there is a unique representation
$\tilde\pi$ of $A$ on $H$ extending $\pi$, given by
$\tilde\pi(a)\pi(j)x=\pi(aj)x$; and $\tilde\pi$ is irreducible if and only if
$\pi$ is irreducible.
:::

:::{prf:lemma}
:label: lem-restriction-to-ideal

Let $\pi$ be a representation of a C*-algebra $A$ on $H$ and $J$ an ideal of
$A$. Then the projection onto $\overline{\pi(J)H}$ lies in the centre of
$\pi(A)''$. If $\pi$ is irreducible and $\pi(J)\neq0$, then the restriction of
$\pi$ to $J$ is irreducible.
:::

:::{prf:proposition}
:label: prop-cyclic-decomposition

Every non-degenerate representation of a C*-algebra is a direct sum of cyclic
representations.
:::

:::{prf:proof}
For a unit vector $x$, the closed subspace $\overline{\pi(A)x}$ is invariant
and contains $x$, since $\pi(A)$ has trivial null space. A maximal family of
mutually orthogonal subspaces of this form, given by Zorn's lemma, spans $H$.
:::

% history

Representations of abstract C*-algebras by operators were first constructed by Gelfand and
Neumark in 1943, to show that every such algebra is an algebra of operators
{cite:p}`GelfandNeumark1943`. Segal turned to irreducible representations in 1947
{cite:p}`Segal1947`. Segal's interest in them came from two sides, the unitary representations
of locally compact groups and the mathematical foundations of quantum mechanics. In that paper a
representation is called irreducible when it has no closed invariant subspace apart from the
trivial ones, which is what is called topologically irreducible here, and a representation with
a cyclic vector is called normal. Segal showed that every C*-algebra of operators has enough
irreducible representations to separate its elements.

That these representations have no invariant subspaces at all was proved by Kadison in 1957
{cite:p}`Kadison1957Irreducible`, together with the stronger statement of
{prf:ref}`thm-kadison-transitivity`. In 1960 Glimm and Kadison gave a version for unitary
operators: when finitely many vectors are carried to finitely many others by some unitary
operator, this can be done by a unitary element of the algebra (Theorem 1 of
{cite}`GlimmKadison1960`).

The text follows Section I.9 of Davidson's book, whose notes contain the attribution of the
transitivity theorem to Kadison (Chapter I, Notes and Remarks of {cite}`Davidson1996`). The
decomposition into cyclic representations is in Section II.1 there.

% formalisation-note

Non-degenerate representations and the extension of a representation of an ideal are formalised in
Tau Ceti by the Tau Ceti contributors, in the files `Nondegenerate.lean` and `Ideal.lean` of the
folder `TauCeti/Analysis/CStarAlgebra/Representation`. Irreducible representations of C*-algebras,
and with them {prf:ref}`thm-kadison-transitivity`, were not found in Mathlib or in Tau Ceti.
