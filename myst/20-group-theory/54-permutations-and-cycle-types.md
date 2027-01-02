(sec-permutations-and-cycle-types)=
# Permutations and cycle types

Every permutation of a finite set is a product of cycles without common elements, and the lengths of these cycles contain most of the
information about it. For example, let $\sigma$ be the permutation of $\{1,2,3,4,5,6\}$ with
$$
\sigma(1)=3,\quad\sigma(2)=6,\quad\sigma(3)=5,\quad\sigma(4)=4,\quad\sigma(5)=1,\quad\sigma(6)=2.
$$
If one starts with $1$ and applies $\sigma$ again and again, one meets $1,3,5$ and then $1$ again. Starting with $2$ one meets $2,6$ and then $2$
again, and $4$ is fixed. So $\sigma=(1\,3\,5)(2\,6)$. From this one can see that $\sigma^2=(1\,5\,3)$ and $\sigma^3=(2\,6)$, that
$\sigma$ has the order $6$, and that it is a product of three transpositions, $\sigma=(1\,3)(3\,5)(2\,6)$, so that it is odd.

The list of the lengths of the cycles, here $3,2,1$, is called the cycle type. Two permutations of a finite set are conjugate in the symmetric group if
and only if they have the same cycle type. The number of permutations of a given type can be computed by a simple formula. Every group can be
regarded as a group of permutations, by Cayley's theorem.

This page contains the following statements.

- {prf:ref}`def-cycle-of-a-permutation`: the symmetric group, supports, cycles, and transpositions.
- {prf:ref}`prop-disjoint-permutations`: disjoint permutations commute.
- {prf:ref}`thm-disjoint-cycle-decomposition`: the decomposition into disjoint cycles.
- {prf:ref}`def-cycle-type`: cycle types.
- {prf:ref}`prop-order-of-a-permutation`: the order of a permutation.
- {prf:ref}`prop-sign-from-cycle-type`: the sign, and the least number of transpositions.
- {prf:ref}`thm-conjugate-permutations`: conjugate permutations have the same cycle type, and conversely.
- {prf:ref}`prop-number-of-permutations-of-a-type`: the number of permutations of a given type.
- {prf:ref}`prop-generators-of-symmetric-groups`: generators of the symmetric group.
- {prf:ref}`prop-classes-in-alternating-groups`: the conjugacy classes of the alternating group.
- {prf:ref}`thm-cayley-theorem`: Cayley's theorem.
- {prf:ref}`ex-types-in-small-symmetric-groups`: the cycle types in $S_3$, $S_4$, and $S_5$.
- {prf:ref}`ex-klein-four-group-in-s4`: the normal subgroups of $S_4$, and the quotient isomorphic to $S_3$.

The notation is that of [](#sec-primitive-groups): $(\sigma\tau)(x)=\sigma(\tau(x))$, and $S_n$ is the group of all permutations of
$\{1,\dots,n\}$. The sign $\operatorname{sgn}$ and the alternating group $A_n$ are those of {prf:ref}`def-alternating-group`. The sign is a
homomorphism from $S_n$ to $\{1,-1\}$ with the value $-1$ at all transpositions. Conjugacy classes and the centraliser $C_G(x)$ are defined in
{prf:ref}`def-conjugacy-class`.

:::{prf:definition} Symmetric group, support, cycle
:label: def-cycle-of-a-permutation

Let $X$ be a set. The *symmetric group* $\operatorname{Sym}(X)$ is the group of all bijections from $X$ to $X$, which are called
*permutations* of $X$, with the composition of maps. The *support* of $\sigma\in\operatorname{Sym}(X)$ is the set
$\{x\in X:\sigma(x)\neq x\}$. Two permutations are *disjoint* if their supports have no common element.

Let $k\geq2$, and let $x_1,\dots,x_k$ be different elements of $X$. The *cycle* $(x_1\,x_2\,\dots\,x_k)$ is the permutation that sends $x_i$ to
$x_{i+1}$ for $i<k$ and $x_k$ to $x_1$, and that fixes all other elements of $X$. Its *length* is $k$. A cycle of length $2$ is called a
*transposition*.
:::

The inverse of a permutation is a permutation by {prf:ref}`prop-one-sided-inverses-of-maps`(3). The group $S_n$ has $n!$ elements. A cycle can begin
with any of its elements: $(x_1\,x_2\,\dots\,x_k)=(x_2\,\dots\,x_k\,x_1)$. So a cycle of length $k$ can be written in $k$ ways.

:::{prf:proposition} Disjoint permutations
:label: prop-disjoint-permutations

Let $X$ be a set.

1. If $\sigma,\tau\in\operatorname{Sym}(X)$ are disjoint, then $\sigma\tau=\tau\sigma$. Every permutation maps its support onto itself.
1. Let $\sigma_1,\dots,\sigma_r\in\operatorname{Sym}(X)$ be pairwise disjoint, and let $\sigma=\sigma_1\cdots\sigma_r$. For $k\in\mathbb{N}$ the
   permutation $\sigma^k$ agrees with $\sigma_i^k$ on the support of $\sigma_i$, for every $i$, and it fixes the elements that lie in none of
   these supports. So $\sigma^k=1$ if and only if $\sigma_i^k=1$ for all $i$.
1. A cycle of length $k$ has the order $k$.
:::

:::{prf:proof}
(1) Let $S$ be the support of $\sigma$, and let $x\in S$. If $\sigma(\sigma(x))=\sigma(x)$, then $\sigma(x)=x$, because $\sigma$ is injective. This is
false, and so $\sigma(x)\in S$. If $x\notin S$, then $\sigma(x)=x\notin S$. Since $\sigma$ is surjective, it follows that $\sigma(S)=S$. Now let $\sigma$
and $\tau$ be disjoint. If $x$ is in the support of $\sigma$, then $\tau$ fixes $x$ and $\sigma(x)$, and so $\sigma\tau(x)=\sigma(x)=\tau\sigma(x)$. In
the same way $\sigma\tau(x)=\tau(x)=\tau\sigma(x)$ for $x$ in the support of $\tau$. Both products fix all other elements.

(2) Let $x$ be in the support $S_i$ of $\sigma_i$. By (1) the elements $\sigma_i^j(x)$ with $j\in\mathbb{N}$ lie in $S_i$, so they are fixed by all
$\sigma_l$ with $l\neq i$. Hence $\sigma(\sigma_i^j(x))=\sigma_i^{j+1}(x)$, and $\sigma^k(x)=\sigma_i^k(x)$ by induction. An element outside all supports
is fixed by all $\sigma_i$ and so by $\sigma^k$. So $\sigma^k=1$ if and only if $\sigma_i^k$ fixes all elements of $S_i$ for every $i$. Since $\sigma_i^k$ fixes
the elements outside $S_i$, this means that $\sigma_i^k=1$.

(3) Let $\gamma=(x_1\,\dots\,x_k)$. For $1\leq j<k$ we have $\gamma^j(x_1)=x_{1+j}\neq x_1$, and so $\gamma^j\neq1$. Applying $\gamma$ to $x_i$ we reach
$x_k$ after $k-i$ steps, $x_1$ after one more step, and $x_i$ after another $i-1$ steps. So $\gamma^k=1$.
:::

:::{prf:theorem} Decomposition into disjoint cycles
:label: thm-disjoint-cycle-decomposition

Let $X$ be a finite set. Every permutation $\sigma$ of $X$ is a product $\gamma_1\cdots\gamma_r$ of pairwise disjoint cycles, where $r=0$ is allowed.
The set $\{\gamma_1,\dots,\gamma_r\}$ is determined by $\sigma$.
:::

:::{prf:proof}
For $x,y\in X$ let $x\sim y$ if $y=\sigma^j(x)$ for some $j\in\mathbb{Z}$. This is an equivalence relation, by the rules for powers in
{prf:ref}`prop-powers-of-an-element`(1). So the classes form a partition of $X$ ({prf:ref}`thm-equivalence-relations-partitions`).

Let $C$ be a class, and let $x\in C$. Since $X$ is finite, $\sigma^i(x)=\sigma^j(x)$ for some $i<j$, and so $\sigma^{j-i}(x)=x$. Let $k\geq1$ be the
least integer with $\sigma^k(x)=x$. By the same argument, the elements $x,\sigma(x),\dots,\sigma^{k-1}(x)$ are different. For $j\in\mathbb{Z}$ write
$j=qk+s$ with $0\leq s<k$. Then $\sigma^j(x)=\sigma^s(\sigma^{qk}(x))=\sigma^s(x)$. So $C=\{x,\sigma(x),\dots,\sigma^{k-1}(x)\}$ has $k$ elements. If $k=1$,
then $\sigma$ fixes $x$. If $k\geq2$, then $\sigma$ agrees on $C$ with the cycle $\gamma_C=(x\ \sigma(x)\ \dots\ \sigma^{k-1}(x))$, whose support is
$C$. The cycles $\gamma_C$ of the different classes $C$ with at least two elements are disjoint. By {prf:ref}`prop-disjoint-permutations`(2) with
$k=1$, their product agrees with $\sigma$ on every class.

For the uniqueness let $\sigma=\gamma_1\cdots\gamma_r$ with pairwise disjoint cycles. By {prf:ref}`prop-disjoint-permutations`(2), $\sigma$ agrees
with $\gamma_i$ on the support $S_i$ of $\gamma_i$, and it fixes the elements that lie in no $S_i$. If $x\in S_i$, then the elements $\sigma^j(x)$ with
$j\in\mathbb{Z}$ are the elements of $S_i$. So $S_i$ is a class of the relation $\sim$ with at least two elements, and every such class is one of the
sets $S_i$. Since $\gamma_i$ agrees with $\sigma$ on $S_i$ and fixes all other elements, it is determined by $\sigma$ and by the class $S_i$.
:::

The finiteness of $X$ is needed. The permutation $n\mapsto n+1$ of $\mathbb{Z}$ is not a product of finitely many cycles, because it moves infinitely
many elements.

:::{prf:definition} Cycle type
:label: def-cycle-type

Let $\sigma$ be a permutation of a finite set $X$ with $n\geq1$ elements. We regard every fixed element of $\sigma$ as a cycle of length $1$. Then every
element of $X$ lies in exactly one cycle of $\sigma$. For $i\geq1$ let $m_i(\sigma)$ be the number of cycles of length $i$ of $\sigma$. The
*cycle type* of $\sigma$ is the sequence $(m_1(\sigma),\dots,m_n(\sigma))$. We have $\sum_{i=1}^nim_i(\sigma)=n$, so a cycle type is the
same as a partition of the integer $n$ ({prf:ref}`def-integer-partition`). The number of all cycles is $c(\sigma)=\sum_{i=1}^nm_i(\sigma)$.
:::

It is also usual to give the cycle type by the list of the lengths in decreasing order. For example, the permutation $(1\,3\,5)(2\,6)$ in $S_6$ has the
type $3,2,1$, with $m_1=m_2=m_3=1$ and $c=3$, and the identity in $S_6$ has the type $1,1,1,1,1,1$ with $c=6$.

:::{prf:proposition} Order of a permutation
:label: prop-order-of-a-permutation

The order of a permutation of a finite set is the least common multiple of the lengths of its cycles.
:::

:::{prf:proof}
Let $\sigma=\gamma_1\cdots\gamma_r$ with disjoint cycles of the lengths $k_1,\dots,k_r$. By {prf:ref}`prop-disjoint-permutations` we have
$\sigma^k=1$ if and only if $\gamma_i^k=1$ for all $i$. By {prf:ref}`prop-powers-of-an-element`(3) this holds if and only if $k_i\mid k$ for
all $i$, that is, if and only if $k$ is a multiple of $\operatorname{lcm}(k_1,\dots,k_r)$. Cycles of length $1$ do not change the least common multiple.
:::

:::{prf:proposition} Sign and transpositions
:label: prop-sign-from-cycle-type

Let $\sigma\in S_n$ with $n\geq1$.

1. We have $(x_1\,x_2\,\dots\,x_k)=(x_1\,x_2)(x_2\,x_3)\cdots(x_{k-1}\,x_k)$. So a cycle of length $k$ is a product of $k-1$ transpositions, and its
   sign is $(-1)^{k-1}$.
1. The permutation $\sigma$ is a product of $n-c(\sigma)$ transpositions, and $\operatorname{sgn}(\sigma)=(-1)^{n-c(\sigma)}$. So $\sigma$ is even if
   and only if the number of its cycles of even length is even.
1. If $\sigma$ is a product of $r$ transpositions, then $r\geq n-c(\sigma)$, and $r-(n-c(\sigma))$ is even.
:::

:::{prf:proof}
(1) The factors are applied from right to left. Let $i<k$. The factors on the right of $(x_i\,x_{i+1})$ fix $x_i$, the factor $(x_i\,x_{i+1})$ sends it
to $x_{i+1}$, and the factors on the left fix $x_{i+1}$. The element $x_k$ is sent to $x_{k-1}$ by the last factor, then to $x_{k-2}$, and finally to
$x_1$. All other elements are fixed by both sides. So both sides are equal. Since the sign is a homomorphism with the value $-1$ at transpositions, the sign of the cycle is $(-1)^{k-1}$.

(2) Let $k_1,\dots,k_s$ be the lengths of all cycles of $\sigma$, with fixed elements as cycles of length $1$. So $s=c(\sigma)$ and $k_1+\dots+k_s=n$. By
(1) and {prf:ref}`thm-disjoint-cycle-decomposition`, $\sigma$ is a product of $(k_1-1)+\dots+(k_s-1)=n-c(\sigma)$ transpositions. The sign is the product of the
factors $(-1)^{k_i-1}$, and such a factor is $-1$ if and only if $k_i$ is even.

(3) Let $\sigma=\tau_1\cdots\tau_r$ with transpositions $\tau_j=(a_j\,b_j)$. We begin with the partition of $\{1,\dots,n\}$ into $n$ blocks with one
element. For $j=1,\dots,r$ we replace the blocks of $a_j$ and $b_j$ by their union if they are different. In each step the number of blocks decreases by at most
$1$, so at the end there are at least $n-r$ blocks. Every $\tau_j$ maps every block of the last partition onto itself, and so does $\sigma$. So every cycle of
$\sigma$ is contained in one block, and $c(\sigma)\geq n-r$. The sign of $\sigma$ is $(-1)^r$, so $r$ and $n-c(\sigma)$ are both even or both odd by (2).
:::

By (2) the transpositions generate $S_n$. In the same way the cycles of length $3$ generate $A_n$, by {prf:ref}`prop-alternating-generators`(1).

:::{prf:theorem} Conjugate permutations
:label: thm-conjugate-permutations

Let $X$ be a set, and let $\sigma\in\operatorname{Sym}(X)$.

1. For every cycle we have $\sigma(x_1\,x_2\,\dots\,x_k)\sigma^{-1}=(\sigma(x_1)\,\sigma(x_2)\,\dots\,\sigma(x_k))$.
1. Let $X$ be finite and not empty. Two permutations of $X$ are conjugate in $\operatorname{Sym}(X)$ if and only if they have the same cycle type. So the number of
   conjugacy classes of $S_n$ is the number of partitions of the integer $n$.
:::

:::{prf:proof}
(1) Let $\gamma=(x_1\,\dots\,x_k)$, and let $x_{k+1}=x_1$. The left side sends $\sigma(x_i)$ to $\sigma(\gamma(x_i))=\sigma(x_{i+1})$. If $y$ is not one
of the elements $\sigma(x_i)$, then $\sigma^{-1}(y)$ is fixed by $\gamma$, and the left side sends $y$ to $\sigma(\sigma^{-1}(y))=y$.

(2) Let $\varrho=\gamma_1\cdots\gamma_r$ be a product of disjoint cycles. Then $\sigma\varrho\sigma^{-1}$ is the product of the permutations
$\sigma\gamma_i\sigma^{-1}$. By (1) these are disjoint cycles of the same lengths. So $\varrho$ and $\sigma\varrho\sigma^{-1}$ have the same
number of cycles of each length at least $2$, and then also of length $1$, because the lengths have the sum $|X|$.

Conversely, let $\varrho$ and $\varrho'$ have the same cycle type. Then there is a bijection between the cycles of $\varrho$ and the cycles of $\varrho'$, with
fixed elements as cycles of length $1$, such that corresponding cycles have the same length. Write the corresponding cycles as
$(x_1\,\dots\,x_k)$ and $(y_1\,\dots\,y_k)$, and let $\sigma(x_i)=y_i$. Every element of $X$ lies in exactly one cycle of $\varrho$ and in exactly one
cycle of $\varrho'$. So this defines a bijection $\sigma\colon X\to X$. By (1), $\sigma\varrho\sigma^{-1}=\varrho'$.

For every partition of $n$ there is a permutation in $S_n$ whose cycles have the parts of this partition as lengths. This gives the last claim.
:::

For example, let $\varrho=(1\,2\,3)(4\,5)$ and $\varrho'=(2\,5\,4)(1\,3)$ in $S_5$. With $\sigma(1)=2$, $\sigma(2)=5$, $\sigma(3)=4$, $\sigma(4)=1$, and
$\sigma(5)=3$ we have $\sigma\varrho\sigma^{-1}=\varrho'$. Here $\sigma=(1\,2\,5\,3\,4)$. There are six permutations with this property, because the
first cycle of $\varrho'$ can be written in three ways and the second one in two ways.

:::{prf:proposition} Number of permutations of a given type
:label: prop-number-of-permutations-of-a-type

Let $n\geq1$, and let $m_1,\dots,m_n\in\mathbb{N}$ with $\sum_{i=1}^nim_i=n$. Let $z=\prod_{i=1}^ni^{m_i}m_i!$. There are exactly
$$
\frac{n!}{z}=\frac{n!}{1^{m_1}m_1!\,2^{m_2}m_2!\cdots n^{m_n}m_n!}
$$
permutations in $S_n$ of the type $(m_1,\dots,m_n)$, and the centraliser in $S_n$ of each of them has $z$ elements.
:::

:::{prf:proof}
We write $m_1$ pairs of brackets with one empty place each, then $m_2$ pairs of brackets with two places, and so on. There are $n$ places. Every one of the $n!$ ways
to write the numbers $1,\dots,n$ in these places gives a permutation of the type $(m_1,\dots,m_n)$ as a product of cycles, and every permutation of this
type is obtained. Two ways give the same permutation if and only if they give the same set of cycles, by
{prf:ref}`thm-disjoint-cycle-decomposition`. So they differ only in the order of the $m_i$ cycles of length $i$, for which there are $m_i!$ possibilities, and in
the first element of each cycle, for which there are $i$ possibilities if its length is $i$. So every permutation of this type is obtained in exactly $z$ ways.

By {prf:ref}`thm-conjugate-permutations`(2) the permutations of this type form a conjugacy class. By {prf:ref}`prop-number-of-conjugates`(1) their number is
the index of the centraliser of each of them. So the centraliser has $n!/(n!/z)=z$ elements by {prf:ref}`thm-lagrange`(1).
:::

For example, a cycle of length $n$ in $S_n$ commutes with exactly $n$ permutations, and these are its powers. There are $(n-1)!$ cycles of length $n$ in
$S_n$.

:::{prf:proposition} Generators of the symmetric group
:label: prop-generators-of-symmetric-groups

Let $n\geq2$. The group $S_n$ is generated by each of the following sets:

1. the transpositions $(1\,i)$ with $2\leq i\leq n$;
1. the transpositions $(i\ i{+}1)$ with $1\leq i<n$;
1. the two permutations $(1\,2)$ and $(1\,2\,\dots\,n)$.
:::

:::{prf:proof}
By {prf:ref}`prop-sign-from-cycle-type`(2), $S_n$ is generated by all transpositions. We use {prf:ref}`thm-conjugate-permutations`(1).

(1) If $i$ and $j$ are different and both different from $1$, then $(i\,j)=(1\,i)(1\,j)(1\,i)^{-1}$.

(2) Let $H$ be the subgroup generated by these transpositions. Then $(1\,2)\in H$. If $2\leq i<n$ and $(1\,i)\in H$, then
$(1\ i{+}1)=(i\ i{+}1)(1\,i)(i\ i{+}1)^{-1}\in H$. So $H$ contains all transpositions in (1).

(3) Let $\gamma=(1\,2\,\dots\,n)$. For $0\leq k\leq n-2$ we have $\gamma^k(1)=k+1$ and $\gamma^k(2)=k+2$, and so
$\gamma^k(1\,2)\gamma^{-k}=(k{+}1\ k{+}2)$. These are the transpositions in (2).
:::

In (3) the transposition $(1\,2)$ cannot be replaced by an arbitrary one. The permutations $(1\,3)$ and $(1\,2\,3\,4)$ describe symmetries of a
square with the vertices $1,2,3,4$ in this order. So the group that they generate preserves the pair of opposite vertices $\{1,3\}$ or exchanges it with
$\{2,4\}$, and it does not contain $(1\,2)$.

:::{prf:proposition} Conjugacy classes of the alternating group
:label: prop-classes-in-alternating-groups

Let $n\geq2$, let $\varrho\in A_n$, and let $K$ be the conjugacy class of $\varrho$ in $S_n$.

1. If $\varrho$ commutes with an odd permutation, then $K$ is a conjugacy class of $A_n$. Otherwise $K$ is the union of two conjugacy classes of $A_n$, and each of
   them has $|K|/2$ elements.
1. The second case holds if and only if the cycles of $\varrho$, with its fixed elements as cycles of length $1$, have different lengths and all these lengths are odd.
:::

:::{prf:proof}
(1) Since $A_n$ is normal in $S_n$, $K\subseteq A_n$. Let $C$ be the centraliser of $\varrho$ in $S_n$. The centraliser in $A_n$ is $C\cap A_n$. By
{prf:ref}`prop-number-of-conjugates`(1) and {prf:ref}`thm-lagrange`(1), $|K|=n!/|C|$, and the conjugacy class of $\varrho$ in $A_n$ has
$\frac{n!}2/|C\cap A_n|$ elements. If $C$ contains an odd permutation, then the sign maps $C$ onto $\{1,-1\}$ with the kernel $C\cap A_n$, and
$|C\cap A_n|=|C|/2$ by {prf:ref}`thm-homomorphism-theorem-groups`. So the class in $A_n$ has $|K|$ elements, and it is $K$.

Otherwise $C\cap A_n=C$, and the class in $A_n$ has $|K|/2$ elements. Let $\varrho'=\sigma\varrho\sigma^{-1}$ be another element of $K$. Its centraliser
is $\sigma C\sigma^{-1}$, and this also contains only even permutations. So the class of every element of $K$ in $A_n$ has $|K|/2$ elements, and $K$
is the union of two such classes.

(2) Suppose that $\varrho$ has a cycle $\gamma$ of even length. Then $\gamma$ commutes with all cycles of $\varrho$, and so with $\varrho$, and $\gamma$ is odd. Suppose
that $\varrho$ has two cycles $(x_1\,\dots\,x_k)$ and $(y_1\,\dots\,y_k)$ of the same odd length $k\geq1$. Then the permutation
$\sigma=(x_1\,y_1)\cdots(x_k\,y_k)$ is odd. Conjugation with $\sigma$ exchanges the two cycles and does not change the others, so $\sigma$ commutes with
$\varrho$. In both cases we are in the first case of (1).

Conversely, suppose that the lengths are different and odd. Then $m_i(\varrho)\leq1$ for all $i$, and $|C|=\prod_{i=1}^ni^{m_i(\varrho)}$ is odd by
{prf:ref}`prop-number-of-permutations-of-a-type`. Let $\sigma\in C$. Then $\sigma^{|C|}=1$ by {prf:ref}`thm-lagrange`(3), and so
$\operatorname{sgn}(\sigma)^{|C|}=1$. Since $|C|$ is odd, $\sigma$ is even.
:::

:::{prf:theorem} Cayley's theorem
:label: thm-cayley-theorem

Let $G$ be a group. For $g\in G$ let $\lambda_g\colon G\to G$ be the map with $\lambda_g(x)=gx$.

1. The map $g\mapsto\lambda_g$ is an isomorphism from $G$ to a subgroup of $\operatorname{Sym}(G)$. So every group of finite order $n$ is isomorphic to
   a subgroup of $S_n$.
1. Let $G$ be finite, and let $g\in G$ have the order $k$. Then all cycles of $\lambda_g$ have the length $k$, where fixed elements are cycles of length
   $1$, and their number is $|G|/k$.
:::

:::{prf:proof}
(1) We have $\lambda_g(\lambda_h(x))=ghx=\lambda_{gh}(x)$. So $\lambda_{g^{-1}}$ is the inverse of $\lambda_g$, and $\lambda_g$ is a permutation by
{prf:ref}`prop-one-sided-inverses-of-maps`(3). The same equation says that $g\mapsto\lambda_g$ is a homomorphism. If $\lambda_g=1$, then $g=\lambda_g(1)=1$. So the
homomorphism is injective, and it is an isomorphism to its image, by {prf:ref}`prop-homomorphism-properties`. If $G$ has $n$ elements, then a bijection from
$G$ to $\{1,\dots,n\}$ gives an isomorphism from $\operatorname{Sym}(G)$ to $S_n$.

(2) Let $x\in G$. The cycle of $\lambda_g$ that contains $x$ has the elements $x,gx,g^2x,\dots$, and $g^jx=x$ if and only if $g^j=1$. So its length is $k$.
:::

{prf:ref}`thm-cayley-theorem`(1) is a special case of the Yoneda lemma; see {prf:ref}`cor-cayley`. The group $S_n$ in it is often much larger than necessary.
For example, the theorem embeds $S_4$, which is already a group of permutations of four elements, in the group $S_{24}$.

:::{prf:example} The cycle types in $S_3$, $S_4$, and $S_5$
:label: ex-types-in-small-symmetric-groups

We list the cycle types with the number of permutations of this type.

1. In $S_3$ there are the types $1,1,1$ with $1$ element, $2,1$ with $3$ elements, and $3$ with $2$ elements. Together these are $6$ elements.
1. In $S_4$ there are the types $1,1,1,1$ with $1$ element, $2,1,1$ with $6$ elements, $2,2$ with $3$ elements, $3,1$ with $8$ elements, and $4$ with $6$
   elements. Together these are $24$ elements. For example, for the type $2,2$ we have $m_2=2$, and $24/(2^2\cdot2!)=3$. The even permutations are those of the
   types $1,1,1,1$, $2,2$, and $3,1$, and $1+3+8=12$. The cycles of a permutation of the type $3,1$ have different odd lengths. So the eight cycles of length
   $3$ form two conjugacy classes of $A_4$ with four elements each.
1. In $S_5$ there are the types $1,1,1,1,1$ with $1$ element, $2,1,1,1$ with $10$, $2,2,1$ with $15$, $3,1,1$ with $20$, $3,2$ with $20$, $4,1$ with
   $30$, and $5$ with $24$ elements. Together these are $120$ elements. The orders are $1,2,2,3,6,4,5$. So $S_5$ contains an element of order $6$, although
   $6>5$. The even permutations are those of the types $1,1,1,1,1$, $2,2,1$, $3,1,1$, and $5$, and $1+15+20+24=60$. The cycles of length $5$ form two
   conjugacy classes of $A_5$ with $12$ elements each.
1. So the conjugacy classes of $A_5$ have $1,12,12,15$, and $20$ elements. A normal subgroup is a union of conjugacy classes, one of which is $\{1\}$, and its order
   divides $60$. The sums of $1$ and some of the numbers $12,12,15,20$ are
$$
  1,\ 13,\ 16,\ 21,\ 25,\ 28,\ 33,\ 36,\ 40,\ 45,\ 48,\ 60.
$$
   Only $1$ and $60$ divide $60$. So $A_5$ has no normal subgroups other than $\{1\}$ and $A_5$.
:::

The last result holds for all groups $A_n$ with $n\geq5$; see {prf:ref}`thm-alternating-group-simple`.

:::{prf:example} The normal subgroups of $S_4$
:label: ex-klein-four-group-in-s4

Let $V=\{1,v_1,v_2,v_3\}$ with $v_1=(1\,2)(3\,4)$, $v_2=(1\,3)(2\,4)$, and $v_3=(1\,4)(2\,3)$. This is a normal subgroup of $S_4$ by
{prf:ref}`ex-normality-not-transitive`, and it is a Klein four-group ({prf:ref}`ex-groups-that-are-not-cyclic`). For $\sigma\in S_4$ there is a permutation $\overline\sigma$ of $\{1,2,3\}$ with
$\sigma v_i\sigma^{-1}=v_{\overline\sigma(i)}$, and $\sigma\mapsto\overline\sigma$ is a homomorphism from $S_4$ to $S_3$.

For $\sigma=(1\,2)$ we obtain $\sigma v_1\sigma^{-1}=v_1$ and $\sigma v_2\sigma^{-1}=(2\,3)(1\,4)=v_3$. So $\overline\sigma=(2\,3)$. For $\sigma=(2\,3)$ we obtain
$\sigma v_1\sigma^{-1}=(1\,3)(2\,4)=v_2$ and $\sigma v_3\sigma^{-1}=v_3$. So $\overline\sigma=(1\,2)$. By
{prf:ref}`prop-generators-of-symmetric-groups`(2) these two transpositions generate $S_3$, and the homomorphism is surjective. By
{prf:ref}`thm-homomorphism-theorem-groups` its kernel has $24/6=4$ elements. The kernel contains $V$, because $V$ is commutative. So the kernel is $V$, and
$$
S_4/V\cong S_3.
$$
A normal subgroup of $S_4$ is a union of conjugacy classes, and its order divides $24$. By {prf:ref}`ex-types-in-small-symmetric-groups`(2) the classes have $1$,
$3$, $6$, $6$, and $8$ elements. The sums of $1$ and some of the numbers $3,6,6,8$ that divide $24$ are $1$, $4=1+3$, $12=1+3+8$, and $24$. So the normal
subgroups of $S_4$ are $\{1\}$, $V$, $A_4$, and $S_4$.
:::

% history

In a note of September 1845 Cauchy writes a permutation as a product of circular permutations
without common letters. He obtains the order as the least common multiple of the orders of these
factors, and he states the number of permutations with given numbers of cycles of each length
(pp. 286–289 of {cite}`Cauchy1845`). In two further notes of the same autumn he proves that the
permutations with the same cycle type as $P$ are the products $RPR^{-1}$ (§II, pp. 347–349 of
{cite}`Cauchy1845Proprietes`), and he proves the formula for the number of permutations of a given
type and determines how many permutations $R$ satisfy $QR=RP$ for two given permutations $P$ and $Q$
of the same type (pp. 422–424 and 427 of {cite}`Cauchy1845Equations`). For $Q=P$ this is the number
of permutations that commute with $P$. Jordan's treatise of 1870 contains the order of a
permutation, the theorem on conjugate permutations, the number of permutations that commute with a
given one, and the representation of permutations by transpositions (nos. 24–33 and 76–79 of
{cite}`Jordan1870`).

Cayley calls it an important theorem that in the group of permutations that belongs to a group of
order $n$ all cycles of an element have the same length (p. 174 of {cite}`Cayley1878`). Burnside
proves that every finite group can be represented in this way, and he refers to a paper of Dyck of
1882 (§20 of {cite}`Burnside1897`; {cite}`Dyck1882`).

Frobenius determines in 1901 which conjugacy classes of even permutations are divided in the
alternating group. He uses this for the characters of these groups (pp. 303–304 of
{cite}`Frobenius1901`).

The results of this page are in the textbooks of Artin (Sections 1.5 and 7.5 of
{cite}`Artin2011`), Hungerford (Chapters I and II of {cite}`Hungerford1980`), Knapp (Chapters I
and IV of {cite}`Knapp2016a`), Robinson (Section 1.6 of {cite}`Robinson1996`), and Rotman (Chapter
A-4 of {cite}`Rotman2015`), and in the algebra of Bourbaki (Chapter I, §5, no. 7 of
{cite}`Bourbaki1970Algebre`). Stanley treats the numbers of permutations with given cycle type as
a part of enumerative combinatorics (Section 1.3 of {cite}`Stanley2012`).

% formalisation-note

The decomposition into disjoint cycles was formalised in Mathlib by Chris Hughes and Yaël Dillies, and the cycle type and its relation to the
order, the sign, and conjugacy by Thomas Browning. Antoine Chambert-Loir formalised the number of permutations of a given type, the order of the
centraliser, and the condition of {prf:ref}`prop-classes-in-alternating-groups`(2) for the centraliser of an even permutation. In Mathlib
the cycle type consists only of the lengths that are at least $2$, and a second definition adds the fixed elements.

The formula for the conjugate of a cycle in {prf:ref}`thm-conjugate-permutations`(1), the number of conjugacy classes of $S_n$, the least number of
transpositions whose product is a given permutation, the cycle types in {prf:ref}`thm-cayley-theorem`(2), the numbers of elements of the conjugacy
classes of $S_4$, $A_4$, and $A_5$, and the isomorphism $S_4/V\cong S_3$ are in Tau Ceti, by the Tau Ceti contributors. That a conjugacy class of
$S_n$ is divided into two classes of $A_n$ was not found as a general theorem in Mathlib or in Tau Ceti.
