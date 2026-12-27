(sec-intersecting-families)=
# Intersecting families and correlation inequalities

A family of sets is called intersecting if any two of its members have an element in common. All the subsets of a finite set $X$
that contain a fixed element form an intersecting family. This page shows that no intersecting family of subsets of $X$ is
larger, and that the same is true for families of sets with $r$ elements if $r\leq|X|/2$, which is the Erdős–Ko–Rado theorem.
For unions of several intersecting families we need an inequality that compares the size of the intersection of two families with
the product of their sizes. It says that, for a set chosen at random, the properties of belonging to one up-set
and of belonging to another one are positively correlated. Such correlation inequalities are consequences of the four functions
theorem, which holds in all distributive lattices.

This page contains the following statements.

* {prf:ref}`def-intersecting-family`: intersecting families.
* {prf:ref}`prop-intersecting-bound`: maximal intersecting families contain exactly half of all subsets.
* {prf:ref}`thm-erdos-ko-rado`: the Erdős–Ko–Rado theorem.
* {prf:ref}`thm-four-functions`: the four functions theorem.
* {prf:ref}`cor-meets-and-joins`: the number of meets and joins of the elements of two sets.
* {prf:ref}`cor-marica-schonheim`: the number of differences of the members of two families.
* {prf:ref}`thm-kleitman-correlation`: Kleitman's correlation inequality for up-sets and down-sets.
* {prf:ref}`thm-union-intersecting-families`: the size of a union of intersecting families.
* {prf:ref}`thm-holley`: Holley's inequality.
* {prf:ref}`thm-fkg`: the FKG inequality.

Families of subsets, uniform families, up-sets, and down-sets are defined in {prf:ref}`def-set-family`, and lattices in
{prf:ref}`def-lattice`. As on [](#sec-sperner-theorem), $\mathcal{P}(X)$ is the set of all subsets of $X$, and
$\mathcal{A}^{c}=\{X\setminus A:A\in\mathcal{A}\}$ for a family $\mathcal{A}$ of subsets of $X$. If $L$ is a lattice and
$S,T\subseteq L$, we write

$$
S\wedge T=\{a\wedge b:a\in S,\ b\in T\}\quad\text{and}\quad S\vee T=\{a\vee b:a\in S,\ b\in T\}.
$$

In the lattice $\mathcal{P}(X)$ the meet is the intersection and the join is the union.

:::{prf:definition} Intersecting family
:label: def-intersecting-family

Let $X$ be a finite set. A family $\mathcal{A}$ of subsets of $X$ is *intersecting* if $A\cap B\neq\emptyset$ for all
$A,B\in\mathcal{A}$.
:::

For $A=B$ the condition says that the members of an intersecting family are nonempty. Every subfamily of an intersecting family is
intersecting.

:::{prf:proposition} Maximal intersecting families
:label: prop-intersecting-bound

Let $X$ be a set with $n\geq1$ elements and let $\mathcal{A}$ be an intersecting family of subsets of $X$.

1. We have $|\mathcal{A}|\leq2^{n-1}$.
1. There is an intersecting family of subsets of $X$ that contains $\mathcal{A}$ and has $2^{n-1}$ members. So
   $|\mathcal{A}|=2^{n-1}$ if and only if $\mathcal{A}$ is not a proper subset of another intersecting family of subsets of $X$.
1. If $|\mathcal{A}|=2^{n-1}$, then $\mathcal{A}$ is an up-set, and for every $A\subseteq X$ exactly one of the sets $A$ and
   $X\setminus A$ belongs to $\mathcal{A}$.
:::

:::{prf:proof}
The set $\mathcal{P}(X)$ is the disjoint union of $2^{n-1}$ pairs $\{A,X\setminus A\}$, and $\mathcal{A}$ contains at most one set
from each pair, since $A\cap(X\setminus A)=\emptyset$. This shows (1).

As $\mathcal{P}(X)$ is finite, $\mathcal{A}$ is contained in an intersecting family $\mathcal{B}$ that is not a proper subset of
another one. We show that $\mathcal{B}$ is an up-set that contains one set from each pair. If $A\in\mathcal{B}$ and
$A\subseteq A'\subseteq X$, then $A'$ meets $A'$ and every member of $\mathcal{B}$, so $\mathcal{B}\cup\{A'\}$ is intersecting,
and $A'\in\mathcal{B}$. So $\mathcal{B}$ is an up-set. The family $\mathcal{B}\cup\{X\}$ is intersecting, because $X$ and the
members of $\mathcal{B}$ are nonempty, so $X\in\mathcal{B}$. Let $A\subseteq X$ with $A\notin\mathcal{B}$. If $A=\emptyset$, then
$X\setminus A=X\in\mathcal{B}$. If $A\neq\emptyset$, there is $B\in\mathcal{B}$ with $A\cap B=\emptyset$, since
$\mathcal{B}\cup\{A\}$ is not intersecting. Then $B\subseteq X\setminus A$, so $X\setminus A\in\mathcal{B}$. Hence
$|\mathcal{B}|=2^{n-1}$. This shows the first assertion of (2), and the second one follows from it and from (1). If
$|\mathcal{A}|=2^{n-1}$, then $\mathcal{A}=\mathcal{B}$, and we get (3).
:::

:::{prf:theorem} Erdős–Ko–Rado theorem
:label: thm-erdos-ko-rado

Let $X$ be a set with $n$ elements, let $1\leq r\leq n/2$, and let $\mathcal{A}$ be an intersecting $r$-uniform family of subsets
of $X$. Then

$$
|\mathcal{A}|\leq\binom{n-1}{r-1}.
$$

Equality holds if $\mathcal{A}$ consists of all the subsets of $X$ with $r$ elements that contain a fixed element of $X$.
:::

:::{prf:proof}
The last assertion is clear. Suppose that $|\mathcal{A}|>\binom{n-1}{r-1}$. The family $\mathcal{A}^{c}$ is $(n-r)$-uniform and has
$|\mathcal{A}|$ members, and $\binom{n-1}{r-1}=\binom{n-1}{n-r}$. We put $i=n-2r\geq0$. By
{prf:ref}`cor-kruskal-katona-lovasz`, applied to $\mathcal{A}^{c}$ with $k=n-1$ and with $n-r\leq n-1$ instead of $r$, the
family $\partial^i(\mathcal{A}^{c})$ has at least $\binom{n-1}{r}$ members. By {prf:ref}`prop-shadow-properties` they have
$r$ elements, and each of them is contained in a set $X\setminus A$ with $A\in\mathcal{A}$. So each of them is disjoint
from a member of $\mathcal{A}$ and does not belong to $\mathcal{A}$. Hence the number of subsets of $X$ with $r$ elements is at least

$$
|\mathcal{A}|+\binom{n-1}{r}>\binom{n-1}{r-1}+\binom{n-1}{r}=\binom{n}{r},
$$

which is absurd.
:::

If $r>n/2$, the condition of the theorem is empty: any two subsets of $X$ with $r$ elements have an element in common.

:::{prf:theorem} Four functions theorem
:label: thm-four-functions

Let $L$ be a distributive lattice and let $f_1,f_2,f_3,f_4\colon L\to[0,\infty)$ be functions with

$$
f_1(a)\,f_2(b)\leq f_3(a\wedge b)\,f_4(a\vee b)\quad\text{for all }a,b\in L.
$$ (eq-four-functions)

Then all finite sets $S,T\subseteq L$ satisfy

$$
\Bigl(\sum_{a\in S}f_1(a)\Bigr)\Bigl(\sum_{b\in T}f_2(b)\Bigr)
\leq\Bigl(\sum_{c\in S\wedge T}f_3(c)\Bigr)\Bigl(\sum_{d\in S\vee T}f_4(d)\Bigr).
$$
:::

:::{prf:proof}
*The numerical inequality.* Let $a_0,a_1,b_0,b_1,c_0,c_1,d_0,d_1\geq0$ be real numbers with

$$
a_0b_0\leq c_0d_0,\quad a_1b_0\leq c_0d_1,\quad a_0b_1\leq c_0d_1,\quad a_1b_1\leq c_1d_1.
$$

We show that $(a_0+a_1)(b_0+b_1)\leq(c_0+c_1)(d_0+d_1)$. Let $m=c_0d_1$. If $m=0$, then $a_1b_0=a_0b_1=0$, and the left-hand side
is $a_0b_0+a_1b_1\leq c_0d_0+c_1d_1$. If $m>0$, then $d_0\geq a_0b_0/c_0$ and $c_1\geq a_1b_1/d_1$. With $p=a_1b_0$ and
$q=a_0b_1$ we have $a_0b_0a_1b_1=pq$, so the right-hand side is at least

$$
\Bigl(c_0+\frac{a_1b_1}{d_1}\Bigr)\Bigl(\frac{a_0b_0}{c_0}+d_1\Bigr)=a_0b_0+a_1b_1+m+\frac{pq}{m}.
$$

Since $p\leq m$ and $q\leq m$, we have $m+pq/m-p-q=(m-p)(m-q)/m\geq0$. This shows the inequality.

*Sums over all subsets of a finite set.* Let $L=\mathcal{P}(Z)$ for a finite set $Z$, and let $S=T=L$. We use induction on
$|Z|$. If $Z$ is empty, the assertion is {eq}`eq-four-functions` for $a=b=\emptyset$. Let $z\in Z$ and $Z'=Z\setminus\{z\}$. For
$A\subseteq Z'$ and $j\in\{1,2,3,4\}$ let $f_j'(A)=f_j(A)+f_j(A\cup\{z\})$. For $A,B\subseteq Z'$ we apply the numerical inequality to
the numbers

$$
\begin{aligned}
a_0&=f_1(A),&a_1&=f_1(A\cup\{z\}),\\
b_0&=f_2(B),&b_1&=f_2(B\cup\{z\}),\\
c_0&=f_3(A\cap B),&c_1&=f_3((A\cap B)\cup\{z\}),\\
d_0&=f_4(A\cup B),&d_1&=f_4(A\cup B\cup\{z\}).
\end{aligned}
$$

Its hypotheses are cases of {eq}`eq-four-functions`. So
$f_1'(A)\,f_2'(B)\leq f_3'(A\cap B)\,f_4'(A\cup B)$. By the induction hypothesis the assertion holds for the functions $f_j'$ on
$\mathcal{P}(Z')$, and the sum of $f_j'$ over $\mathcal{P}(Z')$ is the sum of $f_j$ over $\mathcal{P}(Z)$.

*The general case.* We may assume that $S$ and $T$ are nonempty. Let $M$ be the set of all joins $a_1\vee\dots\vee a_k$ with
$k\geq1$ in which each $a_i$ is a meet of one or more elements of $S\cup T$. It is finite, since $S\cup T$ is finite, and it is closed under joins. By the distributive law it is also closed under
meets. For different elements $a$ and $b$ of $M$ we have $a\not\leq b$ or $b\not\leq a$. So by {prf:ref}`lem-prime-filter`
there is a finite set $Z$ of prime filters in the distributive lattice $M$ such that for any two different elements of $M$ one of
the filters in $Z$ contains exactly one of them. For $a\in M$ let $h(a)$ be the set of the filters in $Z$ that contain $a$. A
filter contains $a\wedge b$ if and only if it contains $a$ and $b$, and a prime filter contains $a\vee b$ if and only if it contains $a$ or
$b$. So $h$ is an injective map from $M$ to $\mathcal{P}(Z)$ with $h(a\wedge b)=h(a)\cap h(b)$ and $h(a\vee b)=h(a)\cup h(b)$.

We define functions $g_1,\dots,g_4\colon\mathcal{P}(Z)\to[0,\infty)$. Let $g_1(h(a))=f_1(a)$ for $a\in S$, let $g_2(h(a))=f_2(a)$ for
$a\in T$, let $g_3(h(a))=f_3(a)$ for $a\in S\wedge T$, and let $g_4(h(a))=f_4(a)$ for $a\in S\vee T$. All the other
values are $0$. These functions satisfy {eq}`eq-four-functions`. Indeed, if $g_1(A)\,g_2(B)\neq0$, then $A=h(a)$ and $B=h(b)$ with
$a\in S$ and $b\in T$, and $g_3(A\cap B)=f_3(a\wedge b)$ and $g_4(A\cup B)=f_4(a\vee b)$. So the assertion follows from the
case of $\mathcal{P}(Z)$.
:::

:::{prf:corollary} Numbers of meets and joins
:label: cor-meets-and-joins

Let $L$ be a distributive lattice and let $S$ and $T$ be finite subsets of $L$. Then

$$
|S|\,|T|\leq|S\wedge T|\,|S\vee T|.
$$
:::

:::{prf:proof}
This is {prf:ref}`thm-four-functions` for functions that are equal to $1$ everywhere.
:::

:::{prf:corollary} Marica–Schönheim inequality
:label: cor-marica-schonheim

Let $X$ be a finite set, and let $\mathcal{A}$ and $\mathcal{B}$ be families of subsets of $X$. Then

$$
|\mathcal{A}|\,|\mathcal{B}|\leq
|\{A\setminus B:A\in\mathcal{A},\ B\in\mathcal{B}\}|\cdot|\{B\setminus A:A\in\mathcal{A},\ B\in\mathcal{B}\}|.
$$

In particular, there are at least $|\mathcal{A}|$ different sets of the form $A\setminus A'$ with $A,A'\in\mathcal{A}$.
:::

:::{prf:proof}
We apply {prf:ref}`cor-meets-and-joins` to the lattice $\mathcal{P}(X)$ and the families $\mathcal{A}$ and $\mathcal{B}^{c}$. For
$A\in\mathcal{A}$ and $B\in\mathcal{B}$ we have $A\cap(X\setminus B)=A\setminus B$ and
$A\cup(X\setminus B)=X\setminus(B\setminus A)$. So $\mathcal{A}\wedge\mathcal{B}^{c}$ is the family of the sets $A\setminus B$, and
$\mathcal{A}\vee\mathcal{B}^{c}$ has as many members as the family of the sets $B\setminus A$. The last assertion is the case
$\mathcal{A}=\mathcal{B}$.
:::

:::{prf:theorem} Kleitman's correlation inequality
:label: thm-kleitman-correlation

Let $X$ be a set with $n$ elements, and let $\mathcal{A}$ and $\mathcal{B}$ be families of subsets of $X$.

1. If $\mathcal{A}$ and $\mathcal{B}$ are both up-sets or both down-sets, then
   $|\mathcal{A}|\,|\mathcal{B}|\leq2^n\,|\mathcal{A}\cap\mathcal{B}|$.
1. If one of them is an up-set and the other one is a down-set, then
   $2^n\,|\mathcal{A}\cap\mathcal{B}|\leq|\mathcal{A}|\,|\mathcal{B}|$.
:::

:::{prf:proof}
Let $\mathcal{A}$ and $\mathcal{B}$ be up-sets. Then
$\mathcal{A}\vee\mathcal{B}\subseteq\mathcal{A}\cap\mathcal{B}$, since $A\cup B$ contains $A$ and $B$. As
$\mathcal{A}\wedge\mathcal{B}$ has at most $2^n$ members, (1) follows from {prf:ref}`cor-meets-and-joins`. If both are
down-sets, we have $\mathcal{A}\wedge\mathcal{B}\subseteq\mathcal{A}\cap\mathcal{B}$ and use the same argument. In (2) let
$\mathcal{A}$ be an up-set and $\mathcal{B}$ a down-set. Then $\mathcal{P}(X)\setminus\mathcal{B}$ is an up-set, and (1) gives

$$
|\mathcal{A}|\,(2^n-|\mathcal{B}|)\leq2^n\,|\mathcal{A}\setminus\mathcal{B}|=2^n\,(|\mathcal{A}|-|\mathcal{A}\cap\mathcal{B}|),
$$

which is the assertion.
:::

If we choose a subset of $X$ at random, and all the subsets are equally likely, then (1) says that the probability of
$\mathcal{A}\cap\mathcal{B}$ is at least the product of the probabilities of $\mathcal{A}$ and $\mathcal{B}$.

:::{prf:theorem} Union of intersecting families
:label: thm-union-intersecting-families

Let $X$ be a set with $n$ elements, let $0\leq s\leq n$, and let $\mathcal{A}_1,\dots,\mathcal{A}_s$ be intersecting families of
subsets of $X$. Then

$$
|\mathcal{A}_1\cup\dots\cup\mathcal{A}_s|\leq2^n-2^{n-s}.
$$

Equality holds if there are different elements $x_1,\dots,x_s$ of $X$ such that $\mathcal{A}_j$ is the family of all the subsets of
$X$ that contain $x_j$.
:::

:::{prf:proof}
In the last case the sets that do not belong to the union are the subsets of $X\setminus\{x_1,\dots,x_s\}$, so equality holds. We show
the inequality by induction on $s$. It is trivial for $s=0$. Let $s\geq1$. By {prf:ref}`prop-intersecting-bound` we may assume
that every family $\mathcal{A}_j$ is an up-set with $2^{n-1}$ members. Let $\mathcal{D}$ be the family of the subsets of $X$ that do not
belong to $\mathcal{A}_1\cup\dots\cup\mathcal{A}_{s-1}$, and let $\mathcal{E}=\mathcal{P}(X)\setminus\mathcal{A}_s$. They are down-sets
with $|\mathcal{D}|\geq2^{n-s+1}$ by the induction hypothesis and $|\mathcal{E}|=2^{n-1}$. So
$|\mathcal{D}\cap\mathcal{E}|\geq2^{-n}\,|\mathcal{D}|\,|\mathcal{E}|\geq2^{n-s}$ by {prf:ref}`thm-kleitman-correlation`(1). The
members of $\mathcal{D}\cap\mathcal{E}$ are the sets that do not belong to $\mathcal{A}_1\cup\dots\cup\mathcal{A}_s$.
:::

The last two results concern sums over a finite distributive lattice $L$ with weights. A function $f\colon L\to\mathbb{R}$ is
*increasing* if $a\leq b$ implies $f(a)\leq f(b)$.

:::{prf:theorem} Holley's inequality
:label: thm-holley

Let $L$ be a finite distributive lattice and let $f,g\colon L\to[0,\infty)$ be functions with $\sum_{a\in L}f(a)=\sum_{a\in L}g(a)$
and

$$
f(a)\,g(b)\leq f(a\wedge b)\,g(a\vee b)\quad\text{for all }a,b\in L.
$$

Then every increasing function $h\colon L\to[0,\infty)$ satisfies

$$
\sum_{a\in L}h(a)\,f(a)\leq\sum_{a\in L}h(a)\,g(a).
$$
:::

:::{prf:proof}
The functions $f_1=hf$, $f_2=g$, $f_3=f$, and $f_4=hg$ satisfy the hypothesis of {prf:ref}`thm-four-functions`, since

$$
h(a)\,f(a)\,g(b)\leq h(a)\,f(a\wedge b)\,g(a\vee b)\leq f(a\wedge b)\,h(a\vee b)\,g(a\vee b).
$$

Let $m$ be the common value of the sums of $f$ and $g$ over $L$. For $S=T=L$ the theorem gives
$m\sum_{a\in L}h(a)f(a)\leq m\sum_{a\in L}h(a)g(a)$. If $m>0$, this is the assertion. If $m=0$, then $f=g=0$.
:::

:::{prf:theorem} FKG inequality
:label: thm-fkg

Let $L$ be a finite distributive lattice and let $\mu\colon L\to[0,\infty)$ be a function with

$$
\mu(a)\,\mu(b)\leq\mu(a\wedge b)\,\mu(a\vee b)\quad\text{for all }a,b\in L.
$$

Then all increasing functions $f,g\colon L\to\mathbb{R}$ satisfy

$$
\Bigl(\sum_{a\in L}\mu(a)\,f(a)\Bigr)\Bigl(\sum_{a\in L}\mu(a)\,g(a)\Bigr)
\leq\Bigl(\sum_{a\in L}\mu(a)\Bigr)\Bigl(\sum_{a\in L}\mu(a)\,f(a)\,g(a)\Bigr).
$$
:::

:::{prf:proof}
Suppose first that $f$ and $g$ have no negative values. The functions $f_1=\mu f$, $f_2=\mu g$, $f_3=\mu$, and $f_4=\mu fg$ satisfy
the hypothesis of {prf:ref}`thm-four-functions`, since

$$
\mu(a)\,f(a)\,\mu(b)\,g(b)\leq\mu(a\wedge b)\,\mu(a\vee b)\,f(a\vee b)\,g(a\vee b).
$$

For $S=T=L$ the theorem gives the assertion. For arbitrary $f$ and $g$ we choose a real number $t$ such that $f+t$ and $g+t$ have no
negative values. If we replace $f$ by $f+t$, both sides of the inequality change by the same number
$t\,\bigl(\sum_{a\in L}\mu(a)\bigr)\bigl(\sum_{a\in L}\mu(a)\,g(a)\bigr)$, and the same is true for $g$. So the
inequality for $f+t$ and $g+t$ implies the one for $f$ and $g$.
:::

If $\mu$ is a probability distribution on $L$, the inequality says that the expected value of $fg$ is at least the product of the expected
values of $f$ and $g$. For $L=\mathcal{P}(X)$, for constant $\mu$, and for functions that are $1$ on an up-set and $0$ elsewhere, it is
{prf:ref}`thm-kleitman-correlation`(1).

% history

Erdős, Ko, and Rado proved their theorem in 1938, but published it only in 1961, because there was little interest in such questions
(Chapter 4 of {cite}`FranklTokushige2018`). Their paper starts from Sperner's theorem and treats, more generally, antichains whose members have at
most $r$ elements (Theorem 1 of {cite}`ErdosKoRado1961`). Katona gave a short proof by cyclic permutations in 1972 {cite:p}`Katona1972`. The proof
given here deduces the theorem from the Kruskal–Katona theorem. The bound $2^{n-1}$ and the structure of the maximal intersecting families are
explained in the survey of Erdős and Kleitman of 1974, which also discusses unions of intersecting families
(Section 1 of {cite}`ErdosKleitman1974`).

Kleitman found his inequality in 1966, for an up-set and a down-set, to prove the bound for unions of intersecting families, which Erdős had
conjectured (pp. 153–154 of {cite}`Kleitman1966`). Frankl and Tokushige extend both results to product measures (Chapter 13 of
{cite}`FranklTokushige2018`). Marica and Schönheim proved in 1969 that a family has at least as many differences as members, in connection
with a question of Graham on the quotients of integers by their greatest common divisors (Theorem, p. 635 of {cite}`MaricaSchonheim1969`).
In statistical mechanics Fortuin, Kasteleyn, and Ginibre published the inequality that is named after them in 1971 (Proposition 1, p. 91 of
{cite}`FortuinKasteleynGinibre1971`). Holley proved in 1974 that two strictly positive probability distributions on a lattice of sets, under
the condition of {prf:ref}`thm-holley`, are the distributions of the two members of a random pair $A\supseteq B$. The paper deduces from
this Holley's inequality and that of Fortuin, Kasteleyn, and Ginibre (Theorem 6 and Corollaries 11 and 12 of {cite}`Holley1974`).

The four functions theorem of Ahlswede and Daykin of 1978 contains all these inequalities as special cases {cite:p}`AhlswedeDaykin1978`. The authors
derived them in a second paper in 1979 (Section 9 of {cite}`AhlswedeDaykin1979`), and their proofs on this page follow that paper. The theorem
is also called the Ahlswede–Daykin inequality. The *Handbook of combinatorics* treats it together with an application to
linear extensions of ordered sets (Chapter 8, Section 5 of {cite}`HandbookCombinatorics1995`).

% formalisation-note

The results of this page are formalised in Mathlib in the folder `Mathlib/Combinatorics/SetFamily`, in the files
`Intersecting.lean`, `Kleitman.lean`, `HarrisKleitman.lean`, and `FourFunctions.lean` by Yaël Dillies, and in
`KruskalKatona.lean` by Bhavik Mehta and Yaël Dillies, which contains the Erdős–Ko–Rado theorem. Mathlib names the correlation inequality after
Harris and Kleitman. The cases of equality are not stated in Mathlib.
