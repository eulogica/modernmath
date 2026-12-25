(sec-perfect-sets)=
# Perfect sets and the Cantor set

A perfect set is a closed set without isolated points. Such a set can be split
again and again into smaller perfect sets, and in a complete metric space the
splitting builds a copy of the Cantor space $2^{\mathbb{N}}$ inside every nonempty
perfect set ({prf:ref}`thm-perfect-cantor`). In the other direction, every
closed subset of a second countable space is the union of a countable set and a
perfect set ({prf:ref}`thm-cantor-bendixson-second-countable`), and in a
Polish space this decomposition is unique, the Cantor–Bendixson theorem
({prf:ref}`thm-cantor-bendixson` and {prf:ref}`rem-cantor-bendixson-history`).
Together they show that an uncountable closed subset of a Polish space contains a
copy of $2^{\mathbb{N}}$ and so has the cardinality of the continuum
({prf:ref}`cor-uncountable-polish`). This page sets out accumulation and
isolated points ({prf:ref}`def-accumulation-point`), preperfect and perfect
sets and perfect spaces ({prf:ref}`def-preperfect`
and {prf:ref}`def-perfect-set`, {prf:ref}`prop-preperfect-basic`
and {prf:ref}`prop-perfect-space`, and {prf:ref}`thm-preperfect-iff-perfect-closure`),
the splitting of perfect sets ({prf:ref}`lem-perfect-splitting`
and {prf:ref}`lem-perfect-small-diam-splitting`), the schemes of sets indexed by
finite sequences and the maps they induce ({prf:ref}`def-scheme`
and {prf:ref}`def-induced-map` and {prf:ref}`prop-induced-map`), and the
ternary Cantor set, which is homeomorphic to the Cantor space
({prf:ref}`def-cantor-set`, {prf:ref}`prop-cantor-set-basic`, and
{prf:ref}`thm-cantor-set-ternary` and {prf:ref}`thm-cantor-set-homeomorphic`), as
the Cantor space is to its own countable power
({prf:ref}`prop-cantor-space-power`). Every nonempty compact metrizable
space is a continuous image of the Cantor space, by the
Hausdorff–Alexandroff theorem ({prf:ref}`thm-hausdorff-alexandroff`).

On this page no separation axiom is assumed unless it is stated. A set is
*countable* if it is finite or countably infinite. For a subset $A$ of a
topological space, $\overline{A}$ is its closure, and a *neighbourhood* of a
point $x$ is a set that contains an open set containing $x$. For a set $\beta$,
$\beta^{\mathbb{N}}$ is the set of sequences $x=(x(0),x(1),\dots)$ of elements of
$\beta$ and $\beta^{<\mathbb{N}}$ the set of finite sequences
$s=(s(0),\dots,s(n-1))$ of elements of $\beta$, of length $n\geq0$; for
$s\in\beta^{<\mathbb{N}}$ and $a\in\beta$, $s^\frown a$ is $s$ followed by $a$, and
for $x\in\beta^{\mathbb{N}}$ and $n\in\mathbb{N}$,
$x|n=(x(0),\dots,x(n-1))$. When $\beta$ carries the discrete topology,
$\beta^{\mathbb{N}}$ carries the product topology, in which the sets
$\{y\in\beta^{\mathbb{N}}:y|n=s\}$, for $s\in\beta^{<\mathbb{N}}$ of length $n$,
are open. With $2=\{0,1\}$, $2^{\mathbb{N}}$ is the Cantor space
({prf:ref}`ex-polish-spaces`). The *diameter* of a subset $A$ of a metric
space $(X,d)$ is $\operatorname{diam}(A)=\sup\{d(x,y):x,y\in A\}\in[0,\infty]$, with
$\operatorname{diam}(\emptyset)=0$ ({prf:ref}`def-bounded-set`).

(sec-accumulation-points)=
## Accumulation points and perfect sets

:::{prf:definition} Accumulation point, isolated point
:label: def-accumulation-point

Let $X$ be a topological space, $C\subseteq X$, and $x\in X$. The point $x$ is an
*accumulation point* of $C$ if every neighbourhood of $x$ contains a point of
$C$ different from $x$. The point $x$ is *isolated* in $X$ if $\{x\}$ is open. A point of $X$ that is not isolated is a
*limit point* of $X$; thus $x$ is a limit point of $X$ if and only if it is an
accumulation point of $X$, that is, every neighbourhood of $x$ contains a point
different from $x$.
:::

:::{prf:definition} Preperfect set
:label: def-preperfect

A subset $C$ of a topological space $X$ is *preperfect*, or
*dense-in-itself*, if every point of $C$ is an accumulation point of $C$.
Equivalently, every point of $C$ is a limit point of the space $C$ with the
relative topology, since the neighbourhoods of a point $x\in C$ in $C$ are the
sets $U\cap C$ with $U$ a neighbourhood of $x$ in $X$. The empty set is
preperfect.
:::

:::{prf:definition} Perfect set, perfect space
:label: def-perfect-set

A subset $C$ of a topological space $X$ is *perfect* if it is closed and
preperfect, that is, closed and without isolated points in the relative topology. The space $X$ is *perfect* if $X$ is a
perfect subset of itself, that is, if no point of $X$ is isolated. The empty set
is perfect: a perfect set is not required to be nonempty.
:::

:::{prf:proposition}
:label: prop-preperfect-basic

Let $X$ be a topological space and $C\subseteq X$.

1. If $x$ is an accumulation point of $C$ and $U$ is a neighbourhood of $x$,
   then $x$ is an accumulation point of $U\cap C$.
1. If $C$ is preperfect and $U\subseteq X$ is open, then $U\cap C$ is
   preperfect.
1. If $C$ is preperfect, then $\overline{C}$ is perfect.
1. If $C$ is perfect, $U\subseteq X$ is open, and $U\cap C\neq\emptyset$, then
   $\overline{U\cap C}$ is a nonempty perfect subset of $C$.
:::

:::{prf:proof}
(1) If $V$ is a neighbourhood of $x$, so is $V\cap U$, which therefore contains a
point $y\in C$ with $y\neq x$; this $y$ lies in $V$ and in $U\cap C$.
(2) Every $x\in U\cap C$ is an accumulation point of $C$, and $U$ is a
neighbourhood of $x$, so $x$ is an accumulation point of $U\cap C$ by (1).
(3) $\overline{C}$ is closed. Let $x\in\overline{C}$ and let $V$ be an open
neighbourhood of $x$. If $x\in C$, then $V$ contains a point $y\neq x$ of
$C\subseteq\overline{C}$. If $x\notin C$, then $V$ meets $C$, as
$x\in\overline{C}$, in a point $y$, which differs from $x$ and lies in
$\overline{C}$. So $x$ is an accumulation point of $\overline{C}$.
(4) $U\cap C$ is preperfect by (2), so $\overline{U\cap C}$ is perfect by (3); it
contains the nonempty set $U\cap C$, and it is contained in $C$, since $C$ is
closed.
:::

:::{prf:theorem}
:label: thm-preperfect-iff-perfect-closure

Let $X$ be a topological space in which every point is closed (a $T_1$ space). A
subset $C\subseteq X$ is preperfect if and only if $\overline{C}$ is perfect.
:::

:::{prf:proof}
If $C$ is preperfect, $\overline{C}$ is perfect by
{prf:ref}`prop-preperfect-basic`(3). Conversely, suppose that
$\overline{C}$ is perfect, and let $x\in C$ and $V$ be an open neighbourhood of
$x$. As $x\in\overline{C}$, there is $y\in V\cap\overline{C}$ with $y\neq x$. The
set $V\setminus\{x\}$ is open, since $\{x\}$ is closed, and it contains the point
$y$ of $\overline{C}$, so it meets $C$. Hence $V$ contains a point of $C$
different from $x$, and $x$ is an accumulation point of $C$.
:::

:::{prf:proposition}
:label: prop-perfect-space

Let $X$ be a topological space.

1. If $X$ is perfect, every open subset of $X$ is preperfect, and the closure
   of every open subset of $X$ is perfect.
1. Suppose that every point of $X$ is closed. If $U\subseteq X$ has at least two
   points and is connected in the relative topology (it is not the union of two
   disjoint nonempty relatively open subsets), then $U$ is preperfect. In
   particular, if $X$ is connected and has at least two points, then $X$ is
   perfect.
:::

:::{prf:proof}
(1) $X$ is preperfect, so $U=U\cap X$ is preperfect for every open $U$, by
{prf:ref}`prop-preperfect-basic`(2), and $\overline{U}$ is perfect by
{prf:ref}`prop-preperfect-basic`(3).
(2) Let $x\in U$. The sets $\{x\}$ and $\overline{U\setminus\{x\}}$ are closed in
$X$ and their union contains $U$. Both meet $U$: the first at $x$, the second at
any point of $U$ other than $x$. Since $U$ is connected, their traces on $U$ are
not disjoint, so $x\in\overline{U\setminus\{x\}}$: every neighbourhood of $x$
meets $U$ in a point different from $x$, and $x$ is an accumulation point of
$U$. For $U=X$ this says that $X$ is perfect.
:::

(sec-perfect-splitting-schemes)=
## Splitting and schemes

:::{prf:lemma}
:label: lem-perfect-splitting

Let $X$ be a topological space in which any two distinct points have
neighbourhoods with disjoint closures (a $T_{2\frac12}$, or Urysohn, space). If
$C\subseteq X$ is a nonempty perfect set, there are nonempty perfect sets
$C_0,C_1\subseteq C$ with $C_0\cap C_1=\emptyset$.
:::

:::{prf:proof}
Let $y\in C$. As $y$ is an accumulation point of $C$ and $X$ is a neighbourhood of
$y$, there is $x\in C$ with $x\neq y$. Take neighbourhoods of $x$ and $y$ with
disjoint closures, and let $U$ and $V$ be their interiors: open sets containing
$x$ and $y$ with $\overline{U}\cap\overline{V}=\emptyset$. Put
$C_0=\overline{U\cap C}$ and $C_1=\overline{V\cap C}$. By
{prf:ref}`prop-preperfect-basic`(4) these are nonempty perfect subsets of
$C$, and $C_0\cap C_1\subseteq\overline{U}\cap\overline{V}=\emptyset$.
:::

:::{prf:lemma}
:label: lem-perfect-small-diam-splitting

Let $(X,d)$ be a metric space, $C\subseteq X$ a nonempty perfect set, and
$\varepsilon>0$. There are nonempty perfect sets $C_0,C_1\subseteq C$ with
$C_0\cap C_1=\emptyset$ and $\operatorname{diam}(C_0),\operatorname{diam}(C_1)\leq
\varepsilon$.
:::

:::{prf:proof}
A metric space is a $T_{2\frac12}$ space: if $x\neq y$ and $r=d(x,y)/3$, the
closures of the open balls $B(x,r)$ and $B(y,r)$ lie in the closed balls of radius
$r$ about $x$ and $y$, which are disjoint. {prf:ref}`lem-perfect-splitting` gives
disjoint nonempty perfect sets $D_0,D_1\subseteq C$. Choose $x_i\in D_i$ and put
$C_i=\overline{B(x_i,\varepsilon/2)\cap D_i}$ for $i\in\{0,1\}$. By
{prf:ref}`prop-preperfect-basic`(4), $C_i$ is a nonempty perfect subset of
$D_i\subseteq C$, so $C_0\cap C_1\subseteq D_0\cap D_1=\emptyset$, and
$\operatorname{diam}(C_i)=\operatorname{diam}(B(x_i,\varepsilon/2)\cap D_i)\leq
\varepsilon$, as a set and its closure have the same diameter.
:::

:::{prf:definition} Scheme
:label: def-scheme

Let $\beta$ and $X$ be sets. A *$\beta$-scheme* on $X$ is a family
$(A_s)_{s\in\beta^{<\mathbb{N}}}$ of subsets of $X$; the sets $A_{s^\frown a}$, for
$a\in\beta$, are the *children* of $A_s$. The scheme is

1. *antitone* if $A_{s^\frown a}\subseteq A_s$ for all
   $s\in\beta^{<\mathbb{N}}$ and $a\in\beta$;
1. *disjoint* if $A_{s^\frown a}\cap A_{s^\frown b}=\emptyset$ for all
   $s\in\beta^{<\mathbb{N}}$ and all $a\neq b$ in $\beta$;
1. when $X$ is a topological space, *closure-antitone* if
   $\overline{A_{s^\frown a}}\subseteq A_s$ for all $s\in\beta^{<\mathbb{N}}$ and
   $a\in\beta$;
1. when $(X,d)$ is a metric space, of *vanishing diameter* if
   $\lim_{n\to\infty}\operatorname{diam}(A_{x|n})=0$ for every
   $x\in\beta^{\mathbb{N}}$.

A disjoint antitone $2$-scheme is a *Cantor scheme*, and a disjoint antitone
$\mathbb{N}$-scheme a *Lusin scheme*.
:::

:::{prf:definition} Induced map of a scheme
:label: def-induced-map

Let $(A_s)_{s\in\beta^{<\mathbb{N}}}$ be a $\beta$-scheme on a set $X$. Its
*domain* is the set
$$
D=\Bigl\{x\in\beta^{\mathbb{N}}:\bigcap_{n\in\mathbb{N}}A_{x|n}\neq\emptyset\Bigr\},
$$
and its *induced map* $f\colon D\to X$ assigns to each $x\in D$ a point
$f(x)\in\bigcap_nA_{x|n}$, chosen once and for all. Thus $f(x)\in A_{x|n}$ for all
$x\in D$ and $n\in\mathbb{N}$. When $(X,d)$ is a metric space and the scheme has
vanishing diameter, $\bigcap_nA_{x|n}=\{f(x)\}$ for every $x\in D$, since the
intersection has diameter at most $\operatorname{diam}(A_{x|n})$ for every $n$; in
this case $f$ is the associated map.
:::

:::{prf:proposition}
:label: prop-induced-map

Let $(A_s)_{s\in\beta^{<\mathbb{N}}}$ be a $\beta$-scheme on a set $X$, with domain
$D$ and induced map $f\colon D\to X$.

1. If $X$ is a topological space, a closure-antitone scheme is antitone, and an
   antitone scheme of closed sets is closure-antitone.
1. If the scheme is disjoint, $f$ is injective.
1. If $(X,d)$ is a metric space, $\beta$ has the discrete topology, $D$ has the
   relative topology of $\beta^{\mathbb{N}}$, and the scheme has vanishing diameter,
   then $f$ is continuous.
1. If $(X,d)$ is a complete metric space and the scheme is closure-antitone, has
   vanishing diameter, and consists of nonempty sets, then $D=\beta^{\mathbb{N}}$.
:::

:::{prf:proof}
(1) $A_{s^\frown a}\subseteq\overline{A_{s^\frown a}}$; and if $A_{s^\frown a}$ is
closed, $\overline{A_{s^\frown a}}=A_{s^\frown a}$.
(2) Let $x\neq y$ in $D$, let $n$ be least with $x(n)\neq y(n)$, and put
$s=x|n=y|n$. Then $f(x)\in A_{x|n+1}=A_{s^\frown x(n)}$ and
$f(y)\in A_{s^\frown y(n)}$, which are disjoint, so $f(x)\neq f(y)$.
(3) Let $x\in D$ and $\varepsilon>0$, and choose $n$ with
$\operatorname{diam}(A_{x|n})<\varepsilon$. The set $N=\{y\in D:y|n=x|n\}$ is an
open neighbourhood of $x$ in $D$, and for $y\in N$ both $f(y)$ and $f(x)$ lie in
$A_{y|n}=A_{x|n}$, so $d(f(y),f(x))<\varepsilon$.
(4) Let $x\in\beta^{\mathbb{N}}$ and choose $u_n\in A_{x|n}$ for each $n$. By (1)
the scheme is antitone, so $u_m\in A_{x|n}$ whenever $m\geq n$. Given
$\varepsilon>0$, choose $n$ with $\operatorname{diam}(A_{x|n})<\varepsilon$; then
$d(u_m,u_{m'})<\varepsilon$ for $m,m'\geq n$. So $(u_n)$ is a Cauchy sequence,
with a limit $u$. For each $n$, $u_m\in A_{x|n+1}$ for $m\geq n+1$, so
$u\in\overline{A_{x|n+1}}\subseteq A_{x|n}$. Hence $u\in\bigcap_nA_{x|n}$ and
$x\in D$.
:::

By {prf:ref}`prop-induced-map`(2) and (3) the induced map of a Lusin scheme of vanishing
diameter is continuous and injective; the injectivity needs only that
the scheme is disjoint.

:::{prf:theorem}
:label: thm-perfect-cantor

Let $X$ be a completely metrizable space and $C\subseteq X$ a nonempty perfect
set. There is a continuous injection $f\colon2^{\mathbb{N}}\to X$ with
$f(2^{\mathbb{N}})\subseteq C$, and every continuous injection
$f\colon2^{\mathbb{N}}\to X$ is a homeomorphism of $2^{\mathbb{N}}$ onto the closed
set $f(2^{\mathbb{N}})$. In particular, every nonempty perfect Polish space
contains a homeomorphic copy of $2^{\mathbb{N}}$.
:::

:::{prf:proof}
Fix a compatible complete metric $d$ on $X$. Define a $2$-scheme
$(C_s)_{s\in2^{<\mathbb{N}}}$ of nonempty perfect sets by induction on the length
of $s$: $C_{()}=C$, and if $C_s$ is defined and $s$ has length $n$, let
$C_{s^\frown0}$ and $C_{s^\frown1}$ be disjoint nonempty perfect subsets of $C_s$
of diameter at most $2^{-n-1}$, given by
{prf:ref}`lem-perfect-small-diam-splitting`. The scheme is antitone and consists
of closed sets, so it is closure-antitone
({prf:ref}`prop-induced-map`(1)); it is disjoint; and it has vanishing
diameter, as $\operatorname{diam}(C_{x|n})\leq2^{-n}$ for $n\geq1$. By
{prf:ref}`prop-induced-map`(4) its domain is $2^{\mathbb{N}}$, and by
{prf:ref}`prop-induced-map`(2) and (3) its induced map
$f\colon2^{\mathbb{N}}\to X$ is a continuous injection, with
$f(x)\in C_{x|0}=C$ for every $x$.
The space $2^{\mathbb{N}}$ is compact and $X$ is
Hausdorff, so a continuous injection $f\colon2^{\mathbb{N}}\to X$ is a
homeomorphism onto its image, which is compact and hence closed. The last assertion is the case $C=X$.
:::

(sec-cantor-bendixson-perfect-sets)=
## The Cantor–Bendixson theorem

:::{prf:theorem} Cantor–Bendixson theorem in second countable spaces
:label: thm-cantor-bendixson-second-countable

Let $X$ be a second countable topological space (one with a countable basis of
open sets) and $F\subseteq X$ a closed set. There are a countable set $V$ and a
perfect set $D$ with $F=V\cup D$.
:::

:::{prf:proof}
Let
$(U_n)_{n\in\mathbb{N}}$ be a countable basis of $X$, let $W$ be the union of the
sets $U_n$ for which $U_n\cap F$ is countable, and put $V=W\cap F$ and
$D=F\setminus W$. Then $V$ is a countable union of countable sets, hence
countable; $D$ is closed, as $W$ is open; and $F=V\cup D$. To see that $D$ is
preperfect, let $x\in D$ and let $E$ be a neighbourhood of $x$. If $E\cap D$ were
countable, take $n$ with $x\in U_n\subseteq E$: then
$U_n\cap F\subseteq(E\cap D)\cup V$ would be countable, so $U_n\subseteq W$ and
$x\in W$, contradicting $x\in D$. So $E\cap D$ is uncountable, and it contains a
point different from $x$.
:::

:::{prf:corollary}
:label: cor-perfect-subset-closed

Let $X$ be a second countable topological space and $F\subseteq X$ an uncountable
closed set. Then $F$ contains a nonempty perfect set.
:::

:::{prf:proof}
By {prf:ref}`thm-cantor-bendixson-second-countable`, $F=V\cup D$ with $V$
countable and $D$ perfect. Then $D\subseteq F$, and $D\neq\emptyset$, since
otherwise $F=V$ would be countable.
:::

:::{prf:theorem} Cantor–Bendixson theorem
:label: thm-cantor-bendixson

Let $X$ be a Polish space. There are a perfect set $P\subseteq X$ and a countable
open set $C\subseteq X$ with $X=P\cup C$ and $P\cap C=\emptyset$, and they are
unique.
:::

:::{prf:proof}
A separable metrizable space is second countable, so
{prf:ref}`thm-cantor-bendixson-second-countable`, applied to $F=X$, gives a
countable set $V$ and a perfect set $D$ with $X=V\cup D$. Put $P=D$ and
$C=X\setminus D$: then $C$ is open, as $D$ is closed, and countable, as
$C\subseteq V$.

For uniqueness, let also $X=P_1\cup C_1$ with $P_1$ perfect, $C_1$ countable and
open, and $P_1\cap C_1=\emptyset$. Suppose that some $y\in P_1$ is not in $P$, so
that $y\in C$. The set $Y=C\cap P_1$ is preperfect
({prf:ref}`prop-preperfect-basic`(2)) and nonempty. It is open in $P_1$,
which is closed in $X$ and hence Polish ({prf:ref}`prop-polish-operations`);
an open set is a $G_\delta$ set ({prf:ref}`prop-gdelta-operations`), so $Y$
is Polish by {prf:ref}`thm-gdelta-polish`. Thus $Y$, with the relative
topology, is a nonempty perfect Polish space, and by
{prf:ref}`thm-perfect-cantor` it contains a homeomorphic copy of the
uncountable set $2^{\mathbb{N}}$; but $Y\subseteq C$ is countable. Hence
$P_1\subseteq P$, and by symmetry $P\subseteq P_1$. So $P=P_1$ and
$C=X\setminus P=X\setminus P_1=C_1$.
:::

:::{prf:remark}
:label: rem-cantor-bendixson-history

For derived sets the theorem takes the following form. If $P$ is a set of points of a
Euclidean space whose derived set $P'$ (the set of accumulation points of $P$) is
uncountable, then $P'$ can be written in exactly one way as the union $P'=R\cup S$ of
disjoint sets, where
$S$ is perfect and $R$ is countable.
:::

:::{prf:corollary}
:label: cor-uncountable-polish

Let $X$ be a Polish space and $F\subseteq X$ an uncountable closed set. Then $F$
contains a homeomorphic copy of $2^{\mathbb{N}}$. In particular, every uncountable
Polish space contains a homeomorphic copy of $2^{\mathbb{N}}$, and so has
cardinality $2^{\aleph_0}$.
:::

:::{prf:proof}
The space $X$ is second countable, so $F$ contains
a nonempty perfect set $D$ by {prf:ref}`cor-perfect-subset-closed`. By
{prf:ref}`thm-perfect-cantor` there is a continuous injection
$f\colon2^{\mathbb{N}}\to X$ with $f(2^{\mathbb{N}})\subseteq D\subseteq F$, and $f$
is a homeomorphism onto its image. If $X$ is uncountable, taking $F=X$ shows that
$X$ has cardinality at least $2^{\aleph_0}$; and $X$ is a continuous image of
$\mathbb{N}^{\mathbb{N}}$ ({prf:ref}`thm-baire-space-surjection`), a set of
cardinality $\aleph_0^{\aleph_0}=2^{\aleph_0}$, so it has cardinality at most
$2^{\aleph_0}$.
:::

(sec-cantor-set)=
## The Cantor set

:::{prf:definition} Cantor set
:label: def-cantor-set

The *pre-Cantor sets* $C_n\subseteq\mathbb{R}$, for $n\in\mathbb{N}$, are
defined by $C_0=[0,1]$ and
$$
C_{n+1}=\Bigl\{\frac{x}{3}:x\in C_n\Bigr\}\cup\Bigl\{\frac{2+x}{3}:x\in C_n\Bigr\}.
$$
The (ternary) *Cantor set* is $C=\bigcap_{n\in\mathbb{N}}C_n$, with the
relative topology of $\mathbb{R}$.
:::

:::{prf:proposition}
:label: prop-cantor-set-basic

1. For every $n$, $C_{n+1}\subseteq C_n\subseteq[0,1]$ and $C_n$ is closed.
1. The Cantor set $C$ is a closed and compact subset of $[0,1]$.
1. $C=\{x/3:x\in C\}\cup\{(2+x)/3:x\in C\}$.
1. The points $0$ and $1/4$ belong to $C$.
:::

:::{prf:proof}
(1) If $x\in[0,1]$, then $x/3$ and $(2+x)/3$ lie in $[0,1]$, so $C_n\subseteq[0,1]$
for every $n$ by induction. Then $C_1\subseteq C_0$, and if
$C_{n+1}\subseteq C_n$, applying the two maps gives $C_{n+2}\subseteq C_{n+1}$.
The maps $x\mapsto x/3$ and $x\mapsto(2+x)/3$ are homeomorphisms of $\mathbb{R}$,
so they send closed sets to closed sets, and $C_n$ is closed by induction.
(2) $C$ is an intersection of closed subsets of $[0,1]$, so it is closed and
bounded, hence compact.
(3) If $x\in C$, then $x/3\in[0,1]=C_0$ and $x/3\in C_{n+1}$ for every $n$, so
$x/3\in C$, and likewise $(2+x)/3\in C$. Conversely, let $y\in C$. If
$y\leq1/3$, then for every $n$ the point $y$ of
$C_{n+1}$ is not in $\{(2+x)/3:x\in C_n\}\subseteq[2/3,1]$, so $3y\in C_n$; hence
$3y\in C$ and $y=(3y)/3$. If $y>1/3$, then likewise $y$ is not in
$\{x/3:x\in C_n\}\subseteq[0,1/3]$, so $3y-2\in C_n$ for every $n$, and
$y=(2+(3y-2))/3$ with $3y-2\in C$.
(4) By induction, $0\in C_n$ (as $0=0/3$) and $1/4,3/4\in C_n$ (as
$1/4=(3/4)/3$ and $3/4=(2+1/4)/3$) for every $n$.
:::

:::{prf:theorem}
:label: thm-cantor-set-ternary

For a sequence $a=(a_i)_{i\in\mathbb{N}}$ of digits $a_i\in\{0,1,2\}$, put
$\langle a\rangle=\sum_{i=0}^{\infty}a_i3^{-(i+1)}$. A real number $x$ belongs to
the Cantor set $C$ if and only if $x=\langle a\rangle$ for a sequence $a$ of digits
in $\{0,2\}$, and this sequence is unique. Elsewhere the Cantor set is defined by these expansions.
:::

:::{prf:proof}
Let $a$ be a sequence of digits in $\{0,2\}$, and write $a'=(a_1,a_2,\dots)$, so
that $\langle a\rangle=(a_0+\langle a'\rangle)/3$. We show by induction on $n$ that
$\langle b\rangle\in C_n$ for every sequence $b$ of digits in $\{0,2\}$. For $n=0$,
$0\leq\langle b\rangle\leq\sum_i2\cdot3^{-(i+1)}=1$. If the claim holds for $n$,
then $\langle a'\rangle\in C_n$, so $\langle a\rangle$, which is
$\langle a'\rangle/3$ or $(2+\langle a'\rangle)/3$, lies in $C_{n+1}$. Hence
$\langle a\rangle\in C$.

Conversely, let $x\in C$. Define $x_0=x$ and, for each $k$: if $x_k\leq1/3$, put
$a_k=0$ and $x_{k+1}=3x_k$; otherwise put $a_k=2$ and $x_{k+1}=3x_k-2$. By
{prf:ref}`prop-cantor-set-basic`(3) and its proof, every $x_k$ lies in
$C\subseteq[0,1]$. By induction,
$x=\sum_{i<n}a_i3^{-(i+1)}+3^{-n}x_n$ for every $n$, and $0\leq x_n\leq1$, so
$x=\langle a\rangle$.

For uniqueness, let $a\neq b$ be sequences of digits in $\{0,2\}$, let $n$ be least
with $a_n\neq b_n$, and say $a_n=0$ and $b_n=2$. Then
$$
\langle a\rangle-\langle b\rangle=-2\cdot3^{-(n+1)}+\sum_{i>n}(a_i-b_i)3^{-(i+1)}
\leq-2\cdot3^{-(n+1)}+\sum_{i>n}2\cdot3^{-(i+1)}=-3^{-(n+1)}<0,
$$
so $\langle a\rangle\neq\langle b\rangle$.
:::

:::{prf:theorem}
:label: thm-cantor-set-homeomorphic

The map $h\colon2^{\mathbb{N}}\to C$,
$h(y)=\sum_{i=0}^{\infty}2y(i)3^{-(i+1)}$, is a homeomorphism of the Cantor space
onto the Cantor set.
:::

:::{prf:proof}
The map $y\mapsto(2y(i))_{i\in\mathbb{N}}$ is a bijection of $2^{\mathbb{N}}$ onto
the set of sequences of digits in $\{0,2\}$, so $h$ is a bijection of
$2^{\mathbb{N}}$ onto $C$ by {prf:ref}`thm-cantor-set-ternary`. If $y|n=z|n$,
then $|h(y)-h(z)|\leq\sum_{i\geq n}2\cdot3^{-(i+1)}=3^{-n}$, so $h$ is continuous.
As $2^{\mathbb{N}}$ is compact and $C$ is
Hausdorff, the continuous bijection $h$ is a homeomorphism.
:::

:::{prf:proposition}
:label: prop-cantor-space-power

The Cantor space $2^{\mathbb{N}}$ is homeomorphic to the product
$(2^{\mathbb{N}})^{\mathbb{N}}$ of countably many copies of itself.
:::

:::{prf:proof}
Let $p\colon\mathbb{N}\times\mathbb{N}\to\mathbb{N}$ be a bijection. The map
sending $x\in2^{\mathbb{N}}$ to the sequence $(x_m)_{m\in\mathbb{N}}$ with
$x_m(k)=x(p(m,k))$ is a bijection of $2^{\mathbb{N}}$ onto
$(2^{\mathbb{N}})^{\mathbb{N}}$. It is a homeomorphism: in both spaces the product
topology is the coarsest topology for which the coordinate maps to $2$ are
continuous, and the map and its inverse carry the coordinates
$x\mapsto x(p(m,k))$ and $(x_m)_m\mapsto x_m(k)$ to each other.
:::

(sec-cantor-space-images)=
## Continuous images of the Cantor space

:::{prf:lemma} Binary expansions
:label: lem-binary-expansions

The map $\varphi\colon2^{\mathbb{N}}\to[0,1]$,
$\varphi(x)=\sum_{i=0}^{\infty}x(i)2^{-(i+1)}$, is continuous and surjective. The
map $(2^{\mathbb{N}})^{\mathbb{N}}\to[0,1]^{\mathbb{N}}$,
$(x_m)_m\mapsto(\varphi(x_m))_m$, is continuous and surjective too. So the Hilbert
cube $[0,1]^{\mathbb{N}}$ is a continuous image of $2^{\mathbb{N}}$.
:::

:::{prf:proof}
If $x|n=y|n$, then $|\varphi(x)-\varphi(y)|\leq\sum_{i\geq n}2^{-(i+1)}=2^{-n}$, so
$\varphi$ is continuous. It is surjective, because every number in $[0,1]$ has a
binary expansion. The second map is continuous and surjective, because it is so in
every coordinate. With the homeomorphism of $2^{\mathbb{N}}$ onto
$(2^{\mathbb{N}})^{\mathbb{N}}$ of {prf:ref}`prop-cantor-space-power` this
gives the last claim.
:::

:::{prf:theorem} Hausdorff–Alexandroff theorem
:label: thm-hausdorff-alexandroff

Every nonempty compact metrizable space is a continuous image of the Cantor space
$2^{\mathbb{N}}$.
:::

:::{prf:proof}
Let $X$ be a nonempty compact metrizable space. By
{prf:ref}`thm-compact-metrizable`(1) we may assume that $X$ is a closed subspace
of the Hilbert cube. Let $g\colon2^{\mathbb{N}}\to[0,1]^{\mathbb{N}}$ be a
continuous surjective map ({prf:ref}`lem-binary-expansions`). The set
$F=g^{-1}(X)$ is closed and not empty. By {prf:ref}`thm-retraction` there is a
continuous map $r\colon2^{\mathbb{N}}\to F$ with $r(x)=x$ for every $x\in F$. The map
$x\mapsto g(r(x))$ is continuous, and its image is $g(F)=X$.
:::

:::{prf:corollary}
:label: cor-images-of-cantor-space

A nonempty Hausdorff space is a continuous image of $2^{\mathbb{N}}$ if and only if
it is compact and metrizable.
:::

:::{prf:proof}
Compact metrizable spaces are continuous images of $2^{\mathbb{N}}$ by
{prf:ref}`thm-hausdorff-alexandroff`. Conversely, $2^{\mathbb{N}}$ is compact and
metrizable, and so is every Hausdorff space that is a continuous image of it, by
{prf:ref}`thm-compact-metrizable`(2).
:::

% history

Cantor was led to derived sets in 1872 by the uniqueness problem for trigonometric series
{cite:p}`Cantor1872`. In 1883, in the fifth part of the study of linear sets of points, Cantor
defined perfect sets as the sets that are equal to their derived set, and gave in a note the set
of {prf:ref}`def-cantor-set`, described by the ternary expansions of
{prf:ref}`thm-cantor-set-ternary`, as a perfect set that is dense in no interval
{cite:p}`Cantor1883`. Nowhere dense sets of a similar construction had appeared in a paper of
Smith on Riemann's integral {cite:p}`Smith1875`.

In the same work of 1883 Cantor asserted that an uncountable derived set $P'$ is the union, in
exactly one way, of a perfect set $S$ and a set $R$ some iterated derived set of which, of
finite or countable order, is empty. Bendixson answered with a letter, printed in the same year
{cite:p}`Bendixson1883`. It gives an example in which no iterated derived set of $R$ is empty,
and proves the corrected theorem: $R$ is countable, and some iterated derived set of $R$, of
finite or countable order, is disjoint from $R$. The proof is written out for sets of real
numbers; the case of Euclidean spaces is said to be analogous. Bendixson reports that Cantor had
already found the decomposition into a perfect set and a countable set, as in
{prf:ref}`rem-cantor-bendixson-history`, but not yet the statement on the derived sets of $R$.
In the sixth part of the study, printed in 1884, Cantor took the correction into account and
proved that every nonempty perfect set of real numbers has the power of the continuum, so that
an infinite closed set of real numbers is either countable or of that power
{cite:p}`Cantor1884`; a paper in *Acta Mathematica* is devoted to the same result
{cite:p}`Cantor1884Acta`.

Lindelöf proved the decomposition in 1905 without transfinite numbers, by means of the
condensation points of a set, all neighbourhoods of which contain uncountably many of its points
{cite:p}`Lindelof1905`. The proof of {prf:ref}`thm-cantor-bendixson-second-countable` is of this
kind. Hausdorff carried the theorem on the power of perfect sets over to complete metric spaces
in 1914. Its proof builds inside the given set a set of points indexed by the sequences of two
digits, by repeated splitting into two closed sets, as in {prf:ref}`thm-perfect-cantor`.
Hausdorff called such sets dyadic, showed that any two of them are homeomorphic, with Cantor's
set as an example, and showed that every compact perfect subset of a metric space all of whose
components are points is dyadic (Chapter VIII, Section 9 of {cite}`Hausdorff1914`). Brouwer had
studied the structure of perfect sets in 1910 {cite:p}`Brouwer1910Perfekte`; Engelking credits
Brouwer with this characterisation of the Cantor set (Exercise 6.2.A(c) of
{cite}`Engelking1989`).

The question which uncountable sets contain a nonempty perfect set was pursued beyond the closed
sets. Young proved in 1903 that an uncountable $G_\delta$ set on the line has the power of the
continuum {cite:p}`Young1903`, and in 1916 Hausdorff {cite:p}`Hausdorff1916` and Alexandroff
{cite:p}`Alexandroff1916` treated all Borel sets.

{prf:ref}`thm-hausdorff-alexandroff` dates from 1927, when both Hausdorff, in the second edition
of the book {cite:p}`Hausdorff1927`, and Alexandroff published proofs
{cite:p}`DreherSamuel2014`. Alexandroff showed that every compact metrizable space is a
continuous image of a bounded, closed, and nowhere dense set of real numbers (Satz VII, p. 563 of
{cite}`Alexandroff1927`), and concluded that the compact metrizable spaces are exactly the
Hausdorff continuous images of Cantor's set, as in {prf:ref}`cor-images-of-cantor-space` (p. 567
of {cite}`Alexandroff1927`). The proof given here, which passes through the Hilbert cube, is the
one in the book of Kechris (Theorem 4.18 of {cite}`Kechris1995`).

The text follows Kechris {cite:p}`Kechris1995`, whose Cantor schemes and Lusin schemes are the
families of sets of {prf:ref}`def-scheme`. There the decomposition is proved for Polish spaces;
{prf:ref}`thm-cantor-bendixson-second-countable` gives its existence in every second countable
space.

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/Topology/Perfect.lean`,
`Mathlib/Topology/MetricSpace/Perfect.lean`, and
`Mathlib/Topology/MetricSpace/CantorScheme.lean` (by Felix Weilacher) and
`Mathlib/Topology/Instances/CantorSet.lean` (by Artur Szafarczyk, Suraj
Krishna M S, Jean-Baptiste Stiegler, Isabelle Dubois, Tomáš Jakl, Lorenzo
Zanichelli, Alina Yan, Emilie Uthaiwat, Jana Göken, and Filippo A. E. Nuccio), with
accumulation points in `Mathlib/Topology/Defs/Filter.lean` and
`Mathlib/Topology/ClusterPt.lean` (by Johannes Hölzl, Mario Carneiro, and
Jeremy Avigad) and ternary expansions in
`Mathlib/Analysis/Real/OfDigits.lean` and the Hausdorff–Alexandroff theorem in
`Mathlib/Topology/MetricSpace/HausdorffAlexandroff.lean` (by Vasilii Nesterov).
