(sec-turing-degrees)=
# Relative computability and Turing degrees

A function $f$ is recursive in a function $g$ if the values of $f$ can be computed by
an algorithm that may, at any moment, ask for a value of $g$. The function $g$ is
called an oracle, because no method for finding its values is required. This compares
the difficulty of functions that are not computable: two functions have the same
Turing degree if each can be computed from the other. The entry defines the partial
functions that are recursive in a set of oracles, as the least class that contains the
oracles and some simple functions and is closed under the operations of the theory of
partial recursive functions ({prf:ref}`def-recursive-in`). It proves the basic
properties of this notion ({prf:ref}`prop-recursive-in-basic`), definition by
cases for partial functions ({prf:ref}`prop-relative-cases`), and the fact that
only countably many functions are recursive in countably many oracles
({prf:ref}`prop-oracles-finite-countable`). Turing reducibility and Turing
equivalence are introduced in {prf:ref}`def-turing-reducibility` and are shown to
be a preorder and an equivalence relation ({prf:ref}`thm-turing-preorder`);
{prf:ref}`prop-turing-sets-functions` compares functions, their graphs, sets, and
many-one reducibility, and {prf:ref}`rem-turing-total-functions` compares the
equivalence with that of [](#sec-computability-relations). The Turing degrees
({prf:ref}`def-turing-degree`) form a partially ordered set with a least element
({prf:ref}`thm-turing-degrees-order`), in which any two elements have a least upper
bound ({prf:ref}`thm-turing-join`). Every degree has only countably many degrees
below it, there are uncountably many degrees, and none of them is maximal
({prf:ref}`cor-turing-degrees-size`). {prf:ref}`ex-halting-degree` gives a
degree above the least one, and {prf:ref}`rem-turing-degrees-history` describes the
jump, which gives a larger degree explicitly.

The pairing function $\mathbb{N}\times\mathbb{N}\to\mathbb{N}$,
$(m,n)\mapsto\langle m,n\rangle$, is the bijection of
{prf:ref}`def-pairing-function`. A *partial function* $f\colon\subseteq X\to Y$
is a function from a subset of $X$ to $Y$; $f(x)\downarrow$ means that $f$ is defined at
$x$, and $f(x)\uparrow$ that it is not. For two expressions, $\simeq$ means that either
both are undefined, or both are defined and equal. A composite expression is defined only
if all its parts are: $f(h(x))\downarrow$ requires $h(x)\downarrow$, and
$\langle f(x),h(x)\rangle\downarrow$ requires $f(x)\downarrow$ and $h(x)\downarrow$. The
*characteristic function* $\chi_A\colon\mathbb{N}\to\mathbb{N}$ of a set
$A\subseteq\mathbb{N}$ has the value $1$ on $A$ and $0$ off $A$.

:::{prf:definition} Functions recursive in oracles
:label: def-recursive-in

Let $\mathcal{O}$ be a set of partial functions $\subseteq\mathbb{N}\to\mathbb{N}$, called
*oracles*. The class of the partial functions $\subseteq\mathbb{N}\to\mathbb{N}$ that
are *recursive in* $\mathcal{O}$ is the least class of partial functions
$\subseteq\mathbb{N}\to\mathbb{N}$ that contains the elements of $\mathcal{O}$, the
function with the constant value $0$, the successor function $n\mapsto n+1$, and the two
projections $\langle m,n\rangle\mapsto m$ and $\langle m,n\rangle\mapsto n$, and that
contains, with $f$ and $h$, the following partial functions.

1. (Pairing) The partial function $x\mapsto\langle f(x),h(x)\rangle$.
1. (Composition) The partial function $x\mapsto f(h(x))$.
1. (Primitive recursion) The partial function $p$ determined by
   $$
   p(\langle a,0\rangle)\simeq f(a),\qquad
   p(\langle a,n+1\rangle)\simeq
   h\bigl(\langle a,\langle n,p(\langle a,n\rangle)\rangle\rangle\bigr).
   $$
1. (Minimisation) The partial function whose value at $a$ is the least
   $n\in\mathbb{N}$ such that $f(\langle a,n\rangle)=0$ and $f(\langle a,i\rangle)\downarrow$
   for every $i<n$, and which is undefined at $a$ if there is no such $n$.

A partial function $f\colon\subseteq\mathbb{N}^k\to\mathbb{N}$ with $k\geq2$ is
*recursive in* $\mathcal{O}$ if the partial function
$\langle x_1,\langle x_2,\dots,x_k\rangle\dots\rangle\mapsto f(x_1,\dots,x_k)$ is. A total
function that is recursive in $\mathcal{O}$ is also called *computable in*
$\mathcal{O}$. For a partial function $g$, *recursive in $g$* means recursive in
$\{g\}$, and for a set $A\subseteq\mathbb{N}$, *recursive in $A$* means recursive in
$\chi_A$. A set is recursive in $\mathcal{O}$ if its characteristic function is.
:::

Another definition uses Turing machines with an oracle tape, on which the characteristic
function of the oracle is written.

:::{prf:proposition} Basic properties
:label: prop-recursive-in-basic

Let $f\colon\subseteq\mathbb{N}\to\mathbb{N}$ be a partial function and let $\mathcal{O}$
and $\mathcal{O}'$ be sets of partial functions $\subseteq\mathbb{N}\to\mathbb{N}$.

1. $f$ is recursive in the empty set if and only if $f$ is partial recursive.
1. If $f$ is recursive in $\mathcal{O}$ and every element of $\mathcal{O}$ is recursive
   in $\mathcal{O}'$, then $f$ is recursive in $\mathcal{O}'$. In particular, if
   $\mathcal{O}\subseteq\mathcal{O}'$, then every partial function that is recursive in
   $\mathcal{O}$ is recursive in $\mathcal{O}'$.
1. Every partial recursive function, and in particular every primitive recursive
   function, is recursive in $\mathcal{O}$.
1. If every element of $\mathcal{O}$ is partial recursive and $f$ is recursive in
   $\mathcal{O}$, then $f$ is partial recursive.
1. $f$ is partial recursive if and only if $f$ is recursive in every partial function
   $g\colon\subseteq\mathbb{N}\to\mathbb{N}$, and if and only if $f$ is recursive in some
   constant function.
:::

:::{prf:proof}
(1) Let $(z)_0$ and $(z)_1$ be the components of $z\in\mathbb{N}$, so that
$z=\langle(z)_0,(z)_1\rangle$. By {prf:ref}`prop-partial-recursive-closure`, the partial
recursive functions $\subseteq\mathbb{N}\to\mathbb{N}$ contain the four initial functions and are
closed under the four operations. For instance, the partial function $p$ in
{prf:ref}`def-recursive-in`(3) is $z\mapsto k((z)_1,(z)_0)$, where $k(0,a)\simeq f(a)$ and
$k(n+1,a)\simeq h(\langle a,\langle n,k(n,a)\rangle\rangle)$. So every partial function that is
recursive in $\emptyset$ is partial recursive.

Conversely, let $C$ be the class of the partial functions that are recursive in $\emptyset$. By
{prf:ref}`prop-primitive-recursive-unary`, $C$ contains every primitive recursive function
$\mathbb{N}\to\mathbb{N}$. By {prf:ref}`thm-index-existence`(2), every partial recursive
function $\subseteq\mathbb{N}\to\mathbb{N}$ is one of the partial functions $\varphi_e$ of
{prf:ref}`def-recursive-index`. We show $\varphi_e\in C$ by induction on $e$. In the cases
(1) to (4) of that definition, $\varphi_e$ is an initial function, or it arises from some
$\varphi_a$ and $\varphi_b$ with $a,b<e$ by pairing, primitive recursion, or composition. In case
(5) there is $a<e$ such that $\varphi_e(z)\simeq(z)_1+m(z)$, where $m(z)$ is the least $n$ with
$\varphi_a(\langle(z)_0,(z)_1+n\rangle)=0$ such that
$\varphi_a(\langle(z)_0,(z)_1+i\rangle)\downarrow$ for every $i<n$. The partial function $m$ arises
by minimisation from the composition of $\varphi_a$ with the primitive recursive function
$\langle z,n\rangle\mapsto\langle(z)_0,(z)_1+n\rangle$, and $\varphi_e$ is the composition of the
primitive recursive function $\langle u,v\rangle\mapsto u+v$ with the pairing of
$z\mapsto(z)_1$ and $m$. So $\varphi_e\in C$.

(2) The class of the partial functions that are recursive in $\mathcal{O}'$ contains the
four initial functions and, by assumption, the elements of $\mathcal{O}$, and it is closed
under the four operations. So it contains the least class with these properties, the class
of the partial functions that are recursive in $\mathcal{O}$. If
$\mathcal{O}\subseteq\mathcal{O}'$, the assumption holds, since the elements of
$\mathcal{O}'$ are recursive in $\mathcal{O}'$.

(3) A partial recursive function is recursive in $\emptyset\subseteq\mathcal{O}$ by (1), so
it is recursive in $\mathcal{O}$ by (2). Primitive recursive functions are partial
recursive.

(4) By (1) every element of $\mathcal{O}$ is recursive in $\emptyset$. So $f$ is recursive
in $\emptyset$ by (2), and partial recursive by (1).

(5) A partial recursive function is recursive in every $g$ by (3), in particular in the
constant functions. A constant function is partial recursive, so a partial function that is
recursive in a constant function is partial recursive by (4).
:::

The closure properties combine in the usual way. If $f\colon\subseteq\mathbb{N}^k\to\mathbb{N}$
and $h_1,\dots,h_k\colon\subseteq\mathbb{N}\to\mathbb{N}$ are recursive in $\mathcal{O}$,
then so is $x\mapsto f(h_1(x),\dots,h_k(x))$, by pairing and composition, and by
{prf:ref}`prop-recursive-in-basic`(3) every primitive recursive function can be used
in such a composition. Definition by cases needs more care, because the case that does not
apply may be undefined.

:::{prf:proposition} Definition by cases
:label: prop-relative-cases

Let $\mathcal{O}$ be a set of partial functions $\subseteq\mathbb{N}\to\mathbb{N}$, let
$f,g\colon\subseteq\mathbb{N}\to\mathbb{N}$ be recursive in $\mathcal{O}$, and let
$p\colon\mathbb{N}\to\mathbb{N}$ be a total function that is computable in $\mathcal{O}$.
The partial function $c$ with
$$
c(x)\simeq
\begin{cases}
f(x)&\text{if }p(x)=0,\\
g(x)&\text{if }p(x)\neq0
\end{cases}
$$
is recursive in $\mathcal{O}$.
:::

:::{prf:proof}
Let $F$ be the partial function defined by primitive recursion from the function with
constant value $0$ and the partial function $\langle a,\langle n,i\rangle\rangle\mapsto f(a)$,
which is recursive in $\mathcal{O}$ as the composition of $f$ with a projection. So
$$
F(\langle a,0\rangle)=0\qquad\text{and}\qquad
F(\langle a,n\rangle)\simeq f(a)\ \text{ for every }n\geq1,
$$
the latter by induction on $n$: for $n=1$ it holds since $F(\langle a,0\rangle)$ is defined;
if it holds for $n$, then $F(\langle a,n+1\rangle)$ is $f(a)$ if $F(\langle a,n\rangle)$ is
defined, that is, if $f(a)\downarrow$, and it is undefined otherwise. Let $G$ be the partial
function obtained in the same way from $g$. With $\operatorname{sg}(n)=0$ for $n=0$ and
$\operatorname{sg}(n)=1$ for $n\geq1$, which is a primitive recursive function,
$$
c(x)\simeq F\bigl(\langle x,1-\operatorname{sg}(p(x))\rangle\bigr)+
G\bigl(\langle x,\operatorname{sg}(p(x))\rangle\bigr).
$$
Indeed, if $p(x)=0$, the second summand is $0$ and the first one is $f(x)$, and if
$p(x)\neq0$, the first summand is $0$ and the second one is $g(x)$. The right-hand side is
composed of partial functions that are recursive in $\mathcal{O}$ and of primitive recursive
functions, so it is recursive in $\mathcal{O}$ by
{prf:ref}`prop-recursive-in-basic`(3).
:::

:::{prf:proposition} Countably many oracles
:label: prop-oracles-finite-countable

Let $\mathcal{O}$ be a set of partial functions $\subseteq\mathbb{N}\to\mathbb{N}$.

1. A partial function $f\colon\subseteq\mathbb{N}\to\mathbb{N}$ is recursive in
   $\mathcal{O}$ if and only if there is a finite subset $\mathcal{O}_0$ of $\mathcal{O}$
   such that $f$ is recursive in $\mathcal{O}_0$.
1. If $\mathcal{O}$ is countable, then the set of the partial functions
   $\subseteq\mathbb{N}\to\mathbb{N}$ that are recursive in $\mathcal{O}$ is countable.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-recursive-in-basic`(2), a partial function that is recursive in
a subset of $\mathcal{O}$ is recursive in $\mathcal{O}$. Let $C$ be the class of the partial
functions that are recursive in some finite subset of $\mathcal{O}$. It contains the initial
functions and every $g\in\mathcal{O}$, which is recursive in $\{g\}$. If $f$ is recursive in
$\mathcal{O}_0$ and $h$ in $\mathcal{O}_1$, then both are recursive in
$\mathcal{O}_0\cup\mathcal{O}_1$, and so is every partial function obtained from them by one
of the four operations. So $C$ is closed under the operations, and it contains all partial
functions that are recursive in $\mathcal{O}$.

(2) Let $C_0$ be the set that consists of the four initial functions and the elements of
$\mathcal{O}$, and let $C_{n+1}$ consist of the elements of $C_n$ and of all partial
functions that arise from elements of $C_n$ by one of the four operations. By induction,
every $C_n$ is countable, and so is the union $C$ of all $C_n$. Since
$C_0\subseteq C_1\subseteq\dots$, any two elements of $C$ lie in a common $C_n$. So $C$ is
closed under the operations, and it contains all partial functions that are recursive in
$\mathcal{O}$.
:::

:::{prf:definition} Turing reducibility and Turing equivalence
:label: def-turing-reducibility

Let $f,g\colon\subseteq\mathbb{N}\to\mathbb{N}$ be partial functions. The partial function
$f$ is *Turing reducible* to $g$, in symbols $f\leq_Tg$, if $f$ is recursive in $g$. The partial functions $f$ and $g$ are
*Turing equivalent*, in symbols $f\equiv_Tg$, if $f\leq_Tg$ and $g\leq_Tf$. For sets
$A,B\subseteq\mathbb{N}$, $A\leq_TB$ means $\chi_A\leq_T\chi_B$, and $A\equiv_TB$ means
$\chi_A\equiv_T\chi_B$; mixed expressions such as $f\leq_TB$ are understood in the same way.
:::

:::{prf:theorem}
:label: thm-turing-preorder

Let $f,g,h\colon\subseteq\mathbb{N}\to\mathbb{N}$ be partial functions.

1. $f\leq_Tf$, and if $f\leq_Tg$ and $g\leq_Th$, then $f\leq_Th$.
1. Turing equivalence is an equivalence relation on the set of the partial functions
   $\subseteq\mathbb{N}\to\mathbb{N}$.
1. If $f$ is partial recursive, then $f\leq_Tg$.
1. $f$ is partial recursive if and only if $f\leq_Tg'$ for every partial function
   $g'\colon\subseteq\mathbb{N}\to\mathbb{N}$, and if and only if $f\leq_Tg'$ for some
   constant function $g'$.
:::

:::{prf:proof}
(1) An oracle is recursive in itself by definition, and transitivity is
{prf:ref}`prop-recursive-in-basic`(2) for $\mathcal{O}=\{g\}$ and
$\mathcal{O}'=\{h\}$.

(2) Reflexivity and transitivity follow from (1), and the relation is symmetric by its
definition.

(3) and (4) are parts (3) and (5) of {prf:ref}`prop-recursive-in-basic`.
:::

:::{prf:proposition} Functions, graphs, and sets
:label: prop-turing-sets-functions

Let $A,B\subseteq\mathbb{N}$.

1. Every total function $f\colon\mathbb{N}\to\mathbb{N}$ is Turing equivalent to the set
   $G_f=\{\langle x,y\rangle:f(x)=y\}$.
1. If $A$ is many-one reducible to $B$, then $A\leq_TB$.
1. $A\equiv_T\mathbb{N}\setminus A$.
1. If $B$ is computable and $A\leq_TB$, then $A$ is computable. If $A$ is computable, then
   $A\leq_Tg$ for every partial function $g\colon\subseteq\mathbb{N}\to\mathbb{N}$.
:::

:::{prf:proof}
Primitive recursive functions are recursive in every oracle
({prf:ref}`prop-recursive-in-basic`(3)).

(1) Let $e$ be the primitive recursive function with $e(y,z)=1$ if $y=z$ and $e(y,z)=0$
otherwise. The characteristic function of $G_f$ is $\langle x,y\rangle\mapsto e(f(x),y)$, so
$G_f\leq_Tf$. Conversely, $f(x)$ is the least $y$ with
$1-\chi_{G_f}(\langle x,y\rangle)=0$, and $\chi_{G_f}$ is total, so $f$ arises by
minimisation from a function that is computable in $G_f$.

(2) There is a computable function $h\colon\mathbb{N}\to\mathbb{N}$ with $x\in A$ if and only
if $h(x)\in B$, for all $x\in\mathbb{N}$. So $\chi_A=\chi_B\circ h$, and $h$ is recursive in
$B$ by {prf:ref}`prop-recursive-in-basic`(3).

(3) The characteristic function of $\mathbb{N}\setminus A$ is $x\mapsto1-\chi_A(x)$, so
$\mathbb{N}\setminus A\leq_TA$. Applied to $\mathbb{N}\setminus A$, this gives
$A\leq_T\mathbb{N}\setminus A$.

(4) If $B$ is computable, then $\chi_B$ is partial recursive, and $\chi_A$ is partial
recursive by {prf:ref}`prop-recursive-in-basic`(4). As it is total, $A$ is computable.
The second claim is {prf:ref}`thm-turing-preorder`(3) for $f=\chi_A$.
:::

By {prf:ref}`prop-turing-sets-functions`(1), questions about Turing reducibility of
total functions can be reduced to sets.

:::{prf:remark} Total and partial functions
:label: rem-turing-total-functions

Points of $2^{\mathbb{N}}$ are total functions from $\mathbb{N}$ to $\{0,1\}$, and for them
the relation $\leq_T$ of {prf:ref}`def-turing-reducibility` is the relation “$x$ is
recursive in $y$” of {prf:ref}`def-turing-equivalence`. So the equivalence relation
$\equiv_T$ on $2^{\mathbb{N}}$ studied in [](#sec-computability-relations) is the
restriction of the Turing equivalence of this entry to $2^{\mathbb{N}}$: the class of
$x\in2^{\mathbb{N}}$ is the set of the elements of $2^{\mathbb{N}}$ that are Turing equivalent
to $x$, and these classes correspond to the Turing degrees of sets of natural numbers. In this
entry the oracles and the functions compared may be partial. If the value
$g(n)$ of a partial oracle is asked for and $g(n)\uparrow$, then the computation has no
result, and nothing is learned from it; this is the effect of the convention that a composite
expression is defined only if all its parts are. The classical theory of the Turing degrees
is about total functions.
:::

:::{prf:definition} Turing degree
:label: def-turing-degree

The *Turing degree* $\deg(f)$ of a partial function
$f\colon\subseteq\mathbb{N}\to\mathbb{N}$ is its equivalence class for Turing equivalence, and
the Turing degree of a set $A\subseteq\mathbb{N}$ is $\deg(A)=\deg(\chi_A)$. The set of all
Turing degrees is denoted by $\mathcal{D}$. For partial functions $f$ and $g$,
$$
\deg(f)\leq\deg(g)\quad\text{if and only if}\quad f\leq_Tg ;
$$
by {prf:ref}`thm-turing-preorder`(1) this does not depend on the choice of $f$ and $g$ in
their classes. The degree of the function with constant value $0$ is denoted by $0$.
:::

:::{prf:theorem} The order of the degrees
:label: thm-turing-degrees-order

The relation $\leq$ is a partial order on the set $\mathcal{D}$ of the Turing degrees. The
degree $0$ is its least element, and the elements of the class $0$ are exactly the partial
recursive functions $\subseteq\mathbb{N}\to\mathbb{N}$.
:::

:::{prf:proof}
The relation is reflexive and transitive by {prf:ref}`thm-turing-preorder`(1). If
$\deg(f)\leq\deg(g)$ and $\deg(g)\leq\deg(f)$, then $f\equiv_Tg$, so $\deg(f)=\deg(g)$. The
constant function $0$ is partial recursive, so $0\leq\deg(g)$ for every $g$, by
{prf:ref}`thm-turing-preorder`(3). A partial recursive function $f$ satisfies
$f\leq_T0$ and $0\leq_Tf$ by the same theorem, so it belongs to the class $0$. Conversely, if
$f$ belongs to this class, then $f\leq_T0$, and $f$ is partial recursive by
{prf:ref}`thm-turing-preorder`(4).
:::

:::{prf:theorem} Joins
:label: thm-turing-join

For partial functions $f,g\colon\subseteq\mathbb{N}\to\mathbb{N}$ let $f\oplus g$ be the
partial function with $(f\oplus g)(2n)\simeq f(n)$ and $(f\oplus g)(2n+1)\simeq g(n)$ for all
$n\in\mathbb{N}$.

1. The degree $\deg(f\oplus g)$ is the least upper bound of $\deg(f)$ and $\deg(g)$ in
   $\mathcal{D}$. So any two Turing degrees have a least upper bound.
1. Every countable set of Turing degrees has an upper bound in $\mathcal{D}$.

:::

:::{prf:proof}
(1) The functions $n\mapsto2n$ and $n\mapsto2n+1$ are primitive recursive, and
$f(n)\simeq(f\oplus g)(2n)$ and $g(n)\simeq(f\oplus g)(2n+1)$. So $f\leq_Tf\oplus g$ and
$g\leq_Tf\oplus g$. Let $h$ be a partial function with $f\leq_Th$ and $g\leq_Th$. The partial
functions $m\mapsto f(\lfloor m/2\rfloor)$ and $m\mapsto g(\lfloor m/2\rfloor)$ are recursive
in $h$, because $m\mapsto\lfloor m/2\rfloor$ is primitive recursive. The value
$(f\oplus g)(m)$ is given by the first one if the remainder of $m$ modulo $2$ is $0$, and by
the second one otherwise. So $f\oplus g$ is recursive in $h$ by
{prf:ref}`prop-relative-cases`.

(2) The empty set has the upper bound $0$. The elements of a nonempty countable set of
degrees can be written as $\deg(g_0),\deg(g_1),\dots$, with repetitions if necessary. Let $h$
be the partial function with $h(\langle n,x\rangle)\simeq g_n(x)$ for all $n$ and $x$. For
every $n$, the function $x\mapsto\langle n,x\rangle$ is primitive recursive, so
$g_n\leq_Th$, and $\deg(h)$ is an upper bound.
:::

For the degrees of sets $A,B\subseteq\mathbb{N}$ one takes the set
$A\oplus B=\{2x:x\in A\}\cup\{2x+1:x\in B\}$, which has the characteristic function
$\chi_A\oplus\chi_B$. The least upper bound in $\mathcal{D}$ of the degrees of two sets is
therefore again the degree of a set.

:::{prf:corollary} Number of degrees
:label: cor-turing-degrees-size

1. For every Turing degree $d$ the set $\{e\in\mathcal{D}:e\leq d\}$ is countable, and $d$
   is a countable set of partial functions.
1. The set of the Turing degrees of sets of natural numbers is uncountable.
1. For every Turing degree $d$ there is a set $A\subseteq\mathbb{N}$ whose degree satisfies
   $\deg(A)\not\leq d$, and there is a Turing degree $e$ with $d<e$. So $\mathcal{D}$ has no
   maximal element.

:::

:::{prf:proof}
(1) Let $d=\deg(g)$. The set $P$ of the partial functions that are recursive in $g$ is
countable by {prf:ref}`prop-oracles-finite-countable`(2). The class $d$ is contained in
$P$, and the degrees $e\leq d$ are the degrees of the elements of $P$.

(2) The set of all subsets of $\mathbb{N}$ is uncountable. If the degrees of sets formed a
countable set, then the characteristic functions of all sets $A\subseteq\mathbb{N}$ would
belong to the union of countably many degrees, which is a countable set by (1).

(3) By (1) and (2) there is a set $A$ with $\deg(A)\not\leq d$. Let $e$ be the least upper
bound of $d$ and $\deg(A)$, which exists by {prf:ref}`thm-turing-join`(1). Then $d\leq e$,
and $d\neq e$, since otherwise $\deg(A)\leq e=d$.
:::

:::{prf:example}
:label: ex-halting-degree

Let $K\subseteq\mathbb{N}$ be an enumerable set that is not computable; such sets exist by
{prf:ref}`thm-halting-problem`. Its characteristic function is not partial recursive, so
$\deg(K)>0$ by {prf:ref}`thm-turing-degrees-order`. By
{prf:ref}`prop-turing-sets-functions`(3), $K\equiv_T\mathbb{N}\setminus K$. The set
$\mathbb{N}\setminus K$ is not many-one reducible to $K$: a set that is many-one reducible to
an enumerable set is enumerable ({prf:ref}`prop-many-one-preserves`), and if $K$ and its
complement were enumerable, $K$ would be computable by
{prf:ref}`thm-post-complementation`. So the converse of
{prf:ref}`prop-turing-sets-functions`(2) fails, and a degree can contain sets that are
enumerable and sets that are not.
:::

:::{prf:remark} The jump
:label: rem-turing-degrees-history

With total functions in place of partial ones, the degrees are an
upper semilattice of the cardinality of the continuum with a least and no maximal element, and
every degree has at most countably many predecessors. That no degree is maximal can also be proved with
the *jump* of a set $A$, the halting problem for computations with the oracle $A$, whose
degree is larger than that of $A$; it gives an explicit larger degree, where
{prf:ref}`cor-turing-degrees-size` uses a counting argument. In the order of the degrees of total functions, two degrees need not have a greatest
lower bound.
:::

% history

Computation with an oracle first appears in Turing's dissertation, printed in 1939. A machine is
supplied there with an unspecified means of answering certain questions on natural numbers,
which Turing called an oracle (Section 4 of {cite}`Turing1939`). The device served to find a
problem of a more complicated form than those which the rest of the paper treats, and Turing
showed that the halting problem for machines with an oracle cannot be solved with that oracle
(Section 17.4 of {cite}`Soare2016`). Odifreddi attributes to this paper the definition of the
functions recursive in a given function (Definition II.3.1 of {cite}`Odifreddi1989`).

Post took the idea up in 1944, and proposed to say that two unsolvable problems have the same
degree of unsolvability when each can be reduced to the other, and asked whether there are
different degrees among the enumerable sets that are not computable {cite:p}`Post1944`. The
Turing degrees as classes of an equivalence relation are attributed to a note of Post of 1948
(Definition II.3.3 of {cite}`Odifreddi1989`). Post, who died in 1954, had handed the notes to
Kleene, and the joint paper of that year is the first systematic study of the order of the
degrees {cite:p}`KleenePost1954`. It contains the results on the order for total functions that
{prf:ref}`rem-turing-degrees-history` lists (Proposition V.1.12 of {cite}`Odifreddi1989`) and
develops the properties of the jump (Section 17.5.4 of {cite}`Soare2016`). Post's question was
answered by Muchnik in 1956 {cite:p}`Muchnik1956` and by Friedberg in 1957
{cite:p}`Friedberg1957`, independently: there are enumerable sets neither of which is recursive
in the other. That two degrees need not have a greatest lower bound is a theorem of Kleene, Post,
and Spector (Theorem V.4.7 of {cite}`Odifreddi1989`).

The definition of Turing reducibility for partial functions follows Odifreddi, who first treats
total functions (Definition II.3.2 of {cite}`Odifreddi1989`) and then partial oracles
(Definition II.3.5 of {cite}`Odifreddi1989`). The classical theory is about total functions, and
Soare defines reducibility for sets, by Turing machines with an oracle tape (Definitions 3.2.1
and 3.2.2 of {cite}`Soare2016`); the case of a total function is reduced to that of its graph
(Definition 3.2.2(vi) of {cite}`Soare2016`). For the degrees of sets, the join of
{prf:ref}`thm-turing-join` is in Definition V.1.1 and Proposition V.1.2, p. 449 of
{cite}`Odifreddi1989` and in Definition 3.4.1(v) and Exercise 3.4.6 of {cite}`Soare2016`, and
{prf:ref}`cor-turing-degrees-size` is contained in Proposition V.1.12 of {cite}`Odifreddi1989`
and its proof. For {prf:ref}`prop-turing-sets-functions` see also Section 11.8 of Avigad's book
{cite:p}`Avigad2023`.

% formalisation-note

The definitions and the statements on reducibility of this entry are formalised in Mathlib, in
the files `Mathlib/Computability/RecursiveIn.lean` and `Mathlib/Computability/TuringDegree.lean`
(by Tanner Duve and Elan Roth). There, as in this entry, the oracles and the functions compared
may be partial. {prf:ref}`prop-relative-cases`, {prf:ref}`prop-oracles-finite-countable`, and
{prf:ref}`prop-turing-sets-functions`, {prf:ref}`thm-turing-join`, and
{prf:ref}`cor-turing-degrees-size` are not in Mathlib, and neither is the jump of
{prf:ref}`rem-turing-degrees-history`.
