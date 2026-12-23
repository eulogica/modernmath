(sec-riemann-surfaces-classification)=
# Classification of Riemann surfaces

A Riemann surface is a connected complex manifold of dimension one, and
Riemann surfaces are classified up to conformal equivalence, the biholomorphic
bijections. Compact Riemann surfaces have concrete moduli. This entry
measures the complexity of the classification of all Riemann surfaces: countable
subsets of $\mathbb{C}$ serve as complete invariants, conformal equivalence is
Borel, and it is Borel bireducible with the universal countable Borel
equivalence relation $E_\infty$. In complex dimension two, classification by
countable structures already fails.

:::{prf:theorem} Conformal equivalence of complex domains
:label: thm-brh-domains

There is no reasonably definable assignment of points of a reasonably concrete
space as complete invariants for complex domains, the connected open subsets of
$\mathbb{C}$, up to conformal equivalence.
Here a “reasonably concrete space” is a standard Borel space
and “reasonably definable” means Borel measurable, so the theorem says that
conformal equivalence of complex domains is not smooth.
:::

:::{prf:theorem} Countable sets as invariants of Riemann surfaces
:label: thm-riemann-countable-invariants

There is a reasonably
definable assignment of countable subsets of $\mathbb{C}$ to Riemann surfaces
that is a complete invariant for conformal equivalence.
:::

:::{prf:theorem} Complexity of conformal equivalence
:label: thm-riemann-universal

In a natural standard Borel space of parameters for Riemann surfaces, conformal
equivalence of Riemann surfaces, and of planar domains, is Borel and Borel
bireducible with $E_\infty$. The same holds for the domains
$\mathbb{H}\setminus S$, with $S$ a discrete subset of the upper half-plane
$\mathbb{H}$, and for the domains $\mathbb{D}\setminus S$, with $S$ discrete in
the disc $\mathbb{D}$. Conjugacy of discrete
subgroups of $PSL_2(\mathbb{R})$ is also Borel bireducible with $E_\infty$.
:::

:::{prf:remark} Simpler classes of Riemann surfaces
:label: rem-riemann-simpler

Compact Riemann surfaces have a concrete classification through the classical
theory of moduli spaces, and so do the surfaces obtained from them by removing
finitely many points. For the domains
$\mathbb{C}\setminus S$, with $S$ a discrete subset of $\mathbb{C}$, Picard's
great theorem shows that conformal equivalence is the orbit equivalence relation
of the action of the affine group $z\mapsto az+b$ on the discrete subsets of
$\mathbb{C}$. Since this group is
amenable, the relation is essentially amenable, and it is not smooth; it is conjectured to be
essentially hyperfinite.
:::

:::{prf:theorem} Complex manifolds of higher dimension
:label: thm-complex-manifolds-dimension-two

For $n\geq2$, biholomorphic equivalence of $n$-dimensional complex manifolds does
not admit classification by countable structures. The proof, which is not given here, applies the theory of
turbulence. In particular there is no
reasonably definable assignment of countable subsets of $\mathbb{C}$ as complete
invariants for complex manifolds of dimension two, in contrast with Riemann
surfaces (compare {prf:ref}`thm-riemann-countable-invariants`).
:::

% history

Becker, Henson, and Rubel studied the conformal invariants of plane domains with the means of
logic in 1980 {cite:p}`BeckerHensonRubel1980`. They proved that no reasonable assignment of
single points classifies the domains, which is {prf:ref}`thm-brh-domains`, and asked whether it
is consistent with the axioms of set theory that countable sets of complex numbers, assigned to
the domains by a definition in the language of set theory, do not classify them either (Section
5.A of {cite}`HjorthKechris2000`).

Hjorth and Kechris answered the question in 2000, in the paper from which this entry is taken
{cite:p}`HjorthKechris2000`. Their answer is that countable sets are enough, for all Riemann
surfaces. The proof goes through the universal covering surface and a theorem of Kechris on
Borel actions of locally compact groups, and gives no invariants with a geometric meaning. They
compare the result with the theorem of Halmos and von Neumann of 1942
{cite:p}`HalmosVonNeumann1942`, in which the countable set of eigenvalues classifies the ergodic
transformations with discrete spectrum. The exact complexity in {prf:ref}`thm-riemann-universal`
comes from the same paper. The conjugacy of discrete subgroups of $PSL_2(\mathbb{R})$ had been
considered by Becker, Henson, and Rubel as well, whose argument shows that it is not smooth
(Section 5.D of {cite}`HjorthKechris2000`).

For complex manifolds of dimension two or more Hjorth and Kechris gave the negative answer of
{prf:ref}`thm-complex-manifolds-dimension-two`, by means of the theory of turbulence that Hjorth
had developed ([](#sec-turbulence)). They conjectured that the relation is not even Borel
(Conjecture 3.4 of {cite}`HjorthKechris2000`), and that conformal equivalence of the domains
$\mathbb{C}\setminus S$ with $S$ discrete is Borel bireducible with $E_0$ (Conjecture 5.1 of
{cite}`HjorthKechris2000`). Kechris discusses the results again in the book on countable Borel
equivalence relations {cite:p}`Kechris2024`.
