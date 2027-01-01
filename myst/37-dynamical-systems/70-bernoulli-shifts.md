(sec-bernoulli-shifts)=
# Bernoulli shifts

A Bernoulli shift is the map that moves every sequence of letters by one place, together with the measure for which the letters are chosen
independently of each other and with the same law. For example, toss a coin again and again and write the results as a sequence of zeros and
ones. The shift removes the first result, and what remains is again a sequence of tosses of the coin. Events that concern different tosses
are independent, and so the shift is mixing of every order. In place of the times of the tosses one can take the elements of a group, or the
points of a set on which a group acts. The group then acts on the families of letters that are indexed by this set. Unless every event that
concerns a single letter has the probability $0$ or $1$, the orbits and stabilisers of the group in the set decide whether this action is
ergodic or mixing.

This page contains, as its main results, the theorems that Bernoulli shifts are mixing ({prf:ref}`thm-bernoulli-shifts-are-mixing`), hence
ergodic ({prf:ref}`cor-bernoulli-shifts-are-ergodic`), and mixing of every order
({prf:ref}`cor-bernoulli-shifts-are-mixing-of-every-order`); that the Bernoulli action of a group is mixing, and ergodic if the group is
infinite ({prf:ref}`thm-bernoulli-actions-are-mixing`); and that, if the law of the letters takes a value other than $0$ and $1$, a
generalised Bernoulli action is ergodic if and only if all orbits in the index set are infinite, and mixing if and only if all stabilisers
are finite ({prf:ref}`cor-orbits-stabilisers-and-bernoulli-actions`).

It also contains the definition of Bernoulli shifts and Bernoulli actions ({prf:ref}`def-bernoulli-shift`); the invariance of the product
measures ({prf:ref}`prop-reindexing-and-product-measures`); a condition on the reindexing maps under which an action is mixing along a
filter ({prf:ref}`thm-mixing-of-reindexing-actions`), and its necessity for laws that are not trivial
({prf:ref}`prop-reindexing-actions-that-are-not-mixing`); a condition under which such an action is ergodic
({prf:ref}`thm-ergodicity-of-reindexing-actions`); the ergodicity of the shift for every invariant measure with independent coordinates
({prf:ref}`prop-shifts-with-independent-coordinates`); mixing of every order for the maps $x\mapsto x\circ\vartheta$ with an injective map
$\vartheta$ without periodic points ({prf:ref}`thm-reindexing-maps-are-mixing-of-every-order`), and the necessity of this condition for laws
that are not trivial ({prf:ref}`cor-reindexing-maps-and-periodic-points`); mixing of every order for actions of topological groups
({prf:ref}`thm-reindexing-actions-are-mixing-of-every-order`); generalised Bernoulli actions with finite stabilisers
({prf:ref}`thm-generalised-bernoulli-actions-with-finite-stabilisers`); Neumann's lemma on groups that move finite sets
({prf:ref}`lem-moving-finite-sets`) and the ergodicity that follows from this property
({prf:ref}`thm-ergodic-generalised-bernoulli-actions`); the powers of a Bernoulli shift ({prf:ref}`prop-blocks-of-letters`); the shift of
sequences with independent blocks ({prf:ref}`thm-independent-blocks-and-the-shift`); and examples ({prf:ref}`ex-paired-letters`,
{prf:ref}`ex-paired-letters-and-mixing`, and {prf:ref}`ex-generalised-bernoulli-actions`).

**Conventions.** On this page $(A,\mathcal{A},\nu)$ is a probability space, whose elements are called letters. For a set $I$ let $A^I$ be
the set of all families $x=(x_i)_{i\in I}$ of letters, with the product $\sigma$-algebra ({prf:ref}`def-product-sigma-algebra`), and let
$\nu^I=\bigotimes_{i\in I}\nu$ be the product measure ({prf:ref}`thm-infinite-product-measures`). A *cylinder set* is a measurable box, that
is, a set $\{x\in A^I:x_i\in B_i\text{ for all }i\in J\}$ with a finite set $J\subseteq I$ and sets $B_i\in\mathcal{A}$; its measure is
$\prod_{i\in J}\nu(B_i)$. We say that the law $\nu$ is *trivial* if $\nu(B)\in\{0,1\}$ for every $B\in\mathcal{A}$. We have
$\mathbb{N}=\{0,1,2,\dots\}$, and the shift of $A^{\mathbb{N}}$ and of $A^{\mathbb{Z}}$ is the map $\sigma$ with $(\sigma x)_n=x_{n+1}$.
Mixing is as in {prf:ref}`def-mixing-action`. A group for which no topology is given is regarded as a discrete group.

(sec-ber-definition)=
## Definition

:::{prf:definition} Bernoulli shifts and Bernoulli actions
:label: def-bernoulli-shift

1. The *one-sided Bernoulli shift* with the base $(A,\nu)$ is the shift $\sigma$ of $A^{\mathbb{N}}$ with the measure $\nu^{\mathbb{N}}$,
   and the *two-sided Bernoulli shift* with this base is the shift $\sigma$ of $A^{\mathbb{Z}}$ with the measure $\nu^{\mathbb{Z}}$.
1. Let $S$ be a semigroup, let $I$ be a set, and for $s\in S$ let $\vartheta_s\colon I\to I$ be an injective map, such that
   $\vartheta_{st}=\vartheta_t\circ\vartheta_s$ for all $s,t\in S$. If $S$ is a monoid with the identity element $e$, let $\vartheta_e$ be
   the identity map. Then

   $$
   (sx)_i=x_{\vartheta_s(i)}\qquad(s\in S,\ x\in A^I,\ i\in I)
   $$

   defines an action of $S$ on $A^I$, the action *by the reindexing maps* $\vartheta_s$.
1. Let a group $\Gamma$ act on a set $I$. The *generalised Bernoulli action* of $\Gamma$ on $A^I$ is the action by the reindexing maps
   $\vartheta_g(i)=g^{-1}i$, that is, $(gx)_i=x_{g^{-1}i}$, with the measure $\nu^I$. If $I=\Gamma$ with the action by left translations, it
   is called the *Bernoulli action* of $\Gamma$ with the base $(A,\nu)$.
:::

In (2) we have $(s(tx))_i=(tx)_{\vartheta_s(i)}=x_{\vartheta_t(\vartheta_s(i))}=((st)x)_i$, so that this is an action. In (3) the condition
holds since $(gh)^{-1}i=h^{-1}(g^{-1}i)$. The iterates of the shift are given by the action of the additive monoid $\mathbb{N}$ with
$\vartheta_n(i)=i+n$ on $I=\mathbb{N}$ and on $I=\mathbb{Z}$. For a group $\Gamma$ the action on $A^\Gamma$ in (3) is the one of
{prf:ref}`prop-powers-of-shift-maps`(2), where the letters form a topological space, and for $\Gamma=\mathbb{Z}$ the element $n$ acts as
$\sigma^{-n}$.

Up to null sets, the one-sided Bernoulli shift for a fair coin is the doubling map of the circle
({prf:ref}`cor-doubling-map-and-bernoulli-shift`). The entropy of the Bernoulli shifts is computed on
[](#sec-entropy-of-bernoulli-and-markov-shifts). For the classification of the two-sided ones by their entropy compare
{prf:ref}`thm-ornstein`.

:::{prf:proposition} Reindexing and product measures
:label: prop-reindexing-and-product-measures

Let $(X_j,\mathcal{X}_j,\mu_j)_{j\in J}$ be a family of probability spaces, and let $\vartheta\colon I\to J$ be an injective map. The map
$x\mapsto(x_{\vartheta(i)})_{i\in I}$ from $\prod_{j\in J}X_j$ to $\prod_{i\in I}X_{\vartheta(i)}$ is measure-preserving for the measures
$\bigotimes_{j\in J}\mu_j$ and $\bigotimes_{i\in I}\mu_{\vartheta(i)}$.
:::

:::{prf:proof}
Let $\Theta$ be the map, and let $\mu=\bigotimes_j\mu_j$. The coordinates of $\Theta$ are measurable, and so is $\Theta$. Let $L\subseteq I$
be finite, and let $B_i\in\mathcal{X}_{\vartheta(i)}$ for $i\in L$. Since $\vartheta$ is injective, the indices $\vartheta(i)$ with $i\in L$
are different, and

$$
\mu\big(\{x:x_{\vartheta(i)}\in B_i\text{ for all }i\in L\}\big)=\prod_{i\in L}\mu_{\vartheta(i)}(B_i) .
$$

So the image measure $\Theta_{*}\mu$ has the property that characterises $\bigotimes_{i\in I}\mu_{\vartheta(i)}$ in
{prf:ref}`thm-infinite-product-measures`.
:::

In particular the shifts and the actions in {prf:ref}`def-bernoulli-shift` preserve the product measures. It is necessary here that the map
of the indices is injective. If $\vartheta(i)=\vartheta(i')$ for two different indices $i,i'\in I$, then $x\mapsto x\circ\vartheta$ does not
take $\nu^J$ to $\nu^I$, unless $\nu$ is trivial: for $B\in\mathcal{A}$ with $0<\nu(B)<1$ the set $\{y\in A^I:y_i\in B,\ y_{i'}\notin B\}$
has the measure $\nu(B)(1-\nu(B))>0$, and its preimage is empty.

(sec-ber-mixing)=
## Mixing and ergodicity of Bernoulli shifts

If an element $s$ moves the finite set of the indices on which one event depends away from the indices of another event, then the two events
become independent. All theorems on mixing on this page rest on this observation.

:::{prf:theorem} A condition for mixing by reindexing maps
:label: thm-mixing-of-reindexing-actions

Let a semigroup $S$ act on $A^I$ by injective reindexing maps $\vartheta_s\colon I\to I$, and let $\mathcal{F}$ be a filter on $S$ such that
$\{s\in S:\vartheta_s(j)\neq i\}\in\mathcal{F}$ for all $i,j\in I$. Then the action is mixing along $\mathcal{F}$ for $\nu^I$.
:::

:::{prf:proof}
The action preserves $\nu^I$ by {prf:ref}`prop-reindexing-and-product-measures`. The cylinder sets form a $\pi$-system that generates the
product $\sigma$-algebra. Let

$$
C=\{x:x_i\in B_i\text{ for all }i\in J\}\qquad\text{and}\qquad D=\{x:x_j\in D_j\text{ for all }j\in L\}
$$

be cylinder sets with finite sets $J,L\subseteq I$. Then $s^{-1}(D)=\{x:x_{\vartheta_s(j)}\in D_j\text{ for all }j\in L\}$ for $s\in S$. The
set $M$ of the elements $s$ with $\vartheta_s(L)\cap J=\varnothing$ is the intersection of the finitely many sets
$\{s:\vartheta_s(j)\neq i\}$ with $i\in J$ and $j\in L$, and so $M\in\mathcal{F}$. For $s\in M$ the indices $i\in J$ and $\vartheta_s(j)$
with $j\in L$ are all different, and hence

$$
\nu^I\big(C\cap s^{-1}(D)\big)=\prod_{i\in J}\nu(B_i)\prod_{j\in L}\nu(D_j)=\nu^I(C)\,\nu^I(D) .
$$

So the action is mixing along $\mathcal{F}$ by {prf:ref}`thm-mixing-on-a-generating-pi-system`.
:::

The condition on the filter says that every point of $I$ is finally moved away from every given point of $I$, also from its own place. It is
necessary, except for trivial laws.

:::{prf:proposition} Necessity of the condition for mixing
:label: prop-reindexing-actions-that-are-not-mixing

Let a semigroup $S$ act on $A^I$ by injective reindexing maps $\vartheta_s\colon I\to I$, let $\mathcal{F}$ be a filter on $S$, and suppose
that $0<\nu(B)<1$ for some $B\in\mathcal{A}$. If the action is mixing along $\mathcal{F}$ for $\nu^I$, then
$\{s\in S:\vartheta_s(j)\neq i\}\in\mathcal{F}$ for all $i,j\in I$.
:::

:::{prf:proof}
Let $b=\nu(B)$, let $i,j\in I$, and let $C_l=\{x\in A^I:x_l\in B\}$ for $l\in I$. Then $s^{-1}(C_j)=C_{\vartheta_s(j)}$. If
$\vartheta_s(j)=i$, then $\nu^I(C_i\cap s^{-1}(C_j))=b$, and this differs from $\nu^I(C_i)\,\nu^I(C_j)=b^2$ by the positive number
$\delta=b-b^2$. By hypothesis the set of the elements $s$ for which the difference has an absolute value less than $\delta$ belongs to
$\mathcal{F}$. It is contained in $\{s:\vartheta_s(j)\neq i\}$.
:::

For ergodicity it is enough that every finite set of indices is moved off every other one by some element of $S$.

:::{prf:theorem} Ergodicity of actions by reindexing maps
:label: thm-ergodicity-of-reindexing-actions

Let a semigroup $S$ act on $A^I$ by injective reindexing maps $\vartheta_s\colon I\to I$ such that for all finite sets $J,L\subseteq I$
there is $s\in S$ with $\vartheta_s(J)\cap L=\varnothing$. Then the action of $S$ on $A^I$ is ergodic for $\nu^I$, and the action
$s(x,y)=(sx,sy)$ of $S$ on $A^I\times A^I$ is ergodic for $\nu^I\otimes\nu^I$.
:::

:::{prf:proof}
For finite sets $J,L\subseteq I$ let $M_{J,L}=\{s\in S:\vartheta_s(J)\cap L=\varnothing\}$. By hypothesis these sets are not empty. The
intersection $M_{J,L}\cap M_{J',L'}$ contains $M_{J\cup J',L\cup L'}$. So the sets that contain a set $M_{J,L}$ form a proper filter
$\mathcal{F}$ on $S$. For $i,j\in I$ the set $\{s:\vartheta_s(j)\neq i\}=M_{\{j\},\{i\}}$ belongs to $\mathcal{F}$. By
{prf:ref}`thm-mixing-of-reindexing-actions` the action is mixing along $\mathcal{F}$, and the claims follow from
{prf:ref}`thm-mixing-implies-ergodicity` and {prf:ref}`cor-diagonal-action-of-a-mixing-action`.
:::

:::{prf:theorem} Bernoulli shifts are mixing
:label: thm-bernoulli-shifts-are-mixing

For every probability space $(A,\mathcal{A},\nu)$ the one-sided and the two-sided Bernoulli shift with the base $(A,\nu)$ are mixing.
:::

:::{prf:proof}
The iterates $\sigma^n$ act by the reindexing maps $\vartheta_n(i)=i+n$. For given $i$ and $j$ we have $\vartheta_n(j)=i$ for at most one
$n\in\mathbb{N}$. So the claim is {prf:ref}`thm-mixing-of-reindexing-actions` for $S=\mathbb{N}$ and the cofinite filter.
:::

:::{prf:corollary} Bernoulli shifts are ergodic
:label: cor-bernoulli-shifts-are-ergodic

The one-sided and the two-sided Bernoulli shift with an arbitrary base are ergodic.
:::

:::{prf:proof}
They are mixing by {prf:ref}`thm-bernoulli-shifts-are-mixing`, and so they are ergodic by {prf:ref}`thm-mixing-implies-ergodicity`, applied
to the action of $\mathbb{N}$ by the iterates, and {prf:ref}`thm-ergodic-maps-as-actions`.
:::

By {prf:ref}`prop-powers-of-mixing-maps` and {prf:ref}`prop-mixing-in-both-directions`(3) the powers $\sigma^k$ with $k\geq1$, and for the
two-sided shift also those with $k\leq-1$, are mixing and hence ergodic. The ergodicity of the one-sided shift can also be deduced from
Kolmogorov's zero-one law ({prf:ref}`thm-kolmogorov-zero-one`): if $E$ is measurable and $\sigma^{-1}(E)=E$, then $E=\sigma^{-n}(E)$ belongs
for every $n\in\mathbb{N}$ to the $\sigma$-algebra that is generated by the coordinates $x_m$ with $m\geq n$, and so $E$ is a tail event of
the independent sequence of the coordinates. If $A$ is a topological space, then the shifts of $A^{\mathbb{N}}$ and $A^{\mathbb{Z}}$ are
also topologically mixing ({prf:ref}`ex-topologically-mixing-maps`(2)).

Among the invariant measures of the one-sided shift, the product measures $\nu^{\mathbb{N}}$ are those for which the coordinates are
independent.

:::{prf:proposition} Invariant measures with independent coordinates
:label: prop-shifts-with-independent-coordinates

Let $m$ be a probability measure on $A^{\mathbb{N}}$ that is invariant under the shift $\sigma$ and for which the coordinate maps
$x\mapsto x_n$ with $n\in\mathbb{N}$ are independent. Then $\sigma$ is ergodic for $m$.
:::

:::{prf:proof}
Let $\nu_0$ be the image of $m$ under $x\mapsto x_0$. Since $x_n=(\sigma^nx)_0$ and $\sigma^n$ preserves $m$, the image of $m$ under every
coordinate map is $\nu_0$. The coordinates are independent, and so $m=\nu_0^{\mathbb{N}}$ by
{prf:ref}`thm-independent-variables-and-products`(1), applied to the family of the coordinates. The claim is
{prf:ref}`cor-bernoulli-shifts-are-ergodic` for the base $(A,\nu_0)$.
:::

The proof shows that $m=\nu_0^{\mathbb{N}}$. So $\sigma$ is even mixing of every order for $m$
({prf:ref}`cor-bernoulli-shifts-are-mixing-of-every-order`). The same argument applies to the measures on $A^{\mathbb{Z}}$ that are
invariant under the shift and for which the coordinates are independent.

(sec-ber-every-order)=
## Mixing of every order

The same argument works for more than two events. It is given first for the iterates of one map and in the next section for groups. A map
$\vartheta\colon I\to I$ gives the map $x\mapsto x\circ\vartheta$ of $A^I$, whose iterates are the maps $x\mapsto x\circ\vartheta^n$.
Periodic points are as in {prf:ref}`def-periodic-point`.

:::{prf:theorem} Reindexing maps are mixing of every order
:label: thm-reindexing-maps-are-mixing-of-every-order

Let $\vartheta\colon I\to I$ be an injective map without periodic points. Then the map $x\mapsto x\circ\vartheta$ of $A^I$ is mixing of
every order for $\nu^I$.
:::

:::{prf:proof}
Let $T(x)=x\circ\vartheta$. This map preserves $\nu^I$ by {prf:ref}`prop-reindexing-and-product-measures`. Let $k\in\mathbb{N}$. We apply
{prf:ref}`lem-correlations-on-a-pi-system` to the $\pi$-system of the cylinder sets, which contains $A^I$, to the set $\Lambda$ of the
sequences $\lambda=(n_1,\dots,n_k)$ of natural numbers with $n_1\leq\dots\leq n_k$, to the filter on $\Lambda$ that is generated by the sets
$\{n_1\geq N,\ n_{i+1}-n_i\geq N\text{ for }1\leq i<k\}$ with $N\in\mathbb{N}$, and to the maps $T_{\lambda,i}=T^{n_i}$ with $n_0=0$. So it
is enough to consider cylinder sets $A_0,\dots,A_k$. They can be written with the same finite set $J$ of indices,

$$
A_i=\{x:x_j\in B_{i,j}\text{ for all }j\in J\},
$$

and then $T^{-n_i}(A_i)=\{x:x_{\vartheta^{n_i}(j)}\in B_{i,j}\text{ for all }j\in J\}$. For $a,b\in J$ there is at most one $n\in\mathbb{N}$
with $\vartheta^n(b)=a$. For if $\vartheta^n(b)=\vartheta^m(b)$ with $n<m$, then $b=\vartheta^{m-n}(b)$, because $\vartheta^n$ is injective,
and $b$ is a periodic point. So there is $N\geq1$ with $\vartheta^n(b)\neq a$ for all $n\geq N$ and $a,b\in J$. Let $n_1\geq N$ and
$n_{i+1}-n_i\geq N$ for $1\leq i<k$. If $\vartheta^{n_i}(a)=\vartheta^{n_l}(b)$ with $i<l$ and $a,b\in J$, then $a=\vartheta^{n_l-n_i}(b)$
and $n_l-n_i\geq N$, which is impossible. So the indices $\vartheta^{n_i}(j)$ with $0\leq i\leq k$ and $j\in J$ are all different, and

$$
\nu^I\Big(\bigcap_{i=0}^kT^{-n_i}(A_i)\Big)=\prod_{i=0}^k\prod_{j\in J}\nu(B_{i,j})=\prod_{i=0}^k\nu^I(A_i) .
$$

Hence the relation of the lemma holds for cylinder sets.
:::

If the law $\nu$ is not trivial, the condition on $\vartheta$ is also necessary, even for ergodicity.

:::{prf:corollary} Periodic points of the reindexing map
:label: cor-reindexing-maps-and-periodic-points

Let $\vartheta\colon I\to I$ be an injective map, and suppose that $0<\nu(B)<1$ for some $B\in\mathcal{A}$. For the map
$T(x)=x\circ\vartheta$ of $A^I$ and the measure $\nu^I$ the following are equivalent:

- (a) $\vartheta$ has no periodic points;
- (b) $T$ is mixing of every order;
- (c) $T$ is mixing;
- (d) $T$ is ergodic.
:::

:::{prf:proof}
The map $T$ preserves $\nu^I$ ({prf:ref}`prop-reindexing-and-product-measures`). {prf:ref}`thm-reindexing-maps-are-mixing-of-every-order`
shows that (a) implies (b), and (b) implies (c) by {prf:ref}`prop-mixing-of-order-zero-and-one`. If $T$ is mixing, then it is ergodic by
{prf:ref}`thm-mixing-implies-ergodicity`, applied to the action of $\mathbb{N}$ by the iterates, and {prf:ref}`thm-ergodic-maps-as-actions`.

Let $i\in I$ be a periodic point of $\vartheta$ with the minimal period $p\geq1$. The points $\vartheta^n(i)$ with $0\leq n<p$ are
different: if $\vartheta^n(i)=\vartheta^m(i)$ with $n<m<p$, then $i=\vartheta^{m-n}(i)$, because $\vartheta^n$ is injective, and this
contradicts the choice of $p$. Let $E$ be the set of the points $x\in A^I$ with $x_{\vartheta^n(i)}\in B$ for $0\leq n<p$. The preimage
$T^{-1}(E)$ consists of the points $x$ with $x_{\vartheta^{n+1}(i)}\in B$ for $0\leq n<p$, and so it is equal to $E$, since
$\vartheta^p(i)=i$. The measure $\nu(B)^p$ of $E$ is neither $0$ nor $1$. So $T$ is not ergodic, and (d) implies (a).
:::

:::{prf:corollary} Bernoulli shifts are mixing of every order
:label: cor-bernoulli-shifts-are-mixing-of-every-order

The one-sided and the two-sided Bernoulli shift with an arbitrary base are mixing of every order.
:::

:::{prf:proof}
The map $n\mapsto n+1$ is injective and has no periodic points, on $\mathbb{N}$ and on $\mathbb{Z}$. So this is
{prf:ref}`thm-reindexing-maps-are-mixing-of-every-order`.
:::

(sec-ber-groups)=
## Bernoulli actions of groups

:::{prf:theorem} Bernoulli actions are mixing
:label: thm-bernoulli-actions-are-mixing

The Bernoulli action of a group $\Gamma$ on $A^\Gamma$ is mixing for $\nu^\Gamma$. If $\Gamma$ is infinite, it is ergodic.
:::

:::{prf:proof}
For $h,h'\in\Gamma$ there is exactly one $g\in\Gamma$ with $g^{-1}h=h'$. So {prf:ref}`thm-mixing-of-reindexing-actions` applies to the
cofinite filter on $\Gamma$. If $\Gamma$ is infinite, this filter is proper, and the action is ergodic by
{prf:ref}`thm-mixing-implies-ergodicity`.
:::

There is a similar statement for cancellative semigroups, that is, for semigroups $S$ in which each of the equations $sr=tr$ and $rs=rt$
implies $s=t$. For such a semigroup $(sx)_r=x_{rs}$ defines an action of $S$ on $A^S$ by the injective reindexing maps $\vartheta_s(r)=rs$.
For given $r$ and $r'$ there is at most one $s$ with $rs=r'$, and so this action is mixing along the cofinite filter by
{prf:ref}`thm-mixing-of-reindexing-actions`, and ergodic if $S$ is infinite.

For a group that acts on another set the same argument leads to the stabilisers $\Gamma_i=\{g\in\Gamma:gi=i\}$.

:::{prf:theorem} Finite stabilisers and mixing
:label: thm-generalised-bernoulli-actions-with-finite-stabilisers

Let a group $\Gamma$ act on a set $I$ such that all stabilisers are finite. Then the generalised Bernoulli action of $\Gamma$ on $A^I$ is
mixing for $\nu^I$.
:::

:::{prf:proof}
Let $i,j\in I$. The set of the elements $g$ with $g^{-1}j=i$, that is, $gi=j$, is empty, or it is a left coset $g_0\Gamma_i$. So it is
finite, and {prf:ref}`thm-mixing-of-reindexing-actions` applies to the cofinite filter.
:::

For ergodicity less is needed. By {prf:ref}`thm-ergodicity-of-reindexing-actions` it is enough that for every two finite sets of indices
some element moves the first set off the second one, and for a group this is a condition on the orbits.

:::{prf:lemma} Neumann's lemma on moving finite sets
:label: lem-moving-finite-sets

Let a group $\Gamma$ act on a set $I$. The following are equivalent:

- (a) all orbits of $\Gamma$ in $I$ are infinite;
- (b) for all finite sets $J,L\subseteq I$ there is $g\in\Gamma$ with $gJ\cap L=\varnothing$.
:::

:::{prf:proof}
If $O$ is a finite orbit, then (b) fails for $J=L=O$, because $gO=O$ is not empty. Conversely suppose that (b) fails for the finite sets $J$
and $L$. In the real Hilbert space $\ell^2(I)$ let $K$ be the closure of the convex hull of the indicator functions $1_{gJ}$ with
$g\in\Gamma$. We have $\langle1_{gJ},1_L\rangle=|gJ\cap L|\geq1$ for all $g$, and so $\langle v,1_L\rangle\geq1$ for all $v\in K$, because
the inner product is continuous ({prf:ref}`prop-inner-product-norm`). In particular $0\notin K$. Let $v$ be the element of $K$ with the
smallest norm ({prf:ref}`thm-closed-convex-projection`(1) for $f=0$). For $g\in\Gamma$ the map $U_g\colon\ell^2(I)\to\ell^2(I)$ with
$(U_gw)(i)=w(g^{-1}i)$ is linear and isometric, and $U_g1_{hJ}=1_{ghJ}$. So $U_g(K)\subseteq K$, and $U_gv$ is an element of $K$ with the
same norm as $v$. Hence $U_gv=v$, since the element of the smallest norm is unique, and $v$ is constant on every orbit. Because $v\neq0$,
there is $i\in I$ with $v(i)\neq0$. The sum of $|v(j)|^2$ over the orbit of $i$ is finite, and all its terms are equal to $|v(i)|^2>0$. So
this orbit is finite.
:::

:::{prf:theorem} Ergodic generalised Bernoulli actions
:label: thm-ergodic-generalised-bernoulli-actions

Let a group $\Gamma$ act on a set $I$ such that for all finite sets $J,L\subseteq I$ there is $g\in\Gamma$ with $gJ\cap L=\varnothing$. Then
the generalised Bernoulli action of $\Gamma$ on $A^I$ is ergodic for $\nu^I$, and the action $g(x,y)=(gx,gy)$ of $\Gamma$ on $A^I\times A^I$
is ergodic for $\nu^I\otimes\nu^I$.
:::

:::{prf:proof}
This is {prf:ref}`thm-ergodicity-of-reindexing-actions` for the maps $\vartheta_g(i)=g^{-1}i$: for finite sets $J,L\subseteq I$ there is
$g\in\Gamma$ with $gL\cap J=\varnothing$, and this is equivalent to $g^{-1}J\cap L=\varnothing$.
:::

:::{prf:corollary} Orbits, stabilisers, and generalised Bernoulli actions
:label: cor-orbits-stabilisers-and-bernoulli-actions

Let a group $\Gamma$ act on a set $I$, and suppose that $0<\nu(B)<1$ for some $B\in\mathcal{A}$.

1. The following are equivalent: the generalised Bernoulli action of $\Gamma$ on $A^I$ is ergodic for $\nu^I$; the action $g(x,y)=(gx,gy)$
   on $A^I\times A^I$ is ergodic for $\nu^I\otimes\nu^I$; all orbits of $\Gamma$ in $I$ are infinite.
1. The generalised Bernoulli action of $\Gamma$ on $A^I$ is mixing for $\nu^I$ if and only if all stabilisers are finite.
:::

:::{prf:proof}
(1) If all orbits are infinite, then both actions are ergodic by {prf:ref}`lem-moving-finite-sets` and
{prf:ref}`thm-ergodic-generalised-bernoulli-actions`. If the action on the product is ergodic, then so is the action on $A^I$, by
{prf:ref}`prop-factors-of-ergodic-actions`(1) for a projection. Now let $O$ be a finite orbit. The set $E$ of the points $x\in A^I$ with
$x_i\in B$ for all $i\in O$ is invariant under $\Gamma$, because the elements of $\Gamma$ permute $O$. Its measure $\nu(B)^{|O|}$ is neither
$0$ nor $1$, and so the action on $A^I$ is not ergodic.

(2) If all stabilisers are finite, the action is mixing by {prf:ref}`thm-generalised-bernoulli-actions-with-finite-stabilisers`. Conversely
let it be mixing, and let $i\in I$. By {prf:ref}`prop-reindexing-actions-that-are-not-mixing` for the cofinite filter and $j=i$ the set
$\{g:g^{-1}i=i\}=\Gamma_i$ is finite.
:::

For a topological group the finite sets of group elements are replaced by compact sets. The set $I$ has no topology in the next theorem.

:::{prf:theorem} Reindexing by a group and mixing of every order
:label: thm-reindexing-actions-are-mixing-of-every-order

Let $\Gamma$ be a topological group that acts on a set $I$ such that for all $i,j\in I$ the set $\{g\in\Gamma:gi=j\}$ is contained in a
compact set. Then the generalised Bernoulli action of $\Gamma$ on $A^I$ is mixing of every order for $\nu^I$.
:::

:::{prf:proof}
Let $k\in\mathbb{N}$. The action preserves $\nu^I$ by {prf:ref}`prop-reindexing-and-product-measures`. For a compact set $K\subseteq\Gamma$
let $\Lambda_K$ be the set of the families $\lambda=(g_0,\dots,g_k)$ of elements of $\Gamma$ with $g_ig_l^{-1}\notin K$ for all $i\neq l$.
Since the union of two compact sets is compact, the sets that contain some $\Lambda_K$ form a filter on $\Gamma^{k+1}$. By
{prf:ref}`lem-correlations-on-a-pi-system` for this filter and the maps $T_{\lambda,i}(x)=g_ix$ it is enough to consider cylinder sets
$A_0,\dots,A_k$. Let $J\subseteq I$ be a finite set with $A_i=\{x:x_j\in B_{i,j}\text{ for all }j\in J\}$ for all $i$. By hypothesis there
is a compact set $K$ that contains all elements $g\in\Gamma$ with $ga=b$ for some $a,b\in J$ ({prf:ref}`prop-compact-sets`(1)). Let
$\lambda\in\Lambda_K$. We have $g_i^{-1}(A_i)=\{x:x_{g_i^{-1}j}\in B_{i,j}\text{ for all }j\in J\}$. If $g_i^{-1}a=g_l^{-1}b$ with
$a,b\in J$ and $i\neq l$, then $g_lg_i^{-1}a=b$ and $g_lg_i^{-1}\in K$, a contradiction. So the indices $g_i^{-1}j$ with $0\leq i\leq k$ and
$j\in J$ are all different, and the measure of $\bigcap_ig_i^{-1}(A_i)$ is the product of the numbers $\nu(B_{i,j})$, that is,
$\prod_i\nu^I(A_i)$.
:::

In particular the Bernoulli action of every topological group $\Gamma$ on $A^\Gamma$ is mixing of every order, since here the sets
$\{g:gi=j\}$ have one element. This holds for $\Gamma=\mathbb{Z}^2$ and the space $\mathbb{F}_2^{\mathbb{Z}^2}$ with the product of the
uniform measures, while the Haar measure of the closed invariant subgroup in {prf:ref}`thm-ledrappier-example` is not mixing of order $2$.

The condition in {prf:ref}`thm-reindexing-actions-are-mixing-of-every-order` is necessary if $0<\nu(B)<1$ for some $B\in\mathcal{A}$, even
for mixing: by {prf:ref}`prop-reindexing-actions-that-are-not-mixing`, for the filter of the sets whose complement is contained in a compact
set, each set $\{g:g^{-1}j=i\}=\{g:gi=j\}$ is contained in a compact set if the action is mixing. So for these laws a generalised Bernoulli
action of a topological group is mixing of every order if it is mixing.

(sec-ber-blocks)=
## Blocks of letters

If the letters of a sequence are combined into blocks of $k$ letters, then the shift by $k$ places becomes the shift by one block.

:::{prf:proposition} Blocks of letters and the powers of a Bernoulli shift
:label: prop-blocks-of-letters

Let $N$ be one of the sets $\mathbb{N}$ and $\mathbb{Z}$, let $k\geq1$ be an integer, and let $\Phi\colon(A^k)^N\to A^N$ be the map with
$\Phi(y)_{kn+j}=(y_n)_j$ for $n\in N$ and $0\leq j<k$. Then $\Phi$ is bijective, $\Phi$ and $\Phi^{-1}$ are measurable,
$\Phi\circ\sigma=\sigma^k\circ\Phi$, and $\Phi$ takes the measure $(\nu^k)^N$ to $\nu^N$.
:::

:::{prf:proof}
Every element of $N$ has exactly one expression $kn+j$ with $n\in N$ and $0\leq j<k$. So $\Phi$ is bijective. The coordinates of $\Phi$ and
of $\Phi^{-1}$ are coordinate maps, and so these maps are measurable. We have
$\Phi(\sigma y)_{kn+j}=(y_{n+1})_j=\Phi(y)_{k(n+1)+j}=(\sigma^k\Phi(y))_{kn+j}$. The last claim is
{prf:ref}`prop-rules-for-infinite-products`(4) for the partition of $N$ into the sets $\{kn,\dots,kn+k-1\}$.
:::

So the $k$th power of a Bernoulli shift with the base $(A,\nu)$ is, up to an isomorphism, the Bernoulli shift with the base $(A^k,\nu^k)$.
Now let the blocks of a two-sided sequence be independent with the same law $\varrho$ on $A^k$, where $\varrho$ need not be of the form
$\nu_0^k$. The shift by $k$ places is still mixing, but if $\varrho$ does not have this form, the shift by one place does not preserve the
law of the sequence. The mean of the $k$ laws that arise from it by the shifts by $0,\dots,k-1$ places is invariant, and for this mean the
shift is ergodic without being mixing.

:::{prf:theorem} The shift of sequences with independent blocks
:label: thm-independent-blocks-and-the-shift

Let $k\geq1$ be an integer, let $\varrho$ be a probability measure on $A^k$, and let $\beta$ be the image of $\varrho^{\mathbb{Z}}$ under
the map $\Phi\colon(A^k)^{\mathbb{Z}}\to A^{\mathbb{Z}}$ of {prf:ref}`prop-blocks-of-letters`. Let

$$
m=\frac1k\sum_{j=0}^{k-1}(\sigma^j)_{*}\beta .
$$

1. The map $\sigma^k$ preserves $\beta$, and it is mixing of every order for $\beta$.
1. The shift $\sigma$ preserves $m$, and it is ergodic for $m$.
1. The following are equivalent, and if they hold, then $m=\beta=\nu_0^{\mathbb{Z}}$ for the measure $\nu_0$ in (c):
   - (a) the shift $\sigma$ is mixing for $m$;
   - (b) the measure $\beta$ is invariant under $\sigma$;
   - (c) $\varrho=\nu_0^k$ for some probability measure $\nu_0$ on $A$.
:::

:::{prf:proof}
(1) Since $\Phi\circ\sigma=\sigma^k\circ\Phi$, this follows from {prf:ref}`cor-bernoulli-shifts-are-mixing-of-every-order` for the base
$(A^k,\varrho)$ and {prf:ref}`thm-factors-and-higher-order-mixing`(1).

(2) By (1) we have $(\sigma^k)_{*}\beta=\beta$. Hence $\sigma_{*}m=\frac1k\sum_{j=1}^k(\sigma^j)_{*}\beta=m$. Let
$E\subseteq A^{\mathbb{Z}}$ be measurable with $\sigma^{-1}(E)=E$. Then $((\sigma^j)_{*}\beta)(E)=\beta(\sigma^{-j}(E))=\beta(E)$ for all
$j\in\mathbb{N}$, and so $m(E)=\beta(E)$. The map $\sigma^k$ is ergodic for $\beta$ by {prf:ref}`cor-bernoulli-shifts-are-ergodic` and
{prf:ref}`prop-factors-of-ergodic-maps`. Since $\sigma^{-k}(E)=E$, it follows that $m(E)=\beta(E)\in\{0,1\}$, and $\sigma$ is ergodic for
$m$ by {prf:ref}`thm-ergodicity-and-invariant-sets`(2).

(3) If (c) holds, then $\beta=\nu_0^{\mathbb{Z}}$ by {prf:ref}`prop-blocks-of-letters`. This measure is invariant under $\sigma$, and so
$m=\beta$. By {prf:ref}`thm-bernoulli-shifts-are-mixing` the shift is mixing for $m$. So (c) implies (a), (b), and the last claim.

Let (a) hold. Then $\sigma^k$ is mixing for $m$ ({prf:ref}`prop-powers-of-mixing-maps`), and so it is ergodic for $m$
({prf:ref}`thm-mixing-implies-ergodicity` and {prf:ref}`thm-ergodic-maps-as-actions`). The probability measure $\beta$ is invariant under
$\sigma^k$, and $\beta\leq km$, so that $\beta\ll m$. By {prf:ref}`thm-invariant-measures-absolutely-continuous-to-ergodic` we have
$\beta=m$, and this measure is invariant under $\sigma$.

Let (b) hold, and let $\nu_0$ be the image of $\beta$ under $x\mapsto x_0$. Because $\beta$ is invariant under $\sigma$, for given $r\geq1$
the family $(x_i,\dots,x_{i+r-1})$ has the same law under $\beta$ for all $i\in\mathbb{N}$. We show by induction on $r$ that this law is
$\nu_0^r$ for $1\leq r\leq k$. This holds for $r=1$. Let it hold for some $r<k$. The coordinate $x_{k-1}$ belongs to the block
$(x_0,\dots,x_{k-1})$, and the coordinates $x_k,\dots,x_{k+r-1}$ belong to the block $(x_k,\dots,x_{2k-1})$. The two blocks are independent
under $\beta$, since they are the coordinates $y_0$ and $y_1$ of the sequence $y=\Phi^{-1}(x)$. So the law of
$(x_{k-1},x_k,\dots,x_{k+r-1})$ is $\nu_0\otimes\nu_0^r=\nu_0^{r+1}$ ({prf:ref}`prop-independent-blocks`(2) and
{prf:ref}`thm-independent-variables-and-products`(1)). For $r=k$ we obtain that $\varrho$, the law of $(x_0,\dots,x_{k-1})$, is $\nu_0^k$,
and (c) holds.
:::

The measure $m$ is the law of the sequence that arises if one of the $k$ places of a block is chosen at random, each with the probability
$\frac1k$, and independently of the letters, and the sequence is read from this place on. The smallest example has blocks of two equal
letters.

:::{prf:example} Paired letters
:label: ex-paired-letters

Let $A=\{0,1\}$ and $0<s<1$. Let $\varrho$ be the measure on $\{0,1\}^2$ with $\varrho(\{(1,1)\})=s$ and $\varrho(\{(0,0)\})=1-s$, let
$\beta$ and $m=\frac12(\beta+\sigma_{*}\beta)$ be the measures on $\{0,1\}^{\mathbb{Z}}$ of {prf:ref}`thm-independent-blocks-and-the-shift`
for $k=2$, and let $\nu$ be the measure on $\{0,1\}$ with $\nu(\{1\})=s$.

1. The shift $\sigma$ is ergodic for $m$ and for $\nu^{\mathbb{Z}}$. For both measures every coordinate is $1$ with the probability $s$.
1. We have $m(\{x_0=x_1=1\})=\frac12(s+s^2)$ and $\nu^{\mathbb{Z}}(\{x_0=x_1=1\})=s^2$. So the two measures are different.
:::

:::{prf:proof}
Under $\beta$ the pairs $(x_{2n},x_{2n+1})$ with $n\in\mathbb{Z}$ are independent, and each of them is $(1,1)$ with the probability $s$ and
$(0,0)$ with the probability $1-s$. For a measurable set $F$ we have $m(F)=\frac12\big(\beta(F)+\beta(\sigma^{-1}(F))\big)$.

(1) The ergodicity is {prf:ref}`thm-independent-blocks-and-the-shift`(2) and {prf:ref}`cor-bernoulli-shifts-are-ergodic`. Under $\beta$
every coordinate is $1$ with the probability $s$, and so the same holds for $m$.

(2) We have $\beta(\{x_0=x_1=1\})=s$ and $\beta(\{x_1=x_2=1\})=s^2$, and $s\neq s^2$.
:::

By {prf:ref}`thm-independent-blocks-and-the-shift`(3) the shift is not mixing for $m$. This can be seen from one set.

:::{prf:example} Paired letters and mixing
:label: ex-paired-letters-and-mixing

The shift $\sigma$ is not mixing for the measure $m$ of {prf:ref}`ex-paired-letters`. For the set $E=\{x:x_0=x_1\}$ and the number
$q=s^2+(1-s)^2$ we have

$$
m\big(E\cap\sigma^{-n}(E)\big)=\begin{cases}\frac12(1+q^2)&\text{for even }n\geq4,\\q&\text{for odd }n\geq1,\end{cases}
$$

and these two numbers are different.
:::

:::{prf:proof}
Let $\beta$ be as in {prf:ref}`ex-paired-letters`. Under $\beta$ the pairs $(x_{2n},x_{2n+1})$ with $n\in\mathbb{Z}$ are independent, and
each of them is $(1,1)$ with the probability $s$ and $(0,0)$ with the probability $1-s$. For a measurable set $F$ we have
$m(F)=\frac12\big(\beta(F)+\beta(\sigma^{-1}(F))\big)$. The set $\sigma^{-n}(E)$ is $\{x_n=x_{n+1}\}$. Almost surely for $\beta$ we have
$x_l=x_{l+1}$ for all even $l$. For odd $l$ the equation $x_l=x_{l+1}$ has the probability $q$, and for two odd numbers $l$ and $l'$ with
$|l-l'|\geq4$ the two equations are independent, because they concern four different pairs. So for even $n\geq4$

$$
\beta(\{x_0=x_1,\ x_n=x_{n+1}\})=1\qquad\text{and}\qquad\beta(\{x_1=x_2,\ x_{n+1}=x_{n+2}\})=q^2,
$$

and for odd $n$ each of these two sets has the measure $q$. The mean of the two measures is $m(E\cap\sigma^{-n}(E))$. The difference
$\frac12(1+q^2)-q=\frac12(1-q)^2$ is positive, since $q<1$. So the numbers $m(E\cap\sigma^{-n}(E))$ have no limit.
:::

(sec-ber-examples)=
## Examples

:::{prf:example} Generalised Bernoulli actions
:label: ex-generalised-bernoulli-actions

1. If the law $\nu$ is trivial, for example if $A$ has only one element, then $\nu^I(E)\in\{0,1\}$ for every measurable set
   $E\subseteq A^I$. So every action by reindexing maps is mixing along every filter, and it is ergodic.
1. If $\Gamma$ is a finite group and the law $\nu$ is not trivial, then the Bernoulli action of $\Gamma$ on $A^\Gamma$ is not ergodic.
1. Let $H$ be a subgroup of a group $\Gamma$, let $\Gamma$ act on the set $\Gamma/H$ of the cosets $gH$ by left translations, and let $\nu$
   be a law that is not trivial. The generalised Bernoulli action of $\Gamma$ on $A^{\Gamma/H}$ is ergodic if and only if $H$ has infinite
   index in $\Gamma$, and it is mixing if and only if $H$ is finite. For example, let $(a,b)\in\mathbb{Z}^2$ act on $A^{\mathbb{Z}}$ as
   $\sigma^{-a}$. This action of $\mathbb{Z}^2$ is ergodic, and it is not mixing.
1. Let $\Gamma$ be the group of the permutations of $\mathbb{N}$ that move only finitely many numbers. Its action on $A^{\mathbb{N}}$ is
   ergodic for $\nu^{\mathbb{N}}$. If the law $\nu$ is not trivial, the action is not mixing.
:::

:::{prf:proof}
(1) The sets $E$ with $\nu^I(E)\in\{0,1\}$ form a $\sigma$-algebra, since it contains the complements and the countable unions of its
members. It contains the sets $\{x:x_i\in B\}$ with $i\in I$ and $B\in\mathcal{A}$, and so it contains all measurable sets. The rest is
{prf:ref}`prop-mixing-and-measures-with-two-values`(1) and the definition of ergodicity.

(2) The only orbit of $\Gamma$ in $\Gamma$ is finite. So this is {prf:ref}`cor-orbits-stabilisers-and-bernoulli-actions`(1).

(3) There is one orbit, the set $\Gamma/H$, and the stabilisers are the subgroups $gHg^{-1}$. So the claims follow from
{prf:ref}`cor-orbits-stabilisers-and-bernoulli-actions`. The example is the case $\Gamma=\mathbb{Z}^2$ and $H=\{0\}\times\mathbb{Z}$.

(4) The group has one orbit in $\mathbb{N}$, and it is infinite. So the action is ergodic by {prf:ref}`lem-moving-finite-sets` and
{prf:ref}`thm-ergodic-generalised-bernoulli-actions`. The stabilisers are infinite, and
{prf:ref}`cor-orbits-stabilisers-and-bernoulli-actions`(2) shows that the action is not mixing if the law $\nu$ is not trivial.
:::

The ergodicity in (4) is the Hewitt–Savage zero-one law
({prf:ref}`thm-hewitt-savage`): an event that depends on a sequence of independent letters with the same law, and
that does not change when finitely many of the letters are permuted, has the probability $0$ or $1$. For the letters $0$ and $1$ compare
{prf:ref}`ex-ergodic-components`(4). For a law that is not trivial, the action of $\mathbb{Z}^2$ in (3) and the action in (4) are weakly
mixing, that is, their diagonal actions on the square of the space are ergodic ({prf:ref}`thm-ergodic-generalised-bernoulli-actions`), but
they are not mixing.

% history

Seidel proved in 1933 that the shift of the two-sided sequences of the digits $0,\dots,9$, all with the same probability, is metrically
transitive, that is, ergodic. He took the two halves of a sequence as the decimal expansions of the two coordinates of a point of the unit
square, so that the shift becomes the map $(x,y)\mapsto\big(10x-\lfloor10x\rfloor,\frac1{10}(y+\lfloor10x\rfloor)\big)$ (pp. 453–454 of
{cite}`Seidel1933`). Doob proved in 1934, for every law on the line, that the shift of the two-sided sequences of real numbers preserves the
product measure for which all coordinates have this law, that it is metrically transitive, and that it has no square integrable
eigenfunctions except the constant ones (Theorem 2, p. 761 of {cite}`Doob1934`). A corollary says that the integral of
$\varphi_1(T^n\omega)\,\varphi_2(\omega)$ tends to the product of the integrals of $\varphi_1$ and $\varphi_2$ for square integrable
functions. This is the mixing property of the two-sided Bernoulli shifts with a law on the line (p. 763 of {cite}`Doob1934`). Doob deduces
the strong law of large numbers from the ergodic theorem for this shift (pp. 764–765 of {cite}`Doob1934`).

In Halmos's lectures of 1956 the one-sided and the two-sided shift for two letters with the probability $\frac12$ are among the first
examples. They are isomorphic to the map $x\mapsto2x$ modulo $1$ of the interval and to the baker's transformation of the square (pp. 8–9 of
{cite}`Halmos1956`). The lectures prove that they are ergodic, by the approximation of an invariant set by a set that depends on finitely
many coordinates (p. 29 of {cite}`Halmos1956`), and that the two-sided one is mixing (p. 37 of {cite}`Halmos1956`). They remark that the
same arguments apply to the two-sided shift of the sequences in every probability space (p. 52 of {cite}`Halmos1956`), and that its square
is isomorphic to its Cartesian square, which is the case $k=2$ of {prf:ref}`prop-blocks-of-letters` (p. 56 of {cite}`Halmos1956`). Walters's
book proves that the one-sided and the two-sided shifts with finitely many letters are ergodic and mixing (Theorem 1.12 and the remark (7)
after it, pp. 32–33, and Theorem 1.30 with the remark (7), p. 51 of {cite}`Walters1982`). The book of Eisner, Farkas, Haase, and Nagel
proves mixing for the one-sided shift with finitely many letters, and says that the argument is essentially the same for a general
probability space and for two-sided sequences (Proposition 6.20, pp. 106–107 of {cite}`EisnerFarkasHaaseNagel2015`).

Two papers of 2008 treat generalised Bernoulli actions. Kechris and Tsankov consider a countable infinite group that acts on a countable
set, and letters in a standard Borel space with a law that is not a point mass. They record as known facts that the generalised Bernoulli
action is ergodic if and only if it is weakly mixing, and if and only if all orbits in the set are infinite, and that it is mixing if and
only if all stabilisers are finite (Propositions 2.1 and 2.3, p. 690 of {cite}`KechrisTsankov2008`).
{prf:ref}`cor-orbits-stabilisers-and-bernoulli-actions` has no conditions of countability. Kechris and Tsankov call
{prf:ref}`lem-moving-finite-sets` a standard lemma and ascribe it to Neumann (Lemma 2.2, p. 690 of {cite}`KechrisTsankov2008`). Popa and
Vaes have the first of the two facts as well, for countable infinite groups and sets such that every element different from the identity
moves infinitely many points. They call the lemma folklore, and they prove it with the vector of the smallest norm in a convex set, as it is
done here (Proposition 2.3 and Lemma 2.4, pp. 842–843 of {cite}`PopaVaes2008`). For the Bernoulli actions of countable infinite groups on
families of elements of a Polish space, Kerr and Li prove mixing with cylinder sets (Section 2.3.1, pp. 36–38 of {cite}`KerrLi2016`).

The zero-one law in {prf:ref}`ex-generalised-bernoulli-actions`(4) is from a paper of Hewitt and Savage of 1955, which also has direct
proofs by Halmos and by Doob (Theorem 11.3, pp. 493–494 of {cite}`HewittSavage1955`). Kallenberg's book proves it for letters in an
arbitrary measurable space (Theorem 4.15, p. 91 of {cite}`Kallenberg2021`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the infinite products of probability measures are defined
in `Mathlib/Probability/ProductMeasure.lean`, and their images under injective maps of the indices are in
`Mathlib/Probability/Independence/InfinitePi.lean` (both by Etienne Marion). The two-sided shift is a case of the shift maps of
`Mathlib/Dynamics/SymbolicDynamics/Basic.lean` (by Silvère Gangloff), and the action of a group on the families of letters is in
`Mathlib/Algebra/Group/Action/Basic.lean` (by Chris Hughes). The theorems on mixing and ergodicity are in the directory
`TauCeti/Probability/Ergodic/Bernoulli`: actions by reindexing maps and mixing in `Mixing/Basic.lean`, mixing of every order in
`Mixing/Order.lean` for groups and in `Mixing/ShiftOrder.lean` for maps, ergodicity in `Shift.lean`, `TwoSided.lean`, and `Action.lean`, and
the measure of {prf:ref}`ex-paired-letters` in `Block.lean`. The ergodicity in {prf:ref}`ex-generalised-bernoulli-actions`(4) is in
`TauCeti/Probability/Exchangeability/PathSpace/Exchangeable/Ergodic.lean` (all by the Tau Ceti contributors). The proofs of mixing on this
page follow the same line as those in Tau Ceti, with cylinder sets whose sets of indices are disjoint; the ergodicity of the one-sided shift
is deduced there from Kolmogorov's zero-one law. The conditions on the reindexing maps are stated there for pairs of finite sets of indices,
which is equivalent to the conditions for pairs of indices on this page. The lemma of Mathlib on the coverings of a group by finitely many
cosets, from which the implication from (a) to (b) in {prf:ref}`lem-moving-finite-sets` follows, is in `Mathlib/GroupTheory/CosetCover.lean`
(by Antoine Chambert-Loir and Richard Copley). {prf:ref}`lem-moving-finite-sets` itself, the converse statements in
{prf:ref}`prop-reindexing-actions-that-are-not-mixing` and {prf:ref}`cor-reindexing-maps-and-periodic-points` and
{prf:ref}`cor-orbits-stabilisers-and-bernoulli-actions`, and the general case of {prf:ref}`thm-independent-blocks-and-the-shift` are not in
these files.
