(sec-hamming-distance)=
# Hamming distance

The Hamming distance between two tuples indexed by a finite set is the number of indices at which their values differ. It is a metric. The Hamming weight counts the nonzero coordinates, and, when each coordinate set is an additive group, the distance from one tuple to another is the weight of their difference.

For example, the binary triples $001$ and $010$ differ in the second place and in the third, so their Hamming distance is $2$. If the zero of each coordinate is the symbol $0$, the triple $101$ has Hamming weight $2$.

This page contains the following statements.

* {prf:ref}`def-hamming-distance`: the Hamming distance.
* {prf:ref}`prop-hamming-metric`: the distance is a metric.
* {prf:ref}`def-hamming-weight`: the Hamming weight.
* {prf:ref}`prop-hamming-distance-weight`: the distance is the weight of the difference, when each coordinate set is an additive group.

:::{prf:definition} Hamming distance
:label: def-hamming-distance

Let $I$ be a finite set. For each $i\in I$, let $X_i$ be a set. A *tuple* indexed by $I$ is a family $x=(x_i)_{i\in I}$ with $x_i\in X_i$ for every $i$. The *Hamming distance* $d(x,y)$ between two such tuples $x$ and $y$ is the number of indices $i\in I$ for which $x_i\neq y_i$.
:::

:::{prf:proposition} The Hamming distance is a metric
:label: prop-hamming-metric

Let $I$ be a finite set, and for each $i\in I$ let $X_i$ be a set. For tuples $x$, $y$, and $z$ indexed by $I$, with values in the sets $X_i$, the Hamming distance has the following properties.

1. $d(x,y)$ is a nonnegative integer.
1. $d(x,y)=d(y,x)$.
1. $d(x,z)\leq d(x,y)+d(y,z)$.
1. $d(x,y)=0$ if and only if $x=y$.

So $d$ is a metric, in the sense of {prf:ref}`def-metric-space`, on the set of these tuples.
:::

:::{prf:proof}
The distance is the number of elements of a subset of the finite set $I$, so it is a nonnegative integer. The condition $x_i\neq y_i$ is the same as $y_i\neq x_i$, so the sets of indices that are counted for $d(x,y)$ and for $d(y,x)$ are equal.

For the triangle inequality, let $A=\{i\in I:x_i\neq z_i\}$, $B=\{i\in I:x_i\neq y_i\}$, and $C=\{i\in I:y_i\neq z_i\}$. If $i\in A$, then $x_i\neq z_i$, so it is not the case that both $x_i=y_i$ and $y_i=z_i$. Thus $i\in B$ or $i\in C$, and $A\subseteq B\cup C$. The set $B\cup C$ is the disjoint union of $B$ and of those elements of $C$ that do not lie in $B$. The number of elements of $B\cup C$ is therefore the number of elements of $B$ plus the number of those remaining elements of $C$, which is at most the number of elements of $B$ plus the number of elements of $C$. Hence the number of elements of $A$ is at most $d(x,y)+d(y,z)$.

The distance $d(x,y)$ is zero if and only if no index $i$ satisfies $x_i\neq y_i$, if and only if $x_i=y_i$ for every $i\in I$, if and only if $x=y$.
:::

:::{prf:definition} Hamming weight
:label: def-hamming-weight

Let $I$ be a finite set. For each $i\in I$, let $X_i$ be a set with a chosen element $0_i$. For a tuple $x=(x_i)_{i\in I}$ with $x_i\in X_i$, the *Hamming weight* $\operatorname{wt}(x)$ is the number of indices $i\in I$ for which $x_i\neq 0_i$.
:::

:::{prf:proposition} Distance and weight
:label: prop-hamming-distance-weight

Let $I$ be a finite set. For each $i\in I$, let $X_i$ be an additive group: the set $X_i$ carries an associative operation $+$, an element $0_i$, and a map $a\mapsto -a$, such that $a+0_i=0_i+a=a$ and $(-a)+a=a+(-a)=0_i$ for every $a\in X_i$. For tuples $x$ and $y$ indexed by $I$,

$$
d(x,y)=\operatorname{wt}(-x+y),
$$

where $(-x+y)_i=-x_i+y_i$, and where the Hamming weight uses the elements $0_i$.
:::

:::{prf:proof}
The two sides count indices, so it is enough to show that $x_i\neq y_i$ if and only if $-x_i+y_i\neq 0_i$. If $x_i=y_i$, then $-x_i+y_i=-x_i+x_i=0_i$. Conversely, if $-x_i+y_i=0_i$, then

$$
\begin{aligned}
y_i
&=0_i+y_i
=(x_i+(-x_i))+y_i
=x_i+((-x_i)+y_i)
=x_i+0_i
=x_i,
\end{aligned}
$$

where the third equality is associativity. Thus $x_i=y_i$.
:::

% history

Hamming introduced the distance in 1950, in his paper on codes that detect or correct errors. He regarded the binary sequences
of length $n$ as the vertices of a cube of dimension $n$, defined the distance of two of them as the number of coordinates
in which they differ, and observed that it satisfies the conditions for a metric (Section 5, p. 155 of {cite}`Hamming1950`).

{prf:ref}`def-hamming-distance` and {prf:ref}`prop-hamming-metric` are the same statements for a finite
product of arbitrary sets, as in Mathlib. The weight, and the expression of the distance by the weight of a difference in
{prf:ref}`prop-hamming-distance-weight`, are also stated as there.

% formalisation-note

The statements are formalised in Mathlib, in the file `InformationTheory/Hamming.lean`, by Wrenna Robson.
