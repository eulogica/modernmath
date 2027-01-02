(sec-zfc-sets)=
# Sets and classes in the theory of Zermelo and Fraenkel

The axiom of regularity says that membership is a well-founded relation. So sets can be
studied by induction along $\in$, and every set is obtained from the empty set by iterating
the power set operation transfinitely. The first three sections develop this picture. They
contain induction on sets ({prf:ref}`thm-membership-induction`), transitive sets
({prf:ref}`prop-transitive-sets`), the rank of a set, and the cumulative hierarchy of the
sets $V_\alpha$ ({prf:ref}`def-von-neumann-hierarchy`, {prf:ref}`prop-rank-rules`,
{prf:ref}`thm-von-neumann-hierarchy`, and {prf:ref}`prop-hierarchy-cardinality`), the
characterisations of the ordinals among the transitive sets
({prf:ref}`prop-von-neumann-ordinals`, {prf:ref}`prop-ordinals-hierarchy`,
and {prf:ref}`prop-ordinals-order-types`), ordered pairs and functions
({prf:ref}`prop-kuratowski-pairs`), and hereditary properties
({prf:ref}`prop-hereditary-classes`).

The fourth section constructs a model of set theory from well-founded trees. Let $\kappa$ be an
inaccessible cardinal. A pre-set is a family of pre-sets indexed by an ordinal less than
$\kappa$ ({prf:ref}`def-pre-set`), and two pre-sets are equivalent if they have the same
members up to equivalence ({prf:ref}`def-extensional-equivalence` and
{prf:ref}`prop-pre-set-equivalence`). The equivalence classes form a structure
$M_\kappa$ ({prf:ref}`def-zfc-set-model`), which is isomorphic to $V_\kappa$
({prf:ref}`thm-pre-set-collapse` and {prf:ref}`cor-model-collapse`) and satisfies the
axioms of Zermelo–Fraenkel set theory with choice ({prf:ref}`thm-zfc-axioms-model` and
{prf:ref}`cor-inaccessible-zfc`). The same construction gives a model of set theory in Lean's
type theory ({prf:ref}`rem-zfset-mathlib`). The page ends with the
classes over $V_\kappa$ ({prf:ref}`thm-classes-over-v-kappa`) and with a finite variant of
the construction, the hereditarily finite lists with atoms
({prf:ref}`prop-hereditarily-finite-lists` and {prf:ref}`prop-lists-v-omega`).

The axioms are those of Zermelo–Fraenkel set theory with the axiom of choice, ZFC:
extensionality, pairing, separation, union, power set, infinity, replacement, regularity, and
choice. A class is a collection of sets that is defined by a property, possibly with sets as
parameters. The power set of $x$ is denoted by $\mathcal{P}(x)$, and $\bigcup x$ is the union of
the elements of $x$. Ordinals are denoted by $\alpha,\beta,\lambda$; as in
{prf:ref}`def-ordinal`, an ordinal is a transitive set that is well-ordered by $\in$. The
supremum of an empty set of ordinals is $0$.

(sec-membership-induction)=
## Induction on sets and transitive sets

:::{prf:lemma}
:label: lem-least-transitive-set

1. The relation $\in$ is well-founded on every set.
1. For every set $x$ there is a least transitive set $T_x$ with $x\in T_x$.
:::

:::{prf:proof}
(1) Let $S$ be a nonempty subset of a set. By the axiom of regularity there is $m\in S$ such
that no element of $S$ is an element of $m$.

(2) Let $S_0=\{x\}$ and $S_{n+1}=\bigcup S_n$ for $n\in\mathbb{N}$, and let
$T_x=\bigcup_{n\in\mathbb{N}}S_n$, which is a set by the axioms of replacement and union. If
$z\in y\in T_x$, then $y\in S_n$ for some $n$, and $z\in S_{n+1}\subseteq T_x$. So $T_x$ is
transitive, and $x\in T_x$. If $T$ is another transitive set with $x\in T$, then
$S_n\subseteq T$ for all $n$ by induction, so $T_x\subseteq T$.
:::

:::{prf:theorem} Induction on sets
:label: thm-membership-induction

1. Let $C$ be a class such that every set all of whose elements belong to $C$ belongs to
   $C$. The class $C$ contains every set.
1. There is no set $x$ with $x\in x$, there are no sets $x$ and $y$ with $x\in y$ and
   $y\in x$, and there is no sequence $(x_n)_{n\in\mathbb{N}}$ of sets with $x_{n+1}\in x_n$ for
   every $n$.
:::

:::{prf:proof}
(1) Suppose that $x\notin C$, and let $S=\{y\in T_x:y\notin C\}$. Since $x\in S$, there is an
element $m$ of $S$ that has no element in common with $S$, by
{prf:ref}`lem-least-transitive-set`(1). The elements of $m$ belong to $T_x$ because $T_x$ is
transitive, and they do not belong to $S$. So they belong to $C$, and $m\in C$, a contradiction.

(2) Each of the sets $\{x\}$, $\{x,y\}$, and $\{x_n:n\in\mathbb{N}\}$ would be nonempty
without an $\in$-minimal element, against {prf:ref}`lem-least-transitive-set`(1).
:::

:::{prf:proposition} Transitive sets
:label: prop-transitive-sets

Let $x$ and $y$ be sets.

1. $x$ is transitive if and only if $\bigcup x\subseteq x$, and if and only if
   $x\subseteq\mathcal{P}(x)$.
1. The empty set is transitive. If $x$ and $y$ are transitive, then so are $x\cap y$,
   $x\cup y$, $\bigcup x$, and $\mathcal{P}(x)$. If all elements of $x$ are transitive, then
   $\bigcup x$ is transitive.
:::

:::{prf:proof}
(1) Each of the three conditions says that $z\in y\in x$ implies $z\in x$ for all sets $y$ and
$z$.

(2) The empty set has no elements. If $v\in u\in x\cap y$, then $v\in x$ and $v\in y$; and if
$v\in u\in x\cup y$, then $v\in x$ or $v\in y$. Let $x$ be transitive. If
$u\in\bigcup x$, then $u\in x$ by (1), so all elements of $u$ belong to $\bigcup x$. If
$u\in\mathcal{P}(x)$ and $v\in u$, then $v\in x$, hence $v\subseteq x$ and $v\in\mathcal{P}(x)$.
Finally let all elements of $x$ be transitive, and let $v\in u\in\bigcup x$. There is $y\in x$
with $u\in y$, and $v\in y\subseteq\bigcup x$.
:::

(sec-cumulative-hierarchy)=
## Rank and the cumulative hierarchy

:::{prf:definition} Rank, cumulative hierarchy
:label: def-von-neumann-hierarchy

Let $x$ be a set and $T$ a transitive set with $x\in T$. The *rank* of $x$ is the rank of
$x$ with respect to the well-founded relation $\in$ on $T$
({prf:ref}`def-rank-function-relation`); it is denoted by $\operatorname{rank}(x)$. It
does not depend on $T$. Indeed, if $\rho$ is the rank function of $\in$ on $T$, then, as $T$ is
transitive, $\rho(y)=\sup\{\rho(z)+1:z\in y\}$ for every $y\in T$, and this equation determines
the restriction of $\rho$ to the transitive subset $T_x$ of $T$. So the rank is the class
function from sets to ordinals with
$$
\operatorname{rank}(x)=\sup\{\operatorname{rank}(y)+1:y\in x\}\quad\text{for every set }x.
$$

The sets $V_\alpha$ are defined for all ordinals $\alpha$ by recursion
({prf:ref}`thm-transfinite-induction`(3)):
$$
V_\alpha=\bigcup_{\beta<\alpha}\mathcal{P}(V_\beta).
$$
They form the *cumulative hierarchy*.
:::

:::{prf:proposition} Computation of ranks
:label: prop-rank-rules

Let $x$ and $y$ be sets, $(x_i)_{i\in I}$ a family of sets, and $\alpha$ an ordinal.

1. $\operatorname{rank}(x)\leq\alpha$ if and only if $\operatorname{rank}(y)<\alpha$
   for every $y\in x$.
1. If $y\in x$, then $\operatorname{rank}(y)<\operatorname{rank}(x)$. If $y\subseteq x$, then
   $\operatorname{rank}(y)\leq\operatorname{rank}(x)$.
1. $\operatorname{rank}(\{x_i:i\in I\})=\sup_{i\in I}(\operatorname{rank}(x_i)+1)$ and
   $\operatorname{rank}(\bigcup_{i\in I}x_i)=\sup_{i\in I}\operatorname{rank}(x_i)$.
1. $\operatorname{rank}(\emptyset)=0$ and
   $\operatorname{rank}(\{x\})=\operatorname{rank}(x)+1$. If $\mu$ is the larger one of the
   ordinals $\operatorname{rank}(x)$ and $\operatorname{rank}(y)$, then
   $\operatorname{rank}(\{x,y\})=\mu+1$ and $\operatorname{rank}(x\cup y)=\mu$.
1. $\operatorname{rank}(\mathcal{P}(x))=\operatorname{rank}(x)+1$, and
   $\operatorname{rank}(x)$ is equal to $\operatorname{rank}(\bigcup x)$ or to
   $\operatorname{rank}(\bigcup x)+1$.
:::

:::{prf:proof}
(1) The ordinal $\operatorname{rank}(x)$ is the least upper bound of the ordinals
$\operatorname{rank}(y)+1$ with $y\in x$, and $\operatorname{rank}(y)+1\leq\alpha$ means
$\operatorname{rank}(y)<\alpha$.

(2) This follows from (1) for $\alpha=\operatorname{rank}(x)$.

(3) The first equation is the definition. Let $\sigma=\sup_{i\in I}\operatorname{rank}(x_i)$ and
$u=\bigcup_{i\in I}x_i$. If $z\in u$, then $z\in x_i$ for some $i$, and
$\operatorname{rank}(z)<\operatorname{rank}(x_i)\leq\sigma$. So
$\operatorname{rank}(u)\leq\sigma$ by (1). On the other hand $x_i\subseteq u$, so
$\operatorname{rank}(x_i)\leq\operatorname{rank}(u)$ for every $i$, by (2).

(4) These are special cases of (3).

(5) If $y\subseteq x$, then $\operatorname{rank}(y)<\operatorname{rank}(x)+1$ by (2), so
$\operatorname{rank}(\mathcal{P}(x))\leq\operatorname{rank}(x)+1$ by (1), and
$\operatorname{rank}(x)<\operatorname{rank}(\mathcal{P}(x))$ since $x\in\mathcal{P}(x)$. By (3)
and (2), $\operatorname{rank}(\bigcup x)=\sup_{y\in x}\operatorname{rank}(y)\leq
\operatorname{rank}(x)$. As $x\subseteq\mathcal{P}(\bigcup x)$,
$\operatorname{rank}(x)\leq\operatorname{rank}(\bigcup x)+1$ by (2) and the first equation.
:::

:::{prf:theorem} The cumulative hierarchy
:label: thm-von-neumann-hierarchy

Let $x$ be a set and let $\alpha$ and $\beta$ be ordinals.

1. $x\in V_\alpha$ if and only if $\operatorname{rank}(x)<\alpha$, and
   $x\subseteq V_\alpha$ if and only if $\operatorname{rank}(x)\leq\alpha$. So every set
   belongs to $V_\alpha$ for some ordinal $\alpha$, and $\operatorname{rank}(x)$ is the
   least $\alpha$ with $x\subseteq V_\alpha$.
1. $V_\alpha$ is transitive.
1. $V_0=\emptyset$, $V_{\alpha+1}=\mathcal{P}(V_\alpha)$, and
   $V_\lambda=\bigcup_{\beta<\lambda}V_\beta$ for every limit ordinal $\lambda$.
1. $\operatorname{rank}(V_\alpha)=\alpha$. Moreover, $V_\alpha\in V_\beta$ if and only if
   $\alpha<\beta$, and $V_\alpha\subseteq V_\beta$ if and only if $\alpha\leq\beta$.
:::

:::{prf:proof}
(1) The second equivalence for $\alpha$ follows from the first one for the same $\alpha$, by
{prf:ref}`prop-rank-rules`(1). We prove the first one by induction on $\alpha$
({prf:ref}`thm-transfinite-induction`(1)). By definition, $x\in V_\alpha$ if and only if
$x\subseteq V_\beta$ for some $\beta<\alpha$. By the induction hypothesis this means that
$\operatorname{rank}(x)\leq\beta$ for some $\beta<\alpha$, that is,
$\operatorname{rank}(x)<\alpha$. The remaining claims follow with
$\alpha=\operatorname{rank}(x)+1$ and $\alpha=\operatorname{rank}(x)$.

(2) If $y\in x\in V_\alpha$, then
$\operatorname{rank}(y)<\operatorname{rank}(x)<\alpha$ by {prf:ref}`prop-rank-rules`(2),
so $y\in V_\alpha$ by (1).

(3) No ordinal is smaller than $0$. By (1), $x\in V_{\alpha+1}$ if and only if
$\operatorname{rank}(x)\leq\alpha$, that is, $x\subseteq V_\alpha$. If $\lambda$ is a limit
ordinal, then $\operatorname{rank}(x)<\lambda$ if and only if $\operatorname{rank}(x)<\beta$ for
some $\beta<\lambda$: take $\beta=\operatorname{rank}(x)+1$.

(4) From $V_\alpha\subseteq V_\alpha$ and (1) we get $\operatorname{rank}(V_\alpha)\leq\alpha$.
Suppose that there is an ordinal $\alpha$ with $\operatorname{rank}(V_\alpha)<\alpha$, and let
$\alpha$ be the least one ({prf:ref}`thm-order-type`(1)). Let
$\beta=\operatorname{rank}(V_\alpha)$. Then $\operatorname{rank}(V_\beta)=\beta<\alpha$, so
$V_\beta\in V_\alpha$ by (1), and $\beta=\operatorname{rank}(V_\beta)<
\operatorname{rank}(V_\alpha)=\beta$, a contradiction. The other claims are (1) for
$x=V_\alpha$.
:::

The elements of $V_0$, $V_1$, $V_2$, and $V_3$ are easily listed: $V_0=\emptyset$,
$V_1=\{\emptyset\}$, $V_2=\{\emptyset,\{\emptyset\}\}$, and
$V_3=\{\emptyset,\{\emptyset\},\{\{\emptyset\}\},\{\emptyset,\{\emptyset\}\}\}$.

:::{prf:definition} Von Neumann ordinal
:label: def-von-neumann-ordinal-set

A *von Neumann ordinal* is a transitive set $x$ such that, for all sets $u$ and $v$
and every $w\in x$, $u\in v$ and $v\in w$ imply $u\in w$.
:::

:::{prf:proposition} Characterisations of ordinals
:label: prop-von-neumann-ordinals

For every set $x$ the following conditions are equivalent.

1. $x$ is a von Neumann ordinal.
1. $x$ and all elements of $x$ are transitive sets.
1. $x$ is transitive, and all elements of $x$ are von Neumann ordinals.
1. $x$ is transitive, and for all $u,v\in x$ one of $u\in v$, $u=v$, and $v\in u$ holds.
1. $x$ is an ordinal in the sense of {prf:ref}`def-ordinal`, that is, $x$ is transitive
   and well-ordered by $\in$.
:::

:::{prf:proof}
(1) and (2) are equivalent, since the condition on $w$ in
{prf:ref}`def-von-neumann-ordinal-set` says that $w$ is transitive. (3) implies (2), since
von Neumann ordinals are transitive. Conversely, assume (2) and let $y\in x$. Then $y$ is
transitive, and the elements of $y$ are elements of $x$ and so transitive; hence (2) holds for
$y$, and $y$ is a von Neumann ordinal. This shows (3).

(2) implies (4). Let us call two sets comparable if one of them is an element of the other one
or they are equal. Suppose that not all pairs of elements of $x$ are comparable. By
{prf:ref}`lem-least-transitive-set`(1) there is an $\in$-minimal element $u$ of the set
of those elements of $x$ that are not comparable with every element of $x$, and an
$\in$-minimal element $v$ of the set of the elements of $x$ that are not comparable with
$u$. We show $u=v$, which is a contradiction. Let $z\in u$. Then $z\in x$, as $x$ is
transitive, so $z$ is comparable with $v$ by the choice of $u$. If $v=z$ or $v\in z$,
then $v\in u$, as $u$ is transitive, against the choice of $v$. So $z\in v$. Let now
$z\in v$. Then $z\in x$, and $z$ is comparable with $u$ by the choice of $v$. If $u=z$ or
$u\in z$, then $u\in v$, as $v$ is transitive, against the choice of $v$. So $z\in u$.
Hence $u$ and $v$ have the same elements.

(4) implies (5). By {prf:ref}`thm-membership-induction`(2) the relation $\in$ on $x$ is
irreflexive. Let $u,v,w\in x$ with $u\in v$ and $v\in w$. If $u=w$, then $u\in v$ and $v\in u$,
which is impossible. If $w\in u$, then the set $\{u,v,w\}$ has no $\in$-minimal element, against
{prf:ref}`lem-least-transitive-set`(1). So $u\in w$ by (4). Hence $\in$ is a linear
order of $x$, and every nonempty subset of $x$ has a least element by
{prf:ref}`lem-least-transitive-set`(1).

(5) implies (2), since the elements of an ordinal are ordinals by
{prf:ref}`prop-ordinals-as-sets`(1).
:::

:::{prf:proposition} Ordinals in the hierarchy
:label: prop-ordinals-hierarchy

Let $\alpha$ be an ordinal.

1. $\operatorname{rank}(\alpha)=\alpha$. So a set $x$ is a von Neumann ordinal if and only if
   $x=\operatorname{rank}(x)$.
1. The set of the ordinals in $V_\alpha$ is $\alpha$. In particular,
   $\alpha\subseteq V_\alpha$ and $|\alpha|\leq|V_\alpha|$.
:::

:::{prf:proof}
(1) By induction on $\alpha$,
$\operatorname{rank}(\alpha)=\sup\{\operatorname{rank}(\xi)+1:\xi<\alpha\}=
\sup\{\xi+1:\xi<\alpha\}=\alpha$. The last equation holds because $\xi+1\leq\beta$ for every
$\xi<\alpha$ means that $\xi<\beta$ for every $\xi<\alpha$, that is, $\alpha\leq\beta$.
Von Neumann ordinals and ordinals are the same by
{prf:ref}`prop-von-neumann-ordinals`, and the ranks are ordinals.

(2) An ordinal $\xi$ belongs to $V_\alpha$ if and only if
$\xi=\operatorname{rank}(\xi)<\alpha$, by {prf:ref}`thm-von-neumann-hierarchy`(1),
that is, $\xi\in\alpha$.
:::

:::{prf:proposition} Ordinals and order types
:label: prop-ordinals-order-types

Let $W$ and $W'$ be well-ordered sets, and for $w\in W$ let $W_{<w}=\{v\in W:v<w\}$.

1. There is exactly one function $F$ with domain $W$ such that $F(w)=\{F(v):v<w\}$ for every
   $w\in W$. It is given by $F(w)=\operatorname{otp}(W_{<w})$, and its image is
   $\operatorname{otp}(W)$.
1. A set is a von Neumann ordinal if and only if it is the order type of some
   well-ordered set.
1. $\operatorname{otp}(W)=\operatorname{otp}(W')$ if and only if $W$ and $W'$ are isomorphic,
   and $\operatorname{otp}(W)\in\operatorname{otp}(W')$ if and only if $W$ is isomorphic to
   $W'_{<w}$ for some $w\in W'$.
1. $|\operatorname{otp}(W)|=|W|$ and $\operatorname{rank}(\operatorname{otp}(W))=
  \operatorname{otp}(W)$.
:::

:::{prf:proof}
(1) The function $F$ is unique by recursion on the well-founded relation $<$
({prf:ref}`thm-well-founded-induction`(2)). By {prf:ref}`thm-order-type`(2), the function
$w\mapsto\operatorname{otp}(W_{<w})$ is an isomorphism from $W$ to
$\operatorname{otp}(W)$. So its image is $\operatorname{otp}(W)$, and the elements of
$\operatorname{otp}(W_{<w})$ are the order types of the sets $(W_{<w})_{<v}=W_{<v}$ with $v<w$.

(2) Order types are ordinals, and an ordinal is its own order type. Ordinals are the von Neumann
ordinals by {prf:ref}`prop-von-neumann-ordinals`.

(3) The first claim follows from {prf:ref}`thm-order-type`(2). By (1), the elements of
$\operatorname{otp}(W')$ are the order types of the sets $W'_{<w}$ with $w\in W'$, and
the second claim follows from the first one.

(4) The isomorphism in (1) is a bijection, and $\operatorname{otp}(W)$ is an ordinal, so
{prf:ref}`prop-ordinals-hierarchy`(1) applies.
:::

Elsewhere an ordinal is an isomorphism class of well-ordered sets.
{prf:ref}`prop-ordinals-order-types` describes the correspondence between these
classes and the von Neumann ordinals.

:::{prf:proposition} Cardinality of $V_\alpha$
:label: prop-hierarchy-cardinality

1. For $n\in\mathbb{N}$ the set $V_n$ is finite, $|V_0|=0$, and $|V_{n+1}|=2^{|V_n|}$.
1. $|V_{\omega+\alpha}|=\beth_\alpha$ for every ordinal $\alpha$. In particular,
   $|V_\omega|=\aleph_0$.
:::

:::{prf:proof}
(1) This follows from $V_0=\emptyset$ and $V_{n+1}=\mathcal{P}(V_n)$, by
{prf:ref}`prop-cardinality-set-operations`(2).

(2) We use induction on $\alpha$ ({prf:ref}`thm-transfinite-induction`(2)). By
{prf:ref}`thm-von-neumann-hierarchy`(3), $V_\omega=\bigcup_{n\in\mathbb{N}}V_n$. So
$V_\omega$ is countable by (1) and {prf:ref}`prop-countable-sets`(4), and it is
infinite since it contains the sets $V_n$, which are pairwise different by
{prf:ref}`thm-von-neumann-hierarchy`(4). Hence $|V_\omega|=\aleph_0=\beth_0$. If the
claim holds for $\alpha$, then $V_{\omega+(\alpha+1)}=\mathcal{P}(V_{\omega+\alpha})$ has
cardinality $2^{\beth_\alpha}=\beth_{\alpha+1}$. Let $\lambda$ be a limit ordinal, and
suppose that the claim holds for every $\alpha<\lambda$. The ordinal
$\omega+\lambda=\sup_{\alpha<\lambda}(\omega+\alpha)$ is a limit ordinal by
{prf:ref}`prop-normal-function-basic`(3) and (7), so
$V_{\omega+\lambda}=\bigcup_{\alpha<\lambda}V_{\omega+\alpha}$ by
{prf:ref}`thm-von-neumann-hierarchy`(3) and (4). The cardinality of this set is at
least $\beth_\alpha$ for every $\alpha<\lambda$, hence at least $\beth_\lambda$. It is at
most $\beth_\lambda$ by {prf:ref}`thm-cardinal-absorption`(3), since
$|\lambda|\leq\beth_\lambda$ by {prf:ref}`prop-beth-numbers`(2) and
$|V_{\omega+\alpha}|=\beth_\alpha\leq\beth_\lambda$ for $\alpha<\lambda$.
:::

(sec-hereditary-properties)=
## Pairs, functions, and hereditary properties

:::{prf:definition} Ordered pair, product, function
:label: def-kuratowski-pair

The *ordered pair* of the sets $a$ and $b$ is $(a,b)=\{\{a\},\{a,b\}\}$. The *product* $x\times y$ of two sets consists of the pairs $(a,b)$
with $a\in x$ and $b\in y$. A *function* from $x$ to $y$ is a subset $f$ of
$x\times y$ such that for every $a\in x$ there is exactly one $b$ with $(a,b)\in f$; this
$b$ is denoted by $f(a)$.
:::

:::{prf:proposition} Pairs and functions as sets
:label: prop-kuratowski-pairs

1. If $(a,b)=(a',b')$, then $a=a'$ and $b=b'$.
1. For all sets $x$ and $y$, the product $x\times y$ is a set, and so is the
   collection of all functions from $x$ to $y$.
1. Let $F$ be a class function that is defined for all elements of a set $x$. The collection
   $f=\{(a,F(a)):a\in x\}$ is a set. If $y$ is a set, then $f$ is a function from $x$ to
   $y$ if and only if $F(a)\in y$ for every $a\in x$.
:::

:::{prf:proof}
(1) The intersection of the elements of $(a,b)$ is $\{a\}$, and their union is $\{a,b\}$. So
$\{a\}=\{a'\}$ and $\{a,b\}=\{a',b'\}$. Hence $a=a'$. If $b\neq b'$, then $b\in\{a,b'\}$ gives
$b=a$, and $b'\in\{a,b\}$ gives $b'=a$ or $b'=b$, so $b'=a=b$, a contradiction.

(2) If $a\in x$ and $b\in y$, then $(a,b)\subseteq\mathcal{P}(x\cup y)$. So
$x\times y$ is a subclass of $\mathcal{P}(\mathcal{P}(x\cup y))$, and it is a set by separation.
The functions from $x$ to $y$ form a subclass of $\mathcal{P}(x\times y)$.

(3) The first claim is an instance of the axiom of replacement. By (1), $F(a)$ is the only $b$
with $(a,b)\in f$, for $a\in x$. So $f$ is a function from $x$ to $y$ if and only if
$f\subseteq x\times y$, which means that $F(a)\in y$ for every $a\in x$.
:::

:::{prf:proposition} Hereditary properties
:label: prop-hereditary-classes

Let $A$ be a class. There is exactly one class $H$ such that, for every set $x$,

$$
x\in H\quad\text{if and only if}\quad x\in A\text{ and }x\subseteq H.
$$

The elements of $H$ are said to be *hereditarily* in $A$.
:::

:::{prf:proof}
Let $H$ be the class of the sets $x$ with $T_x\subseteq A$, where $T_x$ is the least
transitive set with $x\in T_x$ ({prf:ref}`lem-least-transitive-set`). Let $x\in H$. Then
$x\in T_x\subseteq A$. If $y\in x$, then $T_x$ is a transitive set with $y\in T_x$, so
$T_y\subseteq T_x\subseteq A$ and $y\in H$. Conversely, let $x\in A$ and $x\subseteq H$.
The set $\{x\}\cup\bigcup_{y\in x}T_y$ is transitive and has $x$ as an element, so it
contains $T_x$, and it is contained in $A$. Hence $x\in H$.

Let $H'$ be another class with this property. If $x$ is a set such that $y\in H$ is
equivalent to $y\in H'$ for every $y\in x$, then $x\subseteq H$ is equivalent to
$x\subseteq H'$, and so $x\in H$ is equivalent to $x\in H'$. By
{prf:ref}`thm-membership-induction`(1), $H=H'$.
:::

:::{prf:example} Hereditarily finite sets
:label: ex-hereditarily-finite-sets

A set $x$ belongs to $V_\omega$ if and only if $x$ is finite and $x\subseteq V_\omega$. In the
notation of {prf:ref}`prop-hereditary-classes`, $V_\omega$ is the class $H$ for the class
$A$ of the finite sets; its elements are the *hereditarily finite sets*. Indeed, if $x\in V_\omega$, then $x\in V_{n+1}$ for some
$n$, so $x$ is a subset of the finite set $V_n$ by
{prf:ref}`thm-von-neumann-hierarchy`(3) and
{prf:ref}`prop-hierarchy-cardinality`(1). If $x$ is finite and
$x\subseteq V_\omega$, then the finitely many elements of $x$ have ranks smaller than some
$n\in\mathbb{N}$, and $x\in V_{n+1}$.
:::

:::{prf:proposition} The set $V_\kappa$
:label: prop-inaccessible-hierarchy

Let $\kappa$ be an inaccessible cardinal.

1. $|V_\alpha|<\kappa$ for every $\alpha<\kappa$, and $|V_\kappa|=\kappa$.
1. A set $x$ belongs to $V_\kappa$ if and only if $x\subseteq V_\kappa$ and $|x|<\kappa$.

:::

:::{prf:proof}
(1) We show $|V_\alpha|<\kappa$ by induction on $\alpha<\kappa$. For $\alpha=0$ the set
is empty. If $|V_\alpha|<\kappa$, then $|V_{\alpha+1}|=2^{|V_\alpha|}<\kappa$, as
$\kappa$ is a strong limit cardinal. Let $\alpha<\kappa$ be a limit ordinal with
$|V_\beta|<\kappa$ for every $\beta<\alpha$. Since $|\alpha|<\kappa$ and $\kappa$ is
regular, $\mu=\sup_{\beta<\alpha}|V_\beta|$ is smaller than $\kappa$ by
{prf:ref}`prop-cofinality-ordinals`(2). By
{prf:ref}`prop-cardinality-set-operations`(4) and
{prf:ref}`thm-cardinal-absorption`(2),
$|V_\alpha|=|\bigcup_{\beta<\alpha}V_\beta|\leq|\alpha|\cdot\mu<\kappa$. The cardinal
$\kappa$ is a limit ordinal, so $V_\kappa=\bigcup_{\alpha<\kappa}V_\alpha$, and
$|V_\kappa|\leq\kappa$ by {prf:ref}`thm-cardinal-absorption`(3). Finally
$\kappa\leq|V_\kappa|$ by {prf:ref}`prop-ordinals-hierarchy`(2).

(2) Let $x\in V_\kappa$ and $\alpha=\operatorname{rank}(x)$. By
{prf:ref}`thm-von-neumann-hierarchy`, $x\subseteq V_\kappa$, $\alpha<\kappa$, and
$x\subseteq V_\alpha$, so $|x|\leq|V_\alpha|<\kappa$ by (1). Conversely, let
$x\subseteq V_\kappa$ and $|x|<\kappa$. The set $X=\{\operatorname{rank}(y):y\in x\}$ is
a set of ordinals less than $\kappa$ with $|X|\leq|x|<\kappa=\operatorname{cf}(\kappa)$. So
$\operatorname{rank}(x)=\sup\{\xi+1:\xi\in X\}<\kappa$ by
{prf:ref}`prop-cofinality-ordinals`(2), and $x\in V_\kappa$.
:::

(sec-pre-set-model)=
## A model of set theory from pre-sets

:::{prf:definition} Pre-set
:label: def-pre-set

Let $\kappa$ be an inaccessible cardinal. For every ordinal $\alpha$ let $P_\alpha$ be
the set of all functions $x$ such that the domain of $x$ is an ordinal less than $\kappa$
and the values of $x$ belong to $\bigcup_{\beta<\alpha}P_\beta$. This is a definition by
recursion ({prf:ref}`thm-transfinite-induction`(3)). A *pre-set* over $\kappa$ is
an element of $P=P_\kappa$. The domain of a pre-set $x$ is denoted by
$\operatorname{dom}(x)$, and the values $x(\xi)$, for $\xi\in\operatorname{dom}(x)$, are
the *components* of $x$.
:::

:::{prf:lemma}
:label: lem-pre-sets

Let $\kappa$ be an inaccessible cardinal and $P$ the set of the pre-sets over $\kappa$.

1. The elements of $P$ are precisely the functions from an ordinal less than $\kappa$ to $P$.
1. The relation between $y$ and $x$ in $P$ that $y$ is a component of $x$ is well-founded.
:::

:::{prf:proof}
(1) By definition, $P_\alpha\subseteq P_\beta$ for $\alpha\leq\beta$. We first show
$P=\bigcup_{\alpha<\kappa}P_\alpha$. Let $x\in P_\kappa$ and
$\lambda=\operatorname{dom}(x)<\kappa$. For every $\xi<\lambda$ let $\alpha_\xi$ be the
least $\alpha<\kappa$ with $x(\xi)\in P_\alpha$. The set of the $\alpha_\xi$ has at most
$|\lambda|<\kappa=\operatorname{cf}(\kappa)$ elements, so
$\alpha=\sup_{\xi<\lambda}(\alpha_\xi+1)<\kappa$ by
{prf:ref}`prop-cofinality-ordinals`(2), and $x\in P_\alpha$. Hence the functions
from an ordinal less than $\kappa$ to $P$ are the functions from an ordinal less than
$\kappa$ to $\bigcup_{\alpha<\kappa}P_\alpha$, which are the elements of $P_\kappa=P$.

(2) For $x\in P$ let $\delta(x)$ be the least $\alpha$ with $x\in P_\alpha$. If $y$ is a
component of $x$, then $y\in P_\beta$ for some $\beta<\delta(x)$, so
$\delta(y)<\delta(x)$. If $S$ is a nonempty subset of $P$, an element $x$ of $S$ for
which $\delta(x)$ is as small as possible has no component in $S$.
:::

A pre-set can be pictured as a tree with a root: to the root of $x$ the trees of its
components are attached, in the order of their indices. {prf:ref}`lem-pre-sets`(2) says
that there are no infinite branches.

:::{prf:definition} Equivalence, membership
:label: def-extensional-equivalence

Let $P$ be the set of the pre-sets over an inaccessible cardinal. The *extensional
equivalence* $x\equiv y$ between $x,y\in P$ is defined by recursion on $x$
({prf:ref}`thm-well-founded-induction`(2) and {prf:ref}`lem-pre-sets`(2)):
$x\equiv y$ if and only if

$$
\begin{aligned}
&\text{for every }\xi\in\operatorname{dom}(x)\text{ there is }\eta\in\operatorname{dom}(y)
\text{ with }x(\xi)\equiv y(\eta)\text{, and}\\
&\text{for every }\eta\in\operatorname{dom}(y)\text{ there is }\xi\in\operatorname{dom}(x)
\text{ with }x(\xi)\equiv y(\eta).
\end{aligned}
$$

The pre-set $x$ is a *member* of $y$, in symbols $x\mathrel{E}y$, if
$x\equiv y(\eta)$ for some $\eta\in\operatorname{dom}(y)$.
:::

:::{prf:example}
:label: ex-pre-sets

The only pre-set with domain $0$ is the empty function $o$. The function $e$ with domain
$1=\{0\}$ and value $o$ and the function $e'$ with domain $2=\{0,1\}$ and both values $o$
are different pre-sets, but $e\equiv e'$. Both represent the set whose only element is
the empty set.
:::

:::{prf:theorem} Pre-sets and $V_\kappa$
:label: thm-pre-set-collapse

Let $\kappa$ be an inaccessible cardinal and $P$ the set of the pre-sets over $\kappa$. There is
exactly one function $\pi$ with domain $P$ such that

$$
\pi(x)=\{\pi(x(\xi)):\xi\in\operatorname{dom}(x)\}\quad\text{for every }x\in P.
$$

The image of $\pi$ is $V_\kappa$. For $x,y\in P$, $x\equiv y$ if and only if
$\pi(x)=\pi(y)$, and $x\mathrel{E}y$ if and only if $\pi(x)\in\pi(y)$.
:::

:::{prf:proof}
The function $\pi$ exists and is unique by recursion on the relation of
{prf:ref}`lem-pre-sets`(2) ({prf:ref}`thm-well-founded-induction`(2)).

We show $\pi(x)\in V_\kappa$ by induction on $x$. If $\pi(x(\xi))\in V_\kappa$ for every
$\xi\in\operatorname{dom}(x)$, then $\pi(x)$ is a subset of $V_\kappa$ with
$|\pi(x)|\leq|\operatorname{dom}(x)|<\kappa$. By
{prf:ref}`prop-inaccessible-hierarchy`(2), $\pi(x)\in V_\kappa$.

We show by induction on sets ({prf:ref}`thm-membership-induction`(1)) that every
$a\in V_\kappa$ belongs to the image of $\pi$. By
{prf:ref}`prop-inaccessible-hierarchy`(2), $a\subseteq V_\kappa$ and
$\lambda=|a|<\kappa$. Let $\xi\mapsto a_\xi$ be a bijection from $\lambda$ to $a$. By the
induction hypothesis and the axiom of choice there are $x_\xi\in P$ with
$\pi(x_\xi)=a_\xi$. The function $x\colon\xi\mapsto x_\xi$ with domain $\lambda$ belongs
to $P$ by {prf:ref}`lem-pre-sets`(1), and $\pi(x)=a$.

We show by induction on $x$ that, for every $y\in P$, $x\equiv y$ if and only if
$\pi(x)=\pi(y)$. By the induction hypothesis, $x(\xi)\equiv y(\eta)$ means
$\pi(x(\xi))=\pi(y(\eta))$. So the two conditions in the definition of $x\equiv y$ say
that $\pi(x)\subseteq\pi(y)$ and $\pi(y)\subseteq\pi(x)$. Finally, $x\mathrel{E}y$ if and
only if $\pi(x)=\pi(y(\eta))$ for some $\eta\in\operatorname{dom}(y)$, that is,
$\pi(x)\in\pi(y)$.
:::

:::{prf:proposition}
:label: prop-pre-set-equivalence

Let $P$ be the set of the pre-sets over an inaccessible cardinal.

1. The relation $\equiv$ is an equivalence relation on $P$.
1. For $x,y\in P$, $x\equiv y$ if and only if $x$ and $y$ have the same members.
1. If $x\equiv x'$ and $y\equiv y'$, then $x\mathrel{E}y$ if and only if $x'\mathrel{E}y'$.
1. The relation $E$ on $P$ is well-founded.
:::

:::{prf:proof}
Let $\kappa$ be the inaccessible cardinal and $\pi\colon P\to V_\kappa$ the function of
{prf:ref}`thm-pre-set-collapse`. (1) and (3) are immediate from that theorem. For (2),
the sets $\pi(x)$ and $\pi(y)$ are subsets of $V_\kappa$, because $V_\kappa$ is
transitive, and every element of $V_\kappa$ is of the form $\pi(z)$. So $\pi(x)=\pi(y)$
if and only if, for every $z\in P$, $\pi(z)\in\pi(x)$ is equivalent to $\pi(z)\in\pi(y)$.
For (4), let $S$ be a nonempty subset of $P$. By {prf:ref}`lem-least-transitive-set`(1)
there is $x\in S$ for which $\pi(x)$ is an $\in$-minimal element of $\pi(S)$, and there
is no $y\in S$ with $y\mathrel{E}x$.
:::

:::{prf:definition} The model $M_\kappa$
:label: def-zfc-set-model

Let $\kappa$ be an inaccessible cardinal and $P$ the set of the pre-sets over $\kappa$.
The elements of $M_\kappa$ are the equivalence classes $[x]$ of the pre-sets $x\in P$
under $\equiv$. For $x,y\in P$ let $[x]\in[y]$ if $x\mathrel{E}y$; this is well defined by
{prf:ref}`prop-pre-set-equivalence`(1) and (3). When $M_\kappa$ is considered, the symbol
$\in$ denotes this relation, and an *element* of $a\in M_\kappa$ is a $b\in M_\kappa$ with
$b\in a$ in this sense.
:::

:::{prf:corollary}
:label: cor-model-collapse

Let $\kappa$ be an inaccessible cardinal. There is exactly one isomorphism from
$(M_\kappa,\in)$ to $(V_\kappa,\in)$, that is, one bijection
$\varphi\colon M_\kappa\to V_\kappa$ such that $b\in a$ if and only if
$\varphi(b)\in\varphi(a)$, for $a,b\in M_\kappa$. The uniqueness is a case of Mostowski's
collapsing theorem.
:::

:::{prf:proof}
By {prf:ref}`thm-pre-set-collapse`, $\varphi([x])=\pi(x)$ defines an isomorphism. Let
$\psi$ be another one. For $a\in M_\kappa$ the elements of the set $\varphi(a)$ belong to
$V_\kappa$, as $V_\kappa$ is transitive, so they are the sets $\varphi(b)$ with $b\in a$;
and the same holds for $\psi$. If $\varphi(b)=\psi(b)$ for every $b\in a$, it follows
that $\varphi(a)=\psi(a)$. The relation $\in$ on $M_\kappa$ is well-founded by
{prf:ref}`prop-pre-set-equivalence`(4), so $\varphi=\psi$ by induction
({prf:ref}`thm-well-founded-induction`(1)).
:::

:::{prf:theorem} The axioms in $M_\kappa$
:label: thm-zfc-axioms-model

Let $\kappa$ be an inaccessible cardinal and let $a,b\in M_\kappa$.

1. (Extensionality) If $a$ and $b$ have the same elements, then $a=b$.
1. (Small collections) For a subset $A$ of $M_\kappa$ there is an element of $M_\kappa$ whose
   elements are precisely the elements of $A$ if and only if $|A|<\kappa$.
1. (Separation) For every subset $A$ of $M_\kappa$ there is an element of $M_\kappa$
   whose elements are those elements of $a$ that belong to $A$.
1. (Replacement) For every function $F\colon M_\kappa\to M_\kappa$ there is an element of
   $M_\kappa$ whose elements are the $F(c)$ with $c\in a$.
1. (Empty set, pairing, union, power set) There are elements of $M_\kappa$ whose
   elements are, respectively: none; $a$ and $b$; the elements of the elements of $a$; the
   $c\in M_\kappa$ all of whose elements are elements of $a$. They are denoted by
   $\emptyset$, $\{a,b\}$, $\bigcup a$, and $\mathcal{P}(a)$.
1. (Infinity) There is $w\in M_\kappa$ such that $\emptyset\in w$, and $c\in w$ implies
   $c\cup\{c\}\in w$, where $c\cup\{c\}=\bigcup\{c,\{c,c\}\}$.
1. (Regularity) If $a\neq\emptyset$, then $a$ has an element that has no element in
   common with $a$.
1. (Choice) If $\emptyset\notin a$, there is $f\in M_\kappa$ whose elements are the
   ordered pairs $(c,F(c))=\{\{c\},\{c,F(c)\}\}$ with $c\in a$, for a function $F$ with
   $F(c)\in c$ for every $c\in a$.

:::

:::{prf:proof}
The membership isomorphism of {prf:ref}`cor-model-collapse`
transports the subsets and functions in the statement and preserves cardinalities,
so we may replace $M_\kappa$ by $V_\kappa$ with the membership relation of sets. Since $V_\kappa$ is transitive, the elements of a set
$a\in V_\kappa$ in the sense of this structure are the elements of $a$. So (1) holds, and
(2) is {prf:ref}`prop-inaccessible-hierarchy`(2). The sets $\{c\in a:c\in A\}$ in
(3) and $\{F(c):c\in a\}$ in (4) are subsets of $V_\kappa$ of cardinality at most
$|a|<\kappa$, so they belong to $V_\kappa$ by (2).

(5) The sets $\emptyset$ and $\{a,b\}$ are subsets of $V_\kappa$ with fewer than $\kappa$
elements. By {prf:ref}`prop-rank-rules`(5) the ranks of $\bigcup a$ and
$\mathcal{P}(a)$ are at most $\operatorname{rank}(a)+1$, which is smaller than $\kappa$,
so these sets belong to $V_\kappa$. The subsets of $a$ are subsets of $V_\kappa$ of
cardinality less than $\kappa$ and belong to $V_\kappa$ as well, so $\mathcal{P}(a)$ is
the set of the $c\in V_\kappa$ with $c\subseteq a$.

(6) The ordinal $\omega$ has rank $\omega<\kappa$, so it belongs to $V_\kappa$, and it
has the required properties.

(7) This is {prf:ref}`lem-least-transitive-set`(1).

(8) By the axiom of choice there is a function $F$ on $a$ with $F(c)\in c$ for every
$c\in a$. Then $F(c)\in V_\kappa$, as $V_\kappa$ is transitive, and
$(c,F(c))\in V_\kappa$ by (5). The set $f=\{(c,F(c)):c\in a\}$ is a subset of $V_\kappa$
with $|f|\leq|a|<\kappa$. So $f\in V_\kappa$ by (2).
:::

:::{prf:corollary}
:label: cor-inaccessible-zfc

Let $\kappa$ be an inaccessible cardinal. The structures $(M_\kappa,\in)$ and
$(V_\kappa,\in)$, for the first-order language with one binary relation symbol, are
models of ZFC.
:::

:::{prf:proof}
By {prf:ref}`cor-model-collapse` it suffices to consider $M=M_\kappa$. The axioms of
extensionality, empty set, pairing, union, power set, infinity, regularity, and choice express the
parts (1), (5), (6), (7), and (8) of {prf:ref}`thm-zfc-axioms-model`. For separation, let
$\varphi(u,\bar p)$ be a formula with a finite tuple $\bar p$ of parameters from $M$.
Apply (3) to the set $A$ of all $u\in M$ with $M\models\varphi(u,\bar p)$. For
replacement, let $a\in M$ and $\varphi(u,v,\bar p)$ be a formula with parameters such
that, for each $u\in a$, there is a unique $v\in M$ with $M\models\varphi(u,v,\bar p)$.
The set $A$ of these values has at most as many elements as $a$, hence fewer than
$\kappa$ by (2), and by (2) again there is an element of $M$ whose elements are
precisely those of $A$. The same argument, applied to the image of the partial function
so defined, gives the form of replacement in which each $u\in a$ has at most one such $v$.

:::

:::{prf:remark} Sets in Lean's type theory
:label: rem-zfset-mathlib

In Lean's type theory a pre-set consists of a type of a fixed universe and a family of pre-sets
indexed by this type. The type of pre-sets is an inductive type; this corresponds to
{prf:ref}`lem-pre-sets`. The elements of the quotient by extensional equivalence are the sets,
and there is one such type of sets for every universe. A type is called small if it is
equivalent to a type of the fixed universe. The collections of sets that are the extension of a
set are precisely the small ones, as in (2) of {prf:ref}`thm-zfc-axioms-model`. A type is small
for a given universe if and only if its cardinality, lifted to a common universe, is less than
the cardinality of the type of all ordinals of the given universe.

A *Grothendieck universe* is a transitive set $U$ closed under unordered
pairs, power sets, and unions of arbitrary families $(x_i)_{i\in I}$ of members of
$U$ indexed by a set $I\in U$. These are external closure conditions: the family
need not be definable over $U$. The empty set is a Grothendieck universe. In ZFC the
nonempty Grothendieck universes are exactly the sets $V_\kappa$ for $\kappa=\omega$
and for the inaccessible cardinals $\kappa$, and the additional condition
$\omega\in U$ excludes the case $\kappa=\omega$. Elsewhere $0$ and $\aleph_0$ are also called
strongly inaccessible. The universes whose elements are well-founded sets, also called
artinian, are then in one-to-one correspondence with the strongly inaccessible cardinals.

To prove the characterisation in ZFC, let $U$ be a nonempty Grothendieck universe and
let $\kappa$ be the ordinal consisting of all the ordinals in $U$. Since $U$ is nonempty,
transitive, and closed under power sets, $\emptyset\in U$. The set $U$ is closed under
successors of ordinals by the pair and indexed union conditions.
Hence $\kappa$ is a nonzero limit ordinal. By induction on sets, if $x\in U$ then
$\operatorname{rank}(x)\in U$: each $y\in x$ is in $U$ by transitivity, and the
rank formula expresses $\operatorname{rank}(x)$ as the union of the successors of
the ranks of the $y\in x$, with index set $x\in U$. Thus $U\subseteq V_\kappa$.
Conversely, by induction on $\alpha<\kappa$, the set $V_\alpha$ belongs to $U$:
it is obtained by the power set operation at a successor stage and by the union
indexed by $\alpha\in U$ at a limit stage. Transitivity gives $V_\kappa\subseteq U$.

For every $a\in U$ one has $|a|<\kappa$. Otherwise there is a surjection
$a\to\kappa$, and taking the union of its ordinal values by the indexed union
condition would give $\kappa\in U$, a contradiction. Applying the indexed union
condition to a cofinal sequence in $\kappa$ shows that $\operatorname{cf}(\kappa)=\kappa$;
in particular $\kappa$ is a regular cardinal. For every cardinal $\mu<\kappa$ one
has $\mu\in U$ and therefore $\mathcal{P}(\mu)\in U$, so
$2^\mu=|\mathcal{P}(\mu)|<\kappa$. So $\kappa$ is $\omega$ or an inaccessible cardinal, and $U=V_\kappa$.
The converse for inaccessible $\kappa$ follows from {prf:ref}`prop-inaccessible-hierarchy`,
and for $V_\omega$ it follows from {prf:ref}`ex-hereditarily-finite-sets`, since
pairs, power sets, and finite unions of hereditarily finite sets are hereditarily finite.

Suppose that a set-theoretic interpretation of Lean's type theory sends the types of a universe
to the elements of a Grothendieck universe $V_\kappa$ with $\omega\in V_\kappa$, and the
inductive type of pre-sets to the corresponding well-founded trees. Then the extensional
quotient of these trees is isomorphic to $(V_\kappa,\in)$: collapse a tree to the set of the
collapses of its immediate subtrees. The proof of {prf:ref}`thm-pre-set-collapse` applies, since
the index sets have cardinality less than $\kappa$ and every such cardinal is represented by an
index set in the universe. The identification depends on such an interpretation: Lean's type
theory does not tie a type universe to a specified ordinal of ZFC. Within Lean, the cardinality
of the type of all ordinals of a fixed universe is inaccessible as a cardinal of a higher
universe.

The subset $A$ in (3) and the function $F$ in (4) of {prf:ref}`thm-zfc-axioms-model` are
arbitrary, whereas the first-order schemata of separation and replacement of ZFC concern only
subsets and functions defined by formulas with parameters. Thus (3) and (4) are external closure
properties, and the sets of Lean's type theory have them in this form.

These properties are strictly stronger than first-order satisfaction: if an inaccessible
cardinal exists, then $V_\delta\models\mathrm{ZFC}$ does not imply that $\delta$ is
inaccessible. Suppose $\kappa$ is inaccessible. Starting with some
$\omega<\alpha_0<\kappa$, choose strictly increasing $\alpha_j<\kappa$ such that, for
every formula $\varphi(\bar x,y)$ and every tuple $\bar a$ in $V_{\alpha_j}$ with
$V_\kappa\models\varphi(\bar a,c)$ for some $c\in V_\kappa$, there is such a $c$ in
$V_{\alpha_{j+1}}$. This is possible because the
language of set theory is countable, there are fewer than $\kappa$ finite tuples
in each $V_{\alpha_j}$, and $\kappa$ is regular. Then
$\delta=\sup_{j\in\mathbb{N}}\alpha_j<\kappa$ has cofinality $\omega$. The
Tarski–Vaught test ({prf:ref}`thm-tarski-vaught`) gives $V_\delta\preceq V_\kappa$.
In particular $V_\delta\models\mathrm{ZFC}$ by {prf:ref}`cor-inaccessible-zfc`,
although $\delta$ is not inaccessible. In $V_\delta$ the external closure
property (4) of {prf:ref}`thm-zfc-axioms-model` fails: the function from
$\omega\in V_\delta$ to $V_\delta$ taking $j$ to $\alpha_j$ has a range of rank
$\delta$, which does not belong to $V_\delta$.

If ZFC is consistent, the existence of an inaccessible cardinal cannot be proved in ZFC. So the existence of $\kappa$ is an additional
assumption in this part of the page. If $\kappa$ is the least inaccessible cardinal, then
$V_\kappa$ is a model of ZFC in which there is no inaccessible cardinal.

:::

(sec-proper-classes)=
## Sets and proper classes

:::{prf:definition} Class over $V_\kappa$
:label: def-class-of-sets

Let $\kappa$ be an inaccessible cardinal. A *class* over $V_\kappa$ is a subset $A$
of $V_\kappa$. It *is a set* over $V_\kappa$ if $A\in V_\kappa$, and it is a
*proper class* otherwise. For a class $A$ let

$$
\bigcup A=\{x:x\in y\text{ for some }y\in A\},\quad
\bigcap A=\{x\in V_\kappa:x\in y\text{ for every }y\in A\},\quad
P(A)=\{x\in V_\kappa:x\subseteq A\}.
$$

These are again classes over $V_\kappa$.
:::

So the classes over $V_\kappa$ are the elements of $V_{\kappa+1}$, and they need not be
definable by a formula.

:::{prf:theorem} Sets and proper classes
:label: thm-classes-over-v-kappa

Let $\kappa$ be an inaccessible cardinal and $A$ a class over $V_\kappa$.

1. $A$ is a set if and only if $|A|<\kappa$, and if and only if $A$ is an element of
   some class.
1. The class $V_\kappa$ of all sets is proper. It is equal to
   $\{x\in V_\kappa:x\notin x\}$. The class of all ordinals in $V_\kappa$ is equal to
   $\kappa$, and it is proper.
1. If $A$ is a set, then $\bigcup A$ and $P(A)$ are sets, $P(A)=\mathcal{P}(A)$, and
   $\bigcap A$ is a set if $A\neq\emptyset$. For the empty class, $\bigcap\emptyset=V_\kappa$.
1. If $P(A)\subseteq A$, then $A=V_\kappa$.
:::

:::{prf:proof}
(1) The first equivalence is {prf:ref}`prop-inaccessible-hierarchy`(2). If
$A\in B$ for a class $B$, then $A\in V_\kappa$; and if $A\in V_\kappa$, then $A$ is an
element of the class $V_\kappa$.

(2) By {prf:ref}`thm-membership-induction`(2), $V_\kappa\notin V_\kappa$ and
$x\notin x$ for every $x$. The ordinals in $V_\kappa$ form the set $\kappa$ by
{prf:ref}`prop-ordinals-hierarchy`(2), and $|\kappa|=\kappa$, so this class is
proper by (1).

(3) Let $A\in V_\kappa$. All subsets of $A$ are subsets of $V_\kappa$ of cardinality less
than $\kappa$, so they belong to $V_\kappa$ by (1), and $P(A)=\mathcal{P}(A)$. By
{prf:ref}`prop-rank-rules`(5), the ranks of $\bigcup A$ and $\mathcal{P}(A)$ are at most
$\operatorname{rank}(A)+1<\kappa$, so these sets belong to $V_\kappa$ by
{prf:ref}`thm-von-neumann-hierarchy`(1). If $A$ has an element $y$, then
$\bigcap A\subseteq y$, and $\bigcap A$ is a set by (1). The last claim holds since the
condition on $x$ in the definition of $\bigcap\emptyset$ is void.

(4) We show by induction on sets ({prf:ref}`thm-membership-induction`(1)) that every
$x\in V_\kappa$ belongs to $A$. The elements of $x$ belong to $V_\kappa$, so they belong
to $A$ by the induction hypothesis. Hence $x\subseteq A$ and $x\in P(A)\subseteq A$.
:::

By {prf:ref}`thm-classes-over-v-kappa`(1) and
{prf:ref}`prop-inaccessible-hierarchy`(1), all proper classes over $V_\kappa$ have the
same cardinality $\kappa$: a class over $V_\kappa$ is proper if and
only if there is a bijection between it and the class $V_\kappa$ of all sets.

(sec-hereditarily-finite-lists)=
## Hereditarily finite lists

:::{prf:definition} Hereditarily finite list
:label: def-hereditarily-finite-list

Let $A$ be a set, whose elements are called *atoms*, and let
$L(A)=\bigcup_{n\in\mathbb{N}}L_n$, where $L_0=\emptyset$ and $L_{n+1}$ consists of the
pairs $(0,a)$ with $a\in A$ and the pairs $(1,s)$ where $s$ is a finite sequence,
possibly empty, of elements of $L_n$. By induction, $L_n\subseteq L_{n+1}$ for every $n$.
The elements of $L(A)$ are the *hereditarily finite lists* with atoms in $A$. One
writes $a$ for $(0,a)$, and $[l_1,\dots,l_k]$ for $(1,(l_1,\dots,l_k))$. Elements of the
second kind are called *proper lists*, and $l_1,\dots,l_k$ are the *components*
of $[l_1,\dots,l_k]$. The relation between components and lists is well-founded, since
the least $n$ with $l\in L_n$ is larger than the corresponding number for every component
of $l$.

The *equivalence* $l\sim m$ of $l,m\in L(A)$ is defined by recursion on $l$
({prf:ref}`thm-well-founded-induction`(2)): an atom is equivalent only to itself, a
proper list is not equivalent to an atom, and for two proper lists
$l=[l_1,\dots,l_k]$ and $m=[m_1,\dots,m_r]$,
$l\sim m$ if for every $i$ there is $j$ with $l_i\sim m_j$, and for every $j$ there is $i$
with $l_i\sim m_j$. An element $l$ of $L(A)$ is a *member* of $m$ if $m$ is a proper list
and $l$ is equivalent to a component of $m$.
:::

:::{prf:proposition} Lists up to equivalence
:label: prop-hereditarily-finite-lists

Let $A$ be a set and $l,l',m,m'\in L(A)$.

1. The relation $\sim$ is an equivalence relation on $L(A)$.
1. If $l$ and $m$ are proper lists, then $l\sim m$ if and only if $l$ and $m$ have the
   same members.
1. If $l\sim l'$ and $m\sim m'$, then $l$ is a member of $m$ if and only if $l'$ is a
   member of $m'$.
:::

:::{prf:proof}
(1) We use induction on $l$ ({prf:ref}`thm-well-founded-induction`(1)) and suppose
that the following claims hold for the components of $l$ in the place of $l$, and all
$m,p\in L(A)$: $l\sim l$; $l\sim m$ if and only if $m\sim l$; and if $l\sim m$ and
$m\sim p$, then $l\sim p$. If $l$ is an atom, then $l\sim m$ and $m\sim l$ both mean
$l=m$, and the three claims hold. Let $l=[l_1,\dots,l_k]$. The first claim is immediate.
If $l\sim m$ or $m\sim l$, then $m$ is a proper list $[m_1,\dots,m_r]$. By the induction
hypothesis $l_i\sim m_j$ is equivalent to $m_j\sim l_i$, and the second claim follows.
Let $l\sim m$ and $m\sim p$, so that $p=[p_1,\dots,p_s]$ is a proper list. For every $i$
there are $j$ and $h$ with $l_i\sim m_j$ and $m_j\sim p_h$, and $l_i\sim p_h$ by the
induction hypothesis. For every $h$ there is $j$ with $m_j\sim p_h$, and there is $i$ with
$l_i\sim m_j$; so $l_i\sim p_h$ again. Hence $l\sim p$.

(2) Let $l=[l_1,\dots,l_k]$ and $m=[m_1,\dots,m_r]$. If $l\sim m$ and $p$ is a member of
$l$, then $p\sim l_i$ for some $i$ and $l_i\sim m_j$ for some $j$, so $p\sim m_j$ by (1),
and $p$ is a member of $m$. The other inclusion follows by symmetry. Conversely, suppose
that $l$ and $m$ have the same members. Every $l_i$ is a member of $l$, as $l_i\sim l_i$,
so it is a member of $m$ and equivalent to some $m_j$. In the same way every $m_j$ is
equivalent to some $l_i$, and $l_i\sim m_j$ by (1). So $l\sim m$.

(3) By symmetry it suffices to show one implication. Let $l$ be a member of $m$. Then $m$
is a proper list, and so is $m'$. By (2), $l$ is a member of $m'$, so $l'\sim l\sim m'_j$
for a component $m'_j$ of $m'$, and $l'$ is a member of $m'$ by (1).
:::

If it can be decided whether two atoms are equal, then the recursion that defines $\sim$ is an
algorithm that decides, after finitely many steps, whether two lists are equivalent and whether
one list is a member of another one. Without atoms the hereditarily finite lists represent the
hereditarily finite sets.

:::{prf:proposition}
:label: prop-lists-v-omega

There is exactly one function $\pi$ on $L(\emptyset)$ with
$\pi([l_1,\dots,l_k])=\{\pi(l_1),\dots,\pi(l_k)\}$ for all
$l_1,\dots,l_k\in L(\emptyset)$. Its image is $V_\omega$. For $l,m\in L(\emptyset)$,
$l\sim m$ if and only if $\pi(l)=\pi(m)$, and $l$ is a member of $m$ if and only if
$\pi(l)\in\pi(m)$.
:::

:::{prf:proof}
All elements of $L(\emptyset)$ are proper lists, so $\pi$ exists and is unique by recursion
({prf:ref}`thm-well-founded-induction`(2)). By
{prf:ref}`ex-hereditarily-finite-sets`, a set belongs to $V_\omega$ if and only if it
is a finite subset of $V_\omega$. So $\pi(l)\in V_\omega$ by induction on $l$, and by
induction on sets ({prf:ref}`thm-membership-induction`(1)) every $x\in V_\omega$ is in
the image: if $x=\{x_1,\dots,x_k\}$ and $x_i=\pi(l_i)$, then $x=\pi([l_1,\dots,l_k])$.
Let $l=[l_1,\dots,l_k]$ and $m=[m_1,\dots,m_r]$. By induction on $l$ we may assume that
$l_i\sim m_j$ if and only if $\pi(l_i)=\pi(m_j)$. So $l\sim m$ says that every $\pi(l_i)$
is an element of $\pi(m)$ and every $\pi(m_j)$ is an element of $\pi(l)$, that is,
$\pi(l)=\pi(m)$. Finally $l$ is a member of $m$ if and only if $\pi(l)=\pi(m_j)$ for some $j$,
that is, $\pi(l)\in\pi(m)$.
:::

:::{prf:remark} The collapsing theorem
:label: rem-zfc-sets-history

The recursion in {prf:ref}`thm-pre-set-collapse` is on the relation of being a
component; the induced membership isomorphism on the extensional quotient
in {prf:ref}`cor-model-collapse` is an instance of Mostowski's collapsing theorem. This theorem
says that a well-founded extensional relation whose field is a set is isomorphic to the
membership relation on a transitive set.
:::

% history

Zermelo gave the first system of axioms in 1908: extensionality, the existence of the empty set,
of singletons, and of pairs, separation, power set, union, choice, and infinity
{cite:p}`Zermelo1908`. In 1922 Fraenkel {cite:p}`Fraenkel1922` and Skolem, in a lecture at
Helsinki ({cite}`Skolem1923`; p. 61 of {cite}`Kanamori2012`), pointed out that these axioms do not yield certain large sets.
The axiom of replacement fills the gap; its history is told by Kanamori {cite:p}`Kanamori2012`.
The ordered pair of {prf:ref}`def-kuratowski-pair` was defined by Kuratowski in 1921 (p. 171 of
{cite}`Kuratowski1921`). In 1914 Hausdorff had remarked that $\{\{a,1\},\{b,2\}\}$ has the
properties of the ordered pair if the objects $1$ and $2$ differ from each other and from $a$ and
$b$, and had described functions as sets of ordered pairs
(pp. 32–33 of {cite}`Hausdorff1914`); a definition of Wiener is of the same year (p. 388 of
{cite}`Wiener1914`).

The picture of the hierarchy goes back to Mirimanoff, who studied in 1917 the sets without an
infinite descending sequence under membership (p. 42 of {cite}`Mirimanoff1917`). Mirimanoff
defined the ranks of these sets, and showed that those of a given rank, over a given set of
indecomposable objects, form a set (pp. 51–52 of {cite}`Mirimanoff1917`). The sets that are now
called von Neumann ordinals are there too, with an indecomposable object in the place of the
empty set, and with a characterisation as in condition (4) of
{prf:ref}`prop-von-neumann-ordinals` (pp. 45–47 of {cite}`Mirimanoff1917`); much later this
characterisation was attributed to a paper of Raphael Robinson of 1937 (p. 59 of
{cite}`Kanamori2012`). Von Neumann defined the ordinals in 1923 as the sets of their
predecessors (nos. 1, 2, and 5, pp. 200–202 of {cite}`vonNeumann1923`), and compared them there
as in {prf:ref}`prop-ordinals-order-types`(3) (nos. 14 and 15, p. 206 of
{cite}`vonNeumann1923`). Condition (2) of {prf:ref}`prop-von-neumann-ordinals` was proposed as
the definition by Bernays, in a letter to Gödel of 3 May 1931 (p. 59, note 17 of
{cite}`Kanamori2012`). An
axiom of regularity stands in von Neumann's axiomatisation of 1925, in the form that no function on the natural
numbers yields a descending sequence under membership (Axiom VI.4, p. 239 of
{cite}`vonNeumann1925`); Skolem had considered a similar principle earlier (p. 71 of
{cite}`Jech2003`). In 1929 von Neumann defined a hierarchy by transfinite recursion. Its objects
are functions, and a layer consists of the functions whose arguments and values belong to an
earlier layer (pp. 236–237 of {cite}`vonNeumann1929Consistency`); this is in effect the hierarchy
of the sets $V_\alpha$ (p. 65 of {cite}`Kanamori2012`). Von Neumann showed that the axiom of
regularity holds for the objects in the layers, that it implies conversely that every object
belongs to a layer, and that it is consistent with the other axioms if these are consistent
(pp. 238–239 of {cite}`vonNeumann1929Consistency`).

In 1930 Zermelo added replacement and regularity to the axioms of 1908, left out the axiom of
infinity, and treated choice as a principle of logic (pp. 30–31 of {cite}`Zermelo1930`). The paper
determines the models of these axioms, which are built in stages from a set of atoms (p. 36 of
{cite}`Zermelo1930`): the number of stages is $\omega$ or an inaccessible cardinal (pp. 33–35,
39–40, and 44 of {cite}`Zermelo1930`; p. 66 of {cite}`Kanamori2012`). This is the origin of
{prf:ref}`thm-zfc-axioms-model`. If there is only one atom, which takes the place of the empty
set, then the cardinalities of the stages are those of {prf:ref}`prop-hierarchy-cardinality` and
{prf:ref}`prop-inaccessible-hierarchy`, and the sets of the model are its subsets of smaller
cardinality (pp. 37–38 of {cite}`Zermelo1930`). That
a rank $V_\delta$ below an inaccessible cardinal $\kappa$ can be an elementary substructure of
$V_\kappa$, as in {prf:ref}`rem-zfset-mathlib`, is due to Montague and Vaught
{cite:p}`MontagueVaught1959`, as Jech records in the notes to Chapter 12 {cite:p}`Jech2003`.
Mostowski proved the collapsing theorem in 1949 (Theorem 3, p. 147 of {cite}`Mostowski1949`).
Grothendieck universes come from the seminar SGA 4, where an appendix by Bourbaki compares them
with the strongly inaccessible cardinals (Exposé I, appendix, Sections 5–6 of
{cite}`ArtinGrothendieckVerdier1972`); the cardinals $0$ and $\aleph_0$ are included there.
Williams proved in 1969, in Gödel's set theory with the axiom of foundation, that they are the
sets $V_\kappa$ with $\kappa$ inaccessible, and recorded what was known from the work of Kruse
and of Shepherdson (pp. 1–2 of {cite}`Williams1969`).

The model of sets as trees of types comes from Aczel, who used it in 1978 to interpret a
constructive set theory in Martin-Löf's type theory (Sections 3 and 4, pp. 61–62 of
{cite}`Aczel1978`; pp. 17, 23, and 24 of {cite}`Aczel1986`). The type of these sets had been
introduced formally by Leversha, in a thesis of 1976, as Aczel notes; there it was only used to
index the stages of another construction (p. 56 of {cite}`Aczel1978`). Werner adapted the
construction in 1997 to the calculus of inductive constructions, on which Coq is based, and
interpreted ZFC in it with the help of an axiom of choice for types. With the converse
interpretation this compares universes of types with inaccessible cardinals
{cite:p}`Werner1997`. {prf:ref}`def-pre-set` and {prf:ref}`def-extensional-equivalence` transfer
Aczel's construction to functions on ordinals.

For set theory in ZFC the text follows Jech's book: the axioms are those of the list on p. 3 of
{cite}`Jech2003`, and the hierarchy, induction on sets, and the collapse are treated in Chapter 6
of {cite}`Jech2003`. That $V_\kappa$ is a model of ZFC for an inaccessible $\kappa$ is Lemma
12.13 of {cite}`Jech2003`. The equality $|V_\kappa|=\kappa$ is stated in the proof of this
lemma, and part (4) of {prf:ref}`thm-zfc-axioms-model` follows from formula (12.21) there. The
description of the von Neumann ordinals as order types is also in Enderton's book (pp. 187–191
of {cite}`Enderton1977`).

% formalisation-note

The model $M_\kappa$ follows the construction of the type `ZFSet` of sets in Mathlib
({prf:ref}`rem-zfset-mathlib`). The cardinality of the type of all ordinals of a universe, which
describes the small types in that remark, is called `Cardinal.univ`; that it is inaccessible in
a higher universe is the theorem `Cardinal.IsInaccessible.univ`. The class `ZFSet.Definable`,
which appears in Mathlib's statement of {prf:ref}`thm-zfc-axioms-model`(4), says that a function
of sets is induced by a function of pre-sets. By the axiom of choice this holds for every
function (`Classical.allZFSetDefinable`), so it is no restriction on $F$; in particular it does
not mean that $F$ is defined by a formula. In Mathlib an ordinal is an
isomorphism class of well-ordered types ({prf:ref}`prop-ordinals-order-types`), and the
hereditarily finite lists serve to decide the equivalence and the membership of finite sets.

Many of the statements on this page have counterparts in Mathlib, in the files
`Mathlib/SetTheory/ZFC/PSet.lean`, `Basic.lean`, and `Class.lean`, and
`Mathlib/SetTheory/Lists.lean` (by Mario Carneiro), `Rank.lean` and `Cardinal.lean` (by Dexin
Zhang), `Ordinal.lean` and `VonNeumann.lean` (by Violeta Hernández Palacios).
{prf:ref}`prop-pre-set-equivalence`, {prf:ref}`thm-zfc-axioms-model`, and
{prf:ref}`thm-classes-over-v-kappa` have counterparts there for a universe of types in the place
of an inaccessible cardinal ({prf:ref}`rem-zfset-mathlib`). Not in Mathlib are the least
transitive set in {prf:ref}`lem-least-transitive-set`, the uniqueness in
{prf:ref}`prop-ordinals-order-types`(1), part (2) of {prf:ref}`prop-inaccessible-hierarchy`, the
isomorphisms with $V_\kappa$ and with $V_\omega$, and the satisfaction of the axioms as
first-order sentences. Tau Ceti (by the Tau Ceti contributors) states the axioms of ZFC as
first-order sentences and proves that the type `ZFSet` is a model of them, in
`TauCeti/ModelTheory/SetTheory/ZFC.lean` and `ZFSet.lean`; there too, a universe of types takes
the place of the inaccessible cardinal in {prf:ref}`cor-inaccessible-zfc`.
