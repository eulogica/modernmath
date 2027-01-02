(sec-approximate-groups)=
# Small tripling and approximate groups

In a group that is not abelian, a finite set $A$ can have few products of two elements and many products of three elements. If the
number of the products of three elements is small, however, then the products of any fixed number of elements of $A$ and their
inverses are few too. An approximate group is a symmetric set $A$ with $1\in A$ such that $A^2$ is covered by a small number of
translates of $A$. Sets with small tripling and finite approximate groups are closely related: a finite approximate group has
small tripling, and the square of a finite symmetric set with small tripling that contains $1$ is an approximate group.

This page contains the following statements.

* {prf:ref}`ex-doubling-not-tripling`: small doubling without small tripling.
* {prf:ref}`thm-small-tripling`: small tripling implies small powers.
* {prf:ref}`lem-ruzsa-covering`: Ruzsa's covering lemma.
* {prf:ref}`def-covered-by-translates`: covering a set by translates of another one.
* {prf:ref}`prop-covered-by-translates`: simple properties.
* {prf:ref}`def-approximate-subgroup`: approximate subgroups.
* {prf:ref}`prop-approximate-subgroup`: powers, images, and the case of the constant $1$.
* {prf:ref}`thm-small-tripling-approximate`: approximate subgroups from sets with small tripling.
* {prf:ref}`thm-approximate-subgroup-intersection`: intersections of approximate subgroups.

For subsets $A$ and $B$ of a group, $AB$ is the product set, $A^{-1}$ is the set of the inverses of the elements of $A$, $A^0=\{1\}$, and
$A^{n+1}=A^nA$. A set $A$ is *symmetric* if $A^{-1}=A$. A *left translate* of $A$ is a set of the form $gA$. The number of
elements of a finite set $A$ is denoted by $|A|$.

:::{prf:example} Small doubling without small tripling
:label: ex-doubling-not-tripling

Let $H$ be a finite subgroup of a group $G$ and let $x\in G$ be an element with $H\cap xHx^{-1}=\{1\}$. Then the set $A=H\cup\{x\}$
satisfies $|A^2|\leq3|A|$ and $|A^3|\geq|H|^2\geq(|A|-1)^2$.

For example, let $\mathbb{F}$ be a finite field with $q$ elements, and let $G$ be the group of the maps $t\mapsto at+b$ of $\mathbb{F}$ with
$a,b\in\mathbb{F}$ and $a\neq0$. We can take the group $H$ of the maps $t\mapsto at$, which has $q-1$ elements, and the map $x$ with
$x(t)=t+1$.
:::

:::{prf:proof}
The set $A^2$ is the union of $H$, $Hx$, $xH$, and $\{x^2\}$. If $x\in H$, then $H=H\cap xHx^{-1}=\{1\}$ and $A=\{1\}$, and the
assertions hold. If $x\notin H$, then $|A|=|H|+1$ and $|A^2|\leq3|H|+1\leq3|A|$. The set $A^3$ contains $HxH$. If $hxk=h'xk'$ with
$h,k,h',k'\in H$, then $h'^{-1}h=xk'k^{-1}x^{-1}\in H\cap xHx^{-1}$. So $h=h'$ and $k=k'$, and $|HxH|=|H|^2$.

In the example $H$ is the set of the maps in $G$ that fix $0$, and $xHx^{-1}$ is the set of the maps in $G$ that fix $x(0)=1$. A map
$t\mapsto at+b$ that fixes $0$ and $1$ is the identity.
:::

:::{prf:theorem} Small tripling implies small powers
:label: thm-small-tripling

Let $A$ be a finite subset of a group with $|A^3|\leq K|A|$ for a real number $K$, and let $m\geq3$ be an integer.

1. For all $\varepsilon_1,\dots,\varepsilon_m\in\{1,-1\}$ we have $|A^{\varepsilon_1}\cdots A^{\varepsilon_m}|\leq K^{3(m-2)}|A|$.
1. If $A$ is symmetric, then $|A^m|\leq K^{m-2}|A|$.
:::

:::{prf:proof}
We may assume that $A$ is not empty. Then $|A|\leq|A^2|\leq|A^3|\leq K|A|$ by {prf:ref}`prop-sumset-size`, and so $K\geq1$.

We first show the following. Let $k$ be a real number such that $|A^{\varepsilon_1}A^{\varepsilon_2}A^{\varepsilon_3}|\leq k|A|$ for all
$\varepsilon_1,\varepsilon_2,\varepsilon_3\in\{1,-1\}$. Then $|A^{\varepsilon_1}\cdots A^{\varepsilon_m}|\leq k^{m-2}|A|$ for all
$m\geq3$ and all
$\varepsilon_1,\dots,\varepsilon_m\in\{1,-1\}$. We use induction on $m$. The case $m=3$ is the assumption. For the step from $m$ to $m+1$ let
$V=A^{-\varepsilon_2}A^{-\varepsilon_1}$ and $W=A^{\varepsilon_3}\cdots A^{\varepsilon_{m+1}}$. Then
$V^{-1}W=A^{\varepsilon_1}\cdots A^{\varepsilon_{m+1}}$, and
{prf:ref}`thm-ruzsa-triangle-inequality` (2) gives

$$
|A|\,|A^{\varepsilon_1}\cdots A^{\varepsilon_{m+1}}|\leq|AV|\,|AW|\leq k|A|\cdot k^{m-2}|A|,
$$

because $AV$ is a product of three factors and $AW$ is a product of $m$ factors.

(2) If $A$ is symmetric, all products of three factors are equal to $A^3$, and we can take $k=K$.

(1) It is enough to show that all products of three factors have at most $K^3|A|$ elements. This holds for $AAA$. By
{prf:ref}`thm-ruzsa-triangle-inequality` (2) we have

$$
|A|\,|A^{-1}AA|\leq|AA|\,|AAA|\leq K^2|A|^2,
$$

so $|A^{-1}AA|\leq K^2|A|$. The set $A^{-1}A^{-1}A$ consists of the inverses of the elements of $A^{-1}AA$, so it has the same number of
elements. The set $A^{-1}$ satisfies the assumption of the theorem too, because $(A^{-1})^3$ consists of the inverses of the elements
of $A^3$. So $AA^{-1}A^{-1}$ and $AAA^{-1}$ also have at most $K^2|A|$ elements. We apply
{prf:ref}`thm-ruzsa-triangle-inequality` (2) once more, to the symmetric set $AA^{-1}$ and to $A$. This gives

$$
|A|\,|AA^{-1}A|\leq|AAA^{-1}|\,|AA|\leq K^3|A|^2,
$$

so $|AA^{-1}A|\leq K^3|A|$. The same holds for $A^{-1}AA^{-1}$, because we can replace $A$ by $A^{-1}$. Since
$|(A^{-1})^3|=|A^3|\leq K|A|$ and $K\geq1$, all cases are covered.
:::

:::{prf:lemma} Ruzsa's covering lemma
:label: lem-ruzsa-covering

Let $A$ and $B$ be finite subsets of a group with $|AB|\leq K|B|$ for a real number $K$, and suppose that $B$ is not empty. Then there is
a set $F\subseteq A$ with $|F|\leq K$ and $A\subseteq FBB^{-1}$.
:::

:::{prf:proof}
Let $F$ be a subset of $A$ with the largest possible number of elements such that the sets $xB$ with $x\in F$ are pairwise disjoint.
Then $|F|\,|B|=|FB|\leq|AB|\leq K|B|$, so $|F|\leq K$. Let $a\in A$. By the choice of $F$ there is an $x\in F$ such that
$aB\cap xB\neq\emptyset$; if $a\in F$, we take $x=a$. So $ab=xb'$ for some $b,b'\in B$, and $a=xb'b^{-1}\in FBB^{-1}$.
:::

:::{prf:definition} Covering by translates
:label: def-covered-by-translates

Let $A$ and $B$ be subsets of a group $G$ and let $K$ be a real number. The set $A$ is *covered by at most $K$ left translates* of $B$
if there is a finite set $F\subseteq G$ with $|F|\leq K$ and $A\subseteq FB$.
:::

:::{prf:proposition} Covering by translates
:label: prop-covered-by-translates

Let $A$, $B$, and $C$ be subsets of a group, and let $K$ and $L$ be real numbers.

1. If $A\subseteq B$, then $A$ is covered by at most $1$ left translate of $B$. The set $A$ is covered by at most $0$ left translates
   of $B$ if and only if it is empty.
1. Let $A$ be covered by at most $K$ left translates of $B$. If $A'\subseteq A$, $B\subseteq B'$, and $K\leq L$, then $A'$ is covered by at
   most $L$ left translates of $B'$.
1. If $A$ is covered by at most $K$ left translates of $B$ and $B$ is covered by at most $L$ left translates of $C$, then $A$ is
   covered by at most $KL$ left translates of $C$.
:::

:::{prf:proof}
(1) If $A\subseteq B$, we take $F=\{1\}$. If $|F|\leq0$, then $F$ and $FB$ are empty.

(2) If $A\subseteq FB$, then $A'\subseteq FB'$.

(3) Let $A\subseteq FB$ and $B\subseteq F'C$ with $|F|\leq K$ and $|F'|\leq L$. Then $A\subseteq FF'C$, and $|FF'|\leq|F|\,|F'|\leq KL$ by
{prf:ref}`prop-sumset-size`.
:::

:::{prf:definition} Approximate subgroup
:label: def-approximate-subgroup

Let $K$ be a real number. A subset $A$ of a group is called a *$K$-approximate subgroup* if $1\in A$, $A^{-1}=A$, and $A^2$ is covered
by at most $K$ left translates of $A$.
:::

:::{prf:proposition} Approximate subgroups
:label: prop-approximate-subgroup

Let $A$ be a $K$-approximate subgroup of a group $G$.

1. We have $K\geq1$, and $A$ is an $L$-approximate subgroup for every real number $L\geq K$.
1. If $A$ is finite, then $|A^n|\leq K^{n-1}|A|$ for every integer $n\geq1$.
1. If $f$ is a homomorphism from $G$ to a group, then $f(A)$ is a $K$-approximate subgroup.
1. A subset of $G$ is a $1$-approximate subgroup if and only if it is a subgroup.
:::

:::{prf:proof}
Let $F$ be a finite set with $|F|\leq K$ and $A^2\subseteq FA$.

(1) Since $1\in A^2$, the set $F$ is not empty, and so $K\geq1$. The second assertion follows from
{prf:ref}`prop-covered-by-translates` (2).

(2) By induction we have $A^n\subseteq F^{n-1}A$ for all $n\geq1$, because $A^{n+1}\subseteq F^{n-1}A^2\subseteq F^nA$. So
$|A^n|\leq|F|^{n-1}|A|\leq K^{n-1}|A|$ by {prf:ref}`prop-sumset-size`.

(3) We have $1=f(1)\in f(A)$, $f(A)^{-1}=f(A^{-1})=f(A)$, and $f(A)^2=f(A^2)\subseteq f(F)f(A)$, where $|f(F)|\leq|F|$.

(4) If $H$ is a subgroup, then $1\in H$, $H^{-1}=H$, and $H^2=H$. Conversely let $K=1$. Then $F=\{x\}$ for an element $x$, and
$x^{-1}A^2\subseteq A$. Since $1\in A^2$, we have $x^{-1}\in A$. So $x^{-1}\in A^2$, and $x^{-2}\in x^{-1}A^2\subseteq A$. Since $A$
is symmetric,
$x^2\in A$. Hence

$$
A^2\subseteq xA=x^{-1}x^2A\subseteq x^{-1}A^2\subseteq A,
$$

and $A$ is a subgroup.
:::

:::{prf:theorem} Approximate subgroups from small tripling
:label: thm-small-tripling-approximate

Let $A$ be a finite symmetric subset of a group with $1\in A$ and $|A^3|\leq K|A|$ for a real number $K$. Then $A^2$ is a
$K^3$-approximate subgroup.
:::

:::{prf:proof}
The set $A^2$ is symmetric and contains $1$. By {prf:ref}`thm-small-tripling` (2) we have $|A^4A|=|A^5|\leq K^3|A|$. So by
{prf:ref}`lem-ruzsa-covering` there is a finite set $F$ with $|F|\leq K^3$ and $A^4\subseteq FAA^{-1}=FA^2$.
:::

:::{prf:theorem} Intersections of approximate subgroups
:label: thm-approximate-subgroup-intersection

Let $A$ be a $K$-approximate subgroup and let $B$ be an $L$-approximate subgroup of the same group. Let $m,n\geq2$ be integers.

1. The set $A^m\cap B^n$ is covered by at most $K^{m-1}L^{n-1}$ left translates of $A^2\cap B^2$.
1. The set $A^m\cap B^n$ is a $K^{2m-1}L^{2n-1}$-approximate subgroup. In particular, $A^2\cap B^2$ is a $K^3L^3$-approximate subgroup.
:::

:::{prf:proof}
(1) Let $X$ and $Y$ be finite sets with $|X|\leq K$, $|Y|\leq L$, $A^2\subseteq XA$, and $B^2\subseteq YB$. By induction we have
$A^m\subseteq X^{m-1}A$ and $B^n\subseteq Y^{n-1}B$. For $x\in X^{m-1}$ and $y\in Y^{n-1}$ with $xA\cap yB\neq\emptyset$ we choose an element
$z_{x,y}\in xA\cap yB$. If $w$ is an element of $xA\cap yB$, then

$$
z_{x,y}^{-1}w\in A^{-1}A\cap B^{-1}B=A^2\cap B^2.
$$

So $A^m\cap B^n$ is contained in the union of the sets $z_{x,y}(A^2\cap B^2)$. There are at most $K^{m-1}L^{n-1}$ of them by
{prf:ref}`prop-sumset-size`.

(2) The set $A^m\cap B^n$ contains $1$ and is symmetric. Since $1\in A$ and $1\in B$, we have $A^2\cap B^2\subseteq A^m\cap B^n$. Moreover,
$(A^m\cap B^n)^2\subseteq A^{2m}\cap B^{2n}$. By (1) for $2m$ and $2n$, this set is covered by at most $K^{2m-1}L^{2n-1}$ left translates of
$A^2\cap B^2$. Now we apply {prf:ref}`prop-covered-by-translates` (2).
:::

% history

Petridis calls {prf:ref}`ex-doubling-not-tripling` well known, and he writes that Ruzsa was probably the first to realise that
more than small doubling is needed in groups that are not abelian (Section 1 of {cite}`Petridis2012`). Helfgott describes the same
sets, and he deduces from Ruzsa's triangle inequality that a finite set with many products of $n$ elements also has many products of
three elements
and their inverses (Lemma 2.2 of {cite}`Helfgott2008`). Tao writes that the basic argument is essentially in a paper of Ruzsa and
Turjányi. His version of
{prf:ref}`thm-small-tripling` holds for sets of finite measure in more general groups, and it does not specify the exponent of $K$
(Section 3 of {cite}`Tao2008`). The exponent $3(m-2)$ is the one of Mathlib. Tointon ascribes the bound for symmetric sets to
Ruzsa (Section 4 of {cite}`Tointon2020`). Ruzsa's covering lemma is from a paper of 1999, according to Zhao
(Section 7.4 of {cite}`Zhao2023`). In this paper it is a step in the proof of a theorem on finite subsets of
commutative groups in which the orders of the elements are bounded. It is not stated as a lemma, and the two sets there are $A+A-A$ and
$-A$ in additive notation (p. 324 of {cite}`Ruzsa1999`). We have also read the survey of Ruzsa of 1996, which treats sets in commutative
groups. There a bound for $A+A$ gives bounds for all sums $A+\dots+A$ ((2.5), p. 284 of {cite}`Ruzsa1996`), and the covering lemma does not
occur. For this bound and for the triangle inequality the survey refers to papers of Ruzsa of 1989 and 1978
(Theorem 2.4, p. 284, and Theorem 4.2, p. 287 of {cite}`Ruzsa1996`). We have not seen these two papers, nor the one with Turjányi.

The notion of an approximate group is due to Tao, who introduced it in the paper on product sets of 2008
(Definition 3.8 of {cite}`Tao2008`). There he also requires that the translates of $A$ are given by elements of a symmetric subset of $A^2$, and he
does not require that $1\in A$. The definition of this page is the one that became usual (Definition 6 of {cite}`Tointon2020`). Tao also shows that
a set of small doubling is covered by a few translates of an approximate group that is not much larger
(Theorem 4.6 and Corollary 4.7 of {cite}`Tao2008`). Breuillard, Green, and Tao determined the structure of finite approximate groups: up to a
covering by few translates, they come from finite subgroups and nilpotent groups (Section 1.3 of {cite}`Breuillard2016`).

Mathlib states in the documentation that the intersection of two approximate subgroups need not be an approximate subgroup. This is why
{prf:ref}`thm-approximate-subgroup-intersection` is about powers.

% formalisation-note

The results of this page are formalised in Mathlib by Yaël Dillies and Bhavik Mehta, in the folder
`Mathlib/Combinatorics/Additive`, in the files `SmallTripling.lean`, `RuzsaCovering.lean`, `CovBySMul.lean`, and
`ApproximateSubgroup.lean`.
