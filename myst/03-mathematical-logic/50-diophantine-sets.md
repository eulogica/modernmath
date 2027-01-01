(sec-diophantine-sets)=
# Diophantine sets

A set of natural numbers, or of finite sequences of natural numbers, is Diophantine if membership in it can be expressed by the solvability
of a polynomial equation with integer coefficients, in which the element to be tested is a parameter. Order, divisibility, and congruence
can be expressed in this way with little effort. For the exponential function this is a theorem, which was the last step in the proof that
Hilbert's tenth problem has no algorithmic solution. The page defines Diophantine sets and functions ({prf:ref}`def-diophantine-set`), and
proves that they are closed under unions, intersections, projections, and substitution ({prf:ref}`prop-diophantine-closure`) and that the
arithmetical operations and relations are Diophantine ({prf:ref}`prop-diophantine-arithmetic`). {prf:ref}`ex-diophantine-sets` gives some
sets. The larger part of the page is a complete proof that the relation $m=n^k$ is Diophantine ({prf:ref}`thm-matiyasevich-exponentiation`).
It is based on the equation of Pell $x^2-(a^2-1)y^2=1$, whose solutions are given by two sequences of exponential growth, $x_n(a)$ and
$y_n(a)$ ({prf:ref}`def-pell-sequences`, {prf:ref}`prop-pell-basic`, and {prf:ref}`thm-pell-solutions`). Their congruence and divisibility
properties ({prf:ref}`prop-pell-congruences` and {prf:ref}`lem-pell-index`) make it possible to recover the index $n$ from the numbers
$x_n(a)$ and $y_n(a)$ by polynomial conditions ({prf:ref}`thm-pell-index-criterion` and {prf:ref}`cor-pell-diophantine`), and powers are
obtained from the sequences by a further congruence ({prf:ref}`thm-power-pell-criterion`). With a theorem on exponential equations that is
given without proof, it follows that the Diophantine sets are exactly the enumerable ones ({prf:ref}`thm-enumerable-sets-diophantine`), and
that there is a polynomial equation with one parameter for which no algorithm decides from the value of the parameter whether the equation
is solvable in integers ({prf:ref}`cor-one-parameter-equation`). {prf:ref}`rem-enumerable-diophantine` explains the connection with
Hilbert's tenth problem.

Variables range over the set $\mathbb{N}$ of the natural numbers, which contains $0$, and
polynomials have integer coefficients. For $x=(x_1,\dots,x_n)\in\mathbb{N}^n$ and
$y=(y_1,\dots,y_m)\in\mathbb{N}^m$, $(x,y)$ is the sequence
$(x_1,\dots,x_n,y_1,\dots,y_m)\in\mathbb{N}^{n+m}$. For integers $u,v$ and $c$,
$u\mid v$ means that $v=uw$ for an integer $w$, and $u\equiv v\pmod c$ means $c\mid u-v$; this
includes $c=0$, where $u\equiv v\pmod0$ if and only if $u=v$. The convention $0^0=1$ is used.

:::{prf:definition} Diophantine set, Diophantine function
:label: def-diophantine-set

Let $n\in\mathbb{N}$. A set $S\subseteq\mathbb{N}^n$ is *Diophantine* if there are
$m\in\mathbb{N}$ and a polynomial $P\in\mathbb{Z}[X_1,\dots,X_n,Y_1,\dots,Y_m]$ such that, for
every $x\in\mathbb{N}^n$,

$$
x\in S\quad\text{if and only if}\quad P(x,y)=0\text{ for some }y\in\mathbb{N}^m.
$$

A relation between $n$ natural numbers is Diophantine if the set of the sequences in
$\mathbb{N}^n$ that satisfy it is Diophantine. A function $f\colon\mathbb{N}^n\to\mathbb{N}$ is
*Diophantine* if its graph $\{(x,z)\in\mathbb{N}^{n+1}:f(x)=z\}$ is Diophantine.
:::

:::{prf:proposition} Closure properties
:label: prop-diophantine-closure

Let $n,m\in\mathbb{N}$.

1. If $S,T\subseteq\mathbb{N}^n$ are Diophantine, then $S\cap T$ and $S\cup T$ are
   Diophantine.
1. If $S\subseteq\mathbb{N}^{n+m}$ is Diophantine, then so is the projection
   $\{x\in\mathbb{N}^n:(x,y)\in S\text{ for some }y\in\mathbb{N}^m\}$.
1. If $S\subseteq\mathbb{N}^m$ is Diophantine and
   $f_1,\dots,f_m\colon\mathbb{N}^n\to\mathbb{N}$ are Diophantine functions, then
   $\{x\in\mathbb{N}^n:(f_1(x),\dots,f_m(x))\in S\}$ is Diophantine.
1. If $g\colon\mathbb{N}^m\to\mathbb{N}$ and
   $f_1,\dots,f_m\colon\mathbb{N}^n\to\mathbb{N}$ are Diophantine functions, then the function
   $x\mapsto g(f_1(x),\dots,f_m(x))$ is Diophantine.
:::

:::{prf:proof}
(1) Let $S$ be defined by $P(X,Y)$ and $T$ by $Q(X,Z)$, where the variables $Y$ and $Z$ are
distinct. For $x\in\mathbb{N}^n$,

$$
x\in S\cap T\iff P(x,y)^2+Q(x,z)^2=0\text{ for some }y,z,\qquad
x\in S\cup T\iff P(x,y)Q(x,z)=0\text{ for some }y,z.
$$

(2) Let $S$ be defined by $P(X,Y,Z)$, so that $(x,y)\in S$ if and only if $P(x,y,z)=0$ for
some $z$. The projection is the set of the $x$ for which $P(x,y,z)=0$ for some $(y,z)$.

(3) Consider the subsets $S'=\{(x,z):z\in S\}$ and $T_i=\{(x,z):f_i(x)=z_i\}$ of
$\mathbb{N}^{n+m}$, for $i=1,\dots,m$. They are Diophantine: the polynomials that define $S$
and the graph of $f_i$ define them, if they are regarded as polynomials in a larger set of
variables that do not all occur. The set in question is the projection to $\mathbb{N}^n$ of
$S'\cap T_1\cap\dots\cap T_m$, so it is Diophantine by (1) and (2).

(4) The graph of this function is the set of the $(x,w)\in\mathbb{N}^{n+1}$ such that
$(f_1(x),\dots,f_m(x),w)$ lies in the graph of $g$, and (3) applies to the functions
$(x,w)\mapsto f_i(x)$ and $(x,w)\mapsto w$ on $\mathbb{N}^{n+1}$. The first ones are
Diophantine since the $f_i$ are, and the last one has the graph
$\{(x,w,z):z-w=0\}$.
:::

:::{prf:proposition} Arithmetical functions and relations
:label: prop-diophantine-arithmetic

1. For every polynomial $P\in\mathbb{Z}[X_1,\dots,X_n]$ the set
   $\{x\in\mathbb{N}^n:P(x)=0\}$ and the function $x\mapsto|P(x)|$ on $\mathbb{N}^n$ are
   Diophantine. In particular, the constant functions, the coordinate functions, and the functions
   $(x,y)\mapsto x+y$ and $(x,y)\mapsto xy$ are Diophantine.
1. The relations $x=y$, $x\leq y$, $x<y$, $x\neq y$, and $x\mid y$ between $x,y\in\mathbb{N}$
   and the relation $x\equiv y\pmod z$ between $x,y,z\in\mathbb{N}$ are Diophantine.
1. The functions $(x,y)\mapsto\max(x-y,0)$, $(x,y)\mapsto q(x,y)$, and
   $(x,y)\mapsto r(x,y)$ on $\mathbb{N}^2$ are Diophantine, where $q(x,y)$ and $r(x,y)$ are the
   quotient and the remainder of the division of $x$ by $y$ if $y\geq1$, and $q(x,0)=0$ and
   $r(x,0)=x$.
:::

:::{prf:proof}
(1) The first claim is the case $m=0$ of {prf:ref}`def-diophantine-set`. The graph of
$x\mapsto|P(x)|$ is $\{(x,z):P(x)^2-z^2=0\}$.

(2) The following equivalences express the relations by unions and projections of sets that
are defined by polynomial equations:

$$
\begin{aligned}
x\leq y&\iff x+u=y\text{ for some }u\in\mathbb{N},\\
x<y&\iff x+u+1=y\text{ for some }u\in\mathbb{N},\\
x\neq y&\iff x<y\text{ or }y<x,\\
x\mid y&\iff xu=y\text{ for some }u\in\mathbb{N},\\
x\equiv y\ (\mathrm{mod}\ z)&\iff x+uz=y+vz\text{ for some }u,v\in\mathbb{N}.
\end{aligned}
$$

In the last line, if $z$ divides $x-y$ and, say, $x\leq y$, take $v=0$ and $u$ with
$y-x=uz$. {prf:ref}`prop-diophantine-closure`(1) and (2) applies.

(3) The graphs are described as follows:

$$
\begin{aligned}
z=\max(x-y,0)&\iff x=y+z\text{, or }x\leq y\text{ and }z=0,\\
z=r(x,y)&\iff x\equiv z\ (\mathrm{mod}\ y)\text{, and }y=0\text{ or }z<y,\\
z=q(x,y)&\iff y=0\text{ and }z=0\text{, or }zy\leq x\text{ and }x<(z+1)y.
\end{aligned}
$$

The conditions on the right are Diophantine, by (1), (2), and
{prf:ref}`prop-diophantine-closure`(1) and (3).
:::

:::{prf:example}
:label: ex-diophantine-sets

The set of the squares is defined by the equation $x-y^2=0$, and the set of the composite
numbers by $(y_1+2)(y_2+2)-x=0$. The set of the natural numbers that are not powers of $2$
consists of $0$ and the multiples of the odd numbers greater than $1$, so it is defined by
$(2y_1+3)y_2-x=0$. That the set of the powers of $2$ is Diophantine is far less elementary; it
is the projection of the set $\{(x,k):x=2^k\}$, which is Diophantine by
{prf:ref}`thm-matiyasevich-exponentiation`.
:::

:::{prf:definition} Pell sequences
:label: def-pell-sequences

Let $a\geq2$ be a natural number and $d=a^2-1$. The sequences $x_n=x_n(a)$ and $y_n=y_n(a)$ of
natural numbers are defined by $x_0=1$, $y_0=0$, and, for $n\in\mathbb{N}$,

$$
x_{n+1}=ax_n+dy_n,\qquad y_{n+1}=x_n+ay_n .
$$
:::

Let $a\geq2$ and $d=a^2-1$. Since $(a-1)^2<d<a^2$, the number $d$ is not a square, so
$\sqrt d$ is irrational and $x+y\sqrt d=x'+y'\sqrt d$ with integers $x,y,x',y'$ implies
$x=x'$ and $y=y'$. The definition means that

$$
x_n+y_n\sqrt d=(a+\sqrt d)^n ,
$$

since $(x_n+y_n\sqrt d)(a+\sqrt d)=(ax_n+dy_n)+(x_n+ay_n)\sqrt d$.

:::{prf:proposition} Basic properties of the Pell sequences
:label: prop-pell-basic

Let $a\geq2$, $d=a^2-1$, $x_n=x_n(a)$, and $y_n=y_n(a)$, and let $m,n\in\mathbb{N}$.

1. $x_n^2-dy_n^2=1$; in particular, $x_n$ and $y_n$ are coprime.
1. $x_{m+n}=x_mx_n+dy_my_n$ and $y_{m+n}=x_my_n+y_mx_n$. If $n\leq m$, then
   $x_{m-n}=x_mx_n-dy_my_n$ and $y_{m-n}=y_mx_n-x_my_n$.
1. $x_{n+2}=2ax_{n+1}-x_n$ and $y_{n+2}=2ay_{n+1}-y_n$.
1. The sequences $(x_n)$ and $(y_n)$ are strictly increasing, $x_n\geq a^n>n$, and
   $y_n\geq n$. Also $x_{n+1}\geq ax_n$.
1. $y_n\equiv n\pmod{a-1}$ and $y_n\equiv n\pmod2$.
1. If $b\geq2$ and $c$ are natural numbers with $a\equiv b\pmod c$, then
   $x_n(a)\equiv x_n(b)\pmod c$ and $y_n(a)\equiv y_n(b)\pmod c$.
:::

:::{prf:proof}
Let $\omega=a+\sqrt d$ and $\bar\omega=a-\sqrt d$, so that $\omega\bar\omega=a^2-d=1$,
$x_n+y_n\sqrt d=\omega^n$, and, in the same way, $x_n-y_n\sqrt d=\bar\omega^n$.

(1) The product of $\omega^n$ and $\bar\omega^n$ is $1$. A common divisor of $x_n$ and $y_n$
divides $1$.

(2) Compare the coefficients in $\omega^{m+n}=\omega^m\omega^n$, and in
$\omega^{m-n}=\omega^m\bar\omega^n=(x_m+y_m\sqrt d)(x_n-y_n\sqrt d)$.

(3) From $a^2+d=2a^2-1$ one gets $\omega^2=a^2+d+2a\sqrt d=2a\omega-1$. Multiply by $\omega^n$
and compare the coefficients.

(4) By induction $x_n\geq1$ for all $n$. So $x_{n+1}\geq ax_n>x_n$ and
$y_{n+1}=x_n+ay_n>y_n$. Hence $x_n\geq a^n\geq2^n>n$ and $y_n\geq n$.

(5) Modulo $a-1$ we have $a\equiv1$, and (3) gives $y_{n+2}\equiv2y_{n+1}-y_n$. The sequence
$(n)$ satisfies the same recurrence, and $y_0=0$ and $y_1=1$, so $y_n\equiv n$ by induction.
Modulo $2$, (3) gives $y_{n+2}\equiv y_n$, so $y_n\equiv n$ by induction.

(6) This follows by induction on $n$ from the definition, since $x_{n+1}$ and $y_{n+1}$ are
obtained from $x_n$, $y_n$, and $a$ by additions, subtractions, and multiplications.
:::

:::{prf:theorem} Solutions of the Pell equation
:label: thm-pell-solutions

Let $a\geq2$ be a natural number. For natural numbers $x$ and $y$, the equation

$$
x^2-(a^2-1)y^2=1
$$

holds if and only if there is $n\in\mathbb{N}$ with $x=x_n(a)$ and $y=y_n(a)$. This $n$ is
unique.
:::

:::{prf:proof}
Let $d=a^2-1$. The pairs $(x_n,y_n)$ are solutions by {prf:ref}`prop-pell-basic`(1),
and $n$ is unique since $(x_n)$ is strictly increasing. Let $(x,y)$ be a solution. We show by
strong induction on $y$ that it is one of the pairs. If $y=0$, then $x=1$, and
$(x,y)=(x_0,y_0)$. Let $y\geq1$, and put

$$
x'=ax-dy,\qquad y'=ay-x,\qquad\text{so that}\qquad
x'+y'\sqrt d=(x+y\sqrt d)(a-\sqrt d).
$$

In the same way $x'-y'\sqrt d=(x-y\sqrt d)(a+\sqrt d)$, and multiplication gives
$x'^2-dy'^2=(x^2-dy^2)(a^2-d)=1$. From $x^2=dy^2+1$, $d=a^2-1$, and $y\geq1$ we get three
inequalities. First, $x^2=dy^2+1\leq dy^2+y^2=a^2y^2$, so $x\leq ay$ and $y'\geq0$. Second,
$(a-1)^2y^2\leq dy^2<x^2$, so $(a-1)y<x$ and $y'<y$. Third,
$a^2x^2=(d+1)(dy^2+1)>d^2y^2$, so $ax>dy$ and $x'>0$. By the induction hypothesis there is $n$
with $x'=x_n$ and $y'=y_n$. Multiplying by $a+\sqrt d$ we get
$x+y\sqrt d=(x_n+y_n\sqrt d)(a+\sqrt d)=x_{n+1}+y_{n+1}\sqrt d$, so $(x,y)=(x_{n+1},y_{n+1})$.
:::

:::{prf:proposition} Divisibility and congruences
:label: prop-pell-congruences

Let $a\geq2$, $x_n=x_n(a)$, and $y_n=y_n(a)$, and let $n,j,t\in\mathbb{N}$.

1. $y_n\mid y_t$ if and only if $n\mid t$.
1. If $k\geq1$, then $x_{nk}\equiv x_n^k\pmod{y_n^2}$ and
   $y_{nk}\equiv kx_n^{k-1}y_n\pmod{y_n^3}$.
1. $y_n^2\mid y_{ny_n}$, and if $y_n^2\mid y_t$, then $y_n\mid t$.
1. $x_{2n+j}\equiv-x_j\pmod{x_n}$ and $x_{4n+j}\equiv x_j\pmod{x_n}$. If $j\leq2n$, then
   $x_{2n-j}\equiv-x_j\pmod{x_n}$ and $x_{4n-j}\equiv x_j\pmod{x_n}$.
1. For every $y\in\mathbb{N}$, $x_n-(a-y)y_n\equiv y^n\pmod{2ay-y^2-1}$.
:::

:::{prf:proof}
Let $d=a^2-1$.

(2) The binomial formula for $(x_n+y_n\sqrt d)^k=x_{nk}+y_{nk}\sqrt d$ gives

$$
x_{nk}=\sum_{i\text{ even}}\binom kix_n^{k-i}y_n^id^{i/2},\qquad
y_{nk}=\sum_{i\text{ odd}}\binom kix_n^{k-i}y_n^id^{(i-1)/2},
$$

where $0\leq i\leq k$. In the first sum the term with $i=0$ is $x_n^k$ and all others are
divisible by $y_n^2$. In the second one the term with $i=1$ is $kx_n^{k-1}y_n$ and all
others are divisible by $y_n^3$.

(1) If $n\mid t$, say $t=nk$, then $y_n\mid y_t$ by the second formula in (2) if $k\geq1$, and
since $y_0=0$ if $k=0$. Conversely, let $y_n\mid y_t$. If $n=0$, then $y_n=0$, so $y_t=0$ and
$t=0$. Let $n\geq1$ and write $t=nk+r$ with $0\leq r<n$. By
{prf:ref}`prop-pell-basic`(2), $y_t=x_{nk}y_r+y_{nk}x_r$, and $y_n\mid y_{nk}$, so
$y_n\mid x_{nk}y_r$. As $y_n$ divides $y_{nk}$, it is coprime to $x_{nk}$. So
$y_n\mid y_r$. But $0\leq y_r<y_n$, hence $y_r=0$ and $r=0$.

(3) If $n=0$, then $y_n=0$ and $ny_n=0$, so $y_{ny_n}=0$, and $y_n^2\mid y_t$ implies
$y_t=0$ and $t=0$. Let $n\geq1$. By (2) with $k=y_n\geq1$,
$y_{ny_n}\equiv x_n^{k-1}y_n^2\pmod{y_n^3}$, so $y_n^2\mid y_{ny_n}$. Let
$y_n^2\mid y_t$. If $t=0$, there is nothing to prove. Otherwise $t=nk$ with $k\geq1$ by
(1), and $y_n^2$ divides $kx_n^{k-1}y_n$ by (2). So $y_n\mid kx_n^{k-1}$, and since $y_n$
is coprime to $x_n$, $y_n\mid k$ and $y_n\mid t$.

(4) By {prf:ref}`prop-pell-basic`(1) and (2),
$x_{2n}=x_n^2+dy_n^2=2x_n^2-1\equiv-1$ and $y_{2n}=2x_ny_n\equiv0$ modulo $x_n$. So
$x_{2n\pm j}=x_{2n}x_j\pm dy_{2n}y_j\equiv-x_j$, with $j\leq2n$ in the case of the minus
sign. Two applications give $x_{4n\pm j}=x_{2n+(2n\pm j)}\equiv-x_{2n\pm j}\equiv x_j$.

(5) Let $N=2ay-y^2-1$ and $z_n=x_n-(a-y)y_n$. Then $z_0=1$ and $z_1=a-(a-y)=y$, and
$z_{n+2}=2az_{n+1}-z_n$ by {prf:ref}`prop-pell-basic`(3). Also
$y^{n+2}-2ay^{n+1}+y^n=-y^nN\equiv0\pmod N$. So $z_n\equiv y^n\pmod N$ by induction.
:::

:::{prf:lemma} Indices modulo $4n$
:label: lem-pell-index

Let $a\geq2$ and $x_n=x_n(a)$. Let $i,j,n\in\mathbb{N}$ with $0<i\leq n$ and
$x_j\equiv x_i\pmod{x_n}$. Then $j\equiv i\pmod{4n}$ or $j\equiv-i\pmod{4n}$.
:::

:::{prf:proof}
Let $r$ be the remainder of $j$ modulo $4n$, and let $l=r$ if $r\leq2n$, and $l=4n-r$ otherwise.
So $0\leq l\leq2n$ and $j\equiv\pm l\pmod{4n}$, and $x_j\equiv x_r\equiv x_l\pmod{x_n}$ by
{prf:ref}`prop-pell-congruences`(4). We show $l=i$.

By {prf:ref}`prop-pell-basic`(4), $0<x_m\leq x_{n-1}\leq x_n/a\leq x_n/2$ for $m<n$.

Suppose first that $l\leq n$. If one of $i$ and $l$ is $n$, then
$x_i\equiv x_l\equiv0\pmod{x_n}$, so the other one is $n$ as well, because $0<x_m<x_n$
for $m<n$. If both are smaller than $n$, then $|x_i-x_l|<x_n/2$, so $x_i=x_l$ and $i=l$.

Suppose now that $n<l\leq2n$, and let $m=2n-l$, so that $0\leq m<n$. By
{prf:ref}`prop-pell-congruences`(4), $x_i\equiv x_l\equiv-x_m\pmod{x_n}$. This is
impossible. If $i=n$, it would follow that $x_m\equiv0$, although $0<x_m<x_n$. If $i<n$,
then $x_n$ divides $x_i+x_m$, and $0<x_i+x_m\leq2x_{n-1}\leq x_n$. So
$x_i+x_m=2x_{n-1}=x_n$, which implies $i=m=n-1$, and, since $x_n\geq ax_{n-1}$, also
$a=2$ and $x_n=2x_{n-1}$. But $x_n=ax_{n-1}+(a^2-1)y_{n-1}=2x_{n-1}+3y_{n-1}$, so
$y_{n-1}=0$ and $n=1$, and $i=n-1=0$, against the assumption.
:::

:::{prf:theorem} The index of a solution
:label: thm-pell-index-criterion

Let $a\geq2$ and $k,x,y\in\mathbb{N}$. The equations $x=x_k(a)$ and $y=y_k(a)$ hold if
and only if $k\leq y$ and one of the following two conditions is satisfied.

1. $x=1$ and $y=0$.
1. There are $u,v,s,t,b\in\mathbb{N}$ with $v>0$ and $b>1$ such that

   $$
   x^2-(a^2-1)y^2=1,\qquad u^2-(a^2-1)v^2=1,\qquad s^2-(b^2-1)t^2=1,
   $$

   $y^2\mid v$, $b\equiv1\pmod{4y}$, $b\equiv a\pmod u$, $s\equiv x\pmod u$, and
   $t\equiv k\pmod{4y}$.
:::

:::{prf:proof}
Suppose that $x=x_k(a)$ and $y=y_k(a)$. By {prf:ref}`prop-pell-basic`(4), $k\leq y$. If
$k=0$, then (1) holds. Let $k\geq1$, so that $y\geq1$. We show (2). Let $m=2ky$, $u=x_m(a)$, and
$v=y_m(a)$. The first two equations hold by {prf:ref}`prop-pell-basic`(1), and $v>0$. By
{prf:ref}`prop-pell-congruences`(3), $y^2\mid y_{ky}(a)$, and $y_{ky}(a)\mid y_m(a)=v$ by
{prf:ref}`prop-pell-congruences`(1). So $y^2\mid v$. By
{prf:ref}`prop-pell-basic`(5), $v\equiv m\equiv0\pmod2$. Since $u$ and $v$ are
coprime and $y$ and $2$ divide $v$, $u$ is coprime to $4y$. By the Chinese remainder
theorem there is $b\in\mathbb{N}$ with $b\equiv1\pmod{4y}$ and $b\equiv a\pmod u$, and
adding a multiple of $4yu$ we can take $b>1$. Let $s=x_k(b)$ and $t=y_k(b)$. The third
equation holds. By {prf:ref}`prop-pell-basic`(6), $b\equiv a\pmod u$ implies
$s\equiv x_k(a)=x\pmod u$. By {prf:ref}`prop-pell-basic`(5),
$t\equiv k\pmod{b-1}$, and $4y\mid b-1$, so $t\equiv k\pmod{4y}$.

Conversely, let $k\leq y$. If (1) holds, then $k=0$, and $x=x_0(a)$ and $y=y_0(a)$.
Suppose that (2) holds. First, $y\geq1$, since for $y=0$ the condition
$b\equiv1\pmod{4y}$ would mean $b=1$. By {prf:ref}`thm-pell-solutions`, applied to $a$
and to $b\geq2$, there are $i,n,j\in\mathbb{N}$ with

$$
x=x_i(a),\quad y=y_i(a),\qquad u=x_n(a),\quad v=y_n(a),\qquad s=x_j(b),\quad t=y_j(b).
$$

We have $i\geq1$ and $n\geq1$, since $y>0$ and $v>0$. As $y^2\mid v$, that is
$y_i(a)^2\mid y_n(a)$, {prf:ref}`prop-pell-congruences`(3) gives $y\mid n$. Also
$y_i(a)\leq y_n(a)$, so $i\leq n$. From $b\equiv a\pmod u$ and
{prf:ref}`prop-pell-basic`(6) we get $x_j(a)\equiv x_j(b)=s\equiv x=x_i(a)$ modulo
$u=x_n(a)$. By {prf:ref}`lem-pell-index`, $j\equiv\pm i\pmod{4n}$, and since $y\mid n$,

$$
j\equiv i\pmod{4y}\quad\text{or}\quad j\equiv-i\pmod{4y}.
$$

By {prf:ref}`prop-pell-basic`(5), $t=y_j(b)\equiv j\pmod{b-1}$, and $4y\mid b-1$, so
$t\equiv j\pmod{4y}$. With $t\equiv k\pmod{4y}$ it follows that $k\equiv i$ or
$k\equiv-i$ modulo $4y$. Now $0\leq k\leq y$, and $0<i\leq y_i(a)=y$ by
{prf:ref}`prop-pell-basic`(4). So $0<k+i\leq2y<4y$, which excludes the second
case, and $|k-i|<4y$, so that $k=i$ in the first case. Hence $x=x_k(a)$ and $y=y_k(a)$.
:::

:::{prf:corollary}
:label: cor-pell-diophantine

The sets

$$
\{(a,k,x,y)\in\mathbb{N}^4:a\geq2,\ x=x_k(a),\ y=y_k(a)\}\quad\text{and}\quad
\{(a,k,x)\in\mathbb{N}^3:a\geq2,\ x=x_k(a)\}
$$

are Diophantine.
:::

:::{prf:proof}
By {prf:ref}`thm-pell-index-criterion`, the first set is described by polynomial equations in
$a,k,x,y$ and further variables $u,v,s,t,b$, and by inequalities, divisibilities, and congruences
between such variables, the constant $1$, and the functions $y^2$ and $4y$. These conditions are
combined by “and” and “or”, and the further variables are bound by “there are”.
Each single condition is Diophantine by {prf:ref}`prop-diophantine-arithmetic` and
{prf:ref}`prop-diophantine-closure`(3), and the combination is Diophantine by
{prf:ref}`prop-diophantine-closure`(1) and (2). The second set is a projection of
the first one.
:::

:::{prf:theorem} Powers and the Pell equation
:label: thm-power-pell-criterion

Let $m,n,k\in\mathbb{N}$. The equation $m=n^k$ holds if and only if one of the following three
conditions is satisfied.

1. $k=0$ and $m=1$.
1. $k>0$, $n=0$, and $m=0$.
1. $k>0$, $n>0$, and there are $w,a,t,z\in\mathbb{N}$ with $a>1$, $n\leq w$, $k\leq w$, and

   $$
   a^2-((w+1)^2-1)(wz)^2=1,\qquad 2an=t+n^2+1,\qquad m<t,
   $$


   $$
   x_k(a)\equiv y_k(a)(a-n)+m\pmod t .
   $$
:::

:::{prf:proof}
For $k=0$ and for $k>0$, $n=0$ the claim follows from $n^0=1$ and $0^k=0$. Let
$k,n\geq1$. We first note that, for $a\in\mathbb{N}$,

$$
n^k<a\quad\text{implies}\quad n^k<2an-n^2-1 .
$$

For then $a\geq n^k+1\geq n+1$, and
$(2an-n^2-1)-a=a(2n-1)-n^2-1\geq(n+1)(2n-1)-n^2-1=n^2+n-2\geq0$, so that
$2an-n^2-1\geq a>n^k$.

Suppose that $m=n^k$. Let $w=\max(n,k)$, which is at least $1$, and consider the Pell
sequences for $w+1\geq2$. Let $a=x_w(w+1)$. By {prf:ref}`prop-pell-basic`(5),
$y_w(w+1)\equiv w\equiv0$ modulo $(w+1)-1=w$, so $y_w(w+1)=wz$ for some $z\in\mathbb{N}$,
and the first equation in (3) is {prf:ref}`prop-pell-basic`(1). By
{prf:ref}`prop-pell-basic`(4), $a\geq(w+1)^w>w^w\geq n^k$; in particular, $a>1$.
Let $t=2an-n^2-1$. By the remark above, $t>n^k=m$, so $t$ is a natural number. The
congruence in (3) is {prf:ref}`prop-pell-congruences`(5) for $y=n$, with $x_k(a)$
and $y_k(a)$.

Conversely, let $w,a,t,z$ be as in (3). As $w+1\geq n+1\geq2$,
{prf:ref}`thm-pell-solutions` gives $j\in\mathbb{N}$ with $a=x_j(w+1)$ and
$wz=y_j(w+1)$. Since $a>1$, $j\geq1$. By {prf:ref}`prop-pell-basic`(5),
$wz\equiv j\pmod w$, so $w\mid j$ and $j\geq w$. By {prf:ref}`prop-pell-basic`(4),
$a\geq(w+1)^j\geq(w+1)^w>w^w\geq n^k$. So $n^k<2an-n^2-1=t$, by the remark above. By
{prf:ref}`prop-pell-congruences`(5) and the congruence in (3),

$$
n^k\equiv x_k(a)-(a-n)y_k(a)\equiv m\pmod t .
$$

Both $n^k$ and $m$ are natural numbers smaller than $t$, so $m=n^k$.
:::

:::{prf:theorem} Exponentiation is Diophantine
:label: thm-matiyasevich-exponentiation

1. The set $\{(m,n,k)\in\mathbb{N}^3:m=n^k\}$ is Diophantine.
1. If $r\in\mathbb{N}$ and $f,g\colon\mathbb{N}^r\to\mathbb{N}$ are Diophantine
   functions, then the function $x\mapsto f(x)^{g(x)}$ is Diophantine.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-power-pell-criterion`, $m=n^k$ if
and only if one of three conditions on $(m,n,k)$ holds. The first two are Diophantine. In
the third one, the numbers $x_k(a)$ and $y_k(a)$ can be replaced by variables $p$ and $q$
and the additional condition that $(a,k,p,q)$ belongs to the first set of
{prf:ref}`cor-pell-diophantine`. The congruence can be written without subtraction,
as $p+qn\equiv qa+m\pmod t$. So the third condition states the existence of
$w,a,t,z,p,q\in\mathbb{N}$ with properties that are Diophantine by
{prf:ref}`prop-diophantine-arithmetic`, {prf:ref}`cor-pell-diophantine`, and
{prf:ref}`prop-diophantine-closure`(3). By
{prf:ref}`prop-diophantine-closure`(1) and (2) the set of the $(m,n,k)$ with
$m=n^k$ is Diophantine.

(2) By (1) and a permutation of the variables, the function $(n,k)\mapsto n^k$ is
Diophantine, and {prf:ref}`prop-diophantine-closure`(4) applies.
:::

:::{prf:theorem} Davis–Putnam–Robinson–Matiyasevich theorem
:label: thm-enumerable-sets-diophantine

Let $n\geq1$. A set $S\subseteq\mathbb{N}^n$ is Diophantine if and only if it is enumerable.
:::

:::{prf:proof}
Let $S$ be Diophantine, defined by the polynomial $P(X,Y)$ with $Y=(Y_1,\dots,Y_m)$. We can take $m\geq1$, since $P$ can be regarded as a
polynomial in more variables. An algorithm can search through all sequences $y\in\mathbb{N}^m$ for a solution of $P(x,y)=0$, and it stops if
and only if $x\in S$. In detail, let $P=P_1-P_2$, where $P_1$ and $P_2$ are polynomials with coefficients in $\mathbb{N}$, and consider the
encoded set $\mathbb{N}^m\times\mathbb{N}^n$ ({prf:ref}`def-standard-codings`(1)). The coordinate functions on it are primitive recursive
({prf:ref}`prop-standard-codings-products`(1)), and so are the functions $(y,x)\mapsto P_1(x,y)$ and $(y,x)\mapsto P_2(x,y)$, which are
obtained from them and from constants by additions and multiplications ({prf:ref}`prop-primitive-recursive-closure`(2) and
{prf:ref}`prop-primitive-recursive-encoded`(1)). So the set

$$
R=\{(y,x)\in\mathbb{N}^m\times\mathbb{N}^n:P_1(x,y)=P_2(x,y)\}
$$

is primitive recursive ({prf:ref}`prop-primitive-recursive-encoded`(3)), and therefore computable
({prf:ref}`prop-computable-set-closure`(1)) and enumerable ({prf:ref}`prop-enumerable-set-closure`(2)). Its projection
$\{x\in\mathbb{N}^n:(y,x)\in R\text{ for some }y\in\mathbb{N}^m\}$ is $S$, which is enumerable by {prf:ref}`cor-enumerable-image`.

Conversely, let $S$ be enumerable. We use the theorem that $S$ is *exponential Diophantine*, that is, defined as in
{prf:ref}`def-diophantine-set` with an equation in which variables may also occur in exponents. This theorem is given here without proof.
Precisely, it says that there are $m\in\mathbb{N}$ and functions $E,F\colon\mathbb{N}^{n+m}\to\mathbb{N}$, both obtained from constant
functions and coordinate functions by finitely many additions, multiplications, and exponentiations, such that, for every
$x\in\mathbb{N}^n$,

$$
x\in S\quad\text{if and only if}\quad E(x,y)=F(x,y)\text{ for some }y\in\mathbb{N}^m.
$$

Often it is stated for positive integers in the place of natural numbers. The form used here follows, if it is applied to the set of the
sequences $(x_1+1,\dots,x_n+1)$ with $x\in S$, which is enumerable by {prf:ref}`cor-enumerable-image`, and if then every variable $z$ is
replaced by $z+1$. Constant functions and coordinate functions are Diophantine, and sums and products of Diophantine functions are
Diophantine, by {prf:ref}`prop-diophantine-arithmetic`(1) and {prf:ref}`prop-diophantine-closure`(4). The same holds for powers, by
{prf:ref}`thm-matiyasevich-exponentiation`(2). So $E$ and $F$ are Diophantine functions. As the relation $u=v$ between $u,v\in\mathbb{N}$ is
Diophantine ({prf:ref}`prop-diophantine-arithmetic`(2)), the set $\{(x,y)\in\mathbb{N}^{n+m}:E(x,y)=F(x,y)\}$ is Diophantine by
{prf:ref}`prop-diophantine-closure`(3), and $S$, its projection, is Diophantine by {prf:ref}`prop-diophantine-closure`(2).
:::

:::{prf:corollary} A polynomial equation with one parameter
:label: cor-one-parameter-equation

1. Let $n\geq1$ and let $S\subseteq\mathbb{N}^n$ be enumerable. There are $s\in\mathbb{N}$ and a polynomial
   $P\in\mathbb{Z}[T_1,\dots,T_n,W_1,\dots,W_s]$ such that, for every $a\in\mathbb{N}^n$,

   $$
     a\in S\quad\text{if and only if}\quad P(a,w)=0\text{ for some }w\in\mathbb{Z}^s.
   $$
1. There are $s\in\mathbb{N}$ and a polynomial $P\in\mathbb{Z}[T,W_1,\dots,W_s]$ such that the set

   $$
     \{a\in\mathbb{N}:P(a,w)=0\text{ for some }w\in\mathbb{Z}^s\}
   $$

   is enumerable and not computable.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-enumerable-sets-diophantine`, $S$ is Diophantine. Let it be defined, as in {prf:ref}`def-diophantine-set`, by the
polynomial $Q(T,Y)$ with $T=(T_1,\dots,T_n)$ and $Y=(Y_1,\dots,Y_m)$, so that $a\in S$ if and only if $Q(a,y)=0$ for some
$y\in\mathbb{N}^m$. Let $s=4m$, and let $P$ be obtained from $Q$ by the substitution of $W_{4i-3}^2+W_{4i-2}^2+W_{4i-1}^2+W_{4i}^2$ for
$Y_i$, for $i=1,\dots,m$. If $a\in S$ and $Q(a,y)=0$ with $y\in\mathbb{N}^m$, then every $y_i$ is a sum of four squares of integers by
{prf:ref}`thm-lagrange-four-squares`, so $P(a,w)=0$ for some $w\in\mathbb{Z}^s$. Conversely, if $P(a,w)=0$ with $w\in\mathbb{Z}^s$, then the
numbers $y_i=w_{4i-3}^2+w_{4i-2}^2+w_{4i-1}^2+w_{4i}^2$ are natural numbers with $Q(a,y)=0$, so $a\in S$.

(2) By {prf:ref}`thm-halting-problem` there is a set $S\subseteq\mathbb{N}$ that is enumerable and not computable. Apply (1) to it, with
$n=1$.
:::

:::{prf:remark} Enumerable sets and Hilbert's tenth problem
:label: rem-enumerable-diophantine

There are enumerable subsets of $\mathbb{N}$ that are not computable ({prf:ref}`thm-halting-problem`), and by
{prf:ref}`thm-enumerable-sets-diophantine` they are Diophantine. So there is no algorithm that decides for every polynomial with integer
coefficients whether it has a zero in natural numbers. Hilbert's tenth problem, which asks for such an algorithm for zeros in integers, has
a negative answer as well: if $P$ is a polynomial as in {prf:ref}`cor-one-parameter-equation`(2), no algorithm decides for every
$a\in\mathbb{N}$ whether the polynomial $P(a,W_1,\dots,W_s)$ has a zero in integers. The proof of {prf:ref}`thm-enumerable-sets-diophantine`
uses that exponentiation is Diophantine ({prf:ref}`thm-matiyasevich-exponentiation`). For exponentiation to be Diophantine it is enough that
some Diophantine relation has exponential growth, that is, that there is a Diophantine set $D\subseteq\mathbb{N}^2$ such that $u\geq1$ and
$v\leq u^u$ for all $(u,v)\in D$, and such that for every $k\in\mathbb{N}$ there is $(u,v)\in D$ with $v>u^k$.
:::

% history

In the address to the congress in Paris in 1900 Hilbert asked, as the tenth of a list of problems, for a procedure that decides in finitely
many steps whether a polynomial equation with integer coefficients is solvable in integers {cite:p}`Hilbert1900`. That there is none was
proved in 1970, in steps due to Davis, Robinson, Putnam, and Matiyasevich. Around 1950 Davis conjectured that every enumerable set is
Diophantine, and came close to it with a representation in which a single bounded universal quantifier is needed besides the existential
ones {cite:p}`Davis1953`. At the same time Robinson studied the sets that existential formulas define in arithmetic, and showed that
exponentiation is Diophantine if some Diophantine relation has exponential growth {cite:p}`Robinson1952`. In 1961 Davis, Putnam, and
Robinson proved that every enumerable set is exponential Diophantine {cite:p}`DavisPutnamRobinson1961`. The last step is
{prf:ref}`thm-matiyasevich-exponentiation`(1), which Matiyasevich announced in 1970 {cite:p}`Matiyasevich1970` and proved in full in 1971
(Theorem 2, p. 23 of {cite}`Matijasevic1971`). The theorem that the enumerable sets are the Diophantine ones
({prf:ref}`thm-enumerable-sets-diophantine`) is often named after all four. The announcement also contains an equation with one parameter
like those of {prf:ref}`cor-one-parameter-equation`(2), but for solutions in positive integers: there is a polynomial $D$ of degree $5$ with
integer coefficients such that no algorithm decides from $n$ whether the equation $D(y_1,\dots,y_k)=n$ has a solution (p. 280 of
{cite}`Matiyasevich1970`).

Matiyasevich lets the variables range over the positive integers. The full proof has a structure similar to that of the text. It first
shows, with the Fibonacci numbers $\varphi_n$ and the solutions of the equations $x^2-mxy+y^2=1$, that the relation $v=\varphi_{2u}$ is
Diophantine; as this relation has exponential growth, this completes the proof already in the announcement (pp. 279 and 282 of
{cite}`Matiyasevich1970`). It then shows that the graphs of sequences defined by a linear recurrence are Diophantine, and notes that the
sequences of the solutions of the Pell equation are of this kind (Theorem 3 and p. 26 of {cite}`Matijasevic1971`). An account of the whole
solution by Davis uses the Pell equation from the beginning {cite:p}`Davis1973`. The proof of {prf:ref}`thm-matiyasevich-exponentiation` in
the text is that of Davis, in the form in which Carneiro formalised it {cite:p}`Carneiro2018`. Davis's account also contains a complete
proof of {prf:ref}`thm-enumerable-sets-diophantine`, for positive integers (Theorem 8.1, p. 264 of {cite}`Davis1973`). The text deduces this
theorem, as Matiyasevich does (pp. 4–5 of {cite}`Matijasevic1971`), from the theorem of 1961 on exponential Diophantine sets (p. 427 of
{cite}`DavisPutnamRobinson1961`).

The definition of Diophantine sets, {prf:ref}`thm-enumerable-sets-diophantine`, and the passage from natural numbers to integers by sums of
four squares are also in Downey's book (Definition 4.3.7 and Theorems 4.3.9 and 4.3.10, pp. 98–99 of {cite}`Downey2024`).

% formalisation-note

The statements on this page up to {prf:ref}`thm-matiyasevich-exponentiation` are formalised in Mathlib, in the files
`Mathlib/NumberTheory/Dioph.lean` and `Mathlib/NumberTheory/PellMatiyasevic.lean` (by Mario Carneiro).
{prf:ref}`thm-enumerable-sets-diophantine` and {prf:ref}`cor-one-parameter-equation` are not formalised there; the solution of Hilbert's
tenth problem is mentioned as an aim. Tau Ceti shows in `TauCeti/NumberTheory/Dioph/NormalForm.lean` that finitely many auxiliary variables
suffice in the definition of Mathlib, so that it agrees with {prf:ref}`def-diophantine-set`, and in `TauCeti/NumberTheory/Dioph/Beta.lean`
that Gödel's function $\beta$ ({prf:ref}`def-goedel-beta-function`), which encodes finite sequences, is Diophantine. This is a step towards
{prf:ref}`thm-enumerable-sets-diophantine`, which is not in Tau Ceti.
