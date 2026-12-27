(sec-enumerable-sets)=
# Enumerable sets and many-one reducibility

A set is computable if a computable function decides membership in it, and enumerable
if it is the domain of a partial recursive function: for its elements a computation
stops, for other elements it does not ({prf:ref}`def-computable-set`
and {prf:ref}`def-enumerable-set`). After closure properties of the two classes
({prf:ref}`prop-computable-set-closure`, {prf:ref}`prop-merging-partial-functions`,
and {prf:ref}`prop-enumerable-set-closure`), the page proves that a nonempty set is
enumerable if and only if a computable function lists its elements
({prf:ref}`thm-enumerable-characterisation`), and that a set is computable if and
only if the set and its complement are enumerable
({prf:ref}`thm-post-complementation`). The basic negative results are Rice's
theorem, by which no nontrivial property of partial recursive functions can be decided
from their indices ({prf:ref}`thm-rice`), and the undecidability of the halting
problem ({prf:ref}`thm-halting-problem`). Many-one reducibility compares decision
problems: $A$ is reducible to $B$ if a computable function translates questions about
$A$ into questions about $B$ ({prf:ref}`def-many-one-reducibility`). Its basic
properties are in {prf:ref}`prop-many-one-preorder`,
{prf:ref}`prop-many-one-preserves`, and {prf:ref}`prop-many-one-bijection`. The halting problem
is the largest enumerable set in this comparison
({prf:ref}`prop-halting-complete`). Every subset of a nonempty encoded set is
equivalent to a set of natural numbers
({prf:ref}`prop-many-one-natural-numbers`), the disjoint union of two sets is
their least upper bound ({prf:ref}`def-many-one-join`,
{prf:ref}`prop-many-one-join`), and so the many-one degrees form an upper
semilattice ({prf:ref}`def-many-one-degree`,
{prf:ref}`thm-many-one-semilattice`), whose smallest elements are described in
{prf:ref}`prop-many-one-computable-degrees`.

On this page $X$, $Y$, and $Z$ are encoded sets with codings
$x\mapsto\ulcorner x\urcorner$ ({prf:ref}`def-primitive-recursive`), for
instance $\mathbb{N}=\{0,1,2,\dots\}$, $\mathbb{N}^n$, or the set of finite sequences
of natural numbers. The notions of partial recursive and computable functions between
encoded sets are those of {prf:ref}`def-partial-recursive`
and {prf:ref}`def-computable-function`, $f\colon\subseteq X\to Y$ is a partial function
from $X$ to $Y$, $f(x)\downarrow$ means that $f(x)$ is defined, $f(x)\uparrow$ that it
is not, and $a\simeq b$ means that $a$ and $b$ are both undefined or both defined and
equal. The partial recursive function with index $e$ is $\varphi_e$
({prf:ref}`def-recursive-index`), and $\varphi_{e,s}(x)$ is its value at $x$
computed by stage $s$ ({prf:ref}`def-stage-evaluation`). The characteristic
function of $A\subseteq X$ is $\chi_A\colon X\to\mathbb{N}$, with $\chi_A(x)=1$ for
$x\in A$ and $\chi_A(x)=0$ for $x\notin A$. A subset $R$ of a product
$X_1\times\dots\times X_n$ is also called a relation.

(sec-computable-enumerable-sets)=
## Computable and enumerable sets

:::{prf:definition} Computable set
:label: def-computable-set

Let $X$ be an encoded set. A set $A\subseteq X$ is *computable*, or
*recursive*, or *decidable*, if its characteristic function
$\chi_A\colon X\to\mathbb{N}$ is computable.
:::

:::{prf:definition} Enumerable set
:label: def-enumerable-set

Let $X$ be an encoded set. A set $A\subseteq X$ is *enumerable* if it is the
domain of a partial recursive function $f\colon\subseteq X\to\mathbb{N}$. Such sets are also called *recursively
enumerable* or *computably enumerable*. For $e,s\in\mathbb{N}$ let
$$
W_e=\{x\in\mathbb{N}:\varphi_e(x)\downarrow\},\qquad
W_{e,s}=\{x\in\mathbb{N}:\varphi_{e,s}(x)\downarrow\}.
$$
:::

The name *enumerable* is explained by
{prf:ref}`thm-enumerable-characterisation`: the elements of such a set can be
listed by an algorithm. The sets $W_{e,s}$ are finite, they increase with $s$, and
their union over all $s$ is $W_e$ (compare
{prf:ref}`prop-stage-evaluation-basic`).

:::{prf:proposition} Computable sets
:label: prop-computable-set-closure

Let $X$ and $Y$ be encoded sets and let $A,B\subseteq X$ be computable.

1. Every primitive recursive subset of $X$ is computable. In particular
   $\emptyset$, $X$, and the finite subsets of $X$ are computable.
1. The sets $X\setminus A$, $A\cap B$, and $A\cup B$ are computable.
1. If $h\colon Y\to X$ is computable, then $h^{-1}(A)=\{y\in Y:h(y)\in A\}$ is
   computable.
1. If $g,h\colon X\to Y$ are computable, then so is the function with value $g(x)$
   if $x\in A$ and $h(x)$ if $x\notin A$.
1. Let $R\subseteq\mathbb{N}\times X$ be computable, and suppose that for every
   $x\in X$ there is an $n\in\mathbb{N}$ with $(n,x)\in R$. The function that maps
   $x\in X$ to the least $n$ with $(n,x)\in R$ is computable.

:::

:::{prf:proof}
(1) The characteristic function of a primitive recursive subset of $X$ is primitive
recursive, so it is computable by {prf:ref}`prop-partial-recursive-closure`(1).
For $a\in X$ the set $\{a\}=\{x\in X:x=a\}$ is primitive recursive, and so are finite
unions of such sets, $X$, and $\emptyset=X\setminus X$, by
{prf:ref}`prop-primitive-recursive-encoded`(3).

(2) We have $\chi_{X\setminus A}(x)=1\mathbin{\dot-}\chi_A(x)$,
$\chi_{A\cap B}(x)=\min(\chi_A(x),\chi_B(x))$, and
$\chi_{A\cup B}(x)=\max(\chi_A(x),\chi_B(x))$, and
{prf:ref}`prop-partial-recursive-closure`(2) applies.

(3) The characteristic function is $\chi_A\circ h$.

(4) Apply {prf:ref}`prop-partial-recursive-closure`(4) with
$c(x)=1\mathbin{\dot-}\chi_A(x)$.

(5) The function is $x\mapsto\mu n\,(1\mathbin{\dot-}\chi_R(n,x)=0)$. It is partial
recursive by {prf:ref}`prop-partial-recursive-closure`(6), and it is total by
assumption.
:::

:::{prf:proposition} Merging two partial functions
:label: prop-merging-partial-functions

Let $X$ and $Y$ be encoded sets and let $f,g\colon\subseteq X\to Y$ be partial
recursive.

1. There is a partial recursive function $k\colon\subseteq X\to Y$ with
   $\operatorname{dom}(k)=\operatorname{dom}(f)\cup\operatorname{dom}(g)$ such that for
   every $x\in\operatorname{dom}(k)$ either $f(x)\downarrow$ and $k(x)=f(x)$, or
   $g(x)\downarrow$ and $k(x)=g(x)$.
1. Suppose that $f(x)=g(x)$ for all
   $x\in\operatorname{dom}(f)\cap\operatorname{dom}(g)$. The partial function with
   domain $\operatorname{dom}(f)\cup\operatorname{dom}(g)$ that extends $f$ and $g$ is
   partial recursive.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-index-existence` there are $a,b\in\mathbb{N}$ with
$\varphi_a(\ulcorner x\urcorner)\simeq\ulcorner f(x)\urcorner$ and
$\varphi_b(\ulcorner x\urcorner)\simeq\ulcorner g(x)\urcorner$ for all $x\in X$. For
$s\in\mathbb{N}$ and $x\in X$ let $h(s,x)\in\mathbb{N}_\uparrow$ be
$\varphi_{a,s}(\ulcorner x\urcorner)$ if
$\varphi_{a,s}(\ulcorner x\urcorner)\downarrow$, and
$\varphi_{b,s}(\ulcorner x\urcorner)$ otherwise. The function
$h\colon\mathbb{N}\times X\to\mathbb{N}_\uparrow$ is primitive recursive by
{prf:ref}`thm-stage-evaluation-primitive-recursive` and
{prf:ref}`prop-primitive-recursive-encoded`(3). Let
$k'\colon\subseteq X\to\mathbb{N}$ be the partial function with $k'(x)=h(s,x)$ for the
least $s$ with $h(s,x)\neq{\uparrow}$, and $k'(x)\uparrow$ if there is no such $s$. It
is partial recursive by {prf:ref}`prop-partial-recursive-closure`(7). By
{prf:ref}`prop-stage-evaluation-basic`(3), $k'(x)\downarrow$ if and only if
$f(x)\downarrow$ or $g(x)\downarrow$, and in this case $k'(x)$ is
$\ulcorner f(x)\urcorner$ with $f(x)\downarrow$, or $\ulcorner g(x)\urcorner$ with
$g(x)\downarrow$. Let $k(x)$ be the element of $Y$ with code $k'(x)$. As
$\ulcorner k(x)\urcorner\simeq k'(x)$, the partial function $k$ is partial recursive.

(2) Under this assumption the function $k$ of (1) extends $f$ and $g$.
:::

The function $k$ is computed by running the computations of $f(x)$ and of $g(x)$ side
by side until one of them stops. If one first computed $f(x)$ and then $g(x)$, the
second computation would never begin when $f(x)\uparrow$.

:::{prf:proposition} Enumerable sets
:label: prop-enumerable-set-closure

Let $X$ and $Y$ be encoded sets.

1. The domain of every partial recursive function $f\colon\subseteq X\to Y$ is
   enumerable.
1. Every computable subset of $X$ is enumerable.
1. A set $A\subseteq X$ is enumerable if and only if there is an $e\in\mathbb{N}$
   with $A=\{x\in X:\ulcorner x\urcorner\in W_e\}$. In particular the enumerable
   subsets of $\mathbb{N}$ are the sets $W_e$, $e\in\mathbb{N}$.
1. The set $\{(e,x)\in\mathbb{N}^2:x\in W_e\}$ is enumerable.
1. If $A\subseteq X$ is enumerable and $h\colon\subseteq Y\to X$ is partial
   recursive, then the set of all $y\in Y$ with $h(y)\downarrow$ and $h(y)\in A$ is
   enumerable.
1. If $A,B\subseteq X$ are enumerable, so are $A\cap B$ and $A\cup B$.

:::

:::{prf:proof}
(1) The domain of $f$ is the domain of the partial recursive function
$x\mapsto\ulcorner f(x)\urcorner$ from $X$ to $\mathbb{N}$.

(2) Let $A\subseteq X$ be computable. The partial function with value $0$ if
$1\mathbin{\dot-}\chi_A(x)=0$ and undefined otherwise is partial recursive, by
{prf:ref}`prop-partial-recursive-closure`(1) and
{prf:ref}`prop-partial-recursive-cases`. Its domain is $A$.

(3) If $A$ is the domain of $f\colon\subseteq X\to\mathbb{N}$, there is an $e$ with
$\varphi_e(\ulcorner x\urcorner)\simeq f(x)$ for all $x\in X$, by
{prf:ref}`thm-index-existence`(2). Conversely,
$x\mapsto\varphi_e(\ulcorner x\urcorner)$ is partial recursive by
{prf:ref}`thm-index-existence`(1) and its domain is
$\{x\in X:\ulcorner x\urcorner\in W_e\}$.

(4) This is the domain of the partial function $(e,x)\mapsto\varphi_e(x)$, which is
partial recursive by {prf:ref}`thm-universal-function`(2).

(5) If $A$ is the domain of $f$, the set is the domain of $y\mapsto f(h(y))$.

(6) Let $A$ and $B$ be the domains of $f,g\colon\subseteq X\to\mathbb{N}$. The set
$A\cap B$ is the domain of $x\mapsto f(x)+g(x)$, and $A\cup B$ is the domain of the
function given by {prf:ref}`prop-merging-partial-functions`(1).
:::

(sec-enumerable-characterisations)=
## Characterisations of enumerable sets

:::{prf:theorem} Characterisation of enumerable sets
:label: thm-enumerable-characterisation

Let $X$ be an encoded set and let $A\subseteq X$. The following conditions are
equivalent.

1. $A$ is enumerable.
1. There is a primitive recursive relation $R\subseteq\mathbb{N}\times X$ such that
   $A=\{x\in X:(n,x)\in R\text{ for some }n\in\mathbb{N}\}$.
1. There is an enumerable relation $R\subseteq\mathbb{N}\times X$ such that
   $A=\{x\in X:(n,x)\in R\text{ for some }n\in\mathbb{N}\}$.
1. $A=\emptyset$, or there is a primitive recursive function
   $h\colon\mathbb{N}\to X$ with $A=\{h(n):n\in\mathbb{N}\}$.
1. There is a partial recursive function $h\colon\subseteq\mathbb{N}\to X$ with
   $A=\{h(n):n\in\operatorname{dom}(h)\}$.

:::

:::{prf:proof}
(1) implies (2). By {prf:ref}`prop-enumerable-set-closure`(3) there is an $e$
with $A=\{x\in X:\varphi_e(\ulcorner x\urcorner)\downarrow\}$. Let $R$ be the set of
all $(s,x)$ with $\varphi_{e,s}(\ulcorner x\urcorner)\downarrow$. It is primitive
recursive by {prf:ref}`thm-stage-evaluation-primitive-recursive`, and $x\in A$ if
and only if $(s,x)\in R$ for some $s$, by
{prf:ref}`prop-stage-evaluation-basic`(3).

(2) implies (3), since primitive recursive relations are computable
({prf:ref}`prop-computable-set-closure`(1)) and computable relations are
enumerable ({prf:ref}`prop-enumerable-set-closure`(2)).

(3) implies (4). Let $R$ be as in (3) and let $A\neq\emptyset$, say $a\in A$. The
implication from (1) to (2) for the encoded set $\mathbb{N}\times X$ and its subset
$R$ gives a primitive recursive relation
$Q\subseteq\mathbb{N}\times(\mathbb{N}\times X)$ such that $(n,x)\in R$ if and only if
$(s,(n,x))\in Q$ for some $s$. For $m\in\mathbb{N}$ let $s=(m)_0$, $n=((m)_1)_0$, and
$i=((m)_1)_1$. Let $h(m)=x$ if $i$ is the code of an element $x\in X$ and
$(s,(n,x))\in Q$, and let $h(m)=a$ otherwise. The function $h$ is primitive recursive:
the function $\mathbb{N}\to X_\uparrow$ that maps $i=\ulcorner x\urcorner$ to $x$ and
the other numbers to $\uparrow$ is primitive recursive, and functions on
$\mathbb{N}^2\times X_\uparrow$ can be defined by cases
({prf:ref}`prop-standard-codings-products`(3) and
{prf:ref}`prop-primitive-recursive-encoded`(3)). All values of $h$ belong to
$A$. If $x\in A$, there are $n$ and $s$ with $(s,(n,x))\in Q$, and $h(\langle
s,\langle n,\ulcorner x\urcorner\rangle\rangle)=x$.

(4) implies (5), since $\emptyset$ is the set of values of the function with empty
domain, and primitive recursive functions are partial recursive
({prf:ref}`prop-partial-recursive-closure`(1)).

(5) implies (1). By {prf:ref}`thm-index-existence`(2) there is an $e$ with
$\varphi_e(n)\simeq\ulcorner h(n)\urcorner$ for all $n\in\mathbb{N}$. By
{prf:ref}`prop-stage-evaluation-basic`(3), $x\in A$ if and only if there is an
$m\in\mathbb{N}$ with $\varphi_{e,(m)_0}((m)_1)=\ulcorner x\urcorner$. Let $Q$ be the
set of all $(m,x)\in\mathbb{N}\times X$ with this property. It is primitive recursive
by {prf:ref}`thm-stage-evaluation-primitive-recursive`. So
$x\mapsto\mu m\,(1\mathbin{\dot-}\chi_Q(m,x)=0)$ is a partial recursive function, by
{prf:ref}`prop-partial-recursive-closure`(6), and its domain is $A$.
:::

:::{prf:corollary} Images
:label: cor-enumerable-image

Let $X$ and $Y$ be encoded sets, let $f\colon\subseteq X\to Y$ be partial recursive,
and let $A\subseteq X$ be enumerable. The set $f(A)=\{f(x):x\in A,\ f(x)\downarrow\}$
is enumerable. In particular, if $R\subseteq Y\times X$ is enumerable, then the
projection $\{x\in X:(y,x)\in R\text{ for some }y\in Y\}$ is enumerable.
:::

:::{prf:proof}
By {prf:ref}`thm-enumerable-characterisation` there is a partial recursive
$h\colon\subseteq\mathbb{N}\to X$ whose set of values is $A$. The set of values of the
partial recursive function $f\circ h$ is $f(A)$, so $f(A)$ is enumerable by the same
theorem. The projection of $R$ is the image of $R$ under the primitive recursive
function $(y,x)\mapsto x$.
:::

:::{prf:theorem} Post's complementation theorem
:label: thm-post-complementation

Let $X$ be an encoded set. A set $A\subseteq X$ is computable if and only if $A$ and
$X\setminus A$ are enumerable.
:::

:::{prf:proof}
If $A$ is computable, then so is $X\setminus A$
({prf:ref}`prop-computable-set-closure`(2)), and both are enumerable
({prf:ref}`prop-enumerable-set-closure`(2)). Conversely, let $A$ be the domain
of $f\colon\subseteq X\to\mathbb{N}$ and $X\setminus A$ the domain of
$g\colon\subseteq X\to\mathbb{N}$, with $f$ and $g$ partial recursive. By composition
with constant functions we can assume that $f(x)=1$ for all $x\in A$ and $g(x)=0$ for
all $x\in X\setminus A$. The domains are disjoint and their union is $X$, so the
function that extends $f$ and $g$ is $\chi_A$. It is partial recursive by
{prf:ref}`prop-merging-partial-functions`(2), and it is total. So $A$ is
computable.
:::

(sec-rice-halting-problem)=
## Rice's theorem and the halting problem

:::{prf:theorem} Rice's theorem
:label: thm-rice

1. Let $\mathcal{C}$ be a set of partial functions $\mathbb{N}\to\mathbb{N}$ such
   that the set $\{e\in\mathbb{N}:\varphi_e\in\mathcal{C}\}$ is computable. If
   $\mathcal{C}$ contains one partial recursive function, then it contains all partial
   recursive functions $\mathbb{N}\to\mathbb{N}$.
1. Let $I\subseteq\mathbb{N}$ be an *index set*, that is, a set such that for
   all $a,b\in\mathbb{N}$ with $\varphi_a=\varphi_b$ we have $a\in I$ if and only if
   $b\in I$. The set $I$ is computable if and only if $I=\emptyset$ or $I=\mathbb{N}$.
:::

:::{prf:proof}
(1) Let $I=\{e\in\mathbb{N}:\varphi_e\in\mathcal{C}\}$, let $f\in\mathcal{C}$ be
partial recursive, and let $g\colon\subseteq\mathbb{N}\to\mathbb{N}$ be partial
recursive. Let
$$
\psi(e,x)\simeq
\begin{cases}
g(x) & \text{if } e\in I,\\
f(x) & \text{if } e\notin I.
\end{cases}
$$
As $I$ is computable, $\psi\colon\subseteq\mathbb{N}^2\to\mathbb{N}$ is partial
recursive, by {prf:ref}`prop-partial-recursive-cases`. By
{prf:ref}`thm-recursion-theorem`(2) there is an $e$ with
$\varphi_e(x)\simeq\psi(e,x)$ for all $x$. If $e\notin I$, then
$\varphi_e=f\in\mathcal{C}$, so $e\in I$, a contradiction. Hence $e\in I$. Then
$\varphi_e\in\mathcal{C}$ and $\varphi_e=g$, so $g\in\mathcal{C}$.

(2) The sets $\emptyset$ and $\mathbb{N}$ are computable
({prf:ref}`prop-computable-set-closure`(1)). Conversely, let $I$ be a
computable index set with an element $a$, and let $\mathcal{C}=\{\varphi_e:e\in I\}$.
If $\varphi_b\in\mathcal{C}$, then $\varphi_b=\varphi_e$ for some $e\in I$, so
$b\in I$. Hence $\{e\in\mathbb{N}:\varphi_e\in\mathcal{C}\}=I$ is computable. As
$\mathcal{C}$ contains $\varphi_a$, it contains every partial recursive function by
(1). So $\varphi_b\in\mathcal{C}$ and $b\in I$ for every $b\in\mathbb{N}$
({prf:ref}`thm-index-existence`(1)).
:::

For example, there is no algorithm that decides from an index $e$ whether $\varphi_e$
is total, whether its domain is finite, or whether it is a given partial recursive
function.

:::{prf:theorem} Halting problem
:label: thm-halting-problem

Let $x\in\mathbb{N}$. The set $H_x=\{e\in\mathbb{N}:\varphi_e(x)\downarrow\}$ is
enumerable and not computable, and its complement $\mathbb{N}\setminus H_x$ is not
enumerable.
:::

:::{prf:proof}
The partial function $e\mapsto\varphi_e(x)$ is partial recursive by
{prf:ref}`thm-universal-function`(2) and
{prf:ref}`prop-partial-recursive-closure`(2), and $H_x$ is its domain. So $H_x$
is enumerable. The set $H_x$ is an index set. It contains $0$, as $\varphi_0$ is the
constant function $0$. It does not contain the indices of the partial recursive
function with empty domain, and such indices exist
({prf:ref}`prop-partial-recursive-closure`(1) and
{prf:ref}`thm-index-existence`(2)). So $H_x$ is not computable, by
{prf:ref}`thm-rice`(2). If $\mathbb{N}\setminus H_x$ were enumerable, then $H_x$
would be computable by {prf:ref}`thm-post-complementation`.
:::

{prf:ref}`thm-halting-problem` says that no algorithm decides, for a program $e$, whether its
computation with the fixed input $x$ stops. The versions for the set of all pairs $(x,e)$ with
$\varphi_e(x)\downarrow$, and for the input $x=e$, are in {prf:ref}`prop-halting-complete`.

(sec-many-one-reducibility)=
## Many-one reducibility

:::{prf:definition} Many-one and one-one reducibility
:label: def-many-one-reducibility

Let $X$ and $Y$ be encoded sets, $A\subseteq X$, and $B\subseteq Y$.

1. $A$ is *many-one reducible* to $B$, written $A\leq_mB$, if there is a
   computable function $f\colon X\to Y$ such that for all $x\in X$
   $$
   x\in A\quad\text{if and only if}\quad f(x)\in B .
   $$
   Such an $f$ is called a *reduction* of $A$ to $B$.
1. $A$ is *one-one reducible* to $B$, written $A\leq_1B$, if there is an
   injective reduction of $A$ to $B$.
1. $A$ and $B$ are *many-one equivalent*, written $A\equiv_mB$, if $A\leq_mB$
   and $B\leq_mA$, and *one-one equivalent*, written $A\equiv_1B$, if $A\leq_1B$
   and $B\leq_1A$.
:::

:::{prf:proposition}
:label: prop-many-one-preorder

Let $X,Y,Z$ be encoded sets, $A\subseteq X$, $B\subseteq Y$, and $C\subseteq Z$.

1. $A\leq_mA$ and $A\leq_1A$.
1. If $A\leq_mB$ and $B\leq_mC$, then $A\leq_mC$. If $A\leq_1B$ and $B\leq_1C$,
   then $A\leq_1C$.
1. If $A\leq_1B$, then $A\leq_mB$. If $A\equiv_1B$, then $A\equiv_mB$.
1. On the set of all subsets of $X$ the relations $\equiv_m$ and $\equiv_1$ are
   equivalence relations.
1. If $A\equiv_mB$, then $A\leq_mC$ if and only if $B\leq_mC$, and $C\leq_mA$ if
   and only if $C\leq_mB$. The same holds with $\equiv_1$ and $\leq_1$ in place of
   $\equiv_m$ and $\leq_m$.
:::

:::{prf:proof}
(1) The identity of $X$ is an injective reduction of $A$ to $A$.

(2) If $f$ is a reduction of $A$ to $B$ and $g$ is a reduction of $B$ to $C$, then
$g\circ f$ is computable ({prf:ref}`prop-partial-recursive-closure`(2)), and
$x\in A$ if and only if $f(x)\in B$, if and only if $g(f(x))\in C$. If $f$ and $g$ are
injective, so is $g\circ f$.

(3) This holds by definition.

(4) Reflexivity is (1), symmetry holds by definition, and transitivity follows from
(2).

(5) If $A\leq_mC$, then $B\leq_mA\leq_mC$, and if $C\leq_mA$, then $C\leq_mA\leq_mB$.
The converse implications follow by exchanging $A$ and $B$, and the proof for $\leq_1$
is the same.
:::

:::{prf:proposition}
:label: prop-many-one-preserves

Let $X$ and $Y$ be encoded sets, and let $A\subseteq X$ and $B\subseteq Y$ be sets
with $A\leq_mB$.

1. If $B$ is computable, then $A$ is computable.
1. If $B$ is enumerable, then $A$ is enumerable.
1. $X\setminus A\leq_mY\setminus B$, and if $A\leq_1B$, then
   $X\setminus A\leq_1Y\setminus B$.

:::

:::{prf:proof}
Let $f$ be a reduction of $A$ to $B$, so that $A=f^{-1}(B)$. Then (1) is
{prf:ref}`prop-computable-set-closure`(3) and (2) is
{prf:ref}`prop-enumerable-set-closure`(5). For (3), $x\in X\setminus A$ if and
only if $f(x)\in Y\setminus B$, so $f$ is also a reduction of $X\setminus A$ to
$Y\setminus B$.
:::

{prf:ref}`prop-many-one-preserves` is the usual way to prove that a set $B$ is
not computable: one reduces to $B$ a set $A$ that is known not to be computable, such
as a set $H_x$ of {prf:ref}`thm-halting-problem`. The next statement says that all
enumerable sets are reducible to the halting problem.

:::{prf:proposition} The halting problem is complete
:label: prop-halting-complete

Let
$$
K=\{e\in\mathbb{N}:\varphi_e(e)\downarrow\},\quad
K_0=\{(x,e)\in\mathbb{N}^2:\varphi_e(x)\downarrow\},\quad
H_x=\{e\in\mathbb{N}:\varphi_e(x)\downarrow\}\text{ for } x\in\mathbb{N}.
$$

1. If $X$ is an encoded set and $A\subseteq X$ is enumerable, then $A\leq_1K$,
   $A\leq_1K_0$, and $A\leq_1H_x$ for every $x\in\mathbb{N}$.
1. The sets $K$, $K_0$, and $H_x$, $x\in\mathbb{N}$, are enumerable, not computable,
   and one-one equivalent to each other, and their complements are not enumerable.
1. A subset $A$ of an encoded set is enumerable if and only if $A\leq_mK$.

:::

:::{prf:proof}
(1) Let $A$ be the domain of the partial recursive function
$f\colon\subseteq X\to\mathbb{N}$. The partial function $(x,y)\mapsto f(x)$ from
$X\times\mathbb{N}$ to $\mathbb{N}$ is partial recursive. By
{prf:ref}`cor-smn-parameters`(1) there is an injective primitive recursive
function $\sigma\colon X\to\mathbb{N}$ with $\varphi_{\sigma(x)}(y)\simeq f(x)$ for
all $x\in X$ and $y\in\mathbb{N}$. If $x\in A$, then $\varphi_{\sigma(x)}$ is total.
If $x\notin A$, then $\varphi_{\sigma(x)}$ has empty domain. So $\sigma$ is a
reduction of $A$ to $K$ and to every $H_y$, and the injective function
$x\mapsto(0,\sigma(x))$ is a reduction of $A$ to $K_0$.

(2) The partial functions $e\mapsto\varphi_e(e)$ and $(x,e)\mapsto\varphi_e(x)$ are
partial recursive by {prf:ref}`thm-universal-function`(2) and
{prf:ref}`prop-partial-recursive-closure`(2), so $K$ and $K_0$ are enumerable.
So are the sets $H_x$, by {prf:ref}`thm-halting-problem`. By (1) all these sets are
one-one reducible to each other. The set $H_0$ is not computable and its complement is
not enumerable, by {prf:ref}`thm-halting-problem`. As $H_0$ is reducible to each of
the other sets, the same holds for them, by {prf:ref}`prop-many-one-preserves`.

(3) If $A$ is enumerable, then $A\leq_mK$ by (1). The converse is
{prf:ref}`prop-many-one-preserves`(2), as $K$ is enumerable by (2).
:::

:::{prf:proposition} Computable bijections
:label: prop-many-one-bijection

Let $X$ and $Y$ be encoded sets.

1. Let $h\colon X\to Y$ be a bijection such that $h$ and $h^{-1}$ are computable.
   For every $B\subseteq Y$ we have $h^{-1}(B)\equiv_1B$, and so $h^{-1}(B)\equiv_mB$.
1. If the coding of $X$ is a bijection from $X$ to $\mathbb{N}$, then the coding
   and its inverse are computable. This is the case for $X=\mathbb{N}^n$ with $n\geq1$,
   for $X=\mathbb{N}\sqcup\mathbb{N}$, and for the set $X=\mathbb{N}^{<\mathbb{N}}$ of
   finite sequences.
:::

:::{prf:proof}
(1) The injective function $h$ is a reduction of $h^{-1}(B)$ to $B$. For $y\in Y$ we
have $y\in B$ if and only if $h^{-1}(y)\in h^{-1}(B)$, so $h^{-1}$ is an injective
reduction of $B$ to $h^{-1}(B)$. The second statement follows from
{prf:ref}`prop-many-one-preorder`(3).

(2) The coding $c\colon X\to\mathbb{N}$ is primitive recursive
({prf:ref}`prop-primitive-recursive-encoded`(2)). Its inverse
$c^{-1}\colon\mathbb{N}\to X$ is primitive recursive, because
$\ulcorner c^{-1}(n)\urcorner=n$, that is, it is given by the identity of
$\mathbb{N}$. Primitive recursive functions are computable
({prf:ref}`prop-partial-recursive-closure`(1)). The coding of $\mathbb{N}^n$ is
a bijection onto $\mathbb{N}$, as the pairing function is
({prf:ref}`prop-pairing-function-basic`), the coding of
$\mathbb{N}\sqcup\mathbb{N}$ maps one copy of $\mathbb{N}$ onto the even numbers and
the other copy onto the odd numbers, and the coding of $\mathbb{N}^{<\mathbb{N}}$ is a
bijection by {prf:ref}`prop-finite-sequences-primitive-recursive`(1).
:::

:::{prf:proposition} Transfer to natural numbers
:label: prop-many-one-natural-numbers

Let $X$ be a nonempty encoded set, let $x_0\in X$, and let $d\colon\mathbb{N}\to X$ be
the function with $d(\ulcorner x\urcorner)=x$ for $x\in X$ and $d(n)=x_0$ for all
other numbers $n$.

1. The function $d$ is computable, and $d^{-1}(A)\equiv_mA$ for every
   $A\subseteq X$. So every subset of a nonempty encoded set is many-one equivalent to
   a set of natural numbers.
1. If $x_0\notin A$, then $d^{-1}(A)=\{\ulcorner x\urcorner:x\in A\}$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-standard-codings-products`(3) the function
$\mathbb{N}\to X_\uparrow$ that maps $\ulcorner x\urcorner$ to $x$ and the other
numbers to $\uparrow$ is primitive recursive, and so is the function $X_\uparrow\to X$
that is the identity on $X$ and maps $\uparrow$ to $x_0$. Their composite is $d$. So
$d$ is computable, and it is a reduction of $d^{-1}(A)$ to $A$. The coding
$x\mapsto\ulcorner x\urcorner$ is computable, and it is a reduction of $A$ to
$d^{-1}(A)$, since $x\in A$ if and only if $d(\ulcorner x\urcorner)\in A$.

(2) If $x_0\notin A$, then $d(n)\in A$ if and only if $n$ is the code of an element of
$A$.
:::

(sec-many-one-degrees)=
## Many-one degrees

:::{prf:definition} Disjoint union of sets
:label: def-many-one-join

Let $X$ and $Y$ be encoded sets, $A\subseteq X$, and $B\subseteq Y$. The *disjoint
union*, or *join*, $A\oplus B$ is the subset of the encoded set $X\sqcup Y$ that
consists of the copies of the elements of $A$ in $X$ and the copies of the elements of
$B$ in $Y$. For $A,B\subseteq\mathbb{N}$ the coding of $\mathbb{N}\sqcup\mathbb{N}$
identifies $A\oplus B$ with the set $\{2n:n\in A\}\cup\{2n+1:n\in B\}$ of natural
numbers.
:::

:::{prf:proposition} The join is a least upper bound
:label: prop-many-one-join

Let $X,Y,Z$ be encoded sets, $A\subseteq X$, $B\subseteq Y$, and $C\subseteq Z$.

1. $A\leq_1A\oplus B$ and $B\leq_1A\oplus B$.
1. $A\oplus B\leq_mC$ if and only if $A\leq_mC$ and $B\leq_mC$.
:::

:::{prf:proof}
(1) The inclusions $X\to X\sqcup Y$ and $Y\to X\sqcup Y$ are primitive recursive
({prf:ref}`prop-standard-codings-products`(2)) and injective, and by definition
of $A\oplus B$ they are reductions of $A$ and of $B$ to $A\oplus B$.

(2) If $A\oplus B\leq_mC$, then $A\leq_mC$ and $B\leq_mC$ by (1) and
{prf:ref}`prop-many-one-preorder`(2),(3). Conversely, let $f\colon X\to Z$ and
$g\colon Y\to Z$ be reductions of $A$ and of $B$ to $C$. Let $h\colon X\sqcup Y\to Z$
be the function with $h(x)=f(x)$ for $x\in X$ and $h(y)=g(y)$ for $y\in Y$. By
definition of $A\oplus B$, $z\in A\oplus B$ if and only if $h(z)\in C$. It remains to
show that $h$ is computable. Let $F$ and $G$ be partial recursive functions with
$F(\ulcorner x\urcorner)=\ulcorner f(x)\urcorner$ and
$G(\ulcorner y\urcorner)=\ulcorner g(y)\urcorner$ for all $x\in X$ and $y\in Y$. Let
$r(n)$ be the remainder of $n$ divided by $2$. The partial function $H$ with
$H(n)\simeq F(\lfloor n/2\rfloor)$ if $r(n)=0$ and $H(n)\simeq G(\lfloor n/2\rfloor)$
if $r(n)=1$ is partial recursive by {prf:ref}`prop-partial-recursive-cases`,
and $H(\ulcorner z\urcorner)=\ulcorner h(z)\urcorner$ for all $z\in X\sqcup Y$.
:::

:::{prf:definition} Many-one degree
:label: def-many-one-degree

The *many-one degrees* are the equivalence classes of the relation $\equiv_m$ on
the set of all subsets of $\mathbb{N}$ (compare
{prf:ref}`prop-many-one-preorder`(4)). Their set is denoted by $\mathcal{D}_m$.
For a subset $A$ of a nonempty encoded set the *degree* $\deg_m(A)$ of $A$ is the
class of the sets $B\subseteq\mathbb{N}$ with $B\equiv_mA$, which is a many-one degree
by {prf:ref}`prop-many-one-natural-numbers` and {prf:ref}`prop-many-one-preorder`.
For $\mathbf{a},\mathbf{b}\in\mathcal{D}_m$ let $\mathbf{a}\leq\mathbf{b}$ if
$A\leq_mB$ for some, equivalently for all, $A\in\mathbf{a}$ and $B\in\mathbf{b}$.
:::

:::{prf:theorem} The order of the many-one degrees
:label: thm-many-one-semilattice

Let $A$ and $B$ be subsets of nonempty encoded sets.

1. $\deg_m(A)=\deg_m(B)$ if and only if $A\equiv_mB$, and $\deg_m(A)\leq\deg_m(B)$
   if and only if $A\leq_mB$.
1. The relation $\leq$ is a partial order on $\mathcal{D}_m$.
1. In $(\mathcal{D}_m,\leq)$ the degree $\deg_m(A\oplus B)$ is the least upper
   bound of $\deg_m(A)$ and $\deg_m(B)$. So any two many-one degrees have a least upper
   bound, that is, $(\mathcal{D}_m,\leq)$ is an upper semilattice.
:::

:::{prf:proof}
(1) Let $A'\in\deg_m(A)$ and $B'\in\deg_m(B)$, so that $A',B'\subseteq\mathbb{N}$,
$A'\equiv_mA$, and $B'\equiv_mB$. By {prf:ref}`prop-many-one-preorder`(5),
$A'\leq_mB'$ if and only if $A\leq_mB$. This is the second statement. The first
follows, since $\deg_m(A)=\deg_m(B)$ if and only if $A'\equiv_mB'$.

(2) Reflexivity and transitivity follow from
{prf:ref}`prop-many-one-preorder`(1),(2). If $\mathbf{a}\leq\mathbf{b}$ and
$\mathbf{b}\leq\mathbf{a}$, then $A\equiv_mB$ for $A\in\mathbf{a}$ and
$B\in\mathbf{b}$, so $\mathbf{a}=\mathbf{b}$.

(3) By (1) and {prf:ref}`prop-many-one-join`(1), $\deg_m(A\oplus B)$ is an
upper bound. Let $\mathbf{c}=\deg_m(C)$ be an upper bound, $C\subseteq\mathbb{N}$.
Then $A\leq_mC$ and $B\leq_mC$ by (1), so $A\oplus B\leq_mC$ by
{prf:ref}`prop-many-one-join`(2), that is, $\deg_m(A\oplus B)\leq\mathbf{c}$.
:::

:::{prf:proposition} Degrees of computable sets
:label: prop-many-one-computable-degrees

1. The degrees $\deg_m(\emptyset)=\{\emptyset\}$ and
   $\deg_m(\mathbb{N})=\{\mathbb{N}\}$ are two different minimal elements of
   $\mathcal{D}_m$, and neither of them is below the other.
1. The computable sets $A\subseteq\mathbb{N}$ with $A\neq\emptyset$ and
   $A\neq\mathbb{N}$ form a many-one degree $\mathbf{0}_m$, and
   $\mathbf{0}_m\leq\mathbf{a}$ for every degree $\mathbf{a}$ other than the two
   degrees in (1).
1. The degree of $K=\{e\in\mathbb{N}:\varphi_e(e)\downarrow\}$ is the greatest
   degree that contains an enumerable set, and it is different from $\mathbf{0}_m$.
:::

:::{prf:proof}
(1) If $A\leq_m\emptyset$ by a reduction $f$, then $x\in A$ implies
$f(x)\in\emptyset$, so $A=\emptyset$. If $A\leq_m\mathbb{N}$ by $f$, then
$f(x)\in\mathbb{N}$ implies $x\in A$ for all $x$, so $A=\mathbb{N}$. Hence the only
set $A\subseteq\mathbb{N}$ with $A\leq_m\emptyset$ is $\emptyset$, and the only one
with $A\leq_m\mathbb{N}$ is $\mathbb{N}$.

(2) Let $A\subseteq\mathbb{N}$ be computable and let $B\subseteq\mathbb{N}$,
$B\neq\emptyset$, and $B\neq\mathbb{N}$. Choose $b\in B$ and
$c\in\mathbb{N}\setminus B$. The function with value $b$ on $A$ and $c$ outside $A$ is
computable ({prf:ref}`prop-computable-set-closure`(4)), and it is a reduction
of $A$ to $B$. So $A\leq_mB$. In particular, two computable sets other than
$\emptyset$ and $\mathbb{N}$ are many-one equivalent. A set that is many-one
equivalent to a computable set is computable
({prf:ref}`prop-many-one-preserves`(1)), and by (1) a set that is many-one
equivalent to a set other than $\emptyset$ and $\mathbb{N}$ is itself different from
$\emptyset$ and $\mathbb{N}$. So these sets form a degree $\mathbf{0}_m$, and
$\mathbf{0}_m\leq\deg_m(B)$ for all $B$ as above.

(3) By {prf:ref}`prop-halting-complete` the set $K$ is enumerable, $A\leq_mK$
for every enumerable set $A\subseteq\mathbb{N}$, and $K$ is not computable.
:::

Because of the two degrees in part (1) of {prf:ref}`prop-many-one-computable-degrees` the
partial order $\mathcal{D}_m$ has no least element. Often the sets $\emptyset$ and $\mathbb{N}$
are left out, so that $\mathbf{0}_m$ is the least degree. A coarser comparison of sets, in which
the computation of one set may use any number of questions about the other set, is Turing
reducibility ([](#sec-turing-degrees)).

% history

In 1936 Church called a set recursively enumerable if it is the set of values of a recursive
function {cite:p}`Church1936`; this is apparently the first occurrence of the name (Section 17.7
of {cite}`Soare2016`). In the same year Kleene proved that the systems of equations which define
a total recursive function cannot be listed by a recursive function, and that a nonrecursive
function arises from one quantifier over a primitive recursive relation {cite:p}`Kleene1936`.
Post had found an equivalent notion in work of 1922 that was printed much later (Definition
II.1.9 of {cite}`Odifreddi1989`). The paper of 1944 that made these sets a subject of their own
takes over the terms of Church and Kleene {cite:p}`Post1944`. The characterisation in
{prf:ref}`thm-enumerable-characterisation` is attributed to Kleene by Odifreddi, and the form
with a quantifier over a recursive relation also to Rosser and Mostowski (Theorems II.1.10 and
II.1.16 of {cite}`Odifreddi1989`). {prf:ref}`thm-post-complementation`, named after Post, is
also in papers of Kleene of 1943 {cite:p}`Kleene1943` and of Mostowski of 1947
{cite:p}`Mostowski1947`, see Theorem II.1.19 of {cite}`Odifreddi1989`.

Turing's paper of 1936 shows that no machine decides whether a given machine will ever print a
given symbol {cite:p}`Turing1936`. The question whether a machine halts is a variant of it,
which Davis's book of 1958 treats {cite:p}`Davis1958`. Odifreddi calls the statement that the
set $K_0$ of {prf:ref}`prop-halting-complete` is enumerable and not computable the unsolvability
of the halting problem, and attributes it to Turing (Theorem II.2.7 of {cite}`Odifreddi1989`).
Rice proved {prf:ref}`thm-rice` in 1953 {cite:p}`Rice1953`.

Many-one and one-one reducibility are due to Post, whose paper of 1944 compares decision
problems by them, and by weaker reducibilities, and shows that the enumerable sets are exactly
the sets that are many-one reducible to $K$ ({cite}`Post1944`; Proposition III.2.4 of
{cite}`Odifreddi1989`). Myhill proved in 1955 that two sets of natural numbers which are one-one
reducible to each other correspond under a computable permutation ({cite}`Myhill1955`; Theorem
III.7.13 of {cite}`Odifreddi1989`).

The books that the text follows treat sets of natural numbers. The reducibilities are defined in
Definitions III.2.1 and III.7.1 of {cite}`Odifreddi1989` and Definitions 1.6.8 and 1.6.9 of
{cite}`Soare2016`; the version of {prf:ref}`prop-halting-complete`(3) for one-one reducibility
is remarked after Definition III.7.1 of {cite}`Odifreddi1989`. The closure properties of
computable and of enumerable sets are in Odifreddi's book (Proposition II.1.21 and Corollary
II.1.22 of {cite}`Odifreddi1989`). Avigad's book has the characterisation of enumerable sets
with a computable relation in (2) (Theorem 11.4.2 of {cite}`Avigad2023`), and the first two
parts of {prf:ref}`prop-many-one-preserves` (Propositions 11.3.4 and 11.4.6 of
{cite}`Avigad2023`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/Computability/RE.lean`, `Mathlib/Computability/Halting.lean` (by Mario Carneiro), and
`Mathlib/Computability/Reduce.lean` (by Minchao Wu and Mario Carneiro). Not in Mathlib are
{prf:ref}`thm-enumerable-characterisation`, {prf:ref}`cor-enumerable-image`, and
{prf:ref}`prop-halting-complete` and {prf:ref}`prop-many-one-computable-degrees`, and parts of
{prf:ref}`prop-computable-set-closure`, {prf:ref}`prop-enumerable-set-closure`, and
{prf:ref}`prop-many-one-preserves`. Carneiro describes the design of this development in
{cite}`Carneiro2019`.
