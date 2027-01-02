(sec-cofinality)=
# Cofinality, regular cardinals, and club sets

The cofinality of an ordinal is the least number of steps in which it can be reached
from below. A cardinal that cannot be reached in fewer steps than its own size is
called regular, and the subsets of a regular uncountable cardinal have a notion of
size of their own, in which the large sets are the closed unbounded ones. This page
defines the cofinality of an ordered set and of an ordinal
({prf:ref}`def-cofinality`) and gives its properties
({prf:ref}`prop-cofinality-orders` and {prf:ref}`prop-cofinality-ordinals`); it
introduces regular, singular, and inaccessible cardinals
({prf:ref}`def-regular-cardinal`) and shows that successor cardinals are regular
({prf:ref}`thm-successor-cardinal-regular`), what regularity means for unions
({prf:ref}`prop-regular-singular-cardinals` and {prf:ref}`prop-small-unions`), and
that an inaccessible cardinal is a fixed point of the aleph function and of the beth
function ({prf:ref}`prop-inaccessible-cardinals` and
{prf:ref}`rem-inaccessible-existence`). The consequences for the arithmetic of
cardinals are the inequality $\kappa<\kappa^{\operatorname{cf}\kappa}$
({prf:ref}`thm-koenig-cofinality`) and the number of small subsets of a strong limit
cardinal ({prf:ref}`prop-strong-limit-small-subsets`); those for functions are
the infinite pigeonhole principle ({prf:ref}`thm-infinite-pigeonhole`), the theorem
that monotone functions with few values are eventually constant
({prf:ref}`prop-eventually-constant`), and a bound for iterated functions
({prf:ref}`prop-iteration-below-cofinality`). The last two sections treat closed
unbounded and stationary sets ({prf:ref}`def-club-stationary`,
{prf:ref}`prop-club-basics`), the correspondence between closed unbounded sets
and normal functions ({prf:ref}`prop-club-enumeration`), the intersections of
closed unbounded sets ({prf:ref}`thm-club-intersection` and
{prf:ref}`prop-club-fixed-points`), the first properties of stationary sets
({prf:ref}`prop-stationary-basics` and {prf:ref}`ex-stationary-cofinality`),
and Fodor's theorem on regressive functions ({prf:ref}`thm-fodor`).

Ordinals are von Neumann ordinals, $\alpha=\{\xi:\xi<\alpha\}$, and cardinals are
ordinals that are not equinumerous with a smaller ordinal
({prf:ref}`def-cardinality`); the letters $\kappa,\lambda,\mu$ stand for
cardinals. A limit ordinal is an ordinal that is neither $0$ nor a successor. An ordinal
is an ordered set with the order of its elements, and a subset of an ordered set carries
the induced order. The operations $\kappa+\lambda$, $\kappa\cdot\lambda$, and
$\kappa^{\lambda}$ are those of cardinals ({prf:ref}`def-cardinal-operations`),
except in {prf:ref}`prop-cofinality-ordinals`(5). The rules for infinite cardinals
of {prf:ref}`thm-cardinal-absorption` are used throughout; in particular, if $\mu$ is
infinite and $\kappa,\lambda<\mu$, then $\kappa\cdot\lambda<\mu$.

(sec-cofinality-orders)=
## Cofinality of ordered sets and ordinals

:::{prf:definition} Cofinal subset, cofinality
:label: def-cofinality

Let $P$ be a preordered set. A subset $A\subseteq P$ is *cofinal* in $P$ if for
every $x\in P$ there is $a\in A$ with $x\leq a$. The *cofinality*
$\operatorname{cf}(P)$ of $P$ is the least cardinality of a cofinal subset of $P$. The
cofinality of an ordinal $\alpha$, and in particular of a cardinal, is that of the
ordered set $\alpha$. So $\operatorname{cf}(0)=0$, and
$\operatorname{cf}(\alpha+1)=1$, since $\{\alpha\}$ is cofinal in $\alpha+1$; a subset of
a limit ordinal $\alpha$ is cofinal in $\alpha$ if and only if its supremum is $\alpha$,
and it is then also called *unbounded* in $\alpha$. The
cofinality of a limit ordinal
$\alpha$ is often defined as the least limit ordinal that is the length
of an increasing sequence with supremum $\alpha$; this is the same cardinal, see also
{prf:ref}`prop-cofinality-orders`(5).
:::

:::{prf:proposition}
:label: prop-cofinality-orders

Let $P$ and $Q$ be preordered sets and let $K$, $L$, and $W$ be linearly ordered sets.

1. $\operatorname{cf}(P)\leq|P|$; $\operatorname{cf}(P)=0$ if and only if
   $P=\emptyset$; and $\operatorname{cf}(P)=1$ if and only if there is $x\in P$ with
   $y\leq x$ for every $y\in P$. If $f\colon P\to Q$ and $g\colon Q\to P$ are functions
   such that $f(x)\leq y$ if and only if $x\leq g(y)$, for all $x\in P$ and $y\in Q$, then
   $\operatorname{cf}(P)\leq\operatorname{cf}(Q)$.
1. If $L$ is nonempty and has no greatest element, then
   $\operatorname{cf}(L)\geq\aleph_0$, and $\operatorname{cf}(L)=\aleph_0$ if $L$ is
   moreover countable. So the cofinality of a linearly ordered set is $0$, $1$, or
   infinite.
1. If $f\colon K\to L$ is strictly increasing and $f(K)$ is cofinal in $L$, then
   $\operatorname{cf}(K)=\operatorname{cf}(L)$. In particular
   $\operatorname{cf}(A)=\operatorname{cf}(L)$ for every cofinal subset $A$ of $L$, and
   isomorphic linearly ordered sets have the same cofinality.
1. Let $(A_i)_{i\in I}$ be a family of subsets of $L$ with
   $|I|<\operatorname{cf}(L)$. If $\bigcup_{i\in I}A_i$ is cofinal in $L$, then $A_i$ is
   cofinal in $L$ for some $i\in I$.
1. If $W$ is well-ordered, every cofinal subset of $W$ contains a cofinal subset of
   $W$ whose order type is $\operatorname{cf}(W)$. Consequently
   $\operatorname{cf}(\operatorname{cf}(W))=\operatorname{cf}(W)$.
:::

:::{prf:proof}
(1) The set $P$ is cofinal in itself. The empty set is cofinal in $P$ if and only if
$P=\emptyset$, and $\{x\}$ is cofinal if and only if $y\leq x$ for every $y\in P$. For the
last assertion let $A$ be cofinal in $Q$. If $x\in P$, there is $a\in A$ with
$f(x)\leq a$, that is, $x\leq g(a)$. So $g(A)$ is cofinal in $P$, and $|g(A)|\leq|A|$.

(2) Let $A\subseteq L$ be finite. If $A=\emptyset$, it is not cofinal. Otherwise it has a
greatest element $a$, there is $b\in L$ with $a<b$, and no element of $A$ is greater than
or equal to $b$. So a cofinal set is infinite. If $L$ is countable, then
$\operatorname{cf}(L)\leq|L|\leq\aleph_0$. A linearly ordered set that has a greatest
element has cofinality $1$ by (1).

(3) If $A$ is cofinal in $K$, then $f(A)$ is cofinal in $L$: for $y\in L$ there are
$x\in K$ with $y\leq f(x)$ and $a\in A$ with $x\leq a$, and then $y\leq f(a)$. Hence
$\operatorname{cf}(L)\leq\operatorname{cf}(K)$. Let $B$ be cofinal in $L$ with
$|B|=\operatorname{cf}(L)$, and choose for every $b\in B$ an element $g(b)\in K$ with
$b\leq f(g(b))$. For $x\in K$ there is $b\in B$ with $f(x)\leq b\leq f(g(b))$, and so
$x\leq g(b)$, as $f$ is strictly increasing and $K$ is linearly ordered. So $g(B)$ is
cofinal in $K$, and $\operatorname{cf}(K)\leq|g(B)|\leq\operatorname{cf}(L)$. The other
assertions are the cases of an inclusion and of an isomorphism.

(4) Suppose that no $A_i$ is cofinal. For every $i\in I$ choose $x_i\in L$ with $a<x_i$
for all $a\in A_i$. The set $\{x_i:i\in I\}$ has cardinality less than
$\operatorname{cf}(L)$, so it is not cofinal, and there is $y\in L$ with $x_i<y$ for every
$i\in I$. As the union is cofinal, there are $i\in I$ and $a\in A_i$ with $y\leq a$. Then
$x_i<y\leq a<x_i$, a contradiction.

(5) Let $A$ be a cofinal subset of $W$ and put $\kappa=\operatorname{cf}(W)$. By (3),
$\operatorname{cf}(A)=\kappa$, so there is a subset $C$ of $A$ with $|C|=\kappa$ that is
cofinal in $A$, and hence in $W$. Let $\xi\mapsto c_\xi$ be a bijection of $\kappa$ onto
$C$, and put
$$
B=\{c_\xi:\xi<\kappa\text{ and }c_\eta<c_\xi\text{ for every }\eta<\xi\}.
$$
The set $B$ is cofinal in $W$: for $x\in W$ let $\xi$ be the least ordinal with
$x\leq c_\xi$; for $\eta<\xi$ we have $c_\eta<x\leq c_\xi$, so $c_\xi\in B$. If $c_\xi$
and $c_\zeta$ are elements of $B$ with $c_\xi<c_\zeta$, then $\xi<\zeta$, since
$\zeta<\xi$ would give $c_\zeta<c_\xi$. So $c_\xi\mapsto\xi$ is a strictly increasing
function $B\to\kappa$, and the order type $\beta$ of $B$ is at most $\kappa$
({prf:ref}`prop-order-type-comparison`(3)). As $B$ is cofinal,
$\kappa\leq|B|=|\beta|\leq\beta$. So $\beta=\kappa$. By (3), applied to the isomorphism of
$\kappa$ onto $B$, $\operatorname{cf}(\kappa)=\operatorname{cf}(W)=\kappa$.
:::

:::{prf:proposition}
:label: prop-cofinality-ordinals

Let $\alpha$ and $\beta$ be ordinals.

1. $\operatorname{cf}(\alpha)\leq|\alpha|\leq\alpha$ and
   $\operatorname{cf}(\operatorname{cf}(\alpha))=\operatorname{cf}(\alpha)$. The
   cofinality of $\alpha$ is $0$ if $\alpha=0$, it is $1$ if $\alpha$ is a successor
   ordinal, and it is infinite if $\alpha$ is a limit ordinal. If $\alpha$ is a countable
   limit ordinal, then $\operatorname{cf}(\alpha)=\aleph_0$; in particular
   $\operatorname{cf}(\omega)=\omega$.
1. Let $X$ be a set of ordinals less than $\alpha$ with
   $|X|<\operatorname{cf}(\alpha)$. Then $\sup X\leq\sup\{\xi+1:\xi\in X\}<\alpha$. In
   particular, if $X$ is a set of cardinals less than a cardinal $\kappa$ and
   $|X|<\operatorname{cf}(\kappa)$, then $\sup X$ is a cardinal less than $\kappa$.
   Conversely, $\operatorname{cf}(\sup\{\xi+1:\xi\in X\})\leq|X|$ for every set
   $X$ of ordinals.
1. Let $(\alpha_\xi)_{\xi<\beta}$ be a strictly increasing family of ordinals. Then
   $\operatorname{cf}(\sup_{\xi<\beta}(\alpha_\xi+1))=\operatorname{cf}(\beta)$, and if
   $\beta$ is a limit ordinal, also
   $\operatorname{cf}(\sup_{\xi<\beta}\alpha_\xi)=\operatorname{cf}(\beta)$.
1. If $F$ is a normal function of ordinals, then
   $\operatorname{cf}(\alpha)\leq\operatorname{cf}(F(\alpha))$, with equality if $\alpha$
   is a limit ordinal. In particular
   $\operatorname{cf}(\omega_\alpha)=\operatorname{cf}(\alpha)$ for every limit ordinal
   $\alpha$.
1. For the sum and the product of ordinals,
   $\operatorname{cf}(\alpha+\beta)=\operatorname{cf}(\beta)$ if $\beta\neq0$, and
   $\operatorname{cf}(\alpha\cdot\beta)=\operatorname{cf}(\beta)$ if $\alpha\neq0$ and
   $\beta$ is $0$ or a limit ordinal.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-cofinality-orders`(1), (2), and (5) for the ordered set
$\alpha$, which has a greatest element if and only if $\alpha$ is a successor ordinal.

(2) As $|X|<\operatorname{cf}(\alpha)$, the set $X$ is not cofinal in $\alpha$, so there
is $\gamma<\alpha$ with $\xi<\gamma$ for every $\xi\in X$. Then $\xi+1\leq\gamma$ for
$\xi\in X$, and both suprema are at most $\gamma$. A supremum of a set of cardinals is a
cardinal ({prf:ref}`thm-cardinal-comparability`(3)). For the last assertion put
$\sigma=\sup\{\xi+1:\xi\in X\}$. Every $\xi\in X$ is less than $\sigma$, and if
$\eta<\sigma$, then $\eta<\xi+1$ for some $\xi\in X$, that is, $\eta\leq\xi$. So $X$ is
cofinal in $\sigma$.

(3) Put $\sigma=\sup_{\xi<\beta}(\alpha_\xi+1)$. As in (2), the set of the ordinals
$\alpha_\xi$ is cofinal in $\sigma$. So $\xi\mapsto\alpha_\xi$ is a strictly increasing
function $\beta\to\sigma$ with cofinal image, and
{prf:ref}`prop-cofinality-orders`(3) applies. If $\beta$ is a limit ordinal, then
$\alpha_\xi+1\leq\alpha_{\xi+1}$ for $\xi<\beta$, so
$\sup_{\xi<\beta}\alpha_\xi=\sigma$.

(4) If $\alpha$ is a limit ordinal, then $F(\alpha)=\sup_{\xi<\alpha}F(\xi)$, and (3)
gives the equality. If $\alpha=0$, the inequality holds. If $\alpha=\gamma+1$, then
$F(\alpha)>F(\gamma)\geq0$, so $\operatorname{cf}(F(\alpha))\geq1=
\operatorname{cf}(\alpha)$. The function $\alpha\mapsto\omega_\alpha$ is normal by
{prf:ref}`prop-aleph-numbers`(1).

(5) Let $\beta\neq0$. The function $\xi\mapsto\alpha+\xi$ from $\beta$ to $\alpha+\beta$
is strictly increasing, and its image is cofinal: an ordinal $\eta<\alpha+\beta$ is either
less than $\alpha=\alpha+0$, or equal to $\alpha+\xi$ for some $\xi$, and then $\xi<\beta$
({prf:ref}`thm-ordinal-division`(1) and
{prf:ref}`prop-ordinal-arithmetic-laws`(2)). So
$\operatorname{cf}(\alpha+\beta)=\operatorname{cf}(\beta)$ by
{prf:ref}`prop-cofinality-orders`(3). If $\alpha\neq0$, then
$\xi\mapsto\alpha\cdot\xi$ is a normal function
({prf:ref}`prop-normal-function-basic`(7)), and (4) applies if $\beta$ is a limit
ordinal; and $\alpha\cdot0=0$.
:::

(sec-regular-cardinals)=
## Regular, singular, and inaccessible cardinals

:::{prf:definition} Regular, singular, and inaccessible cardinals
:label: def-regular-cardinal

An infinite cardinal $\kappa$ is *regular* if $\operatorname{cf}(\kappa)=\kappa$, and
*singular* if $\operatorname{cf}(\kappa)<\kappa$. A cardinal is
*inaccessible* if it is uncountable, regular, and a strong limit cardinal.
:::

:::{prf:theorem}
:label: thm-successor-cardinal-regular

1. For every infinite cardinal $\kappa$ the cardinal $\kappa^{+}$ is regular. So
   $\aleph_{\alpha+1}$ is regular for every ordinal $\alpha$.
1. For every set $A$ of cardinals there is a regular cardinal $\kappa$ with
   $\lambda<\kappa$ for every $\lambda\in A$. In particular for every cardinal $\lambda$
   there is an ordinal with cofinality greater than $\lambda$.
:::

:::{prf:proof}
(1) Let $X\subseteq\kappa^{+}$ with $|X|\leq\kappa$. Every $\xi\in X$ is less than
$\kappa^{+}$, so $|\xi|\leq\kappa$. The ordinal $\sigma=\sup X$ is the union of the
ordinals $\xi\in X$, so $|\sigma|\leq\kappa$ by
{prf:ref}`thm-cardinal-absorption`(3), and $\sigma<\kappa^{+}$. As $\kappa^{+}$ is a
limit ordinal ({prf:ref}`prop-finite-cardinals`(6)), $\sigma+1<\kappa^{+}$, and
every $\xi\in X$ is less than $\sigma+1$. So $X$ is not cofinal in $\kappa^{+}$. Hence
$\operatorname{cf}(\kappa^{+})>\kappa$, that is,
$\operatorname{cf}(\kappa^{+})=\kappa^{+}$.

(2) By {prf:ref}`cor-cardinals-unbounded` there is a cardinal $\mu$ greater than
every member of $A$. The cardinal $\kappa=\max(\mu,\aleph_0)^{+}$ is regular by (1) and
greater than every member of $A$.
:::

:::{prf:proposition}
:label: prop-regular-singular-cardinals

1. $\aleph_0$ is regular, and $\operatorname{cf}(\alpha)$ is a regular cardinal for
   every limit ordinal $\alpha$.
1. Let $\kappa$ be a regular cardinal and $I$ a set with $|I|<\kappa$. If
   $(\kappa_i)_{i\in I}$ is a family of cardinals less than $\kappa$, then
   $\sum_{i\in I}\kappa_i<\kappa$. If $(X_i)_{i\in I}$ is a family of sets, then
   $\bigl|\bigcup_{i\in I}X_i\bigr|<\kappa$ if and only if $|X_i|<\kappa$ for every
   $i\in I$.
1. Every singular cardinal is a limit cardinal. For an ordinal $\alpha$,
   $\aleph_\alpha$ is singular if and only if $\alpha$ is a limit ordinal and
   $\operatorname{cf}(\alpha)<\aleph_\alpha$.
1. $\aleph_\omega$ is the least singular cardinal.
:::

:::{prf:proof}
(1) This follows from {prf:ref}`prop-cofinality-ordinals`(1).

(2) Let $\sigma=\sup_{i\in I}\kappa_i$. As $|I|<\kappa=\operatorname{cf}(\kappa)$,
$\sigma$ is a cardinal less than $\kappa$ ({prf:ref}`prop-cofinality-ordinals`(2)).
So $\sum_{i\in I}\kappa_i\leq|I|\cdot\sigma<\kappa$ by
{prf:ref}`prop-cardinal-operations-laws`(5) and
{prf:ref}`thm-cardinal-absorption`(2). If $|X_i|<\kappa$ for every $i\in I$, then
$|\bigcup_{i\in I}X_i|\leq\sum_{i\in I}|X_i|<\kappa$. Conversely, each $X_i$ is contained
in the union.

(3) If an infinite cardinal $\kappa$ is not a limit cardinal, then $\kappa=\lambda^{+}$ for
a cardinal $\lambda$, which is infinite, since $n^{+}=n+1$ for $n\in\mathbb{N}$. So
$\kappa$ is regular by {prf:ref}`thm-successor-cardinal-regular`. By the same theorem
and (1), $\aleph_\alpha$ is regular if $\alpha$ is $0$ or a successor ordinal; if $\alpha$
is a limit ordinal, then
$\operatorname{cf}(\aleph_\alpha)=\operatorname{cf}(\omega_\alpha)=
\operatorname{cf}(\alpha)$ by {prf:ref}`prop-cofinality-ordinals`(4).

(4) By (3), $\aleph_n$ is regular for every $n\in\mathbb{N}$, and $\aleph_\omega$ is
singular, as $\operatorname{cf}(\omega)=\aleph_0<\aleph_\omega$. Every infinite cardinal is
$\aleph_\alpha$ for some $\alpha$ ({prf:ref}`prop-aleph-numbers`(2)).
:::

:::{prf:proposition}
:label: prop-small-unions

Let $\kappa$ be an infinite cardinal. The cofinality of $\kappa$ is the least cardinal
$\lambda$ such that $\kappa$ is the union of $\lambda$ sets of cardinality less than
$\kappa$. So $\kappa$ is singular if and only if it is the union of fewer than $\kappa$
sets of cardinality less than $\kappa$.
:::

:::{prf:proof}
Let $A$ be cofinal in $\kappa$ with $|A|=\operatorname{cf}(\kappa)$. For $\xi<\kappa$ we
have $\xi+1<\kappa$, so there is $\alpha\in A$ with $\xi+1\leq\alpha$, that is,
$\xi\in\alpha$. So $\kappa=\bigcup_{\alpha\in A}\alpha$, and $|\alpha|<\kappa$ for
$\alpha\in A$. Conversely, let $\kappa=\bigcup_{i\in I}X_i$ with $|X_i|<\kappa$ for every
$i\in I$, and suppose that $|I|<\operatorname{cf}(\kappa)$. By
{prf:ref}`prop-cofinality-ordinals`(2) the cardinal $\mu=\sup_{i\in I}|X_i|$ is less
than $\kappa$, and $|I|<\operatorname{cf}(\kappa)\leq\kappa$. So
$\kappa\leq|I|\cdot\mu<\kappa$, a contradiction.
:::

:::{prf:proposition}
:label: prop-inaccessible-cardinals

Let $\kappa$ be an inaccessible cardinal.

1. $\kappa$ is a regular limit cardinal.
1. $\beth_\alpha<\kappa$ for every ordinal $\alpha<\kappa$, and
   $\aleph_\kappa=\beth_\kappa=\kappa$.
:::

:::{prf:proof}
(1) A strong limit cardinal is a limit cardinal by {prf:ref}`prop-limit-cardinals`(1).

(2) We prove by induction on $\alpha$ that $\beth_\alpha<\kappa$ for $\alpha<\kappa$. This
holds for $\beth_0=\aleph_0$, as $\kappa$ is uncountable. If $\beth_\alpha<\kappa$, then
$\beth_{\alpha+1}=2^{\beth_\alpha}<\kappa$, as $\kappa$ is a strong limit cardinal. Let
$\alpha<\kappa$ be a limit ordinal with $\beth_\beta<\kappa$ for every $\beta<\alpha$. The
set $\{\beth_\beta:\beta<\alpha\}$ has cardinality at most
$|\alpha|<\kappa=\operatorname{cf}(\kappa)$, so its supremum $\beth_\alpha$ is less than
$\kappa$ by {prf:ref}`prop-cofinality-ordinals`(2).

The cardinal $\kappa$ is a limit ordinal, so
$\beth_\kappa=\sup_{\alpha<\kappa}\beth_\alpha\leq\kappa$. On the other hand
$\kappa\leq\aleph_\kappa\leq\beth_\kappa$ by {prf:ref}`prop-aleph-numbers`(3) and
{prf:ref}`prop-beth-numbers`(2).
:::

:::{prf:remark}
:label: rem-inaccessible-existence

The cardinal $\aleph_0$ is a regular strong limit cardinal, which is why inaccessible
cardinals are required to be uncountable. The regular uncountable limit cardinals are
called weakly inaccessible. If ZFC is consistent, the existence of weakly inaccessible
cardinals cannot be proved from its axioms, and so neither can the existence
of inaccessible ones.
:::

(sec-cofinality-consequences)=
## Consequences for powers and functions

:::{prf:theorem}
:label: thm-koenig-cofinality

Let $\kappa$ be an infinite cardinal.

1. $\kappa<\kappa^{\operatorname{cf}(\kappa)}$.
1. $\kappa<\operatorname{cf}(\lambda^{\kappa})$ for every cardinal $\lambda\geq2$. In
   particular $\operatorname{cf}(2^{\kappa})>\kappa$, and the cardinality $2^{\aleph_0}$ of
   the set of real numbers has uncountable cofinality.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-small-unions`, $\kappa=\bigcup_{i\in I}X_i$ for a family of
sets with $|I|=\operatorname{cf}(\kappa)$ and $|X_i|<\kappa$ for every $i\in I$. By
{prf:ref}`thm-koenig-sum-product`,
$$
\kappa\leq\sum_{i\in I}|X_i|<\prod_{i\in I}\kappa=\kappa^{|I|}.
$$

(2) Put $\mu=\lambda^{\kappa}$. Then $\mu\geq2^{\kappa}>\kappa$, so $\mu$ is infinite. If
$\operatorname{cf}(\mu)\leq\kappa$ held, (1) would give
$$
\mu<\mu^{\operatorname{cf}(\mu)}\leq\mu^{\kappa}=\lambda^{\kappa\cdot\kappa}=
\lambda^{\kappa}=\mu,
$$
a contradiction. The last assertion is the case $\kappa=\aleph_0$, $\lambda=2$, with
{prf:ref}`thm-continuum-cardinality`(1).
:::

:::{prf:proposition}
:label: prop-strong-limit-small-subsets

Let $\kappa$ be a strong limit cardinal.

1. The set of the subsets of $\kappa$ that are contained in some $\alpha<\kappa$ has
   cardinality $\kappa$.
1. If $X$ is a set with $|X|=\kappa$, the set of the subsets $A\subseteq X$ with
   $|A|<\operatorname{cf}(\kappa)$ has cardinality $\kappa$.
:::

:::{prf:proof}
The cardinal $\kappa$ is infinite ({prf:ref}`prop-limit-cardinals`), so it is a
limit ordinal and $\operatorname{cf}(\kappa)$ is infinite.

(1) The set in question is $\bigcup_{\alpha<\kappa}\mathcal{P}(\alpha)$, and
$|\mathcal{P}(\alpha)|=2^{|\alpha|}<\kappa$ for $\alpha<\kappa$. So its cardinality is at
most $\kappa$ by {prf:ref}`thm-cardinal-absorption`(3). It contains the sets $\{\xi\}$
for $\xi<\kappa$, since $\{\xi\}\subseteq\xi+1<\kappa$.

(2) We may suppose that $X=\kappa$. A set $A\subseteq\kappa$ with
$|A|<\operatorname{cf}(\kappa)$ is contained in an ordinal $\alpha<\kappa$, namely in
$\sup\{\xi+1:\xi\in A\}$ ({prf:ref}`prop-cofinality-ordinals`(2)). So there are at
most $\kappa$ such sets by (1), and the sets with one element are among them.
:::

:::{prf:theorem} Infinite pigeonhole principle
:label: thm-infinite-pigeonhole

Let $X$ be an infinite set, $Y$ a set, and $f\colon X\to Y$ a function.

1. If $|Y|<\operatorname{cf}(|X|)$, there is $y\in Y$ with $|f^{-1}(\{y\})|=|X|$. More
   generally, if $\theta\leq|X|$ is an infinite cardinal and
   $|Y|<\operatorname{cf}(\theta)$, there is $y\in Y$ with $|f^{-1}(\{y\})|\geq\theta$.
1. If $|Y|<|X|$, there is $y\in Y$ with $|f^{-1}(\{y\})|>|Y|$, and there is $y\in Y$
   such that $f^{-1}(\{y\})$ is infinite. If moreover $X$ is uncountable, there is $y\in Y$
   such that $f^{-1}(\{y\})$ is uncountable.
1. If $X$ is the union of a set $D$ of finite sets, then $|X|\leq|D|$.
:::

:::{prf:proof}
(1) Let $Z\subseteq X$ with $|Z|=\theta$ and put $\mu_y=|Z\cap f^{-1}(\{y\})|$ for
$y\in Y$. If $\mu_y<\theta$ for every $y\in Y$, then
$\mu=\sup_{y\in Y}\mu_y<\theta$ by {prf:ref}`prop-cofinality-ordinals`(2), as
$|Y|<\operatorname{cf}(\theta)$. Since $Z$ is the union of the sets $Z\cap f^{-1}(\{y\})$
and $|Y|<\operatorname{cf}(\theta)\leq\theta$, we get
$\theta\leq|Y|\cdot\mu<\theta$, which is absurd. So $\mu_y=\theta$ for some $y$, and
$|f^{-1}(\{y\})|\geq\theta$. The first assertion is the case $\theta=|X|$.

(2) If $|f^{-1}(\{y\})|\leq|Y|$ held for every $y\in Y$, then $|X|\leq|Y|\cdot|Y|$ by
{prf:ref}`prop-cardinality-set-operations`(5). But $|Y|\cdot|Y|$ is finite if $Y$ is
finite, and equal to $|Y|<|X|$ if $Y$ is infinite. So $|f^{-1}(\{y\})|>|Y|$ for some $y$,
and this fibre is infinite if $Y$ is infinite, and uncountable if $Y$ is uncountable. If
$Y$ is finite, then $|Y|<\aleph_0=\operatorname{cf}(\aleph_0)$, and (1) with
$\theta=\aleph_0$ gives an infinite fibre. If $X$ is uncountable and $Y$ is countable, then
$|Y|<\aleph_1=\operatorname{cf}(\aleph_1)$ by
{prf:ref}`thm-successor-cardinal-regular`, and (1) with $\theta=\aleph_1$ gives an
uncountable fibre.

(3) Suppose that $|D|<|X|$ and choose for every $x\in X$ a set $g(x)\in D$ with
$x\in g(x)$. By (2) applied to $g\colon X\to D$ there is $E\in D$ such that $g^{-1}(\{E\})$
is infinite. But $g^{-1}(\{E\})\subseteq E$ is finite.
:::

:::{prf:proposition}
:label: prop-eventually-constant

Let $P$ be a partially ordered set.

1. Let $L$ be a linearly ordered set with $|P|<\operatorname{cf}(L)$, and let
   $f\colon L\to P$ be a function such that $x\leq y$ implies $f(x)\leq f(y)$ for all
   $x,y\in L$, or such that $x\leq y$ implies $f(y)\leq f(x)$ for all $x,y\in L$. There is
   $a\in L$ with $f(x)=f(a)$ for every $x\geq a$.
1. Let $F$ be a class function that sends every ordinal, or every cardinal, to an
   element of $P$, and such that $x\leq y$ implies $F(x)\leq F(y)$ for all $x$ and $y$, or
   such that $x\leq y$ implies $F(y)\leq F(x)$ for all $x$ and $y$. There is $a$ with
   $F(x)=F(a)$ for every $x\geq a$.
:::

:::{prf:proof}
Replacing the order of $P$ by the opposite one, we may suppose that the functions preserve
the order.

(1) The set $L$ is the union of the sets $f^{-1}(\{p\})$ with $p\in P$. By
{prf:ref}`prop-cofinality-orders`(4) there is $p\in P$ such that $f^{-1}(\{p\})$ is
cofinal in $L$. Since $\operatorname{cf}(L)>|P|\geq0$, $L$ is not empty, so there is
$a\in L$ with $f(a)=p$. For $x\geq a$ there is $b\geq x$ with $f(b)=p$, and
$p=f(a)\leq f(x)\leq f(b)=p$. So $f(x)=p$.

(2) For every $p\in P$ such that the class $F^{-1}(\{p\})$ has an upper bound let $u_p$ be
its least upper bound. The ordinals (the cardinals) $u_p$ form a set, so there is an ordinal
(a cardinal) $y$ that is greater than all of them, by
{prf:ref}`prop-supremum-ordinals`(2) and {prf:ref}`cor-cardinals-unbounded`. Put
$p=F(y)$. If $F^{-1}(\{p\})$ had an upper bound, $y\leq u_p<y$ would follow. So there is for
every $x\geq y$ some $b\geq x$ with $F(b)=p$, and $F(x)=p$ as in (1). Take $a=y$.
:::

:::{prf:proposition}
:label: prop-iteration-below-cofinality

Let $\delta$ be an ordinal with $\operatorname{cf}(\delta)>\omega$ and let
$(f_i)_{i\in I}$ be a family of functions from $\delta$ to $\delta$ with
$|I|<\operatorname{cf}(\delta)$. For every $\alpha<\delta$ the supremum of the ordinals
$f_{i_1}(f_{i_2}(\cdots f_{i_n}(\alpha)\cdots))$, for $n\in\mathbb{N}$ and
$i_1,\dots,i_n\in I$, is less than $\delta$. This holds in particular if $\delta$ is a
regular uncountable cardinal and $|I|<\delta$.
:::

:::{prf:proof}
The ordinals in question are less than $\delta$ and are indexed by the finite sequences of
elements of $I$. There is one finite sequence if $I=\emptyset$, and otherwise there are
$\max(|I|,\aleph_0)<\operatorname{cf}(\delta)$ of them by
{prf:ref}`thm-finite-sequences-cardinality`(1). So
{prf:ref}`prop-cofinality-ordinals`(2) applies.
:::

(sec-club-sets)=
## Club sets

:::{prf:definition} Club sets, stationary sets
:label: def-club-stationary

Let $\delta$ be an ordinal. A subset $C\subseteq\delta$ is *closed* in $\delta$ if
$\sup A\in C$ for every nonempty $A\subseteq C$ with $\sup A<\delta$. A *club* in
$\delta$, or *closed unbounded* set, is a subset of $\delta$ that is closed and
cofinal in $\delta$. A subset $S\subseteq\delta$ is *stationary* in $\delta$ if
$S\cap C\neq\emptyset$ for every club $C$ in $\delta$.
:::

These notions are mostly used for a regular uncountable cardinal $\delta$, but they make sense
and keep their first properties for limit ordinals of uncountable cofinality. If $\delta$ is a
limit ordinal of cofinality $\omega$, there are disjoint clubs in $\delta$: a strictly
increasing sequence with supremum $\delta$ gives two of them, its terms with even index and
those with odd index. Compare {prf:ref}`thm-club-intersection`.

:::{prf:proposition}
:label: prop-club-basics

Let $\delta$ be an ordinal, $C$ and $D$ clubs in $\delta$, and $\gamma<\delta$.

1. $\delta$ is a club in $\delta$, and so is $C\cup D$.
1. $\{\xi\in C:\xi\geq\gamma\}$ is a club in $\delta$, and if $\delta$ is a limit
   ordinal, so is $\{\xi\in C:\xi>\gamma\}$.
1. Let $\delta$ be a limit ordinal and suppose that $C$ has an element at most
   $\gamma$. There are $\beta,\beta'\in C$ with $\beta\leq\gamma<\beta'$ and no element of
   $C$ strictly between $\beta$ and $\beta'$.
:::

:::{prf:proof}
(1) The set $C\cup D$ is cofinal in $\delta$. Let $A\subseteq C\cup D$ be nonempty with
$\sigma=\sup A<\delta$. If $A\cap C$ is cofinal in $A$, then $\sup(A\cap C)=\sigma$ and
$\sigma\in C$. Otherwise there is $a\in A$ such that all elements of $A\cap C$ are less than
$a$. Then the elements of $A$ that are at least $a$ belong to $D$, so $A\cap D$ is cofinal
in $A$ and $\sigma\in D$. The case of $\delta$ is immediate.

(2) Both sets are closed, since $C$ is closed and the supremum of a nonempty set of
ordinals at least $\gamma$, or greater than $\gamma$, has the same property.
For $\xi<\delta$ there is an
element of $C$ that is at least $\max(\xi,\gamma)$, and one that is at least
$\max(\xi,\gamma+1)$ if $\delta$ is a limit ordinal. So both sets are cofinal.

(3) Let $\beta$ be the supremum of the nonempty set $\{\xi\in C:\xi\leq\gamma\}$. Then
$\beta\leq\gamma<\delta$, so $\beta\in C$. As $\gamma+1<\delta$, there are elements of $C$
greater than $\gamma$; let $\beta'$ be the least of them.
:::

:::{prf:proposition}
:label: prop-club-enumeration

Let $\kappa$ be a regular cardinal.

1. Every cofinal subset $A$ of $\kappa$ has order type $\kappa$, so there is exactly one
   strictly increasing function $e_A\colon\kappa\to\kappa$ with image $A$. If
   $A\subseteq B\subseteq\kappa$, then $e_B(\xi)\leq e_A(\xi)$ for every $\xi<\kappa$.
1. A cofinal subset $A$ of $\kappa$ is a club in $\kappa$ if and only if $e_A$ is normal,
   that is, $e_A(\lambda)=\sup_{\xi<\lambda}e_A(\xi)$ for every limit ordinal
   $\lambda<\kappa$.
1. A strictly increasing function $f\colon\kappa\to\kappa$ is normal if and only if its
   image is a club in $\kappa$. So $A\mapsto e_A$ is a bijection between the clubs in
   $\kappa$ and the normal functions $\kappa\to\kappa$.

For the class of all ordinals in place of $\kappa$, compare
{prf:ref}`prop-enumerating-function`.
:::

:::{prf:proof}
(1) The order type $\theta$ of $A$ is at most $\kappa$
({prf:ref}`prop-order-type-comparison`(3)), and
$\theta\geq|\theta|=|A|\geq\operatorname{cf}(\kappa)=\kappa$. So $\theta=\kappa$, and there
is exactly one isomorphism of $\kappa$ onto $A$ ({prf:ref}`thm-order-type`). Let
$A\subseteq B$ and suppose that there is a least $\xi$ with $e_A(\xi)<e_B(\xi)$. As
$e_A(\xi)\in B$, $e_A(\xi)=e_B(\eta)$ for some $\eta$, and $\eta<\xi$. Then
$e_B(\eta)\leq e_A(\eta)<e_A(\xi)=e_B(\eta)$, a contradiction.

(2) Put $e=e_A$. Let $A$ be closed and $\lambda<\kappa$ a limit ordinal. Put
$\sigma=\sup_{\xi<\lambda}e(\xi)$. Then $\sigma\leq e(\lambda)<\kappa$, so $\sigma\in A$ and
$\sigma=e(\eta)$ for some $\eta\leq\lambda$. For $\xi<\lambda$,
$e(\xi)<e(\xi+1)\leq\sigma=e(\eta)$, so $\xi<\eta$. Hence $\eta=\lambda$ and
$e(\lambda)=\sigma$.

Conversely, let $e$ be normal and let $B\subseteq A$ be nonempty with
$\sigma=\sup B<\kappa$. If $\sigma\in B$, then $\sigma\in A$. Otherwise $B$ has no greatest
element and all its elements are less than $\sigma$. As $A$ is cofinal in $\kappa$, there is
a least $\lambda$ with $\sigma\leq e(\lambda)$. Every element of $B$ is $e(\xi)$ with
$\xi<\lambda$, so $\lambda\neq0$. If $\lambda$ were $\mu+1$, the elements of $B$ would be at
most $e(\mu)$, and $\sigma\leq e(\mu)$, against the choice of $\lambda$. So $\lambda$ is a
limit ordinal, and $e(\xi)<\sigma$ for $\xi<\lambda$. Hence
$e(\lambda)=\sup_{\xi<\lambda}e(\xi)\leq\sigma$, and $\sigma=e(\lambda)\in A$.

(3) The image $A$ of $f$ is equinumerous with $\kappa$, so it is not contained in an ordinal
$\alpha<\kappa$, that is, it is cofinal in $\kappa$; and $e_A=f$ by the uniqueness in (1). So
(2) applies.
:::

:::{prf:theorem} Intersections of clubs
:label: thm-club-intersection

1. Let $\delta$ be an ordinal with $\operatorname{cf}(\delta)>\omega$ and
   $(C_i)_{i\in I}$ a family of clubs in $\delta$ with $|I|<\operatorname{cf}(\delta)$. The
   set $\{\xi<\delta:\xi\in C_i\text{ for every }i\in I\}$ is a club in $\delta$. In
   particular the intersection of two clubs, and that of a sequence of clubs, is a club.
1. Let $\kappa$ be a regular uncountable cardinal and $(C_\alpha)_{\alpha<\kappa}$ a
   family of clubs in $\kappa$. The *diagonal intersection*
   $\{\xi<\kappa:\xi\in C_\alpha\text{ for every }\alpha<\xi\}$ is a club in $\kappa$.

:::

:::{prf:proof}
(1) Let $C$ be the set in question. If $A\subseteq C$ is nonempty and $\sup A<\delta$, then
$\sup A\in C_i$ for every $i\in I$, so $\sup A\in C$. Let $\gamma<\delta$. We find an element
of $C$ greater than $\gamma$. If $I=\emptyset$, then $C=\delta$ and $\gamma+1\in C$, since
$\delta$ is a limit ordinal. Let $I\neq\emptyset$. For $i\in I$ and $\xi<\delta$ let
$c_i(\xi)$ be the least element of $C_i$ greater than $\xi$, and let
$g(\xi)=\sup_{i\in I}c_i(\xi)$. Then $\xi<g(\xi)$, and $g(\xi)<\delta$ by
{prf:ref}`prop-cofinality-ordinals`(2), as $|I|<\operatorname{cf}(\delta)$. Define
$\gamma_0=\gamma$ and $\gamma_{n+1}=g(\gamma_n)$ for $n\in\mathbb{N}$, and
$\sigma=\sup_{n\in\mathbb{N}}\gamma_n$. As $\operatorname{cf}(\delta)>\omega$,
$\sigma<\delta$. For every $i\in I$ and $n\in\mathbb{N}$ we have
$\gamma_n<c_i(\gamma_n)\leq\gamma_{n+1}$, so
$\sigma=\sup_{n\in\mathbb{N}}c_i(\gamma_n)\in C_i$. Hence $\sigma\in C$, and $\sigma>\gamma$.

(2) Let $D$ be the diagonal intersection. Let $A\subseteq D$ be nonempty with
$\sigma=\sup A<\kappa$, and let $\alpha<\sigma$. The set $\{a\in A:\alpha<a\}$ is not empty
and has supremum $\sigma$, and it is contained in $C_\alpha$, by the definition of $D$. So
$\sigma\in C_\alpha$. This holds for every $\alpha<\sigma$, so $\sigma\in D$.

Let $\gamma<\kappa$. Define $\gamma_0=\gamma$ and, for $n\in\mathbb{N}$, let $\gamma_{n+1}$ be
the least element of $\{\xi<\kappa:\xi\in C_\alpha\text{ for every }\alpha<\gamma_n\}$ that is
greater than $\gamma_n$; it exists, since this set is a club by (1), as
$|\gamma_n|<\kappa=\operatorname{cf}(\kappa)$. Put $\sigma=\sup_{n\in\mathbb{N}}\gamma_n$. Then
$\gamma<\sigma<\kappa$. If $\alpha<\sigma$, there is $n$ with $\alpha<\gamma_n$, and
$\gamma_{m+1}\in C_\alpha$ for every $m\geq n$, so $\sigma\in C_\alpha$. Hence $\sigma\in D$.
:::

:::{prf:proposition}
:label: prop-club-fixed-points

Let $\delta$ be an ordinal with $\operatorname{cf}(\delta)>\omega$ and let
$f\colon\delta\to\delta$ be a normal function. The set $\{\xi<\delta:f(\xi)=\xi\}$ is a club in
$\delta$. For normal functions on the class of all ordinals compare
{prf:ref}`thm-normal-function-fixed-points`.
:::

:::{prf:proof}
Let $X$ be a nonempty set of ordinals less than $\delta$ without greatest element and with
$\sigma=\sup X<\delta$. Then $\sigma$ is a limit ordinal and $X$ is cofinal in it, so
$f(\sigma)=\sup_{\xi<\sigma}f(\xi)=\sup_{\xi\in X}f(\xi)$.

Let $A$ be a nonempty set of fixed points of $f$ with $\sigma=\sup A<\delta$. If $A$ has a
greatest element, it is $\sigma$. Otherwise $f(\sigma)=\sup_{\xi\in A}f(\xi)=\sup A=\sigma$.
So the set of the fixed points is closed. Let $\gamma<\delta$ and define $\gamma_0=\gamma$ and
$\gamma_{n+1}=f(\gamma_n)$. As $f$ is strictly increasing, $\xi\leq f(\xi)$ for every
$\xi<\delta$ ({prf:ref}`prop-well-order-rigidity`(1)), so
$\gamma_0\leq\gamma_1\leq\cdots$. If $\gamma_{n+1}=\gamma_n$ for some $n$, then $\gamma_n$ is a
fixed point at least $\gamma$. Otherwise $\sigma=\sup_{n\in\mathbb{N}}\gamma_n$ is less than
$\delta$, as $\operatorname{cf}(\delta)>\omega$, and
$f(\sigma)=\sup_{n\in\mathbb{N}}f(\gamma_n)=\sup_{n\in\mathbb{N}}\gamma_{n+1}=\sigma$.
:::

(sec-stationary-sets)=
## Stationary sets and Fodor's theorem

:::{prf:proposition}
:label: prop-stationary-basics

Let $\delta$ be an ordinal and $S,T\subseteq\delta$.

1. $S$ is not stationary in $\delta$ if and only if there is a club in $\delta$ that is
   disjoint from $S$. If $S\subseteq T$ and $S$ is stationary in $\delta$, so is $T$.
1. A stationary subset of $\delta$ is cofinal in $\delta$. If $\delta\setminus S$ is not
   cofinal in $\delta$, then $S$ is stationary in $\delta$.
1. If $\operatorname{cf}(\delta)>\omega$, every club in $\delta$ is stationary in
   $\delta$, and $S\cap C$ is stationary in $\delta$ if $S$ is and $C$ is a club in $\delta$.
1. Let $\operatorname{cf}(\delta)>\omega$ and let $(S_i)_{i\in I}$ be a family of subsets
   of $\delta$ with $|I|<\operatorname{cf}(\delta)$. The union $\bigcup_{i\in I}S_i$ is
   stationary in $\delta$ if and only if $S_i$ is stationary in $\delta$ for some $i\in I$.
:::

:::{prf:proof}
(1) This is the definition.

(2) If $S$ is not cofinal in $\delta$, there is $\gamma<\delta$ such that all elements of $S$
are less than $\gamma$, and $\{\xi<\delta:\xi\geq\gamma\}$ is a club disjoint from $S$ by
{prf:ref}`prop-club-basics`. If $S$ is not stationary, then $\delta\setminus S$
contains a club, and so it is cofinal.

(3) Let $C$ and $D$ be clubs in $\delta$. By {prf:ref}`thm-club-intersection`(1),
$C\cap D$ is a club in $\delta$. It is not empty, as $\delta\neq0$; so $C$ is stationary. If
$S$ is stationary, then $(S\cap C)\cap D=S\cap(C\cap D)\neq\emptyset$.

(4) If $S_i$ is stationary, so is the union, by (1). If no $S_i$ is stationary, choose for
every $i\in I$ a club $C_i$ disjoint from $S_i$. The set
$\{\xi<\delta:\xi\in C_i\text{ for every }i\in I\}$ is a club by
{prf:ref}`thm-club-intersection`(1), and it is disjoint from the union.
:::

:::{prf:example}
:label: ex-stationary-cofinality

Let $\kappa$ be a regular uncountable cardinal and $\lambda<\kappa$ a regular cardinal. The
set $E_\lambda=\{\alpha<\kappa:\operatorname{cf}(\alpha)=\lambda\}$ is stationary in $\kappa$. Indeed, let $C$ be a club in $\kappa$ and $e\colon\kappa\to\kappa$ the
strictly increasing function with image $C$, which is normal by
{prf:ref}`prop-club-enumeration`(2). Then $e(\lambda)=\sup_{\xi<\lambda}e(\xi)$ has
cofinality $\operatorname{cf}(\lambda)=\lambda$ by
{prf:ref}`prop-cofinality-ordinals`(3), so $e(\lambda)\in C\cap E_\lambda$. For
$\kappa=\aleph_2$ the sets $E_{\aleph_0}$ and $E_{\aleph_1}$ are stationary and disjoint, so
neither of them contains a club in $\aleph_2$.
:::

:::{prf:theorem} Fodor's theorem
:label: thm-fodor

Let $\kappa$ be a regular uncountable cardinal, $S$ a stationary subset of $\kappa$, and $f$ a
function that sends every $\alpha\in S$ to an ordinal $f(\alpha)<\alpha$. There is
$\gamma<\kappa$ such that $\{\alpha\in S:f(\alpha)=\gamma\}$ is stationary in $\kappa$.
:::

:::{prf:proof}
Suppose that there is no such $\gamma$. For every $\gamma<\kappa$ choose a club $C_\gamma$ in
$\kappa$ that is disjoint from $\{\alpha\in S:f(\alpha)=\gamma\}$. By
{prf:ref}`thm-club-intersection`(2) the diagonal intersection
$D=\{\xi<\kappa:\xi\in C_\gamma\text{ for every }\gamma<\xi\}$ is a club in $\kappa$, so there
is $\alpha\in S\cap D$. For $\gamma=f(\alpha)$ we have $\gamma<\alpha$, so
$\alpha\in C_\gamma$, and hence $f(\alpha)\neq\gamma$, a contradiction.
:::

The condition $f(\alpha)<\alpha$ is sometimes required only for the elements
$\alpha>0$ of $S$. This is no more general: $S\setminus\{0\}$ is stationary if $S$ is, by
{prf:ref}`prop-club-basics`(2) and {prf:ref}`prop-stationary-basics`(3).

% history

Hessenberg studied the cofinal subsets of a limit ordinal in his book of 1906. He showed that
those of least order type have the type of an initial ordinal (§45, pp. 73–75 of
{cite}`Hessenberg1906`), and that the limit of at most $\aleph_\gamma$ ordinals of cardinality at
most $\aleph_\gamma$ has itself cardinality at most $\aleph_\gamma$, which is the regularity of
$\aleph_{\gamma+1}$ (pp. 71, 82–83, and 108–109 of {cite}`Hessenberg1906`). Hausdorff's systematic theory of
linearly ordered sets of 1908 has the word cofinal and the distinction between regular and singular
initial ordinals and alephs (pp. 440–442 of {cite}`Hausdorff1908`). There Hausdorff proved that a
linearly ordered set without greatest element is cofinal with exactly one regular initial ordinal,
and considered the possibility of a regular limit cardinal greater than $\aleph_0$ (pp. 443–444 of
{cite}`Hausdorff1908`). The word inaccessible was proposed by Kuratowski for the regular limit
cardinals, as Sierpiński and Tarski report (p. 292 of {cite}`SierpinskiTarski1930`). They themselves
{cite:p}`SierpinskiTarski1930` and Zermelo {cite:p}`Zermelo1930` isolated in 1930 the inaccessible
cardinals of {prf:ref}`def-regular-cardinal`, which are also called strongly inaccessible; the
definition of Sierpiński and Tarski includes $\aleph_0$ (p. 292 of {cite}`SierpinskiTarski1930`).
Zermelo linked them with models of the axioms of set theory in which
every set occurs at some layer of a hierarchy. Tarski discussed both notions of inaccessibility in
1938 and proposed an axiom by which there are arbitrarily large inaccessible cardinals
{cite:p}`Tarski1938`. {prf:ref}`rem-inaccessible-existence` has an older origin: in 1924 Kuratowski
outlined a proof that the assumption that all cardinals are accessible does not lead to a
contradiction with the axioms of set theory (p. 146 of {cite}`Kuratowski1924`). Sierpiński reports
this from a book of Kuratowski and Mostowski (p. 408, note 1 of {cite}`Sierpinski1965`).

{prf:ref}`thm-koenig-cofinality` has its origin in the lecture on the continuum problem that
König gave in 1904. It contains the inequality $\kappa<\kappa^{\aleph_0}$ for the cardinals
$\kappa=\aleph_{\mu+\omega}$, and with it the result that the cardinality of the real numbers is
not $\aleph_\omega$ {cite:p}`Konig1905`.

Veblen considered closed sets of ordinals in 1908. He showed that they are the sets of values of the
continuous increasing functions, and treated the fixed points of these functions and the
intersections of decreasing families of closed sets (pp. 281–284 of {cite}`Veblen1908`).

Stationary sets are implicit in Mahlo's work of 1911 on large cardinals {cite:p}`Mahlo1911`.
Alexandroff and Urysohn proved in their memoir on compact spaces, printed in 1929, a theorem on
regressive functions that is a precursor of Fodor's theorem: if $f(\alpha)<\alpha$ for every $\alpha$
with $0<\alpha<\omega_1$, then $f$ is constant on an uncountable set
({cite}`AlexandroffUrysohn1929`; p. 94 of {cite}`Jech2010`).
Neumer generalised it in 1951: if the complement of a cofinal subset $M$ of a regular initial ordinal
$\kappa>\omega$ contains no closed cofinal set, then every regressive function on $M$ is constant on
a subset of $M$ of cardinality $\kappa$ (Satz 2, p. 257 of {cite}`Neumer1951`). Fodor gave another
generalisation in 1955 {cite:p}`Fodor1955`. Bloch defined stationary sets of countable ordinals in 1953, by means of
regressive functions, and characterised them by closed sets (p. 266 of {cite}`Bloch1953`); he noted
that Neumer had already stated a part of his results, for the ordinals less than a regular initial
ordinal (pp. 267–268 of {cite}`Bloch1953`). Fodor worked with the closed cofinal subsets and the
stationary subsets of any limit ordinal (p. 140 of {cite}`Fodor1956`) and proved {prf:ref}`thm-fodor` in 1956 (Satz 2, p. 141 of {cite}`Fodor1956`). For
these credits see p. 105 of {cite}`Jech2003` and p. 139 of {cite}`Fodor1956`. Fodor deduced the
theorem from a result on all limit ordinals of uncountable cofinality: a regressive function on a
stationary set is bounded on a stationary subset (Satz 1, p. 141 of {cite}`Fodor1956`).

The text follows Jech's book {cite:p}`Jech2003`, in particular its chapter on closed unbounded
and stationary sets (Chapter 8 of {cite}`Jech2003`). There the cofinality is defined for limit
ordinals, by means of increasing sequences (p. 31 of {cite}`Jech2003`), and closed unbounded and
stationary sets are defined first for regular uncountable cardinals and then for limit ordinals
of uncountable cofinality (p. 99 of {cite}`Jech2003`).

% formalisation-note

The statements on this page are formalised in Mathlib, in files of the directory
`Mathlib/SetTheory/Cardinal`. These are `Cofinality/Basic.lean` and `Cofinality/Ordinal.lean`
(by Mario Carneiro, Floris van Doorn, and Violeta Hernández Palacios), `Cofinality/Enum.lean`,
`Cofinality/Club.lean`, and `EventuallyConst.lean` (by Violeta Hernández Palacios),
`Regular.lean` (by Mario Carneiro, Floris van Doorn, Violeta Hernández Palacios, and Nir Paz), and
`Pigeonhole.lean` (by Mario Carneiro and Floris van Doorn), and, for a statement on unions,
`HasCardinalLT.lean` (by Joël Riou). The theorems on closed unbounded sets are stated there for
a well-ordered set in place of an ordinal. {prf:ref}`prop-small-unions` and
{prf:ref}`ex-stationary-cofinality` are not in Mathlib. In Mathlib the cardinality of the type
of all ordinals of a universe, as a cardinal of a higher universe, is inaccessible. This is a
theorem of Lean's type theory, not a theorem asserting the existence of an inaccessible cardinal
in ZFC.
