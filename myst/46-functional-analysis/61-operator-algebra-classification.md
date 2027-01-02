(sec-operator-algebra-classification)=
# Borel complexity of the classification of operator algebras

Separable C*-algebras can be coded by the points of a standard Borel space,
and their isomorphism becomes an analytic equivalence relation that can be
compared with the benchmarks of Borel reducibility. AF algebras are classified
by countable structures, their scaled dimension groups. Simple nuclear C*-algebras are
not, yet isomorphism of all separable C*-algebras is the orbit equivalence
relation of a Polish group action, and it is as complicated as such a relation
can be. Similar questions have been answered for von Neumann factors and for
automorphisms of C*-algebras.

:::{prf:remark} Parametrising separable C*-algebras
:label: rem-cstar-parametrisation

There is a standard Borel structure on the space of separable
C*-algebras, which provides a setting for the study of their isomorphism relation. Separable C*-algebras, operator spaces, and operator systems can also be coded
as *Polish structures*: separable complete metric spaces with closed
relations, parametrised by the closed subsets of the Urysohn space.
:::

:::{prf:theorem} Isomorphism of AF algebras
:label: thm-af-borel-complete

Isomorphism of commutative AF algebras is Borel complete; hence it is a complete analytic set, and not
Borel. So are isomorphism of AF algebras and isomorphism of scaled dimension groups
({prf:ref}`def-dimension-group`). Conversely, the classification of AF
algebras by their scaled dimension groups $(K_0(A),K_0(A)_+,\Gamma(A))$ ({prf:ref}`thm-elliott-af`), together
with the Borel computability of $K$-theory, shows that AF algebras are classifiable
by countable structures. Thus isomorphism of AF
algebras is Borel bireducible with isomorphism of countable graphs.
:::

The scale $\Gamma(A)$ cannot be left out. The algebras $\mathbb{C}$ and $M_2(\mathbb{C})$ have the same ordered group
$(\mathbb{Z},\mathbb{N})$, and their scales are $\{0,1\}$ and $\{0,1,2\}$.

:::{prf:theorem} Isomorphism of simple nuclear C*-algebras
:label: thm-nuclear-turbulent

Isomorphism of unital simple separable nuclear C*-algebras is turbulent, hence
not classifiable by countable structures; isomorphism of countable models of
every countable language is Borel reducible to it; and it is Borel reducible to
the orbit equivalence relation of the action of $\mathrm{Aut}(\mathcal{O}_2)$ on
the closed subsets of the Cuntz algebra $\mathcal{O}_2$. The lower bound uses the
classification of unital simple AI algebras by $K_0$ and traces, and the upper
bound a Borel version of the theorem that $A\otimes\mathcal{O}_2\cong\mathcal{O}_2$
for such algebras. Affine homeomorphism
of metrizable Choquet simplices ({prf:ref}`def-choquet-simplex`) is likewise turbulent and Borel reducible to an
orbit equivalence relation of a Polish group action, and the complete $K_\sigma$
equivalence relation is Borel reducible to bi-embeddability of unital AF
algebras.
:::

:::{prf:theorem} Isomorphism of separable C*-algebras
:label: thm-separable-cstar-orbit

Isomorphism of separable C*-algebras, complete and $n$-isometry of separable
operator spaces and of separable operator systems, and unital complete and
$n$-order isomorphism of separable unital operator systems are Borel reducible
to the orbit equivalence relation of a Borel action of a Polish group. The isometry group of the Urysohn space
plays for these Polish structures the role that $S_\infty$ plays for countable
structures.
:::

:::{prf:theorem} Completeness of the isomorphism relation
:label: thm-sabok

Isomorphism of separable C*-algebras is a complete orbit equivalence relation:
it is Borel bireducible with $E_{\mathrm{orb}}$ ({prf:ref}`thm-universal-orbit-er`).
In fact already isomorphism of simple separable AI algebras is complete, so
isomorphism of separable nuclear C*-algebras and of separable C*-algebras have
the same complexity. Moreover
$E_{\mathrm{orb}}$ is Borel reducible to affine homeomorphism of Choquet simplices. The theorem
can be proved through compact metrizable structures
([](#sec-compact-metrizable-classification)).
:::

:::{prf:remark} Von Neumann algebras and representations
:label: rem-von-neumann-classification

By the theory of turbulence, the
separable von Neumann factors of each of the types II$_1$, II$_\infty$, and
III$_\lambda$, $0\leq\lambda\leq1$, are not classifiable by countable structures,
and neither are the injective factors of type III$_0$. Isomorphism of II$_1$ factors is
moreover Borel complete for countable structures, that is, isomorphism on every
invariant Borel class of countable structures is Borel reducible to it, and it is
analytic but not Borel; isomorphism of factors of type II$_\infty$, and of type
III$_\lambda$ for each $0\leq\lambda\leq1$, is analytic but not Borel either. The ITPFI$_2$ factors and the spaces of
irreducible representations of C*-algebras that are not of type I are not
classifiable by countable structures.
:::

:::{prf:theorem} Automorphisms of C*-algebras
:label: thm-automorphisms-classification

1. The automorphisms of a separable C*-algebra without continuous trace are
   not classifiable by countable structures up to unitary equivalence. Hence unitary equivalence of automorphisms of a
   separable unital C*-algebra is either smooth or not classifiable by countable
   structures.
1. If $A$ is $\mathcal{Z}$, $\mathcal{O}_2$, $\mathcal{O}_\infty$, a UHF algebra of
   infinite type, or the tensor product of a UHF algebra of infinite type with
   $\mathcal{O}_\infty$, the conjugation action of $\mathrm{Aut}(A)$ on itself is
   generically turbulent for the point-norm topology. If $A$ is a separable
   C*-algebra that absorbs $\mathcal{Z}$ or the compact operators tensorially, or
   a separable II$_1$ factor that is McDuff or a free product of II$_1$ factors,
   the automorphisms of $A$ are not classifiable by countable structures up to
   conjugacy.
:::

% history

The question whether objects of analysis can be classified by real numbers assigned in a Borel
way goes back to Mackey in the 1950s. Glimm proved in 1961 a conjecture of Mackey, that the
irreducible representations of a separable C*-algebra can be classified in this sense exactly
when the algebra is of type I {cite:p}`Glimm1961`. Effros introduced in 1965 a standard Borel
structure on the space of von Neumann algebras on a separable Hilbert space
{cite:p}`Effros1965VonNeumann`, and Woods proved in 1973 that the factors that are infinite
tensor products of factors of type I are not classifiable by real numbers {cite:p}`Woods1973`.
For C*-algebras, Kechris defined in 1998 a parametrisation by a standard Borel space and studied
the complexity of various classes; many important ones are co-analytic but not Borel, in
contrast with the case of von Neumann algebras {cite:p}`Kechris1998CStar`.

Turbulence, the main tool for proving that a relation is not classifiable by countable
structures, was developed by Hjorth in the 1990s {cite:p}`Hjorth2000`. It was applied to factors
by Sasyk and Törnquist in 2009 (Theorems 1 and 2 of {cite}`SasykTornquist2009`), together with
rigidity results of Popa, from which they deduced that isomorphism of II$_1$ factors is Borel
complete for countable structures and is not a Borel set (Theorem 3 and abstract of
{cite}`SasykTornquist2009`). A second article of the two authors treats the ITPFI$_2$ factors
{cite:p}`SasykTornquist2010`. Moroz and Törnquist proved in 2021 that isomorphism is not Borel
for the other types of {prf:ref}`rem-von-neumann-classification` (Theorem 1.4 of
{cite}`MorozTornquist2021`). For irreducible representations of C*-algebras the result was
obtained by Kerr, Li, and Pichot {cite:p}`KerrLiPichot2010`, and independently by Farah
{cite:p}`Farah2012`.

Elliott's classification of AF algebras {cite:p}`Elliott1976` is one by countable structures.
That it cannot be improved in this respect was proved by Camerlo and Gao in 2001, as an
application of their theorem on countable Boolean algebras: the commutative AF algebras are
already Borel complete (Theorem 7 of {cite}`CamerloGao2001`), and the consequences in
{prf:ref}`thm-af-borel-complete` are Corollary 8 of {cite}`CamerloGao2001`, Corollary 9 of
{cite}`CamerloGao2001`, and Theorem 10 of {cite}`CamerloGao2001`. Farah, Toms, and Törnquist
showed that the invariants of $K$-theory can be computed in a Borel way
{cite:p}`FarahTomsTornquist2013`, and began the study of Borel reducibility for separable
C*-algebras in an article published in 2014. Its main result is the first part of
{prf:ref}`thm-nuclear-turbulent` (Theorem 1.2 of {cite}`FarahTomsTornquist2014`), with Borel
versions of theorems of Elliott on AI algebras and of Kirchberg on the tensor product with
$\mathcal{O}_2$ (Section 1 of {cite}`FarahTomsTornquist2014`); the statements on simplices and
on bi-embeddability are Theorem 1.3 of {cite}`FarahTomsTornquist2014` and Theorem 1.5 of
{cite}`FarahTomsTornquist2014`. For Kirchberg's theorem see also {cite}`KirchbergPhillips2000`.

The upper bound for all separable C*-algebras was found shortly afterwards by Elliott, Farah,
Paulsen, Rosendal, Toms, and Törnquist, whose article appeared in 2013 (Theorem 1.1 of
{cite}`ElliottEtAl2013`). Its Polish structures (Section 2 of {cite}`ElliottEtAl2013`) avoid the
structure theory of nuclear algebras, and the part on operator spaces and operator systems
answers in part a question of Effros (Section 1 of {cite}`ElliottEtAl2013`). Farah, Toms, and
Törnquist had asked for the exact complexity of these relations. Sabok proved in 2016 that it is
the greatest possible, already for simple AI algebras, by coding metric spaces in the affine
structure of Choquet simplices {cite:p}`Sabok2016`. Rosendal and Zielinski gave in 2018 a
simpler proof through compact metrizable structures (Section 1 and abstract of
{cite}`RosendalZielinski2018`).

Automorphisms were considered next. Lupini proved in 2014 the first part of
{prf:ref}`thm-automorphisms-classification` (Theorem 1.1 of {cite}`Lupini2014`), and Kerr,
Lupini, and Phillips proved the second in 2015 {cite:p}`KerrLupiniPhillips2015`. The question
whether unitary equivalence can be classifiable by countable structures without being smooth,
when the algebra has no unit, is taken up in
[](#sec-dynamical-lengths-preliminary-algebras). The text follows the articles named here.
