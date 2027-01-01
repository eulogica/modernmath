(sec-matroid-rank)=
# The rank function of a matroid

The rank of a subset of a matroid is the size of its bases. It generalises the dimension of the subspace that is spanned by a set of
vectors. For example, if $X$ is the set of the three edges of a triangle, then the bases of $X$ in the cycle matroid of the graph are the
sets of two edges, so the rank of $X$ is $2$. If the ground set is finite, the ranks of its subsets determine the independent sets, and they
also tell how many independent sets are needed to cover the ground set.

This page contains, as its main results, the theorem that the rank function is submodular ({prf:ref}`thm-matroid-rank-submodular`); the rank
function of the dual matroid ({prf:ref}`thm-matroid-dual-rank`); the theorem that all bases of a subset of a finitary matroid have the same
cardinality, and that these cardinalities are submodular as well ({prf:ref}`thm-matroid-cardinal-rank`); and the matroid partition theorem,
which says when a finite set is the union of $k$ independent sets ({prf:ref}`thm-matroid-partition`), with its version for finitary matroids
({prf:ref}`cor-finitary-matroid-partition`), the Rado–Horn theorem on partitions of a family of vectors into linearly independent families
({prf:ref}`cor-rado-horn`), and the criterion for a graph to be the union of $k$ forests ({prf:ref}`cor-partition-into-forests`).

It also contains the definition of the rank function ({prf:ref}`def-matroid-rank`); its first properties
({prf:ref}`prop-matroid-rank-basic`); the description of independent sets, closures, and spanning sets by ranks
({prf:ref}`prop-matroid-rank-independence`); the ranks in minors ({prf:ref}`rem-matroid-rank-minors`), and in matroids of vectors and cycle
matroids ({prf:ref}`ex-matroid-rank`); what can be said on the cardinalities of the bases of arbitrary matroids
({prf:ref}`rem-matroid-base-cardinality`); and an example which shows that the partition theorem fails for some infinite matroids that are
not finitary ({prf:ref}`ex-partition-not-finitary`).

**Conventions.** The conventions are those of [](#sec-matroids). So the size $|X|$ of a set is an element of $\mathbb N\cup\{\infty\}$,
except in {prf:ref}`thm-matroid-cardinal-rank` and {prf:ref}`rem-matroid-base-cardinality`.

(sec-matroid-rank-properties)=
## The rank function and its properties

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

(sec-matroid-base-cardinalities)=
## Cardinalities of bases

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

(sec-matroid-partitions)=
## Partitions into independent sets

If the ground set of a matroid is the union of $k$ independent sets, then every subset $S$ is the union of $k$ independent sets with at most
$r(S)$ elements each, and so $|S|\leq k\,r(S)$. For finite matroids this necessary condition is also sufficient. The following theorem
contains, more generally, a formula for the largest number of elements that can be covered by $k$ sets, each of which is independent in a
matroid of its own. Some of the sets may be empty.

:::{prf:theorem} Matroid partition theorem
:label: thm-matroid-partition

Let $E$ be a finite set, let $k\geq1$ be an integer, and let $M_1,\dots,M_k$ be matroids on $E$ with the rank functions $r_1,\dots,r_k$.

1. The largest number of elements of a union $I_1\cup\dots\cup I_k$, where $I_i$ is an independent set of $M_i$ for $i=1,\dots,k$, is

   $$
   \min_{S\subseteq E}\Bigl(|E\setminus S|+\sum_{i=1}^kr_i(S)\Bigr).
   $$
1. There are independent sets $I_i$ of $M_i$ for $i=1,\dots,k$ with $E=I_1\cup\dots\cup I_k$ if and only if $|S|\leq\sum_{i=1}^kr_i(S)$ for
   all $S\subseteq E$. In this case the sets $I_i$ can be chosen pairwise disjoint.
1. Let $M$ be a matroid on $E$ with the rank function $r$. Then there are independent sets $I_1,\dots,I_k$ of $M$ with $E=I_1\cup\dots\cup
   I_k$ if and only if $|S|\leq k\,r(S)$ for all $S\subseteq E$. If this condition holds and $|E|=k\,r(M)$, then $E$ is the union of $k$
   pairwise disjoint bases of $M$.
:::

:::{prf:proof}
(1) Let $m$ be the largest number of elements of a union as in (1). If $I_i$ is an independent set of $M_i$ for $i=1,\dots,k$ and
$S\subseteq E$, then $I_i\cap S$ is an independent subset of $S$ in $M_i$ by {prf:ref}`prop-matroid-independent-sets`, so $|I_i\cap S|\leq
r_i(S)$ by {prf:ref}`prop-matroid-rank-basic`. Therefore

$$
|I_1\cup\dots\cup I_k|\leq|E\setminus S|+\sum_{i=1}^k|I_i\cap S|\leq|E\setminus S|+\sum_{i=1}^kr_i(S).
$$

So $m$ is at most the minimum in (1), and it is enough to find a set $D\subseteq E$ with $m=|E\setminus D|+\sum_{i=1}^kr_i(D)$.

We call a $k$-tuple $J=(J_1,\dots,J_k)$ of pairwise disjoint sets *optimal* if $J_i$ is an independent set of $M_i$ for all $i$ and
$|J_1\cup\dots\cup J_k|=m$. There is an optimal tuple: if the union of independent sets $I_1,\dots,I_k$ as above has $m$ elements, then the
sets $J_i=I_i\setminus(I_1\cup\dots\cup I_{i-1})$ are pairwise disjoint and independent, and they have the same union. The elements of
$J_1\cup\dots\cup J_k$ are *covered* by $J$, and the other elements of $E$ are *uncovered* by $J$.

Let $J$ be an optimal tuple, let $e$ be an element that is uncovered by $J$, and let $1\leq i\leq k$. The set $J_i\cup\{e\}$ is dependent in
$M_i$, because otherwise we could add $e$ to $J_i$ and obtain a union with $m+1$ elements. Let $C_i(e,J_i)$ be the fundamental circuit of
$e$ with respect to $J_i$ in $M_i$, and let $f\in C_i(e,J_i)$ with $f\neq e$. By {prf:ref}`prop-fundamental-circuit` the set
$(J_i\setminus\{f\})\cup\{e\}$ is independent in $M_i$. We replace $J_i$ by this set and leave the other members of $J$ unchanged. The
result is again an optimal tuple $J'$, and we say that it arises from $J$ by *exchange* of $f$ for $e$ at the index $i$. The element $f$ is
uncovered by $J'$, and $J$ arises from $J'$ by exchange of $e$ for $f$ at the index $i$. Indeed $J'_i\cup\{f\}=J_i\cup\{e\}$ is dependent,
and this set without $e$ is the independent set $J_i$, so $e\in C_i(f,J'_i)$ by {prf:ref}`prop-fundamental-circuit`.

We fix an optimal tuple $J^0$. Let $\mathcal J$ be the set of all tuples that can be obtained from $J^0$ by finitely many exchanges, with
$J^0$ itself included, and let $D$ be the set of all elements of $E$ that are uncovered by at least one member of $\mathcal J$. We write
$\operatorname{cl}_i$ for the closure in $M_i$.

(a) Let $J\in\mathcal J$, let $e$ be uncovered by $J$, and let $1\leq i\leq k$. Then $e\in\operatorname{cl}_i(J_i\cap D)$. To see this, let
$f\in C_i(e,J_i)$ with $f\neq e$. Then $f\in J_i$, and $f$ is uncovered by the tuple that arises from $J$ by exchange of $f$ for $e$. This
tuple is in $\mathcal J$, so $f\in D$. Therefore $C_i(e,J_i)$ is a circuit of $M_i$ with $e\in C_i(e,J_i)\subseteq(J_i\cap D)\cup\{e\}$.
Since $e\notin J_i$, {prf:ref}`prop-matroid-closure-circuits` gives the claim.

(b) For every $i$, the set $\operatorname{cl}_i(J_i\cap D)$ is the same for all $J\in\mathcal J$. It is enough to show that it does not
change in one exchange. So let $J'$ arise from $J\in\mathcal J$ by exchange of $f$ for $e$ at the index $i$. For the other indices nothing
changes. The element $e$ is uncovered by $J$, and $f$ is uncovered by $J'\in\mathcal J$, so both are in $D$. By (a) we have

$$
J'_i\cap D=\bigl((J_i\cap D)\setminus\{f\}\bigr)\cup\{e\}\subseteq\operatorname{cl}_i(J_i\cap D),
$$

and {prf:ref}`thm-matroid-closure-properties` gives $\operatorname{cl}_i(J'_i\cap D)\subseteq\operatorname{cl}_i(J_i\cap D)$. Since $J$
arises from $J'$ by an exchange at the index $i$, the other inclusion holds as well.

Let $e\in D$. There is a tuple $J\in\mathcal J$ by which $e$ is uncovered, and by (a) and (b) we have $e\in\operatorname{cl}_i(J_i\cap
D)=\operatorname{cl}_i(J^0_i\cap D)$ for all $i$. So $J^0_i\cap D\subseteq D\subseteq\operatorname{cl}_i(J^0_i\cap D)$, and by
{prf:ref}`prop-matroid-closure-basis` the independent set $J^0_i\cap D$ is a basis of $D$ in $M_i$. Therefore $|J^0_i\cap D|=r_i(D)$. The
elements of $E\setminus D$ are covered by $J^0$, and the sets $J^0_1,\dots,J^0_k$ are pairwise disjoint. So

$$
m=|E\setminus D|+\sum_{i=1}^k|J^0_i\cap D|=|E\setminus D|+\sum_{i=1}^kr_i(D).
$$

(2) Since $E$ is finite, there are such sets if and only if $m=|E|$. For $S=\emptyset$ the expression in (1) is $|E|$. So by (1) we have
$m=|E|$ if and only if $|E\setminus S|+\sum_{i=1}^kr_i(S)\geq|E|$ for all $S\subseteq E$. Since $|E|=|E\setminus S|+|S|$, this is the
condition in (2). As in the proof of (1), the sets can be made pairwise disjoint by passing to subsets.

(3) The first part is (2) for $M_1=\dots=M_k=M$. By (2) the sets can also be chosen pairwise disjoint. Suppose that this has been done and
that $|E|=k\,r(M)$. Each of the sets has at most $r(M)$ elements by {prf:ref}`prop-matroid-rank-basic`, and together they have $k\,r(M)$
elements, so each has exactly $r(M)$ elements. By {prf:ref}`prop-matroid-independent-sets` each of them is contained in a base, which is a
finite set with the same number of elements. So each of them is a base.
:::

The unions $I_1\cup\dots\cup I_k$ of (1) are the independent sets of a matroid on $E$, which is called the *union* of the matroids
$M_1,\dots,M_k$. Therefore the formula in (1) is also known as the rank formula of the matroid union theorem. That the union is a matroid is
stated here without proof, and it is not used on this page.

:::{prf:corollary} Partition theorem for finitary matroids
:label: cor-finitary-matroid-partition

Let $M$ be a finitary matroid on a set $E$, which may be infinite, and let $k\geq1$ be an integer. There are independent sets
$I_1,\dots,I_k$ of $M$ with $E=I_1\cup\dots\cup I_k$ if and only if $|S|\leq k\,r(S)$ for all finite sets $S\subseteq E$. In this case the
sets $I_i$ can be chosen pairwise disjoint.
:::

:::{prf:proof}
Suppose that there are such sets, and let $S\subseteq E$ be finite. Then every set $I_i\cap S$ is independent by
{prf:ref}`prop-matroid-independent-sets`, and $|S|\leq\sum_{i=1}^k|I_i\cap S|\leq k\,r(S)$ by {prf:ref}`prop-matroid-rank-basic`.

Conversely, suppose that the condition holds, and let $F\subseteq E$ be a finite set. By {prf:ref}`thm-matroid-restriction` the independent
sets of the restriction $M|F$ are the independent sets of $M$ that are contained in $F$, and a subset $S$ of $F$ has the same bases in $M|F$
and in $M$. So the rank of $S$ in $M|F$ is $r(S)$. By {prf:ref}`thm-matroid-partition` the set $F$ is the union of $k$ pairwise disjoint
independent sets of $M$. Let $f_F\colon F\to\{1,\dots,k\}$ be the function whose value at $e$ is the index of the set that contains $e$.
Then $f_F^{-1}(i)$ is independent for $i=1,\dots,k$. By Rado's selection principle ({prf:ref}`thm-rado-selection`) there is a function
$f\colon E\to\{1,\dots,k\}$ such that for every finite set $F\subseteq E$ there is a finite set $G$ with $F\subseteq G\subseteq E$ and
$f(e)=f_G(e)$ for all $e\in F$.

The sets $I_i=f^{-1}(i)$ are pairwise disjoint and have the union $E$. Let $F$ be a finite subset of $I_i$, and let $G$ be a set as above.
Then $F\subseteq f_G^{-1}(i)$, so $F$ is independent by {prf:ref}`prop-matroid-independent-sets`. Since $M$ is finitary, $I_i$ is
independent.
:::

:::{prf:example} A matroid that is not finitary
:label: ex-partition-not-finitary

In {prf:ref}`cor-finitary-matroid-partition` the matroid has to be finitary. Let $E$ be an infinite set, and let $M$ be the dual of the
uniform matroid of rank $1$ on $E$ ({prf:ref}`ex-uniform-matroid`). The bases of $M$ are the sets $E\setminus\{x\}$ with $x\in E$. So every
finite set $S\subseteq E$ is independent, because it does not contain all elements of $E$, and therefore $|S|=r(S)$. But $E$ itself is not
independent. So the condition of the corollary holds for $k=1$, although $E$ is not the union of one independent set.
:::

For the matroid of a family of vectors we obtain the following theorem. The vectors of the family need not be different.

:::{prf:corollary} Rado–Horn theorem
:label: cor-rado-horn

Let $V$ be a vector space, let $(v_e)_{e\in E}$ be a family of vectors in $V$ with an arbitrary index set $E$, and let $k\geq1$ be an
integer. A family of vectors is called linearly independent, or a basis of a subspace, if its members are pairwise different and the set of
its members has this property. The following conditions are equivalent.

1. There are pairwise disjoint sets $E_1,\dots,E_k$ with $E=E_1\cup\dots\cup E_k$ such that the family $(v_e)_{e\in E_i}$ is linearly
   independent for $i=1,\dots,k$.
1. For every finite set $S\subseteq E$ we have $|S|\leq k\,d(S)$, where $d(S)$ is the dimension of the subspace that is spanned by the
   vectors $v_e$ with $e\in S$.
1. For every finite-dimensional subspace $L$ of $V$ there are at most $k\dim L$ elements $e\in E$ with $v_e\in L$.

Suppose that these conditions hold, that $E$ is finite, and that $|E|=k\,d(E)$. Then for all sets $E_1,\dots,E_k$ as in (1) and for
$i=1,\dots,k$, the family $(v_e)_{e\in E_i}$ is a basis of the subspace that is spanned by all vectors of the family.
:::

:::{prf:proof}
Let $M$ be the matroid of the family $(v_e)_{e\in E}$ ({prf:ref}`ex-vector-matroid`). It is finitary, and a set $I\subseteq E$ is
independent in $M$ if and only if the family $(v_e)_{e\in I}$ is linearly independent. If $S$ is finite, then $r(S)\leq|S|$ is finite by
{prf:ref}`prop-matroid-rank-basic`, and so $r(S)=d(S)$ by {prf:ref}`ex-matroid-rank`. Therefore (1) and (2) are equivalent by
{prf:ref}`cor-finitary-matroid-partition`.

Suppose that (2) holds, and let $L$ be a finite-dimensional subspace. If there were more than $k\dim L$ elements $e\in E$ with $v_e\in L$,
then there would be a finite set $S$ of such elements with $|S|>k\dim L$. But $d(S)\leq\dim L$ by {prf:ref}`prop-dimension-of-subspaces`, so
$|S|\leq k\dim L$ by (2). This is a contradiction, so (3) holds. Conversely, suppose that (3) holds, let $S\subseteq E$ be finite, and let
$L$ be the subspace that is spanned by the vectors $v_e$ with $e\in S$. Then $|S|\leq k\dim L=k\,d(S)$ by (3).

For the last part, let $U$ be the subspace that is spanned by all vectors of the family. It has the finite dimension $d(E)$. Every family
$(v_e)_{e\in E_i}$ is linearly independent and lies in $U$, so $|E_i|\leq d(E)$ by {prf:ref}`prop-dimension-of-subspaces`. The sum of the
numbers $|E_i|$ is $|E|=k\,d(E)$. So $|E_i|=d(E)$ for all $i$, and $(v_e)_{e\in E_i}$ is a basis of $U$ by the same proposition.
:::

For the cycle matroid of a graph it is enough to count the edges of the subgraphs that are induced by finite sets of vertices.

:::{prf:corollary} Partitions of a graph into forests
:label: cor-partition-into-forests

Let $G$ be a graph with the vertex set $V$ and the edge set $E$, and let $k\geq1$ be an integer. There are sets $E_1,\dots,E_k$ with
$E=E_1\cup\dots\cup E_k$ such that the graphs $(V,E_1),\dots,(V,E_k)$ are forests if and only if for every nonempty finite set $U\subseteq
V$ the induced subgraph $G[U]$ has at most $k(|U|-1)$ edges.
:::

:::{prf:proof}
Suppose that there are such sets, and let $U\subseteq V$ be finite and not empty. For $i=1,\dots,k$ let $F_i$ be the graph whose vertex set
is $U$ and whose edges are the edges in $E_i$ with both ends in $U$. It is a subgraph of the forest $(V,E_i)$, so it is a forest. It has at
least one component, so it has at most $|U|-1$ edges by {prf:ref}`thm-forest-number-of-edges`. Every edge of $G[U]$ is an edge of at least
one of the graphs $F_1,\dots,F_k$, so $G[U]$ has at most $k(|U|-1)$ edges.

Conversely, suppose that the condition holds. Let $M$ be the cycle matroid of $G$, which is finitary, and whose independent sets are the
sets $I\subseteq E$ such that $(V,I)$ is a forest ({prf:ref}`ex-cycle-matroid`). Let $S\subseteq E$ be finite. We show that $|S|\leq
k\,r(S)$, and we may suppose that $S\neq\emptyset$. Let $W$ be the finite set of the vertices that belong to edges in $S$. If $I\subseteq
S$, then the graphs $(V,I)$ and $(W,I)$ have the same cycles. So the independent sets of the cycle matroid of the finite graph $(W,S)$ are
the independent sets of $M$ that are contained in $S$, and $S$ has the same rank in both matroids. By {prf:ref}`ex-matroid-rank` we have
$r(S)=|W|-c$, where $c$ is the number of components of $(W,S)$. Let $V_1,\dots,V_c$ be the vertex sets of these components. The two ends of
an edge in $S$ belong to the same component. So

$$
|S|\leq\sum_{j=1}^ck(|V_j|-1)=k(|W|-c)=k\,r(S).
$$

By {prf:ref}`cor-finitary-matroid-partition` the set $E$ is the union of $k$ independent sets of $M$.
:::

For a graph with finitely many edges, and at least one, the least number $k$ for which such sets $E_1,\dots,E_k$ exist is called the
*arboricity* of the graph. For example, the complete graph with the four vertices $1$, $2$, $3$, and $4$ has six edges, and they are the
edges of the two paths $(1,2,3,4)$ and $(2,4,1,3)$. So its arboricity is $2$. The complete graph with five vertices has ten edges, which is
more than $2(5-1)$, so its arboricity is at least $3$.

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

Before the partition theorem for matroids there were theorems of this kind on vectors and on graphs. Horn characterised the unions of $k$
linearly independent sets in a paper of 1955 {cite:p}`Horn1955`, and Rado published a combinatorial theorem on vector spaces on the same
subject in 1962 {cite:p}`Rado1962`. Edmonds and Fulkerson report that both papers prove the theorem for sets of vectors, and that Rado left
it open in 1962 whether the theorem holds for all abstract independence relations, that is, for all matroids (note added in proof, p. 153 of
{cite}`EdmondsFulkerson1965`). The accounts of the origin of {prf:ref}`cor-rado-horn` differ. Casazza and Peterson attribute it to these two
papers, and they mention applications to Sidon sets and to frames (pp. 1–2 of {cite}`CasazzaPeterson2012`). Lewko, in a preprint, attributes
it to a paper of Rado from 1942 {cite:p}`Rado1942` and says that Horn found it again independently. He states it with condition (3) of the
corollary, and he points out that the original statements are on sets of vectors and not on families (Section 4, pp. 4–5 of
{cite}`Lewko2026`).

For finite graphs, {prf:ref}`cor-partition-into-forests` is a theorem that Nash-Williams published in 1964 {cite:p}`NashWilliams1964`.
Edmonds proved the criterion of {prf:ref}`thm-matroid-partition` (3) for all finite matroids in 1965, and he states the theorem on forests
as a corollary, whose proof he omits. He writes that he learned only afterwards that Nash-Williams had anticipated the case of graphs (p.
67, Theorem 1, p. 69, and Section 1.7, p. 71 of {cite}`Edmonds1965Partition`). In the same year Edmonds and Fulkerson proved part (2), for
$k$ different matroids (Theorem 1c, p. 150 of {cite}`EdmondsFulkerson1965`). The formula in part (1) belongs to the matroid union theorem,
for which Schrijver's lecture notes refer to Edmonds and Fulkerson and to a paper of Nash-Williams from 1967 (Exercise 10.27, pp. 188–189 of
{cite}`Schrijver2017`). In the form given here it is in a paper of Bowler and Carmesin on infinite matroids (Section 3, formula (3) of
{cite}`BowlerCarmesin2015`). {prf:ref}`cor-finitary-matroid-partition` is in a preprint of Aigner-Horev, Carmesin, and Fröhlich, who derive
it from the union of finitary matroids, and who also give {prf:ref}`ex-partition-not-finitary` (Corollary 5.1, p. 21 of
{cite}`AignerHorevCarmesinFrohlich2011`). The proof of {prf:ref}`thm-matroid-partition` on this page, in which the closures of certain
subsets do not change under exchanges, is adapted from an argument that Lupini gives for vectors in a preprint on Sidon sets which has not
been refereed (proof of Theorem 5.1 of {cite}`LupiniSidon2026`).

% formalisation-note

The folder `Mathlib/Combinatorics/Matroid/Rank` contains formal proofs of the results of this page up to
{prf:ref}`thm-matroid-cardinal-rank`. They are in the files `ENat.lean` and `Finite.lean` by Peter Nelson and in the file `Cardinal.lean` by
Peter Nelson and Junyan Xu. The matroids in which any two bases of the same set have the same cardinality are the class
`InvariantCardinalRank` there, and {prf:ref}`thm-matroid-cardinal-rank` says that finitary matroids belong to it. The formulas for ranks in
minors ({prf:ref}`rem-matroid-rank-minors`) are in the file `TauCeti/Combinatorics/Matroid/Minor/Rank.lean` of Tau Ceti.

The matroid partition theorem and its corollaries were found neither in Mathlib nor in Tau Ceti. The file
`TauCeti/Combinatorics/Matroid/Intersection.lean` contains the related theorem on the largest common independent set of two matroids, which
is Edmonds' matroid intersection theorem.
