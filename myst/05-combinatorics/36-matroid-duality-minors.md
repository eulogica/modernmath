(sec-matroid-duality-minors)=
# Duality and minors of matroids

The complements of the bases of a matroid are the bases of another matroid on the same set, its dual. In the dual matroid, the contraction
of a set corresponds to the deletion of this set. A minor of a matroid is obtained by contracting one set and deleting another one. This
page contains these three operations and the relations between them. The conventions are those of the page about
[matroids](#sec-matroids). In particular,
the ground set of a matroid may be infinite.

This page contains the following statements.

* {prf:ref}`thm-matroid-dual`: the complements of the bases are the bases of a matroid.
* {prf:ref}`def-matroid-dual`: the dual matroid and coindependent sets.
* {prf:ref}`prop-matroid-dual`: the dual of the dual, coindependent sets, and traces of bases.
* {prf:ref}`def-matroid-deletion-contraction`: deletion and contraction.
* {prf:ref}`thm-matroid-contraction`: independent sets and bases of a contraction.
* {prf:ref}`prop-matroid-deletion-contraction`: duality and composition of deletions and contractions.
* {prf:ref}`def-matroid-minor`: minors.
* {prf:ref}`prop-matroid-minor-order`: the order of minors, and the minors of the dual matroid.
* {prf:ref}`prop-matroid-minors-finitary`: minors of finitary matroids and of matroids of finite rank.
* {prf:ref}`ex-dual-not-finitary`: the duals of uniform matroids, and a matroid that is not finitary.
* {prf:ref}`ex-bond-matroid`: the bond matroid of a finite graph.

:::{prf:theorem} Existence of the dual matroid
:label: thm-matroid-dual

Let $M$ be a matroid on a set $E$. The complements $E\setminus B$ of the bases $B$ of $M$ are the bases of a matroid on $E$.
:::

:::{prf:proof}
We first prove the exchange property. Let $B_1$ and $B_2$ be bases of $M$, and let $x$ be an element of
$(E\setminus B_1)\setminus(E\setminus B_2)=B_2\setminus B_1$. We have to find an element $y$ of
$(E\setminus B_2)\setminus(E\setminus B_1)=B_1\setminus B_2$ such that $(B_1\setminus\{y\})\cup\{x\}$ is a base, because the complement of
this set is $((E\setminus B_1)\setminus\{x\})\cup\{y\}$. The set $(B_1\cap B_2)\cup\{x\}$ is independent because it is contained in $B_2$.
By {prf:ref}`prop-matroid-independent-sets` there is a base $B$ with $(B_1\cap B_2)\cup\{x\}\subseteq B\subseteq B_1\cup\{x\}$.
Then $B\setminus B_1=\{x\}$, so $B_1\setminus B$ has exactly one element $y$ by {prf:ref}`lem-matroid-base-differences`. So
$B=(B_1\setminus\{y\})\cup\{x\}$, and $y\notin B_2$ because $B_1\cap B_2\subseteq B$.

Now we prove the maximality property. A subset of $E$ is contained in the complement of a base if and only if it is disjoint from some
base. Let $J\subseteq X\subseteq E$, and let $B$ be a base with $J\cap B=\emptyset$. We choose a basis $I$ of $E\setminus X$. By
{prf:ref}`prop-matroid-independent-sets` there is a base $B'$ with $I\subseteq B'\subseteq I\cup B$. Then $B'\cap J=\emptyset$,
because $I$ and $B$ are disjoint from $J$. So the set $K=X\setminus B'$ contains $J$, and it is disjoint from the base $B'$. We show that
$K$ is maximal among the subsets of $X$ that are disjoint from some base. The independent set $B'\setminus X$ contains the basis $I$ of
$E\setminus X$, so it is equal to $I$. Suppose that $K$ is a proper subset of a set $K'\subseteq X$ that is disjoint from a base $B''$.
Then $B''\cap X\subseteq X\setminus K'$ is a proper subset of $X\setminus K=B'\cap X$. By {prf:ref}`prop-matroid-basis-of-set` (3),
applied to the set $E\setminus X$ and the base $B'$, the set $B'\setminus X$ is not a basis of $E\setminus X$. This is a contradiction.
:::

:::{prf:definition} Dual matroid
:label: def-matroid-dual

Let $M$ be a matroid on $E$. The *dual matroid* $M^*$ is the matroid on $E$ whose bases are the complements of the bases of $M$. The
independent sets of $M^*$ are called the *coindependent* sets of $M$.
:::

:::{prf:proposition} Properties of the dual matroid
:label: prop-matroid-dual

Let $M$ be a matroid on $E$ and let $X\subseteq E$.

1. We have $M^{**}=M$.
1. The set $X$ is coindependent if and only if there is a base of $M$ that is disjoint from $X$, and also if and only if $E\setminus X$
   contains a base of $M$.
1. Let $B$ be a base of $M$. The set $B\cap X$ is a basis of $X$ in $M$ if and only if $(E\setminus B)\cap(E\setminus X)$ is a basis of
   $E\setminus X$ in $M^*$.
:::

:::{prf:proof}
Parts (1) and (2) follow from the definition. For (3) we apply {prf:ref}`prop-matroid-basis-of-set` (3) to the matroid $M^*$, its
base $E\setminus B$, and the set $E\setminus X$. The bases of $M^*$ are the sets $E\setminus B'$ for the bases $B'$ of $M$, and
$(E\setminus B')\setminus(E\setminus X)=X\setminus B'$. So $(E\setminus B)\cap(E\setminus X)$ is a basis of $E\setminus X$ in $M^*$ if and
only if there is no base $B'$ of $M$ such that $X\setminus B'$ is a proper subset of $X\setminus B$, that is, such that $B\cap X$ is a
proper subset of $B'\cap X$. If there is such a base $B'$, then $B\cap X$ is not a basis of $X$, because $B'\cap X$ is independent.
Conversely, if $B\cap X$ is not a basis of $X$, then it is a proper subset of a basis $I$ of $X$, and by
{prf:ref}`prop-matroid-basis-of-set` (2) there is a base $B'$ with $B'\cap X=I$.
:::

:::{prf:definition} Deletion and contraction
:label: def-matroid-deletion-contraction

Let $M$ be a matroid on $E$ and let $X\subseteq E$. The matroid $M\setminus X=M|(E\setminus X)$ on $E\setminus X$ is obtained from $M$ by
*deleting* $X$. The matroid

$$
M/X=(M^*\setminus X)^*
$$

on $E\setminus X$ is obtained from $M$ by *contracting* $X$.
:::

So the independent sets of $M\setminus X$ are the independent sets of $M$ that are disjoint from $X$. The following theorem describes the
contraction without the dual matroid.

:::{prf:theorem} Independent sets of a contraction
:label: thm-matroid-contraction

Let $M$ be a matroid on $E$, let $C\subseteq E$, and let $J$ be a basis of $C$ in $M$. Let $I\subseteq E\setminus C$.

1. The set $I$ is a base of $M/C$ if and only if $I\cup J$ is a base of $M$.
1. The set $I$ is independent in $M/C$ if and only if $I\cup J$ is independent in $M$.
1. Let $I\subseteq X\subseteq E\setminus C$. The set $I$ is a basis of $X$ in $M/C$ if and only if $I\cup J$ is a basis of $X\cup C$ in
   $M$.

In particular, if $C$ is independent, then $I$ is independent in $M/C$ if and only if $I\cup C$ is independent in $M$.
:::

:::{prf:proof}
(1) By definition, $I$ is a base of $M/C$ if and only if $(E\setminus C)\setminus I$ is a base of $M^*\setminus C$. By
{prf:ref}`thm-matroid-restriction` this means that $(E\setminus C)\setminus I$ is a basis of $E\setminus C$ in $M^*$.

Suppose that $B=I\cup J$ is a base of $M$. Then $B\cap C=J$ is a basis of $C$, so
$(E\setminus B)\cap(E\setminus C)=(E\setminus C)\setminus I$ is a basis of $E\setminus C$ in $M^*$ by
{prf:ref}`prop-matroid-dual` (3).

Conversely, suppose that $(E\setminus C)\setminus I$ is a basis of $E\setminus C$ in $M^*$. By
{prf:ref}`prop-matroid-basis-of-set` (2) there is a base $B'$ of $M$ with
$(E\setminus B')\cap(E\setminus C)=(E\setminus C)\setminus I$. This means that $B'\setminus C=I$. By
{prf:ref}`prop-matroid-dual` (3) the set $B'\cap C$ is a basis of $C$ in $M$. By {prf:ref}`prop-matroid-independent-sets`
there is a base $B$ with $J\subseteq B\subseteq J\cup B'$. Since $J$ is a basis of $C$, we have $B\cap C=J$. Moreover,
$B\setminus C\subseteq B'\setminus C$. By {prf:ref}`prop-matroid-basis-of-set` (3) the set $B\setminus C$ is not a proper subset of
$B'\setminus C$, so $B\setminus C=I$. Therefore $I\cup J=B$ is a base.

(2) If $I$ is contained in a base $I'$ of $M/C$, then $I'\cup J$ is a base of $M$ by (1), so $I\cup J$ is independent. Conversely, let $B$
be a base of $M$ that contains $I\cup J$. Then $B\cap C=J$ because $J$ is a basis of $C$. By (1) the set $B\setminus C$ is a base of
$M/C$, and it contains $I$.

(3) We may assume that $I\cup J$ is independent in $M$, because otherwise neither of the two conditions holds. For $e\in C\setminus J$ the
set $I\cup J\cup\{e\}$ is dependent, because it contains the dependent set $J\cup\{e\}$. For $e\in X\setminus I$ the set
$I\cup J\cup\{e\}$ is independent in $M$ if and only if $I\cup\{e\}$ is independent in $M/C$, by (2). So the conditions are equivalent.
:::

:::{prf:proposition} Rules for deletion and contraction
:label: prop-matroid-deletion-contraction

Let $M$ be a matroid on $E$, and let $X$ and $Y$ be disjoint subsets of $E$.

1. We have $(M\setminus X)^*=M^*/X$ and $(M/X)^*=M^*\setminus X$.
1. We have $(M\setminus X)\setminus Y=M\setminus(X\cup Y)$ and $(M/X)/Y=M/(X\cup Y)$.
1. We have $(M/X)\setminus Y=(M\setminus Y)/X$.
:::

:::{prf:proof}
(1) Since $M^{**}=M$, both equations follow from the definition of the contraction.

(2) The first equation holds because both sides are the restriction of $M$ to $E\setminus(X\cup Y)$. By (1) the dual matroid of $(M/X)/Y$
is $(M^*\setminus X)\setminus Y=M^*\setminus(X\cup Y)$, and this is the dual matroid of $M/(X\cup Y)$.

(3) Let $J$ be a basis of $X$ in $M$. Then $J$ is also a basis of $X$ in $M\setminus Y$. By {prf:ref}`thm-matroid-contraction` a set
$I\subseteq E\setminus(X\cup Y)$ is independent in each of the two matroids if and only if $I\cup J$ is independent in $M$.
:::

:::{prf:definition} Minor
:label: def-matroid-minor

Let $M$ be a matroid on $E$. A matroid $N$ is a *minor* of $M$ if there are disjoint subsets $C$ and $D$ of $E$ such that
$N=(M/C)\setminus D$.
:::

:::{prf:proposition} Order of minors
:label: prop-matroid-minor-order

1. Every matroid is a minor of itself. A minor of a minor of $M$ is a minor of $M$. If $M$ and $N$ are minors of each other, then
   $M=N$.
1. If $N=(M/C)\setminus D$ with disjoint sets $C$ and $D$, then $N^*=(M^*/D)\setminus C$. So the minors of $M^*$ are the dual matroids
   of the minors of $M$.
:::

:::{prf:proof}
(1) We have $M=(M/\emptyset)\setminus\emptyset$. If $N=(M/C)\setminus D$ and $N'=(N/C')\setminus D'$, then
$N'=(M/(C\cup C'))\setminus(D\cup D')$ by {prf:ref}`prop-matroid-deletion-contraction`. If $M$ and $N=(M/C)\setminus D$ are minors
of each other, then they have the same ground set. So $C=D=\emptyset$, and $M=N$.

(2) By {prf:ref}`prop-matroid-deletion-contraction` we have $N^*=(M/C)^*/D=(M^*\setminus C)/D=(M^*/D)\setminus C$. The second part
follows because $M^{**}=M$.
:::

:::{prf:proposition} Minors of finitary matroids
:label: prop-matroid-minors-finitary

Every minor of a finitary matroid is finitary, and every minor of a matroid of finite rank has finite rank.
:::

:::{prf:proof}
For deletions this is contained in {prf:ref}`thm-matroid-restriction`. Let $M$ be a matroid on $E$, let $C\subseteq E$, and let $J$ be
a basis of $C$. If $M$ has finite rank and $I$ is a base of $M/C$, then $I\cup J$ is a base of $M$ by
{prf:ref}`thm-matroid-contraction`, so $I$ is finite. Now suppose that $M$ is finitary, and let $I$ be a subset of $E\setminus C$ all
of whose finite subsets are independent in $M/C$. A finite subset $F$ of $I\cup J$ is contained in $(F\cap I)\cup J$, and this set is
independent in $M$ by {prf:ref}`thm-matroid-contraction`. So all finite subsets of $I\cup J$ are independent in $M$. Therefore
$I\cup J$ is independent in $M$, and $I$ is independent in $M/C$.
:::

The dual matroid of a finitary matroid is not always finitary.

:::{prf:example} Duals of uniform matroids
:label: ex-dual-not-finitary

Let $M$ be the uniform matroid of rank $k$ on a set $E$ ({prf:ref}`ex-uniform-matroid`). The bases of $M^*$ are the complements of the
subsets with $k$ elements. If $E$ has a finite number $n$ of elements, then $M^*$ is the uniform matroid of rank $n-k$ on $E$. If $E$ is
infinite and $k\geq1$, then every finite subset of $E$ is independent in $M^*$, because there are $k$ elements outside of it. But $E$
itself is dependent in $M^*$. So $M^*$ is not finitary.
:::

:::{prf:example} Bond matroid of a finite graph
:label: ex-bond-matroid

Let $G$ be a finite graph with $n$ vertices, $c$ components, and the edge set $E$, and let $M$ be its cycle matroid
({prf:ref}`ex-cycle-matroid`). The dual matroid $M^*$ is called the *bond matroid* of $G$. A set $X\subseteq E$ is independent in
$M^*$ if and only if the graph $G-X$ without the edges in $X$ also has $c$ components. To see this, let $F$ be a spanning forest of $G-X$
whose components have the same vertex sets as the components of $G-X$ ({prf:ref}`thm-spanning-trees`). By the same theorem, the edge
set of $F$ is a base of $M$ if and only if its components have the same vertex sets as the components of $G$, that is, if and only if
$G-X$ has $c$ components. In this case $X$ is disjoint from a base. Conversely, if $X$ is disjoint from a base $B$, then the forest with
the edge set $B$ has $c$ components and is contained in $G-X$, so $G-X$ has $c$ components. By {prf:ref}`thm-forest-number-of-edges`
the bases of $M$ have $n-c$ elements, so the bases of $M^*$ have $|E|-n+c$ elements.
:::

% history

For finite matroids, duality, deletion, and contraction generalise operations for graphs (Section 3 of {cite}`Oxley2003`). Whitney proved that
a finite graph is planar if and only if the dual matroid of its cycle matroid is the cycle matroid of a graph
(Section 2.3 of {cite}`BruhnEtAl2013`).

The dual matroid of a finitary matroid is usually not finitary, and this was the reason why Rado asked in 1966 for a theory of infinite
matroids with duality (Introduction of {cite}`BruhnEtAl2013`). The definition on the page about
[matroids](#sec-matroids) answers his question. The proofs of
{prf:ref}`thm-matroid-dual` and {prf:ref}`thm-matroid-contraction` follow the paper of Bruhn, Diestel, Kriesell, Pendavingh, and Wollan
(Section 3 of {cite}`BruhnEtAl2013`). In their paper duality is proved first, and the restriction of a matroid is treated with it. On
the page about [matroids](#sec-matroids) the restriction is treated without duality.

% formalisation-note

Peter Nelson formalised the results of this page in Mathlib. They are in the files `Dual.lean`, `Minor/Delete.lean`,
`Minor/Contract.lean`, and `Minor/Order.lean` of the folder `Mathlib/Combinatorics/Matroid`. Deletion and contraction
are defined there for all sets, also for sets that are not contained in the ground set.
