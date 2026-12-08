(sec-homogeneous-algebras)=
# Homogeneous algebras and Hilbert modules

A preliminary C*-algebra ({prf:ref}`def-type-i-continuous-trace`) is glued from
homogeneous pieces: on the open set where the dimension of the irreducible
representations is locally constant it is locally a matrix algebra over a space of
continuous functions. This section recalls Fell's description of homogeneous
algebras as algebras of sections of matrix bundles, the topology of the primitive
ideal space of a separable C*-algebra, and Hilbert modules, which produce algebras
with a prescribed primitive ideal space and prescribed dimensions of irreducible
representations through Morita equivalence. These are the tools behind the
spectral ranks of [](#sec-spectral-ranks).

:::{prf:theorem} Fell
:label: thm-fell-homogeneous

Let $n\geq1$.

1. Let $T$ be a locally compact Hausdorff space and $\mathcal B$ a locally
   trivial bundle over $T$ with fibre $M_n$ and structure group the group of
   automorphisms $a\mapsto u^*au$ of $M_n$, $u$ unitary. The algebra
   $C_0(\mathcal B)$ of continuous sections of $\mathcal B$ vanishing at infinity is
   $n$-homogeneous, and its spectrum is $T$
   (Section 3.2, p. 249 of {cite}`Fell1961`).
2. Conversely, every $n$-homogeneous C*-algebra $A$ is isomorphic to
   $C_0(\mathcal B)$ for such a bundle $\mathcal B$ over the spectrum of $A$
   (Theorem 3.2 of {cite}`Fell1961`).
3. Every homogeneous C*-algebra has continuous trace
   (Theorem 4.3 of {cite}`Fell1961`).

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
rank-one projections, which is Fell's condition defining continuous trace
(Section 4.1, p. 252 of {cite}`Fell1961`).

:::{prf:proposition}
:label: prop-prim-separable

Let $A$ be a separable C*-algebra.

1. $\operatorname{Prim}(A)$ is second countable (4.3.4 of {cite}`Pedersen2018`),
   and every closed prime ideal of $A$ is primitive (4.3.6 of {cite}`Pedersen2018`).
2. $\operatorname{Prim}(A)$ is a locally compact $T_0$ space that is
   *sober*, that is, every irreducible closed subset is the closure of a unique
   point, and it is a Baire space (4.4.13 and 4.4.14 of {cite}`Pedersen2018`).
3. A second countable, locally compact $T_0$ space is sober if and only if each
   of its closed subspaces is a Baire space
   (Proposition 1.8 and Corollary 1.9 of {cite}`Hofmann1980`). In particular every closed
   subspace of $\operatorname{Prim}(A)$ is a Baire space.

:::

*Proof summary.* The primitive ideal space is the image of the Polish space of
pure states under an open continuous map, which gives second countability and the
Baire property; closed prime ideals are primitive by a category argument over a
countable basis of the topology (proof of 4.3.6 of {cite}`Pedersen2018`). Sobriety is the statement that
the closed irreducible sets, which correspond to the closed prime ideals, are point
closures. Hofmann derives the Baire property of the closed subspaces of a sober
space from the fact that the lattice of open sets of such a space is a continuous
lattice.

:::{prf:proposition}
:label: prop-prim-hereditary

Let $B$ be a hereditary C*-subalgebra of a C*-algebra $A$. Restriction
$(\pi,H)\mapsto(\pi|_B,\pi(B)H)$ induces a bijection from the classes of
irreducible representations of $A$ not vanishing on $B$ onto those of $B$
(4.1.9 of {cite}`Pedersen2018`), and $t\mapsto t\cap B$ is a homeomorphism of
$\operatorname{Prim}(A)\setminus\operatorname{hull}(B)$ onto
$\operatorname{Prim}(B)$ (4.1.10 of {cite}`Pedersen2018`).
:::

*Proof summary.* An irreducible representation of $A$ restricts to an
irreducible representation of the hereditary subalgebra on the closure of
$\pi(B)H$, and every irreducible representation of $B$ extends uniquely; for the
topologies one writes $B=L\cap L^*$ for a closed left ideal $L$ and compares the
hull–kernel closures (proofs of 4.1.9 and 4.1.10 of {cite}`Pedersen2018`).

:::{prf:definition} Hilbert modules
:label: def-hilbert-module

Let $B$ be a C*-algebra. An *inner product $B$-module* is a right $B$-module
$E$ with a map $\langle\cdot,\cdot\rangle\colon E\times E\to B$ that is linear in
the second variable and satisfies $\langle\xi,\eta b\rangle=\langle\xi,\eta\rangle b$,
$\langle\xi,\eta\rangle^*=\langle\eta,\xi\rangle$, $\langle\xi,\xi\rangle\geq0$, and
$\langle\xi,\xi\rangle=0$ only for $\xi=0$ (Definition 2.1 of {cite}`RaeburnWilliams1998`).
It is a *Hilbert $B$-module* if it is complete in the norm
$\|\xi\|=\|\langle\xi,\xi\rangle\|^{1/2}$, and it is *full* if the inner
products span a dense subspace of $B$ (Definition 2.8 of {cite}`RaeburnWilliams1998`).
The algebra $\mathcal K(E)$ of *compact operators* on $E$ is the closed span
of the operators $\theta_{\xi,\eta}\colon\zeta\mapsto\xi\langle\eta,\zeta\rangle$
(Definition 2.24 of {cite}`RaeburnWilliams1998`). An *$A$–$B$-imprimitivity
bimodule* is an $A$–$B$-bimodule that is a full left Hilbert $A$-module and a full
right Hilbert $B$-module, with compatible actions and
${}_A\langle\xi,\eta\rangle\zeta=\xi\langle\eta,\zeta\rangle_B$
(Definition 3.1 of {cite}`RaeburnWilliams1998`); $A$ and $B$ are *Morita equivalent*
if there is such a bimodule (Section 3.2 of {cite}`RaeburnWilliams1998`). Hilbert modules
and Morita equivalence are treated in Chapters 1 and 7 of {cite}`Lance1995`.
:::

:::{prf:theorem} Rieffel
:label: thm-rieffel-homeomorphism

1. Every full Hilbert $B$-module $E$ is a $\mathcal K(E)$–$B$-imprimitivity
   bimodule, with
   ${}_{\mathcal K(E)}\langle\xi,\eta\rangle=\theta_{\xi,\eta}$; in particular
   $\mathcal K(E)$ is Morita equivalent to $B$
   (Proposition 3.8 of {cite}`RaeburnWilliams1998`).
2. If $X$ is an $A$–$B$-imprimitivity bimodule, induction along $X$ carries
   irreducible representations of $B$ to irreducible representations of $A$
   (Corollary 3.32 of {cite}`RaeburnWilliams1998`), and the Rieffel correspondence of
   ideals restricts to a homeomorphism $\operatorname{Prim}(B)\to\operatorname{Prim}(A)$,
   the *Rieffel homeomorphism* (Corollary 3.33 of {cite}`RaeburnWilliams1998`).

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
fibre $E_x$ of $E$ at $x$ (Proposition 2.66 of {cite}`RaeburnWilliams1998`). For
instance, if $U_1\supseteq U_2\supseteq\cdots$ are open subsets of $X$ with
$U_1=X$, the direct sum $E=\bigoplus_kC_0(U_k)$ is full, and the irreducible
representation of $\mathcal K(E)$ at $x$ has dimension the number of $k$ with
$x\in U_k$. Taking $U_k=\{w\geq k\}$ for a lower semicontinuous function
$w\colon X\to\{1,2,\ldots\}$ gives a preliminary algebra with dimension function $w$;
LogicArtificialis uses this algebra to realise spectral ranks
(see also {prf:ref}`thm-la-spr-ranks`).
:::

:::{prf:theorem} Courtney–Shulman
:label: thm-courtney-shulman

A C*-algebra is preliminary if and only if every element attains its norm in some
finite-dimensional representation (Introduction and Theorem 4.4 of {cite}`CourtneyShulman2019`).
:::

*Proof summary.* In a preliminary algebra every element attains its norm in an
irreducible representation, which is finite-dimensional. Conversely, if the algebra
has an infinite-dimensional irreducible representation, Courtney and Shulman find a
C*-subalgebra that surjects onto a simple infinite-dimensional AF algebra, and use
it to produce an element that attains its norm in no finite-dimensional
representation.
