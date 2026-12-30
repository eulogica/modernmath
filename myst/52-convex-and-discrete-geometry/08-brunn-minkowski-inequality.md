(sec-brunn-minkowski-inequality)=
# The Brunn-Minkowski inequality

The Brunn-Minkowski inequality bounds from below the volume of the set of all sums of a point of one set and a point of another in terms of
the volumes of the two sets. In a space of dimension $n$ it says that the $n$th root of the volume of $A+B$ is at least the sum of the $n$th
roots of the volumes of $A$ and of $B$. For example, let $A$ be a square with sides of length $a$ and $B$ a disc of radius $r$ in the plane.
Then $A+B$ is a square with rounded corners, the set of the points at distance at most $r$ from a translate of $A$, and its area is
$a^2+4ar+\pi r^2$. The square of $\sqrt{a^2}+\sqrt{\pi r^2}$ is $a^2+2\sqrt{\pi}\,ar+\pi r^2$, which is smaller, since $\sqrt{\pi}<2$. The
inequality holds for all nonempty measurable sets whose sum is measurable, convex or not.

This page contains, as its main results, the Brunn-Minkowski inequality for Lebesgue measurable sets ({prf:ref}`thm-brunn-minkowski`); its
form for weighted sums, with the multiplicative inequality, in which the dimension does not occur
({prf:ref}`cor-brunn-minkowski-multiplicative`); and its form for finite sets of integer points
({prf:ref}`cor-brunn-minkowski-integer-points`).

It also contains the measurability of the sum of two sets ({prf:ref}`prop-measurability-of-sums-of-sets`); the two steps of the proof, which
are an inequality for geometric means ({prf:ref}`lem-superadditivity-of-the-geometric-mean`) and the case of finite unions of boxes
({prf:ref}`lem-brunn-minkowski-for-boxes`); examples of equality and of strict inequality ({prf:ref}`ex-brunn-minkowski`); the theorem that
the volumes of the parallel sections of a convex set have a concave root ({prf:ref}`cor-sections-of-convex-sets`); and the isoperimetric
inequality for the volumes of the neighbourhoods of a compact set ({prf:ref}`cor-volumes-of-neighbourhoods`).

**Conventions.** On this page $n\geq1$ is an integer, and $\lambda_n$ is Lebesgue measure on $\mathbb{R}^n$
({prf:ref}`def-lebesgue-measure-on-euclidean-space`). We write $\lambda_n$ also for its completion, so that $\lambda_n(A)\in[0,\infty]$ is
defined for every Lebesgue measurable set $A\subseteq\mathbb{R}^n$. For $A,B\subseteq\mathbb{R}^n$, $x\in\mathbb{R}^n$, and a real number
$t$ let

$$
A+B=\{a+b:a\in A,\ b\in B\},\quad x+A=\{x+a:a\in A\},\quad tA=\{ta:a\in A\}.
$$

The set $A+B$ is the sumset of $A$ and $B$ ({prf:ref}`def-sumset`), and it is empty if $A$ or $B$ is empty. For convex sets it is also
called the Minkowski sum ({prf:ref}`prop-sum-convex`). If $A$ is Lebesgue measurable, then $x+A$ is Lebesgue measurable with
$\lambda_n(x+A)=\lambda_n(A)$, and for $t\neq0$ the set $tA$ is Lebesgue measurable with $\lambda_n(tA)=|t|^n\lambda_n(A)$. For Borel sets
this is {prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2) and (3). In particular these maps carry Borel null sets to Borel null sets,
and so the statement follows for the sets in the domain of the completion. In $[0,\infty]$ we use $\infty^s=\infty$ and $0^s=0$ for $s>0$,
and $0\cdot\infty=0$. The number of elements of a finite set $F$ is $|F|$, and for $x\in\mathbb{R}^n$ the Euclidean norm is $|x|$.

(sec-brunn-minkowski-sums-of-sets)=
## Sums of sets

:::{prf:proposition} Measurability of sums of sets
:label: prop-measurability-of-sums-of-sets

Let $n\geq1$, and let $A$ and $B$ be subsets of $\mathbb{R}^n$.

1. If $A$ and $B$ are compact, then $A+B$ is compact.
1. If $A$ or $B$ is open, then $A+B$ is open.
1. If $A$ and $B$ are Borel sets, then $A+B$ is an analytic set, and therefore Lebesgue measurable.
:::

:::{prf:proof}
The addition $s\colon\mathbb{R}^n\times\mathbb{R}^n\to\mathbb{R}^n$, $s(x,y)=x+y$, is continuous, and $A+B=s(A\times B)$.

(1) The product $A\times B$ is compact by {prf:ref}`thm-tychonoff`(1), and its image under $s$ is compact by
{prf:ref}`prop-compact-sets`(3).

(2) Let $A$ be open. Then $A+B$ is the union of the sets $A+b$ with $b\in B$, which are open because translations are homeomorphisms. The
other case is the same, since $A+B=B+A$.

(3) The set $A\times B$ belongs to the product of the $\sigma$-algebras of the Borel sets of the two factors, and so it is a Borel subset of
$\mathbb{R}^n\times\mathbb{R}^n$ by {prf:ref}`prop-borel-sets-of-products`(2). The spaces $\mathbb{R}^n$ and
$\mathbb{R}^n\times\mathbb{R}^n$ are Polish. By {prf:ref}`prop-analytic-closure` the Borel set $A\times B$ is analytic, and so is its image
$A+B$ under the continuous map $s$. Analytic sets are universally measurable ({prf:ref}`def-universally-measurable`), and $\lambda_n$ is
$\sigma$-finite. So $A+B$ belongs to the domain of the completion of $\lambda_n$.
:::

The sum of two Lebesgue measurable sets can fail to be Lebesgue measurable, as the History reports. For this reason the theorem below bounds
the measure of a measurable set $C$ that contains $A+B$.

:::{prf:lemma} Superadditivity of the geometric mean
:label: lem-superadditivity-of-the-geometric-mean

Let $n\geq1$, and let $a_1,\dots,a_n,b_1,\dots,b_n\geq0$ be real numbers. Then

$$
\Big(\prod_{i=1}^n(a_i+b_i)\Big)^{1/n}\geq\Big(\prod_{i=1}^na_i\Big)^{1/n}+\Big(\prod_{i=1}^nb_i\Big)^{1/n}.
$$
:::

:::{prf:proof}
If $a_i+b_i=0$ for some $i$, then $a_i=b_i=0$, and both sides are $0$. Otherwise we divide the right-hand side by the left-hand side. By the
inequality of the arithmetic and the geometric mean ({prf:ref}`thm-weighted-am-gm`) the quotient is

$$
\Big(\prod_{i=1}^n\frac{a_i}{a_i+b_i}\Big)^{1/n}+\Big(\prod_{i=1}^n\frac{b_i}{a_i+b_i}\Big)^{1/n}
\leq\frac1n\sum_{i=1}^n\frac{a_i}{a_i+b_i}+\frac1n\sum_{i=1}^n\frac{b_i}{a_i+b_i}=1.
$$
:::

(sec-brunn-minkowski-boxes)=
## Finite unions of boxes

:::{prf:lemma} The inequality for finite unions of boxes
:label: lem-brunn-minkowski-for-boxes

Let $n\geq1$. In this lemma a *box* is a set $\prod_{i=1}^n[a_i,b_i)\subseteq\mathbb{R}^n$ with real numbers $a_i<b_i$.

1. The sum of two boxes is a box, and

   $$
     \prod_{i=1}^n[a_i,b_i)+\prod_{i=1}^n[c_i,d_i)=\prod_{i=1}^n[a_i+c_i,b_i+d_i).
   $$
1. Let each of the sets $A$ and $B$ be the union of a finite, nonempty family of pairwise disjoint boxes. Then $A+B$ is the union of
   finitely many boxes, and

   $$
     \lambda_n(A+B)^{1/n}\geq\lambda_n(A)^{1/n}+\lambda_n(B)^{1/n}.
   $$
:::

:::{prf:proof}
(1) The sum of the products is the product of the sums of the factors, so that it suffices to show $[a,b)+[c,d)=[a+c,b+d)$ for $a<b$ and
$c<d$. The inclusion from left to right holds because the inequalities can be added. Conversely, let $a+c\leq s<b+d$, and let
$\theta=(s-a-c)/(b+d-a-c)$, so that $0\leq\theta<1$. Then $x=a+\theta(b-a)$ lies in $[a,b)$, $y=c+\theta(d-c)$ lies in $[c,d)$, and
$x+y=a+c+\theta(b+d-a-c)=s$.

(2) If $A$ is the union of the boxes $I_1,\dots,I_p$ and $B$ is the union of the boxes $J_1,\dots,J_q$, then $A+B$ is the union of the sets
$I_k+J_l$, which are boxes by (1). A box $\prod_i[a_i,b_i)$ has the measure $\prod_i(b_i-a_i)>0$ by
{prf:ref}`prop-null-sets-in-euclidean-space`(3).

We prove the inequality by induction on $p+q$, where $p$ and $q$ are the numbers of the boxes in the given decompositions of $A$ and $B$.
Let $p=q=1$, and let $A$ and $B$ have the side lengths $\alpha_1,\dots,\alpha_n$ and $\beta_1,\dots,\beta_n$. By (1) the set $A+B$ is a box
with the side lengths $\alpha_i+\beta_i$, and the inequality is {prf:ref}`lem-superadditivity-of-the-geometric-mean`.

Let $p+q>2$. Since $A+B=B+A$, we can assume that $p\geq2$. The boxes $I_1=\prod_i[a_i,b_i)$ and $I_2=\prod_i[a_i',b_i')$ are disjoint, so
there is an index $i$ with $[a_i,b_i)\cap[a_i',b_i')=\emptyset$; otherwise a choice of a common point in every coordinate would give a
common point of the boxes. After an exchange of $I_1$ and $I_2$ we have $b_i\leq a_i'$. With $c=a_i'$ all points $x$ of $I_1$ satisfy
$x_i<c$, and all points $x$ of $I_2$ satisfy $x_i\geq c$. Let

$$
A^-=\{x\in A:x_i<c\},\qquad A^+=\{x\in A:x_i\geq c\}.
$$

The intersection of a box with one of the half-spaces $\{x_i<c\}$ and $\{x_i\geq c\}$ is a box or empty. Therefore $A^-$ is the union of at
most $p-1$ disjoint boxes, since $I_2$ contributes nothing to it, and it contains $I_1$. In the same way $A^+$ is the union of at most $p-1$
disjoint boxes, and it contains $I_2$. So $\lambda_n(A^-)$ and $\lambda_n(A^+)$ are positive, and their sum is $\lambda_n(A)$.

We cut $B$ by a parallel hyperplane in the same ratio. For real $t$ let $f(t)=\lambda_n(\{x\in B:x_i<t\})$. Choose $M>0$ with
$B\subseteq[-M,M)^n$. Then $f(-M)=0$ and $f(M)=\lambda_n(B)$. For $s<t$ the set $\{x\in B:s\leq x_i<t\}$ is contained in a box with the
$i$th side $[s,t)$ and the other sides $[-M,M)$. Hence

$$
0\leq f(t)-f(s)\leq(2M)^{n-1}(t-s),
$$

and $f$ is continuous. The interval $[-M,M]$ is connected ({prf:ref}`thm-connected-linear-order`(3)). By the intermediate value theorem
({prf:ref}`thm-intermediate-value-order`(2)) there is a real number $c'$ with $f(c')=\lambda_n(B)\lambda_n(A^-)/\lambda_n(A)$. Let

$$
B^-=\{x\in B:x_i<c'\},\qquad B^+=\{x\in B:x_i\geq c'\}.
$$

Then, for each of the two signs,

$$
\frac{\lambda_n(B^\pm)}{\lambda_n(B)}=\frac{\lambda_n(A^\pm)}{\lambda_n(A)}>0.
$$

So $B^-$ and $B^+$ are not empty, and each of them is the union of at most $q$ disjoint boxes. The induction hypothesis applies to the pair
$(A^-,B^-)$ and to the pair $(A^+,B^+)$, which consist of at most $p+q-1$ boxes each.

The points $x$ of $A^-+B^-$ satisfy $x_i<c+c'$, and the points $x$ of $A^++B^+$ satisfy $x_i\geq c+c'$. These two subsets of $A+B$ are
therefore disjoint. With $\varrho=(\lambda_n(B)/\lambda_n(A))^{1/n}$ we have $\lambda_n(B^\pm)^{1/n}=\varrho\,\lambda_n(A^\pm)^{1/n}$, and
so

$$
\begin{aligned}
\lambda_n(A+B)
&\geq\lambda_n(A^-+B^-)+\lambda_n(A^++B^+)\\
&\geq\sum_{\pm}\big(\lambda_n(A^\pm)^{1/n}+\lambda_n(B^\pm)^{1/n}\big)^n
=(1+\varrho)^n\sum_{\pm}\lambda_n(A^\pm)\\
&=(1+\varrho)^n\lambda_n(A)=\big(\lambda_n(A)^{1/n}+\lambda_n(B)^{1/n}\big)^n.
\end{aligned}
$$

The second inequality is the induction hypothesis for the two pairs.
:::

(sec-brunn-minkowski-theorem)=
## The theorem and its multiplicative form

:::{prf:theorem} Brunn-Minkowski inequality
:label: thm-brunn-minkowski

Let $n\geq1$, let $A$ and $B$ be nonempty Lebesgue measurable subsets of $\mathbb{R}^n$, and let $C\subseteq\mathbb{R}^n$ be a Lebesgue
measurable set with $A+B\subseteq C$. Then

$$
\lambda_n(C)^{1/n}\geq\lambda_n(A)^{1/n}+\lambda_n(B)^{1/n},
$$

where $\infty^{1/n}=\infty$. In particular this holds for $C=A+B$ if $A+B$ is Lebesgue measurable. By
{prf:ref}`prop-measurability-of-sums-of-sets` this is the case if $A$ and $B$ are compact, if one of them is open, and if both are Borel
sets.
:::

:::{prf:proof}
*Step 1: compact sets.* Let $A$ and $B$ be nonempty and compact. For an integer $m\geq0$ the cubes $2^{-m}(k+[0,1)^n)$ with
$k\in\mathbb{Z}^n$ are pairwise disjoint, and their union is $\mathbb{R}^n$. Let $A_m$ be the union of those cubes that meet $A$. Since $A$
is bounded, there are finitely many of them, and there is at least one, since $A$ is not empty. We have $A\subseteq A_m$, and every point of
$A_m$ lies in a common cube with a point of $A$. Hence

$$
A\subseteq A_m\subseteq A+2^{-m}[-1,1]^n.
$$

Define $B_m$ in the same way for $B$. Then

$$
A_m+B_m\subseteq D_m,\qquad D_m=(A+B)+2^{1-m}[-1,1]^n.
$$

The sets $D_m$ are compact by {prf:ref}`prop-measurability-of-sums-of-sets`(1). They are bounded, and so they are contained in boxes and
have finite measure ({prf:ref}`thm-lebesgue-measure-on-euclidean-space`(1)). Moreover $D_0\supseteq D_1\supseteq\cdots$. The intersection of
the sets $D_m$ is $A+B$. Indeed, a point $x$ of the intersection is for every $m$ the sum of a point $y_m\in A+B$ and a vector with
coordinates of absolute value at most $2^{1-m}$. So $x$ is the limit of the sequence $(y_m)$, and it belongs to $A+B$, which is compact and
therefore closed ({prf:ref}`thm-heine-borel`(3)). {prf:ref}`lem-brunn-minkowski-for-boxes`(2) gives

$$
\begin{aligned}
\lambda_n(D_m)^{1/n}&\geq\lambda_n(A_m+B_m)^{1/n}\\
&\geq\lambda_n(A_m)^{1/n}+\lambda_n(B_m)^{1/n}\geq\lambda_n(A)^{1/n}+\lambda_n(B)^{1/n}.
\end{aligned}
$$

By continuity from above ({prf:ref}`prop-measure-properties`(5)) the left-hand side converges to $\lambda_n(A+B)^{1/n}$ as $m\to\infty$.
This proves the inequality for $A$, $B$, and $A+B$.

*Step 2: measurable sets.* Let $A$, $B$, and $C$ be as in the theorem. We show first that

$$
\lambda_n(A)=\sup\{\lambda_n(K):K\subseteq A\text{ nonempty and compact}\}.
$$

There is a Borel set $E\subseteq A$ with $\lambda_n(E)=\lambda_n(A)$ ({prf:ref}`prop-measure-completion`). The measure $\lambda_n$ on the
Borel sets is regular by {prf:ref}`thm-regularity-metrizable`(3), because compact sets are bounded and have finite measure, and $E$ is the
union of the sets $E\cap[-m,m]^n$ of finite measure. So $\lambda_n(E)$ is the supremum of the numbers $\lambda_n(K)$ for compact sets
$K\subseteq E$ by {prf:ref}`prop-regular-measures`(1). The empty set can be left out, since it can be replaced by a set with one point of
$A$, which is compact and has the measure $0$ too. The same formula holds for $B$.

Let $K\subseteq A$ and $L\subseteq B$ be nonempty and compact. Then $K+L$ is compact and contained in $A+B\subseteq C$. By Step 1

$$
\lambda_n(C)^{1/n}\geq\lambda_n(K+L)^{1/n}\geq\lambda_n(K)^{1/n}+\lambda_n(L)^{1/n}.
$$

The function $s\mapsto s^{1/n}$ is increasing and continuous on $[0,\infty]$. So the supremum over $K$ and then over $L$ gives the
assertion.
:::

Step 2 shows a little more, namely that the inequality holds also if $\lambda_n(C)$ is replaced by the supremum of the numbers
$\lambda_n(M)$ for the compact sets $M\subseteq A+B$, whether $A+B$ is Lebesgue measurable or not.

:::{prf:corollary} Weighted sums and the multiplicative form
:label: cor-brunn-minkowski-multiplicative

Let $n\geq1$, let $0<t<1$, and let $A$, $B$, and $C$ be Lebesgue measurable subsets of $\mathbb{R}^n$ with $(1-t)A+tB\subseteq C$.

1. If $A$ and $B$ are not empty, then $\lambda_n(C)^{1/n}\geq(1-t)\lambda_n(A)^{1/n}+t\lambda_n(B)^{1/n}$, where $\infty^{1/n}=\infty$.
1. In all cases

   $$
     \lambda_n(C)\geq\lambda_n(A)^{1-t}\lambda_n(B)^t\geq\min\{\lambda_n(A),\lambda_n(B)\},
   $$

   where $0\cdot\infty=0$, and $0^s=0$ and $\infty^s=\infty$ for $s>0$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-lebesgue-measure-on-euclidean-space`(3), extended to Lebesgue measurable sets as in the conventions,
$\lambda_n((1-t)A)^{1/n}=(1-t)\lambda_n(A)^{1/n}$ and $\lambda_n(tB)^{1/n}=t\lambda_n(B)^{1/n}$. So the assertion is
{prf:ref}`thm-brunn-minkowski` for the sets $(1-t)A$, $tB$, and $C$.

(2) If $\lambda_n(A)=0$ or $\lambda_n(B)=0$, then the product and the minimum are $0$. This includes the case that $A$ or $B$ is empty. So
let both measures be positive. Then $A$ and $B$ are not empty. If one of the measures is infinite, then $\lambda_n(C)=\infty$ by (1). If
both are finite, then (1) and the weighted inequality of the arithmetic and the geometric mean ({prf:ref}`thm-weighted-am-gm`) give

$$
\lambda_n(C)^{1/n}\geq(1-t)\lambda_n(A)^{1/n}+t\lambda_n(B)^{1/n}\geq\lambda_n(A)^{(1-t)/n}\lambda_n(B)^{t/n},
$$

and the $n$th power of this is the first inequality of (2). For the second one let $m=\min\{\lambda_n(A),\lambda_n(B)\}$. If $m<\infty$,
then $\lambda_n(A)^{1-t}\lambda_n(B)^t\geq m^{1-t}m^t=m$. If $m=\infty$, then the product is $\infty$ too.
:::

The inequality between $\lambda_n(C)$ and the minimum in item (2) looks weaker than the theorem, but it implies the theorem for sets of
finite positive measure, by a change of scale. Let $a=\lambda_n(A)^{1/n}$ and $b=\lambda_n(B)^{1/n}$ be positive and finite, let
$A+B\subseteq C$, and let $t=b/(a+b)$. The sets $a^{-1}A$ and $b^{-1}B$ have the measure $1$, and

$$
(1-t)(a^{-1}A)+t(b^{-1}B)=(a+b)^{-1}(A+B)\subseteq(a+b)^{-1}C.
$$

So $(a+b)^{-n}\lambda_n(C)\geq1$, which is the inequality of the theorem.

:::{prf:example} Equality and strict inequality
:label: ex-brunn-minkowski

Let $n\geq1$.

1. Let $A\subseteq\mathbb{R}^n$ be nonempty and convex, let $s\geq0$ and $x\in\mathbb{R}^n$, and let $B=x+sA$. Then $A+B=x+(1+s)A$. So $A$,
   $B$, and $A+B$ are convex, and hence Lebesgue measurable ({prf:ref}`prop-boundaries-of-convex-sets`(1)), and

   $$
     \lambda_n(A+B)^{1/n}=\lambda_n(A)^{1/n}+\lambda_n(B)^{1/n}.
   $$
1. Let $A=[0,a]^2$ and $B=\{x\in\mathbb{R}^2:|x|\leq r\}$ with $a,r>0$. Then $\lambda_2(A+B)=a^2+4ar+\pi r^2$, and this is larger than
   $(\lambda_2(A)^{1/2}+\lambda_2(B)^{1/2})^2$ by $(4-2\sqrt\pi)\,ar>0$.
1. Let $n=1$ and $A=B=[0,1]\cup[2,3]$. Then $A+B=[0,6]$, and $\lambda_1(A+B)=6>4=\lambda_1(A)+\lambda_1(B)$, although $A$ and $B$ are equal.
   So the convexity of $A$ cannot be left out in item (1).
1. The inequality of {prf:ref}`thm-brunn-minkowski` fails if $A$ is empty, $C=A+B$, and $\lambda_n(B)>0$, since then $A+B$ is empty. The
   inequalities in {prf:ref}`cor-brunn-minkowski-multiplicative`(2) hold also for empty sets.
:::

:::{prf:proof}
(1) For $a,a'\in A$ the point $(1+s)^{-1}(a+sa')$ belongs to $A$, since $A$ is convex. So $a+sa'\in(1+s)A$. Conversely $(1+s)a=a+sa$. This
shows $A+sA=(1+s)A$, and $A+B=x+(1+s)A$. The sets $sA$, $B$, and $A+B$ are convex as images of $A$ under maps $y\mapsto z+ty$. The equality
of the measures follows from $\lambda_n(x+tA)^{1/n}=t\lambda_n(A)^{1/n}$ for $t>0$. If $s=0$, then $B=\{x\}$ has the measure $0$, and the
equality holds too.

(2) The set $A+B$ consists of the points at distance at most $r$ from the square $A$, since $A$ is compact. The point of $A$ nearest to a
point $x$ is found by moving every coordinate of $x$ outside $[0,a]$ to the nearer end of this interval. So the four lines through the sides
of $A$ cut $A+B$ into the square, four rectangles with sides of length $a$ and $r$, and four quarters of discs of radius $r$ around the
corners of $A$. The common parts of these sets lie on lines and are null sets ({prf:ref}`prop-null-sets-in-euclidean-space`(2)). Translates
of the four quarters form a disc of radius $r$, which has the measure $\pi r^2$ by {prf:ref}`cor-volumes-of-balls`(2). The unit disc is
contained in $[-1,1]^2$, which has the measure $4$, and it does not meet the square $[\frac34,1]^2$, whose points have a norm of at least
$\frac34\sqrt2>1$. So $\pi<4$, and $4-2\sqrt\pi>0$.

(3) We have $A+A=[0,2]\cup[2,4]\cup[4,6]=[0,6]$.

(4) The sum of the empty set and $B$ is empty, and its measure is $0<\lambda_n(B)$.
:::

(sec-brunn-minkowski-integer-points)=
## Finite sets of integer points

For finite sets $A$ and $B$ of integer points the number of the elements of $A+B$ does not satisfy the inequality of the theorem. For
example, if $A=B=\{0\}$, then $A+B$ has one element, while $|A|^{1/n}+|B|^{1/n}=2$. The inequality becomes true if the vertices of a unit
cube are added to the sum.

:::{prf:corollary} The inequality for finite sets of integer points
:label: cor-brunn-minkowski-integer-points

Let $n\geq1$, and let $A$ and $B$ be nonempty finite subsets of $\mathbb{Z}^n$. Then

$$
\big|A+B+\{0,1\}^n\big|^{1/n}\geq|A|^{1/n}+|B|^{1/n}.
$$

In particular $|A+B+\{0,1\}^n|\geq2^n(|A|\,|B|)^{1/2}\geq2^n\min\{|A|,|B|\}$. Equality holds in the displayed inequality if
$A=\{0,1,\dots,a-1\}^n$ and $B=\{0,1,\dots,b-1\}^n$ with integers $a,b\geq1$.
:::

:::{prf:proof}
Let $Q=[0,1)^n$. The cubes $k+Q$ with $k\in\mathbb{Z}^n$ are pairwise disjoint boxes of measure $1$. So for every finite set
$F\subseteq\mathbb{Z}^n$ the set $F+Q$ is the union of $|F|$ disjoint boxes, and $\lambda_n(F+Q)=|F|$.
{prf:ref}`lem-brunn-minkowski-for-boxes`(1) gives

$$
Q+Q=[0,2)^n=\{0,1\}^n+Q.
$$

Therefore $(A+Q)+(B+Q)=F+Q$ with $F=A+B+\{0,1\}^n$, and {prf:ref}`lem-brunn-minkowski-for-boxes`(2) for the sets $A+Q$ and $B+Q$ is the
asserted inequality.

For $u,v\geq0$ we have $u+v\geq2(uv)^{1/2}$ by {prf:ref}`thm-weighted-am-gm`. With $u=|A|^{1/n}$ and $v=|B|^{1/n}$ the $n$th power of this
inequality gives the second assertion, and $|A|\,|B|\geq\min\{|A|,|B|\}^2$.

In the last case $A+B=\{0,\dots,a+b-2\}^n$ and $A+B+\{0,1\}^n=\{0,\dots,a+b-1\}^n$. This set has $(a+b)^n$ elements, while $|A|=a^n$ and
$|B|=b^n$.
:::

A lattice in $\mathbb{R}^n$ with the basis $v_1,\dots,v_n$ is the image of $\mathbb{Z}^n$ under the injective linear map that carries the
standard basis to this basis. So the corollary holds also for finite sets of points of the lattice, with the set of the sums
$\sum_i\varepsilon_iv_i$ for $\varepsilon\in\{0,1\}^n$ in place of $\{0,1\}^n$.

(sec-brunn-minkowski-sections-neighbourhoods)=
## Sections and neighbourhoods

:::{prf:corollary} Brunn's theorem on parallel sections
:label: cor-sections-of-convex-sets

Let $n\geq2$, and let $K\subseteq\mathbb{R}\times\mathbb{R}^{n-1}$ be a nonempty convex set. For $s\in\mathbb{R}$ let
$K_s=\{y\in\mathbb{R}^{n-1}:(s,y)\in K\}$. These sets are convex, hence Lebesgue measurable by {prf:ref}`prop-boundaries-of-convex-sets`(1).
Suppose that $\lambda_{n-1}(K_s)<\infty$ for all $s$, for example that $K$ is bounded.

1. The set $I=\{s\in\mathbb{R}:K_s\neq\emptyset\}$ is convex, and the function $s\mapsto\lambda_{n-1}(K_s)^{1/(n-1)}$ is concave on $I$.
1. If $s<u<s'$ and $s,s'\in I$, then $\lambda_{n-1}(K_u)\geq\min\{\lambda_{n-1}(K_s),\lambda_{n-1}(K_{s'})\}$.
1. If $K=-K$, then $\lambda_{n-1}(K_s)\leq\lambda_{n-1}(K_0)$ for all $s\in\mathbb{R}$.
:::

:::{prf:proof}
The set $K_s$ is convex because $K$ is convex. Let $s,s'\in I$ and $0<t<1$, and let $u=(1-t)s+ts'$. For $y\in K_s$ and $y'\in K_{s'}$ the
point $(1-t)(s,y)+t(s',y')$ belongs to $K$. This says that

$$
(1-t)K_s+tK_{s'}\subseteq K_u.
$$

(1) The left-hand side is not empty, so that $u\in I$, and $I$ is convex. {prf:ref}`cor-brunn-minkowski-multiplicative`(1) in dimension
$n-1$ gives

$$
\lambda_{n-1}(K_u)^{1/(n-1)}\geq(1-t)\lambda_{n-1}(K_s)^{1/(n-1)}+t\lambda_{n-1}(K_{s'})^{1/(n-1)}.
$$

For $t=0$ and $t=1$ this is an equality.

(2) A number $u$ with $s<u<s'$ is of the form $(1-t)s+ts'$ with $0<t<1$, and a weighted mean of two numbers is at least as large as the
smaller of them.

(3) If $K_s=\emptyset$, there is nothing to prove. Otherwise $K_{-s}=-K_s$ is not empty, and it has the same measure as $K_s$ by
{prf:ref}`thm-lebesgue-measure-on-euclidean-space`(3), extended to Lebesgue measurable sets as in the conventions. If $s\neq0$, then (2) for
the numbers $-|s|<0<|s|$ gives the assertion.
:::

For a compact set $A\subseteq\mathbb{R}^n$ and the closed unit ball $D$ the set $A+rD$ with $r\geq0$ is the closed $r$-neighbourhood of $A$,
that is, the set of the points at distance at most $r$ from $A$. The limit inferior in item (2) of the next corollary is the *lower outer
Minkowski content* of $A$. It is a way to define the measure of the boundary of $A$ from the volumes of its neighbourhoods. Among the
compact sets of a given positive volume it is smallest for balls.

:::{prf:corollary} Volumes of neighbourhoods and the isoperimetric inequality
:label: cor-volumes-of-neighbourhoods

Let $n\geq1$, let $D=\{x\in\mathbb{R}^n:|x|\leq1\}$, and let $\omega_n=\lambda_n(D)$ ({prf:ref}`cor-volumes-of-balls`). Let
$A\subseteq\mathbb{R}^n$ be nonempty and compact, and let $R\geq0$ be the number with $\lambda_n(A)=\omega_nR^n=\lambda_n(RD)$.

1. For every $r\geq0$

   $$
     \lambda_n(A+rD)\geq\big(\lambda_n(A)^{1/n}+r\omega_n^{1/n}\big)^n=\lambda_n(RD+rD).
   $$
1. If $\lambda_n(A)>0$, then

   $$
     \liminf_{r\to0+}\frac{\lambda_n(A+rD)-\lambda_n(A)}r\geq n\,\omega_n^{1/n}\lambda_n(A)^{(n-1)/n}=n\,\omega_nR^{n-1},
   $$

   and for the ball $RD$ of the same measure

   $$
     \lim_{r\to0+}\frac{\lambda_n(RD+rD)-\lambda_n(RD)}r=n\,\omega_nR^{n-1}.
   $$
1. If $n=2$, then $\ell=\liminf_{r\to0+}\frac1r(\lambda_2(A+rD)-\lambda_2(A))$ satisfies $\ell^2\geq4\pi\lambda_2(A)$.
:::

:::{prf:proof}
(1) For $r=0$ all three terms are $\lambda_n(A)$. Let $r>0$. The set $rD$ is a closed ball of radius $r$, so $\lambda_n(rD)=\omega_nr^n$ by
{prf:ref}`cor-volumes-of-balls`(2), and $A+rD$ is compact by {prf:ref}`prop-measurability-of-sums-of-sets`(1).
{prf:ref}`thm-brunn-minkowski` for the sets $A$ and $rD$ gives the inequality. The middle term is $\omega_n(R+r)^n$, and this is the measure
of $(R+r)D$, which is equal to $RD+rD$ by {prf:ref}`ex-brunn-minkowski`(1), applied to the convex set $rD$ and the number $R/r$.

(2) The measure of the compact set $A$ is finite. For $r>0$ item (1) and the binomial formula give

$$
\lambda_n(A+rD)-\lambda_n(A)\geq\omega_n\big((R+r)^n-R^n\big)\geq n\,\omega_nR^{n-1}r,
$$

and this proves the inequality. Moreover $\lambda_n(A)^{(n-1)/n}=\omega_n^{(n-1)/n}R^{n-1}$, which gives the equality. By (1) the quotient
for the ball is $\omega_n((R+r)^n-R^n)/r$, and it converges to the derivative $n\,\omega_nR^{n-1}$ of $s\mapsto\omega_ns^n$ at $R$.

(3) If $\lambda_2(A)=0$, there is nothing to prove, since $\ell\geq0$. Otherwise (2) with $\omega_2=\pi$ gives
$\ell\geq2\,\pi^{1/2}\lambda_2(A)^{1/2}$.
:::

% history

In his dissertation of 1887 Brunn proved that a family of parallel plane sections of a convex body in space has only one maximum of the
area, which belongs to a single section or to a continuous family of congruent sections that form a part of a cylinder (Chapter III, Article
5 of {cite}`Brunn1887`). In his proof two sections of equal area are divided into thin strips so that corresponding strips have equal areas,
and corresponding strips are joined. He added that the proof can be carried over to spaces of any number of dimensions (Chapter III, Article
12 of {cite}`Brunn1887`). Minkowski stated the inequality for parallel sections of a convex body, as in
{prf:ref}`cor-sections-of-convex-sets`(1), in the book *Geometrie der Zahlen*, and called it a theorem that comes from Brunn (Section 52, p.
209 of {cite}`Minkowski1910`). The first part of the book, with this page, appeared in 1896 {cite:p}`Minkowski1896`. Minkowski's proof, by
induction on the dimension, stands in the second part, which was found among his papers and published in 1910 (Section 57, pp. 243–254 of
{cite}`Minkowski1910`). There he also reports that Brunn returned to the case of equality after Minkowski had said that it needed a stricter
proof (p. 254 of {cite}`Minkowski1910`). According to Gardner, both showed that equality holds for two convex bodies if and only if they are
homothetic, that is, if one is obtained from the other by a translation and a dilation (p. 360 of {cite}`Gardner2002`).

The inequality for arbitrary measurable sets was published by Lusternik in 1935 {cite:p}`Lusternik1935`, and Gardner's survey names this
paper as the first proof (p. 362 of {cite}`Gardner2002`). Hadwiger and Ohmann write that the proofs in it are faulty, and refer to a paper
of Henstock and Macbeath of 1953 on this point (p. 2, footnote 5 of {cite}`HadwigerOhmann1956`), {cite:p}`HenstockMacbeath1953`. In 1956
they gave the proof for compact sets that is presented on this page. In it two finite unions of boxes are cut by parallel hyperplanes in the
same ratio, and the inequality of the arithmetic and the geometric mean settles the case of two boxes (pp. 2–4 of
{cite}`HadwigerOhmann1956`). They remark that this inequality and the isoperimetric inequality had often been proved in the same generality
before (p. 2 of {cite}`HadwigerOhmann1956`). They also proved that equality holds for compact sets of positive measure if and only if the
sets are homothetic convex bodies (Satz I, p. 1 of {cite}`HadwigerOhmann1956`), and deduced the isoperimetric inequality of
{prf:ref}`cor-volumes-of-neighbourhoods`(2) with any compact set in place of the ball (Satz II, p. 2 of {cite}`HadwigerOhmann1956`).

Gardner's survey of 2002 describes the equivalent forms of the inequality (p. 362 of {cite}`Gardner2002`) and the integral inequality of
Prékopa and Leindler, which gives another proof (pp. 367–368 of {cite}`Gardner2002`). It also reports an example of Sierpiński of two
measurable sets whose sum is not measurable, and that the inequality remains true with the inner measure of the sum (p. 374 of
{cite}`Gardner2002`).

Green and Tao deduced from the theorem in 2006 that $|A+B+\{0,1\}^n|\geq2^n\min\{|A|,|B|\}$ for finite sets of integer points (Lemma 2.4, p.
5 of the arXiv version of {cite}`GreenTao2006`), by adding unit cubes to the two sets, as in the proof of
{prf:ref}`cor-brunn-minkowski-integer-points`. Hernández Cifre, Iglesias, and Yepes Nicolás proved in 2018 an inequality in which one of the
two sets is enlarged and nothing is added to the sum {cite:p}`HernandezCifreIglesiasYepes2018`, as is reported by Iglesias, Yepes Nicolás,
and Zvavitch (p. 3 of the arXiv version of {cite}`IglesiasYepesZvavitch2020`). The latter proved in 2020 an inequality for the numbers of
the integer points in bounded sets, in which an open cube is added to the weighted sum (Theorem 2.1, p. 4 of the arXiv version of
{cite}`IglesiasYepesZvavitch2020`). The same paper contains the inequality of {prf:ref}`cor-brunn-minkowski-integer-points`, with cubes of
integer points as examples of equality, and says that the idea of the proof goes back to the lemma of Green and Tao (Theorem 3.2, p. 22 of
the arXiv version of {cite}`IglesiasYepesZvavitch2020`). This inequality is a step in the proof of a covering theorem in a preprint of
Lupini, which has not been refereed (conclusion of the proof of Theorem 2.1 of {cite}`LupiniSidon2026`).

% formalisation-note

Tau Ceti proves the Brunn-Minkowski inequality in `TauCeti/MeasureTheory/Measure/Lebesgue/BrunnMinkowski/Basic.lean`, in its additive,
weighted, and multiplicative forms, for a real inner product space of finite dimension. One of the two sets can be arbitrary there, with its
outer measure, and so can the sum. The proof goes through the inequality of Prékopa and Leindler and not through boxes. In the same
directory `Section.lean` contains the theorem on parallel sections, for an arbitrary real vector space in place of the line, and
`Homothety.lean` describes the case of equality for compact convex sets of positive volume. That the image of two analytic sets under
addition is analytic and that analytic sets are Lebesgue measurable follows from `TauCeti/MeasureTheory/Constructions/Polish/Analytic.lean`
and `TauCeti/MeasureTheory/MeasurableSpace/Analytic.lean`. The directory `TauCeti/Analysis/BoundedVariation` has the isoperimetric
inequality for the perimeter of a set of finite volume (`Isoperimetric/Basic.lean`) and the theorem that the perimeter is at most the lower
outer Minkowski content (`MinkowskiContent.lean`). Sums of compact sets and of open sets are treated in Mathlib. No declaration for finite
sets of integer points or for finite unions of boxes was found in the two libraries.
