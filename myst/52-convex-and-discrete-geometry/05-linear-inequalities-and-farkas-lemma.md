(sec-linear-inequalities-and-farkas-lemma)=
# Systems of linear inequalities and Farkas's lemma

A system of finitely many linear inequalities $Ax\le b$ over an ordered field either has a solution, or a combination of its inequalities with
nonnegative coefficients is the false inequality $0\le-1$. This alternative and its equivalent forms, of which the best known is Farkas's
lemma, are the basis of the theory of polyhedra and of the duality of linear programming. For example, the inequalities $x_1+x_2\le1$,
$-x_1\le-1$, and $-x_2\le-1$ have no common solution, and their sum is $0\le-1$.

The proof uses only the elimination of one variable after the other, as for linear equations. So it is constructive, and it is valid
over the field of rational numbers as well as over the field of real numbers.

This page contains the following statements.

* {prf:ref}`def-linear-inequality-system`: systems of linear inequalities and their consequences.
* {prf:ref}`thm-fourier-motzkin-elimination`: the elimination of variables from a system of inequalities.
* {prf:ref}`thm-solvability-of-linear-inequalities`: a system $Ax\le b$ without solutions has a certificate.
* {prf:ref}`thm-farkas-lemma`: Farkas's lemma, on the nonnegative solutions of $Ax=b$.
* {prf:ref}`cor-affine-farkas-lemma`: the consequences of a system that has a solution.
* {prf:ref}`cor-strict-linear-inequalities`: systems with strict inequalities.
* {prf:ref}`thm-gordan-stiemke-tucker`: alternatives for homogeneous systems, with Gordan's theorem and Stiemke's theorem.
* {prf:ref}`def-finitely-generated-cone`: finitely generated cones, polyhedral cones, and dual cones.
* {prf:ref}`lem-conic-caratheodory`: Carathéodory's theorem for cones.
* {prf:ref}`thm-finitely-generated-cones-are-polyhedral`: finitely generated cones are the polyhedral cones.
* {prf:ref}`prop-linear-inequalities-field-extension`: the solvability does not depend on the ordered field.
* {prf:ref}`ex-infeasibility-certificate`: a certificate that is found by elimination.
* {prf:ref}`ex-farkas-lemma-closed-cones`: Farkas's lemma fails for other closed cones.

Throughout, $K$ is an ordered field ({prf:ref}`def-ordered-field`), for example $\mathbb{Q}$ or $\mathbb{R}$. The elements of $K^n$ are
columns, $x\cdot y=\sum_jx_jy_j$ for $x,y\in K^n$, and $x\le y$ means that $x_j\le y_j$ for all $j$. In the same way $x<y$ means that $x_j<y_j$ for all
$j$. The numbers $m$ and $n$ of rows and columns of a matrix may be $0$.

:::{prf:definition} Systems of linear inequalities
:label: def-linear-inequality-system

Let $A\in K^{m\times n}$ have the rows $a_1,\dots,a_m$, which we regard as elements of $K^n$, and let $b\in K^m$. The *system of linear inequalities*
$Ax\le b$ consists of the $m$ inequalities $a_i\cdot x\le b_i$. A *solution* is an $x\in K^n$ that satisfies all of them, and the system is
*solvable* if it has a solution. An inequality $c\cdot x\le\delta$ with $c\in K^n$ and $\delta\in K$ is a *consequence* of the system if every
solution of the system satisfies it.
:::

An equation $c\cdot x=\delta$ is the same as the two inequalities $c\cdot x\le\delta$ and $-c\cdot x\le-\delta$, and $x_j\ge0$ is the same as $-x_j\le0$. So systems with
equations and with conditions on signs are included. If $y\in K^m$ and $y\ge0$, then the inequality $(A^{\mathsf T}y)\cdot x\le b\cdot y$ is a consequence
of $Ax\le b$, because $(A^{\mathsf T}y)\cdot x=y\cdot Ax$. We call it a *nonnegative combination* of the inequalities of the system.

:::{prf:theorem} Fourier–Motzkin elimination
:label: thm-fourier-motzkin-elimination

Let $A\in K^{m\times n}$ with $n\ge1$, and let $b\in K^m$. Let $a_i=(a_i',\alpha_i)$ with $a_i'\in K^{n-1}$ and $\alpha_i\in K$ be the rows of $A$.

1. Let $x'\in K^{n-1}$. There is $t\in K$ such that $(x',t)$ is a solution of $Ax\le b$ if and only if $a_i'\cdot x'\le b_i$ for all $i$ with
   $\alpha_i=0$, and

   $$
   (\alpha_pa_q'-\alpha_qa_p')\cdot x'\le\alpha_pb_q-\alpha_qb_p\qquad\text{for all $p,q$ with $\alpha_p>0$ and $\alpha_q<0$.}
   $$
1. Let $0\le k\le n$. There is a matrix $M$ with finitely many rows and with entries $\ge0$ such that the last $n-k$ columns of $MA$ are zero, and
   such that $x'\in K^k$ can be extended to a solution $(x',x'')$ of $Ax\le b$ if and only if $MA(x',0)\le Mb$.
:::

:::{prf:proof}
(1) The pair $(x',t)$ satisfies the inequalities with $\alpha_i=0$ if and only if $a_i'\cdot x'\le b_i$ for these $i$. It satisfies the
others if and only if

$$
\frac{b_q-a_q'\cdot x'}{\alpha_q}\le t\le\frac{b_p-a_p'\cdot x'}{\alpha_p}\qquad\text{for all $p,q$ with $\alpha_p>0$ and $\alpha_q<0$.}
$$

There are finitely many lower bounds and finitely many upper bounds. So such a $t$ exists if and only if every lower bound is at most
every upper bound; this includes the cases in which there are no lower bounds or no upper bounds. If we multiply the inequality between the lower
bound of $q$ and the upper bound of $p$ by $\alpha_p\alpha_q<0$, it becomes
$\alpha_p(b_q-a_q'\cdot x')\ge\alpha_q(b_p-a_p'\cdot x')$, which is the inequality in the statement.

(2) For $k=n$ let $M$ be the unit matrix. Let $k=n-1$. The inequalities in (1) are nonnegative combinations of those of $Ax\le b$: the
coefficients are the unit vectors $e_i$ with $\alpha_i=0$ and the vectors $\alpha_pe_q-\alpha_qe_p$. Let $M$ be the matrix with these rows. The last column of $MA$ is
zero, since $\alpha_p\alpha_q-\alpha_q\alpha_p=0$, and (1) is the claim. For smaller $k$ we apply this step $n-k$ times. Each step multiplies the matrix and the right-hand side
from the left by a matrix with entries $\ge0$, and it leaves the columns zero that are already zero. The product of these matrices has entries $\ge0$.
:::

:::{prf:theorem} Solvability of a system of linear inequalities
:label: thm-solvability-of-linear-inequalities

Let $A\in K^{m\times n}$ and $b\in K^m$. Exactly one of the following holds.

- (a) There is $x\in K^n$ with $Ax\le b$.
- (b) There is $y\in K^m$ with $y\ge0$, $A^{\mathsf T}y=0$, and $b\cdot y<0$.
:::

:::{prf:proof}
If $x$ is as in (a) and $y$ is as in (b), then $0=(A^{\mathsf T}y)\cdot x=y\cdot Ax\le y\cdot b<0$, a contradiction. Suppose that (a) does not hold. If $n=0$, then $b_i<0$ for
some $i$, and $y=e_i$ is as in (b). If $n\ge1$, let $M$ be the matrix of {prf:ref}`thm-fourier-motzkin-elimination`(2) for $k=0$. Then $MA=0$, and
since there is no solution, $0\le Mb$ does not hold. So $M$ has a row $y^{\mathsf T}$ with $y\cdot b<0$. It satisfies $y\ge0$ and $y^{\mathsf T}A=0$.
:::

A vector $y$ as in (b) is a certificate for the fact that the system has no solution: the corresponding nonnegative combination is the inequality
$0\le b\cdot y$, which is false.

:::{prf:theorem} Farkas's lemma
:label: thm-farkas-lemma

Let $A\in K^{m\times n}$ and $b\in K^m$. There is $x\in K^n$ with $Ax=b$ and $x\ge0$ if and only if $b\cdot y\ge0$ for every $y\in K^m$ with $A^{\mathsf T}y\ge0$.
:::

:::{prf:proof}
If $x$ is as stated and $A^{\mathsf T}y\ge0$, then $b\cdot y=Ax\cdot y=x\cdot A^{\mathsf T}y\ge0$. Conversely, suppose that there is no such $x$. Then the
system of the inequalities $Ax\le b$, $-Ax\le-b$, and $-x\le0$ is not solvable. By {prf:ref}`thm-solvability-of-linear-inequalities` there are
$u,v\in K^m$ and $w\in K^n$ with $u,v,w\ge0$, $A^{\mathsf T}u-A^{\mathsf T}v-w=0$, and $b\cdot u-b\cdot v<0$. The vector $y=u-v$ satisfies $A^{\mathsf T}y=w\ge0$ and
$b\cdot y<0$.
:::

For $K=\mathbb{R}$ the lemma says that a point $b$ outside of the cone generated by the columns of $A$ can be separated from this cone by a hyperplane
through $0$. So it is a version of the separation theorem for convex sets ({prf:ref}`thm-separation`), but it holds over every ordered
field.

:::{prf:corollary} Consequences of a solvable system
:label: cor-affine-farkas-lemma

Let $A\in K^{m\times n}$ and $b\in K^m$ such that $Ax\le b$ is solvable, and let $c\in K^n$ and $\delta\in K$. The inequality $c\cdot x\le\delta$ is a
consequence of $Ax\le b$ if and only if there is $y\in K^m$ with $y\ge0$, $A^{\mathsf T}y=c$, and $b\cdot y\le\delta$.
:::

:::{prf:proof}
If $y$ is as stated and $Ax\le b$, then $c\cdot x=y\cdot Ax\le y\cdot b\le\delta$. Conversely, suppose that there is no such $y$. Then there are no $y\in K^m$ and $s\in K$
with $y\ge0$, $s\ge0$, $A^{\mathsf T}y=c$, and $b\cdot y+s=\delta$. By {prf:ref}`thm-farkas-lemma` there are $z\in K^n$ and $t\in K$ with

$$
Az+tb\ge0,\qquad t\ge0,\qquad c\cdot z+t\delta<0.
$$

If $t>0$, then $x=-t^{-1}z$ satisfies $Ax\le b$ and $c\cdot x>\delta$. If $t=0$, then $Az\ge0$ and $c\cdot z<0$. Let $x_0$ be a solution of $Ax\le b$. Then
$x_0-\lambda z$ is a solution for all $\lambda\ge0$, and $c\cdot(x_0-\lambda z)=c\cdot x_0-\lambda(c\cdot z)$ is larger than $\delta$ if $\lambda$ is large enough. So in both
cases $c\cdot x\le\delta$ is not a consequence of $Ax\le b$.
:::

The hypothesis that the system is solvable cannot be omitted. The system $0\cdot x\le-1$ in one variable has no solution, so $x\le0$ is a
consequence of it. But there is no $y\ge0$ with $A^{\mathsf T}y=1$, since $A=0$.

:::{prf:corollary} Systems with strict inequalities
:label: cor-strict-linear-inequalities

Let $A\in K^{m\times n}$, $B\in K^{l\times n}$, $b\in K^m$, and $c\in K^l$. Exactly one of the following holds.

- (a) There is $x\in K^n$ with $Ax<b$ and $Bx\le c$.
- (b) There are $y\in K^m$ and $z\in K^l$ with $y,z\ge0$ and $A^{\mathsf T}y+B^{\mathsf T}z=0$ such that $b\cdot y+c\cdot z<0$, or such that $y\ne0$ and
   $b\cdot y+c\cdot z\le0$.
:::

:::{prf:proof}
Let $x$ be as in (a) and let $y,z\ge0$ with $A^{\mathsf T}y+B^{\mathsf T}z=0$. Then $0=y\cdot Ax+z\cdot Bx\le b\cdot y+c\cdot z$, and the inequality is strict if $y\ne0$. So (b) does not
hold.

Suppose that (a) does not hold. If the system of $Ax\le b$ and $Bx\le c$ has no solution, then {prf:ref}`thm-solvability-of-linear-inequalities`
gives $y$ and $z$ as in (b) with $b\cdot y+c\cdot z<0$. Otherwise let $x_0$ be a solution, and consider the system

$$
a_i\cdot x+t\le b_i\quad(1\le i\le m),\qquad Bx\le c
$$

in the variables $(x,t)\in K^n\times K$. It has the solution $(x_0,0)$. All its solutions satisfy $t\le0$, because $t>0$ would imply $Ax<b$. By
{prf:ref}`cor-affine-farkas-lemma` there are $y,z\ge0$ with $A^{\mathsf T}y+B^{\mathsf T}z=0$, $\sum_iy_i=1$, and $b\cdot y+c\cdot z\le0$. So (b) holds.
:::

:::{prf:theorem} Alternatives for homogeneous systems
:label: thm-gordan-stiemke-tucker

Let $A\in K^{m\times n}$.

1. There are $x\in K^n$ and $y\in K^m$ with $x\ge0$, $Ax=0$, and $A^{\mathsf T}y\ge0$ such that $x+A^{\mathsf T}y>0$.
1. (Gordan's theorem) Either there is $x\in K^n$ with $x\ge0$, $x\ne0$, and $Ax=0$, or there is $y\in K^m$ with $A^{\mathsf T}y>0$, but not both.
1. (Stiemke's theorem) Either there is $x\in K^n$ with $x>0$ and $Ax=0$, or there is $y\in K^m$ with $A^{\mathsf T}y\ge0$ and $A^{\mathsf T}y\ne0$, but not both.
:::

:::{prf:proof}
(1) Let $d_1,\dots,d_n\in K^m$ be the columns of $A$, and fix $j$. We claim that there are $x^{(j)}\ge0$ with $Ax^{(j)}=0$ and $y^{(j)}$ with $A^{\mathsf T}y^{(j)}\ge0$ such
that $x^{(j)}_j>0$ or $d_j\cdot y^{(j)}>0$. If there is $y$ with $A^{\mathsf T}y\ge0$ and $d_j\cdot y>0$, we take $y^{(j)}=y$ and $x^{(j)}=0$. Otherwise $-d_j\cdot y\ge0$ for all $y$ with
$A^{\mathsf T}y\ge0$. By {prf:ref}`thm-farkas-lemma` there is $x\ge0$ with $Ax=-d_j$. Then $x^{(j)}=x+e_j$ and $y^{(j)}=0$ are as claimed. Now $x=\sum_jx^{(j)}$ and
$y=\sum_jy^{(j)}$ satisfy (1).

(2) If $x\ge0$, $x\ne0$, $Ax=0$, and $A^{\mathsf T}y>0$, then $0=Ax\cdot y=x\cdot A^{\mathsf T}y>0$, a contradiction. If there is no such $x$, then the vector $x$ in (1) is $0$, and so
$A^{\mathsf T}y>0$ for the vector $y$ in (1).

(3) If $x>0$, $Ax=0$, $A^{\mathsf T}y\ge0$, and $A^{\mathsf T}y\ne0$, then again $0=x\cdot A^{\mathsf T}y>0$. If there is no such $y$, then $A^{\mathsf T}y=0$ for the vector $y$ in (1), and so $x>0$.
:::

In (1) we have $x\cdot A^{\mathsf T}y=Ax\cdot y=0$. So for every $j$ exactly one of the numbers $x_j$ and $(A^{\mathsf T}y)_j$ is positive.

:::{prf:definition} Finitely generated, polyhedral, and dual cones
:label: def-finitely-generated-cone

A *convex cone* in $K^n$ is a nonempty subset $C$ with $u+v\in C$ and $\lambda u\in C$ for all $u,v\in C$ and all $\lambda\ge0$ in $K$. The convex cone
$\operatorname{cone}(X)$ *generated* by a set $X\subseteq K^n$ consists of all finite sums $\sum_i\lambda_iv_i$ with $v_i\in X$ and $\lambda_i\ge0$. In particular
$\operatorname{cone}(\emptyset)=\{0\}$.

A convex cone $C$ is *finitely generated* if $C=\operatorname{cone}(X)$ for a finite set $X$, that is, if $C=\{Ax:x\in K^k,\ x\ge0\}$ for some matrix
$A\in K^{n\times k}$. It is *polyhedral* if $C=\{x\in K^n:Bx\ge0\}$ for some matrix $B\in K^{l\times n}$.

The *dual cone* of a set $X\subseteq K^n$ is $X^*=\{y\in K^n:x\cdot y\ge0\text{ for all }x\in X\}$.
:::

A convex cone is a convex set, and $\operatorname{cone}(X)$ is the smallest convex cone that contains $X$. We have $X^*=\operatorname{cone}(X)^*$ and $X\subseteq X^{**}$.

:::{prf:lemma} Carathéodory's theorem for cones
:label: lem-conic-caratheodory

Let $V$ be a vector space over $K$, let $v_1,\dots,v_k\in V$, and let $v=\sum_{i=1}^k\lambda_iv_i$ with $\lambda_1,\dots,\lambda_k\ge0$. Then there are a set
$J\subseteq\{1,\dots,k\}$ and numbers $\mu_j>0$ for $j\in J$ such that $v=\sum_{j\in J}\mu_jv_j$ and the vectors $v_j$ with $j\in J$ are linearly independent.
In particular, if $A\in K^{m\times n}$ and if $Ax=b$ has a solution $x\ge0$, then it has such a solution for which the columns of $A$ with $x_j>0$ are linearly
independent.
:::

:::{prf:proof}
Among the sets $J$ for which $v=\sum_{j\in J}\mu_jv_j$ with some numbers $\mu_j>0$ we choose one with the least number of elements. Suppose that
$\sum_{j\in J}\gamma_jv_j=0$ and that not all $\gamma_j$ are $0$. We may assume that some $\gamma_j$ is positive. Let $\theta$ be the least of the numbers
$\mu_j/\gamma_j$ with $\gamma_j>0$. Then $v=\sum_{j\in J}(\mu_j-\theta\gamma_j)v_j$, all coefficients are $\ge0$, and at least one of them is $0$. This contradicts
the choice of $J$. For the last claim take the columns of $A$ as the vectors $v_i$.
:::

:::{prf:theorem} Finitely generated cones and polyhedral cones
:label: thm-finitely-generated-cones-are-polyhedral

Let $C\subseteq K^n$ be a convex cone.

1. If $C$ is finitely generated, then $C^{**}=C$. For $K=\mathbb{R}$ every finitely generated cone is closed.
1. The cone $C$ is finitely generated if and only if it is polyhedral. In this case $C^*$ is finitely generated as well.
:::

:::{prf:proof}
(1) Let $C=\{Ax:x\ge0\}$. Then $C^*=\{y:A^{\mathsf T}y\ge0\}$. By {prf:ref}`thm-farkas-lemma` a vector $b$ belongs to $C$ if and only if $b\cdot y\ge0$ for all $y\in C^*$, that is, if
and only if $b\in C^{**}$. For $K=\mathbb{R}$ the set $C^{**}$ is an intersection of closed half-spaces.

(2) Let $C=\{Ax:x\in K^k,\ x\ge0\}$. Then $b\in C$ if and only if there is $x\in K^k$ such that $(b,x)$ is a solution of the system

$$
Ax-b\le0,\qquad b-Ax\le0,\qquad-x\le0.
$$

All its right-hand sides are $0$. By {prf:ref}`thm-fourier-motzkin-elimination`(2) there is a matrix $E$ with $C=\{b\in K^n:Eb\le0\}$. For $k=0$ this is true as
well, since then $C=\{0\}$. So $C$ is polyhedral.

Conversely, let $C=\{x:Bx\ge0\}$. Then $C=D^*$, where $D$ is the cone generated by the rows of $B$. By the first part $D$ is polyhedral, that is,
$D=F^*$ for a finitely generated cone $F$. By (1), $C=D^*=F^{**}=F$, so $C$ is finitely generated. Finally, the dual cone of a finitely
generated cone is polyhedral, and therefore finitely generated.
:::

:::{prf:proposition} Extension of the ordered field
:label: prop-linear-inequalities-field-extension

Let $L$ be an ordered field that contains $K$ and induces the order of $K$. Let $A\in K^{m\times n}$, $B\in K^{l\times n}$, $b\in K^m$, and $c\in K^l$. If there is $x\in L^n$ with $Ax<b$ and
$Bx\le c$, then there is such an $x$ in $K^n$. In particular, a system $Ax\le b$ or a system $Ax=b$, $x\ge0$ with rational coefficients that has a real
solution has a rational solution.
:::

:::{prf:proof}
Suppose that there is no such $x$ in $K^n$. By {prf:ref}`cor-strict-linear-inequalities` over $K$ there are vectors $y$ and $z$ over $K$ as in (b) of this
corollary. They have the same properties over $L$. By the corollary over $L$ there is no such $x$ in $L^n$. For the last claim take $m=0$; the system
$Ax=b$, $x\ge0$ is of the form $Bx\le c$.
:::

There is no such statement for integral solutions: the equation $2x=1$ has the solution $\tfrac12$, but it has no solution in $\mathbb{Z}$.
{prf:ref}`thm-hoffman-kruskal-theorem` describes the matrices $A$ for which the solvable systems $Ax\le b$, $x\ge0$ with an integral right-hand side have
integral solutions.

:::{prf:example} A certificate that is found by elimination
:label: ex-infeasibility-certificate

For $\beta\in K$ consider the system

$$
-x_1-x_2\le-4,\qquad2x_1+x_2\le5,\qquad-x_1+x_2\le\beta.
$$

We eliminate $x_2$. Its coefficient is negative in the first inequality and positive in the other two. The new system consists of the sums of the
first inequality with each of the others, that is, of

$$
x_1\le1,\qquad-2x_1\le\beta-4.
$$

To eliminate $x_1$ we add twice the first inequality to the second one, and we obtain $0\le\beta-2$. So the system is solvable if and only if $\beta\ge2$.

The inequality $0\le\beta-2$ is three times the first inequality of the original system plus twice the second one plus the third one. So for $\beta<2$ the vector
$y=(3,2,1)$ is as in {prf:ref}`thm-solvability-of-linear-inequalities`(b). For $\beta=2$ the inequalities give $x_1=1$, and then
$3\le x_2\le3$. So $(1,3)$ is the only solution.
:::

:::{prf:example} Closed cones that are not finitely generated
:label: ex-farkas-lemma-closed-cones

In {prf:ref}`thm-farkas-lemma` the vectors $x$ belong to the cone of all $x\ge0$. This cone cannot be replaced by an arbitrary closed convex cone. Let

$$
C=\{(x_1,x_2,x_3)\in\mathbb{R}^3:x_1\ge0,\ x_3\ge0,\ x_1x_3\ge x_2^2\}.
$$

This is a closed convex cone, because $(x_1,x_2,x_3)\in C$ if and only if $x_1s^2+2x_2st+x_3t^2\ge0$ for all $s,t\in\mathbb{R}$. The linear map
$f(x_1,x_2,x_3)=(x_1,x_2)$ maps $C$ onto the set

$$
f(C)=\{(0,0)\}\cup\{(x_1,x_2):x_1>0\},
$$

since for $x_1>0$ we can take $x_3=x_2^2/x_1$, and $x_1=0$ implies $x_2=0$. The cone $f(C)$ is not closed. Let $b=(0,1)$. If $y\in\mathbb{R}^2$ satisfies $y\cdot f(x)\ge0$ for all $x\in C$, then
$y_2=0$, and so $b\cdot y=0$. But there is no $x\in C$ with $f(x)=b$. In particular $C$ is not finitely generated, because otherwise
$f(C)$ would be finitely generated, and hence closed by {prf:ref}`thm-finitely-generated-cones-are-polyhedral`(1).
:::

% history

Minkowski treated systems of homogeneous linear inequalities in 1896, in an appendix to the first
chapter of his book on the geometry of numbers (§19, pp. 39–45 of {cite}`Minkowski1896`). He
showed that such a system has finitely many extreme solutions, up to positive factors, and that all solutions
are combinations of them with nonnegative coefficients. This is one half of
{prf:ref}`thm-finitely-generated-cones-are-polyhedral`. He also described, under additional
hypotheses, the inequalities that follow from the system. Kjeldsen reports that a paper of Farkas
of 1895 contains a proof of the lemma that bears his name (p. 348 of {cite}`Kjeldsen2000`). Kuhn
and Tucker, who used the lemma in 1951, wrote that Minkowski had indicated it and Farkas had
proved it (p. 484 of {cite}`KuhnTucker1951`). Kaibel traces the lemma to both authors, and the
results on cones to Farkas, Minkowski, and Weyl (Section 3, p. 12 of {cite}`Kaibel2011`). The
version of Carathéodory's theorem for cones is attributed there to a paper of Carathéodory of
1911. Aliprantis and Border deduce the lemma from a separation theorem and from the fact that
finitely generated cones are closed (Corollary 5.85 of {cite}`AliprantisBorder2006`).

In a paper of 1902 Farkas calls the lemma, for linear forms in finitely many real variables, the
principle of simple inequalities (Section IV, p. 5 of {cite}`Farkas1902`). He came to it from
analytical mechanics, whose natural foundation is in his view the principle of virtual
displacements in the form of an inequality (p. 1 of {cite}`Farkas1902`). The lemma holds more
generally for finitely many linear forms on a vector space of any dimension, and Dvorak and
Kolmogorov give an elementary proof by induction on the number of the forms (pp. 3–4 and 25–26
of {cite}`DvorakKolmogorov2026`).

According to Kaibel, the method of elimination is due to Motzkin, who described it in his thesis
of 1936, and its idea goes back to work of Fourier in the early nineteenth century (Section 3, p.
12 of {cite}`Kaibel2011`). An alternative for systems with strict inequalities that is equivalent
to {prf:ref}`cor-strict-linear-inequalities` is an exercise in the lecture notes of Schrijver, who
names it after Motzkin (Exercise 2.19 of {cite}`Schrijver2017`). Leike and Heizmann state it in
the form given here, for rational and for real coefficients (Theorem 6.1, p. 21 of
{cite}`LeikeHeizmann2015`), and Boyd and Vandenberghe have the case in which all inequalities are
strict (Example 2.21, p. 50 of {cite}`BoydVandenberghe2004`).

Gordan proved part (2) of {prf:ref}`thm-gordan-stiemke-tucker` for real coefficients in 1873, by
induction on the number of the equations (pp. 23–27 of {cite}`Gordan1873`). Stiemke proved part
(3) in 1915, by induction on the number of the unknowns, and he deduced part (2) from it (pp.
340–342 of {cite}`Stiemke1915`). Von Stengel attributes part (1) to Tucker, and he compares the
three alternatives with the duality theorem of linear programming and with the minimax theorem for
games (pp. 3, 9–10, 15 of {cite}`vonStengel2024`).

The works cited treat systems over the field of real numbers, and in a few places over that of
rational numbers. The proofs on this page hold over every ordered field.

% formalisation-note

Pointed cones, the cone generated by a set, dual cones, and cones given by finitely many inequalities are in the directory `Mathlib/Geometry/Convex/Cone` of Mathlib, in the files
`Pointed.lean` (by Apurva Nakade), `Dual.lean` (by Yaël Dillies), and `DualFinite.lean` (by Martin Winter). The lemma that Mathlib names after Farkas, in `Mathlib/Analysis/Convex/Cone/Dual.lean` (by Yaël Dillies and Andrew Yang), is
the separation of a point from a closed convex cone in a real locally convex space. The theorem of Fourier and Motzkin, {prf:ref}`thm-solvability-of-linear-inequalities`, and
{prf:ref}`thm-farkas-lemma` for matrices were not found in Mathlib at this commit.

They are in the library Tau Ceti (by the Tau Ceti contributors), over any linearly ordered field, as on this page. The directory `TauCeti/Geometry/Convex/Cone` has the forms of
Farkas's lemma and the extension of the field in `Farkas.lean`, {prf:ref}`thm-gordan-stiemke-tucker` in `Alternative.lean`, and the theorem on
finitely generated and polyhedral cones in `FiniteDuality.lean` and `MinkowskiWeyl.lean`. Carathéodory's theorem for cones is in
`TauCeti/Analysis/Convex/Cone/Caratheodory.lean`. The elimination of a variable is there only for a variable that is restricted to be $\ge0$. The alternative for systems with strict
inequalities, {prf:ref}`cor-strict-linear-inequalities`, was not found in either library.
