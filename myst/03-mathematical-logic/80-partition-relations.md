(sec-partition-relations)=
# Partition relations and the Erdős–Rado theorem

A partition relation says that however the $n$-element subsets of a large set are coloured with few
colours, there is a large subset all of whose $n$-element subsets have the same colour. Such a subset
is called homogeneous. The relation $\kappa\to(\lambda)^n_\mu$ expresses this for a set of
cardinality $\kappa$, a homogeneous subset of cardinality $\lambda$, and at most $\mu$ colours.

For $n=1$ partition relations are forms of the pigeonhole principle
({prf:ref}`prop-partition-relation-pigeonhole`). Ramsey's theorem
({prf:ref}`thm-ramsey-infinite`) says that $\aleph_0\to(\aleph_0)^n_k$ for all positive integers
$n$ and $k$. For an uncountable cardinal in place of $\aleph_0$ the analogous relation can fail: no
relation $2^\kappa\to(\kappa^+)^2_2$ holds for an infinite cardinal $\kappa$
({prf:ref}`prop-partition-relation-power-fails`). The Erdős–Rado theorem
({prf:ref}`thm-erdos-rado`) says that one cardinal more is enough: $(2^\kappa)^+\to(\kappa^+)^2_\kappa$.
It gives similar relations for all $n$, with iterated powers of two.

This page contains:

- [](#sec-homogeneous-sets): homogeneous sets, partition relations, and their simplest properties;
- [](#sec-ramsey-infinite): Ramsey's theorem for infinite sets;
- [](#sec-end-homogeneous-sets): sets on which the colour does not depend on the greatest element;
- [](#sec-erdos-rado): the Erdős–Rado theorem, also for beth numbers;
- [](#sec-partition-relations-fail): colourings without large homogeneous sets.

(sec-homogeneous-sets)=
## Homogeneous sets

For a set $X$ and $n\in\mathbb{N}$ let $[X]^n$ be the set of the subsets of $X$ with exactly $n$
elements. A *colouring* of $[X]^n$ is a function $c\colon[X]^n\to C$, where $C$ is a set, whose
elements are called *colours*.

:::{prf:definition} Homogeneous set
:label: def-homogeneous-set

Let $X$ and $C$ be sets, $n\in\mathbb{N}$, and $c\colon[X]^n\to C$. A set $H\subseteq X$ is
*homogeneous* for $c$ if $c(s)=c(t)$ for all $s,t\in[H]^n$.
:::

:::{prf:definition} Partition relation
:label: def-partition-relation

Let $\kappa$, $\lambda$, and $\mu$ be cardinals and $n\in\mathbb{N}$. The *partition relation*
$$
\kappa\to(\lambda)^n_\mu
$$
holds if for every set $X$ with $|X|=\kappa$, every set $C$ with $|C|\leq\mu$, and every
$c\colon[X]^n\to C$ there is a set $H\subseteq X$ with $|H|=\lambda$ that is homogeneous for $c$. If it
does not hold, one writes $\kappa\not\to(\lambda)^n_\mu$.
:::

:::{prf:proposition} Properties of partition relations
:label: prop-partition-relation-basic

Let $\kappa$, $\lambda$, and $\mu$ be cardinals and $n\in\mathbb{N}$.

1. Let $c$ be a colouring of $[X]^n$. Every subset of a homogeneous set for $c$ is homogeneous for
   $c$. If $n=0$, every subset of $X$ is homogeneous for $c$.
1. If $\kappa\to(\lambda)^n_\mu$ and $\kappa\leq\kappa'$, $\lambda'\leq\lambda$, and
   $\mu'\leq\mu$, then $\kappa'\to(\lambda')^n_{\mu'}$.
1. If the condition of {prf:ref}`def-partition-relation` holds for one set $X$ with
   $|X|=\kappa$, then it holds for all of them, so $\kappa\to(\lambda)^n_\mu$.
1. Suppose that $\kappa\to(\lambda)^n_\mu$. Let $c\colon[X]^n\to C$ with $|C|\leq\mu$, and let
   $Y\subseteq X$ with $|Y|\geq\kappa$. There is $H\subseteq Y$ with $|H|=\lambda$ that is homogeneous
   for $c$.
1. If $\lambda\leq\kappa$, then $\kappa\to(\lambda)^0_\mu$.
:::

:::{prf:proof}
(1) If $H$ is homogeneous for $c$ and $G\subseteq H$, then $[G]^n\subseteq[H]^n$. The set $[X]^0$ has
exactly one element, the empty set.

(3) Let $X_0$ be a set with $|X_0|=\kappa$ for which the condition holds, let $|X|=\kappa$, and let
$c\colon[X]^n\to C$ with $|C|\leq\mu$. There is a bijection $g\colon X_0\to X$
({prf:ref}`prop-cardinality-basic`(1)). There is $H_0\subseteq X_0$ with $|H_0|=\lambda$ that is
homogeneous for the colouring $s\mapsto c(g(s))$ of $[X_0]^n$. The set $g(H_0)$ is homogeneous for $c$
and has cardinality $\lambda$.

(4) There is $Z\subseteq Y$ with $|Z|=\kappa$ ({prf:ref}`prop-cardinality-basic`(4)). Apply the
relation to the restriction of $c$ to $[Z]^n$.

(2) Let $|X|=\kappa'$ and $c\colon[X]^n\to C$ with $|C|\leq\mu'$. By (4) with $Y=X$ there is a
homogeneous set $H\subseteq X$ for $c$ with $|H|=\lambda$. It has a subset of cardinality
$\lambda'$, and this is homogeneous by (1).

(5) A set of cardinality $\kappa$ has a subset of cardinality $\lambda$, and this is homogeneous by (1).
:::

:::{prf:proposition} Pigeonhole principles as partition relations
:label: prop-partition-relation-pigeonhole

Let $\kappa$, $\lambda$, and $\mu$ be cardinals.

1. $\kappa\to(\lambda)^1_\mu$ if and only if for all sets $X$ and $C$ with $|X|=\kappa$ and
   $|C|\leq\mu$ every function $f\colon X\to C$ is constant on a set $H\subseteq X$ with $|H|=\lambda$.
1. If $\kappa$ is infinite and $\mu<\operatorname{cf}(\kappa)$, then $\kappa\to(\kappa)^1_\mu$.
1. If $\kappa$ is regular and $\mu<\kappa$, then $\kappa\to(\kappa)^1_\mu$. In particular
   $\kappa^+\to(\kappa^+)^1_\kappa$ for every infinite cardinal $\kappa$.
:::

:::{prf:proof}
(1) The functions $c\colon[X]^1\to C$ correspond to the functions $f\colon X\to C$ by
$f(x)=c(\{x\})$, and $H\subseteq X$ is homogeneous for $c$ if and only if $f$ is constant on $H$.

(2) Let $|X|=\kappa$ and $|C|\leq\mu$, and let $f\colon X\to C$. By
{prf:ref}`thm-infinite-pigeonhole`(1) there is $y\in C$ with $|f^{-1}(\{y\})|=\kappa$, and $f$ is
constant on $f^{-1}(\{y\})$. Now use (1).

(3) If $\kappa$ is regular, then $\operatorname{cf}(\kappa)=\kappa$, so the first assertion is a case of
(2). The cardinal $\kappa^+$ is regular if $\kappa$ is infinite
({prf:ref}`thm-successor-cardinal-regular`(1)).
:::

(sec-ramsey-infinite)=
## Ramsey's theorem

:::{prf:theorem} Ramsey's theorem for infinite sets
:label: thm-ramsey-infinite

$\aleph_0\to(\aleph_0)^n_k$ for all positive integers $n$ and $k$: if $X$ is an infinite set and the
subsets of $X$ with $n$ elements are coloured with $k$ colours, then $X$ has an infinite subset all of
whose subsets with $n$ elements have the same colour.
:::

:::{prf:proof}
We show by induction on $n\in\mathbb{N}$ that for every infinite set $X$, every finite set $C$, and every
$c\colon[X]^n\to C$ there is an infinite set $H\subseteq X$ that is homogeneous for $c$. This gives the
partition relation, since an infinite subset of a set of cardinality $\aleph_0$ has cardinality
$\aleph_0$. For $n=0$ the set $X$ itself is homogeneous
({prf:ref}`prop-partition-relation-basic`(1)).

Suppose that the assertion holds for $n$, and let $c\colon[X]^{n+1}\to C$. We choose recursively infinite
sets $X=X_0\supseteq X_1\supseteq\cdots$, points $x_i\in X_i\setminus X_{i+1}$, and colours $d_i\in C$
such that
$$
c(\{x_i\}\cup s)=d_i\qquad\text{for every }s\in[X_{i+1}]^n.
$$
Let $X_i$ be given, and let $x_i\in X_i$. By the induction hypothesis, applied to the colouring
$s\mapsto c(\{x_i\}\cup s)$ of $[X_i\setminus\{x_i\}]^n$, there is an infinite set
$X_{i+1}\subseteq X_i\setminus\{x_i\}$ that is homogeneous for this colouring. Let $d_i$ be the colour of
its subsets with $n$ elements.

The points $x_i$ are pairwise distinct. Since $C$ is finite, there is $d\in C$ such that
$I=\{i\in\mathbb{N}:d_i=d\}$ is infinite. Let $H=\{x_i:i\in I\}$, and let $t\in[H]^{n+1}$. If $i$ is the
least index with $x_i\in t$, then $t\setminus\{x_i\}\subseteq X_{i+1}$, and so $c(t)=d_i=d$. Hence $H$ is
homogeneous for $c$.
:::

If the infinite subsets of a countable set are coloured, and not those with $n$ elements, then an
infinite homogeneous set exists for every finite Borel colouring, but not for every colouring with two
colours; see also {prf:ref}`cor-galvin-prikry-colouring` and {prf:ref}`prop-set-not-ramsey`.

(sec-end-homogeneous-sets)=
## End-homogeneous sets

In the proof of Ramsey's theorem the colour of a set does not depend on its elements other than
the least one. For uncountable sets one works in the opposite direction, and first looks for a set
on which the colour does not depend on the greatest element.

:::{prf:definition} End-homogeneous set
:label: def-end-homogeneous-set

Let $X$ be a linearly ordered set, $n\geq1$ an integer, and $c\colon[X]^{n+1}\to C$. A set $H\subseteq X$
is *end-homogeneous* for $c$ if
$$
c(s\cup\{x\})=c(s\cup\{y\})
$$
for all $s\in[H]^n$ and all $x,y\in H$ that are greater than every element of $s$.
:::

:::{prf:proposition} Properties of end-homogeneous sets
:label: prop-end-homogeneous-basic

Let $X$ be a linearly ordered set, $n\geq1$ an integer, and $c\colon[X]^{n+1}\to C$.

1. Every subset of an end-homogeneous set for $c$ is end-homogeneous for $c$.
1. Every homogeneous set for $c$ is end-homogeneous for $c$.
1. Every subset of $X$ with at most $n+1$ elements is end-homogeneous for $c$.
:::

:::{prf:proof}
(1) and (2) are clear from the definitions. (3) Let $H\subseteq X$ have at most $n+1$ elements, let
$s\in[H]^n$, and let $x,y\in H$ be greater than every element of $s$. Since $H\setminus s$ has at most one
element, $x=y$.
:::

:::{prf:lemma} From end-homogeneous to homogeneous sets
:label: lem-end-homogeneous-to-homogeneous

Let $X$ be a linearly ordered set, $n\geq1$ an integer, $c\colon[X]^{n+1}\to C$, and $H\subseteq X$ an
end-homogeneous set for $c$. Let $H'$ be the set of the elements of $H$ that are not the greatest element
of $H$. There is a colouring $d\colon[H']^n\to C$ with
$$
c(s\cup\{x\})=d(s)
$$
for every $s\in[H']^n$ and every $x\in H$ that is greater than every element of $s$. Every subset of
$H'$ that is homogeneous for $d$ is homogeneous for $c$.
:::

:::{prf:proof}
Let $s\in[H']^n$. The greatest element of $s$ is not the greatest element of $H$, so there is $x\in H$
greater than every element of $s$. Since $H$ is end-homogeneous, the colour $c(s\cup\{x\})$ is the same for
all such $x$, and we let $d(s)$ be this colour.

Let $G\subseteq H'$ be homogeneous for $d$, and let $t,t'\in[G]^{n+1}$ have greatest elements $x$ and
$x'$. Then $c(t)=d(t\setminus\{x\})=d(t'\setminus\{x'\})=c(t')$.
:::

:::{prf:theorem} Existence of end-homogeneous sets
:label: thm-end-homogeneous-sets

Let $\lambda$ be an infinite cardinal, $X$ a well-ordered set with $|X|>2^\lambda$, $C$ a set with
$|C|\leq\lambda$, $n\geq1$ an integer, and $c\colon[X]^{n+1}\to C$. There is a set $H\subseteq X$ with
$|H|=\lambda^+$ that is end-homogeneous for $c$. For $n=1$ this says that the colour of $\{x,y\}$, for
$x<y$ in $H$, depends only on $x$.
:::

:::{prf:proof}
For $Y\subseteq X$ and $x\in X$ let $Y_{<x}=\{y\in Y:y<x\}$. For $x\in X$ we define a set
$P(x)\subseteq X_{<x}$ by recursion: a point $y<x$ belongs to $P(x)$ if and only if
$$
c(s\cup\{y\})=c(s\cup\{x\})\qquad\text{for every }s\in[P(x)_{<y}]^n.
$$

*Claim 1.* If $y\in P(x)$, then $P(y)=P(x)_{<y}$. We show by induction on $z<y$ that $z\in P(y)$
if and only if $z\in P(x)$. Suppose that this holds for all elements less than $z$, and let
$Q=P(y)_{<z}=P(x)_{<z}$. If $s\in[Q]^n$, then $s\in[P(x)_{<y}]^n$, so
$c(s\cup\{y\})=c(s\cup\{x\})$ because $y\in P(x)$. Hence $c(s\cup\{z\})=c(s\cup\{y\})$ for every
$s\in[Q]^n$ if and only if $c(s\cup\{z\})=c(s\cup\{x\})$ for every $s\in[Q]^n$.

*Claim 2.* The set $P(x)$ is end-homogeneous for $c$. Indeed, let $s\in[P(x)]^n$, and let
$y\in P(x)$ be greater than every element of $s$. Then $s\in[P(x)_{<y}]^n$, so
$c(s\cup\{y\})=c(s\cup\{x\})$, which does not depend on $y$.

*Claim 3.* If $P(x)=P(y)$ and $c(s\cup\{x\})=c(s\cup\{y\})$ for every $s\in[P(x)]^n$, then $x=y$.
Otherwise let $x<y$, say. Then $c(s\cup\{x\})=c(s\cup\{y\})$ for every $s\in[P(y)_{<x}]^n$, so
$x\in P(y)=P(x)$. This is absurd, since all elements of $P(x)$ are less than $x$.

It is enough to find $x\in X$ with $|P(x)|>\lambda$. Then $P(x)$ has a subset of cardinality $\lambda^+$,
and this is end-homogeneous for $c$ by Claim 2 and {prf:ref}`prop-end-homogeneous-basic`(1). Suppose,
on the contrary, that $|P(x)|\leq\lambda$ for every $x\in X$. Let $\alpha(x)<\lambda^+$ be the order type
of $P(x)$. The order type of $P(x)\cup\{x\}$ is $\alpha(x)+1$. Let
$e_x\colon\alpha(x)+1\to P(x)\cup\{x\}$ be the isomorphism of well-ordered sets, so $e_x(\alpha(x))=x$, and
let
$$
g_x\colon[\alpha(x)+1]^{n+1}\to C,\qquad g_x(t)=c(e_x(t)).
$$

*Claim 4.* If $\alpha(x)=\alpha(y)$ and $g_x=g_y$, then $x=y$. Let $\alpha=\alpha(x)$. We show by
induction on $\xi\leq\alpha$ that $e_x(\xi)=e_y(\xi)$; for $\xi=\alpha$ this is the claim. Suppose that
$e_x(\eta)=e_y(\eta)$ for every $\eta<\xi$, and let $u=e_x(\xi)$ and $v=e_y(\xi)$. By Claim 1, or trivially if
$\xi=\alpha$, we have $P(u)=P(x)_{<u}=\{e_x(\eta):\eta<\xi\}$, and in the same way
$P(v)=\{e_y(\eta):\eta<\xi\}$. So $P(u)=P(v)$. Every $s\in[P(u)]^n$ is $e_x(t)=e_y(t)$ for some
$t\in[\xi]^n$, and
$$
c(s\cup\{u\})=g_x(t\cup\{\xi\})=g_y(t\cup\{\xi\})=c(s\cup\{v\}).
$$
Hence $u=v$ by Claim 3.

By Claim 4 the cardinality of $X$ is at most the number of the pairs $(\alpha,g)$ with $\alpha<\lambda^+$ and
$g\colon[\alpha+1]^{n+1}\to C$. For $\alpha<\lambda^+$ the set $[\alpha+1]^{n+1}$ has cardinality at most
$\lambda$ ({prf:ref}`thm-finite-sequences-cardinality`), so the number of these functions $g$ is at most
$\lambda^\lambda=2^\lambda$ ({prf:ref}`prop-infinite-cardinal-powers`(2)). Therefore
$|X|\leq\lambda^+\cdot2^\lambda=2^\lambda$, since $\lambda^+\leq2^\lambda$ by
{prf:ref}`thm-cantor-cardinality`. This contradicts $|X|>2^\lambda$.
:::

(sec-erdos-rado)=
## The Erdős–Rado theorem

:::{prf:definition} Iterated powers of two
:label: def-iterated-powers-of-two

For a cardinal $\kappa$ the cardinals $\beth_n(\kappa)$, for $n\in\mathbb{N}$, are defined by recursion:
$$
\beth_0(\kappa)=\kappa,\qquad\beth_{n+1}(\kappa)=2^{\beth_n(\kappa)}.
$$
:::

:::{prf:proposition} Iterated powers of two and beth numbers
:label: prop-iterated-powers-of-two

Let $n\in\mathbb{N}$.

1. $\kappa\leq\beth_n(\kappa)$ for every cardinal $\kappa$.
1. $\beth_n(\beth_\alpha)=\beth_{\alpha+n}$ for every ordinal $\alpha$. In particular
   $\beth_n(\aleph_0)=\beth_n$.
:::

:::{prf:proof}
Both assertions follow by induction on $n$: the first one from
$\beth_n(\kappa)<2^{\beth_n(\kappa)}=\beth_{n+1}(\kappa)$ ({prf:ref}`thm-cantor-cardinality`), and the
second one from
$\beth_{n+1}(\beth_\alpha)=2^{\beth_n(\beth_\alpha)}=2^{\beth_{\alpha+n}}=\beth_{\alpha+n+1}$. For the last
assertion take $\alpha=0$.
:::

:::{prf:theorem} Erdős–Rado theorem
:label: thm-erdos-rado

Let $\kappa$ be an infinite cardinal and $n\in\mathbb{N}$. Then
$$
\beth_n(\kappa)^+\to(\kappa^+)^{n+1}_\kappa.
$$
In particular $(2^\kappa)^+\to(\kappa^+)^2_\kappa$ and $(2^{\aleph_0})^+\to(\aleph_1)^2_{\aleph_0}$.
:::

:::{prf:proof}
By induction on $n$. For $n=0$ the relation is $\kappa^+\to(\kappa^+)^1_\kappa$, which holds by
{prf:ref}`prop-partition-relation-pigeonhole`(3).

Let $n\geq1$, and suppose that $\lambda^+\to(\kappa^+)^n_\kappa$, where
$\lambda=\beth_{n-1}(\kappa)$. Then $\lambda\geq\kappa$ by
{prf:ref}`prop-iterated-powers-of-two`(1), and $\beth_n(\kappa)^+=(2^\lambda)^+$. By
{prf:ref}`prop-partition-relation-basic`(3) we may take the well-ordered set $X=(2^\lambda)^+$.
Let $c\colon[X]^{n+1}\to C$ with $|C|\leq\kappa$. Since $|C|\leq\lambda$, there is an
end-homogeneous set $H\subseteq X$ for $c$ with $|H|=\lambda^+$
({prf:ref}`thm-end-homogeneous-sets`). Let $H'\subseteq H$ and $d\colon[H']^n\to C$ be as in
{prf:ref}`lem-end-homogeneous-to-homogeneous`. At most one element of $H$ is not in $H'$, so
$|H'|=\lambda^+$. By the induction hypothesis there is $G\subseteq H'$ with $|G|=\kappa^+$ that is
homogeneous for $d$. By the lemma, $G$ is homogeneous for $c$.

The last assertions are the case $n=1$, for an arbitrary $\kappa$ and for $\kappa=\aleph_0$.
:::

:::{prf:corollary} Erdős–Rado theorem for beth numbers
:label: cor-erdos-rado-beth

Let $\alpha$ be an ordinal and $n\in\mathbb{N}$.

1. $(\beth_{\alpha+n})^+\to((\beth_\alpha)^+)^{n+1}_{\beth_\alpha}$.
1. $\beth_{\alpha+n+1}\to((\beth_\alpha)^+)^{n+1}_{\beth_\alpha}$.
1. $\beth_{\alpha+n}\to(\beth_\alpha)^n_{\beth_\alpha}$.
:::

:::{prf:proof}
(1) is {prf:ref}`thm-erdos-rado` for $\kappa=\beth_\alpha$, by
{prf:ref}`prop-iterated-powers-of-two`(2). Since $\beth_{\alpha+n}<\beth_{\alpha+n+1}$
({prf:ref}`prop-beth-numbers`(1)), we have $(\beth_{\alpha+n})^+\leq\beth_{\alpha+n+1}$, and (2)
follows from (1) and {prf:ref}`prop-partition-relation-basic`(2). For $n=0$ the relation (3) holds
by {prf:ref}`prop-partition-relation-basic`(5). For $n\geq1$ it follows from (2), with $n-1$ in place
of $n$, and {prf:ref}`prop-partition-relation-basic`(2).
:::

(sec-partition-relations-fail)=
## Relations that fail

:::{prf:proposition} Colourings without large homogeneous sets
:label: prop-partition-relation-power-fails

Let $\kappa$ be an infinite cardinal.

1. $2^\kappa\not\to(3)^2_\kappa$.
1. $2^\kappa\not\to(\kappa^+)^2_2$.
1. $\kappa^+\not\to(\kappa^+)^2_2$. In particular $\aleph_1\not\to(\aleph_1)^2_2$.

By (1) and (2) the cardinal $(2^\kappa)^+$ in the relation $(2^\kappa)^+\to(\kappa^+)^2_\kappa$ cannot be
replaced by $2^\kappa$, even if there are only two colours.
:::

:::{prf:proof}
Let $P$ be the set of the functions $\kappa\to\{0,1\}$, so that $|P|=2^\kappa$. For distinct $f,g\in P$ let
$\Delta(f,g)$ be the least $\xi<\kappa$ with $f(\xi)\neq g(\xi)$.

(1) Colour $\{f,g\}$ with $\Delta(f,g)$. If $\{f,g,h\}\in[P]^3$ were homogeneous, with colour
$\xi$, then $f(\xi)$, $g(\xi)$, and $h(\xi)$ would be three distinct elements of $\{0,1\}$.

(2) For distinct $f,g\in P$ let $f<g$ if $f(\xi)<g(\xi)$ for $\xi=\Delta(f,g)$. This is a linear
order on $P$, the lexicographic order. Let $\prec$ be a well-order on $P$
({prf:ref}`thm-well-ordering`). Colour $\{f,g\}$ with $0$ if the two orders agree on $f$ and $g$,
and with $1$ otherwise. Suppose that there is a homogeneous set of cardinality $\kappa^+$. It has
a subset $\{f_\xi:\xi<\kappa^+\}$ with $f_\xi\prec f_\eta$ for $\xi<\eta$. If the colour is $0$,
then $f_\xi<f_\eta$ for all $\xi<\eta$; if it is $1$, then $f_\eta<f_\xi$ for all $\xi<\eta$. In
the second case we exchange the values $0$ and $1$ of all functions, which reverses the
lexicographic order. So we may suppose that $f_\xi<f_\eta$ for all $\xi<\eta<\kappa^+$.

For $\gamma\leq\kappa$ let $T_\gamma=\{f_\xi|\gamma:\xi<\kappa^+\}$ be the set of the restrictions
to $\gamma$. Let $\gamma\leq\kappa$ be least with $|T_\gamma|=\kappa^+$; it exists, since
$|T_\kappa|=\kappa^+$. Choosing one index for each element of $T_\gamma$ and enumerating the
chosen indices in increasing order, we may suppose that the restrictions $f_\xi|\gamma$ are
pairwise distinct. So $\Delta(f_\xi,f_{\xi+1})<\gamma$ for every $\xi<\kappa^+$. Since
$|\gamma|\leq\kappa$, by {prf:ref}`prop-partition-relation-pigeonhole`(3) there are
$\delta<\gamma$ and a set $S\subseteq\kappa^+$ with $|S|=\kappa^+$ such that
$\Delta(f_\xi,f_{\xi+1})=\delta$ for every $\xi\in S$. Then $f_\xi(\delta)=0$ and
$f_{\xi+1}(\delta)=1$ for $\xi\in S$, because $f_\xi<f_{\xi+1}$.

Let $\xi<\eta$ be in $S$. If $f_\xi|\delta=f_\eta|\delta$, then
$f_{\xi+1}|\delta=f_\xi|\delta=f_\eta|\delta$, and $f_\eta(\delta)=0<1=f_{\xi+1}(\delta)$, so
$f_\eta<f_{\xi+1}$. But $\xi+1\leq\eta$, so $f_{\xi+1}\leq f_\eta$, which is a contradiction.
Hence the restrictions $f_\xi|\delta$, for $\xi\in S$, are pairwise distinct, and
$|T_\delta|=\kappa^+$. This contradicts the choice of $\gamma$.

(3) Since $\kappa^+\leq2^\kappa$ ({prf:ref}`thm-cantor-cardinality`), the relation
$\kappa^+\to(\kappa^+)^2_2$ would imply $2^\kappa\to(\kappa^+)^2_2$
({prf:ref}`prop-partition-relation-basic`(2)), against (2).
:::

% history

Ramsey proved {prf:ref}`thm-ramsey-infinite` in a paper read in 1928 and published in 1930, for
any finite number of colours, before a theorem about finite sets that he needed for a decision
problem of logic (p. 264 and Theorem A of {cite}`Ramsey1930`). In 1933 Sierpiński answered a
question of Knaster with a symmetric relation on the countable ordinals such that every
uncountable set of countable ordinals has two distinct elements that are related and two that are
not; the relation compares the order of the ordinals with the order of real numbers attached to
them (pp. 285 and 286 of {cite}`Sierpinski1933`). This is $\aleph_1\not\to(\aleph_1)^2_2$. Jech
credits $2^\kappa\not\to(\kappa^+)^2_2$ to that paper (Lemma 9.4 and p. 123 of {cite}`Jech2003`).
Erdős, Hajnal, and Rado credit to it the case $\kappa=\aleph_0$, and report that Kurepa proved the
relation for every infinite $\kappa$, independently and somewhat later (p. 93 of
{cite}`ErdosHajnalRado1965`). It is in a paper of Kurepa of 1959 on the cardinality of a graph in
terms of its chains and antichains (§8.6, pp. 196–197 of {cite}`Kurepa1959`). Erdős and Rado had
published $\kappa^+\not\to(\kappa^+)^2_2$ for every infinite $\kappa$ in 1953, with a bound for one
of the two colours that may be smaller, in a part of their paper that assumes the generalized
continuum hypothesis (p. 437 of {cite}`ErdosRado1953`). They stated the same relation without this
hypothesis in 1956 (Theorem 7(ii) of {cite}`ErdosRado1956`).

Erdős proved the relation $(2^\kappa)^+\to(\kappa^+)^2_\kappa$ in 1942, in the language of
complete graphs that are split into subgraphs. He remarked that it is the best possible, because
the complete graph with $2^\kappa$ points is the union of $\kappa$ graphs without triangles
(Theorem I and p. 364 of {cite}`Erdos1942`). Erdős and Rado introduced the arrow notation in 1953,
for pairs and two colours, as an abbreviation (§3, p. 428 of {cite}`ErdosRado1953`); Hajnal and
Larson credit its invention to Rado (p. 130 of {cite}`HajnalLarson2010`). They extended it to all
finite exponents and to any number of colours in 1956, in a general theory for order types as well
as for cardinals (pp. 429 and 430 of {cite}`ErdosRado1956`). There they deduced the relation for
pairs again from a theorem that raises the exponent by one, from which the relations for all
exponents follow (Theorems 4 and 39 of {cite}`ErdosRado1956`). According to Erdős, Hajnal, and
Rado, Kurepa found relations of this kind independently and at about the same time (p. 93 of
{cite}`ErdosHajnalRado1965`). His paper of 1959 has the theorem for all exponents, with iterated
powers, and a proof that also attaches to every point a sequence of earlier points (Theorems 8.4
and 9.5 of {cite}`Kurepa1959`).

Jech reports that Erdős and Rado proved that the relation
$(\beth_n)^+\to(\aleph_1)^{n+1}_{\aleph_0}$ is the best possible for every $n$ (p. 111 of
{cite}`Jech2003`). Kurepa, who had it from Erdős, credits to Hajnal a proof of 1959 that the bound
is the best possible for every exponent (p. 198 of {cite}`Kurepa1959`).

The proof of {prf:ref}`thm-end-homogeneous-sets` is that of Erdős and Rado in the form given to it
in Tau Ceti. They attach to every point an increasing sequence of points that ends with it, and
show that the point is determined by the length of the sequence and the colours along it (p. 469
of {cite}`ErdosRado1956`). Hajnal and Larson, who call a colouring of this kind endhomogeneous,
arrange the points in a tree for the same purpose (Definition 2.1 and Theorem 2.5 of
{cite}`HajnalLarson2010`). Kunen proves $(2^{\aleph_0})^+\to(\aleph_1)^2_{\aleph_0}$ with
elementary submodels, and mentions a model-theoretic argument of Simpson of 1970 (Lemma III.8.11
and p. 238 of {cite}`Kunen2011`). The proof of {prf:ref}`prop-partition-relation-power-fails` is
that of Jech (Lemmas 9.3 to 9.5 of {cite}`Jech2003`).

% formalisation-note

The definitions, the Erdős–Rado theorem, and the results that lead to it are formalised in Tau
Ceti by the Tau Ceti contributors, in the files `Basic.lean`, `Pigeonhole.lean`,
`EndHomogeneous.lean`, and `ErdosRado.lean` of the folder `TauCeti/SetTheory/Cardinal/Partition`;
the iterated powers of two are in the file `Beth.lean` of the folder `TauCeti/SetTheory/Cardinal`.
There a colouring is a function on the increasing $n$-tuples of a linearly ordered set, and the
file `Basic.lean` shows that this is the same as colouring the subsets with $n$ elements.
{prf:ref}`lem-end-homogeneous-to-homogeneous`, Ramsey's theorem for infinite sets, and
{prf:ref}`prop-partition-relation-power-fails` are not among the public statements of these files.
