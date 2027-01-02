(sec-joinings-of-measure-preserving-actions)=
# Joinings of measure-preserving actions

A joining of two measure-preserving actions of a group on probability spaces is a measure on the product of the two spaces that has the two
given measures as its images under the projections and is invariant under the action of the group on pairs of points. So it describes a way
in which the two actions can take place together. For example, let the integers act on a circle by the powers of a rotation by an irrational
multiple of the full angle. If the first point of a pair is chosen uniformly at random and the second one is obtained from it by a fixed
rotation, then the distribution of the pair is a joining of the action with itself, and every ergodic joining of the action with itself
arises in this way. The product of the two measures is always a joining, and in it the two actions are independent of each other. Two
actions for which it is the only joining are called disjoint. Joinings serve to compare actions. A factor map from one action to another
gives a joining that lives on the graph of the map, and disjoint actions of a group on standard Borel spaces have no common factor except
the action on a single point, up to null sets.

This page contains, as its main results, the characterisation of the joinings that are given by the graph of a factor map to an action on a
standard Borel space ({prf:ref}`thm-joinings-on-graphs`); the theorem that a measure-preserving action on a probability space is ergodic if
and only if it is disjoint from all actions in which every element acts as the identity map
({prf:ref}`thm-ergodicity-and-disjointness-from-trivial-actions`); the theorem that disjoint actions of a group on standard Borel spaces
have disjoint factors and no common factor except the action on a single point, up to null sets
({prf:ref}`thm-factors-of-disjoint-actions`); the compactness of the set of joinings, for continuous actions on compact metrizable spaces in
the weak topology ({prf:ref}`thm-joinings-of-continuous-actions`) and for all measure-preserving actions on standard Borel spaces with
probability measures ({prf:ref}`thm-space-of-joinings`); the theorem that, for ergodic actions on probability spaces, the ergodic joinings
are the extreme points of this set, and that there are ergodic joinings if the spaces are standard Borel spaces
({prf:ref}`thm-ergodic-joinings`); and the theorem that, for ergodic actions of countable semigroups on such spaces, the ergodic components
of a joining are joinings as well ({prf:ref}`thm-ergodic-components-of-joinings`).

It also contains the definition of joinings ({prf:ref}`def-joining`) and their rules ({prf:ref}`prop-rules-for-joinings`); the joinings that
come from a common extension ({prf:ref}`prop-joinings-and-common-extensions`), among them the graph joinings ({prf:ref}`cor-graph-joinings`)
and the relatively independent joinings of actions of groups ({prf:ref}`cor-relatively-independent-joinings`); the definition of disjoint
actions ({prf:ref}`def-disjoint-actions`); lemmas on measures that live on the graph of a map ({prf:ref}`lem-measures-on-graphs`), on the
Borel sets of a product of two spaces ({prf:ref}`lem-borel-sets-of-a-product-of-two-spaces`), and on the convergence of measures with given
marginals ({prf:ref}`lem-convergence-of-couplings`); and examples ({prf:ref}`ex-joinings`).

**Conventions.** Actions of semigroups, the preimages $s^{-1}(A)=\{x\in X:sx\in A\}$, invariant measures, and ergodic actions are as on
[](#sec-ergodic-group-actions), and factor maps of actions are as in {prf:ref}`def-factor-map-of-actions`. If a semigroup $S$ acts on $X$
and on $Y$, then it acts on $X\times Y$ by $s(x,y)=(sx,sy)$, and $X\times Y$ carries the product $\sigma$-algebra. We have
$s^{-1}(A\times B)=s^{-1}(A)\times s^{-1}(B)$. The marginals of a measure on $X\times Y$ are its images under the projections to $X$ and to
$Y$. The image of a measure $\mu$ under a map $\varphi$ is $\varphi_{*}\mu$, the point mass at $x$ is $\delta_x$, and
$\mathbb{N}=\{0,1,2,\dots\}$. A measurable set is conull if its complement is a null set. The circle group is
$\mathbb{T}=\mathbb{R}/\mathbb{Z}$, and $\lambda$ is its Haar measure with $\lambda(\mathbb{T})=1$.

(sec-joi-joinings)=
## Joinings

:::{prf:definition} Joinings
:label: def-joining

Let a semigroup $S$ act by measurable maps on two measure spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$. A *joining* of the two
actions is a measure $\omega$ on $X\times Y$ with the following properties:

1. its marginals are $\mu$ and $\nu$, that is, $\omega(A\times Y)=\mu(A)$ for every $A\in\mathcal{A}$ and $\omega(X\times B)=\nu(B)$ for
   every $B\in\mathcal{B}$;
1. it is invariant under the action $s(x,y)=(sx,sy)$ of $S$ on $X\times Y$.

The joining is *ergodic* if $\omega$ is ergodic for this action. If the two actions are the same, it is called a *self-joining*. The set of
joinings of the two actions is denoted by $\mathcal{J}_S(\mu,\nu)$.
:::

A measure with the property (1) is also called a coupling of $\mu$ and $\nu$. If there is a joining, then the actions preserve $\mu$ and
$\nu$, since these are images of an invariant measure, and $\mu(X)=\omega(X\times Y)=\nu(Y)$.

For example, let $X$ and $Y$ be finite sets with finite measures, all of whose subsets are measurable, and let $S$ be a group. A joining is
then a matrix of numbers $\omega(\{(x,y)\})\geq0$ with the row sums $\mu(\{x\})$ and the column sums $\nu(\{y\})$ that is constant on the
orbits of $S$ in $X\times Y$. The self-joinings of the exchange of two points are computed in {prf:ref}`ex-joinings`(1).

Let $T\colon X\to X$ and $R\colon Y\to Y$ be measurable maps. The joinings of the actions of $\mathbb{N}$ by the iterates of $T$ and of $R$
are the measures with the marginals $\mu$ and $\nu$ that are invariant under the map $(x,y)\mapsto(T(x),R(y))$. They are called the joinings
of $T$ and $R$.

:::{prf:proposition} Rules for joinings
:label: prop-rules-for-joinings

Let a semigroup $S$ act by measurable maps on the measure spaces $(X,\mu)$ and $(Y,\nu)$, and let $\omega$ be a joining of the two actions.

1. The projections $(x,y)\mapsto x$ and $(x,y)\mapsto y$ are factor maps from the action on $X\times Y$ with the measure $\omega$ to the
   actions on $X$ and on $Y$.
1. The image of $\omega$ under the map $(x,y)\mapsto(y,x)$ is a joining of the action on $Y$ and the action on $X$.
1. Let $\varphi$ and $\psi$ be factor maps from the actions on $X$ and on $Y$ to actions of $S$ on measure spaces $(X',\mu')$ and
   $(Y',\nu')$. The image of $\omega$ under the map $(x,y)\mapsto(\varphi(x),\psi(y))$ is a joining of the actions on $X'$ and on $Y'$.
1. If $\omega'$ is another joining of the actions on $X$ and on $Y$, and if $a,b\geq0$ are real numbers with $a+b=1$, then
   $a\omega+b\omega'$ is a joining.
1. If $\mu$ and $\nu$ are probability measures that are invariant under $S$, then $\mu\otimes\nu$ is a joining.
:::

:::{prf:proof}
(1) The projections take $\omega$ to $\mu$ and $\nu$, and they satisfy the equations of a factor map at every point. (2) The map is
measurable and bijective, and it commutes with the actions. So the image is invariant ({prf:ref}`prop-factors-of-ergodic-actions`(1)), and
it has the marginals $\nu$ and $\mu$.

(3) Let $\eta(x,y)=(\varphi(x),\psi(y))$. The marginals of $\eta_{*}\omega$ are $\varphi_{*}\mu=\mu'$ and $\psi_{*}\nu=\nu'$. Let $s\in S$.
By (1) we have $\varphi(sx)=s\varphi(x)$ and $\psi(sy)=s\psi(y)$ for $\omega$-almost every $(x,y)$, and then $\eta(s(x,y))=s\,\eta(x,y)$. So
$\eta_{*}\omega$ is invariant by {prf:ref}`prop-factors-of-ergodic-actions`(1).

(4) The marginals of $a\omega+b\omega'$ are $a\mu+b\mu=\mu$ and $\nu$, and the measure is invariant by
{prf:ref}`prop-rules-for-measure-preserving-maps`(6). (5) By {prf:ref}`prop-rules-for-product-measures`(2) the marginals of $\mu\otimes\nu$
are $\mu$ and $\nu$, and for $s\in S$ the image of $\mu\otimes\nu$ under $(x,y)\mapsto(sx,sy)$ is the product of the images of $\mu$ and
$\nu$, that is, $\mu\otimes\nu$.
:::

By (4) the set $\mathcal{J}_S(\mu,\nu)$ is convex. By (1) both actions are factors of the action on $X\times Y$ with a joining as its
measure. Conversely, if two actions are factors of the same action, then the distribution of the pair of the two image points is a joining.

:::{prf:proposition} Joinings and common extensions
:label: prop-joinings-and-common-extensions

Let a semigroup $S$ act by measurable maps on the measure spaces $(W,\vartheta)$, $(X,\mu)$, and $(Y,\nu)$, let the action on $W$ preserve
$\vartheta$, and let $\varphi$ and $\psi$ be factor maps from the action on $W$ to the actions on $X$ and on $Y$. The image $\omega$ of
$\vartheta$ under the map $\eta(w)=(\varphi(w),\psi(w))$ is a joining of the actions on $X$ and on $Y$, and $\eta$ is a factor map from the
action on $W$ to the action on $X\times Y$ with the measure $\omega$. If the action on $W$ is ergodic for $\vartheta$, then the joining
$\omega$ is ergodic.
:::

:::{prf:proof}
The marginals of $\omega$ are $\varphi_{*}\vartheta=\mu$ and $\psi_{*}\vartheta=\nu$. For $s\in S$ we have $\eta(sw)=s\,\eta(w)$ for almost
every $w$. So the claims follow from {prf:ref}`prop-factors-of-ergodic-actions`(1).
:::

Every joining arises in this way, from the action on $W=X\times Y$ ({prf:ref}`prop-rules-for-joinings`(1)). In particular a factor map gives
a joining of an action with its factor.

:::{prf:corollary} Graph joinings
:label: cor-graph-joinings

Let a semigroup $S$ act by measurable maps on the measure spaces $(X,\mu)$ and $(Y,\nu)$, let the action on $X$ preserve $\mu$, and let
$\varphi$ be a factor map from the action on $X$ to the action on $Y$. The image $\omega_\varphi$ of $\mu$ under the map
$x\mapsto(x,\varphi(x))$ is a joining of the two actions. It is called the *graph joining* of $\varphi$.
:::

:::{prf:proof}
This is {prf:ref}`prop-joinings-and-common-extensions` for $W=X$ and for the factor maps $x\mapsto x$ and $\varphi$.
:::

We have $\omega_\varphi(A\times B)=\mu(A\cap\varphi^{-1}(B))$ for measurable sets $A\subseteq X$ and $B\subseteq Y$. If the action on $X$ is
ergodic, then so is $\omega_\varphi$. For the identity map of $X$ one obtains the diagonal self-joining, the image of $\mu$ under
$x\mapsto(x,x)$.

For a graph joining the second coordinate of a pair is known if the first one is known. If $Y$ is a standard Borel space, this property
characterises the graph joinings, and it can be expressed by measurable sets alone, as in (c) of {prf:ref}`thm-joinings-on-graphs`. We begin
with a lemma on measures without an action.

:::{prf:lemma} Measures on graphs
:label: lem-measures-on-graphs

Let $X$ and $Y$ be measurable spaces, where $Y$ is countably separated ({prf:ref}`def-countably-generated`), let $\omega$ be a measure on
$X\times Y$, and let $\mu$ be its image under the projection to $X$. Let $\varphi$ and $\varphi'$ be measurable maps from $X$ to $Y$.

1. The measure $\omega$ is the image of $\mu$ under the map $x\mapsto(x,\varphi(x))$ if and only if $y=\varphi(x)$ for $\omega$-almost every
   $(x,y)$.
1. The images of $\mu$ under the maps $x\mapsto(x,\varphi(x))$ and $x\mapsto(x,\varphi'(x))$ are equal if and only if
   $\varphi(x)=\varphi'(x)$ for $\mu$-almost every $x$.
:::

:::{prf:proof}
(1) Let $y=\varphi(x)$ for $\omega$-almost every $(x,y)$. Then the map $(x,y)\mapsto(x,\varphi(x))$ of $X\times Y$ is equal almost
everywhere to the identity map, and so it takes $\omega$ to $\omega$ ({prf:ref}`prop-image-measures`(1)). It is the composite of the
projection to $X$, which takes $\omega$ to $\mu$, and of $x\mapsto(x,\varphi(x))$. Conversely, let $\omega$ be the image of $\mu$ under
$x\mapsto(x,\varphi(x))$. The set $\{(x,y):y=\varphi(x)\}$ is measurable ({prf:ref}`thm-measurable-diagonal`), and it contains the image of
this map. So its complement is a null set of $\omega$.

(2) If $\varphi=\varphi'$ almost everywhere, then the images are equal by {prf:ref}`prop-image-measures`(1). Conversely, let $\omega'$ be
the common image. It has the image $\mu$ under the projection to $X$. So (1), applied to $\omega'$ and $\varphi'$, says that $y=\varphi'(x)$
for $\omega'$-almost every $(x,y)$. Since $\omega'$ is the image of $\mu$ under $x\mapsto(x,\varphi(x))$, it follows that
$\varphi(x)=\varphi'(x)$ for $\mu$-almost every $x$ ({prf:ref}`prop-image-measures`(3)).
:::

:::{prf:theorem} Joinings on graphs
:label: thm-joinings-on-graphs

Let a semigroup $S$ act by measurable maps on the probability spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$, where $Y$ is a
standard Borel space, and let $\omega$ be a joining of the two actions. The following are equivalent:

- (a) there is a factor map $\varphi$ from the action on $X$ to the action on $Y$ with $\omega=\omega_\varphi$;
- (b) there is a measurable map $\varphi\colon X\to Y$ with $y=\varphi(x)$ for $\omega$-almost every $(x,y)$;
- (c) for every $B\in\mathcal{B}$ there is $A\in\mathcal{A}$ such that $\omega\big((A\times Y)\mathbin{\triangle}(X\times B)\big)=0$.

A map $\varphi$ as in (b) is a factor map with $\omega=\omega_\varphi$, and it is unique up to equality almost everywhere. If $X$ is a
standard Borel space as well, then $\varphi$ is an isomorphism modulo null sets if and only if, conversely, for every $A\in\mathcal{A}$
there is $B\in\mathcal{B}$ such that $\omega\big((A\times Y)\mathbin{\triangle}(X\times B)\big)=0$.
:::

:::{prf:proof}
A standard Borel space is countably separated ({prf:ref}`prop-countably-generated`). So the set $\{(x,y):y=\varphi(x)\}$ is measurable for
every measurable map $\varphi\colon X\to Y$, and so is the set of the points at which two measurable maps with values in $Y$ agree
({prf:ref}`thm-measurable-diagonal`).

Let $\varphi$ be as in (b). By {prf:ref}`lem-measures-on-graphs`(1) $\omega$ is the image of $\mu$ under $x\mapsto(x,\varphi(x))$. Its
second marginal is $\varphi_{*}\mu=\nu$. Let $s\in S$. Since $\omega$ is invariant, we have $sy=\varphi(sx)$ for $\omega$-almost every
$(x,y)$. So $\varphi(sx)=sy=s\varphi(x)$ for $\omega$-almost every $(x,y)$, that is, for $\mu$-almost every $x$. Hence $\varphi$ is a factor
map with $\omega=\omega_\varphi$, and (b) implies (a). By the same lemma (a) implies (b), and two maps as in (b) are equal almost everywhere
for $\mu$.

Let (b) hold. For $B\in\mathcal{B}$ and $A=\varphi^{-1}(B)$ the sets $A\times Y$ and $X\times B$ are equal almost everywhere for $\omega$.
So (c) holds.

Let (c) hold. On the probability space $(X\times Y,\omega)$ let $\kappa$ be a regular conditional distribution of the second coordinate
given the first one ({prf:ref}`thm-existence-of-conditional-distributions`). This is a probability kernel from $X$ to $Y$ with
$\omega(A'\times B)=\int_{A'}\kappa(x)(B)\,d\mu(x)$ for all $A'\in\mathcal{A}$ and $B\in\mathcal{B}$. Let $B\in\mathcal{B}$, and let $A$ be
as in (c). Then $\omega(A'\times B)=\omega((A'\cap A)\times Y)=\mu(A'\cap A)$ for every $A'\in\mathcal{A}$, and so $\kappa(x)(B)=1_A(x)$ for
almost every $x$ ({prf:ref}`prop-rules-for-integrable-functions`(5)). Let $\mathcal{C}$ be a countable family of sets that generates
$\mathcal{B}$ ({prf:ref}`prop-countably-generated`(3)), and let $X_0$ be the set of the points $x$ with $\kappa(x)(C)\in\{0,1\}$ for every
$C\in\mathcal{C}$. It is measurable and conull. Let $x\in X_0$. The sets $B\in\mathcal{B}$ with $\kappa(x)(B)\in\{0,1\}$ form a
$\sigma$-algebra, since the union of a sequence of null sets is a null set and a union with a conull member is conull. So this holds for all
$B\in\mathcal{B}$. We replace $\kappa(x)$ for $x\in X\setminus X_0$ by the point mass at a fixed point of $Y$. Then $\kappa$ is still a
regular conditional distribution ({prf:ref}`prop-measurable-in-pieces`(1)), and all its values are $0$ or $1$. By
{prf:ref}`thm-deterministic-kernels`(2) there is a measurable map $\varphi\colon X\to Y$ with $\kappa(x)=\delta_{\varphi(x)}$ for every $x$,
and by {prf:ref}`prop-rules-for-conditional-distributions`(4) we have $y=\varphi(x)$ for $\omega$-almost every $(x,y)$. So (b) holds.

Let $X$ be a standard Borel space. The action on $X$ preserves $\mu$. By {prf:ref}`thm-factor-maps-of-actions-that-are-isomorphisms` the
factor map $\varphi$ is an isomorphism modulo null sets if and only if for every $A\in\mathcal{A}$ there is $B\in\mathcal{B}$ with
$\mu(A\mathbin{\triangle}\varphi^{-1}(B))=0$. For $\omega=\omega_\varphi$ this number is
$\omega\big((A\times Y)\mathbin{\triangle}(X\times B)\big)$.
:::

A common factor of two actions gives a joining in which the two points of a pair lie over the same point of the factor.

:::{prf:corollary} Relatively independent joinings
:label: cor-relatively-independent-joinings

Let $X$ and $Y$ be nonempty standard Borel spaces with finite measures $\mu$ and $\nu$, and let $Z$ be a countably separated measurable
space ({prf:ref}`def-countably-generated`) with a measure $\varrho$. Let a group $G$ act by measurable maps on $X$, $Y$, and $Z$ such that
the actions on $X$ and $Y$ preserve $\mu$ and $\nu$, and let $\pi$ and $q$ be factor maps from the actions on $X$ and on $Y$ to the action
on $Z$. Then the relatively independent product $\mu\otimes_Z\nu$ over $\pi$ and $q$ is a joining of the actions on $X$ and on $Y$.
:::

:::{prf:proof}
The marginals are $\mu$ and $\nu$ by {prf:ref}`thm-relatively-independent-product`(1), and the measure is invariant by
{prf:ref}`thm-invariance-of-the-relatively-independent-product`.
:::

It is called the relatively independent joining of the two actions over their common factor.

(sec-joi-disjointness)=
## Disjointness

:::{prf:definition} Disjoint actions
:label: def-disjoint-actions

Let a semigroup $S$ act by measurable maps on two probability spaces $(X,\mu)$ and $(Y,\nu)$ such that the actions preserve $\mu$ and $\nu$.
The two actions are *disjoint* if $\mu\otimes\nu$ is their only joining.
:::

By {prf:ref}`prop-joinings-and-common-extensions` and {prf:ref}`prop-rules-for-joinings`(1) this means the following: whenever the two
actions are factors of an action on a probability space $W$ that preserves the measure, by the factor maps $\varphi$ and $\psi$, then
$\varphi$ and $\psi$ are independent random variables on $W$ ({prf:ref}`thm-independent-variables-and-products`(1)). An action of $S$ is
called trivial here if every element of $S$ acts as the identity map. The simplest case of disjointness is that of an ergodic action and a
trivial one, and it characterises ergodicity.

:::{prf:theorem} Ergodicity and disjointness
:label: thm-ergodicity-and-disjointness-from-trivial-actions

Let a semigroup $S$ act by measurable maps on a probability space $(Y,\mathcal{B},\nu)$ such that the action preserves $\nu$. The following
are equivalent:

- (a) the action is ergodic for $\nu$;
- (b) the action is disjoint from the trivial action of $S$ on every probability space;
- (c) for every $t\in(0,1)$ the action is disjoint from the trivial action of $S$ on $\{0,1\}$ with the measure $(1-t)\delta_0+t\delta_1$.
:::

:::{prf:proof}
By {prf:ref}`prop-rules-for-joinings`(2) the order of the two spaces makes no difference. Let (a) hold, let $S$ act trivially on a
probability space $(X,\mathcal{A},\mu)$, and let $\omega$ be a joining of the actions on $X$ and $Y$. Let $A\in\mathcal{A}$. The formula
$\omega_A(B)=\omega(A\times B)$ defines a finite measure on $\mathcal{B}$. For $s\in S$ the preimage of $A\times B$ under the action of $s$
is $A\times s^{-1}(B)$, and so $\omega_A(s^{-1}(B))=\omega_A(B)$. Hence $\omega_A$ is invariant. We have $\omega_A(B)\leq\nu(B)$ for every
$B\in\mathcal{B}$, and so $\omega_A\ll\nu$. By {prf:ref}`thm-absolutely-continuous-invariant-measures-of-actions` there is $c\in[0,\infty)$
with $\omega_A=c\nu$, and $c=\omega_A(Y)=\mu(A)$. So $\omega(A\times B)=\mu(A)\,\nu(B)$ for all $A$ and $B$, and $\omega=\mu\otimes\nu$
({prf:ref}`thm-uniqueness-of-measures`).

Clearly (b) implies (c). Suppose that the action is not ergodic. By {prf:ref}`prop-criteria-for-ergodic-actions`(3) there is an almost
invariant set $B\in\mathcal{B}$ with $t=\nu(B)\in(0,1)$. The map $1_B\colon Y\to\{0,1\}$ takes $\nu$ to $(1-t)\delta_0+t\delta_1$, and
$1_B(sy)=1_B(y)$ for every $s\in S$ and almost every $y\in Y$. So it is a factor map to the trivial action. The graph joining of this map
gives the measure $\nu(B)=t$ to $B\times\{1\}$, and the product measure gives it the measure $t^2$. Since $t\neq t^2$, the two actions are
not disjoint, and (c) does not hold.
:::

Disjointness passes to factors, and a common factor of disjoint actions consists, up to a null set, of a single point. The proofs use a
common extension of two actions over a common factor. For groups the relatively independent joining is such an extension.

:::{prf:theorem} Factors of disjoint actions
:label: thm-factors-of-disjoint-actions

Let a group $G$ act by measurable maps on standard Borel spaces $X$ and $Y$ and preserve the probability measures $\mu$ and $\nu$, and let
the two actions be disjoint.

1. If actions of $G$ by measurable maps on standard Borel spaces $X'$ and $Y'$ with probability measures $\mu'$ and $\nu'$ are factors of
   the actions on $X$ and on $Y$, then the actions on $X'$ and $Y'$ are disjoint.
1. If an action of $G$ by measurable maps on a countably separated measurable space $Z$ with a probability measure $\varrho$ is a factor of
   the action on $X$ and of the action on $Y$, then $\varrho$ is a point mass.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-joinings`(2) it is enough to show that the actions on $X'$ and $Y$ are disjoint, since the same argument can
then be applied to $Y$ and $Y'$. Let $\varphi$ be a factor map from the action on $X$ to the action on $X'$, and let $\omega'$ be a joining
of the actions on $X'$ and $Y$. The projection $(x',y)\mapsto x'$ is a factor map from the action on $X'\times Y$, with the measure
$\omega'$, to the action on $X'$. Let $\vartheta$ be the relatively independent product of $\mu$ and $\omega'$ over $\varphi$ and this
projection. It is a measure on $X\times(X'\times Y)$, and by {prf:ref}`cor-relatively-independent-joinings` it is a joining of the actions
on $X$ and on $X'\times Y$. So $(x,(x',y))\mapsto x$ and $(x,(x',y))\mapsto y$ are factor maps to the actions on $X$ and $Y$
({prf:ref}`prop-rules-for-joinings`(1) and {prf:ref}`prop-rules-for-factor-maps-of-actions`). By
{prf:ref}`prop-joinings-and-common-extensions` the image of $\vartheta$ under $(x,(x',y))\mapsto(x,y)$ is a joining of the actions on $X$
and $Y$, and hence it is $\mu\otimes\nu$. The image of $\mu\otimes\nu$ under $(x,y)\mapsto(\varphi(x),y)$ is $\mu'\otimes\nu$. So
$\mu'\otimes\nu$ is the image of $\vartheta$ under $(x,(x',y))\mapsto(\varphi(x),y)$. By {prf:ref}`thm-relatively-independent-product`(2) we
have $\varphi(x)=x'$ for $\vartheta$-almost every $(x,(x',y))$. Therefore $\mu'\otimes\nu$ is also the image of $\vartheta$ under
$(x,(x',y))\mapsto(x',y)$, and this is $\omega'$.

(2) Let $\pi$ and $q$ be factor maps from the actions on $X$ and $Y$ to the action on $Z$. By {prf:ref}`cor-relatively-independent-joinings`
the relatively independent product $\mu\otimes_Z\nu$ is a joining, and so it is equal to $\mu\otimes\nu$. We compute the image of this
measure under the map $(x,y)\mapsto(\pi(x),q(y))$ in two ways. By {prf:ref}`thm-relatively-independent-product`(3) it is the image of
$\varrho$ under $z\mapsto(z,z)$, and by {prf:ref}`prop-rules-for-product-measures`(2) it is $\varrho\otimes\varrho$. For a measurable set
$C\subseteq Z$ the measure of $C\times C$ is $\varrho(C)$ in the first form and $\varrho(C)^2$ in the second one. So $\varrho$ has only the
values $0$ and $1$. Let $C_1,C_2,\dots$ be measurable sets that separate the points of $Z$, and let $D$ be the intersection of the sets
$C_n$ with $\varrho(C_n)=1$ and of the sets $Z\setminus C_n$ with $\varrho(C_n)=0$. Then $\varrho(D)=1$, and $D$ has at most one point. So
$D=\{z\}$ for a point $z\in Z$, and $\varrho$ is the point mass at $z$.
:::

In particular, an action of a group on a standard Borel space with an invariant probability measure is disjoint from itself only if the
measure is a point mass.

(sec-joi-set)=
## The set of joinings

The set of joinings of two actions on probability spaces is convex. For standard Borel spaces it is also compact in a natural topology, and
if the actions are ergodic, then its extreme points are the ergodic joinings.

For a topological space $X$ let $\mathcal{P}(X)$ be the set of the Borel probability measures on $X$ with the weak topology
({prf:ref}`def-weak-topology-on-measures`). A joining is a measure on the product $\sigma$-algebra. The next lemma gives a condition under
which this is the $\sigma$-algebra of the Borel sets of the product.

:::{prf:lemma} Borel sets of a product of two spaces
:label: lem-borel-sets-of-a-product-of-two-spaces

Let $X$ and $Y$ be topological spaces, one of which has a countable base, with the $\sigma$-algebras of their Borel sets. Then the Borel
sets of $X\times Y$ are the sets of the product $\sigma$-algebra.
:::

:::{prf:proof}
The product $\sigma$-algebra is contained in the Borel sets by {prf:ref}`prop-borel-sets-of-products`(1). For the converse we may assume
that $X$ has a countable base $U_1,U_2,\dots$. Let $D\subseteq X\times Y$ be open, and let $V_n$ be the union of the open sets
$V\subseteq Y$ with $U_n\times V\subseteq D$. Then $D$ is the union of the sets $U_n\times V_n$, because every point of $D$ lies in a set
$U_n\times V\subseteq D$ with $V$ open. So $D$ is in the product $\sigma$-algebra.
:::

If both spaces have a countable base, this is {prf:ref}`prop-borel-sets-of-products`(2), and without a condition it can fail
({prf:ref}`prop-borel-sets-of-products`(3)). So, if $X$ or $Y$ has a countable base, the joinings of actions on $X$ and $Y$ with Borel
probability measures are elements of $\mathcal{P}(X\times Y)$.

:::{prf:theorem} Joinings of continuous actions
:label: thm-joinings-of-continuous-actions

Let a semigroup $S$ act by continuous maps on two metrizable spaces $X$ and $Y$, one of which has a countable base, and let
$\mu\in\mathcal{P}(X)$ and $\nu\in\mathcal{P}(Y)$. Then $\mathcal{J}_S(\mu,\nu)$ is a closed subset of $\mathcal{P}(X\times Y)$. If $X$ and
$Y$ are compact, then $\mathcal{J}_S(\mu,\nu)$ is compact.
:::

:::{prf:proof}
By {prf:ref}`lem-borel-sets-of-a-product-of-two-spaces` the probability measures on the product $\sigma$-algebra are the elements of
$\mathcal{P}(X\times Y)$. The space $X\times Y$ is metrizable ({prf:ref}`prop-metrizable-permanence`(2)). By
{prf:ref}`prop-images-weak-topology`(1) the maps that assign to $\omega\in\mathcal{P}(X\times Y)$ its marginals in $\mathcal{P}(X)$ and
$\mathcal{P}(Y)$ are continuous, and so are the maps $\omega\mapsto s_{*}\omega$ of $\mathcal{P}(X\times Y)$ into itself, where
$s_{*}\omega$ is the image of $\omega$ under $(x,y)\mapsto(sx,sy)$. The spaces $\mathcal{P}(X)$, $\mathcal{P}(Y)$, and
$\mathcal{P}(X\times Y)$ are Hausdorff spaces ({prf:ref}`thm-weak-limits-unique`). So the set of the measures $\omega$ with the marginals
$\mu$ and $\nu$ is closed, and for every $s\in S$ the set of the measures with $s_{*}\omega=\omega$ is closed
({prf:ref}`prop-coincidence-set`(1)). The set $\mathcal{J}_S(\mu,\nu)$ is the intersection of these sets. If $X$ and $Y$ are compact, then
$X\times Y$ is a compact Hausdorff space ({prf:ref}`thm-tychonoff`), $\mathcal{P}(X\times Y)$ is compact
({prf:ref}`thm-measures-on-compact-spaces`), and so are its closed subsets ({prf:ref}`prop-compact-sets`(2)).
:::

The next lemma says that, for measures with fixed marginals, weak convergence can be tested on products of arbitrary Borel sets. So it does
not depend on the topologies of the two spaces, and there is a topology on the set of joinings also for actions that are only measurable.

:::{prf:lemma} Measures with given marginals
:label: lem-convergence-of-couplings

Let $X$ and $Y$ be metrizable spaces with countable bases, let $\mu\in\mathcal{P}(X)$ and $\nu\in\mathcal{P}(Y)$, and let
$\mathcal{K}\subseteq\mathcal{P}(X\times Y)$ be the set of the measures with the marginals $\mu$ and $\nu$, with the weak topology.

1. For all Borel sets $A\subseteq X$ and $B\subseteq Y$ the function $\omega\mapsto\omega(A\times B)$ is continuous on $\mathcal{K}$.
1. A net $(\omega_i)$ in $\mathcal{K}$ converges to $\omega\in\mathcal{K}$ if and only if $\omega_i(A\times B)\to\omega(A\times B)$ for all
   Borel sets $A\subseteq X$ and $B\subseteq Y$.
:::

:::{prf:proof}
(1) Let $\varepsilon>0$. By {prf:ref}`thm-density-continuous-functions`(1) and (3) there are bounded continuous functions
$f\colon X\to\mathbb{R}$ and $g\colon Y\to\mathbb{R}$ with $\int|1_A-f|\,d\mu<\varepsilon$ and $\int|1_B-g|\,d\nu<\varepsilon$. We may
assume that they have values in $[0,1]$, since otherwise we replace $f$ by $\min(1,\max(0,f))$, and $g$ in the same way. For all $x\in X$
and $y\in Y$

$$
|1_A(x)1_B(y)-f(x)g(y)|\leq|1_A(x)-f(x)|+|1_B(y)-g(y)| .
$$

We integrate this inequality for a measure $\omega\in\mathcal{K}$ and obtain

$$
\Big|\omega(A\times B)-\int f(x)g(y)\,d\omega(x,y)\Big|\leq\int|1_A-f|\,d\mu+\int|1_B-g|\,d\nu<2\varepsilon .
$$

The function $(x,y)\mapsto f(x)g(y)$ is bounded and continuous. So $\omega\mapsto\omega(A\times B)$ is a uniform limit of continuous
functions on $\mathcal{K}$, and it is continuous.

(2) One direction follows from (1). Conversely let $\omega_i(A\times B)\to\omega(A\times B)$ for all Borel sets $A$ and $B$. The sets
$U\times V$ with open sets $U\subseteq X$ and $V\subseteq Y$ form a $\pi$-system of open sets and a base of the space $X\times Y$, which is
second countable ({prf:ref}`prop-second-countable`(3)). So $\omega_i\to\omega$ by {prf:ref}`thm-pi-system-weak-convergence`.
:::

:::{prf:theorem} The space of joinings
:label: thm-space-of-joinings

Let a semigroup $S$ act by measurable maps on two standard Borel spaces $X$ and $Y$ such that the actions preserve the probability measures
$\mu$ and $\nu$. Let $\mathcal{J}_S(\mu,\nu)$ carry the coarsest topology for which the functions $\omega\mapsto\omega(A\times B)$ are
continuous for all measurable sets $A\subseteq X$ and $B\subseteq Y$. Then $\mathcal{J}_S(\mu,\nu)$ is a nonempty compact metrizable space.
:::

:::{prf:proof}
By {prf:ref}`prop-rules-for-joinings`(5) the set contains $\mu\otimes\nu$. By {prf:ref}`thm-isomorphism-theorem` the space $X$ is isomorphic
to a countable set, in which all subsets are measurable, or to $2^{\mathbb{N}}$. An infinite countable set is isomorphic to the compact set
$\{0\}\cup\{\frac1n:n\geq1\}$ with its Borel sets. So in all cases there is a compact metrizable topology on $X$ whose Borel sets are the
measurable sets, and in the same way for $Y$. We fix such topologies. Compact metrizable spaces have countable bases
({prf:ref}`thm-compact-metric-spaces`), and so the Borel sets of $X\times Y$ are the measurable sets
({prf:ref}`lem-borel-sets-of-a-product-of-two-spaces`).

Let $\mathcal{K}\subseteq\mathcal{P}(X\times Y)$ be the set of all measures with the marginals $\mu$ and $\nu$. It is the set of the
joinings for the trivial actions of a group with one element, and so it is compact in the weak topology
({prf:ref}`thm-joinings-of-continuous-actions`). It is metrizable in this topology by {prf:ref}`thm-polish-space-of-measures`(2). Let
$\mathcal{T}$ be the coarsest topology on $\mathcal{K}$ for which the functions $\omega\mapsto\omega(A\times B)$ with measurable $A$ and $B$
are continuous. It is a Hausdorff topology, because these functions separate the points of $\mathcal{K}$
({prf:ref}`thm-uniqueness-of-measures`). By {prf:ref}`lem-convergence-of-couplings`(1) the identity map of $\mathcal{K}$ is continuous from
the weak topology to $\mathcal{T}$, and so the two topologies are equal ({prf:ref}`thm-compact-to-hausdorff`). The topology of
$\mathcal{J}_S(\mu,\nu)$ is the one that is induced by $\mathcal{T}$. A measure $\omega\in\mathcal{K}$ is a joining of the actions of $S$ if
and only if

$$
\omega\big(s^{-1}(A)\times s^{-1}(B)\big)=\omega(A\times B)
$$

for all $s\in S$ and all measurable sets $A$ and $B$ ({prf:ref}`thm-uniqueness-of-measures`). Both sides of each of these equations are
continuous functions of $\omega$. Hence $\mathcal{J}_S(\mu,\nu)$ is a closed subset of the compact metrizable space $\mathcal{K}$
({prf:ref}`prop-coincidence-set`(1)).
:::

By {prf:ref}`lem-convergence-of-couplings` this topology is the weak topology whenever $X$ and $Y$ carry separable metrizable topologies
whose Borel sets are the measurable sets. The theorem assumes neither the continuity of the maps nor a condition on the semigroup.

:::{prf:theorem} Ergodic joinings
:label: thm-ergodic-joinings

Let a semigroup $S$ act by measurable maps on two probability spaces $(X,\mu)$ and $(Y,\nu)$ such that the actions are ergodic for $\mu$ and
for $\nu$.

1. A joining of the two actions is ergodic if and only if it is an extreme point of the convex set $\mathcal{J}_S(\mu,\nu)$.
1. If $X$ and $Y$ are standard Borel spaces, then there is an ergodic joining, and every joining is the limit of a sequence of convex
   combinations of ergodic joinings in the topology of {prf:ref}`thm-space-of-joinings`.
:::

:::{prf:proof}
(1) Let $\mathcal{K}$ be the convex set of all probability measures on $X\times Y$ that are invariant under $S$. By
{prf:ref}`thm-ergodic-measures-of-actions-are-extreme-points` a measure in $\mathcal{K}$ is ergodic if and only if it is an extreme point of
$\mathcal{K}$. Since $\mathcal{J}_S(\mu,\nu)\subseteq\mathcal{K}$, an ergodic joining is an extreme point of $\mathcal{J}_S(\mu,\nu)$.

Conversely let $\omega$ be an extreme point of $\mathcal{J}_S(\mu,\nu)$, and let $\omega=t\omega_1+(1-t)\omega_2$ with
$\omega_1,\omega_2\in\mathcal{K}$ and $0<t<1$. Let $\mu_1$ and $\mu_2$ be the marginals of $\omega_1$ and $\omega_2$ on $X$. They are
invariant under $S$ ({prf:ref}`prop-factors-of-ergodic-actions`(1)), and $\mu=t\mu_1+(1-t)\mu_2$. Since $\mu$ is ergodic, it is an extreme
point of the set of the invariant probability measures on $X$, and so $\mu_1=\mu_2=\mu$. In the same way the marginals on $Y$ are equal to
$\nu$. Hence $\omega_1$ and $\omega_2$ are joinings, and $\omega_1=\omega_2=\omega$. So $\omega$ is an extreme point of $\mathcal{K}$, and
it is ergodic.

(2) Let $E$ be the vector space of all real functions on the set of the pairs $(A,B)$ of measurable sets $A\subseteq X$ and $B\subseteq Y$,
with the topology of pointwise convergence. It is a locally convex Hausdorff space ({prf:ref}`prop-seminorm-topology`). The map that assigns
to a joining $\omega$ the function $(A,B)\mapsto\omega(A\times B)$ is injective ({prf:ref}`thm-uniqueness-of-measures`) and compatible with
convex combinations, and by the definition of the topology ({prf:ref}`prop-initial-topologies`) it is a homeomorphism from
$\mathcal{J}_S(\mu,\nu)$ onto its image. By {prf:ref}`thm-space-of-joinings` the image is a nonempty compact convex subset of $E$. By the
Krein–Milman theorem ({prf:ref}`thm-krein-milman`) it is the closed convex hull of its extreme points, and by (1) these correspond to the
ergodic joinings. So there are ergodic joinings, and the set of their convex combinations is dense in the metrizable space
$\mathcal{J}_S(\mu,\nu)$.
:::

If one of the actions is not ergodic, then no joining is ergodic, since factors of ergodic actions are ergodic. For countable semigroups and
standard Borel spaces, almost all ergodic components of a joining of two ergodic actions are ergodic joinings.

:::{prf:theorem} Ergodic components of a joining
:label: thm-ergodic-components-of-joinings

Let a countable semigroup $S$ act by measurable maps on two standard Borel spaces $X$ and $Y$ such that the actions are ergodic for the
probability measures $\mu$ and $\nu$. Let $\omega$ be a joining of the two actions, and let $(\omega_w)_{w\in X\times Y}$ be the component
measures of $\omega$ for $S$. For $\omega$-almost every $w$ the measure $\omega_w$ is an ergodic joining of the two actions.
:::

:::{prf:proof}
By {prf:ref}`thm-ergodic-decomposition-for-countable-semigroups` the measure $\omega_w$ is invariant and ergodic for almost every $w$. Let
$\mu_w$ be the marginal of $\omega_w$ on $X$. It depends measurably on $w$ ({prf:ref}`prop-measurable-operations-on-measures`(2)), and it is
invariant for almost every $w$ ({prf:ref}`prop-factors-of-ergodic-actions`(1)). By {prf:ref}`thm-laws-of-the-component-measures`(2) we have
$\omega=\int\omega_w\,d\omega(w)$, and hence $\mu=\int\mu_w\,d\omega(w)$. So $\mu_w=\mu$ for almost every $w$ by
{prf:ref}`thm-ergodic-measures-are-not-mixtures`, since $\mu$ is ergodic. In the same way the marginal of $\omega_w$ on $Y$ is $\nu$ for
almost every $w$.
:::

So $\omega=\int\omega_w\,d\omega(w)$ is a mixture of ergodic joinings.

(sec-joi-examples)=
## Examples

:::{prf:example} Two points, and rotations of the circle
:label: ex-joinings

1. Let the group with two elements act on $\{0,1\}$ by the identity map and by the exchange of the two points, and let $\beta$ be the
   uniform measure. The self-joinings of this action are the measures $\omega_t$ with $0\leq t\leq1$ whose values are $\frac t2$ at $(0,0)$
   and $(1,1)$ and $\frac{1-t}2$ at $(0,1)$ and $(1,0)$. In particular $\omega_{1/2}=\beta\otimes\beta$. The only ergodic ones are
   $\omega_1$ and $\omega_0$, the graph joinings of the identity map and of the exchange.
1. Let $\alpha\in\mathbb{T}$ be the class of an irrational number, and let $T(u)=u+\alpha$. For $c\in\mathbb{T}$ let $\omega_c$ be the image
   of $\lambda$ under the map $u\mapsto(u,u+c)$. The measures $\omega_c$ are the ergodic self-joinings of $T$, and
   $\lambda\otimes\lambda=\int\omega_c\,d\lambda(c)$. In particular $\lambda\otimes\lambda$ is not ergodic.
1. With $T$ as in (2), the map $T$ and the exchange of the two points of $\{0,1\}$ with the uniform measure $\beta$ are disjoint.
:::

:::{prf:proof}
(1) Let $\omega$ be a measure on $\{0,1\}^2$ with the marginals $\beta$ and $\beta$, and let $\frac t2=\omega(\{(0,0)\})$. Then
$\omega(\{(0,1)\})=\omega(\{(1,0)\})=\frac12-\frac t2$ and $\omega(\{(1,1)\})=\frac t2$. So $\omega=\omega_t$, and this measure is invariant
under the exchange of both coordinates. The action on $\{0,1\}$ is ergodic. The extreme points of the set of the measures $\omega_t$ are
$\omega_0$ and $\omega_1$, and the claim follows from {prf:ref}`thm-ergodic-joinings`(1).

(2) The map $u\mapsto u+c$ preserves $\lambda$ and commutes with $T$. So $\omega_c$ is its graph joining, and it is ergodic by
{prf:ref}`prop-joinings-and-common-extensions`, because $T$ is ergodic ({prf:ref}`ex-eigenvalues-on-the-circle`(1)). Conversely let $\omega$
be an ergodic self-joining. The function $(u,v)\mapsto v-u$ from $\mathbb{T}\times\mathbb{T}$ to $\mathbb{T}$ is invariant under the map
$(u,v)\mapsto(T(u),T(v))$. By {prf:ref}`thm-invariant-functions-of-ergodic-actions` there is $c\in\mathbb{T}$ with $v=u+c$ for
$\omega$-almost every $(u,v)$, and so $\omega=\omega_c$ by {prf:ref}`thm-joinings-on-graphs`. For Borel sets $A,B\subseteq\mathbb{T}$ we
have $\int\omega_c(A\times B)\,d\lambda(c)=\int\int1_A(u)1_B(u+c)\,d\lambda(u)\,d\lambda(c)=\lambda(A)\lambda(B)$ by Tonelli's theorem
({prf:ref}`thm-tonelli`) and the invariance of $\lambda$. So $\int\omega_c\,d\lambda(c)=\lambda\otimes\lambda$
({prf:ref}`thm-uniqueness-of-measures`). The measure $\lambda\otimes\lambda$ is not equal to any $\omega_c$, because
$(\lambda\otimes\lambda)(\{(u,v):v=u+c\})=0$.

(3) We regard $\{0,1\}$ as the group $\mathbb{Z}/2\mathbb{Z}$. The product of the two maps is the translation of the compact metrizable
group $K=\mathbb{T}\times\mathbb{Z}/2\mathbb{Z}$ by the element $a=(\alpha,1)$. The multiples $(2n\alpha,0)$ of $a$ are dense in
$\mathbb{T}\times\{0\}$ by {prf:ref}`thm-dense-or-finite-orbits`, and so the multiples $(2n\alpha,0)+a$ are dense in
$\mathbb{T}\times\{1\}$. By {prf:ref}`thm-rotations-with-dense-powers` the translation has only one invariant probability measure. So there
is only one joining, and it is $\lambda\otimes\beta$.
:::

% history

Furstenberg introduced the disjointness of measure-preserving maps in 1967, for maps of separable probability spaces that need not be
invertible. Two maps are disjoint in his definition if, whenever both are factors of a third map, their product is a factor of the third map
as well, by a factor map that is compatible with the two given ones (Definition 1, p. 4 of {cite}`Furstenberg1967`). Invariant measures with
given marginals are used in the paper in the proof that two maps with a common factor have a common extension over this factor (Lemma I.2,
pp. 5–6 of {cite}`Furstenberg1967`), and de la Rue dates the notion of a joining from this paper (pp. 150–151 of {cite}`delaRue2023`). From
the lemma Furstenberg derives that factors of disjoint maps are disjoint and that disjoint maps have no common factor except the one with a
single point, and he asks whether maps without another common factor are disjoint (Propositions I.1 and I.2, and Problem A, pp. 6–7 of
{cite}`Furstenberg1967`). {prf:ref}`thm-factors-of-disjoint-actions` has the two results for groups, with the relatively independent product
in the place of the lemma. Disjointness serves in the paper to characterise classes of maps: the maps of entropy zero are those that are
disjoint from all Bernoulli shifts, and an ergodic map is weakly mixing if and only if it is disjoint from all ergodic translations of
compact groups (Proposition I.5, p. 12, and Theorems I.2 and I.3, p. 15 of {cite}`Furstenberg1967`). The disjointness of flows in
topological dynamics is introduced in the same paper (p. 1 of {cite}`Furstenberg1967`).

Rudolph's paper of 1979 constructs an invertible map $T$ with the following property: for every product of countably many powers of $T$ with
exponents that are not zero, the ergodic measures whose one-dimensional marginals are the given measure are products of measures that are
given by powers of $T$. The property is called minimal self-joinings there (pp. 97–98 of {cite}`Rudolph1979`). From such a map Rudolph
obtains two maps that have no common factor except the one with a single point and are not disjoint, which answers Furstenberg's question in
the negative (Example 5, p. 120 of {cite}`Rudolph1979`). Glasner, Host, and Rudolph studied simple systems, that is, ergodic maps for which
every ergodic joining of two copies is the product measure or the graph joining of an isomorphism of the map with itself (p. 132 of
{cite}`GlasnerHostRudolph1992`).

In Glasner's book of 2003 joinings are the leading theme, and the general results of its first part are on the actions of countable groups
on standard probability spaces (p. 3 of {cite}`Glasner2003`). The book represents two ergodic actions by continuous actions on Cantor
spaces, and calls it clear that the set of their joinings is then compact in the weak topology. It proves that a sequence of joinings
$\omega_n$ converges to a joining $\omega$ if and only if $\omega_n(A\times B)\to\omega(A\times B)$ for all measurable sets $A$ and $B$, so
that the topology does not depend on the representation, and that the ergodic joinings are the extreme points (Definition 6.1 and Theorem
6.2, pp. 125–126 of {cite}`Glasner2003`). The book also characterises the joinings that are given by isomorphisms (Theorem 6.5, p. 128 of
{cite}`Glasner2003`), and proves that an action is ergodic if and only if it is disjoint from every action by identity maps (Theorem 6.26,
p. 143 of {cite}`Glasner2003`).

Joinings are the subject of a survey of de la Rue, for invertible maps of standard probability spaces {cite:p}`delaRue2006Introduction`, and
of a section in the book of Host and Kra (Chapter 3, Section 5 of {cite}`HostKra2018`). In the survey are the topology of
{prf:ref}`thm-space-of-joinings` and the statement that it is compact and metrizable (Section 1.3 of {cite}`delaRue2006Introduction`), the
existence of ergodic joinings and their description as the extreme points (Propositions 1.4 and 1.5 of {cite}`delaRue2006Introduction`), the
disjointness of the identity map and an ergodic map (Proposition 2.2 of {cite}`delaRue2006Introduction`), and the characterisation of the
graph joinings (Theorem 2.8 of {cite}`delaRue2006Introduction`). In de la Rue's article of 2023 it is stated that a map is ergodic if and
only if it is disjoint from every identity map (Theorem 1, p. 153 of {cite}`delaRue2023`). Host and Kra prove that the ergodic components of
a joining of two invertible ergodic maps are joinings (Proposition 19, p. 41 of {cite}`HostKra2018`). Kechris defines the joinings of
countably many actions of a countable group (p. 65 of {cite}`Kechris2010`).

% formalisation-note

With one exception the formalisation links on this page point to Tau Ceti, to the files `Joining.lean`, `Joining/Compact.lean`, and
`Factor/RelativeProduct.lean` of the directory `TauCeti/Dynamics/Ergodic/Action` and to the files `GraphPlan/Basic.lean` and
`Compactness.lean` of the directory `TauCeti/MeasureTheory/OptimalTransport` (all by the Tau Ceti contributors). A joining is defined there
as a coupling that is invariant under the action. The first file has the rules for joinings and the graph joinings, the second one the
convexity and the compactness for continuous actions, and the third one the relatively independent joinings. The last two files are on
measures with given marginals, without an action: when such a measure is given by the graph of a map, and the compactness of the set of
these measures. So the characterisation of the graph joinings and the theorem on the space of the joinings of actions that are only
measurable are formalised only in part. The proposition on common extensions, the definition of disjoint actions and the theorems on them,
the lemma on convergence, the theorems on ergodic joinings, and the examples have no links here. The exception is the lemma on the Borel
sets of a product of two spaces, which is in Mathlib, in `Mathlib/MeasureTheory/Constructions/BorelSpace/Basic.lean` (by Johannes Hölzl and
Yury Kudryashov).
