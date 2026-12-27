(sec-matroids)=
# Matroids

A matroid is a set together with a family of subsets, its independent sets, that behaves like the family of the linearly independent
subsets of a vector space. The maximal independent sets are the bases of the matroid. Matroids arise from vectors, where independence is
linear independence, and from graphs, where a set of edges is independent if it contains no cycle. This page contains the definition with
bases, the description by independent sets, and the restriction of a matroid to a subset. The set on which a matroid is given may be
infinite.

This page contains the following statements.

* {prf:ref}`def-matroid`: matroids, their bases, and their independent sets.
* {prf:ref}`lem-matroid-base-differences`: the size of the bases.
* {prf:ref}`prop-matroid-independent-sets`: independent sets and bases.
* {prf:ref}`thm-matroid-independence-axioms`: the axioms for independent sets.
* {prf:ref}`def-matroid-finite-rank`: finite matroids, matroids of finite rank, and finitary matroids.
* {prf:ref}`prop-matroid-finite-rank-finitary`: matroids of finite rank are finitary.
* {prf:ref}`def-matroid-basis-of-set`: bases of a subset.
* {prf:ref}`prop-matroid-basis-of-set`: the existence of bases of a subset, and their traces on smaller sets.
* {prf:ref}`thm-matroid-restriction`: the restriction of a matroid to a subset.
* {prf:ref}`def-matroid-restriction`: the restriction of a matroid.
* {prf:ref}`cor-matroid-augmentation`: the size of the bases of a subset, and the augmentation of independent sets.
* {prf:ref}`thm-matroid-finitary-axioms`: the axioms for finitary matroids.
* {prf:ref}`cor-matroid-finite-axioms`: the axioms for matroids on finite sets.
* {prf:ref}`prop-matroid-one-base`: matroids with only one base.
* {prf:ref}`ex-vector-matroid`: matroids of vectors.
* {prf:ref}`ex-cycle-matroid`: the cycle matroid of a graph.
* {prf:ref}`ex-uniform-matroid`: uniform matroids.

On this page and on the other pages about matroids, the *size* $|X|$ of a set $X$ is the number of its elements if $X$ is finite, and
$|X|=\infty$ if $X$ is infinite. So sizes are elements of $\mathbb N\cup\{\infty\}$, with the usual order and addition. Two infinite sets
have the same size in this sense, even if there is no bijection between them.

(sec-matroid-bases)=
## Bases, independent sets, and rank

:::{prf:definition} Matroid, base, independent set
:label: def-matroid

Let $E$ be a set and let $\mathcal B$ be a nonempty set of subsets of $E$. A subset of $E$ is called *independent* if it is contained
in a member of $\mathcal B$. We say that $\mathcal B$ is the set of bases of a *matroid* $M$ on $E$ if it has the following two
properties.

1. (Exchange property) If $B_1,B_2\in\mathcal B$ and $x\in B_1\setminus B_2$, then there is an element $y\in B_2\setminus B_1$ such
   that $(B_1\setminus\{x\})\cup\{y\}\in\mathcal B$.
1. (Maximality property) If $I$ is an independent set and $I\subseteq X\subseteq E$, then the set of all independent sets $J$ with
   $I\subseteq J\subseteq X$ has a maximal element with respect to inclusion.

The members of $\mathcal B$ are the *bases* of $M$, and $E$ is the *ground set* of $M$. A subset of $E$ that is not independent
is called *dependent*.
:::

If $E$ is finite, the maximality property holds for every $\mathcal B$. So on a finite set a matroid is given by a nonempty set of subsets
with the exchange property. A matroid is determined by its ground set and its bases.

:::{prf:lemma} Differences of bases
:label: lem-matroid-base-differences

Let $\mathcal B$ be a set of subsets of a set $E$ that has the exchange property, and let $B_1,B_2\in\mathcal B$.

1. If $B_1\subseteq B_2$, then $B_1=B_2$.
1. We have $|B_1\setminus B_2|=|B_2\setminus B_1|$.
1. We have $|B_1|=|B_2|$.

In particular, all bases of a matroid have the same size.
:::

:::{prf:proof}
(1) Suppose that there is an element $x\in B_2\setminus B_1$. By the exchange property for $B_2$ and $B_1$ there is an element of
$B_1\setminus B_2$. So $B_1$ is not contained in $B_2$.

(2) We show by induction on $n$ that $|B_1\setminus B_2|=n$ implies $|B_2\setminus B_1|=n$ for all $B_1,B_2\in\mathcal B$. For $n=0$ this
is (1). Let $n\geq1$ and choose $x\in B_1\setminus B_2$. By the exchange property there is an element $y\in B_2\setminus B_1$ such that
$B=(B_1\setminus\{x\})\cup\{y\}$ is in $\mathcal B$. Then $B\setminus B_2=(B_1\setminus B_2)\setminus\{x\}$ has $n-1$ elements, so
$B_2\setminus B$ has $n-1$ elements by induction. Since $x\notin B_2$, we have $B_2\setminus B=(B_2\setminus B_1)\setminus\{y\}$. So
$|B_2\setminus B_1|=n$. This proves (2) if one of the two differences is finite, and otherwise both sizes are $\infty$.

(3) We add $|B_1\cap B_2|$ to both sides of the equation in (2).
:::

:::{prf:proposition} Independent sets and bases
:label: prop-matroid-independent-sets

Let $M$ be a matroid on $E$.

1. The empty set is independent, and every subset of an independent set is independent.
1. Every independent set is contained in a base, and the bases are the maximal independent sets.
1. Let $I$ be an independent set that is not a base, and let $B$ be a base. Then there is an element $x\in B\setminus I$ such that
   $I\cup\{x\}$ is independent.
1. Let $I$ be an independent set and let $B$ be a base. Then there is a base $B'$ with $I\subseteq B'\subseteq I\cup B$.
1. Let $B$ be a base, let $e\in B$ and $f\in E\setminus B$, and let $B'=(B\setminus\{e\})\cup\{f\}$. If $B'$ is independent, then $B'$
   is a base.
:::

:::{prf:proof}
(1) This follows from the definition, because there is at least one base.

(2) The first part is the definition. So a maximal independent set is a base. Conversely, if a base $B$ is contained in an independent set
$J$, then $J$ is contained in a base $B'$, and $B=B'$ by {prf:ref}`lem-matroid-base-differences`. So $B=J$, and $B$ is maximal.

(3) Let $B'$ be a base that contains $I$. Since $I\neq B'$, there is an element $x\in B'\setminus I$. The set $I\cup\{x\}$ is independent,
so we are done if $x\in B$. If $x\notin B$, then by the exchange property there is an element $y\in B\setminus B'$ such that
$(B'\setminus\{x\})\cup\{y\}$ is a base. This base contains $I\cup\{y\}$, and $y\notin I$ because $y\notin B'$.

(4) By the maximality property there is a set $B'$ that is maximal among the independent sets between $I$ and $I\cup B$. If $B'$ were not
a base, then by (3) there would be an element $x\in B\setminus B'$ such that $B'\cup\{x\}$ is independent. This contradicts the maximality
of $B'$.

(5) Let $B''$ be a base that contains $B'$. Then $B\setminus B''\subseteq\{e\}$, and $f\in B''\setminus B$. By
{prf:ref}`lem-matroid-base-differences` both differences have exactly one element, so $B''=B'$.
:::

Matroids can also be defined by their independent sets. The following theorem contains the axioms.

:::{prf:theorem} Independence axioms
:label: thm-matroid-independence-axioms

Let $\mathcal I$ be a set of subsets of a set $E$. There is a matroid on $E$ whose independent sets are the members of $\mathcal I$ if and
only if the following conditions hold.

1. We have $\emptyset\in\mathcal I$.
1. Every subset of a member of $\mathcal I$ is in $\mathcal I$.
1. If $I\in\mathcal I$ is not a maximal member of $\mathcal I$ and $J$ is a maximal member of $\mathcal I$, then there is an element
   $x\in J\setminus I$ such that $I\cup\{x\}\in\mathcal I$.
1. If $I\in\mathcal I$ and $I\subseteq X\subseteq E$, then the set of all $J\in\mathcal I$ with $I\subseteq J\subseteq X$ has a maximal
   element.

In this case there is only one such matroid, and its bases are the maximal members of $\mathcal I$.
:::

:::{prf:proof}
Suppose that $\mathcal I$ is the set of independent sets of a matroid $M$. By {prf:ref}`prop-matroid-independent-sets` the bases of
$M$ are the maximal members of $\mathcal I$. So there is only one such matroid. The first three conditions hold by the same proposition,
and the fourth one is the maximality property.

Conversely, suppose that the four conditions hold, and let $\mathcal B$ be the set of the maximal members of $\mathcal I$. By the fourth
condition with $X=E$, every member of $\mathcal I$ is contained in a member of $\mathcal B$. So $\mathcal B$ is not empty by the first
condition, and by the second condition the members of $\mathcal I$ are exactly the sets that are contained in a member of $\mathcal B$.
The maximality property is then the fourth condition. To prove the exchange property, let $B_1,B_2\in\mathcal B$ and
$x\in B_1\setminus B_2$. The set $I=B_1\setminus\{x\}$ is in $\mathcal I$ and is not maximal. So there is an element $y\in B_2\setminus I$
with $I\cup\{y\}\in\mathcal I$. Since $x\notin B_2$, we have $y\neq x$, so $y\in B_2\setminus B_1$. It remains to show that $B=I\cup\{y\}$
is a maximal member of $\mathcal I$. If it is not, then by the third condition for $B$ and $B_1$ there is an element $z\in B_1\setminus B$
with $B\cup\{z\}\in\mathcal I$. The only element of $B_1\setminus B$ is $x$, so $B_1\cup\{y\}\in\mathcal I$. This contradicts the
maximality of $B_1$.
:::

:::{prf:definition} Finite matroid, finite rank, finitary matroid
:label: def-matroid-finite-rank

A matroid $M$ on $E$ is *finite* if $E$ is finite. It has *finite rank* if its bases are finite, and then the number of elements
of a base is the *rank* of $M$. It is *finitary* if a subset of $E$ is independent whenever all its finite subsets are
independent.
:::

By {prf:ref}`lem-matroid-base-differences`, a matroid has finite rank as soon as one of its bases is finite, and the rank does not depend
on the base.

:::{prf:proposition} Finite rank and finitary matroids
:label: prop-matroid-finite-rank-finitary

A finite matroid has finite rank. Let $M$ be a matroid of finite rank $r$. Then every independent set of $M$ has at most $r$ elements, and
$M$ is finitary.
:::

:::{prf:proof}
The first part is clear, and an independent set has at most $r$ elements because it is contained in a base. Let $X$ be a subset of the
ground set such that all finite subsets of $X$ are independent. Then every finite subset of $X$ has at most $r$ elements. So $X$ itself is
finite, and therefore it is independent.
:::

(sec-matroid-restriction)=
## Bases of subsets and restriction

:::{prf:definition} Basis of a subset
:label: def-matroid-basis-of-set

Let $M$ be a matroid on $E$ and let $X\subseteq E$. A *basis of $X$* in $M$ is a maximal element of the set of all independent sets
that are contained in $X$.
:::

The bases of $E$ in this sense are the bases of $M$ by {prf:ref}`prop-matroid-independent-sets`. An independent set $I\subseteq X$
is a basis of $X$ if and only if $I\cup\{x\}$ is dependent for every $x\in X\setminus I$. An independent set is a basis of itself, and it
is the only one.

:::{prf:proposition} Bases of a subset
:label: prop-matroid-basis-of-set

Let $M$ be a matroid on $E$, and let $X\subseteq Y\subseteq E$.

1. Every independent set that is contained in $X$ is contained in a basis of $X$. In particular, $X$ has a basis.
1. If $I$ is a basis of $X$, then there is a basis $J$ of $Y$ with $J\cap X=I$. In particular, there is a base $B$ of $M$ with
   $B\cap X=I$.
1. Let $B$ be a base of $M$. The set $B\cap X$ is a basis of $X$ if and only if there is no base $B'$ of $M$ such that $B'\setminus X$
   is a proper subset of $B\setminus X$.
:::

:::{prf:proof}
(1) This is the maximality property. The second part is the case of the empty set, which is independent.

(2) By (1) there is a basis $J$ of $Y$ that contains $I$. The set $J\cap X$ is independent and contains $I$, so $J\cap X=I$ because $I$ is
maximal. The second part is the case $Y=E$.

(3) Suppose that $B\cap X$ is not a basis of $X$. Then there is an element $e\in X\setminus B$ such that $(B\cap X)\cup\{e\}$ is
independent. By {prf:ref}`prop-matroid-independent-sets` there is a base $B'$ with
$(B\cap X)\cup\{e\}\subseteq B'\subseteq B\cup\{e\}$. So $B'\setminus X\subseteq B\setminus X$. If these two sets were equal, then
$B'=B\cup\{e\}$, which is impossible by {prf:ref}`lem-matroid-base-differences`. So $B'\setminus X$ is a proper subset of $B\setminus X$.

Conversely, suppose that $B'$ is a base such that $B'\setminus X$ is a proper subset of $B\setminus X$, and choose an element $f$ of
$B\setminus X$ that is not in $B'$. The set $B\setminus\{f\}$ is independent, and it is not a base. By
{prf:ref}`prop-matroid-independent-sets` there is an element $x\in B'\setminus(B\setminus\{f\})$ such that
$(B\setminus\{f\})\cup\{x\}$ is independent. Since $f\notin B'$, we have $x\neq f$, so $x\notin B$. Since $B'\setminus X\subseteq B$, it
follows that $x\in X$. The set $(B\cap X)\cup\{x\}$ is contained in $(B\setminus\{f\})\cup\{x\}$ because $f\notin X$. So it is
independent, and $B\cap X$ is not a basis of $X$.
:::

:::{prf:theorem} Restriction of a matroid
:label: thm-matroid-restriction

Let $M$ be a matroid on $E$ and let $X\subseteq E$. There is exactly one matroid on $X$ whose independent sets are the independent sets of
$M$ that are contained in $X$. Its bases are the bases of $X$ in $M$. If $M$ is finitary or has finite rank, then this matroid has the
same property.
:::

:::{prf:proof}
We apply {prf:ref}`thm-matroid-independence-axioms` to the set of the independent sets of $M$ that are contained in $X$. Its maximal
members are the bases of $X$. The first two conditions hold by {prf:ref}`prop-matroid-independent-sets`, and the fourth one is a
special case of the maximality property of $M$. To prove the third condition, let $I\subseteq X$ be an independent set that is not a basis
of $X$, and let $J$ be a basis of $X$. By {prf:ref}`prop-matroid-basis-of-set` (2) there is a base $B$ of $M$ with $B\cap X=J$, and
by {prf:ref}`prop-matroid-independent-sets` there is a base $B_1$ with $I\subseteq B_1\subseteq I\cup B$. Then
$B_1\setminus X\subseteq B\setminus X$. We use {prf:ref}`prop-matroid-basis-of-set` (3) twice. Since $B\cap X$ is a basis of $X$,
the set $B_1\setminus X$ is not a proper subset of $B\setminus X$, so $B_1\setminus X=B\setminus X$. Then there is no base $B'$ such that
$B'\setminus X$ is a proper subset of $B_1\setminus X$, so $B_1\cap X$ is a basis of $X$. We have $I\subseteq B_1\cap X\subseteq I\cup J$,
and $I\neq B_1\cap X$ because $I$ is not a basis of $X$. So there is an element $x\in(B_1\cap X)\setminus I$. It is in $J\setminus I$, and
$I\cup\{x\}$ is independent because it is contained in $B_1$.

If $M$ is finitary, then the matroid on $X$ is finitary by definition. If $M$ has finite rank, then the bases of $X$ are finite by
{prf:ref}`prop-matroid-finite-rank-finitary`.
:::

:::{prf:definition} Restriction
:label: def-matroid-restriction

Let $M$ be a matroid on $E$ and let $X\subseteq E$. The matroid on $X$ of {prf:ref}`thm-matroid-restriction` is called the
*restriction* of $M$ to $X$ and is denoted by $M|X$.
:::

If $Y\subseteq X\subseteq E$, then $(M|X)|Y=M|Y$, and the bases of $Y$ in $M|X$ are the bases of $Y$ in $M$.

:::{prf:corollary} Size of bases and augmentation
:label: cor-matroid-augmentation

Let $M$ be a matroid on $E$.

1. If $I$ and $J$ are bases of the same subset of $E$, then $|I\setminus J|=|J\setminus I|$ and $|I|=|J|$.
1. If $I$ and $J$ are independent sets with $|I|<|J|$, then there is an element $x\in J\setminus I$ such that $I\cup\{x\}$ is
   independent.
:::

:::{prf:proof}
(1) Let $X$ be the subset. By {prf:ref}`thm-matroid-restriction` the sets $I$ and $J$ are bases of a matroid on $X$, and we can apply
{prf:ref}`lem-matroid-base-differences`.

(2) By {prf:ref}`prop-matroid-basis-of-set` the set $J$ is contained in a basis $J'$ of $I\cup J$, and $|I|<|J|\leq|J'|$. So $I$ is
not a basis of $I\cup J$ by (1). Therefore there is an element $x\in(I\cup J)\setminus I$ such that $I\cup\{x\}$ is independent, and
$x\in J\setminus I$.
:::

(sec-matroid-finitary-axioms)=
## Axioms for finitary and finite matroids

For finitary matroids it is enough to know the augmentation of finite independent sets.

:::{prf:theorem} Axioms for finitary matroids
:label: thm-matroid-finitary-axioms

Let $\mathcal I$ be a set of subsets of a set $E$. There is a finitary matroid on $E$ whose independent sets are the members of
$\mathcal I$ if and only if the following conditions hold.

1. We have $\emptyset\in\mathcal I$.
1. Every subset of a member of $\mathcal I$ is in $\mathcal I$.
1. If $I$ and $J$ are finite members of $\mathcal I$ and $|I|<|J|$, then there is an element $x\in J\setminus I$ such that
   $I\cup\{x\}\in\mathcal I$.
1. If all finite subsets of a set $X\subseteq E$ are in $\mathcal I$, then $X\in\mathcal I$.
:::

:::{prf:proof}
The conditions are necessary by {prf:ref}`prop-matroid-independent-sets`, {prf:ref}`cor-matroid-augmentation`, and the
definition of finitary matroids. Conversely, suppose that they hold. By the fourth condition it is enough to show that $\mathcal I$
satisfies the third and the fourth condition of {prf:ref}`thm-matroid-independence-axioms`.

Let $I\in\mathcal I$ and $I\subseteq X\subseteq E$, and let $\mathcal F$ be the set of all $J\in\mathcal I$ with
$I\subseteq J\subseteq X$. Let $\mathcal C$ be a nonempty chain in $\mathcal F$. Every finite subset of $\bigcup\mathcal C$ is contained
in a member of $\mathcal C$, so it is in $\mathcal I$. Therefore $\bigcup\mathcal C\in\mathcal I$, and $\bigcup\mathcal C\in\mathcal F$.
By Zorn's lemma ({prf:ref}`thm-zorn-lemma`) the set $\mathcal F$ has a maximal element.

Now let $I\in\mathcal I$ be a member that is not maximal, let $B$ be a maximal member of $\mathcal I$, and suppose that
$I\cup\{x\}\notin\mathcal I$ for all $x\in B\setminus I$. Since $I$ is not maximal, there is an element $e\in E\setminus I$ with
$I\cup\{e\}\in\mathcal I$, and $e\notin B$ by our assumption. Since $B$ is maximal, $B\cup\{e\}\notin\mathcal I$. By the fourth and the
second condition there is a finite set $B_0\subseteq B$ with $B_0\cup\{e\}\notin\mathcal I$. In the same way there is for every
$x\in B_0\setminus I$ a finite set $I_x\subseteq I$ with $I_x\cup\{x\}\notin\mathcal I$. Let

$$
I_0=(B_0\cap I)\cup\bigcup_{x\in B_0\setminus I}I_x.
$$

This is a finite subset of $I$, so $I_0\in\mathcal I$. It is a maximal member of $\mathcal I$ among the subsets of $I_0\cup B_0$, because
every $x\in B_0\setminus I_0$ is in $B_0\setminus I$ and $I_x\subseteq I_0$. Let $B_1$ be a maximal set with $B_1\in\mathcal I$ and
$B_0\subseteq B_1\subseteq I_0\cup B_0$. By the third condition two maximal members of $\mathcal I$ among the subsets of the finite set
$I_0\cup B_0$ have the same number of elements, so $|B_1|=|I_0|$. The set $I_0\cup\{e\}$ is in $\mathcal I$ because it is contained in
$I\cup\{e\}$, and it has $|B_1|+1$ elements. By the third condition there is an element $y\in(I_0\cup\{e\})\setminus B_1$ with
$B_1\cup\{y\}\in\mathcal I$. Since $B_0\cup\{e\}\notin\mathcal I$, we have $y\neq e$. So $y\in I_0$, and this contradicts the maximality
of $B_1$.
:::

:::{prf:corollary} Axioms for matroids on finite sets
:label: cor-matroid-finite-axioms

Let $E$ be a set.

1. Suppose that $E$ is finite. A set $\mathcal I$ of subsets of $E$ is the set of independent sets of a matroid on $E$ if and only if
   $\emptyset\in\mathcal I$, every subset of a member of $\mathcal I$ is in $\mathcal I$, and for all $I,J\in\mathcal I$ with $|I|<|J|$
   there is an element $x\in J\setminus I$ with $I\cup\{x\}\in\mathcal I$.
1. A set $\mathcal B$ of subsets of $E$ that has the exchange property and a finite member is the set of bases of a matroid of finite
   rank on $E$. In particular, if $E$ is finite, then the nonempty sets of subsets of $E$ with the exchange property are exactly the sets
   of bases of the matroids on $E$.
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-matroid-finitary-axioms`. The fourth condition there holds automatically because $E$ is finite, and every
matroid on $E$ is finitary by {prf:ref}`prop-matroid-finite-rank-finitary`.

(2) By {prf:ref}`lem-matroid-base-differences` all members of $\mathcal B$ have the same finite number $r$ of elements. So the subsets of
the members of $\mathcal B$ have at most $r$ elements. If $I$ is such a subset and $I\subseteq X\subseteq E$, then a subset $J$ of a
member of $\mathcal B$ with $I\subseteq J\subseteq X$ and the largest possible number of elements is maximal. So the maximality property
holds.
:::

(sec-matroid-examples)=
## Examples

:::{prf:proposition} Matroids with one base
:label: prop-matroid-one-base

Let $B$ be a subset of a set $E$. There is a matroid on $E$ whose only base is $B$. Its independent sets are the subsets of $B$.
:::

:::{prf:proof}
The set $\{B\}$ has the exchange property, because $B\setminus B=\emptyset$. The independent sets are the subsets of $B$. If
$I\subseteq B$ and $I\subseteq X\subseteq E$, then $B\cap X$ is the largest independent set between $I$ and $X$. So the maximality
property holds.
:::

For $B=E$ all subsets of $E$ are independent, and the matroid is called *free*. For $B=\emptyset$ only the empty set is independent.

:::{prf:example} Matroids of vectors
:label: ex-vector-matroid

Let $(v_e)_{e\in E}$ be a family of vectors in a vector space $V$. Let us call a set $I\subseteq E$ independent if the family
$(v_e)_{e\in I}$ is linearly independent. These are the independent sets of a finitary matroid on $E$. The first two conditions of
{prf:ref}`thm-matroid-finitary-axioms` are clear, and the fourth one holds because every linear relation contains only finitely many
vectors. For the third condition let $I$ and $J$ be finite independent sets with $|I|<|J|$. The subspace that is spanned by the $v_e$ with
$e\in I$ has the dimension $|I|$, so it does not contain all $v_e$ with $e\in J$. If $v_x$ with $x\in J$ is not in this subspace, then
$x\notin I$ and $I\cup\{x\}$ is independent. The bases of this matroid are the sets $B$ such that $(v_e)_{e\in B}$ is a basis of the
subspace that is spanned by all vectors of the family.
:::

:::{prf:example} Cycle matroid of a graph
:label: ex-cycle-matroid

Let $G$ be a graph with the vertex set $V$ and the edge set $E$. Let us call a set $I\subseteq E$ independent if the graph $(V,I)$ is a
forest. These are the independent sets of a finitary matroid on $E$, which is called the *cycle matroid* of $G$. The first two
conditions of {prf:ref}`thm-matroid-finitary-axioms` are clear, and the fourth one holds because every cycle has only finitely many
edges. For the third condition let $I$ and $J$ be finite independent sets with $|I|<|J|$. We may replace $V$ by the finite set of the $n$
vertices that belong to edges in $I\cup J$. By {prf:ref}`thm-forest-number-of-edges` the forest $(V,I)$ has $n-|I|$ components, and the
forest $(V,J)$ has fewer components, namely $n-|J|$. So there is an edge $x\in J$ that joins two different components of $(V,I)$, because
otherwise every component of $(V,J)$ would be contained in a component of $(V,I)$. Then $x\notin I$, and $x$ is a bridge of
$(V,I\cup\{x\})$. By {prf:ref}`prop-bridge` no cycle contains $x$, so $I\cup\{x\}$ is independent. If $G$ is connected, then the
bases of the cycle matroid are the edge sets of the spanning trees of $G$ by {prf:ref}`thm-spanning-trees`.
:::

:::{prf:example} Uniform matroids
:label: ex-uniform-matroid

Let $E$ be a set, and let $k\in\mathbb N$ with $k\leq|E|$. The subsets of $E$ with exactly $k$ elements have the exchange property, so
they are the bases of a matroid of finite rank by {prf:ref}`cor-matroid-finite-axioms`. Its independent sets are the subsets of $E$
with at most $k$ elements. This matroid is called the *uniform matroid* of rank $k$ on $E$.
:::

% history

Whitney introduced matroids in 1935 in a paper on the abstract properties of linear dependence, for finite sets. His first
examples are the linearly independent sets of columns of a matrix and the sets of edges of a graph that contain no circuit (§1, p.
509 of {cite}`Whitney1935`). He defined a matroid by the ranks of the subsets, and he proved that independent sets, bases, and
circuits lead to equivalent definitions (§§2–8, pp. 510–517 of {cite}`Whitney1935`). The axioms for independent sets are the ones
that are given in {prf:ref}`cor-matroid-finite-axioms` (Section 2 of {cite}`Oxley2003`).

For infinite sets, matroids were traditionally taken to be finitary. Then all minimal dependent sets are finite, and therefore the duality
of finite matroids is lost. In 1966 Rado asked for a theory of infinite matroids with duality (Introduction of {cite}`BruhnEtAl2013`). Higgs
proposed one in 1969, whose objects he called B-matroids. Oxley found axioms for them, and he showed that they must be the objects of
every theory of infinite matroids that has duality and minors (Introduction of {cite}`BruhnEtAl2013`). Bruhn, Diestel, Kriesell, Pendavingh,
and Wollan gave five equivalent systems of axioms, for independent sets, bases, closure, circuits, and rank {cite:p}`BruhnEtAl2013`. The
definition of this page and {prf:ref}`thm-matroid-independence-axioms` are taken from their paper.

% formalisation-note

Peter Nelson formalised the results of this page in Mathlib. They are in the folder `Mathlib/Combinatorics/Matroid`, in the files
`Basic.lean`, `IndepAxioms.lean`, `Constructions.lean`, and `Minor/Restrict.lean`. The ground set of a matroid
is there a subset of a type, and the independent sets are part of the structure, together with the proof that they are the subsets of the
bases.
