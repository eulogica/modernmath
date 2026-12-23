(sec-pigeonhole-principle)=
# The pigeonhole principle

If more objects than boxes are given and every object is put into a box, then one of the boxes contains at
least two objects. This is the pigeonhole principle, in which the objects are pigeons and the boxes are the
holes of a dovecote. More precisely, one box contains at least as many objects as the average over all the
boxes, and one contains at most as many. The principle is a statement about functions between finite sets:
the function maps every object to its box, and the objects in a box form a fibre of the function.

This entry contains the following statements.

* {prf:ref}`thm-pigeonhole`: a function between finite sets has a large fibre and a small one.
* {prf:ref}`prop-weighted-pigeonhole`: the version for objects with weights.
* {prf:ref}`cor-pigeonhole-congruence`: congruent numbers in large sets of integers.

For infinite sets the principle is {prf:ref}`thm-infinite-pigeonhole`.

:::{prf:theorem} Pigeonhole principle
:label: thm-pigeonhole

Let $X$ and $Y$ be finite sets, let $f\colon X\to Y$ be a function, and let $m\in\mathbb{N}$.

1. If $|X|>m|Y|$, there is $y\in Y$ such that $f^{-1}(\{y\})$ has more than $m$ elements. In particular, if
   $|X|>|Y|$, there are different elements $x,x'\in X$ with $f(x)=f(x')$.
1. If $|X|<m|Y|$, there is $y\in Y$ such that $f^{-1}(\{y\})$ has fewer than $m$ elements.
1. Let $Y$ be nonempty. If $|X|\geq m|Y|$, there is $y\in Y$ such that $f^{-1}(\{y\})$ has at least $m$
   elements, and if $|X|\leq m|Y|$, there is $y\in Y$ such that $f^{-1}(\{y\})$ has at most $m$ elements.
:::

:::{prf:proof}
The set $X$ is the disjoint union of the sets $f^{-1}(\{y\})$ for $y\in Y$, so

$$
|X|=\sum_{y\in Y}|f^{-1}(\{y\})|.
$$

If all the summands are at most $m$, then $|X|\leq m|Y|$, and if all of them are at least $m$, then
$|X|\geq m|Y|$. This shows (1) and (2), and the last assertion of (1) is the case $m=1$. If $Y$ is nonempty and all
the summands are less than $m$, then $|X|<m|Y|$, and if all of them are greater than $m$, then $|X|>m|Y|$. This
shows (3).
:::

:::{prf:proposition} Weighted pigeonhole principle
:label: prop-weighted-pigeonhole

Let $X$ and $Y$ be finite sets and let $f\colon X\to Y$ and $w\colon X\to\mathbb{R}$ be functions. For $y\in Y$
let $W(y)$ be the sum of the numbers $w(x)$ over all $x\in X$ with $f(x)=y$, and let $W$ be the sum of the numbers
$w(x)$ over all $x\in X$. Let $b\in\mathbb{R}$.

1. If $W>|Y|\,b$, there is $y\in Y$ with $W(y)>b$. If $W<|Y|\,b$, there is $y\in Y$ with $W(y)<b$.
1. Let $Y$ be nonempty. If $W\geq|Y|\,b$, there is $y\in Y$ with $W(y)\geq b$. If $W\leq|Y|\,b$, there is
   $y\in Y$ with $W(y)\leq b$.
:::

:::{prf:proof}
We have $W=\sum_{y\in Y}W(y)$. If $W(y)\leq b$ for every $y\in Y$, then $W\leq|Y|\,b$. If $Y$ is nonempty and
$W(y)<b$ for every $y\in Y$, then $W<|Y|\,b$. This shows the first assertions of (1) and (2). The second ones follow
from them if we replace $w$ by $-w$ and $b$ by $-b$.
:::

If all the weights are $1$, this is {prf:ref}`thm-pigeonhole`. The set $Y$ in (2) must be nonempty: if $X$ and
$Y$ are empty, the hypotheses of (2) hold for every $b$.

:::{prf:corollary} Congruent numbers
:label: cor-pigeonhole-congruence

Let $k\geq1$ be an integer.

1. Every set of more than $k$ integers contains two different integers that are congruent modulo $k$.
1. Let $S$ be an infinite set of natural numbers. There are $a,b\in S$ with $a<b$ such that $a$ and $b$ are
   congruent modulo $k$.
:::

:::{prf:proof}
Let $S$ be a set of integers with more than $k$ elements and let $X\subseteq S$ be a set with $k+1$ elements. We map
every element of $X$ to its remainder on division by $k$, which belongs to $\{0,\dots,k-1\}$. By
{prf:ref}`thm-pigeonhole`(1) two different elements of $X$ have the same remainder. This shows (1), and (2) is a
special case.
:::

% history

The principle is often named after Dirichlet, who used it in two papers of 1842 for theorems on approximation by rational
numbers, and later called it the *Schubfachprinzip*, the principle of the drawers. Rittaud and Heeffer found it in works
that are two centuries older. In 1622 Jean Leurechon, who taught mathematics at the Jesuit university of Pont-à-Mousson, wrote
that two people must have the same number of hairs. A popular book on recreational mathematics, which was published in the
same town in 1624 and whose author is not known for certain, explains the argument for 100 people of whom none has more than 99
hairs (1 and 2 of {cite}`RittaudHeeffer2014`).

% formalisation-note

The statements of this entry are formalised in Mathlib in the files `Mathlib/Combinatorics/Pigeonhole.lean` by
Kyle Miller and Yury Kudryashov and `Mathlib/Data/Fintype/Pigeonhole.lean`, which contain many versions of the
principle.
