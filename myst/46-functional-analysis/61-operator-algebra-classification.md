(sec-operator-algebra-classification)=
# Borel complexity of the classification of operator algebras

Separable C*-algebras can be coded by the points of a standard Borel space,
and their isomorphism becomes an analytic equivalence relation that can be
compared with the benchmarks of Borel reducibility. AF algebras are classified
by countable structures, their dimension groups. Simple nuclear C*-algebras are
not, yet isomorphism of all separable C*-algebras is the orbit equivalence
relation of a Polish group action, and it is as complicated as such a relation
can be. Similar questions have been answered for von Neumann factors and for
automorphisms of C*-algebras.

:::{prf:remark} Parametrising separable C*-algebras
:label: rem-cstar-parametrisation

Kechris introduced a standard Borel structure on the space of separable
C*-algebras, which provides a setting for the study of their isomorphism relation
(Section 1 of {cite}`FarahTomsTornquist2014`). Elliott, Farah, Paulsen, Rosendal, Toms
and Törnquist code separable C*-algebras, operator spaces and operator systems
as *Polish structures*: separable complete metric spaces with closed
relations, parametrised by the closed subsets of the Urysohn space
(Section 2 of {cite}`ElliottEtAl2013`).
:::

:::{prf:theorem} Camerlo–Gao
:label: thm-af-borel-complete

Isomorphism of commutative AF algebras is Borel complete
(Theorem 7 of {cite}`CamerloGao2001`); hence it is a complete analytic set, and not
Borel (Corollary 8 of {cite}`CamerloGao2001`). So are isomorphism of AF algebras
(Corollary 9 of {cite}`CamerloGao2001`) and isomorphism of dimension groups
(Theorem 10 of {cite}`CamerloGao2001`). Conversely, Elliott's classification of AF
algebras by their ordered $K_0$-groups ({prf:ref}`thm-elliott-af`), together
with the Borel computability of $K$-theory, shows that AF algebras are classifiable
by countable structures (Section 1 of {cite}`ElliottEtAl2013`). Thus isomorphism of AF
algebras is Borel bireducible with isomorphism of countable graphs.
:::

:::{prf:theorem} Farah–Toms–Törnquist
:label: thm-nuclear-turbulent

Isomorphism of unital simple separable nuclear C*-algebras is turbulent, hence
not classifiable by countable structures; isomorphism of countable models of
every countable language is Borel reducible to it; and it is Borel reducible to
the orbit equivalence relation of the action of $\mathrm{Aut}(\mathcal{O}_2)$ on
the closed subsets of the Cuntz algebra $\mathcal{O}_2$
(Theorem 1.2 of {cite}`FarahTomsTornquist2014`). The lower bound uses the
classification of unital simple AI algebras by $K_0$ and traces, and the upper
bound a Borel version of Kirchberg's theorem that $A\otimes\mathcal{O}_2\cong\mathcal{O}_2$
for such algebras (Section 1 of {cite}`FarahTomsTornquist2014`). Affine homeomorphism
of metrizable Choquet simplices ({prf:ref}`def-choquet-simplex`) is likewise turbulent and Borel reducible to an
orbit equivalence relation of a Polish group action
(Theorem 1.3 of {cite}`FarahTomsTornquist2014`), and the complete $K_\sigma$
equivalence relation is Borel reducible to bi-embeddability of unital AF
algebras (Theorem 1.5 of {cite}`FarahTomsTornquist2014`).
:::

:::{prf:theorem} Elliott–Farah–Paulsen–Rosendal–Toms–Törnquist
:label: thm-separable-cstar-orbit

Isomorphism of separable C*-algebras, complete and $n$-isometry of separable
operator spaces and of separable operator systems, and unital complete and
$n$-order isomorphism of separable unital operator systems are Borel reducible
to the orbit equivalence relation of a Borel action of a Polish group
(Theorem 1.1 of {cite}`ElliottEtAl2013`). The isometry group of the Urysohn space
plays for these Polish structures the role that $S_\infty$ plays for countable
structures (Section 1 of {cite}`ElliottEtAl2013`).
:::

:::{prf:theorem} Sabok
:label: thm-sabok

Isomorphism of separable C*-algebras is a complete orbit equivalence relation:
it is Borel bireducible with $E_{\mathrm{orb}}$ ({prf:ref}`thm-universal-orbit-er`).
In fact already isomorphism of simple separable AI algebras is complete, so
isomorphism of separable nuclear C*-algebras and of separable C*-algebras have
the same complexity (abstract of {cite}`Sabok2016`). Sabok proves on the way that
$E_{\mathrm{orb}}$ is Borel reducible to affine homeomorphism of Choquet simplices
(Section 1 of {cite}`RosendalZielinski2018`). Rosendal and
Zielinski give a simpler proof, through compact metrizable structures
([](#sec-compact-metrizable-classification))
(abstract of {cite}`RosendalZielinski2018`).
:::

:::{prf:remark} Von Neumann algebras and representations
:label: rem-von-neumann-classification

Using Hjorth's theory of turbulence, Sasyk and Törnquist showed that the
separable von Neumann factors of each of the types II$_1$, II$_\infty$ and
III$_\lambda$, $0\leq\lambda\leq1$, are not classifiable by countable structures,
and neither are the injective factors of type III$_0$
(Theorems 1 and 2 of {cite}`SasykTornquist2009`). Isomorphism of II$_1$ factors is
moreover Borel complete for countable structures, that is, isomorphism on every
invariant Borel class of countable structures is Borel reducible to it, and it is
analytic but not Borel (Theorem 3 and abstract of {cite}`SasykTornquist2009`); Moroz and Törnquist
proved that isomorphism of factors of type II$_\infty$, and of type
III$_\lambda$ for each $0\leq\lambda\leq1$, is analytic but not Borel either
(Theorem 1.4 of {cite}`MorozTornquist2021`). The ITPFI$_2$ factors and the spaces of
irreducible representations of C*-algebras that are not of type I are not
classifiable by countable structures, by work of Sasyk and Törnquist, and of
Farah and of Kerr, Li and Pichot (Section 1 of {cite}`ElliottEtAl2013`; Section 1 of {cite}`FarahTomsTornquist2014`).
:::

:::{prf:theorem} Lupini; Kerr–Lupini–Phillips
:label: thm-automorphisms-classification

1. The automorphisms of a separable C*-algebra without continuous trace are
   not classifiable by countable structures up to unitary equivalence
   (Theorem 1.1 of {cite}`Lupini2014`). Hence unitary equivalence of automorphisms of a
   separable unital C*-algebra is either smooth or not classifiable by countable
   structures (abstract of {cite}`Lupini2014`).
1. If $A$ is $\mathcal{Z}$, $\mathcal{O}_2$, $\mathcal{O}_\infty$, a UHF algebra of
   infinite type, or the tensor product of a UHF algebra of infinite type with
   $\mathcal{O}_\infty$, the conjugation action of $\mathrm{Aut}(A)$ on itself is
   generically turbulent for the point-norm topology. If $A$ is a separable
   C*-algebra that absorbs $\mathcal{Z}$ or the compact operators tensorially, or
   a separable II$_1$ factor that is McDuff or a free product of II$_1$ factors,
   the automorphisms of $A$ are not classifiable by countable structures up to
   conjugacy (abstract of {cite}`KerrLupiniPhillips2015`).
:::
