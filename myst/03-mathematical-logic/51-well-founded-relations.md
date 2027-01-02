(sec-well-founded-relations)=
# Well-founded relations and confluence

A relation is well-founded if every nonempty set has a minimal element for it. This is what is
needed to prove a property of all points by induction, from the points below a given one, and to
define a function by recursion in the same way. It is also what is needed to show that a process
of successive steps must stop. The page defines well-founded relations
({prf:ref}`def-well-founded-relation`) and the accessible points of an arbitrary relation
({prf:ref}`def-accessible-point`), and shows that a relation is well-founded if and only if it
has no infinite descending sequence ({prf:ref}`prop-accessible-points`). It proves the
principles of induction and recursion ({prf:ref}`thm-well-founded-induction`), gives the
constructions that preserve well-foundedness ({prf:ref}`prop-well-founded-constructions` and
{prf:ref}`lem-transitive-closure-well-founded`), and treats the special case of the
well-orderings ({prf:ref}`prop-comparable-well-founded` and
{prf:ref}`prop-increasing-well-ordered`). Every point of a well-founded relation has a rank,
which is an ordinal ({prf:ref}`def-rank-function-relation`,
{prf:ref}`thm-rank-function-properties`, {prf:ref}`cor-ordinal-valued-well-founded`, and
{prf:ref}`ex-rank-divisibility`). The second half of the page concerns the reflexive,
transitive, and equivalence closures of a relation ({prf:ref}`def-relation-closures` and
{prf:ref}`prop-relation-closures`) and the relations of reduction, where the question is whether
two reductions that start at the same point can be brought together again
({prf:ref}`def-confluent-relation` and {prf:ref}`prop-confluence-conversion`). Two criteria
answer it: the local condition of {prf:ref}`thm-church-rosser`, and Newman's lemma for
reductions that terminate ({prf:ref}`lem-newman-diamond`); {prf:ref}`ex-locally-confluent` shows
that termination is needed in the second. The last theorem, {prf:ref}`thm-hydra`, says that a
finite multiset of points can be reduced only finitely often when a step replaces one point by
finitely many smaller ones ({prf:ref}`def-multiset-move`), and {prf:ref}`cor-multiset-ordering`
deduces that the multiset ordering is well-founded. {prf:ref}`rem-hydra-game` compares the
theorem with the game of Hercules and the Hydra.

A *relation* on a set $X$ is a subset $R$ of $X\times X$, and $x\mathrel{R}y$
means $(x,y)\in R$. The *converse* of $R$ is the relation
$R^{-1}=\{(y,x):x\mathrel{R}y\}$. When $R$ is thought of as an ordering,
$y\mathrel{R}x$ is read “$y$ lies below $x$”, and the points $y$ with
$y\mathrel{R}x$ are the *predecessors* of $x$. A relation that is thought of as
a step of a computation is written $\to$, and $x\to y$ is read “$x$ reduces to
$y$”. The supremum of a set of ordinals is as in
{prf:ref}`def-supremum-ordinals`, and the supremum of the empty set is $0$.

(sec-well-founded-induction)=
## Accessible points, induction, and recursion

:::{prf:definition} Well-founded relation
:label: def-well-founded-relation

Let $R$ be a relation on a set $X$ and $S\subseteq X$. A point $m\in S$ is an
*$R$-minimal element* of $S$ if there is no $x\in S$ with $x\mathrel{R}m$. The
relation $R$ is *well-founded* if every nonempty subset of $X$ has an
$R$-minimal element.
:::

:::{prf:definition} Accessible point
:label: def-accessible-point

Let $R$ be a relation on a set $X$. A subset $A$ of $X$ is *$R$-inductive* if
every point of $X$ all of whose predecessors belong to $A$ belongs itself to $A$. A
point of $X$ is *accessible* for $R$ if it belongs to every $R$-inductive
subset of $X$. The set of all accessible points is the *well-founded part* of
$R$.
:::

:::{prf:proposition} Accessible points and descending sequences
:label: prop-accessible-points

Let $R$ be a relation on a set $X$.

1. A point $x\in X$ is accessible for $R$ if and only if every $y\in X$ with
   $y\mathrel{R}x$ is accessible for $R$.
1. A point $x\in X$ is accessible for $R$ if and only if there is no sequence
   $(x_n)_{n\in\mathbb{N}}$ in $X$ with $x_0=x$ and $x_{n+1}\mathrel{R}x_n$ for every
   $n\in\mathbb{N}$.
1. The relation $R$ is well-founded if and only if every point of $X$ is
   accessible for $R$, and if and only if there is no sequence
   $(x_n)_{n\in\mathbb{N}}$ in $X$ with $x_{n+1}\mathrel{R}x_n$ for every
   $n\in\mathbb{N}$.
1. Let $S$ be a relation on a set $Y$ and $f\colon X\to Y$ a function such that,
   whenever $x\in X$, $z\in Y$, and $z\mathrel{S}f(x)$, there is $x'\in X$ with
   $x'\mathrel{R}x$ and $f(x')=z$. If $x\in X$ is accessible for $R$, then $f(x)$ is
   accessible for $S$.
:::

:::{prf:proof}
Let $W$ be the set of accessible points, that is, the intersection of all
$R$-inductive subsets of $X$.

(1) If all predecessors of $x$ lie in $W$, they lie in every $R$-inductive set $A$, so
$x$ lies in every such $A$, and $x\in W$. Thus $W$ is itself $R$-inductive.
Conversely, let $A$ be the set of the points $x\in W$ all of whose predecessors lie
in $W$. If all predecessors of a point $x$ lie in $A$, they lie in $W$, so $x\in W$,
because $W$ is $R$-inductive, and hence $x\in A$. So $A$ is $R$-inductive,
$W\subseteq A$, and every predecessor of an accessible point is accessible.

(2) Let $A$ be the set of the points $x$ at which no sequence as in (2) starts. If
all predecessors of $x$ lie in $A$, then so does $x$: from a sequence
$x=x_0,x_1,x_2,\dots$ with $x_{n+1}\mathrel{R}x_n$ one would obtain the sequence
$x_1,x_2,\dots$, which starts at the predecessor $x_1$ of $x$. So $A$ is
$R$-inductive and $W\subseteq A$. Conversely, let $x\notin W$. By (1) every point
outside $W$ has a predecessor outside $W$. Choosing such predecessors one after the
other, beginning with $x_0=x$, gives a sequence with $x_{n+1}\mathrel{R}x_n$ for all
$n$.

(3) Suppose that $R$ is well-founded. If $X\setminus W$ were nonempty, it would have
an $R$-minimal element $m$; all predecessors of $m$ would lie in $W$, and so would
$m$, by (1). So every point is accessible. If every point is accessible, there is no
descending sequence, by (2). Finally, suppose that $R$ is not well-founded and let
$S\subseteq X$ be nonempty and without $R$-minimal element. Every point of $S$ has a
predecessor in $S$, and by successive choices one obtains a sequence in $S$ with
$x_{n+1}\mathrel{R}x_n$ for all $n$.

(4) Let $A$ be the set of the points $x\in X$ such that $f(x)$ is accessible for $S$.
Suppose that all predecessors of $x$ lie in $A$. If $z\mathrel{S}f(x)$, then $z=f(x')$
for some $x'\mathrel{R}x$, so $z$ is accessible for $S$. Hence $f(x)$ is accessible for
$S$ by (1), and $x\in A$. So $A$ is $R$-inductive and contains every point that is
accessible for $R$.
:::

One direction of the equivalence of well-foundedness with the absence of descending sequences
uses the axiom of choice, in the form of the principle of dependent choices.

:::{prf:theorem} Induction and recursion
:label: thm-well-founded-induction

Let $R$ be a well-founded relation on a set $X$.

1. (Induction) Let $A\subseteq X$. Suppose that, for every $x\in X$, if all
   $y\in X$ with $y\mathrel{R}x$ belong to $A$, then $x\in A$. Under this assumption
   $A=X$.
1. (Recursion) Let $G$ be a rule that assigns a set $G(x,g)$ to every $x\in X$ and
   every function $g$ with domain $\{y\in X:y\mathrel{R}x\}$. There is exactly one
   function $f$ with domain $X$ such that
   $$
   f(x)=G\bigl(x,f|_{\{y\in X:y\mathrel{R}x\}}\bigr)\quad\text{for every }x\in X.
   $$
:::

:::{prf:proof}
(1) If $A\neq X$, let $m$ be an $R$-minimal element of $X\setminus A$. All $y$ with
$y\mathrel{R}m$ belong to $A$, so $m\in A$, a contradiction.

(2) For $x\in X$ let $x^{\downarrow}=\{y\in X:y\mathrel{R}x\}$. Call $D\subseteq X$
*closed* if $x^{\downarrow}\subseteq D$ for every $x\in D$. Unions and
intersections of closed sets are closed. An *attempt* is a function $h$ whose
domain $D$ is closed and that satisfies $h(x)=G(x,h|_{x^{\downarrow}})$ for every
$x\in D$. The restriction of an attempt to a closed subset of its domain is an
attempt.

Two attempts $h$ and $h'$ agree on the intersection $D$ of their domains. Indeed, if
not, let $m$ be an $R$-minimal element of $\{x\in D:h(x)\neq h'(x)\}$. Since $D$ is
closed, $m^{\downarrow}\subseteq D$, so $h$ and $h'$ agree on $m^{\downarrow}$ and
$h(m)=G(m,h|_{m^{\downarrow}})=G(m,h'|_{m^{\downarrow}})=h'(m)$, a contradiction. For
attempts with domain $X$ this gives the uniqueness of $f$.

For $x\in X$ let $T(x)$ be the intersection of all closed sets that contain $x$. We
show by (1) that every $x\in X$ belongs to the domain of an attempt. Suppose that every
$y\in x^{\downarrow}$ belongs to the domain of an attempt. The restriction of this
attempt to $T(y)$ is an attempt $h_y$, and it is the only one with domain $T(y)$. The
union $h$ of the functions $h_y$, for $y\in x^{\downarrow}$, is a function, since
attempts agree where they are both defined, and it is an attempt with the domain
$D=\bigcup_{y\in x^{\downarrow}}T(y)$. If $x\in D$, there is nothing more to prove. If
$x\notin D$, extend $h$ to $D\cup\{x\}$ by the value $G(x,h|_{x^{\downarrow}})$ at $x$;
this is meaningful because $x^{\downarrow}\subseteq D$. The set $D\cup\{x\}$ is closed.
The values at the points of $D$ have not changed, and the predecessors of the points of
$D\cup\{x\}$ lie in $D$. So the extended function is an attempt.

Hence for every $x\in X$ there is exactly one attempt $h_x$ with domain $T(x)$. The
union of all $h_x$, for $x\in X$, is an attempt with domain $X$, and it is the function
$f$ required.
:::

Both parts hold, with the same proofs, when $X$ is a proper class and the predecessors
of every point form a set. The existence of the
set of all $h_x$ in the proof of (2) rests on the axiom of replacement.

:::{prf:proposition} Constructions
:label: prop-well-founded-constructions

Let $R$ be a well-founded relation on a set $X$.

1. If $S$ is a relation on $X$ with $S\subseteq R$, then $S$ is well-founded.
1. If $f\colon Y\to X$ is a function, then the relation $S$ on $Y$ given by
   $y'\mathrel{S}y$ if and only if $f(y')\mathrel{R}f(y)$ is well-founded. In
   particular, the restriction of $R$ to a subset of $X$ is well-founded.
1. If $f\colon X\to Y$ is an injective function, then the relation
   $\{(f(x'),f(x)):x'\mathrel{R}x\}$ on $Y$ is well-founded.
1. For every $x\in X$ let $S_x$ be a well-founded relation on a set $Y_x$. The
   *lexicographic* relation $L$ on $\{(x,y):x\in X,\ y\in Y_x\}$, given by
   $(x',y')\mathrel{L}(x,y)$ if and only if $x'\mathrel{R}x$, or $x'=x$ and
   $y'\mathrel{S_x}y$, is well-founded.
1. Let $S$ be a well-founded relation on a set $Y$. The relation $C$ on $X\times Y$
   given by $(x',y')\mathrel{C}(x,y)$ if and only if either $x'\mathrel{R}x$ and $y'=y$,
   or $x'=x$ and $y'\mathrel{S}y$, is well-founded.
:::

:::{prf:proof}
(1) An $R$-minimal element of a set is $S$-minimal.

(2) Let $B\subseteq Y$ be nonempty. Let $m$ be an $R$-minimal element of $f(B)$ and
$y\in B$ with $f(y)=m$. If $y'\in B$ and $y'\mathrel{S}y$, then $f(y')\in f(B)$ and
$f(y')\mathrel{R}m$, which is impossible. So $y$ is $S$-minimal in $B$. For a subset
$Y$ of $X$ take the inclusion map.

(3) Let $B\subseteq Y$ be nonempty. If $f^{-1}(B)$ is empty, no point of $B$ is of the
form $f(x)$, and every point of $B$ is minimal. Otherwise let $m$ be an $R$-minimal
element of $f^{-1}(B)$. Suppose that $z\in B$ is a predecessor of $f(m)$ for the
relation in (3), say $z=f(x')$ and $f(m)=f(x)$ with $x'\mathrel{R}x$. By injectivity
$x=m$, so $x'\in f^{-1}(B)$ and $x'\mathrel{R}m$, which is impossible. So $f(m)$ is
minimal in $B$.

(4) Let $B$ be a nonempty set of pairs. Let $x$ be an $R$-minimal element of the set of
first coordinates of the elements of $B$, and $y$ an $S_x$-minimal element of
$\{y\in Y_x:(x,y)\in B\}$. If $(x',y')\in B$ and $(x',y')\mathrel{L}(x,y)$, then
$x'\mathrel{R}x$ is excluded by the choice of $x$, so $x'=x$ and $y'\mathrel{S_x}y$,
which is excluded by the choice of $y$. So $(x,y)$ is $L$-minimal in $B$.

(5) The relation $C$ is contained in the relation $L$ of (4) for $Y_x=Y$ and $S_x=S$,
so (1) applies.
:::

:::{prf:proposition} Comparability
:label: prop-comparable-well-founded

Let $R$ be a relation on a set $X$. The following are equivalent.

1. $R$ is well-founded, and $x\mathrel{R}y$ or $y\mathrel{R}x$ for any two
   distinct points $x,y\in X$.
1. Every nonempty subset $S$ of $X$ has an element $m$ such that $x\mathrel{R}m$
   for no $x\in S$, and $m\mathrel{R}x$ for every $x\in S$ with $x\neq m$.
1. $R$ is a strict linear order on $X$ for which $X$ is well-ordered.
:::

:::{prf:proof}
(1) implies (2): take an $R$-minimal element $m$ of $S$.

(2) implies (3). Applied to $\{x\}$, (2) shows that $x\mathrel{R}x$ for no $x$. Applied
to $\{x,y\}$ with $x\neq y$, it shows that exactly one of $x\mathrel{R}y$ and
$y\mathrel{R}x$ holds. Let $x\mathrel{R}y$ and $y\mathrel{R}z$. The set $\{x,y,z\}$ has
an element $m$ as in (2). It is not $y$, since $x\mathrel{R}y$, and not $z$, since
$y\mathrel{R}z$. So $m=x$. Since $y\mathrel{R}m$ fails, $z\neq x$, and so
$x\mathrel{R}z$. Hence $R$ is a strict linear order, and by (2) every nonempty subset has
a least element.

(3) implies (1), since the least element of a nonempty subset is $R$-minimal and any two
distinct points are comparable for a linear order.
:::

:::{prf:proposition} Increasing maps of well-ordered sets
:label: prop-increasing-well-ordered

Let $(X,<)$ be a well-ordered set. A map $f$ from $X$ to a partially ordered set is
*strictly increasing* if $x<y$ implies $f(x)<f(y)$.

1. If $f\colon X\to X$ is strictly increasing, then for every $x\in X$ there is
   $y\in f(X)$ with $x\leq y$. If, in addition, $X$ has no largest element, then $f(X)$
   has no upper bound in $X$.
1. If $Y$ is a partially ordered set and $f,g\colon X\to Y$ are strictly increasing
   with $f(X)=g(X)$, then $f=g$.
:::

:::{prf:proof}
(1) We show that $x\leq f(x)$ for every $x\in X$. Otherwise
the set $\{x\in X:f(x)<x\}$ has a least element $m$. From $f(m)<m$ one gets
$f(f(m))<f(m)$, so $f(m)$ is an element of this set below $m$, a contradiction. Suppose
that $X$ has no largest element, let $a\in X$, and choose $b\in X$ with $a<b$. Since
$a<b\leq f(b)$, the point $a$ is not an upper bound of $f(X)$.

(2) If $f\neq g$, let $a$ be the least point with $f(a)\neq g(a)$, and let $b\in X$ with
$g(b)=f(a)$. If $b<a$, then $f(b)=g(b)=f(a)$, although $f(b)<f(a)$. If $b=a$, then
$g(a)=f(a)$. So $a<b$, and $g(a)<g(b)=f(a)$. Exchanging the roles of $f$ and $g$, one
gets $f(a)<g(a)$, a contradiction.
:::

(sec-well-founded-rank)=
## The rank function

:::{prf:definition} Rank
:label: def-rank-function-relation

Let $R$ be a well-founded relation on a set $X$. The *rank function* of $R$ is the
unique function $\rho_R$ from $X$ to the ordinals with

$$
\rho_R(x)=\sup\{\rho_R(y)+1:y\in X,\ y\mathrel{R}x\}\quad\text{for every }x\in X.
$$

It exists and is unique by {prf:ref}`thm-well-founded-induction`(2), applied to the rule $G$ for
which $G(x,g)$ is the supremum of the ordinals $g(y)+1$ if all values of $g$ are ordinals, and
$0$ otherwise; the values of the function that this rule defines are ordinals. The ordinal
$\rho_R(x)$ is the *rank* of $x$. Thus the rank of $x$ is the least ordinal larger than the
ranks of all predecessors of $x$, and the points of rank $0$ are those without predecessors.
:::

:::{prf:theorem} Properties of the rank
:label: thm-rank-function-properties

Let $R$ be a well-founded relation on a set $X$ with rank function $\rho_R$.

1. If $x,y\in X$ and $y\mathrel{R}x$, then $\rho_R(y)<\rho_R(x)$.
1. If $x\in X$ and $\alpha$ is an ordinal with $\alpha\leq\rho_R(x)$, then there is
   $z\in X$ with $\rho_R(z)=\alpha$. So the set of the values of $\rho_R$ is an ordinal.
1. If $X$ is well-ordered by $<$ and $R$ is the relation $<$, then $\rho_R(x)$ is
   the order type of the initial segment $\{y\in X:y<x\}$, for every $x\in X$.
:::

:::{prf:proof}
(1) $\rho_R(y)<\rho_R(y)+1\leq\rho_R(x)$ by the definition of the rank.

(2) By induction ({prf:ref}`thm-well-founded-induction`(1)), suppose that the claim
holds for all $y\mathrel{R}x$, and let $\alpha\leq\rho_R(x)$. If $\alpha=\rho_R(x)$,
take $z=x$. If $\alpha<\rho_R(x)$, then $\alpha$ is not an upper bound of the ordinals
$\rho_R(y)+1$ with $y\mathrel{R}x$, so there is such a $y$ with
$\alpha<\rho_R(y)+1$, that is, $\alpha\leq\rho_R(y)$, and the claim for $y$ gives $z$.
The set of the values of $\rho_R$ therefore contains with an ordinal all smaller ones,
and is an ordinal.

(3) For $x\in X$ let $X_x=\{y\in X:y<x\}$, and let $\tau(x)$ be the order type of the
well-ordered set $X_x$. Let $h\colon X_x\to\tau(x)$ be the isomorphism. If $y<x$, then
$h$ restricts to an isomorphism from $X_y$ onto $\{\beta:\beta<h(y)\}=h(y)$, so
$\tau(y)=h(y)$. Hence $\tau(x)=h(X_x)=\{\tau(y):y<x\}$. An ordinal is the least ordinal
larger than all its elements, so $\tau(x)=\sup\{\tau(y)+1:y<x\}$. As $\rho_R$ is the only
function with this property, $\tau=\rho_R$.
:::

The ordinal formed by the values of $\rho_R$ is the *height* of $R$.

:::{prf:corollary} Ordinal-valued functions
:label: cor-ordinal-valued-well-founded

Let $R$ be a relation on a set $X$.

1. The relation $R$ is well-founded if and only if there is a function $\sigma$ from
   $X$ to the ordinals such that $\sigma(y)<\sigma(x)$ for all $x,y\in X$ with
   $y\mathrel{R}x$.
1. If $R$ is well-founded and $\sigma$ is a function as in (1), then
   $\rho_R(x)\leq\sigma(x)$ for every $x\in X$.

:::

:::{prf:proof}
(1) If $R$ is well-founded, $\sigma=\rho_R$ is such a function, by
{prf:ref}`thm-rank-function-properties`(1). Conversely, let $\sigma$ be given and let
$S\subseteq X$ be nonempty. The nonempty set of ordinals $\sigma(S)$ has a least element
$\sigma(m)$, with $m\in S$, by {prf:ref}`thm-order-type`, and $m$ is $R$-minimal in
$S$.

(2) By induction ({prf:ref}`thm-well-founded-induction`(1)), suppose that
$\rho_R(y)\leq\sigma(y)$ for all $y\mathrel{R}x$. For these $y$,
$\rho_R(y)+1\leq\sigma(y)+1\leq\sigma(x)$. Hence
$\rho_R(x)=\sup\{\rho_R(y)+1:y\mathrel{R}x\}\leq\sigma(x)$.
:::

:::{prf:example}
:label: ex-rank-divisibility

(1) On the positive integers let $m\mathrel{R}n$ if $m$ divides $n$ and $m\neq n$. This
relation is contained in $<$, so it is well-founded, by
{prf:ref}`prop-well-founded-constructions`(1). The rank of $n$ is the number
$\Omega(n)$ of prime factors of $n$, counted with multiplicity. For a proper divisor $m$
of $n$ has $\Omega(m)<\Omega(n)$, and if $n>1$, then $n$ has a proper divisor $n/p$, with
$p$ prime, for which $\Omega(n/p)+1=\Omega(n)$; so $\Omega$ satisfies the equation that
defines the rank.

(2) The lexicographic order on $\mathbb{N}\times\mathbb{N}$, with $(m',n')<(m,n)$ if
$m'<m$, or $m'=m$ and $n'<n$, is well-founded by
{prf:ref}`prop-well-founded-constructions`(4). The rank of $(m,n)$ is
$\omega\cdot m+n$, because this function satisfies the equation that defines the rank:
for $n>0$, the largest of the ordinals $\omega\cdot m'+n'+1$ with $(m',n')<(m,n)$ is
$\omega\cdot m+n$, for $(m',n')=(m,n-1)$; for $n=0<m$, their supremum is
$\sup\{\omega\cdot(m-1)+k+1:k\in\mathbb{N}\}=\omega\cdot m$; and $(0,0)$ has no
predecessors. So points can have infinite rank, although every descending sequence is
finite.
:::

(sec-closures-confluence)=
## Closures and confluence

:::{prf:definition} Closures of a relation
:label: def-relation-closures

Let $R$ be a relation on a set $X$. A *chain* for $R$ of length $n\in\mathbb{N}$
from $x$ to $y$ is a sequence $(x_0,\dots,x_n)$ in $X$ with $x_0=x$, $x_n=y$, and
$x_i\mathrel{R}x_{i+1}$ for every $i<n$.

1. The *reflexive closure* $R^{=}$ is defined by: $x\mathrel{R^{=}}y$ if $x=y$
   or $x\mathrel{R}y$.
1. The *transitive closure* $R^{+}$ is defined by: $x\mathrel{R^{+}}y$ if there
   is a chain for $R$ of length $n\geq1$ from $x$ to $y$.
1. The *reflexive transitive closure* $R^{*}$ is defined by:
   $x\mathrel{R^{*}}y$ if there is a chain for $R$ of length $n\geq0$ from $x$ to $y$.
1. The *symmetric closure* of $R$ is $R\cup R^{-1}$.
1. The *equivalence closure* of $R$ is $(R\cup R^{-1})^{*}$: two points are
   related by it if they are joined by a chain in which every step is a step of $R$ in
   one of the two directions.

For example, for the relation $R=\{(n,n+1):n\in\mathbb{N}\}$ on $\mathbb{N}$, $R^{+}$ is
$<$, $R^{*}$ is $\leq$, and the equivalence closure of $R$ is
$\mathbb{N}\times\mathbb{N}$.
:::

:::{prf:proposition} Properties of the closures
:label: prop-relation-closures

Let $R$ be a relation on a set $X$.

1. $R^{=}$ is the least reflexive relation on $X$ that contains $R$, $R^{+}$ is the
   least transitive one, $R^{*}$ is the least reflexive and transitive one, and the
   equivalence closure of $R$ is the least equivalence relation on $X$ that contains
   $R$. In particular, $R$ is equal to one of these closures when it has the
   corresponding property.
1. $(R^{+})^{=}=(R^{=})^{+}=(R^{=})^{*}=(R^{+})^{*}=R^{*}$.
1. For $x,z\in X$, $x\mathrel{R^{+}}z$ if and only if there is $y\in X$ with
   $x\mathrel{R}y$ and $y\mathrel{R^{*}}z$, and if and only if there is $y\in X$ with
   $x\mathrel{R^{*}}y$ and $y\mathrel{R}z$.
1. $(R^{-1})^{+}=(R^{+})^{-1}$ and $(R^{-1})^{*}=(R^{*})^{-1}$.
1. Let $S$ be a relation on a set $Y$ and $f\colon X\to Y$ a function such that
   $x\mathrel{R}y$ implies $f(x)\mathrel{S}f(y)$ for all $x,y\in X$. If
   $x\mathrel{R^{+}}y$, then $f(x)\mathrel{S^{+}}f(y)$, and if $x\mathrel{R^{*}}y$, then
   $f(x)\mathrel{S^{*}}f(y)$.
1. Suppose that for every $x\in X$ there is at most one $y\in X$ with
   $x\mathrel{R}y$. If $x\mathrel{R^{*}}y$ and $x\mathrel{R^{*}}z$, then
   $y\mathrel{R^{*}}z$ or $z\mathrel{R^{*}}y$.
:::

:::{prf:proof}
(1) The claim for $R^{=}$ follows from the definition. The relation $R^{*}$ contains $R$
(chains of length $1$) and is reflexive (chains of length $0$) and transitive, since a
chain from $x$ to $y$ followed by one from $y$ to $z$ gives a chain from $x$ to $z$. If
$S$ is reflexive and transitive and contains $R$, then by induction on $n$ any two points
joined by a chain for $R$ of length $n$ are related by $S$, so $R^{*}\subseteq S$. With
chains of length at least $1$, the same argument, without reflexivity, gives the claim
for $R^{+}$. The relation $(R\cup R^{-1})^{*}$ is reflexive and transitive and contains
$R$, and it is symmetric, because a chain for $R\cup R^{-1}$ read backwards is a chain
for $R\cup R^{-1}$. An equivalence relation that contains $R$ contains $R\cup R^{-1}$
and hence $(R\cup R^{-1})^{*}$.

(2) Each of the first four relations contains $R$. Each is contained in $R^{*}$, by (1),
since $R^{*}$ is reflexive and transitive and contains $R^{=}$ and $R^{+}$. Each is
reflexive and transitive: for $(R^{=})^{*}$ and $(R^{+})^{*}$ this is part of (1);
$(R^{=})^{+}$ is transitive by (1) and reflexive since it contains $R^{=}$;
$(R^{+})^{=}$ is reflexive, and it is transitive since $R^{+}$ is. By (1), each contains
$R^{*}$.

(3) Split a chain of length $n\geq1$ into its first step and the rest, or into its last
step and the rest. Conversely, a step and a chain of length $n\geq0$ combine to a chain
of length $n+1$.

(4) The chains for $R^{-1}$ from $x$ to $y$ are the chains for $R$ from $y$ to $x$ read
backwards.

(5) If $(x_0,\dots,x_n)$ is a chain for $R$, then $(f(x_0),\dots,f(x_n))$ is a chain for
$S$ of the same length.

(6) Let $(y_0,\dots,y_m)$ and $(z_0,\dots,z_n)$ be chains for $R$ from $x$ to $y$ and from
$x$ to $z$. Exchanging $y$ and $z$ if necessary, we may assume $m\leq n$. By induction on
$i\leq m$, $y_i=z_i$, since a point is related to at most one point. So $y=z_m$, and
$(z_m,\dots,z_n)$ is a chain from $y$ to $z$.
:::

:::{prf:lemma} Transitive closure and cycles
:label: lem-transitive-closure-well-founded

Let $R$ be a relation on a set $X$. The relation $R$ is well-founded if and only if its
transitive closure $R^{+}$ is well-founded. If $R$ is well-founded, then there is no
$x\in X$ with $x\mathrel{R^{+}}x$; in particular, there are no $x,y,z\in X$ with
$x\mathrel{R}x$, or with $x\mathrel{R}y$ and $y\mathrel{R}x$, or with $x\mathrel{R}y$,
$y\mathrel{R}z$, and $z\mathrel{R}x$.
:::

:::{prf:proof}
If $R^{+}$ is well-founded, so is $R\subseteq R^{+}$, by
{prf:ref}`prop-well-founded-constructions`(1). Conversely, let $R$ be
well-founded and let $S\subseteq X$ be nonempty. Let $T$ be the set of the points
$x\in X$ such that $s\mathrel{R^{*}}x$ for some $s\in S$. Then $S\subseteq T$, so $T$
has an $R$-minimal element $m$. There is no $s\in S$ with $s\mathrel{R^{+}}m$: otherwise,
by {prf:ref}`prop-relation-closures`(3), there would be $y\in X$ with
$s\mathrel{R^{*}}y$ and $y\mathrel{R}m$, so $y\in T$, which contradicts the minimality of
$m$. But $s\mathrel{R^{*}}m$ for some $s\in S$, and so $s=m$, by
{prf:ref}`prop-relation-closures`(2). Hence $m\in S$, and $m$ is $R^{+}$-minimal
in $S$.

If $R$ is well-founded and $x\in X$, then $x$ is the $R^{+}$-minimal element of $\{x\}$,
so $x\mathrel{R^{+}}x$ fails. The three cases at the end are the cycles of length $1$,
$2$, and $3$.
:::

:::{prf:definition} Confluence
:label: def-confluent-relation

Let $\to$ be a relation on a set $X$, and let $\to^{=}$, $\to^{*}$, and
$\leftrightarrow^{*}$ be its reflexive, reflexive transitive, and equivalence closure.

1. Two points $b,c\in X$ are *joinable* if there is $d\in X$ with
   $b\to^{*}d$ and $c\to^{*}d$.
1. The relation $\to$ is *confluent* if any two points $b,c\in X$ for which
   there is $a\in X$ with $a\to^{*}b$ and $a\to^{*}c$ are joinable.
1. The relation $\to$ is *locally confluent* if any two points $b,c\in X$ for
   which there is $a\in X$ with $a\to b$ and $a\to c$ are joinable.
1. The relation $\to$ has the *Church–Rosser property* if any two points
   $b,c\in X$ with $b\leftrightarrow^{*}c$ are joinable.
1. The relation $\to$ is *terminating* if there is no sequence
   $(a_n)_{n\in\mathbb{N}}$ in $X$ with $a_n\to a_{n+1}$ for every $n\in\mathbb{N}$. A
   point $a\in X$ is a *normal form* if there is no $b\in X$ with $a\to b$.

:::

Elsewhere confluence itself is also called the Church–Rosser
property. The next proposition shows that the two properties are equivalent.

:::{prf:proposition} Confluence and conversion
:label: prop-confluence-conversion

Let $\to$ be a relation on a set $X$. The following are equivalent.

1. The relation $\to$ is confluent.
1. Joinability is an equivalence relation on $X$.
1. Two points $b,c\in X$ are joinable if and only if $b\leftrightarrow^{*}c$.
1. The relation $\to$ has the Church–Rosser property.

:::

:::{prf:proof}
Write $b\downarrow c$ if $b$ and $c$ are joinable. This relation is reflexive and
symmetric. It contains $\to$, since $b\to c$ gives $b\to^{*}c$ and $c\to^{*}c$. It is
contained in $\leftrightarrow^{*}$, since $b\to^{*}d$ and $c\to^{*}d$ give
$b\leftrightarrow^{*}d$ and $d\leftrightarrow^{*}c$.

(1) implies (2): let $x\downarrow y$ and $y\downarrow z$, say $x\to^{*}u$, $y\to^{*}u$,
$y\to^{*}v$, and $z\to^{*}v$. By confluence there is $w$ with $u\to^{*}w$ and
$v\to^{*}w$, so $x\to^{*}w$ and $z\to^{*}w$.

(2) implies (3): by (2), $\downarrow$ is an equivalence relation that contains $\to$, so
it contains $\leftrightarrow^{*}$, by {prf:ref}`prop-relation-closures`(1). With
the inclusion already proved, the two relations are equal.

(3) implies (4) by the definition of the Church–Rosser property.

(4) implies (1): if $a\to^{*}b$ and $a\to^{*}c$, then $b\leftrightarrow^{*}c$, so $b$ and
$c$ are joinable.
:::

If $\to$ is confluent, then two normal forms $b$ and $c$ with $b\leftrightarrow^{*}c$ are
equal, since a normal form reduces only to itself. If $\to$ is also terminating, then every
point reduces to exactly one normal form, and two points are related by
$\leftrightarrow^{*}$ if and only if they have the same normal form.

:::{prf:theorem} A criterion for the Church–Rosser property
:label: thm-church-rosser

Let $\to$ be a relation on a set $X$. Suppose that, for all $a,b,c\in X$ with $a\to b$
and $a\to c$, there is $d\in X$ with $b\to^{=}d$ and $c\to^{*}d$. If $a,b,c\in X$ satisfy
$a\to^{*}b$ and $a\to^{*}c$, then there is $d\in X$ with $b\to^{*}d$ and $c\to^{*}d$;
that is, $\to$ is confluent.
:::

:::{prf:proof}
We first show: if $a\to b$ and $a\to^{*}c$, then there is $d$ with $b\to^{*}d$ and
$c\to^{=}d$. The proof is by induction on the length $n$ of a chain from $a$ to $c$. If
$n=0$, then $c=a$ and $d=b$ will do. Otherwise let $c'$ be the last point before $c$ in
the chain, so that $c'\to c$. By the induction hypothesis there is $d'$ with
$b\to^{*}d'$ and $c'\to^{=}d'$. If $d'=c'$, then $b\to^{*}c'\to c$, and $d=c$ will do. If
$c'\to d'$, the assumption on $\to$, applied to $c'\to c$ and $c'\to d'$, gives $d$ with
$c\to^{=}d$ and $d'\to^{*}d$. Then $b\to^{*}d'\to^{*}d$, as required.

Now let $a\to^{*}b$ and $a\to^{*}c$. We use induction on the length of a chain from $a$
to $b$. If the length is $0$, then $b=a$ and $d=c$ will do. Otherwise let $b'$ be the last
point before $b$, so that $b'\to b$. By the induction hypothesis there is $e$ with
$b'\to^{*}e$ and $c\to^{*}e$. By the first part, applied to $b'\to b$ and $b'\to^{*}e$,
there is $d$ with $b\to^{*}d$ and $e\to^{=}d$. Hence $c\to^{*}e\to^{*}d$.
:::

:::{prf:lemma} Newman's lemma
:label: lem-newman-diamond

A terminating relation on a set is confluent if and only if it is locally confluent.
:::

:::{prf:proof}
A confluent relation is locally confluent. Conversely, let $\to$ be a terminating and
locally confluent relation on $X$. The relation $R$ on $X$ given by $y\mathrel{R}x$ if
and only if $x\to y$ is well-founded, by {prf:ref}`prop-accessible-points`(3). Let
$A$ be the set of the points $a\in X$ such that any two $b,c\in X$ with $a\to^{*}b$ and
$a\to^{*}c$ are joinable. By {prf:ref}`thm-well-founded-induction`(1) it is enough to
show that $a\in A$ if $a'\in A$ for every $a'$ with $a\to a'$. Let $a\to^{*}b$ and
$a\to^{*}c$. If $b=a$, then $b\to^{*}c$, and if $c=a$, then $c\to^{*}b$; in both cases $b$
and $c$ are joinable. Otherwise there are $b_1,c_1\in X$ with $a\to b_1\to^{*}b$ and
$a\to c_1\to^{*}c$. By local confluence there is $d$ with $b_1\to^{*}d$ and
$c_1\to^{*}d$. As $b_1\in A$, there is $e$ with $b\to^{*}e$ and $d\to^{*}e$. Now
$c_1\to^{*}d\to^{*}e$ and $c_1\to^{*}c$, and $c_1\in A$, so there is $f$ with
$e\to^{*}f$ and $c\to^{*}f$. Hence $b\to^{*}e\to^{*}f$ and $c\to^{*}f$.
:::

:::{prf:example}
:label: ex-locally-confluent

Let $X=\{a,b,c,d\}$ have four elements, and let $\to$ consist of $b\to a$, $b\to c$,
$c\to b$, and $c\to d$. This relation is locally confluent: the points $a$ and $c$ to
which $b$ reduces are joinable, since $c\to b\to a$, and the points $b$ and $d$ to which
$c$ reduces are joinable, since $b\to c\to d$. It is not confluent, since $b\to a$ and
$b\to c\to d$, where $a$ and $d$ are distinct normal forms. So the assumption of
termination cannot be omitted in {prf:ref}`lem-newman-diamond`. The hypothesis of
{prf:ref}`thm-church-rosser` fails for the points $b$, $c$, $a$ in the place of $a$,
$b$, $c$: the only point to which $a$ reduces in any number of steps is $a$, and
$c\to^{=}a$ does not hold.
:::

(sec-multisets-termination)=
## Multisets and termination

:::{prf:definition} Multisets and their reduction
:label: def-multiset-move

A *finite multiset* on a set $X$ is a function $s\colon X\to\mathbb{N}$ with
$s(x)=0$ for all but finitely many $x\in X$; the number $s(x)$ is the multiplicity of
$x$ in $s$, and $x\in s$ means $s(x)>0$. The sum $s+t$ of finite multisets is the sum of
functions, $0$ is the empty multiset, and $[x]$ is the multiset in which $x$ has
multiplicity $1$ and every other point has multiplicity $0$. Every finite multiset is a
finite sum of multisets of the form $[x]$. Let $\mathcal{M}(X)$ be the set of all
finite multisets on $X$.

Let $R$ be a relation on $X$. For $s,s'\in\mathcal{M}(X)$ write $s'\prec_{R}s$ if there
are $a\in s$ and $t\in\mathcal{M}(X)$ such that $b\mathrel{R}a$ for every $b\in t$, and
$s'+[a]=s+t$. In words, $s'$ arises from $s$ by replacing one occurrence of a point $a$
by finitely many predecessors of $a$. The case $t=0$, in which $a$ is only removed, is
included.
:::

:::{prf:theorem} Termination of the reduction of multisets
:label: thm-hydra

Let $R$ be a relation on a set $X$.

1. If $s\in\mathcal{M}(X)$ and every $a\in s$ is accessible for $R$, then $s$ is
   accessible for $\prec_{R}$.
1. If $R$ is well-founded, then the relation $\prec_{R}$ on $\mathcal{M}(X)$ is
   well-founded. So there is no infinite sequence $s_0,s_1,s_2,\dots$ of finite multisets
   in which each $s_{n+1}$ arises from $s_n$ by replacing one occurrence of a point by
   finitely many of its predecessors.

:::

:::{prf:proof}
(1) Let $W\subseteq\mathcal{M}(X)$ be the set of the multisets that are accessible for
$\prec_{R}$. We use {prf:ref}`prop-accessible-points`(1) throughout: a multiset
belongs to $W$ if and only if all its predecessors for $\prec_{R}$ do. In particular,
$0\in W$, since $0$ has no predecessors.

Claim 1: if $s_1,s_2\in W$, then $s_1+s_2\in W$. Let $A$ be the set of the multisets
$s_1$ such that $s_1+s_2\in W$ for every $s_2\in W$. We show that $A$ is
$\prec_{R}$-inductive; as the elements of $W$ belong to every inductive set, this proves
the claim. So let all predecessors of $s_1$ belong to $A$. To show $s_1\in A$, let $B$ be
the set of the multisets $s_2$ such that $s_2\notin W$ or $s_1+s_2\in W$. It is enough to
show that $B$ is inductive, since then $W\subseteq B$. Let all predecessors of $s_2$
belong to $B$, and suppose that $s_2\in W$; the predecessors of $s_2$ then belong to $W$.
Let $u\prec_{R}s_1+s_2$, say $u+[a]=s_1+s_2+t$ with $a\in s_1+s_2$ and $b\mathrel{R}a$
for all $b\in t$. If $a\in s_1$, let $s_1'$ be the multiset with $s_1'+[a]=s_1+t$. Then
$s_1'\prec_{R}s_1$ and $u=s_1'+s_2$, and $u\in W$ because $s_1'\in A$ and $s_2\in W$. If
$a\in s_2$, let $s_2'$ be the multiset with $s_2'+[a]=s_2+t$. Then $s_2'\prec_{R}s_2$
and $u=s_1+s_2'$, and $u\in W$ because $s_2'\in B$ and $s_2'\in W$. So all predecessors
of $s_1+s_2$ belong to $W$, and $s_1+s_2\in W$. Hence $s_2\in B$.

Claim 2: if $a\in X$ is accessible for $R$, then $[a]\in W$. It is enough to show that
the set of the $a\in X$ with $[a]\in W$ is $R$-inductive. Let $[b]\in W$ for all
$b\mathrel{R}a$. If $u\prec_{R}[a]$, then $u+[a]=[a]+t$ for some $t$ all of whose
elements are predecessors of $a$. So $u=t$ is a finite sum of multisets $[b]$ with
$b\mathrel{R}a$, and $u\in W$ by Claim 1 and $0\in W$. Hence $[a]\in W$.

If every $a\in s$ is accessible for $R$, then $s$ is a finite sum of multisets $[a]$
that belong to $W$ by Claim 2, so $s\in W$ by Claim 1 and $0\in W$.

(2) If $R$ is well-founded, every point of $X$ is accessible, by
{prf:ref}`prop-accessible-points`(3). By (1), every finite multiset is accessible
for $\prec_{R}$. So $\prec_{R}$ is well-founded and has no infinite descending sequence,
again by {prf:ref}`prop-accessible-points`(3).
:::

:::{prf:corollary} The multiset ordering
:label: cor-multiset-ordering

Let $<$ be a strict partial order on a set $X$. For $s,s'\in\mathcal{M}(X)$ write
$s'\ll s$ if there are $u,v,w\in\mathcal{M}(X)$ with $s=u+v$, $s'=u+w$, and $v\neq0$ such
that for every $b\in w$ there is $a\in v$ with $b<a$.

1. The relation $\ll$ is transitive.
1. If $<$ is well-founded, then $\ll$ is well-founded.
:::

:::{prf:proof}
(1) Let $r\ll s$ and $s\ll q$, say $r=u_1+w_1$, $s=u_1+v_1=u_2+w_2$, and $q=u_2+v_2$ with
multisets as in the definition of $\ll$. For $f,g\in\mathcal{M}(X)$ let
$f\wedge g$ be the pointwise minimum of $f$ and $g$, and $f\setminus g$ the pointwise
maximum of $f-g$ and $0$; so $(f\wedge g)+(f\setminus g)=f$. Put

$$
u=u_1\wedge u_2,\qquad w=w_1+(w_2\setminus v_1),\qquad v=v_2+(v_1\setminus w_2).
$$

Since $u_1-u_2=w_2-v_1$, we have $w_2\setminus v_1=u_1\setminus u_2$ and
$v_1\setminus w_2=u_2\setminus u_1$. So $u+w=w_1+u_1=r$ and $u+v=v_2+u_2=q$, and
$v\neq0$, as $v_2\neq0$. Let $b\in w$. If $b\in w_2\setminus v_1$, then $b\in w_2$ and
there is $a\in v_2$ with $b<a$. If $b\in w_1$, there is $c\in v_1$ with $b<c$. Either
$c\in v_1\setminus w_2$, so that $c\in v$; or $w_2(c)\geq v_1(c)>0$, so that there is
$a\in v_2$ with $c<a$, and $b<a$. In all cases $b$ lies below an element of $v$. Hence
$r\ll q$.

(2) Let $s'\ll s$, with $u,v,w$ as in the definition, and write
$v=[a_1]+\dots+[a_k]$ with $k\geq1$. Assigning to every element of $w$, counted with
multiplicity, an index $i$ such that the element is smaller than $a_i$, we can write
$w=t_1+\dots+t_k$ with $b<a_i$ for every $b\in t_i$. For $0\leq i\leq k$ let

$$
s_i=u+t_1+\dots+t_i+[a_{i+1}]+\dots+[a_k].
$$

Then $s_0=s$, $s_k=s'$, and $s_i+[a_i]=s_{i-1}+t_i$ for $1\leq i\leq k$, so $s_i$ arises
from $s_{i-1}$ by replacing one occurrence of $a_i$ by the elements of $t_i$. Hence $s'$
is related to $s$ by the transitive closure of the relation $\prec_{R}$ of
{prf:ref}`def-multiset-move`, for $R$ the order $<$. By {prf:ref}`thm-hydra`(2)
and {prf:ref}`lem-transitive-closure-well-founded` this transitive closure is
well-founded. So is $\ll$, which is contained in it, by
{prf:ref}`prop-well-founded-constructions`(1).
:::

The converse of (2) holds as well: if $<$ has an infinite descending sequence $x_0>x_1>\dots$,
then $[x_0]\gg[x_1]\gg\dots$ is one for $\ll$.

:::{prf:remark} Hercules and the Hydra
:label: rem-hydra-game

In the game of Hercules and the Hydra the
positions are finite trees. Hercules cuts off a head, and the Hydra grows finitely many
copies of a part of what is left. {prf:ref}`thm-hydra` concerns a flat form of the
game. A position is a finite multiset of heads, which are points of a set with a
well-founded relation, and a head that is cut off is replaced by finitely many of its
predecessors. Every play ends, whatever the numbers of new heads are. If all heads have
rank $0$, the number of moves is the number of heads. As soon as a head $a$ of positive
rank is present, the numbers of moves in the possible plays are unbounded, since $a$ can
be replaced by any number of copies of a predecessor. The game on trees is not covered
by {prf:ref}`thm-hydra`; its termination can be proved with an ordering of terms that
is built from the multiset ordering.
:::

% history

In 1917 Mirimanoff, in a paper on the antinomies of set theory, called a set ordinary if every
descent from the set to one of its elements, from this to one of its own elements, and so on,
is finite (p. 42 of {cite}`Mirimanoff1917`). He gave every ordinary set a rank, the least
ordinal larger than the ranks of its elements (p. 51 of {cite}`Mirimanoff1917`). In 1925 von
Neumann stated an axiom that excludes the infinite descending sequences of sets that are given
within his system (Axiom VI.4, p. 239 of {cite}`vonNeumann1925`). The axiom of regularity, by
which every nonempty class has a minimal element for the membership relation, is in his paper
of 1929, where functions stand in the place of sets (Axiom VI.4, p. 231 of
{cite}`vonNeumann1929Consistency`; p. 65 of {cite}`Kanamori2012`).
Zermelo included it in the system of axioms of 1930 in order to exclude sets that begin an
infinite descending sequence $m\ni m_1\ni m_2\ni\cdots$ (p. 31 of {cite}`Zermelo1930`), and
divided the universe of sets into layers numbered by ordinals (p. 36 of {cite}`Zermelo1930`). For an arbitrary relation, the notion and
the name are in a paper of Zermelo from 1935. It shows that a relation is well-founded if and only
if there is no infinite descending sequence, and divides the set into layers (§1, pp. 136–138 of
{cite}`Zermelo1935`). Mostowski, who refers to it, used the notion in 1949 (p. 146 of
{cite}`Mostowski1949`). The principles of induction and
recursion for an arbitrary well-founded relation were formulated by Montague in 1955
{cite:p}`Montague1955`, according to p. 71 of {cite}`Jech2003`. Proofs for relations on a
proper class are in Theorems 6.10 and 6.11 of {cite}`Jech2003`. The principle of dependent
choices, on which {prf:ref}`prop-accessible-points` depends, goes back to Bernays
{cite:p}`Bernays1942`.

The transitive closure of a relation is in Frege's *Begriffsschrift* of 1879. There $y$ follows
$x$ in a series if $y$ has every property that all points related to $x$ have and that passes
from each point to the points related to it (pp. 60–62 of {cite}`Frege1879`). Frege proved that
this relation is transitive (p. 71 of {cite}`Frege1879`) and, when every point is related to at
most one point, a form of {prf:ref}`prop-relation-closures`(6) (pp. 86–87 of
{cite}`Frege1879`). The chains of Dedekind, from 1888, are the corresponding notion for a map
of a set into itself (nos. 37 and 44 of {cite}`Dedekind1888`).

The study of confluence began in logic. In 1936 Church and Rosser proved, for the calculus of
lambda conversion, that two expressions which can be converted into each other can be reduced
to a common one (Theorem 1, p. 479 of {cite}`ChurchRosser1936`). In a paper of 1942 Newman
treated theories in which equivalence is defined by combinatorial moves, without reference to a
particular calculus {cite:p}`Newman1942`. It contains {prf:ref}`lem-newman-diamond` (Theorem 3,
p. 226 of {cite}`Newman1942`) and the special case of {prf:ref}`thm-church-rosser` in which
$b\to^{=}d$ and $c\to^{=}d$ (Theorem 1 and Corollary 1.1, p. 225 of {cite}`Newman1942`). That
the slightly weaker hypothesis of {prf:ref}`thm-church-rosser` suffices is contained in a lemma
on two relations that commute, in a paper of Rosen from 1973 (Lemma 3.6, pp. 164–166 of
{cite}`Rosen1973`). Rosen writes that the lemma was also found, independently, by Hindley (p.
166 of {cite}`Rosen1973`). Huet stated and proved it for one relation in 1980, in a study of
confluence for the rewriting of terms (Lemma 2.5, p. 801 of {cite}`Huet1980`), and remarks that
it is a consequence of the lemma of Rosen (p. 802 of {cite}`Huet1980`).

The multiset ordering was introduced by Dershowitz and Manna in 1979 as a means to prove that
programs terminate. They showed that it is well-founded if and only if the given ordering is
(pp. 467–468 of {cite}`DershowitzManna1979`). A proof by means of the well-founded part of the
relation on multisets, as in {prf:ref}`thm-hydra`, is due to Buchholz, according to a note of
Nipkow from 1998 {cite:p}`Nipkow1998`. The game of Hercules and the Hydra is due to Kirby and
Paris, who proved in 1982 that every strategy of Hercules wins, and that this statement for the
recursive strategies cannot be proved in Peano arithmetic (Theorem 2, p. 287 of
{cite}`KirbyParis1982`).

For well-founded relations and the rank the text follows Jech's book (p. 25, Lemma 2.4 and
Theorem 2.27 of {cite}`Jech2003`); see also Appendix B, p. 352 of {cite}`Kechris1995` and Lemma
2.1, p. 17 of {cite}`Wirth2004` for the transitive closure. The notions of
{prf:ref}`def-confluent-relation` are those of Dershowitz and Plaisted (Definitions 5.2, 5.3,
and 5.12 of {cite}`DershowitzPlaisted2001`). Avigad calls confluence itself the Church–Rosser
property (Section 13.2 of {cite}`Avigad2023`); for the uniqueness of normal forms compare
Proposition 13.2.2 of {cite}`Avigad2023`. Dershowitz and Plaisted state {prf:ref}`thm-hydra`(2)
for orderings (Theorem 4.10 of {cite}`DershowitzPlaisted2001`), and prove the termination of
the game on trees with an ordering of terms (p. 555 of {cite}`DershowitzPlaisted2001`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/Order/WellFounded.lean` (by Jeremy Avigad and Mario Carneiro),
`Mathlib/Order/RelClasses.lean` (by Jeremy Avigad, Mario Carneiro, and Yury Kudryashov),
`Mathlib/Order/GameAdd.lean` and `Mathlib/Logic/Hydra.lean` (by Junyan Xu),
`Mathlib/SetTheory/Ordinal/Rank.lean` (by Yaël Dillies), `Mathlib/Logic/Relation.lean` (by
Johannes Hölzl), and `Mathlib/Data/Multiset/DershowitzManna.lean` (by Haitian Wang and Malvin
Gattinger). The notions of a well-founded relation and of an accessible point and the theorem
that the transitive closure of a well-founded relation is well-founded belong to the core
library of Lean. The minimality in {prf:ref}`cor-ordinal-valued-well-founded`, the general form
of {prf:ref}`lem-newman-diamond`, the implication from (4) to (1) in
{prf:ref}`prop-confluence-conversion`, and part (1) of {prf:ref}`thm-hydra` for relations that
are not irreflexive are not stated in Mathlib. The game on trees of {prf:ref}`rem-hydra-game` is
not formalised there.
