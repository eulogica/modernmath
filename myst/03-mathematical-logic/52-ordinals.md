---
description: "An ordinal is the set of all smaller ordinals, and every well-ordered set is isomorphic to exactly one ordinal. Ordinal arithmetic, transfinite induction and recursion, and Zorn's lemma."
---
(sec-ordinals)=
# Ordinals

A well-ordered set is a linearly ordered set in which every nonempty subset has a
least element. Of two well-ordered sets one is always isomorphic to an initial
segment of the other, and in one way only. The ordinals are chosen representatives of
the well-ordered sets: an ordinal is the set of all smaller ordinals, every
well-ordered set is isomorphic to exactly one ordinal, and definitions and proofs run
along the ordinals by transfinite recursion and induction. This page sets out
well-ordered sets and their comparison ({prf:ref}`def-well-order`,
{prf:ref}`prop-well-order-rigidity`, {prf:ref}`thm-comparison-well-orders`,
and {prf:ref}`cor-embedded-well-orders`); ordinals, order types, and suprema
({prf:ref}`def-ordinal`, {prf:ref}`prop-ordinals-as-sets`,
{prf:ref}`thm-order-type`, {prf:ref}`prop-successor-ordinals`
and {prf:ref}`prop-order-type-comparison`, {prf:ref}`thm-burali-forti`,
{prf:ref}`def-supremum-ordinals`, and
{prf:ref}`prop-supremum-ordinals`), with the first infinite ordinal $\omega$
({prf:ref}`prop-finite-ordinals`); transfinite induction and recursion
({prf:ref}`thm-transfinite-induction`); the arithmetic of ordinals and the normal
functions, which preserve suprema of nonempty sets of ordinals whenever the supremum
belongs to their domain ({prf:ref}`def-ordinal-arithmetic` and
{prf:ref}`def-normal-function`, {prf:ref}`rem-ordinal-power-zero`,
{prf:ref}`prop-normal-function-basic` and {prf:ref}`prop-ordinal-arithmetic-laws`,
{prf:ref}`thm-ordinal-division`, {prf:ref}`prop-ordinal-division-rules`,
{prf:ref}`prop-omega-arithmetic`, and {prf:ref}`prop-limit-ordinal-arithmetic`, and
{prf:ref}`ex-ordinal-arithmetic-failures`); the order types of sums and products of
well-ordered sets ({prf:ref}`def-sum-product-orders` and
{prf:ref}`prop-order-type-sum-product`) and the pairs of ordinals that commute under
addition ({prf:ref}`prop-commuting-ordinals`); the enumeration of an unbounded class of
ordinals ({prf:ref}`def-enumerating-function` and {prf:ref}`prop-enumerating-function`);
and the consequences of the axiom of choice: the well-ordering theorem, Zorn's lemma,
and the existence of maximal chains ({prf:ref}`thm-well-ordering`,
{prf:ref}`def-chain-partial-order`, {prf:ref}`thm-zorn-lemma`,
{prf:ref}`cor-maximal-chain`, and {prf:ref}`rem-ordinals-history`).

The page is set in Zermelo–Fraenkel set theory with the axiom of choice, and the
axiom of choice is used only from {prf:ref}`thm-well-ordering` on. A
*class* is a collection $\{x:\varphi(x)\}$ of sets defined by a formula of set
theory with parameters; a class contained in a set is a set, and the image of a set
under a class function is a set (the axioms of separation and replacement). Greek
letters $\alpha,\beta,\gamma,\dots$ denote ordinals, and $\mathrm{Ord}$ is the class
of all ordinals. In a product $\alpha\beta$ the factor $\beta$ is the number of times
that $\alpha$ is repeated, so that $\omega2=\omega+\omega$ and $2\omega=\omega$. The
ordinal $0$ is neither a successor nor a limit; elsewhere it is sometimes counted as a
limit ordinal. The natural number $n$ is identified with the ordinal
$\{0,1,\dots,n-1\}$, and $\mathbb{N}$ with $\omega$.

(sec-well-ordered-sets)=
## Well-ordered sets

:::{prf:definition} Well-ordered set, initial segment
:label: def-well-order

A *linear order* on a set $W$ is a binary relation $<$ on $W$ such that $x<x$
for no $x$, such that $x<y$ and $y<z$ imply $x<z$, and such that $x<y$ or $x=y$ or
$y<x$ for all $x,y\in W$; $x\leq y$ means $x<y$ or $x=y$. It is a
*well-order*, and $W$, or $(W,<)$, is a *well-ordered set*, if every
nonempty subset of $W$ has a least element. A subset
of a linearly ordered set carries the restricted order; a subset of a well-ordered set
is well-ordered.

Let $W$ and $V$ be linearly ordered sets. A map $f\colon W\to V$ is *strictly
increasing* if $x<y$ implies $f(x)<f(y)$; it is then injective, and $x<y$ if and only
if $f(x)<f(y)$. An *isomorphism* from $W$ onto $V$ is a strictly increasing
bijection, and $W\cong V$ means that there is one. An *initial segment* of $W$ is
a subset $I$ of $W$ such that $y<x$ and $x\in I$ imply $y\in I$; it is *proper*
if $I\neq W$. For $x\in W$ the set $W_{<x}=\{y\in W:y<x\}$ is a proper initial
segment of $W$. Elsewhere the term initial segment is sometimes kept for the proper ones.
:::

:::{prf:proposition} Rigidity of well-ordered sets
:label: prop-well-order-rigidity

Let $W$ and $V$ be well-ordered sets.

1. If $f\colon W\to W$ is strictly increasing, then $x\leq f(x)$ for every
   $x\in W$.
1. Every proper initial segment of $W$ is equal to $W_{<x}$ for exactly one
   $x\in W$.
1. If $f$ and $g$ are isomorphisms from $W$ onto initial segments of $V$, then
   $f=g$.
1. $W$ is not isomorphic to $W_{<x}$ for any $x\in W$.
1. If $x,y\in W$ and $W_{<x}\cong W_{<y}$, then $x=y$.
:::

:::{prf:proof}
(1) Suppose that $f(x)<x$ for some $x$, let $z$ be the least such $x$, and put
$w=f(z)$. Then $w<z$, so $f(w)<f(z)=w$, and $w$ contradicts the choice of $z$.
(2) Let $I$ be a proper initial segment and let $x$ be the least element of
$W\setminus I$. If $y<x$, then $y\in I$. If $y\in I$, then $y\neq x$, and $x<y$ would
give $x\in I$; so $y<x$. Hence $I=W_{<x}$, and $x$ is determined by $I$ as the least
element of $W\setminus W_{<x}$.
(3) Suppose that $f\neq g$, let $x$ be the least element with $f(x)\neq g(x)$, and
let, say, $f(x)<g(x)$. The image of $g$ is an initial segment, so $f(x)=g(y)$ for some
$y$, and $g(y)<g(x)$ gives $y<x$. Hence $f(y)=g(y)=f(x)$, which contradicts the
injectivity of $f$.
(4) An isomorphism $f\colon W\to W_{<x}$ would be a strictly increasing map
$W\to W$ with $f(x)<x$, against (1).
(5) If $x\neq y$, say $y<x$, then $W_{<y}=(W_{<x})_{<y}$, so that the well-ordered set
$W_{<x}$ would be isomorphic to its proper initial segment $(W_{<x})_{<y}$, against
(4).
:::

:::{prf:theorem} Comparison of well-ordered sets
:label: thm-comparison-well-orders

Let $W$ and $V$ be well-ordered sets. Exactly one of the following three statements
holds: $W\cong V$; $W\cong V_{<y}$ for some $y\in V$;
$V\cong W_{<x}$ for some $x\in W$. The isomorphism and the element $x$ or $y$ in the
statement that holds are unique.
:::

:::{prf:proof}
Let $f$ be the set of the pairs $(x,y)\in W\times V$ with $W_{<x}\cong V_{<y}$. By
{prf:ref}`prop-well-order-rigidity`(5), applied to $V$ and to $W$, for each $x$
there is at most one $y$ with $(x,y)\in f$, and for each $y$ at most one $x$; so $f$
is an injective function from a subset $D$ of $W$ onto a subset $R$ of $V$. Let
$(x,y)\in f$, let $h\colon W_{<x}\to V_{<y}$ be an isomorphism, and let $x'<x$. The map
$h$ sends $W_{<x'}$ onto $V_{<h(x')}$, so $(x',h(x'))\in f$, and $h(x')<y$. This
shows that $D$ is an initial segment of $W$ and that $f$ is strictly increasing. The
same argument with $h^{-1}$ shows that $R$ is an initial segment of $V$. So $f$ is an
isomorphism from $D$ onto $R$. If both were proper, then $D=W_{<x}$ and $R=V_{<y}$ for
some $x$ and $y$ by {prf:ref}`prop-well-order-rigidity`(2), hence
$(x,y)\in f$ and $x\in D=W_{<x}$, which is impossible. So $D=W$ or $R=V$, and one of
the three statements holds.

Two of them cannot hold together. If $W\cong V$ and $W\cong V_{<y}$, then
$V\cong V_{<y}$, against {prf:ref}`prop-well-order-rigidity`(4); in the same
way $V\cong W$ and $V\cong W_{<x}$ exclude each other. If $h\colon W\to V_{<y}$ and
$k\colon V\to W_{<x}$ are isomorphisms, then $k$ maps $V_{<y}$ onto $W_{<k(y)}$, so
$W\cong W_{<k(y)}$, against the same proposition. The isomorphism is unique by
{prf:ref}`prop-well-order-rigidity`(3), and the elements $x$ and $y$ are unique
by {prf:ref}`prop-well-order-rigidity`(5).
:::

:::{prf:corollary}
:label: cor-embedded-well-orders

Let $W$ be a well-ordered set, let $V$ be a linearly ordered set, and let
$f\colon V\to W$ be strictly increasing. The set $V$ is well-ordered and is
isomorphic to exactly one initial segment of $W$. In particular every subset of $W$ is
isomorphic to an initial segment of $W$.
:::

:::{prf:proof}
Let $A\subseteq V$ be nonempty and let $a\in A$ be such that $f(a)$ is the least
element of $f(A)$. No $b\in A$ satisfies $b<a$, since this would give $f(b)<f(a)$; so
$a$ is the least element of $A$, and $V$ is well-ordered. If $V$ were not isomorphic to
an initial segment of $W$, there would be an isomorphism $g\colon W\to V_{<x}$ with
$x\in V$, by {prf:ref}`thm-comparison-well-orders`. The map
$f\circ g\colon W\to W$ is strictly increasing and $f(g(w))<f(x)$ for every $w\in W$.
For $w=f(x)$ this contradicts {prf:ref}`prop-well-order-rigidity`(1). The
initial segment is unique: by {prf:ref}`thm-comparison-well-orders`, $V$ is not
isomorphic both to $W$ and to a proper initial segment of $W$, and there is at most one
$y$ with $V\cong W_{<y}$; every proper initial segment has this form by
{prf:ref}`prop-well-order-rigidity`(2). The last statement is the case of the
inclusion map of a subset.
:::

(sec-order-types-transfinite-induction)=
## Order types and transfinite induction

:::{prf:definition} Ordinal, order type, successor, limit
:label: def-ordinal

A set $x$ is *transitive* if every element of $x$ is a subset of $x$. An
*ordinal* is a transitive set that is well-ordered by the relation $\in$. The class of all ordinals is denoted by
$\mathrm{Ord}$. For ordinals $\alpha$ and $\beta$, $\alpha<\beta$ means
$\alpha\in\beta$, and $\alpha\leq\beta$ means $\alpha<\beta$ or $\alpha=\beta$.

The ordinal to which a well-ordered set $W$ is isomorphic is the *order type* of
$W$ and is denoted by $\operatorname{otp}(W)$; for its existence and uniqueness
see also {prf:ref}`thm-order-type`.

The ordinal $0$ is the empty set. The *successor* of an ordinal $\alpha$ is
$\alpha+1=\alpha\cup\{\alpha\}$. An ordinal is a *successor ordinal* if it is
equal to $\alpha+1$ for some ordinal $\alpha$, and a *limit ordinal* if it is
neither $0$ nor a successor ordinal. The least limit ordinal is denoted by $\omega$,
see also {prf:ref}`prop-finite-ordinals`.
:::

:::{prf:proposition}
:label: prop-ordinals-as-sets

Let $\alpha$, $\beta$, and $\gamma$ be ordinals.

1. $\alpha\notin\alpha$. Every element $\xi$ of $\alpha$ is an ordinal, and
   $\xi=\{\eta\in\alpha:\eta<\xi\}$. Hence $\alpha=\{\xi\in\mathrm{Ord}:\xi<\alpha\}$.
1. If $\alpha<\beta$ and $\beta<\gamma$, then $\alpha<\gamma$; and exactly one of
   $\alpha<\beta$, $\alpha=\beta$, $\beta<\alpha$ holds.
1. $\alpha\leq\beta$ if and only if $\alpha\subseteq\beta$.
1. If $\alpha\cong\beta$, then $\alpha=\beta$.
:::

:::{prf:proof}
(1) If $\alpha\in\alpha$, then $x=\alpha$ is an element of $\alpha$ with $x\in x$, but
the order $\in$ of $\alpha$ is irreflexive. Let $\xi\in\alpha$. Since $\alpha$ is
transitive, $\xi\subseteq\alpha$, so $\xi$ is well-ordered by $\in$ and
$\{\eta\in\alpha:\eta\in\xi\}=\xi$. If $\eta\in\xi$ and $\zeta\in\eta$, then
$\eta\in\alpha$, hence $\zeta\in\alpha$, and $\zeta\in\eta\in\xi$ gives $\zeta\in\xi$
because $\in$ is a transitive relation on $\alpha$. So $\xi$ is a transitive set,
and an ordinal.

(2) If $\alpha\in\beta\in\gamma$, then $\alpha\in\gamma$ because $\gamma$ is a
transitive set. The three cases exclude each other: $\alpha=\beta$ together with
$\alpha\in\beta$ or $\beta\in\alpha$, as well as $\alpha\in\beta\in\alpha$, would give
$\alpha\in\alpha$, against (1). It remains to show that one of them holds. The first
step is that $\delta\in\varepsilon$ whenever $\delta$ and $\varepsilon$ are ordinals
with $\delta\subseteq\varepsilon$ and $\delta\neq\varepsilon$. Indeed $\delta$ is an
initial segment of $\varepsilon$, since $\eta\in\xi\in\delta$ implies $\eta\in\delta$,
and it is proper. By {prf:ref}`prop-well-order-rigidity`(2) and (1) there is
$\xi\in\varepsilon$ with $\delta=\varepsilon_{<\xi}=\xi$, so $\delta\in\varepsilon$.
The set $\delta=\alpha\cap\beta$ is transitive and, as a subset of $\alpha$,
well-ordered by $\in$; it is an ordinal. If it were different from $\alpha$ and from
$\beta$, then $\delta\in\alpha$ and $\delta\in\beta$ by the first step, hence
$\delta\in\delta$, against (1). So $\alpha\subseteq\beta$ or $\beta\subseteq\alpha$,
and the first step gives $\alpha\in\beta$, $\alpha=\beta$, or $\beta\in\alpha$.

(3) If $\alpha\in\beta$, then $\alpha\subseteq\beta$ because $\beta$ is transitive.
If $\alpha\subseteq\beta$, then $\alpha=\beta$ or $\alpha\in\beta$ by the first step of
(2).

(4) If $\alpha\neq\beta$, let, say, $\alpha<\beta$, by (2). By (1),
$\alpha=\beta_{<\alpha}$, which is not isomorphic to $\beta$ by
{prf:ref}`prop-well-order-rigidity`(4).
:::

:::{prf:theorem} Order types
:label: thm-order-type

1. Every nonempty class of ordinals has a least element. Hence every set of
   ordinals is well-ordered by $<$.
1. Every well-ordered set $W$ is isomorphic to exactly one ordinal
   $\operatorname{otp}(W)$, and by exactly one isomorphism, which is
   $x\mapsto\operatorname{otp}(W_{<x})$.
:::

:::{prf:proof}
(1) Let $C$ be a nonempty class of ordinals and let $\alpha\in C$. If
$\alpha\cap C=\emptyset$, then no element of $C$ is smaller than $\alpha$, and
$\alpha$ is the least element of $C$ by {prf:ref}`prop-ordinals-as-sets`(2).
Otherwise $\alpha\cap C$ is a nonempty subset of $\alpha$ and has a least element
$\beta$. If $\gamma\in C$ and $\gamma<\beta$, then $\gamma\in\alpha\cap C$, against the
choice of $\beta$; so $\beta$ is the least element of $C$. A set of ordinals is
linearly ordered by $<$ by {prf:ref}`prop-ordinals-as-sets`(1) and (2), and its
nonempty subsets have least elements.

(2) Let $G$ be the set of those $x\in W$ for which $W_{<x}$ is isomorphic to an
ordinal. This ordinal is unique by {prf:ref}`prop-ordinals-as-sets`(4); denote
it by $F(x)$. Let $x\in G$, let $h\colon W_{<x}\to F(x)$ be an isomorphism, and let
$y<x$. The restriction of $h$ is an isomorphism from $W_{<y}$ onto
$F(x)_{<h(y)}=h(y)$. So $y\in G$ and $F(y)=h(y)<F(x)$. This shows that $G$ is an
initial segment of $W$, that $F$ is strictly increasing on $G$, and, since every
element of $F(x)$ has the form $h(y)$, that $F(x)\subseteq F(G)$ for $x\in G$. The
class $F(G)$ is a set by replacement. It is a transitive set of ordinals, well-ordered
by $\in$ by (1), hence an ordinal, and $F$ is an isomorphism from $G$ onto it. If
$G\neq W$, then $G=W_{<x}$ for some $x\in W$ by
{prf:ref}`prop-well-order-rigidity`(2), so that $W_{<x}$ is isomorphic to the
ordinal $F(G)$ and $x\in G=W_{<x}$, which is impossible. Hence $G=W$, and $F$ is an
isomorphism from $W$ onto the ordinal $F(W)$. This ordinal is unique by
{prf:ref}`prop-ordinals-as-sets`(4), the isomorphism is unique by
{prf:ref}`prop-well-order-rigidity`(3), and
$F(x)=\operatorname{otp}(W_{<x})$ by definition.
:::

:::{prf:proposition}
:label: prop-successor-ordinals

Let $\alpha$ and $\beta$ be ordinals.

1. The successor $\alpha+1$ is an ordinal, and it is the least ordinal greater than
   $\alpha$: $\alpha<\beta$ if and only if $\alpha+1\leq\beta$, and $\beta<\alpha+1$ if
   and only if $\beta\leq\alpha$. If $\alpha+1=\beta+1$, then $\alpha=\beta$.
1. $\alpha$ is a limit ordinal if and only if $\alpha\neq0$ and $\xi+1<\alpha$ for
   every $\xi<\alpha$.
1. Let $W$ be a well-ordered set. The order type of $W$ is $0$ if and only if $W$ is
   empty, a successor ordinal if and only if $W$ has a greatest element, and a limit
   ordinal if and only if $W$ is nonempty and has no greatest element.
:::

:::{prf:proof}
(1) The set $\alpha\cup\{\alpha\}$ is a transitive set of ordinals, well-ordered by
$\in$ by {prf:ref}`thm-order-type`(1); so it is an ordinal. Its elements are the
ordinals $\beta\leq\alpha$. By {prf:ref}`prop-ordinals-as-sets`(2),
$\alpha<\beta$ holds if and only if $\beta\leq\alpha$ fails, that is, if and only if
$\beta<\alpha+1$ fails, that is, if and only if $\alpha+1\leq\beta$. If
$\alpha+1=\beta+1$, then $\alpha<\beta+1$ and $\beta<\alpha+1$, so
$\alpha\leq\beta\leq\alpha$.
(2) Let $\alpha$ be a limit ordinal and $\xi<\alpha$. By (1), $\xi+1\leq\alpha$, and
$\xi+1\neq\alpha$. Conversely, let $\alpha$ be nonzero with the stated property. If
$\alpha=\xi+1$, then $\xi<\alpha$ and therefore $\alpha=\xi+1<\alpha$, which is
impossible.
(3) By {prf:ref}`thm-order-type`(2) it is enough to consider an ordinal $W=\alpha$.
The first equivalence holds because $0=\emptyset$. The greatest element of $\beta+1$ is
$\beta$. Conversely, if $\beta$ is the greatest element of $\alpha$, then
$\beta+1\leq\alpha$, and every $\xi\in\alpha$ satisfies $\xi\leq\beta$, hence
$\xi\in\beta+1$; so $\alpha=\beta+1$. The third equivalence follows from the first two.
:::

:::{prf:proposition} Comparison of order types
:label: prop-order-type-comparison

Let $V$ and $W$ be well-ordered sets.

1. $\operatorname{otp}(V)=\operatorname{otp}(W)$ if and only if $V\cong W$.
1. $\operatorname{otp}(V)<\operatorname{otp}(W)$ if and only if $V\cong W_{<x}$ for
   some $x\in W$.
1. $\operatorname{otp}(V)\leq\operatorname{otp}(W)$ if and only if $V$ is isomorphic
   to an initial segment of $W$, and if and only if there is a strictly increasing map
   $V\to W$. In particular $\operatorname{otp}(A)\leq\operatorname{otp}(W)$ for every
   $A\subseteq W$, and $\operatorname{otp}(A)\leq\alpha$ for every ordinal $\alpha$ and
   every $A\subseteq\alpha$.
1. For $x,y\in W$, $\operatorname{otp}(W_{<x})<\operatorname{otp}(W_{<y})$ if and
   only if $x<y$. The ordinals smaller than $\operatorname{otp}(W)$ are the ordinals
   $\operatorname{otp}(W_{<x})$ with $x\in W$.
:::

:::{prf:proof}
By {prf:ref}`thm-order-type`(2) the set $W$ may be replaced by the ordinal
$\beta=\operatorname{otp}(W)$ and $V$ by $\alpha=\operatorname{otp}(V)$. Part (1) is
{prf:ref}`prop-ordinals-as-sets`(4). For $x\in\beta$ the set $\beta_{<x}$ is the
ordinal $x$ by {prf:ref}`prop-ordinals-as-sets`(1). So (2) says that
$\alpha<\beta$ if and only if $\alpha\cong x$ for some $x<\beta$, which is true by (1),
and in (4) the order type of $\beta_{<x}$ is $x$. The first equivalence of (3) is the
union of (1) and (2), by {prf:ref}`prop-well-order-rigidity`(2), and the second
follows from {prf:ref}`cor-embedded-well-orders`, since an isomorphism onto an
initial segment is strictly increasing. The last statements of (3) are the cases of the
inclusions $A\subseteq W$ and $A\subseteq\alpha$.
:::

:::{prf:theorem} The ordinals do not form a set
:label: thm-burali-forti

The class $\mathrm{Ord}$ is not a set. Consequently, if $X$
is a set, then no function defined on $X$ has every ordinal among its values, and no
injective class function on $\mathrm{Ord}$ takes all its values in $X$.
:::

:::{prf:proof}
Suppose that $\mathrm{Ord}$ is a set. It is transitive by
{prf:ref}`prop-ordinals-as-sets`(1) and well-ordered by $\in$ by
{prf:ref}`thm-order-type`(1). So it is an ordinal, and
$\mathrm{Ord}\in\mathrm{Ord}$, against
{prf:ref}`prop-ordinals-as-sets`(1). If $f$ is a function on a set $X$, then
$f(X)$ is a set by replacement, so the class of the ordinals in $f(X)$ is a set and
differs from $\mathrm{Ord}$. If $g\colon\mathrm{Ord}\to X$ were injective, its inverse
would map the subset $g(\mathrm{Ord})$ of $X$ onto $\mathrm{Ord}$, which is impossible
by what has been shown.
:::

:::{prf:definition} Supremum, bounded class
:label: def-supremum-ordinals

Let $X$ be a set of ordinals. The *supremum* of $X$ is
$$
\sup X=\bigcup X=\{\xi:\xi<\alpha\text{ for some }\alpha\in X\}.
$$
It is the least upper bound of $X$, see also
{prf:ref}`prop-supremum-ordinals`. In particular $\sup\emptyset=0$. For a family
$(\alpha_i)_{i\in I}$ of ordinals indexed by a set $I$,
$\sup_{i\in I}\alpha_i=\sup\{\alpha_i:i\in I\}$. A class $C$ of ordinals is
*bounded* if there is an ordinal $\beta$ such that $\alpha\leq\beta$ for every
$\alpha\in C$, and *unbounded* otherwise.
:::

:::{prf:proposition} Suprema of ordinals
:label: prop-supremum-ordinals

Let $X$ be a set of ordinals and let $\alpha$ and $\beta$ be ordinals.

1. $\sup X$ is an ordinal. One has $\beta<\sup X$ if and only if $\beta<\xi$ for
   some $\xi\in X$, and $\sup X\leq\beta$ if and only if $\xi\leq\beta$ for every
   $\xi\in X$.
1. $\sup\{\xi+1:\xi\in X\}$ is the least ordinal that is greater than every
   element of $X$.
1. If $X$ is nonempty and has no greatest element, then $\sup X$ is a limit ordinal
   and $\sup X\notin X$.
1. If $\alpha$ is $0$ or a limit ordinal, then $\sup\alpha=\alpha$. If
   $\alpha=\beta+1$, then $\sup\alpha=\beta$.
1. If $X=\bigcup_{i\in I}X_i$ for a family of sets indexed by a set $I$, then
   $\sup X=\sup_{i\in I}\sup X_i$.
1. A class of ordinals is a set if and only if it is bounded.
:::

:::{prf:proof}
(1) The set $\bigcup X$ consists of ordinals, by
{prf:ref}`prop-ordinals-as-sets`(1), and it is transitive, since
$\zeta\in\eta\in\xi\in X$ implies $\zeta\in\xi$. It is well-ordered by $\in$ by
{prf:ref}`thm-order-type`(1), so it is an ordinal. The first equivalence is the
definition of $\bigcup X$, and the second follows by negation, by
{prf:ref}`prop-ordinals-as-sets`(2).
(2) By (1) and {prf:ref}`prop-successor-ordinals`(1), this supremum is at most
$\beta$ if and only if $\xi<\beta$ for every $\xi\in X$.
(3) Let $\sigma=\sup X$. Every element of $X$ is at most $\sigma$, so $\sigma\in X$
would make $\sigma$ the greatest element of $X$. Hence $\sigma\notin X$, and
$\xi<\sigma$ for every $\xi\in X$; in particular $\sigma\neq0$. If $\eta<\sigma$,
then $\eta<\xi$ for some $\xi\in X$, and $\eta+1\leq\xi<\sigma$. So $\sigma$ is a
limit ordinal by {prf:ref}`prop-successor-ordinals`(2).
(4) The elements of $\alpha$ are the ordinals smaller than $\alpha$, so
$\sup\alpha\leq\alpha$ by (1); this settles $\alpha=0$. Let $\alpha$ be a limit ordinal
and $\xi<\alpha$. Then $\xi<\xi+1<\alpha$, so $\xi<\sup\alpha$; hence
$\alpha\subseteq\sup\alpha$. If $\alpha=\beta+1$, then $\beta$ is the greatest element
of $\alpha$, and $\sup\alpha=\beta$ by (1).
(5) By (1), $\beta<\sup X$ if and only if $\beta<\xi$ for some $i\in I$ and some
$\xi\in X_i$, that is, if and only if $\beta<\sup X_i$ for some $i\in I$, that is, if
and only if $\beta<\sup_{i\in I}\sup X_i$.
(6) If a class $C$ is bounded by $\beta$, then it is contained in the set $\beta+1$, so
it is a set. If $C$ is a set, it is bounded by $\sup C$, by (1).
:::

:::{prf:proposition} Finite ordinals and $\omega$
:label: prop-finite-ordinals

1. The order type of $\mathbb{N}$ with its usual order is the least limit ordinal
   $\omega$.
1. All linearly ordered sets with $n$ elements are well-ordered and have the same
   order type, which is denoted by $n$ again. One has $n=\{0,1,\dots,n-1\}$, the
   ordinal $n+1$ is the successor of $n$, and $\omega=\{0,1,2,\dots\}$.
1. An ordinal $\alpha$ is a finite set if and only if $\alpha<\omega$.
:::

:::{prf:proof}
Every nonempty set of natural numbers has a least element, so $\mathbb{N}$ is
well-ordered; let $\lambda$ be its order type. It is a limit ordinal by
{prf:ref}`prop-successor-ordinals`(3), since $\mathbb{N}$ is nonempty without a
greatest element.

A linearly ordered set $V$ with $n$ elements is isomorphic to
$\mathbb{N}_{<n}=\{0,\dots,n-1\}$. This is true for $n=0$. If $V$ has $n+1$ elements,
it has a greatest element $v$, and an isomorphism from $V\setminus\{v\}$ onto
$\{0,\dots,n-1\}$ extends to one from $V$ onto $\{0,\dots,n\}$ that maps $v$ to $n$. So
all these sets are well-ordered of the same order type
$[n]=\operatorname{otp}(\mathbb{N}_{<n})$. By
{prf:ref}`prop-order-type-comparison`(4) the ordinals smaller than $\lambda$ are
the $[n]$ with $n\in\mathbb{N}$, the ordinals smaller than $[n]$ are the $[m]$ with
$m<n$, and $[m]<[n]$ if and only if $m<n$. Hence $[n+1]$ is the least ordinal greater
than $[n]$, that is, the successor of $[n]$ by
{prf:ref}`prop-successor-ordinals`(1). The ordinals $[0]=0$ and
$[n+1]=[n]+1$ are not limit ordinals, so $\lambda$ is the least limit ordinal $\omega$.
This proves (1), and (2) with $[n]$ written as $n$.

(3) The ordinal $[n]$ has $n$ elements. If $\alpha\geq\omega$, then
$\omega\subseteq\alpha$ by {prf:ref}`prop-ordinals-as-sets`(3), and $\alpha$ is
infinite.
:::

:::{prf:theorem} Transfinite induction and recursion
:label: thm-transfinite-induction

1. Let $C$ be a class of ordinals such that, for every ordinal $\alpha$, if
   $\xi\in C$ for every $\xi<\alpha$, then $\alpha\in C$. The class $C$ contains every
   ordinal.
1. Let $C$ be a class of ordinals such that $0\in C$, such that $\alpha\in C$
   implies $\alpha+1\in C$, and such that a limit ordinal $\lambda$ belongs to $C$
   whenever $\xi\in C$ for every $\xi<\lambda$. The class $C$ contains every ordinal.
1. Let $G$ be a class function defined on the class of all sets. There is exactly
   one class function $F$ on $\mathrm{Ord}$ with $F(\alpha)=G(F|\alpha)$ for every
   ordinal $\alpha$, where $F|\alpha$ is the restriction of $F$ to $\alpha$.
1. Let $a$ be a set, let $S$ be a class function of two variables such that
   $S(\alpha,x)$ is defined for every ordinal $\alpha$ and every set $x$, and let $L$ be one
   such that $L(\lambda,t)$ is defined for every limit ordinal $\lambda$ and every function
   $t$ with domain $\lambda$. There
   is exactly one class function $F$ on $\mathrm{Ord}$ with $F(0)=a$,
   $F(\alpha+1)=S(\alpha,F(\alpha))$ for every ordinal $\alpha$, and
   $F(\lambda)=L(\lambda,F|\lambda)$ for every limit ordinal $\lambda$.
:::

:::{prf:proof}
(1) If some ordinal is not in $C$, let $\alpha$ be the least one, which exists by
{prf:ref}`thm-order-type`(1). Every $\xi<\alpha$ is in $C$, hence $\alpha\in C$, a
contradiction.
(2) The hypothesis of (1) is satisfied, since every ordinal is $0$, a successor, or a
limit, and $\alpha<\alpha+1$.

(3) For an ordinal $\delta$, a *$\delta$-approximation* is a function $t$ with
domain $\delta$ and $t(\alpha)=G(t|\alpha)$ for every $\alpha<\delta$. If $t$ is a
$\delta$-approximation, $t'$ is a $\delta'$-approximation, and $\delta\leq\delta'$, then
$t=t'|\delta$. Otherwise let $\alpha<\delta$ be least with $t(\alpha)\neq t'(\alpha)$;
then $t|\alpha=t'|\alpha$, hence $t(\alpha)=G(t|\alpha)=G(t'|\alpha)=t'(\alpha)$, a
contradiction. In particular there is at most one $\delta$-approximation. That there is
one for every $\delta$ is shown by induction, by (1). Suppose that every $\xi<\delta$
has an approximation $t_\xi$. The function $t$ on $\delta$ with $t(\xi)=G(t_\xi)$ is a
set by replacement. Let $\alpha<\delta$. For $\xi<\alpha$ the restriction
$t_\alpha|\xi$ is a $\xi$-approximation, so $t_\alpha|\xi=t_\xi$ and
$t_\alpha(\xi)=G(t_\alpha|\xi)=G(t_\xi)=t(\xi)$. Hence $t|\alpha=t_\alpha$ and
$t(\alpha)=G(t_\alpha)=G(t|\alpha)$, and $t$ is a $\delta$-approximation.

Put $F(\alpha)=G(t_\alpha)$, where $t_\alpha$ is the $\alpha$-approximation. For
$\xi<\alpha$ one has $F(\xi)=G(t_\xi)=G(t_\alpha|\xi)=t_\alpha(\xi)$, so
$F|\alpha=t_\alpha$ and $F(\alpha)=G(F|\alpha)$. If $F'$ is another class function with
this property, then $F'|\alpha$ is an $\alpha$-approximation, hence
$F'|\alpha=t_\alpha$ and $F'(\alpha)=G(t_\alpha)=F(\alpha)$ for every $\alpha$.

(4) Let $G(\emptyset)=a$. If $x$ is a function whose domain is a successor ordinal
$\alpha+1$, let $G(x)=S(\alpha,x(\alpha))$; here $\alpha$ is determined by $\alpha+1$,
by {prf:ref}`prop-successor-ordinals`(1). If $x$ is a function whose domain is a
limit ordinal $\lambda$, let $G(x)=L(\lambda,x)$. In all other cases let
$G(x)=\emptyset$. A class function $F$ on $\mathrm{Ord}$ satisfies the three conditions
if and only if it satisfies $F(\alpha)=G(F|\alpha)$ for every $\alpha$, so the
statement follows from (3).
:::

(sec-ordinal-arithmetic)=
## Ordinal arithmetic

:::{prf:definition} Ordinal arithmetic
:label: def-ordinal-arithmetic

For an ordinal $\alpha$ the *sum* $\alpha+\beta$, the *product*
$\alpha\beta=\alpha\cdot\beta$, and the *power* $\alpha^\beta$ are defined by
recursion on $\beta$ ({prf:ref}`thm-transfinite-induction`(4)). For every ordinal
$\beta$ and every limit ordinal $\lambda$,
$$
\begin{aligned}
\alpha+0&=\alpha, & \alpha+(\beta+1)&=(\alpha+\beta)+1, &
\alpha+\lambda&=\sup_{\xi<\lambda}(\alpha+\xi),\\
\alpha\cdot0&=0, & \alpha\cdot(\beta+1)&=\alpha\beta+\alpha, &
\alpha\cdot\lambda&=\sup_{\xi<\lambda}\alpha\xi,\\
\alpha^0&=1, & \alpha^{\beta+1}&=\alpha^\beta\cdot\alpha, &
\alpha^\lambda&=\sup_{0<\xi<\lambda}\alpha^\xi.
\end{aligned}
$$
Here $\beta+1$ and $(\alpha+\beta)+1$ are successors; the sum of $\alpha$ and $1$ is
the successor of $\alpha$, since $\alpha+(0+1)=(\alpha+0)+1$, so that the notation is
consistent. An ordinal $\beta$ *divides* $\alpha$ if $\alpha=\beta\gamma$ for some
ordinal $\gamma$.
:::

:::{prf:remark} The base zero
:label: rem-ordinal-power-zero

For a limit ordinal $\lambda$, consider instead the supremum of $\alpha^\xi$ over all
$\xi<\lambda$. For $\alpha\geq1$ it is equal to $\alpha^\lambda$, because $\alpha^0=1$
is at most $\alpha^1=\alpha$. For $\alpha=0$ it is $1$. With the supremum over
$0<\xi<\lambda$ one has $0^0=1$ and $0^\beta=0$ for every $\beta\geq1$, and the rules
$\alpha^{\beta+\gamma}=\alpha^\beta\alpha^\gamma$ and
$\alpha^{\beta\gamma}=(\alpha^\beta)^\gamma$ hold for all bases.
:::

:::{prf:definition} Normal function
:label: def-normal-function

A class function $F\colon\mathrm{Ord}\to\mathrm{Ord}$ is *strictly increasing* if
$\alpha<\beta$ implies $F(\alpha)<F(\beta)$, and *continuous* if
$F(\lambda)=\sup_{\xi<\lambda}F(\xi)$ for every limit ordinal $\lambda$. It is
*normal* if it is strictly increasing and continuous. The same words are used for a function
$F\colon\delta\to\mathrm{Ord}$ on an ordinal $\delta$, with the conditions required for
all $\alpha<\beta<\delta$ and all limit ordinals $\lambda<\delta$.
:::

:::{prf:proposition} Normal functions
:label: prop-normal-function-basic

Let $F$ and $G$ be class functions from $\mathrm{Ord}$ to $\mathrm{Ord}$.

1. If $F(\alpha)<F(\alpha+1)$ for every ordinal $\alpha$ and $F$ is continuous, then
   $F$ is normal.
1. If $F$ is strictly increasing, then $\alpha\leq F(\alpha)$ for every ordinal
   $\alpha$, and $F(\alpha)<F(\beta)$ if and only if $\alpha<\beta$.
1. If $F$ is normal and $\lambda$ is a limit ordinal, then $F(\lambda)$ is a limit
   ordinal.
1. If $F$ is normal and $X$ is a nonempty set of ordinals, then
   $F(\sup X)=\sup_{\xi\in X}F(\xi)$.
1. If $F$ and $G$ are normal, then $G\circ F$ is normal.
1. If $F$ is normal and $\beta\geq F(0)$, then there is exactly one ordinal $\alpha$
   with $F(\alpha)\leq\beta<F(\alpha+1)$, and it is the greatest ordinal $\alpha$ with
   $F(\alpha)\leq\beta$.
1. For every ordinal $\alpha$ the function $\beta\mapsto\alpha+\beta$ is normal. If
   $\alpha\geq1$, then $\beta\mapsto\alpha\beta$ is normal. If $\alpha\geq2$, then
   $\beta\mapsto\alpha^\beta$ is normal.
:::

:::{prf:proof}
(1) By induction on $\beta$, $F(\xi)<F(\beta)$ for all $\xi<\beta$
({prf:ref}`thm-transfinite-induction`(2)). For $\beta=0$ there is nothing to show.
If $\xi<\beta+1$, then $\xi\leq\beta$, so $F(\xi)\leq F(\beta)<F(\beta+1)$. If $\beta$
is a limit ordinal and $\xi<\beta$, then $\xi+1<\beta$ and
$F(\xi)<F(\xi+1)\leq F(\beta)$ by continuity.

(2) If $F(\alpha)<\alpha$ for some $\alpha$, let $\alpha$ be the least such ordinal and
$\beta=F(\alpha)$. Then $\beta<\alpha$, so $F(\beta)<F(\alpha)=\beta$, against the
choice of $\alpha$. If $F(\alpha)<F(\beta)$, then neither $\alpha=\beta$ nor
$\beta<\alpha$ is possible, so $\alpha<\beta$.

(3) By continuity $F(\lambda)=\sup\{F(\xi):\xi<\lambda\}$. This set is nonempty and has
no greatest element, since $F(\xi)<F(\xi+1)$ and $\xi+1<\lambda$ for $\xi<\lambda$. The
statement follows from {prf:ref}`prop-supremum-ordinals`(3).

(4) Put $F[X]=\{F(\xi):\xi\in X\}$. If $X$ has a greatest element $\mu$, then $\sup X=\mu$
and $F(\mu)$ is the greatest element of $F[X]$. Otherwise $\lambda=\sup X$ is a limit ordinal and
$\xi<\lambda$ for every $\xi\in X$, by {prf:ref}`prop-supremum-ordinals`(3);
hence $\sup F[X]\leq F(\lambda)$. If $\xi<\lambda$, then $\xi<\eta$ for some
$\eta\in X$ and $F(\xi)<F(\eta)\leq\sup F[X]$; so
$F(\lambda)=\sup_{\xi<\lambda}F(\xi)\leq\sup F[X]$.

(5) The composite is strictly increasing. If $\lambda$ is a limit ordinal, then (4) for
$G$ and the set $X=\{F(\xi):\xi<\lambda\}$ gives
$G(F(\lambda))=G(\sup X)=\sup_{\xi<\lambda}G(F(\xi))$.

(6) The class $A=\{\xi:F(\xi)\leq\beta\}$ contains $0$, and by (2) its elements
satisfy $\xi\leq F(\xi)\leq\beta$. So $A$ is a nonempty set. Let $\alpha=\sup A$. By
(4), $F(\alpha)=\sup_{\xi\in A}F(\xi)\leq\beta$, so $\alpha$ is the greatest element of $A$, and
$\beta<F(\alpha+1)$. If $F(\alpha')\leq\beta<F(\alpha'+1)$, then $\alpha'\leq\alpha$,
and $F(\alpha)<F(\alpha'+1)$ gives $\alpha<\alpha'+1$ by (2); so $\alpha'=\alpha$.

(7) The sum and the product are continuous in $\beta$ by definition. By (1) it remains
to compare consecutive values. For the sum,
$\alpha+\beta<(\alpha+\beta)+1=\alpha+(\beta+1)$. Let $\alpha\geq1$. As the function
$\xi\mapsto\alpha\beta+\xi$ is strictly increasing,
$\alpha\beta=\alpha\beta+0<\alpha\beta+\alpha=\alpha(\beta+1)$.

For the power two equalities are needed: $0+\xi=\xi$ and $1\cdot\xi=\xi$ for every
ordinal $\xi$. Both hold for $\xi=0$; they pass from $\xi$ to $\xi+1$, since
$0+(\xi+1)=(0+\xi)+1$ and $1\cdot(\xi+1)=1\cdot\xi+1$; and they hold for a limit
ordinal $\lambda$ if they hold for all $\xi<\lambda$, since
$\sup_{\xi<\lambda}\xi=\lambda$ by {prf:ref}`prop-supremum-ordinals`(4). It
follows that $\gamma\cdot1=\gamma\cdot0+\gamma=0+\gamma=\gamma$ for every $\gamma$, and
$\alpha^1=1\cdot\alpha=\alpha$. Let $\alpha\geq2$. Since
$\alpha^0=1\leq\alpha=\alpha^1$, the supremum over $0<\xi<\lambda$ in the definition of
$\alpha^\lambda$ is equal to the supremum over all $\xi<\lambda$, and
$\beta\mapsto\alpha^\beta$ is continuous. Next, $\alpha^\beta\geq1$ for every $\beta$:
this holds for $\beta=0$ and, as $\alpha^\lambda\geq\alpha^1$, for limit ordinals
$\lambda$; and if $\alpha^\beta\geq1$, then
$\alpha^{\beta+1}=\alpha^\beta\cdot\alpha>\alpha^\beta\cdot0=0$, because
multiplication by $\alpha^\beta\geq1$ on the left is strictly increasing. For the same
reason
$\alpha^\beta=\alpha^\beta\cdot1<\alpha^\beta\cdot\alpha=\alpha^{\beta+1}$.
:::

:::{prf:proposition} Laws of ordinal arithmetic
:label: prop-ordinal-arithmetic-laws

Let $\alpha$, $\beta$, and $\gamma$ be ordinals.

1. $0+\alpha=\alpha+0=\alpha$ and $(\alpha+\beta)+\gamma=\alpha+(\beta+\gamma)$.
1. $\beta<\gamma$ if and only if $\alpha+\beta<\alpha+\gamma$. Hence
   $\alpha+\beta=\alpha+\gamma$ implies $\beta=\gamma$. If $\alpha\leq\beta$, then
   $\alpha+\gamma\leq\beta+\gamma$. In particular $\alpha\leq\alpha+\beta$ and
   $\beta\leq\alpha+\beta$.
1. $0\alpha=\alpha0=0$ and $1\alpha=\alpha1=\alpha$; and $\alpha\beta=0$ only if
   $\alpha=0$ or $\beta=0$.
1. $\alpha(\beta+\gamma)=\alpha\beta+\alpha\gamma$ and
   $(\alpha\beta)\gamma=\alpha(\beta\gamma)$.
1. If $\alpha\geq1$, then $\beta<\gamma$ if and only if
   $\alpha\beta<\alpha\gamma$; hence $\alpha\beta=\alpha\gamma$ implies $\beta=\gamma$.
   If $\alpha\leq\beta$, then $\alpha\gamma\leq\beta\gamma$. In particular
   $\alpha\leq\alpha\beta$ and $\alpha\leq\beta\alpha$ if $\beta\geq1$.
1. $\alpha^0=1$, $\alpha^1=\alpha$, $1^\beta=1$, and $0^\beta=0$ if $\beta\geq1$;
   and $\alpha^\beta\geq1$ if $\alpha\geq1$.
1. $\alpha^{\beta+\gamma}=\alpha^\beta\alpha^\gamma$ and
   $\alpha^{\beta\gamma}=(\alpha^\beta)^\gamma$.
1. If $\alpha\geq2$, then $\beta<\gamma$ if and only if
   $\alpha^\beta<\alpha^\gamma$; hence $\beta\leq\alpha^\beta$, and
   $\alpha^\beta=\alpha^\gamma$ implies $\beta=\gamma$. If $\alpha\geq1$ and
   $\beta\leq\gamma$, then $\alpha^\beta\leq\alpha^\gamma$. If $\alpha\leq\beta$, then
   $\alpha^\gamma\leq\beta^\gamma$.

:::

:::{prf:proof}
All inductions are on the last variable, by
{prf:ref}`thm-transfinite-induction`(2), and $\lambda$ denotes a limit ordinal. The
functions $\xi\mapsto\alpha+\xi$, $\xi\mapsto\alpha\xi$ for $\alpha\geq1$, and
$\xi\mapsto\alpha^\xi$ for $\alpha\geq2$ are normal and therefore commute with suprema
of nonempty sets ({prf:ref}`prop-normal-function-basic`(4) and (7)).

(1) The equality $0+\alpha=\alpha$ follows by induction, the limit step being
$0+\lambda=\sup_{\xi<\lambda}\xi=\lambda$ by
{prf:ref}`prop-supremum-ordinals`(4). For the associative law the case
$\gamma=0$ holds, and the successor step is
$$
(\alpha+\beta)+(\gamma+1)=((\alpha+\beta)+\gamma)+1=(\alpha+(\beta+\gamma))+1=
\alpha+((\beta+\gamma)+1)=\alpha+(\beta+(\gamma+1)).
$$
The limit step is
$$
(\alpha+\beta)+\lambda=\sup_{\xi<\lambda}(\alpha+(\beta+\xi))=
\alpha+\sup_{\xi<\lambda}(\beta+\xi)=\alpha+(\beta+\lambda).
$$

(2) The first two statements hold because $\xi\mapsto\alpha+\xi$ is strictly
increasing. The third is an induction on $\gamma$: if
$\alpha+\gamma\leq\beta+\gamma$, then
$(\alpha+\gamma)+1\leq(\beta+\gamma)+1$; and at a limit ordinal one compares the
suprema term by term. Finally $\alpha=\alpha+0\leq\alpha+\beta$ and
$\beta=0+\beta\leq\alpha+\beta$.

(3) By induction $0\alpha=0$, as $0\alpha+0=0\alpha$ and $\sup\{0\}=0$. One has
$\alpha1=\alpha0+\alpha=0+\alpha=\alpha$, and $1\alpha=\alpha$ by induction, as
$1(\alpha+1)=1\alpha+1$ and $\sup_{\xi<\lambda}\xi=\lambda$. If
$\alpha,\beta\geq1$, then $\alpha\beta>\alpha0=0$.

(4) If $\alpha=0$, all products that occur are $0$ by (3). Let $\alpha\geq1$. For the
first law the case $\gamma=0$ holds. The successor step is
$$
\alpha(\beta+(\gamma+1))=\alpha(\beta+\gamma)+\alpha=
(\alpha\beta+\alpha\gamma)+\alpha=\alpha\beta+(\alpha\gamma+\alpha)=
\alpha\beta+\alpha(\gamma+1),
$$
and the limit step is
$$
\alpha(\beta+\lambda)=\alpha\sup_{\xi<\lambda}(\beta+\xi)=
\sup_{\xi<\lambda}(\alpha\beta+\alpha\xi)=\alpha\beta+\sup_{\xi<\lambda}\alpha\xi=
\alpha\beta+\alpha\lambda.
$$
For the second law the case $\gamma=0$ holds, the successor step is
$(\alpha\beta)(\gamma+1)=\alpha(\beta\gamma)+\alpha\beta=\alpha(\beta\gamma+\beta)=
\alpha(\beta(\gamma+1))$ by the first law, and the limit step is
$$
(\alpha\beta)\lambda=\sup_{\xi<\lambda}\alpha(\beta\xi)=
\alpha\sup_{\xi<\lambda}\beta\xi=\alpha(\beta\lambda).
$$

(5) The function $\xi\mapsto\alpha\xi$ is strictly increasing if $\alpha\geq1$. The
weak inequality is an induction on $\gamma$: if $\alpha\leq\beta$ and
$\alpha\gamma\leq\beta\gamma$, then
$\alpha\gamma+\alpha\leq\beta\gamma+\alpha\leq\beta\gamma+\beta$ by (2); at a limit
ordinal one compares the suprema term by term. Let $\beta\geq1$. Then
$\alpha=1\alpha\leq\beta\alpha$; and $\alpha=\alpha1\leq\alpha\beta$, where for
$\alpha=0$ both sides are $0$.

(6) One has $\alpha^1=\alpha^0\alpha=1\alpha=\alpha$. The equality $1^\beta=1$ follows
by induction, with $1\cdot1=1$ and $\sup\{1\}=1$. One has $0^{\beta+1}=0^\beta0=0$, and
hence, by induction, $0^\lambda=\sup_{0<\xi<\lambda}0^\xi=0$. If $\alpha\geq2$, then
$\alpha^\beta\geq\alpha^0=1$ because the power is strictly increasing in the exponent,
and for $\alpha=1$ it is $1$.

(7) First law. Let $\alpha=0$. If $\beta=\gamma=0$, both sides are $1$; otherwise
$\beta+\gamma\geq1$, the left side is $0$, and one of the factors on the right is $0$.
If $\alpha=1$, all powers are $1$. Let $\alpha\geq2$. The case $\gamma=0$ holds, the
successor step is $\alpha^{\beta+(\gamma+1)}=\alpha^{\beta+\gamma}\alpha=
(\alpha^\beta\alpha^\gamma)\alpha=\alpha^\beta\alpha^{\gamma+1}$ by (4), and the limit
step is
$$
\alpha^{\beta+\lambda}=\sup_{\xi<\lambda}\alpha^{\beta+\xi}=
\sup_{\xi<\lambda}\alpha^\beta\alpha^\xi=\alpha^\beta\sup_{\xi<\lambda}\alpha^\xi=
\alpha^\beta\alpha^\lambda,
$$
where $\alpha^\beta\geq1$ by (6).
Second law. If $\beta=0$, $\gamma=0$, or $\alpha=1$, both sides are $1$. If $\alpha=0$
and $\beta,\gamma\geq1$, then $\beta\gamma\geq1$ and both sides are $0$. Let
$\alpha\geq2$ and $\beta\geq1$, so that $\alpha^\beta\geq\alpha\geq2$. The case
$\gamma=0$ holds, the successor step is
$\alpha^{\beta(\gamma+1)}=\alpha^{\beta\gamma+\beta}=\alpha^{\beta\gamma}\alpha^\beta=
(\alpha^\beta)^\gamma\alpha^\beta=(\alpha^\beta)^{\gamma+1}$ by the first law, and the
limit step is
$$
\alpha^{\beta\lambda}=\sup_{\xi<\lambda}\alpha^{\beta\xi}=
\sup_{\xi<\lambda}(\alpha^\beta)^\xi=(\alpha^\beta)^\lambda.
$$

(8) If $\alpha\geq2$, the function $\xi\mapsto\alpha^\xi$ is strictly increasing, and
$\beta\leq\alpha^\beta$ by {prf:ref}`prop-normal-function-basic`(2); for
$\alpha=1$ all powers are $1$. The last statement is an induction on $\gamma$: for
$\gamma=0$ both sides are $1$; if $\alpha^\gamma\leq\beta^\gamma$, then
$\alpha^\gamma\alpha\leq\beta^\gamma\alpha\leq\beta^\gamma\beta$ by (5), the second
inequality being an equality if $\beta^\gamma=0$; and at a limit ordinal one compares
the suprema over $0<\xi<\lambda$ term by term.
:::

:::{prf:theorem} Subtraction, division, and logarithm
:label: thm-ordinal-division

Let $\alpha$ and $\beta$ be ordinals.

1. If $\alpha\leq\beta$, there is exactly one ordinal $\gamma$ with
   $\alpha+\gamma=\beta$. It is the *difference* $\beta-\alpha$. Elsewhere
   $\beta-\alpha$ sometimes denotes the least ordinal $\xi$ with $\xi+\alpha=\beta$, if
   there is one.
1. If $\beta\geq1$, there is exactly one pair $(\gamma,\rho)$ of ordinals with
   $\alpha=\beta\gamma+\rho$ and $\rho<\beta$. The ordinal $\gamma$ is the
   *quotient* and $\rho$ the *remainder* of $\alpha$ on division by $\beta$.
1. If $\beta\geq2$ and $\alpha\geq1$, there is exactly one triple
   $(\gamma,\delta,\rho)$ of ordinals with $\alpha=\beta^\gamma\delta+\rho$,
   $1\leq\delta<\beta$, and $\rho<\beta^\gamma$. The ordinal $\gamma$ is the greatest
   ordinal with $\beta^\gamma\leq\alpha$. It is the *logarithm*
   $\log_\beta\alpha$ of $\alpha$ to the base $\beta$.
:::

:::{prf:proof}
(1) The function $\xi\mapsto\alpha+\xi$ is normal, so by
{prf:ref}`prop-normal-function-basic`(6) there is $\gamma$ with
$\alpha+\gamma\leq\beta<\alpha+(\gamma+1)=(\alpha+\gamma)+1$, that is,
$\alpha+\gamma=\beta$. It is unique by
{prf:ref}`prop-ordinal-arithmetic-laws`(2).

(2) The function $\xi\mapsto\beta\xi$ is normal with value $0$ at $0$, so there is
$\gamma$ with $\beta\gamma\leq\alpha<\beta(\gamma+1)=\beta\gamma+\beta$. Let
$\rho=\alpha-\beta\gamma$, by (1). From $\beta\gamma+\rho<\beta\gamma+\beta$ it follows
that $\rho<\beta$. Conversely, if $\alpha=\beta\gamma+\rho$ with $\rho<\beta$, then
$\beta\gamma\leq\alpha<\beta(\gamma+1)$, which determines $\gamma$ by
{prf:ref}`prop-normal-function-basic`(6), and $\rho$ is determined by (1).

(3) The function $\xi\mapsto\beta^\xi$ is normal and $\beta^0=1\leq\alpha$, so there is
a greatest $\gamma$ with $\beta^\gamma\leq\alpha$, and
$\alpha<\beta^{\gamma+1}=\beta^\gamma\beta$. By (2) and
$\beta^\gamma\geq1$ there are $\delta$ and $\rho<\beta^\gamma$ with
$\alpha=\beta^\gamma\delta+\rho$. As $\rho<\beta^\gamma\leq\alpha$, $\delta\neq0$. As
$\beta^\gamma\delta\leq\alpha<\beta^\gamma\beta$, $\delta<\beta$. Conversely, let
$(\gamma,\delta,\rho)$ be a triple as stated. Then
$\beta^\gamma\leq\beta^\gamma\delta\leq\alpha$ and
$$
\alpha<\beta^\gamma\delta+\beta^\gamma=\beta^\gamma(\delta+1)\leq\beta^\gamma\beta=
\beta^{\gamma+1},
$$
which determines $\gamma$ by {prf:ref}`prop-normal-function-basic`(6); the
ordinals $\delta$ and $\rho$ are then determined by (2).
:::

:::{prf:proposition} Rules for division and logarithm
:label: prop-ordinal-division-rules

Let $\alpha$, $\beta$, $\gamma$, $\delta$, and $\rho$ be ordinals.

1. If $\alpha\leq\beta$, then $\alpha+\gamma\leq\beta$ if and only if
   $\gamma\leq\beta-\alpha$, and $\alpha+\gamma<\beta$ if and only if
   $\gamma<\beta-\alpha$. One has $(\alpha+\beta)-\alpha=\beta$, and
   $\beta-(\alpha+\gamma)=(\beta-\alpha)-\gamma$ if $\alpha+\gamma\leq\beta$.
1. Let $\beta\geq1$, and let $\gamma$ be the quotient and $\rho$ the remainder of
   $\alpha$ on division by $\beta$. One has $\beta\delta\leq\alpha$ if and only if
   $\delta\leq\gamma$. The quotient of $\beta\delta+\alpha$ on division by $\beta$ is
   $\delta+\gamma$, and its remainder is $\rho$.
1. If $\beta\geq1$, then $\beta$ divides $\alpha$ if and only if the remainder of
   $\alpha$ on division by $\beta$ is $0$. If $\beta$ divides $\alpha$, then $\beta$
   divides $\alpha+\delta$ if and only if $\beta$ divides $\delta$. If $\beta$ divides
   $\alpha$ and $\alpha\geq1$, then $\beta\leq\alpha$. If $\beta$ divides $\alpha$ and
   $\alpha$ divides $\beta$, then $\alpha=\beta$.
1. Let $\beta\geq2$ and $\alpha,\delta\geq1$. One has $\beta^\gamma\leq\alpha$ if and
   only if $\gamma\leq\log_\beta\alpha$; also $\log_\beta\alpha\leq\alpha$ and
   $\log_\beta\beta^\gamma=\gamma$. If $\delta\leq\alpha$, then
   $\log_\beta\delta\leq\log_\beta\alpha$. One has
   $\log_\beta\alpha+\log_\beta\delta\leq\log_\beta(\alpha\delta)$, and
   $\log_\beta(\beta^\gamma\delta+\rho)=\gamma+\log_\beta\delta$ if $\rho<\beta^\gamma$.
1. If $\rho<\beta^\gamma$ and $\delta<\beta$, then
   $\beta^\gamma\delta+\rho<\beta^{\gamma+1}$.
:::

:::{prf:proof}
(1) The inequalities compare $\alpha+\gamma$ with $\alpha+(\beta-\alpha)=\beta$, and
$\xi\mapsto\alpha+\xi$ is strictly increasing. The first equality is the uniqueness of
the difference. If $\alpha+\gamma\leq\beta$, put $\eta=\beta-(\alpha+\gamma)$. Then
$\alpha+(\gamma+\eta)=\beta$, so $\gamma+\eta=\beta-\alpha$ and
$\eta=(\beta-\alpha)-\gamma$.

(2) If $\delta\leq\gamma$, then $\beta\delta\leq\beta\gamma\leq\alpha$. If
$\delta\geq\gamma+1$, then
$\beta\delta\geq\beta(\gamma+1)=\beta\gamma+\beta>\beta\gamma+\rho=\alpha$. The second
statement holds because
$\beta\delta+\alpha=\beta\delta+\beta\gamma+\rho=\beta(\delta+\gamma)+\rho$.

(3) The first statement is the uniqueness in {prf:ref}`thm-ordinal-division`(2). For
$\beta\geq1$ the second follows from it, since by (2) the ordinals $\alpha+\delta$ and
$\delta$ have the same remainder on division by $\beta$ if $\beta$ divides $\alpha$.
For $\beta=0$ one has $\alpha=0$, and the statement holds. If
$\alpha=\beta\gamma\geq1$, then $\gamma\geq1$ and $\alpha\geq\beta$. In the last
statement, if one of $\alpha$ and $\beta$ is $0$, so is the other, because $0\gamma=0$;
otherwise $\beta\leq\alpha\leq\beta$.

(4) The first statement holds because $\log_\beta\alpha$ is the greatest ordinal with
$\beta^{\log_\beta\alpha}\leq\alpha$ and the powers of $\beta$ are strictly increasing
in the exponent. It gives $\log_\beta\beta^\gamma=\gamma$ and the monotonicity, and
$\log_\beta\alpha\leq\beta^{\log_\beta\alpha}\leq\alpha$. The inequality for the product
follows from $\beta^{\log_\beta\alpha+\log_\beta\delta}=
\beta^{\log_\beta\alpha}\beta^{\log_\beta\delta}\leq\alpha\delta$. Let
$\rho<\beta^\gamma$ and $\varepsilon=\log_\beta\delta$. Then
$\beta^\varepsilon\leq\delta<\beta^{\varepsilon+1}$, so
$\delta+1\leq\beta^{\varepsilon+1}$, and
$$
\beta^{\gamma+\varepsilon}=\beta^\gamma\beta^\varepsilon\leq\beta^\gamma\delta+\rho<
\beta^\gamma(\delta+1)\leq\beta^{\gamma+\varepsilon+1}.
$$
Hence $\gamma+\varepsilon$ is the greatest exponent $\eta$ with
$\beta^\eta\leq\beta^\gamma\delta+\rho$.

(5) One has
$\beta^\gamma\delta+\rho<\beta^\gamma\delta+\beta^\gamma=\beta^\gamma(\delta+1)\leq
\beta^\gamma\beta=\beta^{\gamma+1}$.
:::

:::{prf:proposition} Arithmetic with finite ordinals and $\omega$
:label: prop-omega-arithmetic

1. For natural numbers $m$ and $n$ the ordinals $m+n$, $mn$, and $m^n$ are the usual
   sum, product, and power.
1. If $n\in\mathbb{N}$, then $n+\omega=\omega$; if $n\geq1$, then
   $n\omega=\omega$; and if $n\geq2$, then $n^\omega=\omega$.
1. For an ordinal $\alpha$, $1+\alpha=\alpha$ if and only if $\alpha\geq\omega$, and
   in this case $n+\alpha=\alpha$ for every $n\in\mathbb{N}$.
1. For every ordinal $\alpha$ there is exactly one pair $(\beta,n)$ with
   $\beta\in\mathrm{Ord}$, $n\in\mathbb{N}$, and $\alpha=\omega\beta+n$. The ordinal
   $\alpha$ is $0$ or a limit ordinal if and only if $n=0$, that is, if and only if
   $\omega$ divides $\alpha$.
1. Let $\beta\geq1$. For an ordinal $\alpha$, $\alpha<\omega^\beta$ if and only if
   $\alpha<\omega^\gamma n$ for some $\gamma<\beta$ and some $n\in\mathbb{N}$.
:::

:::{prf:proof}
(1) The successor of the ordinal $n$ is the ordinal $n+1$
({prf:ref}`prop-finite-ordinals`(2)), so the defining equations of the ordinal
operations restrict to the recursive equations of the operations of $\mathbb{N}$, with
$0^0=1$.

(2) By (1), $n+\omega=\sup_{m<\omega}(n+m)$ is the supremum of a set of natural numbers
that contains a number greater than any given one, and so it is $\omega$. The same
holds for $n\omega=\sup_{m<\omega}nm$ if $n\geq1$, and for
$n^\omega=\sup_{0<m<\omega}n^m$ if $n\geq2$, since $n^m\geq m$ by
{prf:ref}`prop-ordinal-arithmetic-laws`(8).

(3) If $\alpha\geq\omega$, then $\alpha=\omega+\delta$ with $\delta=\alpha-\omega$, by
{prf:ref}`thm-ordinal-division`(1), and
$n+\alpha=(n+\omega)+\delta=\omega+\delta=\alpha$. If $\alpha=m$ is finite, then
$1+m=m+1\neq m$ by (1).

(4) The first statement is {prf:ref}`thm-ordinal-division`(2) for division by
$\omega$, as the ordinals smaller than $\omega$ are the natural numbers. If $n=m+1$,
then $\alpha=(\omega\beta+m)+1$ is a successor. Let $n=0$. If $\beta=0$, then
$\alpha=0$. Let $\beta\geq1$ and $\xi<\omega\beta$, and write $\xi=\omega\delta+m$ with
$m\in\mathbb{N}$. Then $\omega\delta<\omega\beta$, hence $\delta<\beta$, and
$$
\xi+1=\omega\delta+(m+1)<\omega\delta+\omega=\omega(\delta+1)\leq\omega\beta.
$$
So $\omega\beta$ is a limit ordinal by {prf:ref}`prop-successor-ordinals`(2).
The ordinal $\omega$ divides $\alpha$ if and only if $\alpha=\omega\beta+0$ for some
$\beta$.

(5) If $\alpha<\omega^\gamma n$ with $\gamma<\beta$, then
$\alpha<\omega^\gamma\omega=\omega^{\gamma+1}\leq\omega^\beta$. Conversely, let
$\alpha<\omega^\beta$. If $\beta=\gamma+1$, then
$\omega^\beta=\omega^\gamma\omega=\sup_{n<\omega}\omega^\gamma n$, so
$\alpha<\omega^\gamma n$ for some $n$ by {prf:ref}`prop-supremum-ordinals`(1). If
$\beta$ is a limit ordinal, then $\omega^\beta=\sup_{0<\gamma<\beta}\omega^\gamma$ and
$\alpha<\omega^\gamma=\omega^\gamma1$ for some $\gamma<\beta$.
:::

:::{prf:example}
:label: ex-ordinal-arithmetic-failures

By {prf:ref}`prop-omega-arithmetic`(2), $1+\omega=\omega<\omega+1$ and
$2\omega=\omega<\omega+\omega=\omega2$, so neither the sum nor the product is
commutative. The product does not distribute over a sum in the left factor:
$(1+1)\omega=\omega$, while $1\omega+1\omega=\omega2$. The power of a product is not the
product of the powers:
$(\omega2)^2=\omega(2\omega)2=\omega\omega2=\omega^22<\omega^24=\omega^22^2$. The weak
inequalities of {prf:ref}`prop-ordinal-arithmetic-laws` cannot be replaced by
strict ones: $0<1$ and $0+\omega=1+\omega$; $1<2$ and $1\omega=2\omega$; $2<3$ and
$2^\omega=3^\omega=\omega$.
:::

:::{prf:proposition} Limit ordinals and arithmetic
:label: prop-limit-ordinal-arithmetic

Let $\alpha$, $\beta$, and $\gamma$ be ordinals.

1. $\alpha+\beta$ is a limit ordinal if and only if $\beta$ is a limit ordinal, or
   $\beta=0$ and $\alpha$ is a limit ordinal.
1. If $\alpha,\beta\geq1$ and one of $\alpha$ and $\beta$ is a limit ordinal, then
   $\alpha\beta$ is a limit ordinal.
1. If $\alpha\geq2$ and $\beta$ is a limit ordinal, then $\alpha^\beta$ is a limit
   ordinal. If $\alpha$ is a limit ordinal and $\beta\geq1$, then $\alpha^\beta$ is a
   limit ordinal.
1. If $\beta+\alpha=\alpha$, then $(\alpha+\beta)(\gamma+1)=\alpha(\gamma+1)+\beta$,
   and $(\alpha+\beta)\gamma=\alpha\gamma$ if $\gamma$ is a limit ordinal.
:::

:::{prf:proof}
Normal functions map limit ordinals to limit ordinals
({prf:ref}`prop-normal-function-basic`(3) and (7)). If $\beta$ is a limit ordinal,
this gives (1), (2), and the first statement of (3).
(1) If $\beta=0$, the sum is $\alpha$. If $\beta=\delta+1$, the sum is the successor of
$\alpha+\delta$.
(2) If $\alpha$ is a limit ordinal and $\beta=\delta+1$, then
$\alpha\beta=\alpha\delta+\alpha$ is a limit ordinal by (1).
(3) Let $\alpha$ be a limit ordinal; then $\alpha\geq2$. If $\beta=\delta+1$, then
$\alpha^\beta=\alpha^\delta\alpha$ with $\alpha^\delta\geq1$ is a limit ordinal by (2).

(4) Let $\beta+\alpha=\alpha$. Then $\beta\leq\beta+\alpha=\alpha$. The first equality
is proved by induction on $\gamma$, and the second on the way. For $\gamma=0$ both
sides are $\alpha+\beta$. If the equality holds for $\gamma$, then
$$
(\alpha+\beta)(\gamma+2)=\alpha(\gamma+1)+\beta+\alpha+\beta=
\alpha(\gamma+1)+\alpha+\beta=\alpha(\gamma+2)+\beta.
$$
Let $\gamma$ be a limit ordinal, and suppose that the equality holds for every
$\xi<\gamma$. Then
$$
(\alpha+\beta)\xi\leq(\alpha+\beta)(\xi+1)=\alpha(\xi+1)+\beta\leq
\alpha(\xi+1)+\alpha=\alpha(\xi+2)\leq\alpha\gamma
$$
for $\xi<\gamma$, so $(\alpha+\beta)\gamma\leq\alpha\gamma$, and the reverse inequality
holds because $\alpha\leq\alpha+\beta$. This is the second equality for $\gamma$, and it
gives $(\alpha+\beta)(\gamma+1)=\alpha\gamma+\alpha+\beta=\alpha(\gamma+1)+\beta$.
:::

:::{prf:definition} Sum and product of linearly ordered sets
:label: def-sum-product-orders

Let $V$ and $W$ be linearly ordered sets. The *sum* $V\oplus W$ is the disjoint
union of $V$ and $W$, in which the elements of $V$ and those of $W$ are ordered as
before and every element of $V$ is smaller than every element of $W$. The
*product* $V\otimes W$ is the set $V\times W$ ordered by the last difference:
$(v,w)<(v',w')$ if and only if $w<w'$, or $w=w'$ and $v<v'$.
:::

:::{prf:proposition} Order types of sums and products
:label: prop-order-type-sum-product

Let $V$ and $W$ be well-ordered sets. The linearly ordered sets $V\oplus W$ and
$V\otimes W$ are well-ordered, and
$$
\operatorname{otp}(V\oplus W)=\operatorname{otp}(V)+\operatorname{otp}(W),\qquad
\operatorname{otp}(V\otimes W)=\operatorname{otp}(V)\cdot\operatorname{otp}(W).
$$
:::

:::{prf:proof}
By {prf:ref}`thm-order-type`(2) let $V=\alpha$ and $W=\beta$ be ordinals. Let
$\iota_0\colon\alpha\to\alpha\oplus\beta$ and $\iota_1\colon\beta\to\alpha\oplus\beta$ be
the two injections into the disjoint union. Define
$f\colon\alpha\oplus\beta\to\alpha+\beta$ by $f(\iota_0(\xi))=\xi$ for $\xi\in\alpha$ and
$f(\iota_1(\eta))=\alpha+\eta$ for $\eta\in\beta$. Since $\xi<\alpha\leq\alpha+\eta$ and
$\eta\mapsto\alpha+\eta$ is strictly increasing, $f$ is strictly increasing, with
values in $\alpha+\beta$. It is onto: if $\alpha\leq\zeta<\alpha+\beta$, then
$\zeta=\alpha+\eta$ for some $\eta$ by {prf:ref}`thm-ordinal-division`(1), and
$\alpha+\eta<\alpha+\beta$ gives $\eta<\beta$. So $f$ is an isomorphism.

Define $g\colon\alpha\otimes\beta\to\alpha\beta$ by $g(\xi,\eta)=\alpha\eta+\xi$. If
$\xi<\alpha$ and $\eta<\eta'$, then
$$
\alpha\eta+\xi<\alpha\eta+\alpha=\alpha(\eta+1)\leq\alpha\eta'.
$$
If $\xi<\xi'<\alpha$, then $\alpha\eta+\xi<\alpha\eta+\xi'$.
Hence $g$ is strictly increasing, and, with $\eta'=\beta$, its values are smaller than
$\alpha\beta$. It is onto: if $\zeta<\alpha\beta$, then $\alpha\geq1$ and
$\zeta=\alpha\eta+\xi$ with $\xi<\alpha$ by {prf:ref}`thm-ordinal-division`(2), and
$\alpha\eta\leq\zeta<\alpha\beta$ gives $\eta<\beta$. So $g$ is an isomorphism. In
particular both linearly ordered sets are isomorphic to ordinals, and so they are
well-ordered.
:::

:::{prf:proposition} Ordinals that commute under addition
:label: prop-commuting-ordinals

Let $\alpha$ and $\beta$ be ordinals. One has $\alpha+\beta=\beta+\alpha$ if and only if
there are an ordinal $\gamma$ and natural numbers $m$ and $n$ with $\alpha=\gamma m$ and
$\beta=\gamma n$.
:::

:::{prf:proof}
If $\alpha=\gamma m$ and $\beta=\gamma n$, then
$\alpha+\beta=\gamma(m+n)=\gamma(n+m)=\beta+\alpha$ by
{prf:ref}`prop-ordinal-arithmetic-laws`(4) and
{prf:ref}`prop-omega-arithmetic`(1). The converse is proved by induction on the
greater of the two ordinals; by symmetry let $\alpha\leq\beta$ and
$\alpha+\beta=\beta+\alpha$. If $\alpha=0$, take $\gamma=\beta$, $m=0$, and $n=1$. If
$\alpha=\beta$, take $\gamma=\alpha$ and $m=n=1$. Let $0<\alpha<\beta$ and
$\beta=\alpha+\delta$. Then
$$
\alpha+(\alpha+\delta)=\alpha+\beta=\beta+\alpha=\alpha+(\delta+\alpha),
$$
so $\alpha+\delta=\delta+\alpha$ by {prf:ref}`prop-ordinal-arithmetic-laws`(2).
Moreover $\delta\leq\beta$, and $\delta=\beta$ is impossible, since it would give
$\beta=\alpha+\delta=\delta+\alpha=\beta+\alpha>\beta$. So both $\alpha$ and $\delta$
are smaller than $\beta$, and by the induction hypothesis $\alpha=\gamma m$ and
$\delta=\gamma k$ for some $\gamma$, $m$, and $k$. Hence $\beta=\gamma(m+k)$.
:::

(sec-enumerating-functions)=
## Enumerating functions

:::{prf:definition} Enumerating function
:label: def-enumerating-function

Let $C$ be an unbounded class of ordinals. The *enumerating function* of $C$ is the
class function $F_C$ on $\mathrm{Ord}$ defined by recursion
({prf:ref}`thm-transfinite-induction`(3)): $F_C(\alpha)$ is the least element of $C$
that is greater than $F_C(\xi)$ for every $\xi<\alpha$. Such an element exists: the class
$\{F_C(\xi):\xi<\alpha\}$ is a set by replacement, so it has an upper bound
({prf:ref}`prop-supremum-ordinals`(6)); as $C$ is unbounded, it has elements greater
than this bound, and there is a least one ({prf:ref}`thm-order-type`(1)). The class
$C$ is *closed* if $\sup X\in C$ for every nonempty set $X\subseteq C$.
:::

:::{prf:proposition} Enumeration of a class of ordinals
:label: prop-enumerating-function

Let $C$ and $D$ be unbounded classes of ordinals with enumerating functions $F_C$ and
$F_D$.

1. $F_C$ is the only strictly increasing class function from $\mathrm{Ord}$ to
   $\mathrm{Ord}$ whose class of values is $C$. In particular $F_C(0)$ is the least
   element of $C$, $\alpha\leq F_C(\alpha)$ for every $\alpha$, and the enumerating
   function of the class of values of a strictly increasing class function
   $F\colon\mathrm{Ord}\to\mathrm{Ord}$ is $F$.
1. If $C\subseteq D$, then $F_D(\alpha)\leq F_C(\alpha)$ for every ordinal $\alpha$.
1. $F_C$ is normal if and only if $C$ is closed.
:::

:::{prf:proof}
(1) By definition the values of $F_C$ are in $C$ and $F_C(\xi)<F_C(\alpha)$ for
$\xi<\alpha$. So $\alpha\leq F_C(\alpha)$ by
{prf:ref}`prop-normal-function-basic`(2). Let $\gamma\in C$. As
$\gamma\leq F_C(\gamma)$, there is a least $\alpha$ with $\gamma\leq F_C(\alpha)$. For
$\xi<\alpha$ one has $F_C(\xi)<\gamma$, so $F_C(\alpha)\leq\gamma$ by the definition of
$F_C(\alpha)$, and $\gamma=F_C(\alpha)$. Hence the class of values is $C$. Let $F$ be
another strictly increasing class function with this class of values, and suppose that
$\alpha$ is the least ordinal with $F(\alpha)\neq F_C(\alpha)$. The ordinal $F(\alpha)$
is an element of $C$ greater than $F(\xi)=F_C(\xi)$ for every $\xi<\alpha$, so
$F_C(\alpha)<F(\alpha)$. Let $F_C(\alpha)=F(\beta)$. Then $\beta<\alpha$, so
$F_C(\alpha)=F(\beta)=F_C(\beta)$, a contradiction. The values of a strictly increasing
class function $F$ form an unbounded class, since $\alpha\leq F(\alpha)$.

(2) Suppose that $F_D(\xi)\leq F_C(\xi)$ for every $\xi<\alpha$. The ordinal
$F_C(\alpha)$ is an element of $D$ greater than $F_C(\xi)\geq F_D(\xi)$ for every
$\xi<\alpha$, so $F_D(\alpha)\leq F_C(\alpha)$. The statement follows by induction.

(3) Let $C$ be closed and let $\lambda$ be a limit ordinal. The ordinal
$\sigma=\sup_{\xi<\lambda}F_C(\xi)$ is in $C$ and
$F_C(\xi)<F_C(\xi+1)\leq\sigma$ for every $\xi<\lambda$; so
$F_C(\lambda)\leq\sigma$. The reverse inequality holds because $F_C$ is strictly
increasing. Conversely, let $F_C$ be normal and let $X\subseteq C$ be a nonempty set.
By (1), $X=\{F_C(\alpha):\alpha\in Y\}$ for the class $Y=\{\alpha:F_C(\alpha)\in X\}$, which
is bounded by $\sup X$ and so is a nonempty set. By
{prf:ref}`prop-normal-function-basic`(4), $\sup X=F_C(\sup Y)\in C$.
:::

(sec-well-ordering-zorn)=
## The well-ordering theorem and Zorn's lemma

:::{prf:theorem} Well-ordering theorem
:label: thm-well-ordering

For every set $X$ there is a relation $<$ on $X$ such that $(X,<)$ is a well-ordered
set. Consequently every set is the image of an ordinal
under a bijection.
:::

:::{prf:proof}
By the axiom of choice there is a function $f$ that assigns to every nonempty subset
$A$ of $X$ an element $f(A)\in A$. The set $a=\{x\in X:x\notin x\}$ is not an element
of $X$, since $a\in X$ would give $a\in a$ if and only if $a\notin a$. By
{prf:ref}`thm-transfinite-induction`(3) there is a class function $F$ on
$\mathrm{Ord}$ such that, for every ordinal $\alpha$,
$F(\alpha)=f(X\setminus\{F(\xi):\xi<\alpha\})$ if this difference is nonempty, and
$F(\alpha)=a$ otherwise. If $F(\alpha)\neq a$, then $F(\alpha)\in X$ and
$F(\alpha)\neq F(\xi)$ for every $\xi<\alpha$. If this were the case for all $\alpha$,
then $F$ would be an injective class function from $\mathrm{Ord}$ to $X$, against
{prf:ref}`thm-burali-forti`. Let $\theta$ be the least ordinal with
$F(\theta)=a$. The restriction $h=F|\theta$ is an injective map into $X$, and it is onto
because $X\setminus\{F(\xi):\xi<\theta\}$ is empty. So $h\colon\theta\to X$ is the
required bijection, and the relation $x<y$ defined by $h^{-1}(x)<h^{-1}(y)$ is a
well-order of $X$.
:::

:::{prf:definition} Partial order, chain, maximal element
:label: def-chain-partial-order

A *partial order* on a set $P$ is a relation $\leq$ on $P$ that is reflexive,
transitive, and antisymmetric, that is, $x\leq y$ and $y\leq x$ imply $x=y$; $x<y$ means
$x\leq y$ and $x\neq y$. A *chain* of the partially ordered set $P$ is a subset
$C$ of $P$ such that $x\leq y$ or $y\leq x$ for all $x,y\in C$; the empty set is a
chain, although elsewhere chains are sometimes required to be nonempty. An *upper bound*
of a subset $A$ of $P$ is an element $u\in P$ with $x\leq u$ for every $x\in A$. An
element $m\in P$ is *maximal* if $m\leq x$ implies $x=m$, and *minimal* if $x\leq m$
implies $x=m$. A set of sets is partially ordered by inclusion.
:::

:::{prf:theorem} Zorn's lemma
:label: thm-zorn-lemma

1. Let $P$ be a partially ordered set in which every nonempty chain has an upper
   bound. For every $x\in P$ there is a maximal element $m$ of $P$ with $x\leq m$.
   In particular $P$ has a maximal element if it is not empty.
1. Let $\mathcal{F}$ be a set of sets such that $\bigcup\mathcal{C}\in\mathcal{F}$
   for every nonempty chain $\mathcal{C}$ of $\mathcal{F}$ with respect to inclusion.
   Every element of $\mathcal{F}$ is contained in a maximal element of $\mathcal{F}$.
1. Let $\mathcal{F}$ be a set of sets such that $\bigcap\mathcal{C}\in\mathcal{F}$
   for every nonempty chain $\mathcal{C}$ of $\mathcal{F}$ with respect to inclusion.
   Every element of $\mathcal{F}$ contains a minimal element of $\mathcal{F}$.

:::

:::{prf:proof}
(1) Suppose that $x\in P$ and that no maximal element $m$ of $P$ satisfies $x\leq m$.
Let $P_x=\{y\in P:x\leq y\}$. If $C$ is a nonempty chain contained in $P_x$, there is
$v\in P_x$ with $c<v$ for every $c\in C$: an upper bound $u$ of $C$ belongs to $P_x$
and is not maximal, so there is $v$ with $u<v$, and $c\leq u<v$ for $c\in C$. By the
axiom of choice there is a function $h$ on the set of the nonempty chains
$C\subseteq P_x$ such that $h(C)\in P_x$ and $c<h(C)$ for every $c\in C$. Let $g$ be the
class function with $g(C)=h(C)$ for these chains and $g(C)=x$ for every other set $C$.
By {prf:ref}`thm-transfinite-induction`(3) there is a class function $F$ on
$\mathrm{Ord}$ with $F(\alpha)=g(\{F(\xi):\xi<\alpha\})$ for every $\alpha$. By
induction on $\alpha$, $F(\alpha)\in P_x$ and $F(\xi)<F(\alpha)$ for every $\xi<\alpha$.
Indeed $F(0)=g(\emptyset)=x$. If $\alpha\geq1$ and the claim holds for the ordinals
smaller than $\alpha$, then $\{F(\xi):\xi<\alpha\}$ is a nonempty chain contained in
$P_x$, and the claim for $\alpha$ is the property of $g$. Hence $F$ is an injective
class function from $\mathrm{Ord}$ to $P$, against {prf:ref}`thm-burali-forti`.

(2) In $\mathcal{F}$ ordered by inclusion, $\bigcup\mathcal{C}$ is an upper bound of a
nonempty chain $\mathcal{C}$, and (1) applies.
(3) In $\mathcal{F}$ ordered by reverse inclusion the chains are the same,
$\bigcap\mathcal{C}$ is an upper bound of a nonempty chain $\mathcal{C}$, and the
maximal elements are the minimal elements for inclusion; so (1) applies.
:::

:::{prf:corollary} Maximal chains
:label: cor-maximal-chain

Let $P$ be a partially ordered set and let $C$ be a chain of $P$. There is a chain $M$
of $P$ with $C\subseteq M$ that is not properly contained in any chain of $P$.
:::

:::{prf:proof}
Let $\mathcal{F}$ be the set of the chains of $P$ that contain $C$. Let $\mathcal{C}$ be
a nonempty chain of $\mathcal{F}$ with respect to inclusion. If $a\in A\in\mathcal{C}$
and $b\in B\in\mathcal{C}$, then $A\subseteq B$ or $B\subseteq A$, so $a$ and $b$ belong
to a common element of $\mathcal{C}$ and are comparable. Hence $\bigcup\mathcal{C}$ is a
chain that contains $C$, and $\bigcup\mathcal{C}\in\mathcal{F}$. By
{prf:ref}`thm-zorn-lemma`(2) the element $C$ of $\mathcal{F}$ is contained in a
maximal element $M$ of $\mathcal{F}$. A chain of $P$ that contains $M$ contains $C$, so
it belongs to $\mathcal{F}$ and is equal to $M$.
:::

:::{prf:remark} Equivalents of the axiom of choice
:label: rem-ordinals-history

On the basis of the
other axioms of set theory each of the statements of {prf:ref}`thm-well-ordering` and
{prf:ref}`thm-zorn-lemma` is equivalent to the axiom of choice.

For the converse, let $\mathcal{A}$ be a set of nonempty sets. A well-order of
$\bigcup\mathcal{A}$ gives a choice function on $\mathcal{A}$, whose value at $A$ is the
least element of $A$. For the three statements of {prf:ref}`thm-zorn-lemma`, consider the
functions $f$ whose domain is a subset of $\mathcal{A}$ and that satisfy $f(A)\in A$ for
every $A$ in the domain, ordered by inclusion of their graphs. The empty function is one
of them, and the union of a nonempty chain of them is again one of them. So either of
(1) and (2) gives a maximal one, and so does (3), applied to the complements of the
graphs in $\mathcal{A}\times\bigcup\mathcal{A}$. The domain of a maximal one is
$\mathcal{A}$, since otherwise the function could be extended to one more element of
$\mathcal{A}$.
:::

% history

Cantor introduced the transfinite ordinals in 1883 as new numbers, generated by two principles:
every number has a successor, and every sequence of numbers without a last element is followed by a
next number {cite:p}`Cantor1883`. Each of them expresses the type of order of the well-ordered set
of its predecessors. The theory of well-ordered sets, which includes transfinite induction, is due
to Cantor (p. 26 of {cite}`Jech2003`). It was presented in full in 1897: Cantor defined the ordinals
as the order types of well-ordered sets, compared two well-ordered sets by means of their initial
segments, and treated the sums and products of ordinals and the powers of countable ordinals
{cite:p}`Cantor1897`. The same paper considers the limit of a strictly increasing sequence of
countable ordinals (§14, Theorem I, p. 220 of {cite}`Cantor1897`). Hessenberg's book of 1906 has the
theory for ordinals of every cardinality, with the theorem that a set of ordinals is well-ordered
and is followed by a next ordinal (pp. 65–66 of {cite}`Hessenberg1906`). In 1897 Burali-Forti
derived a contradiction from the comparability of the order types of the “perfectly ordered”
classes, a wider notion than that of a well-ordered set {cite:p}`BuraliForti1897`. The argument that
the ordinals do not form a set ({prf:ref}`thm-burali-forti`) is named after Burali-Forti. Cantor,
who had come to it before that paper appeared, described it in a letter to Dedekind of 3 August 1899
(p. 55 of {cite}`Kanamori2012`). Hessenberg discussed the contradiction in 1906 as an unresolved
problem (§98, p. 145 of {cite}`Hessenberg1906`). Hausdorff concluded in 1914, from the fact that
every set of ordinals is followed by a greater ordinal, that the ordinals do not form a set (p. 106
of {cite}`Hausdorff1914`).

Jacobsthal determined in 1907 the ordinals that commute with a given one under addition,
multiplication, or exponentiation {cite:p}`Jacobsthal1907`; for the addition of countable ordinals
Cantor had done so in 1897 (§19, Theorem I, p. 239 of {cite}`Cantor1897`). Jacobsthal also based the
arithmetic of ordinals on transfinite recursion, without reference to ordered sets
{cite:p}`Jacobsthal1909`. Veblen studied the continuous increasing functions of ordinals, which are
now called normal functions {cite:p}`Veblen1908`, and the sets of their values, which contain the
supremum of each of their nonempty subsets with the possible exception of their own supremum (§1, p.
281 of {cite}`Veblen1908`). The identification of an ordinal with the set of the smaller ordinals is
due to Zermelo and von Neumann (p. 26 of {cite}`Jech2003`). Zermelo had it most probably by 1915, in
notes that were not published (p. 58 of {cite}`Kanamori2012`). Mirimanoff described in 1917 the same
sets, with an indecomposable object in the place of the empty set (pp. 45–47 of
{cite}`Mirimanoff1917`). Von Neumann published the identification in 1923, in order to avoid the
notion of an order type, which von Neumann found vague, with the proof that every well-ordered set
is isomorphic to exactly one ordinal (p. 199 and no. 17, p. 207 of {cite}`vonNeumann1923`). The same
paper sketches a proof of the theorem on definitions by transfinite recursion in which each value
depends on the set of the earlier values (pp. 207–208 of {cite}`vonNeumann1923`). In 1928 a proof in
full followed, in which each value depends on the whole preceding function and on the ordinal that
is reached (Part III, pp. 386–391 of {cite}`vonNeumann1928Induktion`).

Cantor regarded it as a law of thought that every set can be well-ordered. Zermelo proved it in
1904 from the axiom of choice, which was formulated there for this purpose
{cite:p}`Zermelo1904`. Principles that yield maximal elements directly came later. Hausdorff
proved in a book of 1914 that every partially ordered set has a maximal chain (pp. 140–141 of
{cite}`Hausdorff1914`). Kuratowski deduced from the axiom of choice in 1922 that a nonempty family
of sets has minimal elements if it contains the intersection of each of its decreasing well-ordered
chains, and that the corresponding statement holds for unions and maximal elements (pp. 88–89 of
{cite}`Kuratowski1922`). Zorn's paper of 1935 took such a principle, for sets of sets that are
closed under unions of chains, as an axiom, and used it to prove theorems of algebra (p. 667 of
{cite}`Zorn1935`).

The text follows Chapters 2 and 5 of Jech's book {cite:p}`Jech2003`. There $0$ counts as a limit
ordinal, and the power with a limit exponent is a limit (Definition 2.20 of {cite}`Jech2003`), which
is defined for nondecreasing sequences (Definition 2.17 of {cite}`Jech2003`). At the base $0$ the
sequence of the powers falls from $1$ to $0$ at the first step; here the supremum is taken over the
positive exponents ({prf:ref}`rem-ordinal-power-zero`). For subsets of a regular uncountable
cardinal in place of $\mathrm{Ord}$ the third part of {prf:ref}`prop-enumerating-function` is stated
in Chapter 8 of {cite}`Jech2003`, after Lemma 8.2. The fourth part of
{prf:ref}`thm-transfinite-induction` is deduced from the third in the proof on this page; for a
successor step that depends only on $F(\alpha)$, the existence of the function is Theorem 4.11,
pp. 117–118, of {cite}`HrbacekJech1999`.

% formalisation-note

The statements on this page are formalised in Mathlib, in the following files of the
directory `Mathlib/SetTheory/Ordinal`: `Basic.lean` and
`Univ.lean` (by Mario Carneiro and Floris van Doorn), `Arithmetic.lean`,
`Exponential.lean`, and `Family.lean` (by Mario Carneiro, Floris van
Doorn, and Violeta Hernández Palacios), `Enum.lean` (by Violeta Hernández
Palacios), and `Commute.lean` (by Snir Broshi). Initial segments are in
`Mathlib/Order/InitialSeg.lean` (by the authors of `Arithmetic.lean`),
normal functions in `Mathlib/Order/IsNormal.lean` (by Violeta Hernández
Palacios), Zorn's lemma is in `Mathlib/Order/Zorn.lean` (by Johannes Hölzl), and
the well-ordering theorem in `Mathlib/SetTheory/Cardinal/Order.lean` (by
Johannes Hölzl, Mario Carneiro, and Floris van Doorn). In Mathlib an ordinal is an
isomorphism class of well-ordered types of a fixed universe; such a class corresponds
to the ordinal, in the sense of this page, to which its members are isomorphic, and
the subsets of the type of ordinals play the part of the classes of ordinals. That the
recursion equations in the third and the fourth part of
{prf:ref}`thm-transfinite-induction` determine the function is not stated separately
there.
