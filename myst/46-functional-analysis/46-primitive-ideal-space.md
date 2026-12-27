(sec-primitive-ideal-space)=
# The primitive ideal space

The kernels of the irreducible representations of a C*-algebra form a topological space, its
primitive ideal space, whose open sets correspond to the closed ideals of the algebra. The space
is in general not Hausdorff, but it carries enough of the structure of the algebra to determine
its centre, by the Dauns–Hofmann theorem, and much of the behaviour of its derivations
([](#sec-derivations-automorphisms) and [](#sec-lengths-primitive-ideal-space)). This page
collects the definitions and the facts about this space and about the classes of C*-algebras
defined by their irreducible representations that the following pages use.

:::{prf:definition} Primitive ideals
:label: def-primitive-ideal-space

A closed two-sided ideal $I$ of a C*-algebra $A$ is *primitive* if it is
the kernel of an irreducible representation of $A$, and *prime* if
$xAy\subseteq I$ implies $x\in I$ or $y\in I$ for all $x,y\in A$. The set of
primitive ideals of $A$ is denoted by $\operatorname{Prim}(A)$. For
$F\subseteq\operatorname{Prim}(A)$ and $S\subseteq A$ put

$$
\ker(F)=\bigcap_{t\in F}t,\qquad
\operatorname{hull}(S)=\{t\in\operatorname{Prim}(A):S\subseteq t\}.
$$
:::

:::{prf:proposition}
:label: prop-primitive-prime

Every primitive ideal of a C*-algebra is prime, and every closed ideal is the
intersection of the primitive ideals that contain it.
:::

:::{prf:theorem} The Jacobson topology
:label: thm-jacobson-topology

Let $A$ be a C*-algebra. The sets $\operatorname{hull}(S)$, for
$S\subseteq A$, are the closed sets of a topology on
$\operatorname{Prim}(A)$, the *hull–kernel* or *Jacobson topology*,
in which the closure of a set $F$ is $\operatorname{hull}(\ker(F))$. The map
$G\mapsto\ker(\operatorname{Prim}(A)\setminus G)$ is an order-preserving
bijection from the open subsets of $\operatorname{Prim}(A)$ onto the closed
ideals of $A$, under which an open set $G$
corresponds to an ideal $I$ with $\operatorname{Prim}(I)\cong G$
(see also {prf:ref}`thm-prim-ideals-quotients`). The space
$\operatorname{Prim}(A)$ is $T_0$, and a point $t$ is closed if and only if
$t$ is a maximal ideal.
:::

:::{prf:proof}

The map $F\mapsto F^-=\operatorname{hull}(\ker(F))$ satisfies Kuratowski's
closure axioms. Clearly $\emptyset^-=\emptyset$ and $F\subseteq F^-$; if
$F=\operatorname{hull}(S)$ then $S\subseteq\ker(F)$, so $F^-=F$, and in
particular $(F^-)^-=F^-$. Finally
$\ker(F_1\cup F_2)=\ker(F_1)\cap\ker(F_2)$, and a primitive ideal containing
an intersection of two ideals contains their product, hence, being prime
({prf:ref}`prop-primitive-prime`), one of them; thus
$(F_1\cup F_2)^-=F_1^-\cup F_2^-$. The correspondence between open sets and
closed ideals follows from the identity $\ker(\operatorname{hull}(I))=I$ for
closed ideals $I$ ({prf:ref}`prop-primitive-prime`). Two distinct
primitive ideals $t_1\neq t_2$ satisfy $t_1\not\subseteq t_2$ or
$t_2\not\subseteq t_1$, so one of them is not in the closure of the other.
:::

:::{prf:theorem} Ideals and quotients
:label: thm-prim-ideals-quotients

Let $I$ be a closed ideal of a C*-algebra $A$. Then $t\mapsto t\cap I$ is a
homeomorphism of the open set $\operatorname{Prim}(A)\setminus\operatorname{hull}(I)$
onto $\operatorname{Prim}(I)$, and $t\mapsto t/I$ is a homeomorphism of the
closed set $\operatorname{hull}(I)$ onto $\operatorname{Prim}(A/I)$.
:::

:::{prf:proposition}
:label: prop-prim-norm-functions

Let $A$ be a C*-algebra. For every positive $x\in A$ the function
$t\mapsto\|x+t\|$ is lower semicontinuous on $\operatorname{Prim}(A)$, and for
every $\alpha>0$ the set $\{t:\|x+t\|\geq\alpha\}$ is compact, and the
Jacobson topology is locally compact. In particular,
$\operatorname{Prim}(A)$ is compact when $A$ is unital (take $x=1$ and
$\alpha=1$). The space $\operatorname{Prim}(A)$ is Hausdorff if and only if
all these functions are continuous.
:::

:::{prf:theorem} The Dauns–Hofmann theorem
:label: thm-dauns-hofmann

For every C*-algebra $A$, the centre of the multiplier algebra $M(A)$ is
isomorphic to the algebra $C_b(\operatorname{Prim}(A))$ of bounded continuous
functions on $\operatorname{Prim}(A)$. In
an equivalent form: for every
$x\in A$ and every $f\in C_b(\operatorname{Prim}(A))$ there is a unique
element $fx\in A$ such that $fx+t=f(t)(x+t)$ for every
$t\in\operatorname{Prim}(A)$.
:::

:::{prf:definition} Classes of C*-algebras
:label: def-type-i-continuous-trace

A positive element $x$ of a C*-algebra $A$ is *abelian* if the norm closure
of $xAx$ is commutative. The C*-algebra $A$ is of *type I* (or
*postliminal*) if every nonzero quotient of $A$ contains a nonzero
abelian element, and *liminal* (or
*CCR*) if $\pi(A)$ is the algebra of compact operators on $H$ for every
irreducible representation $(\pi,H)$ of $A$. An
element $x\in A_+$ has *continuous trace* if the function
$t\mapsto\operatorname{Tr}(\pi(x))$, for $(\pi,H)$ an irreducible
representation of class $t$, is finite, bounded, and continuous on the spectrum
of $A$, and $A$ has *continuous trace* if such elements are dense in
$A_+$. The algebra $A$ is *homogeneous of
degree $n$*, or *$n$-homogeneous*, if all its irreducible representations
have dimension $n$, and *preliminary* if all its
irreducible representations are finite-dimensional; preliminary algebras have also
been called FDI algebras.
:::

:::{prf:theorem}
:label: thm-continuous-trace-spectrum

Every liminal C*-algebra is of type I, and
the spectrum of a C*-algebra of type I, the set of equivalence classes of its
irreducible representations, is in bijection with $\operatorname{Prim}(A)$
through the kernel map. If $A$ has
continuous trace, then $A$ is generated by its abelian elements, hence liminal, and $\operatorname{Prim}(A)$ is a
locally compact Hausdorff space.
:::

:::{prf:definition} Connecting order
:label: def-connecting-order

For a topological space $X$, let two points be adjacent if they cannot be
separated by disjoint open sets. The *connecting order*
$\operatorname{Orc}(X)$ is the supremum of the diameters of the connected
components of the resulting graph, where the diameter of a single point is one. In particular
$\operatorname{Orc}(X)=1$ when $X$ is Hausdorff. For a C*-algebra $A$ one
writes $\operatorname{Orc}(A)=\operatorname{Orc}(\operatorname{Prim}(A))$.
:::

:::{prf:example}
:label: ex-connecting-order-values

Every positive integer and $\infty$ occur as the connecting order of a unital
C*-algebra: each of them is realised by a unital C*-subalgebra of the
algebra of continuous functions from $[0,1]$ to the $2\times2$ matrices.
:::

% history

Jacobson defined primitive ideals and their topology for arbitrary rings in 1945
{cite:p}`Jacobson1945Topology`. Zariski had used the same construction in a special case from
algebraic geometry, as the notes in Pedersen's book recall (4.1.13 of {cite}`Pedersen2018`). For
C*-algebras the irreducible representations were first studied by Segal, who matched them with
the pure states in 1947 {cite:p}`Segal1947`. Kaplansky brought the two together in 1951
{cite:p}`Kaplansky1951Structure`: that paper uses Jacobson's space to represent a C*-algebra by
functions with values in its primitive quotients. The notes in Pedersen's book ascribe to it the
substance of {prf:ref}`thm-prim-ideals-quotients` and of {prf:ref}`prop-prim-norm-functions`.

The same paper introduced the liminal C*-algebras under the name CCR, defined the postliminal
ones as those with a composition series whose factors are CCR, and named them GCR; it also
treats the homogeneous algebras. That liminal algebras are of type I in the sense used here is
Kaplansky's as well {cite:p}`Kaplansky1951Group`. The definition by abelian elements is the one
of Pedersen. Continuous trace is a notion of Fell {cite:p}`Fell1961`, taken up by Dixmier in a
paper on traces {cite:p}`Dixmier1963Traces`; the names liminal and postliminal are those of
Dixmier's book {cite:p}`Dixmier1977`. The algebras whose irreducible representations are all
finite-dimensional are studied under the name of FDI algebras in a paper of Courtney and Shulman
of 2019 (Introduction of {cite}`CourtneyShulman2019`).

Dauns and Hofmann obtained the theorem that carries their names as a corollary of a theorem that
represents every C*-algebra by the continuous sections of a bundle over a space made from its
primitive ideals {cite:p}`DaunsHofmann1968`. Hofmann told this story in 2011
{cite:p}`Hofmann2011`. Short direct proofs were found by Dixmier {cite:p}`Dixmier1968Center` and
by Elliott and Olesen {cite:p}`ElliottOlesen1974`; the second form of the theorem is taken from
the latter.

Somerset introduced the connecting order in 1993, in order to compute how far the norm of an
inner derivation can be from twice the distance of a self-adjoint element from the centre
{cite:p}`Somerset1993`. Apart from this, and from the homogeneous algebras, which are defined as
in Dixmier's book, the text follows Pedersen's book {cite:p}`Pedersen2018`.

% formalisation-note

The primitive spectrum of a ring with unit, with the hull–kernel topology, is formalised in Tau Ceti
by the Tau Ceti contributors, in `TauCeti/RingTheory/Spectrum/Primitive/Basic.lean`. Primitive
ideals are defined there as the annihilators of simple modules, and not by representations on
Hilbert spaces. The results on this page that are special to C*-algebras, among them
{prf:ref}`thm-dauns-hofmann`, were not found in Mathlib or in Tau Ceti.
