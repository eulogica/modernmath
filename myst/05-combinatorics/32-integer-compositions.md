(sec-integer-compositions)=
# Compositions of integers

A composition of a nonnegative integer $n$ is a way to write $n$ as a sum of positive integers in which the order of the summands matters.
For example, $1+2$ and $2+1$ are different compositions of $3$. A composition of $n$ describes a division of $n$ objects in a row into
blocks of consecutive objects. If the order of the summands does not matter, we speak of partitions of $n$, which are treated on
the page about [partitions of integers](#sec-integer-partitions).

This page contains the following statements.

* {prf:ref}`def-integer-composition`: compositions.
* {prf:ref}`prop-composition-blocks`: the blocks of a composition.
* {prf:ref}`thm-compositions-subsets`: a bijection between compositions and subsets.
* {prf:ref}`thm-number-of-compositions`: the number of compositions.
* {prf:ref}`cor-compositions-number-of-parts`: the number of compositions with $k$ parts.
* {prf:ref}`cor-weak-compositions`: the number of sums with $k$ nonnegative summands.
* {prf:ref}`ex-compositions-of-four`: the compositions of $4$.
* {prf:ref}`prop-composition-extreme`: the compositions with the most and with the fewest parts.
* {prf:ref}`prop-composition-join-reverse`: joining and reversing compositions.
* {prf:ref}`prop-splitting-words`: splitting a word into blocks.

:::{prf:definition} Composition
:label: def-integer-composition

Let $n\geq0$ be an integer. A *composition* of $n$ is a finite sequence $c=(a_1,\dots,a_k)$ of positive integers with
$a_1+\dots+a_k=n$. The numbers $a_i$ are called the *parts* of $c$, and $k$ is called the number of parts. The numbers
$s_i=a_1+\dots+a_i$ for $0\leq i\leq k$ are called the *partial sums* of $c$.
:::

The empty sequence is the only composition of $0$. A composition is determined by its partial sums, because $a_i=s_i-s_{i-1}$.

:::{prf:proposition} Blocks of a composition
:label: prop-composition-blocks

Let $c=(a_1,\dots,a_k)$ be a composition of $n$ with the partial sums $s_0,\dots,s_k$.

1. We have $0=s_0<s_1<\dots<s_k=n$. In particular, $k\leq n$.
1. The sets $B_i=\{s_{i-1}+1,\dots,s_i\}$ for $1\leq i\leq k$ are pairwise disjoint, and their union is $\{1,\dots,n\}$. The set $B_i$
   has $a_i$ elements.
:::

:::{prf:proof}
(1) The parts are positive, and their sum is $n$. A strictly increasing sequence of $k+1$ integers from $0$ to $n$ has $k+1\leq n+1$.

(2) By (1), for every $j$ with $1\leq j\leq n$ there is exactly one $i$ with $s_{i-1}<j\leq s_i$. The set $B_i$ has $s_i-s_{i-1}=a_i$
elements.
:::

:::{prf:theorem} Compositions and subsets
:label: thm-compositions-subsets

Let $n\geq1$. The map that sends a composition of $n$ with the partial sums $s_0,\dots,s_k$ to the set $\{s_1,\dots,s_{k-1}\}$ is a
bijection from the set of the compositions of $n$ to the set of the subsets of $\{1,\dots,n-1\}$. The compositions with $k$ parts
correspond to the subsets with $k-1$ elements.
:::

:::{prf:proof}
Since $n\geq1$, every composition of $n$ has at least one part. By {prf:ref}`prop-composition-blocks` (1) the numbers
$s_1,\dots,s_{k-1}$ are $k-1$ different elements of $\{1,\dots,n-1\}$, and $s_1<\dots<s_{k-1}$. So the set determines all partial sums,
since $s_0=0$ and $s_k=n$. Hence it determines the composition.

Conversely, let $t_1<\dots<t_{k-1}$ be the elements of a subset of $\{1,\dots,n-1\}$, and let $t_0=0$ and $t_k=n$. Then the numbers
$a_i=t_i-t_{i-1}$ for $1\leq i\leq k$ are positive, and their sum is $n$. The partial sums of the composition $(a_1,\dots,a_k)$ are
$t_0,\dots,t_k$.
:::

We can draw $n$ dots in a row and put a bar into some of the $n-1$ spaces between them. Then the numbers of dots between the bars are the
parts of a composition. For example, the picture $\bullet\,|\bullet\bullet\,|\,\bullet$ stands for the composition $(1,2,1)$ of $4$ and
for the subset $\{1,3\}$ of $\{1,2,3\}$.

:::{prf:theorem} Number of compositions
:label: thm-number-of-compositions

For every integer $n\geq1$ there are exactly $2^{n-1}$ compositions of $n$.
:::

:::{prf:proof}
By {prf:ref}`thm-compositions-subsets` there are as many compositions of $n$ as subsets of a set with $n-1$ elements.
:::

:::{prf:corollary} Compositions with a given number of parts
:label: cor-compositions-number-of-parts

Let $n,k\geq1$ be integers. There are exactly $\binom{n-1}{k-1}$ compositions of $n$ with $k$ parts.
:::

:::{prf:proof}
By {prf:ref}`thm-compositions-subsets` they correspond to the subsets of $\{1,\dots,n-1\}$ with $k-1$ elements.
:::

:::{prf:corollary} Sums of nonnegative integers
:label: cor-weak-compositions

Let $n\geq0$ and $k\geq1$ be integers. There are exactly $\binom{n+k-1}{k-1}$ sequences $(b_1,\dots,b_k)$ of nonnegative integers with
$b_1+\dots+b_k=n$.
:::

:::{prf:proof}
The map $(b_1,\dots,b_k)\mapsto(b_1+1,\dots,b_k+1)$ is a bijection from the set of these sequences to the set of the compositions of $n+k$
with $k$ parts. So the assertion follows from {prf:ref}`cor-compositions-number-of-parts`.
:::

These sequences are called weak compositions of $n$ into $k$ parts.

:::{prf:example} Compositions of four
:label: ex-compositions-of-four

There are $2^3=8$ compositions of $4$. We list them together with the subsets of $\{1,2,3\}$ that belong to them by
{prf:ref}`thm-compositions-subsets`.

* The composition $(4)$ belongs to the empty set.
* The compositions $(1,3)$, $(2,2)$, and $(3,1)$ belong to $\{1\}$, $\{2\}$, and $\{3\}$.
* The compositions $(1,1,2)$, $(1,2,1)$, and $(2,1,1)$ belong to $\{1,2\}$, $\{1,3\}$, and $\{2,3\}$.
* The composition $(1,1,1,1)$ belongs to $\{1,2,3\}$.
:::

:::{prf:proposition} Compositions with many or few parts
:label: prop-composition-extreme

Let $n\geq1$, and let $c$ be a composition of $n$.

1. The composition $c$ has $n$ parts if and only if $c=(1,1,\dots,1)$.
1. The composition $c$ has one part if and only if $c=(n)$.
:::

:::{prf:proof}
Let $c=(a_1,\dots,a_k)$. Then $n=a_1+\dots+a_k\geq k$, and equality holds if and only if all parts are $1$. This proves (1), and (2) is
clear.
:::

:::{prf:proposition} Joining and reversing
:label: prop-composition-join-reverse

Let $c=(a_1,\dots,a_k)$ be a composition of $m$, and let $d=(b_1,\dots,b_l)$ be a composition of $n$.

1. The sequence $cd=(a_1,\dots,a_k,b_1,\dots,b_l)$ is a composition of $m+n$.
1. The sequence $\overline c=(a_k,\dots,a_1)$ is a composition of $m$. The map $c\mapsto\overline c$ is a bijection from the set of the
   compositions of $m$ to itself, and it is its own inverse.
1. We have $\overline{cd}=\overline d\,\overline c$.
:::

:::{prf:proof}
The sum of the parts of $cd$ is $m+n$. The sum of the parts does not change if their order is reversed, and we get the old order back if
we reverse the order twice. Both sides of (3) are the sequence $(b_l,\dots,b_1,a_k,\dots,a_1)$.
:::

:::{prf:proposition} Splitting a word
:label: prop-splitting-words

Let $w$ be a word of length $n$, that is, a finite sequence of $n$ elements of a set.

1. Let $c=(a_1,\dots,a_k)$ be a composition of $n$. There is exactly one sequence $(w_1,\dots,w_k)$ of words such that
   $w=w_1w_2\cdots w_k$ and such that $w_i$ has the length $a_i$ for all $i$.
1. If $w=w_1w_2\cdots w_k$ with nonempty words $w_i$, then the lengths of the words $w_i$ form a composition of $n$, and
   $(w_1,\dots,w_k)$ is the sequence of (1) for this composition.
:::

:::{prf:proof}
(1) Let $s_0,\dots,s_k$ be the partial sums of $c$. If $w=w_1\cdots w_k$ and the words $w_i$ have the lengths $a_i$, then $w_i$ consists
of the letters of $w$ at the places $s_{i-1}+1,\dots,s_i$. So there is at most one such sequence. By
{prf:ref}`prop-composition-blocks` these blocks divide the places $1,\dots,n$, so the words $w_i$ that are defined in this way have
the required property.

(2) The lengths of the words $w_i$ are positive, and their sum is $n$. The rest follows from the uniqueness in (1).
:::

So by {prf:ref}`thm-number-of-compositions` a word of length $n\geq1$ can be written in exactly $2^{n-1}$ ways as a product of nonempty
words.

% history

MacMahon studied compositions in a memoir that was read to the Royal Society on 24 November 1892 and printed in 1893. He introduced them
as partitions in which the order of the parts is essential. In the first articles he found the number of compositions with a given number
of parts and the number of all compositions from generating functions. He then drew a composition of $n$ as a line of $n$ equal segments
with nodes at some of the $n-1$ points between them and obtained the two numbers again from the picture (Articles 1
to 3 of {cite}`MacMahon1893`). This is the bijection of {prf:ref}`thm-compositions-subsets`. If the nodes are moved to the points without a node,
then a composition of $n$ with $k$ parts becomes a composition with $n-k+1$ parts, which MacMahon called the conjugate composition
(Article 4 of {cite}`MacMahon1893`). Stanley's book treats compositions in this way, with dots and bars (Section 1.2 of {cite}`Stanley2012`).

% formalisation-note

Compositions are formalised in Mathlib by Sébastien Gouëzel in the file `Composition.lean` of the folder
`Mathlib/Combinatorics/Enumerative`. The file was written for the composition of power series in several variables, where the
coefficients of $f\circ g$ are sums over compositions. The numbers of {prf:ref}`cor-compositions-number-of-parts`
and {prf:ref}`cor-weak-compositions` are not in this file.
