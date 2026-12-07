(sec-primitive-ideal-space)=
# The primitive ideal space

The kernels of the irreducible representations of a C*-algebra form a
topological space, its primitive ideal space, whose open sets correspond to the
closed ideals of the algebra. The space is in general not Hausdorff, but it
carries enough of the structure of the algebra to determine its centre, by the
Dauns–Hofmann theorem, and, by results of Somerset and of LogicArtificialis
([](#sec-derivations-automorphisms)
and [](#sec-lengths-primitive-ideal-space)), much of the behaviour of its
derivations. This section collects the definitions and the facts about this
space and about the classes of C*-algebras defined by their irreducible
representations that the following entries use, from Pedersen's book
{cite}`Pedersen2018`.

:::{prf:definition} Primitive ideals
:label: def-primitive-ideal-space

A closed two-sided ideal $I$ of a C*-algebra $A$ is *primitive* if it is
the kernel of an irreducible representation of $A$, and *prime* if
$xAy\subseteq I$ implies $x\in I$ or $y\in I$ for all $x,y\in A$. The set of
primitive ideals of $A$ is denoted by $\operatorname{Prim}(A)$. For
$F\subseteq\operatorname{Prim}(A)$ and $S\subseteq A$ put

$$
\ker(F)=\bigcap_{t\in F}t,\qquad
\operatorname{hull}(S)=\{t\in\operatorname{Prim}(A):S\subseteq t\}
$$

(3.13.7 and 4.1.2 of {cite}`Pedersen2018`).
:::

:::{prf:proposition}
:label: prop-primitive-prime

Every primitive ideal of a C*-algebra is prime, and every closed ideal is the
intersection of the primitive ideals that contain it
(3.13.8 and 3.13.10 of {cite}`Pedersen2018`).
:::

:::{prf:theorem} The Jacobson topology
:label: thm-jacobson-topology

Let $A$ be a C*-algebra. The sets $\operatorname{hull}(S)$, for
$S\subseteq A$, are the closed sets of a topology on
$\operatorname{Prim}(A)$, the *hull–kernel* or *Jacobson topology*,
in which the closure of a set $F$ is $\operatorname{hull}(\ker(F))$. The map
$G\mapsto\ker(\operatorname{Prim}(A)\setminus G)$ is an order-preserving
bijection from the open subsets of $\operatorname{Prim}(A)$ onto the closed
ideals of $A$ (Theorem 4.1.3 of {cite}`Pedersen2018`), under which an open set $G$
corresponds to an ideal $I$ with $\operatorname{Prim}(I)\cong G$
(see also {prf:ref}`thm-prim-ideals-quotients`). The space
$\operatorname{Prim}(A)$ is $T_0$, and a point $t$ is closed if and only if
$t$ is a maximal ideal (4.1.4 of {cite}`Pedersen2018`).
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
$t_2\not\subseteq t_1$, so one of them is not in the closure of the other
(proofs of 4.1.3 and 4.1.4 of {cite}`Pedersen2018`).
:::

:::{prf:theorem} Ideals and quotients
:label: thm-prim-ideals-quotients

Let $I$ be a closed ideal of a C*-algebra $A$. Then $t\mapsto t\cap I$ is a
homeomorphism of the open set $\operatorname{Prim}(A)\setminus\operatorname{hull}(I)$
onto $\operatorname{Prim}(I)$, and $t\mapsto t/I$ is a homeomorphism of the
closed set $\operatorname{hull}(I)$ onto $\operatorname{Prim}(A/I)$
(Theorem 4.1.11 of {cite}`Pedersen2018`).
:::

:::{prf:proposition}
:label: prop-prim-norm-functions

Let $A$ be a C*-algebra. For every positive $x\in A$ the function
$t\mapsto\|x+t\|$ is lower semicontinuous on $\operatorname{Prim}(A)$, and for
every $\alpha>0$ the set $\{t:\|x+t\|\geq\alpha\}$ is compact, and the
Jacobson topology is locally compact (Proposition 4.4.4 of {cite}`Pedersen2018`). In particular,
$\operatorname{Prim}(A)$ is compact when $A$ is unital (take $x=1$ and
$\alpha=1$). The space $\operatorname{Prim}(A)$ is Hausdorff if and only if
all these functions are continuous (Proposition 4.4.5 of {cite}`Pedersen2018`).
:::

:::{prf:theorem} Dauns–Hofmann
:label: thm-dauns-hofmann

For every C*-algebra $A$, the centre of the multiplier algebra $M(A)$ is
isomorphic to the algebra $C_b(\operatorname{Prim}(A))$ of bounded continuous
functions on $\operatorname{Prim}(A)$ (Corollary 4.4.8 of {cite}`Pedersen2018`). In
the form of Elliott and Olesen: for every
$x\in A$ and every $f\in C_b(\operatorname{Prim}(A))$ there is a unique
element $fx\in A$ such that $fx+t=f(t)(x+t)$ for every
$t\in\operatorname{Prim}(A)$ (Theorem 3 of {cite}`ElliottOlesen1974`).
:::

:::{prf:definition} Classes of C*-algebras
:label: def-type-i-continuous-trace

A positive element $x$ of a C*-algebra $A$ is *abelian* if the norm closure
of $xAx$ is commutative. The C*-algebra $A$ is of *type I* (or
*postliminal*) if every nonzero quotient of $A$ contains a nonzero
abelian element (6.1.1 of {cite}`Pedersen2018`), and *liminal* (or
*CCR*) if $\pi(A)$ is the algebra of compact operators on $H$ for every
irreducible representation $(\pi,H)$ of $A$ (6.2.1 of {cite}`Pedersen2018`). An
element $x\in A_+$ has *continuous trace* if the function
$t\mapsto\operatorname{Tr}(\pi(x))$, for $(\pi,H)$ an irreducible
representation of class $t$, is finite, bounded and continuous on the spectrum
of $A$, and $A$ has *continuous trace* if such elements are dense in
$A_+$ (6.1.9 of {cite}`Pedersen2018`). The algebra $A$ is *homogeneous of
degree $n$*, or *$n$-homogeneous*, if all its irreducible representations
have dimension $n$ (10.9.4 of {cite}`Dixmier1977`), and *preliminary* if all its
irreducible representations are finite-dimensional; preliminary algebras have also
been called FDI algebras.
:::

:::{prf:theorem}
:label: thm-continuous-trace-spectrum

Every liminal C*-algebra is of type I (Theorem 6.2.3 of {cite}`Pedersen2018`), and
the spectrum of a C*-algebra of type I, the set of equivalence classes of its
irreducible representations, is in bijection with $\operatorname{Prim}(A)$
through the kernel map (Theorem 6.1.5 of {cite}`Pedersen2018`). If $A$ has
continuous trace, then $A$ is generated by its abelian elements, hence liminal
(Corollary 6.1.6 of {cite}`Pedersen2018`), and $\operatorname{Prim}(A)$ is a
locally compact Hausdorff space (Theorem 6.1.11 of {cite}`Pedersen2018`).
:::

:::{prf:definition} Connecting order
:label: def-connecting-order

For a topological space $X$, let two points be adjacent if they cannot be
separated by disjoint open sets. The *connecting order*
$\operatorname{Orc}(X)$ is the supremum of the diameters of the connected
components of the resulting graph, where the diameter of a single point is one
(Section 2, p. 309 of {cite}`Somerset1993`). In particular
$\operatorname{Orc}(X)=1$ when $X$ is Hausdorff. For a C*-algebra $A$ one
writes $\operatorname{Orc}(A)=\operatorname{Orc}(\operatorname{Prim}(A))$
(p. 313 of {cite}`Somerset1993`).
:::

:::{prf:example}
:label: ex-connecting-order-values

Every positive integer and $\infty$ occur as the connecting order of a unital
C*-algebra: Somerset realises each of them by a unital C*-subalgebra of the
algebra of continuous functions from $[0,1]$ to the $2\times2$ matrices
(Example 2.8 of {cite}`Somerset1993`).
:::
