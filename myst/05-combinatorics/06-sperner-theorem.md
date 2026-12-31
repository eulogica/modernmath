(sec-sperner-theorem)=
# Sperner's theorem and the Ahlswede–Zhang identity

How many subsets of a set with $n$ elements can we choose if none of them may be contained in another one? All the
subsets with $r$ elements are a possible choice, and there are most of them for $r=\lfloor n/2\rfloor$. Sperner's
theorem says that no choice is larger. It follows from an inequality for the numbers of chosen sets of each size,
the LYM inequality, which in turn is a consequence of an identity that holds for every family of nonempty subsets, the
Ahlswede–Zhang identity.

This page contains the following statements.

* {prf:ref}`def-set-family`: uniform families, antichains, up-sets, and down-sets.
* {prf:ref}`def-shadow`: the shadow and the upper shadow of a family.
* {prf:ref}`prop-shadow-properties`: basic properties of the shadows.
* {prf:ref}`lem-local-lym`: the shadow of a uniform family is not much smaller than the family.
* {prf:ref}`lem-sets-below-antichain`: the sets of a given size that are contained in a member of an antichain.
* {prf:ref}`thm-lym`: the LYM inequality.
* {prf:ref}`thm-sperner`: Sperner's theorem.
* {prf:ref}`def-numbering`: numberings of a finite set and their prefixes.
* {prf:ref}`prop-numbering-prefixes`: the number of numberings with a given prefix.
* {prf:ref}`def-truncated-infimum`: truncated infima and suprema.
* {prf:ref}`prop-truncated-infimum`: basic properties of truncated infima and suprema.
* {prf:ref}`thm-ahlswede-zhang`: the Ahlswede–Zhang identity.
* {prf:ref}`cor-ahlswede-zhang-dual`: the dual identity, for truncated suprema.
* {prf:ref}`cor-lym-deficiency`: the difference between the two sides of the LYM inequality.

On this page $X$ is a finite set with $n$ elements, and $\mathcal{P}(X)$ is the set of all subsets of $X$. The number
of elements of a finite set $A$ is denoted by $|A|$. Other extremal problems for families of subsets are treated on
[](#sec-kruskal-katona-theorem), [](#sec-intersecting-families),
and [](#sec-vapnik-chervonenkis-dimension).

:::{prf:definition} Families of subsets of a finite set
:label: def-set-family

A *family of subsets* of $X$ is a set $\mathcal{A}\subseteq\mathcal{P}(X)$. The elements of $\mathcal{A}$ are
called its *members*. For $r\in\mathbb{N}$ let $\binom{X}{r}$ be the family of all subsets of $X$ with $r$
elements, and let $\mathcal{A}_r=\mathcal{A}\cap\binom{X}{r}$.

1. The family $\mathcal{A}$ is *$r$-uniform* if $\mathcal{A}\subseteq\binom{X}{r}$, that is, if each of its
   members has $r$ elements.
1. It is an *antichain* if $A\subseteq B$ implies $A=B$ for all $A,B\in\mathcal{A}$.
1. It is an *up-set* if $A\in\mathcal{A}$ and $A\subseteq B\subseteq X$ imply $B\in\mathcal{A}$, and a
   *down-set* if $A\in\mathcal{A}$ and $B\subseteq A$ imply $B\in\mathcal{A}$.
:::

The family $\mathcal{A}$ is the disjoint union of the families $\mathcal{A}_0,\dots,\mathcal{A}_n$, so
$|\mathcal{A}|=\sum_{r=0}^n|\mathcal{A}_r|$. An $r$-uniform family is an antichain, because a set with $r$ elements has
no proper subset with $r$ elements. We also write $\binom{n}{r}$ for the binomial coefficient, which is the number of
members of $\binom{X}{r}$.

:::{prf:definition} Shadow, upper shadow
:label: def-shadow

Let $\mathcal{A}$ be a family of subsets of $X$. The *shadow* of $\mathcal{A}$ is the family

$$
\partial\mathcal{A}=\{A\setminus\{a\}:A\in\mathcal{A},\ a\in A\},
$$

and its *upper shadow* is the family

$$
\partial^{+}\mathcal{A}=\{A\cup\{a\}:A\in\mathcal{A},\ a\in X\setminus A\}.
$$

For $k\in\mathbb{N}$ we write $\partial^k\mathcal{A}$ and $\partial^{+k}\mathcal{A}$ for the families that we obtain
if we apply the operations $\partial$ and $\partial^{+}$ to $\mathcal{A}$ successively $k$ times.
:::

:::{prf:proposition} Basic properties of shadows
:label: prop-shadow-properties

Let $\mathcal{A}$ and $\mathcal{B}$ be families of subsets of $X$ and let $k,r\in\mathbb{N}$.

1. If $\mathcal{A}\subseteq\mathcal{B}$, then $\partial\mathcal{A}\subseteq\partial\mathcal{B}$ and
   $\partial^{+}\mathcal{A}\subseteq\partial^{+}\mathcal{B}$.
1. A set $B\subseteq X$ belongs to $\partial^k\mathcal{A}$ if and only if there is $A\in\mathcal{A}$ with
   $B\subseteq A$ and $|A\setminus B|=k$. It belongs to $\partial^{+k}\mathcal{A}$ if and only if there is
   $A\in\mathcal{A}$ with $A\subseteq B$ and $|B\setminus A|=k$.
1. Let $\mathcal{A}$ be $r$-uniform. Then $\partial^k\mathcal{A}$ is $(r-k)$-uniform if $k\leq r$, and empty if
   $k>r$, and $\partial^{+k}\mathcal{A}$ is $(r+k)$-uniform.
1. For a family $\mathcal{C}$ of subsets of $X$ let $\mathcal{C}^{c}=\{X\setminus C:C\in\mathcal{C}\}$. Then
   $\partial(\mathcal{A}^{c})=(\partial^{+}\mathcal{A})^{c}$ and $\partial^{+}(\mathcal{A}^{c})=(\partial\mathcal{A})^{c}$.
:::

:::{prf:proof}
Assertion (1) is clear from the definition. We show the first part of (2) by induction on $k$. It is trivial for $k=0$.
Suppose that it holds for $k$. If $B\in\partial^{k+1}\mathcal{A}$, there are $C\in\partial^k\mathcal{A}$ and $c\in C$ with
$B=C\setminus\{c\}$, and there is $A\in\mathcal{A}$ with $C\subseteq A$ and $|A\setminus C|=k$. Then $B\subseteq A$ and
$|A\setminus B|=k+1$. Conversely, let $A\in\mathcal{A}$ with $B\subseteq A$ and $|A\setminus B|=k+1$. We choose
$c\in A\setminus B$. The set $C=B\cup\{c\}$ belongs to $\partial^k\mathcal{A}$ by the induction hypothesis, and
$B=C\setminus\{c\}$. The second part is shown in the same way. Assertion (3) follows from (2).

For (4) let $A\subseteq X$ and $a\in X$. We have $a\in X\setminus A$ if and only if $a\notin A$, and then
$(X\setminus A)\setminus\{a\}=X\setminus(A\cup\{a\})$. This shows the first equality. The second one follows from it if we
replace $\mathcal{A}$ by $\mathcal{A}^{c}$, because $(\mathcal{A}^{c})^{c}=\mathcal{A}$.
:::

:::{prf:lemma} Local LYM inequality
:label: lem-local-lym

Let $1\leq r\leq n$ and let $\mathcal{A}$ be an $r$-uniform family of subsets of $X$. Then

$$
r\,|\mathcal{A}|\leq(n-r+1)\,|\partial\mathcal{A}|,\qquad\text{that is,}\qquad
\frac{|\mathcal{A}|}{\binom{n}{r}}\leq\frac{|\partial\mathcal{A}|}{\binom{n}{r-1}}.
$$
:::

:::{prf:proof}
We count the pairs $(A,B)$ with $A\in\mathcal{A}$, $B\in\partial\mathcal{A}$, and $B\subseteq A$. By
{prf:ref}`prop-shadow-properties`(3) the family $\partial\mathcal{A}$ is $(r-1)$-uniform. Every
$A\in\mathcal{A}$ belongs to $r$ pairs, because the subsets of $A$ with $r-1$ elements are the $r$ sets
$A\setminus\{a\}$ with $a\in A$, and they belong to $\partial\mathcal{A}$. Every $B\in\partial\mathcal{A}$ belongs to
at most $n-r+1$ pairs, because the subsets of $X$ with $r$ elements that contain $B$ are the $n-r+1$ sets $B\cup\{a\}$
with $a\in X\setminus B$. So the number of pairs is equal to $r\,|\mathcal{A}|$ and at most
$(n-r+1)\,|\partial\mathcal{A}|$. The second inequality is equivalent to the first one, since
$r\binom{n}{r}=(n-r+1)\binom{n}{r-1}$.
:::

:::{prf:lemma} Sets contained in a member of an antichain
:label: lem-sets-below-antichain

Let $\mathcal{A}$ be an antichain of subsets of $X$ and let $0\leq k\leq n$. Let $\mathcal{F}_k$ be the family of the
sets $B\in\binom{X}{k}$ that are contained in a member of $\mathcal{A}$. Then

$$
\sum_{r=k}^n\frac{|\mathcal{A}_r|}{\binom{n}{r}}\leq\frac{|\mathcal{F}_k|}{\binom{n}{k}}.
$$
:::

:::{prf:proof}
We start with $k=n$ and go down. We have $\mathcal{F}_n=\mathcal{A}_n$. Let $k<n$ and suppose that the inequality holds
for $k+1$. The families $\mathcal{A}_k$ and $\partial\mathcal{F}_{k+1}$ are contained in $\mathcal{F}_k$. They are
disjoint: if $B\in\partial\mathcal{F}_{k+1}$, then $B$ is a proper subset of a set in $\mathcal{F}_{k+1}$, so it is a
proper subset of a member of $\mathcal{A}$, and it does not belong to $\mathcal{A}$ because $\mathcal{A}$ is an
antichain. By {prf:ref}`lem-local-lym` and the hypothesis for $k+1$,

$$
\frac{|\mathcal{F}_k|}{\binom{n}{k}}
\geq\frac{|\mathcal{A}_k|}{\binom{n}{k}}+\frac{|\partial\mathcal{F}_{k+1}|}{\binom{n}{k}}
\geq\frac{|\mathcal{A}_k|}{\binom{n}{k}}+\frac{|\mathcal{F}_{k+1}|}{\binom{n}{k+1}}
\geq\sum_{r=k}^n\frac{|\mathcal{A}_r|}{\binom{n}{r}}.
$$
:::

:::{prf:theorem} LYM inequality
:label: thm-lym

Let $\mathcal{A}$ be an antichain of subsets of $X$. Then

$$
\sum_{A\in\mathcal{A}}\frac{1}{\binom{n}{|A|}}=\sum_{r=0}^n\frac{|\mathcal{A}_r|}{\binom{n}{r}}\leq1.
$$
:::

:::{prf:proof}
Both sums are equal, since $\mathcal{A}$ is the disjoint union of the families $\mathcal{A}_r$. By
{prf:ref}`lem-sets-below-antichain` with $k=0$ the second one is at most $|\mathcal{F}_0|$, and
$\mathcal{F}_0\subseteq\{\emptyset\}$ has at most one member.
:::

:::{prf:theorem} Sperner's theorem
:label: thm-sperner

Every antichain $\mathcal{A}$ of subsets of $X$ satisfies

$$
|\mathcal{A}|\leq\binom{n}{\lfloor n/2\rfloor}.
$$

The family of all subsets of $X$ with $\lfloor n/2\rfloor$ elements is an antichain for which equality holds.
:::

:::{prf:proof}
We have $\binom{n}{r}\leq\binom{n}{\lfloor n/2\rfloor}$ for every $r$. So {prf:ref}`thm-lym` gives

$$
\frac{|\mathcal{A}|}{\binom{n}{\lfloor n/2\rfloor}}\leq\sum_{A\in\mathcal{A}}\frac{1}{\binom{n}{|A|}}\leq1.
$$

The second assertion is clear, because every uniform family is an antichain.
:::

{prf:ref}`thm-lym` can also be shown by counting the ways to build up $X$ one element at a time.

:::{prf:definition} Numbering, prefix
:label: def-numbering

A *numbering* of $X$ is a sequence $(x_1,\dots,x_n)$ in which every element of $X$ occurs exactly once. The sets
$\{x_1,\dots,x_k\}$ with $0\leq k\leq n$ are called its *prefixes*.
:::

The prefixes of a numbering form a chain
$\emptyset\subsetneq\{x_1\}\subsetneq\{x_1,x_2\}\subsetneq\dots\subsetneq X$ of subsets of $X$, one of each size, and
every such chain consists of the prefixes of exactly one numbering.

:::{prf:proposition} Numberings with a given prefix
:label: prop-numbering-prefixes

1. The set $X$ has $n!$ numberings.
1. Let $A\subseteq X$. Exactly $|A|!\,(n-|A|)!=n!/\binom{n}{|A|}$ numberings of $X$ have $A$ as a prefix.
1. If $A$ and $B$ are prefixes of the same numbering, then $A\subseteq B$ or $B\subseteq A$.
:::

:::{prf:proof}
Assertions (1) and (3) are clear. The set $A$ is a prefix of a numbering if and only if the first $|A|$ terms are the
elements of $A$, that is, if the numbering consists of a numbering of $A$ followed by a numbering of $X\setminus A$.
So (2) follows from (1) for the sets $A$ and $X\setminus A$.
:::

Let $\mathcal{A}$ be an antichain. By {prf:ref}`prop-numbering-prefixes`(3) every numbering has at most one prefix in
$\mathcal{A}$, so {prf:ref}`prop-numbering-prefixes`(2) gives
$\sum_{A\in\mathcal{A}}n!/\binom{n}{|A|}\leq n!$. This is again the LYM inequality. If we also count the numberings without
a prefix in $\mathcal{A}$, we get an equality. It involves the following sets.

:::{prf:definition} Truncated infimum, truncated supremum
:label: def-truncated-infimum

Let $\mathcal{A}$ be a family of subsets of $X$ and let $Y\subseteq X$. The *truncated infimum* $Y_{\mathcal{A}}$ is
the intersection of all the members of $\mathcal{A}$ that are contained in $Y$ if there are such members, and
$Y_{\mathcal{A}}=\emptyset$ otherwise. The *truncated supremum* $Y^{\mathcal{A}}$ is the union of all the members of
$\mathcal{A}$ that contain $Y$ if there are such members, and $Y^{\mathcal{A}}=X$ otherwise.
:::

:::{prf:proposition} Properties of truncated infima and suprema
:label: prop-truncated-infimum

Let $\mathcal{A}$ and $\mathcal{B}$ be families of subsets of $X$ and let $Y\subseteq X$.

1. We have $Y_{\mathcal{A}}\subseteq Y\subseteq Y^{\mathcal{A}}$. If $\mathcal{A}$ is an antichain and
   $Y\in\mathcal{A}$, then $Y_{\mathcal{A}}=Y=Y^{\mathcal{A}}$.
1. Let $\mathcal{A}^{c}=\{X\setminus A:A\in\mathcal{A}\}$. Then
   $X\setminus Y^{\mathcal{A}}=(X\setminus Y)_{\mathcal{A}^{c}}$.
1. Let $\mathcal{A}\vee\mathcal{B}=\{A\cup B:A\in\mathcal{A},\ B\in\mathcal{B}\}$ and
   $\mathcal{A}\wedge\mathcal{B}=\{A\cap B:A\in\mathcal{A},\ B\in\mathcal{B}\}$. Then

   $$
   |Y_{\mathcal{A}\cup\mathcal{B}}|+|Y_{\mathcal{A}\vee\mathcal{B}}|=|Y_{\mathcal{A}}|+|Y_{\mathcal{B}}|
   \quad\text{and}\quad
   |Y^{\mathcal{A}\cup\mathcal{B}}|+|Y^{\mathcal{A}\wedge\mathcal{B}}|=|Y^{\mathcal{A}}|+|Y^{\mathcal{B}}|.
   $$
:::

:::{prf:proof}
Assertion (1) is clear: if $\mathcal{A}$ is an antichain and $Y\in\mathcal{A}$, the only member of $\mathcal{A}$ that is
contained in $Y$ or contains $Y$ is $Y$ itself. A member $A$ of $\mathcal{A}$ contains $Y$ if and only if the member
$X\setminus A$ of $\mathcal{A}^{c}$ is contained in $X\setminus Y$. The complement of a union is the intersection of the
complements, so (2) follows.

We show the first equality in (3). A member $A\cup B$ of $\mathcal{A}\vee\mathcal{B}$ is contained in $Y$ if and only if
$A$ and $B$ are contained in $Y$. Suppose first that $\mathcal{A}$ and $\mathcal{B}$ both have members that are contained
in $Y$. Then $Y_{\mathcal{A}\cup\mathcal{B}}=Y_{\mathcal{A}}\cap Y_{\mathcal{B}}$. Moreover
$Y_{\mathcal{A}\vee\mathcal{B}}=Y_{\mathcal{A}}\cup Y_{\mathcal{B}}$. Indeed, the right-hand side is contained in $A\cup B$
for all members $A\in\mathcal{A}$ and $B\in\mathcal{B}$ that are contained in $Y$, and if $x$ does not belong to it, there
are such members $A$ and $B$ with $x\notin A$ and $x\notin B$, so $x\notin A\cup B$. The equality follows, since
$|S\cap T|+|S\cup T|=|S|+|T|$ for finite sets $S$ and $T$. If only one of the families, say $\mathcal{A}$, has a member that
is contained in $Y$, then $Y_{\mathcal{A}\cup\mathcal{B}}=Y_{\mathcal{A}}$, and $Y_{\mathcal{B}}$ and
$Y_{\mathcal{A}\vee\mathcal{B}}$ are empty. If none of them has one, all four sets are empty.

For the second equality we apply the first one to the set $X\setminus Y$ and the families $\mathcal{A}^{c}$ and
$\mathcal{B}^{c}$. We have $(\mathcal{A}\cup\mathcal{B})^{c}=\mathcal{A}^{c}\cup\mathcal{B}^{c}$ and
$(\mathcal{A}\wedge\mathcal{B})^{c}=\mathcal{A}^{c}\vee\mathcal{B}^{c}$, so by (2) it gives

$$
(n-|Y^{\mathcal{A}\cup\mathcal{B}}|)+(n-|Y^{\mathcal{A}\wedge\mathcal{B}}|)=(n-|Y^{\mathcal{A}}|)+(n-|Y^{\mathcal{B}}|).
$$
:::

:::{prf:theorem} Ahlswede–Zhang identity
:label: thm-ahlswede-zhang

Let $\mathcal{A}$ be a nonempty family of nonempty subsets of $X$. Then

$$
\sum_{\emptyset\neq Y\subseteq X}\frac{|Y_{\mathcal{A}}|}{|Y|\binom{n}{|Y|}}=1.
$$
:::

:::{prf:proof}
Let $\mathcal{U}$ be the family of the subsets of $X$ that contain a member of $\mathcal{A}$. It is an up-set with
$X\in\mathcal{U}$ and $\emptyset\notin\mathcal{U}$. So every numbering $(x_1,\dots,x_n)$ of $X$ has a smallest prefix
$Y=\{x_1,\dots,x_k\}$ that belongs to $\mathcal{U}$. Here $k\geq1$, and $Y\setminus\{x_k\}\notin\mathcal{U}$. Conversely, let
$Y\in\mathcal{U}$ be a prefix of a numbering with $k=|Y|$ and $Y\setminus\{x_k\}\notin\mathcal{U}$. Since
$\mathcal{U}$ is an up-set, no smaller prefix belongs to $\mathcal{U}$, so $Y$ is the smallest one.

Let $Y\in\mathcal{U}$ and $y\in Y$. The set $Y\setminus\{y\}$ does not belong to $\mathcal{U}$ if and only if $y$ belongs to
every member of $\mathcal{A}$ that is contained in $Y$, that is, if $y\in Y_{\mathcal{A}}$. So $Y$ is the smallest prefix in
$\mathcal{U}$ of exactly those numberings that consist of a numbering of $Y\setminus\{y\}$, the element $y$, and a numbering
of $X\setminus Y$, for some $y\in Y_{\mathcal{A}}$. By {prf:ref}`prop-numbering-prefixes`(1) there are

$$
|Y_{\mathcal{A}}|\,(|Y|-1)!\,(n-|Y|)!=n!\,\frac{|Y_{\mathcal{A}}|}{|Y|\binom{n}{|Y|}}
$$

of them. If $Y$ is a nonempty subset of $X$ that does not belong to $\mathcal{U}$, then $Y_{\mathcal{A}}=\emptyset$. So the sum
of these numbers over all nonempty sets $Y\subseteq X$ is the number $n!$ of all the numberings of $X$.
:::

:::{prf:corollary} Identity for truncated suprema
:label: cor-ahlswede-zhang-dual

Let $\mathcal{A}$ be a nonempty family of subsets of $X$ with $X\notin\mathcal{A}$. Then

$$
\sum_{Y\subsetneq X}\frac{|Y^{\mathcal{A}}|}{(n-|Y|)\binom{n}{|Y|}}=n\sum_{k=1}^{n-1}\frac{1}{k}.
$$
:::

:::{prf:proof}
We put $Z=X\setminus Y$. By {prf:ref}`prop-truncated-infimum`(2) we have
$|Y^{\mathcal{A}}|=n-|Z_{\mathcal{A}^{c}}|$, and $\binom{n}{|Y|}=\binom{n}{|Z|}$. The members of $\mathcal{A}^{c}$ are
nonempty, since $X\notin\mathcal{A}$. So by {prf:ref}`thm-ahlswede-zhang` the left-hand side is equal to

$$
\sum_{\emptyset\neq Z\subseteq X}\frac{n-|Z_{\mathcal{A}^{c}}|}{|Z|\binom{n}{|Z|}}
=n\sum_{\emptyset\neq Z\subseteq X}\frac{1}{|Z|\binom{n}{|Z|}}-1.
$$

For $1\leq k\leq n$ there are $\binom{n}{k}$ sets $Z$ with $k$ elements, so the last sum is $\sum_{k=1}^n1/k$. The assertion
follows, since the term with $k=n$ contributes $n\cdot1/n=1$.
:::

:::{prf:corollary} LYM inequality with an error term
:label: cor-lym-deficiency

Let $\mathcal{A}$ be a nonempty antichain of nonempty subsets of $X$. Then

$$
\sum_{A\in\mathcal{A}}\frac{1}{\binom{n}{|A|}}
=1-\sum_{\substack{\emptyset\neq Y\subseteq X\\Y\notin\mathcal{A}}}\frac{|Y_{\mathcal{A}}|}{|Y|\binom{n}{|Y|}}.
$$
:::

:::{prf:proof}
For $Y\in\mathcal{A}$ we have $Y_{\mathcal{A}}=Y$ by {prf:ref}`prop-truncated-infimum`(1), so the summand of $Y$ in
{prf:ref}`thm-ahlswede-zhang` is $1/\binom{n}{|Y|}$.
:::

The sum on the right-hand side is not negative, so this contains {prf:ref}`thm-lym` for antichains that are nonempty and
do not contain the empty set. The only antichain that contains the empty set is $\{\emptyset\}$.

% history

Emanuel Sperner proved his theorem in 1928, in a paper that he owed to a suggestion of Otto Schreier
(p. 544 of {cite}`Sperner1928`). He also showed that the only largest antichains are the families of all the subsets with
$\lfloor n/2\rfloor$ elements and of all those with $\lceil n/2\rceil$ elements. His proof replaces the largest members of
an antichain by the sets in their shadow, and rests on the count of {prf:ref}`lem-local-lym`
(Chapter 1 of {cite}`FranklTokushige2018`).

The LYM inequality is named after Lubell, Yamamoto, and Meshalkin. Yamamoto found it in 1954 when he estimated the number of
elements of a free distributive lattice, which are described by antichains (Section 6 of {cite}`Yamamoto1954`). His argument is the
one given here. It was found again by Meshalkin in 1963, as the case of two parts of an inequality on ordered partitions of a set into
$r$ parts (Lemma, p. 203 of {cite}`Meshalkin1963`), and by Lubell in 1966, who counted the maximal chains of subsets that pass through
the members of an antichain (Theorem, p. 299 of {cite}`Lubell1966`). Frankl and Tokushige give a proof by circular permutations
(Theorem 5.2 of {cite}`FranklTokushige2018`).

Ahlswede and Zhang published their identity in 1990. They obtained it by counting also the chains that do not meet the
antichain, and the proof above is theirs (Theorem 1 of {cite}`AhlswedeZhang1990`).

Another result of Sperner from the same year, on labellings of the vertices of a triangulated simplex, is also called Sperner's
lemma; see also {prf:ref}`lem-sperner-labelling`.

% formalisation-note

The results of this page are formalised in Mathlib, in the folder `Mathlib/Combinatorics/SetFamily`: shadows in the
file `Shadow.lean` and the theorems on antichains in `LYM.lean`, both by Bhavik Mehta, Alena Gusakov, and
Yaël Dillies, and the Ahlswede–Zhang identity in `AhlswedeZhang.lean` by Yaël Dillies and Vladimir Ivanov, whose proof
is by induction on the number of members. Numberings are in `Mathlib/Combinatorics/KatonaCircle.lean` by
Ching-Tsun Chou, Chris Wong, and Yaël Dillies. The equality in {prf:ref}`thm-sperner` is not stated in Mathlib.
