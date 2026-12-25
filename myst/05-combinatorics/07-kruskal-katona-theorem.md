(sec-kruskal-katona-theorem)=
# The Kruskal–Katona theorem

A family of sets with $r$ elements has a shadow, which consists of the sets with $r-1$ elements that are contained in a
member of the family. How small can the shadow be if the number of members is given? If the family consists of all the
subsets with $r$ elements of a set with $k$ elements, it has $\binom{k}{r}$ members, and its shadow has $\binom{k}{r-1}$.
The Kruskal–Katona theorem says that this is best possible, and it answers the question for every number of members: the
shadow is smallest if we take the first sets with $r$ elements in a certain linear order, the colexicographic order.

This page contains the following statements.

* {prf:ref}`def-colex`: the colexicographic order.
* {prf:ref}`prop-colex-order`: its basic properties.
* {prf:ref}`prop-colex-binary`: the colexicographic order and the binary expansion of natural numbers.
* {prf:ref}`def-initial-segment`: initial segments of the sets with $r$ elements.
* {prf:ref}`prop-initial-segments`: initial segments are comparable and are determined by their last sets.
* {prf:ref}`prop-shadow-initial-segment`: the shadow of an initial segment is an initial segment.
* {prf:ref}`def-compression`: the compression of a family, in which one set is exchanged for another one.
* {prf:ref}`prop-compression-properties`: basic properties of compressions.
* {prf:ref}`lem-shadow-compression`: suitable compressions do not enlarge the shadow.
* {prf:ref}`thm-kruskal-katona`: the Kruskal–Katona theorem.
* {prf:ref}`cor-kruskal-katona-iterated`: the version for iterated shadows.
* {prf:ref}`cor-kruskal-katona-lovasz`: a lower bound for the shadow by a binomial coefficient.

Families of subsets, uniform families, and shadows are defined on [](#sec-sperner-theorem). The theorem is used on
[](#sec-intersecting-families) for intersecting families. For sets $A$ and $B$ we write
$A\mathbin{\triangle}B=(A\setminus B)\cup(B\setminus A)$ for their symmetric difference.

:::{prf:definition} Colexicographic order
:label: def-colex

Let $X$ be a linearly ordered set. For different finite subsets $A$ and $B$ of $X$ we write $A<B$ if the largest element of
$A\mathbin{\triangle}B$ belongs to $B$. We write $A\leq B$ if $A=B$ or $A<B$. This relation on the finite subsets of $X$ is
called the *colexicographic order*.
:::

For example, the subsets of $\{1,2,3,4\}$ with two elements are ordered as follows:

$$
\{1,2\}<\{1,3\}<\{2,3\}<\{1,4\}<\{2,4\}<\{3,4\}.
$$

All the sets that do not contain $4$ come before those that contain it.

:::{prf:proposition} Properties of the colexicographic order
:label: prop-colex-order

Let $X$ be a linearly ordered set, and let $A$ and $B$ be finite subsets of $X$.

1. We have $A<B$ if and only if there is $b\in B\setminus A$ such that $A$ and $B$ have the same elements greater than $b$.
1. The colexicographic order is a linear order on the set of all finite subsets of $X$. If $A\subseteq B$, then
   $A\leq B$. In particular, the empty set is the smallest element.
1. We have $A<B$ if and only if $A\setminus B<B\setminus A$. If $a,b\in X$ do not belong to $A$, then
   $A\cup\{a\}<A\cup\{b\}$ if and only if $a<b$.
1. Let $x\in X$ and suppose that $A\leq B$. If every element of $B$ is less than $x$, then every element of $A$ is less
   than $x$.
1. Let $X'$ be a linearly ordered set and let $f\colon X\to X'$ be a strictly increasing map. Then $A<B$ if and only if
   $f(A)<f(B)$.
:::

:::{prf:proof}
(1) The sets $A$ and $B$ have the same elements greater than $b$ if and only if no element of $A\mathbin{\triangle}B$ is
greater than $b$. So the condition says that $b$ is the largest element of $A\mathbin{\triangle}B$ and that it belongs to $B$.

(2) If $A\neq B$, the largest element of $A\mathbin{\triangle}B$ belongs to exactly one of the sets $A$ and $B$, so exactly
one of $A<B$ and $B<A$ holds. It remains to show that $A<B$ and $B<C$ imply $A<C$. Let $b\in B\setminus A$ and
$c\in C\setminus B$ be elements as in (1) for these pairs. We have $b\neq c$. Let $d$ be the larger one of them. The three sets
have the same elements greater than $d$. If $d=b>c$, then $b\in C$, since $B$ and $C$ have the same elements greater than $c$,
and $b\notin A$. If $d=c>b$, then $c\notin A$, since $A$ and $B$ have the same elements greater than $b$ and $c\notin B$. In
both cases $d\in C\setminus A$, so $A<C$ by (1). If $A\subseteq B$ and $A\neq B$, then
$A\mathbin{\triangle}B\subseteq B$, so $A<B$.

(3) The sets $A\setminus B$ and $B\setminus A$ have the symmetric difference $A\mathbin{\triangle}B$, and an element of it
belongs to $B$ if and only if it belongs to $B\setminus A$. This shows the first assertion. If $a\neq b$, the symmetric
difference of $A\cup\{a\}$ and $A\cup\{b\}$ is $\{a,b\}$, and the second assertion follows.

(4) We may assume that $A\neq B$. Suppose that there is $a\in A$ with $a\geq x$. Then $a\notin B$, so
$a\in A\mathbin{\triangle}B$. But the largest element of $A\mathbin{\triangle}B$ belongs to $B$, so it is less than $x$. This is
a contradiction.

(5) Since $f$ is injective, $f(A)\mathbin{\triangle}f(B)=f(A\mathbin{\triangle}B)$. If $m$ is the largest element of
$A\mathbin{\triangle}B$, then $f(m)$ is the largest element of this set, and $f(m)\in f(B)$ if and only if $m\in B$.
:::

:::{prf:proposition} Colexicographic order and binary expansion
:label: prop-colex-binary

Let $q\geq2$ be an integer, and for a finite set $A\subseteq\mathbb{N}$ let $s_q(A)=\sum_{a\in A}q^a$. For finite sets
$A,B\subseteq\mathbb{N}$ we have $A<B$ if and only if $s_q(A)<s_q(B)$. The map $s_2$ is an isomorphism of ordered sets from the
set of all finite subsets of $\mathbb{N}$ with the colexicographic order onto $\mathbb{N}$.
:::

:::{prf:proof}
Let $A<B$, and let $b\in B\setminus A$ be as in {prf:ref}`prop-colex-order`(1). Let $D$ be the set of the elements of $A$
greater than $b$, which are also the elements of $B$ greater than $b$. Since $b\notin A$, we have

$$
s_q(A)\leq s_q(D)+\sum_{i=0}^{b-1}q^i=s_q(D)+\frac{q^b-1}{q-1}<s_q(D)+q^b\leq s_q(B).
$$

The colexicographic order is linear ({prf:ref}`prop-colex-order`(2)). So if $A<B$ does not hold, then $A=B$ or
$B<A$, and $s_q(A)\geq s_q(B)$. This shows the first assertion. It follows that $s_2$ is injective, and it is surjective
because every natural number has a binary expansion.
:::

:::{prf:definition} Initial segment
:label: def-initial-segment

Let $X$ be a finite linearly ordered set and let $r\in\mathbb{N}$. A family $\mathcal{A}\subseteq\binom{X}{r}$ is an
*initial segment* of $\binom{X}{r}$ if $A\in\mathcal{A}$, $B\in\binom{X}{r}$, and $B<A$ imply $B\in\mathcal{A}$. For
$S\in\binom{X}{r}$ let $I(S)$ be the family of the sets $B\in\binom{X}{r}$ with $B\leq S$.
:::

:::{prf:proposition} Initial segments are comparable
:label: prop-initial-segments

Let $X$ be a finite linearly ordered set and let $r\in\mathbb{N}$.

1. If $\mathcal{A}$ and $\mathcal{B}$ are initial segments of $\binom{X}{r}$, then $\mathcal{A}\subseteq\mathcal{B}$ or
   $\mathcal{B}\subseteq\mathcal{A}$.
1. A nonempty family $\mathcal{A}\subseteq\binom{X}{r}$ is an initial segment if and only if $\mathcal{A}=I(S)$ for some
   $S\in\binom{X}{r}$.
:::

:::{prf:proof}
The colexicographic order is a linear order by {prf:ref}`prop-colex-order`(2). If $\mathcal{A}\not\subseteq\mathcal{B}$,
there is $A\in\mathcal{A}\setminus\mathcal{B}$. For $B\in\mathcal{B}$ we do not have $A\leq B$, since $\mathcal{B}$ is an initial
segment. So $B<A$, and $B\in\mathcal{A}$. This shows (1). The families $I(S)$ are clearly initial segments. If $\mathcal{A}$ is
a nonempty initial segment and $S$ is its largest member, then $\mathcal{A}=I(S)$.
:::

:::{prf:proposition} Shadow of an initial segment
:label: prop-shadow-initial-segment

Let $X$ be a finite linearly ordered set and let $S$ be a nonempty subset of $X$ with smallest element $\min S$. Then

$$
\partial I(S)=I(S\setminus\{\min S\}).
$$

If $r\geq1$ and $\mathcal{A}$ is an initial segment of $\binom{X}{r}$, then $\partial\mathcal{A}$ is an initial segment of
$\binom{X}{r-1}$.
:::

:::{prf:proof}
Let $r=|S|$ and $S'=S\setminus\{\min S\}$.

First let $A\in I(S)$ and $a\in A$. By {prf:ref}`prop-colex-order`(3) we have
$A\setminus\{a\}\leq A\setminus\{\min A\}$, since these sets arise from $A\setminus\{a,\min A\}$ by adding $\min A$ and $a$. So
it suffices to show that $A'\leq S'$, where $A'=A\setminus\{\min A\}$. This is clear if $A=S$. Otherwise let $b\in S\setminus A$
be such that $A$ and $S$ have the same elements greater than $b$. As $|A|=|S|$ and $b\in S$, not all the elements of
$A$ are greater than $b$, so $\min A<b$. If $b\neq\min S$, then $\min S<b$. So $A'$ and $S'$ have the same elements greater
than $b$, and $b\in S'\setminus A'$. This shows that $A'<S'$. If $b=\min S$, then $S'$ is the set of the elements of $S$ greater
than $b$, so $S'\subseteq A$. Since $|S'|=|A|-1$ and $\min A<b$, we get $S'=A'$.

Conversely, let $B\in I(S')$. We have to find $x\in X\setminus B$ with $B\cup\{x\}\leq S$. If $B=S'$, we take $x=\min S$.
Otherwise let $b\in S'\setminus B$ be such that $B$ and $S'$ have the same elements greater than $b$. Let $x$ be the smallest
element of $X\setminus B$. Then $x\leq b$. Since $\min S<b$, the sets $B$ and $S$ have the same elements greater than $b$. If
$x<b$, then $b\in S\setminus(B\cup\{x\})$, and $B\cup\{x\}<S$. If $x=b$, all the elements of $X$ less than $b$ belong to $B$,
so $S\subseteq B\cup\{b\}$. As $|S|=|S'|+1=|B|+1$, we get $B\cup\{b\}=S$.

For the last assertion we may assume that $\mathcal{A}$ is nonempty. By {prf:ref}`prop-initial-segments`(2) we have
$\mathcal{A}=I(S)$ with $|S|=r\geq1$, and $\partial\mathcal{A}=I(S\setminus\{\min S\})$ is an initial segment.
:::

To prove that initial segments have the smallest shadows, we change a given family step by step into an initial segment. In
each step, we replace a set $V$ in the members of the family by a set $U$ of the same size, whenever this is possible.

:::{prf:definition} Compression of a family
:label: def-compression

Let $X$ be a finite set and let $U$ and $V$ be disjoint subsets of $X$. For $A\subseteq X$ let

$$
c_{U,V}(A)=\begin{cases}(A\setminus V)\cup U&\text{if }V\subseteq A\text{ and }U\cap A=\emptyset,\\A&\text{otherwise.}\end{cases}
$$

The *$(U,V)$-compression* of a family $\mathcal{A}$ of subsets of $X$ is the family

$$
C_{U,V}(\mathcal{A})=\{A\in\mathcal{A}:c_{U,V}(A)\in\mathcal{A}\}
\cup\{c_{U,V}(A):A\in\mathcal{A},\ c_{U,V}(A)\notin\mathcal{A}\}.
$$

The family $\mathcal{A}$ is called *$(U,V)$-compressed* if $C_{U,V}(\mathcal{A})=\mathcal{A}$.
:::

So every member $A$ of $\mathcal{A}$ is replaced by $c_{U,V}(A)$, unless $c_{U,V}(A)$ is already a member. If $U$ and $V$ have
one element each, a compression is also called a *shift*. If $U$ and $V$ are empty, $c_{U,V}$ is the identity.

:::{prf:proposition} Properties of compressions
:label: prop-compression-properties

Let $U$ and $V$ be disjoint subsets of a finite set $X$, and let $\mathcal{A}$ be a family of subsets of $X$.

1. The map $c_{U,V}$ is injective on the set of all $A\subseteq X$ with $c_{U,V}(A)\neq A$, and
   $c_{U,V}(c_{U,V}(A))=c_{U,V}(A)$ for every $A\subseteq X$.
1. We have $|C_{U,V}(\mathcal{A})|=|\mathcal{A}|$ and
   $C_{U,V}(C_{U,V}(\mathcal{A}))=C_{U,V}(\mathcal{A})$. The family $\mathcal{A}$ is $(U,V)$-compressed if and only if
   $c_{U,V}(A)\in\mathcal{A}$ for every $A\in\mathcal{A}$.
1. Let $|U|=|V|$. Then $|c_{U,V}(A)|=|A|$ for every $A\subseteq X$. If $\mathcal{A}$ is $r$-uniform, so is
   $C_{U,V}(\mathcal{A})$.
:::

:::{prf:proof}
We write $c=c_{U,V}$ and $C=C_{U,V}$.

(1) Let $V\subseteq A$ and $U\cap A=\emptyset$. The set $c(A)=(A\setminus V)\cup U$ contains $U$ and is disjoint from $V$, and
$A=(c(A)\setminus U)\cup V$. So $c$ is injective on the set of these $A$. If $c(A)\neq A$, then $U$ or $V$ is nonempty, so
$c(A)$ meets $U$ or does not contain $V$, and $c(c(A))=c(A)$.

(2) Let $\varphi$ be the map from $\mathcal{A}$ onto $C(\mathcal{A})$ with $\varphi(A)=A$ if $c(A)\in\mathcal{A}$, and
$\varphi(A)=c(A)$ otherwise. We show that $\varphi$ is injective. Let $\varphi(A)=\varphi(B)$. If $c(A)$ and $c(B)$ both belong
to $\mathcal{A}$, then $A=B$. If both do not, then $c(A)\neq A$ and $c(B)\neq B$, and $A=B$ by (1). It is impossible that
$c(A)\in\mathcal{A}$ and $c(B)\notin\mathcal{A}$, because then $c(B)=A\in\mathcal{A}$. So
$|C(\mathcal{A})|=|\mathcal{A}|$. If $c(A)\in\mathcal{A}$ for every $A\in\mathcal{A}$, then $C(\mathcal{A})=\mathcal{A}$ by
definition. If there is $A\in\mathcal{A}$ with $c(A)\notin\mathcal{A}$, then $C(\mathcal{A})\neq\mathcal{A}$, as $c(A)$ belongs to
$C(\mathcal{A})$. Finally, we have $c(D)\in C(\mathcal{A})$ for every $D\in C(\mathcal{A})$. Indeed, if $D\in\mathcal{A}$ and
$c(D)\in\mathcal{A}$, then $c(c(D))=c(D)\in\mathcal{A}$, so $c(D)\in C(\mathcal{A})$. If $D=c(A)$ with $A\in\mathcal{A}$, then
$c(D)=D$. So $C(\mathcal{A})$ is $(U,V)$-compressed.

(3) If $V\subseteq A$ and $U\cap A=\emptyset$, then $|c(A)|=|A|-|V|+|U|$.
:::

:::{prf:lemma} Compressions and shadows
:label: lem-shadow-compression

Let $U$ and $V$ be disjoint subsets of a finite set $X$, and let $\mathcal{A}$ be a family of subsets of $X$. Suppose that for
every $u\in U$ there is $v\in V$ such that $\mathcal{A}$ is $(U\setminus\{u\},V\setminus\{v\})$-compressed. Then
$\partial C_{U,V}(\mathcal{A})\subseteq C_{U,V}(\partial\mathcal{A})$, and
$|\partial C_{U,V}(\mathcal{A})|\leq|\partial\mathcal{A}|$.
:::

:::{prf:proof}
By {prf:ref}`prop-compression-properties`(2) the second assertion follows from the first one. We write $c=c_{U,V}$ and
$\mathcal{A}'=C_{U,V}(\mathcal{A})$. We use the following two facts.

(a) If $D\in\mathcal{A}'\setminus\mathcal{A}$, then $U\subseteq D$, $V\cap D=\emptyset$, and
$(D\setminus U)\cup V\in\mathcal{A}$. Indeed, $D=c(A)\neq A$ for some $A\in\mathcal{A}$.

(b) Let $V$ be nonempty, and let $D\in\mathcal{A}'$ with $V\subseteq D$ and $U\cap D=\emptyset$. Then $D\in\mathcal{A}$ and
$(D\setminus V)\cup U\in\mathcal{A}$. Indeed, $V\cap D\neq\emptyset$, so $D\in\mathcal{A}$ by (a). The set $D$ is not
of the form $c(A)$ with $c(A)\neq A$, since such a set is disjoint from $V$. So $D$ belongs to $\mathcal{A}'$ because
$c(D)=(D\setminus V)\cup U$ belongs to $\mathcal{A}$.

Let $B\in\partial\mathcal{A}'$. We show that $B\in C_{U,V}(\partial\mathcal{A})$.

Suppose first that $B\in\partial\mathcal{A}$. We have to show that $c(B)\in\partial\mathcal{A}$. We may assume that
$c(B)\neq B$. Then $V\subseteq B$, $U\cap B=\emptyset$, and $U$ and $V$ are not both empty. By the hypothesis $V$ is
nonempty if $U$ is, so $V\neq\emptyset$. Let $B=D\setminus\{a\}$ with $a\in D\in\mathcal{A}'$. Then $V\subseteq D$ and
$a\notin V$. If $a\notin U$, then $U\cap D=\emptyset$, and $(D\setminus V)\cup U\in\mathcal{A}$ by (b). It contains
$a$, and if we remove $a$ from it, we get $(B\setminus V)\cup U=c(B)$. So $c(B)\in\partial\mathcal{A}$. If $a\in U$, we choose
$v\in V$ such that $\mathcal{A}$ is $(U\setminus\{a\},V\setminus\{v\})$-compressed. By (a) we have $D\in\mathcal{A}$, since
$V\cap D\neq\emptyset$. Moreover $V\setminus\{v\}\subseteq D$, and $U\setminus\{a\}$ is disjoint from $D=B\cup\{a\}$. By
{prf:ref}`prop-compression-properties`(2) the family $\mathcal{A}$ contains the set

$$
(D\setminus(V\setminus\{v\}))\cup(U\setminus\{a\})=(B\setminus V)\cup U\cup\{v\}=c(B)\cup\{v\}.
$$

As $v\notin c(B)$, we get $c(B)\in\partial\mathcal{A}$.

Now suppose that $B\notin\partial\mathcal{A}$. There is $x\in X\setminus B$ such that $D=B\cup\{x\}$ belongs to
$\mathcal{A}'$, and $D\notin\mathcal{A}$. By (a) we have $U\subseteq D$, $V\cap D=\emptyset$, and
$A=(D\setminus U)\cup V\in\mathcal{A}$. We claim that $x\notin U$. Otherwise we choose $v\in V$ such that
$\mathcal{A}$ is $(U\setminus\{x\},V\setminus\{v\})$-compressed. As $U\setminus\{x\}$ is disjoint from $A$ and
$V\setminus\{v\}\subseteq A$, the family $\mathcal{A}$ contains the set

$$
(A\setminus(V\setminus\{v\}))\cup(U\setminus\{x\})=(D\setminus\{x\})\cup\{v\}=B\cup\{v\}.
$$

As $v\notin B$, this gives $B\in\partial\mathcal{A}$, a contradiction. So $x\notin U$ and $U\subseteq B$. Let
$E=(B\setminus U)\cup V$. Then $x\notin E$ and $A=E\cup\{x\}$, so $E\in\partial\mathcal{A}$. Moreover $c(E)=B$, since
$V\subseteq E$ and $U\cap E=\emptyset$. As $B\notin\partial\mathcal{A}$, it follows that
$B\in C_{U,V}(\partial\mathcal{A})$.
:::

:::{prf:theorem} Kruskal–Katona theorem
:label: thm-kruskal-katona

Let $X$ be a finite linearly ordered set, let $r\in\mathbb{N}$, and let $\mathcal{A}$ be an $r$-uniform family of subsets of
$X$. Let $\mathcal{C}$ be an initial segment of $\binom{X}{r}$ with $|\mathcal{C}|\leq|\mathcal{A}|$. Then

$$
|\partial\mathcal{C}|\leq|\partial\mathcal{A}|.
$$
:::

:::{prf:proof}
For a nonempty subset $U$ of $X$ let $\max U$ be its largest element. We consider pairs $(U,V)$ of disjoint nonempty subsets of
$X$ with $|U|=|V|$ and $\max U<\max V$, and call them admissible. If $(U,V)$ is admissible and $c_{U,V}(A)\neq A$, then
$c_{U,V}(A)<A$, since the symmetric difference of these sets is $U\cup V$, and $\max V\in A$.

First, let $\mathcal{B}$ be an $r$-uniform family that is $(U,V)$-compressed for every admissible pair $(U,V)$. We show that
$\mathcal{B}$ is an initial segment. Let $A\in\mathcal{B}$, $B\in\binom{X}{r}$, and $B<A$. Let $U=B\setminus A$ and
$V=A\setminus B$. These sets are disjoint, and they have the same number of elements, since $|A|=|B|$. They are nonempty, and
$\max U<\max V$, since the largest element of $U\cup V=A\mathbin{\triangle}B$ belongs to $A$. So $(U,V)$ is admissible, and
$c_{U,V}(A)=(A\setminus V)\cup U=B$. By {prf:ref}`prop-compression-properties`(2) we get $B\in\mathcal{B}$.

Now suppose that the $r$-uniform family $\mathcal{A}$ is not an initial segment. Then there is an admissible pair $(U,V)$ such
that $\mathcal{A}$ is not $(U,V)$-compressed. We choose one for which $|U|$ is smallest. It satisfies the hypothesis of
{prf:ref}`lem-shadow-compression`. Indeed, let $u\in U$. If $|U|=1$ and $V=\{v\}$, every family is
$(U\setminus\{u\},V\setminus\{v\})$-compressed, as these two sets are empty. If $|U|\geq2$, let $v$ be the smallest element of
$V$. Then $V\setminus\{v\}$ has the largest element $\max V$, so $(U\setminus\{u\},V\setminus\{v\})$ is admissible, and
$\mathcal{A}$ is compressed for this pair, since $|U|$ is smallest. Let $\mathcal{A}'=C_{U,V}(\mathcal{A})$. By
{prf:ref}`lem-shadow-compression` and {prf:ref}`prop-compression-properties` the family $\mathcal{A}'$ is $r$-uniform,
$|\mathcal{A}'|=|\mathcal{A}|$, and $|\partial\mathcal{A}'|\leq|\partial\mathcal{A}|$. We number the elements of
$\binom{X}{r}$ in the colexicographic order. Since $\mathcal{A}'\neq\mathcal{A}$, the family $\mathcal{A}'$ arises from
$\mathcal{A}$ if we replace at least one member by a smaller set. So the sum of the numbers of the members is smaller for
$\mathcal{A}'$ than for $\mathcal{A}$.

We repeat this step as long as the family is not an initial segment. As the sums decrease, this ends after finitely many steps, and we
obtain an initial segment $\mathcal{B}$ of $\binom{X}{r}$ with $|\mathcal{B}|=|\mathcal{A}|$ and
$|\partial\mathcal{B}|\leq|\partial\mathcal{A}|$. By {prf:ref}`prop-initial-segments`(1) one of the families $\mathcal{B}$ and
$\mathcal{C}$ contains the other one. As $|\mathcal{C}|\leq|\mathcal{B}|$, we have $\mathcal{C}\subseteq\mathcal{B}$. So
$\partial\mathcal{C}\subseteq\partial\mathcal{B}$ by {prf:ref}`prop-shadow-properties`(1), and
$|\partial\mathcal{C}|\leq|\partial\mathcal{B}|\leq|\partial\mathcal{A}|$.
:::

:::{prf:corollary} Iterated shadows
:label: cor-kruskal-katona-iterated

Let $X$ be a finite linearly ordered set, let $r\in\mathbb{N}$, and let $\mathcal{A}$ be an $r$-uniform family of subsets of
$X$. Let $\mathcal{C}$ be an initial segment of $\binom{X}{r}$ with $|\mathcal{C}|\leq|\mathcal{A}|$. Then
$|\partial^k\mathcal{C}|\leq|\partial^k\mathcal{A}|$ for every $k\in\mathbb{N}$.
:::

:::{prf:proof}
We use induction on $k$. For $k=0$ this is the hypothesis. Suppose that it holds for $k$. If $k\geq r$, the families
$\partial^{k+1}\mathcal{C}$ and $\partial^{k+1}\mathcal{A}$ are empty by {prf:ref}`prop-shadow-properties`(3). If $k<r$, the
family $\partial^k\mathcal{A}$ is $(r-k)$-uniform, and $\partial^k\mathcal{C}$ is an initial segment of $\binom{X}{r-k}$ by
{prf:ref}`prop-shadow-initial-segment`. So {prf:ref}`thm-kruskal-katona` gives the assertion for $k+1$.
:::

:::{prf:corollary} Lower bound by a binomial coefficient
:label: cor-kruskal-katona-lovasz

Let $X$ be a set with $n$ elements, let $i\leq r\leq k\leq n$ be natural numbers, and let $\mathcal{A}$ be an $r$-uniform family of
subsets of $X$ with $|\mathcal{A}|\geq\binom{k}{r}$. Then

$$
|\partial^i\mathcal{A}|\geq\binom{k}{r-i}.
$$
:::

:::{prf:proof}
We may assume that $X=\{1,\dots,n\}$. Let $\mathcal{C}$ be the family of all the subsets of $\{1,\dots,k\}$ with $r$ elements. It
is an initial segment of $\binom{X}{r}$ by {prf:ref}`prop-colex-order`(4), and
$|\mathcal{C}|=\binom{k}{r}\leq|\mathcal{A}|$. By {prf:ref}`prop-shadow-properties`(2) the family $\partial^i\mathcal{C}$
consists of all the subsets of $\{1,\dots,k\}$ with $r-i$ elements, since $r\leq k$. So the assertion follows from
{prf:ref}`cor-kruskal-katona-iterated`.
:::

Equality holds for the family of all the subsets with $r$ elements of a set with $k$ elements. This corollary has a version for real
numbers $x\geq r$ instead of $k$, with $\binom{x}{r}=x(x-1)\cdots(x-r+1)/r!$, which is given here without proof.

% history

The theorem was proved by Kruskal in 1963 ({cite}`Kruskal1963`; Chapter 24, p. 1296 of {cite}`HandbookCombinatorics1995`) and by Katona in 1968 (Theorem 1, p. 189 of {cite}`Katona1968`). In the language of simplicial
complexes it describes the possible numbers of faces of each dimension, as is explained in the *Handbook of combinatorics*
(Chapter 18, Theorem 6.1 of {cite}`HandbookCombinatorics1995`). Frankl and Tokushige present it with a proof of Frankl by shifts, and give
the exact number of sets in the shadow of the first $m$ sets (Chapter 6 of {cite}`FranklTokushige2018`). Shifts go back to Erdős, Ko, and Rado
(Chapter 2 of {cite}`FranklTokushige2018`). The bound of {prf:ref}`cor-kruskal-katona-lovasz` for real numbers is called the
Lovász version of the theorem (Remark 2.17 of {cite}`FranklTokushige2018`).

The proof given here, in which sets with several elements are exchanged at the same time, follows the one in Mathlib.

% formalisation-note

The results of this page are formalised in Mathlib: the colexicographic order and initial segments in
`Mathlib/Combinatorics/Colex.lean` by Bhavik Mehta, Alena Gusakov, and Yaël Dillies, and compressions and the
Kruskal–Katona theorem in the files `Compression/UV.lean` and `KruskalKatona.lean` of the folder
`Mathlib/Combinatorics/SetFamily`, by Yaël Dillies and Bhavik Mehta. Mathlib states the theorem for subsets of
$\{0,\dots,n-1\}$.
