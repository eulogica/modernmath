(sec-semirings)=
# Semirings

A semiring is a ring without subtraction: addition is only a commutative
monoid. Semirings include the natural numbers, the non-negative cones of
ordered rings, bounded distributive lattices, and the max-plus and tropical
algebras of optimisation and automata theory. The two extreme kinds are the
additively idempotent semirings, as far from rings as possible, and the
additively cancellative ones, which are exactly the subsemirings of rings.
Terminology varies more than for rings; the main variants are given in
{prf:ref}`def-semiring`.

:::{prf:definition} Semiring
:label: def-semiring

A *semiring* is a set $R$ with operations $+$ and $\cdot$ such that
$(R,+)$ is a commutative monoid with identity $0$, $(R,\cdot)$ is a monoid
with identity $1$, multiplication distributes over addition from both
sides, $0r=0=r0$ for every $r$, and $1\neq0$; a *hemiring* satisfies
the same conditions except that $(R,\cdot)$ is only a semigroup, and
$1\neq0$ is dropped. The
terminology is not standard: the words semiring and
hemiring are also used the
other way round, "halfring" occurs as well, and a semiring is
sometimes not required to have a multiplicative
identity or even an additive zero, and sometimes required to have a
commutative multiplication. The absorption law $0r=0=r0$
does not follow from the other conditions.
Subsemirings contain $0$ and $1$, and morphisms of semirings preserve both
operations, $0$, and $1$. Every hemiring
$R$ embeds in the semiring $R\times\mathbb{N}$, its Dorroh extension.
:::

:::{prf:definition} Idempotent, zerosumfree, and cancellative semirings
:label: def-semiring-types

A semiring $R$ is *additively idempotent* if $r+r=r$ for all $r$, which
holds if and only if $1+1=1$; it is *zerosumfree* if $r+r'=0$ implies
$r=r'=0$, and *simple* if $1+r=1$ for all $r$. An element $a$ is *cancellable* if
$a+b=a+c$ implies $b=c$, and $R$ is *cancellative* if all its elements
are.
:::

:::{prf:proposition}
:label: prop-semiring-types

Every additively idempotent semiring is zerosumfree, and every simple
semiring is additively idempotent; a non-zero ring is never zerosumfree. In an additively idempotent semiring the only
cancellable element is $0$.
:::

:::{prf:proof}
If $r+r=r$ and $r+r'=0$, then $r=r+(r+r')=(r+r)+r'=r+r'=0$, and similarly
$r'=0$. If $1+r=1$ for all $r$, then $1+1=1$, so $r=r(1+1)=r+r$. If $a$ is cancellable and $a+a=a=a+0$, then
$a=0$.
:::

:::{prf:example}
:label: ex-semirings

1. Rings are semirings. The non-negative integers
     $\mathbb{N}$, rationals $\mathbb{Q}^+$, and reals $\mathbb{R}^+$ are
     commutative, zerosumfree semirings without zero divisors that are not
     additively idempotent; $\mathbb{N}$ is
     cancellative.
1. If $S$ is a non-zero commutative ring and $P\subseteq S$ satisfies $P\cap-P=
     \{0\}$, $P+P\subseteq P$, $PP\subseteq P$, and $s^2\in P$ for all $s\in
     S$, then $P$ is a commutative zerosumfree semiring. By {prf:ref}`thm-ring-positive-cone` and
     {prf:ref}`prop-rule-of-signs`, this applies to the positive cone
     of every non-zero commutative ordered ring with identity
     ({prf:ref}`def-po-ring`).
1. A bounded distributive lattice, with join as addition and meet as
     multiplication, is a commutative, additively and multiplicatively
     idempotent, simple semiring, and conversely every such semiring is a
     bounded distributive lattice. For a set
     $X$ with more than one element, the semiring of subsets of $X$ under
     union and intersection is not cancellative.
1. The *schedule algebra*, or *max-plus algebra*,
     $(\mathbb{R}\cup\{-\infty\},\max,+)$, and $(\mathbb{R}\cup\{\infty\},
     \min,+)$, whose zero is $\infty$ and whose identity is $0$, are additively
     idempotent commutative semirings. The latter contains
     $(\mathbb{R}^+\cup\{\infty\},\min,+)$, a simple subsemiring, and the
     *tropical semiring* $(\mathbb{N}\cup\{\infty\},\min,+)$, used in
     the theory of formal languages and automata.
:::

:::{prf:theorem} Ring of differences
:label: thm-ring-of-differences

A semiring is isomorphic to a subsemiring of a ring if and only if it is
cancellative. More precisely, for a cancellative semiring $R$ there is a
ring $R^\Delta$, the *ring of differences*, and an injective morphism
$\nu\colon R\to R^\Delta$ such that every element of $R^\Delta$ is
$\nu(a)-\nu(b)$ for some $a,b\in R$.
:::

:::{prf:proof}
A subsemiring of a ring is cancellative, since the ring is. Conversely, on $S=R\times R$ put $(a,b)+(c,d)=(a+c,b+d)$ and
$(a,b)(c,d)=(ac+bd,ad+bc)$, and identify $(a,b)$ with $(c,d)$ when
$a+d+r=b+c+r$ for some $r\in R$. Since there is no $r$ with $1+r=r$ in a
cancellative semiring, the classes form a ring $R^\Delta$, in
which the class of $(b,a)$ is the negative of that of $(a,b)$, and
$\nu(r)$ is the class of $(r,0)$; $\nu$ is injective exactly when $R$ is
cancellative.
:::

% history

Semirings occurred in several places before they had a name. Golan points to Dedekind, who
observed in 1894 that the ideals of a ring form a semiring under addition and multiplication of
ideals, and to the later work of Macaulay, Krull, Noether, and Lorenzen on ideals; and to Hilbert
in 1899 and Huntington in 1902, in the axioms for the natural and the non-negative rational
numbers (p. x of {cite}`Golan1999`). Semirings as such were first considered by Vandiver in
1934, also in connection with the axioms of arithmetic {cite:p}`Vandiver1934`. Vandiver's
examples arise from the natural numbers by identifying a number with a smaller one, so that
addition cannot be cancelled and the system does not embed in a ring. The word semi-ring stands
in the title of a paper of 1939 {cite:p}`Vandiver1939`.

Among algebraists the interest in semirings then declined, but they became a tool of applied
mathematics and of theoretical computer science, often under other names (p. x of
{cite}`Golan1999`). The use of semirings for automata goes back to Conway in 1971 and received
its main impetus from Eilenberg in 1974 (Application 3.19 of {cite}`Golan1999`). The max-plus
algebra is the subject of a book of Cuninghame-Green on minimax algebra
{cite:p}`CuninghameGreen1979`. Simon surveyed the use of the tropical semiring in the theory of
finite automata in 1988 {cite:p}`Simon1988`.

The ring of differences of {prf:ref}`thm-ring-of-differences` is constructed as in papers of
Bourne of 1962 and of Bleicher and Bourne of 1965 (pp. 100–101 of {cite}`Golan1999`).

The text follows Golan's book {cite:p}`Golan1999`, also in the terminology. Golan calls the word
semiring for what is here a hemiring, and the other way round, a frequent usage, and warns the
reader to be careful with the literature (p. xi of {cite}`Golan1999`).
