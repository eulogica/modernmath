(sec-plunnecke-ruzsa-inequality)=
# The Plünnecke–Ruzsa inequality

A finite set $A$ in an abelian group has small doubling if the sumset $A+A$ is not much larger than $A$. The Plünnecke–Ruzsa
inequality says that in this case all sumsets $A+\dots+A-A-\dots-A$ are small too: if $|A+A|\leq K|A|$, then a sum of $m$ copies
of $A$ and $n$ copies of $-A$ has at most $K^{m+n}|A|$ elements. The proof combines Ruzsa's triangle inequality, which holds in all
groups, with a lemma on the growth of the sets $CA$ under multiplication by a second set.

This page contains the following statements.

* {prf:ref}`def-doubling-constant`: doubling constants and difference constants.
* {prf:ref}`prop-doubling-constant`: simple properties.
* {prf:ref}`thm-ruzsa-triangle-inequality`: Ruzsa's triangle inequality.
* {prf:ref}`lem-plunnecke-petridis`: the growth of product sets.
* {prf:ref}`thm-ruzsa-triangle-inequality-sums`: the triangle inequality for sums in abelian groups.
* {prf:ref}`thm-plunnecke-ruzsa`: the Plünnecke–Ruzsa inequality.
* {prf:ref}`cor-doubling-and-difference`: small doubling and small difference sets.

The number of elements of a finite set $A$ is denoted by $|A|$. For a subset $A$ of a group, $A^{-1}$ is the set of the inverses of
the elements of $A$, $A^0=\{1\}$, and $A^{n+1}=A^nA$. In additive notation these sets are written $-A$ and $nA$, and $A-B$ is the
set $A+(-B)$ of the differences.

:::{prf:definition} Doubling constant, difference constant
:label: def-doubling-constant

Let $A$ and $B$ be finite subsets of a group, and suppose that $A$ is not empty. The numbers

$$
\sigma(A,B)=\frac{|AB|}{|A|}\qquad\text{and}\qquad\delta(A,B)=\frac{|AB^{-1}|}{|A|}
$$

are called the *doubling constant* and the *difference constant* of $A$ and $B$. The doubling constant and the difference
constant of $A$ are $\sigma(A)=\sigma(A,A)$ and $\delta(A)=\delta(A,A)$.
:::

:::{prf:proposition} Doubling constants
:label: prop-doubling-constant

Let $A$ and $B$ be nonempty finite subsets of a group $G$.

1. We have $1\leq\sigma(A,B)\leq|B|$ and $1\leq\delta(A,B)\leq|B|$.
1. We have $\sigma(A,B^{-1})=\delta(A,B)$. If $G$ is abelian, then also $\sigma(A^{-1},B)=\delta(A,B)$.
1. If $G$ is finite, then $\sigma(A,B)\leq|G|/|A|$ and $\delta(A,B)\leq|G|/|A|$.
:::

:::{prf:proof}
(1) {prf:ref}`prop-sumset-size` gives $|A|\leq|AB|\leq|A|\,|B|$. The same holds for $B^{-1}$, which has $|B|$ elements.

(2) The first equation holds by definition. If $G$ is abelian, then $A^{-1}B$ is the set of the inverses of the elements of
$AB^{-1}$, so these two sets have the same number of elements.

(3) The sets $AB$ and $AB^{-1}$ are contained in $G$.
:::

:::{prf:theorem} Ruzsa's triangle inequality
:label: thm-ruzsa-triangle-inequality

Let $A$, $B$, and $C$ be finite subsets of a group. Then

1. $|B|\,|AC^{-1}|\leq|AB^{-1}|\,|CB^{-1}|$ and $|B|\,|A^{-1}C|\leq|B^{-1}A|\,|B^{-1}C|$;
1. $|B|\,|AC^{-1}|\leq|AB|\,|CB|$ and $|B|\,|A^{-1}C|\leq|BA|\,|BC|$.
:::

:::{prf:proof}
For every $x\in AC^{-1}$ we choose $a_x\in A$ and $c_x\in C$ with $x=a_xc_x^{-1}$. Consider the map

$$
B\times AC^{-1}\to AB^{-1}\times CB^{-1},\qquad(b,x)\mapsto(a_xb^{-1},\,c_xb^{-1}).
$$

If $(u,v)$ is the image of $(b,x)$, then $uv^{-1}=a_xc_x^{-1}=x$ and $b=u^{-1}a_x$. So $(u,v)$ determines first $x$ and then $b$, and
the map is injective. This proves the first inequality of (1). We apply it to $A^{-1}$, $B^{-1}$, and $C^{-1}$, and obtain
$|B|\,|A^{-1}C|\leq|A^{-1}B|\,|C^{-1}B|$. The sets $A^{-1}B$ and $C^{-1}B$ consist of the inverses of the elements of $B^{-1}A$ and
$B^{-1}C$, so they have as many elements as these sets. This is the second inequality of (1). For (2) we replace $B$
by $B^{-1}$ in (1).
:::

:::{prf:lemma} Growth of product sets
:label: lem-plunnecke-petridis

Let $A$ and $B$ be finite subsets of a group such that $|AB|\,|A'|\leq|A'B|\,|A|$ for every subset $A'$ of $A$. Then

$$
|CAB|\,|A|\leq|AB|\,|CA|
$$

for every finite subset $C$ of the group.
:::

:::{prf:proof}
We use induction on $|C|$. If $C$ is empty, both sides are $0$. Let $C=C'\cup\{x\}$ with $x\notin C'$, and suppose that the inequality
holds for $C'$. Let $A'$ be the set of all $a\in A$ with $xa\in C'A$. Then $xA\cap C'A=xA'$, and so

$$
|CA|=|C'A|+|xA|-|xA'|=|C'A|+|A|-|A'|.
$$

Since $xA'\subseteq C'A$, we have $xA'B\subseteq C'AB$. Hence $CAB$ is the union of $C'AB$ and $xAB\setminus xA'B$, and

$$
|CAB|\leq|C'AB|+|AB|-|A'B|.
$$

We multiply by $|A|$ and use the hypothesis of the induction and the assumption on $A'$. This gives

$$
|CAB|\,|A|\leq|AB|\,|C'A|+|AB|\,|A|-|AB|\,|A'|=|AB|\,|CA|.
$$
:::

:::{prf:theorem} Triangle inequality for sums
:label: thm-ruzsa-triangle-inequality-sums

Let $A$, $B$, and $C$ be finite subsets of an abelian group. Then

$$
|B|\,|A+C|\leq|A+B|\,|B+C|.
$$
:::

:::{prf:proof}
We may assume that $B$ is not empty. Among the nonempty subsets of $B$ let $U$ be one for which $|U+A|/|U|$ is as small as possible.
Then $|U+A|\,|U'|\leq|U'+A|\,|U|$ for every subset $U'$ of $U$. So we can apply {prf:ref}`lem-plunnecke-petridis` to $U$, $A$,
and $C$. With {prf:ref}`prop-sumset-size` and $U\subseteq B$ we obtain

$$
|A+C|\leq|C+U+A|\leq\frac{|U+A|}{|U|}\,|C+U|\leq\frac{|B+A|}{|B|}\,|C+B|.
$$
:::

:::{prf:theorem} Plünnecke–Ruzsa inequality
:label: thm-plunnecke-ruzsa

Let $A$ and $B$ be finite subsets of an abelian group, and suppose that $A$ is not empty. Then

$$
|mB-nB|\leq\left(\frac{|A+B|}{|A|}\right)^{m+n}|A|\qquad\text{and}\qquad
|mB-nB|\leq\left(\frac{|A-B|}{|A|}\right)^{m+n}|A|
$$

for all integers $m,n\geq0$.
:::

:::{prf:proof}
Among the nonempty subsets of $A$ let $X$ be one for which $K=|X+B|/|X|$ is as small as possible. Then $K\leq|A+B|/|A|$, and
$|X+B|\,|X'|\leq|X'+B|\,|X|$ for every subset $X'$ of $X$. We show that $|X+nB|\leq K^n|X|$ for all $n\geq0$. This is clear for $n=0$.
If it holds for $n$, then {prf:ref}`lem-plunnecke-petridis`, applied to $X$, $B$, and $C=nB$, gives

$$
|X+(n+1)B|=|nB+X+B|\leq K\,|nB+X|\leq K^{n+1}|X|.
$$

{prf:ref}`thm-ruzsa-triangle-inequality` (2) for the sets $mB$, $X$, and $nB$ now shows that

$$
|X|\,|mB-nB|\leq|mB+X|\,|nB+X|\leq K^{m+n}|X|^2.
$$

We divide by $|X|$ and use $|X|\leq|A|$. This is the first inequality. We apply it to $-B$ in place of $B$. The set $m(-B)-n(-B)$
consists of the elements $-x$ with $x\in mB-nB$, so it has $|mB-nB|$ elements, and the second inequality follows.
:::

:::{prf:corollary} Small doubling and small difference sets
:label: cor-doubling-and-difference

Let $A$ be a nonempty finite subset of a group.

1. We have $\delta(A)\leq\sigma(A)^2$.
1. If the group is abelian, then $\sigma(A)\leq\delta(A)^2$.
1. If the group is abelian and $|A+A|\leq K|A|$ for a real number $K$, then $|mA-nA|\leq K^{m+n}|A|$ for all integers $m,n\geq0$.
:::

:::{prf:proof}
(1) {prf:ref}`thm-ruzsa-triangle-inequality` (2) for $A=B=C$ says that $|A|\,|AA^{-1}|\leq|AA|^2$. We divide by $|A|^2$.

(2) {prf:ref}`thm-ruzsa-triangle-inequality-sums` for the sets $A$, $-A$, and $A$ says that $|A|\,|A+A|\leq|A-A|\,|{-A}+A|=|A-A|^2$.
We divide by $|A|^2$.

(3) This is {prf:ref}`thm-plunnecke-ruzsa` for $B=A$.
:::

% history

Plünnecke proved in 1970 an inequality for the numbers of vertices in the layers of a finite directed graph, which has to satisfy a
condition that stands for the commutativity of addition (Theorem 2.5, p. 179 of {cite}`Pluennecke1970`). He applied it to the densities of the
sums $A+jB$ of sets of nonnegative integers (Theorems 3.1 and 3.2, pp. 181–182 of {cite}`Pluennecke1970`). Zhao credits him with a
version of the inequality for sums, and writes that Ruzsa gave a simpler
version of the proof in 1989 and extended the inequality from sums to differences. Zhao calls the proof of Petridis a surprising
breakthrough (Remark 7.3.2 of {cite}`Zhao2023`). Petridis writes that Ruzsa rediscovered the theorem of Plünnecke, and that he combined it with
his triangle inequality. He also writes that Tao had found a purely combinatorial proof with slightly worse bounds before
(Section 1 of {cite}`Petridis2012`). In a survey of 1996 Ruzsa quotes the theorem of Plünnecke and a version for sums with different summands
from the paper of 1989 (Theorems 2.1, 2.3, and 2.4, pp. 283–284 of {cite}`Ruzsa1996`), and deduces
{prf:ref}`thm-ruzsa-triangle-inequality-sums` from the latter ((4.6), p. 287 of {cite}`Ruzsa1996`). We have not seen the paper of 1989.
{prf:ref}`lem-plunnecke-petridis`, which is due to Petridis, holds in all groups. He uses it also for results on product sets in groups that
are not abelian (Theorems 1.6 and 1.7 of {cite}`Petridis2012`). Tao gives another proof of it, which rests on the inequality of
{prf:ref}`lem-hamidoune-connectivity` (1) (Theorem 4.1 of {cite}`Tao2013`).

Tao says that the triangle inequality was first established by Ruzsa in the commutative case, and that the argument extends easily to all
groups (Remark 3.3 of {cite}`Tao2008`). Ruzsa's survey of 1996 states it for commutative groups and refers for the proof to an earlier paper,
which we have not seen (Theorem 4.2, p. 287 of {cite}`Ruzsa1996`). The name comes from the function
$d(A,B)=\log\bigl(|AB^{-1}|/\sqrt{|A|\,|B|}\bigr)$, which is called the Ruzsa distance. The first inequality of
{prf:ref}`thm-ruzsa-triangle-inequality` says that $d(A,C)\leq d(A,B)+d(B,C)$. The Ruzsa
distance is
not a metric, because $d(A,A)$ is not $0$ in general (Remark 7.2.3 of {cite}`Zhao2023`). Breuillard uses it for the first part of
{prf:ref}`cor-doubling-and-difference` (Section 2.2 of {cite}`Breuillard2016`). For commutative groups the first two parts are in Ruzsa's
survey, which says that Freiman and Pigaev had compared the two numbers before (p. 286, with Theorem 4.1 of {cite}`Ruzsa1996`).

A subgroup $H$ satisfies $HH=H$. Tointon explains that a set of small doubling has an approximate version of this property, and that by
{prf:ref}`thm-plunnecke-ruzsa` the sets $mA$ have it too, if the group is abelian (Section 3 of {cite}`Tointon2020`).

% formalisation-note

The results of this page are formalised in Mathlib, in the folder `Mathlib/Combinatorics/Additive`: by Yaël Dillies and
George Shakan in the file `PluenneckeRuzsa.lean`, and by Yaël Dillies in the file `DoublingConst.lean`. The proof of
{prf:ref}`thm-plunnecke-ruzsa` in Mathlib also follows Petridis.
