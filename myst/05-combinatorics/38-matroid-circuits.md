(sec-matroid-circuits)=
# Circuits of a matroid

A circuit of a matroid is a minimal dependent set. In the cycle matroid of a graph the circuits are the edge sets of the cycles. This page
contains the relation of circuits to independent sets and closures, the elimination of elements from circuits, the axioms for circuits on
finite sets, and the circuits of the dual matroid, which are called cocircuits. The conventions are those of the page about
[matroids](#sec-matroids).

This page contains the following statements.

* {prf:ref}`def-matroid-circuit`: circuits.
* {prf:ref}`prop-fundamental-circuit`: the fundamental circuit of an element and an independent set.
* {prf:ref}`cor-matroid-dependent-circuit`: every dependent set contains a circuit.
* {prf:ref}`prop-matroid-closure-circuits`: closures in terms of circuits.
* {prf:ref}`thm-matroid-circuit-elimination`: the elimination of a set of elements.
* {prf:ref}`cor-matroid-circuit-elimination`: the elimination of one element.
* {prf:ref}`thm-matroid-circuit-axioms`: the axioms for circuits on finite sets.
* {prf:ref}`prop-matroid-finitary-circuits`: finitary matroids and finite circuits.
* {prf:ref}`def-matroid-cocircuit`: cocircuits.
* {prf:ref}`prop-matroid-cocircuits`: cocircuits, bases, and sets that are not spanning.
* {prf:ref}`prop-circuit-cocircuit`: the intersection of a circuit and a cocircuit.
* {prf:ref}`prop-fundamental-cocircuit`: the fundamental cocircuit of an element of a base.
* {prf:ref}`prop-matroid-circuits-minors`: circuits of deletions and contractions.
* {prf:ref}`ex-circuits-graph`: circuits and cocircuits of the cycle matroid of a graph.

:::{prf:definition} Circuit
:label: def-matroid-circuit

Let $M$ be a matroid on $E$. A *circuit* of $M$ is a minimal dependent subset of $E$, that is, a dependent set $C\subseteq E$ such
that every proper subset of $C$ is independent.
:::

The empty set is independent, so a circuit is not empty. If a circuit is contained in another circuit, then they are equal.

:::{prf:proposition} Fundamental circuit
:label: prop-fundamental-circuit

Let $I$ be an independent set of a matroid on $E$, and let $e\in E\setminus I$ be an element such that $I\cup\{e\}$ is dependent. Then
$I\cup\{e\}$ contains exactly one circuit $C(e,I)$. It consists of all elements $x\in I\cup\{e\}$ such that $(I\cup\{e\})\setminus\{x\}$
is independent. In particular, $e\in C(e,I)$.
:::

:::{prf:proof}
Let $C$ be the set of all $x\in I\cup\{e\}$ such that $(I\cup\{e\})\setminus\{x\}$ is independent. Then $e\in C$. Suppose that $C$ is
independent. By {prf:ref}`prop-matroid-basis-of-set` it is contained in a basis $J$ of $I\cup\{e\}$. The set $I$ is also a basis of
$I\cup\{e\}$, and $J\setminus I=\{e\}$. By {prf:ref}`cor-matroid-augmentation` the set $I\setminus J$ has exactly one element $f$,
and $J=(I\cup\{e\})\setminus\{f\}$. So $f\in C$ by the definition of $C$. This contradicts $C\subseteq J$. Therefore $C$ is dependent. For
$x\in C$ the set $C\setminus\{x\}$ is contained in the independent set $(I\cup\{e\})\setminus\{x\}$. So $C$ is a circuit.

Let $C'$ be a circuit that is contained in $I\cup\{e\}$. For every $x\in C$ the set $(I\cup\{e\})\setminus\{x\}$ is independent, so it
does not contain $C'$, and $x\in C'$. Therefore $C\subseteq C'$, and $C=C'$ because $C'$ is minimal.
:::

The circuit $C(e,I)$ is called the *fundamental circuit* of $e$ with respect to $I$.

:::{prf:corollary} Dependent sets contain circuits
:label: cor-matroid-dependent-circuit

Every dependent set of a matroid contains a circuit. So a set is independent if and only if it contains no circuit, and a matroid is
determined by its ground set and its circuits.
:::

:::{prf:proof}
Let $X$ be a dependent set, let $I$ be a basis of $X$, and let $e\in X\setminus I$. Then $I\cup\{e\}$ is dependent, and we can apply
{prf:ref}`prop-fundamental-circuit`.
:::

:::{prf:proposition} Closure and circuits
:label: prop-matroid-closure-circuits

Let $M$ be a matroid on $E$, let $X\subseteq E$, and let $e\in E\setminus X$. Then $e\in\operatorname{cl}(X)$ if and only if there is a
circuit $C$ with $e\in C\subseteq X\cup\{e\}$. In particular, if $C$ is a circuit and $e\in C$, then
$e\in\operatorname{cl}(C\setminus\{e\})$.
:::

:::{prf:proof}
If $e\in\operatorname{cl}(X)$, then there is an independent set $I\subseteq X$ such that $I\cup\{e\}$ is dependent, and the circuit
$C(e,I)$ of {prf:ref}`prop-fundamental-circuit` has the property. Conversely, if $C$ is such a circuit, then $C\setminus\{e\}$ is
an independent subset of $X$, and $C$ is dependent. So $e\in\operatorname{cl}(X)$.
:::

:::{prf:theorem} Circuit elimination
:label: thm-matroid-circuit-elimination

Let $C$ be a circuit of a matroid and let $X\subseteq C$. For every $x\in X$ let $C_x$ be a circuit with $C_x\cap X=\{x\}$. Let $z\in C$
be an element that is in none of the circuits $C_x$. Then there is a circuit $C'$ with

$$
z\in C'\subseteq\Bigl(C\cup\bigcup_{x\in X}C_x\Bigr)\setminus X.
$$
:::

:::{prf:proof}
We have $z\notin X$, because $x\in C_x$ for all $x\in X$. Let $Y$ be the set of all elements of $C\cup\bigcup_{x\in X}C_x$ that are
different from $z$ and not in $X$. For every $x\in X$ we have $C_x\setminus\{x\}\subseteq Y$, so
$x\in\operatorname{cl}(C_x\setminus\{x\})\subseteq\operatorname{cl}(Y)$ by {prf:ref}`prop-matroid-closure-circuits`. Therefore
$C\setminus\{z\}\subseteq Y\cup X\subseteq\operatorname{cl}(Y)$, and by {prf:ref}`thm-matroid-closure-properties`

$$
z\in\operatorname{cl}(C\setminus\{z\})\subseteq\operatorname{cl}(\operatorname{cl}(Y))=\operatorname{cl}(Y).
$$

Since $z\notin Y$, there is a circuit $C'$ with $z\in C'\subseteq Y\cup\{z\}$ by {prf:ref}`prop-matroid-closure-circuits`. It has
the required properties.
:::

:::{prf:corollary} Elimination of one element
:label: cor-matroid-circuit-elimination

Let $C_1$ and $C_2$ be circuits of a matroid, and let $e\in C_1\cap C_2$.

1. For every $f\in C_1\setminus C_2$ there is a circuit $C$ with $f\in C\subseteq(C_1\cup C_2)\setminus\{e\}$.
1. If $C_1\neq C_2$, then there is a circuit that is contained in $(C_1\cup C_2)\setminus\{e\}$.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-matroid-circuit-elimination` for the circuit $C_1$, the set $X=\{e\}$, the circuit $C_e=C_2$, and $z=f$.

(2) If $C_1\neq C_2$, then $C_1$ is not contained in $C_2$, so there is an element $f\in C_1\setminus C_2$, and we can apply (1).
:::

On a finite set the second part of the corollary characterises the sets of circuits.

:::{prf:theorem} Circuit axioms for finite sets
:label: thm-matroid-circuit-axioms

Let $\mathcal C$ be a set of subsets of a finite set $E$. There is a matroid on $E$ whose circuits are the members of $\mathcal C$ if and
only if the following conditions hold.

1. We have $\emptyset\notin\mathcal C$.
1. If $C_1,C_2\in\mathcal C$ and $C_1\subseteq C_2$, then $C_1=C_2$.
1. If $C_1$ and $C_2$ are different members of $\mathcal C$ and $e\in C_1\cap C_2$, then there is a $C\in\mathcal C$ with
   $C\subseteq(C_1\cup C_2)\setminus\{e\}$.
:::

:::{prf:proof}
The circuits of a matroid satisfy the conditions by the definition and {prf:ref}`cor-matroid-circuit-elimination`. Conversely,
suppose that the conditions hold, and let $\mathcal I$ be the set of all subsets of $E$ that contain no member of $\mathcal C$. By the
first condition $\emptyset\in\mathcal I$, and every subset of a member of $\mathcal I$ is in $\mathcal I$. We use
{prf:ref}`cor-matroid-finite-axioms`. Suppose that there are $I,J\in\mathcal I$ with $|I|<|J|$ such that $I\cup\{x\}\notin\mathcal I$
for all $x\in J\setminus I$. Among all $K\in\mathcal I$ with $K\subseteq I\cup J$ and $|K|>|I|$ we choose one for which $|I\setminus K|$
is as small as possible. If $I\subseteq K$, then there is an element $x\in K\setminus I\subseteq J\setminus I$, and
$I\cup\{x\}\subseteq K$ is in $\mathcal I$, which is a contradiction. So we can choose an element $e\in I\setminus K$.

Let $f\in K\setminus I$. The set $K_f=(K\cup\{e\})\setminus\{f\}$ is contained in $I\cup J$, it has $|K|$ elements, and
$|I\setminus K_f|<|I\setminus K|$. So $K_f\notin\mathcal I$, and there is a set $C_f\in\mathcal C$ with $C_f\subseteq K_f$. Then
$f\notin C_f$, and $e\in C_f$ because $K\in\mathcal I$.

Since $|K|>|I|$, there is an element $g\in K\setminus I$. The set $C_g$ is not contained in $I$, and $C_g\subseteq K\cup\{e\}$ with
$e\in I$. So there is an element $h\in C_g\cap(K\setminus I)$. Since $h\notin C_h$, the sets $C_g$ and $C_h$ are different. Both of them
contain $e$. By the third condition there is a $C\in\mathcal C$ with $C\subseteq(C_g\cup C_h)\setminus\{e\}\subseteq K$. This contradicts
$K\in\mathcal I$.

So $\mathcal I$ is the set of independent sets of a matroid. Its circuits are the minimal sets that contain a member of $\mathcal C$, and
by the second condition these are the members of $\mathcal C$.
:::

:::{prf:proposition} Finitary matroids and circuits
:label: prop-matroid-finitary-circuits

A matroid is finitary if and only if all its circuits are finite. If $M$ is a finitary matroid and $e\in\operatorname{cl}(X)$, then there
is a finite set $F\subseteq X$ with $e\in\operatorname{cl}(F)$.
:::

:::{prf:proof}
Let $C$ be a circuit of a finitary matroid. Since $C$ is dependent, it has a finite dependent subset, and this subset is $C$ because $C$
is minimal. Conversely, suppose that all circuits are finite, and let $X$ be a dependent set. By
{prf:ref}`cor-matroid-dependent-circuit` it contains a circuit, which is a finite dependent subset of $X$. So the matroid is
finitary.

For the second part we may assume that $e\notin X$, because otherwise we can take $F=\{e\}$. By
{prf:ref}`prop-matroid-closure-circuits` there is a circuit $C$ with $e\in C\subseteq X\cup\{e\}$, and we can take
$F=C\setminus\{e\}$.
:::

:::{prf:definition} Cocircuit
:label: def-matroid-cocircuit

A *cocircuit* of a matroid $M$ is a circuit of the dual matroid $M^*$.
:::

:::{prf:proposition} Characterisations of cocircuits
:label: prop-matroid-cocircuits

Let $M$ be a matroid on $E$ and let $K\subseteq E$.

1. The set $K$ is a cocircuit if and only if it is minimal among the subsets of $E$ that have a nonempty intersection with every base
   of $M$.
1. The set $K$ is a cocircuit if and only if $E\setminus K$ is maximal among the subsets of $E$ that are not spanning.
:::

:::{prf:proof}
By {prf:ref}`prop-matroid-dual` a set is dependent in $M^*$ if and only if it meets every base of $M$. This proves (1). By
{prf:ref}`prop-matroid-spanning-sets` a set $X$ is dependent in $M^*$ if and only if $E\setminus X$ is not spanning. This proves
(2).
:::

The complements of the cocircuits are called the *hyperplanes* of $M$. They are the maximal flats different from $E$.

:::{prf:proposition} Circuits and cocircuits
:label: prop-circuit-cocircuit

The intersection of a circuit and a cocircuit of a matroid does not have exactly one element.
:::

:::{prf:proof}
Let $M$ be a matroid on $E$. Suppose that $C$ is a circuit and $K$ is a cocircuit with $C\cap K=\{e\}$. Then
$C\setminus\{e\}\subseteq E\setminus K$. By {prf:ref}`prop-matroid-cocircuits` the set $H=E\setminus K$ is maximal among the
subsets of $E$ that are not spanning. By {prf:ref}`thm-matroid-closure-properties` we have
$\operatorname{cl}(\operatorname{cl}(H))=\operatorname{cl}(H)\neq E$, so $\operatorname{cl}(H)$ is not spanning. Since
$H\subseteq\operatorname{cl}(H)$, it follows that $\operatorname{cl}(H)=H$. So by {prf:ref}`prop-matroid-closure-circuits`

$$
e\in\operatorname{cl}(C\setminus\{e\})\subseteq\operatorname{cl}(E\setminus K)=E\setminus K,
$$

which contradicts $e\in K$.
:::

:::{prf:proposition} Fundamental cocircuit
:label: prop-fundamental-cocircuit

Let $B$ be a base of a matroid $M$ on $E$, and let $e\in B$. There is exactly one cocircuit $K(e,B)$ with $K(e,B)\cap B=\{e\}$. For
$f\in E\setminus B$ the following conditions are equivalent.

1. We have $f\in K(e,B)$.
1. We have $e\in C(f,B)$.
1. The set $(B\setminus\{e\})\cup\{f\}$ is a base.
:::

:::{prf:proof}
The set $E\setminus B$ is a base of $M^*$ that does not contain $e$, so $(E\setminus B)\cup\{e\}$ is dependent in $M^*$. By
{prf:ref}`prop-fundamental-circuit`, applied to $M^*$, this set contains exactly one cocircuit $K$, and $e\in K$. A cocircuit $K'$
satisfies $K'\cap B=\{e\}$ if and only if it is contained in $(E\setminus B)\cup\{e\}$, because no cocircuit is contained in the
coindependent set $E\setminus B$. So $K$ is the only cocircuit with $K\cap B=\{e\}$.

Let $f\in E\setminus B$ and $B'=(B\setminus\{e\})\cup\{f\}$. By {prf:ref}`prop-fundamental-circuit`, $f\in K$ if and only if
$((E\setminus B)\cup\{e\})\setminus\{f\}=E\setminus B'$ is coindependent. By {prf:ref}`prop-matroid-independent-sets` (5), applied
to $M^*$ and to its base $E\setminus B$, this set is coindependent if and only if it is a base of $M^*$, that is, if and only if $B'$ is a
base of $M$. In the same way, $e\in C(f,B)$ if and only if $(B\cup\{f\})\setminus\{e\}=B'$ is independent, and by the same proposition
this holds if and only if $B'$ is a base.
:::

:::{prf:proposition} Circuits of minors
:label: prop-matroid-circuits-minors

Let $M$ be a matroid on $E$ and let $X\subseteq E$.

1. The circuits of $M\setminus X$ are the circuits of $M$ that are disjoint from $X$.
1. If $C$ is a circuit of $M$ that is not contained in $X$, then $C\setminus X$ is dependent in $M/X$.
1. If $C'$ is a circuit of $M/X$, then there is a circuit $C$ of $M$ with $C'=C\setminus X$.

In particular, the circuits of $M/X$ are the minimal sets among the nonempty sets $C\setminus X$ for the circuits $C$ of $M$.
:::

:::{prf:proof}
(1) This is clear, because a subset of $E\setminus X$ is independent in $M\setminus X$ if and only if it is independent in $M$.

Let $J$ be a basis of $X$ in $M$. By {prf:ref}`thm-matroid-contraction` a set $I\subseteq E\setminus X$ is independent in $M/X$ if and
only if $I\cup J$ is independent in $M$.

(2) Let $C$ be a circuit that is not contained in $X$, let $z\in C\setminus X$, and let $Y=((C\setminus X)\setminus\{z\})\cup J$. Then
$C\cap X\subseteq X\subseteq\operatorname{cl}(J)$ by {prf:ref}`prop-matroid-closure-basis`, so
$C\setminus\{z\}\subseteq\operatorname{cl}(Y)$. By {prf:ref}`prop-matroid-closure-circuits` and
{prf:ref}`thm-matroid-closure-properties` we have $z\in\operatorname{cl}(C\setminus\{z\})\subseteq\operatorname{cl}(Y)$. Since
$Y=((C\setminus X)\cup J)\setminus\{z\}$, the set $(C\setminus X)\cup J$ is dependent in $M$ by
{prf:ref}`prop-matroid-independent-closure`. So $C\setminus X$ is dependent in $M/X$.

(3) The set $C'\cup J$ is dependent in $M$, so it contains a circuit $C$ of $M$ by {prf:ref}`cor-matroid-dependent-circuit`. Then
$C\setminus X\subseteq C'$. If $C\setminus X\neq C'$, then $C\setminus X$ is independent in $M/X$, so $(C\setminus X)\cup J$ is
independent in $M$. This is impossible, because this set contains $C$. So $C\setminus X=C'$.

For the last part, let $\mathcal D$ be the set of the nonempty sets $C\setminus X$ for the circuits $C$ of $M$. By (2) all members of
$\mathcal D$ are dependent in $M/X$, and by (3) all circuits of $M/X$ are in $\mathcal D$. If $D$ is a minimal member of $\mathcal D$,
then it contains a circuit of $M/X$, which is in $\mathcal D$, so $D$ is this circuit. If $C'$ is a circuit of $M/X$, then a member of
$\mathcal D$ that is contained in $C'$ is dependent and therefore equal to $C'$. So $C'$ is a minimal member of $\mathcal D$.
:::

:::{prf:example} Cycles and bonds of a graph
:label: ex-circuits-graph

Let $M$ be the cycle matroid of a graph $G$ ({prf:ref}`ex-cycle-matroid`). A set of edges is dependent if and only if it contains the
edges of a cycle, and a proper subset of the edge set of a cycle contains no cycle. So the circuits of $M$ are the edge sets of the cycles
of $G$. If $G$ is finite, then by {prf:ref}`ex-bond-matroid` the cocircuits of $M$ are the minimal sets $K$ of edges such that $G-K$
has more components than $G$. These sets are called the *bonds* of $G$. {prf:ref}`prop-circuit-cocircuit` says in this case
that a cycle and a bond do not have exactly one edge in common.
:::

% history

The axioms of {prf:ref}`thm-matroid-circuit-axioms` are for finite sets (Theorem 3.1 of {cite}`Oxley2003`). For infinite sets, Bruhn,
Diestel, Kriesell, Pendavingh, and Wollan proved that a set of subsets of $E$ is the set of circuits of a matroid if and only if it
satisfies the first two conditions of that theorem, the statement of {prf:ref}`thm-matroid-circuit-elimination`, and the maximality
property for the sets that contain no member (Theorem 4.3 of {cite}`BruhnEtAl2013`). In an infinite matroid circuits can be infinite. For
example, if $k\geq1$ and $E$ is infinite, then the cocircuits of the uniform matroid of rank $k$ on $E$ are the complements of the sets
with $k-1$ elements (Introduction of {cite}`BruhnEtAl2013`).

For finite matroids Oxley's book contains the uniqueness of the fundamental circuit (Proposition 1.1.6 of {cite}`Oxley2011`), the
description of closures by circuits (Proposition 1.4.11 of {cite}`Oxley2011`), and both parts of
{prf:ref}`cor-matroid-circuit-elimination` (Lemma 1.1.3 and Proposition 1.4.12 of {cite}`Oxley2011`). The fundamental cocircuit and its
relation to the fundamental circuits are the subject of an exercise there (Exercise 10 of Section 2.1 of {cite}`Oxley2011`), and another
exercise determines the bases that arise when one element of a base is replaced (Exercise 5 of Section 1.2 of {cite}`Oxley2011`). The
hyperplanes are defined in the book as the flats whose rank is one less than the rank of the matroid, and they are the maximal sets that
are not spanning and the complements of the cocircuits (Section 1.4 and Proposition 2.1.6 of {cite}`Oxley2011`).

% formalisation-note

The results of this page are formalised in Mathlib by Peter Nelson in the folder `Mathlib/Combinatorics/Matroid`, in the file
`Circuit.lean` and for the minors in `Minor/Delete.lean` and `Minor/Contract.lean`, with the exception of
{prf:ref}`thm-matroid-circuit-axioms`. The fundamental circuit of $e$ with respect to $I$ is defined there by closures. It consists of
$e$ and of the intersection of all subsets of $I$ whose closures contain $e$.
