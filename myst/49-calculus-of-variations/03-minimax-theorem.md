(sec-minimax)=
# The minimax theorem

The minimax theorem concerns a function of two variables that one player wants to make large and another player wants to make small. If the
function is concave in the variable of the first player and convex in that of the second, if it satisfies conditions of semicontinuity, and
if both variables run through compact convex sets, then it does not matter which of the players has to choose first. For example, two
players who write down the number $1$ or $2$, and of whom the first wins if the numbers are equal, can both secure a fair game on average,
if they choose the numbers at random with equal probabilities.

This page contains, as its main result, the minimax theorem, which gives a saddle point for functions on a product of two compact convex
sets, and in particular for bilinear functions in finite dimension ({prf:ref}`thm-minimax`). It is derived from a theorem of alternatives
for concave functions ({prf:ref}`thm-alternatives-concave-functions`), which is related to the theorems of alternatives for systems of
linear inequalities on [](#sec-linear-inequalities-and-farkas-lemma).

It also contains a minimax theorem in which only one of the two sets is compact ({prf:ref}`thm-minimax-one-compact-set`); the minimax
theorem for matrix games ({prf:ref}`cor-minimax-matrix-games`); and examples that show that the hypotheses are needed
({prf:ref}`ex-minimax-hypotheses`).

**Conventions.** The set of matrices with $m$ rows, $n$ columns, and entries in a field $K$ is $M_{m,n}(K)$, the matrix $A^{\mathsf T}$ is
the transpose of $A$, and $1_n$ is the unit matrix with $n$ rows. The elements of $K^n$ are columns, and $x_j$ is the coordinate of $x\in
K^n$ with the number $j$. For $x\in\mathbb{R}^n$ the inequality $x\geq0$ says that all coordinates of $x$ are nonnegative. A function $g$ on
a convex set is concave if $-g$ is convex. Results on lower semicontinuous functions are used for upper semicontinuous functions as well, by
passing to the opposite order on the set of values.

(sec-alternative-for-concave-functions)=
## An alternative for concave functions

In the theorems of alternatives for linear inequalities, exactly one of two systems has a solution. The following theorem replaces linear
forms by concave functions on a convex set. Its proof uses the separation of convex sets by hyperplanes in $\mathbb{R}^n$, where $n$ is the
number of the functions, and it needs neither a topology on $X$ nor a condition of continuity.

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
there is a real solution. By {prf:ref}`prop-linear-inequalities-field-extension` there is a solution in $K^{m+n+1}$, and its last coordinate
is the value $v$, because the value is uniquely determined.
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
function is at least, or at most, a given number (Theorem 3.4, p. 174 of {cite}`Sion1958`). It is {prf:ref}`thm-sion-minimax`.

% formalisation-note

Mathlib proves Sion's form of the minimax theorem in `Mathlib/Topology/Sion.lean`. Saddle points are defined in
`Mathlib/Order/SaddlePoint.lean`. The alternative for concave functions ({prf:ref}`thm-alternatives-concave-functions`), the minimax theorem
without semicontinuity in the second variable ({prf:ref}`thm-minimax-one-compact-set`), and the examples are not in this code. The value of
matrix games is not stated there as in {prf:ref}`cor-minimax-matrix-games`; Tau Ceti applies Sion's theorem to finite statistical games in
`TauCeti/Statistics/Decision/FiniteGame.lean`.
