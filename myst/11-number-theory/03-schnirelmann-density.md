(sec-schnirelmann-density)=
# Schnirelmann density

The Schnirelmann density of a set $A$ of natural numbers is the largest number $\sigma$ such that, for every $n$, at least $\sigma n$
of the numbers $1,\dots,n$ belong to $A$. In contrast to other densities, it depends on the small elements of $A$: if $1$ does not
belong to $A$, the density is $0$. This makes it useful for sums of sets. If $A$ contains $0$ and has positive density, then every
natural number is a sum of a bounded number of elements of $A$.

This page contains the following statements.

* {prf:ref}`def-schnirelmann-density`: the Schnirelmann density.
* {prf:ref}`prop-schnirelmann-density`: its basic properties.
* {prf:ref}`prop-schnirelmann-density-examples`: the density of some sets.
* {prf:ref}`thm-schnirelmann-density-sum-one`: two sets whose densities have a sum of at least $1$.
* {prf:ref}`thm-schnirelmann-inequality`: Schnirelmann's inequality for the density of a sumset.
* {prf:ref}`thm-schnirelmann-basis`: sets of positive density are bases.

The natural numbers are the numbers $0,1,2,\dots$, and their set is denoted by $\mathbb{N}$. Sumsets are defined in
{prf:ref}`def-sumset`. For a set $A$ of natural numbers and a natural number $n$, let $A(n)$ be the number of the elements
$a\in A$ with $1\leq a\leq n$.

:::{prf:definition} Schnirelmann density
:label: def-schnirelmann-density

Let $A$ be a set of natural numbers. The *Schnirelmann density* of $A$ is the real number

$$
\sigma(A)=\inf_{n\geq1}\frac{A(n)}{n}.
$$
:::

:::{prf:proposition} Properties of the Schnirelmann density
:label: prop-schnirelmann-density

Let $A$ and $B$ be sets of natural numbers.

1. We have $0\leq\sigma(A)\leq1$ and $A(n)\geq\sigma(A)n$ for every natural number $n$.
1. If $A\subseteq B$, then $\sigma(A)\leq\sigma(B)$. If $A$ and $B$ have the same positive elements, then $\sigma(A)=\sigma(B)$.
1. If a positive integer $k$ does not belong to $A$, then $\sigma(A)\leq1-\frac1k$. In particular, $\sigma(A)=0$ if
   $1\notin A$.
1. We have $\sigma(A)=1$ if and only if $A$ contains every positive integer.
:::

:::{prf:proof}
(1) This holds because $0\leq A(n)\leq n$.

(2) If $A\subseteq B$, then $A(n)\leq B(n)$ for every $n$. The numbers $A(n)$ do not depend on whether $0$ belongs to $A$.

(3) If $k\notin A$, then $A(k)\leq k-1$, so $\sigma(A)\leq\frac{k-1}{k}$.

(4) If $A$ contains every positive integer, then $A(n)=n$ for every $n$. The converse follows from (3).
:::

:::{prf:proposition} Density of some sets
:label: prop-schnirelmann-density-examples

1. Every finite set of natural numbers has the Schnirelmann density $0$.
1. The set of the even numbers and the set of the prime numbers have the Schnirelmann density $0$.
1. Let $m$ be a positive integer. The set of the natural numbers that are congruent to $1$ modulo $m$ has the Schnirelmann density
   $\frac1m$. In particular, the set of the odd numbers has the density $\frac12$.
:::

:::{prf:proof}
(1) If $A$ has $k$ elements, then $\frac{A(n)}{n}\leq\frac kn$ for every $n\geq1$.

(2) The number $1$ is neither even nor prime. So this follows from {prf:ref}`prop-schnirelmann-density`(3).

(3) Let $A$ be this set. Its positive elements are the numbers $1+jm$ with $j\geq0$. For $n\geq1$ we have $1+jm\leq n$ if and only if
$j\leq\frac{n-1}{m}$. So $A(n)=\bigl\lfloor\frac{n-1}{m}\bigr\rfloor+1=\bigl\lceil\frac nm\bigr\rceil\geq\frac nm$, and equality
holds for $n=m$.
:::

:::{prf:theorem} Densities with a large sum
:label: thm-schnirelmann-density-sum-one

Let $A$ and $B$ be sets of natural numbers that contain $0$. If $\sigma(A)+\sigma(B)\geq1$, then $A+B=\mathbb{N}$.
:::

:::{prf:proof}
Let $n$ be a natural number. If $n$ belongs to $A$ or to $B$, then $n\in A+B$, because $0$ belongs to both sets. Suppose that $n$
belongs to neither of them. Then $n\geq1$, and by {prf:ref}`prop-schnirelmann-density`(1)

$$
A(n-1)+B(n-1)=A(n)+B(n)\geq(\sigma(A)+\sigma(B))n\geq n.
$$

The sets $\{a\in A:1\leq a\leq n-1\}$ and $\{n-b:b\in B,\ 1\leq b\leq n-1\}$ are contained in $\{1,\dots,n-1\}$, and they have
$A(n-1)$ and $B(n-1)$ elements. So they have a common element $a=n-b$, and $n=a+b\in A+B$.
:::

:::{prf:theorem} Schnirelmann's inequality
:label: thm-schnirelmann-inequality

Let $A$ and $B$ be sets of natural numbers that contain $0$. Then

$$
\sigma(A+B)\geq\sigma(A)+\sigma(B)-\sigma(A)\sigma(B).
$$

More generally, if $A_1,\dots,A_k$ are sets of natural numbers that contain $0$, then

$$
1-\sigma(A_1+\dots+A_k)\leq(1-\sigma(A_1))\cdots(1-\sigma(A_k)).
$$
:::

:::{prf:proof}
Let $n\geq1$, and let $a_1<\dots<a_r$ be the elements $a$ of $A$ with $1\leq a\leq n$, so $r=A(n)$. Let $a_0=0$ and
$a_{r+1}=n+1$. The numbers $a_1,\dots,a_r$ belong to $A+B$, because $0\in B$. For $0\leq i\leq r$, the numbers $a_i+b$ with $b\in B$ and
$1\leq b\leq a_{i+1}-a_i-1$ belong to $A+B$ too, because $a_i\in A$. They lie strictly between $a_i$ and $a_{i+1}$, and their number is
at least $\sigma(B)(a_{i+1}-a_i-1)$ by {prf:ref}`prop-schnirelmann-density`(1). All these numbers are different, so the number of the
elements $c$ of $A+B$ with $1\leq c\leq n$ is at least

$$
r+\sigma(B)\sum_{i=0}^r(a_{i+1}-a_i-1)=r+\sigma(B)(n-r)=(1-\sigma(B))r+\sigma(B)n\geq\bigl((1-\sigma(B))\sigma(A)+\sigma(B)\bigr)n.
$$

Here we have used that $r\geq\sigma(A)n$ and $\sigma(B)\leq1$. This proves the first assertion, which is equivalent to
$1-\sigma(A+B)\leq(1-\sigma(A))(1-\sigma(B))$. The second assertion follows by induction on $k$, because the sets
$A_1+\dots+A_i$ contain $0$.
:::

:::{prf:theorem} Sets of positive density are bases
:label: thm-schnirelmann-basis

Let $A$ be a set of natural numbers that contains $0$ and has a positive Schnirelmann density. Let
$h=2\bigl\lceil\frac{1}{\sigma(A)}\bigr\rceil$. Then every natural number is the sum of $h$ elements of $A$.
:::

:::{prf:proof}
Let $\sigma=\sigma(A)$ and $k=\bigl\lceil\frac1\sigma\bigr\rceil$, and let $B$ be the set of the sums of $k$ elements of $A$. By
{prf:ref}`thm-schnirelmann-inequality`

$$
1-\sigma(B)\leq(1-\sigma)^k\leq e^{-\sigma k}\leq e^{-1}<\frac12.
$$

So $\sigma(B)+\sigma(B)\geq1$. Since $0\in B$, {prf:ref}`thm-schnirelmann-density-sum-one` gives $B+B=\mathbb{N}$, and the elements
of $B+B$ are the sums of $2k$ elements of $A$.
:::

Since $0$ belongs to $A$, the theorem says that every positive integer is the sum of at most $h$ positive elements of $A$. A set with
this property for some $h$ is called a *basis* of the natural numbers.

% history

According to Youschkevitch, Schnirelmann introduced the density in 1930 {cite:p}`Youschkevitch2008`. His first paper on it is in Russian and appeared in that
year in the proceedings of the Don Polytechnic Institute in Novocherkassk. We have not seen it. This page follows the paper that he published in
German in 1933. There he says that a sequence of natural numbers has a density of at least $\alpha$, for a
positive number $\alpha$, if $\frac{A(x)}{x}\geq\alpha$ for all $x$, and he points out that the number $1$ then belongs to the sequence
(Definition 1 of {cite}`Schnirelmann1933`). He formed the sumset of sequences without $0$ by allowing summands to be $0$
(Definition 8 of {cite}`Schnirelmann1933`). This is why the sets on this page contain $0$.

The aim of Schnirelmann was to decide when all natural numbers are sums of a bounded number of elements of a given sequence, for example of the
prime numbers or of the $p$-th powers. He showed that it is enough to find a number $n$ such that the sums of at most $n$ elements of the sequence
have positive density. In his introduction he announces that this condition can be checked for the prime numbers with the sieve method of
Brun and Rademacher, and for the $p$-th powers, which gives a new proof of Waring's theorem (pp. 649–650 of {cite}`Schnirelmann1933`).

{prf:ref}`thm-schnirelmann-inequality` is his first lemma, with the same proof. For {prf:ref}`thm-schnirelmann-density-sum-one` he
assumes that the sum of the densities is greater than $1$, and for {prf:ref}`thm-schnirelmann-basis` he gives the number
$4\bigl[\frac1\alpha\bigr]$ of summands, where $\alpha$ is a lower bound for the density and the brackets denote the integer
part (pp. 652–654 of {cite}`Schnirelmann1933`).

% formalisation-note

The Schnirelmann density is formalised in Mathlib by Yaël Dillies, Bhavik Mehta, and Doga Can Sertbas, in the file
`Mathlib/Combinatorics/Schnirelmann.lean`. {prf:ref}`thm-schnirelmann-inequality` and {prf:ref}`thm-schnirelmann-basis` are not
stated there.
