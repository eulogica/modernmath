(sec-derangements)=
# Derangements

A derangement is a permutation of a set that moves every element. If $n$ people take their hats at random, then the derangements are the
cases in which nobody gets their own hat. For large $n$ the probability of this event is close to $1/e$, and it hardly depends on $n$.

This page contains the following statements.

* {prf:ref}`def-derangement`: derangements and derangement numbers.
* {prf:ref}`prop-derangements-fixed-points`: transport by bijections and permutations with given fixed points.
* {prf:ref}`thm-derangements-one-more-element`: the derangements of a set with one more element.
* {prf:ref}`thm-derangement-recurrence`: recurrences for the derangement numbers.
* {prf:ref}`thm-derangement-formula`: a formula for the derangement numbers.
* {prf:ref}`thm-derangement-limit`: the limit $1/e$.

For a permutation $\sigma$ of a set $X$ let $\operatorname{Fix}(\sigma)=\{x\in X:\sigma(x)=x\}$ be the set of its fixed points.

:::{prf:definition} Derangement
:label: def-derangement

A *derangement* of a set $X$ is a permutation $\sigma$ of $X$ without fixed points, that is, with $\sigma(x)\neq x$ for all $x\in X$.
The set of all derangements of $X$ is denoted by $D(X)$. For an integer $n\geq0$ the *derangement number* $d_n$ is the number of
derangements of the set $\{1,\dots,n\}$.
:::

The empty set has one permutation, and this permutation has no fixed points. So $d_0=1$. A set with one element has no derangements, so
$d_1=0$.

:::{prf:proposition} Derangements and fixed points
:label: prop-derangements-fixed-points

Let $X$ be a set.

1. If $e\colon X\to Y$ is a bijection, then $\sigma\mapsto e\circ\sigma\circ e^{-1}$ is a bijection from $D(X)$ to $D(Y)$. In
   particular, every set with $n$ elements has $d_n$ derangements.
1. Let $Y\subseteq X$. The restriction $\sigma\mapsto\sigma|_Y$ is a bijection from the set of all permutations $\sigma$ of $X$ with
   $\operatorname{Fix}(\sigma)=X\setminus Y$ to $D(Y)$.
:::

:::{prf:proof}
(1) The map $\sigma\mapsto e\circ\sigma\circ e^{-1}$ is a bijection between the permutations of $X$ and those of $Y$, and
$\operatorname{Fix}(e\circ\sigma\circ e^{-1})=e(\operatorname{Fix}(\sigma))$.

(2) A permutation $\sigma$ of $X$ that fixes all elements of $X\setminus Y$ maps $Y$ onto $Y$. It is determined by its restriction to $Y$,
and every permutation of $Y$ is the restriction of such a permutation $\sigma$. We have $\operatorname{Fix}(\sigma)=X\setminus Y$ if and
only if $\sigma|_Y$ has no fixed points.
:::

:::{prf:theorem} Derangements of a set with one more element
:label: thm-derangements-one-more-element

Let $X$ be a set and let $X'=X\cup\{*\}$ with an element $*\notin X$.

1. There is a bijection from $D(X')$ to the set of all pairs $(a,\tau)$ that consist of an element $a\in X$ and a permutation $\tau$ of
   $X$ with $\operatorname{Fix}(\tau)\subseteq\{a\}$.
1. For every $a\in X$ there is a bijection from the set of all permutations $\tau$ of $X$ with $\operatorname{Fix}(\tau)\subseteq\{a\}$
   to the disjoint union of $D(X\setminus\{a\})$ and $D(X)$.
:::

:::{prf:proof}
(1) Let $\sigma\in D(X')$. Then $a=\sigma(*)$ lies in $X$. We take the element $*$ out of its cycle: let $\tau(x)=\sigma(x)$ if
$\sigma(x)\neq*$, and $\tau(x)=a$ if $\sigma(x)=*$. Then $\tau$ is a permutation of $X$. If $\tau(x)=x$, then $\sigma(x)=*$, because
$\sigma$ has no fixed points, and so $x=\tau(x)=a$. Hence $\operatorname{Fix}(\tau)\subseteq\{a\}$.

Conversely, let $a\in X$, and let $\tau$ be a permutation of $X$ with $\operatorname{Fix}(\tau)\subseteq\{a\}$. Let $b=\tau^{-1}(a)$. We
put $\sigma(*)=a$, $\sigma(b)=*$, and $\sigma(x)=\tau(x)$ for all other elements $x$ of $X$. This is a permutation of $X'$. If
$\sigma(x)=x$, then $x\in X\setminus\{b\}$ and $\tau(x)=x$. So $x=a$ and $\tau(a)=a$. This gives $b=a=x$, which is a contradiction. Hence
$\sigma\in D(X')$. The two constructions are inverse to each other.

(2) A permutation $\tau$ with $\operatorname{Fix}(\tau)\subseteq\{a\}$ has either $\operatorname{Fix}(\tau)=\{a\}$ or
$\operatorname{Fix}(\tau)=\emptyset$. The permutations of the first kind correspond to the elements of $D(X\setminus\{a\})$ by
{prf:ref}`prop-derangements-fixed-points` (2), and those of the second kind are the elements of $D(X)$.
:::

:::{prf:theorem} Recurrences for the derangement numbers
:label: thm-derangement-recurrence

For all integers $n\geq0$ we have

1. $d_{n+2}=(n+1)(d_n+d_{n+1})$,
1. $d_{n+1}=(n+1)\,d_n-(-1)^n$.
:::

:::{prf:proof}
(1) Let $X$ be a set with $n+1$ elements. By {prf:ref}`thm-derangements-one-more-element` the number $d_{n+2}$ is the sum over the
$n+1$ elements $a\in X$ of the numbers $|D(X\setminus\{a\})|+|D(X)|=d_n+d_{n+1}$.

(2) We use induction on $n$. For $n=0$ both sides are $0$. If the equation holds for $n$, then $(n+1)d_n=d_{n+1}+(-1)^n$, and (1) gives

$$
d_{n+2}=(n+1)d_n+(n+1)d_{n+1}=(n+2)d_{n+1}+(-1)^n=(n+2)d_{n+1}-(-1)^{n+1}.
$$
:::

The first derangement numbers are

$$
d_0=1,\quad d_1=0,\quad d_2=1,\quad d_3=2,\quad d_4=9,\quad d_5=44,\quad d_6=265,\quad d_7=1854.
$$

:::{prf:theorem} Formula for the derangement numbers
:label: thm-derangement-formula

For all integers $n\geq0$ we have

$$
d_n=\sum_{k=0}^n(-1)^k\,\frac{n!}{k!}=n!\Bigl(1-\frac1{1!}+\frac1{2!}-\dots+\frac{(-1)^n}{n!}\Bigr).
$$
:::

:::{prf:proof}
We have $d_0=1$. By {prf:ref}`thm-derangement-recurrence` (2),

$$
\frac{d_{n+1}}{(n+1)!}=\frac{d_n}{n!}+\frac{(-1)^{n+1}}{(n+1)!},
$$

and the formula follows by induction on $n$.
:::

:::{prf:remark} Derangements by inclusion and exclusion
:label: rem-derangements-inclusion-exclusion

The formula can also be proved by the inclusion–exclusion principle. Let $A_i$ be the set of the permutations $\sigma$ of $\{1,\dots,n\}$
with $\sigma(i)=i$. For a set $T$ of $k$ indices there are $(n-k)!$ permutations that fix all elements of $T$, and there are $\binom nk$
such sets $T$. So by {prf:ref}`thm-inclusion-exclusion-complement` the number of permutations that lie in none of the sets $A_i$ is
$\sum_{k=0}^n(-1)^k\binom nk(n-k)!=\sum_{k=0}^n(-1)^k\frac{n!}{k!}$.
:::

:::{prf:theorem} Limit of the proportion of derangements
:label: thm-derangement-limit

1. The proportion $d_n/n!$ of the derangements among all permutations of $\{1,\dots,n\}$ converges to $1/e$ for $n\to\infty$.
1. For $n\geq1$ the number $d_n$ is the integer that is nearest to $n!/e$.
:::

:::{prf:proof}
We have $\frac1e=\sum_{k=0}^\infty\frac{(-1)^k}{k!}$, and by {prf:ref}`thm-derangement-formula` the number $d_n/n!$ is the sum of the
terms with $k\leq n$. This proves (1). The absolute values of the terms of this alternating series decrease strictly for $k\geq1$. So for
$n\geq1$ the error is smaller than the first term that is left out, that is,

$$
\Bigl|\frac{d_n}{n!}-\frac1e\Bigr|<\frac1{(n+1)!}.
$$

We multiply by $n!$ and obtain $\bigl|d_n-\frac{n!}e\bigr|<\frac1{n+1}\leq\frac12$. This proves (2).
:::

The convergence is fast. For $n=7$ the proportion is $1854/5040=0.367857\dots$, and $1/e=0.367879\dots$

% history

The problem comes from a game of cards called treize, which means thirteen. A player draws thirteen cards one after the other and calls
the numbers from one to thirteen. The player wins if one of the cards has the number that is called with it. Montmort treated the game in
his book on games of chance {cite:p}`Montmort1713`. He gave the recurrence for the chances of the player in Article 104 of the second
edition, together with a table for one to thirteen cards. In Article 105 he expressed them by the alternating series and explained by the
logarithmic curve what the sum of the infinite series is. The numbers $44$, $265$, and $1854$ occur in the table of Article 106. The
formula was also found by Nikolaus Bernoulli, who corresponded with Montmort about the game, and de Moivre derived it in 1718 by a form of
the inclusion–exclusion principle (Chapter 44, Section 2 of {cite}`HandbookCombinatorics1995`).

Euler studied the same game under the name rencontre in a paper that was printed in 1753. He found the series and remarked that for many
cards the chances are given by the number $e$ (Sections 44 and 50 of {cite}`Euler1753`). Much later he asked, without any game, in how many
ways the elements of a sequence can be arranged such that none stays at its place. He proved the two recurrences of
{prf:ref}`thm-derangement-recurrence` in a paper that he presented in 1779 and that was printed in 1811 {cite:p}`Euler1811`. According to
Stanley the problem was solved first by Montmort, and Euler investigated it independently (Chapter 2, notes of {cite}`Stanley2012`). We have
read the texts of Montmort and Euler in the English translations by Richard Pulskamp.

% formalisation-note

The results of this page are formalised in Mathlib by Henry Swanson, in the files `Basic.lean` and `Finite.lean` of the
folder `Mathlib/Combinatorics/Derangements`, and by Henry Swanson and Patrick Massot in the file `Exponential.lean`.
