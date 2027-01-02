(sec-mixing)=
# Mixing measure-preserving maps and actions

A measure-preserving map of a probability space is called mixing if any two measurable sets become independent in the limit when one of them
is pulled back by higher and higher iterates of the map, so that every set is finally spread evenly over the whole space. For example, let
the map double the angle on a circle. The points that lie in a given arc after $n$ steps form $2^n$ short arcs at equal distances, and for
large $n$ these short arcs cover nearly the same proportion of every arc. A rotation of the circle is not mixing, because it moves an arc
around without deforming it. A mixing map is ergodic. The converse is false, as the rotations by irrational multiples of the full angle
show. The definition makes sense for the actions of groups and semigroups as well, if one says in which way the acting element tends to
infinity.

This page contains, as its main results, the theorems that mixing can be tested on a generating $\pi$-system
({prf:ref}`thm-mixing-on-a-generating-pi-system`) and on square integrable functions
({prf:ref}`thm-mixing-and-square-integrable-functions`); the theorem that for many filters it is enough to compare every set with its own
preimages ({prf:ref}`thm-mixing-of-a-set-with-itself`), in particular for maps ({prf:ref}`cor-mixing-maps-and-single-sets`); the theorems
that an action that is mixing along a proper filter is ergodic ({prf:ref}`thm-mixing-implies-ergodicity`) and that mixing passes to factors
({prf:ref}`thm-factors-of-mixing-actions`) and to products ({prf:ref}`thm-products-of-mixing-actions`); the comparison of a group with its
closed subgroups ({prf:ref}`thm-mixing-and-closed-subgroups`); the theorem that an equicontinuous action on a separable metric space, for
example an action by isometric maps, is mixing along a proper filter only if the measure is a point mass
({prf:ref}`thm-equicontinuous-actions-are-not-mixing`); the theorems that the toral endomorphisms that are ergodic for the Haar measure are
mixing ({prf:ref}`thm-ergodic-toral-endomorphisms-are-mixing`), and even mixing of every order
({prf:ref}`thm-ergodic-toral-endomorphisms-are-mixing-of-every-order`); and Ledrappier's example of an action of $\mathbb{Z}^2$ that is
mixing ({prf:ref}`thm-ledrappier-example-is-mixing`), but not mixing of order $2$ ({prf:ref}`thm-ledrappier-example`).

It also contains the definition of mixing ({prf:ref}`def-mixing-action`); the rules for a change of the filter
({prf:ref}`prop-mixing-along-other-filters` and {prf:ref}`prop-mixing-in-both-directions`); the measures that have only the values $0$ and
$1$ ({prf:ref}`prop-mixing-and-measures-with-two-values`); two statements on limits of correlations, for sets
({prf:ref}`lem-correlations-on-a-pi-system`) and for functions ({prf:ref}`prop-correlations-of-functions`); the ergodicity of the diagonal
action of a mixing action on the square of the space ({prf:ref}`cor-diagonal-action-of-a-mixing-action`); the powers of a mixing map
({prf:ref}`prop-powers-of-mixing-maps`); the consequence of mixing for the images of open sets ({prf:ref}`prop-mixing-and-open-sets`); the
definitions of mixing of higher order for maps ({prf:ref}`def-mixing-of-higher-order`) and for actions of topological groups
({prf:ref}`def-mixing-of-higher-order-for-actions`), with the orders $0$ and $1$ for maps ({prf:ref}`prop-mixing-of-order-zero-and-one`) and
for actions ({prf:ref}`prop-order-zero-and-compact-groups` and {prf:ref}`prop-order-one-for-actions`), the implications between the orders
({prf:ref}`thm-lower-orders-of-mixing` and {prf:ref}`thm-lower-orders-of-mixing-for-actions`), the comparison of a bijective map with an
action of $\mathbb{Z}$ ({prf:ref}`prop-higher-order-mixing-and-the-integers`), and the factors
({prf:ref}`thm-factors-and-higher-order-mixing`); and examples ({prf:ref}`ex-mixing-and-nonmixing-maps`).

**Conventions.** Actions of semigroups, the preimages $s^{-1}(A)=\{x\in X:sx\in A\}$, invariant measures, almost invariant sets, and ergodic
actions are as on [](#sec-ergodic-group-actions), and $\mathbb{N}=\{0,1,2,\dots\}$. The preimage of $A$ under the iterate $T^n$ of a map $T$
is $T^{-n}(A)$. Filters are as in {prf:ref}`def-ultrafilter`: a filter $\mathcal{F}$ on a set $S$ may contain the empty set, and it is
proper if it does not. A function $h\colon S\to\mathbb{R}$ has the limit $c$ along $\mathcal{F}$ if
$\{s\in S:|h(s)-c|<\varepsilon\}\in\mathcal{F}$ for every $\varepsilon>0$ ({prf:ref}`def-filter-convergence`). Topological groups are
Hausdorff spaces. A group for which no topology is given is regarded as a discrete group, so that its compact subsets are the finite ones.
The spaces $L^p(\mu)$ consist of real or of complex functions, and $1_A$ is the indicator function of a set $A$.

(sec-mi-definition)=
## Mixing along a filter

:::{prf:definition} Mixing actions and mixing maps
:label: def-mixing-action

Let $(X,\mathcal{A},\mu)$ be a probability space.

1. Let $S$ be a semigroup that acts on $X$ by measurable maps such that the action preserves $\mu$, and let $\mathcal{F}$ be a filter on
   $S$. The action is *mixing along* $\mathcal{F}$ for $\mu$ if for all $A,B\in\mathcal{A}$ the numbers $\mu(A\cap s^{-1}(B))$ have the
   limit $\mu(A)\mu(B)$ as $s$ tends along $\mathcal{F}$.
1. A measurable map $T\colon X\to X$ that preserves $\mu$ is *mixing* for $\mu$ if

   $$
   \lim_{n\to\infty}\mu\big(A\cap T^{-n}(B)\big)=\mu(A)\mu(B)\qquad\text{for all }A,B\in\mathcal{A},
   $$

   that is, if the action of the additive monoid $\mathbb{N}$ by the iterates of $T$ is mixing along the cofinite filter.
1. Let $G$ be a topological group that acts on $X$ by measurable maps such that the action preserves $\mu$. The action is *mixing* for $\mu$
   if it is mixing along the filter of the sets $M\subseteq G$ for which $G\setminus M$ is contained in a compact set.
:::

Mixing is also called strong mixing, in contrast to weak mixing, which is a weaker property. If $\mu(A)>0$, then the condition says that the
conditional probability $\mu(A\cap s^{-1}(B))/\mu(A)$ that a point of $A$ is moved into $B$ by $s$ tends to the measure of $B$. The sets in
(3) form a filter, because the union of two compact sets is compact. For a discrete group it is the cofinite filter. For the group
$\mathbb{R}$, that is, for a flow $(\varphi_t)_{t\in\mathbb{R}}$, (3) says that $\mu(A\cap\varphi_t^{-1}(B))\to\mu(A)\mu(B)$ as
$|t|\to\infty$. If $G$ is compact, for example finite, then the filter in (3) contains the empty set, and every action of $G$ that preserves
$\mu$ is mixing. So (3) is of interest only for groups that are not compact.

The definition is for probability measures, because for a finite measure $\mu$ and a proper filter the limit in (1) for $A=B=X$ would give
$\mu(X)=\mu(X)^2$. A finite measure that is not $0$ is divided by $\mu(X)$ first. In (2) it is not necessary to assume that $T$ preserves
$\mu$. If the limits exist as stated for a measurable map $T$, then $\mu(T^{-n}(B))\to\mu(B)$ for every $B\in\mathcal{A}$, as we see for
$A=X$, and for the set $T^{-1}(B)$ this says that $\mu(T^{-n-1}(B))\to\mu(T^{-1}(B))$. Hence $\mu(T^{-1}(B))=\mu(B)$. A change of $A$ and
$B$ by null sets does not change the numbers in the definition, and so the limits hold also for sets in the domain of the completion of
$\mu$.

:::{prf:proposition} Finer filters and changes of the parameter
:label: prop-mixing-along-other-filters

Let a semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$.

1. If the action is mixing along a filter $\mathcal{F}$ on $S$, then it is mixing along every finer filter. Every action that preserves
   $\mu$ is mixing along the filter of all subsets of $S$.
1. Let $R$ be a semigroup that acts on $X$, and let $\alpha\colon R\to S$ be a map with $rx=\alpha(r)x$ for all $r\in R$ and $x\in X$. For a
   filter $\mathcal{H}$ on $R$ the action of $R$ is mixing along $\mathcal{H}$ if and only if the action of $S$ is mixing along the image
   $\alpha_*(\mathcal{H})$.
:::

:::{prf:proof}
(1) A limit along $\mathcal{F}$ is a limit along every filter that contains $\mathcal{F}$, and every number is a limit along the filter of
all subsets. (2) For $A,B\in\mathcal{A}$ let $h(s)=\mu(A\cap s^{-1}(B))$. Then $\mu(A\cap r^{-1}(B))=h(\alpha(r))$ for $r\in R$, and
$h\circ\alpha$ has a given limit along $\mathcal{H}$ if and only if $h$ has this limit along $\alpha_*(\mathcal{H})$.
:::

For example, let $(n_k)$ be a sequence of natural numbers that tends to infinity. If $T$ is mixing, then
$\mu(A\cap T^{-n_k}(B))\to\mu(A)\mu(B)$ as $k\to\infty$.

:::{prf:proposition} Mixing in both directions
:label: prop-mixing-in-both-directions

Let a semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$, and let $\mathcal{F}$ and
$\mathcal{G}$ be filters on $S$.

1. If the action is mixing along $\mathcal{F}$ and along $\mathcal{G}$, then it is mixing along the filter $\mathcal{F}\cap\mathcal{G}$.
1. Let $S$ be a group. The action is mixing along $\mathcal{F}$ if and only if it is mixing along the filter of the sets $\{s^{-1}:s\in M\}$
   with $M\in\mathcal{F}$.
1. Let $T\colon X\to X$ be a bijective map that preserves $\mu$, and let $T^{-1}$ be measurable. If one of the maps $T$ and $T^{-1}$ or the
   action of the group $\mathbb{Z}$ by the powers of $T$ is mixing, then so are the other two. An action of the group $\mathbb{R}$ that
   preserves $\mu$ is mixing if and only if it is mixing along the filter of the sets that contain an interval $[t,\infty)$.
:::

:::{prf:proof}
(1) A set belongs to $\mathcal{F}\cap\mathcal{G}$ if and only if it belongs to both filters.

(2) Let $A,B\in\mathcal{A}$ and $s\in S$, and let $r=s^{-1}$ be the inverse element. The map $x\mapsto rx$ preserves $\mu$, and the preimage
of $A\cap s^{-1}(B)$ under it is $r^{-1}(A)\cap B$, because $s(rx)=x$. So

$$
\mu\big(A\cap s^{-1}(B)\big)=\mu\big(B\cap r^{-1}(A)\big) .
$$

If the right-hand side tends to $\mu(B)\mu(A)$ as $r$ tends along $\mathcal{F}$, then the left-hand side tends to $\mu(A)\mu(B)$ as $s$
tends along the filter of the sets of the inverses. The converse follows in the same way, since every element is the inverse of its inverse.

(3) The map $T^{-1}$ preserves $\mu$ ({prf:ref}`prop-rules-for-measure-preserving-maps`(4)), and so $\mathbb{Z}$ acts by maps that preserve
$\mu$. Let $\mathcal{F}$ be the filter of the subsets of $\mathbb{Z}$ that contain $\{n\in\mathbb{Z}:n\geq m\}$ for some $m$. It is the
image of the cofinite filter on $\mathbb{N}$ under the inclusion. So $T$ is mixing if and only if the action of $\mathbb{Z}$ is mixing along
$\mathcal{F}$, by {prf:ref}`prop-mixing-along-other-filters`(2). In the same way $T^{-1}$ is mixing if and only if the action is mixing
along the filter $\mathcal{G}$ of the sets $\{-n:n\in M\}$ with $M\in\mathcal{F}$. By (2) these two conditions are equivalent. The filter
$\mathcal{F}\cap\mathcal{G}$ is the cofinite filter on $\mathbb{Z}$, and so the claim follows from (1) and
{prf:ref}`prop-mixing-along-other-filters`(1). The proof for $\mathbb{R}$ is the same: a set contains both an interval $[t,\infty)$ and an
interval $(-\infty,-t']$ if and only if its complement is contained in a compact set.
:::

If a proper filter contains a finite set, or if the measure has an atom, then an action can be mixing along the filter only in a trivial
way.

:::{prf:proposition} Measures with the values zero and one
:label: prop-mixing-and-measures-with-two-values

Let a semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$, and let $\mathcal{F}$ be a filter
on $S$.

1. If $\mu(A)\in\{0,1\}$ for every $A\in\mathcal{A}$, then the action is mixing along $\mathcal{F}$.
1. Let $\mathcal{F}$ be proper, let the action be mixing along $\mathcal{F}$, and suppose that some member of $\mathcal{F}$ is a finite set
   or that $\mu$ has an atom. Then $\mu(A)\in\{0,1\}$ for every $A\in\mathcal{A}$.
:::

:::{prf:proof}
(1) If $\mu(A)=0$ or $\mu(s^{-1}(B))=\mu(B)=0$, then $\mu(A\cap s^{-1}(B))=0$. If $\mu(A)=\mu(B)=1$, then $A$ and $s^{-1}(B)$ have the
measure $1$, and so has their intersection.

(2) Let $M\in\mathcal{F}$ be finite, let $B\in\mathcal{A}$, and let $\varepsilon>0$. The set of the elements $t\in M$ with

$$
\big|\mu\big(s^{-1}(B)\cap t^{-1}(B)\big)-\mu(s^{-1}(B))\,\mu(B)\big|<\varepsilon\qquad\text{for all }s\in M
$$

is the intersection of finitely many members of $\mathcal{F}$. So it is not empty, and for one of its elements $t$ and $s=t$ we obtain
$|\mu(B)-\mu(B)^2|<\varepsilon$. Since $\varepsilon$ is arbitrary, $\mu(B)=\mu(B)^2$.

Now let $A$ be an atom of $\mu$, and let $a=\mu(A)$. For every $s\in S$ the number $\mu(A\cap s^{-1}(A))$ is $0$ or $a$
({prf:ref}`prop-atoms-of-measures`(1)). These numbers have the limit $a^2$ along the proper filter $\mathcal{F}$, and so $a^2\in\{0,a\}$.
Since $a>0$, we have $a=1$. For $B\in\mathcal{A}$ it follows that $\mu(B)=\mu(A\cap B)\in\{0,1\}$.
:::

In particular, if a map of a finite set, all of whose subsets are measurable, is mixing for a probability measure, then it fixes a point
that carries the whole measure. More generally let the points of $X$ be separated by countably many measurable sets. If an action is mixing
for $\mu$ along a proper filter, then $\mu$ has no atoms, or it is a point mass ({prf:ref}`prop-atoms-of-measures`(3)).

(sec-mi-criteria)=
## Criteria

The numbers $\mu(A\cap s^{-1}(B))$ are called correlations of $A$ and $B$. They can seldom be computed for arbitrary measurable sets, but
often for the sets of a generating family. The next lemma shows that this is enough. It is about intersections of several preimages, since
these are needed for mixing of higher order.

:::{prf:lemma} Limits of correlations on a generating family
:label: lem-correlations-on-a-pi-system

Let $(X,\mathcal{A},\mu)$ be a measure space with $\mu(X)<\infty$, let $k\in\mathbb{N}$, let $\Lambda$ be a set with a filter $\mathcal{F}$,
and for $\lambda\in\Lambda$ and $0\leq i\leq k$ let $T_{\lambda,i}\colon X\to X$ be a map that preserves $\mu$. Let
$\mathcal{C}\subseteq\mathcal{A}$ be a $\pi$-system with $\sigma(\mathcal{C})=\mathcal{A}$ such that the union of some sequence of members
of $\mathcal{C}$ has a null set as its complement. If the relation

$$
\mu\Big(\bigcap_{i=0}^kT_{\lambda,i}^{-1}(A_i)\Big)\to\prod_{i=0}^k\mu(A_i)\qquad\text{as }\lambda\text{ tends along }\mathcal{F}
$$

holds for all $A_0,\dots,A_k\in\mathcal{C}$, then it holds for all $A_0,\dots,A_k\in\mathcal{A}$.
:::

:::{prf:proof}
Let $0\leq j\leq k$, and suppose that the relation holds whenever $A_i\in\mathcal{A}$ for $i<j$ and $A_i\in\mathcal{C}$ for $i\geq j$. For
$j=0$ this is the hypothesis. We show that $A_j$ can be an arbitrary set in $\mathcal{A}$ as well; after $k+1$ steps the lemma is proved.
Fix the sets $A_i$ with $i\neq j$, and for $A\in\mathcal{A}$ let

$$
c_\lambda(A)=\mu\Big(T_{\lambda,j}^{-1}(A)\cap\bigcap_{i\neq j}T_{\lambda,i}^{-1}(A_i)\Big)\qquad\text{and}\qquad
c(A)=\mu(A)\prod_{i\neq j}\mu(A_i) .
$$

Then $c_\lambda$ and $c$ are measures on $\mathcal{A}$, and $c_\lambda(A)\leq\mu(T_{\lambda,j}^{-1}(A))=\mu(A)$. Let $\mathcal{D}$ be the
set of all $A\in\mathcal{A}$ for which $c_\lambda(A)$ has the limit $c(A)$ along $\mathcal{F}$. It contains $\mathcal{C}$. We show that it
is a Dynkin system.

All measures are finite. So $\mathcal{D}$ contains $B\setminus A$ if it contains $A$ and $B$ and $A\subseteq B$, and it contains the union
of finitely many disjoint members. Let $A$ be the union of a sequence of sets $D_1\subseteq D_2\subseteq\cdots$ in $\mathcal{D}$. We have
$0\leq c_\lambda(A)-c_\lambda(D_n)\leq\mu(A\setminus D_n)$ for all $\lambda$, and $\mu(A\setminus D_n)$ and $c(A)-c(D_n)$ tend to $0$ as
$n\to\infty$. Hence $A\in\mathcal{D}$.

It remains to show that $X\in\mathcal{D}$. By induction on $n$ the union of $n$ members $C_1,\dots,C_n$ of $\mathcal{C}$ belongs to
$\mathcal{D}$, since it is the disjoint union of $C_1\cup\dots\cup C_{n-1}$ and of $C_n\setminus\bigcup_{i<n}(C_n\cap C_i)$, and the sets
$C_n\cap C_i$ are $n-1$ members of $\mathcal{C}$. So $\mathcal{D}$ contains the union $Y$ of a sequence of members of $\mathcal{C}$ with
$\mu(X\setminus Y)=0$. Since $c_\lambda(X\setminus Y)=c(X\setminus Y)=0$, we have $X\in\mathcal{D}$. By the $\pi$-$\lambda$ theorem
({prf:ref}`thm-pi-lambda`) $\mathcal{D}$ contains $\sigma(\mathcal{C})=\mathcal{A}$.
:::

:::{prf:theorem} Mixing on a generating pi-system
:label: thm-mixing-on-a-generating-pi-system

Let a semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$, let $\mathcal{F}$ be a filter on
$S$, and let $\mathcal{C}$ be a $\pi$-system with $\sigma(\mathcal{C})=\mathcal{A}$. If $\mu(A\cap s^{-1}(B))$ has the limit $\mu(A)\mu(B)$
along $\mathcal{F}$ for all $A,B\in\mathcal{C}$, then the action is mixing along $\mathcal{F}$.
:::

:::{prf:proof}
The set $\mathcal{C}\cup\{X\}$ is a $\pi$-system. We have $\mu(X\cap s^{-1}(B))=\mu(B)$ and $\mu(A\cap s^{-1}(X))=\mu(A)$ for all $s\in S$,
and so the hypothesis holds for the sets in $\mathcal{C}\cup\{X\}$ as well. We apply {prf:ref}`lem-correlations-on-a-pi-system` for $k=1$
and $\Lambda=S$ to the identity map $T_{s,0}$ and to the map $T_{s,1}(x)=sx$.
:::

For example, for a map of an interval it is enough to consider intervals.

Correlations can be formed for functions as well: the product of the functions $f$ and $g\circ T$ takes the place of the intersection
$A\cap T^{-1}(B)$, and the integral that of the measure. For $k=1$ the next proposition is about pairs of functions in $L^2(\mu)$.

:::{prf:proposition} Limits of correlations of functions
:label: prop-correlations-of-functions

Let $(X,\mathcal{A},\mu)$ be a probability space, let $k\in\mathbb{N}$, let $\Lambda$ be a set with a filter $\mathcal{F}$, and for
$\lambda\in\Lambda$ and $0\leq i\leq k$ let $T_{\lambda,i}\colon X\to X$ be a map that preserves $\mu$. For $0\leq i\leq k$ let
$E_i\subseteq L^{k+1}(\mu)$ be a set whose linear combinations are dense in $L^{k+1}(\mu)$. The following are equivalent:

- (a) for all $A_0,\dots,A_k\in\mathcal{A}$ the numbers $\mu\big(\bigcap_iT_{\lambda,i}^{-1}(A_i)\big)$ have the limit $\prod_i\mu(A_i)$
  along $\mathcal{F}$;
- (b) for all $f_0,\dots,f_k\in L^{k+1}(\mu)$ the integrals $\int\prod_i(f_i\circ T_{\lambda,i})\,d\mu$ have the limit
  $\prod_i\int f_i\,d\mu$ along $\mathcal{F}$;
- (c) the condition in (b) holds whenever $f_i\in E_i$ for $0\leq i\leq k$.
:::

:::{prf:proof}
Let $p=k+1$. For $f_0,\dots,f_k\in L^p(\mu)$ we have, by Hölder's inequality ({prf:ref}`thm-hoelder-inequality-integrals`(1)) and
{prf:ref}`prop-lebesgue-spaces-and-maps`(1),

$$
\Big|\int\prod_i(f_i\circ T_{\lambda,i})\,d\mu\Big|\leq\prod_i\|f_i\circ T_{\lambda,i}\|_p=\prod_i\|f_i\|_p .
$$

Since $\mu$ is a probability measure, $\big|\prod_i\int f_i\,d\mu\big|\leq\prod_i\|f_i\|_1\leq\prod_i\|f_i\|_p$
({prf:ref}`prop-comparison-of-exponents`(1)). Both expressions are linear in every $f_i$.

Clearly (b) implies (c). Let (c) hold, let $0\leq j\leq k$, and suppose that the limits are right whenever $f_i\in L^p(\mu)$ for $i<j$ and
$f_i\in E_i$ for $i\geq j$. Fix the functions $f_i$ with $i\neq j$, and let $V$ be the set of all $f_j\in L^p(\mu)$ for which the limit is
right. It is a linear subspace that contains $E_j$. It is closed, because the integrals for all $\lambda$ and the product of the integrals
change by at most $\|f_j-g\|_p\prod_{i\neq j}\|f_i\|_p$ if $f_j$ is replaced by a function $g$. So $V=L^p(\mu)$, and after $k+1$ steps we
obtain (b).

For $f_i=1_{A_i}$ the condition in (b) is the one in (a), since the product of the functions $1_{A_i}\circ T_{\lambda,i}$ is the indicator
function of $\bigcap_iT_{\lambda,i}^{-1}(A_i)$. So (b) implies (a), and (a) implies (c) for the sets $E_i=\{1_A:A\in\mathcal{A}\}$, whose
linear combinations are dense in $L^p(\mu)$ by {prf:ref}`thm-density-simple-functions`(1). Since (c) for these sets implies (b), all three
conditions are equivalent.
:::

:::{prf:theorem} Mixing and square integrable functions
:label: thm-mixing-and-square-integrable-functions

Let a semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$, and let $\mathcal{F}$ be a filter
on $S$. The action is mixing along $\mathcal{F}$ if and only if, for all real functions $f,g\in L^2(\mu)$,

$$
\int f(x)\,g(sx)\,d\mu(x)\to\int f\,d\mu\int g\,d\mu\qquad\text{as }s\text{ tends along }\mathcal{F}.
$$
:::

:::{prf:proof}
This is the equivalence of (a) and (b) in {prf:ref}`prop-correlations-of-functions` for $k=1$, for the identity map $T_{s,0}$ and the map
$T_{s,1}(x)=sx$.
:::

The same holds for complex functions. In both cases it is enough that the limits are right for all $f\in E_0$ and $g\in E_1$, where $E_0$
and $E_1$ are sets whose linear combinations are dense in $L^2(\mu)$. If $U_s$ is the Koopman operator with $U_sg(x)=g(sx)$, then the
theorem says that the action is mixing along $\mathcal{F}$ if and only if $U_sg$ converges weakly in $L^2(\mu)$ along $\mathcal{F}$ to the
constant function $\int g\,d\mu$, for every $g\in L^2(\mu)$.

The definition of mixing is about all pairs of sets. The pairs with $A=B$ are enough if the filter is compatible with the multiplication of
the semigroup in the following sense.

:::{prf:theorem} Mixing of a set with itself
:label: thm-mixing-of-a-set-with-itself

Let a semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$. Let $\mathcal{F}$ be a filter on
$S$ such that $\{rt:r\in M\}\in\mathcal{F}$ for all $M\in\mathcal{F}$ and $t\in S$. If $\mu(A\cap s^{-1}(A))$ has the limit $\mu(A)^2$ along
$\mathcal{F}$ for every $A\in\mathcal{A}$, then the action is mixing along $\mathcal{F}$.
:::

:::{prf:proof}
Let $B\in\mathcal{A}$, let $b=\mu(B)$, let $f=1_B-b$ in the real Hilbert space $L^2(\mu)$, and let $U_sf(x)=f(sx)$ for $s\in S$. We have
$\|U_sf\|_2=\|f\|_2$. For $r,t\in S$ and $x\in X$ we have $(rt)x=r(tx)$, and since $x\mapsto tx$ preserves $\mu$,

$$
\langle U_{rt}f,U_tf\rangle=\int f(r(tx))\,f(tx)\,d\mu(x)=\int f(ry)\,f(y)\,d\mu(y)=\mu\big(B\cap r^{-1}(B)\big)-b^2
$$

by {prf:ref}`prop-invariant-measures-and-integrals`(1), applied to the positive and the negative part of the integrand. Let $t\in S$ and
$\varepsilon>0$. The set $M$ of the elements $r$ with $|\mu(B\cap r^{-1}(B))-b^2|<\varepsilon$ belongs to $\mathcal{F}$. So
$\{rt:r\in M\}\in\mathcal{F}$, and $|\langle U_sf,U_tf\rangle|<\varepsilon$ for every element $s$ of this set. Hence $\langle U_sf,h\rangle$
tends to $0$ along $\mathcal{F}$ for $h=U_tf$. The elements $h\in L^2(\mu)$ with this property form a linear subspace, and it is closed,
because $|\langle U_sf,h\rangle-\langle U_sf,h'\rangle|\leq\|f\|_2\|h-h'\|_2$. So it contains the closed linear span $H$ of the functions
$U_tf$ with $t\in S$. It also contains the orthogonal complement of $H$, because $\langle U_sf,h\rangle=0$ for all $s$ if $h$ is orthogonal
to $H$. By {prf:ref}`prop-orthogonal-complement`(1) it is the whole space. For $A\in\mathcal{A}$ and $h=1_A$ we obtain that

$$
\langle U_sf,1_A\rangle=\mu\big(A\cap s^{-1}(B)\big)-\mu(A)\,b
$$

tends to $0$ along $\mathcal{F}$.
:::

:::{prf:corollary} Mixing maps and single sets
:label: cor-mixing-maps-and-single-sets

Let $T\colon X\to X$ preserve the measure $\mu$ of a probability space $(X,\mathcal{A},\mu)$. The map $T$ is mixing if and only if
$\mu(A\cap T^{-n}(A))\to\mu(A)^2$ as $n\to\infty$ for every $A\in\mathcal{A}$.
:::

:::{prf:proof}
The condition is necessary by definition. If $M\subseteq\mathbb{N}$ is cofinite and $t\in\mathbb{N}$, then $\{r+t:r\in M\}$ is cofinite. So
the condition is sufficient by {prf:ref}`thm-mixing-of-a-set-with-itself` for $S=\mathbb{N}$ and the cofinite filter.
:::

The theorem applies in the same way to the actions of a topological group $G$: if $G\setminus M$ is contained in the compact set $K$ and
$t\in G$, then the complement of $\{rt:r\in M\}$ is contained in the compact set $Kt$.

(sec-mi-ergodicity)=
## Ergodicity, factors, and products

:::{prf:theorem} Mixing implies ergodicity
:label: thm-mixing-implies-ergodicity

Every action of a semigroup that preserves a probability measure and is mixing along a proper filter is ergodic.
:::

:::{prf:proof}
Let the action of $S$ on $(X,\mathcal{A},\mu)$ be mixing along the proper filter $\mathcal{F}$, and let $A\in\mathcal{A}$ be almost
invariant. For every $s\in S$ we have $A\cap s^{-1}(A)=A$ almost everywhere, and so $\mu(A\cap s^{-1}(A))=\mu(A)$. A constant function has
only one limit along a proper filter ({prf:ref}`prop-unique-limits`(1)). Hence $\mu(A)=\mu(A)^2$, and $\mu(A)$ is $0$ or $1$. The action is
ergodic by {prf:ref}`prop-criteria-for-ergodic-actions`(3).
:::

In particular a mixing map is ergodic ({prf:ref}`thm-ergodic-maps-as-actions`), and so is a mixing action of a topological group that is not
compact, for example of an infinite discrete group. For a compact group this is false, since all its actions that preserve a probability
measure, even the trivial ones, are mixing in the sense of {prf:ref}`def-mixing-action`(3).

:::{prf:theorem} Factors of mixing actions
:label: thm-factors-of-mixing-actions

Let a semigroup $S$ act on two probability spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$ by measurable maps, and let
$\varphi\colon X\to Y$ be a measure-preserving map such that, for every $s\in S$, $\varphi(sx)=s\varphi(x)$ for almost every $x\in X$. If
the action on $X$ preserves $\mu$ and is mixing along a filter $\mathcal{F}$ on $S$, then the action on $Y$ preserves $\nu$ and is mixing
along $\mathcal{F}$.
:::

:::{prf:proof}
The action on $Y$ preserves $\nu=\varphi_{*}\mu$ by {prf:ref}`prop-factors-of-ergodic-actions`(1). Let $A,B\in\mathcal{B}$ and $s\in S$. The
set $\varphi^{-1}(s^{-1}(B))$ consists of the points $x$ with $s\varphi(x)\in B$, and so it is equal almost everywhere to
$s^{-1}(\varphi^{-1}(B))$. Therefore

$$
\nu\big(A\cap s^{-1}(B)\big)=\mu\big(\varphi^{-1}(A)\cap s^{-1}(\varphi^{-1}(B))\big),
$$

and this has the limit $\mu(\varphi^{-1}(A))\,\mu(\varphi^{-1}(B))=\nu(A)\nu(B)$ along $\mathcal{F}$.
:::

If moreover $\varphi$ is bijective and $\varphi^{-1}$ is measurable, then the theorem applies to $\varphi^{-1}$ as well, and one of the two
actions is mixing along $\mathcal{F}$ if and only if the other one is.

:::{prf:theorem} Products of mixing actions
:label: thm-products-of-mixing-actions

Let a semigroup $S$ act on two probability spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$ such that the actions preserve $\mu$ and
$\nu$ and are mixing along the same filter $\mathcal{F}$ on $S$. Then the action $s(x,y)=(sx,sy)$ of $S$ on $X\times Y$ preserves
$\mu\otimes\nu$ and is mixing along $\mathcal{F}$.
:::

:::{prf:proof}
The action preserves $\mu\otimes\nu$ by {prf:ref}`prop-rules-for-product-measures`(2). The sets $A\times B$ with $A\in\mathcal{A}$ and
$B\in\mathcal{B}$ form a $\pi$-system that generates the product $\sigma$-algebra ({prf:ref}`prop-generators-of-products`(2)). For
$A,A'\in\mathcal{A}$ and $B,B'\in\mathcal{B}$ we have

$$
(\mu\otimes\nu)\big((A\times B)\cap s^{-1}(A'\times B')\big)=\mu\big(A\cap s^{-1}(A')\big)\,\nu\big(B\cap s^{-1}(B')\big),
$$

and this has the limit $\mu(A)\mu(A')\nu(B)\nu(B')$ along $\mathcal{F}$. So the claim follows from
{prf:ref}`thm-mixing-on-a-generating-pi-system`.
:::

By induction the same holds for finitely many actions. Conversely, if the action on the product is mixing along $\mathcal{F}$, then so are
the two actions, by {prf:ref}`thm-factors-of-mixing-actions` for the projections. For ergodicity there is no such theorem: if $T$ is a
rotation of the circle $\mathbb{R}/\mathbb{Z}$ by an element of infinite order, then $T$ is ergodic, but $T\times T$ is not, because the
difference of the two coordinates is an invariant function that is not constant almost everywhere. The ergodic measures for $T\times T$ with
the marginals of the product measure are in {prf:ref}`ex-joinings`(2).

:::{prf:corollary} The diagonal action of a mixing action
:label: cor-diagonal-action-of-a-mixing-action

Let a semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$ and is mixing along a proper
filter. Then the action $s(x,y)=(sx,sy)$ of $S$ on $X\times X$ is ergodic for $\mu\otimes\mu$.
:::

:::{prf:proof}
This follows from {prf:ref}`thm-products-of-mixing-actions` and {prf:ref}`thm-mixing-implies-ergodicity`.
:::

An action whose diagonal action on $X\times X$ is ergodic for $\mu\otimes\mu$ is called weakly mixing. So mixing along a proper filter
implies weak mixing, and weak mixing implies ergodicity, by {prf:ref}`prop-factors-of-ergodic-actions`(1) for a projection. Conversely every
weakly mixing action of a nonempty semigroup is mixing along some proper filter ({prf:ref}`thm-characterisations-of-weak-mixing`).

(sec-mi-subgroups)=
## Powers, subgroups, and equicontinuous actions

The square of an ergodic map need not be ergodic. For mixing maps this cannot happen.

:::{prf:proposition} Powers of mixing maps
:label: prop-powers-of-mixing-maps

Let $T\colon X\to X$ preserve the measure $\mu$ of a probability space $(X,\mathcal{A},\mu)$, and let $k\geq1$ be an integer. The map $T$ is
mixing if and only if $T^k$ is mixing.
:::

:::{prf:proof}
If $T$ is mixing, then $\mu(A\cap T^{-kn}(B))\to\mu(A)\mu(B)$ as $n\to\infty$. Conversely let $T^k$ be mixing, let $A,B\in\mathcal{A}$, and
let $0\leq r<k$. Since $T^{-(kq+r)}(B)=(T^k)^{-q}(T^{-r}(B))$, we have

$$
\mu\big(A\cap T^{-(kq+r)}(B)\big)\to\mu(A)\,\mu(T^{-r}(B))=\mu(A)\mu(B)\qquad\text{as }q\to\infty .
$$

This holds for each of the finitely many remainders $r$, and so $\mu(A\cap T^{-n}(B))\to\mu(A)\mu(B)$ as $n\to\infty$.
:::

In particular all powers $T^k$ with $k\geq1$ of a mixing map are ergodic. The powers of a bijective map form an action of $\mathbb{Z}$, and
those of $T^k$ belong to the subgroup $k\mathbb{Z}$. For a topological group and its closed subgroups there is a similar statement.

:::{prf:theorem} Mixing and closed subgroups
:label: thm-mixing-and-closed-subgroups

Let $G$ be a topological group that acts on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$, and let $H$ be a
closed subgroup of $G$.

1. If the action of $G$ is mixing, then so is the action of $H$.
1. Suppose that for every $B\in\mathcal{A}$ and $\varepsilon>0$ there is a neighbourhood $V$ of the identity element with
   $\mu(g^{-1}(B)\mathbin{\triangle}B)<\varepsilon$ for all $g\in V$, and that there is a compact set $K\subseteq G$ with
   $G=\{kh:k\in K,h\in H\}$. If the action of $H$ is mixing, then so is the action of $G$.
:::

:::{prf:proof}
(1) Let $M\subseteq G$ be a set such that $G\setminus M$ is contained in a compact set $C$. Then $H\setminus M\subseteq H\cap C$, and this
set is compact, because $H$ is closed ({prf:ref}`prop-compact-sets`(2)). So the filter of {prf:ref}`def-mixing-action`(3) on $H$ has an
image under the inclusion that is finer than the one on $G$, and {prf:ref}`prop-mixing-along-other-filters` applies.

(2) Let $A,B\in\mathcal{A}$ and $\varepsilon>0$, and let $V$ be a neighbourhood of the identity element as in the hypothesis. The sets
$Vk=\{vk:v\in V\}$ with $k\in K$ are neighbourhoods of the points $k$, and so $K$ is covered by finitely many of them, $Vk_1,\dots,Vk_n$.
For every $i\leq n$ there is a compact set $L_i\subseteq H$ such that

$$
\big|\mu\big(A\cap h^{-1}(k_i^{-1}(B))\big)-\mu(A)\mu(B)\big|<\varepsilon\qquad\text{for all }h\in H\setminus L_i,
$$

because $\mu(k_i^{-1}(B))=\mu(B)$. Let $L=L_1\cup\dots\cup L_n$. The set $\{kl:k\in K,l\in L\}$ is compact, as the image of $K\times L$
under the multiplication. Let $g\in G$ be an element outside this set. We have $g=kh$ with $k\in K$ and $h\in H$, and $h\notin L$. There are
$i$ and $v\in V$ with $k=vk_i$. Then $g^{-1}(B)=(k_ih)^{-1}(v^{-1}(B))$ and $h^{-1}(k_i^{-1}(B))=(k_ih)^{-1}(B)$. The symmetric difference
of these two sets is the preimage of $v^{-1}(B)\mathbin{\triangle}B$ under $k_ih$, and its measure is less than $\varepsilon$. Hence
$|\mu(A\cap g^{-1}(B))-\mu(A)\mu(B)|<2\varepsilon$.
:::

If $G$ is discrete, then $H$ can be an arbitrary subgroup in (1). So every infinite subgroup of $G$ acts ergodically if the action of $G$ is
mixing. The first hypothesis in (2) then holds for $V=\{e\}$, where $e$ is the identity element, and the second one says that $H$ has finite
index in $G$. For a flow $(\varphi_t)_{t\in\mathbb{R}}$ and a number $t\neq0$ let $H=t\mathbb{Z}$ and $K=[0,|t|]$. If the first hypothesis
in (2) holds, then the flow is mixing if and only if the map $\varphi_t$ is mixing ({prf:ref}`prop-mixing-in-both-directions`(3)). For
continuous actions on Hausdorff spaces and inner regular measures the first hypothesis in (2) is satisfied by
{prf:ref}`lem-continuity-of-preimages-in-measure`.

In (1) the subgroup has to be closed; the proof of (2) does not use this. For example, let $\mathbb{Z}\times\mathbb{T}$, where
$\mathbb{T}=\mathbb{R}/\mathbb{Z}$, act on $\{0,1\}^{\mathbb{Z}}$ by the shifts of the first component. This action is mixing for the
product of the uniform measures (compare {prf:ref}`thm-bernoulli-actions-are-mixing`). Let $D$ be the group of the elements of finite order
in $\mathbb{T}$. The subgroup $\{0\}\times D$ is not compact, and all its elements act as the identity map, and so its action is not mixing.
The two hypotheses in (2) cannot be omitted. The action of $H=\{e\}$ is mixing for every $G$, and so the set $K$ is needed. For the first
hypothesis let $\theta\colon\mathbb{R}\to\mathbb{Q}$ be a map that is linear over $\mathbb{Q}$ with $\theta(1)=1$ and $\theta(\sqrt2)=0$,
and let $t\in\mathbb{R}$ act on $\{0,1\}^{\mathbb{Q}}$ as $\theta(t)$ does in the Bernoulli action of the discrete group $\mathbb{Q}$. The
action of the subgroup $\mathbb{Z}$ is mixing by (1), and $\mathbb{R}=[0,1]+\mathbb{Z}$, but the action of $\mathbb{R}$ is not mixing,
because the numbers $n\sqrt2$ with $n\in\mathbb{Z}$ act as the identity map.

A mixing action spreads the points of a small set over the whole space. The maps of an equicontinuous family do not do this, since they take
nearby points to nearby points.

:::{prf:theorem} Equicontinuous actions are not mixing
:label: thm-equicontinuous-actions-are-not-mixing

Let $X$ be a separable metric space, let $\mu$ be a Borel probability measure on $X$, and let a semigroup $S$ act on $X$ such that the
action preserves $\mu$. Suppose that the maps $x\mapsto sx$ with $s\in S$ form an equicontinuous family, for example that all of them are
isometric. If the action is mixing along a proper filter, then $\mu$ is a point mass.
:::

:::{prf:proof}
Let $Y$ be the support of $\mu$. A separable metric space is second countable ({prf:ref}`thm-separable-metric-spaces`), and so
$X\setminus Y$ is a null set and $Y$ is not empty ({prf:ref}`prop-locally-finite-measures`(3)). Suppose that there are two different points
$a,b\in Y$, let $d$ be the metric, and let $\varepsilon=\frac14d(a,b)$. There is an open neighbourhood $U$ of $a$ that is contained in the
ball $B(a,\varepsilon)$ such that $d(sx,sa)<\varepsilon$ for all $x\in U$ and $s\in S$. The sets $U$ and $B(b,\varepsilon)$ have positive
measure. Let the action be mixing along the proper filter $\mathcal{F}$. The numbers $\mu(U\cap s^{-1}(U))$ and
$\mu(U\cap s^{-1}(B(b,\varepsilon)))$ have positive limits along $\mathcal{F}$. So there is $s\in S$ for which both are positive, and there
are $x,y\in U$ with $sx\in U$ and $sy\in B(b,\varepsilon)$. Hence

$$
d(a,b)\leq d(a,sx)+d(sx,sa)+d(sa,sy)+d(sy,b)<4\varepsilon=d(a,b),
$$

which is a contradiction. So $Y$ has exactly one point, and $\mu$ is the point mass at this point.
:::

For example, let $G$ be a compact metrizable group with more than one element. The topology of $G$ is induced by a metric that is invariant
under left translations ({prf:ref}`thm-birkhoff-kakutani`), and so no translation $x\mapsto gx$ is mixing for the Haar measure of $G$. If
the powers of $g$ are dense, then the translation is ergodic ({prf:ref}`thm-ergodic-translations-of-compact-groups`).

Mixing for a measure has a topological consequence.

:::{prf:proposition} Mixing and open sets
:label: prop-mixing-and-open-sets

Let $X$ be a topological space, and let $\mu$ be a strictly positive probability measure on a $\sigma$-algebra $\mathcal{A}$ that contains
the open sets. Let a semigroup $S$ act on $X$ such that the action preserves $\mu$ and is mixing along a filter $\mathcal{F}$. For all
nonempty open sets $U,V\subseteq X$ the set of the elements $s\in S$ with $sx\in V$ for some $x\in U$ belongs to $\mathcal{F}$. In
particular, if a map $T\colon X\to X$ is mixing for $\mu$, then for all nonempty open sets $U$ and $V$ there is $m\in\mathbb{N}$ with
$T^n(U)\cap V\neq\emptyset$ for all $n\geq m$.
:::

:::{prf:proof}
We have $\mu(U)\mu(V)>0$. So the set of the elements $s$ with $\mu(U\cap s^{-1}(V))>0$ belongs to $\mathcal{F}$, and for these $s$ the set
$U\cap s^{-1}(V)$ is not empty. For a map $T$ we take $S=\mathbb{N}$ and the cofinite filter.
:::

A map with the last property is called topologically mixing ({prf:ref}`def-topological-mixing`). This property does not involve a measure. A
topologically mixing map can have a strictly positive invariant probability measure for which it is not mixing, and not even ergodic
({prf:ref}`ex-mixing-and-nonmixing-maps`(4)).

(sec-mi-higher-order)=
## Mixing of higher order

For a mixing map the events that a point lies in $A_0$ at the time $0$ and in $A_1$ at the time $n$ become independent as $n\to\infty$. One
can ask the same for more than two times that move away from each other.

:::{prf:definition} Mixing of higher order for maps
:label: def-mixing-of-higher-order

Let $T\colon X\to X$ preserve the measure $\mu$ of a probability space $(X,\mathcal{A},\mu)$, and let $k\in\mathbb{N}$. The map $T$ is
*mixing of order* $k$ for $\mu$ if for all $A_0,\dots,A_k\in\mathcal{A}$

$$
\mu\big(A_0\cap T^{-n_1}(A_1)\cap\dots\cap T^{-n_k}(A_k)\big)\to\prod_{i=0}^k\mu(A_i)
$$

as $n_1$ and all differences $n_{i+1}-n_i$ with $1\leq i<k$ tend to infinity, that is, if for every $\varepsilon>0$ there is
$N\in\mathbb{N}$ such that the two sides differ by less than $\varepsilon$ for all natural numbers $n_1,\dots,n_k$ with $n_1\geq N$ and
$n_{i+1}-n_i\geq N$ for $1\leq i<k$. It is mixing of *every order* if it is mixing of order $k$ for every $k\in\mathbb{N}$.
:::

Here $k$ is the number of the gaps between the times $0,n_1,\dots,n_k$, and there are $k+1$ sets. Mixing of order $k$ is also called
$k$-fold mixing, after the number of the gaps, or $(k+1)$-fold mixing, after the number of the sets.

For a group the times are replaced by elements of the group, and the gaps between them by the quotients of two elements.

:::{prf:definition} Mixing of higher order for actions of groups
:label: def-mixing-of-higher-order-for-actions

Let $G$ be a topological group that acts on a probability space $(X,\mathcal{A},\mu)$ by measurable maps such that the action preserves
$\mu$, and let $k\in\mathbb{N}$. The action is *mixing of order* $k$ for $\mu$ if for all $A_0,\dots,A_k\in\mathcal{A}$ and every
$\varepsilon>0$ there is a compact set $K\subseteq G$ such that

$$
\Big|\mu\Big(\bigcap_{i=0}^kg_i^{-1}(A_i)\Big)-\prod_{i=0}^k\mu(A_i)\Big|<\varepsilon
$$

for all $g_0,\dots,g_k\in G$ with $g_ig_j^{-1}\notin K$ for all $i\neq j$. It is mixing of *every order* if this holds for every
$k\in\mathbb{N}$.
:::

The condition is about the elements $g_ig_j^{-1}$ for the following reason. If $h$ is an element of $G$, then $\bigcap_i(g_ih)^{-1}(A_i)$ is
the preimage of $\bigcap_ig_i^{-1}(A_i)$ under $h$ and has the same measure, and the elements $g_ig_j^{-1}$ do not change if all $g_i$ are
multiplied by $h$ from the right.

:::{prf:proposition} Order zero, and compact groups
:label: prop-order-zero-and-compact-groups

Let a topological group $G$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$. The action is mixing of
order $0$. If $G$ is compact, then it is mixing of every order.
:::

:::{prf:proof}
For $k=0$ both sides of the condition are $\mu(A_0)$, since $\mu(g_0^{-1}(A_0))=\mu(A_0)$. If $G$ is compact and $k\geq1$, then no elements
satisfy the condition $g_ig_j^{-1}\notin K$ for the compact set $K=G$.
:::

:::{prf:proposition} Order one for actions
:label: prop-order-one-for-actions

Let a topological group $G$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$. The action is mixing of
order $1$ if and only if it is mixing.
:::

:::{prf:proof}
Let $A_0,A_1\in\mathcal{A}$ and $\varepsilon>0$. For $g_0,g_1\in G$ and $c=g_1g_0^{-1}$ the set $g_0^{-1}(A_0)\cap g_1^{-1}(A_1)$ is the
preimage of $A_0\cap c^{-1}(A_1)$ under $g_0$, and so the two sets have the same measure.

Let the action be mixing. There is a compact set $K\subseteq G$ such that $\mu(A_0\cap c^{-1}(A_1))$ differs from $\mu(A_0)\mu(A_1)$ by less
than $\varepsilon$ for all $c\in G\setminus K$. So the condition in {prf:ref}`def-mixing-of-higher-order-for-actions` holds with this set
$K$, since $g_1g_0^{-1}\notin K$ there.

Conversely let the action be mixing of order $1$, and let $K$ be the compact set in {prf:ref}`def-mixing-of-higher-order-for-actions` for
$A_0$, $A_1$, and $\varepsilon$. The set $C$ of the elements $c$ with $c\in K$ or $c^{-1}\in K$ is compact, because it is the union of $K$
and its image under the continuous map $g\mapsto g^{-1}$ ({prf:ref}`prop-compact-sets`(1) and (3)). For $c\in G\setminus C$ we take for
$g_0$ the identity element and $g_1=c$. The elements $g_1g_0^{-1}=c$ and $g_0g_1^{-1}=c^{-1}$ are not in $K$, and so
$\mu(A_0\cap c^{-1}(A_1))$ differs from $\mu(A_0)\mu(A_1)$ by less than $\varepsilon$.
:::

:::{prf:proposition} Mixing of the orders zero and one
:label: prop-mixing-of-order-zero-and-one

Let $T\colon X\to X$ preserve the measure $\mu$ of a probability space. Then $T$ is mixing of order $0$, and it is mixing of order $1$ if
and only if it is mixing.
:::

:::{prf:proof}
For $k=0$ both sides of the condition are $\mu(A_0)$. For $k=1$ the condition is that of {prf:ref}`def-mixing-action`(2).
:::

:::{prf:theorem} Lower orders of mixing
:label: thm-lower-orders-of-mixing

Let $T\colon X\to X$ preserve the measure $\mu$ of a probability space, and let $k\leq m$ be natural numbers. If $T$ is mixing of order $m$,
then $T$ is mixing of order $k$.
:::

:::{prf:proof}
Let $A_0,\dots,A_k\in\mathcal{A}$ and $\varepsilon>0$, let $A_i=X$ for $k<i\leq m$, and let $N$ be the number in
{prf:ref}`def-mixing-of-higher-order` for $A_0,\dots,A_m$. Let $n_1\geq N$ and $n_{i+1}-n_i\geq N$ for $1\leq i<k$. We continue the sequence
$n_0=0,n_1,\dots,n_k$ by $n_{i+1}=n_i+N$ for $k\leq i<m$. The sets $T^{-n_i}(A_i)$ with $i>k$ are equal to $X$, and $\mu(A_i)=1$ for $i>k$.
So the condition for $A_0,\dots,A_m$ is the one for $A_0,\dots,A_k$.
:::

:::{prf:theorem} Lower orders of mixing for actions
:label: thm-lower-orders-of-mixing-for-actions

Let $G$ be a topological group that acts on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$, and let
$k\in\mathbb{N}$. If the action is mixing of order $k+1$, then it is mixing of order $k$.
:::

:::{prf:proof}
If $G$ is compact, then the action is mixing of every order ({prf:ref}`prop-order-zero-and-compact-groups`). Let $G$ not be compact. Let
$A_0,\dots,A_k\in\mathcal{A}$ and $\varepsilon>0$, let $A_{k+1}=X$, and let $K$ be the compact set of
{prf:ref}`def-mixing-of-higher-order-for-actions` for $A_0,\dots,A_{k+1}$. Let $g_0,\dots,g_k\in G$ with $g_ig_j^{-1}\notin K$ for all
$i\neq j$. The union of the sets $Kg_i$ and $\{c^{-1}g_i:c\in K\}$ with $i\leq k$ is compact ({prf:ref}`prop-compact-sets`(1) and (3)), and
so there is an element $g_{k+1}\in G$ outside this union. We have $g_{k+1}g_i^{-1}\notin K$ and $g_ig_{k+1}^{-1}\notin K$ for all $i\leq k$.
Since $g_{k+1}^{-1}(A_{k+1})=X$ and $\mu(A_{k+1})=1$, the condition for $A_0,\dots,A_{k+1}$ is the one for $A_0,\dots,A_k$.
:::

A bijective map gives an action of the discrete group $\mathbb{Z}$, and the two definitions agree in this case.

:::{prf:proposition} Mixing of higher order and actions of the integers
:label: prop-higher-order-mixing-and-the-integers

Let $T\colon X\to X$ be a bijective map that preserves the measure $\mu$ of a probability space, let $T^{-1}$ be measurable, and let
$k\in\mathbb{N}$. The map $T$ is mixing of order $k$ if and only if the action of $\mathbb{Z}$ by the powers of $T$ is mixing of order $k$.
:::

:::{prf:proof}
Let the action be mixing of order $k$, let $A_0,\dots,A_k$ be measurable, let $\varepsilon>0$, and let $N\geq1$ be a number such that the
finite set $K$ of the definition is contained in $\{-N+1,\dots,N-1\}$. If $n_0=0$, $n_1\geq N$, and $n_{i+1}-n_i\geq N$ for $1\leq i<k$,
then $|n_i-n_j|\geq N$ for $i\neq j$, and the condition for $T$ follows.

Conversely let $T$ be mixing of order $k$. Given $A_0,\dots,A_k$ and $\varepsilon>0$, let $N\geq1$ be a number that serves in
{prf:ref}`def-mixing-of-higher-order` for each of the sequences that arise from $A_0,\dots,A_k$ by a permutation. Let
$h_0,\dots,h_k\in\mathbb{Z}$ with $|h_i-h_j|\geq N$ for $i\neq j$. There is a permutation $\pi$ of $\{0,\dots,k\}$ with
$h_{\pi(0)}<\dots<h_{\pi(k)}$. Let $m=h_{\pi(0)}$ and $n_i=h_{\pi(i)}-m$. Since $T^m$ preserves $\mu$,

$$
\mu\Big(\bigcap_iT^{-h_i}(A_i)\Big)=\mu\Big(T^{-m}\Big(\bigcap_iT^{-n_i}(A_{\pi(i)})\Big)\Big)=\mu\Big(\bigcap_iT^{-n_i}(A_{\pi(i)})\Big),
$$

and $n_0=0$, $n_1\geq N$, and $n_{i+1}-n_i\geq N$ for $1\leq i<k$. So the condition for the action holds with $K=\{-N+1,\dots,N-1\}$.
:::

:::{prf:theorem} Factors and mixing of higher order
:label: thm-factors-and-higher-order-mixing

Let $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$ be probability spaces, let $\varphi\colon X\to Y$ be a measure-preserving map, and let
$k\in\mathbb{N}$.

1. Let $T\colon X\to X$ and $R\colon Y\to Y$ be measurable maps with $\varphi(T(x))=R(\varphi(x))$ for almost every $x\in X$. If $T$ is
   mixing of order $k$ for $\mu$, then $R$ is mixing of order $k$ for $\nu$.
1. Let a topological group $G$ act on $X$ and on $Y$ by measurable maps such that, for every $g\in G$, $\varphi(gx)=g\varphi(x)$ for almost
   every $x\in X$. If the action on $X$ is mixing of order $k$ for $\mu$, then the action on $Y$ is mixing of order $k$ for $\nu$.
:::

:::{prf:proof}
(1) The map $R$ preserves $\nu=\varphi_{*}\mu$ by {prf:ref}`prop-images-of-invariant-measures`. For every $n\in\mathbb{N}$ we have
$\varphi\circ T^n=R^n\circ\varphi$ almost everywhere. This follows by induction, since $\varphi\circ T^{n+1}=R\circ\varphi\circ T^n$ almost
everywhere by {prf:ref}`prop-nonsingular-maps`(2). So $\varphi^{-1}(R^{-n}(B))=T^{-n}(\varphi^{-1}(B))$ almost everywhere for
$B\in\mathcal{B}$. If $B_0,\dots,B_k\in\mathcal{B}$ and $n_0=0$, then

$$
\nu\Big(\bigcap_iR^{-n_i}(B_i)\Big)=\mu\Big(\bigcap_iT^{-n_i}(\varphi^{-1}(B_i))\Big),
$$

and $\nu(B_i)=\mu(\varphi^{-1}(B_i))$ for all $i$. So the condition for $T$ and the sets $\varphi^{-1}(B_i)$ is the one for $R$ and the sets
$B_i$.

(2) The action on $Y$ preserves $\nu$ by {prf:ref}`prop-factors-of-ergodic-actions`(1), and the same equations hold for the elements of $G$
in place of the iterates.
:::

Rokhlin's problem asks whether every mixing map is mixing of order $2$, and of every order; see the History. For actions of $\mathbb{Z}^2$
the analogous question has a negative answer ({prf:ref}`thm-ledrappier-example` and {prf:ref}`thm-ledrappier-example-is-mixing`).

(sec-mi-tori)=
## Endomorphisms of tori

Let $d\in\mathbb{N}$, let $A\in M_d(\mathbb{Z})$ be a square matrix with integer entries, and let $T_A$ be the toral endomorphism of $A$,
the map $x+\mathbb{Z}^d\mapsto Ax+\mathbb{Z}^d$ of the torus $\mathbb{T}^d=\mathbb{R}^d/\mathbb{Z}^d$ ({prf:ref}`def-toral-endomorphism`).
It is ergodic for the Haar measure $\lambda$ if and only if $\det A\neq0$ and no eigenvalue of $A$ is a root of unity
({prf:ref}`thm-ergodic-toral-endomorphisms`). In this case it is mixing, because then every nontrivial character of the torus runs through
infinitely many characters.

:::{prf:theorem} Ergodic toral endomorphisms are mixing
:label: thm-ergodic-toral-endomorphisms-are-mixing

Every toral endomorphism that is ergodic for the Haar measure is mixing for the Haar measure.
:::

:::{prf:proof}
Let $T=T_A$ be ergodic, let $B=A^{\mathsf T}$, and for $n\in\mathbb{Z}^d$ let $e_n$ be the character of
{prf:ref}`def-characters-of-the-torus`. The linear combinations of the characters are dense in $L^2(\lambda)$
({prf:ref}`thm-fourier-series-on-the-torus`). So by {prf:ref}`prop-correlations-of-functions` for $k=1$ it is enough to show that

$$
\int e_m\,(e_n\circ T^j)\,d\lambda\to\int e_m\,d\lambda\int e_n\,d\lambda\qquad\text{as }j\to\infty
$$

for all $m,n\in\mathbb{Z}^d$. By {prf:ref}`prop-rules-for-the-characters-of-the-torus` and
{prf:ref}`prop-characters-and-homomorphisms-of-tori` the product on the left is the character $e_{m+B^jn}$, and the integral of a character
$e_l$ is $1$ if $l=0$ and $0$ otherwise. If $n=0$, then both sides are $\int e_m\,d\lambda$ for all $j$. If $n\neq0$, then the right-hand
side is $0$, and the set $\{B^jn:j\in\mathbb{N}\}$ is infinite by {prf:ref}`thm-ergodicity-and-orbits-of-characters`. So the points $B^jn$
with $j\in\mathbb{N}$ are pairwise different, and $B^jn=-m$ for at most one $j$. Hence the left-hand side is $0$ for all large $j$.
:::

In particular the maps $u\mapsto nu$ of the circle with $|n|\geq2$ are mixing. For $n=2$, the doubling map, this can also be seen from the
binary expansion ({prf:ref}`cor-doubling-map-and-bernoulli-shift` and {prf:ref}`thm-bernoulli-shifts-are-mixing`). For mixing of higher
order one has to exclude longer relations between the characters. This is possible, because some coordinates of the vectors
$(A^{\mathsf T})^jn$ grow at an exponential rate.

:::{prf:theorem} Ergodic toral endomorphisms are mixing of every order
:label: thm-ergodic-toral-endomorphisms-are-mixing-of-every-order

Every toral endomorphism that is ergodic for the Haar measure is mixing of every order for the Haar measure.
:::

:::{prf:proof}
Let $T=T_A$ be ergodic, let $B=A^{\mathsf T}$, and let $k\geq1$; every map that preserves $\lambda$ is mixing of order $0$. The linear
combinations of the characters $e_n$ form a subalgebra of the space of the continuous functions on $\mathbb{T}^d$ that contains the
constants and the complex conjugates of its elements. It separates the points, since the characters of the unit vectors of $\mathbb{Z}^d$
determine the coordinates of a point. So it is dense for the supremum norm ({prf:ref}`thm-stone-weierstrass-complex`). The torus is compact
and metrizable ({prf:ref}`prop-properties-of-the-torus`), and $\lambda$ is strictly positive ({prf:ref}`prop-haar-measure-properties`(1)).
So the linear combinations of the characters are dense in $L^{k+1}(\lambda)$ ({prf:ref}`thm-density-continuous-functions`(1) and (3) and
{prf:ref}`prop-continuous-functions-lebesgue-spaces`(1)). By {prf:ref}`prop-correlations-of-functions`, for the set of the sequences
$(n_1,\dots,n_k)$ with the filter that is generated by the conditions $n_1\geq N$ and $n_{i+1}-n_i\geq N$, it is enough to consider
characters. Let $m_0,\dots,m_k\in\mathbb{Z}^d$, and let $n_0=0$. By {prf:ref}`prop-rules-for-the-characters-of-the-torus` and
{prf:ref}`prop-characters-and-homomorphisms-of-tori` we have

$$
\int\prod_{i=0}^k(e_{m_i}\circ T^{n_i})\,d\lambda=\int e_l\,d\lambda\qquad\text{with}\qquad l=\sum_{i=0}^kB^{n_i}m_i,
$$

and this is $1$ if $l=0$ and $0$ otherwise. If all $m_i$ are $0$, then the integral is $1$, as it should be. Otherwise we have to show that
$l\neq0$ if the gaps are large. Let $j$ be the greatest index with $m_j\neq0$. If $j=0$, then $l=m_0\neq0$. Let $j\geq1$.

By {prf:ref}`lem-splitting-by-the-eigenvalues` we have $\mathbb{R}^d=S\oplus U$ with subspaces that are invariant under $B$ such that the
eigenvalues of $B$ on $S$ have an absolute value of at most $1$ and those on $U$ an absolute value greater than $1$. Let
$P\colon\mathbb{R}^d\to U$ be the projection with the kernel $S$. We have $PB=BP$. We claim that $Pm_j\neq0$. Suppose that $m_j\in S$. Let
$W$ be the subspace of $\mathbb{Q}^d$ that is spanned by the vectors $B^im_j$ with $i\in\mathbb{N}$. Then $BW\subseteq W\subseteq S$. The
group $W\cap\mathbb{Z}^d$ is not $0$, and it has a basis with $r\geq1$ elements ({prf:ref}`lem-subgroups-free-abelian-group`(1)). It is
mapped into itself by $B$. Let $C\in M_r(\mathbb{Z})$ be the matrix of this map for the basis. The basis is linearly independent over
$\mathbb{Z}$, and so over $\mathbb{Q}$. Hence its vectors form a matrix that has an $r\times r$ submatrix with a determinant different from
$0$ ({prf:ref}`prop-rank-and-minors`), and so the basis is linearly independent over $\mathbb{R}$ as well. It spans a subspace of $S$. So
the eigenvalues of $C$ are eigenvalues of the restriction of $B$ to $S$, and their absolute values are at most $1$. On the other hand they
are eigenvalues of $B$, and $A$ has the same characteristic polynomial as $B$ and hence the same eigenvalues
({prf:ref}`prop-characteristic-polynomial`(2) and {prf:ref}`thm-eigenvalues-as-zeros`(1)). So none of them is $0$ or a root of unity, and
the toral endomorphism $T_C$ is ergodic by {prf:ref}`thm-ergodic-toral-endomorphisms`. By {prf:ref}`prop-eigenvalue-outside-the-unit-disc`
the matrix $C$ has an eigenvalue of absolute value greater than $1$, a contradiction.

The restriction $B_U$ of $B$ to $U$ is invertible, and all eigenvalues of $B_U^{-1}$ have an absolute value less than some $\varrho<1$. By
{prf:ref}`lem-growth-of-powers` there is a constant $c$ with $\|B_U^{-n}u\|\leq c\varrho^n\|u\|$ for all $n\in\mathbb{N}$ and $u\in U$. If
$l=0$, we apply $P$ and then $B_U^{-n_j}$ to the equation $\sum_{i\leq j}B^{n_i}m_i=0$ and obtain

$$
\|Pm_j\|=\Big\|\sum_{i<j}B_U^{-(n_j-n_i)}Pm_i\Big\|\leq c\,\varrho^{\,n_j-n_{j-1}}\sum_{i<j}\|Pm_i\| .
$$

The left-hand side is a fixed positive number, and the right-hand side is smaller than this number if $n_j-n_{j-1}$ is large. Hence $l\neq0$
if the gaps are large enough.
:::

(sec-mi-ledrappier)=
## Mixing without mixing of order two

An action of $\mathbb{Z}^2$ can be mixing without being mixing of order $2$. The example is the set of the families of zeros and ones on the
lattice $\mathbb{Z}^2$ such that among the three numbers at the points $(a,b)$, $(a+1,b)$, and $(a,b+1)$ there is always an even number of
ones. Let $\mathbb{F}_2=\{0,1\}$ be the field with two elements, with the discrete topology. The product $\mathbb{F}_2^{\mathbb{Z}^2}$ is a
compact group.

:::{prf:theorem} Ledrappier's example
:label: thm-ledrappier-example

Let $X$ be the compact group

$$
X=\big\{x\in\mathbb{F}_2^{\mathbb{Z}^2}:x_{a,b}+x_{a+1,b}+x_{a,b+1}=0\text{ for all }(a,b)\in\mathbb{Z}^2\big\},
$$

let $\mu$ be its Haar measure with $\mu(X)=1$, and let $\mathbb{Z}^2$ act on $X$ by the shifts $(wx)_p=x_{p+w}$ for $p,w\in\mathbb{Z}^2$.
This action preserves $\mu$, and it is not mixing of order $2$.
:::

:::{prf:proof}
The equations define a closed subgroup of the product, and so $X$ is compact ({prf:ref}`prop-compact-sets`(2)). The shifts are continuous
automorphisms of the group $X$, and so they preserve $\mu$ ({prf:ref}`prop-haar-measure-compact-abelian`(3)).

Let $x\in X$. For every $n\in\mathbb{N}$ and $q=2^n$ we have

$$
x_{a,b}+x_{a+q,b}+x_{a,b+q}=0\qquad\text{for all }(a,b)\in\mathbb{Z}^2 .
$$

For $n=0$ this is the definition of $X$. If it holds for $q$, then the sum of the equations at the points $(a,b)$, $(a+q,b)$, and $(a,b+q)$
is the equation for $2q$ at the point $(a,b)$, because each of the numbers $x_{a+q,b}$, $x_{a,b+q}$, and $x_{a+q,b+q}$ occurs twice in this
sum.

Let $n\in\mathbb{N}$ and $q=2^n$. The map $\psi\colon X\to\mathbb{F}_2^2$ with $\psi(x)=(x_{0,0},x_{q,0})$ is a continuous homomorphism. We
show that it is surjective. For $c\in\{0,1,2\}$ let $y^c_{a,b}=0$ if $a+2b-c$ is divisible by $3$, and $y^c_{a,b}=1$ otherwise. The numbers
$a+2b$, $(a+1)+2b$, and $a+2(b+1)$ have three different remainders modulo $3$. So exactly one of the three values of $y^c$ at $(a,b)$,
$(a+1,b)$, and $(a,b+1)$ is $0$, and $y^c\in X$. Since $q$ is not divisible by $3$, there is $c\in\{1,2\}$ such that $q-c$ is divisible by
$3$. Then $\psi(y^0)=(0,1)$ and $\psi(y^c)=(1,0)$, and these two elements generate $\mathbb{F}_2^2$. By
{prf:ref}`prop-haar-measure-compact-abelian`(3) the image of $\mu$ under $\psi$ is the Haar measure of $\mathbb{F}_2^2$ with total mass $1$,
which has the value $\frac14$ at each of the four elements.

Let $A=\{x\in X:x_{0,0}=0\}$. This is the preimage of two elements under $\psi$, and so $\mu(A)=\frac12$. For $g_0=(0,0)$, $g_1=(q,0)$, and
$g_2=(0,q)$ the set $\bigcap_ig_i^{-1}(A)$ consists of the points $x\in X$ with $x_{0,0}=x_{q,0}=x_{0,q}=0$, and here the third equation
follows from the other two. So this set is $\psi^{-1}(\{(0,0)\})$, and

$$
\mu\Big(\bigcap_{i=0}^2g_i^{-1}(A)\Big)=\tfrac14\neq\tfrac18=\mu(A)^3 .
$$

The differences $g_i-g_j$ with $i\neq j$ lie outside every given finite subset of $\mathbb{Z}^2$ if $n$ is large. So the action is not
mixing of order $2$.
:::

That the action is mixing can be seen from the characters of the group $X$.

:::{prf:theorem} Ledrappier's example is mixing
:label: thm-ledrappier-example-is-mixing

The action of $\mathbb{Z}^2$ on the compact group $X$ of {prf:ref}`thm-ledrappier-example` is mixing for the Haar measure $\mu$.
:::

:::{prf:proof}
The compact group $X$ is metrizable ({prf:ref}`prop-countable-product-metric`).

Let $L=\mathbb{F}_2[u,u^{-1},v,v^{-1}]$ be the ring of the Laurent polynomials in two variables. The monomials $u^av^b$ with
$(a,b)\in\mathbb{Z}^2$ form a basis of $L$ over $\mathbb{F}_2$. So every $x\in\mathbb{F}_2^{\mathbb{Z}^2}$ defines a linear map
$\hat x\colon L\to\mathbb{F}_2$ with $\hat x(u^av^b)=x_{a,b}$, and every linear map $L\to\mathbb{F}_2$ has this form for exactly one $x$.
Let $I$ be the ideal of $L$ that is generated by $1+u+v$. It is spanned by the elements $u^av^b(1+u+v)$, and so $x\in X$ if and only if
$\hat x$ vanishes on $I$.

*Characters.* For $f\in L$ let $\chi_f\colon X\to\{1,-1\}$ be the function with $\chi_f(x)=(-1)^{\hat x(f)}$. It is continuous, because
$\hat x(f)$ depends on finitely many coordinates of $x$. We have $\chi_f(x+y)=\chi_f(x)\chi_f(y)$, $\chi_{f+g}=\chi_f\chi_g$, and
$\chi_f(wx)=\chi_{u^av^bf}(x)$ for $w=(a,b)\in\mathbb{Z}^2$. If $f\notin I$, then there is a linear map $L\to\mathbb{F}_2$ that vanishes on
$I$ and has the value $1$ at $f$ ({prf:ref}`prop-extension-of-linear-functionals`(2)), that is, there is $y\in X$ with $\chi_f(y)=-1$. Then
$\int\chi_f\,d\mu=\int\chi_f(x+y)\,d\mu(x)=-\int\chi_f\,d\mu$, and so

$$
\int\chi_f\,d\mu=\begin{cases}1&\text{if }f\in I,\\0&\text{if }f\notin I.\end{cases}
$$

*The ideal.* Let $\varphi\colon L\to\mathbb{F}_2(t)$ be the homomorphism of rings into the field of the rational functions in $t$ with
$\varphi(u)=t$ and $\varphi(v)=1+t$. It vanishes on $I$, since $1+t+(1+t)=0$. We show that $I$ is its kernel. Let $f\in L$ with
$\varphi(f)=0$. For suitable $m,n\in\mathbb{N}$ the element $u^mv^nf$ is a polynomial in $u$ and $v$. Modulo $I$ we have $v=1+u$, and so
$u^mv^nf$ is equal modulo $I$ to a polynomial $g(u)$ in $u$ alone. We have $g(t)=\varphi(u^mv^nf)=0$. Hence $g=0$ and $u^mv^nf\in I$, and
$f\in I$, because $u$ and $v$ are invertible in $L$.

*Mixing.* The functions $\chi_f$ with $f\in L$ are closed under multiplication, they include the constant function $1$, and they separate
the points of $X$. By the Stone–Weierstrass theorem ({prf:ref}`thm-stone-weierstrass-complex`) their linear combinations are dense in the
space of the continuous functions on $X$. Since $\mu$ is strictly positive ({prf:ref}`prop-haar-measure-properties`(1)), they are dense in
$L^2(\mu)$ ({prf:ref}`thm-density-continuous-functions`(1) and (3) and {prf:ref}`prop-continuous-functions-lebesgue-spaces`(1)). So by
{prf:ref}`prop-correlations-of-functions` it is enough to show for $f,g\in L$ that the integral of $\chi_f(x)\chi_g(wx)$ tends to
$\int\chi_f\,d\mu\int\chi_g\,d\mu$ along the cofinite filter on $\mathbb{Z}^2$. If $g\in I$, then $\chi_g=1$, and both numbers are
$\int\chi_f\,d\mu$. Let $g\notin I$. The product of the integrals is $0$. For $w=(a,b)$ the integral of $\chi_f(x)\chi_g(wx)$ is that of the
function $\chi_h$ with $h=f+u^av^bg$. It is different from $0$ only if $\varphi(h)=0$, that is, if $t^a(1+t)^b=\varphi(f)/\varphi(g)$. This
holds for at most one pair $(a,b)$, because $t$ and $1+t$ are two different irreducible polynomials, and so $t^a(1+t)^b=1$ only for $a=b=0$.
Hence the action is mixing.
:::

By {prf:ref}`thm-lower-orders-of-mixing-for-actions` the action in this example is not mixing of any order $k\geq2$.

(sec-mi-examples)=
## Examples

:::{prf:example} Maps that are mixing and maps that are not
:label: ex-mixing-and-nonmixing-maps

1. Let $T\colon X\to X$ preserve the measure $\mu$ of a probability space, and let $T^k$ be the identity map for some $k\geq1$. Then $T$ is
   mixing if and only if $\mu(A)\in\{0,1\}$ for every measurable set $A$. In particular the exchange of the two elements of a set with two
   elements is ergodic for the uniform measure, but not mixing.
1. Let $\lambda$ be the Haar measure of $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with $\lambda(\mathbb{T})=1$. No rotation $u\mapsto u+\alpha$ of
   $\mathbb{T}$ is mixing for $\lambda$, although the rotations by elements $\alpha$ of infinite order are ergodic.
1. For $n\in\mathbb{Z}$ with $|n|\geq2$ and $b\in\mathbb{T}$ the map $u\mapsto nu+b$ of $\mathbb{T}$ is mixing of every order for $\lambda$.
1. Let $\sigma$ be the shift on $\{0,1\}^{\mathbb{N}}$, let $0<p<q<1$, and let $\beta_p$ and $\beta_q$ be the product measures for which
   every coordinate is $1$ with the probability $p$ and with the probability $q$, respectively. The measure $\mu=\frac12(\beta_p+\beta_q)$
   is invariant under $\sigma$ and strictly positive. For all nonempty open sets $U$ and $V$ there is $m$ with
   $\sigma^n(U)\cap V\neq\emptyset$ for all $n\geq m$. But $\sigma$ is not ergodic for $\mu$, and so it is not mixing.
:::

:::{prf:proof}
(1) If $T$ is mixing, then so is the identity map $T^k$ ({prf:ref}`prop-powers-of-mixing-maps`), and $\mu(A)=\mu(A\cap A)=\mu(A)^2$. The
converse is {prf:ref}`prop-mixing-and-measures-with-two-values`(1). For the exchange of two points see {prf:ref}`ex-ergodic-maps`(2).

(2) The rotations are isometric maps for the metric of the circle, which is invariant under translations ({prf:ref}`prop-circle-metric`).
Since $\lambda$ is not a point mass, they are not mixing by {prf:ref}`thm-equicontinuous-actions-are-not-mixing`. If $\alpha$ has infinite
order, then its multiples are dense in $\mathbb{T}$ ({prf:ref}`thm-circle-dense-subgroups`), and the rotation is ergodic by
{prf:ref}`thm-ergodic-translations-of-compact-groups`.

(3) For $b=0$ this is {prf:ref}`thm-ergodic-toral-endomorphisms-are-mixing-of-every-order` for the matrix $(n)$. It is ergodic by
{prf:ref}`thm-ergodicity-and-orbits-of-characters`, because for $m\neq0$ the numbers $n^jm$ with $j\in\mathbb{N}$ are pairwise different. In
general let $c\in\mathbb{T}$ with $(n-1)c=-b$; such an element exists, because $n-1\neq0$. The translation $\varphi(u)=u+c$ preserves
$\lambda$, and $n\varphi(u)+b=nu+nc+b=nu+c=\varphi(nu)$. So the claim follows from {prf:ref}`thm-factors-and-higher-order-mixing`(1).

(4) The shift preserves $\beta_p$ and $\beta_q$ by {prf:ref}`prop-rules-for-infinite-products`(2). A nonempty open set contains the set of
all $x$ with $x_i=a_i$ for $i<l$, for some $l\in\mathbb{N}$ and some $a_0,\dots,a_{l-1}\in\{0,1\}$ ({prf:ref}`prop-product-topology`(2)).
This set has positive measure for $\beta_p$, and so $\mu$ is strictly positive. If $U$ contains this set, then
$\sigma^n(U)=\{0,1\}^{\mathbb{N}}$ for all $n\geq l$. The measures $\beta_p$ and $\beta_q$ are different. So $\mu$ is not an extreme point
of the set of the invariant probability measures, and it is not ergodic by {prf:ref}`thm-ergodic-measures-of-actions-are-extreme-points`. By
{prf:ref}`thm-mixing-implies-ergodicity` it is not mixing.
:::

That the shift in (4) and the maps $u\mapsto nu$ in (3) are topologically mixing is shown in {prf:ref}`ex-topologically-mixing-maps` without
a measure. The Gauss map of the interval $[0,1)$ is mixing for the Gauss measure ({prf:ref}`thm-mixing-of-the-gauss-map`).

% history

Hopf considered in 1932 a flow $(\varphi_t)$ that preserves a finite measure $m$ on a space $\Omega$, and the condition that the integral of
$f(\varphi_t(x))\,g(x)$ tends to $\int f\,dm\int g\,dm/m(\Omega)$ as $|t|\to\infty$ for all square integrable functions $f$ and $g$. He
relates it to a problem of Poincaré on the mixing of liquids: if a part of a liquid in a vessel is coloured, then in general the colour is
after a long time distributed nearly uniformly (p. 205 of {cite}`Hopf1932Transitivity`). The linear flows on the two-dimensional torus with
an irrational quotient of the two velocities do not satisfy the condition, although they are metrically transitive, that is, ergodic; Hopf
credits this remark to Poincaré. The condition implies that all maps $\varphi_t$ with $t\neq0$ are metrically transitive. Hopf could not
decide whether the converse holds. He proved that these maps are all metrically transitive if and only if the condition holds in the mean,
that is, if the absolute value of the difference between the integral and its expected limit has a mean over the times from $0$ to $T$ that
tends to $0$ as $|T|\to\infty$ (Theorem 1 and the text before it, p. 206 of {cite}`Hopf1932Transitivity`). In the same year Koopman and von
Neumann proved, for ergodic flows without angle variables, that is, for flows without nonconstant eigenfunctions, that
$m(\varphi_t(M)\cap N)$ tends to $m(M)\,m(N)/m(\Omega)$ if $t$ tends to infinity outside a set of times of density zero (Theorem I, p. 256
of {cite}`KoopmanVonNeumann1932`). For a map that preserves the measure of a probability space with a countable basis, the analogous
property is equivalent to weak mixing (Theorems 1.22 and 1.24, pp. 45–46 of {cite}`Walters1982`).

Halmos's lectures of 1956 define mixing for bijective maps that preserve a measure of total mass $1$, prove the equivalence with the
convergence of the integrals for pairs of functions in $L^2$, and show that the rotations of the circle are not mixing (pp. 36–37 of
{cite}`Halmos1956`). They also prove that the ergodic automorphisms of compact abelian groups are mixing (pp. 53–54 of {cite}`Halmos1956`).
Walters's book has these results for maps that need not be bijective. It shows that ergodicity and the two kinds of mixing can be tested on
a semi-algebra that generates the $\sigma$-algebra (Theorem 1.17, p. 41 of {cite}`Walters1982`), and that it is enough to consider the
integrals with $f=g$ (Theorem 1.23, pp. 45–46 of {cite}`Walters1982`). For the endomorphisms of a compact group ergodicity and mixing are
equivalent; the proof is given for abelian groups (Theorem 1.28, p. 50 of {cite}`Walters1982`). The criterion with single sets of
{prf:ref}`cor-mixing-maps-and-single-sets` is in the book of Eisner, Farkas, Haase, and Nagel (Theorem 9.4, p. 164 of
{cite}`EisnerFarkasHaaseNagel2015`).

For groups the notion was also studied by means of unitary representations. Bergelson and Rosenblatt call a continuous unitary
representation of a $\sigma$-compact locally compact group on a separable Hilbert space of infinite dimension strongly mixing if its
coefficient functions vanish at infinity (Definition 1.1, p. 66 of {cite}`BergelsonRosenblatt1988`). Kerr and Li define mixing for the
actions of countable infinite groups by the condition that $\mu(sA\cap B)-\mu(A)\mu(B)$ vanishes at infinity on the group for all measurable
sets $A$ and $B$. They prove that it is equivalent to the same condition on the coefficient functions of the unitary representation on the
orthogonal complement of the constant functions (Definitions 2.11 and 2.12 and Proposition 2.14, pp. 26–27 of {cite}`KerrLi2016`).

Mixing of higher order was introduced by Rokhlin in 1949, in the search for invariants that distinguish maps with the same spectrum (pp.
614–615 of {cite}`Ryzhikov2026`). His paper proves that every continuous ergodic endomorphism of a compact commutative group onto itself is
mixing of all orders (p. 334 of {cite}`Rokhlin1949`). A list of unsolved problems in Halmos's lectures repeats the definition, with $k+1$
sets for the order $k$, and asks whether every mixing map is mixing of order $2$; the maps are bijective there (no. 10, pp. 98–99 of
{cite}`Halmos1956`). According to a survey by de la Rue the question is Rokhlin's own. The survey adds that Rokhlin numbers the orders as it
is done here, while most authors count the sets, so that they call the usual mixing property twofold mixing (p. 162 of {cite}`delaRue2023`).
For actions of $\mathbb{Z}^2$ the answer is negative, as Ledrappier showed in 1978. His example is the action by shifts on the compact group
of the families of zeros and ones on $\mathbb{Z}^2$ in which the number at each point is the sum modulo $2$ of the numbers at its four
neighbours. He proved that this action has Lebesgue spectrum, so that it is mixing, and he stated that its entropy is $0$. The same
equations hold with the four points at the distance $2^n$ in the directions of the axes, for every $n$, and he deduced from this that the
action is not mixing of all orders (pp. A561–A562 of {cite}`Ledrappier1978`). Kitchens and Schmidt note that it is not mixing of order $4$
(Example 12.2(7), p. 733 of {cite}`KitchensSchmidt1989`). The example of {prf:ref}`thm-ledrappier-example`, in which the equations have
three terms instead of five, bears Ledrappier's name, but it is not in this note. Kitchens and Schmidt ascribe it to the note as well
(Example 12.2(8), p. 733 of {cite}`KitchensSchmidt1989`), and so do de la Rue, who describes it with the sketch of a proof (Section 1.2 of
{cite}`delaRue2006`), and Bergelson and Zelada, who also define mixing of higher order for the actions of countable abelian groups (p. 2 of
{cite}`BergelsonZelada2024`).

For a single map the question is called open in the survey of de la Rue, which was published in 2019 and again in 2023 (pp. 149 and 162 of
{cite}`delaRue2023`), and in a paper of Ryzhikov of February 2026 (p. 614 of {cite}`Ryzhikov2026`). For some classes of bijective maps of
standard Borel spaces mixing is known to imply mixing of every order. One class consists of the maps with purely singular spectrum, by a
theorem of Host (Theorem 1, p. 290 of {cite}`Host1991`). Another one consists of the maps of finite rank: de la Rue reports that Kalikow
treated the maps of rank one in 1984 and that Ryzhikov extended his result in 1993 (Theorem 14 and Corollary 2, p. 163 of
{cite}`delaRue2023`). A preprint of OpenAI dated 23 September 2026 claims a positive answer to the question for every mixing map of a
probability space, bijective or not (Theorem 1.1, p. 2, and Corollary 8.1, p. 38 of {cite}`OpenAI2026Rokhlin`). The proof in this preprint
was not checked for this page, and nothing on this page depends on it.

% formalisation-note

The formalisation links on this page point to Tau Ceti, except the one for the ergodicity of the rotations in
{prf:ref}`ex-mixing-and-nonmixing-maps`(2), which leads to the file `Mathlib/Dynamics/Ergodic/AddCircleAdd.lean` of Mathlib (by Yury
Kudryashov). Mathlib has no definition of mixing. The definitions and most of the theorems are in the directory `TauCeti/Dynamics/Ergodic`:
mixing along a filter in `Action/Mixing.lean`, its form for square integrable functions in `Action/Mixing/L2.lean`, mixing of higher order
for maps in `MixingOfOrder.lean` and for groups in `Action/Mixing/Order.lean`, factors in `Factor/Mixing.lean`, and the endomorphisms of
tori in `ToralEndomorphism/Mixing.lean`. The limits of correlations of several sets are in
`TauCeti/MeasureTheory/Measure/CorrelationApproximation.lean` (all by the Tau Ceti contributors). There the generating family is a ring of
sets, and {prf:ref}`lem-correlations-on-a-pi-system` has a $\pi$-system. Mixing along a filter is defined there for every type that acts,
without a multiplication, and for every measure, and the invariance of the measure is not a part of the definition. Mixing along the inverse
elements, the criterion with single sets, the powers of mixing maps, the theorems on closed subgroups and on equicontinuous actions, the
consequence for open sets, the equivalence of mixing and mixing of order $1$ for actions, the comparison of a map with an action of
$\mathbb{Z}$ for the higher orders, and the mixing of every order of the ergodic toral endomorphisms are not in these files. Examples are in
the directory `TauCeti/Examples/Dynamics/Ergodic/Mixing`. Its file `Ledrappier.lean` has {prf:ref}`thm-ledrappier-example`, and the proof of
this theorem here, with the points of period $3$, is the one in that file. {prf:ref}`thm-ledrappier-example-is-mixing` is not there.
