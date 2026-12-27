(sec-primitive-recursive)=
# Primitive recursive functions

The primitive recursive functions are the functions of natural numbers obtained from
zero, the successor function, and the projections by composition and by recursion on
one variable. They are total, they contain the usual functions of elementary
arithmetic, and they are the functions computed by programs whose loops are repeated
a number of times that is known before the loop starts. This page defines them
({prf:ref}`def-primitive-recursive`) and proves their closure properties: the
arithmetical functions, definition by cases, bounded quantifiers, and bounded search
({prf:ref}`prop-primitive-recursive-closure`). A pairing function
({prf:ref}`def-pairing-function` and
{prf:ref}`prop-pairing-function-basic`) reduces functions of several variables
to functions of one variable ({prf:ref}`prop-primitive-recursive-unary`). The
theory extends to countable sets whose elements are coded by natural numbers
({prf:ref}`prop-primitive-recursive-encoded`), in particular to products,
disjoint unions, and finite sequences ({prf:ref}`def-standard-codings` and
{prf:ref}`prop-standard-codings-products`
and {prf:ref}`prop-finite-sequences-primitive-recursive`). With finite sequences one
obtains stronger forms of recursion, in which a value may depend on all earlier values
({prf:ref}`prop-course-of-values-recursion`
and {prf:ref}`prop-recursion-along-measure`). The Ackermann function
({prf:ref}`def-ackermann-function` and
{prf:ref}`prop-ackermann-function-basic`) grows faster than every primitive
recursive function ({prf:ref}`thm-ackermann-domination`), so it is not primitive
recursive ({prf:ref}`thm-ackermann-not-primitive-recursive`). Finally, the function
$\beta$ of Gödel codes finite sequences with addition, multiplication, and division
with remainder only ({prf:ref}`def-goedel-beta-function` and
{prf:ref}`thm-goedel-beta`).

On this page $\mathbb{N}=\{0,1,2,\dots\}$, and $\bar x$ stands for a tuple
$(x_1,\dots,x_n)$, with $n\geq0$. For $n\in\mathbb{N}$ a function
$f\colon\mathbb{N}^n\to\mathbb{N}$ is a function of $n$ variables; a function of $0$
variables is a constant. A relation of $n$ variables on $\mathbb{N}$ is a subset
$R\subseteq\mathbb{N}^n$, and $R(\bar x)$ means $\bar x\in R$. Its
*characteristic function* $\chi_R\colon\mathbb{N}^n\to\mathbb{N}$ is $1$ on $R$
and $0$ outside $R$. For $x,y\in\mathbb{N}$, $x\mathbin{\dot-}y$ is $x-y$ if $x\geq y$
and $0$ otherwise. The integer part of a real number $r\geq0$ is $\lfloor r\rfloor$.
For a set $X$, $X^{<\mathbb{N}}$ is the set of finite sequences
$s=(s(0),\dots,s(k-1))$ of elements of $X$; the *length* of $s$ is $|s|=k\geq0$,
the empty sequence is $()$, and $s^\frown t$ is $s$ followed by $t$. A set is
*countable* if it is finite or countably infinite.

(sec-primitive-recursive-closure)=
## Pairing, definition, and closure properties

:::{prf:definition} Pairing function
:label: def-pairing-function

The *pairing function* is the function
$\langle\cdot,\cdot\rangle\colon\mathbb{N}^2\to\mathbb{N}$ given by
$$
\langle m,n\rangle=
\begin{cases}
n^2+m & \text{if } m<n,\\
m^2+m+n & \text{if } n\leq m.
\end{cases}
$$
The *components* of $z\in\mathbb{N}$ are the numbers $(z)_0$ and $(z)_1$ defined
as follows, with $s=\lfloor\sqrt z\rfloor$ and $r=z-s^2$:
$$
((z)_0,(z)_1)=
\begin{cases}
(r,s) & \text{if } r<s,\\
(s,r-s) & \text{if } s\leq r.
\end{cases}
$$
For $n\geq1$ the *code* $\langle x_1,\dots,x_n\rangle$ of a tuple
$(x_1,\dots,x_n)\in\mathbb{N}^n$ is defined by $\langle x_1\rangle=x_1$ and $\langle
x_1,\dots,x_n\rangle=\langle x_1,\langle x_2,\dots,x_n\rangle\rangle$ for $n\geq2$.
The code of the empty tuple is $\langle\rangle=0$.
:::

The pairing function lists the pairs $(m,n)$ by increasing values of $\max(m,n)$. The Cantor
pairing function, which lists them by increasing values of $m+n$, is another common choice; the
choice does not matter for the theory.

:::{prf:proposition}
:label: prop-pairing-function-basic

Let $\langle\cdot,\cdot\rangle$ be the pairing function and let $(z)_0,(z)_1$ be the
components of $z\in\mathbb{N}$.

1. For all $m,n,z\in\mathbb{N}$, $(\langle m,n\rangle)_0=m$,
   $(\langle m,n\rangle)_1=n$, and $\langle(z)_0,(z)_1\rangle=z$. Hence the pairing
   function is a bijection from $\mathbb{N}^2$ to $\mathbb{N}$.
1. The pairing function is strictly increasing in each of its two arguments.
1. For all $m,n\in\mathbb{N}$, with $s=\max(m,n)$,
   $$
   s^2+\min(m,n)\leq\langle m,n\rangle<(s+1)^2
   \quad\text{and}\quad
   m+n\leq\langle m,n\rangle .
   $$
1. For every $z\in\mathbb{N}$, $(z)_0+(z)_1\leq z$, and if $z\geq1$, then
   $(z)_0<z$. Also $(0)_0=(0)_1=0$.
:::

:::{prf:proof}
For $s\in\mathbb{N}$ let $Q_s$ be the set of pairs $(m,n)$ with $\max(m,n)=s$. It
consists of the pairs $(0,s),\dots,(s-1,s)$, which the pairing function maps to
$s^2,\dots,s^2+s-1$, and of the pairs $(s,0),\dots,(s,s)$, which it maps to
$s^2+s,\dots,s^2+2s$. So it maps $Q_s$ bijectively onto the interval
$I_s=\{z:s^2\leq z<(s+1)^2\}$.

(1) The sets $Q_s$ partition $\mathbb{N}^2$ and the intervals $I_s$ partition
$\mathbb{N}$, so the pairing function is a bijection. If $z\in I_s$, then
$s=\lfloor\sqrt z\rfloor$, and with $r=z-s^2$ the pair mapped to $z$ is $(r,s)$ if
$r<s$ and $(s,r-s)$ if $r\geq s$, by the description of the map on $Q_s$. This is the
pair $((z)_0,(z)_1)$, so $z\mapsto((z)_0,(z)_1)$ is the inverse of the pairing
function.

(2) Let $m,n\in\mathbb{N}$. If $\max(m,n+1)=\max(m,n)$, then $n+1\leq m$, and
$\langle m,n+1\rangle=\langle m,n\rangle+1$. If $\max(m+1,n)=\max(m,n)$, then
$m+1\leq n$. In this case $\langle m+1,n\rangle=n^2+m+1=\langle m,n\rangle+1$ if
$m+1<n$, and $\langle m+1,n\rangle=n^2+2n>n^2+m=\langle m,n\rangle$ if $m+1=n$. In the
remaining cases the maximum increases from some $s$ to $s+1$, and the value of the
pairing function passes from the interval $I_s$ to the interval $I_{s+1}$, so it
increases.

(3) The bounds $s^2\leq\langle m,n\rangle<(s+1)^2$ say that
$\langle m,n\rangle\in I_s$. If $m<n$, then $\langle m,n\rangle=s^2+m=s^2+\min(m,n)$.
If $n\leq m$, then $\langle m,n\rangle=s^2+m+n\geq s^2+\min(m,n)$. As $n^2\geq n$ and
$m^2\geq0$, in both cases $\langle m,n\rangle\geq m+n$.

(4) Apply (3) with $m=(z)_0$ and $n=(z)_1$, so that $z=\langle m,n\rangle$ by (1).
This gives $m+n\leq z$. If $m<n$, then $z=n^2+m>m$. If $n\leq m$, then $z=m^2+m+n>m$
unless $m=n=0$, that is, unless $z=0$. Finally $\langle0,0\rangle=0$.
:::

:::{prf:definition} Primitive recursive function
:label: def-primitive-recursive

The class of *primitive recursive functions* is the smallest class $\mathcal{C}$
of functions $\mathbb{N}^n\to\mathbb{N}$, $n\in\mathbb{N}$, with the following
properties.

1. $\mathcal{C}$ contains the function of $0$ variables with value $0$, the
   successor function $x\mapsto x+1$, and the projections $(x_1,\dots,x_n)\mapsto x_i$,
   for $1\leq i\leq n$.
1. *Composition*: if $g\colon\mathbb{N}^m\to\mathbb{N}$ and
   $h_1,\dots,h_m\colon\mathbb{N}^n\to\mathbb{N}$ are in $\mathcal{C}$, $m,n\geq0$,
   then so is the function $\bar x\mapsto g(h_1(\bar x),\dots,h_m(\bar x))$ of $n$
   variables.
1. *Primitive recursion*: if $g\colon\mathbb{N}^n\to\mathbb{N}$ and
   $h\colon\mathbb{N}^{n+2}\to\mathbb{N}$ are in $\mathcal{C}$, $n\geq0$, then so is
   the function $f\colon\mathbb{N}^{n+1}\to\mathbb{N}$ with
   $$
   f(0,\bar x)=g(\bar x),\qquad f(y+1,\bar x)=h(y,f(y,\bar x),\bar x).
   $$

A relation $R\subseteq\mathbb{N}^n$ is *primitive recursive* if its
characteristic function $\chi_R$ is.

An *encoded set* is a set $X$ together with an injective function
$X\to\mathbb{N}$, its *coding*, written $x\mapsto\ulcorner x\urcorner$, whose
image $\ulcorner X\urcorner=\{\ulcorner x\urcorner:x\in X\}$ is a primitive recursive
subset of $\mathbb{N}$. The number $\ulcorner x\urcorner$ is the *code* of $x$.
The set $\mathbb{N}$ is encoded by $\ulcorner n\urcorner=n$. Let $X_1,\dots,X_n$ and
$Y$ be encoded sets. A function $f\colon X_1\times\dots\times X_n\to Y$ is
*primitive recursive* if there is a primitive recursive function
$F\colon\mathbb{N}^n\to\mathbb{N}$ with
$$
F(\ulcorner x_1\urcorner,\dots,\ulcorner x_n\urcorner)=
\ulcorner f(x_1,\dots,x_n)\urcorner
\quad\text{for all } x_1\in X_1,\dots,x_n\in X_n .
$$
A relation $R\subseteq X_1\times\dots\times X_n$ is *primitive recursive* if
there is a primitive recursive relation $R'\subseteq\mathbb{N}^n$ such that
$(x_1,\dots,x_n)\in R$ if and only if $(\ulcorner x_1\urcorner,\dots,\ulcorner
x_n\urcorner)\in R'$, for all $x_1\in X_1,\dots,x_n\in X_n$. If every $X_i$ and $Y$
are $\mathbb{N}$ with the coding $\ulcorner n\urcorner=n$, these notions are the ones
defined first.
:::

An encoded set is countable. Elsewhere the functions have at least one
variable and the recursion is on the last variable; by
{prf:ref}`prop-primitive-recursive-closure`(1) this gives the same functions of
one or more variables.

:::{prf:proposition} Closure properties
:label: prop-primitive-recursive-closure

In the following statements $\bar x$ ranges over $\mathbb{N}^n$, with $n\geq0$.

1. The constant functions are primitive recursive. If $f$ is primitive recursive,
   then so is every function obtained from $f$ by permuting or identifying variables,
   by adding variables on which the value does not depend, or by replacing variables by
   constants or by values of primitive recursive functions. If
   $g\colon\mathbb{N}^n\to\mathbb{N}$ and $h\colon\mathbb{N}^{n+2}\to\mathbb{N}$ are
   primitive recursive, then so is the function $f$ with $f(\bar x,0)=g(\bar x)$ and
   $f(\bar x,y+1)=h(\bar x,y,f(\bar x,y))$.
1. The functions $x+y$, $xy$, $x^y$ (with $x^0=1$), $x\mathbin{\dot-}1$,
   $x\mathbin{\dot-}y$, $\min(x,y)$, and $\max(x,y)$ are primitive recursive.
1. The relations $x=y$, $x<y$, and $x\leq y$ are primitive recursive. If
   $R,S\subseteq\mathbb{N}^n$ are primitive recursive, so are
   $\mathbb{N}^n\setminus R$, $R\cap S$, and $R\cup S$. If $R\subseteq\mathbb{N}^m$ and
   $h_1,\dots,h_m\colon\mathbb{N}^n\to\mathbb{N}$ are primitive recursive, so is
   $\{\bar x:(h_1(\bar x),\dots,h_m(\bar x))\in R\}$. Every finite subset of
   $\mathbb{N}^n$ is primitive recursive.
1. If $g,h\colon\mathbb{N}^n\to\mathbb{N}$ and $R\subseteq\mathbb{N}^n$ are
   primitive recursive, so is the function with value $g(\bar x)$ if $\bar x\in R$ and
   $h(\bar x)$ if $\bar x\notin R$.
1. If $f\colon\mathbb{N}^{n+1}\to\mathbb{N}$ is primitive recursive, so is the
   function $(y,\bar x)\mapsto\sum_{i<y}f(i,\bar x)$.
1. If $R\subseteq\mathbb{N}^{n+1}$ is primitive recursive, so are the relation that
   holds of $(y,\bar x)$ if and only if $R(i,\bar x)$ for some $i<y$, and the relation
   that holds of $(y,\bar x)$ if and only if $R(i,\bar x)$ for all $i<y$.
1. If $R\subseteq\mathbb{N}^{n+1}$ is primitive recursive, so are the function that
   maps $(y,\bar x)$ to the least $i<y$ with $R(i,\bar x)$, and to $y$ if there is
   none, and the function that maps $(y,\bar x)$ to the greatest $i\leq y$ with
   $R(i,\bar x)$, and to $0$ if there is none.
1. Let $f\colon\mathbb{N}^n\to\mathbb{N}$. If the graph
   $\{(y,\bar x):f(\bar x)=y\}$ is primitive recursive, and if
   $f(\bar x)\leq g(\bar x)$ for all $\bar x$, for some primitive recursive function
   $g$, then $f$ is primitive recursive.
1. The functions $\lfloor x/y\rfloor$ (with value $0$ if $y=0$),
   $x\mathbin{\dot-}y\lfloor x/y\rfloor$ (the remainder of $x$ divided by $y$ if
   $y\geq1$), $\lfloor\sqrt x\rfloor$, $\langle x,y\rangle$, $(x)_0$, and $(x)_1$ are
   primitive recursive.
:::

:::{prf:proof}
(1) The function of $0$ variables with value $0$ is primitive recursive, and composing
it $c$ times with the successor function gives the function of $0$ variables with
value $c$. The constant function of $n$ variables with value $c$ is the composite of
this function with the empty list of functions of $n$ variables. Every function
described in the second sentence has the form
$\bar x\mapsto f(h_1(\bar x),\dots,h_m(\bar x))$, where each $h_j$ is a projection, a
constant function, or another primitive recursive function. For the last sentence, let
$f'(0,\bar x)=g(\bar x)$ and $f'(y+1,\bar x)=h'(y,f'(y,\bar x),\bar x)$, where
$h'(y,z,\bar x)=h(\bar x,y,z)$. The function $f'$ is primitive recursive, and
$f(\bar x,y)=f'(y,\bar x)$.

(2) The following equations define the first five functions by primitive recursion
from functions that are primitive recursive by (1) and by the preceding lines:
$$
\begin{aligned}
&x+0=x, && x+(y+1)=(x+y)+1,\\
&x\cdot0=0, && x(y+1)=xy+x,\\
&x^0=1, && x^{y+1}=x^y\cdot x,\\
&0\mathbin{\dot-}1=0, && (x+1)\mathbin{\dot-}1=x,\\
&x\mathbin{\dot-}0=x, && x\mathbin{\dot-}(y+1)=(x\mathbin{\dot-}y)\mathbin{\dot-}1 .
\end{aligned}
$$
The other two are $\min(x,y)=x\mathbin{\dot-}(x\mathbin{\dot-}y)$ and
$\max(x,y)=x+(y\mathbin{\dot-}x)$.

(3) The characteristic function of $x\leq y$ is $1\mathbin{\dot-}(x\mathbin{\dot-}y)$.
That of $\mathbb{N}^n\setminus R$ is $1\mathbin{\dot-}\chi_R$, that of $R\cap S$ is
$\chi_R\chi_S$, and $R\cup S$ is the complement of the intersection of the
complements. The characteristic function of
$\{\bar x:(h_1(\bar x),\dots,h_m(\bar x))\in R\}$ is
$\bar x\mapsto\chi_R(h_1(\bar x),\dots,h_m(\bar x))$. The relation $x<y$ is
$x+1\leq y$, and $x=y$ holds if and only if $x\leq y$ and $y\leq x$. For
$(a_1,\dots,a_n)\in\mathbb{N}^n$ the set $\{(a_1,\dots,a_n)\}$ is the intersection of
$\mathbb{N}^n$, whose characteristic function is constant, with the relations
$x_i=a_i$, $1\leq i\leq n$. A finite set is a finite union of such sets, or it is
empty, and then its characteristic function is constant.

(4) The function is $g(\bar x)\chi_R(\bar x)+h(\bar x)(1\mathbin{\dot-}\chi_R(\bar
x))$.

(5) The function $s(y,\bar x)=\sum_{i<y}f(i,\bar x)$ satisfies $s(0,\bar x)=0$ and
$s(y+1,\bar x)=s(y,\bar x)+f(y,\bar x)$.

(6) There is an $i<y$ with $R(i,\bar x)$ if and only if
$0<\sum_{i<y}\chi_R(i,\bar x)$, so the first relation is primitive recursive by (3)
and (5). The second one is the complement of the first one for the relation
$\mathbb{N}^{n+1}\setminus R$.

(7) Let $T(j,\bar x)$ be the relation that $R(i,\bar x)$ holds for no $i\leq j$; it is
primitive recursive by (3) and (6). If some $i<y$ satisfies $R(i,\bar x)$ and $i_0$ is
the least one, then the $j<y$ with $T(j,\bar x)$ are $0,\dots,i_0-1$. If there is
none, they are $0,\dots,y-1$. So the first function is $\sum_{j<y}\chi_T(j,\bar x)$,
and (5) applies. For the second function, let $j_0$ be the least $j<y+1$ with
$R(y\mathbin{\dot-}j,\bar x)$, and $j_0=y+1$ if there is none. This is a primitive
recursive function of $(y,\bar x)$, by the first part. If some $i\leq y$ satisfies
$R(i,\bar x)$, then $y-j_0$ is the greatest one, and otherwise
$y\mathbin{\dot-}j_0=0$. So the second function is $y\mathbin{\dot-}j_0$.

(8) The value $f(\bar x)$ is the least $y<g(\bar x)+1$ with $f(\bar x)=y$, so (7)
applies.

(9) If $y\geq1$, then $\lfloor x/y\rfloor$ is the greatest $q$ with $yq\leq x$, and
every such $q$ satisfies $q\leq x$. So $\lfloor x/y\rfloor$ is primitive recursive by
(3), (4), and (7), and the second function by (1) and (2). Likewise
$\lfloor\sqrt x\rfloor$ is the greatest $s\leq x$ with $s^2\leq x$. The pairing
function and the components are defined by cases from functions and relations that are
primitive recursive by the preceding items, so (4) applies.
:::

:::{prf:proposition} Functions of one variable
:label: prop-primitive-recursive-unary

Let $\mathcal{U}$ be the smallest class of functions $\mathbb{N}\to\mathbb{N}$ that
contains the constant function $0$, the successor function, and the functions
$z\mapsto(z)_0$ and $z\mapsto(z)_1$, and that contains, with two functions $f$ and
$g$, the functions $k$ defined by each of the following formulas, for all
$z,x,y\in\mathbb{N}$:
$$
\begin{aligned}
&k(z)=f(g(z));\\
&k(z)=\langle f(z),g(z)\rangle;\\
&k(\langle x,0\rangle)=f(x)\ \text{ and }\
k(\langle x,y+1\rangle)=g(\langle x,\langle y,k(\langle x,y\rangle)\rangle\rangle).
\end{aligned}
$$

1. A function $\mathbb{N}\to\mathbb{N}$ is primitive recursive if and only if it
   belongs to $\mathcal{U}$.
1. Let $n\geq1$. A function $f\colon\mathbb{N}^n\to\mathbb{N}$ is primitive
   recursive if and only if the function $u\colon\mathbb{N}\to\mathbb{N}$ with
   $u(\langle x_1,\dots,x_n\rangle)=f(x_1,\dots,x_n)$ for all
   $x_1,\dots,x_n\in\mathbb{N}$ is primitive recursive.
:::

:::{prf:proof}
The pairing function is a bijection $\mathbb{N}^2\to\mathbb{N}$
({prf:ref}`prop-pairing-function-basic`(1)), so the last formula defines a
function $k$ on $\mathbb{N}$. By induction on $n\geq1$, the map
$(x_1,\dots,x_n)\mapsto\langle x_1,\dots,x_n\rangle$ is a bijection
$\mathbb{N}^n\to\mathbb{N}$, so the function $u$ in (2) exists and is unique.

Every function in $\mathcal{U}$ is primitive recursive. Indeed, the functions $0$,
$z+1$, $(z)_0$, and $(z)_1$ are primitive recursive, and so are $f(g(z))$ and
$\langle f(z),g(z)\rangle$ if $f$ and $g$ are, by
{prf:ref}`prop-primitive-recursive-closure`(1),(9). If $k$ is defined from $f$
and $g$ by the last formula, let $k'(0,x)=f(x)$ and
$k'(y+1,x)=g(\langle x,\langle y,k'(y,x)\rangle\rangle)$. Then $k'$ is primitive
recursive, and $k(z)=k'((z)_1,(z)_0)$.

*Claim.* For every primitive recursive $f\colon\mathbb{N}^n\to\mathbb{N}$,
$n\geq0$, there is a $u\in\mathcal{U}$ with $u(\langle\bar x\rangle)=f(\bar x)$ for
all $\bar x\in\mathbb{N}^n$.

The class of functions $f$ with this property is shown to contain the initial
functions and to be closed under composition and primitive recursion. The identity
function belongs to $\mathcal{U}$, as $z=\langle(z)_0,(z)_1\rangle$. For the constant
$0$ take the constant function $0$, and for the successor function take the successor
function. For a projection $(x_1,\dots,x_n)\mapsto x_i$ and
$z=\langle x_1,\dots,x_n\rangle$, the number $x_i$ is obtained from $z$ by applying
$i-1$ times the function $w\mapsto(w)_1$, followed by $w\mapsto(w)_0$ if $i<n$.

Let $f(\bar x)=g(h_1(\bar x),\dots,h_m(\bar x))$, and let $u_g$ and $v_1,\dots,v_m$ be
functions in $\mathcal{U}$ for $g$ and $h_1,\dots,h_m$. The function
$v(z)=\langle v_1(z),\dots,v_m(z)\rangle$ belongs to $\mathcal{U}$; if $m=0$ it is the
constant function $0$. The function $u(z)=u_g(v(z))$ is as required.

Let $f(0,\bar x)=g(\bar x)$ and $f(y+1,\bar x)=h(y,f(y,\bar x),\bar x)$ with
$\bar x\in\mathbb{N}^n$, and let $u_g$ and $u_h$ be functions in $\mathcal{U}$ for $g$
and $h$. Let $w(v)=u_h(\langle((v)_1)_0,\langle((v)_1)_1,(v)_0\rangle\rangle)$ if
$n\geq1$, and $w(v)=u_h((v)_1)$ if $n=0$. Then $w\in\mathcal{U}$, and
$$
w(\langle\langle\bar x\rangle,\langle y,r\rangle\rangle)=h(y,r,\bar x)
\quad\text{for all } y,r\in\mathbb{N},\ \bar x\in\mathbb{N}^n .
$$
Let $k\in\mathcal{U}$ be defined by the last formula from the functions $u_g$ and $w$,
in place of $f$ and $g$. By induction on $y$,
$k(\langle\langle\bar x\rangle,y\rangle)= f(y,\bar x)$. Hence
$u(z)=k(\langle(z)_1,(z)_0\rangle)$ is as required if $n\geq1$, since then $\langle
y,\bar x\rangle=\langle y,\langle\bar x\rangle\rangle$. If $n=0$, then
$\langle y\rangle=y$, and $u(z)=k(\langle0,z\rangle)$ is as required. This proves the
claim.

For $n=1$ we have $\langle x\rangle=x$, so the claim and the second paragraph give
(1). In (2), if $f$ is primitive recursive, then $u$ belongs to $\mathcal{U}$ by the
claim, so it is primitive recursive. Conversely, if $u$ is primitive recursive, then
so is $f(\bar x)=u(\langle x_1,\dots,x_n\rangle)$, because
$\langle x_1,\dots,x_n\rangle$ is a primitive recursive function of $\bar x$ by
{prf:ref}`prop-primitive-recursive-closure`(9).
:::

The class $\mathcal{U}$ is the form in which the definitions of primitive recursive
functions are easiest to code by numbers: compare
{prf:ref}`def-recursive-index`. There is a related description, with iteration in place
of primitive recursion.

(sec-encoded-sets)=
## Encoded sets and standard codings

:::{prf:proposition} Encoded sets
:label: prop-primitive-recursive-encoded

Let $X,Y,Z$ be encoded sets.

1. The identity of $X$ and the constant functions $X\to Y$ are primitive recursive.
   If $h_1\colon X\to Y_1,\dots,h_m\colon X\to Y_m$ and
   $g\colon Y_1\times\dots\times Y_m\to Z$ are primitive recursive, where
   $Y_1,\dots,Y_m$ are encoded sets, then so is the function
   $x\mapsto g(h_1(x),\dots,h_m(x))$.
1. The coding $x\mapsto\ulcorner x\urcorner$ is a primitive recursive function
   $X\to\mathbb{N}$. A function $f\colon X\to Y$ is primitive recursive if and only if
   the function $x\mapsto\ulcorner f(x)\urcorner$ from $X$ to $\mathbb{N}$ is, and if
   and only if the function $\mathbb{N}\to\mathbb{N}$ that maps $\ulcorner x\urcorner$
   to $\ulcorner f(x)\urcorner+1$, for $x\in X$, and all other numbers to $0$ is.
1. If $R,S\subseteq X$ and $h\colon Z\to X$ are primitive recursive, so are
   $X\setminus R$, $R\cap S$, $R\cup S$, and $\{z\in Z:h(z)\in R\}$. The relation
   $\{(x,x')\in X\times X:x=x'\}$ is primitive recursive. If $g,h\colon X\to Y$ and
   $R\subseteq X$ are primitive recursive, so is the function with value $g(x)$ if
   $x\in R$ and $h(x)$ if $x\notin R$.
1. If $g\colon X\to Y$ and $h\colon\mathbb{N}\times Y\times X\to Y$ are primitive
   recursive, so is the function $f\colon\mathbb{N}\times X\to Y$ with $f(0,x)=g(x)$
   and $f(n+1,x)=h(n,f(n,x),x)$.
1. If $R\subseteq\mathbb{N}\times X$ is primitive recursive, so are the relations
   $\{(n,x):(i,x)\in R\text{ for some }i<n\}$ and
   $\{(n,x):(i,x)\in R\text{ for all }i<n\}$, and the function that maps $(n,x)$ to the
   least $i<n$ with $(i,x)\in R$, and to $n$ if there is none.
1. If the graph $\{(n,x)\in\mathbb{N}\times X:f(x)=n\}$ of a function
   $f\colon X\to\mathbb{N}$ is primitive recursive and $f(x)\leq g(x)$ for all
   $x\in X$, for some primitive recursive $g\colon X\to\mathbb{N}$, then $f$ is
   primitive recursive.
:::

:::{prf:proof}
For a primitive recursive function $f$ between encoded sets, $F$ denotes a primitive
recursive function on numbers with $F(\ulcorner x\urcorner)=\ulcorner f(x)\urcorner$
for all $x$ in the domain of $f$ (with several arguments if $f$ has several
variables), and $G$, $H$, and $H_j$ correspond in the same way to $g$, $h$, and $h_j$.
For a primitive recursive relation $R$, $R'$ denotes a primitive recursive relation on
numbers with $x\in R$ if and only if $\ulcorner x\urcorner\in R'$.

(1) For the identity take the identity of $\mathbb{N}$, for a constant function with
value $y$ the constant function $\ulcorner y\urcorner$, and for the composite the
function $n\mapsto G(H_1(n),\dots,H_m(n))$.

(2) For the coding take the identity of $\mathbb{N}$. As $\ulcorner n\urcorner=n$ for
$n\in\mathbb{N}$, the functions $f$ and $x\mapsto\ulcorner f(x)\urcorner$ are
primitive recursive under the same condition: there is a primitive recursive $F$ with
$F(\ulcorner x\urcorner)=\ulcorner f(x)\urcorner$ for all $x\in X$. If $F$ is such a
function, then the third function has value $F(n)+1$ if $n\in\ulcorner X\urcorner$ and
$0$ otherwise, so it is primitive recursive by
{prf:ref}`prop-primitive-recursive-closure`(4). If the third function $E$ is
primitive recursive, take $F(n)=E(n)\mathbin{\dot-}1$.

(3) For the first four sets take the complement of $R'$, the sets $R'\cap S'$ and
$R'\cup S'$, and $\{n:H(n)\in R'\}$, with
{prf:ref}`prop-primitive-recursive-closure`(3). As the coding is injective,
$x=x'$ if and only if $\ulcorner x\urcorner=\ulcorner x'\urcorner$. For the definition
by cases take the function with value $G(n)$ if $n\in R'$ and $H(n)$ otherwise.

(4) Let $F(0,m)=G(m)$ and $F(n+1,m)=H(n,F(n,m),m)$. By induction on $n$,
$F(n,\ulcorner x\urcorner)=\ulcorner f(n,x)\urcorner$ for all $x\in X$.

(5) Take the corresponding relations and function for
$R'\subseteq\mathbb{N}\times\mathbb{N}$, and
{prf:ref}`prop-primitive-recursive-closure`(6),(7).

(6) Let $R$ be the graph, so that $f(x)=y$ if and only if
$(y,\ulcorner x\urcorner)\in R'$. Let $F(m)$ be the least $y<G(m)+1$ with
$(y,m)\in R'$, and $G(m)+1$ if there is none. For $m=\ulcorner x\urcorner$ the only
$y$ with $(y,m)\in R'$ is $f(x)$, and $f(x)\leq g(x)=G(m)$, so
$F(\ulcorner x\urcorner)=f(x)$.
:::

The variable $x\in X$ in {prf:ref}`prop-primitive-recursive-encoded` may stand
for several variables in encoded sets, because products of encoded sets are encoded
sets. This and the other usual constructions are as follows.

:::{prf:definition} Standard codings
:label: def-standard-codings

Let $X$ and $Y$ be encoded sets. The following sets carry the codings indicated.

1. The product $X\times Y$: $\ulcorner(x,y)\urcorner=\langle\ulcorner
  x\urcorner,\ulcorner y\urcorner\rangle$. In general, for $n\geq1$ and encoded sets
   $X_1,\dots,X_n$, the product $X_1\times\dots\times X_n$:
   $\ulcorner(x_1,\dots,x_n)\urcorner= \langle\ulcorner x_1\urcorner,\dots,\ulcorner
  x_n\urcorner\rangle$.
1. The disjoint union $X\sqcup Y$: the code of the copy of $x\in X$ is
   $2\ulcorner x\urcorner$, and the code of the copy of $y\in Y$ is
   $2\ulcorner y\urcorner+1$.
1. The set $X_\uparrow=X\cup\{\uparrow\}$, where $\uparrow$ is a point that does
   not belong to $X$ and stands for an undefined value: the code of $\uparrow$ in
   $X_\uparrow$ is $0$, and the code of $x\in X$ in $X_\uparrow$ is
   $\ulcorner x\urcorner+1$, where $\ulcorner x\urcorner$ is its code in $X$.
1. A primitive recursive subset $A\subseteq X$: the code of $x\in A$ is its code in
   $X$.
1. The set $X^{<\mathbb{N}}$ of finite sequences of elements of $X$:
   $\ulcorner()\urcorner=0$ and
   $$
   \ulcorner(x_0,\dots,x_{k-1})\urcorner=
   \langle\ulcorner x_0\urcorner,\ulcorner(x_1,\dots,x_{k-1})\urcorner\rangle+1
   \quad\text{for } k\geq1 .
   $$

These functions are injective, since the pairing function is injective.
:::

:::{prf:proposition} Products, unions, and subsets
:label: prop-standard-codings-products

Let $X,Y,Z,W$ be encoded sets.

1. With the coding of {prf:ref}`def-standard-codings`(1), $X\times Y$ is an
   encoded set. A function $f\colon X\times Y\to Z$ is primitive recursive as a
   function on the encoded set $X\times Y$ if and only if it is primitive recursive as
   a function of two variables. The projections from $X\times Y$ to $X$ and $Y$ are
   primitive recursive, and a function $z\mapsto(g(z),h(z))$ from $Z$ to $X\times Y$ is
   primitive recursive if and only if $g$ and $h$ are.
1. With the coding of {prf:ref}`def-standard-codings`(2), $X\sqcup Y$ is an
   encoded set and the inclusions of $X$ and $Y$ are primitive recursive. A function
   $f\colon W\times(X\sqcup Y)\to Z$ is primitive recursive if and only if its
   restrictions to $W\times X$ and $W\times Y$ are.
1. With the coding of {prf:ref}`def-standard-codings`(3), $X_\uparrow$ is an
   encoded set and the inclusion of $X$ is primitive recursive. A function
   $f\colon W\times X_\uparrow\to Z$ is primitive recursive if and only if its
   restriction to $W\times X$ and the function $w\mapsto f(w,\uparrow)$ are. The
   function $\mathbb{N}\to X_\uparrow$ that maps $\ulcorner x\urcorner$ to $x$, for
   $x\in X$, and the numbers outside $\ulcorner X\urcorner$ to $\uparrow$ is primitive
   recursive.
1. With the coding of {prf:ref}`def-standard-codings`(4), a primitive
   recursive subset $A$ of $X$ is an encoded set and the inclusion $A\to X$ is
   primitive recursive. A function $Z\to A$ is primitive recursive if and only if it is
   primitive recursive as a function $Z\to X$.
1. If $X$ is finite, every function $X\to Y$ is primitive recursive.
:::

:::{prf:proof}
The codings are injective, and the first step in the items (1) to (4) is to show that
their images are primitive recursive.
{prf:ref}`prop-primitive-recursive-closure` is used throughout.

(1) The image is
$\{n:(n)_0\in\ulcorner X\urcorner\text{ and }(n)_1\in\ulcorner Y\urcorner\}$, by
{prf:ref}`prop-pairing-function-basic`(1). If $F$ is a primitive recursive
function of two variables with $F(\ulcorner x\urcorner,\ulcorner y\urcorner)=\ulcorner
f(x,y)\urcorner$, then $F'(n)=F((n)_0,(n)_1)$ satisfies
$F'(\ulcorner(x,y)\urcorner)=\ulcorner f(x,y)\urcorner$. Conversely, from $F'$ one
obtains $F(m,n)=F'(\langle m,n\rangle)$. The projections are given by $n\mapsto(n)_0$
and $n\mapsto(n)_1$. If $g$ and $h$ are given by $G$ and $H$, then
$z\mapsto(g(z),h(z))$ is given by $n\mapsto\langle G(n),H(n)\rangle$, and $g$ and $h$
are the composites of this function with the projections
({prf:ref}`prop-primitive-recursive-encoded`(1)).

(2) Let $q(n)=\lfloor n/2\rfloor$ and $r(n)=n\mathbin{\dot-}2q(n)$. The image consists
of the $n$ with $r(n)=0$ and $q(n)\in\ulcorner X\urcorner$, or $r(n)=1$ and
$q(n)\in\ulcorner Y\urcorner$. The inclusions are given by $n\mapsto2n$ and
$n\mapsto2n+1$. If $f$ is primitive recursive, so are its restrictions, as composites
with the inclusions. If the restrictions are given by $F_0$ and $F_1$, then $f$ is
given by the function with value $F_0(m,q(n))$ if $r(n)=0$ and $F_1(m,q(n))$
otherwise.

(3) The image consists of $0$ and of the $n\geq1$ with
$n\mathbin{\dot-}1\in\ulcorner X\urcorner$. The inclusion is given by $n\mapsto n+1$,
and the constant function $\uparrow$ is primitive recursive, so one implication holds
by composition. If the restriction of $f$ is given by $F_0$ and
$w\mapsto f(w,\uparrow)$ by $F_1$, then $f$ is given by the function with value
$F_1(m)$ if $n=0$ and $F_0(m,n\mathbin{\dot-}1)$ otherwise. The last function is given
by the function with value $n+1$ if $n\in\ulcorner X\urcorner$ and $0$ otherwise.

(4) Let $A'$ be a primitive recursive subset of $\mathbb{N}$ such that $x\in A$ if and
only if $\ulcorner x\urcorner\in A'$, for $x\in X$. The image of $A$ is
$\ulcorner X\urcorner\cap A'$. The inclusion is given by the identity of $\mathbb{N}$,
and the codes of an element of $A$ in $A$ and in $X$ are the same, which gives the
last statement.

(5) Let $X=\{x_1,\dots,x_k\}$ with distinct $x_i$, and $f\colon X\to Y$. The function
with value $\ulcorner f(x_i)\urcorner$ at $\ulcorner x_i\urcorner$, for
$1\leq i\leq k$, and $0$ elsewhere is primitive recursive, by $k$ definitions by
cases, and it gives $f$.
:::

By {prf:ref}`prop-standard-codings-products`(1) and induction on $n$, a product
$X_1\times\dots\times X_n$ of encoded sets is an encoded set, and a function of $n$
variables is primitive recursive if and only if it is primitive recursive as a
function of one variable in the product.

:::{prf:proposition} Finite sequences
:label: prop-finite-sequences-primitive-recursive

Let $X,Y,Z$ be encoded sets, and let $X^{<\mathbb{N}}$ have the coding of
{prf:ref}`def-standard-codings`(5).

1. The set $X^{<\mathbb{N}}$ is an encoded set. For $X=\mathbb{N}$ the coding is a
   bijection from $\mathbb{N}^{<\mathbb{N}}$ to $\mathbb{N}$.
1. The length $s\mapsto|s|$ is a primitive recursive function
   $X^{<\mathbb{N}}\to\mathbb{N}$. The function
   $X^{<\mathbb{N}}\times\mathbb{N}\to X_\uparrow$ that maps $(s,i)$ to $s(i)$ if
   $i<|s|$ and to $\uparrow$ if $i\geq|s|$ is primitive recursive. So is, for every
   $a\in X$, the function $X^{<\mathbb{N}}\times\mathbb{N}\to X$ that maps $(s,i)$ to
   $s(i)$ if $i<|s|$ and to $a$ if $i\geq|s|$.
1. If $g\colon Z\to Y$ and $h\colon Z\times X\times X^{<\mathbb{N}}\times Y\to Y$
   are primitive recursive, so is the function $f\colon Z\times X^{<\mathbb{N}}\to Y$
   with $f(z,())=g(z)$ and $f(z,(x)^\frown s)=h(z,x,s,f(z,s))$. If $g\colon Z\to Y$ and
   $h\colon Z\times Y\times X\to Y$ are primitive recursive, so is the function
   $f\colon Z\times X^{<\mathbb{N}}\to Y$ with $f(z,())=g(z)$ and
   $f(z,s^\frown(x))=h(z,f(z,s),x)$.
1. The following are primitive recursive: the functions $(x,s)\mapsto(x)^\frown s$
   and $(s,x)\mapsto s^\frown(x)$; the concatenation $(s,t)\mapsto s^\frown t$; the
   reversal $(s(0),\dots,s(k-1))\mapsto(s(k-1),\dots,s(0))$; the functions that map
   $(i,s)$ to the sequence of the first $\min(i,|s|)$ terms of $s$, and to the sequence
   of the remaining terms of $s$; and the function
   $(X^{<\mathbb{N}})^{<\mathbb{N}}\to X^{<\mathbb{N}}$ that maps $(s_0,\dots,s_{k-1})$
   to $s_0{}^\frown\dots^\frown s_{k-1}$.
1. If $f\colon Z\times X\to Y$ is primitive recursive, so is the function
   $Z\times X^{<\mathbb{N}}\to Y^{<\mathbb{N}}$ that maps $(z,s)$ to the sequence
   $(f(z,s(i)))_{i<|s|}$. If $R\subseteq Z\times X$ is primitive recursive, so is the
   function $Z\times X^{<\mathbb{N}}\to X^{<\mathbb{N}}$ that maps $(z,s)$ to the
   sequence of the terms $x$ of $s$ with $(z,x)\in R$, in the same order.
1. If $R\subseteq Z\times X$ is primitive recursive, so are the sets of
   $(z,s)\in Z\times X^{<\mathbb{N}}$ with $(z,s(i))\in R$ for some $i<|s|$, and with
   $(z,s(i))\in R$ for all $i<|s|$. The function $s\mapsto\sum_{i<|s|}s(i)$ from
   $\mathbb{N}^{<\mathbb{N}}$ to $\mathbb{N}$ is primitive recursive.
1. If $f\colon\mathbb{N}\times Z\to Y$ is primitive recursive, so is the function
   $(n,z)\mapsto(f(0,z),\dots,f(n-1,z))$ from $\mathbb{N}\times Z$ to
   $Y^{<\mathbb{N}}$.
:::

:::{prf:proof}
(1) and (2). For $c\in\mathbb{N}$ let $t(c)=(c\mathbin{\dot-}1)_1$. If $c\geq1$, then
$t(c)\leq c-1<c$, and $t(0)=0$ ({prf:ref}`prop-pairing-function-basic`(4)). A
number $c\geq1$ is the code of a sequence $s\in\mathbb{N}^{<\mathbb{N}}$ if and only
if $s$ is not empty, $s(0)=(c-1)_0$, and $t(c)$ is the code of the sequence
$(s(1),\dots,s(|s|-1))$; the number $0$ is the code of $()$ only. By strong induction
on $c$, every $c\in\mathbb{N}$ is the code of exactly one sequence in
$\mathbb{N}^{<\mathbb{N}}$.

Let $T(c,0)=c$ and $T(c,i+1)=t(T(c,i))$. If $c=\ulcorner s\urcorner$ with
$s\in\mathbb{N}^{<\mathbb{N}}$, then $T(c,i)$ is the code of the sequence obtained
from $s$ by removing the first $\min(i,|s|)$ terms. So $|s|$ is the least $i$ with
$T(c,i)=0$, and $|s|\leq c$, as $T(c,i+1)<T(c,i)$ for $i<|s|$. Let $\ell(c)$ be the
least $i<c+1$ with $T(c,i)=0$, and let $c[i]=(T(c,i)\mathbin{\dot-}1)_0$. The
functions $T$, $\ell$, and $(c,i)\mapsto c[i]$ are primitive recursive
({prf:ref}`prop-primitive-recursive-closure`), and for
$c=\ulcorner s\urcorner$, $\ell(c)=|s|$ and $c[i]=s(i)$ for $i<|s|$.

For an encoded set $X$, the code of $s\in X^{<\mathbb{N}}$ is the code of the sequence
of numbers $(\ulcorner s(0)\urcorner,\dots,\ulcorner s(|s|-1)\urcorner)$. Hence
$\ulcorner X^{<\mathbb{N}}\urcorner$ is the set of $c$ with
$c[i]\in\ulcorner X\urcorner$ for all $i<\ell(c)$, which is primitive recursive. This
proves (1). For $c=\ulcorner s\urcorner$ with $s\in X^{<\mathbb{N}}$ we have
$\ell(c)=|s|$ and $c[i]=\ulcorner s(i)\urcorner$ for $i<|s|$. So the length is given
by $\ell$, the second function in (2) by the function with value $c[i]+1$ if
$i<\ell(c)$ and $0$ otherwise, and the third one by the function with value $c[i]$ if
$i<\ell(c)$ and $\ulcorner a\urcorner$ otherwise.

(3) Let $G$ and $H$ be primitive recursive functions on numbers that give $g$ and $h$.
In the first case let
$$
\begin{aligned}
K(0,m,c)&=G(m),\\
K(j+1,m,c)&=H\bigl(m,\ c[\ell(c)\mathbin{\dot-}(j+1)],\ T(c,\ell(c)\mathbin{\dot-}j),\
K(j,m,c)\bigr).
\end{aligned}
$$
Let $m=\ulcorner z\urcorner$ and $c=\ulcorner s\urcorner$, and for $j\leq|s|$ let
$s_j$ be the sequence of the last $j$ terms of $s$. For $j<|s|$ we have
$s_{j+1}=(s(|s|-j-1))^\frown s_j$, and $\ulcorner s_j\urcorner=T(c,|s|-j)$. By
induction on $j\leq|s|$, $K(j,m,c)=\ulcorner f(z,s_j)\urcorner$. So $f$ is given by
$K(\ell(c),m,c)$. In the second case let $K(0,m,c)=G(m)$ and
$K(j+1,m,c)=H(m,K(j,m,c),c[j])$. By induction on $j\leq|s|$, $K(j,m,c)$ is the code of
the value of $f$ at $z$ and the sequence of the first $j$ terms of $s$, and again $f$
is given by $K(\ell(c),m,c)$.

(4) The function $(x,s)\mapsto(x)^\frown s$ is given by
$(m,c)\mapsto\langle m,c\rangle+1$. The concatenation satisfies $()^\frown t=t$ and
$((x)^\frown s)^\frown t=(x)^\frown(s^\frown t)$, so it is primitive recursive by (3),
with $t$ as parameter. The function $(s,x)\mapsto s^\frown(x)$ is the composite of the
concatenation with $x\mapsto(x)=(x)^\frown()$. The reversal maps $()$ to $()$ and
$(x)^\frown s$ to the reversal of $s$ followed by $(x)$, so (3) applies. The sequence
obtained from $s$ by removing the first $\min(i,|s|)$ terms is given by $T(c,i)$. The
sequence of the first $\min(i,|s|)$ terms is obtained by reversing $s$, removing the
first $|s|\mathbin{\dot-}i$ terms, and reversing again. The last function maps $()$ to
$()$ and $(s_0)^\frown u$, for $u\in(X^{<\mathbb{N}})^{<\mathbb{N}}$, to $s_0$
followed by the value at $u$, so (3) applies.

(5) The first function maps $(z,())$ to $()$ and $(z,(x)^\frown s)$ to $(f(z,x))$
followed by the value at $(z,s)$. The second one maps $(z,())$ to $()$ and
$(z,(x)^\frown s)$ to the value at $(z,s)$, preceded by $x$ if $(z,x)\in R$. So (3)
applies, with {prf:ref}`prop-primitive-recursive-encoded`(3) in the second
case.

(6) Let $R'\subseteq\mathbb{N}^2$ be primitive recursive with $(z,x)\in R$ if and only
if $(\ulcorner z\urcorner,\ulcorner x\urcorner)\in R'$. The two sets are given by the
relations that $(m,c[i])\in R'$ for some, respectively for all, $i<\ell(c)$, which are
primitive recursive by {prf:ref}`prop-primitive-recursive-closure`(6). The sum
maps $()$ to $0$ and $(x)^\frown s$ to $x$ plus the value at $s$, so (3) applies.

(7) The function $v(n,z)=(f(0,z),\dots,f(n-1,z))$ satisfies $v(0,z)=()$ and
$v(n+1,z)=v(n,z)^\frown(f(n,z))$, so
{prf:ref}`prop-primitive-recursive-encoded`(4) applies.
:::

(sec-forms-of-recursion)=
## Forms of recursion

:::{prf:proposition} Course-of-values recursion
:label: prop-course-of-values-recursion

Let $X$ and $Y$ be encoded sets and let $h\colon X\times Y^{<\mathbb{N}}\to Y$ be
primitive recursive. The function $f\colon\mathbb{N}\times X\to Y$ with
$$
f(n,x)=h\bigl(x,(f(0,x),\dots,f(n-1,x))\bigr)
\quad\text{for all } n\in\mathbb{N},\ x\in X
$$
is primitive recursive.
:::

:::{prf:proof}
The displayed equation defines $f$ by strong induction on $n$. Let
$v(n,x)=(f(0,x),\dots,f(n-1,x))\in Y^{<\mathbb{N}}$. Then $v(0,x)=()$ and
$v(n+1,x)=v(n,x)^\frown(h(x,v(n,x)))$. So $v$ is primitive recursive by
{prf:ref}`prop-finite-sequences-primitive-recursive`(4)
and {prf:ref}`prop-primitive-recursive-encoded`(4), and so is $f(n,x)=h(x,v(n,x))$.
:::

The number $n$ itself is available to $h$, as the length of the sequence
$(f(0,x),\dots,f(n-1,x))$.

:::{prf:proposition} Recursion along a measure
:label: prop-recursion-along-measure

Let $X$ and $Y$ be encoded sets, and let $\mu\colon X\to\mathbb{N}$,
$r\colon X\to X^{<\mathbb{N}}$, and $h\colon X\times Y^{<\mathbb{N}}\to Y$ be primitive
recursive functions. Suppose that $\mu(x')<\mu(x)$ for every $x\in X$ and every term
$x'$ of the sequence $r(x)$. The function $f\colon X\to Y$ with
$$
f(x)=h\bigl(x,(f(x_0),\dots,f(x_{k-1}))\bigr),
\quad\text{where } r(x)=(x_0,\dots,x_{k-1}),
$$
for all $x\in X$, is primitive recursive.
:::

:::{prf:proof}
The equation defines $f$ by strong induction on $\mu(x)$. For a sequence
$s\in X^{<\mathbb{N}}$ let $f^*(s)=(f(s(i)))_{i<|s|}\in Y^{<\mathbb{N}}$, and let
$\rho(s)=r(s(0))^\frown\dots^\frown r(s(|s|-1))$ be the concatenation of the sequences
$r(s(i))$. The function $\rho$ is primitive recursive by
{prf:ref}`prop-finite-sequences-primitive-recursive`(4),(5). If $X$ is empty,
there is nothing to prove, so let $a\in X$.

*Claim.* There is a primitive recursive function $D\colon X^{<\mathbb{N}}\times
Y^{<\mathbb{N}}\to Y^{<\mathbb{N}}$ with $D(s,f^*(\rho(s)))=f^*(s)$ for all
$s\in X^{<\mathbb{N}}$.

For $j<|s|$, the sequence $\rho(s)$ is the concatenation of $\rho(s(0),\dots,s(j-1))$,
$r(s(j))$, and $\rho(s(j+1),\dots,s(|s|-1))$. So $f^*(r(s(j)))$ is obtained from
$f^*(\rho(s))$ by removing the first $p$ terms and taking the first $q$ terms of the
rest, where $p=|\rho(s(0),\dots,s(j-1))|$ and $q=|r(s(j))|$. For
$s\in X^{<\mathbb{N}}$, $v\in Y^{<\mathbb{N}}$, and $j<|s|$ let $d(j,s,v)=h(s(j),v')$,
where $v'$ consists of the first $q$ terms, or of all terms if there are fewer, of the
sequence obtained from $v$ by removing its first $\min(p,|v|)$ terms. For $j\geq|s|$
use $s$ in place of $(s(0),\dots,s(j-1))$ and $a$ in place of $s(j)$. The function $d$
is primitive recursive by
{prf:ref}`prop-finite-sequences-primitive-recursive`(2),(4), and
$d(j,s,f^*(\rho(s)))=h(s(j),f^*(r(s(j))))=f(s(j))$ for $j<|s|$. So
$D(s,v)=(d(j,s,v))_{j<|s|}$ has the required property, and it is primitive recursive
by {prf:ref}`prop-finite-sequences-primitive-recursive`(2),(7) and
{prf:ref}`prop-standard-codings-products`(1).

Let $L(0,x)=(x)$ and $L(i+1,x)=\rho(L(i,x))$. The function $L$ is primitive recursive.
By induction on $i$, $\mu(x')+i\leq\mu(x)$ for every term $x'$ of $L(i,x)$. Hence
$L(\mu(x)+1,x)=()$. Let $W(0,x)=()$ and
$W(j+1,x)=D(L(\mu(x)\mathbin{\dot-}j,x),W(j,x))$. By
{prf:ref}`prop-primitive-recursive-encoded`(4), $W$ is primitive recursive. By
induction on $j\leq\mu(x)+1$,
$$
W(j,x)=f^*(L(\mu(x)+1-j,x)).
$$
This holds for $j=0$, as both sides are empty. If it holds for some $j\leq\mu(x)$,
then with $s=L(\mu(x)-j,x)$ we have $W(j,x)=f^*(\rho(s))$, so
$W(j+1,x)=D(s,f^*(\rho(s)))=f^*(s)$. For $j=\mu(x)+1$ we obtain
$W(\mu(x)+1,x)=f^*((x))=(f(x))$. So $f(x)$ is the first term of $W(\mu(x)+1,x)$, and
$f$ is primitive recursive by
{prf:ref}`prop-finite-sequences-primitive-recursive`(2).
:::

There is also a version with finite sets in place of sequences.

(sec-ackermann-function)=
## The Ackermann function

:::{prf:definition} Ackermann function
:label: def-ackermann-function

The *Ackermann function* is the function $A\colon\mathbb{N}^2\to\mathbb{N}$ with
$$
A(0,n)=n+1,\qquad A(m+1,0)=A(m,1),\qquad A(m+1,n+1)=A(m,A(m+1,n))
$$
for all $m,n\in\mathbb{N}$. These equations define $A$ by recursion on $m$ and, for
given $m$, by recursion on $n$: the value $A(m+1,n)$ is obtained by applying $n+1$
times the function $A(m,\cdot)$ to the number $1$.
:::

Several functions of this kind go under this name.

:::{prf:proposition}
:label: prop-ackermann-function-basic

Let $A$ be the Ackermann function. The following hold for all $m,n,k\in\mathbb{N}$.

1. $A(1,n)=n+2$, $A(2,n)=2n+3$, and $A(3,n)=2^{n+3}-3$.
1. $m+n<A(m,n)$.
1. $A(m,n)<A(m,n+1)$ and $A(m,n)<A(m+1,n)$: the Ackermann function is strictly
   increasing in each of its two arguments.
1. $A(m,n+1)\leq A(m+1,n)$.
1. $A(m,A(n,k))<A(\max(m,n)+2,k)$.
1. $(A(m,n)+1)^2\leq A(m+3,n)$.
1. $A(m,\langle n,k\rangle)<A(m+4,\max(n,k))$.
:::

:::{prf:proof}
(1) We have $A(1,0)=A(0,1)=2$ and $A(1,n+1)=A(0,A(1,n))=A(1,n)+1$, so $A(1,n)=n+2$.
Hence $A(2,0)=A(1,1)=3$ and $A(2,n+1)=A(1,A(2,n))=A(2,n)+2$, so $A(2,n)=2n+3$. Hence
$A(3,0)=A(2,1)=5=2^3-3$, and if $A(3,n)=2^{n+3}-3$, then
$A(3,n+1)=A(2,A(3,n))=2(2^{n+3}-3)+3=2^{n+4}-3$.

(2), and the first inequality in (3). Both are proved together by induction on $m$.
For $m=0$ they say that $n<n+1$ and $n+1<n+2$. Suppose that they hold for $m$ and all
$n$. Then $A(m+1,n+1)=A(m,A(m+1,n))>m+A(m+1,n)\geq A(m+1,n)$, which is the first
inequality in (3) for $m+1$. To prove $A(m+1,n)>m+1+n$, use induction on $n$. For
$n=0$, $A(m+1,0)=A(m,1)>m+1$. If $A(m+1,n)>m+1+n$, then
$A(m+1,n+1)>A(m+1,n)\geq m+n+2$, so $A(m+1,n+1)>m+1+(n+1)$.

(4) For $n=0$ both sides are equal. By (2), $A(m+1,n)\geq m+n+2\geq n+2$, so by the
part of (3) already proved $A(m+1,n+1)=A(m,A(m+1,n))\geq A(m,n+2)$, which is (4) for
$n+1$.

(3), second inequality: $A(m,n)<A(m,n+1)\leq A(m+1,n)$ by the first inequality and
(4).

(5) Let $c=\max(m,n)$. By (3), $A(m,A(n,k))\leq A(c,A(c,k))<A(c,A(c+1,k))=A(c+1,k+1)$,
and $A(c+1,k+1)\leq A(c+2,k)$ by (4).

(6) Induction on $m$, for all $n$. For $m=0$ the claim is $(n+2)^2\leq2^{n+3}-3$, by
(1). It holds for $n=0$, where it says that $4\leq5$. If it holds for $n$, then
$(n+3)^2+3=(n+2)^2+3+(2n+5)\leq2^{n+3}+(2n+5)\leq2^{n+4}$, because $2n+5\leq2^{n+3}$
for all $n$. So it holds for $n+1$. Suppose that the claim holds for $m$ and all $n$.
Then $(A(m+1,0)+1)^2=(A(m,1)+1)^2\leq A(m+3,1)=A(m+4,0)$. With $a=A(m+1,n)$, (3) gives
$$
(A(m+1,n+1)+1)^2=(A(m,a)+1)^2\leq A(m+3,a)\leq A(m+3,A(m+4,n))=A(m+4,n+1).
$$
So the claim holds for $m+1$ and all $n$.

(7) Let $s=\max(n,k)$. By {prf:ref}`prop-pairing-function-basic`(3) and by (2)
and (6), $\langle n,k\rangle<(s+1)^2\leq(A(m,s)+1)^2\leq A(m+3,s)$. So by (3) and (4)
$$
A(m,\langle n,k\rangle)<A(m,A(m+3,s))\leq A(m+2,A(m+3,s))=A(m+3,s+1)\leq A(m+4,s).
$$
:::

:::{prf:theorem} Domination by the Ackermann function
:label: thm-ackermann-domination

Let $A$ be the Ackermann function, let $n\in\mathbb{N}$, and let
$f\colon\mathbb{N}^n\to\mathbb{N}$ be primitive recursive. There is a $c\in\mathbb{N}$
such that

$$
f(x_1,\dots,x_n)<A(c,\max(x_1,\dots,x_n))
\quad\text{for all } x_1,\dots,x_n\in\mathbb{N},
$$

where the maximum is $0$ if $n=0$.
:::

:::{prf:proof}
By {prf:ref}`prop-ackermann-function-basic`(3), $A$ is increasing in both
arguments. Write $\max(\bar x)$ for the maximum in the statement. The class of
functions for which such a $c$ exists is shown to contain the initial functions of
{prf:ref}`def-primitive-recursive` and to be closed under composition and
primitive recursion.

For the constant $0$ we have $0<A(0,0)$. For the successor function, $x+1<x+2=A(1,x)$.
For a projection, $x_i\leq\max(\bar x)<A(0,\max(\bar x))$.

*Composition.* Let $f(\bar x)=g(h_1(\bar x),\dots,h_m(\bar x))$, let $a$ be a
number for $g$, and let $b$ be the largest of numbers for $h_1,\dots,h_m$, with $b=0$
if $m=0$. Let $M=\max(\bar x)$. Then $h_j(\bar x)<A(b,M)$ for all $j$, so
$$
f(\bar x)<A(a,\max(h_1(\bar x),\dots,h_m(\bar x)))\leq A(a,A(b,M))<A(\max(a,b)+2,M)
$$
by {prf:ref}`prop-ackermann-function-basic`(5). So $\max(a,b)+2$ is a number
for $f$.

*Primitive recursion.* Let $f(0,\bar x)=g(\bar x)$ and
$f(y+1,\bar x)=h(y,f(y,\bar x),\bar x)$, let $a$ and $b$ be numbers for $g$ and $h$,
and let $c=\max(a,b)+1$ and $M=\max(\bar x)$. By induction on $y$,
$$
f(y,\bar x)<A(c,y+M).
$$
For $y=0$, $f(0,\bar x)<A(a,M)\leq A(c,M)$. Suppose that the inequality holds for $y$.
As $y\leq y+M<A(c,y+M)$ and $M\leq y+M<A(c,y+M)$ by
{prf:ref}`prop-ackermann-function-basic`(2),
$$
f(y+1,\bar x)<A(b,\max(y,f(y,\bar x),M))\leq A(c-1,A(c,y+M))=A(c,y+1+M).
$$
Now let $N=\max(y,M)$ be the maximum of all variables of $f$. Then
$y+M\leq2N<2N+3=A(2,N)$, so
$$
f(y,\bar x)<A(c,A(2,N))<A(\max(c,2)+2,N)
$$
by {prf:ref}`prop-ackermann-function-basic`(1),(5).
:::

The Ackermann function is increasing in its second argument. So the theorem also holds
with the sum of the variables in place of their maximum, which is the same for $n\leq1$.

:::{prf:theorem} Growth of the Ackermann function
:label: thm-ackermann-not-primitive-recursive

Let $A$ be the Ackermann function. The function $n\mapsto A(n,n)$ from $\mathbb{N}$ to
$\mathbb{N}$ is not primitive recursive, and the function
$A\colon\mathbb{N}^2\to\mathbb{N}$ is not primitive recursive.
:::

:::{prf:proof}
If $n\mapsto A(n,n)$ were primitive recursive, there would be a $c\in\mathbb{N}$ with
$A(n,n)<A(c,n)$ for all $n$, by {prf:ref}`thm-ackermann-domination`. For $n=c$ this
is impossible. If $A$ were primitive recursive, so would be $n\mapsto A(n,n)$, by
{prf:ref}`prop-primitive-recursive-closure`(1).
:::

The Ackermann function is nevertheless computable: compare
{prf:ref}`prop-ackermann-computable`.

(sec-goedel-beta)=
## Gödel's function $\beta$

:::{prf:definition} Gödel's function $\beta$
:label: def-goedel-beta-function

For $z,i\in\mathbb{N}$ let $\beta(z,i)$ be the remainder of the division of $(z)_0$ by
$(i+1)(z)_1+1$, where $(z)_0$ and $(z)_1$ are the components of $z$ for the pairing
function.
:::

The function $\beta$ is primitive recursive, by
{prf:ref}`prop-primitive-recursive-closure`. Its interest is that it is defined
from addition, multiplication, and the order by a formula with bounded quantifiers.

:::{prf:theorem} Gödel's lemma on the function $\beta$
:label: thm-goedel-beta

Let $k\in\mathbb{N}$ and $a_0,\dots,a_{k-1}\in\mathbb{N}$. There is a $z\in\mathbb{N}$
such that $\beta(z,i)=a_i$ for all $i<k$.
:::

:::{prf:proof}
Let $s=\max(k,a_0,\dots,a_{k-1})+1$, let $d=s!$, and for $i<k$ let $m_i=(i+1)d+1$. As
$s\geq1$, $a_i<s\leq s!=d<m_i$ for all $i<k$.

The numbers $m_0,\dots,m_{k-1}$ are pairwise coprime. Indeed, suppose that a prime $p$
divides $m_i$ and $m_j$ with $i<j<k$. Then $p$ divides $(j+1)m_i-(i+1)m_j=j-i$. As
$1\leq j-i<k<s$, the number $j-i$ divides $s!=d$. So $p$ divides $d$, and then it
divides $m_i-(i+1)d=1$, which is impossible.

There is a $c\in\mathbb{N}$ whose remainder in the division by $m_i$ is $a_i$, for all
$i<k$. This is the Chinese remainder theorem. To prove it, let $P=m_0\cdots m_{k-1}$,
and map each $c\in\{0,\dots,P-1\}$ to the tuple of its remainders in the division by
$m_0,\dots,m_{k-1}$. If $c$ and $c'$ have the same image, then each $m_i$ divides
$c-c'$, so $P$ divides $c-c'$ because the $m_i$ are pairwise coprime, and $|c-c'|<P$
gives $c=c'$. So the map is injective. There are $P$ numbers $c$ and $P$ possible
tuples of remainders, so the map is surjective, and the tuple $(a_0,\dots,a_{k-1})$ is
in its image, as $a_i<m_i$.

Let $z=\langle c,d\rangle$. By {prf:ref}`prop-pairing-function-basic`(1),
$(z)_0=c$ and $(z)_1=d$. So $\beta(z,i)$ is the remainder of $c$ divided by $m_i$,
which is $a_i$.
:::

This function can be used, also with another pairing function, to show that the recursive
functions are obtained without primitive recursion from addition, multiplication, the
projections, and the characteristic function of equality, by composition and search for a least
number. With $\beta$, statements about finite sequences of numbers can be expressed by formulas
of the arithmetic of addition and multiplication.

% history

Dedekind based the definition of functions by recursion on a proof in 1888, in a work on the
axioms of the natural numbers ({cite}`Dedekind1888`; Section I.1, pp. 22–23 of
{cite}`Odifreddi1989`). Recursive definitions of the sum and the product were used before
Dedekind by Grassmann and by Peirce (Section 1.1 of {cite}`DeanNaibo2025`). Skolem developed
elementary arithmetic from recursive definitions in 1923 {cite:p}`Skolem1923Arithmetik`. That
paper contains the closure of the primitive recursive relations under logical operations and
bounded quantifiers, which is part of {prf:ref}`prop-primitive-recursive-closure` (pp. 227–229
of {cite}`Kleene1952`). Gödel defined the class of functions nearly in the present form in 1931,
and called them recursive {cite:p}`Goedel1931`. The name primitive recursive was introduced by
Péter (Section 1.4 of {cite}`DeanNaibo2025`).

Course-of-values recursion is attributed to Skolem and to Péter ({cite}`Peter1934`; Proposition
I.7.1 of {cite}`Odifreddi1989`). The description of the class by iteration, with functions that
code pairs, is attributed to R. M. Robinson and to Bernays ({cite}`Robinson1947`; Proposition
I.5.10 of {cite}`Odifreddi1989`). Meyer and Ritchie proved in 1967 that the primitive recursive
functions are the functions computed by programs in which the number of repetitions of a loop is
known before the loop starts ({cite}`MeyerRitchie1967`; Proposition I.5.8 of
{cite}`Odifreddi1989`; Section 2.5 of {cite}`SchwichtenbergWainer2012`).

The question whether every function defined by recursion is primitive recursive arose from a
lecture of Hilbert on the continuum problem, printed in 1926 ({cite}`Hilbert1926`; p. 271 of
{cite}`Kleene1952`). Ackermann answered it in the negative in 1928. The function of Ackermann's
paper has three variables, is defined by recursion on two of them at once, and grows faster than
every primitive recursive function {cite:p}`Ackermann1928`. Examples of this kind are also
credited to a paper of Sudan of 1927 ({cite}`Sudan1927`; Exercise II.2.2 of
{cite}`Odifreddi1989`). Péter simplified the proof in 1935 with a function of two variables that
satisfies the last two equations of {prf:ref}`def-ackermann-function` and has the value $2n+1$
at $(0,n)$ {cite:p}`Peter1935`. The value $n+1$ is in a paper of R. M. Robinson of 1948
{cite:p}`Robinson1948`. Hermes used the same function, and proved
{prf:ref}`thm-ackermann-domination` with the sum of the variables in place of their maximum (§
13, Lemma, p. 84 of {cite}`Hermes1969`; Section 17.2.3 of {cite}`Soare2016`). The sequence of
functions $A(m,\cdot)$ is ascribed to Péter in Section 8.6 and Exercise 8.6.4 of
{cite}`Avigad2023`.

{prf:ref}`thm-goedel-beta` is a lemma in the paper of Gödel of 1931. Gödel used it to prove that
every primitive recursive relation can be defined from addition and multiplication (Satz VII of
{cite}`Goedel1931`). The function $\beta$ is in Gödel's lectures of 1934 at Princeton, with
three variables, since the numbers $(z)_0$ and $(z)_1$ are given separately (§ 48 of
{cite}`Kleene1952`). The theorem that the recursive functions can be obtained without primitive
recursion is attributed to Gödel and Kleene (Theorem I.1.8 of {cite}`Odifreddi1989`). Kaye
proves a version of {prf:ref}`thm-goedel-beta` within Peano arithmetic, with a third pairing
function (Section 5.2, pp. 58–63 of {cite}`Kaye1991`).

The text follows Odifreddi for the definition of the class and for $\beta$. In that book the
functions have at least one variable, the recursion is on the last variable, and pairs are
listed by increasing values of $m+n$, an order that is ascribed there to Cantor (Section I.1, p.
27 of {cite}`Odifreddi1989`). Stronger forms of recursion, among them course-of-values recursion
and a version of {prf:ref}`prop-recursion-along-measure` for finite sets, are treated by Avigad
(Section 8.4 of {cite}`Avigad2023`; Theorem 8.4.2 of {cite}`Avigad2023`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/Computability/Primrec/Basic.lean` and `Mathlib/Computability/Primrec/List.lean` (by
Mario Carneiro), `Mathlib/Computability/Ackermann.lean` (by Violeta Hernández Palacios), and
`Mathlib/Logic/Godel/GodelBetaFunction.lean` (by Shogo Saito, adapted for Mathlib by Hunter
Monroe), with the pairing function in `Mathlib/Data/Nat/Pairing.lean` (by Leonardo de Moura and
Mario Carneiro). Mathlib proves {prf:ref}`thm-ackermann-domination` for functions of one
variable. Carneiro describes the design of this development in {cite}`Carneiro2019`.
