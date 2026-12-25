(sec-vapnik-chervonenkis-dimension)=
# Shattered sets and the Vapnik–Chervonenkis dimension

A family $\mathcal{A}$ of subsets of a finite set $X$ shatters a set $S\subseteq X$ if every subset of $S$ is the intersection of $S$ with a
member of $\mathcal{A}$, so that the members of $\mathcal{A}$ cannot be told apart from arbitrary sets if we only see their elements in $S$. The
largest number of elements of a shattered set is the Vapnik–Chervonenkis dimension of $\mathcal{A}$. A family with many members must shatter a large
set: this is the Sauer–Shelah lemma, which gives the exact bound. The dimension is used in statistics and in the theory of machine learning, where it
measures how complicated a class of sets is, and in model theory.

This page contains the following statements.

* {prf:ref}`def-down-compression`: the down-compression of a family at an element.
* {prf:ref}`prop-down-compression`: its properties, and how it leads to a down-set.
* {prf:ref}`def-shattering`: shattered sets.
* {prf:ref}`prop-shattering`: basic properties of shattered sets.
* {prf:ref}`thm-number-shattered-sets`: a family shatters at least as many sets as it has members.
* {prf:ref}`def-vc-dimension`: the Vapnik–Chervonenkis dimension.
* {prf:ref}`prop-vc-dimension`: its basic properties.
* {prf:ref}`thm-sauer-shelah`: the Sauer–Shelah lemma.
* {prf:ref}`def-dual-family`: the dual family, in which elements and members change their roles.
* {prf:ref}`thm-dual-vc-dimension`: the dimension of the dual family.

On this page $X$ is a finite set with $n$ elements. Families of subsets and down-sets are defined in {prf:ref}`def-set-family`, and
$\mathcal{P}(S)$ is the set of all subsets of $S$.

:::{prf:definition} Down-compression
:label: def-down-compression

Let $\mathcal{A}$ be a family of subsets of $X$ and let $x\in X$. We define families of subsets of $X\setminus\{x\}$ by

$$
\mathcal{A}(x)=\{A\setminus\{x\}:x\in A\in\mathcal{A}\}\quad\text{and}\quad
\mathcal{A}(\bar{x})=\{A\in\mathcal{A}:x\notin A\}.
$$

The *down-compression* of $\mathcal{A}$ at $x$ is the family

$$
D_x(\mathcal{A})=\{A\in\mathcal{A}:A\setminus\{x\}\in\mathcal{A}\}\cup\{A\setminus\{x\}:A\in\mathcal{A},\ A\setminus\{x\}\notin\mathcal{A}\}.
$$
:::

So $x$ is removed from every member of $\mathcal{A}$, unless this gives a set that is already a member. The operation is also called
*squashing*.

:::{prf:proposition} Properties of the down-compression
:label: prop-down-compression

Let $\mathcal{A}$ be a family of subsets of $X$ and let $x\in X$.

1. We have $D_x(\mathcal{A})(x)=\mathcal{A}(x)\cap\mathcal{A}(\bar{x})$ and
   $D_x(\mathcal{A})(\bar{x})=\mathcal{A}(x)\cup\mathcal{A}(\bar{x})$.
1. We have $|D_x(\mathcal{A})|=|\mathcal{A}|=|\mathcal{A}(x)|+|\mathcal{A}(\bar{x})|$ and
   $D_x(D_x(\mathcal{A}))=D_x(\mathcal{A})$.
1. The family $\mathcal{A}$ is a down-set if and only if $D_y(\mathcal{A})=\mathcal{A}$ for every $y\in X$. There are finitely many
   elements $x_1,\dots,x_m\in X$ such that $D_{x_m}(\cdots D_{x_1}(\mathcal{A})\cdots)$ is a down-set.
:::

:::{prf:proof}
(1) Let $B\subseteq X\setminus\{x\}$. The set $B\cup\{x\}$ belongs to $D_x(\mathcal{A})$ if and only if $B\cup\{x\}$ and $B$ belong to
$\mathcal{A}$, because the sets $A\setminus\{x\}$ do not contain $x$. The set $B$ belongs to $D_x(\mathcal{A})$ if and only if $B$
or $B\cup\{x\}$ belongs to $\mathcal{A}$. We have $B\cup\{x\}\in\mathcal{A}$ if and only if $B\in\mathcal{A}(x)$, and
$B\in\mathcal{A}$ if and only if $B\in\mathcal{A}(\bar{x})$. This shows (1).

(2) The equality $|\mathcal{A}|=|\mathcal{A}(x)|+|\mathcal{A}(\bar{x})|$ is clear, and it holds for every family. So the first assertion follows from
(1), since $|\mathcal{S}\cap\mathcal{T}|+|\mathcal{S}\cup\mathcal{T}|=|\mathcal{S}|+|\mathcal{T}|$. By (1) we have
$D_x(\mathcal{A})(x)\subseteq D_x(\mathcal{A})(\bar{x})$. A family $\mathcal{B}$ with $\mathcal{B}(x)\subseteq\mathcal{B}(\bar{x})$ satisfies
$D_x(\mathcal{B})=\mathcal{B}$, again by (1).

(3) If $\mathcal{A}$ is a down-set, then $A\setminus\{y\}\in\mathcal{A}$ for every $A\in\mathcal{A}$, so $D_y(\mathcal{A})=\mathcal{A}$ for every
$y\in X$. Conversely, suppose that this equality holds for every $y$. Then $A\in\mathcal{A}$ implies $A\setminus\{y\}\in\mathcal{A}$. If
$B\subseteq A\in\mathcal{A}$, we remove the elements of $A\setminus B$ from $A$ one after the other and get $B\in\mathcal{A}$. So $\mathcal{A}$ is a
down-set. If $D_y(\mathcal{A})\neq\mathcal{A}$ for some $y$, the sum of the numbers $|A|$ over all the members $A$ is smaller for
$D_y(\mathcal{A})$ than for $\mathcal{A}$. So after finitely many such steps we obtain a family that does not change any more, and it is a down-set.
:::

:::{prf:definition} Shattered set
:label: def-shattering

Let $\mathcal{A}$ be a family of subsets of $X$ and let $S\subseteq X$. The family $\mathcal{A}$ *shatters* $S$, and $S$ is *shattered* by
$\mathcal{A}$, if for every $T\subseteq S$ there is $A\in\mathcal{A}$ with $A\cap S=T$, that is, if
$\{A\cap S:A\in\mathcal{A}\}=\mathcal{P}(S)$. We write $\operatorname{Sh}(\mathcal{A})$ for the family of all the subsets of $X$ that are shattered by
$\mathcal{A}$.
:::

The family $\{A\cap S:A\in\mathcal{A}\}$ is called the *trace* of $\mathcal{A}$ on $S$. For example, the family of all the
subsets of $X$ with at most one element shatters the sets with at most one element, and no others: the trace on $\{x,y\}$ does not contain
$\{x,y\}$ if $x\neq y$.

:::{prf:proposition} Properties of shattered sets
:label: prop-shattering

Let $\mathcal{A}$ and $\mathcal{B}$ be families of subsets of $X$.

1. If $\mathcal{A}\subseteq\mathcal{B}$, then $\operatorname{Sh}(\mathcal{A})\subseteq\operatorname{Sh}(\mathcal{B})$.
1. The family $\operatorname{Sh}(\mathcal{A})$ is a down-set. It contains the empty set if and only if $\mathcal{A}$ is nonempty, and it contains
   $X$ if and only if $\mathcal{A}=\mathcal{P}(X)$.
1. We have $\operatorname{Sh}(\mathcal{A})=\mathcal{A}$ if and only if $\mathcal{A}$ is a down-set. In particular,
   $\operatorname{Sh}(\operatorname{Sh}(\mathcal{A}))=\operatorname{Sh}(\mathcal{A})$.
1. We have $\operatorname{Sh}(D_x(\mathcal{A}))\subseteq\operatorname{Sh}(\mathcal{A})$ for every $x\in X$.
:::

:::{prf:proof}
(1) and the last two assertions of (2) are clear. Let $S\in\operatorname{Sh}(\mathcal{A})$ and $S'\subseteq S$. For
$T\subseteq S'$ there is $A\in\mathcal{A}$ with $A\cap S=T$, and then $A\cap S'=T$. So $S'\in\operatorname{Sh}(\mathcal{A})$.

(3) If $\operatorname{Sh}(\mathcal{A})=\mathcal{A}$, then $\mathcal{A}$ is a down-set by (2). Let $\mathcal{A}$ be a down-set. If
$S\in\mathcal{A}$, every subset $T$ of $S$ belongs to $\mathcal{A}$, and $T\cap S=T$, so $\mathcal{A}$ shatters $S$. If $\mathcal{A}$
shatters $S$, there is $A\in\mathcal{A}$ with $A\cap S=S$, so $S\subseteq A$ and $S\in\mathcal{A}$.

(4) Let $S\in\operatorname{Sh}(D_x(\mathcal{A}))$. Suppose first that $x\notin S$, and let $T\subseteq S$. There is
$D\in D_x(\mathcal{A})$ with $D\cap S=T$, and one of the sets $D$ and $D\cup\{x\}$ belongs to $\mathcal{A}$. Both have the
intersection $T$ with $S$. Now suppose that $x\in S$, and let $T\subseteq S\setminus\{x\}$. There is $D\in D_x(\mathcal{A})$ with
$D\cap S=T\cup\{x\}$. Since $x\in D$, the sets $D$ and $D\setminus\{x\}$ belong to $\mathcal{A}$ by
{prf:ref}`prop-down-compression`(1). Their intersections with $S$ are $T\cup\{x\}$ and $T$. So $\mathcal{A}$ shatters $S$.
:::

:::{prf:theorem} Number of shattered sets
:label: thm-number-shattered-sets

Every family $\mathcal{A}$ of subsets of $X$ satisfies $|\mathcal{A}|\leq|\operatorname{Sh}(\mathcal{A})|$.
:::

:::{prf:proof}
By {prf:ref}`prop-down-compression` successive down-compressions change $\mathcal{A}$ into a down-set $\mathcal{D}$ with
$|\mathcal{D}|=|\mathcal{A}|$. By {prf:ref}`prop-shattering` we have
$\mathcal{D}=\operatorname{Sh}(\mathcal{D})\subseteq\operatorname{Sh}(\mathcal{A})$.
:::

:::{prf:definition} Vapnik–Chervonenkis dimension
:label: def-vc-dimension

Let $\mathcal{A}$ be a family of subsets of $X$. If $\mathcal{A}$ is nonempty, its *Vapnik–Chervonenkis dimension*
$\operatorname{vc}(\mathcal{A})$ is the largest number of elements of a set that is shattered by $\mathcal{A}$. If $\mathcal{A}$ is empty, we put
$\operatorname{vc}(\mathcal{A})=0$.
:::

The dimension of a nonempty family is defined, because the family shatters the empty set. For the empty family, which shatters no set, the value
$-1$ is also used.

:::{prf:proposition} Properties of the Vapnik–Chervonenkis dimension
:label: prop-vc-dimension

Let $\mathcal{A}$ and $\mathcal{B}$ be families of subsets of $X$.

1. If $\mathcal{A}\subseteq\mathcal{B}$, then $\operatorname{vc}(\mathcal{A})\leq\operatorname{vc}(\mathcal{B})$.
1. We have $\operatorname{vc}(D_x(\mathcal{A}))\leq\operatorname{vc}(\mathcal{A})$ for every $x\in X$.
1. If $\mathcal{A}$ is a nonempty down-set, then $\operatorname{vc}(\mathcal{A})$ is the largest number of elements of a member of $\mathcal{A}$.
:::

:::{prf:proof}
This follows from the corresponding assertions of {prf:ref}`prop-shattering` on shattered sets.
:::

:::{prf:theorem} Sauer–Shelah lemma
:label: thm-sauer-shelah

Let $\mathcal{A}$ be a family of subsets of $X$ and let $d=\operatorname{vc}(\mathcal{A})$. Then

$$
|\mathcal{A}|\leq\sum_{k=0}^d\binom{n}{k}.
$$

For $0\leq d\leq n$ equality holds for the family of all the subsets of $X$ with at most $d$ elements, whose dimension is $d$.
:::

:::{prf:proof}
We may assume that $\mathcal{A}$ is nonempty. Every set in $\operatorname{Sh}(\mathcal{A})$ has at most $d$ elements, so
$|\operatorname{Sh}(\mathcal{A})|$ is at most the sum on the right-hand side, which is the number of all the subsets of $X$ with at most $d$
elements. So the inequality follows from {prf:ref}`thm-number-shattered-sets`. The second assertion follows from
{prf:ref}`prop-vc-dimension`(3).
:::

In other words, if $0\leq d<n$ and $\mathcal{A}$ has more than $\sum_{k=0}^d\binom{n}{k}$ members, then $\mathcal{A}$ shatters a set with $d+1$ elements.
For fixed $d$ the bound is a polynomial in $n$ of degree $d$, whereas $X$ has $2^n$ subsets.

:::{prf:definition} Dual family
:label: def-dual-family

Let $\mathcal{A}$ be a family of subsets of $X$. For $x\in X$ let $\mathcal{A}_x=\{A\in\mathcal{A}:x\in A\}$. The *dual family* of
$\mathcal{A}$ is the family $\mathcal{A}^{*}=\{\mathcal{A}_x:x\in X\}$ of subsets of the finite set $\mathcal{A}$.
:::

If we describe $\mathcal{A}$ by the matrix with rows indexed by $X$ and columns indexed by $\mathcal{A}$ that has the entry $1$ at $(x,A)$ if
$x\in A$, and $0$ otherwise, then the columns correspond to the members of $\mathcal{A}$ and the rows to the members of $\mathcal{A}^{*}$.

:::{prf:theorem} Dimension of the dual family
:label: thm-dual-vc-dimension

Let $\mathcal{A}$ be a family of subsets of $X$ with dual family $\mathcal{A}^{*}$.

1. Let $m\in\mathbb{N}$. If $\mathcal{A}^{*}$ shatters a set $\mathcal{S}\subseteq\mathcal{A}$ with at least $2^m$ elements, then
   $\mathcal{A}$ shatters a set with $m$ elements.
1. We have $\operatorname{vc}(\mathcal{A}^{*})\leq2^{\operatorname{vc}(\mathcal{A})+1}-1$.
:::

:::{prf:proof}
(1) Let $M=\{1,\dots,m\}$. We choose different elements $A_J\in\mathcal{S}$ for the $2^m$ subsets $J$ of $M$. For every $i\in M$ the set
$\{A_J:i\in J\}\subseteq\mathcal{S}$ is of the form $\mathcal{A}_x\cap\mathcal{S}$ for some $x\in X$. We choose such an element and call it $x_i$. So
we have $x_i\in A_J$ if and only if $i\in J$. The elements $x_1,\dots,x_m$ are different: if $i\neq j$, then $A_{\{i\}}$ contains $x_i$, but not
$x_j$. Let $S=\{x_1,\dots,x_m\}$. Every subset of $S$ is of the form $\{x_i:i\in J\}$ with $J\subseteq M$, and this set is $A_J\cap S$. So
$\mathcal{A}$ shatters $S$, which has $m$ elements.

(2) Let $d=\operatorname{vc}(\mathcal{A})$. If $\operatorname{vc}(\mathcal{A}^{*})\geq2^{d+1}$, then $\mathcal{A}$ shatters a set with $d+1$ elements
by (1), a contradiction.
:::

% history

The bound for the number of members was found independently more than once around 1970. Shelah reports in a paper on stable theories, published in 1972,
that Perles and he proved the result and that Sauer found it later and independently (p. 254 of {cite}`Shelah1972`). Sauer's paper, which appeared in the same
year, answers a question of Erdős. It proves {prf:ref}`thm-sauer-shelah` by induction, including the assertion that equality is possible, and says in a note that,
according to the referee, Shelah had also established the results (Theorem 1 and note 1, p. 145 of {cite}`Sauer1972`). Vapnik and Chervonenkis, who were interested in the uniform convergence of relative frequencies to probabilities, had published a
slightly weaker bound in 1971. They show that a family of subsets of a set with $n$ elements shatters a set with $k\leq n$ elements if it has at least
$\sum_{i=0}^{k}\binom{n}{i}$ members (Lemma 1, p. 266 of {cite}`VapnikChervonenkis1971`). By {prf:ref}`thm-sauer-shelah` more than
$\sum_{i=0}^{k-1}\binom{n}{i}$ members are enough. Frankl and Tokushige give the proof by down-compressions, which they call squashing, and which reduces
the assertion to down-sets (Chapters 2 and 3 of {cite}`FranklTokushige2018`).

Assouad wrote a systematic account in 1983. Following Dudley, he named the classes of finite dimension after Vapnik and Chervonenkis, who
had proved a law of large numbers for them (Theorems 2 and 3 of {cite}`VapnikChervonenkis1971`). He introduced the dimension of the dual
class and proved the bound of {prf:ref}`thm-dual-vc-dimension` (Sections 1 and 2 of {cite}`Assouad1983`).

% formalisation-note

The results of this page are formalised in Mathlib in the folder `Mathlib/Combinatorics/SetFamily`: down-compressions in the file
`Compression/Down.lean` and shattered sets with the Sauer–Shelah lemma in `Shatter.lean`, both by Yaël Dillies, and the dual family in
`DualVC.lean` by Dhruv Gupta. The dimension of the empty family is $0$ in Mathlib, as here. The case of equality in the Sauer–Shelah lemma is not
stated in Mathlib.
