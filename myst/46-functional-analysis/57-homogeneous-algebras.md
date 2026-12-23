(sec-homogeneous-algebras)=
# Homogeneous algebras and Hilbert modules

A preliminary C*-algebra ({prf:ref}`def-type-i-continuous-trace`) is glued from
homogeneous pieces: on the open set where the dimension of the irreducible
representations is locally constant it is locally a matrix algebra over a space of
continuous functions. This section describes homogeneous
algebras as algebras of sections of matrix bundles, the topology of the primitive
ideal space of a separable C*-algebra, and Hilbert modules, which produce algebras
with a prescribed primitive ideal space and prescribed dimensions of irreducible
representations through Morita equivalence. These are the tools behind the
spectral ranks of [](#sec-spectral-ranks).

:::{prf:theorem} Homogeneous algebras as algebras of sections
:label: thm-fell-homogeneous

Let $n\geq1$.

1. Let $T$ be a locally compact Hausdorff space and $\mathcal B$ a locally
   trivial bundle over $T$ with fibre $M_n$ and structure group the group of
   automorphisms $a\mapsto u^*au$ of $M_n$, $u$ unitary. The algebra
   $C_0(\mathcal B)$ of continuous sections of $\mathcal B$ vanishing at infinity is
   $n$-homogeneous, and its spectrum is $T$.
2. Conversely, every $n$-homogeneous C*-algebra $A$ is isomorphic to
   $C_0(\mathcal B)$ for such a bundle $\mathcal B$ over the spectrum of $A$.
3. Every homogeneous C*-algebra has continuous trace.

In particular every point of the spectrum of an $n$-homogeneous algebra $A$ has an
open neighbourhood $U$ whose ideal ({prf:ref}`thm-jacobson-topology`) is
isomorphic to $C_0(U,M_n)$, by local triviality.
:::

*Proof summary.* The spectrum of a homogeneous algebra is locally compact and
Hausdorff, and the algebra is a maximal full algebra of operator fields over it.
Near each point one chooses a linear map $f\colon M_n\to A$ such that
$\pi\circ f$ is a $*$-isomorphism of $M_n$ onto $\pi(A)$ for every irreducible
representation $\pi$ in a neighbourhood; these local maps are the coordinate
functions of the bundle, and its transition functions take values in the
automorphisms of $M_n$, which are inner. Over a coordinate
neighbourhood, constant rank-one matrix units give elements of $A$ whose images are
rank-one projections, which is Fell's condition defining continuous trace.

:::{prf:proposition}
:label: prop-prim-separable

Let $A$ be a separable C*-algebra.

1. $\operatorname{Prim}(A)$ is second countable,
   and every closed prime ideal of $A$ is primitive.
2. $\operatorname{Prim}(A)$ is a locally compact $T_0$ space that is
   *sober*, that is, every irreducible closed subset is the closure of a unique
   point, and it is a Baire space.
3. A second countable, locally compact $T_0$ space is sober if and only if each
   of its closed subspaces is a Baire space. In particular every closed
   subspace of $\operatorname{Prim}(A)$ is a Baire space.

:::

*Proof summary.* The primitive ideal space is the image of the Polish space of
pure states under an open continuous map, which gives second countability and the
Baire property; closed prime ideals are primitive by a category argument over a
countable basis of the topology. Sobriety is the statement that
the closed irreducible sets, which correspond to the closed prime ideals, are point
closures. The closed subspaces of a second countable, locally compact sober
space are
Baire spaces because the lattice of open sets of such a space is a continuous
lattice.

:::{prf:proposition}
:label: prop-prim-hereditary

Let $B$ be a hereditary C*-subalgebra of a C*-algebra $A$. Restriction
$(\pi,H)\mapsto(\pi|_B,\pi(B)H)$ induces a bijection from the classes of
irreducible representations of $A$ not vanishing on $B$ onto those of $B$, and $t\mapsto t\cap B$ is a homeomorphism of
$\operatorname{Prim}(A)\setminus\operatorname{hull}(B)$ onto
$\operatorname{Prim}(B)$.
:::

*Proof summary.* An irreducible representation of $A$ restricts to an
irreducible representation of the hereditary subalgebra on the closure of
$\pi(B)H$, and every irreducible representation of $B$ extends uniquely; for the
topologies one writes $B=L\cap L^*$ for a closed left ideal $L$ and compares the
hull–kernel closures.

:::{prf:definition} Hilbert modules
:label: def-hilbert-module

Let $B$ be a C*-algebra. An *inner product $B$-module* is a right $B$-module
$E$ with a map $\langle\cdot,\cdot\rangle\colon E\times E\to B$ that is linear in
the second variable and satisfies $\langle\xi,\eta b\rangle=\langle\xi,\eta\rangle b$,
$\langle\xi,\eta\rangle^*=\langle\eta,\xi\rangle$, $\langle\xi,\xi\rangle\geq0$, and
$\langle\xi,\xi\rangle=0$ only for $\xi=0$.
It is a *Hilbert $B$-module* if it is complete in the norm
$\|\xi\|=\|\langle\xi,\xi\rangle\|^{1/2}$, and it is *full* if the inner
products span a dense subspace of $B$.
The algebra $\mathcal K(E)$ of *compact operators* on $E$ is the closed span
of the operators $\theta_{\xi,\eta}\colon\zeta\mapsto\xi\langle\eta,\zeta\rangle$. An *$A$–$B$-imprimitivity
bimodule* is an $A$–$B$-bimodule that is a full left Hilbert $A$-module and a full
right Hilbert $B$-module, with compatible actions and
${}_A\langle\xi,\eta\rangle\zeta=\xi\langle\eta,\zeta\rangle_B$; $A$ and $B$ are *Morita equivalent*
if there is such a bimodule.
:::

:::{prf:theorem} Rieffel homeomorphism
:label: thm-rieffel-homeomorphism

1. Every full Hilbert $B$-module $E$ is a $\mathcal K(E)$–$B$-imprimitivity
   bimodule, with
   ${}_{\mathcal K(E)}\langle\xi,\eta\rangle=\theta_{\xi,\eta}$; in particular
   $\mathcal K(E)$ is Morita equivalent to $B$.
2. If $X$ is an $A$–$B$-imprimitivity bimodule, induction along $X$ carries
   irreducible representations of $B$ to irreducible representations of $A$, and the Rieffel correspondence of
   ideals restricts to a homeomorphism $\operatorname{Prim}(B)\to\operatorname{Prim}(A)$,
   the *Rieffel homeomorphism*.

:::

*Proof summary.* The operators $\theta_{\xi,\eta}$ satisfy
$\theta_{\xi,\eta}\zeta=\xi\langle\eta,\zeta\rangle$, which is the compatibility of
the two inner products, so a full Hilbert module is an imprimitivity bimodule over
its compact operators. Induction along an imprimitivity bimodule and along its
conjugate bimodule are mutually inverse up to equivalence, so they preserve
irreducibility and the lattices of ideals, hence the hull–kernel topologies.

:::{prf:example}
:label: ex-hilbert-module-dimensions

Let $X$ be a locally compact Hausdorff space and $E$ a full Hilbert
$C_0(X)$-module. By {prf:ref}`thm-rieffel-homeomorphism` the primitive ideal
space of $\mathcal K(E)$ is homeomorphic to $X$, and the irreducible representation
of $\mathcal K(E)$ at $x\in X$ is induced from evaluation at $x$; it acts on the
fibre $E_x$ of $E$ at $x$. For
instance, if $U_1\supseteq U_2\supseteq\cdots$ are open subsets of $X$ with
$U_1=X$, the direct sum $E=\bigoplus_kC_0(U_k)$ is full, and the irreducible
representation of $\mathcal K(E)$ at $x$ has dimension the number of $k$ with
$x\in U_k$. Taking $U_k=\{w\geq k\}$ for a lower semicontinuous function
$w\colon X\to\{1,2,\ldots\}$ gives a preliminary algebra with dimension function $w$;
such algebras are used to realise the spectral ranks (see also {prf:ref}`thm-la-spr-ranks`).
:::

:::{prf:theorem} Norm attainment in finite-dimensional representations
:label: thm-courtney-shulman

A C*-algebra is preliminary if and only if every element attains its norm in some
finite-dimensional representation.
:::

*Proof summary.* In a preliminary algebra every element attains its norm in an
irreducible representation, which is finite-dimensional. Conversely, if the algebra
has an infinite-dimensional irreducible representation, then some
C*-subalgebra surjects onto a simple infinite-dimensional AF algebra, and this
yields an element that attains its norm in no finite-dimensional
representation.

% history

Kaplansky studied the C*-algebras whose irreducible representations consist of compact operators
in 1951, by means of the space of primitive ideals. For the homogeneous ones, in which all
irreducible representations have the same finite dimension, Kaplansky proved that this space is
Hausdorff (Theorem 4.2 of {cite}`Kaplansky1951Structure`). The description by bundles was found
twice in 1961. Fell developed the theory of algebras of operator fields in order to determine
the C*-algebra of $SL(2,\mathbb C)$, and obtained {prf:ref}`thm-fell-homogeneous` on the way:
the sections of a bundle are Section 3.2, p. 249 of {cite}`Fell1961`, the converse is Theorem
3.2 of {cite}`Fell1961`, and the statement on continuous trace, a notion defined in the same
paper by rank-one projections (Section 4.1, p. 252 of {cite}`Fell1961`), is Theorem 4.3 of
{cite}`Fell1961`. Tomiyama and Takesaki described the homogeneous algebras with unit by their
structure bundles, and showed that two of them are isomorphic exactly when the bundles are
equivalent {cite:p}`TomiyamaTakesaki1961`.

That the primitive ideal space of a separable C*-algebra is a Baire space, and that closed prime
ideals are then primitive, was proved by Dixmier in 1960 {cite:p}`Dixmier1960`; Pedersen's book
derives both from the open map of the pure states onto the primitive ideals, which is in essence
due to Fell (4.3.6 and its proof, and 4.3.17 of {cite}`Pedersen2018`). In the first edition
Pedersen expected that closed prime ideals are primitive without separability as well, but a
counterexample was found later (4.3.18 of {cite}`Pedersen2018`). The characterisation of sober
spaces by Baire subspaces is from a note of Hofmann of 1980 (Proposition 1.8 and Corollary 1.9
of {cite}`Hofmann1980`). The statements on hereditary subalgebras follow 4.1.9 and 4.1.10, with
their proofs of {cite}`Pedersen2018`.

Modules with an inner product in an operator algebra appear in Kaplansky's paper of 1953, for
commutative algebras {cite:p}`Kaplansky1953Modules`. Paschke set out the general theory in 1973
{cite:p}`Paschke1973`. Rieffel used such modules in 1974 to construct induced representations of
C*-algebras, a framework for the theory of Mackey for locally compact groups
{cite:p}`Rieffel1974Induced`, and carried Morita equivalence over from rings to C*-algebras
{cite:p}`Rieffel1974Morita`. The text follows the book of Raeburn and Williams
{cite:p}`RaeburnWilliams1998`, where the homeomorphism of the primitive ideal spaces bears
Rieffel's name (Corollary 3.33 of {cite}`RaeburnWilliams1998`). For Hilbert modules and Morita
equivalence see also Chapters 1 and 7 of {cite}`Lance1995`.

The dimension functions of {prf:ref}`ex-hilbert-module-dimensions` are used in a preprint of
LogicArtificialis on spectral ranks {cite:p}`LupiniSpectralRanks2026`, which has not been
refereed. {prf:ref}`thm-courtney-shulman` was published by Courtney and Shulman in 2019. They
also showed that the C*-algebras with a separating family of finite-dimensional representations
are those in which the elements that attain their norm in a finite-dimensional representation
are dense {cite:p}`CourtneyShulman2019`.
