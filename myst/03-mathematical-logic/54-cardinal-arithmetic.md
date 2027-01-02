(sec-cardinal-arithmetic)=
# Arithmetic of infinite cardinals

The product of an infinite cardinal with itself is the cardinal itself. So the sum of two cardinals,
at least one of them infinite, is the greater of the two, and so is their product if neither of them
is $0$: for example $\aleph_0\cdot\aleph_0=\aleph_0$, while $\aleph_0\cdot0=0$. By the axiom of
choice every infinite set $X$ is equinumerous with an infinite cardinal, and hence with $X\times X$.
Powers with an infinite exponent can be larger: if $\kappa$ is infinite and
$2\leq\lambda\leq\kappa$, then $\lambda^{\kappa}=2^{\kappa}>\kappa$. They are not the powers of
ordinal arithmetic, where $2^{\omega}=\omega$.

This page contains the following parts.

* [](#sec-aleph-numbers) enumerates the infinite cardinals as
  $\aleph_0<\aleph_1<\aleph_2<\cdots$, proves the theorem on $\kappa\cdot\kappa$, and deduces the
  rules for sums, products, unions, cancellation, complements, and divisibility.
* [](#sec-cardinality-free-constructions) computes the number of finite sequences and
  of finite subsets of a set, and the cardinalities of free algebraic structures.
* [](#sec-cardinal-powers-continuum) treats powers with an infinite exponent, the
  cardinality of the set of real numbers, the continuum hypothesis, and the beth numbers.
* [](#sec-cardinality-covers-limits) bounds the cardinality of a set with a countable
  cover, of a direct limit, and of the ordinals given by the operations of ordinal arithmetic.

A cardinal is an ordinal that is not equinumerous with a smaller one, and $|X|$ is the
cardinality of the set $X$ ({prf:ref}`def-cardinality`). The letters
$\kappa,\lambda,\mu,\nu$ stand for cardinals, except that $\lambda$ is also a limit
ordinal in the definitions and the properties of the aleph and the beth numbers. Sums,
products, and powers of cardinals are those of {prf:ref}`def-cardinal-operations`; only
{prf:ref}`prop-ordinal-operations-cardinality` speaks of the operations of ordinal
arithmetic. For sets $X$ and $Y$, $\mathcal{P}(X)$ is the set of all subsets of $X$ and
${}^{X}Y$ is the set of all functions from $X$ to $Y$. The proofs use freely the laws
and the monotonicity of the operations ({prf:ref}`prop-cardinal-operations-laws`) and
the computation of the cardinalities of unions, products, and sets of functions
({prf:ref}`prop-cardinality-set-operations`), and that $|X|\leq|Y|$ if there is an
injective function $X\to Y$ or a surjective function $Y\to X$
({prf:ref}`prop-cardinality-basic`).

(sec-aleph-numbers)=
## Aleph numbers, sums, and products

:::{prf:definition} Aleph numbers
:label: def-aleph-numbers

For every ordinal $\alpha$ the infinite cardinal $\aleph_\alpha$ is defined by
recursion:
$$
\aleph_0=\omega,\qquad \aleph_{\alpha+1}=\aleph_\alpha^{+},\qquad
\aleph_\lambda=\sup\{\aleph_\alpha:\alpha<\lambda\}\ \text{ for a limit ordinal }\lambda,
$$
where $\kappa^{+}$ is the least cardinal greater than $\kappa$; the supremum of a set
of cardinals is a cardinal by {prf:ref}`thm-cardinal-comparability`(3). The ordinal
$\aleph_\alpha$ is also written $\omega_\alpha$, in particular where it is used as an
ordinal.
:::

:::{prf:proposition}
:label: prop-aleph-numbers

Let $\alpha$ and $\beta$ be ordinals.

1. If $\alpha<\beta$, then $\aleph_\alpha<\aleph_\beta$. The function
   $\alpha\mapsto\aleph_\alpha$ is a normal function of ordinals, that is, it is strictly
   increasing and $\aleph_\lambda=\sup_{\alpha<\lambda}\aleph_\alpha$ for every limit
   ordinal $\lambda$.
1. Every infinite cardinal is $\aleph_\alpha$ for exactly one ordinal $\alpha$.
1. $\alpha\leq\omega_\alpha$, hence $|\alpha|\leq\aleph_\alpha$; in particular
   $\kappa\leq\aleph_\kappa$ for every cardinal $\kappa$.
1. $\beta<\omega_\alpha$ if and only if $|\beta|<\aleph_\alpha$, and
   $\beta<\omega_{\alpha+1}$ if and only if $|\beta|\leq\aleph_\alpha$.
1. $\aleph_1$ is the least uncountable cardinal, and $\omega_1$ is the set of all
   countable ordinals: $\kappa<\aleph_1$ if and only if $\kappa\leq\aleph_0$, and
   $\beta<\omega_1$ if and only if $\beta$ is countable.
:::

:::{prf:proof}
(1) We prove by induction on $\beta$ that $\aleph_\alpha<\aleph_\beta$ for every
$\alpha<\beta$. If $\beta=\gamma+1$, then $\alpha\leq\gamma$ and
$\aleph_\alpha\leq\aleph_\gamma<\aleph_\gamma^{+}=\aleph_\beta$. If $\beta$ is a limit
ordinal, then $\alpha+1<\beta$ and
$\aleph_\alpha<\aleph_{\alpha+1}\leq\aleph_\beta$. The formula for limit ordinals is
the definition.

(3) As the function $\alpha\mapsto\omega_\alpha$ is strictly increasing,
$\alpha\leq\omega_\alpha$ ({prf:ref}`prop-normal-function-basic`(2)), and then
$|\alpha|\leq|\omega_\alpha|=\aleph_\alpha$.

(2) The ordinal is unique by (1). Let $\kappa$ be an infinite cardinal. By (3) there is
an ordinal $\alpha$ with $\kappa\leq\aleph_\alpha$; take the least one. If $\alpha=0$,
then $\kappa=\aleph_0$, the least infinite cardinal. If $\alpha=\gamma+1$, then
$\aleph_\gamma<\kappa\leq\aleph_\gamma^{+}$, so $\kappa=\aleph_{\gamma+1}$. If $\alpha$
is a limit ordinal, then $\aleph_\gamma<\kappa$ for every $\gamma<\alpha$, so
$\aleph_\alpha\leq\kappa$, and $\kappa=\aleph_\alpha$.

(4) The first equivalence is {prf:ref}`prop-cardinality-basic`(5) for the
cardinal $\aleph_\alpha$. With $\alpha+1$ in place of $\alpha$ it says that
$\beta<\omega_{\alpha+1}$ if and only if $|\beta|<\aleph_\alpha^{+}$, that is,
$|\beta|\leq\aleph_\alpha$.

(5) A set $X$ is countable if and only if $|X|\leq\aleph_0$
({prf:ref}`prop-countable-sets`(1)). As $\aleph_1=\aleph_0^{+}$, this is the case
if and only if $|X|<\aleph_1$. For an ordinal $\beta$ use (4).
:::

:::{prf:theorem} The square of an infinite cardinal
:label: thm-infinite-cardinal-square

$\kappa\cdot\kappa=\kappa$ for every infinite cardinal $\kappa$. In other words, every infinite set $X$ is equinumerous
with $X\times X$.
:::

:::{prf:proof}
Suppose that the statement is false and let $\kappa$ be the least infinite cardinal with
$\kappa\cdot\kappa\neq\kappa$. Since $\kappa=\kappa\cdot1\leq\kappa\cdot\kappa$, we have
$\kappa<\kappa\cdot\kappa$. Define an order of the set $\kappa\times\kappa$ by
$(\alpha,\beta)<(\alpha',\beta')$ if
$$
\begin{aligned}
&\max(\alpha,\beta)<\max(\alpha',\beta'),\text{ or}\\
&\max(\alpha,\beta)=\max(\alpha',\beta')\text{ and }\alpha<\alpha',\text{ or}\\
&\max(\alpha,\beta)=\max(\alpha',\beta'),\ \alpha=\alpha'\text{ and }\beta<\beta'.
\end{aligned}
$$
This compares the triples $(\max(\alpha,\beta),\alpha,\beta)$ of ordinals
lexicographically, so it is a linear order, and it is a well-order: in a nonempty set of
pairs, consider first those with the least maximum, among them those with the least first
component, and among these the one with the least second component. By
{prf:ref}`thm-order-type` there are an ordinal $\theta$ and an isomorphism
$i\colon\theta\to\kappa\times\kappa$ of ordered sets. If $\theta\leq\kappa$ held, then
$\kappa\cdot\kappa=|\theta|\leq|\kappa|=\kappa$, which is false. So $\kappa<\theta$, and
$i(\kappa)=(\alpha,\beta)$ is defined. The set of pairs less than $(\alpha,\beta)$ is
$\{i(\xi):\xi<\kappa\}$ and has cardinality $\kappa$.

Put $\delta=\max(\alpha,\beta)+1$. Since $\kappa$ is a limit ordinal
({prf:ref}`prop-finite-cardinals`(6)), $\delta<\kappa$, and so $|\delta|<\kappa$.
A pair less than $(\alpha,\beta)$ has both components at most $\max(\alpha,\beta)$, so it
belongs to $\delta\times\delta$. Hence $\kappa\leq|\delta\times\delta|=
|\delta|\cdot|\delta|$. But if $|\delta|$ is finite, so is $|\delta|\cdot|\delta|$, by
{prf:ref}`prop-finite-cardinals`(5); and if $|\delta|$ is infinite, then
$|\delta|\cdot|\delta|=|\delta|<\kappa$ by the choice of $\kappa$. In both cases
$|\delta|\cdot|\delta|<\kappa$, a contradiction.

The second assertion follows. By the well-ordering theorem an infinite set $X$ is equinumerous
with an infinite cardinal $\kappa$ ({prf:ref}`def-cardinality`), so $X\times X$ is
equinumerous with $\kappa\times\kappa$, and hence with $\kappa$ and with $X$.
:::

:::{prf:theorem} Bounds for sums, products, and unions
:label: thm-cardinal-absorption

Let $\kappa$ and $\lambda$ be cardinals and $\mu$ an infinite cardinal.

1. If $\kappa$ or $\lambda$ is infinite, then $\kappa+\lambda=\max(\kappa,\lambda)$,
   and $\kappa\cdot\lambda=\max(\kappa,\lambda)$ if moreover $\kappa\neq0$ and
   $\lambda\neq0$.
1. If $\kappa,\lambda\leq\mu$, then $\kappa+\lambda\leq\mu$ and
   $\kappa\cdot\lambda\leq\mu$. If $\kappa,\lambda<\mu$, then $\kappa+\lambda<\mu$ and
   $\kappa\cdot\lambda<\mu$.
1. Let $(X_i)_{i\in I}$ be a family of sets. If $|I|\leq\mu$ and $|X_i|\leq\mu$ for
   every $i\in I$, then $\bigl|\bigcup_{i\in I}X_i\bigr|\leq\mu$.
1. Let $(\kappa_i)_{i\in I}$ be a family of cardinals with $I$ infinite. If
   $|I|\leq\sup_{i\in I}\kappa_i$, then
   $\sum_{i\in I}\kappa_i=\sup_{i\in I}\kappa_i$.

:::

:::{prf:proof}
(2) If $\kappa,\lambda\leq\mu$, then
$\kappa\cdot\lambda\leq\mu\cdot\mu=\mu$ and
$\kappa+\lambda\leq\mu+\mu=\mu\cdot2\leq\mu\cdot\mu=\mu$ by
{prf:ref}`thm-infinite-cardinal-square`. Let $\kappa,\lambda<\mu$ and put
$\nu=\max(\kappa,\lambda)$. If $\nu$ is finite, so are $\kappa+\lambda$ and
$\kappa\cdot\lambda$ ({prf:ref}`prop-finite-cardinals`(5)), and they are less than
$\mu$. If $\nu$ is infinite, the first assertion for $\nu$ shows that $\kappa+\lambda$
and $\kappa\cdot\lambda$ are at most $\nu<\mu$.

(1) Put $\mu=\max(\kappa,\lambda)$, which is infinite. By (2), $\kappa+\lambda\leq\mu$
and $\kappa\cdot\lambda\leq\mu$. Conversely, $\kappa$ and $\lambda$ are at most
$\kappa+\lambda$; and if both are different from $0$, then
$\kappa=\kappa\cdot1\leq\kappa\cdot\lambda$ and $\lambda\leq\kappa\cdot\lambda$.

(3) By {prf:ref}`prop-cardinality-set-operations`(4) the cardinality of the union
is at most $|I|\cdot\sup_{i\in I}|X_i|\leq\mu\cdot\mu=\mu$.

(4) Put $\sigma=\sup_{i\in I}\kappa_i$, which is infinite as $|I|\leq\sigma$. By
{prf:ref}`prop-cardinal-operations-laws`(5),
$\sigma\leq\sum_{i\in I}\kappa_i\leq|I|\cdot\sigma\leq\sigma\cdot\sigma=\sigma$.
:::

:::{prf:proposition}
:label: prop-cardinal-cancellation

Let $\kappa,\lambda,\mu,\nu$ be cardinals and $n\in\mathbb{N}$.

1. $\kappa+\lambda=\kappa$ if and only if $\lambda=0$, or $\kappa$ is infinite and
   $\lambda\leq\kappa$. $\kappa\cdot\lambda=\kappa$ if and only if $\kappa=0$, or
   $\lambda=1$, or $\kappa$ is infinite and $1\leq\lambda\leq\kappa$.
1. $\kappa+n\leq\lambda+n$ if and only if $\kappa\leq\lambda$, so
   $\kappa+n=\lambda+n$ if and only if $\kappa=\lambda$. If $n\geq1$, then
   $n\cdot\kappa\leq n\cdot\lambda$ if and only if $\kappa\leq\lambda$, so
   $n\cdot\kappa=n\cdot\lambda$ if and only if $\kappa=\lambda$.
1. If $\kappa<\lambda$ and $\mu<\nu$, then $\kappa+\mu<\lambda+\nu$.
1. If $\kappa+\lambda=\mu$, $\mu$ is infinite, and $\kappa<\mu$, then $\lambda=\mu$.
1. Let $(\kappa_i)_{i\in I}$ and $(\lambda_j)_{j\in J}$ be nonempty families of
   cardinals. Then
   $$
   \sup_{i\in I}\kappa_i+\sup_{j\in J}\lambda_j=\sup_{i\in I,\,j\in J}(\kappa_i+\lambda_j),
   \qquad
   \sup_{i\in I}\kappa_i\cdot\sup_{j\in J}\lambda_j=
   \sup_{i\in I,\,j\in J}(\kappa_i\cdot\lambda_j).
   $$
:::

:::{prf:proof}
On finite cardinals the operations are those of $\mathbb{N}$, by
{prf:ref}`prop-finite-cardinals`(5). The cases with an infinite cardinal follow
from {prf:ref}`thm-cardinal-absorption`.

(1) If $\kappa$ is infinite and $\lambda\leq\kappa$, then $\kappa+\lambda=\kappa$, and
$\kappa\cdot\lambda=\kappa$ if also $\lambda\neq0$; the other cases of sufficiency are
the laws $\kappa+0=\kappa$, $\kappa\cdot1=\kappa$, and $0\cdot\lambda=0$. Conversely, let
$\kappa+\lambda=\kappa$. Then $\lambda\leq\kappa$; and if $\kappa$ is finite, so is
$\lambda$, and $\lambda=0$. Let $\kappa\cdot\lambda=\kappa\neq0$. Then $\lambda\neq0$ and
$\lambda\leq\kappa\cdot\lambda=\kappa$; and if $\kappa$ is finite, so is $\lambda$, and
$\lambda=1$.

(2) If $\kappa\leq\lambda$, the inequalities hold by monotonicity. Conversely, we show
that $\lambda<\kappa$ implies $\lambda+n<\kappa+n$ and, for $n\geq1$,
$n\cdot\lambda<n\cdot\kappa$. This holds in $\mathbb{N}$ if $\kappa$ is finite. If
$\kappa$ is infinite, then $\lambda,n<\kappa$, so that $\lambda+n<\kappa\leq\kappa+n$ and
$n\cdot\lambda<\kappa\leq n\cdot\kappa$. The statements on equalities follow by
antisymmetry.

(3) If $\lambda$ and $\nu$ are finite, all four cardinals are natural numbers. Otherwise
$\lambda+\nu=\max(\lambda,\nu)$ is infinite and greater than $\kappa$ and $\mu$, so it is
greater than $\kappa+\mu$.

(4) We have $\lambda\leq\mu$, and $\lambda<\mu$ would give $\kappa+\lambda<\mu$.

(5) Let $\sigma$ and $\tau$ be the suprema of the two families, $\rho$ the supremum of the
sums, and $\pi$ that of the products. By monotonicity $\rho\leq\sigma+\tau$ and
$\pi\leq\sigma\cdot\tau$. If $\sigma=\kappa_i$ and $\tau=\lambda_j$ for some $i$ and $j$,
then $\sigma+\tau\leq\rho$ and $\sigma\cdot\tau\leq\pi$. Otherwise $\sigma$ or $\tau$ is
not a member of its family; that one is infinite, since a nonempty set of natural numbers
with an upper bound in $\mathbb{N}$ has a greatest element. So
$\sigma+\tau=\max(\sigma,\tau)$, and this is at most $\rho$, as
$\kappa_i\leq\kappa_i+\lambda_j\leq\rho$ and $\lambda_j\leq\rho$ for all $i$ and $j$. If
$\sigma=0$ or $\tau=0$, then $\sigma\cdot\tau=0\leq\pi$. If not, then
$\sigma\cdot\tau=\max(\sigma,\tau)$, and there are $k\in I$ and $l\in J$ with
$\kappa_k\neq0$ and $\lambda_l\neq0$. For all $i$ and $j$ we have
$\kappa_i\leq\kappa_i\cdot\lambda_l\leq\pi$ and
$\lambda_j\leq\kappa_k\cdot\lambda_j\leq\pi$, so $\max(\sigma,\tau)\leq\pi$.
:::

:::{prf:proposition}
:label: prop-small-subsets

Let $X$ and $Y$ be sets.

1. If $X$ is infinite and $|X\cap Y|<|X|$, then $|X\setminus Y|=|X|$. In particular
   $|X\setminus A|=|X|$ if $X$ is infinite, $A\subseteq X$, and $|A|<|X|$, for example if
   $A$ is a finite subset of $X$.
1. Let $X$ and $Y$ be equinumerous, $A\subseteq X$, and let $f\colon A\to Y$ be an
   injective function. If $X$ is finite or $|A|<|X|$, then $f$ extends to a bijection
   $X\to Y$.
1. Let $X$ be infinite, with a well-order isomorphic to the ordinal $|X|$. Then
   $|\{y\in X:y\leq x\}|<|X|$ for every $x\in X$.
1. If $X$ is infinite, there is a set $R\subseteq X\times X$ such that, for every
   $x\in X$,
   $$
   |\{y\in X:(x,y)\notin R\}|<|X|\quad\text{and}\quad|\{y\in X:(y,x)\in R\}|<|X|.
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`prop-cardinality-set-operations`(1),
$|X|=|X\cap Y|+|X\setminus Y|$, so $|X\setminus Y|=|X|$ by
{prf:ref}`prop-cardinal-cancellation`(4). A finite set $A$ has $|A|<|X|$.

(2) The sets $A$ and $f(A)$ are equinumerous, and it is enough to prove that
$X\setminus A$ and $Y\setminus f(A)$ are so: a bijection between them, together with
$f$, gives the extension. If $X$ is infinite and $|A|<|X|$, then
$|X\setminus A|=|X|=|Y|=|Y\setminus f(A)|$ by (1). If $X$ is finite, then $|A|$ is a
natural number and $|X\setminus A|+|A|=|X|=|Y|=|Y\setminus f(A)|+|A|$, so
$|X\setminus A|=|Y\setminus f(A)|$ by {prf:ref}`prop-cardinal-cancellation`(2).

(3) We may suppose that $X$ is the ordinal $\kappa=|X|$ with its order. For $x<\kappa$,
$\{y:y\leq x\}=x+1<\kappa$, as $\kappa$ is a limit ordinal
({prf:ref}`prop-finite-cardinals`(6)), and so $|x+1|\leq x+1<\kappa$.

(4) Transport the order of the ordinal $|X|$ to $X$ by a bijection and let
$R=\{(x,y):x<y\}$. The two sets are then $\{y:y\leq x\}$ and $\{y:y<x\}$, and (3)
applies.
:::

:::{prf:proposition}
:label: prop-cardinal-divisibility

Say that a cardinal $\kappa$ divides a cardinal $\lambda$ if
$\lambda=\kappa\cdot\mu$ for some cardinal $\mu$, and that $\kappa$ is prime if
$\kappa\neq0$, $\kappa\neq1$, and whenever $\kappa$ divides $\lambda\cdot\mu$, it divides
$\lambda$ or $\mu$. Let $\kappa$ and $\lambda$ be cardinals.

1. If $\kappa$ divides $\lambda$ and $\lambda\neq0$, then $\kappa\leq\lambda$. If
   $\lambda$ is infinite, $\kappa$ divides $\lambda$ if and only if
   $0\neq\kappa\leq\lambda$. If $\kappa$ and $\lambda$ are finite, $\kappa$ divides
   $\lambda$ if and only if it does so in $\mathbb{N}$.
1. $\kappa$ is prime if and only if it is infinite or a prime number.
1. $\kappa=\pi^{n}$ for a prime cardinal $\pi$ and an integer $n\geq1$ if and only if
   $\kappa$ is infinite or a power, with exponent at least $1$, of a prime number.
1. If $\kappa$ is infinite, then $\kappa=\mu\cdot\nu$ for some cardinals
   $\mu,\nu\neq1$.
:::

:::{prf:proof}
(1) Let $\lambda=\kappa\cdot\mu\neq0$. Then $\mu\geq1$ and
$\kappa=\kappa\cdot1\leq\lambda$. If $\lambda$ is infinite and $0\neq\kappa\leq\lambda$,
then $\kappa\cdot\lambda=\lambda$ by {prf:ref}`thm-cardinal-absorption`; and $0$
divides only $0$. Let $\kappa$ and $\lambda$ be finite and $\lambda=\kappa\cdot\mu$. If
$\lambda\neq0$, then $\kappa\geq1$ and $\mu\leq\kappa\cdot\mu=\lambda$ is a natural
number; if $\lambda=0$, then $\kappa$ divides $\lambda$ in $\mathbb{N}$ too.

(2) Let $\kappa$ be infinite and let it divide $\lambda\cdot\mu$. If one of the factors
is $0$, $\kappa$ divides it. Otherwise $\kappa\leq\lambda\cdot\mu$ by (1), so
$\lambda\cdot\mu$ is infinite, one of the factors is infinite by
{prf:ref}`prop-finite-cardinals`(5), and $\lambda\cdot\mu=\max(\lambda,\mu)$. So
$\kappa\leq\lambda$ or $\kappa\leq\mu$, and $\kappa$ divides that factor by (1). Thus
infinite cardinals are prime. Let $\kappa$ be finite. If it is prime as a cardinal, it is
a prime number, since divisibility between natural numbers is the same in both senses.
Conversely, let $\kappa$ be a prime number that divides $\lambda\cdot\mu$. If $\lambda$
and $\mu$ are finite, $\kappa$ divides one of them; and if one of them is infinite,
$\kappa$ divides that one by (1).

(3) An infinite cardinal $\kappa=\kappa^{1}$ is prime by (2). If $\pi$ is prime and
$\kappa=\pi^{n}$ is finite, then $\pi\leq\pi^{n}$ is finite, so it is a prime number by
(2). Conversely, prime numbers are prime cardinals.

(4) $\kappa=\kappa\cdot\kappa$.
:::

(sec-cardinality-free-constructions)=
## Finite sequences and free constructions

:::{prf:theorem} Finite sequences, finite subsets, and finitely supported functions
:label: thm-finite-sequences-cardinality

Let $X$ be a nonempty set.

1. The set $X^{<\omega}=\bigcup_{n\in\mathbb{N}}{}^{n}X$ of the finite sequences of
   elements of $X$ has cardinality $\max(|X|,\aleph_0)$. So $|X^{<\omega}|=|X|$ if $X$ is infinite, and
   $X^{<\omega}$ is countable if $X$ is countable.
1. If $X$ is infinite, the set of the finite subsets of $X$ has cardinality $|X|$.
1. Let $Y$ be a set with at least two elements, one of them denoted by $0$, and let
   $Y^{(X)}$ be the set of the functions $f\colon X\to Y$ such that
   $\{x\in X:f(x)\neq0\}$ is finite. If $X$ or $Y$ is infinite, then
   $|Y^{(X)}|=\max(|X|,|Y|)$. In particular the set $\mathbb{N}^{(X)}$ of the finite
   multisets of elements of $X$ has cardinality $\max(|X|,\aleph_0)$.
:::

:::{prf:proof}
(1) Put $\kappa=\max(|X|,\aleph_0)$. The set ${}^{n}X$ has cardinality
$|X|^{n}\leq\kappa$, by induction on $n$: $|X|^{0}=1$ and
$|X|^{n+1}=|X|^{n}\cdot|X|\leq\kappa\cdot\kappa=\kappa$. So $X^{<\omega}$ is a union of
countably many sets of cardinality at most $\kappa$, and $|X^{<\omega}|\leq\kappa$ by
{prf:ref}`thm-cardinal-absorption`(3). Conversely, the sequences of length $1$ show
that $|X|\leq|X^{<\omega}|$; and if $x\in X$, the constant sequences with value $x$ of
the lengths $n\in\mathbb{N}$ are distinct, so $\aleph_0\leq|X^{<\omega}|$.

(2) The function that sends a finite sequence to the set of its terms maps $X^{<\omega}$
onto the set $F$ of the finite subsets of $X$, so $|F|\leq|X|$ by (1). The sets with one
element show that $|X|\leq|F|$.

(3) The set $X\times Y$ is infinite, and its cardinality is $\max(|X|,|Y|)$. The function
that sends $f\in Y^{(X)}$ to the finite set $\{(x,f(x)):x\in X,\ f(x)\neq0\}$ is
injective, so $|Y^{(X)}|\leq\max(|X|,|Y|)$ by (2). Conversely, choose $y_1\in Y$ with
$y_1\neq0$ and $x_0\in X$. Sending $x\in X$ to the function with value $y_1$ at $x$ and
$0$ elsewhere, and $y\in Y$ to the function with value $y$ at $x_0$ and $0$ elsewhere, we
get injective functions $X\to Y^{(X)}$ and $Y\to Y^{(X)}$. For the last assertion, a
finite multiset of elements of $X$ is the function that gives the multiplicity of each
element.
:::

The set $X^{<\omega}$ and the weak power $|X|^{<\aleph_0}$
({prf:ref}`def-weak-cardinal-power`) can have different cardinalities. With $\kappa=|X|$ one
has $|X^{<\omega}|=\sum_{n<\omega}\kappa^n$ and $\kappa^{<\aleph_0}=\sup_{n<\omega}\kappa^n$. If $X$
has one element, there is one finite sequence of each length, so the first cardinal is $\aleph_0$,
and the second is $1$. If $\kappa$ is infinite, both are $\kappa$.

:::{prf:proposition}
:label: prop-free-constructions-cardinality

Let $X$ be a set. Rings have an identity element, and the zero ring is one of them.

1. If $X\neq\emptyset$, the free monoid, the free group, and the free abelian group on
   $X$ have cardinality $\max(|X|,\aleph_0)$.
1. The free ring on $X$ and the free commutative ring on $X$, that is, the polynomial
   ring $\mathbb{Z}[X]$, have cardinality $\max(|X|,\aleph_0)$.
1. $X$ is the underlying set of a commutative ring if and only if $X\neq\emptyset$.
1. Let $D$ be a division ring and $K$ the division subring of $D$ generated by a set
   $S\subseteq D$. Then $|K|\leq\max(|S|,\aleph_0)$, and $|K|=|S|$ if $S$ is infinite.
:::

:::{prf:proof}
Put $\kappa=\max(|X|,\aleph_0)$.

(1) The free monoid on $X$ is the set of finite sequences of elements of $X$ with the
operation of juxtaposition, so {prf:ref}`thm-finite-sequences-cardinality`(1) gives
its cardinality. The free abelian group on $X$ is the set $\mathbb{Z}^{(X)}$ of the
functions $X\to\mathbb{Z}$ that are $0$ outside a finite set, and
{prf:ref}`thm-finite-sequences-cardinality`(3) applies. The free group $F$ on $X$ maps
onto the free abelian group on $X$, so $|F|\geq\kappa$. Every element of $F$ is the
product of a finite sequence of elements $x$ and $x^{-1}$ with $x\in X$, so there is a
surjective function $(X\times\{0,1\})^{<\omega}\to F$, and
$|F|\leq\max(|X|\cdot2,\aleph_0)=\kappa$.

(2) The additive group of the free ring on $X$ is the free abelian group on the free
monoid $M$ on $X$, and that of the free commutative ring on $X$ is the free abelian group
on the monoid $M=\mathbb{N}^{(X)}$ of monomials. In both cases $M\neq\emptyset$, and
$|M|=\kappa$ if $X\neq\emptyset$, $|M|=1$ if $X=\emptyset$. So the cardinality of the ring
is $\max(|M|,\aleph_0)=\kappa$ by (1).

(3) A ring is not empty. If $X$ is finite with $n\geq1$ elements, it is equinumerous with
the commutative ring $\mathbb{Z}/n\mathbb{Z}$, and if $X$ is infinite, it is equinumerous
with $\mathbb{Z}[X]$ by (2). The operations are carried to $X$ by a bijection.

(4) Put $\mu=\max(|S|,\aleph_0)$ and define $S_0=S\cup\{0,1\}$ and
$$
S_{n+1}=S_n\cup\{a-b:a,b\in S_n\}\cup\{a\cdot b:a,b\in S_n\}\cup
\{a^{-1}:a\in S_n,\ a\neq0\}.
$$
The union of the increasing sequence of the sets $S_n$ is closed under differences,
products, and inverses of nonzero elements and contains $S$, $0$, and $1$, so it contains
$K$; and $S_n\subseteq K$ for every $n$ by induction. So $K=\bigcup_nS_n$. By induction
on $n$, $|S_n|\leq\mu$: this holds for $S_0$, and $S_{n+1}$ is a union of four images of
$S_n$ or of $S_n\times S_n$. Hence $|K|\leq\mu$ by
{prf:ref}`thm-cardinal-absorption`(3). If $S$ is infinite, then
$|S|\leq|K|\leq\mu=|S|$.
:::

(sec-cardinal-powers-continuum)=
## Powers, the continuum, and beth numbers

:::{prf:proposition} Powers with infinite base or exponent
:label: prop-infinite-cardinal-powers

Let $\kappa$ be an infinite cardinal and $\lambda$ a cardinal.

1. $\kappa^{n}=\kappa$ for every integer $n\geq1$, and $\kappa^{<\aleph_0}=\kappa$.
1. If $2\leq\lambda\leq\kappa$, then $\lambda^{\kappa}=2^{\kappa}$. In particular $\kappa^{\kappa}=2^{\kappa}$.
1. If $I$ is an infinite set and $(\kappa_i)_{i\in I}$ is a family of cardinals with
   $2\leq\kappa_i\leq|I|$ for every $i\in I$, then $\prod_{i\in I}\kappa_i=2^{|I|}$.
1. For every set $X$ the set of the subsets $A\subseteq X$ with $|A|\leq\lambda$ has
   cardinality at most $\max(|X|,\aleph_0)^{\lambda}$, so at most $|X|^{\lambda}$ if $X$
   is infinite.
:::

:::{prf:proof}
(1) By induction, $\kappa^{n+1}=\kappa^{n}\cdot\kappa=\kappa\cdot\kappa=\kappa$ for
$n\geq1$. The cardinal $\kappa^{<\aleph_0}$ is the supremum of $\kappa^{0}=1$ and the
cardinals $\kappa^{n}=\kappa$.

(2) As $\kappa<2^{\kappa}$,
$$
2^{\kappa}\leq\lambda^{\kappa}\leq(2^{\kappa})^{\kappa}=2^{\kappa\cdot\kappa}=2^{\kappa}.
$$

(3) By {prf:ref}`prop-cardinal-operations-laws`(4) and (5),
$2^{|I|}\leq\prod_{i\in I}\kappa_i\leq|I|^{|I|}$, and $|I|^{|I|}=2^{|I|}$ by (2).

(4) The set $X$ is contained in a set of cardinality $\max(|X|,\aleph_0)$, so we may
suppose that $X$ is infinite. If $\lambda=0$, the only subset is $\emptyset$, and
$|X|^{0}=1$. Let $\lambda\neq0$. A nonempty set $A\subseteq X$ with $|A|\leq\lambda$ is
the image of a function $\lambda\to X$ ({prf:ref}`prop-cardinality-basic`(2)). So,
with the empty set, there are at most $|X|^{\lambda}+1$ such subsets, and this is
$|X|^{\lambda}$, since $|X|^{\lambda}\geq|X|$ is infinite.
:::

:::{prf:proposition}
:label: prop-function-sets-cardinality

Let $X$ be an infinite set and $Y$ a set.

1. If $|X|=|Y|$, the set of the bijections $X\to Y$ has cardinality $2^{|X|}$. In
   particular the set of the permutations of $X$ has cardinality $2^{|X|}=|X|^{|X|}$.
1. If $|Y|\leq|X|$, the set of the injective functions $Y\to X$ has the same
   cardinality $|X|^{|Y|}$ as the set of all functions $Y\to X$.
1. If $|Y|\leq|X|$, the set of the surjective functions $X\to Y$ has the same
   cardinality $|Y|^{|X|}$ as the set of all functions $X\to Y$.
:::

:::{prf:proof}
(1) Composing with a bijection $X\to Y$, we may suppose that $Y=X$. There are at most
$|X|^{|X|}=2^{|X|}$ permutations, by {prf:ref}`prop-infinite-cardinal-powers`(2).
The set $X$ is equinumerous with $X\times\{0,1\}$, as $|X|\cdot2=|X|$. For
$A\subseteq X$ let $p_A$ be the permutation of $X\times\{0,1\}$ that exchanges $(x,0)$
and $(x,1)$ for $x\in A$ and fixes all the other elements. The function $A\mapsto p_A$ is
injective, so there are at least $|\mathcal{P}(X)|=2^{|X|}$ permutations.

(2) If $Y=\emptyset$, both sets have one element. Otherwise $|Y\times X|=|X|$, so it is
enough to find an injective function from ${}^{Y}X$ to the set of the injective functions
$Y\to Y\times X$. Send $f$ to the function $y\mapsto(y,f(y))$.

(3) If $Y=\emptyset$, both sets are empty. Otherwise there is a surjective function
$s\colon X\to Y$, and $X$ is equinumerous with $\{0,1\}\times X$, so it is enough to find
an injective function from ${}^{X}Y$ to the set of the surjective functions
$\{0,1\}\times X\to Y$. Send $f$ to the function $h$ with $h(0,x)=s(x)$ and
$h(1,x)=f(x)$.
:::

:::{prf:theorem} Cardinality of the continuum
:label: thm-continuum-cardinality

Put $\mathfrak{c}=2^{\aleph_0}$.

1. The sets $\mathbb{R}$, $\mathbb{C}$, and $\mathcal{P}(\mathbb{N})$, and every
   interval of $\mathbb{R}$ with more than one point, bounded or not, have cardinality
   $\mathfrak{c}$.
1. $\aleph_0<\mathfrak{c}$, so $\aleph_1\leq\mathfrak{c}$. In particular $\mathbb{R}$
   is uncountable.
1. $\mathfrak{c}+\mathfrak{c}=\mathfrak{c}\cdot\mathfrak{c}=\mathfrak{c}$, and
   $\lambda^{\aleph_0}=\mathfrak{c}$ for every cardinal $\lambda$ with
   $2\leq\lambda\leq\mathfrak{c}$. In particular
   $\aleph_0^{\aleph_0}=\mathfrak{c}^{\aleph_0}=\mathfrak{c}$: there are $\mathfrak{c}$
   sequences of natural numbers, and $\mathfrak{c}$ sequences of real numbers.
:::

:::{prf:proof}
(2) This is $\kappa<2^{\kappa}$ for $\kappa=\aleph_0$ ({prf:ref}`thm-cantor-cardinality`)
and the definition $\aleph_1=\aleph_0^{+}$. The assertion on $\mathbb{R}$ follows by (1).

(3) The first equalities are {prf:ref}`thm-cardinal-absorption`(1). If
$2\leq\lambda\leq\mathfrak{c}$, then
$$
\mathfrak{c}=2^{\aleph_0}\leq\lambda^{\aleph_0}\leq(2^{\aleph_0})^{\aleph_0}=
2^{\aleph_0\cdot\aleph_0}=2^{\aleph_0}=\mathfrak{c}.
$$

(1) We have $|\mathcal{P}(\mathbb{N})|=2^{\aleph_0}$. As $\mathbb{Q}$ is countable and
every real number $x$ is the supremum of $\{q\in\mathbb{Q}:q<x\}$, the function
$x\mapsto\{q\in\mathbb{Q}:q<x\}$ is an injective function
$\mathbb{R}\to\mathcal{P}(\mathbb{Q})$, so $|\mathbb{R}|\leq2^{\aleph_0}$. Conversely, let
$c\colon{}^{\mathbb{N}}\{0,1\}\to\mathbb{R}$ be the function
$c(x)=\sum_{n\in\mathbb{N}}x(n)3^{-n}$. If $x\neq y$, let $n$ be the least index with
$x(n)\neq y(n)$, say $x(n)=0$ and $y(n)=1$. Then
$$
c(y)-c(x)\geq3^{-n}-\sum_{m>n}3^{-m}=3^{-n}-\tfrac12\,3^{-n}>0.
$$
So $c$ is injective and $2^{\aleph_0}\leq|\mathbb{R}|$. Hence
$|\mathbb{R}|=\mathfrak{c}$. The set $\mathbb{C}$ is in bijection with
$\mathbb{R}\times\mathbb{R}$, so $|\mathbb{C}|=\mathfrak{c}\cdot\mathfrak{c}=\mathfrak{c}$
by (3). An interval with more than one point contains the open interval $(a,b)$ for some
real numbers $a<b$, and the function
$$
\mathbb{R}\to(a,b),\qquad x\mapsto a+\frac{b-a}{2}\Bigl(1+\frac{x}{1+|x|}\Bigr)
$$
is injective, since $x\mapsto x/(1+|x|)$ is strictly increasing, with values between
$-1$ and $1$. So the cardinality of the interval is at least $\mathfrak{c}$, and it is at
most $|\mathbb{R}|=\mathfrak{c}$.
:::

:::{prf:definition} Beth numbers
:label: def-beth-numbers

For every ordinal $\alpha$ the infinite cardinal $\beth_\alpha$ is defined by recursion:
$$
\beth_0=\aleph_0,\qquad \beth_{\alpha+1}=2^{\beth_\alpha},\qquad
\beth_\lambda=\sup\{\beth_\alpha:\alpha<\lambda\}\ \text{ for a limit ordinal }\lambda.
$$
:::

:::{prf:proposition}
:label: prop-beth-numbers

Let $\alpha$ be an ordinal.

1. The function $\alpha\mapsto\beth_\alpha$ is a normal function of ordinals: it is
   strictly increasing, and $\beth_\lambda=\sup_{\alpha<\lambda}\beth_\alpha$ for every
   limit ordinal $\lambda$.
1. $\aleph_\alpha\leq\beth_\alpha$ and $|\alpha|\leq\beth_\alpha$; in particular
   $\kappa\leq\beth_\kappa$ for every cardinal $\kappa$.
1. $\beth_1=2^{\aleph_0}$ is the cardinality of $\mathbb{R}$.
1. $\beth_\alpha$ is a strong limit cardinal if and only if $\alpha$ is $0$ or a limit
   ordinal. So for every cardinal $\kappa$ there is a strong limit cardinal greater than
   $\kappa$.
:::

:::{prf:proof}
(1) We show by induction on $\beta$ that $\beth_\alpha<\beth_\beta$ for every
$\alpha<\beta$. If $\beta=\gamma+1$, then
$\beth_\alpha\leq\beth_\gamma<2^{\beth_\gamma}=\beth_\beta$ by
{prf:ref}`thm-cantor-cardinality`. If $\beta$ is a limit ordinal, then
$\beth_\alpha<\beth_{\alpha+1}\leq\beth_\beta$.

(2) By induction on $\alpha$: $\aleph_0=\beth_0$; if
$\aleph_\alpha\leq\beth_\alpha$, then $\aleph_\alpha<2^{\beth_\alpha}=\beth_{\alpha+1}$, so
$\aleph_{\alpha+1}=\aleph_\alpha^{+}\leq\beth_{\alpha+1}$; and the suprema at limit
ordinals are compared term by term. Now use $|\alpha|\leq\aleph_\alpha$
({prf:ref}`prop-aleph-numbers`(3)).

(3) $\beth_1=2^{\beth_0}=2^{\aleph_0}$; see {prf:ref}`thm-continuum-cardinality`.

(4) The cardinal $\beth_0=\aleph_0$ is a strong limit cardinal by
{prf:ref}`prop-limit-cardinals`(2). Let $\alpha$ be a limit ordinal and
$\kappa<\beth_\alpha$. There is $\beta<\alpha$ with $\kappa<\beth_\beta$, and
$2^{\kappa}\leq2^{\beth_\beta}=\beth_{\beta+1}<\beth_\alpha$, by (1) and as
$\beta+1<\alpha$. If $\alpha=\beta+1$, then $\beth_\beta<\beth_\alpha=2^{\beth_\beta}$, so
$\beth_\alpha$ is not a strong limit cardinal. For the last assertion let $\alpha$ be a
limit ordinal greater than $\kappa$; then
$\kappa\leq\beth_\kappa<\beth_\alpha$.
:::

:::{prf:remark}
:label: rem-continuum-hypothesis

By {prf:ref}`thm-continuum-cardinality` and {prf:ref}`prop-aleph-numbers`(2) the
cardinality of $\mathbb{R}$ is $\aleph_\alpha$ for some $\alpha\geq1$. The
*continuum hypothesis* is the statement $2^{\aleph_0}=\aleph_1$, and the *generalised continuum hypothesis* is the statement
that $2^{\aleph_\alpha}=\aleph_{\alpha+1}$ for every ordinal $\alpha$. If the axioms of
set theory ZFC are consistent, then neither of the two hypotheses can be proved from
them, and neither can be refuted; the proof of this is left out here. The generalised
continuum hypothesis holds if and only if $\beth_\alpha=\aleph_\alpha$ for every
$\alpha$. Indeed, if it holds, the two functions satisfy the same recursion; and if
$\beth_\alpha=\aleph_\alpha$ for every $\alpha$, then
$2^{\aleph_\alpha}=2^{\beth_\alpha}=\beth_{\alpha+1}=\aleph_{\alpha+1}$.

For values that $2^{\aleph_0}$ cannot have, such as $\aleph_\omega$, see also
{prf:ref}`thm-koenig-cofinality`(2).
:::

(sec-cardinality-covers-limits)=
## Covers, direct limits, and ordinal operations

:::{prf:proposition}
:label: prop-countable-cover-cardinality

Let $I$ be a countable set and $\mathcal{F}$ a nonempty set of nonempty subsets of $I$
such that for all $B,C\in\mathcal{F}$ there is $D\in\mathcal{F}$ with
$D\subseteq B\cap C$. Let $X$ be a set, $(A_i)_{i\in I}$ a family of sets, and $\kappa$ a
cardinal. Suppose that $|A_i|\leq\kappa$ for every $i\in I$, and that for every $x\in X$
there is $B\in\mathcal{F}$ with $x\in A_i$ for all $i\in B$. Then $|X|\leq\kappa$. If
moreover $A_i\subseteq X$ and $|A_i|=\kappa$ for every $i\in I$, then $|X|=\kappa$.

For example, if $A_0,A_1,\dots$ are sets of cardinality at most $\kappa$ and every element
of $X$ belongs to $A_n$ for all sufficiently large $n$, then $|X|\leq\kappa$.
:::

:::{prf:proof}
Let $\kappa$ be infinite. Since the members of $\mathcal{F}$ are not empty,
$X\subseteq\bigcup_{i\in I}A_i$, and $|X|\leq\kappa$ by
{prf:ref}`thm-cardinal-absorption`(3), as $|I|\leq\aleph_0\leq\kappa$.

Let $\kappa=n$ be finite. By {prf:ref}`prop-finite-cardinals`(3) it is enough to
show that every finite set $E\subseteq X$ has at most $n$ elements. For each $x\in E$ there
is $B_x\in\mathcal{F}$ with $x\in A_i$ for all $i\in B_x$. By induction on the number of
elements of $E$ there is $D\in\mathcal{F}$ contained in all the sets $B_x$, $x\in E$. Choose
$i\in D$. Then $E\subseteq A_i$, so $E$ has at most $n$ elements.

If $A_i\subseteq X$ and $|A_i|=\kappa$ for every $i$, then $\kappa\leq|X|$, since
$I\neq\emptyset$. In the example, $I=\mathbb{N}$ and $\mathcal{F}$ consists of the sets
$\{m\in\mathbb{N}:m\geq n\}$.
:::

:::{prf:proposition}
:label: prop-direct-limit-cardinality

Let $(I,\leq)$ be a preordered set, possibly empty, in which any two elements have a common
upper bound. Let $(X_i)_{i\in I}$ be a family of sets and, for $i\leq j$, let
$f_{ij}\colon X_i\to X_j$ be functions with $f_{ii}=\mathrm{id}$ and
$f_{jk}\circ f_{ij}=f_{ik}$ for $i\leq j\leq k$. Let $X$ be the direct limit: the quotient
of $\{(i,x):i\in I,\ x\in X_i\}$ by the relation that identifies $(i,x)$ and $(j,y)$ if
$f_{ik}(x)=f_{jk}(y)$ for some $k$ with $i\leq k$ and $j\leq k$. Let $f_i\colon X_i\to X$ be
the function that sends $x$ to the class of $(i,x)$.

1. $|X|\leq\sum_{i\in I}|X_i|$. If $\mu$ is an infinite cardinal with $|I|\leq\mu$ and
   $|X_i|\leq\mu$ for every $i\in I$, then $|X|\leq\mu$.
1. If every $f_i$ is injective and $|I|\leq\sup_{i\in I}|X_i|$, then
   $|X|=\sup_{i\in I}|X_i|$. In particular, if $I\neq\emptyset$, every $f_i$ is injective,
   $|X_i|=\kappa$ for every $i\in I$, and $|I|\leq\kappa$, then $|X|=\kappa$.
:::

:::{prf:proof}
The relation that identifies pairs is transitive. Let $(i,x)$ be identified with $(j,y)$ by
means of $k$, and $(j,y)$ with $(h,z)$ by means of $\ell$, and let $m$ be a common upper bound
of $k$ and $\ell$. Then $f_{im}(x)=f_{km}(f_{ik}(x))=f_{km}(f_{jk}(y))=f_{jm}(y)$, and in the same
way $f_{jm}(y)=f_{hm}(z)$.

(1) The set $X$ is an image of the set of pairs, whose cardinality is the sum, and it is
the union of the sets $f_i(X_i)$. So both assertions follow, the second from
{prf:ref}`thm-cardinal-absorption`(3).

(2) Put $\sigma=\sup_{i\in I}|X_i|$. As the functions $f_i$ are injective, $|X_i|\leq|X|$
for every $i$, so $\sigma\leq|X|$. If $\sigma$ is infinite, then $|X|\leq\sigma$ by (1).
If $\sigma$ is finite, so is $I$. If $I=\emptyset$, then $X=\emptyset$ and $\sigma=0$.
Otherwise the finite set $I$ has an upper bound $m\in I$, since any two elements have one.
Every pair
$(i,x)$ is identified with $(m,f_{im}(x))$, so $f_m$ is surjective and
$|X|\leq|X_m|\leq\sigma$.
:::

:::{prf:proposition}
:label: prop-ordinal-operations-cardinality

Let $\alpha$ and $\beta$ be ordinals and let $\kappa$ be a cardinal. In this statement
$\alpha+\beta$, $\alpha\cdot\beta$, and $\alpha^{\beta}$ are the sum, the product, and the
power of ordinals, and $|\alpha|+|\beta|$ and $|\alpha|\cdot|\beta|$ are sums and products
of cardinals.

1. $|\alpha+\beta|=|\alpha|+|\beta|$ and $|\alpha\cdot\beta|=|\alpha|\cdot|\beta|$.
1. If $(\alpha_i)_{i\in I}$ is a family of ordinals with $|I|\leq\kappa$ and
   $|\alpha_i|\leq\kappa$ for every $i\in I$, then $|\sup_{i\in I}\alpha_i|\leq\kappa$.
1. $|\alpha^{\beta}|\leq\max(|\alpha|,|\beta|,\aleph_0)$. If $\alpha\geq\omega$ and
   $\beta\geq1$, or $\alpha\geq2$ and $\beta\geq\omega$, then
   $|\alpha^{\beta}|=\max(|\alpha|,|\beta|)$.
1. If $\kappa$ is infinite and $\alpha,\beta<\kappa$, then $\alpha+\beta<\kappa$,
   $\alpha\cdot\beta<\kappa$, and $\alpha^{\beta}<\kappa$.
1. Let $\kappa$ be infinite, let $I$ be a set with $|I|\leq\kappa$, and let
   $(i,\xi)\mapsto f_i(\xi)$ be a class function that assigns an ordinal to every
   $i\in I$ and every ordinal $\xi$, with $|f_i(\xi)|\leq\max(\kappa,|\xi|)$. Then the
   supremum of the ordinals $f_{i_1}(f_{i_2}(\cdots f_{i_n}(\alpha)\cdots))$, for
   $n\in\mathbb{N}$ and $i_1,\dots,i_n\in I$, where $n=0$ gives $\alpha$, has
   cardinality at most
   $\max(\kappa,|\alpha|)$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-order-type-sum-product`, $\alpha+\beta$ is the order type of
a well-order of the disjoint union of $\alpha$ and $\beta$, and $\alpha\cdot\beta$ is the
order type of a well-order of the set $\alpha\times\beta$.

(2) The supremum is the union of the ordinals $\alpha_i$. If $\kappa$ is infinite, use
{prf:ref}`thm-cardinal-absorption`(3). If $\kappa$ is finite, there are finitely many
ordinals $\alpha_i$, and the supremum is $0$ or one of them.

(3) Put $\mu=\max(|\alpha|,|\beta|,\aleph_0)$. We show by induction on $\gamma\leq\beta$
that $|\alpha^{\gamma}|\leq\mu$. This holds for $\alpha^{0}=1$. If it holds for $\gamma$,
then $|\alpha^{\gamma+1}|=|\alpha^{\gamma}\cdot\alpha|=|\alpha^{\gamma}|\cdot|\alpha|\leq
\mu\cdot\mu=\mu$ by (1). If $\gamma$ is a limit ordinal, then
$\alpha^{\gamma}=\sup_{0<\delta<\gamma}\alpha^{\delta}$ and $|\gamma|\leq|\beta|\leq\mu$,
so $|\alpha^{\gamma}|\leq\mu$ by (2).

In the two cases of the second assertion $\max(|\alpha|,|\beta|)$ is infinite, so it is
$\mu$. Moreover $\alpha\geq2$ and $\beta\geq1$, so $\alpha=\alpha^{1}\leq\alpha^{\beta}$ and
$\beta\leq\alpha^{\beta}$ by {prf:ref}`prop-ordinal-arithmetic-laws`(8). Hence
$\max(|\alpha|,|\beta|)\leq|\alpha^{\beta}|\leq\mu$.

(4) For $\kappa=\aleph_0$ this says that the natural numbers are closed under the three
operations, which is the case by {prf:ref}`prop-omega-arithmetic`(1). Let
$\kappa>\aleph_0$. Then $|\alpha|,|\beta|<\kappa$, so by (1), (3), and
{prf:ref}`thm-cardinal-absorption`(2) the cardinalities of $\alpha+\beta$,
$\alpha\cdot\beta$, and $\alpha^{\beta}$ are less than $\kappa$, and the ordinals are less
than $\kappa$ by {prf:ref}`prop-cardinality-basic`(5).

(5) Put $\mu=\max(\kappa,|\alpha|)$. By induction on $n$ all the ordinals
$f_{i_1}(\cdots f_{i_n}(\alpha)\cdots)$ have cardinality at most $\mu$. They are indexed by
the finite sequences of elements of $I$, and there are at most
$\max(|I|,\aleph_0)\leq\kappa\leq\mu$ of these, by
{prf:ref}`thm-finite-sequences-cardinality`(1) if $I\neq\emptyset$. So (2) applies.
:::

% history

The sequence of the infinite cardinals comes from Cantor's theory of the transfinite ordinals.
In 1883 Cantor collected the ordinals with a countable infinite set of predecessors in the second
number class, and showed that its cardinality is the next one after that of the natural numbers
(§§11–13, pp. 579–582 of {cite}`Cantor1883`); the third class gives the following one, and so on
{cite:p}`Cantor1883`. Two articles of 1895 and 1897 present the arithmetic of the cardinals and of
the ordinals. The first introduces the notation with alephs and announces the sequence of the alephs
(§6, p. 495 of {cite}`Cantor1895`), and the second shows that $\aleph_1$ is the cardinality of the
second number class (§16, pp. 227–229 of {cite}`Cantor1897`). That
$\kappa\cdot\kappa=\kappa$ holds for the cardinality of the real numbers is contained in
Cantor's result of 1878 on the points of the line and of the plane {cite:p}`Cantor1878`. The
first published proof of {prf:ref}`thm-infinite-cardinal-square` for all alephs is in Hessenberg's
book of 1906 (§77, Theorem LXVII, p. 108 of {cite}`Hessenberg1906`); see p. 35 of {cite}`Jech2003`.
Hessenberg adds that, as Bernstein had told him, Cantor was the first to prove the theorem but had
not published his proof (p. 109 of {cite}`Hessenberg1906`). Tarski proved in 1924 that the axiom of
choice is equivalent to the statement that every infinite set $X$ is equinumerous with $X\times X$.
It is equivalent as well to the statement that $X\times Y$ is equinumerous with the disjoint union
of $X$ and $Y$ for all infinite sets $X$ and $Y$, and to the statement that two infinite sets $X$
and $Y$ are equinumerous if $X\times X$ and $Y\times Y$ are (Theorems 1 to 3, pp. 150–152 of
{cite}`Tarski1924`).

The powers with an infinite exponent were studied in connection with the continuum problem.
Bernstein's dissertation of 1901 contains, in the printing of 1905, the formula
$\aleph_n^{\aleph_0}=\aleph_n\cdot2^{\aleph_0}$ for finite $n$ (p. 150 of {cite}`Bernstein1905`).
The continuum hypothesis goes back to 1878, when Cantor conjectured that an infinite set of real
numbers is either countable or equinumerous with the set of all real numbers (pp. 257–258 of
{cite}`Cantor1878`). The generalised hypothesis was introduced by Hausdorff in 1908, as a hypothesis
on one regular cardinal at a time, under the name of Cantor's aleph hypothesis; for the cardinal
$\aleph_{\alpha+1}$ it says that $2^{\aleph_\alpha}=\aleph_{\alpha+1}$ (p. 494 of
{cite}`Hausdorff1908`). Gödel announced in 1938 that the axiom of choice and the generalised
continuum hypothesis are consistent with the other axioms of set theory, if these are consistent (p.
556 of {cite}`Godel1938`). Cohen proved in 1963, by the method of forcing, that the continuum
hypothesis cannot be derived from the axioms of set theory with the axiom of choice, if they are
consistent; the proof is in two notes ({cite}`Cohen1963`; pp. 108–110 of {cite}`Cohen1964`). Both
results are proved in Jech's book (Theorems 13.16, 13.18, 13.20, and 14.32 of {cite}`Jech2003`).

The text follows Chapters 3 to 5 of Jech's book {cite:p}`Jech2003` for the alephs, the powers,
and the beth numbers. For the finite sequences in {prf:ref}`thm-finite-sequences-cardinality` see
Corollary A.3.4 of {cite}`TentZiegler2012`; the statement on the finite subsets is an exercise in
Jech's book (Exercise 5.2 of {cite}`Jech2003`).

% formalisation-note

The statements on this page are formalised in Mathlib, in files of the directory
`Mathlib/SetTheory/Cardinal`. These are `Aleph.lean` (by Johannes Hölzl,
Mario Carneiro, Floris van Doorn, and Violeta Hernández Palacios),
`Arithmetic.lean` (by Johannes Hölzl, Mario Carneiro, and Floris van Doorn),
`Ordinal.lean` (by Violeta Hernández Palacios), `Continuum.lean` (by Yury
Kudryashov), `CountableCover.lean` (by Sébastien Gouëzel),
`DirectLimit.lean` (by Zikang Yu), `Divisibility.lean` (by Eric
Rodriguez), `Finsupp.lean` (by Violeta Hernández Palacios and Junyan Xu),
`Free.lean` (by Eric Wieser and Daniel Weber), and `Subfield.lean` (by
Junyan Xu). The cardinality of the real and of the complex numbers is in
`Mathlib/Analysis/Real/Cardinality.lean` (by Floris van Doorn) and
`Mathlib/Analysis/Complex/Cardinality.lean` (by Violeta Hernández Palacios).
{prf:ref}`rem-continuum-hypothesis` is not formalised there.
