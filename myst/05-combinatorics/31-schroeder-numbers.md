(sec-schroeder-numbers)=
# Schröder numbers

The small Schröder numbers $1,1,3,11,45,197,\dots$ count the ways to put brackets in a row of letters when a pair of brackets may contain
more than two parts. The large Schröder numbers $1,2,6,22,90,394,\dots$ count certain lattice paths. Apart from the first one they are
twice the small numbers.

This page contains the following statements.

* {prf:ref}`def-large-schroeder-number`: the large Schröder numbers.
* {prf:ref}`prop-large-schroeder-even`: all of them except the first one are even.
* {prf:ref}`def-small-schroeder-number`: the small Schröder numbers.
* {prf:ref}`prop-small-schroeder-recurrence`: a recurrence for the small Schröder numbers.
* {prf:ref}`thm-schroeder-functional-equation`: an equation for the generating function of the large numbers.
* {prf:ref}`thm-schroeder-generating-functions`: formulas for both generating functions.
* {prf:ref}`def-bracketing`: bracketings.
* {prf:ref}`thm-schroeder-bracketings`: the number of bracketings.
* {prf:ref}`thm-schroeder-paths`: the number of lattice paths.

:::{prf:definition} Large Schröder numbers
:label: def-large-schroeder-number

The *large Schröder numbers* $L_n$ for integers $n\geq0$ are defined by $L_0=1$ and by the recurrence

$$
L_{n+1}=L_n+\sum_{i=0}^nL_i\,L_{n-i}.
$$
:::

:::{prf:proposition} Parity
:label: prop-large-schroeder-even

For every integer $n\geq1$ the number $L_n$ is even.
:::

:::{prf:proof}
We use induction on $n$. We have $L_1=2$. Let $n\geq1$, and suppose that $L_1,\dots,L_n$ are even. For $0\leq i\leq n$ at least one of the
numbers $i$ and $n-i$ is positive, so $L_iL_{n-i}$ is even. Hence $L_{n+1}$ is even.
:::

:::{prf:definition} Small Schröder numbers
:label: def-small-schroeder-number

The *small Schröder numbers* $s_n$ for integers $n\geq1$ are defined by $s_1=1$ and by $s_{n+1}=\frac12L_n$ for $n\geq1$.
:::

By {prf:ref}`prop-large-schroeder-even` the numbers $s_n$ are integers. The first of them are

$$
s_1=1,\quad s_2=1,\quad s_3=3,\quad s_4=11,\quad s_5=45,\quad s_6=197,\quad s_7=903.
$$

:::{prf:proposition} Recurrence for the small Schröder numbers
:label: prop-small-schroeder-recurrence

For every integer $n\geq2$ we have

$$
s_{n+1}=3s_n+2\sum_{i=1}^{n-2}s_{i+1}\,s_{n-i}.
$$
:::

:::{prf:proof}
By the definition $2s_{n+1}=L_n=L_{n-1}+\sum_{i=0}^{n-1}L_iL_{n-1-i}$. Since $n\geq2$, the summands for $i=0$ and $i=n-1$ are different,
and both are equal to $L_{n-1}$. So

$$
2s_{n+1}=3L_{n-1}+\sum_{i=1}^{n-2}L_i\,L_{n-1-i}=6s_n+4\sum_{i=1}^{n-2}s_{i+1}\,s_{n-i}.
$$

We divide by $2$.
:::

:::{prf:theorem} Equation for the generating function
:label: thm-schroeder-functional-equation

The formal power series $L(x)=\sum_{n=0}^\infty L_nx^n$ satisfies

$$
L(x)=1+x\,L(x)+x\,L(x)^2.
$$
:::

:::{prf:proof}
The constant terms of both sides are $1$. The coefficient of $x^{n+1}$ is $L_{n+1}$ on the left-hand side and $L_n+\sum_{i=0}^nL_iL_{n-i}$
on the right-hand side.
:::

:::{prf:theorem} Generating functions
:label: thm-schroeder-generating-functions

Let $L(x)=\sum_{n=0}^\infty L_nx^n$ and $S(x)=\sum_{n=1}^\infty s_nx^n$.

1. As formal power series, $S(x)=\frac12x\,(1+L(x))$ and $S(x)=x+\dfrac{S(x)^2}{1-S(x)}$.
1. There is a number $\varepsilon>0$ such that for all real numbers $x$ with $0<|x|<\varepsilon$ both series converge and

   $$
   L(x)=\frac{1-x-\sqrt{1-6x+x^2}}{2x}\qquad\text{and}\qquad S(x)=\frac{1+x-\sqrt{1-6x+x^2}}4.
   $$
:::

:::{prf:proof}
(1) The first equation holds, since $s_1=1=\frac12(1+L_0)$ and $s_{n+1}=\frac12L_n$ for $n\geq1$. It gives $x\,L(x)=2S(x)-x$. We multiply
the equation of {prf:ref}`thm-schroeder-functional-equation` by $x$ and insert this:

$$
2S(x)-x=x+x\,(2S(x)-x)+(2S(x)-x)^2.
$$

This is equivalent to $2S(x)^2-(1+x)\,S(x)+x=0$, and hence to $(S(x)-x)(1-S(x))=S(x)^2$. The series $1-S(x)$ has the constant term $1$, so
it is invertible, and the second equation follows.

(2) The function $R(x)=\frac14\bigl(1+x-\sqrt{1-6x+x^2}\bigr)$ is given by a convergent power series near $0$, because $1-6x+x^2$ is
positive there. Its value at $0$ is $0$, and it satisfies $2R(x)^2-(1+x)R(x)+x=0$. A power series with constant term $0$ that satisfies
this equation is unique, because the equation expresses its coefficients one after the other: the coefficient of $x^n$ in the series is
the coefficient of $x^n$ in $x-x\,R(x)+2R(x)^2$, and this depends only on the coefficients of smaller powers. So $S(x)=R(x)$. The formula
for $L(x)$ follows from $x\,L(x)=2S(x)-x$.
:::

:::{prf:definition} Bracketing
:label: def-bracketing

For every integer $n\geq1$ the *bracketings* of $n$ letters are defined as follows. There is one bracketing of one letter, the letter
itself. For $n\geq2$ a bracketing of $n$ letters is a sequence $(w_1,\dots,w_k)$ with $k\geq2$ such that $w_i$ is a bracketing of $n_i$
letters for each $i$, where $n_1+\dots+n_k=n$.
:::

The three bracketings of three letters are $(x,x,x)$, $((x,x),x)$, and $(x,(x,x))$. If only sequences of two terms are allowed, then the
number of bracketings of $n+1$ letters is the Catalan number $C_n$ of the page about [Catalan numbers](#sec-catalan-numbers), because such a bracketing is given
by a pair of smaller ones.

:::{prf:theorem} Number of bracketings
:label: thm-schroeder-bracketings

For every integer $n\geq1$ there are exactly $s_n$ bracketings of $n$ letters.
:::

:::{prf:proof}
Let $t_n$ be the number of bracketings of $n$ letters, and let $T(x)=\sum_{n=1}^\infty t_nx^n$. The coefficient of $x^n$ in $T(x)^k$ is
the number of sequences $(w_1,\dots,w_k)$ of bracketings with $n$ letters in total. So the definition says that

$$
T(x)=x+\sum_{k=2}^\infty T(x)^k.
$$

A power series with constant term $0$ that satisfies this equation is unique, because the coefficient of $x^n$ on the right-hand side
depends only on the coefficients of smaller powers. By {prf:ref}`thm-schroeder-generating-functions` (1) the series $S(x)$ satisfies
the equation, since $\sum_{k=2}^\infty S(x)^k=\frac{S(x)^2}{1-S(x)}$. So $T(x)=S(x)$.
:::

:::{prf:theorem} Lattice paths
:label: thm-schroeder-paths

For every integer $n\geq0$ the number $L_n$ is the number of paths from $(0,0)$ to $(2n,0)$ with steps $(1,1)$, $(1,-1)$, and $(2,0)$ that
never go below the horizontal axis.
:::

:::{prf:proof}
Let $P_n$ be the number of these paths. Then $P_0=1$. We consider the paths from $(0,0)$ to $(2n+2,0)$. The paths that begin with the step
$(2,0)$ correspond to the paths from $(0,0)$ to $(2n,0)$, so there are $P_n$ of them. Every other path begins with the step $(1,1)$. The
step with which it returns to the axis for the first time is a step $(1,-1)$. Between these two steps lies a path that does not go below
the height $1$. Its horizontal length is even, say $2i$, because it begins and ends at the same height. After the return there is a path
of length $2(n-i)$ that starts and ends on the axis. Both parts can be chosen freely, so there are $\sum_{i=0}^nP_iP_{n-i}$ paths of this
kind. Hence the numbers $P_n$ satisfy the recurrence of the numbers $L_n$.
:::

% history

In 1870 Ernst Schröder published the paper Vier combinatorische Probleme, which means four combinatorial problems. He came to these
problems when he wrote an elementary textbook and asked in how many ways a sum of $n$ terms can be written with brackets. In the first
problem each pair of brackets contains two parts, and the answers are the Catalan numbers. In the second problem there may be more parts.
Schröder derived the equation of {prf:ref}`thm-schroeder-generating-functions` (1), solved it, and listed the values up to $103049$ for
ten letters. The other two problems are about sets instead of rows of letters (pp. 361–366 of {cite}`Schroeder1870`);
(Section 2 of {cite}`Stanley1997`).

The number $103049$ is much older. Plutarch reports a statement of Hipparchus, who lived in the second century BC, about the number of
compound propositions that can be formed from ten simple propositions. This number is $103049$, and for a long time nobody could explain
it. In January 1994 David Hough, a graduate student, noticed that it is the tenth Schröder number (Section 3 of {cite}`Stanley1997`);
(Section I.5.1 of {cite}`FlajoletSedgewick2009`).

% formalisation-note

The large and the small Schröder numbers and their recurrences are formalised in Mathlib by Weijie Jiang, in the file
`Schroder.lean` of the folder `Mathlib/Combinatorics/Enumerative`. The equation for the generating function is in the file
`Schroder.lean` of the folder `Mathlib/RingTheory/PowerSeries`. The theorems on bracketings and on lattice paths are not
treated there.
