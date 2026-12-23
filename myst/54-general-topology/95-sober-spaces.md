(sec-sober-spaces)=
# Sober spaces and Jacobson spaces

The closure of a point is an irreducible closed set. A topological space is sober if every irreducible closed subset is the closure of exactly one point. The sober spaces are the spaces whose points can be recovered from the ordered set of their open subsets.
Every Hausdorff space is sober, and every sober space is a $T_0$ space ({prf:ref}`prop-sober-separation`). Every topological space $X$ has a universal continuous map to a sober space, which has the same open sets as $X$ ({prf:ref}`thm-sobrification`).

The second part of this page treats the Jacobson spaces. In these spaces every closed subset is the closure of the set of its closed points, so that the closed points determine the topology. Sober spaces also occur on [](#sec-homogeneous-algebras), and the
irreducible sets are the subject of [](#sec-irreducible-spaces). We write $x\rightsquigarrow y$ if $x$ specialises to $y$, that is, if $y\in\overline{\{x\}}$ ({prf:ref}`def-specialisation`).

:::{prf:definition} Generic point
:label: def-generic-point

Let $X$ be a topological space and $Z\subseteq X$. A point $x\in X$ is a *generic point* of $Z$ if $\overline{\{x\}}=Z$.
:::

:::{prf:proposition} Generic points
:label: prop-generic-points

Let $X$ be a topological space and $x$ a generic point of a set $Z\subseteq X$.

1. The set $Z$ is closed and irreducible, $x\in Z$, and $Z=\{y\in X:x\rightsquigarrow y\}$.
1. An open set $U\subseteq X$ contains $x$ if and only if it meets $Z$, and a closed set $F\subseteq X$ contains $x$ if and only if $Z\subseteq F$.
1. A point $y\in X$ is a generic point of $Z$ if and only if $x$ and $y$ are inseparable. In particular $x$ is the only generic point of $Z$ if $X$ is a $T_0$ space.
1. If $f\colon X\to Y$ is a continuous map to a topological space $Y$, then $f(x)$ is a generic point of $\overline{f(Z)}$.

:::

:::{prf:proof}
(1) The set $\{x\}$ is irreducible, and so is its closure ({prf:ref}`prop-irreducible-closure`(1)). The last claim is the definition of the relation $\rightsquigarrow$.

(2) A closed set contains $x$ if and only if it contains $\overline{\{x\}}=Z$. For the claim on open sets we take complements.

(3) The points $x$ and $y$ are inseparable if and only if $\overline{\{x\}}=\overline{\{y\}}$ ({prf:ref}`prop-inseparable-points`(1)), and inseparable points of a $T_0$ space are equal ({prf:ref}`prop-t0-criteria`).

(4) As $f$ is continuous, $f(Z)=f(\overline{\{x\}})\subseteq\overline{\{f(x)\}}$. So $\overline{\{f(x)\}}\subseteq\overline{f(Z)}\subseteq\overline{\{f(x)\}}$.
:::

:::{prf:definition} Quasi-sober space, sober space
:label: def-sober-space

A topological space $X$ is *quasi-sober* if every irreducible closed subset of $X$ has a generic point. It is *sober* if every irreducible closed subset of $X$ has exactly one generic point.
:::

:::{prf:proposition} Criteria for sober spaces
:label: prop-sober-criteria

Let $X$ be a topological space.

1. The following are equivalent: $X$ is sober; $X$ is quasi-sober and a $T_0$ space; $x\mapsto\overline{\{x\}}$ is a bijection from $X$ onto the set of the irreducible closed subsets of $X$. If they hold, then $x\rightsquigarrow y$ if and only if
   $\overline{\{y\}}\subseteq\overline{\{x\}}$, for all $x,y\in X$.
1. The space $X$ is quasi-sober if and only if its separation quotient is sober.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-generic-points`(1) the map $x\mapsto\overline{\{x\}}$ has values in the set of the irreducible closed subsets. It is surjective if and only if $X$ is quasi-sober, and it is injective if and only if $X$ is a $T_0$ space
({prf:ref}`prop-t0-criteria`). The last claim is part of {prf:ref}`prop-specialisation-criteria`(1) and holds in every topological space.

(2) Let $\pi\colon X\to X_0$ be the canonical map onto the separation quotient. By {prf:ref}`thm-separation-quotient`(1), $U\mapsto\pi^{-1}(U)$ is a bijection from the set of the open subsets of $X_0$ onto the set of the open subsets of $X$, and it preserves
unions and intersections. So $F\mapsto\pi^{-1}(F)$ is a bijection between the closed subsets that preserves unions and inclusions, and $F$ is irreducible if and only if $\pi^{-1}(F)$ is. By part (3) of the same theorem the closure of $\{\pi(x)\}$ is
$\pi(\overline{\{x\}})$. So $\pi(x)$ is a generic point of $F$ if and only if $x$ is a generic point of $\pi^{-1}(F)$. Hence $X$ is quasi-sober if and only if $X_0$ is. As $X_0$ is a $T_0$ space, the claim follows from (1).
:::

:::{prf:proposition} Sober spaces and separation axioms
:label: prop-sober-separation

Every $R_1$ space is quasi-sober. Every Hausdorff space is sober, and every sober space is a $T_0$ space.
:::

:::{prf:proof}
Let $X$ be an $R_1$ space, $Z\subseteq X$ an irreducible closed set, and $x\in Z$. By {prf:ref}`prop-irreducible-hausdorff`(1) we have $Z\subseteq\overline{\{x\}}$. Since $Z$ is closed, $Z=\overline{\{x\}}$. So $X$ is quasi-sober. Hausdorff spaces are $R_1$
spaces and $T_0$ spaces ({prf:ref}`thm-hausdorff-criteria`), so the other claims follow from {prf:ref}`prop-sober-criteria`(1).
:::

:::{prf:example} Sober spaces, $T_1$ spaces, and subspaces
:label: ex-sober-spaces

1. The space $\{0,1\}$ whose open sets are $\emptyset$, $\{1\}$, and $\{0,1\}$ is called the *Sierpi\'nski space*. It is sober and not a $T_1$ space. Its irreducible closed sets are $\{0\}=\overline{\{0\}}$ and $\{0,1\}=\overline{\{1\}}$.
1. An infinite set $X$ with the cofinite topology is a $T_1$ space and not quasi-sober. The set $X$ is irreducible ({prf:ref}`ex-irreducible-spaces`), and the closure of each point has only one element.
1. The set $\mathbb{N}$ with the upper set topology is a $T_0$ space and not quasi-sober. It is irreducible by {prf:ref}`ex-irreducible-spaces`, and the closure of $\{n\}$ is the finite set $\{0,\dots,n\}$.
1. Let $X$ be an infinite set and $z\in X$. The finite subsets of $X\setminus\{z\}$ and the set $X$ are the closed sets of a topology on $X$. The irreducible closed sets are the sets $\{x\}$ with $x\neq z$ and the set $X=\overline{\{z\}}$, so $X$ is sober. The subspace
   $X\setminus\{z\}$ has the cofinite topology and is not quasi-sober. So subspaces of sober spaces are not sober in general.

:::

:::{prf:proposition} Subspaces, open covers, and products
:label: prop-sober-permanence

Let $X$ be a topological space.

1. If $X$ is quasi-sober, or sober, then so is every locally closed subspace of $X$.
1. Let $(U_i)_{i\in I}$ be a family of open sets with union $X$. The space $X$ is quasi-sober, or sober, if and only if all the spaces $U_i$ are.
1. If $(X_i)_{i\in I}$ is a family of quasi-sober, or of sober spaces, then $\prod_{i\in I}X_i$ is quasi-sober, or sober.

:::

:::{prf:proof}
By {prf:ref}`prop-sober-criteria`(1) and {prf:ref}`prop-t0-t1-permanence` it is enough to prove the claims for quasi-sober spaces.

(1) Let $L=U\cap F$ with $U$ open and $F$ closed, and let $Y$ be an irreducible closed subset of the space $L$. The closure $\overline{Y}$ in $X$ is irreducible ({prf:ref}`prop-irreducible-closure`(1)), so it has a generic point $x$. The open set $U$ meets
$\overline{Y}$, so $x\in U$ by {prf:ref}`prop-generic-points`(2), and $\overline{Y}\subseteq F$. Hence $x\in L$. The closure of $\{x\}$ in $L$ is $L\cap\overline{\{x\}}=L\cap\overline{Y}=Y$ by {prf:ref}`prop-subspace-closure`.

(2) By (1) the condition is necessary. Suppose that all $U_i$ are quasi-sober, and let $Z\subseteq X$ be an irreducible closed set. There is $i\in I$ such that $U_i$ meets $Z$. The set $Z\cap U_i$ is an irreducible closed subset of $U_i$, and its closure in $X$ is $Z$
({prf:ref}`prop-irreducible-closure`(3)). Let $x$ be a generic point of $Z\cap U_i$ in the space $U_i$. Then $Z\cap U_i\subseteq\overline{\{x\}}\subseteq Z$, and so $\overline{\{x\}}=Z$.

(3) Let $Z$ be an irreducible closed subset of $X=\prod_{i\in I}X_i$, and let $Z_i$ be the closure of the image of $Z$ in $X_i$. It is irreducible by {prf:ref}`prop-irreducible-images`(1) and {prf:ref}`prop-irreducible-closure`(1). Let $x_i$ be a
generic point of $Z_i$ and $x=(x_i)_{i\in I}$. For every $z\in Z$ and every $i$ we have $z_i\in Z_i$, that is $x_i\rightsquigarrow z_i$. So $x\rightsquigarrow z$ ({prf:ref}`prop-specialisation-maps`(3)), and $Z\subseteq\overline{\{x\}}$. It remains to show
that $x\in Z$. Let $J\subseteq I$ be finite, and let $U_j\subseteq X_j$ be an open set that contains $x_j$, for every $j\in J$. The set $U_j$ meets $Z_j$, so it meets the image of $Z$. Hence the open sets $\{y\in X:y_j\in U_j\}$ with $j\in J$ meet $Z$. By
{prf:ref}`prop-irreducible-criteria`(b) their intersection meets $Z$. Therefore every neighbourhood of $x$ meets $Z$, and $x\in Z$ because $Z$ is closed.
:::

:::{prf:proposition} Meet-prime elements of a complete lattice
:label: prop-hull-kernel-sober

Let $L$ be a complete lattice. The set of all meet-prime elements of $L$ with the hull–kernel topology is a sober space.
:::

:::{prf:proof}
Let $T$ be this space. By {prf:ref}`prop-hull-kernel-topology` its closed sets are the sets $h(a)$ with $a\in L$, and the closure of a set $S\subseteq T$ is $h(k(S))$. In particular $\overline{\{p\}}=h(p)$ for $p\in T$. If $h(p)=h(q)$ for $p,q\in T$, then
$p\le q$ and $q\le p$. So every closed set has at most one generic point.

Let $Z\subseteq T$ be an irreducible closed set and $p=k(Z)$. Then $Z=h(p)$. The set $Z$ is not empty, so $p\neq1$. Let $a,b\in L$ with $a\wedge b\le p$. Then $Z=h(p)\subseteq h(a\wedge b)=h(a)\cup h(b)$, and since $Z$ is irreducible, $Z\subseteq h(a)$ or
$Z\subseteq h(b)$. This means that $a\le k(Z)=p$ or $b\le p$. So $p\in T$, and $p$ is a generic point of $Z$.
:::

:::{prf:theorem} Sobrification
:label: thm-sobrification

Let $X$ be a topological space and $X^{\mathrm{s}}$ the set of the irreducible closed subsets of $X$. For an open set $U\subseteq X$ let $U^{\mathrm{s}}$ be the set of all $Z\in X^{\mathrm{s}}$ that meet $U$. For $x\in X$ let $\eta(x)=\overline{\{x\}}\in X^{\mathrm{s}}$.

1. The sets $U^{\mathrm{s}}$ are the open sets of a topology on $X^{\mathrm{s}}$, for which $X^{\mathrm{s}}$ is a sober space. The map $U\mapsto U^{\mathrm{s}}$ is an isomorphism from the ordered set of the open subsets of $X$ onto the ordered set of the open subsets of
   $X^{\mathrm{s}}$. Its inverse is $V\mapsto\eta^{-1}(V)$.
1. The map $\eta\colon X\to X^{\mathrm{s}}$ is inducing, and its image is dense. It is a homeomorphism if and only if $X$ is sober.
1. For every continuous map $f$ from $X$ to a sober space $Y$ there is exactly one continuous map $g\colon X^{\mathrm{s}}\to Y$ with $g\circ\eta=f$.

The space $X^{\mathrm{s}}$, together with the map $\eta$, is called the *sobrification* of $X$.
:::

:::{prf:proof}
(1) Clearly $\emptyset^{\mathrm{s}}=\emptyset$, $X^{\mathrm{s}}$ is the set of all irreducible closed subsets, and the map $U\mapsto U^{\mathrm{s}}$ preserves unions. It preserves finite intersections because the elements of $X^{\mathrm{s}}$ are irreducible. So the
sets $U^{\mathrm{s}}$ are the open sets of a topology. By {prf:ref}`prop-generic-points`(2) we have $\overline{\{x\}}\in U^{\mathrm{s}}$ if and only if $x\in U$, that is $\eta^{-1}(U^{\mathrm{s}})=U$. Hence $U\mapsto U^{\mathrm{s}}$ is a bijection onto the set of the
open subsets of $X^{\mathrm{s}}$, with inverse $V\mapsto\eta^{-1}(V)$, and both maps preserve inclusions.

For a closed set $F\subseteq X$ let $F^*=\{Z\in X^{\mathrm{s}}:Z\subseteq F\}$. This is the complement of $(X\setminus F)^{\mathrm{s}}$, so the sets $F^*$ are the closed subsets of $X^{\mathrm{s}}$. If $Z\in X^{\mathrm{s}}$, then $Z^*$ is the smallest closed set that contains
the point $Z$, and it is the closure of $\{Z\}$. If $Z^*=W^*$ for $Z,W\in X^{\mathrm{s}}$, then $Z\subseteq W$ and $W\subseteq Z$. So a closed subset of $X^{\mathrm{s}}$ has at most one generic point.

Let $F^*$ be irreducible. We show that $F$ is irreducible. Then $F\in X^{\mathrm{s}}$ is a generic point of $F^*$. First, $F$ is not empty because $F^*$ is not empty. Let $F\subseteq F_1\cup F_2$ with $F_1$ and $F_2$ closed. Every $Z\in F^*$ is irreducible, so it is
contained in $F_1$ or in $F_2$. This means that $F^*\subseteq F_1^*\cup F_2^*$, and so $F^*\subseteq F_i^*$ for some $i$. For every $x\in F$ we have $\overline{\{x\}}\in F^*$, and thus $x\in F_i$. Hence $F\subseteq F_i$. By
{prf:ref}`prop-irreducible-criteria` the set $F$ is irreducible.

(2) By (1) the open sets of $X$ are the inverse images of the open sets of $X^{\mathrm{s}}$, so $\eta$ is inducing. If $U^{\mathrm{s}}$ is not empty, then there is $x\in U$, and $\eta(x)\in U^{\mathrm{s}}$. So $\eta(X)$ is dense. By
{prf:ref}`prop-sober-criteria`(1) the map $\eta$ is bijective if and only if $X$ is sober. A bijective inducing map is a homeomorphism.

(3) For $Z\in X^{\mathrm{s}}$ the set $\overline{f(Z)}$ is irreducible, by {prf:ref}`prop-irreducible-images`(1) and {prf:ref}`prop-irreducible-closure`(1). Let $g(Z)$ be its generic point. For $x\in X$ the point $f(x)$ is the generic point of
$\overline{f(\overline{\{x\}})}$ by {prf:ref}`prop-generic-points`(4), so $g(\eta(x))=f(x)$. Let $V\subseteq Y$ be open. By {prf:ref}`prop-generic-points`(2), $g(Z)\in V$ if and only if $V$ meets $\overline{f(Z)}$, hence if and only if $V$ meets $f(Z)$,
that is, if $Z$ meets $f^{-1}(V)$. So $g^{-1}(V)=(f^{-1}(V))^{\mathrm{s}}$, and $g$ is continuous.

Let $g'\colon X^{\mathrm{s}}\to Y$ be continuous with $g'\circ\eta=f$. For every open set $V\subseteq Y$ the open sets $g^{-1}(V)$ and $g'^{-1}(V)$ have the same inverse image $f^{-1}(V)$ under $\eta$, so they are equal by (1). Hence for every $Z\in X^{\mathrm{s}}$ the
points $g(Z)$ and $g'(Z)$ belong to the same open sets, and they are equal because $Y$ is a $T_0$ space.
:::

:::{prf:proposition} Generic points of the irreducible components
:label: prop-generic-points-components

Let $X$ be a quasi-sober space, and let $G$ be the set of all $x\in X$ for which $\overline{\{x\}}$ is an irreducible component of $X$.

1. The map $x\mapsto\overline{\{x\}}$ from $G$ to the set of the irreducible components of $X$ is surjective. It is bijective if $X$ is sober.
1. The set $G$ is dense in $X$. For every $y\in X$ there is $x\in G$ with $x\rightsquigarrow y$.
1. A point $x\in X$ belongs to $G$ if and only if every point $y\in X$ with $y\rightsquigarrow x$ is inseparable from $x$.

:::

:::{prf:proof}
(1) The irreducible components are closed and irreducible ({prf:ref}`thm-irreducible-components`), so they have generic points. If $X$ is sober, the map is injective by {prf:ref}`prop-sober-criteria`(1).

(2) Let $y\in X$. There is an irreducible component $Z$ of $X$ with $y\in Z$, and by (1) there is $x\in G$ with $\overline{\{x\}}=Z$. So $x\rightsquigarrow y$, and every open set that contains $y$ contains $x$. Hence $G$ is dense.

(3) Let $x\in G$ and $y\rightsquigarrow x$. The irreducible set $\overline{\{y\}}$ contains $\overline{\{x\}}$, which is a maximal irreducible set. So the two sets are equal, and $x$ and $y$ are inseparable. Conversely, suppose that $x$ has the property in the claim.
By (2) there is $y\in G$ with $y\rightsquigarrow x$. Then $\overline{\{x\}}=\overline{\{y\}}$, and so $x\in G$.
:::

A point $x$ of a topological space $X$ is *closed* in $X$ if $\{x\}$ is a closed subset of $X$.

:::{prf:definition} Jacobson space
:label: def-jacobson-space

Let $X$ be a topological space and $X_0$ the set of the points that are closed in $X$. The space $X$ is a *Jacobson space* if $\overline{F\cap X_0}=F$ for every closed set $F\subseteq X$.
:::

Every $T_1$ space is a Jacobson space, because all its points are closed.

:::{prf:proposition} Criteria for Jacobson spaces
:label: prop-jacobson-criteria

Let $X$ be a topological space and $X_0$ the set of the points that are closed in $X$. The following are equivalent:

- (a) $X$ is a Jacobson space;
- (b) every nonempty locally closed subset of $X$ contains a point that is closed in $X$;
- (c) $\overline{L\cap X_0}=\overline{L}$ for every locally closed set $L\subseteq X$;
- (d) $\overline{\overline{\{x\}}\cap X_0}=\overline{\{x\}}$ for every $x\in X$;
- (e) $U\mapsto U\cap X_0$ is a bijection from the set of the open subsets of $X$ onto the set of the open subsets of the space $X_0$.

In particular, if $X$ is a Jacobson space and $\{x\}$ is locally closed, then $x$ is closed in $X$.
:::

:::{prf:proof}
(a) implies (d), because $\overline{\{x\}}$ is closed.

(d) implies (b). Let $L=U\cap F$ with $U$ open and $F$ closed, and $x\in L$. The open set $U$ meets $\overline{\{x\}}$, so by (d) it meets $\overline{\{x\}}\cap X_0$. Since $\overline{\{x\}}\subseteq F$, there is a point of $X_0$ in $U\cap F$.

(b) implies (c). Let $x\in\overline{L}$, and let $U$ be an open set that contains $x$. Then $U\cap L$ is locally closed ({prf:ref}`prop-locally-closed`) and not empty, so it contains a point of $X_0$. Hence $x\in\overline{L\cap X_0}$.

(c) implies (a), because closed sets are locally closed.

(b) implies (e). By the definition of the subspace topology the map is surjective. Let $U$ and $V$ be different open sets. We may assume that $U\not\subseteq V$. By (b) the locally closed set $U\setminus V$ contains a point of $X_0$, so $U\cap X_0\neq V\cap X_0$.

(e) implies (b). Let $L=U\cap F$ be not empty, with $U$ open and $F$ closed. Then $U$ and $U\setminus F$ are different open sets. By (e) there is a point of $X_0$ that belongs to $U$ and not to $U\setminus F$, that is, to $L$.

The last claim follows from (b) for the set $\{x\}$.
:::

:::{prf:proposition} Subspaces and open covers of Jacobson spaces
:label: prop-jacobson-permanence

Let $X$ be a topological space.

1. Let $X$ be a Jacobson space and $L\subseteq X$ locally closed. Then the subspace $L$ is a Jacobson space, and a point of $L$ is closed in $L$ if and only if it is closed in $X$.
1. Let $(U_i)_{i\in I}$ be a family of open sets with union $X$. The space $X$ is a Jacobson space if and only if every $U_i$ is a Jacobson space.
1. If $X$ is a Jacobson space with only finitely many closed points, then $X$ is finite and discrete. In particular every finite Jacobson space is discrete.

:::

:::{prf:proof}
(1) A set that is locally closed in $L$ is the intersection of $L$ with a locally closed subset of $X$, so it is locally closed in $X$ ({prf:ref}`prop-locally-closed`). By {prf:ref}`prop-jacobson-criteria`(b), if it is not empty, it contains a point
that is closed in $X$, and such a point is closed in $L$. So $L$ is a Jacobson space. If $x$ is closed in $L$, then $\{x\}$ is locally closed in $X$, so $x$ is closed in $X$ by the last claim of the same proposition.

(2) The condition is necessary by (1). Suppose that every $U_i$ is a Jacobson space. We first show that a point $x$ that is closed in some $U_i$ is closed in $X$. By {prf:ref}`prop-local-on-the-target`(1) it is enough to show that $\{x\}\cap U_j$ is closed in $U_j$
for every $j\in I$. This is clear if $x\notin U_j$. If $x\in U_j$, then $\{x\}$ is closed in the open subset $U_i\cap U_j$ of $U_j$. So $\{x\}$ is locally closed in $U_j$, and it is closed in $U_j$ by the last claim of {prf:ref}`prop-jacobson-criteria`.

Now let $L\subseteq X$ be locally closed and not empty. There is $i\in I$ such that $U_i$ meets $L$. The set $L\cap U_i$ is locally closed in $U_i$, so it contains a point that is closed in $U_i$, hence in $X$. By {prf:ref}`prop-jacobson-criteria` the space $X$
is a Jacobson space.

(3) The set $X_0$ of the closed points is a finite union of closed sets, so it is closed, and $X=\overline{X_0}=X_0$. Hence $X$ is finite and all its points are closed. Then all subsets of $X$ are closed, and $X$ is discrete.
:::

:::{prf:example} Jacobson spaces and sober spaces
:label: ex-jacobson-spaces

An infinite set with the cofinite topology is a $T_1$ space, so it is a Jacobson space, but it is not quasi-sober ({prf:ref}`ex-sober-spaces`). The Sierpi\'nski space is sober. It is not a Jacobson space, because it is finite and not discrete. The space $X$ of
{prf:ref}`ex-sober-spaces`(4) is sober, and it is a Jacobson space that is not a $T_1$ space. Its closed points are the points different from $z$, and the closed set $X$ is the closure of $X\setminus\{z\}$.
:::

% history

The notion of a generic point of an irreducible space is in the first part of Grothendieck's
*\'Eléments de géométrie algébrique*, of 1960, together with most of
{prf:ref}`prop-generic-points` (Chapitre 0, 2.1.2–2.1.5 of {cite}`EGAI`). The French word *sobre*
is used in the seminar on topoi and étale cohomology: there the sobrification appears because the
topos of the sheaves on a space determines only the sobrification of the space (Exposé IV, 4.2.1
of {cite}`ArtinGrothendieckVerdier1972`). In the theory of continuous lattices sober spaces occur
as the spaces of the meet-prime elements of complete lattices. The book of Gierz, Hofmann, Keimel,
Lawson, Mislove, and Scott contains {prf:ref}`prop-hull-kernel-sober` and, in an exercise, the
result on products, which its authors attribute to a communication of Heckmann (Section V-4 and
Exercise O-5.16 of {cite}`GierzEtAl2003`). Goubault-Larrecq's book has a chapter on sober spaces
(Chapter 8 of {cite}`GoubaultLarrecq2013`).

Jacobson spaces were defined in the third part of the fourth chapter of the *\'Eléments*, in 1966,
by the condition that the set of the closed points is *tr\`es dense* (Section 10.3 of
{cite}`EGAIV3`). Most of the equivalences in {prf:ref}`prop-jacobson-criteria` are proved there
for an arbitrary set $X_0$ in place of the set of the closed points (Proposition 10.1.2 of
{cite}`EGAIV3`). The Stacks Project contains most of the results of this page (Tags 004U and 005T
of {cite}`StacksProject`).

% formalisation-note

Generic points, quasi-sober spaces, and Jacobson spaces are formalised in Mathlib, in the files `Sober.lean` and `JacobsonSpace.lean` of the folder `Topology` (both by Andrew Yang). Mathlib has no definition of sober spaces of its own: its
theorems assume that the space is quasi-sober and a $T_0$ space. The statement on the separation quotient, the one on products, and the sobrification in this form are not in Mathlib.
