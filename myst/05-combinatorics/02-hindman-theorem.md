(sec-hindman-theorem)=
# Hindman's theorem

Hindman's theorem says that, whenever the positive integers are divided into finitely many
classes, there is an infinite sequence of positive integers such that all sums of finitely many
terms of the sequence with different indices lie in the same class. For example, let the two classes be
those of the even and of the odd numbers. The sums of different terms of the sequence $2,4,8,16,\dots$ are
all even; no sequence has this property for the odd numbers, because the sum of two odd numbers
is even. The theorem holds in every semigroup, with products in the place of sums. The proof given
here uses ultrafilters that are idempotent for the product of
{prf:ref}`def-ultrafilter-product`.

This page contains the following statements.

* {prf:ref}`def-finite-products`: the set of the finite products of a sequence.
* {prf:ref}`prop-finite-products`: basic properties of sets of finite products.
* {prf:ref}`lem-idempotent-finite-products`: the finite products of a sequence belong to an
  idempotent ultrafilter.
* {prf:ref}`thm-idempotent-finite-products`: the sets that belong to an idempotent ultrafilter
  are those that contain all finite products of a sequence.
* {prf:ref}`thm-hindman-partition-regular`: Hindman's theorem for the set of the finite
  products of a sequence.
* {prf:ref}`thm-hindman-semigroups`: Hindman's theorem for semigroups.
* {prf:ref}`rem-hindman-idempotents`: the theorem is trivial for semigroups with an
  idempotent, unless more is asked of the sequence.
* {prf:ref}`cor-hindman-integers`: Hindman's theorem for the positive integers.
* {prf:ref}`lem-sums-binary`: sequences whose terms use disjoint sets of binary digits.
* {prf:ref}`cor-finite-unions`: the version for finite unions of finite sets.

:::{prf:definition} Finite products and finite sums
:label: def-finite-products

Let $S$ be a semigroup and $a=(a_n)_{n\in\mathbb{N}}$ a sequence in $S$. For a nonempty finite set
$F=\{n_1<n_2<\dots<n_k\}\subset\mathbb{N}$ let

$$
a_F=a_{n_1}a_{n_2}\cdots a_{n_k}
$$

be the product of the terms with indices in $F$, in increasing order of the indices. The set of the
*finite products* of $a$ is

$$
\operatorname{FP}(a)=\{a_F:F\subset\mathbb{N}\text{ finite and nonempty}\}.
$$

If the operation of $S$ is written as an addition,
$a_F=a_{n_1}+\dots+a_{n_k}$, and the set is written $\operatorname{FS}(a)$ and called the set of the
*finite sums* of $a$. For $m\in\mathbb{N}$ let $a^{(m)}=(a_{m+n})_{n\in\mathbb{N}}$ be the
sequence that is left when the first $m$ terms are removed.
:::

:::{prf:proposition} Basic properties of sets of finite products
:label: prop-finite-products

Let $a$ be a sequence in a semigroup $S$.

1. If $F,H\subset\mathbb{N}$ are nonempty finite sets with $\max F<\min H$, then
   $a_Fa_H=a_{F\cup H}$.
1. For every $m\in\mathbb{N}$ the set $\operatorname{FP}(a^{(m)})$ consists of the elements $a_F$ with
   $\min F\geq m$. In particular $\operatorname{FP}(a^{(m)})\subseteq\operatorname{FP}(a)$.
1. $\operatorname{FP}(a)=\{a_0\}\cup\operatorname{FP}(a^{(1)})\cup
   \{a_0b:b\in\operatorname{FP}(a^{(1)})\}$.
1. For every $b\in\operatorname{FP}(a)$ there is $m\in\mathbb{N}$ such that
   $bc\in\operatorname{FP}(a)$ for every $c\in\operatorname{FP}(a^{(m)})$.
:::

:::{prf:proof}
(1) follows from the associative law, and (2) from the definition.

(3) Let $F\subset\mathbb{N}$ be finite and nonempty. Either $F=\{0\}$, or $0\notin F$, or
$F=\{0\}\cup H$ with $H\neq\emptyset$ and $\min H\geq1$. In the last case $a_F=a_0a_H$ by (1).

(4) Let $b=a_F$ and $m=\max F+1$. By (2) every $c\in\operatorname{FP}(a^{(m)})$ is $a_H$ for a set $H$ with
$\min H>\max F$, and $bc=a_{F\cup H}$ by (1).
:::

:::{prf:lemma} An idempotent ultrafilter for a sequence
:label: lem-idempotent-finite-products

Let $a$ be a sequence in a semigroup $S$. There is an idempotent ultrafilter $p$ on $S$ with
$\operatorname{FP}(a)\in p$.
:::

:::{prf:proof}
For $m\in\mathbb{N}$ let $T_m$ be the set of the ultrafilters on $S$ that contain
$\operatorname{FP}(a^{(m)})$, and let $T=\bigcap_{m\in\mathbb{N}}T_m$. The set $T_m$ is closed in
$\operatorname{Ult}(S)$ ({prf:ref}`prop-ultrafilter-space`), it contains the principal ultrafilter at
$a_m$, and $T_{m+1}\subseteq T_m$, because $\operatorname{FP}(a^{(m+1)})\subseteq\operatorname{FP}(a^{(m)})$ by
{prf:ref}`prop-finite-products`. Since $\operatorname{Ult}(S)$ is compact
({prf:ref}`thm-ultrafilter-space-compact`), the closed set $T$ is nonempty
({prf:ref}`thm-compact-criteria`).

Let $p,q\in T$ and $m\in\mathbb{N}$, and put $A=\operatorname{FP}(a^{(m)})$. Let $x\in A$. By
{prf:ref}`prop-finite-products`, applied to the sequence $a^{(m)}$, there is $n\in\mathbb{N}$ such
that $xy\in A$ for every $y\in\operatorname{FP}(a^{(m+n)})$. So $x^{-1}A$ contains
$\operatorname{FP}(a^{(m+n)})$, which belongs to $q$, and hence $x^{-1}A\in q$. This holds for every $x$ in the
set $A\in p$, so $A\in p\cdot q$. Therefore $p\cdot q\in T$. By
{prf:ref}`cor-idempotent-ultrafilter` the set $T$ contains an idempotent ultrafilter, and
$\operatorname{FP}(a)=\operatorname{FP}(a^{(0)})$ belongs to it.
:::

:::{prf:theorem} Idempotent ultrafilters and finite products
:label: thm-idempotent-finite-products

Let $S$ be a semigroup and $A\subseteq S$. There is an idempotent ultrafilter $p$ on $S$ with $A\in p$
if and only if there is a sequence $a$ in $S$ with $\operatorname{FP}(a)\subseteq A$.
:::

:::{prf:proof}
If $\operatorname{FP}(a)\subseteq A$, the ultrafilter of {prf:ref}`lem-idempotent-finite-products`
contains $A$.

Conversely, let $p$ be an idempotent ultrafilter with $A\in p$. For $B\in p$ the set
$B'=\{x\in B:x^{-1}B\in p\}$ belongs to $p$ by {prf:ref}`cor-idempotent-ultrafilter`, so it is
nonempty. We choose sets $A_n\in p$ and elements $a_n\in A_n$ one after the other. Put $A_0=A$. If
$A_n\in p$ has been chosen, let $a_n$ be an element of $A_n'$ and

$$
A_{n+1}=A_n\cap a_n^{-1}A_n,
$$

which belongs to $p$. We show that $a_F\in A_{\min F}$ for every nonempty finite set
$F\subset\mathbb{N}$, by induction on the number of its elements. If $F=\{n\}$, then $a_F=a_n\in A_n$.
Otherwise let $n=\min F$ and $H=F\setminus\{n\}$. By the induction hypothesis
$a_H\in A_{\min H}\subseteq A_{n+1}\subseteq a_n^{-1}A_n$, so $a_F=a_na_H\in A_n$ by
{prf:ref}`prop-finite-products`. Since $A_{\min F}\subseteq A_0=A$, we have
$\operatorname{FP}(a)\subseteq A$.
:::

:::{prf:theorem} Hindman's theorem for sets of finite products
:label: thm-hindman-partition-regular

Let $S$ be a semigroup, $a$ a sequence in $S$, and $A_1,\dots,A_r$ subsets of $S$ with
$\operatorname{FP}(a)\subseteq A_1\cup\dots\cup A_r$. Then there are $i\in\{1,\dots,r\}$ and a sequence
$b$ in $S$ with $\operatorname{FP}(b)\subseteq A_i\cap\operatorname{FP}(a)$.
:::

:::{prf:proof}
Let $p$ be an idempotent ultrafilter with $\operatorname{FP}(a)\in p$
({prf:ref}`lem-idempotent-finite-products`). The union of the sets $A_i\cap\operatorname{FP}(a)$ is
$\operatorname{FP}(a)$, so one of them belongs to $p$ ({prf:ref}`prop-ultrafilter-properties`).
By {prf:ref}`thm-idempotent-finite-products` it contains $\operatorname{FP}(b)$ for some sequence $b$.
:::

:::{prf:theorem} Hindman's theorem for semigroups
:label: thm-hindman-semigroups

Let $S$ be a nonempty semigroup and $S=A_1\cup\dots\cup A_r$. Then there are $i\in\{1,\dots,r\}$ and a
sequence $a$ in $S$ with $\operatorname{FP}(a)\subseteq A_i$.
:::

:::{prf:proof}
Apply {prf:ref}`thm-hindman-partition-regular` to any sequence in $S$.
:::

:::{prf:remark} Semigroups with idempotents
:label: rem-hindman-idempotents

If $S$ contains an idempotent $e$, the constant sequence $a$ with all terms equal to $e$ satisfies
$\operatorname{FP}(a)=\{e\}$, and {prf:ref}`thm-hindman-semigroups` says nothing. This is the case for
every group and, by {prf:ref}`thm-compact-semigroup-idempotent`, for every nonempty finite semigroup.
The theorem says more if the terms of the sequence have to be pairwise different. This can be achieved
if $S$ is infinite and left cancellative, or infinite and right cancellative. It can be achieved in every infinite semigroup if
finitely many of the products may be left out, but not in general
without such exceptions.
:::

:::{prf:corollary} Hindman's theorem
:label: cor-hindman-integers

Let the set of the positive integers be the union of finitely many sets $A_1,\dots,A_r$. Then there
are $i\in\{1,\dots,r\}$ and a sequence $(a_n)_{n\in\mathbb{N}}$ of positive integers such that
$\sum_{n\in F}a_n\in A_i$ for every nonempty finite set $F\subset\mathbb{N}$.
:::

:::{prf:proof}
Apply {prf:ref}`thm-hindman-semigroups` to the semigroup of the positive integers with addition.
:::

By the next lemma the sequence can also be chosen strictly increasing.

:::{prf:lemma} Sums with disjoint binary digits
:label: lem-sums-binary

For every sequence $a$ of positive integers there is a sequence $b$ of positive integers with
$\operatorname{FS}(b)\subseteq\operatorname{FS}(a)$ such that, for all $n,s\in\mathbb{N}$ with
$2^s\leq b_n$, the number $2^{s+1}$ divides $b_{n+1}$. In particular $b$ is strictly increasing.
:::

:::{prf:proof}
We choose nonempty finite sets $F_n\subset\mathbb{N}$ with $\max F_n<\min F_{n+1}$ and put $b_n=a_{F_n}$.
Then the sum of the $b_n$ with $n\in H$ is $a_F$ with $F=\bigcup_{n\in H}F_n$, for every nonempty finite
set $H$ ({prf:ref}`prop-finite-products`), so
$\operatorname{FS}(b)\subseteq\operatorname{FS}(a)$. Let $F_0=\{0\}$. If $F_n$ has been chosen, let $s$ be
the largest number with $2^s\leq b_n$. Infinitely many of the numbers $a_j$ with $j>\max F_n$ lie in the
same residue class modulo $2^{s+1}$. Let $F_{n+1}$ be a set of $2^{s+1}$ of their indices. Then
$2^{s+1}$ divides $b_{n+1}$, and so do the smaller powers of $2$. Moreover
$b_{n+1}\geq2^{s+1}>b_n$.
:::

If $2^s\leq b_n<2^{s+1}$, the binary digits of $b_n$ stand in the places $0,\dots,s$, and the digits of
$b_{n+1}$ that are different from zero stand in places from $s+1$ on. So nothing is carried when
different terms of the sequence are added.

:::{prf:corollary} Finite unions
:label: cor-finite-unions

Let the set of the nonempty finite subsets of $\mathbb{N}$ be the union of finitely many sets
$\mathcal{C}_1,\dots,\mathcal{C}_r$. Then there are $i\in\{1,\dots,r\}$ and nonempty finite sets
$F_n\subset\mathbb{N}$, for $n\in\mathbb{N}$, with $\max F_n<\min F_{n+1}$ for all $n$, such that
$\bigcup_{n\in H}F_n\in\mathcal{C}_i$ for every nonempty finite set $H\subset\mathbb{N}$.
:::

:::{prf:proof}
By the existence and uniqueness of binary expansions, $\sigma(F)=\sum_{m\in F}2^m$ defines a bijection
$\sigma$ from the set of the nonempty finite subsets of $\mathbb{N}$ onto the set of the positive integers. By
{prf:ref}`cor-hindman-integers` there are $i$ and a sequence $a$ of positive integers with
$\operatorname{FS}(a)\subseteq\sigma(\mathcal{C}_i)$, and by {prf:ref}`lem-sums-binary` we may assume that $2^{s+1}$
divides $a_{n+1}$ whenever $2^s\leq a_n$. Let $F_n=\sigma^{-1}(a_n)$ and $s=\max F_n$. Then
$2^s\leq a_n$, so $2^{s+1}$ divides $a_{n+1}$, that is, $\min F_{n+1}\geq s+1>\max F_n$. In particular
the sets $F_n$ are pairwise disjoint. For every nonempty finite set $H\subset\mathbb{N}$ it follows that
$\sigma\bigl(\bigcup_{n\in H}F_n\bigr)=\sum_{n\in H}a_n\in\sigma(\mathcal{C}_i)$, so
$\bigcup_{n\in H}F_n\in\mathcal{C}_i$.
:::

% history

Graham and Rothschild asked in 1971 whether the statement on the positive integers holds for two colours (Section 9(ii),
p. 291 of {cite}`GrahamRothschild1971`). The finite form, for sets with a given number of integers, was known; they deduce
it from their theorem on parameter sets and credit it to Folkman, Rado, and Sanders (Corollary 4, p. 284 of
{cite}`GrahamRothschild1971`). Hindman proved it in 1974 by a combinatorial argument (Section 1 and Theorem 3.1 of
{cite}`Hindman1974`). The same paper contains {prf:ref}`lem-sums-binary` and the version for finite unions,
{prf:ref}`cor-finite-unions`.

The proof by idempotent ultrafilters is due to Galvin and Glazer. Around 1970, when the statement was still a
conjecture, Galvin had the idea to use an ultrafilter that is almost invariant under translations, and in 1975
Glazer recognised that these ultrafilters are the idempotent ones. They did not publish the proof, which first
appeared in a survey by Comfort of 1977 (Theorem 10.3, pp. 451–452 of {cite}`Comfort1977`).
{prf:ref}`thm-idempotent-finite-products` is also an unpublished result of Galvin. This account is from the notes of
Hindman and Strauss (Section 5.6 of {cite}`HindmanStrauss2012`), whose book the text follows. They prove moreover that
the sequence $b$ of {prf:ref}`thm-hindman-partition-regular` can be chosen such that $b_n=a_{F_n}$ for nonempty finite
sets $F_n$ with $\max F_n<\min F_{n+1}$ for all $n$ (Corollary 5.15 of {cite}`HindmanStrauss2012`).

Golan and Tsaban studied in 2013 what remains of the theorem in an arbitrary infinite semigroup when the terms of the
sequence have to be pairwise different. {prf:ref}`rem-hindman-idempotents` reports results from their paper
{cite:p}`GolanTsaban2013`.

% formalisation-note

The theorems for semigroups are formalised in Mathlib, in the file
`Mathlib/Combinatorics/Hindman.lean` by David Wärn, with the proof given here and with versions for
additive semigroups. {prf:ref}`lem-sums-binary` and {prf:ref}`cor-finite-unions` are not in
Mathlib.
