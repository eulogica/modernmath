(sec-linear-programming-duality)=
# Duality in linear programming

A linear program asks for the maximum of a linear function $c\cdot x$ on a polyhedron $\{x:Ax\le b\}$. Its dual program asks for the minimum of $b\cdot y$ on the polyhedron of
the $y\ge0$ with $A^{\mathsf T}y=c$. Every such $y$ gives the upper bound $b\cdot y$ for the first problem, and the duality theorem says that the best bound of this kind is equal to the
maximum.

For example, let $x_1$ and $x_2$ satisfy $x_1+x_2\le5$ and $2x_1+x_2\le8$. Three times the first inequality plus the second one is $5x_1+4x_2\le23$. The point $(3,2)$ satisfies both
inequalities with equality, so $23$ is the maximum of $5x_1+4x_2$. The multipliers $3$ and $1$ are the solution of the dual program.

This page contains the following statements.

* {prf:ref}`def-linear-program`: linear programs, their values, and their optimal solutions.
* {prf:ref}`def-dual-linear-program`: the dual program.
* {prf:ref}`prop-dual-of-the-dual-program`: the dual of the dual program, and the reduction to systems of inequalities.
* {prf:ref}`thm-optimal-solutions-of-linear-programs`: optimal solutions exist, and some of them are vertices.
* {prf:ref}`prop-weak-duality-of-linear-programs`: weak duality.
* {prf:ref}`thm-duality-of-linear-programs`: the duality theorem.
* {prf:ref}`cor-values-of-dual-linear-programs`: which values the two programs can have.
* {prf:ref}`thm-complementary-slackness`: complementary slackness.
* {prf:ref}`thm-strict-complementarity`: solutions with strict complementarity.
* {prf:ref}`thm-shadow-prices`: the value as a function of the right-hand side, and shadow prices.
* {prf:ref}`ex-production-program`: a production problem.
* {prf:ref}`ex-transport-problem`: the transport problem and the assignment problem.

We use the notation for systems of linear inequalities of [](#sec-linear-inequalities-and-farkas-lemma), over the field $\mathbb{R}$. In particular $a_1,\dots,a_m$ are the rows of a matrix
$A\in\mathbb{R}^{m\times n}$, and $P(A,b)=\{x\in\mathbb{R}^n:Ax\le b\}$ ({prf:ref}`def-polyhedron`). The supremum of the empty set is $-\infty$, and its infimum is $\infty$.

:::{prf:definition} Linear programs
:label: def-linear-program

A *linear program* is the problem to maximise, or to minimise, a linear function $x\mapsto c\cdot x$ on a polyhedron that is given by finitely many linear inequalities and equations. The points of
the polyhedron are the *feasible* points, and the program is *feasible* if there is one. The *value* of the program is the supremum, or the infimum, of $c\cdot x$ over the feasible points; it
belongs to $[-\infty,\infty]$. The program is *unbounded* if it is feasible and its value is infinite. An *optimal solution* is a feasible point at which $c\cdot x$ is equal to the
value.
:::

A program that is not feasible has the value $-\infty$ if it is a maximum problem, and $\infty$ if it is a minimum problem. The problem to minimise $c\cdot x$ is the same as the problem to maximise
$-c\cdot x$, with the opposite value.

:::{prf:definition} Dual program
:label: def-dual-linear-program

Let $A\in\mathbb{R}^{m\times n}$, $b\in\mathbb{R}^m$, and $c\in\mathbb{R}^n$, and let $M\subseteq\{1,\dots,m\}$ and $N\subseteq\{1,\dots,n\}$. Consider the linear program to

$$
\begin{aligned}
\text{maximise }c\cdot x\quad\text{under}\quad&a_i\cdot x\le b_i&&(i\in M),\\
&a_i\cdot x=b_i&&(i\notin M),\\
&x_j\ge0&&(j\in N).
\end{aligned}
$$

Its *dual program* is the linear program to

$$
\begin{aligned}
\text{minimise }b\cdot y\quad\text{under}\quad&(A^{\mathsf T}y)_j\ge c_j&&(j\in N),\\
&(A^{\mathsf T}y)_j=c_j&&(j\notin N),\\
&y_i\ge0&&(i\in M).
\end{aligned}
$$

The given program is then called the *primal program*.
:::

So the inequalities of one program correspond to the variables of the other program that are restricted to be $\ge0$, and the equations correspond to the free variables. The most frequent cases are the
following.

* Maximise $c\cdot x$ under $Ax\le b$; minimise $b\cdot y$ under $A^{\mathsf T}y=c$, $y\ge0$.
* Maximise $c\cdot x$ under $Ax\le b$, $x\ge0$; minimise $b\cdot y$ under $A^{\mathsf T}y\ge c$, $y\ge0$.
* Maximise $c\cdot x$ under $Ax=b$, $x\ge0$; minimise $b\cdot y$ under $A^{\mathsf T}y\ge c$.

:::{prf:proposition} Dual of the dual program, and reduction to inequalities
:label: prop-dual-of-the-dual-program

Consider the two programs of {prf:ref}`def-dual-linear-program`.

1. The dual program, written as the problem to maximise $-b\cdot y$, has a dual program that is the primal program, written as the problem to minimise
   $-c\cdot x$.
1. If the primal program is written as the problem to maximise $c\cdot x$ under a system $A'x\le b'$, by replacing each equation by two inequalities and each condition $x_j\ge0$ by $-x_j\le0$, then the
   dual of the new form and the original dual program are both feasible or both not feasible, and they have the same value. An optimal solution of one of them exists if and only if there is one of the other.
:::

:::{prf:proof}
(1) The dual program is to maximise $-b\cdot y$ under $(-A^{\mathsf T}y)_j\le-c_j$ for $j\in N$, $(-A^{\mathsf T}y)_j=-c_j$ for $j\notin N$, and $y_i\ge0$ for $i\in M$. By definition its dual is to minimise
$-c\cdot x$ under $(-Ax)_i\ge-b_i$ for $i\in M$, $(-Ax)_i=-b_i$ for $i\notin M$, and $x_j\ge0$ for $j\in N$.

(2) The new system consists of the inequalities $a_i\cdot x\le b_i$ for all $i$, $-a_i\cdot x\le-b_i$ for $i\notin M$, and $-x_j\le0$ for $j\in N$. The feasible points of its dual are the triples $(u,v,w)$
of vectors $\ge0$ with $u\in\mathbb{R}^m$, $v\in\mathbb{R}^m$ with $v_i=0$ for $i\in M$, and $w\in\mathbb{R}^n$ with $w_j=0$ for $j\notin N$ such that $A^{\mathsf T}(u-v)-w=c$. The function to minimise is
$b\cdot(u-v)$. The map $(u,v,w)\mapsto y=u-v$ is a map onto the set of the feasible points of the original dual program, because $w=A^{\mathsf T}y-c$ and every real number is a difference of two numbers $\ge0$. It
preserves the values.
:::

By (2) it suffices to prove many statements for programs with the constraints $Ax\le b$.

:::{prf:theorem} Optimal solutions and vertices
:label: thm-optimal-solutions-of-linear-programs

Let $A\in\mathbb{R}^{m\times n}$, $b\in\mathbb{R}^m$, and $c\in\mathbb{R}^n$.

1. Suppose that $P=P(A,b)$ is not empty and that $c\cdot x$ is bounded above on $P$. Then there is an optimal solution of the program to maximise $c\cdot x$ on $P$. The set of the optimal solutions is a
   face of $P$, and it contains a vertex of $P$ if $P$ has a vertex.
1. Let $Q=\{x\in\mathbb{R}^n:Ax=b,\ x\ge0\}$. A point $x\in Q$ is a vertex of $Q$ if and only if the columns of $A$ with the indices $j$ for which $x_j>0$ are linearly independent. If $Q$ is not empty, then it
   has a vertex.
1. If $A$, $b$, and $c$ have rational entries and there is an optimal solution as in (1), then the value is rational, and there is an optimal solution with rational coordinates.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-recession-cone-of-a-polyhedron`(3) the function has a maximum $\delta$ on $P$. The set of the optimal solutions is $P\cap\{x:c\cdot x=\delta\}$, a nonempty face of $P$. If $P$ has a
vertex, then this face contains a vertex of $P$ by {prf:ref}`thm-existence-of-vertices`.

(2) The polyhedron $Q$ is given by the inequalities $a_i\cdot x\le b_i$, $-a_i\cdot x\le-b_i$, and $-x_j\le0$. By {prf:ref}`thm-vertices-of-a-polyhedron` the point $x$ is a vertex if and only if the rows of the
inequalities that are equalities at $x$ have the rank $n$, that is, if and only if $u=0$ is the only vector with $Au=0$ and $u_j=0$ for all $j$ with $x_j=0$. This means that the columns with $x_j>0$ are linearly independent.
The matrix of the whole system contains the rows $-e_j$, so it has the rank $n$, and {prf:ref}`thm-existence-of-vertices` applies.

(3) By {prf:ref}`prop-faces-of-a-polyhedron`(1) the set of the optimal solutions is the set of the $x$ with $Ax\le b$ and $a_i\cdot x=b_i$ for all $i$ in some set $I$. By
{prf:ref}`prop-linear-inequalities-field-extension` it contains a rational point $x$, and the value is $c\cdot x$.
:::

The vertices of $Q$ in (2) are called *basic feasible solutions*. There are only finitely many of them, so in principle a linear program with an optimal solution can be solved by a comparison of finitely many points.
A polyhedron without vertices is for example a half-plane in $\mathbb{R}^2$; the optimal solutions of a program on it, if there are any, are the points of the boundary line, or all points if $c=0$.

:::{prf:proposition} Weak duality
:label: prop-weak-duality-of-linear-programs

Let $x$ be a feasible point of the primal program and $y$ a feasible point of the dual program of {prf:ref}`def-dual-linear-program`. Then

$$
b\cdot y-c\cdot x=\sum_{i=1}^my_i(b_i-a_i\cdot x)+\sum_{j=1}^nx_j\bigl((A^{\mathsf T}y)_j-c_j\bigr),
$$

and all summands are $\ge0$. In particular $c\cdot x\le b\cdot y$, and if $c\cdot x=b\cdot y$, then $x$ and $y$ are optimal solutions.
:::

:::{prf:proof}
The formula holds because $\sum_iy_i(a_i\cdot x)=\sum_jx_j(A^{\mathsf T}y)_j$. For $i\in M$ we have $y_i\ge0$ and $b_i-a_i\cdot x\ge0$, and for $i\notin M$ the second factor is $0$. For $j\in N$ we have
$x_j\ge0$ and $(A^{\mathsf T}y)_j-c_j\ge0$, and for $j\notin N$ the second factor is $0$. If $c\cdot x=b\cdot y$, then $c\cdot x'\le b\cdot y=c\cdot x$ for every feasible point $x'$ of the primal program, and in the same way
$b\cdot y\le b\cdot y'$ for every feasible point $y'$ of the dual program.
:::

:::{prf:theorem} Duality theorem of linear programming
:label: thm-duality-of-linear-programs

Suppose that one of the two programs of {prf:ref}`def-dual-linear-program` is feasible and has a finite value, or that both programs are feasible. Then both programs have optimal solutions, and

$$
\max_xc\cdot x=\min_yb\cdot y,
$$

where $x$ and $y$ run through the feasible points of the primal and of the dual program.
:::

:::{prf:proof}
First, let the primal program be feasible with a finite value $\delta$. By {prf:ref}`prop-dual-of-the-dual-program`(2) we may assume that its constraints are $Ax\le b$. By
{prf:ref}`thm-optimal-solutions-of-linear-programs`(1) it has an optimal solution $x$. The inequality $c\cdot x'\le\delta$ is a consequence of the solvable system $Ax'\le b$. By
{prf:ref}`cor-affine-farkas-lemma` there is $y\ge0$ with $A^{\mathsf T}y=c$ and $b\cdot y\le\delta=c\cdot x$. Then $c\cdot x=b\cdot y$ by {prf:ref}`prop-weak-duality-of-linear-programs`, and $y$ is an optimal
solution of the dual program.

If the dual program is feasible with a finite value, we apply this to the dual program, using {prf:ref}`prop-dual-of-the-dual-program`(1). If both programs are feasible, then their values are finite by
{prf:ref}`prop-weak-duality-of-linear-programs`.
:::

:::{prf:corollary} Values of the two programs
:label: cor-values-of-dual-linear-programs

Exactly one of the following holds for the two programs of {prf:ref}`def-dual-linear-program`, and each case occurs.

- (a) Both programs have optimal solutions, and their values are equal and finite.
- (b) The primal program is unbounded, and the dual program is not feasible. Both values are $\infty$.
- (c) The dual program is unbounded, and the primal program is not feasible. Both values are $-\infty$.
- (d) Neither program is feasible. The value of the primal program is $-\infty$, and the value of the dual program is $\infty$.
:::

:::{prf:proof}
If both programs are feasible, then (a) holds by {prf:ref}`thm-duality-of-linear-programs`. If only the primal program is feasible, then its value is not finite by the same theorem, and (b) holds. If only the dual
program is feasible, then (c) holds. For the examples let $m=n=1$, and consider the constraint $ax\le b$ and the dual constraints $ay=c$, $y\ge0$. The cases (a) to (d) occur for $(a,b,c)=(1,0,1)$, $(0,0,1)$, $(0,-1,0)$,
and $(0,-1,1)$.
:::

:::{prf:theorem} Complementary slackness
:label: thm-complementary-slackness

Let $x$ and $y$ be feasible points of the primal and of the dual program of {prf:ref}`def-dual-linear-program`. Both are optimal solutions if and only if

$$
y_i(b_i-a_i\cdot x)=0\qquad\text{and}\qquad x_j\bigl((A^{\mathsf T}y)_j-c_j\bigr)=0
$$

for all $i\in\{1,\dots,m\}$ and all $j\in\{1,\dots,n\}$.
A feasible point $x$ of the primal program is an optimal solution if and only if there is a feasible point $y$ of the dual program with these properties.
:::

:::{prf:proof}
By {prf:ref}`thm-duality-of-linear-programs`, $x$ and $y$ are both optimal if and only if $c\cdot x=b\cdot y$. By {prf:ref}`prop-weak-duality-of-linear-programs` this holds if and only if all summands in the formula for
$b\cdot y-c\cdot x$ are $0$. If $x$ is optimal, then the dual program has an optimal solution by {prf:ref}`thm-duality-of-linear-programs`.
:::

So a dual variable $y_i$ can be positive only if the corresponding inequality is an equality at every optimal solution. For the constraints $Ax\le b$ the conditions $A^{\mathsf T}y=c$, $y\ge0$, and
$y_i(b_i-a_i\cdot x)=0$ are the Karush–Kuhn–Tucker conditions for the problem to minimise $-c\cdot x$. So the optimal solutions of the dual program are the multipliers of
{prf:ref}`def-kkt-multipliers` at any optimal solution $x$.

:::{prf:theorem} Strict complementarity
:label: thm-strict-complementarity

Suppose that there are $x\in\mathbb{R}^n$ with $Ax\le b$ and $y\in\mathbb{R}^m$ with $A^{\mathsf T}y=c$ and $y\ge0$. Then the programs to maximise $c\cdot x$ under $Ax\le b$ and to minimise $b\cdot y$ under $A^{\mathsf T}y=c$, $y\ge0$ have
optimal solutions $x$ and $y$ such that for every $i$ exactly one of the numbers $b_i-a_i\cdot x$ and $y_i$ is positive.
:::

:::{prf:proof}
Let $\delta$ be the common value of the two programs, and let $x_0$ and $y_0$ be optimal solutions. For $m=0$ there is nothing to prove. Fix $i$. We claim that there are optimal solutions $x^{(i)}$ and $y^{(i)}$ with
$b_i-a_i\cdot x^{(i)}>0$ or $y^{(i)}_i>0$. If there is an optimal solution $x$ with $a_i\cdot x<b_i$, we take $x^{(i)}=x$ and $y^{(i)}=y_0$. Otherwise the inequality $-a_i\cdot x\le-b_i$ is a consequence of the solvable system

$$
Ax\le b,\qquad-c\cdot x\le-\delta .
$$

By {prf:ref}`cor-affine-farkas-lemma` there are $u\in\mathbb{R}^m$ and $s\in\mathbb{R}$ with $u,s\ge0$, $A^{\mathsf T}u-sc=-a_i$, and $b\cdot u-s\delta\le-b_i$. The vector $z=u+e_i$ satisfies $z\ge0$, $z_i\ge1$,
$A^{\mathsf T}z=sc$, and $b\cdot z\le s\delta$. Then $y=(1+s)^{-1}(y_0+z)$ satisfies $y\ge0$, $A^{\mathsf T}y=c$, and $b\cdot y\le\delta$. So $y$ is an optimal solution of the dual program with $y_i>0$, and we take $x^{(i)}=x_0$ and
$y^{(i)}=y$.

The sets of the optimal solutions are convex. So the arithmetic means $x=\frac1m\sum_ix^{(i)}$ and $y=\frac1m\sum_iy^{(i)}$ are optimal solutions, and for every $i$ at least one of the numbers $b_i-a_i\cdot x$ and $y_i$ is
positive. By {prf:ref}`thm-complementary-slackness` their product is $0$.
:::

The next theorem describes how the value depends on the right-hand side $b$. If $b_i$ is the available amount of a resource, then an optimal dual variable $y_i$ is the price at which an additional unit of the resource
is worth buying.

:::{prf:theorem} Dependence on the right-hand side, and shadow prices
:label: thm-shadow-prices

Let $A\in\mathbb{R}^{m\times n}$ and $c\in\mathbb{R}^n$ such that $D=\{y\in\mathbb{R}^m:A^{\mathsf T}y=c,\ y\ge0\}$ is not empty. Let $B$ be the set of the $b\in\mathbb{R}^m$ for which $Ax\le b$ is solvable, and for $b\in B$ let
$v(b)$ be the maximum of $c\cdot x$ under $Ax\le b$.

1. The set $B$ is a finitely generated convex cone, and the polyhedron $D$ has a vertex. If $w_1,\dots,w_k$ are the vertices of $D$, then

   $$
   v(b)=\min_{1\le l\le k}b\cdot w_l\qquad(b\in B).
   $$

   In particular $v$ is concave and continuous, and $v(b)\le v(b')$ for $b\le b'$.
1. Let $b\in B$ and $y\in\mathbb{R}^m$. The vector $y$ is an optimal solution of the dual program to minimise $b\cdot y$ on $D$ if and only if $v(b')\le v(b)+y\cdot(b'-b)$ for all $b'\in B$.
1. Let $b\in B$. If this dual program has exactly one optimal solution $y$, then $b$ is an interior point of $B$, and $v(b')=v(b)+y\cdot(b'-b)$ for all $b'$ in a neighbourhood of $b$. In particular
   $\nabla v(b)=y$. Conversely, if $b$ is an interior point of $B$ and $v$ is differentiable at $b$, then $\nabla v(b)$ is the only optimal solution of the dual program.
:::

:::{prf:proof}
(1) A vector $b$ belongs to $B$ if and only if $b=Ax+s$ with $x\in\mathbb{R}^n$ and $s\ge0$. So $B$ is generated by the columns of $A$, their negatives, and the unit vectors. By
{prf:ref}`thm-optimal-solutions-of-linear-programs`(2) the polyhedron $D$ has a vertex. For $b\in B$ both programs are feasible. So $v(b)$ is the minimum of $b\cdot y$ on $D$, and by
{prf:ref}`thm-optimal-solutions-of-linear-programs`(1) it is attained at a vertex of $D$, of which there are only finitely many by {prf:ref}`thm-vertices-of-a-polyhedron`. The minimum of finitely many linear functions is concave and continuous. The last claim follows from the definition of $v$.

(2) If $y$ is an optimal solution and $b'\in B$, then $v(b')\le b'\cdot y=b\cdot y+y\cdot(b'-b)$, and $b\cdot y=v(b)$. Conversely, let the inequality hold for all $b'\in B$. For $b'=b+e_i$ we have $v(b')\ge v(b)$, and so
$y_i\ge0$. For $t\in\mathbb{R}$ and $b'=b+tAe_j$ the map $x\mapsto x+te_j$ is a bijection between the feasible points for $b$ and for $b'$. So $b'\in B$ and $v(b')=v(b)+tc_j$, and we obtain $tc_j\le t(A^{\mathsf T}y)_j$ for all
$t\in\mathbb{R}$. Hence $A^{\mathsf T}y=c$, and $y\in D$. Finally $0\in B$ and $v(0)=0$ by (1). The inequality for $b'=0$ gives $b\cdot y\le v(b)$. So $y$ is an optimal solution.

(3) Let $y$ be the only optimal solution of the dual program. If there were no $x$ with $Ax<b$, then by {prf:ref}`cor-strict-linear-inequalities` there would be $z\ge0$ with $A^{\mathsf T}z=0$, $z\ne0$, and $b\cdot z\le0$. Then
$y+z\in D$ and $b\cdot(y+z)\le b\cdot y$, so $y+z$ would be another optimal solution. Hence $Ax<b$ has a solution, and it is a solution of $Ax\le b'$ for all $b'$ near $b$. So $b$ is an interior point of $B$. By (1) one of the
vertices of $D$ is an optimal solution, that is, $y=w_l$ for some $l$, and $b\cdot w_k>b\cdot y$ for the other vertices $w_k$. The same inequalities hold for all $b'$ near $b$, so
$v(b')=b'\cdot y=v(b)+y\cdot(b'-b)$.

Now let $v$ be differentiable at the interior point $b$, and let $y$ be an optimal solution of the dual program. By (2) the function $b'\mapsto v(b)+y\cdot(b'-b)-v(b')$ has a minimum at $b$. So its gradient $y-\nabla v(b)$ is
$0$.
:::

Because of (3) the optimal dual variables are called *shadow prices*: if the dual program has only one optimal solution $y$ and $b_i$ is changed by a small number $t$, then the value changes by $ty_i$. If there are several optimal
solutions at an interior point $b$ of $B$, then $v$ is not differentiable at $b$, and it has different derivatives to the right and to the left in some direction.

:::{prf:example} A production problem
:label: ex-production-program

A workshop makes two products with the profits $5$ and $4$ per unit. It has $5$ units of a first resource and $8$ units of a second one. One unit of the first product needs one unit of the first resource and two of the second one, and one unit of the
second product needs one unit of each. At most $4$ units of the second product can be sold. So we maximise $5x_1+4x_2$ under

$$
x_1+x_2\le5,\qquad2x_1+x_2\le8,\qquad x_2\le4,\qquad x_1,x_2\ge0.
$$

The feasible set is a pentagon with the vertices $(0,0)$, $(4,0)$, $(3,2)$, $(1,4)$, and $(0,4)$, at which the profit is $0$, $20$, $23$, $21$, and $16$. By {prf:ref}`thm-optimal-solutions-of-linear-programs` the maximum is $23$. The optimal solutions form a face of the
pentagon, which is the convex hull of its vertices. So $(3,2)$ is the only optimal solution.

The dual program is to minimise $5y_1+8y_2+4y_3$ under $y_1+2y_2\ge5$, $y_1+y_2+y_3\ge4$, and $y\ge0$. By {prf:ref}`thm-complementary-slackness` an optimal $y$ satisfies both inequalities with equality, because $3>0$ and $2>0$, and $y_3=0$, because
$2<4$. So $y=(3,1,0)$ is the only optimal solution, and $5\cdot3+8\cdot1=23$. An additional unit of the first resource is worth $3$, an additional unit of the second one is worth $1$, and a larger demand for the second product is worth nothing.

These prices are valid only for small changes. If the workshop has $5+t$ units of the first resource, with $t\ge-5$, then the value is the minimum of $(5+t)y_1+8y_2+4y_3$ over the vertices $(5,0,0)$, $(3,1,0)$, $(0,4,0)$, and $(0,\frac52,\frac32)$ of the
dual polyhedron, that is,

$$
\min\{25+5t,\ 23+3t,\ 32,\ 26\}=
\begin{cases}
25+5t&(-5\le t\le-1),\\
23+3t&(-1\le t\le1),\\
26&(t\ge1).
\end{cases}
$$

So more than one additional unit of the first resource is of no use.
:::

:::{prf:example} The transport problem
:label: ex-transport-problem

Let $r,s\ge1$. A product is available at $r$ places in the amounts $p_1,\dots,p_r\ge0$ and is needed at $s$ places in the amounts $q_1,\dots,q_s\ge0$, where $\sum_ip_i=\sum_jq_j$. The transport of one unit from $i$ to $j$ costs $c_{ij}\in\mathbb{R}$. The
*transport problem* is to

$$
\text{minimise }\sum_{i,j}c_{ij}x_{ij}\quad\text{under}\quad\sum_jx_{ij}=p_i,\quad\sum_ix_{ij}=q_j,\quad x_{ij}\ge0
$$

for all $i$ and $j$.

1. Let $\tau=\sum_ip_i$. The program is feasible, with $x_{ij}=p_iq_j/\tau$ if $\tau>0$ and $x=0$ if $\tau=0$, and the feasible set is bounded. So there is an optimal solution. We regard the program as the problem to maximise $-\sum_{i,j}c_{ij}x_{ij}$ and
   replace the dual variables by their negatives. Then the dual program is to maximise
   $\sum_ip_iu_i+\sum_jq_jv_j$ under $u_i+v_j\le c_{ij}$ for all $i,j$. A feasible $x$ is optimal if and only if there are $u\in\mathbb{R}^r$ and $v\in\mathbb{R}^s$ with

   $$
   u_i+v_j\le c_{ij}\text{ for all }i,j,\qquad u_i+v_j=c_{ij}\text{ if }x_{ij}>0.
   $$
1. If all $p_i$ and $q_j$ are integers, then there is an optimal solution with integral $x_{ij}$. In fact, the matrix $A$ of the equations is the incidence matrix of the bipartite graph with an edge between each of the $r$ and each of the $s$ places, and so it is
   totally unimodular by {prf:ref}`thm-total-unimodularity-of-incidence-matrices`(3). Let $b=(p,q)$. The polyhedron $\{x\ge0:Ax=b\}$ is a face of $\{x\ge0:Ax\le b\}$, whose vertices are integral by {prf:ref}`thm-hoffman-kruskal-theorem`(4). A vertex of a face is a vertex of the
   polyhedron by {prf:ref}`prop-faces-of-a-polyhedron`(2). So an optimal vertex is integral.
1. For $r=s$ and $p_i=q_j=1$ the feasible points are the doubly stochastic matrices, and the vertices are the permutation matrices by {prf:ref}`thm-birkhoff-von-neumann`. So the minimum is the least of the numbers $\sum_ic_{i\sigma(i)}$ for the permutations
   $\sigma$ of $\{1,\dots,r\}$. This is the *assignment problem*. A permutation $\sigma$ is optimal if and only if there are $u$ and $v$ with $u_i+v_j\le c_{ij}$ for all $i,j$ and $u_i+v_{\sigma(i)}=c_{i\sigma(i)}$ for all $i$.

For example, let $r=s=2$, $p=(3,2)$, $q=(1,4)$, and let $c_{11}=1$, $c_{12}=4$, $c_{21}=2$, $c_{22}=3$. The feasible points are given by $x_{11}=t$, $x_{12}=3-t$, $x_{21}=1-t$, $x_{22}=1+t$ with $0\le t\le1$, and the cost is $17-2t$. The minimum is $15$, for $t=1$. It is
confirmed by $u=(4,3)$ and $v=(-3,0)$, since $u_1+v_1=1$, $u_1+v_2=4$, $u_2+v_1=0\le2$, $u_2+v_2=3$, and $3\cdot4+2\cdot3-3+4\cdot0=15$.
:::

% history

Schrijver describes the early history of linear programs and of the transport problem. In 1939
Kantorovich studied linear problems of the organisation of production. He used dual variables
under the name of resolving multipliers, showed that they can prove that a solution is optimal,
and pointed out what they say about changes of the data (pp. 12–14 of {cite}`Schrijver2005`). In a
paper of 1942 he characterised the optimal transports of masses by a potential, which corresponds
to the dual variables in {prf:ref}`ex-transport-problem` (pp. 16–17 of {cite}`Schrijver2005`).
Hitchcock described the transport problem in 1941. He showed that the minimum is attained at a
vertex, and he used the condition of complementary slackness (pp. 17–18 of {cite}`Schrijver2005`).
In 1947 Dantzig found the simplex method, an algorithm for general linear programs (p. 20 of
{cite}`Schrijver2005`).

Kjeldsen describes the origin of the duality theorem (pp. 344, 354–355 of {cite}`Kjeldsen2000`).
Dantzig met von Neumann in October 1947, and in a note of November 1947 von Neumann almost proved
that a linear program with an optimal solution has a system of dual variables with the same value.
He did not formulate the dual program there. Gale, Kuhn, and Tucker formulated it, proved the
duality theorem, and showed the relation with the theory of games, in a paper that was published
in 1951. Kuhn and Tucker applied their results on nonlinear programs to linear ones in the same
year (Section 5, p. 487 of {cite}`KuhnTucker1951`).

Von Stengel states the duality theorem with the proof from Farkas's lemma, compares it with the
minimax theorem for games with two players, and proves the existence of solutions with strict
complementarity {cite:p}`vonStengel2024`. In the lecture notes of Schrijver the duality theorem is
deduced from a form of Farkas's lemma (Theorem 2.6 of {cite}`Schrijver2017`). Kaibel mentions the
existence of optimal vertices as a consequence of the description of a polyhedron by its vertices
and its recession cone (p. 7 of {cite}`Kaibel2011`). Boyd and Vandenberghe treat linear programs
as a special case of convex programs, for which the dual program and the shadow prices can be
defined in a similar way (Chapter 5 of {cite}`BoydVandenberghe2004`).

% formalisation-note

Linear programs were not found in Mathlib at this commit. The library Tau Ceti (by the Tau Ceti contributors) has the duality theorem in
`TauCeti/Geometry/Convex/LinearProgramming/Duality.lean`, for the problem to minimise $c\cdot x$ under $Ax=b$ and $x\ge0$. Its dual program there is to maximise $b\cdot y$ under $A^{\mathsf T}y\le c$. This is the
third case after {prf:ref}`def-dual-linear-program`, with the opposite signs. Weak duality, the cases in which one program is not feasible, and complementary slackness are in the same file; the first two and the
equivalence for complementary slackness hold over ordered fields or more general ordered rings. Optimal vertices for bounded feasible sets are in
`TauCeti/Analysis/Convex/Polyhedron/LinearProgram.lean`, and the transport problem for probability vectors is in
`TauCeti/MeasureTheory/OptimalTransport/Finite/Duality.lean`. {prf:ref}`thm-strict-complementarity` and {prf:ref}`thm-shadow-prices` were not found in either library.
