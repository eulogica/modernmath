(sec-linear-inequalities-and-minimax)=
# Linear inequalities and the minimax theorem

If a finite system of linear inequalities has no solution, then nonnegative multiples of its inequalities add up to a contradictory
inequality between numbers. For example, the inequalities $x+y\leq1$, $x\geq1$, and $y\geq1$ have no common solution, and the sum of
$x+y\leq1$, $-x\leq-1$, and $-y\leq-1$ is $0\leq-1$. Such a contradiction certifies that the system has no solution. The theorems of this
kind, called theorems of alternatives, say that exactly one of two systems has a solution. The minimax theorem, which is derived here from
such a theorem for concave functions, concerns a function of two variables that one player wants to make large and another player wants to
make small. If the function is concave in the variable of the first player and convex in that of the second, if it satisfies conditions of
semicontinuity, and if both variables run through compact convex sets, then it does not matter which of the players has to choose first.

This page contains, as its main results, Farkas' lemma ({prf:ref}`thm-farkas`); three theorems of alternatives for systems of linear
inequalities ({prf:ref}`cor-theorem-of-alternatives`); and the minimax theorem, which gives a saddle point for functions on a product of two
compact convex sets, and in particular for bilinear functions in finite dimension ({prf:ref}`thm-minimax`).

It also contains the description of finitely generated convex cones by inequalities ({prf:ref}`cor-finitely-generated-cones`) and an example
that shows that Farkas' lemma fails for infinitely many inequalities ({prf:ref}`ex-farkas-infinitely-many-forms`); the theorem that a system
of linear inequalities over a field $K$ has a solution in $K$ if it has one in a larger ordered field
({prf:ref}`cor-solutions-in-a-subfield`); Gordan's theorem ({prf:ref}`cor-gordan-theorem`); a theorem of alternatives for concave functions
({prf:ref}`thm-alternatives-concave-functions`); a minimax theorem in which only one of the two sets is compact
({prf:ref}`thm-minimax-one-compact-set`); the minimax theorem for matrix games ({prf:ref}`cor-minimax-matrix-games`); and examples that show
that the hypotheses are needed ({prf:ref}`ex-minimax-hypotheses`).

**Conventions.** The letter $K$ stands for an ordered field ({prf:ref}`def-ordered-field`), for example $\mathbb{Q}$ or $\mathbb{R}$. The
set of matrices with $m$ rows, $n$ columns, and entries in $K$ is $M_{m,n}(K)$, the matrix $A^{\mathsf T}$ is the transpose of $A$, and
$1_n$ is the unit matrix with $n$ rows. The elements of $K^n$ are columns, and $x_j$ is the coordinate of $x\in K^n$ with the number $j$. So
$x^{\mathsf T}x'=\sum_jx_jx'_j$ for $x,x'\in K^n$. Inequalities between elements of $K^n$ are meant coordinate by coordinate: $x\leq x'$
says that $x_j\leq x'_j$ for all $j$, and $x\geq0$ says that all coordinates of $x$ are nonnegative. Results on lower semicontinuous
functions are used for upper semicontinuous functions as well, by passing to the opposite order on the set of values.

(sec-farkas-lemma)=
## Farkas' lemma

Let $f_1,\dots,f_n$ be linear forms on a vector space. If $g=\lambda_1f_1+\dots+\lambda_nf_n$ with nonnegative coefficients, then $g$ is
nonnegative at every point at which all the $f_j$ are nonnegative. Farkas' lemma is the converse. Its second form concerns the nonnegative
solutions of a system of linear equations.

:::{prf:theorem} Farkas' lemma
:label: thm-farkas

Let $K$ be an ordered field.

1. Let $V$ be a vector space over $K$, and let $f_1,\dots,f_n$, with $n\geq0$, and $g$ be linear forms on $V$. Then the following are
   equivalent: $g(v)\geq0$ for every $v\in V$ with $f_1(v)\geq0,\dots,f_n(v)\geq0$; there are $\lambda_1,\dots,\lambda_n\in K$ with
   $\lambda_j\geq0$ for all $j$ and $g=\lambda_1f_1+\dots+\lambda_nf_n$.
1. Let $m,n\geq1$, $A\in M_{m,n}(K)$, and $b\in K^m$. Then exactly one of the following holds:

   - (a) there is $x\in K^n$ with $x\geq0$ and $Ax=b$;
   - (b) there is $y\in K^m$ with $A^{\mathsf T}y\geq0$ and $b^{\mathsf T}y<0$.
:::

:::{prf:proof}
(1) If $g=\sum_j\lambda_jf_j$ with $\lambda_j\geq0$, then $g(v)=\sum_j\lambda_jf_j(v)\geq0$ whenever $f_j(v)\geq0$ for all $j$. We prove the
converse by induction on $n$. Suppose that $g(v)\geq0$ for every $v\in V$ with $f_1(v)\geq0,\dots,f_n(v)\geq0$. If $n=0$, then $g(v)\geq0$
and $-g(v)=g(-v)\geq0$ for every $v\in V$, so $g=0$, which is the empty sum.

Let $n\geq1$, and let the assertion be true for $n-1$ linear forms. If $g(v)\geq0$ for every $v\in V$ with
$f_1(v)\geq0,\dots,f_{n-1}(v)\geq0$, then $g$ is a combination of $f_1,\dots,f_{n-1}$ with nonnegative coefficients, and we put
$\lambda_n=0$. Otherwise there is $w\in V$ with $f_j(w)\geq0$ for all $j<n$ and $g(w)<0$. By hypothesis, $f_n(w)\geq0$ is impossible. So
$f_n(w)<0$, and after multiplication of $w$ with the positive number $-f_n(w)^{-1}$ we may assume that $f_n(w)=-1$. Consider the linear
forms

$$
f'_j=f_j+f_j(w)f_n\quad(j<n),\qquad g'=g+g(w)f_n.
$$

For $v\in V$ let $v'=v+f_n(v)w$. Then $f_n(v')=f_n(v)-f_n(v)=0$, $f_j(v')=f_j(v)+f_n(v)f_j(w)=f'_j(v)$ for $j<n$, and $g(v')=g'(v)$. If
$f'_j(v)\geq0$ for all $j<n$, then all the numbers $f_1(v'),\dots,f_n(v')$ are nonnegative, and hence $g'(v)=g(v')\geq0$. By the inductive
hypothesis there are $\lambda_1,\dots,\lambda_{n-1}\geq0$ in $K$ with $g'=\sum_{j<n}\lambda_jf'_j$. It follows that

$$
g=g'-g(w)f_n=\sum_{j<n}\lambda_jf_j+\lambda_nf_n\qquad\text{with}\quad\lambda_n=\sum_{j<n}\lambda_jf_j(w)-g(w),
$$

and $\lambda_n>0$, because $\lambda_jf_j(w)\geq0$ for $j<n$ and $g(w)<0$.

(2) We apply (1) to $V=K^m$ and the linear forms $f_j(y)=(A^{\mathsf T}y)_j$, for $1\leq j\leq n$, and $g(y)=b^{\mathsf T}y$. The statement
(b) is false if and only if $g(y)\geq0$ for every $y\in K^m$ with $f_1(y)\geq0,\dots,f_n(y)\geq0$. By (1) this holds if and only if there is
$x\in K^n$ with $x\geq0$ and $b^{\mathsf T}y=\sum_jx_j(A^{\mathsf T}y)_j=(Ax)^{\mathsf T}y$ for all $y\in K^m$. The last condition says that
$Ax=b$, as one sees by inserting the columns of $1_m$ for $y$. So (b) is false if and only if (a) is true.
:::

In geometric terms, Farkas' lemma says that a finitely generated cone is an intersection of half-spaces.

:::{prf:corollary} Finitely generated cones
:label: cor-finitely-generated-cones

Let $K$ be an ordered field, let $m\geq1$ and $n\geq0$, and let $a_1,\dots,a_n\in K^m$. The *convex cone generated by* $a_1,\dots,a_n$ is
the set

$$
C=\{x_1a_1+\dots+x_na_n:x_1,\dots,x_n\in K,\ x_j\geq0\text{ for all }j\}.
$$

An element $b$ of $K^m$ belongs to $C$ if and only if $b^{\mathsf T}y\geq0$ for every $y\in K^m$ with $a_1^{\mathsf
T}y\geq0,\dots,a_n^{\mathsf T}y\geq0$. If $K=\mathbb{R}$, then $C$ is a closed subset of $\mathbb{R}^m$.
:::

:::{prf:proof}
A linear form $y\mapsto c^{\mathsf T}y$ on $K^m$ determines $c\in K^m$. So $b\in C$ if and only if the linear form $y\mapsto b^{\mathsf T}y$
is a combination of the linear forms $y\mapsto a_j^{\mathsf T}y$ with nonnegative coefficients. By {prf:ref}`thm-farkas`(1) this is the
condition of the corollary. Let $K=\mathbb{R}$, and let $Y$ be the set of all $y\in\mathbb{R}^m$ with $a_j^{\mathsf T}y\geq0$ for all $j$.
For $y\in Y$ the set $\{b\in\mathbb{R}^m:b^{\mathsf T}y\geq0\}$ is the preimage of the closed set $[0,\infty)$ under a continuous function,
and it is closed ({prf:ref}`thm-continuity-criteria`). The set $C$ is the intersection of these sets, so it is closed
({prf:ref}`prop-open-closed-sets`(2)).
:::

These cones are not to be confused with the cones of a field (compare {prf:ref}`def-cone`). The number of the generators has to be finite.

:::{prf:example} Infinitely many inequalities
:label: ex-farkas-infinitely-many-forms

Let $D\subseteq\mathbb{R}^2$ be the closed disc of radius $1$ with centre $(0,1)$, and let $C$ be the set of all finite sums $\sum_jx_ja_j$
with $a_j\in D$ and real numbers $x_j\geq0$. Then

$$
C=\{(s,t)\in\mathbb{R}^2:t>0\}\cup\{(0,0)\}.
$$

The set on the right contains $D$ and is closed under sums and under multiplication with nonnegative numbers, so it contains $C$.
Conversely, $(0,0)\in D\subseteq C$. Let $s\in\mathbb{R}$, $t>0$, and $\lambda=(s^2+t^2)/(2t)$. Then $\lambda>0$, and $\lambda^{-1}(s,t)$
belongs to $D$, because

$$
\Bigl(\frac{s}{\lambda}\Bigr)^2+\Bigl(\frac{t}{\lambda}-1\Bigr)^2=\frac{s^2+t^2}{\lambda^2}-\frac{2t}{\lambda}+1=1.
$$

So $(s,t)\in C$. The set $C$ is not closed, and it does not contain $b=(1,0)$. Let $y\in\mathbb{R}^2$ be such that $a^{\mathsf T}y\geq0$ for
all $a\in D$. Then $c^{\mathsf T}y\geq0$ for all $c\in C$, and $\pm y_1+ty_2\geq0$ for all $t>0$. For $t\to0$ we obtain $\pm y_1\geq0$, so
that $y_1=0$ and $b^{\mathsf T}y=0$. So the linear form $y\mapsto b^{\mathsf T}y$ is nonnegative wherever all the linear forms $y\mapsto
a^{\mathsf T}y$ with $a\in D$ are nonnegative, and it is not a combination of finitely many of them with nonnegative coefficients. This
shows that the finiteness of the number of the linear forms in {prf:ref}`thm-farkas`(1) and of the generators in
{prf:ref}`cor-finitely-generated-cones` cannot be omitted.
:::

(sec-alternatives-for-linear-inequalities)=
## Theorems of alternatives for linear inequalities

In each item of the following corollary a solution of (b) gives nonnegative numbers with which the inequalities of (a) can be multiplied and
then added, and the result is a contradiction. In item (2), for example, a solution $y$ of (b) and $Ax\leq b$ would give $0=y^{\mathsf
T}Ax\leq y^{\mathsf T}b<0$.

:::{prf:corollary} Theorems of alternatives for linear inequalities
:label: cor-theorem-of-alternatives

Let $K$ be an ordered field, and let $m,n\geq1$, $A\in M_{m,n}(K)$, and $b\in K^m$. In each of the following items exactly one of the
statements (a) and (b) holds.

1. - (a) There is $x\in K^n$ with $x\geq0$ and $Ax\leq b$.
   - (b) There is $y\in K^m$ with $y\geq0$, $A^{\mathsf T}y\geq0$, and $b^{\mathsf T}y<0$.
1. - (a) There is $x\in K^n$ with $Ax\leq b$.
   - (b) There is $y\in K^m$ with $y\geq0$, $A^{\mathsf T}y=0$, and $b^{\mathsf T}y<0$.
1. Let also $p\geq1$, $C\in M_{p,n}(K)$, and $d\in K^p$.

   - (a) There is $x\in K^n$ with $x\geq0$, $Ax\leq b$, and $Cx\geq d$.
   - (b) There are $y\in K^m$ and $u\in K^p$ with $y\geq0$, $u\geq0$, $C^{\mathsf T}u\leq A^{\mathsf T}y$, and $d^{\mathsf T}u>b^{\mathsf
     T}y$.
:::

:::{prf:proof}
(1) For $x\in K^n$ the inequality $Ax\leq b$ holds if and only if there is $s\in K^m$ with $s\geq0$ and $Ax+s=b$. So (a) says that there is
$z\in K^{n+m}$ with $z\geq0$ and $\begin{pmatrix}A&1_m\end{pmatrix}z=b$. By {prf:ref}`thm-farkas`(2) this is false if and only if there is
$y\in K^m$ with $A^{\mathsf T}y\geq0$, $y=1_m^{\mathsf T}y\geq0$, and $b^{\mathsf T}y<0$, which is (b).

(2) Every $x\in K^n$ is a difference $x'-x''$ with $x',x''\in K^n$, $x'\geq0$, and $x''\geq0$: one can take $x'_j=\max(x_j,0)$ and
$x''_j=\max(-x_j,0)$. So (a) says that there is $z\in K^{2n}$ with $z\geq0$ and $\begin{pmatrix}A&-A\end{pmatrix}z\leq b$. By (1) this is
false if and only if there is $y\in K^m$ with $y\geq0$, $A^{\mathsf T}y\geq0$, $-A^{\mathsf T}y\geq0$, and $b^{\mathsf T}y<0$. The second
and the third of these conditions together say that $A^{\mathsf T}y=0$.

(3) The inequality $Cx\geq d$ is equivalent to $-Cx\leq-d$. So (a) is the statement (a) of item (1) for the matrix and the vector

$$
\begin{pmatrix}A\\-C\end{pmatrix}\in M_{m+p,n}(K),\qquad\begin{pmatrix}b\\-d\end{pmatrix}\in K^{m+p}.
$$

By (1) it is false if and only if there are $y\in K^m$ and $u\in K^p$ with $y\geq0$, $u\geq0$, $A^{\mathsf T}y-C^{\mathsf T}u\geq0$, and
$b^{\mathsf T}y-d^{\mathsf T}u<0$. This is (b).
:::

The certificates of item (2) have their coordinates in the field that contains the coefficients of the system. This has the following
consequence. For example, a system of linear inequalities with rational coefficients that has a real solution has a rational solution.

:::{prf:corollary} Solutions in a subfield
:label: cor-solutions-in-a-subfield

Let $L$ be an ordered field, and let $K$ be a subfield of $L$ with the ordering of $L$. Let $m,n,p\geq1$, $A\in M_{m,n}(K)$, $b\in K^m$,
$E\in M_{p,n}(K)$, and $d\in K^p$. If there is $x\in L^n$ with $Ax\leq b$ and $Ex=d$, then there is $x\in K^n$ with $Ax\leq b$ and $Ex=d$.
:::

:::{prf:proof}
The equation $Ex=d$ is equivalent to the two inequalities $Ex\leq d$ and $-Ex\leq-d$. So the two conditions can be written as one system
$A'x\leq b'$ with $A'\in M_{m+2p,n}(K)$ and $b'\in K^{m+2p}$. Suppose that it has no solution in $K^n$. By
{prf:ref}`cor-theorem-of-alternatives`(2) for the field $K$ there is $y\in K^{m+2p}$ with $y\geq0$, $A'^{\mathsf T}y=0$, and $b'^{\mathsf
T}y<0$. Since $y\in L^{m+2p}$, the same corollary for the field $L$ shows that the system has no solution in $L^n$.
:::

A system of strict inequalities is treated by Gordan's theorem.

:::{prf:corollary} Gordan's theorem
:label: cor-gordan-theorem

Let $K$ be an ordered field, and let $m,n\geq1$ and $A\in M_{m,n}(K)$. Then exactly one of the following holds:

- (a) there is $y\in K^m$ such that all coordinates of $A^{\mathsf T}y$ are positive;
- (b) there is $x\in K^n$ with $x\geq0$, $x\neq0$, and $Ax=0$.
:::

:::{prf:proof}
If $y$ is as in (a) and $x$ is as in (b), then $0=(Ax)^{\mathsf T}y=\sum_jx_j(A^{\mathsf T}y)_j>0$, because no summand is negative and some
$x_j$ is positive. This is a contradiction, so (a) and (b) do not both hold.

Suppose that (b) is false, and let $e\in K^n$ be the vector all of whose coordinates are $1$. There is no $x\in K^n$ with $x\geq0$, $Ax=0$,
and $e^{\mathsf T}x=1$, because such a vector is not $0$. So {prf:ref}`thm-farkas`(2) for the matrix and the vector

$$
\begin{pmatrix}A\\e^{\mathsf T}\end{pmatrix}\in M_{m+1,n}(K),\qquad\begin{pmatrix}0\\1\end{pmatrix}\in K^{m+1}
$$

gives $y\in K^m$ and $s\in K$ with $A^{\mathsf T}y+se\geq0$ and $s<0$. All coordinates of $A^{\mathsf T}y$ are then at least $-s>0$, and (a)
holds.
:::

(sec-alternative-for-concave-functions)=
## An alternative for concave functions

The following theorem replaces linear forms by concave functions on a convex set. Its proof uses the separation of convex sets by
hyperplanes in $\mathbb{R}^n$, where $n$ is the number of the functions, and it needs neither a topology on $X$ nor a condition of
continuity.

:::{prf:theorem} Alternative for concave functions
:label: thm-alternatives-concave-functions

Let $X$ be a nonempty convex subset of a real vector space, let $n\geq1$, and let $g_1,\dots,g_n\colon X\to\mathbb{R}$ be concave functions.
Then exactly one of the following holds:

- (a) there is $x\in X$ with $g_i(x)>0$ for all $i$;
- (b) there are real numbers $\lambda_1,\dots,\lambda_n\geq0$ with $\lambda_1+\dots+\lambda_n=1$ and
  $\lambda_1g_1(x)+\dots+\lambda_ng_n(x)\leq0$ for all $x\in X$.
:::

:::{prf:proof}
Let $x$ be as in (a) and $\lambda_1,\dots,\lambda_n$ as in (b). At least one $\lambda_i$ is positive, so $\sum_i\lambda_ig_i(x)>0$. This is
a contradiction, so (a) and (b) do not both hold.

Suppose that (a) is false. Let $P=\{p\in\mathbb{R}^n:p_i>0\text{ for all }i\}$ and

$$
C=\{u\in\mathbb{R}^n:\text{there is }x\in X\text{ with }u_i\leq g_i(x)\text{ for all }i\}.
$$

The set $C$ is not empty, because $X$ is not empty. It is convex: if $u_i\leq g_i(x)$ and $u'_i\leq g_i(x')$ for all $i$, and if $a,b\geq0$
are real numbers with $a+b=1$, then $ax+bx'\in X$ and $au_i+bu'_i\leq ag_i(x)+bg_i(x')\leq g_i(ax+bx')$ for all $i$. The set $P$ is
nonempty, convex, and open in $\mathbb{R}^n$ with the Euclidean norm. If $u$ were in $C\cap P$, then there would be $x\in X$ with
$g_i(x)\geq u_i>0$ for all $i$, and (a) would hold. So $C$ and $P$ are disjoint. By {prf:ref}`thm-separation`(1) there are a linear form
$f\neq0$ on $\mathbb{R}^n$ and $\alpha\in\mathbb{R}$ with $f\leq\alpha$ on $C$ and $f\geq\alpha$ on $P$. We write $f(u)=\sum_i\lambda_iu_i$
with $\lambda_1,\dots,\lambda_n\in\mathbb{R}$, which are not all $0$.

Let $p\in P$. For every $t>0$ we have $tp\in P$ and hence $tf(p)\geq\alpha$. For $t\to0$ this gives $\alpha\leq0$. It also gives
$f(p)\geq\alpha/t$, and for $t\to\infty$ we obtain $f(p)\geq0$. Let $i$ be one of the numbers $1,\dots,n$, and for $\varepsilon>0$ let $p\in
P$ be the vector with $p_i=1$ and $p_k=\varepsilon$ for $k\neq i$. Then $\lambda_i+\varepsilon\sum_{k\neq i}\lambda_k\geq0$, and for
$\varepsilon\to0$ we get $\lambda_i\geq0$. So $\sigma=\lambda_1+\dots+\lambda_n$ is positive. We divide $f$ and $\alpha$ by $\sigma$ and may
assume that $\sigma=1$; the inequality $\alpha\leq0$ remains true. For $x\in X$ the vector $(g_1(x),\dots,g_n(x))$ belongs to $C$, and
therefore $\sum_i\lambda_ig_i(x)\leq\alpha\leq0$. This is (b).
:::

The inequalities in (a) have to be strict. For the single function $g_1(x)=-x^2$ on $\mathbb{R}$, for example, (b) holds with $\lambda_1=1$,
and there is a point with $g_1(x)\geq0$ as well, namely $x=0$.

(sec-minimax-theorem)=
## The minimax theorem

Let $f\colon X\times Y\to\mathbb{R}$ be a function on the product of two nonempty sets. One player chooses $x\in X$ and wants to make
$f(x,y)$ large, and another player chooses $y\in Y$ and wants to make it small. If the first player chooses first, and the second one knows
this choice, the first player can secure every value below $\sup_x\inf_yf(x,y)$. In the opposite order the second player can secure every
value above $\inf_y\sup_xf(x,y)$. To choose first is never an advantage, that is,

$$
\sup_{x\in X}\inf_{y\in Y}f(x,y)\leq\inf_{y\in Y}\sup_{x\in X}f(x,y),
$$ (eq-weak-minimax)

because $\inf_{y'}f(x,y')\leq f(x,y)\leq\sup_{x'}f(x',y)$ for all $x\in X$ and $y\in Y$. Both sides are extended real numbers. A minimax
theorem gives conditions for equality.

:::{prf:theorem} Minimax theorem with one compact set
:label: thm-minimax-one-compact-set

Let $X$ be a nonempty convex subset of a real vector space, with a topology in which $X$ is a compact space, for example a compact convex
subset of a real topological vector space with the subspace topology. Let $Y$ be a nonempty convex subset of a real vector space, and let
$f\colon X\times Y\to\mathbb{R}$ be a function such that

1. for every $y\in Y$ the function $x\mapsto f(x,y)$ is concave and upper semicontinuous on $X$;
1. for every $x\in X$ the function $y\mapsto f(x,y)$ is convex on $Y$.

Then

$$
\max_{x\in X}\inf_{y\in Y}f(x,y)=\inf_{y\in Y}\max_{x\in X}f(x,y).
$$

Here the infima are taken in $[-\infty,\infty]$. The maximum on the left and, for every $y\in Y$, the maximum on the right are attained.
:::

:::{prf:proof}
Let $\varphi(x)=\inf_{y\in Y}f(x,y)$ for $x\in X$ and $\psi(y)=\sup_{x\in X}f(x,y)$ for $y\in Y$. By
{prf:ref}`thm-semicontinuous-minimum`(1) the upper semicontinuous function $x\mapsto f(x,y)$ has a largest value on the compact space $X$,
so the supremum $\psi(y)$ is a maximum and a real number. As functions with values in $[-\infty,\infty]$ the functions $x\mapsto f(x,y)$ are
upper semicontinuous too, because the set of all $x\in X$ with $f(x,y)<c$ is open for every $c\in\mathbb{R}$, is $X$ for $c=\infty$, and is
empty for $c=-\infty$ ({prf:ref}`prop-semicontinuity-criteria`(1)). By {prf:ref}`thm-semicontinuous-suprema`(1) their infimum $\varphi$ is
upper semicontinuous, and by {prf:ref}`thm-semicontinuous-minimum`(1) it has a largest value $\varphi(x_0)$ on $X$.

Let $\beta=\inf_{y\in Y}\psi(y)$. We have $\varphi(x_0)\leq\beta$ by {eq}`eq-weak-minimax`. Suppose that $\varphi(x_0)<\beta$, and choose a
real number $c$ with $\varphi(x_0)<c<\beta$. For $y\in Y$ the set $X_y=\{x\in X:f(x,y)\geq c\}$ is closed in $X$
({prf:ref}`prop-semicontinuity-criteria`(1)).

We show that $X_{y_1}\cap\dots\cap X_{y_n}\neq\emptyset$ for all $n\geq1$ and $y_1,\dots,y_n\in Y$. The functions $g_i(x)=f(x,y_i)-c$ are
concave on $X$. If the intersection were empty, there would be no $x\in X$ with $g_i(x)\geq0$ for all $i$, and in particular none with
$g_i(x)>0$ for all $i$. By {prf:ref}`thm-alternatives-concave-functions` there would be real numbers $\lambda_1,\dots,\lambda_n\geq0$ with
sum $1$ and $\sum_i\lambda_if(x,y_i)\leq c$ for all $x\in X$. The point $y=\sum_i\lambda_iy_i$ lies in the convex hull of $Y$
({prf:ref}`thm-convex-hull-combinations`), which is $Y$ because $Y$ is convex, and by {prf:ref}`thm-jensen-ordered-field`(1) we would have

$$
f(x,y)\leq\sum_{i=1}^n\lambda_if(x,y_i)\leq c\qquad\text{for all }x\in X.
$$

This would give $\beta\leq\psi(y)\leq c$, which contradicts the choice of $c$.

So the closed subsets $X_y$ of the compact space $X$ have the finite intersection property, and there is a point $x\in X$ that lies in all
of them ({prf:ref}`thm-compact-criteria`). Then $f(x,y)\geq c$ for all $y\in Y$, so that $\varphi(x)\geq c>\varphi(x_0)$. This contradicts
the choice of $x_0$. Hence $\varphi(x_0)=\beta$, which is the assertion.
:::

If both sets are compact and the function is semicontinuous in both variables, then the infima are minima, and there is a pair of points
from which neither player has a reason to depart.

:::{prf:theorem} Minimax theorem
:label: thm-minimax

Let $X$ and $Y$ be nonempty compact convex subsets of real topological vector spaces, and let $f\colon X\times Y\to\mathbb{R}$ be a function
such that $x\mapsto f(x,y)$ is concave and upper semicontinuous on $X$ for every $y\in Y$, and $y\mapsto f(x,y)$ is convex and lower
semicontinuous on $Y$ for every $x\in X$. Then there are $x_0\in X$ and $y_0\in Y$ such that

$$
f(x,y_0)\leq f(x_0,y_0)\leq f(x_0,y)\qquad\text{for all }x\in X\text{ and }y\in Y.
$$ (eq-saddle-point)

Such a pair $(x_0,y_0)$ is called a *saddle point* of $f$. Moreover,

$$
\max_{x\in X}\min_{y\in Y}f(x,y)=\min_{y\in Y}\max_{x\in X}f(x,y),
$$ (eq-minimax)

where all maxima and minima are attained, and this number is $f(x_0,y_0)$ for every saddle point $(x_0,y_0)$.

In particular all this holds if $X$ and $Y$ are nonempty compact convex subsets of real vector spaces $V$ and $W$ of finite dimension, with
the topologies that come from norms, and

$$
f(x,y)=B(x,y)+\ell(x)+k(y)+c\qquad(x\in X,\ y\in Y)
$$

with a map $B\colon V\times W\to\mathbb{R}$ that is linear in each variable, linear forms $\ell$ on $V$ and $k$ on $W$, and
$c\in\mathbb{R}$.
:::

:::{prf:proof}
Let $\varphi(x)=\inf_{y\in Y}f(x,y)$ and $\psi(y)=\sup_{x\in X}f(x,y)$. By {prf:ref}`thm-semicontinuous-minimum`(1) both are attained,
because $X$ and $Y$ are compact: $\varphi(x)=\min_{y\in Y}f(x,y)$ and $\psi(y)=\max_{x\in X}f(x,y)$ are real numbers. By
{prf:ref}`thm-minimax-one-compact-set` there is $x_0\in X$ with

$$
\varphi(x_0)=\max_{x\in X}\varphi(x)=\inf_{y\in Y}\psi(y).
$$

The function $\psi$ is a pointwise supremum of lower semicontinuous functions on $Y$, so it is lower semicontinuous
({prf:ref}`thm-semicontinuous-suprema`(1)), and there is $y_0\in Y$ with $\psi(y_0)=\min_{y\in Y}\psi(y)$
({prf:ref}`thm-semicontinuous-minimum`(1)). So $\varphi(x_0)=\psi(y_0)$, and this is {eq}`eq-minimax`. For all $x\in X$ and $y\in Y$ we get

$$
f(x,y_0)\leq\psi(y_0)=\varphi(x_0)\leq f(x_0,y).
$$

For $x=x_0$ and $y=y_0$ this shows that $f(x_0,y_0)=\psi(y_0)=\varphi(x_0)$, and {eq}`eq-saddle-point` follows.

Let now $(x_0,y_0)$ be an arbitrary saddle point. By {eq}`eq-saddle-point` we have $\psi(y_0)=f(x_0,y_0)=\varphi(x_0)$. Hence

$$
\min_{y\in Y}\psi(y)\leq\psi(y_0)=f(x_0,y_0)=\varphi(x_0)\leq\max_{x\in X}\varphi(x),
$$

and the first and the last number are equal by {eq}`eq-minimax`. So both are equal to $f(x_0,y_0)$.

For the last assertion we note first that $V$ and $W$ with the topologies of norms are topological vector spaces
({prf:ref}`ex-locally-convex-spaces`(1)), and that every linear form $h$ on a normed space $V$ of finite dimension is continuous:
$v\mapsto\|v\|+|h(v)|$ is a norm on $V$, so by {prf:ref}`thm-finite-dimensional-norms` there is a real number $M$ with $|h(v)|\leq M\|v\|$
for all $v\in V$, and $|h(v)-h(v')|\leq M\|v-v'\|$ for all $v,v'\in V$. For fixed $y\in Y$ the function $x\mapsto f(x,y)$ is the sum of the
linear form $x\mapsto B(x,y)+\ell(x)$ and a constant. So it is continuous, and in particular upper semicontinuous
({prf:ref}`prop-semicontinuity-criteria`(2)), and it is concave, with equality in the defining inequality. In the same way $y\mapsto f(x,y)$
is convex and lower semicontinuous for fixed $x\in X$.
:::

In a matrix game with the real matrix $A=(a_{ij})$, the first player chooses a row $i$ and the second player chooses a column $j$,
independently of each other, and then the first player receives the amount $a_{ij}$ from the second. If the players choose the rows and the
columns at random, with the probabilities $p_1,\dots,p_m$ and $q_1,\dots,q_n$, then the first player receives $p^{\mathsf T}Aq$ on average.
The following corollary says that every matrix game has a value: the first player can choose the probabilities in such a way that the
average is at least $v$, whatever the second player does, and the second player can choose them in such a way that it is at most $v$,
whatever the first player does.

:::{prf:corollary} Matrix games
:label: cor-minimax-matrix-games

Let $m,n\geq1$ and $A\in M_{m,n}(\mathbb{R})$. Let $\Delta_m$ be the set of all $p\in\mathbb{R}^m$ with $p\geq0$ and $p_1+\dots+p_m=1$, and
let $\Delta_n\subseteq\mathbb{R}^n$ be defined in the same way. Then there are $p\in\Delta_m$, $q\in\Delta_n$, and $v\in\mathbb{R}$ with

$$
(A^{\mathsf T}p)_j\geq v\quad\text{for }1\leq j\leq n\qquad\text{and}\qquad(Aq)_i\leq v\quad\text{for }1\leq i\leq m.
$$ (eq-value-of-a-matrix-game)

The number $v$ is uniquely determined by $A$. It is called the *value* of the game, and

$$
v=\max_{p\in\Delta_m}\min_{1\leq j\leq n}(A^{\mathsf T}p)_j=\min_{q\in\Delta_n}\max_{1\leq i\leq m}(Aq)_i.
$$

If the entries of $A$ belong to a subfield $K$ of $\mathbb{R}$, then $v\in K$, and $p$ and $q$ can be chosen with coordinates in $K$.
:::

:::{prf:proof}
The set $\Delta_m$ is nonempty and convex, and it is a closed and bounded subset of $\mathbb{R}^m$, so it is compact
({prf:ref}`thm-heine-borel`(3)). The same holds for $\Delta_n$. The function $f(p,q)=p^{\mathsf T}Aq$ is linear in each of the variables.
For fixed $p\in\Delta_m$ we have $f(p,q)=\sum_jq_j(A^{\mathsf T}p)_j\geq\min_j(A^{\mathsf T}p)_j$ for all $q\in\Delta_n$, with equality if
$q$ is the column of $1_n$ whose number is an index at which the minimum is attained. So

$$
\min_{q\in\Delta_n}f(p,q)=\min_{1\leq j\leq n}(A^{\mathsf T}p)_j,\qquad\max_{p\in\Delta_m}f(p,q)=\max_{1\leq i\leq m}(Aq)_i,
$$

where the second equation holds for the same reason. Let $v$ be the number {eq}`eq-minimax` of {prf:ref}`thm-minimax`. Then the two formulas
for $v$ hold. If the maximum over $\Delta_m$ is attained at $p$ and the minimum over $\Delta_n$ is attained at $q$, then $p$, $q$, and $v$
satisfy {eq}`eq-value-of-a-matrix-game`.

Suppose that $p,q,v$ satisfy {eq}`eq-value-of-a-matrix-game`, and that $p',q',v'$ do so as well. Then

$$
v\leq\sum_jq'_j(A^{\mathsf T}p)_j=p^{\mathsf T}Aq'=\sum_ip_i(Aq')_i\leq v',
$$

and in the same way $v'\leq v$. So $v$ is uniquely determined.

Let the entries of $A$ belong to the subfield $K$. The conditions $p\in\Delta_m$, $q\in\Delta_n$, and {eq}`eq-value-of-a-matrix-game` are
linear equations and inequalities for the vector $(p,q,v)$ in $\mathbb{R}^{m+n+1}$, and the coefficients belong to $K$. We have shown that
there is a real solution. By {prf:ref}`cor-solutions-in-a-subfield` there is a solution in $K^{m+n+1}$, and its last coordinate is the value
$v$, because the value is uniquely determined.
:::

:::{prf:example} On the hypotheses of the minimax theorem
:label: ex-minimax-hypotheses

1. *Convexity of the sets.* Let each of the two players choose the number $1$ or $2$. The second player pays $1$ to the first if the numbers
   are equal, and receives $1$ from the first otherwise. This is the game with the matrix

   $$
     A=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
   $$

   For $p=q=(\tfrac12,\tfrac12)$ we have $A^{\mathsf T}p=0$ and $Aq=0$, so the value is $0$. If the players may only choose a row and a
   column, and no probabilities, then $\max_i\min_ja_{ij}=-1$ and $\min_j\max_ia_{ij}=1$.
1. *Concavity in $x$.* The function $f(x,y)=(x-y)^2$ on $[0,1]\times[0,1]$ is continuous, and it is convex in $y$ but not concave in $x$. We
   have $\min_yf(x,y)=f(x,x)=0$ for every $x$, and $\max_xf(x,y)=\max(y^2,(1-y)^2)$ has the minimum $\tfrac14$, at $y=\tfrac12$. So the two
   sides of {eq}`eq-minimax` are $0$ and $\tfrac14$.
1. *Compactness.* The function $f(x,y)=\frac{x}{x+y}=1-\frac{y}{x+y}$ on $(0,\infty)\times(0,\infty)$ is continuous. For fixed $y$ its
   second derivative with respect to $x$ is $-\frac{2y}{(x+y)^3}<0$, and for fixed $x$ its second derivative with respect to $y$ is
   $\frac{2x}{(x+y)^3}>0$. So $f$ is concave in $x$ and convex in $y$ ({prf:ref}`thm-convex-derivative`(3)). But $\inf_yf(x,y)=0$ for every
   $x$ and $\sup_xf(x,y)=1$ for every $y$, so the two sides of {eq}`eq-weak-minimax` are $0$ and $1$.
1. *Semicontinuity.* Let $f(x,y)=1-xy$ for $0<x\leq1$ and $y\geq0$, and let $f(0,y)=0$ for $y\geq0$. For every $x\in[0,1]$ the function
   $y\mapsto f(x,y)$ is affine, and so it is convex and continuous. For every $y\geq0$ the function $x\mapsto f(x,y)$ is concave on $[0,1]$:
   it is affine on $(0,1]$, and for $0<x\leq1$ and $a,b\geq0$ with $a+b=1$ and $b>0$ we have $f(a\cdot0+bx,y)=1-bxy\geq
   b(1-xy)=af(0,y)+bf(x,y)$. It is not upper semicontinuous at $0$, where its value $0$ is smaller than its limit $1$. We have
   $\inf_yf(x,y)=-\infty$ for $x>0$ and $\inf_yf(0,y)=0$, but $\sup_xf(x,y)=1$ for every $y\geq0$. So the two sides of {eq}`eq-weak-minimax`
   are $0$ and $1$, although $X=[0,1]$ is compact.
:::

% history

Gordan asked in 1873 when a system of homogeneous linear equations with real coefficients has a solution in nonnegative numbers that are not
all zero. He proved, by induction on the number of the equations, that there is no such solution if and only if one can derive from the
system an equation all of whose coefficients are positive (pp. 23–24 of {cite}`Gordan1873`). This is {prf:ref}`cor-gordan-theorem` over the
real numbers.

Farkas came to linear inequalities from analytical mechanics. In his view its natural foundation is the principle of virtual displacements
in the form of an inequality, which he credits to Fourier and to Gauss, and this requires knowledge about homogeneous linear inequalities
that had been almost entirely missing (p. 1 of {cite}`Farkas1902`). What he calls in 1902 the principle of simple inequalities is
{prf:ref}`thm-farkas`(1) for linear forms in finitely many real variables (Section IV, p. 5 of {cite}`Farkas1902`). Schrijver cites papers
of Farkas of 1894, 1896, and 1898 for the lemma (pp. 31 and 201–202 of {cite}`Schrijver2017`), and Dvorak and Kolmogorov name Minkowski as a
further source (p. 2 of {cite}`DvorakKolmogorov2026`). They treat the version for linear forms on an arbitrary vector space, even over an
ordered division ring, among the generalisations that they attribute to Bartl, and the inductive proof on this page is the one that they
give after him (pp. 3–4 and 25–26 of {cite}`DvorakKolmogorov2026`). Systems of inequalities as in {prf:ref}`cor-theorem-of-alternatives` are
treated in textbooks on convex optimisation (Section 5.8, pp. 258–264 of {cite}`BoydVandenberghe2004`).

Von Neumann proved the minimax theorem in 1928 in his theory of games. He let the players choose probabilities instead of moves (p. 304 of
{cite}`vonNeumann1928`), and stated that for every bilinear form on a product of two simplices the maximum of the minima is equal to the
minimum of the maxima (p. 305 of {cite}`vonNeumann1928`). This is {prf:ref}`cor-minimax-matrix-games`, without the statement on subfields.
His proof applies to continuous functions for which the sets on which the function is at least a given number are convex in the first
variable, and those on which it is at most a given number are convex in the second (p. 307 of {cite}`vonNeumann1928`). In their book on the
theory of games, which appeared first in 1944, von Neumann and Morgenstern proved the theorem on matrix games by means of a theorem of
alternatives, as Boyd and Vandenberghe report (p. 272 of {cite}`BoydVandenberghe2004`).

Sion describes the further development (p. 171 of {cite}`Sion1958`). Ville and Wald extended the theorem to linear functions on subsets of
certain spaces of infinite dimension. Shiffman seems to have been the first to consider functions that are concave in one variable and
convex in the other. Kneser, Fan, and Berge proved minimax theorems for such functions that are semicontinuous in one of the variables, by
separating disjoint convex sets in a Euclidean space. The proof of {prf:ref}`thm-minimax-one-compact-set` belongs to this kind, and Sion
states this theorem, with a condition that needs no linear structure in the place of convexity, under the names of Kneser and Fan (Theorem
4.2, p. 175 of {cite}`Sion1958`). Nikaidô used Brouwer's fixed point theorem (see also [](#sec-brouwer-fixed-point-theorem)) to obtain
saddle points under the weaker condition of von Neumann's proof, for functions that are continuous in each variable. Sion's theorem of 1958
unites the two directions: it proves the equation of {prf:ref}`thm-minimax` if the convexity is required only of the sets on which the
function is at least, or at most, a given number (Theorem 3.4, p. 174 of {cite}`Sion1958`).

% formalisation-note

Mathlib proves Sion's form of the minimax theorem in `Mathlib/Topology/Sion.lean`. Saddle points are defined in
`Mathlib/Order/SaddlePoint.lean`. Tau Ceti proves Farkas' lemma and several theorems of alternatives over ordered fields in
`TauCeti/Geometry/Convex/Cone/Farkas.lean`, `TauCeti/Geometry/Convex/Cone/FiniteDuality.lean`, and
`TauCeti/Geometry/Convex/Cone/Alternative.lean`, where Gordan's theorem and the theorem on solutions in a larger ordered field can be found
as well. The alternative for concave functions ({prf:ref}`thm-alternatives-concave-functions`), the minimax theorem without semicontinuity
in the second variable ({prf:ref}`thm-minimax-one-compact-set`), and the examples are not in this code. The value of matrix games is not
stated there as in {prf:ref}`cor-minimax-matrix-games`; Tau Ceti applies Sion's theorem to finite statistical games in
`TauCeti/Statistics/Decision/FiniteGame.lean`.
