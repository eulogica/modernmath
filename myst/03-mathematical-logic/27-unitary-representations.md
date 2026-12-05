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
are *unitarily equivalent* (Definition 5.1 of {cite}`Hjorth2000`). This makes
$\mathrm{Rep}(G,U_\infty)$ a Polish $U_\infty$-space
(Lemma 5.2 of {cite}`Hjorth2000`). A representation $\rho$ is *irreducible* if
no closed subspace of $H$ other than $0$ and $H$ is invariant under all the
operators $\rho(g)$ (Definition 5.4 of {cite}`Hjorth2000`).
:::

:::{prf:lemma}
:label: lem-free-group-representations

Let $F_\infty$ be the free group on countably many generators
(Notation 5.5 of {cite}`Hjorth2000`).

1. Comeagre many $\rho\in\mathrm{Rep}(F_\infty,U_\infty)$ are irreducible
   (Lemma 5.6 of {cite}`Hjorth2000`).
1. Every orbit of $\mathrm{Rep}(F_\infty,U_\infty)$ is meagre
   (Lemma 5.7 of {cite}`Hjorth2000`).
1. Some $\rho\in\mathrm{Rep}(F_\infty,U_\infty)$ has a dense orbit and, for all
   $\tau$ in its orbit, all open $U\ni\tau$ and all open neighbourhoods $V$ of the
   identity in $U_\infty$, the local orbit $O(\tau,U,V)$ is somewhere dense
   (Lemma 5.8 of {cite}`Hjorth2000`).
:::

:::{prf:theorem} Hjorth
:label: thm-irreducible-representations

Unitary equivalence of irreducible representations of $F_\infty$ does not admit
classification by countable structures (Theorem 5.9 of {cite}`Hjorth2000`).
:::

:::{prf:proof}
By {prf:ref}`lem-free-group-representations`(1), the irreducible representations
contain an invariant dense $G_\delta$ set $C_0$. By (2) and (3), condition (5) of
{prf:ref}`thm-generic-turbulence-equivalences` holds, so some invariant dense
$G_\delta$ set $C_1$ is a turbulent Polish $U_\infty$-space. Then $C_0\cap C_1$ is an
invariant dense $G_\delta$ set, a turbulent Polish $U_\infty$-space consisting of
irreducible representations, and {prf:ref}`thm-hjorth-turbulence` applies
(proof of Theorem 5.9 of {cite}`Hjorth2000`).
:::

:::{prf:remark}
:label: rem-representations-abelian-by-finite

Hjorth states the general theorem, proved in his paper on the subject, that the
irreducible representations of a countable group $G$, up to unitary equivalence,
admit classification by countable structures if and only if $G$ is
abelian-by-finite, and proves in his book only the case of $F_\infty$
(Theorem 1.6 of {cite}`Hjorth2000`). For $G=\mathbb{Z}$ and all representations,
unitary equivalence is conjugacy of unitary operators, which is not classifiable
by countable structures by the theorem of Kechris and Sofronidis
({prf:ref}`thm-unitary-conjugacy-turbulent`) (Section 1.1 of {cite}`Hjorth2000`).
:::
