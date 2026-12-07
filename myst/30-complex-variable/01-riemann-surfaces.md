(sec-riemann-surfaces-classification)=
# Classification of Riemann surfaces

A Riemann surface is a connected complex manifold of dimension one, and
Riemann surfaces are classified up to conformal equivalence, the biholomorphic
bijections. Compact Riemann surfaces have concrete moduli. Hjorth and Kechris
measured the complexity of the classification of all Riemann surfaces: countable
subsets of $\mathbb{C}$ serve as complete invariants, conformal equivalence is
Borel, and it is Borel bireducible with the universal countable Borel
equivalence relation $E_\infty$. In complex dimension two, classification by
countable structures already fails.

:::{prf:theorem} Becker–Rubel–Henson
:label: thm-brh-domains

There is no reasonably definable assignment of points of a reasonably concrete
space as complete invariants for complex domains, the connected open subsets of
$\mathbb{C}$, up to conformal equivalence (Theorem 1.1 of {cite}`HjorthKechris2000`).
Hjorth and Kechris read “reasonably concrete space” as a standard Borel space
and “reasonably definable” as Borel measurable, so the theorem says that
conformal equivalence of complex domains is not smooth
(Section 1 of {cite}`HjorthKechris2000`).
:::

:::{prf:theorem} Hjorth–Kechris
:label: thm-riemann-countable-invariants

Answering a question of Becker, Rubel and Henson, there is a reasonably
definable assignment of countable subsets of $\mathbb{C}$ to Riemann surfaces
that is a complete invariant for conformal equivalence
(Theorem 1.2 of {cite}`HjorthKechris2000`).
:::

:::{prf:theorem} Hjorth–Kechris
:label: thm-riemann-universal

In a natural standard Borel space of parameters for Riemann surfaces, conformal
equivalence of Riemann surfaces, and of planar domains, is Borel and Borel
bireducible with $E_\infty$ (Theorem 4.1 of {cite}`HjorthKechris2000`; Theorem 11.13 of {cite}`Kechris2024`). The same holds for the domains
$\mathbb{H}\setminus S$, with $S$ a discrete subset of the upper half-plane
$\mathbb{H}$, and for the domains $\mathbb{D}\setminus S$, with $S$ discrete in
the disc $\mathbb{D}$ (Section 5.C of {cite}`HjorthKechris2000`). Conjugacy of discrete
subgroups of $PSL_2(\mathbb{R})$ is also Borel bireducible with $E_\infty$
(Theorem 5.2 of {cite}`HjorthKechris2000`).
:::

:::{prf:remark} Simpler classes of Riemann surfaces
:label: rem-riemann-simpler

Compact Riemann surfaces have a concrete classification through the classical
theory of moduli spaces, and so do the surfaces obtained from them by removing
finitely many points (Section 5.C of {cite}`HjorthKechris2000`). For the domains
$\mathbb{C}\setminus S$, with $S$ a discrete subset of $\mathbb{C}$, Picard's
great theorem shows that conformal equivalence is the orbit equivalence relation
of the action of the affine group $z\mapsto az+b$ on the discrete subsets of
$\mathbb{C}$ (Section 5.C of {cite}`HjorthKechris2000`). Since this group is
amenable, the relation is essentially amenable, and it is not smooth
(Section 8.1 of {cite}`Kechris2024`); Hjorth and Kechris conjecture that it is
essentially hyperfinite (Section 8.1 of {cite}`Kechris2024`).
:::

:::{prf:theorem} Hjorth–Kechris
:label: thm-complex-manifolds-dimension-two

For $n\geq2$, biholomorphic equivalence of $n$-dimensional complex manifolds does
not admit classification by countable structures
(Theorem 6.1 of {cite}`HjorthKechris2000`). The proof applies Hjorth's theory of
turbulence (Section 6 of {cite}`HjorthKechris2000`). In particular there is no
reasonably definable assignment of countable subsets of $\mathbb{C}$ as complete
invariants for complex manifolds of dimension two, in contrast with Riemann
surfaces (compare {prf:ref}`thm-riemann-countable-invariants`)
(Theorem 1.4 of {cite}`HjorthKechris2000`).
:::
