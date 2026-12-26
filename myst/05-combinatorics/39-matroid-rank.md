(sec-matroid-rank)=
# The rank function of a matroid

The rank of a subset of a matroid is the size of its bases. It generalises the dimension of the subspace that is spanned by a set of
vectors. This page contains the main properties of the rank function, in particular its submodularity, the rank function of the dual
matroid, and a rank function for finitary matroids whose values are cardinals. The conventions are those of the page about
[matroids](#sec-matroids). So
the size $|X|$ of a set is an element of $\mathbb N\cup\{\infty\}$, except in {prf:ref}`thm-matroid-cardinal-rank` and
{prf:ref}`rem-matroid-base-cardinality`.

This page contains the following statements.

* {prf:ref}`def-matroid-rank`: the rank function.
* {prf:ref}`prop-matroid-rank-basic`: the first properties of the rank function.
* {prf:ref}`thm-matroid-rank-submodular`: the rank function is submodular.
* {prf:ref}`prop-matroid-rank-independence`: independent sets, closures, and spanning sets in terms of ranks.
* {prf:ref}`thm-matroid-dual-rank`: the rank function of the dual matroid.
* {prf:ref}`rem-matroid-rank-minors`: ranks in minors.
* {prf:ref}`ex-matroid-rank`: ranks in matroids of vectors and in cycle matroids.
* {prf:ref}`thm-matroid-cardinal-rank`: the cardinalities of the bases of finitary matroids.
* {prf:ref}`rem-matroid-base-cardinality`: the cardinalities of bases in general.

:::{prf:definition} Rank function
:label: def-matroid-rank

Let $M$ be a matroid on $E$ and let $X\subseteq E$. The *rank* $r(X)\in\mathbb N\cup\{\infty\}$ of $X$ is the size $|I|$ of a basis
$I$ of $X$. By {prf:ref}`cor-matroid-augmentation` it does not depend on the choice of the basis. The *rank* of $M$ is
$r(M)=r(E)$, the size of the bases of $M$.
:::

If there are several matroids, we write $r_M(X)$. A matroid has finite rank in the sense of {prf:ref}`def-matroid-finite-rank` if
and only if $r(M)<\infty$.

:::{prf:proposition} First properties of the rank
:label: prop-matroid-rank-basic

Let $M$ be a matroid on $E$, let $X\subseteq Y\subseteq E$, and let $e\in E$.

1. If $I$ is an independent subset of $X$, then $|I|\leq r(X)$. So $r(X)$ is the largest size of an independent subset of $X$.
1. We have $r(X)\leq|X|$ and $r(X)\leq r(Y)$.
1. We have $r(\operatorname{cl}(X))=r(X)$.
1. If $e\in\operatorname{cl}(X)$, then $r(X\cup\{e\})=r(X)$. If $e\notin\operatorname{cl}(X)$, then $r(X\cup\{e\})=r(X)+1$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-matroid-basis-of-set` the set $I$ is contained in a basis of $X$. (2) This follows from (1), applied to a
basis of $X$. (3) By {prf:ref}`prop-matroid-closure-basis` a basis of $X$ is also a basis of $\operatorname{cl}(X)$.

(4) Let $I$ be a basis of $X$. If $e\in\operatorname{cl}(X)$, then $X\subseteq X\cup\{e\}\subseteq\operatorname{cl}(X)$, and the three
ranks are equal by (2) and (3). If $e\notin\operatorname{cl}(X)$, then $e\notin X$ and $I\cup\{e\}$ is independent. Since $I$ is a basis
of $X$, the set $I\cup\{e\}$ is a basis of $X\cup\{e\}$, and it has the size $|I|+1$.
:::

:::{prf:theorem} Submodularity of the rank
:label: thm-matroid-rank-submodular

Let $M$ be a matroid on $E$. For all $X,Y\subseteq E$ we have

$$
r(X\cap Y)+r(X\cup Y)\leq r(X)+r(Y).
$$
:::

:::{prf:proof}
Let $I$ be a basis of $X\cap Y$. By {prf:ref}`prop-matroid-basis-of-set` there are a basis $I_X$ of $X$ and a basis $I_Y$ of $Y$
that contain $I$. By {prf:ref}`prop-matroid-closure-basis` we have
$X\cup Y\subseteq\operatorname{cl}(I_X)\cup\operatorname{cl}(I_Y)\subseteq\operatorname{cl}(I_X\cup I_Y)$. So
{prf:ref}`prop-matroid-rank-basic` gives

$$
r(X\cup Y)\leq r(\operatorname{cl}(I_X\cup I_Y))=r(I_X\cup I_Y)\leq|I_X\cup I_Y|.
$$

Moreover, $r(X\cap Y)=|I|\leq|I_X\cap I_Y|$. Therefore

$$
r(X\cap Y)+r(X\cup Y)\leq|I_X\cap I_Y|+|I_X\cup I_Y|=|I_X|+|I_Y|=r(X)+r(Y).
$$
:::

:::{prf:proposition} Independence, closure, and rank
:label: prop-matroid-rank-independence

Let $M$ be a matroid on $E$ and let $X\subseteq Y\subseteq E$.

1. If $X$ is finite, then $X$ is independent if and only if $r(X)=|X|$.
1. If $r(X)=r(Y)<\infty$, then $\operatorname{cl}(X)=\operatorname{cl}(Y)$.
1. If $M$ has finite rank, then $X$ is spanning if and only if $r(X)=r(M)$.
1. If $Z\subseteq E$ and the ranks $r(X)$ and $r(Z)$ are finite, then $r(X\cup Z)$ is finite.
:::

:::{prf:proof}
(1) An independent set is a basis of itself. Conversely, if $I$ is a basis of $X$ and $|I|=|X|$, then $I=X$ because $X$ is finite.

(2) By {prf:ref}`prop-matroid-basis-of-set` there are a basis $I$ of $X$ and a basis $J$ of $Y$ with $I\subseteq J$. Since
$|I|=|J|$ is finite, we have $I=J$. So $\operatorname{cl}(X)=\operatorname{cl}(I)=\operatorname{cl}(Y)$ by
{prf:ref}`prop-matroid-closure-basis`.

(3) If $\operatorname{cl}(X)=E$, then $r(X)=r(E)$ by {prf:ref}`prop-matroid-rank-basic`. The converse is (2) for $Y=E$.

(4) This follows from {prf:ref}`thm-matroid-rank-submodular`.
:::

In (2) and (3) the ranks have to be finite. For example, if all subsets of an infinite set $E$ are independent, then a subset
$X=E\setminus\{e\}$ has the same rank $\infty$ as $E$, but it is not spanning.

:::{prf:theorem} Rank function of the dual matroid
:label: thm-matroid-dual-rank

Let $M$ be a matroid on $E$, and let $r^*$ be the rank function of the dual matroid $M^*$. For all $X\subseteq E$ we have

$$
r^*(X)+r(M)=r(E\setminus X)+|X|.
$$

In particular, $r(M)+r(M^*)=|E|$.
:::

:::{prf:proof}
Let $I$ be a basis of $X$ in $M^*$. By {prf:ref}`prop-matroid-basis-of-set` there is a base $E\setminus B$ of $M^*$ with
$(E\setminus B)\cap X=I$, where $B$ is a base of $M$. So $I=X\setminus B$. By {prf:ref}`prop-matroid-dual` (3) the set
$B\cap(E\setminus X)=B\setminus X$ is a basis of $E\setminus X$ in $M$. Therefore

$$
r^*(X)+r(M)=|X\setminus B|+|B|=|X\setminus B|+|X\cap B|+|B\setminus X|=|X|+r(E\setminus X).
$$

The second part is the case $X=E$, because $r(\emptyset)=0$.
:::

If $r(M)$ is finite, this is a formula for $r^*(X)$. If $r(M)=\infty$, both sides are $\infty$ for every $X$, and the equation contains no
information on $r^*(X)$.

:::{prf:remark} Ranks in minors
:label: rem-matroid-rank-minors

Let $M$ be a matroid on $E$, let $C\subseteq E$, and let $X\subseteq E\setminus C$. The bases of $X$ in $M\setminus C$ are the bases of
$X$ in $M$, so $r_{M\setminus C}(X)=r_M(X)$. If $J$ is a basis of $C$ in $M$ and $I$ is a basis of $X$ in $M/C$, then $I\cup J$ is a basis
of $X\cup C$ in $M$ by {prf:ref}`thm-matroid-contraction`. So

$$
r_{M/C}(X)+r_M(C)=r_M(X\cup C).
$$
:::

:::{prf:example} Vectors and graphs
:label: ex-matroid-rank

Let $M$ be the matroid of a family $(v_e)_{e\in E}$ of vectors ({prf:ref}`ex-vector-matroid`). If $r(X)$ is finite, it is the dimension
of the subspace that is spanned by the vectors $v_e$ with $e\in X$.

Let $M$ be the cycle matroid of a finite graph with the vertex set $V$ ({prf:ref}`ex-cycle-matroid`), and let $X$ be a set of edges. A
basis of $X$ is the edge set of a maximal forest in $(V,X)$. If $c(X)$ is the number of components of the graph $(V,X)$, then
$r(X)=|V|-c(X)$ by {prf:ref}`thm-spanning-trees` and {prf:ref}`thm-forest-number-of-edges`. By {prf:ref}`thm-matroid-dual-rank` the rank
of $X$ in the bond matroid is $|X|-c(E\setminus X)+c(E)$.
:::

For finitary matroids there is a finer notion of rank, in which infinite sets of different cardinalities are distinguished.

:::{prf:theorem} Cardinal rank of finitary matroids
:label: thm-matroid-cardinal-rank

Let $M$ be a finitary matroid on $E$. If $I$ and $J$ are bases of the same subset of $E$, then there is a bijection from $I$ to $J$. For
$X\subseteq E$ let $\varrho(X)$ be the cardinality of the bases of $X$. Then

$$
\varrho(X\cap Y)+\varrho(X\cup Y)\leq\varrho(X)+\varrho(Y)
$$

for all $X,Y\subseteq E$.
:::

:::{prf:proof}
Let $I$ and $J$ be bases of a set $X$. If one of the sets $I\setminus J$ and $J\setminus I$ is finite, then they have the same number of
elements by {prf:ref}`cor-matroid-augmentation`. Suppose that both sets are infinite. For every $a\in J\setminus I$ the set
$I\cup\{a\}$ is dependent. The fundamental circuit $C(a,I)$ of {prf:ref}`prop-fundamental-circuit` is finite by
{prf:ref}`prop-matroid-finitary-circuits`. Let $U$ be the union of the finite sets $C(a,I)\setminus\{a\}\subseteq I$ for
$a\in J\setminus I$. We show that $I\setminus J\subseteq U$. If this is not true, then $I_0=(I\cap J)\cup U$ is a proper subset of $I$, so
it is not a basis of $X$. By {prf:ref}`prop-matroid-independent-sets`, applied to the matroid $M|X$ of
{prf:ref}`thm-matroid-restriction`, there is an element $a\in J\setminus I_0$ such that $I_0\cup\{a\}$ is independent. Then $a\notin I$
because $I\cap J\subseteq I_0$. But $I_0\cup\{a\}$ contains the circuit $C(a,I)$, which is a contradiction.

So $I\setminus J$ is contained in a union of finite sets that is indexed by the infinite set $J\setminus I$. By
{prf:ref}`thm-cardinal-absorption` the cardinality of $I\setminus J$ is at most the cardinality of $J\setminus I$. By symmetry the two
cardinalities are equal. We add the cardinality of $I\cap J$ and find that $I$ and $J$ have the same cardinality.

For the proof of the inequality let $I$ be a basis of $X\cap Y$, and let $I_X\supseteq I$ and $I_Y\supseteq I$ be bases of $X$ and $Y$.
Let $K$ be a basis of $I_X\cup I_Y$. We have $I_X\cup I_Y\subseteq X\cup Y\subseteq\operatorname{cl}(I_X\cup I_Y)=\operatorname{cl}(K)$,
so $K$ is a basis of $X\cup Y$ by {prf:ref}`prop-matroid-closure-basis`. Therefore $\varrho(X\cup Y)$ is at most the cardinality of
$I_X\cup I_Y$, and $\varrho(X\cap Y)$ is at most the cardinality of $I_X\cap I_Y$. The sum of the cardinalities of the union and of the
intersection is $\varrho(X)+\varrho(Y)$ by {prf:ref}`prop-cardinality-set-operations`.
:::

For the matroid of all vectors of a vector space, the first part of the theorem says that all bases of a vector space have the same
cardinality.

:::{prf:remark} Cardinalities of bases
:label: rem-matroid-base-cardinality

Without the assumption that $M$ is finitary, the first part of {prf:ref}`thm-matroid-cardinal-rank` cannot be decided on the basis of
the usual axioms ZFC of set theory. If the generalised continuum hypothesis holds, then any two bases of a matroid have the same
cardinality. On the other hand, it is consistent with ZFC that there is a matroid that has two bases of different cardinalities. Therefore
the general rank function has only the values in $\mathbb N\cup\{\infty\}$.
:::

% history

The rank function is one of the notions by which finite matroids can be described. If a nonempty family of subsets of a finite set $E$
contains with every set all its subsets, then it is the family of independent sets of a matroid if and only if the function that assigns
to every $X\subseteq E$ the largest size of a member of the family in $X$ satisfies the inequality of
{prf:ref}`thm-matroid-rank-submodular` (Theorem 10.2 of {cite}`Schrijver2017`). For infinite matroids Bruhn, Diestel, Kriesell, Pendavingh,
and Wollan use a relative rank function instead, whose value at a pair $B\subseteq A$ is $|I\setminus J|$ for a basis $J$ of $B$ and a
basis $I$ of $A$ that contains $J$, and they give axioms for these functions (Section 1.5 and Theorem 4.5 of {cite}`BruhnEtAl2013`).

Higgs proved in 1969 that the generalised continuum hypothesis implies that any two bases of a matroid have the same cardinality. Bowler
and Geschke proved that this cannot be proved in ZFC alone. They used a weak form of Martin's axiom and the negation of the continuum
hypothesis to construct a matroid that is equal to its dual matroid and has two bases of different cardinalities
(Section 1 of {cite}`BowlerGeschke2016`).

For finite matroids Oxley's book defines the rank as this page does (Section 1.3 of {cite}`Oxley2011`). A function from the subsets of a
finite set to the nonnegative integers is the rank function of a matroid if and only if it satisfies the inequalities of
{prf:ref}`prop-matroid-rank-basic` (2) and {prf:ref}`thm-matroid-rank-submodular` (Corollary 1.3.4 of {cite}`Oxley2011`). The book also
contains the parts of {prf:ref}`prop-matroid-rank-basic` that concern closures (Lemmas 1.4.2 and 1.4.4, and (1.4.1) of {cite}`Oxley2011`)
and the descriptions of independent sets, closures, and spanning sets by ranks (Proposition 1.3.5, Exercise 1 of Section 1.4, and
Proposition 1.4.10 of {cite}`Oxley2011`).

% formalisation-note

The folder `Mathlib/Combinatorics/Matroid/Rank` contains formal proofs of the results of this page. They are in the files
`ENat.lean` and `Finite.lean` by Peter Nelson and in the file `Cardinal.lean` by Peter Nelson and Junyan Xu. The
matroids in which any two bases of the same set have the same cardinality are the class `InvariantCardinalRank` there, and
{prf:ref}`thm-matroid-cardinal-rank` says that finitary matroids belong to it.
