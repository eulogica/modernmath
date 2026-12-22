(sec-t0-t1-spaces)=
# Inseparable points, $T_0$ and $T_1$ spaces

Two points of a topological space are inseparable if they have the same
neighbourhoods, and one specialises to the other if every neighbourhood of the second
contains the first ({prf:ref}`def-specialisation`). These relations are described
by open sets, closed sets and closures of points
({prf:ref}`prop-specialisation-criteria` and {prf:ref}`prop-inseparable-points`). The
$T_0$ spaces are those in which inseparable points are equal, the $T_1$ spaces those in
which specialisation is equality, and the $R_0$ spaces those in which specialisation is
symmetric ({prf:ref}`def-t0-t1-spaces`); so a space is $T_1$ exactly when it is
both $T_0$ and $R_0$ ({prf:ref}`thm-t1-criteria`). Identifying inseparable points
turns every space into a $T_0$ space with the same open sets, its separation quotient
({prf:ref}`thm-separation-quotient`).

The axioms $T_0$ and $T_1$ and the separation quotient follow Section 13 of
{cite}`Willard1970`, {cite}`AullThron1962` and the exercises of Chapter I of
{cite}`Bourbaki1989`, and specialisation follows Tag 0060 of {cite}`StacksProject`. The
condition $R_0$ is stated as in Mathlib. For a point $x$ of a topological space,
$\mathcal{N}(x)$ is its neighbourhood filter ({prf:ref}`def-neighbourhood`), and
a point is *isolated* if $\{x\}$ is open.

:::{prf:definition} Specialisation, inseparable points
:label: def-specialisation

Let $X$ be a topological space and $x,y\in X$. The point $x$ *specialises to* $y$,
written $x\rightsquigarrow y$, if $\mathcal{N}(y)\subseteq\mathcal{N}(x)$, that is, if
every neighbourhood of $y$ is a neighbourhood of $x$. Then $y$ is a
*specialisation* of $x$, and $x$ a *generalisation* of $y$. The Stacks Project
defines $x\rightsquigarrow y$ by $y\in\overline{\{x\}}$
(Tag 0061 of {cite}`StacksProject`), which is equivalent
(cf. {prf:ref}`prop-specialisation-criteria`). The points $x$ and $y$ are
*inseparable* if $\mathcal{N}(x)=\mathcal{N}(y)$.

A set $A\subseteq X$ is *stable under specialisation* if $x\in A$ and
$x\rightsquigarrow y$ imply $y\in A$, and *stable under generalisation* if $y\in A$
and $x\rightsquigarrow y$ imply $x\in A$ (Tag 0061 of {cite}`StacksProject`).
:::

:::{prf:proposition} Specialisation
:label: prop-specialisation-criteria

Let $X$ be a topological space and $x,y\in X$.

1. The following are equivalent:
   - (a) $x\rightsquigarrow y$;
   - (b) every open set that contains $y$ contains $x$;
   - (c) every closed set that contains $x$ contains $y$;
   - (d) $y\in\overline{\{x\}}$;
   - (e) $\overline{\{y\}}\subseteq\overline{\{x\}}$;
   - (f) the principal ultrafilter at $x$ converges to $y$, that is, $x$ belongs to
      every neighbourhood of $y$.

   The equivalence of (b) and (d) is Theorem 2.1(c) of {cite}`AullThron1962`.
1. Let $\mathcal{B}$ be a fundamental system of neighbourhoods of $y$. Then
   $x\rightsquigarrow y$ if and only if $x\in V$ for every $V\in\mathcal{B}$.
1. The relation $\rightsquigarrow$ is reflexive and transitive.

:::

:::{prf:proof}
(1) (a) implies (f): a neighbourhood of $y$ is a neighbourhood of $x$, so it contains
$x$. (f) implies (b), since an open set that contains $y$ is a neighbourhood of $y$. (b)
implies (a): a neighbourhood $V$ of $y$ contains an open set $U$ with $y\in U$, and
$x\in U$ by (b), so $V$ is a neighbourhood of $x$. Conditions (b) and (c) are equivalent
by taking complements. (c) implies (d), because $\overline{\{x\}}$ is closed and contains
$x$; (d) implies (e), because $\overline{\{y\}}$ is the smallest closed set that contains
$y$; and (e) implies (c), because a closed set $F$ that contains $x$ contains
$\overline{\{x\}}$, hence $\overline{\{y\}}$, hence $y$.

(2) By the equivalence of (a) and (f), $x\rightsquigarrow y$ if and only if $x$ belongs to
every neighbourhood of $y$, and every neighbourhood of $y$ contains a set of
$\mathcal{B}$.

(3) This holds because inclusion of filters is reflexive and transitive.
:::

:::{prf:proposition} Sets stable under specialisation
:label: prop-stable-under-specialisation

Let $X$ be a topological space and $A\subseteq X$.

1. If $A$ is closed, it is stable under specialisation, and if $A$ is open, it is
   stable under generalisation. The set $A$ is stable under specialisation if and only if
   $X\setminus A$ is stable under generalisation (Tag 0062 of {cite}`StacksProject`).
1. Unions and intersections of families of sets that are stable under specialisation
   are stable under specialisation, and the same holds for stability under
   generalisation.
1. The set $A$ is stable under specialisation if and only if
   $A=\bigcup_{x\in A}\overline{\{x\}}$, and if and only if $A$ is a union of closed sets
   (Tag 0EES of {cite}`StacksProject`). It is stable under generalisation if and only if it is
   an intersection of open sets.
1. If $f\colon X\to Y$ is a continuous map to a topological space $Y$ and
   $B\subseteq Y$ is stable under specialisation, or under generalisation, then so is
   $f^{-1}(B)$.

:::

:::{prf:proof}
(1) The first two assertions are conditions (c) and (b) of
{prf:ref}`prop-specialisation-criteria`. The implication
“$x\in A$ and $x\rightsquigarrow y$ imply $y\in A$” is the same as
“$y\in X\setminus A$ and $x\rightsquigarrow y$ imply $x\in X\setminus A$”.

(2) Let the sets $A_i$ be stable under specialisation and $x\rightsquigarrow y$. If $x$
belongs to some $A_i$, so does $y$, and if $x$ belongs to every $A_i$, so does $y$. The
argument for generalisation is the same.

(3) By {prf:ref}`prop-specialisation-criteria`, $\overline{\{x\}}$ is the set of
the $y$ with $x\rightsquigarrow y$. So $A$ is stable under specialisation if and only if
$\overline{\{x\}}\subseteq A$ for every $x\in A$, that is, if and only if
$A=\bigcup_{x\in A}\overline{\{x\}}$. In this case $A$ is a union of closed sets, and
unions of closed sets are stable under specialisation by (1) and (2). The second
assertion follows by taking complements, by (1).

(4) If $x\rightsquigarrow y$ in $X$ and $V$ is a neighbourhood of $f(y)$, then
$f^{-1}(V)$ is a neighbourhood of $y$, so it contains $x$, and $f(x)\in V$. Hence
$f(x)\rightsquigarrow f(y)$ by {prf:ref}`prop-specialisation-criteria`, and the
assertion follows.
:::

:::{prf:definition} Neighbourhood kernel
:label: def-neighbourhood-kernel

Let $X$ be a topological space and $A\subseteq X$. The *neighbourhood kernel*
$\ker(A)$ of $A$ is the intersection of all neighbourhoods of $A$. The kernel
$\ker(\{x\})$ of a point $x$ is the kernel of $x$ of Aull and Thron
(Definition 2.1 and (2.2) of {cite}`AullThron1962`).
:::

:::{prf:proposition} Neighbourhood kernels
:label: prop-neighbourhood-kernel

Let $X$ be a topological space and $A,B\subseteq X$.

1. The set $\ker(A)$ is the intersection of the open sets that contain $A$, and it is
   the set of the points $x\in X$ with $x\rightsquigarrow y$ for some $y\in A$.
1. $A\subseteq\ker(A)=\ker(\ker(A))$, and $\ker(A)=A$ if $A$ is open. If
   $(A_i)_{i\in I}$ is a family of subsets of $X$, then
   $\ker\bigl(\bigcup_{i\in I}A_i\bigr)=\bigcup_{i\in I}\ker(A_i)$.
1. The sets $A$ and $\ker(A)$ have the same neighbourhoods. Moreover
   $\ker(A)\subseteq\ker(B)$ if and only if $\mathcal{N}(B)\subseteq\mathcal{N}(A)$; in
   particular $x\rightsquigarrow y$ if and only if
   $\ker(\{x\})\subseteq\ker(\{y\})$, for $x,y\in X$.
1. If $(X_i)_{i\in I}$ is a family of topological spaces and $A_i\subseteq X_i$ for
   every $i$, then the kernel of $\prod_{i\in I}A_i$ in $\prod_{i\in I}X_i$ is
   $\prod_{i\in I}\ker(A_i)$.

:::

:::{prf:proof}
(1) Every neighbourhood of $A$ contains an open set that contains $A$, and such an open
set is a neighbourhood of $A$; this gives the first assertion. If $y\in A$ and
$x\rightsquigarrow y$, every open set that contains $A$ contains $y$, hence $x$, so
$x\in\ker(A)$. Conversely, suppose that $x\rightsquigarrow y$ for no $y\in A$. For every
$y\in A$ there is an open set $U_y$ with $y\in U_y$ and $x\notin U_y$, by
{prf:ref}`prop-specialisation-criteria`. The union of the sets $U_y$ is open and
contains $A$, but it does not contain $x$, so $x\notin\ker(A)$.

(2) Clearly $A\subseteq\ker(A)$, with equality if $A$ is open, by (1). The formula for
unions follows from the second description in (1), and so does
$\ker(\ker(A))=\ker(A)$, since $\rightsquigarrow$ is transitive and reflexive.

(3) An open set contains $A$ if and only if it contains $\ker(A)$, by (1), so $A$ and
$\ker(A)$ have the same neighbourhoods. If $\ker(A)\subseteq\ker(B)$ and $V$ is a
neighbourhood of $B$, then $V$ is a neighbourhood of $\ker(B)$, hence of $\ker(A)$ and of
$A$. If $\mathcal{N}(B)\subseteq\mathcal{N}(A)$, the intersection $\ker(A)$ of the sets of
$\mathcal{N}(A)$ is contained in the intersection $\ker(B)$ of the sets of
$\mathcal{N}(B)$. The last assertion is the case $A=\{x\}$, $B=\{y\}$.

(4) Let $x=(x_i)$ and $y=(y_i)$ be points of $\prod_iX_i$. If $x_i\rightsquigarrow y_i$
for every $i$ and $V$ is a neighbourhood of $y$, then $V$ contains a product
$\prod_iV_i$ of neighbourhoods $V_i$ of $y_i$ with $V_i=X_i$ for all but finitely many
$i$ ({prf:ref}`prop-product-topology`), and $x_i\in V_i$ for every $i$, so
$x\in V$; thus $x\rightsquigarrow y$. Conversely, if $x\rightsquigarrow y$ and $V_i$ is a
neighbourhood of $y_i$, then $\mathrm{pr}_i^{-1}(V_i)$ is a neighbourhood of $y$, so it
contains $x$, and $x_i\in V_i$; thus $x_i\rightsquigarrow y_i$. Hence
$x\rightsquigarrow y$ if and only if $x_i\rightsquigarrow y_i$ for every $i$. By (1),
$x$ belongs to the kernel of $\prod_iA_i$ if and only if there is $y\in\prod_iA_i$ with
$x_i\rightsquigarrow y_i$ for every $i$, that is, if and only if $x_i\in\ker(A_i)$ for
every $i$.
:::

:::{prf:proposition} Inseparable points
:label: prop-inseparable-points

Let $X$ be a topological space and $x,y\in X$.

1. The following are equivalent:
   - (a) $x$ and $y$ are inseparable;
   - (b) $x\rightsquigarrow y$ and $y\rightsquigarrow x$;
   - (c) every open set contains both of $x$ and $y$ or neither of them;
   - (d) every closed set contains both of $x$ and $y$ or neither of them;
   - (e) $x\in\overline{\{y\}}$ and $y\in\overline{\{x\}}$;
   - (f) $\overline{\{x\}}=\overline{\{y\}}$.
1. Let $\mathcal{B}$ be a base of the topology of $X$. Then $x$ and $y$ are
   inseparable if and only if every set of $\mathcal{B}$ contains both of them or neither
   of them.
1. Inseparability is an equivalence relation on $X$.
1. Let $Y$ be a topological space and $f,g\colon Y\to X$ maps such that $f(z)$ and
   $g(z)$ are inseparable for every $z\in Y$. Then $f$ is continuous if and only if $g$
   is continuous.

:::

:::{prf:proof}
(1) Conditions (a) and (b) are equivalent by the definition. By
{prf:ref}`prop-specialisation-criteria`, applied to $(x,y)$ and to $(y,x)$,
condition (b) is equivalent to each of (c), (d), (e) and (f).

(2) If every set of $\mathcal{B}$ contains both points or neither, the same holds for
every union of sets of $\mathcal{B}$, that is, for every open set.

(3) This is clear from the definition.

(4) By (c), $f^{-1}(U)=g^{-1}(U)$ for every open set $U\subseteq X$.
:::

:::{prf:proposition} Maps, subspaces and products
:label: prop-specialisation-maps

Let $X$ and $Y$ be topological spaces and $x,y\in X$.

1. If $f\colon X\to Y$ is continuous at $y$ and $x\rightsquigarrow y$, then
   $f(x)\rightsquigarrow f(y)$. If $f$ is continuous and $x$ and $y$ are inseparable, then
   $f(x)$ and $f(y)$ are inseparable.
1. If $f\colon X\to Y$ is inducing, then $x\rightsquigarrow y$ if and only if
   $f(x)\rightsquigarrow f(y)$, and $x$ and $y$ are inseparable if and only if $f(x)$ and
   $f(y)$ are. In particular, for a subspace $A$ of $X$, the points $x,y\in A$ satisfy
   $x\rightsquigarrow y$ in $A$, or are inseparable in $A$, if and only if this holds
   in $X$.
1. Let $(X_i)_{i\in I}$ be a family of topological spaces and
   $x,y\in\prod_{i\in I}X_i$. Then $x\rightsquigarrow y$ if and only if
   $x_i\rightsquigarrow y_i$ for every $i$, and $x$ and $y$ are inseparable if and only if
   $x_i$ and $y_i$ are inseparable for every $i$.

:::

:::{prf:proof}
In each part the assertion on inseparable points follows from the one on specialisation,
by {prf:ref}`prop-inseparable-points`.

(1) If $V$ is a neighbourhood of $f(y)$, then $f^{-1}(V)$ is a neighbourhood of $y$, so it
contains $x$, and $f(x)\in V$. Hence $f(x)\rightsquigarrow f(y)$ by
{prf:ref}`prop-specialisation-criteria`.

(2) The open sets of $X$ are the sets $f^{-1}(U)$ with $U$ open in $Y$. So every open set
of $X$ that contains $y$ contains $x$ if and only if every open set of $Y$ that contains
$f(y)$ contains $f(x)$. The inclusion of a subspace is inducing.

(3) By {prf:ref}`prop-neighbourhood-kernel`, $x\rightsquigarrow y$ if and only if
$x\in\ker(\{y\})=\prod_{i\in I}\ker(\{y_i\})$, that is, if and only if
$x_i\rightsquigarrow y_i$ for every $i$.
:::

:::{prf:definition} $T_0$, $R_0$ and $T_1$ spaces
:label: def-t0-t1-spaces

Let $X$ be a topological space.

1. The space $X$ is a *$T_0$ space*, or a *Kolmogorov space*, if for every
   two distinct points of $X$ some open set contains exactly one of them
   (Definition 13.1 of {cite}`Willard1970`; Chapter I, §1, Exercise 2(b) of {cite}`Bourbaki1989`; Tag 004X of {cite}`StacksProject`).
1. The space $X$ is an *$R_0$ space* if $x\rightsquigarrow y$ implies
   $y\rightsquigarrow x$ for all $x,y\in X$. Davis defines these spaces by equivalent
   conditions (Theorem 2, p. 888 of {cite}`Davis1961`).
1. The space $X$ is a *$T_1$ space* if $\{x\}$ is closed for every $x\in X$
   (Chapter 1, Problem D of {cite}`Kelley1975`). Willard asks instead that of two distinct
   points each has a neighbourhood that does not contain the other
   (Definition 13.3 of {cite}`Willard1970`), which is equivalent
   (cf. {prf:ref}`thm-t1-criteria`); Bourbaki calls these spaces accessible
   (Chapter I, §8, Exercise 1 of {cite}`Bourbaki1989`).

:::

:::{prf:proposition} Characterisations of $T_0$ spaces
:label: prop-t0-criteria

Let $X$ be a topological space. The following are equivalent:

- (a) $X$ is a $T_0$ space;
- (b) inseparable points of $X$ are equal, that is, the map
   $x\mapsto\mathcal{N}(x)$ is injective;
- (c) $\overline{\{x\}}\neq\overline{\{y\}}$ for all distinct $x,y\in X$;
- (d) $x\notin\overline{\{y\}}$ or $y\notin\overline{\{x\}}$ for all distinct
   $x,y\in X$;
- (e) the relation $\rightsquigarrow$ is a partial order on $X$.

The equivalence of (a) and (c) is 13.2(c) of {cite}`Willard1970` and
Exercise 1.5.A of {cite}`Engelking1989`, and that of (a) and (d) is
Theorem 2.3 of {cite}`AullThron1962`.
:::

:::{prf:proof}
By {prf:ref}`prop-inseparable-points`, two points are inseparable if and only if no
open set contains exactly one of them, if and only if their closures are equal, and if and
only if each belongs to the closure of the other. So each of (a), (c) and (d) says that
distinct points are not inseparable, which is (b). Since $\rightsquigarrow$ is reflexive
and transitive ({prf:ref}`prop-specialisation-criteria`), it is a partial order if
and only if $x\rightsquigarrow y$ and $y\rightsquigarrow x$ imply $x=y$, which is again
(b).
:::

:::{prf:proposition} Properties of $T_0$ spaces
:label: prop-t0-spaces

Let $X$ be a $T_0$ space.

1. Every inducing map from $X$ to a topological space is injective, so it is an
   embedding.
1. Let $F$ be a nonempty closed subset of $X$ such that every nonempty closed set
   $F'\subseteq F$ equals $F$. Then $F$ has exactly one point. The same holds for a
   nonempty open set $U$ such that every nonempty open set $U'\subseteq U$ equals $U$.
1. Every nonempty finite open subset of $X$ contains an isolated point of $X$, that is,
   a point $x$ such that $\{x\}$ is open. In particular, a nonempty finite $T_0$ space has an isolated point
   (Chapter I, §1, Exercise 2(d) of {cite}`Bourbaki1989`).

:::

:::{prf:proof}
(1) If $f\colon X\to Y$ is inducing and $f(x)=f(y)$, then $x$ and $y$ are inseparable by
{prf:ref}`prop-specialisation-maps`, so $x=y$ by
{prf:ref}`prop-t0-criteria`.

(2) Suppose that $x$ and $y$ are distinct points of $F$. There is an open set $U$ that
contains exactly one of them, and $F\setminus U$ is a nonempty closed subset of $F$
different from $F$, a contradiction. For a minimal nonempty open set $U$ and distinct
$x,y\in U$, there is an open set $V$ that contains exactly one of them, and $U\cap V$ is a
nonempty open subset of $U$ different from $U$.

(3) Among the nonempty open subsets of a nonempty finite open set choose one with the
least number of points. It satisfies the minimality condition of (2), so it has exactly
one point, and this point is isolated.
:::

:::{prf:theorem} Characterisations of $T_1$ spaces
:label: thm-t1-criteria

Let $X$ be a topological space. The following are equivalent:

- (a) $X$ is a $T_1$ space;
- (b) $X\setminus\{x\}$ is open for every $x\in X$;
- (c) for all distinct $x,y\in X$ there is an open set that contains $x$ and does not
   contain $y$ (Theorem 13.4 of {cite}`Willard1970`);
- (d) $x\rightsquigarrow y$ implies $x=y$ for all $x,y\in X$;
- (e) $X$ is a $T_0$ space and an $R_0$ space;
- (f) the topology of $X$ is finer than the topology on $X$ whose closed sets are
   $X$ and the finite subsets of $X$.

If $X$ is a $T_1$ space, every subset $A$ of $X$ is the intersection of the open sets that
contain it, that is, $\ker(A)=A$ (Theorem 13.4 of {cite}`Willard1970`).
:::

:::{prf:proof}
The finite subsets of $X$ together with $X$ itself are the closed sets of a topology on
$X$, by {prf:ref}`prop-open-closed-sets`. (a) and (b) are equivalent by the
definition of closed sets. (a) implies (f), since a finite union of closed sets is closed,
and (f) implies (a).

(b) implies (c): take $X\setminus\{y\}$. (c) implies (d): if $x\neq y$, there is an open
set that contains $y$ and not $x$, so $x\rightsquigarrow y$ fails by
{prf:ref}`prop-specialisation-criteria`. (d) implies (a), since by the same
proposition $\overline{\{x\}}$ is the set of the $y$ with $x\rightsquigarrow y$, which is
$\{x\}$ by (d).

(d) implies (e): $\rightsquigarrow$ is then equality, which is a symmetric relation and a
partial order, and {prf:ref}`prop-t0-criteria` applies. (e) implies (d): if
$x\rightsquigarrow y$, then $y\rightsquigarrow x$ because $X$ is $R_0$, so $x=y$ because
$\rightsquigarrow$ is a partial order.

If $X$ is $T_1$, then $\ker(A)$ is the set of the $x$ with $x\rightsquigarrow y$ for some
$y\in A$ ({prf:ref}`prop-neighbourhood-kernel`), which is $A$ by (d).
:::

:::{prf:proposition} Properties of $T_1$ spaces
:label: prop-t1-spaces

Let $X$ be a $T_1$ space.

1. Every finite subset of $X$ is closed. If a point $x\in X$ has a finite
   neighbourhood, then $x$ is isolated, that is, $\{x\}$ is open; in particular every finite $T_1$ space is discrete
   (Exercise 1.5.B of {cite}`Engelking1989`).
1. If no point of $X$ is isolated, then $D\setminus F$ is dense for every dense set
   $D\subseteq X$ and every finite set $F$. If $X$ is infinite, every dense subset of $X$
   is infinite.
1. Let $Y$ be a topological space, $f\colon Y\to X$ a map, $y\in Y$ and $a\in X$. If
   $f$ has limit $a$ along $\mathcal{N}(y)$, then $a=f(y)$, and $f$ is continuous at $y$.

:::

:::{prf:proof}
(1) A finite set is a finite union of sets $\{x\}$, so it is closed. If $V$ is a finite
neighbourhood of $x$, the set $V\setminus\{x\}$ is finite, so it is closed, and
$\{x\}=V\cap(X\setminus(V\setminus\{x\}))$ is a neighbourhood of $x$, hence open. A space
whose points are all isolated is discrete
({prf:ref}`prop-discrete-indiscrete`).

(2) Let $U$ be a nonempty open set. By (1) the set $U\setminus F$ is open. It is not
empty: otherwise $U$ would be a finite nonempty open set, a finite neighbourhood of each
of its points, and these would be isolated by (1). Since $D$ is dense, it meets
$U\setminus F$, so $D\setminus F$ meets $U$ ({prf:ref}`prop-dense`). If $D$ is a
finite dense subset of $X$, then $D$ is closed by (1), so $X=\overline{D}=D$ is finite.

(3) Every neighbourhood $V$ of $a$ satisfies $f^{-1}(V)\in\mathcal{N}(y)$, so
$f(y)\in V$. Hence $f(y)\rightsquigarrow a$, and $f(y)=a$ by
{prf:ref}`thm-t1-criteria`. So $f$ has limit $f(y)$ along $\mathcal{N}(y)$, that is, it
is continuous at $y$.
:::

:::{prf:proposition} Permanence of $T_0$, $R_0$ and $T_1$
:label: prop-t0-t1-permanence

Let $X$ and $Y$ be topological spaces.

1. If there is an injective continuous map $X\to Y$ and $Y$ is $T_0$, or $T_1$, then so
   is $X$. In particular, subspaces of $T_0$ spaces, or of $T_1$ spaces, are $T_0$, or
   $T_1$, and so are the spaces with a finer topology
   (Chapter I, §8, Exercise 4 of {cite}`Bourbaki1989`; Problem 13B.1 of {cite}`Willard1970`).
1. If there is an inducing map $X\to Y$ and $Y$ is $R_0$, then $X$ is $R_0$. In
   particular, subspaces of $R_0$ spaces are $R_0$.
1. Products of $T_0$ spaces are $T_0$, products of $T_1$ spaces are $T_1$
   (Problem 13B.2 of {cite}`Willard1970`), and products of $R_0$ spaces are $R_0$.
1. If every point of $X$ has an open neighbourhood that is a $T_0$ space, then $X$ is a
   $T_0$ space.

:::

:::{prf:proof}
(1) Let $f\colon X\to Y$ be injective and continuous. If $x\rightsquigarrow y$ in $X$, then
$f(x)\rightsquigarrow f(y)$ by {prf:ref}`prop-specialisation-maps`. If $Y$ is
$T_1$, this gives $f(x)=f(y)$, so $x=y$, and $X$ is $T_1$ by
{prf:ref}`thm-t1-criteria`. If $Y$ is $T_0$ and $x$ and $y$ are inseparable, so are
$f(x)$ and $f(y)$; hence $f(x)=f(y)$ and $x=y$ by {prf:ref}`prop-t0-criteria`. The
inclusion of a subspace, and the identity map from a set with a finer topology to the same
set with a coarser one, are injective and continuous
({prf:ref}`prop-subspace-maps` and {prf:ref}`prop-continuity-comparison`).

(2) If $f\colon X\to Y$ is inducing and $x\rightsquigarrow y$, then
$f(x)\rightsquigarrow f(y)$, so $f(y)\rightsquigarrow f(x)$, and $y\rightsquigarrow x$ by
{prf:ref}`prop-specialisation-maps`.

(3) By {prf:ref}`prop-specialisation-maps`, specialisation and inseparability in a
product are the corresponding relations in every factor. So the assertions follow from
the descriptions of the three classes by these relations
({prf:ref}`prop-t0-criteria`, {prf:ref}`def-t0-t1-spaces` and
{prf:ref}`thm-t1-criteria`).

(4) Let $x$ and $y$ be inseparable and let $U$ be an open neighbourhood of $x$ that is a
$T_0$ space. Then $y\in U$, and $x$ and $y$ are inseparable in $U$ by
{prf:ref}`prop-specialisation-maps`, so $x=y$.
:::

:::{prf:definition} Separation quotient
:label: def-separation-quotient

Let $X$ be a topological space. The *separation quotient* of $X$, or its
*Kolmogorov quotient*, is the quotient space $X_0=X/{\sim}$ of $X$ by the relation
“$x$ and $y$ are inseparable”, which is an equivalence relation by
{prf:ref}`prop-inseparable-points`. Since $x\sim y$ if and only if
$\overline{\{x\}}=\overline{\{y\}}$, it is the space that Willard calls the
$T_0$-identification of $X$ (13.2(c) of {cite}`Willard1970`); the construction is due to
M. H. Stone (Exercise 2.4.A of {cite}`Engelking1989`).
:::

:::{prf:theorem} The separation quotient
:label: thm-separation-quotient

Let $X$ be a topological space, $X_0$ its separation quotient and $\pi\colon X\to X_0$ the
canonical map.

1. If $A\subseteq X$ is open or closed, then $\pi^{-1}(\pi(A))=A$. The map $\pi$ is
   continuous, surjective, open, closed and inducing. So $U\mapsto\pi(U)$ is a bijection of
   the set of open subsets of $X$ onto the set of open subsets of $X_0$, with inverse
   $V\mapsto\pi^{-1}(V)$ (Theorem 2.2 of {cite}`AullThron1962`).
1. $X_0$ is a $T_0$ space (Problem 13C of {cite}`Willard1970`; Exercise 2.4.A of {cite}`Engelking1989`).
1. For $x\in X$ one has $\pi_*(\mathcal{N}(x))=\mathcal{N}(\pi(x))$, and
   for $B\subseteq X_0$ one has $\pi^{-1}(\overline{B})=\overline{\pi^{-1}(B)}$,
   $\pi^{-1}(\operatorname{int}(B))=\operatorname{int}(\pi^{-1}(B))$ and
   $\pi^{-1}(\partial B)=\partial(\pi^{-1}(B))$. For $A\subseteq X$ one has
   $\pi(\overline{A})=\overline{\pi(A)}$.
1. Let $f\colon X\to Y$ be a map to a topological space $Y$ that takes equal values at
   inseparable points, and let $\bar f\colon X_0\to Y$ be the map with
   $f=\bar f\circ\pi$. Then $\bar f$ is continuous if and only if $f$ is continuous. In
   particular, for every continuous map $f$ from $X$ to a $T_0$ space $Y$ there is exactly
   one continuous map $\bar f\colon X_0\to Y$ with $f=\bar f\circ\pi$
   (Chapter I, §8, Exercise 27(a) of {cite}`Bourbaki1989`).

:::

:::{prf:proof}
(1) If $A$ is open or closed, a point inseparable from a point of $A$ belongs to $A$ by
{prf:ref}`prop-inseparable-points`, so $\pi^{-1}(\pi(A))=A$. The map $\pi$ is
continuous and surjective, and a set $B\subseteq X_0$ is open, or closed, if and only if
$\pi^{-1}(B)$ is ({prf:ref}`prop-quotient-maps`); hence $\pi(A)$ is open, or
closed, if $A$ is. Every open set $U$ of $X$ is $\pi^{-1}(\pi(U))$ with $\pi(U)$ open, so
$\pi$ is inducing, and the maps $U\mapsto\pi(U)$ and $V\mapsto\pi^{-1}(V)$ between the
open sets are inverse to each other.

(2) If $\pi(x)$ and $\pi(y)$ are inseparable, so are $x$ and $y$, because $\pi$ is
inducing ({prf:ref}`prop-specialisation-maps`); hence $\pi(x)=\pi(y)$, and
{prf:ref}`prop-t0-criteria` applies.

(3) If $W$ is a neighbourhood of $\pi(x)$, then $\pi^{-1}(W)$ is a neighbourhood of $x$.
Conversely, if $\pi^{-1}(W)$ is a neighbourhood of $x$, then
$\pi(\pi^{-1}(W))=W$ is a neighbourhood of $\pi(x)$, because $\pi$ is open
({prf:ref}`prop-open-map-criteria`). This is the first formula. As $\pi$ is
inducing and surjective, $\overline{\pi^{-1}(B)}=\pi^{-1}(\overline{\pi(\pi^{-1}(B))})
=\pi^{-1}(\overline{B})$ by {prf:ref}`prop-embeddings`. The formulas for the
interior and the frontier follow by taking complements
({prf:ref}`prop-closure` and {prf:ref}`prop-frontier`), and the last one holds because
$\pi$ is continuous and closed ({prf:ref}`prop-open-map-criteria`).

(4) The first assertion holds because $\pi$ is a quotient map
({prf:ref}`prop-quotient-universal`). If $f$ is continuous and $Y$ is a $T_0$
space, then $f(x)$ and $f(y)$ are inseparable, hence equal, whenever $x$ and $y$ are
inseparable, by {prf:ref}`prop-specialisation-maps` and {prf:ref}`prop-t0-criteria`; so
$\bar f$ exists, and it is unique because $\pi$ is surjective.
:::

:::{prf:proposition} $R_0$ spaces and their separation quotients
:label: prop-r0-spaces

Let $X$ be a topological space.

1. If $X$ is an $R_0$ space, then $x\rightsquigarrow y$ if and only if $x$ and $y$ are
   inseparable, for all $x,y\in X$, and $\overline{\{x\}}=\ker(\{x\})$ for every $x\in X$.
1. The space $X$ is an $R_0$ space if and only if its separation quotient is a $T_1$
   space.

:::

:::{prf:proof}
(1) The first assertion is {prf:ref}`prop-inseparable-points`. The set
$\overline{\{x\}}$ consists of the $y$ with $x\rightsquigarrow y$
({prf:ref}`prop-specialisation-criteria`), and $\ker(\{x\})$ of the $y$ with
$y\rightsquigarrow x$ ({prf:ref}`prop-neighbourhood-kernel`).

(2) Let $\pi\colon X\to X_0$ be the canonical map. Since $\pi$ is inducing and surjective
({prf:ref}`thm-separation-quotient`), $X$ is $R_0$ if and only if $X_0$ is, by
{prf:ref}`prop-specialisation-maps`. Since $X_0$ is $T_0$, it is $R_0$ if and only
if it is $T_1$, by {prf:ref}`thm-t1-criteria`.
:::

% formalisation-note

The statements are formalised in Mathlib, in the files
`Topology/Inseparable.lean`, by Andrew Yang and Yury Kudryashov,
`Topology/NhdsKer.lean`, by Yaël Dillies and Yury Kudryashov, and
`Topology/Separation/Basic.lean`, by Johannes Hölzl and Mario Carneiro.
