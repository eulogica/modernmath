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
$H$ (Section I.9 of {cite}`Davidson1996`). A vector $x$ is *cyclic* for
$\pi$ if $\pi(A)x$ is dense in $H$. Two representations $\pi_1$, $\pi_2$ are
*unitarily equivalent* if $\pi_2=U\pi_1(\cdot)U^*$ for a unitary
$U\colon H_1\to H_2$.
:::

:::{prf:lemma}
:label: lem-irreducible-commutant

A representation $\pi$ of a C*-algebra is topologically irreducible if and
only if its commutant $\pi(A)'$ consists of the scalar multiples of the
identity (Lemma I.9.1 of {cite}`Davidson1996`).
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
on $H$. For every $T\in B(H)$, every finite-dimensional subspace $K\subseteq H$
and every $\varepsilon>0$ there is $a\in A$ such that $\pi(a)|_K=T|_K$ and
$\|a\|<\|T\|+\varepsilon$ (Theorem I.9.4 of {cite}`Davidson1996`). Davidson
attributes the theorem to Kadison
(Chapter I, Notes and Remarks of {cite}`Davidson1996`).
Compare the Jacobson density theorem, {prf:ref}`thm-jacobson-density`.
:::

:::{prf:proof}
By {prf:ref}`lem-irreducible-commutant` and the double commutant theorem,
the SOT-closure of $\pi(A)$ is $B(H)$. By Kaplansky's density theorem and
{prf:ref}`thm-homomorphisms`, for every $S\in B(H)$ and $\delta>0$ there is
$a\in A$ with $\|a\|\leq\|S|_K\|$ and $\|(\pi(a)-S)|_K\|<\delta$
(Lemma I.9.2 of {cite}`Davidson1996`). Apply this first to $T$, then recursively to
the successive errors $T-\pi(a_0+\cdots+a_n)$ on $K$, with geometrically
decreasing tolerances; the series $a=\sum_na_n$ converges and satisfies
$\pi(a)|_K=T|_K$ and $\|a\|<\|T\|+\varepsilon$.
:::

:::{prf:corollary}
:label: cor-topological-algebraic

Every topologically irreducible representation of a C*-algebra is
algebraically irreducible (Theorem I.9.3 of {cite}`Davidson1996`). A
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
$\pi$ is (Lemma I.9.14 of {cite}`Davidson1996`).
:::

:::{prf:lemma}
:label: lem-restriction-to-ideal

Let $\pi$ be a representation of a C*-algebra $A$ on $H$ and $J$ an ideal of
$A$. Then the projection onto $\overline{\pi(J)H}$ lies in the centre of
$\pi(A)''$. If $\pi$ is irreducible and $\pi(J)\neq0$, then the restriction of
$\pi$ to $J$ is irreducible (Lemma I.9.15 of {cite}`Davidson1996`).
:::

:::{prf:proposition}
:label: prop-cyclic-decomposition

Every non-degenerate representation of a C*-algebra is a direct sum of cyclic
representations (Proposition II.1.2 of {cite}`Davidson1996`).
:::

:::{prf:proof}
For a unit vector $x$, the closed subspace $\overline{\pi(A)x}$ is invariant
and contains $x$, since $\pi(A)$ has trivial null space. A maximal family of
mutually orthogonal subspaces of this form, given by Zorn's lemma, spans $H$.
:::
