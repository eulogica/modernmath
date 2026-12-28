(sec-ergodic-group-actions)=
# Ergodic group actions

An action of a group by measure-preserving maps is called ergodic if the space cannot be divided into two measurable sets of positive
measure that every element of the group leaves unchanged up to null sets. For example, the rational numbers act on the real line by the
translations $x\mapsto x+q$. This action is ergodic for Lebesgue measure: a measurable set that has every rational number as a period is a
null set or the complement of a null set. But no single translation of the line is ergodic. So a group can act ergodically without
containing an ergodic element.

This page contains, as its main results, the theorems that a measurable function with values in a countably separated measurable space is
equal almost everywhere to an invariant function if it is invariant up to null sets, for an action of a countable group by measurable maps
({prf:ref}`thm-almost-invariant-functions-of-countable-semigroups`) and for a measurable action of a locally compact group with a countable
base and a $\sigma$-finite measure ({prf:ref}`thm-almost-invariant-functions-of-measurable-groups`), so that the ergodicity of these actions
can be tested on the invariant sets ({prf:ref}`cor-ergodicity-and-invariant-sets-for-actions`); the theorem that a transitive measurable
action of a locally compact group with a countable base is ergodic for every $\sigma$-finite invariant measure
({prf:ref}`thm-transitive-actions-are-ergodic`); the ergodicity of the translations of a measurable group, for its s-finite invariant
measures ({prf:ref}`thm-translations-of-measurable-groups`), and of a locally compact group, for its left Haar measure if this is
$\sigma$-finite ({prf:ref}`thm-translations-of-locally-compact-groups`); the theorem that a dense subgroup of a group which acts
continuously and ergodically on a Hausdorff space acts ergodically as well, if the measure is $\sigma$-finite, locally finite, and inner
regular ({prf:ref}`thm-dense-subgroups-act-ergodically`); the ergodicity of the translations of a locally compact group by the elements of a
countable dense subgroup ({prf:ref}`thm-countable-dense-subgroups-act-ergodically`); and the theorem that the translation of a compact group
by an element is ergodic if and only if the powers of the element are dense ({prf:ref}`thm-ergodic-translations-of-compact-groups`).

It also contains the definition of ergodic actions of semigroups ({prf:ref}`def-ergodic-action`); criteria for ergodicity
({prf:ref}`prop-criteria-for-ergodic-actions`) and the adjunction of an identity element
({prf:ref}`prop-adjoining-an-identity-to-an-action`); the comparison with ergodic maps ({prf:ref}`thm-ergodic-maps-as-actions`); the
ergodicity of actions with an ergodic element ({prf:ref}`thm-one-ergodic-element`); the theorem that the invariant functions of an ergodic
action are constant almost everywhere ({prf:ref}`thm-invariant-functions-of-ergodic-actions`); the comparison of a finite invariant measure
with a finite ergodic one ({prf:ref}`thm-absolutely-continuous-invariant-measures-of-actions` and
{prf:ref}`cor-ergodic-measures-of-actions-are-singular`); the theorem that the finite ergodic measures are the extreme points of the sets of
the invariant measures with a given finite total mass ({prf:ref}`thm-ergodic-measures-of-actions-are-extreme-points`); images of ergodic
measures ({prf:ref}`prop-factors-of-ergodic-actions`); the elements that preserve a finite measure
({prf:ref}`prop-elements-that-preserve-a-finite-measure`); the continuity of the preimages of a set in measure
({prf:ref}`lem-continuity-of-preimages-in-measure`) and the sets that are invariant under a dense set of elements
({prf:ref}`thm-sets-invariant-under-a-dense-set`); monoids that act minimally on another monoid
({prf:ref}`thm-ergodicity-through-a-minimal-action`); elements whose powers are dense ({prf:ref}`thm-elements-with-dense-powers`); the
density of the subgroups that act ergodically by translations for a strictly positive measure
({prf:ref}`prop-density-of-ergodic-subgroups`); endomorphisms of compact groups with dense iterated kernels
({prf:ref}`thm-endomorphisms-with-dense-iterated-kernels`); and examples ({prf:ref}`ex-ergodic-actions`,
{prf:ref}`ex-almost-invariant-sets-without-invariant-versions`, and {prf:ref}`ex-translations-by-dense-subgroups`).

**Conventions.** An action of a semigroup $S$ on a set $X$ is a map $S\times X\to X$, $(s,x)\mapsto sx$, with $s(tx)=(st)x$ for all
$s,t\in S$ and $x\in X$. If $S$ is a monoid with the identity element $e$, for example a group, then $ex=x$ is also required. For $s\in S$
and $A\subseteq X$ let $s^{-1}(A)=\{x\in X:sx\in A\}$ be the preimage of $A$ under the map $x\mapsto sx$. If $S$ is a group, this is the set
$s^{-1}A=\{s^{-1}a:a\in A\}$. The conventions on measures are those of [](#sec-measure-preserving-maps) and [](#sec-ergodic-maps). In
particular $\mathcal{A}_\mu$ is the domain of the completion of a measure $\mu$ on $\mathcal{A}$, whose value at $A\in\mathcal{A}_\mu$ is
also written $\mu(A)$; a set $A\in\mathcal{A}_\mu$ is conull if $\mu(X\setminus A)=0$; and $\mathbb{N}=\{0,1,2,\dots\}$. A topological group
is assumed to be a Hausdorff space, and $\mathbb{T}=\mathbb{R}/\mathbb{Z}$.

(sec-ega-definition)=
## Definition and first properties

The definition follows that of ergodic maps ({prf:ref}`def-ergodic-map`), with all elements of a semigroup in place of the iterates of one
map. These elements need not act by bijective maps, and so invariance is expressed by preimages.

:::{prf:definition} Ergodic actions
:label: def-ergodic-action

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $S$ be a semigroup that acts on $X$.

1. The semigroup $S$ acts *by measurable maps* if the map $x\mapsto sx$ is measurable for every $s\in S$. In this case the action
   *preserves* $\mu$, and $\mu$ is *invariant* under $S$, if all these maps preserve $\mu$; and the action is *nonsingular* for $\mu$ if all
   these maps are nonsingular for $\mu$ ({prf:ref}`def-measure-preserving-map`).
1. Let $S$ act by measurable maps. A set $A\in\mathcal{A}_\mu$ is *invariant* under $S$ if $s^{-1}(A)=A$ for every $s\in S$, and *almost
   invariant* if, for every $s\in S$, $s^{-1}(A)=A$ almost everywhere.
1. A nonsingular action is *quasi-ergodic* for $\mu$ if $\mu(A)=0$ or $\mu(X\setminus A)=0$ for every almost invariant set
   $A\in\mathcal{A}_\mu$.
1. The action is *ergodic* for $\mu$, and the measure $\mu$ is *ergodic* for $S$, if the action preserves $\mu$ and is quasi-ergodic for
   $\mu$.
:::

For a group the invariant measures are those of {prf:ref}`def-measure-invariant-under-action`, and the action is nonsingular if and only if
the measure is quasi-invariant in the sense of that definition. In this case a set in $\mathcal{A}_\mu$ is almost invariant if and only if
its almost stabiliser is the whole group ({prf:ref}`def-almost-stabiliser`). As for single maps, the word ergodic is reserved here for
actions that preserve the measure; quasi-ergodic actions are often called ergodic as well. On [](#sec-minimal) the word invariant has
another meaning: a set $A$ is called invariant there if $sA\subseteq A$ for every $s$ in the acting monoid. For groups the two meanings
agree.

For an almost invariant set $A$ the null set $s^{-1}(A)\mathbin{\triangle}A$ depends on $s$, and if $S$ is not countable, the union of these
null sets need not be negligible. The definition uses almost invariant sets, because the invariant sets alone can be too few
({prf:ref}`ex-almost-invariant-sets-without-invariant-versions`).

:::{prf:proposition} Criteria for ergodicity
:label: prop-criteria-for-ergodic-actions

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $S$ be a semigroup that acts on $X$ by measurable maps. Let $E\subseteq S$ be a set
that generates $S$ as a semigroup or, if $S$ is a group, as a group.

1. If the map $x\mapsto sx$ preserves $\mu$ for every $s\in E$, then the action of $S$ preserves $\mu$.
1. Let the action be nonsingular for $\mu$, and let $A\in\mathcal{A}_\mu$. If $s^{-1}(A)=A$ almost everywhere for every $s\in E$, then $A$
   is almost invariant under $S$.
1. Let the action be nonsingular for $\mu$. It is quasi-ergodic if and only if $\mu(A)=0$ or $\mu(X\setminus A)=0$ for every almost
   invariant set $A\in\mathcal{A}$.
:::

:::{prf:proof}
(1) The elements $s\in S$ for which $x\mapsto sx$ preserves $\mu$ form a subsemigroup by
{prf:ref}`prop-rules-for-measure-preserving-maps`(1), and if $S$ is a group, they form a subgroup by item (4) of the same proposition.

(2) Let $S'$ be the set of the elements $s\in S$ with $s^{-1}(A)=A$ almost everywhere. We use that preimages under nonsingular maps respect
equality almost everywhere ({prf:ref}`prop-nonsingular-maps`(2)). If $s,t\in S'$, then $(st)^{-1}(A)=t^{-1}(s^{-1}(A))=t^{-1}(A)=A$ almost
everywhere. Let $S$ be a group, let $s\in S'$, and let $r$ be the inverse of $s$. The set $r^{-1}(s^{-1}(A))$ consists of the points $x$
with $srx\in A$, and so it is $A$. Since $s^{-1}(A)=A$ almost everywhere, we obtain $A=r^{-1}(A)$ almost everywhere, that is, $r\in S'$. So
$S'$ is a subsemigroup, or a subgroup, that contains $E$, and $S'=S$.

(3) The condition is necessary. Conversely let $A\in\mathcal{A}_\mu$ be almost invariant. There is $A'\in\mathcal{A}$ that is equal to $A$
almost everywhere ({prf:ref}`prop-negligible-sets`(5)). For $s\in S$ we have $s^{-1}(A')=s^{-1}(A)=A=A'$ almost everywhere. So $A'$ is
almost invariant, and if $A'$ is null or conull, then so is $A$.
:::

By (3) and {prf:ref}`prop-almost-stabiliser` an invariant measure of a group $G$ is ergodic if and only if every set in $\mathcal{A}$ whose
almost stabiliser is $G$ is null or conull.

A semigroup without an identity element can be replaced by a monoid.

:::{prf:proposition} Adjoining an identity element
:label: prop-adjoining-an-identity-to-an-action

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ by measurable maps. Let $S^1=S\cup\{1\}$ be the monoid that arises from $S$
by adjoining an identity element, and let $1$ act on $X$ as the identity map. The action of $S^1$ preserves $\mu$ if and only if the action
of $S$ does, and it is ergodic for $\mu$ if and only if the action of $S$ is.
:::

:::{prf:proof}
The identity map preserves $\mu$ ({prf:ref}`prop-rules-for-measure-preserving-maps`(1)), and the preimage of a set under it is the set
itself. So the element $1$ adds no condition to the ones in {prf:ref}`def-ergodic-action`.
:::

By the same argument the action of $S^1$ is quasi-ergodic if and only if the action of $S$ is.

:::{prf:theorem} Ergodic maps as actions of the natural numbers
:label: thm-ergodic-maps-as-actions

Let $(X,\mathcal{A},\mu)$ be a measure space, let $T\colon X\to X$ be a measurable map, and let the additive monoid $\mathbb{N}$ act on $X$
by $(n,x)\mapsto T^n(x)$. This action is ergodic for $\mu$ if and only if $T$ is ergodic for $\mu$.
:::

:::{prf:proof}
The set $\{0,1\}$ generates the semigroup $\mathbb{N}$, and $0$ acts as the identity map. By {prf:ref}`prop-criteria-for-ergodic-actions`(1)
the action preserves $\mu$ if and only if $T$ does. In this case, by item (2) of the same proposition, a set $A\in\mathcal{A}_\mu$ is almost
invariant under $\mathbb{N}$ if and only if $T^{-1}(A)=A$ almost everywhere.
:::

In the same way, if $T$ is bijective and $T^{-1}$ is measurable, then $T$ is ergodic if and only if the action of the group $\mathbb{Z}$ by
the powers of $T$ is ergodic.

:::{prf:theorem} Actions with an ergodic element
:label: thm-one-ergodic-element

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ by maps that preserve $\mu$. If there is $s\in S$ such that the map
$x\mapsto sx$ is ergodic for $\mu$, then the action of $S$ is ergodic for $\mu$.
:::

:::{prf:proof}
A set in $\mathcal{A}_\mu$ that is almost invariant under $S$ is almost invariant under the map $x\mapsto sx$, and so it is null or conull.
:::

For instance, a flow $(\varphi_t)_{t\in\mathbb{R}}$ that preserves $\mu$ is ergodic if one of the maps $\varphi_t$ is ergodic. The converse
of the theorem fails: some groups act ergodically without any ergodic element. An ergodic flow can have maps $\varphi_t$ with $t\neq0$ that
are not ergodic. Both are shown in {prf:ref}`ex-translations-by-dense-subgroups`.

:::{prf:example} Trivial actions, point masses, and finite sets
:label: ex-ergodic-actions

Let a semigroup $S$ act on a measurable space $(X,\mathcal{A})$ by measurable maps.

1. Let every element of $S$ act as the identity map, and let $\mu$ be a measure on $\mathcal{A}$. The action is ergodic for $\mu$ if and
   only if every set in $\mathcal{A}$ is null or conull.
1. Let $x\in X$ be a point with $sx=x$ for every $s\in S$. The point mass $\delta_x$ is ergodic for $S$.
1. Let $S=G$ be a group, let $X$ be finite and not empty, and let all subsets of $X$ be measurable. The uniform measure $\mu(A)=|A|/|X|$ is
   invariant, and it is ergodic if and only if $G$ acts transitively on $X$.
:::

:::{prf:proof}
(1) The action preserves every measure, and every set in $\mathcal{A}$ is invariant. So the claim follows from
{prf:ref}`prop-criteria-for-ergodic-actions`(3).

(2) For $s\in S$ and $A\in\mathcal{A}$ we have $sx\in A$ if and only if $x\in A$, and so $\delta_x(s^{-1}(A))=\delta_x(A)$. Every set in
$\mathcal{A}$ has the measure $0$ or $1$ for $\delta_x$.

(3) Every element of $G$ permutes the points of $X$. The only null set of $\mu$ is the empty set, and so the almost invariant sets are the
unions of orbits. They are null or conull if and only if there is only one orbit.
:::

(sec-ega-functions)=
## Invariant functions and invariant measures

Ergodicity can be expressed by functions as well as by sets: an ergodic action has no invariant functions except the constant ones, up to
null sets.

:::{prf:theorem} Invariant functions of ergodic actions
:label: thm-invariant-functions-of-ergodic-actions

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ such that the action is ergodic for $\mu$. Let $Z$ be a nonempty countably
separated measurable space, and let $g\colon X\to Z$ be a map that is measurable for $\mathcal{A}_\mu$. If, for every $s\in S$, $g(sx)=g(x)$
for almost every $x\in X$, then $g$ is equal almost everywhere to a constant map.
:::

:::{prf:proof}
If $\mu(X)=0$, then $g$ is equal almost everywhere to every constant map. So let $\mu(X)>0$, and let $B_1,B_2,\dots$ be measurable subsets
of $Z$ that separate the points of $Z$. The set $A_k=g^{-1}(B_k)$ is in $\mathcal{A}_\mu$. For $s\in S$ the set $s^{-1}(A_k)$ consists of
the points $x$ with $g(sx)\in B_k$, and so it is equal to $A_k$ almost everywhere. Hence $A_k$ is null or conull. Let $C_k=B_k$ if $A_k$ is
conull, and $C_k=Z\setminus B_k$ otherwise. For almost every $x$ we have $g(x)\in C_k$ for every $k$ ({prf:ref}`prop-negligible-sets`(1)).
The set $\bigcap_kC_k$ has at most one point, because no set $B_k$ separates two of its points, and it is not empty, because $\mu(X)>0$. So
$g$ is equal almost everywhere to its only point.
:::

The proof does not use that the action preserves $\mu$, and the theorem holds for quasi-ergodic actions as well. Conversely, a nonsingular
action of $S$ is quasi-ergodic if every bounded measurable function $g\colon X\to\mathbb{R}$ with $g(sx)=g(x)$ for every $s\in S$ and almost
every $x$ is constant almost everywhere: for an almost invariant set $A\in\mathcal{A}$ take $g=1_A$ and
{prf:ref}`prop-criteria-for-ergodic-actions`(3). The theorem applies to functions with values in $[-\infty,\infty]$, in a separable metric
space, or in a standard Borel space ({prf:ref}`prop-countably-generated` and {prf:ref}`prop-countably-generated-cantor`).

The density of a finite invariant measure with respect to a $\sigma$-finite invariant one is an invariant function, up to null sets. So the
last theorem determines the finite invariant measures that are absolutely continuous with respect to a finite ergodic one.

:::{prf:theorem} Invariant measures and an ergodic measure
:label: thm-absolutely-continuous-invariant-measures-of-actions

Let a semigroup $S$ act on a measurable space $X$ by measurable maps, let $\mu$ be a finite measure on $X$ that is ergodic for $S$, and let
$\nu$ be a finite measure on $X$ that is invariant under $S$ and satisfies $\nu\ll\mu$. Then $\nu=c\mu$ for some $c\in[0,\infty)$. If
moreover $\nu(X)=\mu(X)$, then $\nu=\mu$.
:::

:::{prf:proof}
By the Radon–Nikodym theorem ({prf:ref}`thm-radon-nikodym`) there is a measurable function $f\colon X\to[0,\infty]$ with $\nu=f\mu$. Let
$s\in S$. The map $x\mapsto sx$ preserves $\mu$ and $\nu$, and so $f(sx)=f(x)$ for almost every $x$, by
{prf:ref}`thm-density-of-an-invariant-measure`(1). The space $[0,\infty]$ is countably separated by the sets $(r,\infty]$ with rational
$r\geq0$. By {prf:ref}`thm-invariant-functions-of-ergodic-actions` there is $c\in[0,\infty]$ with $f=c$ almost everywhere. If $\mu(X)>0$,
then $\nu=c\mu$ with $c\,\mu(X)=\nu(X)<\infty$. So $c<\infty$, and $c=1$ if $\nu(X)=\mu(X)$. If $\mu(X)=0$, then $\nu=0=\mu$.
:::

If $\nu$ is an infinite measure, the same proof, with item (2) of {prf:ref}`thm-density-of-an-invariant-measure` in place of (1), gives
$\nu=c\mu$ with $c=\infty$. If both measures are infinite, the conclusion can fail, even for a single map and $\sigma$-finite measures
({prf:ref}`ex-densities-of-infinite-invariant-measures`).

:::{prf:corollary} Ergodic measures of an action are mutually singular
:label: cor-ergodic-measures-of-actions-are-singular

Let a semigroup $S$ act on a measurable space $X$ by measurable maps, and let $\mu$ and $\nu$ be finite measures on $X$ that are ergodic for
$S$. Then $\mu\perp\nu$, or $\nu=c\mu$ for some $c\in(0,\infty)$. In particular two different ergodic probability measures of $S$ are
mutually singular.
:::

:::{prf:proof}
Let $\nu=\nu_a+\nu_s$ be the Lebesgue decomposition of $\nu$ with respect to $\mu$ ({prf:ref}`thm-lebesgue-decomposition`). If $\nu_a=0$,
then $\nu\perp\mu$. Let $\nu_a\neq0$. For every $s\in S$ the map $x\mapsto sx$ preserves $\nu_a$ by
{prf:ref}`prop-lebesgue-decomposition-of-invariant-measures`. So $\nu_a$ is invariant under $S$. We have $\nu_a\ll\mu$, and $\nu_a\ll\nu$
because $\nu_a(A)\leq\nu(A)$ for every measurable set $A$ ({prf:ref}`prop-absolute-continuity`(2)). By
{prf:ref}`thm-absolutely-continuous-invariant-measures-of-actions` there are $a,b\in[0,\infty)$ with $\nu_a=a\mu$ and $\nu_a=b\nu$. Since
$\nu_a\neq0$, both numbers are positive, and $\nu=\frac ab\mu$. If $\mu(X)=\nu(X)=1$, then $\frac ab=1$.
:::

The ergodic measures can also be found from the set of all invariant measures alone.

:::{prf:theorem} Ergodic measures of an action are the extreme points
:label: thm-ergodic-measures-of-actions-are-extreme-points

Let a semigroup $S$ act on a measurable space $X$ by measurable maps, and let $\mu$ be a finite measure on $X$ that is invariant under $S$.
The measures $\nu$ on $X$ that are invariant under $S$ and satisfy $\nu(X)=\mu(X)$ form a convex subset $K$ of the vector space of the
finite signed measures on $X$, and $\mu$ is ergodic for $S$ if and only if $\mu$ is an extreme point of $K$.
:::

:::{prf:proof}
The set $K$ is convex by {prf:ref}`prop-rules-for-measure-preserving-maps`(6). Let $\mu$ be ergodic, and let $\mu=t\nu_1+(1-t)\nu_2$ with
$\nu_1,\nu_2\in K$ and $0<t<1$. A null set of $\mu$ is a null set of $\nu_1$ and of $\nu_2$. So $\nu_1=\mu$ and $\nu_2=\mu$ by
{prf:ref}`thm-absolutely-continuous-invariant-measures-of-actions`, and $\mu$ is an extreme point.

Let $\mu$ not be ergodic. By {prf:ref}`prop-criteria-for-ergodic-actions`(3) there is an almost invariant measurable set $A$ with $\mu(A)>0$
and $\mu(X\setminus A)>0$. For $s\in S$ and a measurable set $B\subseteq X$ we have

$$
\mu(A\cap s^{-1}(B))=\mu(s^{-1}(A)\cap s^{-1}(B))=\mu(s^{-1}(A\cap B))=\mu(A\cap B) .
$$

So the measure $\nu_1$ with $\nu_1(B)=\frac{\mu(X)}{\mu(A)}\,\mu(A\cap B)$ belongs to $K$. The set $X\setminus A$ is almost invariant as
well, and so the measure $\nu_2$ with $\nu_2(B)=\frac{\mu(X)}{\mu(X\setminus A)}\,\mu(B\setminus A)$ belongs to $K$. We have
$\mu=\frac{\mu(A)}{\mu(X)}\nu_1+\frac{\mu(X\setminus A)}{\mu(X)}\nu_2$, and $\nu_1\neq\nu_2$, because $\nu_1(X\setminus A)=0$ and
$\nu_2(X\setminus A)=\mu(X)>0$. So $\mu$ is not an extreme point.
:::

In particular an invariant probability measure is ergodic if and only if it is an extreme point of the set of all invariant probability
measures. For a single map this is {prf:ref}`thm-ergodic-measures-are-extreme-points`.

(sec-ega-almost-invariant)=
## Invariant versions of almost invariant functions

An almost invariant set can be replaced by an invariant one if the acting semigroup is a countable group, or if Fubini's theorem can be
applied to it. The same holds for functions. The condition on the countable semigroup in the first theorem says that any two elements have a
common left multiple.

:::{prf:theorem} Almost invariant functions of countable semigroups
:label: thm-almost-invariant-functions-of-countable-semigroups

Let $S$ be a countable semigroup such that $Ss\cap St\neq\emptyset$ for all $s,t\in S$, for example a countable group or a countable
commutative semigroup. Let $S$ act on a measure space $(X,\mathcal{A},\mu)$ by measurable maps, let $Z$ be a countably separated measurable
space, and let $f\colon X\to Z$ be a measurable map such that, for every $s\in S$, $f(sx)=f(x)$ for almost every $x\in X$. Then there is a
measurable map $g\colon X\to Z$ with $g(sx)=g(x)$ for all $s\in S$ and $x\in X$ that is equal to $f$ almost everywhere.
:::

:::{prf:proof}
We may assume that $X$ is not empty. We may also adjoin an identity element to $S$, which acts as the identity map: the hypothesis on $f$ is
clear for it, and the hypothesis on the multiples remains true, because $1\cdot s=s\cdot1$ belongs to $S^1s\cap S^1\cdot1$. So let $S$ be a
monoid. Let

$$
X_0=\{x\in X:f(sx)=f(x)\text{ for every }s\in S\} .
$$

This set is measurable by {prf:ref}`thm-measurable-diagonal`, and it is conull, because $S$ is countable. If $x\in X_0$ and $s\in S$, then
$f(tsx)=f(x)=f(sx)$ for every $t\in S$, and so $sx\in X_0$. Let $Y=\bigcup_{s\in S}s^{-1}(X_0)$ be the set of the points that some element
of $S$ moves to $X_0$. It is measurable and contains $X_0$.

Let $x\in Y$, and let $s,t\in S$ with $sx\in X_0$ and $tx\in X_0$. There are $p,q\in S$ with $ps=qt$, and so $f(sx)=f(psx)=f(qtx)=f(tx)$.
Hence we can define $g(x)=f(sx)$ for any $s\in S$ with $sx\in X_0$. For $x\in X\setminus Y$ let $g(x)=z_0$, where $z_0$ is a point of $Z$.
On the measurable set $s^{-1}(X_0)$ the map $g$ is equal to the measurable map $x\mapsto f(sx)$. So $g$ is measurable by
{prf:ref}`prop-measurable-in-pieces`(1). For $s=1$ we see that $g=f$ on $X_0$, and so $g=f$ almost everywhere.

Let $x\in X$ and $s\in S$. If $x\in Y$, let $t\in S$ with $tx\in X_0$, and let $p,q\in S$ with $pt=qs$. Then $q(sx)=p(tx)\in X_0$. So
$sx\in Y$, and $g(sx)=f(qsx)=f(ptx)=f(tx)=g(x)$. If $sx\in Y$, then $t(sx)\in X_0$ for some $t\in S$, and so $x\in Y$. Hence, if
$x\notin Y$, then $sx\notin Y$, and $g(sx)=z_0=g(x)$.
:::

For the action of $\mathbb{N}$ by the iterates of a single map, compare {prf:ref}`thm-almost-invariant-functions`(2). The second theorem
concerns groups that need not be countable. It applies to every locally compact group with a countable base, with a Haar measure.

:::{prf:theorem} Almost invariant functions of measurable groups
:label: thm-almost-invariant-functions-of-measurable-groups

Let $(G,\mathcal{G})$ be a measurable group on which there is an s-finite left invariant measure $\lambda\neq0$. Let $G$ act on a measurable
space $(X,\mathcal{A})$ such that the map $G\times X\to X$, $(g,x)\mapsto gx$, is measurable, and let $\mu$ be an s-finite measure on
$\mathcal{A}$. Let $Z$ be a countably separated measurable space, and let $f\colon X\to Z$ be a measurable map such that, for every
$g\in G$, $f(gx)=f(x)$ for almost every $x\in X$. Then there is a measurable map $h\colon X\to Z$ with $h(gx)=h(x)$ for all $g\in G$ and
$x\in X$ that is equal to $f$ almost everywhere.
:::

:::{prf:proof}
We may assume that $X$ is not empty. There is an injective measurable map from $Z$ to $2^{\mathbb{N}}$
({prf:ref}`prop-countably-generated`(2)), and the map $(z_n)\mapsto\sum_n2z_n3^{-n-1}$ from $2^{\mathbb{N}}$ to $[0,1]$ is continuous and
injective. So there is an injective measurable map $j\colon Z\to[0,1]$. Let $F=j\circ f$. By {prf:ref}`prop-s-finite-measures`(3) there is a
finite measure $\nu$ on $\mathcal{G}$ with the same null sets as $\lambda$. It is not zero, and we may assume that $\nu(G)=1$.

The function $(g,x)\mapsto F(gx)$ on $G\times X$ is measurable, and so the set $\{(g,x):F(gx)\neq F(x)\}$ is measurable
({prf:ref}`thm-measurable-diagonal`). For every $g\in G$ its section at $g$ is a null set of $\mu$. By
{prf:ref}`prop-null-sets-in-products`(1), for almost every $x\in X$ we have $F(gx)=F(x)$ for $\lambda$-almost every $g\in G$. Let

$$
\begin{aligned}
m(x)&=\int F(gx)\,d\nu(g),\\
v(x)&=\int\big(F(gx)-m(x)\big)^2\,d\nu(g)=\int F(gx)^2\,d\nu(g)-m(x)^2 .
\end{aligned}
$$

These functions are measurable ({prf:ref}`lem-measures-of-sections`). Let $X_0=\{x\in X:v(x)=0\}$. A point $x$ belongs to $X_0$ if and only
if the function $g\mapsto F(gx)$ is equal $\lambda$-almost everywhere to a constant. Hence $X_0$ is conull. Let $x\in X_0$. Since $j$ is
injective and $\lambda\neq0$, there is exactly one point $h(x)\in Z$ with $f(gx)=h(x)$ for $\lambda$-almost every $g$. We have $h(x)=f(x)$
for almost every $x$. For a measurable set $B\subseteq Z$ the points $x\in X_0$ with $h(x)\in B$ are the points $x\in X_0$ with
$\nu(\{g\in G:f(gx)\in B\})=1$. So $h$ is measurable on $X_0$ by {prf:ref}`lem-measures-of-sections`.

Let $x\in X_0$ and $k\in G$. The set $N=\{g\in G:f(gx)\neq h(x)\}$ is a null set of $\lambda$. The set of the elements $g$ with
$f(gkx)\neq h(x)$ is $Nk^{-1}$, and it is a null set as well by {prf:ref}`prop-null-sets-of-invariant-measures`(1). So $kx\in X_0$ and
$h(kx)=h(x)$. The same holds for $k^{-1}$, and so $x\in X_0$ if and only if $kx\in X_0$. On $X\setminus X_0$ let $h$ be a constant map with
a value in $Z$. The map $h$ is measurable ({prf:ref}`prop-measurable-in-pieces`(1)), and it has the required properties.
:::

:::{prf:corollary} Ergodicity and invariant sets
:label: cor-ergodicity-and-invariant-sets-for-actions

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ by measurable maps. Suppose that one of the following holds:

- (a) $S$ is countable, and $Ss\cap St\neq\emptyset$ for all $s,t\in S$;
- (b) $S$ is a measurable group on which there is an s-finite left invariant measure different from $0$, the map $S\times X\to X$,
  $(s,x)\mapsto sx$, is measurable, and $\mu$ is s-finite.

Then every almost invariant set $A\in\mathcal{A}$ is equal almost everywhere to an invariant set in $\mathcal{A}$. So if the action is
nonsingular for $\mu$, then it is quasi-ergodic if and only if $\mu(B)=0$ or $\mu(X\setminus B)=0$ for every invariant set
$B\in\mathcal{A}$.
:::

:::{prf:proof}
Let $A\in\mathcal{A}$ be almost invariant. We apply {prf:ref}`thm-almost-invariant-functions-of-countable-semigroups`, or
{prf:ref}`thm-almost-invariant-functions-of-measurable-groups`, to the map $f=1_A$ from $X$ to $Z=\{0,1\}$. If $g$ is the invariant map that
is equal to $f$ almost everywhere, then $B=g^{-1}(\{1\})$ is an invariant set in $\mathcal{A}$ that is equal to $A$ almost everywhere. If
one of the two sets is null or conull, then so is the other, and the second statement follows from
{prf:ref}`prop-criteria-for-ergodic-actions`(3).
:::

For a countable group and a quasi-invariant measure the first claim is {prf:ref}`prop-almost-stabiliser`(3). So a nonsingular action of a
countable group on a standard Borel space with a probability measure $\mu$ is quasi-ergodic if and only if $\mu$ is ergodic for the orbit
equivalence relation of the action ({prf:ref}`def-ergodic`), and an action of a countable group that preserves an atomless probability
measure on a standard Borel space is ergodic if and only if it is ergodic in the sense of {prf:ref}`def-pmp-actions`. Both definitions use
invariant sets. The next example shows that the condition on the multiples in (a) cannot be omitted, and that the corollary fails for some
groups that are not countable.

:::{prf:example} Almost invariant sets without an invariant version
:label: ex-almost-invariant-sets-without-invariant-versions

1. Let $S=\{a,b\}$ be the semigroup with the multiplication $st=t$ for all $s,t\in S$. It acts on the set $X=\{x,y,z\}$, all of whose
   subsets are measurable, by $ax=y$, $bx=z$, $ay=by=y$, and $az=bz=z$. The measure $\mu=\frac12(\delta_y+\delta_z)$ is invariant under $S$,
   and the set $\{y\}$ is almost invariant and has the measure $\frac12$. But the only invariant sets are $\emptyset$ and $X$.
1. Let $G$ be the group of all bijections $g$ of the interval $[0,1]$ such that $gx\neq x$ for only finitely many $x\in[0,1]$. It acts on
   $[0,1]$ and preserves Lebesgue measure $\mu$. Every Borel subset of $[0,1]$ is almost invariant under $G$, but the only invariant sets
   are $\emptyset$ and $[0,1]$. Moreover, with a suitable $\sigma$-algebra $G$ is a standard Borel group, and the map
   $G\times[0,1]\to[0,1]$, $(g,x)\mapsto gx$, is Borel.

In both cases the action is not ergodic, although every invariant set is null or conull.
:::

:::{prf:proof}
(1) For $s,t\in S$ and $w\in X$ we have $s(tw)=tw$, since $tw\in\{y,z\}$, and $(st)w=tw$. So $S$ acts on $X$. We have
$a^{-1}(\{y\})=\{x,y\}$, $b^{-1}(\{y\})=\{y\}$, $a^{-1}(\{z\})=\{z\}$, $b^{-1}(\{z\})=\{x,z\}$, and $a^{-1}(\{x\})=b^{-1}(\{x\})=\emptyset$.
Since $\mu(\{x\})=0$, the measure is invariant, and $\{y\}$ is almost invariant. If $B\subseteq X$ is invariant, then $x\in B$ if and only
if $ax=y\in B$, and if and only if $bx=z\in B$. So $B$ contains all points of $X$ or none.

(2) Let $g\in G$, and let $A\subseteq[0,1]$ be a Borel set. The map $g$ is measurable by {prf:ref}`prop-measurable-in-pieces`(3). The set
$g^{-1}(A)\mathbin{\triangle}A$ consists of points that are moved by $g$, and so it is finite and a null set. Hence $\mu(g^{-1}(A))=\mu(A)$,
and $A$ is almost invariant. For $x\neq y$ in $[0,1]$ the map that exchanges $x$ and $y$ and fixes all other points is in $G$. So $G$ acts
transitively, and an invariant set that is not empty is $[0,1]$. The set $[0,\frac12]$ is almost invariant, but neither null nor conull.

For $n\geq0$ let $\Delta_n$ be the set of the points $x\in[0,1]^n$ with $x_1<\dots<x_n$, and let $F_n$ be the finite set of the permutations
of $\{1,\dots,n\}$ without fixed points. A pair $(x,\varrho)\in\Delta_n\times F_n$ gives the element $g\in G$ with $gx_i=x_{\varrho(i)}$ for
$i\leq n$ that fixes all other points, and every element of $G$ comes from exactly one such pair with exactly one $n$. So $G$ is identified
with the disjoint union of the spaces $\Delta_n\times F_n$, which are standard Borel spaces ({prf:ref}`cor-borel-subspace-standard`), and
with this $\sigma$-algebra $G$ is a standard Borel space. If $g$ is given by $(x,\varrho)$, then $gt=x_{\varrho(i)}$ for $t=x_i$, and $gt=t$
if $t$ is not a coordinate of $x$. The inverse of $g$ is given by $(x,\varrho^{-1})$. Let $h$ be given by $(y,\tau)\in\Delta_m\times F_m$.
There are finitely many possibilities for the order relations between the coordinates of $x$ and those of $y$, and each of them holds on a
Borel set of pairs $(x,y)$. On this set, for fixed $\varrho$ and $\tau$, the points that are moved by $gh$ are given by certain coordinates
of $x$ and $y$, which do not depend on $(x,y)$, and the permutation that belongs to $gh$ does not depend on $(x,y)$ either. So on each of
countably many Borel sets that cover the spaces in question the action, the inversion, and the multiplication are Borel maps, and hence they
are Borel ({prf:ref}`prop-measurable-in-pieces`(1)).
:::

In (1) we have $Sa=\{a\}$ and $Sb=\{b\}$, and these sets are disjoint. By (b) there is no s-finite left invariant measure different from $0$
on the standard Borel group $G$ in (2). So this condition on the group cannot be omitted in the corollary and in
{prf:ref}`thm-almost-invariant-functions-of-measurable-groups`.

(sec-ega-images)=
## Images of ergodic measures

Ergodicity passes to images under maps that commute with the actions, even if they do so only up to null sets. For an embedding the converse
holds, so that an invariant measure can be studied on whichever of the two spaces is more convenient.

:::{prf:proposition} Images of ergodic measures of actions
:label: prop-factors-of-ergodic-actions

Let a semigroup $S$ act on two measurable spaces $(X,\mathcal{A})$ and $(Y,\mathcal{B})$ by measurable maps, let $\mu$ be a measure on
$\mathcal{A}$, and let $\varphi\colon X\to Y$ be a measurable map.

1. Suppose that, for every $s\in S$, $\varphi(sx)=s\varphi(x)$ for almost every $x\in X$. If $\mu$ is invariant under $S$, then so is
   $\varphi_{*}\mu$. If $\mu$ is ergodic for $S$, then so is $\varphi_{*}\mu$.
1. Suppose that $\varphi(sx)=s\varphi(x)$ for all $s\in S$ and $x\in X$, that $\varphi$ is injective, and that $\varphi(A)\in\mathcal{B}$
   for every $A\in\mathcal{A}$. Then $\varphi_{*}\mu$ is invariant under $S$ if and only if $\mu$ is, and $\varphi_{*}\mu$ is ergodic for
   $S$ if and only if $\mu$ is.
:::

:::{prf:proof}
(1) The first statement is {prf:ref}`prop-images-of-invariant-measures` for the maps $x\mapsto sx$ and $y\mapsto sy$. Let $\mu$ be ergodic,
and let $B\in\mathcal{B}$ be a set that is almost invariant for $\varphi_{*}\mu$. For $s\in S$ the set $s^{-1}(\varphi^{-1}(B))$ consists of
the points $x$ with $\varphi(sx)\in B$, and so it is equal almost everywhere to $\varphi^{-1}(s^{-1}(B))$. This set is equal almost
everywhere to $\varphi^{-1}(B)$ by {prf:ref}`prop-measures-of-preimages`(3). So $\varphi^{-1}(B)$ is almost invariant, and $\varphi^{-1}(B)$
or $\varphi^{-1}(Y\setminus B)$ is a null set of $\mu$. Hence $B$ or $Y\setminus B$ is a null set of $\varphi_{*}\mu$, and the claim follows
from {prf:ref}`prop-criteria-for-ergodic-actions`(3).

(2) By (1) the conditions on $\mu$ are sufficient. Let $A\in\mathcal{A}$ and $s\in S$. Since $\varphi$ is injective,
$A=\varphi^{-1}(\varphi(A))$, and $s^{-1}(A)=\varphi^{-1}(s^{-1}(\varphi(A)))$, because $sx\in A$ if and only if
$s\varphi(x)=\varphi(sx)\in\varphi(A)$. If $\varphi_{*}\mu$ is invariant, then
$\mu(s^{-1}(A))=\varphi_{*}\mu(s^{-1}(\varphi(A)))=\varphi_{*}\mu(\varphi(A))=\mu(A)$, and so $\mu$ is invariant.

Let $\varphi_{*}\mu$ be ergodic, and let $A\in\mathcal{A}$ be almost invariant. The preimage under $\varphi$ of the set
$s^{-1}(\varphi(A))\mathbin{\triangle}\varphi(A)$ is $s^{-1}(A)\mathbin{\triangle}A$, a null set of $\mu$. So $\varphi(A)$ is almost
invariant for $\varphi_{*}\mu$. Hence $\mu(A)=\varphi_{*}\mu(\varphi(A))=0$ or $\mu(X\setminus A)=\varphi_{*}\mu(Y\setminus\varphi(A))=0$,
and $\mu$ is ergodic by {prf:ref}`prop-criteria-for-ergodic-actions`(3).
:::

In (2) it is enough that, for every $s\in S$, $\varphi(sx)=s\varphi(x)$ for almost every $x\in X$. The equation for $s^{-1}(A)$ in the proof
then holds almost everywhere. The maps in (1) are the factor maps of actions ({prf:ref}`def-factor-map-of-actions`).

By the Lusin–Souslin theorem ({prf:ref}`thm-lusin-souslin`), an injective measurable map between standard Borel spaces takes measurable sets
to measurable sets, as (2) requires.

(sec-ega-transitive)=
## Transitive actions

An action with a single orbit has no invariant sets except the empty set and the whole space. If the group is not countable, this does not
exclude almost invariant sets that are neither null nor conull, by {prf:ref}`ex-almost-invariant-sets-without-invariant-versions`(2). It
does so for a nonsingular measurable action of a measurable group that has an s-finite left invariant measure different from $0$, if the
measure on the space is s-finite. The example shows that the condition on the group is needed.

:::{prf:theorem} Transitive actions are ergodic
:label: thm-transitive-actions-are-ergodic

Let $(G,\mathcal{G})$ be a measurable group on which there is an s-finite left invariant measure $\lambda\neq0$. Let $G$ act on a measurable
space $(X,\mathcal{A})$ such that the map $G\times X\to X$, $(g,x)\mapsto gx$, is measurable, and let $\mu$ be an s-finite measure on
$\mathcal{A}$ for which the action is nonsingular. If the complement of some orbit is negligible for $\mu$, then the action is quasi-ergodic
for $\mu$. In particular, a transitive action of this kind that preserves $\mu$ is ergodic for $\mu$.
:::

:::{prf:proof}
Let $A\in\mathcal{A}$ be almost invariant, and suppose that $\mu(A)>0$ and $\mu(X\setminus A)>0$. The set of the pairs $(g,x)\in G\times X$
such that exactly one of the points $x$ and $gx$ belongs to $A$ is measurable, and its section at $g$ is the null set
$g^{-1}(A)\mathbin{\triangle}A$ of $\mu$. By {prf:ref}`prop-null-sets-in-products`(1), for almost every $x\in X$ the points $x$ and $gx$
both belong to $A$ or both to $X\setminus A$, for $\lambda$-almost every $g$. The complement of an orbit $O$ is negligible. So there are
$x\in A\cap O$ and $y\in O\setminus A$ such that the set $N=\{g\in G:gx\notin A\}$ is a null set of $\lambda$ and $gy\notin A$ for
$\lambda$-almost every $g$. Let $k\in G$ with $y=kx$. The set of the elements $g$ with $gy=gkx\notin A$ is $Nk^{-1}$, which is a null set of
$\lambda$ by {prf:ref}`prop-null-sets-of-invariant-measures`(1). So the set of the elements $g$ with $gy\in A$ and its complement are null
sets, which contradicts $\lambda\neq0$. Hence $A$ is null or conull, and the action is quasi-ergodic by
{prf:ref}`prop-criteria-for-ergodic-actions`(3).
:::

For example, let $H$ be a closed subgroup of a locally compact group $G$ with a countable base. Then $G$ acts on $G/H$ by $g(kH)=gkH$, and
this action is quasi-ergodic for every $\sigma$-finite quasi-invariant Borel measure on $G/H$.

:::{prf:theorem} Translations of a measurable group
:label: thm-translations-of-measurable-groups

Let $(G,\mathcal{G})$ be a measurable group, and let $\mu$ be an s-finite measure on $\mathcal{G}$.

1. If $\mu$ is left invariant, then the action of $G$ on itself by the left translations $(g,x)\mapsto gx$ is ergodic for $\mu$.
1. If $\mu$ is right invariant, then the action of $G$ on itself by the right translations $(g,x)\mapsto xg^{-1}$ is ergodic for $\mu$.
:::

:::{prf:proof}
(1) If $\mu=0$, there is nothing to prove. Otherwise the action is transitive, it preserves $\mu$, and the multiplication of $G$ is
measurable. So the claim is {prf:ref}`thm-transitive-actions-are-ergodic` with $\lambda=\mu$.

(2) The inverse measure $\check\mu(A)=\mu(A^{-1})$ is the image of $\mu$ under the measurable map $\iota(x)=x^{-1}$, and $\mu$ is the image
of $\check\mu$. So $\check\mu$ is s-finite ({prf:ref}`prop-s-finite-measures`(2)), and it is left invariant by
{prf:ref}`prop-rules-for-measurable-groups`(2), applied to $\check\mu$. By (1) the left translations are ergodic for $\check\mu$. Since
$\iota(gx)=x^{-1}g^{-1}=\iota(x)g^{-1}$, the claim follows from {prf:ref}`prop-factors-of-ergodic-actions`(1).
:::

(sec-ega-dense)=
## Continuous actions and dense sets of elements

Let a group act continuously on a space and preserve a measure on it. If the measure is locally finite and can be approximated by compact
sets, then the elements that fix a given measurable set up to null sets form a closed subgroup. So if a dense set of elements fixes the set
in this sense, then the whole group does. The elements that preserve a given finite measure form a closed set, too, and this is the first
result.

:::{prf:proposition} Elements that preserve a finite measure
:label: prop-elements-that-preserve-a-finite-measure

Let $X$ be a perfectly normal space, for example a metrizable space, and let $\mu$ be a finite Borel measure on $X$. Let $S$ be a semigroup
with a first countable topology that acts on $X$ such that the map $S\times X\to X$, $(s,x)\mapsto sx$, is continuous. The set of the
elements $s\in S$ for which the map $x\mapsto sx$ preserves $\mu$ is closed in $S$.
:::

:::{prf:proof}
Let $s$ belong to the closure of this set $D$. Since $S$ is first countable, $s$ has a fundamental system of neighbourhoods
$V_1\supseteq V_2\supseteq\cdots$ ({prf:ref}`prop-first-countable`(1)). Let $s_n\in D\cap V_n$ for $n\geq1$. Then $s_n\to s$. Let
$f\colon X\to[0,\infty)$ be a bounded continuous function. Then $f(s_nx)\to f(sx)$ for every $x\in X$. By the dominated convergence theorem
({prf:ref}`thm-dominated-convergence`) and {prf:ref}`prop-invariant-measures-and-integrals`(1),

$$
\int f(sx)\,d\mu(x)=\lim_{n\to\infty}\int f(s_nx)\,d\mu(x)=\int f\,d\mu .
$$

So $x\mapsto sx$ preserves $\mu$ by {prf:ref}`prop-invariant-measures-and-integrals`(1).
:::

If $S$ is a group, the elements that preserve $\mu$ form a subgroup ({prf:ref}`prop-criteria-for-ergodic-actions`(1)). So if $\mu$ is
preserved by an element whose powers $s^n$ with $n\in\mathbb{Z}$ are dense in $S$, then $\mu$ is invariant under $S$.

In the other statements of this subsection $X$ is a Hausdorff space, and $\mu$ is a Borel measure on $X$ that is locally finite and inner
regular. Every finite Borel measure on a Polish space has these properties ({prf:ref}`thm-tightness-polish`), and so has every
$\sigma$-finite regular Borel measure on a locally compact Hausdorff space ({prf:ref}`prop-regular-measures`(1) and
{prf:ref}`prop-locally-finite-measures`(1)).

:::{prf:lemma} Continuity of preimages in measure
:label: lem-continuity-of-preimages-in-measure

Let $X$ be a Hausdorff space, and let $\mu$ be a locally finite and inner regular Borel measure on $X$. Let $P$ be a topological space, and
let $P\times X\to X$, $(p,x)\mapsto px$, be a continuous map such that $x\mapsto px$ preserves $\mu$ for every $p\in P$. Let $B$ be in the
domain of the completion of $\mu$, let $\mu(B)<\infty$, and for $p\in P$ let $p^{-1}(B)=\{x\in X:px\in B\}$. For every $q\in P$ and
$\varepsilon>0$ there is a neighbourhood $V$ of $q$ such that $\mu\big(p^{-1}(B)\mathbin{\triangle}q^{-1}(B)\big)<\varepsilon$ for every
$p\in V$.
:::

:::{prf:proof}
Let $\delta=\frac\varepsilon4$. First we show that there is an open set $U\subseteq X$ with $\mu(U)<\infty$ and
$\mu(U\mathbin{\triangle}B)<\delta$. We may assume that $B$ is a Borel set ({prf:ref}`prop-negligible-sets`(5)). Since $\mu$ is inner
regular, there is a compact set $K\subseteq B$ with $\mu(B\setminus K)<\frac\delta2$. By {prf:ref}`prop-locally-finite-measures`(1) there is
an open set $W\supseteq K$ of finite measure, and there is a compact set $L\subseteq W\setminus K$ with
$\mu((W\setminus K)\setminus L)<\frac\delta2$. Compact sets are closed ({prf:ref}`thm-compact-sets-hausdorff`), and so $U=W\setminus L$ is
open. It contains $K$, and $\mu(U\setminus K)<\frac\delta2$. Hence
$\mu(U\mathbin{\triangle}B)\leq\mu(U\setminus K)+\mu(B\setminus K)<\delta$.

The set $q^{-1}(U)$ is open, and its measure is $\mu(U)$. There is a compact set $C\subseteq q^{-1}(U)$ with $\mu(C)>\mu(U)-\delta$. The set
of the pairs $(p,x)$ with $px\in U$ is open and contains $\{q\}\times C$. By the tube lemma ({prf:ref}`thm-tube-lemma`) there is a
neighbourhood $V$ of $q$ with $px\in U$ for all $p\in V$ and $x\in C$. Let $p\in V$. Then $C\subseteq p^{-1}(U)$, and
$\mu(p^{-1}(U))=\mu(U)$. So $\mu(p^{-1}(U)\setminus C)<\delta$ and $\mu(q^{-1}(U)\setminus C)<\delta$, and hence
$\mu\big(p^{-1}(U)\mathbin{\triangle}q^{-1}(U)\big)<2\delta$. By {prf:ref}`prop-measures-of-preimages`(1) the sets
$p^{-1}(B)\mathbin{\triangle}p^{-1}(U)$ and $q^{-1}(B)\mathbin{\triangle}q^{-1}(U)$ have the measure $\mu(B\mathbin{\triangle}U)<\delta$. So
$\mu\big(p^{-1}(B)\mathbin{\triangle}q^{-1}(B)\big)<4\delta=\varepsilon$.
:::

:::{prf:theorem} Sets that are invariant under a dense set of elements
:label: thm-sets-invariant-under-a-dense-set

Let $X$ be a Hausdorff space, and let $\mu$ be a locally finite and inner regular Borel measure on $X$. Let $S$ be a semigroup with a
topology that acts on $X$ such that the map $S\times X\to X$, $(s,x)\mapsto sx$, is continuous and the action preserves $\mu$. Let $A$ be in
the domain of the completion of $\mu$, and let $D$ be the set of the elements $s\in S$ with $s^{-1}(A)=A$ almost everywhere.

1. The set $D$ is closed in $S$.
1. If the action of $S$ is ergodic for $\mu$ and $D$ is dense in $S$, then $\mu(A)=0$ or $\mu(X\setminus A)=0$.
:::

:::{prf:proof}
(1) Let $q$ belong to the closure of $D$, and suppose that $q^{-1}(A)\setminus A$ is not negligible. This set is in the domain of the
completion of $\mu$ ({prf:ref}`prop-nonsingular-maps`(2)), and so it contains a Borel set of the same measure
({prf:ref}`prop-measure-completion`). Since $\mu$ is inner regular, it contains a compact set $K$ with $\mu(K)>0$. The set $B=\{qx:x\in K\}$
is compact ({prf:ref}`prop-compact-sets`(3)), and so it is closed ({prf:ref}`thm-compact-sets-hausdorff`), and $\mu(B)<\infty$
({prf:ref}`prop-locally-finite-measures`(1)). It is contained in $A$. Let $\varepsilon>0$. By
{prf:ref}`lem-continuity-of-preimages-in-measure` there is $s\in D$ with $\mu\big(s^{-1}(B)\mathbin{\triangle}q^{-1}(B)\big)<\varepsilon$.
We have $s^{-1}(B)\subseteq s^{-1}(A)=A$ almost everywhere, and so $\mu(q^{-1}(B)\setminus A)<\varepsilon$. But
$K\subseteq q^{-1}(B)\setminus A$, and for $\varepsilon\leq\mu(K)$ this is a contradiction. Hence $q^{-1}(A)\subseteq A$ almost everywhere.
The elements of $D$ also satisfy $s^{-1}(X\setminus A)=X\setminus A$ almost everywhere, and the same argument gives
$q^{-1}(X\setminus A)\subseteq X\setminus A$ almost everywhere. Together, $q^{-1}(A)=A$ almost everywhere, that is, $q\in D$.

(2) By (1) we have $D=S$. So $A$ is almost invariant under $S$, and it is null or conull.
:::

In particular a dense subgroup has the same almost invariant sets as the whole group.

:::{prf:theorem} Dense subgroups act ergodically
:label: thm-dense-subgroups-act-ergodically

Let $G$ be a topological group that acts continuously on a Hausdorff space $X$, and let $\mu$ be a locally finite, $\sigma$-finite, and
inner regular Borel measure on $X$. If the action of $G$ is ergodic for $\mu$, then the action of every dense subgroup of $G$ is ergodic for
$\mu$.
:::

:::{prf:proof}
Let $\Gamma$ be a dense subgroup of $G$, and let $A$ be almost invariant under $\Gamma$. The set $D$ of
{prf:ref}`thm-sets-invariant-under-a-dense-set` contains $\Gamma$, and so it is dense in $G$. By item (2) of that theorem $A$ is null or
conull.
:::

The proof does not use that $\mu$ is $\sigma$-finite, and this condition can be omitted. With the same proof the theorem holds for a
semigroup with a topology that acts continuously and ergodically on $X$, and for each of its dense subsemigroups. The next theorem is a
variant in which the smaller monoid need not be contained in the larger one.

:::{prf:theorem} Ergodicity through a minimal action
:label: thm-ergodicity-through-a-minimal-action

Let $N$ be a monoid with a topology that acts on a Hausdorff space $X$ such that the map $N\times X\to X$ is continuous, and let $\mu$ be a
finite inner regular Borel measure on $X$ for which this action is ergodic. Let $M$ be a monoid that acts on $N$ and on $X$ such that
$(mn)x=m(nx)$ for all $m\in M$, $n\in N$, and $x\in X$, and suppose that the action of $M$ on $N$ is minimal. Then the action of $M$ on $X$
is ergodic for $\mu$.
:::

:::{prf:proof}
Let $e$ be the identity element of $N$. For $m\in M$ and $x\in X$ we have $mx=m(ex)=(me)x$. So $m$ acts on $X$ as the element $me$ of $N$,
and the action of $M$ on $X$ preserves $\mu$. Let $A$ be almost invariant under $M$. The set $D$ of
{prf:ref}`thm-sets-invariant-under-a-dense-set` for the action of $N$ contains the orbit $\{me:m\in M\}$ of $e$, which is dense in $N$. So
$A$ is null or conull.
:::

For example, let $G$ be a topological group that acts continuously on $X$ such that the action is ergodic for $\mu$, and let
$\pi\colon M\to G$ be a homomorphism of monoids with a dense image. The monoid $M$ acts on $G$ by $(m,g)\mapsto\pi(m)g$, and this action is
minimal, because the maps $h\mapsto hg$ are homeomorphisms of $G$. So the action $(m,x)\mapsto\pi(m)x$ of $M$ on $X$ is ergodic for $\mu$.

If the powers of a single element are dense, then this element alone acts ergodically.

:::{prf:theorem} Elements with dense powers
:label: thm-elements-with-dense-powers

Let $\mu$ be a finite inner regular Borel measure on a Hausdorff space $X$.

1. Let $M$ be a monoid with a topology that acts on $X$ such that the map $M\times X\to X$ is continuous and the action is ergodic for
   $\mu$. If $g\in M$ is an element such that $\{g^n:n\in\mathbb{N}\}$ is dense in $M$, then the map $x\mapsto gx$ is ergodic for $\mu$.
1. Let $G$ be a topological group that acts continuously on $X$ such that the action is ergodic for $\mu$. If $g\in G$ is an element such
   that $\{g^n:n\in\mathbb{Z}\}$ is dense in $G$, then the map $x\mapsto gx$ is ergodic for $\mu$.
:::

:::{prf:proof}
In both cases the map $x\mapsto gx$ preserves $\mu$. Let $A\subseteq X$ be a Borel set with $g^{-1}(A)=A$, that is, $gx\in A$ if and only if
$x\in A$. Then $g^nx\in A$ if and only if $x\in A$, for every $n\in\mathbb{N}$ in (1) and for every $n\in\mathbb{Z}$ in (2). So the set $D$
of {prf:ref}`thm-sets-invariant-under-a-dense-set` contains the powers of $g$, and it is dense. Hence $A$ is null or conull, and the map is
ergodic by {prf:ref}`thm-ergodicity-and-invariant-sets`(1).
:::

The last two theorems hold with the same proofs for measures $\mu$ that are not finite, but only locally finite.

(sec-ega-translations)=
## Translations of topological groups

A topological group acts on itself by left translations, and so do its subgroups. A countable subgroup of a locally compact group acts
ergodically for a left Haar measure if and only if it is dense. That the subgroup has to be dense is true more generally.

:::{prf:proposition} Subgroups that act ergodically by translations are dense
:label: prop-density-of-ergodic-subgroups

Let $G$ be a topological group, let $\mu$ be a strictly positive Borel measure on $G$, and let $\Gamma$ be a subgroup of $G$. If the action
of $\Gamma$ on $G$ by the left translations $(\gamma,x)\mapsto\gamma x$ is quasi-ergodic for $\mu$, then $\Gamma$ is dense in $G$.
:::

:::{prf:proof}
Suppose that $\Gamma$ is not dense, and let $a$ be a point outside the closure of $\Gamma$. The map $(v,w)\mapsto avw^{-1}$ from $G\times G$
to $G$ is continuous and maps $(e,e)$ to $a$. So there is an open neighbourhood $V$ of $e$ such that $avw^{-1}\notin\Gamma$ for all
$v,w\in V$. The sets $U=\bigcup_{\gamma\in\Gamma}\gamma V$ and $aV$ are open, because translations are homeomorphisms
({prf:ref}`prop-translations`). They are disjoint: if $av=\gamma w$ with $v,w\in V$ and $\gamma\in\Gamma$, then $avw^{-1}=\gamma\in\Gamma$.
The set $U$ is invariant under $\Gamma$. Both $\mu(U)$ and $\mu(G\setminus U)\geq\mu(aV)$ are positive, because $\mu$ is strictly positive.
So the action is not quasi-ergodic.
:::

The next theorem is {prf:ref}`thm-translations-of-measurable-groups`(1) for locally compact groups that need not have a countable base. For
such a group the multiplication need not be measurable for the product of the Borel $\sigma$-algebras, and the proof uses the uniqueness of
Haar measure in place of Fubini's theorem.

:::{prf:theorem} Translations of a locally compact group
:label: thm-translations-of-locally-compact-groups

Let $G$ be a locally compact group with a left Haar measure $\lambda$ that is $\sigma$-finite. The action of $G$ on itself by the left
translations $(g,x)\mapsto gx$ is ergodic for $\lambda$.
:::

:::{prf:proof}
Let $A\subseteq G$ be a Borel set that is almost invariant, and let $\nu(B)=\lambda(A\cap B)$ for every Borel set $B\subseteq G$. For
$g\in G$ we have $gA=A$ almost everywhere, and so

$$
\nu(gB)=\lambda(A\cap gB)=\lambda(gA\cap gB)=\lambda(A\cap B)=\nu(B) .
$$

So $\nu$ is a left invariant Borel measure, and it is finite on the compact sets.

We show that $\nu$ is regular. Let $B\subseteq G$ be a Borel set, and let $\varepsilon>0$. Since $\lambda$ is $\sigma$-finite, $B$ is the
union of Borel sets $B_1,B_2,\dots$ of finite measure for $\lambda$, and there are open sets $U_n\supseteq B_n$ with
$\lambda(U_n\setminus B_n)<2^{-n}\varepsilon$. The open set $U=\bigcup_{n\geq1}U_n$ contains $B$, and
$\nu(U)\leq\nu(B)+\lambda(U\setminus B)\leq\nu(B)+\varepsilon$. So $\nu$ is outer regular. By {prf:ref}`prop-regular-measures`(1),
$\lambda(A\cap U)$ is the supremum of the numbers $\lambda(K)=\nu(K)$ for compact sets $K\subseteq A\cap U$, and hence $\nu(U)$ is the
supremum of the numbers $\nu(K)$ for compact sets $K\subseteq U$.

By {prf:ref}`thm-uniqueness-of-haar-measure`(1) there is a number $c\geq0$ with $\nu=c\lambda$. We have
$c\,\lambda(G\setminus A)=\nu(G\setminus A)=0$. So $\lambda(G\setminus A)=0$, or $c=0$ and $\lambda(A)=\nu(A)=0$. The claim follows from
{prf:ref}`prop-criteria-for-ergodic-actions`(3).
:::

A left Haar measure is $\sigma$-finite if the group is $\sigma$-compact, because it is finite on the compact sets. In particular the theorem
applies to every compact group.

:::{prf:theorem} Translations by a countable dense subgroup
:label: thm-countable-dense-subgroups-act-ergodically

Let $G$ be a locally compact group with a left Haar measure $\lambda$, and let $\Gamma$ be a countable dense subgroup of $G$. The action of
$\Gamma$ on $G$ by the left translations $(\gamma,x)\mapsto\gamma x$ is ergodic for $\lambda$.
:::

:::{prf:proof}
Let $K$ be a compact neighbourhood of the identity element, and let $U$ be its interior. For $x\in G$ the set $xU^{-1}$ is open and not
empty ({prf:ref}`prop-translations`), and so it contains an element $\gamma\in\Gamma$. Then $\gamma^{-1}x\in U$ and $x\in\gamma K$. Hence
$G$ is the union of the countably many compact sets $\gamma K$, which have finite measure, and $\lambda$ is $\sigma$-finite. By
{prf:ref}`thm-translations-of-locally-compact-groups` the action of $G$ on itself by left translations is ergodic for $\lambda$, and it is
continuous. The measure $\lambda$ is inner regular by {prf:ref}`prop-regular-measures`(1), and it is locally finite by
{prf:ref}`prop-locally-finite-measures`(1). So the claim follows from {prf:ref}`thm-dense-subgroups-act-ergodically`.
:::

A left Haar measure is strictly positive ({prf:ref}`prop-haar-measure-properties`(1)). So the condition that $\Gamma$ is dense is also
necessary, by {prf:ref}`prop-density-of-ergodic-subgroups`. If $\lambda$ is $\sigma$-finite, for example if $G$ has a countable base, then
every dense subgroup of $G$, countable or not, acts ergodically for $\lambda$ by left translations: this is the second half of the proof.

If the group is compact, a single element can suffice.

:::{prf:theorem} Ergodic translations of compact groups
:label: thm-ergodic-translations-of-compact-groups

Let $G$ be a compact group with a Haar measure $\lambda$, and let $g\in G$. The translation $x\mapsto gx$ of $G$ is ergodic for $\lambda$ if
and only if $\{g^n:n\in\mathbb{Z}\}$ is dense in $G$.
:::

:::{prf:proof}
If the translation by $g$ is ergodic, then the action of the subgroup $\{g^n:n\in\mathbb{Z}\}$ by left translations is ergodic
({prf:ref}`thm-one-ergodic-element`). The measure $\lambda$ is strictly positive ({prf:ref}`prop-haar-measure-properties`(1)), and so this
subgroup is dense by {prf:ref}`prop-density-of-ergodic-subgroups`. Conversely, the measure $\lambda$ is finite
({prf:ref}`prop-haar-measure-properties`(2)) and inner regular ({prf:ref}`prop-regular-measures`(3)), and the action of $G$ on itself by
left translations is continuous and ergodic for $\lambda$ by {prf:ref}`thm-translations-of-locally-compact-groups`. If the powers of $g$ are
dense, then the translation by $g$ is ergodic by {prf:ref}`thm-elements-with-dense-powers`(2).
:::

A compact group with an ergodic translation is abelian, since the closure of an abelian subgroup is abelian. The powers $g^n$ with $n\geq1$
are dense if and only if the powers with $n\in\mathbb{Z}$ are ({prf:ref}`prop-powers-compact-groups`(1)).

The closed set of the elements that fix a given set also yields a criterion for endomorphisms. If $f$ is an endomorphism of a group with the
identity element $e$, then the kernels of its iterates form an increasing sequence of normal subgroups.

:::{prf:theorem} Endomorphisms with dense iterated kernels
:label: thm-endomorphisms-with-dense-iterated-kernels

Let $G$ be a compact group with a countable base and with a Haar measure $\lambda$, and let $f\colon G\to G$ be a continuous surjective
homomorphism. If the union of the kernels of the iterates $f^n$ with $n\in\mathbb{N}$ is dense in $G$, then $f$ is ergodic for $\lambda$.
:::

:::{prf:proof}
The map $f$ preserves $\lambda$ by {prf:ref}`prop-haar-measure-compact-abelian`(3), since $\lambda$ is a multiple of the Haar measure
$\mu_G$ with $\mu_G(G)=1$. Let $A\subseteq G$ be a Borel set with $f^{-1}(A)=A$. Let $n\in\mathbb{N}$, and let $k$ be in the kernel of
$f^n$. For $x\in G$ we have $f^n(kx)=f^n(k)f^n(x)=f^n(x)$, and so $kx\in A$ if and only if $x\in A$. So the set $D$ of
{prf:ref}`thm-sets-invariant-under-a-dense-set`, for the action of $G$ on itself by left translations, contains the kernel of $f^n$ for
every $n$, and it is dense. This action is continuous. It is ergodic by {prf:ref}`thm-translations-of-measurable-groups`(1), because $G$ is
a measurable group with its Borel sets ({prf:ref}`prop-rules-for-measurable-groups`(5)). The measure $\lambda$ is finite
({prf:ref}`prop-haar-measure-properties`(2)) and inner regular ({prf:ref}`prop-regular-measures`(3)). So $A$ is null or conull, and $f$ is
ergodic by {prf:ref}`thm-ergodicity-and-invariant-sets`(1).
:::

The countable base is used only for the ergodicity of the translations. With {prf:ref}`thm-translations-of-locally-compact-groups` in place
of {prf:ref}`thm-translations-of-measurable-groups`, the proof applies to every compact group. For example, let $m$ be an integer with
$|m|\geq2$. The kernel of the $n$th iterate of $u\mapsto mu$ on $\mathbb{T}$ is the set of the classes of the numbers $jm^{-n}$ with
$j\in\mathbb{Z}$, and the union of these kernels is dense. So the map $u\mapsto mu$ is ergodic for the Haar measure on $\mathbb{T}$.

:::{prf:example} Ergodic actions by translations
:label: ex-translations-by-dense-subgroups

1. Let $\Gamma$ be a countable dense subgroup of $\mathbb{R}$, for example $\mathbb{Q}$ or $\{m+n\sqrt2:m,n\in\mathbb{Z}\}$. The action of
   $\Gamma$ on $\mathbb{R}$ by translations is ergodic for Lebesgue measure, but no element of $\Gamma$ acts as an ergodic map.
1. Let $G=\prod_{n\in\mathbb{N}}\mathbb{Z}/2\mathbb{Z}$ be the compact group of the sequences with the terms $0$ and $1$, with its Haar
   measure $\lambda$, and let $\Gamma$ be the subgroup of the sequences with only finitely many terms different from $0$. The action of
   $\Gamma$ on $G$ by translations is ergodic for $\lambda$, but no element of $G$ acts as an ergodic map.
1. The group $\mathbb{R}$ acts on $\mathbb{T}$ by $(t,u)\mapsto u+\pi(t)$, where $\pi\colon\mathbb{R}\to\mathbb{T}$ is the projection. This
   action is ergodic for the Haar measure on $\mathbb{T}$. The map $u\mapsto u+\pi(t)$ is ergodic if and only if $t$ is irrational.
:::

:::{prf:proof}
(1) Lebesgue measure is a Haar measure on $\mathbb{R}$ ({prf:ref}`ex-haar-measures`(1)), and the first claim is
{prf:ref}`thm-countable-dense-subgroups-act-ergodically`. The second one is {prf:ref}`ex-ergodic-maps`(5). The group of the numbers
$m+n\sqrt2$ is not cyclic, because $\sqrt2$ is irrational, and so it is dense in $\mathbb{R}$ ({prf:ref}`thm-archimedean-subgroups`(1)).

(2) The group $G$ is compact by Tychonoff's theorem ({prf:ref}`thm-tychonoff`). The subgroup $\Gamma$ is countable and dense, since a
nonempty open set of $G$ contains all sequences with some given first terms. So the first claim is
{prf:ref}`thm-countable-dense-subgroups-act-ergodically`. Let $g\in G$. Since $g+g=0$, the set $\{ng:n\in\mathbb{Z}\}$ has at most two
elements, and it is not dense in the infinite Hausdorff space $G$. So the translation by $g$ is not ergodic by
{prf:ref}`thm-ergodic-translations-of-compact-groups`.

(3) The group $\mathbb{T}$ is compact ({prf:ref}`thm-circle-topology`(2)). By {prf:ref}`thm-ergodic-translations-of-compact-groups` the map
$u\mapsto u+\pi(t)$ is ergodic if and only if the multiples of $\pi(t)$ are dense in $\mathbb{T}$, and by
{prf:ref}`thm-circle-dense-subgroups`(2) this holds if and only if $t$ is irrational. Every map $u\mapsto u+\pi(t)$ preserves the Haar
measure. So the action of $\mathbb{R}$ is ergodic by {prf:ref}`thm-one-ergodic-element`.
:::

The times $t\neq0$ for which the map of an ergodic measurable flow on a probability space is ergodic are determined by the eigenvalues of
the flow ({prf:ref}`thm-time-maps-of-ergodic-flows`).

% history

The history of ergodicity for single maps and for flows is told on [](#sec-ergodic-maps). In 1934 and 1935 the notion was used for Fuchsian
groups, which act on the unit circle and preserve its null sets, but not the lengths of its arcs. According to Seidel, Martin proved in 1934
that the modular group is metrically transitive on the circle (pp. 477–478, with note 9 of {cite}`Seidel1935`); we have not seen Martin's
paper {cite:p}`Martin1934`. Seidel's note of 1935 calls a Fuchsian group metrically transitive on the circle if every measurable set that is
invariant under the group has the measure $0$ or $2\pi$, and refers to Birkhoff and Smith for the corresponding definition in dynamics (p.
475, with note 2 on p. 478 of {cite}`Seidel1935`). The theorem of the note says that this holds if and only if every bounded harmonic
function in the unit disc that is invariant under the group is constant (p. 475 of {cite}`Seidel1935`). It follows for the groups with a
fundamental domain that lies in a smaller concentric disc (p. 477 of {cite}`Seidel1935`). In the words of {prf:ref}`def-ergodic-action`
these actions are quasi-ergodic, by {prf:ref}`cor-ergodicity-and-invariant-sets-for-actions`.

In 1936 the first paper of Murray and von Neumann on rings of operators defined ergodicity for every countable group that acts on a measure
space by maps which preserve the measure, such that each element different from the identity moves almost every point. The group is called
ergodic if every measurable set that differs from each of its images only by a null set is a null set or the complement of one. They point
out two differences from the customary definitions: the group need not be commutative, and sets of infinite measure are admitted (Definition
12.1.5, p. 195 of {cite}`MurrayvonNeumann1936`). Their examples are the countable subgroups of $\mathbb{R}$. They show that such a group
acts ergodically on the line by translations if and only if it is not cyclic, and that the same holds for the translations modulo $1$ if the
group contains $1$. They single out the group of the rational numbers and the groups of the numbers $m+n\theta$ with an irrational number
$\theta$ (Lemma 13.2.1 and pp. 206–208 of {cite}`MurrayvonNeumann1936`). These ergodic actions yield factors of the types II$_1$ and
II$_\infty$; see {prf:ref}`ex-group-measure-space-translations`.

Mackey studied actions of locally compact groups with a countable base on standard Borel spaces with a quasi-invariant measure. A paper of
1962 remarks that a set which is invariant up to null sets might not come from an invariant set, so that two notions of ergodicity could be
different. It proves that they agree for these actions if the measure is finite: a Borel set that is almost invariant differs by a null set
from an invariant Borel set (Section 6 and Theorem 3, pp. 333–334 of {cite}`Mackey1962`). This is a case of
{prf:ref}`cor-ergodicity-and-invariant-sets-for-actions`. Mackey's paper of 1966 on virtual groups treats ergodic actions as a
generalisation of transitive ones. Ergodicity is defined there by means of invariant sets, and so transitive actions, and actions with a
conull orbit, are ergodic (p. 189 of {cite}`Mackey1966`). Together with the theorem of 1962 this gives
{prf:ref}`thm-transitive-actions-are-ergodic` for these groups and spaces. The book of Zimmer has the same definition (Definition 2.1.1, p.
8 of {cite}`Zimmer1984`). It proves the theorem on almost invariant functions with Fubini's theorem, for functions with values in a
countably generated Borel space (Lemma 2.2.16, pp. 21–22 of {cite}`Zimmer1984`), and it shows that a subgroup of a locally compact group
with a countable base acts ergodically by translations if and only if it is dense (Lemma 2.2.13, p. 20 of {cite}`Zimmer1984`).

That the translation of a compact abelian group by an element is ergodic if and only if the powers of the element are dense is a theorem of
Halmos and von Neumann of 1942 (Theorem 5, pp. 348–349 of {cite}`HalmosVonNeumann1942`). The lectures of Halmos of 1956 repeat it for groups
with a countable base (pp. 26–28 of {cite}`Halmos1956`), and Walters states it for every compact group (Theorem 1.9, p. 30 of
{cite}`Walters1982`). In these proofs the characters of the group show that the condition is sufficient.

That the ergodic probability measures of a countable group are the extreme points of the set of the invariant ones is called well known in a
note of Varadarajan of 1962 (p. 346 of {cite}`Varadarajan1962`). Kallenberg has it for measurable actions of $\mathbb{R}^d$ on standard
Borel spaces (Theorem 25.24(i), p. 575 of {cite}`Kallenberg2021`). For a single map the history is told on
[](#sec-ergodic-measures-ergodic-decomposition). {prf:ref}`thm-ergodic-measures-of-actions-are-extreme-points` needs no condition on the
semigroup or on the space.

The map of an ergodic flow at a given time need not be ergodic, as {prf:ref}`ex-translations-by-dense-subgroups`(3) shows. Pugh and Shub
considered in 1971 an ergodic action of $\mathbb{R}^k$ on a space of finite measure such that $L^2$ is separable and the action on $L^2$ is
continuous. They proved that all elements outside a countable family of hyperplanes, which need not contain the origin, are ergodic (Theorem
1, p. 116 of {cite}`PughShub1971`). For $k=1$ this means all times outside a countable set. They say that the proof of this case was given
to them by J. Auslander and Parthasarathy (p. 115 of {cite}`PughShub1971`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib, ergodic actions are in the directory
`Mathlib/Dynamics/Ergodic/Action`, in the files `Basic.lean`, `Regular.lean`, and `OfMinimal.lean`; the almost stabiliser is in
`Mathlib/MeasureTheory/Group/AEStabilizer.lean`, and the continuity of preimages in measure is in
`Mathlib/MeasureTheory/Measure/ContinuousPreimage.lean` (all by Yury Kudryashov). The theorem on the translations of a measurable group is
there in the form of two instances without a name. The proofs on this page that use the closed set of the elements which fix a measurable
set up to a null set follow `OfMinimal.lean`, and the proof of {prf:ref}`lem-continuity-of-preimages-in-measure` follows
`ContinuousPreimage.lean`. In Tau Ceti the files are `DenseSubgroup.lean`, `Factor.lean`, `Map.lean`, `TimeMap.lean`, and `WithOne.lean` of
the directory `TauCeti/Dynamics/Ergodic/Action`, the file `TauCeti/Dynamics/Ergodic/AddCircleAdd.lean` for the translations of the circle,
and `AEStabilizer.lean`, `CountableAction.lean`, `ErgodicExtreme.lean`, and `TranslationStabilizer.lean` of the directory
`TauCeti/MeasureTheory/Group` (all by the Tau Ceti contributors). The proof of {prf:ref}`thm-translations-of-locally-compact-groups` applies
the uniqueness of Haar measure to the restriction of the measure to an almost invariant set, as `DenseSubgroup.lean` does. Mathlib defines
ergodicity for a set that acts on the space, without a multiplication, and Tau Ceti uses this definition. In both libraries the theorems on
continuous actions do not need the Hausdorff property. Of the theorems on almost invariant functions, Tau Ceti has the case of measurable
sets and countable groups, and of the theorem on transitive actions, Mathlib has the case of the translations of a group. That two ergodic
measures of an action are proportional or mutually singular is not in these files.
