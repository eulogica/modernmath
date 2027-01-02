(sec-quasi-independent-partitions)=
# Partitions of Sidon sets into quasi-independent sets

The partition problem for Sidon sets asks whether every Sidon set of nonzero integers is a union of finitely many quasi-independent sets. A
set is quasi-independent if no sum of finitely many, and at least one, of its distinct elements, each taken with a sign, is zero. The
converse is known: every finite union of quasi-independent sets of integers is a Sidon set. For example, the set
$\{1,2,4,8,\dots\}\cup\{3,6,12,24,\dots\}$ is not quasi-independent, because $1+2-3=0$. Each of its two parts is quasi-independent, and so
the union is a Sidon set.

For a finite set $F$, the *colouring number* $\chi(F)$ is the least number of colours with which one can colour the elements of $F$ such
that no vanishing sum of one or more distinct elements with signs has only one colour. By the results of this page the partition problem is
equivalent to the question whether for every number $C$ the colouring numbers of the finite sets of nonzero integers with a Sidon constant
of at most $C$ are bounded. The page does not decide this question. It shows that the question remains the same if it is asked only for much
more special sets, for example for sets with a Sidon constant as close to $1$ as one likes, or for sets on which one rotation of the circle
approximates arbitrary phases. It also gives properties that sets with a large colouring number must have, and it shows that one natural
construction does not lead to such sets with a bounded Sidon constant.

This page contains, as its main results, the equivalence of eight forms of the partition problem
({prf:ref}`thm-quasi-independent-partition-forms`); the structure of a group of integer relations that has no colouring with $k$ colours and
is minimal with this property ({prf:ref}`prop-minimal-uncolourable-lattice`); and the theorem that among the labels which are attached to
the leaves of a tree with many branches there is a nonempty set of labels in which all quasi-independent subsets are small, if few
coordinates are added at each node ({prf:ref}`prop-tree-labels-independent-subsets`).

It also contains the definition of the colouring number ({prf:ref}`def-signed-relation-colouring`), its elementary properties
({prf:ref}`prop-quasi-independent-colouring-number`), and two examples ({prf:ref}`ex-quasi-independent-colouring-numbers`); the solution of
the partition problem in groups of prime exponent ({prf:ref}`prop-partition-prime-exponent`); the colouring number of an array of integers
({prf:ref}`lem-colouring-of-an-array`) and the passage from a small to a large independent proportion
({prf:ref}`prop-amplification-of-colouring-numbers`); the approximation of prescribed phases on blocks of frequencies of very different size
({prf:ref}`lem-patching-scaled-blocks`) and the union of such blocks ({prf:ref}`prop-union-of-scaled-blocks`); sets of integers with
prescribed signed relations ({prf:ref}`lem-integers-with-given-signed-relations`); a form of the partition problem in terms of
quasi-independent subsets of proportional size ({prf:ref}`cor-partition-and-proportional-extraction`); the relations that arise if a
coordinate is added to a coloured set ({prf:ref}`prop-reinsertion-relations`); the definition of a labelling of the leaves of a tree
({prf:ref}`def-tree-labelling`); the existence of many leaves with few ancestors in a tree with many branches
({prf:ref}`lem-leaves-with-few-ancestors`); a bound for the determinants of the relations between the labels
({prf:ref}`prop-tree-labels-determinant`); and a tree in which every node treats all divisions of a relation into two parts
({prf:ref}`ex-tree-of-divisions`).

**Conventions.** Abelian groups are written additively, and so are groups of characters $\widehat G$, except where a value of a character is
taken. Let $\mathbb{T}=\mathbb{R}/\mathbb{Z}$. For $t=x+\mathbb{Z}$ in $\mathbb{T}$ let $e(t)=e^{2\pi ix}$, and let
$\|t\|=\min_{k\in\mathbb{Z}}|x-k|\in[0,\frac12]$. Then $|e(s)-e(t)|\le2\pi\|s-t\|$ for $s,t\in\mathbb{T}$. An integer $n$ is identified with
the character $t\mapsto e(nt)$ of $\mathbb{T}$, so that the trivial character is the integer $0$. The Sidon constant $C(E)$ and the
real-part constant $c(E)$ are those of {prf:ref}`def-sidon-set-harmonic-analysis`. The word *quasi-independent* means $1$-independent in the
sense of {prf:ref}`def-height-independent-set`. The quasi-independent sets are exactly the dissociated sets of
{prf:ref}`def-dissociated-set` ({prf:ref}`prop-height-independent-sets`(1)). The property $\mathrm{PP}_H(\alpha)$ is that of
{prf:ref}`def-proportional-independence`.

Let $I$ be a finite set. For $x\in\mathbb{Z}^I$ let $\operatorname{supp}x=\{i\in I:x_i\neq0\}$. For $J\subseteq I$ we regard $\mathbb{Z}^J$
as the group of the $x\in\mathbb{Z}^I$ with $\operatorname{supp}x\subseteq J$, and $\mathbb{R}^J$ as a subspace of $\mathbb{R}^I$ in the
same way. The vectors $e_i$ are the standard basis, $|x|$ is the Euclidean norm of $x$, and $|x|_1=\sum_i|x_i|$. Relation lattices $L(F)$
and the least normalised determinant $R(M)$, with $R(\{0\})=\infty$, are those of {prf:ref}`def-least-normalised-determinant`, primitive
subgroups are those of {prf:ref}`def-primitive-subgroup-of-a-lattice`, and the character radius $\mu(M)$ is that of
{prf:ref}`def-characters-of-a-lattice-radius`. The number of elements of a finite set $A$ is $|A|$, and $\log$ is the natural logarithm. The
letter $\chi$ stands for the colouring number, and not for a character.

Two implications in {prf:ref}`thm-quasi-independent-partition-forms`, and with them a part of
{prf:ref}`cor-partition-and-proportional-extraction`, rest on a covering theorem that is stated in ModernMath without proof
({prf:ref}`thm-lattice-covering-energy`), and the last claim of {prf:ref}`prop-partition-prime-exponent` rests on Pisier's characterisation
of Sidon sets, which is also stated without proof ({prf:ref}`thm-pisier-characterisation-sidon`). All other results of this page are proved
completely.

(sec-colourings-of-relation-groups)=
## Colourings of groups of relations

:::{prf:definition} Signed relations and colouring numbers
:label: def-signed-relation-colouring

Let $I$ be a finite set, and let $M$ be a subgroup of $\mathbb{Z}^I$.

1. A *signed relation* of $M$ is an element $x\in M$ with $x\neq0$ and $x_i\in\{-1,0,1\}$ for all $i\in I$.
1. Let $k\geq1$ be an integer. A *$k$-colouring* of $M$ is a map $c\colon I\to\{1,\dots,k\}$ such that $c$ is not constant on the support
   $\operatorname{supp}x$ of any signed relation $x$ of $M$. The *colouring number* $\chi(M)$ is the least $k\geq1$ such that $M$ has a
   $k$-colouring, and $\chi(M)=\infty$ if there is no such $k$.
1. For $J\subseteq I$ let $M[J]=\{x\in M:\operatorname{supp}x\subseteq J\}$. We regard it as a subgroup of $\mathbb{Z}^J$.
1. Let $E$ be a subset of an abelian group. The *colouring number* $\chi(E)$ is the least $k\geq1$ such that $E$ is a union of $k$
   quasi-independent sets, and $\chi(E)=\infty$ if there is no such $k$.
:::

If $k\le k'$, then a $k$-colouring is also a $k'$-colouring. So $M$ has a $k$-colouring if and only if $\chi(M)\le k$. The empty set is
quasi-independent, so that $\chi(E)\le k$ if and only if $E$ is a union of $k$ quasi-independent sets. Subsets of quasi-independent sets are
quasi-independent, and so the $k$ sets can be chosen pairwise disjoint. We have $\chi(M)=1$ if and only if $M$ has no signed relation, and
$\chi(E)=1$ if and only if $E$ is quasi-independent. If $F$ is a finite subset of an abelian group, then the signed relations of $L(F)$ are
the nonzero signed relations of the family $(\gamma)_{\gamma\in F}$; compare {prf:ref}`def-monochromatic-integer-relation`. A $k$-colouring
of $M$ is a proper colouring, in the sense of hypergraphs, for which the edges are the supports of the signed relations; compare
{prf:ref}`def-hypergraph-proper-colouring`.

:::{prf:proposition} Properties of the colouring number
:label: prop-quasi-independent-colouring-number

Let $\Gamma$ be an abelian group, let $E,E_1,E_2\subseteq\Gamma$, and let $k\geq1$ be an integer.

1. Let $F\subseteq\Gamma$ be finite. A map $c\colon F\to\{1,\dots,k\}$ is a $k$-colouring of $L(F)$ if and only if the sets $c^{-1}(l)$ with
   $1\le l\le k$ are quasi-independent. In particular $\chi(F)=\chi(L(F))$.
1. If $E_1\subseteq E_2$, then $\chi(E_1)\le\chi(E_2)$. In general $\chi(E_1\cup E_2)\le\chi(E_1)+\chi(E_2)$. If $E$ is finite and nonempty
   with $0\notin E$, then $\chi(E)\le|E|$. If $0\in E$, then $\chi(E)=\infty$.
1. We have $\chi(E)\le k$ if and only if $\chi(F)\le k$ for every finite set $F\subseteq E$.
1. Let $\varphi\colon\Gamma\to\Gamma'$ be a homomorphism of abelian groups that is injective on the subgroup generated by $E$. Then
   $\chi(\varphi(E))=\chi(E)$. In particular $\chi(qE)=\chi(E)$ if $E$ is a set of integers and $q\neq0$ is an integer.
1. If $\chi(E)\le k$, then $E$ has the property $\mathrm{PP}_1(\frac1k)$. If moreover $\Gamma=\widehat G$ for a compact Hausdorff abelian
   group $G$, then $E$ is a Sidon set, and $C(E)\le3\sqrt6\,k^{3/2}$.
1. Let $I$ be a finite set, and let $M$ be a subgroup of $\mathbb{Z}^I$. Every signed relation of $M$ has at least $R(M)^2$ nonzero entries.
   If $R(M)>1$ and $I\neq\varnothing$, then $\chi(M)\le|I|$.
:::

:::{prf:proof}
(1) The set $c^{-1}(l)$ is quasi-independent if and only if there is no $b\in\{-1,0,1\}^F$ with $b\neq0$, $\operatorname{supp}b\subseteq
c^{-1}(l)$, and $\sum_{\gamma\in F}b_\gamma\gamma=0$. Such a $b$ is a signed relation of $L(F)$ on whose support $c$ has the constant value
$l$. This proves the equivalence. So a $k$-colouring of $L(F)$ gives $k$ quasi-independent sets with the union $F$. Conversely, let
$F=F_1\cup\dots\cup F_k$ with quasi-independent sets $F_l$, and let $c(\gamma)$ be the least $l$ with $\gamma\in F_l$. Then
$c^{-1}(l)\subseteq F_l$ is quasi-independent for each $l$, and $c$ is a $k$-colouring of $L(F)$.

(2) If $E_2=A_1\cup\dots\cup A_k$ with quasi-independent sets $A_l$, then $E_1=\bigcup_l(E_1\cap A_l)$ for $E_1\subseteq E_2$. The second
claim follows from the definition. A set with one element $\gamma\neq0$ is quasi-independent because $\pm\gamma\neq0$, and a set that
contains $0$ is not quasi-independent.

(3) If $\chi(E)\le k$, then $\chi(F)\le k$ by (2). Conversely, suppose that every finite set $F\subseteq E$ has $\chi(F)\le k$. By (1) there
is a map $f_F\colon F\to\{1,\dots,k\}$ for which all sets $f_F^{-1}(l)$ are quasi-independent. By Rado's selection principle
({prf:ref}`thm-rado-selection`) there is a map $f\colon E\to\{1,\dots,k\}$ such that for every finite set $F\subseteq E$ there is a finite
set $F'$ with $F\subseteq F'\subseteq E$ and $f=f_{F'}$ on $F$. Suppose that $f^{-1}(l)$ is not quasi-independent for some $l$. Then there
are a nonempty finite set $F\subseteq f^{-1}(l)$ and signs $b_\gamma\in\{-1,1\}$ with $\sum_{\gamma\in F}b_\gamma\gamma=0$. For $F'$ as
above we have $F\subseteq f_{F'}^{-1}(l)$, and this contradicts the quasi-independence of $f_{F'}^{-1}(l)$. So $E$ is the union of the $k$
quasi-independent sets $f^{-1}(l)$.

(4) By {prf:ref}`prop-height-independent-sets`(4) a subset $S$ of $E$ is quasi-independent if and only if $\varphi(S)$ is. Every subset of
$\varphi(E)$ has the form $\varphi(S)$ with $S\subseteq E$. Since $\varphi$ is injective on $E$, a family of subsets of $E$ covers $E$ if
and only if the images cover $\varphi(E)$. The last claim is the case $\varphi(n)=qn$.

(5) Let $E$ be the union of the pairwise disjoint quasi-independent sets $A_1,\dots,A_k$. Let $F$ be a finite subset of $E$, and let $w$ be
a function on $F$ with nonnegative values. Then $\sum_l\sum_{\gamma\in F\cap A_l}w(\gamma)=\sum_{\gamma\in F}w(\gamma)$. So there is an $l$
for which the inner sum is at least $\frac1k\sum_{\gamma\in F}w(\gamma)$, and $F\cap A_l$ is quasi-independent. This is the property
$\mathrm{PP}_1(\frac1k)$. {prf:ref}`prop-weighted-quasi-independence-sidon` with $\delta=\frac1k$ gives
$C(E)\le3\sqrt{6-3/k}\;k^{3/2}\le3\sqrt6\,k^{3/2}$.

(6) Let $x$ be a signed relation of $M$ with $s$ nonzero entries. The subgroup $\mathbb{Z}x$ of $M$ has the rank $1$ and the determinant
$|x|=\sqrt s$ ({prf:ref}`def-determinant-of-a-subgroup`). So $\sqrt s\geq R(M)$ by the definition of $R(M)$. If $R(M)>1$, then every signed
relation has at least two nonzero entries, and an injective map $I\to\{1,\dots,|I|\}$ is a colouring of $M$.
:::

By items (3) and (5) the partition problem asks whether for every Sidon set $E$ of nonzero integers the numbers $\chi(F)$ for the finite
sets $F\subseteq E$ are bounded.

:::{prf:example} Two geometric progressions, and intervals
:label: ex-quasi-independent-colouring-numbers

1. Let $E=\{2^j:j\geq0\}\cup\{3\cdot2^j:j\geq0\}$. Then $\chi(E)=2$. Indeed, the set of the powers of $2$ is quasi-independent
   ({prf:ref}`prop-height-independent-sets`(5)), and so is its image under the injective homomorphism $n\mapsto3n$. So $\chi(E)\le2$. The
   set $E$ is not quasi-independent because $1+2-3=0$. By {prf:ref}`prop-quasi-independent-colouring-number`(5) the set $E$ is a Sidon set
   with $C(E)\le3\sqrt6\cdot2^{3/2}=12\sqrt3<21$.
1. Let $N\geq1$ be an integer. Then

   $$
     \chi(\{1,\dots,N\})\geq\frac N{\log_2(N^2+1)} .
   $$

   Indeed, let $A\subseteq\{1,\dots,N\}$ be quasi-independent with $n$ elements. The $2^n$ sums of the subsets of $A$ are distinct
   ({prf:ref}`prop-height-independent-sets`(3) with $H=1$), and they are integers between $0$ and $nN$. So $2^n\le nN+1\le N^2+1$. If
   $\{1,\dots,N\}$ is a union of $k$ quasi-independent sets, then $N\le k\log_2(N^2+1)$. In particular the set of all positive integers is
   not a union of finitely many quasi-independent sets.
:::

(sec-partitions-prime-exponent)=
## Groups of prime exponent

In a group in which every element has the order $1$ or $p$, for a prime number $p$, linear algebra over the field with $p$ elements solves
the partition problem. This argument does not apply to sets of integers, but its main tool, the Rado–Horn theorem, will be used for them in
{prf:ref}`prop-minimal-uncolourable-lattice`.

:::{prf:proposition} Finite unions of independent sets in groups of prime exponent
:label: prop-partition-prime-exponent

Let $p$ be a prime number, let $\Gamma$ be an abelian group with $p\gamma=0$ for all $\gamma\in\Gamma$, considered as a vector space over
the field $\mathbb{F}_p$, and let $E\subseteq\Gamma$. The following conditions are equivalent.

1. The set $E$ is a union of finitely many linearly independent sets.
1. The set $E$ is a union of finitely many quasi-independent sets.
1. There is $\delta$ with $0<\delta\le1$ such that every finite set $F\subseteq E$ has a quasi-independent subset with at least $\delta|F|$
   elements.

If (3) holds with the number $\delta$, then $E$ is a union of $\lceil\delta^{-1}\log_2p\rceil$ linearly independent sets. If
$\Gamma=\widehat G$ for a compact Hausdorff abelian group $G$ and $0\notin E$, then these conditions hold if and only if $E$ is a Sidon set.
The last claim rests on {prf:ref}`thm-pisier-characterisation-sidon`, which is stated there without proof.
:::

:::{prf:proof}
Suppose that $S\subseteq\Gamma$ is linearly independent, and let $\sum_{\gamma\in S}b_\gamma\gamma=0$ with $b_\gamma\in\{-1,0,1\}$ and only
finitely many $b_\gamma\neq0$. Then every $b_\gamma$ is divisible by $p$, and so $b_\gamma=0$. Hence linearly independent sets are
quasi-independent, and (1) implies (2). If $E$ is a union of $k$ quasi-independent sets, then one of them contains at least $|F|/k$ elements
of a given finite set $F\subseteq E$. So (2) implies (3) with $\delta=\frac1k$.

Suppose that (3) holds with $\delta$, and let $F\subseteq E$ be finite. Let $d(F)$ be the dimension of the subspace that is spanned by $F$.
Let $Q\subseteq F$ be quasi-independent with $n\geq\delta|F|$ elements. The $2^n$ sums of the subsets of $Q$ are distinct
({prf:ref}`prop-height-independent-sets`(3)), and they lie in the span of $F$, which has $p^{d(F)}$ elements. So $n\le d(F)\log_2p$, and
$|F|\le\delta^{-1}\log_2(p)\,d(F)$. By the Rado–Horn theorem ({prf:ref}`cor-rado-horn`) $E$ is a union of $\lceil\delta^{-1}\log_2p\rceil$
linearly independent sets. This proves (1) and the claim on the number of the sets.

If $\Gamma=\widehat G$ and $0\notin E$, then (3) is equivalent to the Sidon property by the equivalence of (1) and (2) in
{prf:ref}`thm-pisier-characterisation-sidon`.
:::

(sec-amplification-of-colouring-numbers)=
## Amplification of the independent proportion

By {prf:ref}`thm-weighted-independent-extraction` a set of nonzero integers with a bounded Sidon constant has the property
$\mathrm{PP}_H(\gamma)$ with a positive number $\gamma$ that depends only on the bound and on $H$: from every weighted finite subset one can
take an $H$-independent part with at least the fraction $\gamma$ of the weight. This section shows that sets with a large colouring number
can be replaced by sets that have again a large colouring number and for which the fraction is close to $1$. The construction is the array
of {prf:ref}`lem-array-of-relations`, in which the relations are products of a relation between the rows and a relation between the columns.

:::{prf:lemma} The colouring number of an array
:label: lem-colouring-of-an-array

Let $K$ and $F=\{n_1,\dots,n_N\}$ be nonempty finite sets of nonzero integers with $|F|=N$, let $H\geq1$ be an integer, and let
$W=\{W_{k,j}:k\in K,\ 1\le j\le N\}$ be the set of the integers $W_{k,j}=kB^j+q_kn_j$ of {prf:ref}`lem-array-of-relations`, for numbers $B$
and $q_k$ as there. Let $r\geq1$ be an integer. If $\chi(F)>r$ and $\chi(K)>r^N$, then $\chi(W)>r$.
:::

:::{prf:proof}
Suppose that $\chi(W)\le r$. By {prf:ref}`prop-quasi-independent-colouring-number`(1) there is a map $c\colon W\to\{1,\dots,r\}$ that is not
constant on the support of any signed relation of $L(W)$. For $k\in K$ let

$$
p(k)=\big(c(W_{k,1}),\dots,c(W_{k,N})\big)\in\{1,\dots,r\}^N .
$$

The map $p$ has at most $r^N$ values. Since $\chi(K)>r^N$, there is a signed relation $x$ of $L(K)$ such that $p$ has a constant value
$(p_1,\dots,p_N)$ on $\operatorname{supp}x$. Since $\chi(F)>r$, the map $n_j\mapsto p_j$ is not an $r$-colouring of $L(F)$. So there are
$y_1,\dots,y_N\in\{-1,0,1\}$, not all $0$, with $\sum_jy_jn_j=0$, and a colour $l$ with $p_j=l$ for all $j$ with $y_j\neq0$.

Let $c_{k,j}=x_ky_j$. Then $\sum_jc_{k,j}n_j=x_k\sum_jy_jn_j=0$ for all $k$, and $\sum_kc_{k,j}k=y_j\sum_kx_kk=0$ for all $j$. By
{prf:ref}`lem-array-of-relations`(1) we have $\sum_{k,j}x_ky_jW_{k,j}=0$. The numbers $x_ky_j$ lie in $\{-1,0,1\}$ and are not all $0$, and
the integers $W_{k,j}$ are distinct by {prf:ref}`lem-array-of-relations`(3). So they form a signed relation of $L(W)$. If $x_ky_j\neq0$,
then $c(W_{k,j})=p_j=l$. So $c$ is constant on the support of this signed relation, a contradiction.
:::

:::{prf:proposition} Amplification of the independent proportion
:label: prop-amplification-of-colouring-numbers

Let $H\geq1$ be an integer, let $0<\gamma\le1$, and let $0<\beta<1$.

1. Suppose that the numbers $\chi(F)$ are not bounded if $F$ runs through the finite sets of nonzero integers with the property
   $\mathrm{PP}_H(\gamma)$. Then for every integer $r\geq1$ there is a finite set $F$ of positive integers with the property
   $\mathrm{PP}_H(1-\beta)$ and with $\chi(F)>r$.
1. In other words, if the numbers $\chi(F)$ are bounded for the finite sets $F$ of positive integers with the property
   $\mathrm{PP}_H(1-\beta)$, then they are bounded for the finite sets $F$ of nonzero integers with the property $\mathrm{PP}_H(\gamma)$.
:::

:::{prf:proof}
Item (2) is the contraposition of (1). We prove (1). Let $\alpha_0=\gamma$ and $\alpha_{l+1}=\alpha_l+(1-\alpha_l)\gamma$ for $l\geq0$. Then
$1-\alpha_l=(1-\gamma)^{l+1}$. We show by induction on $l$: for every integer $r\geq1$ there is a nonempty finite set $F$ of positive
integers with the property $\mathrm{PP}_H(\alpha_l)$ and with $\chi(F)>r$.

Let $l=0$ and $r\geq1$. By hypothesis there is a finite set $F$ of nonzero integers with the property $\mathrm{PP}_H(\gamma)$ and with
$\chi(F)>2r$. Let $F^+$ and $F^-$ be the sets of its positive and of its negative elements. By
{prf:ref}`prop-quasi-independent-colouring-number`(2) we have $\chi(F^+)>r$ or $\chi(F^-)>r$. The set $-F^-$ has the same colouring number
as $F^-$. The sets $F^+$ and $-F^-$ have the property $\mathrm{PP}_H(\gamma)$ by {prf:ref}`prop-proportional-independence-properties`(1) and
(3). So one of them is a set as required. It is not empty, because $\chi(\varnothing)=1$.

Suppose that the claim holds for $l$, and let $r\geq1$. There is a nonempty finite set $F$ of positive integers with the property
$\mathrm{PP}_H(\alpha_l)$ and with $\chi(F)>r$. Let $N=|F|$. By the claim for the number $0$ there is a nonempty finite set $K$ of positive
integers with the property $\mathrm{PP}_H(\gamma)$ and with $\chi(K)>r^N$. We have $\|t\|\le\frac12<1$ for all $t\in\mathbb{T}$. So every
nonempty finite set of nonzero integers is a return block for $(d,1)$, for every integer $d\geq1$ ({prf:ref}`def-return-block`). Hence we
can use {prf:ref}`prop-return-block-product` with $d=1$ and $\varepsilon=2$. The set $W$ of the integers $W_{k,j}$ of
{prf:ref}`lem-array-of-relations` for $K$, $F$, and $H$ has the property $\mathrm{PP}_H(\alpha_{l+1})$. Its elements are positive, and
$\chi(W)>r$ by {prf:ref}`lem-colouring-of-an-array`. This is the claim for $l+1$.

Finally let $l$ be such that $(1-\gamma)^{l+1}\le\beta$. Then $\alpha_l\geq1-\beta$, and a set with the property $\mathrm{PP}_H(\alpha_l)$
has the property $\mathrm{PP}_H(1-\beta)$ ({prf:ref}`prop-proportional-independence-properties`(1)).
:::

(sec-blocks-of-different-size)=
## Blocks of frequencies of very different size

A sequence of finite sets of integers can be turned into one infinite set if the sets are multiplied by integers that grow fast. A
multiplication changes neither the colouring number nor the constants. If the growth is fast enough, then one rotation can serve all blocks
at the same time: a point of the circle that is suitable for the first blocks has to be moved only a little to be suitable for the next one.

:::{prf:lemma} One rotation for all blocks
:label: lem-patching-scaled-blocks

Let $F_1,F_2,\dots$ be nonempty finite sets of nonzero integers, let $D_j=\max_{m\in F_j}|m|$, and let $\delta_1,\delta_2,\dots$ be positive
real numbers. Let $q_1,q_2,\dots$ be positive integers with

$$
q_j>q_iD_i\qquad\text{and}\qquad q_j\geq\frac{2^{j-i}q_iD_i}{2\delta_i}\qquad\text{for }1\le i<j .
$$ (eq-growth-of-the-multipliers)

Such integers can be chosen one after the other, with $q_1=1$.

1. If $i<j$, $m\in F_i$, and $n\in F_j$, then $|q_im|<|q_jn|$. In particular the sets $q_jF_j$ are pairwise disjoint.
1. For every sequence $(s_j)$ in $\mathbb{T}$ there is $t\in\mathbb{T}$ with

   $$
     \|mq_jt-ms_j\|\le\delta_j\qquad(j\geq1,\ m\in F_j) .
   $$
:::

:::{prf:proof}
(1) We have $|q_im|\le q_iD_i<q_j\le|q_jn|$.

(2) Let $x_0=0$. For $j\geq1$ the real numbers $x$ with $q_jx+\mathbb{Z}=s_j$ form a coset of $\frac1{q_j}\mathbb{Z}$. So one can choose
successively real numbers $x_1,x_2,\dots$ with $q_jx_j+\mathbb{Z}=s_j$ and $|x_j-x_{j-1}|\le\frac1{2q_j}$. By
{eq}`eq-growth-of-the-multipliers` we have $\frac1{2q_l}\le2^{j-l}\delta_j/(q_jD_j)$ for $l>j\geq1$. So the sequence $(x_j)$ converges. Let
$x$ be its limit. Then

$$
|x-x_j|\le\sum_{l>j}\frac1{2q_l}\le\frac{\delta_j}{q_jD_j}\sum_{l>j}2^{j-l}=\frac{\delta_j}{q_jD_j}
$$

for $j\geq1$. Let $t=x+\mathbb{Z}$. For $m\in F_j$ we have $mq_jx_j+\mathbb{Z}=ms_j$, and hence $\|mq_jt-ms_j\|\le|m|q_j|x-x_j|\le
D_jq_j\cdot\delta_j/(q_jD_j)=\delta_j$.
:::

:::{prf:proposition} Unions of scaled blocks
:label: prop-union-of-scaled-blocks

Let $F_j$, $\delta_j$, and $q_j$ for $j\geq1$ be as in {prf:ref}`lem-patching-scaled-blocks`, with {eq}`eq-growth-of-the-multipliers`, and
let $E_J=\bigcup_{j\geq J}q_jF_j$ for $J\geq1$.

1. We have $\chi(E_1)\geq\chi(F_j)$ for all $j\geq1$. The set $E_1$ is an infinite set of nonzero integers, and $E_1\setminus E_J$ is finite
   for every $J\geq1$.
1. We have $c(E_J)\geq\inf_{j\geq J}\big(c(F_j)-2\pi\delta_j\big)$ for every $J\geq1$.
1. For every family $(y_n)_{n\in E_1}$ in $\mathbb{T}$ there is $t\in\mathbb{T}$ with

   $$
     \|nt-y_n\|\le\mu(L(F_j))+\delta_j\qquad(j\geq1,\ n\in q_jF_j) .
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`prop-quasi-independent-colouring-number`(2) and (4) we have $\chi(E_1)\geq\chi(q_jF_j)=\chi(F_j)$. The sets $q_jF_j$ are
nonempty, finite, and pairwise disjoint.

(2) Let $F\subseteq E_J$ be finite and nonempty, and let $(a_n)_{n\in F}$ be complex numbers with $\sum_n|a_n|=1$. For $j\geq J$ let
$A_j=\sum_{n\in F\cap q_jF_j}|a_n|$, so that $\sum_{j\geq J}A_j=1$. Let $a_{q_jm}=0$ for $m\in F_j$ with $q_jm\notin F$. By the definition
of $c(F_j)$ there is $s_j\in\mathbb{T}$ with

$$
\operatorname{Re}\sum_{m\in F_j}a_{q_jm}e(ms_j)\geq c(F_j)A_j .
$$

This is also true for $A_j=0$. For $j<J$ let $s_j=0$. Let $t$ be the point of {prf:ref}`lem-patching-scaled-blocks`(2) for the sequence
$(s_j)$. Then $|e(q_jmt)-e(ms_j)|\le2\pi\delta_j$ for $m\in F_j$, and so

$$
\operatorname{Re}\sum_{n\in F}a_ne(nt)\geq\sum_{j\geq J}\big(c(F_j)-2\pi\delta_j\big)A_j\geq\inf_{j\geq J}\big(c(F_j)-2\pi\delta_j\big) .
$$

Hence $c(F)$ is at least the number on the right, and so is $c(E_J)$, which is the infimum of the numbers $c(F)$.

(3) By {prf:ref}`prop-character-radius-relations`(2) for each $j$ there is $s_j\in\mathbb{T}$ with $\|ms_j-y_{q_jm}\|\le\mu(L(F_j))$ for all
$m\in F_j$. The point $t$ of {prf:ref}`lem-patching-scaled-blocks`(2) for the sequence $(s_j)$ has the required property.
:::

The next lemma replaces an abstract group of integer relations by the relations between integers. The integers have more relations than the
given group, but not more signed relations.

:::{prf:lemma} Integers with given signed relations
:label: lem-integers-with-given-signed-relations

Let $m\geq1$, and let $M$ be a primitive subgroup of $\mathbb{Z}^m$ that contains no $e_i$ and no $e_i-e_j$ with $i\neq j$. This holds, for
example, if $M$ is primitive and $R(M)>\sqrt2$. Let $\theta>0$. There are distinct nonzero integers $n_1,\dots,n_m$ with the following
properties. Let $F=\{n_1,\dots,n_m\}$, and identify $\mathbb{Z}^F$ with $\mathbb{Z}^m$ by means of the numbering of $F$.

1. We have $M\subseteq L(F)$, and $M$ and $L(F)$ have the same signed relations. In particular $\chi(F)=\chi(M)$.
1. For every $y\in\mathbb{T}^m$ there is $t\in\mathbb{T}$ with $\|n_it-y_i\|\le\mu(M)+\theta$ for $1\le i\le m$. In other words,
   $\mu(L(F))\le\mu(M)+\theta$.
:::

:::{prf:proof}
The vectors $e_i$ and $e_i-e_j$ have the norms $1$ and $\sqrt2$, and a nonzero element $x$ of $M$ satisfies $|x|\geq R(M)$, because
$\mathbb{Z}x$ has the determinant $|x|$. So the condition $R(M)>\sqrt2$ is sufficient.

Since $e_1\notin M$, we have $M\neq\mathbb{Z}^m$. By {prf:ref}`prop-primitive-subgroups`(1) a basis of $M$ can be extended to a basis of
$\mathbb{Z}^m$. So there are $q\geq1$ and a surjective homomorphism $\pi\colon\mathbb{Z}^m\to\mathbb{Z}^q$ with the kernel $M$. Let
$v_i=\pi(e_i)=(v_{i,1},\dots,v_{i,q})$, and let $\sigma=\sum_i|v_i|_1$. We have $v_i\neq0$ for all $i$, and so $\sigma\geq m\geq1$. Let $P$
be an integer with $P>\sigma$ and $P\geq1+\sigma/(2\theta)$, and let

$$
n_i=\sum_{l=1}^qv_{i,l}P^l\qquad(1\le i\le m) .
$$

(1) Let $b\in\mathbb{Z}^m$, and let $u=\pi(b)=\sum_ib_iv_i$. Then $\sum_ib_in_i=\sum_lu_lP^l$. If $b\in M$, then $u=0$ and $\sum_ib_in_i=0$.
Conversely, let $b_i\in\{-1,0,1\}$ for all $i$ and $\sum_ib_in_i=0$. Then $|u_l|\le\sigma<P$ for all $l$. If $u\neq0$, let $l$ be the least
index with $u_l\neq0$. Then $P^{l+1}$ divides $u_lP^l$, and so $P$ divides $u_l$. This is a contradiction to $0<|u_l|<P$. So $u=0$ and $b\in
M$. For $b=e_i$ and for $b=e_i-e_j$ with $i\neq j$ this shows that the integers $n_i$ are different from $0$ and distinct. So $F$ has $m$
elements, $M\subseteq L(F)$, and the signed relations are the same. The last claim follows from
{prf:ref}`prop-quasi-independent-colouring-number`(1).

(2) Let $y\in\mathbb{T}^m$. By {prf:ref}`prop-character-radius-relations`(1) there is $z\in\mathbb{T}^m$ with $\sum_ib_iz_i=0$ for all $b\in
M$ and with $\|y_i-z_i\|\le\mu(M)$ for all $i$. The homomorphism $\mathbb{Z}^m\to\mathbb{T}$, $b\mapsto\sum_ib_iz_i$, vanishes on the kernel
of $\pi$. So there is $x\in\mathbb{T}^q$ with $\sum_ib_iz_i=\sum_l\pi(b)_lx_l$ for all $b$, and in particular $z_i=\sum_lv_{i,l}x_l$. Let
$t_0=0$, and choose successively real numbers $t_1,\dots,t_q$ with $P^lt_l+\mathbb{Z}=x_l$ and $|t_l-t_{l-1}|\le\frac1{2P^l}$. Let
$t=t_q+\mathbb{Z}$. For $1\le l\le q$ we have

$$
\|P^lt-x_l\|\le P^l|t_q-t_l|\le P^l\sum_{h>l}\frac1{2P^h}=\frac1{2(P-1)} .
$$

Since $n_it-z_i=\sum_lv_{i,l}(P^lt-x_l)$, it follows that $\|n_it-z_i\|\le|v_i|_1/(2(P-1))\le\sigma/(2(P-1))\le\theta$. This proves the
first claim of (2), and the second one is the same statement by {prf:ref}`prop-character-radius-relations`(2).
:::

(sec-forms-of-the-partition-problem)=
## Equivalent forms of the partition problem

The assertions of the next theorem are all true or all false. The theorem does not say which of the two is the case. Item (7) is the
partition problem, and item (1) is its quantitative form. By items (2), (3), and (4) it is enough to look at finite sets whose relations are
long in a strong sense. In items (5), (6), and (8) the assertion is made for smaller classes of infinite sets.

:::{prf:theorem} Forms of the partition problem
:label: thm-quasi-independent-partition-forms

The following assertions are equivalent.

1. For every real number $C\geq1$ there is a number $k$ with $\chi(F)\le k$ for all finite sets $F$ of nonzero integers with $C(F)\le C$.
1. There are numbers $C_*>1$ and $k$ with $\chi(F)\le k$ for all finite sets $F$ of nonzero integers with $C(F)\le C_*$.
1. There are numbers $\varepsilon>0$ and $k$ with $\chi(F)\le k$ for all finite sets $F$ of nonzero integers with $c(F)>1-\varepsilon$.
1. There are numbers $B$ and $k$ with $\chi(M)\le k$ for all $m\geq1$ and all primitive subgroups $M$ of $\mathbb{Z}^m$ with $R(M)\geq B$.
1. Let $E$ be an infinite set of nonzero integers such that for every $\varepsilon>0$ there is a finite set $S\subseteq E$ with
   $C(E\setminus S)\le1+\varepsilon$. Then $E$ is a union of finitely many quasi-independent sets.
1. Every interpolation set of nonzero integers is a union of finitely many quasi-independent sets.
1. Every Sidon set of nonzero integers is a union of finitely many quasi-independent sets.
1. There is a number $b>0$ with the following property. Let $E$ be a set of nonzero integers, and let $\rho\colon E\to(0,b]$ be a function
   such that $\{n\in E:\rho(n)>r\}$ is finite for every $r>0$, and such that for every family $(y_n)_{n\in E}$ in $\mathbb{T}$ there is
   $t\in\mathbb{T}$ with $\|nt-y_n\|\le\rho(n)$ for all $n\in E$. Then $E$ is a union of finitely many quasi-independent sets.

The implications from (3) to (4) and from (8) to (3) rest on {prf:ref}`thm-lattice-covering-energy`, which is stated there without proof.
The equivalence of (1), (2), (3), (5), and (7), the implication from (4) to these assertions, and the implications from these assertions to
(6) and from (6) to (8) do not use that theorem.
:::

:::{prf:proof}
*(1) implies (2), and (2) implies (3).* The first implication is trivial. Let $C_*$ and $k$ be as in (2), and let $\varepsilon=1-1/C_*$. If
$c(F)>1-\varepsilon$, then $1/C(F)\geq c(F)>1/C_*$ by {prf:ref}`prop-sidon-constant-elementary`(1), and so $C(F)<C_*$ and $\chi(F)\le k$.

*(3) implies (1).* Let $\varepsilon$ and $k$ be as in (3). We may assume that $\varepsilon\le1$. Let $H$ be an integer with
$H\geq4/\varepsilon$, and let $\beta=\varepsilon/8$. Let $F$ be a finite set of nonzero integers with the property $\mathrm{PP}_H(1-\beta)$.
By {prf:ref}`lem-proportional-independence-sidon-constant`

$$
c(F)\geq\Big(1-\frac1H\Big)(1-\beta)-\beta\geq1-\frac1H-2\beta\geq1-\frac\varepsilon2>1-\varepsilon ,
$$

and so $\chi(F)\le k$. Now let $C\geq1$, and let $\gamma=10^{-11}C^{-2}H^{-3}$. By {prf:ref}`prop-amplification-of-colouring-numbers`(2) the
numbers $\chi(F)$ are bounded for the finite sets $F$ of nonzero integers with the property $\mathrm{PP}_H(\gamma)$. By
{prf:ref}`thm-weighted-independent-extraction`(2) this property holds for every finite set $F$ of nonzero integers with $C(F)\le C$. This
proves (1).

*(1) implies (7).* Let $E$ be a Sidon set of nonzero integers. Then $C(E)\geq1$ by {prf:ref}`prop-sidon-constant-elementary`(1). Let $k$ be
the number in (1) for $C=C(E)$. For every finite set $F\subseteq E$ we have $C(F)\le C(E)$ by {prf:ref}`prop-sidon-constant-elementary`(2),
and so $\chi(F)\le k$. Hence $\chi(E)\le k$ by {prf:ref}`prop-quasi-independent-colouring-number`(3).

*(7) implies (5) and (6).* Let $E$ be as in (5). There is a finite set $S\subseteq E$ with $C(E\setminus S)\le2$, so that $E\setminus S$ is
a Sidon set. If finitely many characters are added to a Sidon set, then the result is a Sidon set by
{prf:ref}`prop-sidon-constant-elementary`(3). So $E$ is a Sidon set, and (7) applies to it. Interpolation sets are Sidon sets by
{prf:ref}`prop-interpolation-sets-are-sidon`(2), so that (7) implies (6).

*(5) implies (3).* Suppose that (3) is false. Then for every $j\geq1$ there is a finite set $F_j$ of nonzero integers with $c(F_j)>1-2^{-j}$
and $\chi(F_j)>j$. It is not empty, because $\chi(\varnothing)=1$. Let $\delta_j=2^{-j}/(2\pi)$, let $q_j$ be integers with
{eq}`eq-growth-of-the-multipliers`, and let $E_J$ be the sets of {prf:ref}`prop-union-of-scaled-blocks`. By item (2) of that proposition,
$c(E_J)\geq1-2^{1-J}$. So $C(E_J)\le1/c(E_J)\le1/(1-2^{1-J})$ for $J\geq2$, by {prf:ref}`prop-sidon-constant-elementary`(1). This bound
tends to $1$ for $J\to\infty$, and $E_1\setminus E_J$ is finite. So the set $E_1$ satisfies the hypothesis of (5). But
$\chi(E_1)\geq\chi(F_j)>j$ for all $j$. So (5) is false. This argument does not use the character radius, and so it does not use
{prf:ref}`thm-lattice-covering-energy`.

*(4) implies (3).* Let $B$ and $k$ be as in (4). We may assume that $B\geq1$. Let $\varepsilon=4/(\pi\mathrm{e}B^4)$, and let $F$ be a
finite set of nonzero integers with $c(F)>1-\varepsilon$. If $F=\varnothing$, then $\chi(F)=1$. Let $F\neq\varnothing$, and let
$\xi=1-c(F)<\varepsilon$ be its real-part deficit ({prf:ref}`def-sidon-deficits`). If $\xi=0$, then $L(F)=\{0\}$ by
{prf:ref}`prop-sidon-relation-determinant`(1), and $\chi(F)=1$. If $\xi>0$, then {prf:ref}`prop-sidon-relation-determinant`(2) for the pair
$(L(F),\sqrt{\xi/8})$ gives

$$
R(L(F))^4\geq\frac1{2\pi\mathrm{e}}\cdot\frac8\xi=\frac4{\pi\mathrm{e}\,\xi}>\frac4{\pi\mathrm{e}\,\varepsilon}=B^4 .
$$

The subgroup $L(F)$ of $\mathbb{Z}^F$ is primitive: if $a\geq1$ is an integer and $ab\in L(F)$, then $a\sum_nb_nn=0$ and so $b\in L(F)$.
Hence $\chi(F)=\chi(L(F))\le k$ by {prf:ref}`prop-quasi-independent-colouring-number`(1). The two items of
{prf:ref}`prop-sidon-relation-determinant` that we have used do not rest on {prf:ref}`thm-lattice-covering-energy`.

*(6) implies (8).* We show that $b=\frac1{10}$ has the property in (8). Let $E$ and $\rho$ be as in (8) for this $b$, and let $\varphi\colon
E\to\mathbb{C}$ be a function with $|\varphi|=1$. For $n\in E$ let $y_n\in\mathbb{T}$ be the point with $e(y_n)=\varphi(n)$, and let $t$ be
a point as in (8). Then $|\varphi(n)-e(nt)|\le2\pi\rho(n)\le\frac{2\pi}{10}<1$ for all $n\in E$. So the hypothesis of
{prf:ref}`prop-approximate-interpolation` holds with $B=1$ and $q=\frac\pi5$, where the sum has only one term. Hence $E$ is an interpolation
set, and (6) applies to it.

*(3) implies (4).* Let $\varepsilon$ and $k$ be as in (3). We may assume that $\varepsilon\le1$. Let $B=32/\sqrt\varepsilon$, and let $M$ be
a primitive subgroup of $\mathbb{Z}^m$ with $R(M)\geq B$, where $m\geq1$. By {prf:ref}`thm-character-radius-determinant`, which rests on
{prf:ref}`thm-lattice-covering-energy`, we have

$$
\mu(M)\le\frac\pi{R(M)}\le\frac{\pi\sqrt\varepsilon}{32}<\frac{\sqrt\varepsilon}{10} .
$$

Since $B>\sqrt2$, we can use {prf:ref}`lem-integers-with-given-signed-relations` with $\theta=\sqrt\varepsilon/10$. It gives a set $F$ of
$m$ nonzero integers with $\chi(F)=\chi(M)$ and $\mu(L(F))\le\sqrt\varepsilon/5$. By {prf:ref}`lem-deficit-from-approximation`

$$
1-c(F)\le2\pi^2\mu(L(F))^2\le\frac{2\pi^2}{25}\,\varepsilon<\varepsilon .
$$

So $\chi(M)=\chi(F)\le k$.

*(8) implies (3).* Suppose that (3) is false, and let $b>0$. We show that $b$ does not have the property in (8). For every $j\geq1$ there is
a finite set $F_j$ of nonzero integers with $\chi(F_j)>j$ and with

$$
\pi\Big(\frac{\pi\mathrm{e}}4\,(1-c(F_j))\Big)^{1/4}\le2^{-j-1}b .
$$

By {prf:ref}`prop-sidon-relation-determinant`(3), which rests on {prf:ref}`thm-lattice-covering-energy`, we have $\mu(L(F_j))\le2^{-j-1}b$.
Let $\delta_j=2^{-j-1}b$, let $q_j$ be integers with {eq}`eq-growth-of-the-multipliers`, and let $E=E_1=\bigcup_jq_jF_j$. The sets $q_jF_j$
are pairwise disjoint, and we put $\rho(n)=2^{-j}b$ for $n\in q_jF_j$. Then $0<\rho(n)\le b$, and $\{n\in E:\rho(n)>r\}$ is finite for every
$r>0$. By {prf:ref}`prop-union-of-scaled-blocks`(3) for every family $(y_n)$ there is $t$ with $\|nt-y_n\|\le\rho(n)$ for all $n\in E$. But
$\chi(E)\geq\chi(F_j)>j$ for all $j$, and so $E$ is not a union of finitely many quasi-independent sets.

The implications that we have proved connect all eight assertions: the cycles are (1), (2), (3), (1); (1), (7), (5), (3); (3), (4), (3); and
(7), (6), (8), (3).
:::

The proof shows that for every number $b$ with $0<b\le\frac1{10}$ the property in item (8) for this one number is equivalent to the
assertions of the theorem. A set $E$ as in (8) for such a number $b$ satisfies the hypothesis of (6). If $E$ is infinite, then it also
satisfies the hypothesis of (5). Indeed, let $0<r<\frac14$, let $S$ be the finite set $\{n\in E:\rho(n)>r\}$, let $F\subseteq E\setminus S$
be finite and nonempty, and let $(a_n)_{n\in F}$ be complex numbers with $\sum_n|a_n|=1$. Choose $y_n\in\mathbb{T}$ with $a_ne(y_n)=|a_n|$
for $n\in F$, and a point $t$ for these phases. Then $\operatorname{Re}\sum_na_ne(nt)\geq\cos(2\pi r)$. Hence $C(E\setminus
S)\le1/c(E\setminus S)\le1/\cos(2\pi r)$, and this tends to $1$ for $r\to0$. So the assertions of the theorem hold already if the conclusion
of (5) and (6) is true for all sets that satisfy the hypotheses of (5), of (6), and of (8) for one $b$ at the same time.

:::{prf:corollary} Quasi-independent subsets of proportional size
:label: cor-partition-and-proportional-extraction

The following assertions are equivalent to each other and to the assertions of {prf:ref}`thm-quasi-independent-partition-forms`.

1. For every $\delta$ with $0<\delta\le1$ there is a number $k$ with $\chi(F)\le k$ for every finite set $F$ of nonzero integers with the
   following property: every set $A\subseteq F$ has a quasi-independent subset with at least $\delta|A|$ elements.
1. Let $E$ be a set of nonzero integers for which there is $\delta>0$ such that every finite set $A\subseteq E$ has a quasi-independent
   subset with at least $\delta|A|$ elements. Then $E$ is a union of finitely many quasi-independent sets.

The equivalence with the assertions (1), (2), (3), (5), and (7) of that theorem does not use {prf:ref}`thm-lattice-covering-energy`. The
equivalence with its assertions (4), (6), and (8) rests on {prf:ref}`thm-lattice-covering-energy`, which is stated there without proof.
:::

:::{prf:proof}
We prove that assertion (1) of {prf:ref}`thm-quasi-independent-partition-forms` implies (1), that (1) implies (2), and that (2) implies
assertion (7) of that theorem.

Suppose that assertion (1) of the theorem holds, and let $F$ have the property in (1) for $\delta$. Let $A\subseteq F$. There is a
quasi-independent set $A'\subseteq A$ with $|A'|\geq\delta|A|$. We have $C(A')\le3\sqrt3$ by {prf:ref}`prop-dissociated-sets-are-sidon`(1).
By {prf:ref}`thm-weighted-independent-extraction`(1) with $L=2$ and $C=3\sqrt3$ the set $A'$ has a $2$-independent subset with at least
$10^{-5}\cdot\frac1{27}\cdot\frac14|A'|$ elements. This number is at least $\theta|A|$ for $\theta=10^{-5}\delta/108$. Since this holds for
all $A\subseteq F$, the set $F$ has the property $\mathrm{PP}_1(\theta/2^{17})$ by {prf:ref}`lem-independent-extraction-from-levels` with
$H=1$. By {prf:ref}`prop-weighted-quasi-independence-sidon` the number $C(F)$ is at most $3\sqrt6\,(\theta/2^{17})^{-3/2}$, which depends
only on $\delta$. So the numbers $\chi(F)$ for these sets $F$ are bounded.

Suppose that (1) holds, and let $E$ and $\delta$ be as in (2). We may assume that $\delta\le1$. Every finite set $F\subseteq E$ has the
property in (1), so that $\chi(F)\le k$ with a number $k$ that does not depend on $F$. Hence $\chi(E)\le k$ by
{prf:ref}`prop-quasi-independent-colouring-number`(3).

Suppose that (2) holds, and let $E$ be a Sidon set of nonzero integers. Let $C=C(E)$, which is at least $1$ by
{prf:ref}`prop-sidon-constant-elementary`(1). By {prf:ref}`thm-weighted-independent-extraction`(1) with $L=1$ every finite set $A\subseteq
E$ has a quasi-independent subset with at least $10^{-5}C^{-2}|A|$ elements. So $E$ is a union of finitely many quasi-independent sets by
(2).
:::

(sec-minimal-uncolourable-relations)=
## Groups of relations without a colouring

Let $M_0$ be a group of integer relations that has no $k$-colouring. We remove coordinates as long as this property remains, and keep only
what the signed relations span. The resulting group has a large rank, and this is also true for its projections to all sets of coordinates.
The proof divides a set of coordinates on which the rank is too small into $k$ classes by means of the Rado–Horn theorem.

:::{prf:proposition} Minimal groups of relations without a $k$-colouring
:label: prop-minimal-uncolourable-lattice

Let $k\geq1$ and $m\geq1$ be integers, and let $M_0$ be a primitive subgroup of $\mathbb{Z}^m$ with $\chi(M_0)>k$. There are a nonempty set
$J\subseteq\{1,\dots,m\}$ and a primitive subgroup $M$ of $\mathbb{Z}^J$ with the following properties.

1. We have $M\subseteq M_0[J]$, and the groups $M$ and $M_0[J]$ have the same signed relations. The space $\operatorname{span}M$ is spanned
   by these signed relations. Moreover $R(M)\geq R(M_0)$.
1. We have $\chi(M)>k$, and $\chi(M[J'])\le k$ for every proper subset $J'$ of $J$.
1. For $I\subseteq J$ let $\operatorname{pr}_I\colon\mathbb{R}^J\to\mathbb{R}^I$ be the coordinate projection. Then

   $$
     \operatorname{rank}\,\operatorname{pr}_I(M)>\Big(1-\frac1k\Big)|I|\qquad\text{for every nonempty set }I\subseteq J .
   $$
:::

:::{prf:proof}
*The construction.* Let $J\subseteq\{1,\dots,m\}$ be minimal with respect to inclusion among the sets with $\chi(M_0[J])>k$. The set
$\{1,\dots,m\}$ is one of these sets, and so $J$ exists. We have $J\neq\varnothing$, because $\chi(\{0\})=1$. Let $U$ be the subspace of
$\mathbb{R}^J$ that is spanned by the signed relations of $M_0[J]$, and let $M=\mathbb{Z}^J\cap U$. By
{prf:ref}`prop-primitive-subgroups`(1) the group $M$ is primitive in $\mathbb{Z}^J$.

If $a\geq1$ is an integer, $x\in\mathbb{Z}^J$, and $ax\in M_0[J]$, then $x\in M_0$, because $M_0$ is primitive in $\mathbb{Z}^m$. So
$M_0[J]$ is primitive in $\mathbb{Z}^J$, and $M_0[J]=\mathbb{Z}^J\cap\operatorname{span}M_0[J]\supseteq\mathbb{Z}^J\cap U=M$, again by
{prf:ref}`prop-primitive-subgroups`(1). By construction $M$ contains the signed relations of $M_0[J]$. So $M$ and $M_0[J]$ have the same
signed relations, and these span $U=\operatorname{span}M$. Since $M\subseteq M_0$, we have $R(M)\geq R(M_0)$
({prf:ref}`prop-least-normalised-determinant`(1)). This proves (1).

A colouring of a group depends only on its signed relations. So $\chi(M)=\chi(M_0[J])>k$. If $J'$ is a proper subset of $J$, then
$M[J']\subseteq M_0[J']$, and $\chi(M[J'])\le\chi(M_0[J'])\le k$ by the minimality of $J$. This proves (2).

*The ranks.* For $S\subseteq J$ let $r(S)=\operatorname{rank}\operatorname{pr}_S(M)$. This is the dimension of $\operatorname{pr}_S(U)$,
because $\operatorname{pr}_S(M)$ is a subgroup of $\mathbb{Z}^S$ that spans $\operatorname{pr}_S(U)$. In particular $r(\varnothing)=0$.
Suppose that (3) is false. Among the nonempty sets $I\subseteq J$ with $r(I)\le(1-\frac1k)|I|$ let $I$ be one with the least number of
elements. Let $V=\operatorname{pr}_I(U)$ and $r=r(I)=\dim V$. Let $P$ be the orthogonal projection of $\mathbb{R}^I$ onto the orthogonal
complement of $V$, and let $f_i=Pe_i$ for $i\in I$. For $S\subseteq I$ let $d(S)$ be the dimension of the space spanned by the vectors $f_i$
with $i\in S$. This space is $P(\mathbb{R}^S)$, and the kernel of $P$ on $\mathbb{R}^S$ is $\mathbb{R}^S\cap V$. The space $\mathbb{R}^S\cap
V$ is the kernel of the map $\operatorname{pr}_{I\setminus S}$ on $V$, whose image is $\operatorname{pr}_{I\setminus S}(U)$. Hence

$$
d(S)=|S|-\dim(\mathbb{R}^S\cap V)=|S|-r+r(I\setminus S) .
$$

We claim that $|S|\le k\,d(S)$ for all $S\subseteq I$. This is trivial for $S=\varnothing$. For $S=I$ we have $d(I)=|I|-r\geq\frac1k|I|$. If
$\varnothing\neq S\neq I$, then the set $I\setminus S$ is nonempty and has fewer elements than $I$, and so $r(I\setminus
S)>(1-\frac1k)|I\setminus S|$. Hence

$$
d(S)\geq|S|-\Big(1-\frac1k\Big)|I|+\Big(1-\frac1k\Big)\big(|I|-|S|\big)=\frac1k|S| .
$$

By the Rado–Horn theorem ({prf:ref}`cor-rado-horn`) $I$ is the union of pairwise disjoint sets $I_1,\dots,I_k$ such that the family
$(f_i)_{i\in I_l}$ is linearly independent for each $l$. If $x\in\mathbb{R}^{I_l}\cap V$, then $\sum_{i\in I_l}x_if_i=Px=0$, and so $x=0$.
Hence $\mathbb{R}^{I_l}\cap V=\{0\}$ for $1\le l\le k$.

Since $J\setminus I$ is a proper subset of $J$, the group $M[J\setminus I]$ has a $k$-colouring $c'$. Let $c\colon J\to\{1,\dots,k\}$ be the
map with $c=c'$ on $J\setminus I$ and with $c=l$ on $I_l$ for $1\le l\le k$. Let $x$ be a signed relation of $M$ on whose support $c$ has a
constant value $l$. Then $\operatorname{pr}_I(x)\in V\cap\mathbb{R}^{I_l}=\{0\}$. So $x\in M[J\setminus I]$, and $c'$ is constant on
$\operatorname{supp}x$. This is a contradiction, because $c'$ is a $k$-colouring of $M[J\setminus I]$. Hence $c$ is a $k$-colouring of $M$,
in contradiction to $\chi(M)>k$. This proves (3).
:::

For $I=J$ item (3) says that $M$ is the group of the integral solutions of fewer than $|J|/k$ linear equations in $|J|$ unknowns. By
{prf:ref}`prop-quasi-independent-colouring-number`(6) every signed relation of $M$ has at least $R(M_0)^2$ nonzero entries. The proposition
shows that it is enough to test assertion (4) of {prf:ref}`thm-quasi-independent-partition-forms` on special groups: if $B$ and $k$ are
numbers such that no primitive subgroup $M$ of a group $\mathbb{Z}^J$ with $R(M)\geq B$ has the properties (2) and (3) and is spanned over
$\mathbb{Q}$ by its signed relations, then $\chi(M_0)\le k$ for all primitive subgroups $M_0$ of $\mathbb{Z}^m$ with $R(M_0)\geq B$ and all
$m\geq1$.

The next proposition can be applied to every coordinate $j\in J$ of the group $M$ in {prf:ref}`prop-minimal-uncolourable-lattice`, if
$e_j\notin M$.

:::{prf:proposition} Relations through an added coordinate
:label: prop-reinsertion-relations

Let $k\geq1$ be an integer, let $I$ be a finite set, let $M$ be a subgroup of $\mathbb{Z}^I$ with $\chi(M)>k$, let $j\in I$ with $e_j\notin
M$, and let $c$ be a $k$-colouring of $M[I\setminus\{j\}]$. For every $l\in\{1,\dots,k\}$ there is a signed relation $x^{(l)}$ of $M$ with
$x^{(l)}_j=1$ such that the set $S_l=\operatorname{supp}x^{(l)}\setminus\{j\}$ is nonempty and contained in $c^{-1}(l)$. Let
$x^{(1)},\dots,x^{(k)}$ be such relations, and let $s_l=|S_l|$.

1. The sets $S_1,\dots,S_k$ are pairwise disjoint, and $s_l+1\geq R(M)^2$ for all $l$. So

   $$
     |I|\geq1+\sum_{l=1}^ks_l\geq1+k\big(\lceil R(M)^2\rceil-1\big) .
   $$
1. The vectors $x^{(1)},\dots,x^{(k)}$ are linearly independent, their matrix of inner products has the determinant
   $\prod_ls_l\cdot\big(1+\sum_l\frac1{s_l}\big)$, and

   $$
     R(M)^{2k}\le\Big(\prod_{l=1}^ks_l\Big)\Big(1+\sum_{l=1}^k\frac1{s_l}\Big) .
   $$
:::

:::{prf:proof}
Let $l\in\{1,\dots,k\}$, and extend $c$ to a map $c_l$ on $I$ by $c_l(j)=l$. This is not a $k$-colouring of $M$. So there is a signed
relation $x$ of $M$ such that $c_l$ is constant on $\operatorname{supp}x$. If $x_j=0$, then $x$ would be a signed relation of
$M[I\setminus\{j\}]$ on whose support $c$ is constant. So $x_j\in\{-1,1\}$, and $c_l$ has the value $l$ on $\operatorname{supp}x$. We put
$x^{(l)}=x_jx$. Then $x^{(l)}_j=1$ and $S_l\subseteq c^{-1}(l)$. Since $e_j\notin M$, the set $S_l$ is not empty.

(1) The sets $c^{-1}(l)$ are pairwise disjoint, and so are the sets $S_l$. The relation $x^{(l)}$ has $s_l+1$ nonzero entries, and so
$s_l+1\geq R(M)^2$ by {prf:ref}`prop-quasi-independent-colouring-number`(6). Since $s_l$ is an integer, $s_l\geq\lceil R(M)^2\rceil-1$. The
inequalities for $|I|$ follow.

(2) We have $\langle x^{(l)},x^{(l)}\rangle=s_l+1$, and $\langle x^{(l)},x^{(l')}\rangle=1$ for $l\neq l'$, because the supports of these
two vectors have only $j$ in common. So the matrix of the inner products is $A=D+uu^{\mathsf T}$, where $D$ is the diagonal matrix with the
entries $s_1,\dots,s_k$ and $u$ is the column with all entries $1$. Consider the matrix

$$
N=\begin{pmatrix}1&-u^{\mathsf T}\\u&D\end{pmatrix}
$$

with $k+1$ rows. If the first row is subtracted from each of the other rows, then the first column becomes $(1,0,\dots,0)$ and the block $D$
becomes $A$. So $\det N=\det A$. If the column that contains $s_l$ is multiplied by $1/s_l$ and subtracted from the first column, for
$l=1,\dots,k$, then $N$ becomes an upper triangular matrix with the diagonal entries $1+\sum_l1/s_l,s_1,\dots,s_k$. So $\det A=\det
N=\prod_ls_l\cdot(1+\sum_l1/s_l)$. This is positive, and hence the vectors $x^{(l)}$ are linearly independent. They are a basis of a
subgroup $G$ of $M$ of the rank $k$ with $(\det G)^2=\det A$. By the definition of $R(M)$ we have $R(M)\le(\det G)^{1/k}$, and this is the
claim.
:::

(sec-labels-on-the-leaves-of-a-tree)=
## Labels on the leaves of a tree

A set with a large colouring number has to contain, for every colouring with few colours, a signed relation with only one colour. A natural
plan for a construction is adaptive. At each step one introduces a few free elements, asks how a colouring divides them, and continues in a
way that depends on the answer. The elements that are obtained in the end belong to the leaves of a tree, whose branches are the possible
sequences of answers. The results of this section show that such a construction does not lead to sets with a bounded Sidon constant if the
number $q$ of the possible answers at each step is large compared with the number $s$ of the free coordinates at each step, in the sense
that $s\log(q)/q$ is small and the coefficients are bounded.

:::{prf:definition} Labels on the leaves of a tree
:label: def-tree-labelling

A *finite rooted tree* is a finite set of nodes with the following structure. One node is the *root*, and every other node $v$ has exactly
one *parent*, which is a node, such that from every node one comes to the root by passing to the parent a finite number of times. A node is
a *child* of its parent. A node without a child is a *leaf*, and the other nodes are *internal*. A leaf $\lambda$ lies *below* an internal
node $v$ if one comes from $\lambda$ to $v$ by passing to the parent a finite number of times.

Let $q\geq1$ and $s\geq1$ be integers, let $B\geq1$ be a real number, and let $\Gamma$ be an abelian group. A *labelling of type $(q,s,B)$*
in $\Gamma$ consists of

1. a finite rooted tree in which every internal node has at least $q$ children, with the set $\Lambda$ of leaves;
1. pairwise disjoint finite sets $Q_v$ for the internal nodes $v$, each with at most $s$ elements, with the union $Q$;
1. vectors $y_\lambda\in\mathbb{Z}^Q$ for $\lambda\in\Lambda$ with $|y_{\lambda,i}|\le B$ for all $i\in Q$, and with $y_{\lambda,i}=0$ for
   $i\in Q_v$ if $\lambda$ does not lie below $v$;
1. a homomorphism $\Phi\colon\mathbb{Z}^Q\to\Gamma$.

The *label* of the leaf $\lambda$ is the element $g_\lambda=\Phi(y_\lambda)$ of $\Gamma$.
:::

The labels need not be distinct. So we use the independence of families in the sense of {prf:ref}`def-proportional-independence`(2). The
first step is a statement on trees alone. It finds a set $D$ of leaves that have together few ancestors in comparison with the number of the
leaves in $D$. Indeed, every internal node with a leaf of $D$ below it contributes at least $\log2$ to the sum in the next lemma, so that
there are fewer than $L|D|/\log2$ such nodes, and $L$ is small if $q$ is large.

:::{prf:lemma} Many leaves with few ancestors
:label: lem-leaves-with-few-ancestors

Let $q\geq3$ be an integer, and let $L=100\,\frac{\log q}q$. In every finite rooted tree in which every internal node has at least $q$
children there is a nonempty set $D$ of leaves with

$$
\sum_v\log(1+d_v)<L|D| ,
$$

where $v$ runs through the internal nodes and $d_v$ is the number of the leaves in $D$ that lie below $v$.
:::

:::{prf:proof}
*Reduction.* For every internal node we keep $q$ of its children and remove the other children together with all nodes from which one comes
to them by passing to parents. In the remaining tree every internal node has exactly $q$ children, and its leaves are leaves of the given
tree. If $D$ is a set of leaves of the remaining tree, then $d_v=0$ for every internal node $v$ of the given tree that was removed. So such
nodes contribute $0$ to the sum. Hence we may assume that every internal node has exactly $q$ children.

*The functions $F_v$.* For a node $v$ let $T_v$ be the set of the nodes from which one comes to $v$ by passing to parents, including $v$
itself. For a set $D$ of leaves in $T_v$ let $\sigma_v(D)=\sum_w\log(1+d_w)$, where $w$ runs through the internal nodes in $T_v$. For
$t\geq0$ let

$$
F_v(t)=\max_D\big(t|D|-\sigma_v(D)\big),
$$

where $D$ runs through all sets of leaves in $T_v$, including the empty set. As a maximum of finitely many affine functions with slopes
$|D|\geq0$ the function $F_v$ is continuous and nondecreasing. We have $F_v\geq0$ because of $D=\varnothing$.

*A recursive inequality.* Let $v$ be an internal node with the children $v_1,\dots,v_q$, and let $h=\frac1q\sum_{i=1}^qF_{v_i}$. We claim
that

$$
F_v(t+x)\geq q\,h(t)+\log x\qquad(t\geq0,\ 0<x\le1) .
$$ (eq-recursion-for-leaf-weights)

Let $D_i$ be a set of leaves in $T_{v_i}$ with $t|D_i|-\sigma_{v_i}(D_i)=F_{v_i}(t)$, let $D=\bigcup_iD_i$, and let $d=|D|$. Then $d_v=d$,
and $\sigma_v(D)=\sum_i\sigma_{v_i}(D_i)+\log(1+d)$. Hence

$$
F_v(t+x)\geq(t+x)d-\sigma_v(D)=q\,h(t)+xd-\log(1+d) .
$$

From $\log(x(1+d))\le x(1+d)-1\le xd$ we obtain $\log(1+d)\le xd-\log x$, and {eq}`eq-recursion-for-leaf-weights` follows.

*An induction.* For a continuous nondecreasing function $f\colon[0,\infty)\to[0,\infty)$ let

$$
I(f)=\int_0^L\sqrt{f(t)}\,dt=\int_0^\infty\big|\{t\in[0,L]:f(t)>u^2\}\big|\,du ,
$$

where $|A|$ is the length of an interval $A$. The second equation follows from Tonelli's theorem ({prf:ref}`thm-tonelli`) for the indicator
function of the set of the pairs $(t,u)$ with $0\le t\le L$ and $0\le u<\sqrt{f(t)}$. Let $J_0=\int_0^L\sqrt t\,dt=\frac23L^{3/2}$. We show
that $I(F_v)\geq J_0$ for every node $v$, by induction from the leaves to the root. If $v$ is a leaf, then $F_v(t)=t$, and $I(F_v)=J_0$. Let
$v$ be an internal node with the children $v_1,\dots,v_q$, and let the claim hold for the children. Since the square root is concave, we
have $\sqrt h\geq\frac1q\sum_i\sqrt{F_{v_i}}$, and so $I(h)\geq J_0$.

For $u>0$ let $A_u=\{t\in[0,L]:h(t)>u^2\}$, and let $x_u=e^{-qu^2/2}\in(0,1)$. Since $h$ is continuous and nondecreasing, $A_u$ is empty or
an interval with the right end point $L$. For $t\in A_u$ the inequality {eq}`eq-recursion-for-leaf-weights` with $x=x_u$ gives
$F_v(t+x_u)>qu^2-\frac{qu^2}2=\frac{qu^2}2$. So the set $\{t\in[0,L]:F_v(t)>\frac{qu^2}2\}$ contains $(A_u+x_u)\cap[0,L]$, whose length is
at least $|A_u|-\min(L,x_u)$. We substitute $\sqrt{q/2}\,u$ for $u$ in the formula for $I(F_v)$ and obtain

$$
I(F_v)=\sqrt{\frac q2}\int_0^\infty\Big|\Big\{t\in[0,L]:F_v(t)>\frac{qu^2}2\Big\}\Big|\,du\geq\sqrt{\frac q2}\,\big(I(h)-\mathcal{E}\big)
$$

with $\mathcal{E}=\int_0^\infty\min(L,e^{-qu^2/2})\,du$. Since $I(h)\geq J_0$, the claim $I(F_v)\geq J_0$ follows if

$$
\mathcal{E}\le\Big(1-\sqrt{\frac2q}\,\Big)J_0 .
$$ (eq-loss-in-the-leaf-induction)

*The numerical inequality.* We have $\mathcal{E}\le\int_0^\infty e^{-qu^2/2}\,du=\sqrt{\pi/(2q)}$. For $q=3$ this is less than $0.73$, while
$L>36$, $J_0>\frac23\cdot216=144$, and $1-\sqrt{2/3}>0.18$. For $q=4$ it is less than $0.63$, while $L>34$, $J_0>\frac23\cdot198=132$, and
$1-\sqrt{1/2}>0.29$. So {eq}`eq-loss-in-the-leaf-induction` holds in both cases. Let $q\geq5$, and let $b=2\sqrt{\log(q)/q}=\frac15\sqrt L$.
Then

$$
\mathcal{E}\le Lb+\int_b^\infty e^{-qu^2/2}\,du\le Lb+\frac1{qb}\,e^{-qb^2/2} ,
$$

because $e^{-qu^2/2}\le\frac ub\,e^{-qu^2/2}$ for $u\geq b$. Here $Lb=\frac15L^{3/2}=\frac3{10}J_0$. Moreover $e^{-qb^2/2}=q^{-2}$, and so
the second summand is $\frac12q^{-5/2}(\log q)^{-1/2}$. Since $J_0=\frac{2000}3(\log q)^{3/2}q^{-3/2}$, it is $\frac3{4000\,q(\log
q)^2}J_0$, which is less than $\frac1{1000}J_0$. So $\mathcal{E}<0.302\,J_0$, while $1-\sqrt{2/q}\geq1-\sqrt{2/5}>0.36$. This proves
{eq}`eq-loss-in-the-leaf-induction`.

*The end of the proof.* Let $v$ be the root. Since $I(F_v)\geq J_0>0$ and $F_v$ is nondecreasing, we have $F_v(L)>0$. So there is a set $D$
of leaves with $L|D|-\sigma_v(D)>0$. It is not empty, because the empty set gives the value $0$.
:::

:::{prf:proposition} Independent subsets of the labels on a tree
:label: prop-tree-labels-independent-subsets

Let $q\geq3$ and $s\geq1$ be integers, let $B\geq1$ be a real number, and let

$$
\kappa=\frac{100\,s\,(1+\log_2B)\log q}{q\log2} .
$$

Let a labelling of type $(q,s,B)$ in an abelian group $\Gamma$ be given, with the set $\Lambda$ of leaves and the labels $g_\lambda$.

1. There is a nonempty set $D\subseteq\Lambda$, which can be chosen depending only on $q$ and the tree, with the following property: if
   $P\subseteq D$ and the family $(g_\lambda)_{\lambda\in P}$ is $1$-independent, then $|P|\le\kappa|D|$.
1. Let $\Gamma=\widehat G$ for a compact Hausdorff abelian group $G$, let $\Gamma$ be torsion-free, and let the labels be distinct and
   different from $0$. Then the set $E=\{g_\lambda:\lambda\in\Lambda\}$ satisfies $C(E)^2\geq10^{-5}/\kappa$.
:::

:::{prf:proof}
(1) Let $L$ and $D$ be as in {prf:ref}`lem-leaves-with-few-ancestors`, and let $d_v$ be the number of the leaves in $D$ below $v$. Let
$P\subseteq D$ be such that $(g_\lambda)_{\lambda\in P}$ is $1$-independent. For $A\subseteq P$ let $Y_A=\sum_{\lambda\in
A}y_\lambda\in\mathbb{Z}^Q$. If $A\neq A'$ are subsets of $P$, then

$$
\Phi(Y_A)-\Phi(Y_{A'})=\sum_{\lambda\in A\setminus A'}g_\lambda-\sum_{\lambda\in A'\setminus A}g_\lambda\neq0 .
$$

So the $2^{|P|}$ vectors $Y_A$ are distinct. Let $v$ be an internal node, and let $i\in Q_v$. The entry of $Y_A$ with the index $i$ is the
sum of the numbers $y_{\lambda,i}$ with $\lambda\in A$, and only the leaves $\lambda$ below $v$ contribute. So for all $A\subseteq P$ this
integer lies between the sum of the negative numbers and the sum of the positive numbers among the $y_{\lambda,i}$ with $\lambda\in P$.
These two sums are integers, and their difference is $\sum_{\lambda\in P}|y_{\lambda,i}|\le Bd_v$. So the entry has at most $1+Bd_v$ values,
and

$$
2^{|P|}\le\prod_v(1+Bd_v)^s ,
$$

where $v$ runs through the internal nodes. For an integer $d\geq0$ we have

$$
\log(1+Bd)\le(1+\log_2B)\log(1+d) .
$$ (eq-logarithm-with-coefficient-bound)

This is trivial for $d=0$. For $d\geq1$ we have $\log(1+Bd)\le\log(B(1+d))=\log_2(B)\log2+\log(1+d)$ and $\log2\le\log(1+d)$. So

$$
|P|\log2\le s(1+\log_2B)\sum_v\log(1+d_v)\le s(1+\log_2B)L|D| ,
$$

and this is the claim, because $L=100\log(q)/q$.

(2) Let $C=C(E)$. If $C=\infty$, there is nothing to prove. By {prf:ref}`thm-weighted-independent-extraction`(1) with $L=1$ the set
$\{g_\lambda:\lambda\in D\}$ with $|D|$ elements has a quasi-independent subset with at least $10^{-5}C^{-2}|D|$ elements. By (1) this
subset has at most $\kappa|D|$ elements. Since $|D|>0$, we have $10^{-5}C^{-2}\le\kappa$.
:::

If labellings of the types $(q_n,s_n,B_n)$ with $q_n\geq3$ and with distinct nonzero integers as labels are given, and if
$s_n(1+\log_2B_n)\log(q_n)/q_n$ tends to $0$, then the Sidon constants of the sets of labels tend to $\infty$ by item (2). Item (1) says
nothing if $\kappa\geq1$. Since $\log(q)/q\geq\frac{\log2}{100}$ for $3\le q\le900$, this is the case for all these $q$. Since $C(E)\geq1$,
item (2) says nothing if $\kappa\geq10^{-5}$. The following proposition gives another restriction: if $\kappa$ is small, then the least
normalised determinant of the relations between the labels is close to $1$, which is its least possible value for a nonzero group of integer
relations ({prf:ref}`prop-least-normalised-determinant`(1)).

:::{prf:proposition} Determinants of relations between the labels on a tree
:label: prop-tree-labels-determinant

Let $q\geq3$ and $s\geq1$ be integers, let $B\geq1$ be a real number, and let $L=100\log(q)/q$. Let a labelling of type $(q,s,B)$ in an
abelian group $\Gamma$ be given, with the vectors $y_\lambda$ and the labels $g_\lambda$ for $\lambda\in\Lambda$, and let
$D\subseteq\Lambda$ be a set as in {prf:ref}`lem-leaves-with-few-ancestors`. Let $M=\{b\in\mathbb{Z}^\Lambda:\sum_\lambda b_\lambda
g_\lambda=0\}$, and let $r$ be the rank of the family $(y_\lambda)_{\lambda\in D}$ in $\mathbb{R}^Q$. Then

$$
\frac r{|D|}<\frac{sL}{\log2} ,
$$

and if $r<|D|$, then

$$
\log R(M)\le\frac{s\,(1+2\log_2B)\,L}{2\,(1-r/|D|)} .
$$
:::

:::{prf:proof}
Let $Y$ be the matrix with the entries $y_{\lambda,i}$ for the rows $i\in Q$ and the columns $\lambda\in D$. Its rank is $r$. Let $d_v$ be
the number of the leaves in $D$ below $v$, and let $\mathcal{V}$ be the set of the internal nodes $v$ with $d_v\geq1$. A row with the index
$i\in Q_v$ is $0$ if $v\notin\mathcal{V}$. So $r\le s|\mathcal{V}|$. Since $\log(1+d_v)\geq\log2$ for $v\in\mathcal{V}$, we obtain
$r\log2\le s\sum_v\log(1+d_v)<sL|D|$.

Now let $r<|D|$, and let $N=\{b\in\mathbb{Z}^D:Yb=0\}$. If $b\in N$, then $\sum_{\lambda\in D}b_\lambda g_\lambda=\Phi\big(\sum_{\lambda\in
D}b_\lambda y_\lambda\big)=0$. So $N\subseteq M$, where $\mathbb{Z}^D\subseteq\mathbb{Z}^\Lambda$. Let $W\subseteq\mathbb{R}^D$ be the space
spanned by the rows of $Y$, and let $K=\mathbb{Z}^D\cap W$. The rows are integral, and so $\operatorname{span}K=W$. By
{prf:ref}`prop-primitive-subgroups`(1) the group $K$ is a primitive subgroup of $\mathbb{Z}^D$ of the rank $r$. By
{prf:ref}`prop-determinant-primitive-subgroup-dual`(4) the group $N=\mathbb{Z}^D\cap W^\perp$ has the rank $|D|-r\geq1$ and the determinant
$\det N=\det K$. Choose $r$ linearly independent rows of $Y$, and let $K'\subseteq K$ be the subgroup that they generate. By
{prf:ref}`prop-determinant-of-a-subgroup`(1) and (2) the number $\det K\le\det K'$ is at most the product of the norms of these rows; for
$r=0$ all these determinants are $1$. A row with the index $i\in Q_v$, where $v\in\mathcal{V}$, has at most $d_v$ nonzero entries, and so
its norm is at most $(B^2d_v)^{1/2}$. For each $v\in\mathcal{V}$ at most $s$ rows are chosen, and $B^2d_v\geq1$. Hence

$$
\begin{aligned}
\log\det N&\le\frac s2\sum_{v\in\mathcal{V}}\big(2\log B+\log d_v\big)\\
&\le\frac s2(1+2\log_2B)\sum_{v\in\mathcal{V}}\log(1+d_v)\le\frac s2(1+2\log_2B)L|D| ,
\end{aligned}
$$

where we used $2\log B=2\log_2(B)\log2\le2\log_2(B)\log(1+d_v)$. By the definition of $R(M)$ we have $R(M)\le(\det N)^{1/(|D|-r)}$, and the
claim follows.
:::

:::{prf:example} All divisions of a relation into two parts
:label: ex-tree-of-divisions

Let $s\geq2$. In the relation $u_1+\dots+u_{s+1}=0$ the elements $u_1,\dots,u_s$ can be free, and then $u_{s+1}$ is determined. If the $s+1$
terms are coloured with two colours and both colours occur, then the relation divides into two parts, and the sum of the terms of one colour
is $\pm\sum_{i\in A}u_i$, where $A\subseteq\{1,\dots,s\}$ is the nonempty set of the indices whose colour is different from that of
$u_{s+1}$. Every nonempty set $A$ occurs, so that there are $q=2^s-1$ divisions. Consider a finite rooted tree in which every internal node
$v$ has exactly one child for each of these sets $A$. Let $Q_v$ have $s$ elements, which are numbered from $1$ to $s$. For a leaf $\lambda$
let $y_\lambda$ be the sum of the vectors $\pm1_A$ in $\mathbb{Z}^{Q_v}$ over the internal nodes $v$ above $\lambda$, where $A$ belongs to
the child of $v$ on the way to $\lambda$, with arbitrary signs that may depend on $v$ and $\lambda$. This is a labelling of the type
$(2^s-1,s,1)$, for every homomorphism $\Phi$. Since $\log(2^s-1)<s\log2$, the number $\kappa$ of
{prf:ref}`prop-tree-labels-independent-subsets` satisfies

$$
\kappa<\frac{100\,s^2}{2^s-1} .
$$

For $s=20$ this is less than $0.0382$. So there is a nonempty set $D$ of leaves such that every $1$-independent subfamily of
$(g_\lambda)_{\lambda\in D}$ has less than $4$ per cent of the members. Here $sL=\kappa\log2<0.0265$ and $r/|D|<\kappa<0.0382$ in
{prf:ref}`prop-tree-labels-determinant`, so that $\log R(M)\le0.0265/(2\cdot0.9618)<0.0138$ and $R(M)<1.014$.
:::

% history

In 1967 Malliavin-Brameret and Malliavin solved the corresponding problem for Helson sets ({prf:ref}`def-helson-set`) in a compact abelian
group in which all elements other than the neutral element have the same prime order. They proved that a countable closed subset that does
not contain the neutral element is a Helson set if and only if it is a finite union of linearly independent sets. The proof uses Riesz
products and a theorem of Rado, which is the Rado–Horn theorem ({prf:ref}`cor-rado-horn`) for finite subsets of these groups (pp. 192–193 of
{cite}`MalliavinBrameretMalliavin1967`). The note does not mention Sidon sets, but Bourgain and Pisier refer to it for the positive answer
to the partition problem in the groups of prime exponent: in the dual of a power of a cyclic group of prime order, every Sidon set that does
not contain the neutral element is a finite union of linearly independent sets (Proposition 1.2, p. 422 of {cite}`Bourgain1983`; p. 89 of
{cite}`Pisier1983`). Bourgain says that this follows from the theorem of Rado and Horn. In 1983 Pisier characterised the Sidon sets by
quasi-independent subsets of proportional size. He named the question whether every Sidon set is a finite union of quasi-independent sets as
the main open problem, and his theorem reduces it to a question of combinatorics (Theorem 2 and p. 89 of {cite}`Pisier1983`). In the same
year Bourgain extended the positive answer to powers of cyclic groups whose order is a product of distinct primes, a result that he also
attributes to Varopoulos, and he proved that for every $l$ each Sidon set without the neutral element is a finite union of sets that have no
signed relations of length at most $l$ (Propositions 2.4 and 3.2, pp. 424–425 of {cite}`Bourgain1983`).

For sets of integers, Grow and Whicher proved in 1984 that the combinatorial question for infinite sets is equivalent to the question
whether for finite sets the number of the classes is bounded in terms of the proportion (pp. 490–492 of {cite}`GrowWhicher1984`). This is
the equivalence of the two assertions in {prf:ref}`cor-partition-and-proportional-extraction`. They also gave a set of $15$ integers, the
numbers $3^j+kj$ with $1\le j\le5$ and $0\le k\le2$, in which every subset has a quasi-independent subset with at least half of the
elements, although the set is not a union of two quasi-independent sets (Proposition, pp. 490–491 of {cite}`GrowWhicher1984`). In 1985 Alon
and Erdős mentioned the combinatorial question for sequences of integers. They thought a positive answer unlikely, but had no counterexample
(p. 203 of {cite}`AlonErdos1985`). Harrison and Ramsey proved in 1995 that a positive answer for all Sidon sets of integers would give a
bound for the number of classes that depends only on the Sidon constant (Theorem 8, p. 126 of {cite}`HarrisonRamsey1995`), and that certain
random Sidon sets are almost surely finite unions of quasi-independent sets (Theorem 1, p. 118 of {cite}`HarrisonRamsey1995`). Ramsey proved
a corresponding theorem on uniform bounds for the partition into interpolation sets in 1996 (Theorem 16, p. 121 of {cite}`Ramsey1996`).
Graham and Hare list the partition problem in their book of 2013 as open for the integers and for most other groups (p. 107 of
{cite}`GrahamHare2013`), and Hare and Yang repeated the question in 2019 (p. 801 of {cite}`HareYang2019`).

In a preprint of June 2026, which has not been refereed, Lewko gave a positive answer for all groups in which the orders of the elements are
bounded (Theorem 1.2, p. 2 of {cite}`Lewko2026`). In December 2026 two positive answers for the integers, and for arbitrary abelian groups,
were announced: a preprint of Yu, with an explicit bound for the number of classes in terms of the proportion (Theorems 1 and 2 and
Corollary 3, pp. 1–2 of {cite}`Yu2026`), and a formal proof by Lewko in the proof assistant Lean, whose statements bound this number in
terms of the proportion or of the Sidon constant, and whose documentation names a working manuscript as its main source
{cite:p}`Lewko2026Integers`. Neither of the two has been verified for ModernMath, and nothing on this page depends on them. If one of them
is correct, then all assertions of {prf:ref}`thm-quasi-independent-partition-forms` are true.

The other results of this page come from a preprint of Lupini of December 2026, which has not been refereed {cite:p}`LupiniSidon2026`: the
amplification and the equivalent forms of the partition problem (Theorem 7.1 of {cite}`LupiniSidon2026`), the minimal groups of relations
(Proposition 7.2 and the text after it of {cite}`LupiniSidon2026`), and the two bounds for labels on a tree (Proposition 7.6 and the text
after it of {cite}`LupiniSidon2026`). The covering theorem on which two implications of {prf:ref}`thm-quasi-independent-partition-forms`
rest is a theorem of Letwin, Reis, and Rothvoss, also in a preprint of December 2026 that has not been refereed (Theorem 4.1, p. 12 of
{cite}`LetwinReisRothvoss2026`), and Lupini's preprint gives another proof (Theorem 2.1 of {cite}`LupiniSidon2026`).

Some details differ from Lupini's preprint. There the theorem on the equivalent forms has the items (1) to (6), and it adds that, if they
are false, there are sets that violate (5) and (6) and on which one rotation approximates arbitrary phases with small errors. Here this is
item (8), which is equivalent to the others, and the equivalence with item (7) is stated as well. The implication from (5) to the first
three assertions is proved here without the covering theorem. The proposition on minimal groups of relations is stated in the preprint under
the hypothesis that the first assertion is false, and here for an arbitrary primitive subgroup without a $k$-colouring. The bounds for trees
are proved in the preprint for $q\geq4$ and for distinct nonzero labels, and here for $q\geq3$ and for families of labels.

% formalisation-note

Mathlib has the dissociated sets, that is, the quasi-independent sets of this page, with their elementary properties in the file
`Mathlib/Combinatorics/Additive/Dissociation.lean`. A search of Mathlib and Tau Ceti found no colouring numbers for them, no Sidon sets in
the sense of harmonic analysis, no least normalised determinants of lattices, and no theorem of Rado and Horn. None of the statements of
this page is covered.
