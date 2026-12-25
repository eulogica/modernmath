(sec-partial-recursive)=
# Partial recursive functions

The partial recursive functions are obtained from the initial functions by
composition, primitive recursion, and unbounded search for a least number. An unbounded
search may fail, so the functions are partial, that is, they need not be defined
everywhere; those that are defined everywhere are the computable functions
({prf:ref}`def-partial-recursive` and {prf:ref}`def-computable-function`,
{prf:ref}`prop-partial-recursive-closure`). They are the same as the partial
functions computed by Turing machines ([](#sec-turing-machines)). The main
point of the theory is that their definitions can be coded by numbers. Each number $e$
is the index of a partial recursive function $\varphi_e$
({prf:ref}`def-recursive-index`), every partial recursive function has an index
({prf:ref}`thm-index-existence`), and the evaluation of $\varphi_e(x)$ with a bound
$s$ on the computation is a primitive recursive function of $e$, $s$, and $x$
({prf:ref}`def-stage-evaluation`, {prf:ref}`prop-stage-evaluation-basic`,
and {prf:ref}`thm-stage-evaluation-primitive-recursive`). It follows that
$\varphi_e(x)$ is a partial recursive function of $e$ and $x$, the universal function
({prf:ref}`thm-universal-function`), and that every partial recursive function has
a normal form with one unbounded search ({prf:ref}`thm-kleene-normal-form` and
{prf:ref}`prop-search-total-functions`). Indices can be handled effectively:
functions defined by recursion on indices are primitive recursive
({prf:ref}`prop-recursion-on-indices`), definition by cases with partial
branches is allowed ({prf:ref}`prop-partial-recursive-cases`), the $s$-$m$-$n$
theorem computes an index of a function from its parameters ({prf:ref}`thm-smn` and
{prf:ref}`cor-smn-parameters`), and the recursion theorem gives functions that
use their own index ({prf:ref}`thm-recursion-theorem`). As an example, the
Ackermann function is computable ({prf:ref}`prop-ackermann-computable`).

On this page $\mathbb{N}=\{0,1,2,\dots\}$, $\bar x$ stands for a tuple
$(x_1,\dots,x_n)$ with $n\geq0$, and $\langle\cdot,\cdot\rangle$, $(z)_0$, $(z)_1$, and
$\langle x_1,\dots,x_n\rangle$ are the pairing function, its components and the codes
of tuples of {prf:ref}`def-pairing-function`. Encoded sets, their codings
$x\mapsto\ulcorner x\urcorner$, and primitive recursive functions between them are
those of {prf:ref}`def-primitive-recursive`; products, disjoint unions
$X\sqcup Y$, the sets $X_\uparrow=X\cup\{\uparrow\}$, and the sets $X^{<\mathbb{N}}$ of
finite sequences have the codings of {prf:ref}`def-standard-codings`. A
*partial function* $f\colon\subseteq X\to Y$ is a function from a subset of $X$,
its *domain* $\operatorname{dom}(f)$, to $Y$. For $x\in X$, $f(x)\downarrow$
means $x\in\operatorname{dom}(f)$ and $f(x)\uparrow$ means
$x\notin\operatorname{dom}(f)$. The function is *total* if
$\operatorname{dom}(f)=X$. An expression built from partial functions is defined if
all its parts are defined, and $a\simeq b$ means that the expressions $a$ and $b$ are
both undefined, or both defined and equal. An equation $a=b$ says that both sides are
defined and equal, unless $a$ and $b$ range over a set $X_\uparrow$. For a partial
function $g\colon\subseteq\mathbb{N}\to\mathbb{N}$, $\mu y\,(g(y)=0)$ is the least $y$
such that $g(y)=0$ and $g(i)\downarrow$ for all $i<y$; it is undefined if there is no
such $y$.

(sec-partial-recursive-closure)=
## Definition and closure properties

:::{prf:definition} Partial recursive function
:label: def-partial-recursive

The class of *partial recursive functions* is the smallest class $\mathcal{P}$ of
partial functions $f\colon\subseteq\mathbb{N}^n\to\mathbb{N}$, $n\in\mathbb{N}$, with
the following properties.

1. $\mathcal{P}$ contains the function of $0$ variables with value $0$, the
   successor function $x\mapsto x+1$, and the projections $(x_1,\dots,x_n)\mapsto x_i$,
   for $1\leq i\leq n$.
1. *Composition*: if $g\colon\subseteq\mathbb{N}^m\to\mathbb{N}$ and
   $h_1,\dots,h_m\colon\subseteq\mathbb{N}^n\to\mathbb{N}$ are in $\mathcal{P}$,
   $m,n\geq0$, then so is the function $f$ with
   $f(\bar x)\simeq g(h_1(\bar x),\dots,h_m(\bar x))$. Its value is defined if all
   $h_j(\bar x)$ are defined and $g$ is defined at $(h_1(\bar x),\dots,h_m(\bar x))$.
1. *Primitive recursion*: if $g\colon\subseteq\mathbb{N}^n\to\mathbb{N}$ and
   $h\colon\subseteq\mathbb{N}^{n+2}\to\mathbb{N}$ are in $\mathcal{P}$, $n\geq0$, then
   so is the function $f\colon\subseteq\mathbb{N}^{n+1}\to\mathbb{N}$ with
   $$
   f(0,\bar x)\simeq g(\bar x),\qquad f(y+1,\bar x)\simeq h(y,f(y,\bar x),\bar x).
   $$
1. *Search*, or *$\mu$-recursion*: if
   $g\colon\subseteq\mathbb{N}^{n+1}\to\mathbb{N}$ is in $\mathcal{P}$, $n\geq0$, then
   so is the function $f\colon\subseteq\mathbb{N}^n\to\mathbb{N}$ with
   $f(\bar x)\simeq\mu y\,(g(y,\bar x)=0)$. Its value is the least $y$ with
   $g(y,\bar x)=0$, provided that $g(i,\bar x)\downarrow$ for all $i<y$.

Let $X_1,\dots,X_n$ and $Y$ be encoded sets. A partial function
$f\colon\subseteq X_1\times\dots\times X_n\to Y$ is *partial recursive* if there
is a partial recursive function $F\colon\subseteq\mathbb{N}^n\to\mathbb{N}$ with
$$
F(\ulcorner x_1\urcorner,\dots,\ulcorner x_n\urcorner)\simeq
\ulcorner f(x_1,\dots,x_n)\urcorner
\quad\text{for all } x_1\in X_1,\dots,x_n\in X_n .
$$
If every $X_i$ and $Y$ are $\mathbb{N}$ with the coding $\ulcorner n\urcorner=n$, this
is the notion defined first.
:::

:::{prf:definition} Computable function
:label: def-computable-function

Let $X_1,\dots,X_n$ and $Y$ be encoded sets, for instance $\mathbb{N}$. A function
$f\colon X_1\times\dots\times X_n\to Y$ is *computable*, or *total
recursive*, if it is partial recursive as a partial function with domain
$X_1\times\dots\times X_n$.
:::

The computable functions on $\mathbb{N}$ can also be defined without partial functions, with
$\mu$-recursion restricted to functions $g$ such that for every $\bar x$ there is a
$y$ with $g(y,\bar x)=0$. This gives the same class.

:::{prf:proposition} Closure properties
:label: prop-partial-recursive-closure

Let $X,Y,Z$ be encoded sets.

1. Every primitive recursive function is computable. The partial function $X\to Y$
   with empty domain is partial recursive. A partial function $f\colon\subseteq X\to Y$
   is partial recursive if and only if the partial function $\mathbb{N}\to\mathbb{N}$
   that maps $\ulcorner x\urcorner$ to $\ulcorner f(x)\urcorner$, for
   $x\in\operatorname{dom}(f)$, and is undefined at all other numbers is partial
   recursive.
1. If $h_1\colon\subseteq X\to Y_1,\dots,h_m\colon\subseteq X\to Y_m$ and
   $g\colon\subseteq Y_1\times\dots\times Y_m\to Z$ are partial recursive, where
   $Y_1,\dots,Y_m$ are encoded sets, then so is the partial function
   $x\mapsto g(h_1(x),\dots,h_m(x))$. If $h_1,\dots,h_m$ and $g$ are computable, then
   it is computable. A partial function on $X_1\times\dots\times X_n$ is partial
   recursive as a function of $n$ variables if and only if it is partial recursive as a
   function of one variable in the encoded set $X_1\times\dots\times X_n$.
1. If $g\colon\subseteq X\to Y$ and
   $h\colon\subseteq\mathbb{N}\times Y\times X\to Y$ are partial recursive, so is the
   partial function $f\colon\subseteq\mathbb{N}\times X\to Y$ with $f(0,x)\simeq g(x)$
   and $f(n+1,x)\simeq h(n,f(n,x),x)$. If $g$ and $h$ are computable, so is $f$.
1. If $c\colon X\to\mathbb{N}$ and $g,h\colon X\to Y$ are computable, so is the
   function with value $g(x)$ if $c(x)=0$ and $h(x)$ if $c(x)\geq1$.
1. If $h\colon X\times Y^{<\mathbb{N}}\to Y$ is computable, so is the function
   $f\colon\mathbb{N}\times X\to Y$ with $f(n,x)=h(x,(f(0,x),\dots,f(n-1,x)))$.
1. If $g\colon\subseteq\mathbb{N}\times X\to\mathbb{N}$ is partial recursive, so is
   the partial function $x\mapsto\mu n\,(g(n,x)=0)$ from $X$ to $\mathbb{N}$.
1. Let $h\colon\mathbb{N}\times X\to Y_\uparrow$ be computable. The partial
   function $f\colon\subseteq X\to Y$ with $f(x)=h(n,x)$, where $n$ is the least number
   with $h(n,x)\neq{\uparrow}$, and $f(x)\uparrow$ if there is no such $n$, is partial
   recursive.
1. Let $f\colon\subseteq X\to Y\sqcup X$ be partial recursive. The partial function
   $f^\infty\colon\subseteq X\to Y$ with $f^\infty(x)=y$ if there are $k\geq0$ and
   $x_0=x,x_1,\dots,x_k\in X$ such that $f(x_i)=x_{i+1}$ for $i<k$ and $f(x_k)=y\in Y$,
   and $f^\infty(x)\uparrow$ if there are none, is partial recursive.
:::

:::{prf:proof}
For a partial recursive function $f$ between encoded sets, $F$ denotes a partial
recursive function on numbers with
$F(\ulcorner x\urcorner)\simeq\ulcorner f(x)\urcorner$ for all elements $x$ (with
several arguments if $f$ has several variables), and $G$, $H$, $H_j$, and $C$
correspond in the same way to $g$, $h$, $h_j$, and $c$.

(1) The class of total functions in $\mathcal{P}$ contains the initial functions, and
it is closed under composition and primitive recursion, as these operations mean the
same for total functions in {prf:ref}`def-primitive-recursive`
and {prf:ref}`def-partial-recursive`. So it contains the primitive recursive functions on
$\mathbb{N}$, and the statement for encoded sets follows. The function
$\bar x\mapsto\mu y\,(1=0)$ is partial recursive and has empty domain. Let
$f\colon\subseteq X\to Y$ be given by $F$. The function
$\lambda(n)\simeq\mu y\,(1\mathbin{\dot-}\chi(n)=0)$, where $\chi$ is the
characteristic function of $\ulcorner X\urcorner$, has value $0$ on
$\ulcorner X\urcorner$ and is undefined elsewhere. So $n\mapsto F(n)+\lambda(n)$ is
the function described in the last sentence of (1). Conversely, if that function is
partial recursive, it can be taken as $F$.

(2) The composite is given by $n\mapsto G(H_1(n),\dots,H_m(n))$, and it is total if
$h_1,\dots,h_m$ and $g$ are. For the last sentence, if $F$ gives the function as a
function of $n$ variables, then $m\mapsto F(p_1(m),\dots,p_n(m))$ gives it as a
function of one variable, where $p_1,\dots,p_n\colon\mathbb{N}\to\mathbb{N}$ are the
primitive recursive functions with $p_i(\langle m_1,\dots,m_n\rangle)=m_i$.
Conversely, if $F'$ gives it as a function of one variable, then
$(m_1,\dots,m_n)\mapsto F'(\langle m_1,\dots,m_n\rangle)$ gives it as a function of
$n$ variables.

(3) Let $F(0,m)\simeq G(m)$ and $F(n+1,m)\simeq H(n,F(n,m),m)$. By induction on $n$,
$F(n,\ulcorner x\urcorner)\simeq\ulcorner f(n,x)\urcorner$ for all $x\in X$. If $g$
and $h$ are total, so is $f$, by induction on $n$.

(4) The function $\mathbb{N}\times Y\times Y\to Y$ that maps $(n,u,v)$ to $u$ if $n=0$
and to $v$ if $n\geq1$ is primitive recursive
({prf:ref}`prop-primitive-recursive-encoded`(3)), and (2) applies.

(5) Let $v(n,x)=(f(0,x),\dots,f(n-1,x))$. Then $v(0,x)=()$ and
$v(n+1,x)=v(n,x)^\frown(h(x,v(n,x)))$, so $v$ is computable by (2), (3), and
{prf:ref}`prop-finite-sequences-primitive-recursive`(4). So is
$f(n,x)=h(x,v(n,x))$.

(6) The function is given by $m\mapsto\mu n\,(G(n,m)=0)$.

(7) The code $H(n,\ulcorner x\urcorner)$ of $h(n,x)$ in $Y_\uparrow$ is $0$ if
$h(n,x)={\uparrow}$ and $\ulcorner y\urcorner+1$ if $h(n,x)=y\in Y$. Let
$N(m)\simeq\mu n\,(1\mathbin{\dot-}H(n,m)=0)$. Then $f$ is given by
$m\mapsto H(N(m),m)\mathbin{\dot-}1$.

(8) The codes of the elements of $Y$ in $Y\sqcup X$ are even and those of the elements
of $X$ are odd. Let $S(0,m)=2m+1$ and $S(k+1,m)\simeq F(\lfloor S(k,m)/2\rfloor)$, let
$r(n)=n\mathbin{\dot-}2\lfloor n/2\rfloor$, and let $N(m)\simeq\mu k\,(r(S(k,m))=0)$.
Let $x\in X$ and $m=\ulcorner x\urcorner$, and let $x_0=x$, $x_{i+1}=f(x_i)$ as long
as these are defined and belong to $X$. If $x_i$ is defined, then $S(i,m)$ is the code
of $x_i\in X$ in $Y\sqcup X$, an odd number. If $f(x_k)=y\in Y$, then
$S(k+1,m)=2\ulcorner y\urcorner$. So $N(m)=k+1$ and
$\lfloor S(N(m),m)/2\rfloor=\ulcorner y\urcorner$ in this case. If $f(x_k)\uparrow$,
then $S(k+1,m)\uparrow$ and $N(m)\uparrow$. If all $x_i$, $i\in\mathbb{N}$, are
defined, then all $S(i,m)$ are odd and $N(m)\uparrow$. So $f^\infty$ is given by
$m\mapsto\lfloor S(N(m),m)/2\rfloor$.
:::

(sec-recursive-indices)=
## Indices

:::{prf:definition} Index
:label: def-recursive-index

For $e\in\mathbb{N}$ the partial function
$\varphi_e\colon\subseteq\mathbb{N}\to\mathbb{N}$ is defined by recursion on $e$ as
follows, for all $a,b,x,y,z,m\in\mathbb{N}$.

1. $\varphi_0(z)=0$, $\varphi_1(z)=z+1$, $\varphi_2(z)=(z)_0$, and
   $\varphi_3(z)=(z)_1$.
1. If $e=4\langle a,b\rangle+4$, then
   $\varphi_e(z)\simeq\langle\varphi_a(z),\varphi_b(z)\rangle$.
1. If $e=4\langle a,b\rangle+5$, then
   $\varphi_e(\langle x,0\rangle)\simeq\varphi_a(x)$ and $\varphi_e(\langle
  x,y+1\rangle)\simeq \varphi_b(\langle x,\langle y,\varphi_e(\langle
  x,y\rangle)\rangle\rangle)$.
1. If $e=4\langle a,b\rangle+6$, then $\varphi_e(z)\simeq\varphi_a(\varphi_b(z))$.
1. If $e=4a+7$, then $\varphi_e(\langle x,m\rangle)$ is the least $n\geq m$ such
   that $\varphi_a(\langle x,n\rangle)=0$ and $\varphi_a(\langle x,i\rangle)\downarrow$
   for all $i$ with $m\leq i<n$; it is undefined if there is no such $n$.

As the pairing function is a bijection with $a,b\leq\langle a,b\rangle$
({prf:ref}`prop-pairing-function-basic`), every $e\geq4$ has exactly one of the
forms in (2) to (5), and $a,b<e$ there. The number $e$ is an *index* of
$\varphi_e$. For $n\geq1$ the partial function of $n$ variables with index $e$ is
$$
\varphi_e(x_1,\dots,x_n)\simeq\varphi_e(\langle x_1,\dots,x_n\rangle).
$$
:::

An index is a program written as a number. Other systems of indices come from other models of
computation, for instance from Turing machines; they lead to the same theorems. The next
statement says that functions defined by recursion on indices are as simple as the operations
that define them.

:::{prf:proposition} Recursion on indices
:label: prop-recursion-on-indices

Let $X$ and $Y$ be encoded sets, and let $g_i\colon X\to Y$ for $i<4$, $p_j\colon
X\times\mathbb{N}\times\mathbb{N}\times Y\times Y\to Y$ for $j<3$, and
$q\colon X\times\mathbb{N}\times Y\to Y$ be functions. Let
$f\colon\mathbb{N}\times X\to Y$ be the function such that for all $x\in X$ and
$a,b\in\mathbb{N}$
$$
\begin{aligned}
f(i,x)&=g_i(x) && \text{for } i<4,\\
f(4\langle a,b\rangle+4+j,x)&=p_j(x,a,b,f(a,x),f(b,x)) && \text{for } j<3,\\
f(4a+7,x)&=q(x,a,f(a,x)).
\end{aligned}
$$
If all functions $g_i$, $p_j$, and $q$ are primitive recursive, then so is $f$. If they
are computable, then so is $f$.
:::

:::{prf:proof}
For $e\geq4$ let $c(e)=\lfloor(e-4)/4\rfloor$. By
{prf:ref}`prop-pairing-function-basic`(4), $(c(e))_0$, $(c(e))_1$, and $c(e)$
are smaller than $e$. So the equations define $f(e,x)$ by strong induction on $e$. Let
$y_0$ be a fixed element of $Y$; if $Y$ is empty, then so is $X$ and there is nothing
to prove. For $t\in Y^{<\mathbb{N}}$ and $x\in X$ define $h(x,t)$ as follows, where
$e=|t|$, $c=c(e)$, $a=(c)_0$, $b=(c)_1$, and a term $t(i)$ with $i\geq|t|$ is read as
$y_0$:
$$
h(x,t)=
\begin{cases}
g_e(x) & \text{if } e<4,\\
p_j(x,a,b,t(a),t(b)) & \text{if } e=4c+4+j,\ j<3,\\
q(x,c,t(c)) & \text{if } e=4c+7.
\end{cases}
$$
Then $f(e,x)=h(x,(f(0,x),\dots,f(e-1,x)))$ for all $e$ and $x$. If the given functions
are primitive recursive, so is $h$, by
{prf:ref}`prop-finite-sequences-primitive-recursive`(2)
and {prf:ref}`prop-primitive-recursive-encoded`(1),(3), and so is $f$, by
{prf:ref}`prop-course-of-values-recursion`. If they are computable, use
{prf:ref}`prop-partial-recursive-closure`(2),(4),(5) instead.
:::

:::{prf:theorem} Existence of indices
:label: thm-index-existence

1. For every $e\in\mathbb{N}$ the partial function
   $\varphi_e\colon\subseteq\mathbb{N}\to\mathbb{N}$ is partial recursive.
1. Let $n\geq1$ and let $f\colon\subseteq\mathbb{N}^n\to\mathbb{N}$ be partial
   recursive. There is an $e\in\mathbb{N}$ with $f(\bar x)\simeq\varphi_e(\bar x)$ for
   all $\bar x\in\mathbb{N}^n$.
:::

:::{prf:proof}
(1) By strong induction on $e$. For $e<4$ the function $\varphi_e$ is primitive
recursive, and $4\langle a,b\rangle+4$ and $4\langle a,b\rangle+6$ are indices of
composites of $\varphi_a$, $\varphi_b$, and the pairing function. If
$e=4\langle a,b\rangle+5$, let $k(0,x)\simeq\varphi_a(x)$ and
$k(y+1,x)\simeq\varphi_b(\langle x,\langle y,k(y,x)\rangle\rangle)$. Then $k$ is
partial recursive and $\varphi_e(z)\simeq k((z)_1,(z)_0)$. If $e=4a+7$, then
$$
\varphi_e(z)\simeq(z)_1+\mu j\,\bigl(\varphi_a(\langle(z)_0,(z)_1+j\rangle)=0\bigr),
$$
which is partial recursive.

(2) Let $\mathcal{V}=\{\varphi_e:e\in\mathbb{N}\}$. By
{prf:ref}`def-recursive-index`, $\mathcal{V}$ contains the functions $0$, $z+1$,
$(z)_0$, and $(z)_1$, and it contains, with $f$ and $g$, the partial functions $k$
given by each of the following formulas:

1. $k(z)\simeq\langle f(z),g(z)\rangle$;
1. $k(\langle x,0\rangle)\simeq f(x)$ and $k(\langle x,y+1\rangle)\simeq g(\langle
  x,\langle y,k(\langle x,y\rangle)\rangle\rangle)$;
1. $k(z)\simeq f(g(z))$;
1. $k(\langle x,m\rangle)$ is the least $n\geq m$ with $f(\langle x,n\rangle)=0$
   and $f(\langle x,i\rangle)\downarrow$ for $m\leq i<n$.

So $\mathcal{V}$ contains the class $\mathcal{U}$ of
{prf:ref}`prop-primitive-recursive-unary`, that is, every primitive recursive
function $\mathbb{N}\to\mathbb{N}$.

*Claim.* For every $n\geq0$ and every partial recursive
$f\colon\subseteq\mathbb{N}^n\to\mathbb{N}$ there is a $u\in\mathcal{V}$ with
$u(\langle\bar x\rangle)\simeq f(\bar x)$ for all $\bar x\in\mathbb{N}^n$.

For $n\geq1$ the claim gives the second statement of the theorem. The class of
functions with the property in the claim is shown to have the closure properties of
{prf:ref}`def-partial-recursive`. For the function $0$ of $0$ variables take the
constant function $0$. For the successor function and the projections, which are
primitive recursive, take the primitive recursive function $u$ of
{prf:ref}`prop-primitive-recursive-unary`(2).

*Composition.* Let $f(\bar x)\simeq g(h_1(\bar x),\dots,h_m(\bar x))$, and let
$u_g,v_1,\dots,v_m\in\mathcal{V}$ be functions for $g,h_1,\dots,h_m$. By the first
formula, applied $m-1$ times, $v(z)\simeq\langle v_1(z),\dots,v_m(z)\rangle$ belongs
to $\mathcal{V}$; for $m=0$ it is the constant function $0$. It is defined at $z$ if
and only if all $v_j(z)$ are defined. So $u(z)\simeq u_g(v(z))$ is as required.

*Primitive recursion.* Let $f(0,\bar x)\simeq g(\bar x)$ and
$f(y+1,\bar x)\simeq h(y,f(y,\bar x),\bar x)$ with $\bar x\in\mathbb{N}^n$, and let
$u_g,u_h\in\mathcal{V}$ be functions for $g$ and $h$. There are primitive recursive
functions $p,q\colon\mathbb{N}\to\mathbb{N}$ with $p(\langle\langle\bar
x\rangle,\langle y,r\rangle\rangle)=\langle y,r,\bar x\rangle$ and $q(\langle y,\bar
x\rangle)=\langle\langle\bar x\rangle,y\rangle$ for all $y,r\in\mathbb{N}$ and
$\bar x\in\mathbb{N}^n$. Indeed, take
$p(z)=\langle((z)_1)_0,\langle((z)_1)_1,(z)_0\rangle\rangle$ and
$q(z)=\langle(z)_1,(z)_0\rangle$ if $n\geq1$, and $p(z)=(z)_1$ and
$q(z)=\langle0,z\rangle$ if $n=0$. Let $k\in\mathcal{V}$ be given by the second
formula from $u_g$ and $u_h\circ p$, in place of $f$ and $g$. By induction on $y$,
$k(\langle\langle\bar x\rangle,y\rangle)\simeq f(y,\bar x)$. So $u=k\circ q$ is as
required.

*Search.* Let $f(\bar x)\simeq\mu y\,(g(y,\bar x)=0)$ with
$\bar x\in\mathbb{N}^n$, let $u_g\in\mathcal{V}$ be a function for $g$, and let $q'$
be a primitive recursive function with $q'(\langle\langle\bar
x\rangle,y\rangle)=\langle y,\bar x\rangle$: take $q'(z)=\langle(z)_1,(z)_0\rangle$ if
$n\geq1$ and $q'(z)=(z)_1$ if $n=0$. Let $k\in\mathcal{V}$ be given by the last
formula from $u_g\circ q'$, in place of $f$. Then
$k(\langle\langle\bar x\rangle,0\rangle)\simeq f(\bar x)$, so
$u(z)\simeq k(\langle z,0\rangle)$ is as required.
:::

By {prf:ref}`thm-index-existence` there are only countably many partial recursive
functions, so there are uncountably many functions $\mathbb{N}\to\mathbb{N}$ that are
not computable.

(sec-kleene-normal-form)=
## Stages, universal functions, and the normal form

:::{prf:definition} Evaluation at a stage
:label: def-stage-evaluation

For $e,s,x\in\mathbb{N}$ the value $\varphi_{e,s}(x)\in\mathbb{N}_\uparrow=
\mathbb{N}\cup\{\uparrow\}$ of $\varphi_e$ at $x$ *computed by stage* $s$ is
defined by recursion on $s$ and, for given $s$, by recursion on $e$. If $x\geq s$,
then $\varphi_{e,s}(x)={\uparrow}$; in particular $\varphi_{e,0}(x)={\uparrow}$. If
$x<s$, let $s=t+1$ and let $\varphi_{e,s}(x)$ be given by the following formulas, in
which an expression with an undefined part has the value $\uparrow$.

1. $\varphi_{0,s}(x)=0$, $\varphi_{1,s}(x)=x+1$, $\varphi_{2,s}(x)=(x)_0$, and
   $\varphi_{3,s}(x)=(x)_1$.
1. If $e=4\langle a,b\rangle+4$, then
   $\varphi_{e,s}(x)=\langle\varphi_{a,s}(x),\varphi_{b,s}(x)\rangle$.
1. If $e=4\langle a,b\rangle+5$, then $\varphi_{e,s}(x)=\varphi_{a,s}(v)$ for
   $x=\langle v,0\rangle$, and $\varphi_{e,s}(x)= \varphi_{b,s}(\langle v,\langle
  y,\varphi_{e,t}(\langle v,y\rangle)\rangle\rangle)$ for $x=\langle v,y+1\rangle$.
1. If $e=4\langle a,b\rangle+6$, then
   $\varphi_{e,s}(x)=\varphi_{a,s}(\varphi_{b,s}(x))$.
1. If $e=4a+7$ and $x=\langle v,m\rangle$, let $w=\varphi_{a,s}(x)$. If $w=0$, then
   $\varphi_{e,s}(x)=m$. If $w\in\mathbb{N}$ and $w\geq1$, then
   $\varphi_{e,s}(x)=\varphi_{e,t}(\langle v,m+1\rangle)$. If $w={\uparrow}$, then
   $\varphi_{e,s}(x)={\uparrow}$.

We write $\varphi_{e,s}(x)\downarrow$ if $\varphi_{e,s}(x)\neq{\uparrow}$.
:::

The stage bounds the arguments and the number of nested steps of recursion and search.
One can also take the number of steps of a Turing machine, and bound the index, the argument,
and the value by the stage; the properties in the
next proposition are the same.

:::{prf:proposition}
:label: prop-stage-evaluation-basic

Let $e,s,t,x,y\in\mathbb{N}$.

1. If $\varphi_{e,s}(x)\downarrow$, then $x<s$.
1. If $\varphi_{e,s}(x)=y$ and $s\leq t$, then $\varphi_{e,t}(x)=y$.
1. $\varphi_e(x)=y$ if and only if there is an $s\in\mathbb{N}$ with
   $\varphi_{e,s}(x)=y$.
:::

:::{prf:proof}
(1) This holds by definition.

(2) It suffices to treat $t=s+1$. By induction on $s$ we show that, for all $e,x,y$,
if $\varphi_{e,s}(x)=y$, then $\varphi_{e,s+1}(x)=y$. For $s=0$ the hypothesis never
holds. Suppose that the claim holds for $s$, and prove it for $s+1$ by strong
induction on $e$. Let $\varphi_{e,s+1}(x)=y$. Then $x<s+1<s+2$, so both
$\varphi_{e,s+1}(x)$ and $\varphi_{e,s+2}(x)$ are given by the formulas of
{prf:ref}`def-stage-evaluation`. The formula for $\varphi_{e,s+1}(x)$ uses
values $\varphi_{a,s+1}(z)$ and $\varphi_{b,s+1}(z)$ with $a,b<e$, and values
$\varphi_{e,s}(z)$, and all values that it uses are defined, since
$\varphi_{e,s+1}(x)$ is. By the induction hypothesis on $e$,
$\varphi_{a,s+2}(z)=\varphi_{a,s+1}(z)$ and $\varphi_{b,s+2}(z)=\varphi_{b,s+1}(z)$
for these values, and by the induction hypothesis on $s$,
$\varphi_{e,s+1}(z)=\varphi_{e,s}(z)$. So the formula for $\varphi_{e,s+2}(x)$ gives
the same value $y$.

(3) First we show that $\varphi_{e,s}(x)=y$ implies $\varphi_e(x)=y$, by induction on
$s$ and, for given $s$, by strong induction on $e$. The formulas (1) to (4) of
{prf:ref}`def-stage-evaluation` correspond to the formulas of
{prf:ref}`def-recursive-index`, so the claim for the values used gives the claim
for $\varphi_{e,s}(x)$. Let $e=4a+7$, $x=\langle v,m\rangle$, and $s=t+1$. If
$\varphi_{a,s}(\langle v,m\rangle)=0$ and $y=m$, then
$\varphi_a(\langle v,m\rangle)=0$, so $\varphi_e(x)=m$. Otherwise
$\varphi_{a,s}(\langle v,m\rangle)\geq1$ and $y=\varphi_{e,t}(\langle v,m+1\rangle)$,
so $\varphi_a(\langle v,m\rangle)$ is defined and not $0$, and
$y=\varphi_e(\langle v,m+1\rangle)$ is the least $n\geq m+1$ with
$\varphi_a(\langle v,n\rangle)=0$ and $\varphi_a(\langle v,i\rangle)\downarrow$ for
$m+1\leq i<n$. Hence $y$ is also the number required for $m$, that is,
$y=\varphi_e(x)$.

Now we show by strong induction on $e$ that $\varphi_e(x)=y$ implies
$\varphi_{e,s}(x)=y$ for some $s$. By (2) the same then holds for all larger $s$. So
if finitely many values of functions $\varphi_a$ with $a<e$ are given, there is one
stage at which all of them are computed, and the stage can be taken larger than any
given number.

If $e<4$, take $s=x+1$. If $e=4\langle a,b\rangle+4$, take $s>x$ such that
$\varphi_a(x)$ and $\varphi_b(x)$ are computed by stage $s$. If
$e=4\langle a,b\rangle+6$, take $s>x$ such that $z=\varphi_b(x)$ and $\varphi_a(z)$
are computed by stage $s$.

Let $e=4\langle a,b\rangle+5$. For $x=\langle v,n\rangle$ we use induction on $n$. If
$n=0$, take $s>x$ such that $\varphi_a(v)$ is computed by stage $s$. If
$\varphi_e(\langle v,n+1\rangle)=y$, then $z=\varphi_e(\langle v,n\rangle)$ is
defined, and by induction it is computed by some stage $t$. By (2) we can take
$t\geq\langle v,n+1\rangle$ such that $\varphi_b(\langle v,\langle n,z\rangle\rangle)$
is also computed by stage $t+1$. Then $\varphi_{e,t+1}(\langle v,n+1\rangle)=y$.

Let $e=4a+7$ and $x=\langle v,m\rangle$. We use induction on $y-m\geq0$. If $y=m$,
then $\varphi_a(x)=0$; take $s>x$ such that this value is computed by stage $s$. If
$y>m$, then $\varphi_a(x)$ is defined and not $0$, and
$\varphi_e(\langle v,m+1\rangle)=y$. By induction this value is computed by some stage
$t$, and by (2) we can take $t\geq x$ such that $\varphi_a(x)$ is computed by stage
$t+1$. Then $\varphi_{e,t+1}(x)=\varphi_{e,t}(\langle v,m+1\rangle)=y$.
:::

:::{prf:theorem} Evaluation at a stage is primitive recursive
:label: thm-stage-evaluation-primitive-recursive

The function $(e,s,x)\mapsto\varphi_{e,s}(x)$ from $\mathbb{N}^3$ to
$\mathbb{N}_\uparrow$ is primitive recursive. Hence the relations
$\{(e,s,x):\varphi_{e,s}(x)\downarrow\}\subseteq\mathbb{N}^3$ and
$\{(e,s,x,y):\varphi_{e,s}(x)=y\}\subseteq\mathbb{N}^4$ are primitive recursive.
:::

:::{prf:proof}
As $\varphi_{e,s}(x)={\uparrow}$ for $x\geq s$, the function $\varphi_{e,s}$ is
determined by the finite sequence $(\varphi_{e,s}(0),\dots,\varphi_{e,s}(s-1))$ of
elements of $\mathbb{N}_\uparrow$. Let $W=(\mathbb{N}_\uparrow)^{<\mathbb{N}}$, and
for $p=\langle s,e\rangle$ let $V(p)\in W$ be this sequence. We show that $V$ is
defined by a course-of-values recursion.

For $t\in W^{<\mathbb{N}}$, $s',a\in\mathbb{N}$, and $y\in\mathbb{N}_\uparrow$ let
$E(t,s',a,y)\in\mathbb{N}_\uparrow$ be the term with index $y$ of the sequence
$t(\langle s',a\rangle)$ if $\langle s',a\rangle<|t|$, $y\in\mathbb{N}$, and
$y<|t(\langle s',a\rangle)|$, and let $E(t,s',a,y)={\uparrow}$ otherwise. The function
$E$ is primitive recursive, by
{prf:ref}`prop-finite-sequences-primitive-recursive`(2)
and {prf:ref}`prop-standard-codings-products`(3). For $t\in W^{<\mathbb{N}}$ and
$x\in\mathbb{N}$ define $d(t,x)\in\mathbb{N}_\uparrow$ as follows. Let $p=|t|$,
$s=(p)_0$, and $e=(p)_1$. If $x\geq s$, let $d(t,x)={\uparrow}$. Let $x<s$. If $e<4$,
let $d(t,x)$ be $0$, $x+1$, $(x)_0$, or $(x)_1$ for $e=0,1,2,3$. If $e\geq4$, let
$c=\lfloor(e-4)/4\rfloor$, $a=(c)_0$, $b=(c)_1$, $v=(x)_0$, and $m=(x)_1$, let
$E_i(y)=E(t,s,i,y)$ for $i\in\mathbb{N}$ and $E^-(y)=E(t,s-1,e,y)$, and let
$$
d(t,x)=
\begin{cases}
\langle E_a(x),E_b(x)\rangle & \text{if } e=4c+4,\\
E_a(v) & \text{if } e=4c+5 \text{ and } m=0,\\
E_b(\langle v,\langle m-1,E^-(\langle v,m-1\rangle)\rangle\rangle)
& \text{if } e=4c+5 \text{ and } m\geq1,\\
E_a(E_b(x)) & \text{if } e=4c+6,\\
m & \text{if } e=4c+7 \text{ and } E_c(x)=0,\\
E^-(\langle v,m+1\rangle) & \text{if } e=4c+7 \text{ and } E_c(x)\in\{1,2,\dots\},\\
\uparrow & \text{if } e=4c+7 \text{ and } E_c(x)={\uparrow}.
\end{cases}
$$
Here a pair is $\uparrow$ if one of its terms is. The function $d$ is primitive
recursive: it is defined by cases from composites of primitive recursive functions,
where the functions on $\mathbb{N}$ are extended to $\mathbb{N}_\uparrow$ by the value
$\uparrow$ as in {prf:ref}`prop-standard-codings-products`(3). By
{prf:ref}`prop-finite-sequences-primitive-recursive`(7) the function
$h(t)=(d(t,0),\dots,d(t,s-1))$, with $s=(|t|)_0$, from $W^{<\mathbb{N}}$ to $W$ is
primitive recursive.

Let $p=\langle s,e\rangle$ and $t=(V(0),\dots,V(p-1))$. For $a<e$ we have
$\langle s,a\rangle<p$, as the pairing function is strictly increasing in each
argument ({prf:ref}`prop-pairing-function-basic`(2)). So
$E(t,s,a,y)=\varphi_{a,s}(y)$ for all $y\in\mathbb{N}$, the two sides being $\uparrow$
for $y\geq s$. If $s\geq1$, then $\langle s-1,e\rangle<p$ and
$E(t,s-1,e,y)=\varphi_{e,s-1}(y)$ for all $y\in\mathbb{N}$. The numbers $a$, $b$, and
$c$ in the definition of $d$ are smaller than $e$ where they are used. So the
definition of $d(t,x)$ is that of $\varphi_{e,s}(x)$, and $h(t)=V(p)$. By
{prf:ref}`prop-course-of-values-recursion`, applied without parameters (that
is, with a parameter in a set with one element), $V$ is primitive recursive.

The value $\varphi_{e,s}(x)$ is the term with index $x$ of $V(\langle s,e\rangle)$ if
$x<s$, and $\uparrow$ otherwise. So it is a primitive recursive function of $(e,s,x)$.
The two relations are inverse images of the primitive recursive relations
$\{z\in\mathbb{N}_\uparrow:z\neq{\uparrow}\}$ and
$\{(z,y)\in\mathbb{N}_\uparrow\times\mathbb{N}:z=y\}$ under primitive recursive
functions ({prf:ref}`prop-primitive-recursive-encoded`(3)).
:::

:::{prf:theorem} Universal function
:label: thm-universal-function

1. For all $e,x\in\mathbb{N}$, $\varphi_e(x)=\varphi_{e,s}(x)$, where $s$ is the
   least number with $\varphi_{e,s}(x)\downarrow$, if there is such an $s$, and
   otherwise $\varphi_e(x)\uparrow$.
1. For every $n\geq1$ the partial function
   $(e,x_1,\dots,x_n)\mapsto\varphi_e(x_1,\dots,x_n)$ from $\mathbb{N}^{n+1}$ to
   $\mathbb{N}$ is partial recursive.
1. The partial recursive function $(e,x)\mapsto\varphi_e(x)$ is universal: for
   every $n\geq1$ and every partial recursive function
   $f\colon\subseteq\mathbb{N}^n\to\mathbb{N}$ there is an $e\in\mathbb{N}$ with
   $f(x_1,\dots,x_n)\simeq\varphi_e(\langle x_1,\dots,x_n\rangle)$ for all
   $x_1,\dots,x_n\in\mathbb{N}$.
:::

:::{prf:proof}
(1) is {prf:ref}`prop-stage-evaluation-basic`(3).

(2) By {prf:ref}`thm-stage-evaluation-primitive-recursive`,
$(s,(e,x))\mapsto\varphi_{e,s}(x)$ is a computable function from
$\mathbb{N}\times\mathbb{N}^2$ to $\mathbb{N}_\uparrow$. So (1) and
{prf:ref}`prop-partial-recursive-closure`(7) show that
$(e,x)\mapsto\varphi_e(x)$ is partial recursive. The function
$(e,x_1,\dots,x_n)\mapsto\varphi_e(\langle x_1,\dots,x_n\rangle)$ is a composite of it
with a primitive recursive function
({prf:ref}`prop-primitive-recursive-closure`(9)).

(3) is {prf:ref}`thm-index-existence`(2).
:::

:::{prf:theorem} Kleene's normal form
:label: thm-kleene-normal-form

There are a primitive recursive function $U\colon\mathbb{N}\to\mathbb{N}$ and a
primitive recursive relation $T\subseteq\mathbb{N}^3$ such that for all
$e,x\in\mathbb{N}$
$$
\varphi_e(x)\simeq U(\mu w\,T(e,x,w)),
$$
where $\mu w\,T(e,x,w)$ is the least $w$ with $T(e,x,w)$, and is undefined if there is
none.
:::

:::{prf:proof}
Let $U(w)=(w)_1$, and let $T(e,x,w)$ hold if and only if $\varphi_{e,(w)_0}(x)=(w)_1$.
The relation $T$ is primitive recursive by
{prf:ref}`thm-stage-evaluation-primitive-recursive`. If $T(e,x,w)$, then
$\varphi_e(x)=(w)_1=U(w)$ by {prf:ref}`prop-stage-evaluation-basic`(3).
Conversely, if $\varphi_e(x)=y$, then $\varphi_{e,s}(x)=y$ for some $s$, so
$T(e,x,\langle s,y\rangle)$ holds. So there is a $w$ with $T(e,x,w)$ if and only if
$\varphi_e(x)\downarrow$, and then every such $w$, in particular the least one, has
$U(w)=\varphi_e(x)$.
:::

{prf:ref}`thm-kleene-normal-form` shows that unbounded search is
needed only once, and only for total functions:

:::{prf:proposition} Search on total functions
:label: prop-search-total-functions

Let $\mathcal{Q}$ be the smallest class of partial functions
$f\colon\subseteq\mathbb{N}^n\to\mathbb{N}$, $n\in\mathbb{N}$, that contains the
primitive recursive functions, is closed under composition, and contains, with every
function $g\colon\mathbb{N}^{n+1}\to\mathbb{N}$ in $\mathcal{Q}$ that is total, the
partial function $\bar x\mapsto\mu y\,(g(y,\bar x)=0)$. The class $\mathcal{Q}$ is the
class of partial recursive functions.
:::

:::{prf:proof}
The class of partial recursive functions contains the primitive recursive functions
({prf:ref}`prop-partial-recursive-closure`(1)) and has the two closure
properties, so it contains $\mathcal{Q}$. Conversely, let
$f\colon\subseteq\mathbb{N}^n\to\mathbb{N}$ be partial recursive. If $n\geq1$,
{prf:ref}`thm-index-existence`(2) gives an $e$ with
$f(\bar x)\simeq\varphi_e(\langle\bar x\rangle)$. With $U$ and $T$ as in
{prf:ref}`thm-kleene-normal-form`, let $g(w,\bar
x)=1\mathbin{\dot-}\chi_T(e,\langle\bar x\rangle,w)$, a primitive recursive function.
Then $f(\bar x)\simeq U(\mu w\,(g(w,\bar x)=0))$, so $f\in\mathcal{Q}$. If $n=0$, then
the function $f'(x)\simeq f()$ of one variable is partial recursive, so
$f'\in\mathcal{Q}$, and $f()\simeq f'(0)$ is a composite of $f'$ with the function $0$
of $0$ variables.
:::

:::{prf:proposition} Definition by cases
:label: prop-partial-recursive-cases

Let $X$ and $Y$ be encoded sets, let $c\colon X\to\mathbb{N}$ be computable, and let
$g,h\colon\subseteq X\to Y$ be partial recursive. The partial function
$f\colon\subseteq X\to Y$ with $f(x)\simeq g(x)$ if $c(x)=0$ and $f(x)\simeq h(x)$ if
$c(x)\geq1$ is partial recursive.
:::

:::{prf:proof}
By {prf:ref}`thm-index-existence`(2) there are $a,b\in\mathbb{N}$ with
$\varphi_a(\ulcorner x\urcorner)\simeq\ulcorner g(x)\urcorner$ and
$\varphi_b(\ulcorner x\urcorner)\simeq\ulcorner h(x)\urcorner$ for all $x\in X$. Let
$k(x)=a$ if $c(x)=0$ and $k(x)=b$ if $c(x)\geq1$. The function
$k\colon X\to\mathbb{N}$ is computable
({prf:ref}`prop-partial-recursive-closure`(4)), so by
{prf:ref}`thm-universal-function`(2) the partial function
$x\mapsto\varphi_{k(x)}(\ulcorner x\urcorner)\simeq\ulcorner f(x)\urcorner$ from $X$
to $\mathbb{N}$ is partial recursive. So there is a partial recursive $F$ with
$F(\ulcorner x\urcorner)\simeq\ulcorner f(x)\urcorner$ for all $x\in X$, that is, $f$
is partial recursive.
:::

The point of {prf:ref}`prop-partial-recursive-cases` is that $f(x)$ may be
defined although the function of the other case is undefined at $x$. Composition alone
does not give this, as a composite is defined only where all its parts are.

(sec-recursion-theorem)=
## The $s$-$m$-$n$ theorem and the recursion theorem

:::{prf:theorem} The $s$-$m$-$n$ theorem
:label: thm-smn

There is an injective primitive recursive function $S\colon\mathbb{N}^2\to\mathbb{N}$
such that for all $e,x\in\mathbb{N}$, all $n\geq1$, and all
$y_1,\dots,y_n\in\mathbb{N}$
$$
\varphi_{S(e,x)}(y_1,\dots,y_n)\simeq\varphi_e(x,y_1,\dots,y_n).
$$
:::

:::{prf:proof}
Let $K(0)=0$ and $K(x+1)=4\langle1,K(x)\rangle+6$. The function $K$ is primitive
recursive. By {prf:ref}`def-recursive-index`(1),(4) and induction on $x$,
$\varphi_{K(x)}$ is the constant function with value $x$: indeed
$\varphi_{K(x+1)}(z)=\varphi_1(\varphi_{K(x)}(z))=x+1$. As
$K(x)\leq\langle1,K(x)\rangle<K(x+1)$, the function $K$ is injective. The number
$\iota=4\langle2,3\rangle+4$ is an index of the identity, since
$\varphi_\iota(z)=\langle(z)_0,(z)_1\rangle=z$. Let
$$
S(e,x)=4\bigl\langle e,\,4\langle K(x),\iota\rangle+4\bigr\rangle+6 .
$$
The function $S$ is primitive recursive, and it is injective since $K$ and the pairing
function are. By {prf:ref}`def-recursive-index`(2),(4), for every
$y\in\mathbb{N}$
$$
\varphi_{S(e,x)}(y)\simeq\varphi_e(\langle\varphi_{K(x)}(y),\varphi_\iota(y)\rangle)\simeq
\varphi_e(\langle x,y\rangle).
$$
For $y=\langle y_1,\dots,y_n\rangle$ this is the statement, because $\langle x,\langle
y_1,\dots,y_n\rangle\rangle=\langle x,y_1,\dots,y_n\rangle$.
:::

:::{prf:corollary} Functions with parameters
:label: cor-smn-parameters

1. Let $X$ be an encoded set, let $n\geq1$, and let
   $f\colon\subseteq X\times\mathbb{N}^n\to\mathbb{N}$ be partial recursive. There is
   an injective primitive recursive function $\sigma\colon X\to\mathbb{N}$ with
   $\varphi_{\sigma(x)}(\bar y)\simeq f(x,\bar y)$ for all $x\in X$ and
   $\bar y\in\mathbb{N}^n$.
1. For all $m,n\geq1$ there is an injective primitive recursive function
   $S^m_n\colon\mathbb{N}^{m+1}\to\mathbb{N}$ with $\varphi_{S^m_n(e,\bar x)}(\bar
  y)\simeq\varphi_e(x_1,\dots,x_m,y_1,\dots,y_n)$ for all $e\in\mathbb{N}$,
   $\bar x\in\mathbb{N}^m$, and $\bar y\in\mathbb{N}^n$.
:::

:::{prf:proof}
(1) There is a partial recursive $F\colon\subseteq\mathbb{N}^{n+1}\to\mathbb{N}$ with
$F(\ulcorner x\urcorner,\bar y)\simeq f(x,\bar y)$ for all $x\in X$ and
$\bar y\in\mathbb{N}^n$, and it has an index $a$ by
{prf:ref}`thm-index-existence`(2). With $S$ as in {prf:ref}`thm-smn`, let
$\sigma(x)=S(a,\ulcorner x\urcorner)$. Then $\varphi_{\sigma(x)}(\bar
y)\simeq\varphi_a(\ulcorner x\urcorner,\bar y)\simeq f(x,\bar y)$. The function
$\sigma$ is primitive recursive, and it is injective since $S$ and the coding are.

(2) Let $X=\mathbb{N}^{m+1}$ with the coding $\ulcorner(e,\bar x)\urcorner=\langle
e,x_1,\dots,x_m\rangle$, and let $f((e,\bar x),\bar
y)\simeq\varphi_e(x_1,\dots,x_m,y_1,\dots,y_n)$. This function is partial recursive by
{prf:ref}`thm-universal-function`(2) and
{prf:ref}`prop-partial-recursive-closure`(2), and (1) applies.
:::

:::{prf:theorem} Recursion theorem
:label: thm-recursion-theorem

1. For every computable function $f\colon\mathbb{N}\to\mathbb{N}$ there is an
   $e\in\mathbb{N}$ with $\varphi_e=\varphi_{f(e)}$.
1. For every partial recursive function $g\colon\subseteq\mathbb{N}^2\to\mathbb{N}$
   there is an $e\in\mathbb{N}$ with $\varphi_e(x)\simeq g(e,x)$ for all
   $x\in\mathbb{N}$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-universal-function`(2) and
{prf:ref}`prop-partial-recursive-closure`(2), the partial function
$(u,x)\mapsto\varphi_{\varphi_u(u)}(x)$, which is undefined if $\varphi_u(u)\uparrow$,
is partial recursive. By {prf:ref}`cor-smn-parameters`(1) there is a primitive
recursive $d\colon\mathbb{N}\to\mathbb{N}$ with
$$
\varphi_{d(u)}(x)\simeq\varphi_{\varphi_u(u)}(x)\quad\text{for all } u,x\in\mathbb{N}.
$$
The function $f\circ d$ is computable. Let $v$ be an index of it
({prf:ref}`thm-index-existence`(2)), and let $e=d(v)$. As
$\varphi_v(v)=f(d(v))=f(e)$ is defined,
$\varphi_e(x)\simeq\varphi_{d(v)}(x)\simeq\varphi_{\varphi_v(v)}(x)\simeq\varphi_{f(e)}(x)$
for all $x$.

(2) By {prf:ref}`cor-smn-parameters`(1) there is a primitive recursive
$f\colon\mathbb{N}\to\mathbb{N}$ with $\varphi_{f(y)}(x)\simeq g(y,x)$ for all
$x,y\in\mathbb{N}$. By (1) there is an $e$ with $\varphi_e=\varphi_{f(e)}$, and
$\varphi_{f(e)}(x)\simeq g(e,x)$ for all $x$.
:::

Part (2) of {prf:ref}`thm-recursion-theorem` says that in the definition of a partial recursive
function one may use an index of the function that is being defined.

:::{prf:proposition}
:label: prop-ackermann-computable

The Ackermann function $A\colon\mathbb{N}^2\to\mathbb{N}$ is computable.
:::

:::{prf:proof}
We define a primitive recursive function $c\colon\mathbb{N}\to\mathbb{N}$ such that
$c(m)$ is an index of the function $n\mapsto A(m,n)$, for every $m$. Let $\kappa$ be
an index of the constant function with value $1$ and $\iota$ an index of the identity,
for instance $\kappa=4\langle1,0\rangle+6$ and $\iota=4\langle2,3\rangle+4$. Let
$c(0)=1$, and for $m\in\mathbb{N}$ let
$$
\begin{aligned}
a(m)&=4\langle c(m),\kappa\rangle+6,\qquad
b(m)=4\bigl\langle c(m),\,4\langle3,3\rangle+6\bigr\rangle+6,\\
c(m+1)&=4\bigl\langle4\langle a(m),b(m)\rangle+5,\ 4\langle0,\iota\rangle+4\bigr\rangle+6 .
\end{aligned}
$$
The function $c$ is primitive recursive. We show by induction on $m$ that
$\varphi_{c(m)}(n)=A(m,n)$ for all $n$. For $m=0$, $\varphi_1(n)=n+1=A(0,n)$. Suppose
that the claim holds for $m$. By {prf:ref}`def-recursive-index`,
$\varphi_{a(m)}(z)=A(m,1)$ for all $z$, and
$\varphi_{b(m)}(\langle x,\langle y,r\rangle\rangle)=A(m,r)$ for all $x,y,r$. So the
function $k$ with index $4\langle a(m),b(m)\rangle+5$ satisfies
$$
k(\langle x,0\rangle)=A(m,1),\qquad k(\langle x,n+1\rangle)\simeq A(m,k(\langle x,n\rangle)).
$$
By induction on $n$ and the equations that define $A$
({prf:ref}`def-ackermann-function`), $k(\langle x,n\rangle)=A(m+1,n)$. Since
$4\langle0,\iota\rangle+4$ is an index of $n\mapsto\langle0,n\rangle$, we obtain
$\varphi_{c(m+1)}(n)=k(\langle0,n\rangle)=A(m+1,n)$.

Thus $A(m,n)=\varphi_{c(m)}(n)$, and $A$ is partial recursive by
{prf:ref}`thm-universal-function`(2) and
{prf:ref}`prop-partial-recursive-closure`(2). It is total, so it is computable.
:::

By {prf:ref}`thm-ackermann-not-primitive-recursive` the Ackermann function is thus
a computable function that is not primitive recursive.

% history

Until the 1930s the functions called recursive were those that are now called primitive
recursive. Ackermann showed in 1928 that recursions of a more general kind lead beyond them:
Ackermann's function grows faster than all of them {cite:p}`Ackermann1928`. In lectures at
Princeton in 1934 Gödel, refining a suggestion of Herbrand, defined the general recursive
functions by systems of equations from which their values can be derived (Section 17.2.4 of
{cite}`Soare2016`). Kleene studied this notion in 1936 by numbering the formulas. Kleene proved
that a total function is general recursive exactly when it is obtained from two primitive
recursive functions by one search for a least number, as in {prf:ref}`thm-kleene-normal-form`
{cite:p}`Kleene1936`. In the same year Church proposed to identify the effectively calculable
functions with the recursive ones, and gave a function of number theory that is not among them
{cite:p}`Church1936`.

These functions were total. Kleene was the first to consider partial recursive functions
(Section 17.2.4 of {cite}`Soare2016`), in a paper of 1938 on notations for ordinal numbers
{cite:p}`Kleene1938`. Odifreddi traces to this paper {prf:ref}`def-partial-recursive`, the
normal form of partial functions, the $s$-$m$-$n$ theorem, and both parts of
{prf:ref}`thm-recursion-theorem` (Sections II.1 and II.2 of {cite}`Odifreddi1989`). The
enumeration theorem and the universal function ({prf:ref}`thm-universal-function`) are
attributed there also to Post, for work of 1922 that was printed only in 1965, and to Turing
(Theorems II.1.5 and II.1.8 of {cite}`Odifreddi1989`), who constructed in 1936 a machine that
imitates all the others {cite:p}`Turing1936`.

The definition of the indices by pairing, composition, recursion, and search on functions of one
variable, the evaluation at a stage of {prf:ref}`def-stage-evaluation`, and the proof that it is
primitive recursive are those of Carneiro's formalisation of the theory {cite:p}`Carneiro2019`.
For the statements the text follows the books of Odifreddi {cite:p}`Odifreddi1989` and Soare
{cite:p}`Soare2016`. There the indices are different: Odifreddi numbers the definitions of
functions of several variables (Definition II.1.4 of {cite}`Odifreddi1989`), and Soare numbers
Turing programs (Definition 1.5.1 of {cite}`Soare2016`) and evaluates them for a bounded number
of steps (Definition 1.6.17 of {cite}`Soare2016`). Rogers studied in 1958 the numberings that
can be translated effectively into the standard one and back {cite:p}`Rogers1958`; they are
those for which the enumeration theorem and the $s$-$m$-$n$ theorem hold (Proposition II.5.3 of
{cite}`Odifreddi1989`). That the total functions among the partial recursive ones are those
obtained by search on total functions alone is Corollary II.1.3 of {cite}`Odifreddi1989`.

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/Computability/Partrec.lean`, `Mathlib/Computability/PartrecBasis.lean`,
`Mathlib/Computability/PartrecCode.lean`, and `Mathlib/Computability/RE.lean` (by Mario Carneiro)
and, for the Ackermann function, `Mathlib/Computability/Ackermann.lean` (by Violeta Hernández
Palacios). The normal form of {prf:ref}`thm-kleene-normal-form` and the version with several
parameters of the $s$-$m$-$n$ theorem, {prf:ref}`cor-smn-parameters`, are not stated there.
Carneiro describes the design of this development in {cite}`Carneiro2019`.
