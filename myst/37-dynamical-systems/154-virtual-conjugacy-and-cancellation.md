(sec-virtual-conjugacy-and-cancellation)=
# Virtual conjugacy and cancellation of factors

Two actions of a group by measure-preserving maps are virtually conjugate if they become isomorphic after the group is replaced by two
subgroups of finite index, which may be identified with each other by any isomorphism of groups. For the group of the integers and for two
automorphisms $S$ and $T$ of probability spaces this means that a power $S^a$ is isomorphic to a power $T^b$ for some nonzero integers $a$
and $b$. For example, let $T$ be the shift of the two-sided sequences of independent and uniformly distributed letters $0$ and $1$. Then $T$
and $T^2$ are virtually conjugate, because the second power of $T$ is the first power of $T^2$. They are not isomorphic, because their
entropies are $\log2$ and $2\log2$.

So virtual conjugacy is a coarser relation than isomorphism, and it forgets, for instance, the value of a positive entropy. This page shows
that for a certain family of actions it forgets nothing: for every countably infinite group there are free actions, mixing of every order,
that are parametrised by all the automorphisms of a probability space, such that two of them are virtually conjugate only if the parameters
are isomorphic. Up to isomorphism the parameter is even recovered from the product of the action with an arbitrary compact action and with
an arbitrary Bernoulli action.

This page contains, as its main results, the theorem that conjugacy of the actions of a countable amenable group reduces, by a continuous
map, to virtual conjugacy of free mixing actions of an arbitrary countably infinite group, with the consequence that every analytic relation
between conjugacy and virtual conjugacy of these actions is a complete analytic set ({prf:ref}`thm-virtual-conjugacy-of-mixing-actions`);
the theorem that the actions in this reduction have a common Koopman representation, that compact and Bernoulli factors can be cancelled
from products with them, and that their correlations depend on the parameter uniformly over the group
({prf:ref}`thm-common-koopman-representation-and-cancellation`); and the description of the relation that arises from virtual conjugacy when
products with Bernoulli actions are allowed ({prf:ref}`cor-conjugacy-after-bernoulli-stabilisation`).

It also contains the definition of virtual conjugacy ({prf:ref}`def-virtual-conjugacy`); rules for it, with the case of the integers
({prf:ref}`prop-rules-for-virtual-conjugacy`); the properties of actions that it preserves
({prf:ref}`prop-invariants-of-virtual-conjugacy`); the proposition that it is an analytic relation
({prf:ref}`prop-virtual-conjugacy-is-analytic`); the Bernoulli shifts and other examples that show what it does not preserve
({prf:ref}`ex-binary-shift-and-its-square`); the difference from similar relations between groups
({prf:ref}`rem-virtual-conjugacy-of-groups-and-actions`); the properties of the coded actions on which the theorems rest
({prf:ref}`prop-coded-actions-with-auxiliary-factors`); a criterion for sets of pairs of actions to be complete analytic
({prf:ref}`lem-sets-of-pairs-to-which-isomorphism-reduces`); the same results for actions with a given entropy
({prf:ref}`cor-virtual-conjugacy-at-prescribed-entropy`); and examples of factors that cannot be cancelled
({prf:ref}`ex-limits-of-cancellation`).

**Conventions.** We write $\mathbb{N}=\{0,1,2,\dots\}$. Groups are countable and discrete, a countable set may be finite, $e$ is the
identity element, and groups act from the left. A *standard probability space* is a standard Borel space with a probability measure on its
Borel sets. It may have points of positive measure, unless the measure is said to be atomless. All actions on such spaces are actions by
Borel maps that preserve the measure. The elements of the Polish space $\operatorname{Act}_G(X,\mu)$ are the homomorphisms from $G$ to
$\operatorname{Aut}(X,\mu)$, and every one of them is given by an action of $G$ on $X$, which is unique up to a null set
({prf:ref}`prop-space-of-actions-of-a-countable-group`). We denote an action and the homomorphism by the same letter $\alpha$, so that
$\alpha(g)$ is a map or its class modulo null sets.

Actions are called *isomorphic* if they are isomorphic modulo null sets ({prf:ref}`def-isomorphism-of-actions`). Actions $\alpha$ and
$\beta$ of $G$ on standard probability spaces $X$ and $Y$ are isomorphic if and only if $\beta(g)=S\alpha(g)S^{-1}$ for some
$S\in\operatorname{Iso}(X,Y)$ and all $g\in G$ ({prf:ref}`prop-space-of-actions-of-a-countable-group`(3)). If the measure of $X$ is
atomless, then two elements of $\operatorname{Act}_G(X,\mu)$ are isomorphic if and only if they are *conjugate* in the sense of
{prf:ref}`def-pmp-actions`, because every element of $\operatorname{Aut}(X,\mu)$ is represented by a Borel isomorphism
({prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`). An action is *free* if, for every $g\neq e$, the set of the fixed points of $g$
is a null set. Mixing of order $k$ is about $k+1$ sets ({prf:ref}`def-mixing-of-higher-order-for-actions`).

The product of actions $\alpha$ and $\beta$ of $G$ on $X$ and $Y$ is the action $(\alpha\times\beta)(g)=\alpha(g)\times\beta(g)$ on $X\times
Y$ with the product measure. For $T\in\operatorname{Aut}(X,\mu)$ let $\alpha_T$ be the action $\alpha_T(n)=T^n$ of $\mathbb{Z}$. The map
$T\mapsto\alpha_T$ is a homeomorphism from $\operatorname{Aut}(X,\mu)$ onto $\operatorname{Act}_{\mathbb{Z}}(X,\mu)$, since
$\operatorname{Aut}(X,\mu)$ is a topological group, and two automorphisms are isomorphic if and only if their actions of $\mathbb{Z}$ are.
The letter $\lambda$ denotes the regular representation of the group in question, and $\lambda^{(\mathbb{N})}$ its countably infinite
multiple ({prf:ref}`def-regular-representation`). We write $L^2_0(\mu)$ for the orthogonal complement of the constant functions in
$L^2(\mu)$. A relation on a subset $M$ of a Polish space $Y$ is regarded as a subset of $Y\times Y$, and a *complete analytic* set is a
$\boldsymbol{\Sigma}^1_1$-complete set ({prf:ref}`def-complete-set`).

(sec-vcc-definition)=
## Virtual conjugacy

:::{prf:definition} Virtual conjugacy
:label: def-virtual-conjugacy

Let $G$ be a countable group, and let $\alpha$ and $\alpha'$ be actions of $G$ on standard probability spaces $(W,m)$ and $(W',m')$ by Borel
maps that preserve the measures.

1. Let $H$ and $K$ be subgroups of finite index in $G$, and let $\theta\colon H\to K$ be an isomorphism of groups. An *isomorphism along*
   $\theta$ from $\alpha$ to $\alpha'$ is an element $\Psi$ of $\operatorname{Iso}(W,W')$ with

   $$
     \Psi\,\alpha(h)\,\Psi^{-1}=\alpha'(\theta(h))\qquad(h\in H).
   $$ (eq-vcc-along)

   In terms of points this means that, for every $h\in H$, $\Psi(\alpha(h)w)=\alpha'(\theta(h))\Psi(w)$ for almost every $w\in W$. For
   infinite $G$ it is the notion of {prf:ref}`def-auxiliary-factors`(4).
1. The actions $\alpha$ and $\alpha'$ are *virtually conjugate* if there are subgroups $H$ and $K$ of finite index in $G$, an isomorphism
   $\theta\colon H\to K$, and an isomorphism along $\theta$ from $\alpha$ to $\alpha'$.
1. The actions $\alpha$ and $\alpha'$ are *isomorphic up to an automorphism of* $G$ if there are an automorphism $\theta$ of $G$ and an
   isomorphism along $\theta$ from $\alpha$ to $\alpha'$, that is, if one can take $H=K=G$ in (2).
:::

The spaces $W$ and $W'$ of virtually conjugate actions are isomorphic as measure spaces, and the whole space $W$ is mapped to the whole
space $W'$. Only the group is made smaller.

:::{prf:proposition} Rules for virtual conjugacy
:label: prop-rules-for-virtual-conjugacy

Let $G$ be a countable group. All actions in the following are actions of $G$ on standard probability spaces by Borel maps that preserve the
measures.

1. Let $\Psi$ be an isomorphism along $\theta\colon H\to K$ from $\alpha$ to $\alpha'$. Then $\Psi^{-1}$ is an isomorphism along
   $\theta^{-1}$ from $\alpha'$ to $\alpha$. If $H_1$ is a subgroup of $H$ of finite index in $G$, then $\theta(H_1)$ has finite index in
   $G$, and $\Psi$ is an isomorphism along the restriction $H_1\to\theta(H_1)$ of $\theta$. If $\Psi'$ is an isomorphism along
   $\theta'\colon H'\to K'$ from $\alpha'$ to $\alpha''$, then $H_1=\theta^{-1}(K\cap H')$ and $K_1=\theta'(K\cap H')$ have finite index in
   $G$, and $\Psi'\Psi$ is an isomorphism along $H_1\to K_1$, $h\mapsto\theta'(\theta(h))$, from $\alpha$ to $\alpha''$. So virtual
   conjugacy is reflexive, symmetric, and transitive. The same holds for isomorphism up to an automorphism of $G$.
1. Isomorphic actions are isomorphic up to an automorphism of $G$, and actions that are isomorphic up to an automorphism of $G$ are
   virtually conjugate. If $G$ is finite, then any two actions of $G$ on isomorphic standard probability spaces are virtually conjugate.
1. Let $\Psi$ be an isomorphism along $\theta$ from $\alpha$ to $\alpha'$, and let $\Phi$ be an isomorphism along the same $\theta$ from
   $\beta$ to $\beta'$. Then $\Psi\times\Phi$ is an isomorphism along $\theta$ from $\alpha\times\beta$ to $\alpha'\times\beta'$.
1. Let $S$ and $T$ be automorphisms of standard probability spaces. The actions $\alpha_S(n)=S^n$ and $\alpha_T(n)=T^n$ of $\mathbb{Z}$ are
   virtually conjugate if and only if there are nonzero integers $a$ and $b$ such that $S^a$ and $T^b$ are isomorphic modulo null sets. They
   are isomorphic up to an automorphism of $\mathbb{Z}$ if and only if $S$ is isomorphic modulo null sets to $T$ or to $T^{-1}$.
:::

:::{prf:proof}
(1) The equation {eq}`eq-vcc-along` is the same as $\Psi^{-1}\alpha'(k)\Psi=\alpha(\theta^{-1}(k))$ for $k\in K$. This is the first claim.
If $H_1\subseteq H$ has finite index in $G$, then $[G:\theta(H_1)]=[G:K]\,[K:\theta(H_1)]=[G:K]\,[H:H_1]$ is finite, and {eq}`eq-vcc-along`
holds in particular for $h\in H_1$. Now let $\Psi'$ be given. Since $\theta$ is an isomorphism, $[H:H_1]=[K:K\cap H']\leq[G:H']$, so that
$H_1$ has finite index in $G$. Likewise $[K':K_1]=[H':K\cap H']\leq[G:K]$, and $K_1$ has finite index in $G$. For $h\in H_1$ we have
$\theta(h)\in K\cap H'$, and so

$$
\Psi'\Psi\,\alpha(h)\,\Psi^{-1}\Psi'^{-1}=\Psi'\alpha'(\theta(h))\Psi'^{-1}=\alpha''(\theta'(\theta(h))).
$$

Virtual conjugacy is reflexive by means of $H=K=G$ and of the identity maps, and it is symmetric and transitive by what has been shown. If
$H=K=H'=K'=G$, then $H_1=K_1=G$, which gives the last claim.

(2) For isomorphic actions one takes $H=K=G$ and the identity for $\theta$. The second claim is contained in the definition. If $G$ is
finite, then the subgroup $\{e\}$ has finite index, and every element of $\operatorname{Iso}(W,W')$ is an isomorphism along $\{e\}\to\{e\}$.

(3) For $h\in H$ the map $\Psi\times\Phi$ conjugates $\alpha(h)\times\beta(h)$ to $\alpha'(\theta(h))\times\beta'(\theta(h))$.

(4) The subgroups of finite index in $\mathbb{Z}$ are the groups $a\mathbb{Z}$ with $a\geq1$, and an isomorphism from $a\mathbb{Z}$ to
$b\mathbb{Z}$ maps $a$ to $b$ or to $-b$. So an isomorphism $\Psi$ along it satisfies $\Psi S^a\Psi^{-1}=T^{\pm b}$. Conversely let $a$ and
$b$ be nonzero integers and $\Psi S^a\Psi^{-1}=T^b$. Then $\Psi S^{an}\Psi^{-1}=T^{bn}$ for every $n\in\mathbb{Z}$, and so $\Psi$ is an
isomorphism along $a\mathbb{Z}\to b\mathbb{Z}$, $an\mapsto bn$. The second claim is the case $a\mathbb{Z}=b\mathbb{Z}=\mathbb{Z}$. By
{prf:ref}`prop-conjugation-of-automorphisms`(2) automorphisms are isomorphic modulo null sets if and only if one is conjugated to the other
by an isomorphism of the measure spaces.
:::

:::{prf:proposition} Properties preserved by virtual conjugacy
:label: prop-invariants-of-virtual-conjugacy

Let $\alpha$ and $\alpha'$ be virtually conjugate actions of a countable group $G$ on standard probability spaces $(W,m)$ and $(W',m')$ by
Borel maps that preserve the measures, and let $\theta\colon H\to K$ be an isomorphism between subgroups of finite index in $G$ such that
there is an isomorphism along $\theta$ from $\alpha$ to $\alpha'$.

1. Let $k\in\mathbb{N}$. If $\alpha$ is mixing of order $k$, then so is $\alpha'$. If $\alpha$ is weakly mixing, then so is $\alpha'$. If
   $\alpha$ is compact, then so is $\alpha'$.
1. If $\alpha$ is free, then for every element $g\in G$ of infinite order the set of the points $w'\in W'$ with $\alpha'(g)w'=w'$ is a null
   set. In particular, if $G$ has no element of finite order except $e$, then $\alpha'$ is free if $\alpha$ is free.
1. If $G$ is amenable, then

   $$
     [G:H]\,h_m(\alpha)=[G:K]\,h_{m'}(\alpha')
   $$

   for the entropies $h_m(\alpha)$ and $h_{m'}(\alpha')$ of the two actions. So these entropies are both $0$, or both positive and finite,
   or both infinite.
:::

:::{prf:proof}
Let $\Psi$ be an isomorphism along $\theta$ from $\alpha$ to $\alpha'$. We write $\alpha|_H$ for the restriction of $\alpha$ to $H$, and
$\alpha'\circ\theta$ for the action $h\mapsto\alpha'(\theta(h))$ of $H$ on $W'$. By {eq}`eq-vcc-along`, $\Psi$ is an isomorphism modulo null
sets from $\alpha|_H$ to $\alpha'\circ\theta$.

(1) Let $\alpha$ be mixing of order $k$. Then so is $\alpha|_H$ ({prf:ref}`prop-mixing-of-infinite-subgroups`(1)), and so is the isomorphic
action $\alpha'\circ\theta$. As $\theta(H)=K$ has finite index in $G$, {prf:ref}`prop-mixing-of-infinite-subgroups`(2) shows that $\alpha'$
is mixing of order $k$.

For the other two properties we compare compact vectors. Let $\gamma$ be an action of $G$ on a standard probability space $(V,\nu)$, let
$\pi$ be its Koopman representation, let $G_1$ be a subgroup of finite index in $G$, and let $r_1,\dots,r_l\in G$ with $G=\bigcup_ir_iG_1$.
For $f\in L^2(\nu)$ the orbit $\{\pi(g)f:g\in G\}$ is the union of the finitely many sets $\pi(r_i)\{\pi(g)f:g\in G_1\}$, and it contains
the orbit of $f$ under $G_1$. As the operators $\pi(r_i)$ are continuous, $f$ is a compact vector of $\gamma$ if and only if it is a compact
vector of $\gamma|_{G_1}$. An action on a standard probability space is weakly mixing if and only if all its compact vectors are constant
almost everywhere ({prf:ref}`prop-compact-vectors`(3)), and it is compact if and only if all functions in $L^2$ are compact vectors
({prf:ref}`prop-characterisations-of-compact-actions`). So $\gamma$ is weakly mixing, or compact, if and only if $\gamma|_{G_1}$ is. We
apply this to $\alpha$ and $H$ and to $\alpha'$ and $K$. The compact vectors of $\alpha'|_K$ are those of $\alpha'\circ\theta$, because the
orbits are the same, and the isomorphism $\Psi$ carries the compact vectors of $\alpha|_H$ to those of $\alpha'\circ\theta$. So $\alpha'$ is
weakly mixing, or compact, if $\alpha$ is.

(2) Let $\alpha$ be free, and let $g\in G$ have infinite order. The group $K$ has finite index, and so two of the cosets $g^iK$ with
$i\in\mathbb{N}$ are equal. Hence there is $n\geq1$ with $g^n\in K$, and $g^n\neq e$. Let $h=\theta^{-1}(g^n)$, which is not $e$. The
isomorphism $\Psi$ carries the set of the fixed points of $\alpha(h)$, which is a null set, to the set of the fixed points of
$\alpha'(g^n)$, up to null sets. So the latter is a null set, and it contains the fixed points of $\alpha'(g)$.

(3) The groups $H$ and $K$ are amenable ({prf:ref}`thm-amenable-permanence`(2)). By {prf:ref}`prop-entropy-and-subgroups`(1) the entropy of
$\alpha|_H$ is $[G:H]\,h_m(\alpha)$, and the entropy of $\alpha'|_K$ is $[G:K]\,h_{m'}(\alpha')$. The entropies of $\alpha'|_K$ and of
$\alpha'\circ\theta$ are the same, since in the definition of the entropy only the group and its finite subsets are renamed by $\theta$. The
isomorphic actions $\alpha|_H$ and $\alpha'\circ\theta$ have the same entropy
({prf:ref}`prop-properties-of-the-entropy-of-an-amenable-group-action`(3)).
:::

:::{prf:proposition} Virtual conjugacy is an analytic relation
:label: prop-virtual-conjugacy-is-analytic

Let $G$ be a countable group, and let $(X,\mu)$ and $(X',\mu')$ be standard probability spaces. In the Polish space
$\operatorname{Act}_G(X,\mu)\times\operatorname{Act}_G(X',\mu')$ the set of the pairs $(\alpha,\alpha')$ of virtually conjugate actions is
analytic, and so is the set of the pairs of actions that are isomorphic up to an automorphism of $G$. In particular these two relations are
analytic equivalence relations on $\operatorname{Act}_G(X,\mu)$.
:::

:::{prf:proof}
If $\operatorname{Iso}(X,X')$ is empty, then both sets are empty. Otherwise it is a Polish space
({prf:ref}`thm-automorphism-group-is-polish`(1)). We code subgroups of $G$ and isomorphisms between them by the points of the compact
metrizable space $P=\{0,1\}^G\times\{0,1\}^G\times\{0,1\}^{G\times G}$, whose elements are regarded as triples $(H,K,R)$ of sets
$H,K\subseteq G$ and $R\subseteq G\times G$. Let $\Theta\subseteq P$ be the set of the triples such that $H$ and $K$ are subgroups of finite
index in $G$ and $R=\{(h,\theta(h)):h\in H\}$ for an isomorphism $\theta\colon H\to K$. This is the set of the triples with the following
properties:

- (a) $e\in H$, and $g^{-1}h\in H$ for all $g,h\in H$, and the same for $K$;
- (b) there is a finite set $D\subseteq G$ such that for every $g\in G$ there is $d\in D$ with $d^{-1}g\in H$, and the same for $K$;
- (c) $R\subseteq H\times K$; for every $h\in H$ there is $k\in G$ with $(h,k)\in R$; for every $k\in K$ there is $h\in G$ with $(h,k)\in
  R$; if $(h,k)$ and $(h_1,k_1)$ belong to $R$, then $h=h_1$ if and only if $k=k_1$; and if $(h,k)$ and $(h_1,k_1)$ belong to $R$, then so
  does $(hh_1,kk_1)$.

For given elements of $G$ the condition that they belong to $H$, or to $K$, or that a pair belongs to $R$, defines an open and closed subset
of $P$. The quantifiers in (a), (b), and (c) run through countable sets, since $G$ has only countably many finite subsets. So $\Theta$ is a
Borel set.

Let $\mathcal{D}$ be the set of the points $\big((\alpha,\alpha'),(H,K,R),\Psi\big)$ of
$\operatorname{Act}_G(X,\mu)\times\operatorname{Act}_G(X',\mu')\times P\times\operatorname{Iso}(X,X')$ such that $(H,K,R)\in\Theta$ and such
that, for all $h,k\in G$,

$$
(h,k)\notin R\qquad\text{or}\qquad\Psi\,\alpha(h)=\alpha'(k)\,\Psi .
$$

The composition of isomorphisms is continuous ({prf:ref}`thm-automorphism-group-is-polish`(2)), and so for given $h$ and $k$ the equation on
the right defines a closed set. Hence $\mathcal{D}$ is a Borel set. The set of the pairs of virtually conjugate actions is the projection of
$\mathcal{D}$ to the first two coordinates, and therefore it is analytic ({prf:ref}`prop-analytic-projections`). For the second set one adds
the condition $H=K=G$, which defines a closed subset of $P$. The last claim follows from {prf:ref}`prop-rules-for-virtual-conjugacy`(1).
:::

The next example shows that virtual conjugacy is strictly coarser than conjugacy, also among the free actions of $\mathbb{Z}$ that are
mixing of every order, and that it preserves neither the ergodicity nor, for groups with elements of finite order, the freeness of an
action.

:::{prf:example} The binary shift and its square
:label: ex-binary-shift-and-its-square

For an integer $r\geq2$ let $\sigma_r$ be the two-sided Bernoulli shift with $r$ letters of the measure $\frac1r$ each. The action
$n\mapsto\sigma_r^n$ of $\mathbb{Z}$ is isomorphic to the Bernoulli action of $\mathbb{Z}$ with this base by means of the map
$(x_i)_i\mapsto(x_{-i})_i$. So it is free ({prf:ref}`prop-bernoulli-actions-are-free`(1)) and mixing of every order
({prf:ref}`ex-mixing-of-group-actions`(1)), and the same holds for the actions $n\mapsto\sigma_r^{an}$ with $a\neq0$, because mixing of a
given order passes to subgroups ({prf:ref}`prop-mixing-of-infinite-subgroups`(1)). The same map is an isomorphism from $\sigma_r$ to
$\sigma_r^{-1}$. The entropy of $\sigma_r$ is $\log r$ ({prf:ref}`thm-entropy-of-bernoulli-shifts`).

1. The actions of $\mathbb{Z}$ that are given by $\sigma_2$ and by $\sigma_2^2$ are virtually conjugate, with $H=2\mathbb{Z}$,
   $K=\mathbb{Z}$, $\theta(2n)=n$, and with the identity for $\Psi$. The entropy of $\sigma_2^2$ is $2\log2=\log4$
   ({prf:ref}`thm-measure-entropy-of-powers`), and in fact $\sigma_2^2$ is isomorphic to $\sigma_4$, because a pair of letters $0$ and $1$
   is one of four letters ({prf:ref}`prop-blocks-of-letters`). Since the entropy does not change under isomorphisms
   ({prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`), $\sigma_2$ and $\sigma_2^2$ are not isomorphic. As $\sigma_2^{-1}$ is
   isomorphic to $\sigma_2$, the two actions are not isomorphic up to an automorphism of $\mathbb{Z}$ either.
1. The actions that are given by $\sigma_r$ and $\sigma_s$ are virtually conjugate if and only if $r^a=s^b$ for some integers $a,b\geq1$. We
   use the description by powers in {prf:ref}`prop-rules-for-virtual-conjugacy`(4). If $r^a=s^b$, then $\sigma_r^a$ and $\sigma_s^b$ are
   both isomorphic to the shift with $r^a$ letters ({prf:ref}`prop-blocks-of-letters`). Conversely, if $\sigma_r^a$ and $\sigma_s^b$ are
   isomorphic for nonzero integers $a$ and $b$, then $|a|\log r=|b|\log s$, since $\sigma_r^a$ is isomorphic to $\sigma_r^{|a|}$ and has the
   entropy $|a|\log r$. For example, the shifts with four and with eight letters are virtually conjugate, and the shifts with two and with
   three letters are not.
1. Let $\mathbb{Z}$ act on the two points $0$ and $1$, each of the measure $\frac12$, such that the generator $1$ interchanges them. The
   square of this map is the identity. So this action, which is ergodic, is virtually conjugate to the action by the identity on the same
   space, which is not ergodic.
1. Let $G=\mathbb{Z}\times\mathbb{Z}/2\mathbb{Z}$, and let $V=\{0,1\}^{\mathbb{Z}}\times\mathbb{Z}/2\mathbb{Z}$ with the product of the
   Bernoulli measure and of the uniform measure. The formulas

   $$
     (n,i)(x,j)=(\sigma_2^nx,j+i)\qquad\text{and}\qquad(n,i)(x,j)=(\sigma_2^nx,j)
   $$

   define two actions of $G$ on $V$. They are equal on the subgroup $\mathbb{Z}\times\{0\}$ of index $2$, and so they are virtually
   conjugate. The first action is free, since $\sigma_2^n$ has almost no fixed points for $n\neq0$, and since $(0,1)$ changes $j$. The
   second one is not free. This is consistent with {prf:ref}`prop-invariants-of-virtual-conjugacy`(2), because $(0,1)$ has finite order.
:::

:::{prf:remark} Similar relations between groups
:label: rem-virtual-conjugacy-of-groups-and-actions

Virtual conjugacy is a relation between two actions of one group. It should not be confused with the following two relations between groups.
Two groups are commensurable if they have isomorphic subgroups of finite index ({prf:ref}`thm-commensurability`). They are virtually
isomorphic if they have subgroups of finite index that become isomorphic after each of them is divided by a finite normal subgroup
({prf:ref}`thm-virtual-isomorphism`). A group $G$ is always related to itself in both ways, and so the existence of $H$, $K$, and $\theta$
in {prf:ref}`def-virtual-conjugacy` is no condition on $G$. The condition is that $\theta$ is compatible with an isomorphism between the
spaces.

The definition does not allow that a space is replaced by a subset of positive measure, or by the quotient by a finite group. A relation
that admits such changes in addition is coarser in general. For example, let $\mathbb{Z}/2\mathbb{Z}$ act on two points of the measure
$\frac12$ by interchanging them. The quotient by the group is a space with one point, and so is the subset that contains only one of the two
points, which is invariant under the trivial subgroup of index $2$. But the given action is not virtually conjugate to the action on a space
with one point, because the two spaces are not isomorphic.
:::

(sec-vcc-mixing)=
## Virtual conjugacy of mixing actions

We use the coded actions of {prf:ref}`def-coding-of-actions-by-mixing-actions`. From an action $\alpha$ of a group $L$ on a space $A$ and
from coding data for $L$ and for an infinite group $G$ they form an action $W(\alpha)$ of $G$ on a space $Z_A$, which contains the action on
a fixed space $B$, the singular base, as a factor. The base is chosen such that a part of its Koopman representation is disjoint from the
regular representation. A *pair of auxiliary factors* for $G$ consists of a compact action of $G$ on a space $C$ and of an action of $G$ on
a space $Z$ whose Koopman representation on $L^2_0$ embeds in a multiple of the regular representation
({prf:ref}`def-auxiliary-factors`(2)). Spaces with one point are allowed. For example, $C$ can be a compact metrizable group on which $G$
acts by the translations with the values of a homomorphism $G\to C$, and $Z$ can be the space of any Bernoulli action of $G$ with a standard
base ({prf:ref}`prop-bernoulli-koopman-representation`(1)). The next proposition collects what is known about the products of coded actions
with such pairs.

:::{prf:proposition} Coded actions with auxiliary factors
:label: prop-coded-actions-with-auxiliary-factors

Let coding data for a countable group $L$ and a countably infinite group $G$ be given, let $\lambda$ be the regular representation of $G$,
let $(B,\mu_B)$ be the singular base of the data, and let $\pi_B$ be the restriction of the Koopman representation of the action of $G$ on
$B$ to $L^2_0(\mu_B)$. Let $(A,\mu_A)$ and $(A',\mu_{A'})$ be standard probability spaces.

1. Let $\alpha$ and $\alpha'$ be actions of $L$ on $(A,\mu_A)$ and on $(A',\mu_{A'})$, and let $(C,Z)$ and $(C',Z')$ be pairs of auxiliary
   factors for $G$. If the actions $W(\alpha)\times C\times Z$ and $W(\alpha')\times C'\times Z'$ of $G$ are virtually conjugate, then
   $\alpha$ and $\alpha'$ are isomorphic modulo null sets.
1. For every action $\alpha$ of $L$ on $(A,\mu_A)$ the restriction of the Koopman representation of $W(\alpha)$ to $L^2_0(m_A)$ is
   equivalent to $\pi_B\oplus\lambda^{(\mathbb{N})}$. The representation $\pi_B$ has a subrepresentation on a nonzero space that is disjoint
   from every representation that embeds in a multiple of $\lambda$.
1. Let $\alpha_n\to\alpha$ in $\operatorname{Act}_L(A,\mu_A)$. Then for every $k\in\mathbb{N}$ and all Borel sets $M_0,\dots,M_k\subseteq
   Z_A$

   $$
     \begin{aligned}
     \sup_{g_0,\dots,g_k\in G}\Big|&m_A\Big(\bigcap_{i=0}^kW(\alpha_n)(g_i)^{-1}(M_i)\Big)\\
     &-m_A\Big(\bigcap_{i=0}^kW(\alpha)(g_i)^{-1}(M_i)\Big)\Big|\longrightarrow0\qquad(n\to\infty).
     \end{aligned}
   $$
:::

:::{prf:proof}
Let $(\Gamma,q)$ be the coding group, let $\Delta$ be the kernel of $q$, let $(F,\widetilde c)$ be the labelled subrelation of the coding
data, and let $\rho_\alpha$ be the action of $\Gamma$ on $A\times\Omega$ as in {prf:ref}`def-coding-of-actions-by-mixing-actions`(3), so
that $W(\alpha)=X(\rho_\alpha)$. We identify $L$ with $\Gamma/\Delta$ by means of $q$.

(1) Let $\Psi$ be an isomorphism along an isomorphism $\theta\colon H\to K$ between subgroups of finite index in $G$, from
$X(\rho_\alpha)\times C\times Z$ to $X(\rho_{\alpha'})\times C'\times Z'$. The base is singular, $(F,\widetilde c)$ is sparse and has
controlled returns, and every class of the orbit equivalence relation of the base contains infinitely many classes of $F$. By the definition
of a coding group $\Delta$ is infinite and invariant under all automorphisms of $\Gamma$, and every automorphism of $\Gamma$ induces an
inner automorphism of $L$. So the hypotheses of {prf:ref}`cor-recovery-of-an-action-of-a-quotient-group`(3) are satisfied, and its last
claim says that $\alpha$ and $\alpha'$ are isomorphic modulo null sets.

(2) Let $M_B\subseteq L^2(m_A)$ be the closed subspace of the functions that depend only on the coordinate in $B$. It contains the
constants, and it is invariant, because the projection $Z_A\to B$ is a factor map. So $L^2_0(m_A)$ is the orthogonal sum of $M_B\cap
L^2_0(m_A)$ and of the orthogonal complement of $M_B$ in $L^2(m_A)$. The composition with the projection $Z_A\to B$ is an equivalence
between $\pi_B$ and the representation on the first summand. The measure $\mu_A\otimes\omega$ of the set $\{(a,s)\in A\times\Omega:s_e=1\}$
is $\frac12$. As $(F,\widetilde c)$ is sparse, {prf:ref}`prop-koopman-representation-of-the-extension`(2) shows that the representation on
the second summand is equivalent to $\lambda^{(\mathbb{N})}$. By {prf:ref}`def-auxiliary-factors`(1) there is an infinite-dimensional
invariant closed subspace $H_1$ of $L^2_0(\mu_B)$ such that the restriction of $\pi_B$ to $H_1$ is disjoint from every representation that
embeds in a multiple of $\lambda$.

(3) The map $\alpha\mapsto\rho_\alpha$ is continuous ({prf:ref}`cor-recovery-of-an-action-of-a-quotient-group`(2)), and so
$\rho_{\alpha_n}\to\rho_\alpha$. The action on the singular base is mixing of every order ({prf:ref}`def-auxiliary-factors`(1) and
{prf:ref}`cor-mixing-gaussian-action-disjoint-from-the-regular-representation`(1)). Since $(F,\widetilde c)$ is sparse, the weight $w_F$ is
square summable on $G$, and in particular it vanishes at infinity. So the claim is {prf:ref}`prop-uniform-continuity-of-correlations`.
:::

The next lemma differs from {prf:ref}`lem-relations-to-which-isomorphism-reduces` mainly in one point: the set of pairs need not be an
equivalence relation. It can be any set that separates the pairs of isomorphic automorphisms from the pairs of automorphisms that are not
isomorphic.

:::{prf:lemma} Sets of pairs to which isomorphism reduces
:label: lem-sets-of-pairs-to-which-isomorphism-reduces

Let $(A,\mu_A)$ be a standard probability space whose measure is atomless, let $Y$ be a Polish space, and let
$\Phi\colon\operatorname{Act}_{\mathbb{Z}}(A,\mu_A)\to Y$ be a continuous map. Let $\mathcal{R}\subseteq Y\times Y$ be a set such that, for
all $\alpha,\alpha'\in\operatorname{Act}_{\mathbb{Z}}(A,\mu_A)$, the actions $\alpha$ and $\alpha'$ are isomorphic modulo null sets if and
only if $(\Phi(\alpha),\Phi(\alpha'))\in\mathcal{R}$. Then $\mathcal{R}$ is $\boldsymbol{\Sigma}^1_1$-hard and not a Borel set. If
$\mathcal{R}$ is analytic, then it is $\boldsymbol{\Sigma}^1_1$-complete.
:::

:::{prf:proof}
Let $t\mapsto T_t$ be the continuous map from the space $\mathrm{Tr}_\infty$ of the trees of unbounded height to the ergodic automorphisms
of $(A,\mu_A)$ in {prf:ref}`thm-tree-of-ergodic-automorphisms`. For $t\in\mathrm{Tr}_\infty$ let

$$
f(t)=\big(\Phi(\alpha_{T_t}),\Phi(\alpha_{T_t^{-1}})\big)\in Y\times Y,\qquad\alpha_T(n)=T^n .
$$

Since $\operatorname{Aut}(A,\mu_A)$ is a topological group ({prf:ref}`thm-automorphism-group-is-polish`(2)), the map $f$ is continuous. The
tree $t$ is ill-founded if and only if $T_t$ and $T_t^{-1}$ are isomorphic modulo null sets
({prf:ref}`thm-tree-of-ergodic-automorphisms`(1)), hence if and only if the actions $\alpha_{T_t}$ and $\alpha_{T_t^{-1}}$ are
({prf:ref}`prop-conjugation-of-automorphisms`(2)), and hence if and only if $f(t)\in\mathcal{R}$. So the claims follow from
{prf:ref}`cor-sets-to-which-ill-founded-trees-reduce`.
:::

:::{prf:theorem} Virtual conjugacy of mixing actions
:label: thm-virtual-conjugacy-of-mixing-actions

Let $G$ be a countably infinite group, and let $(X,\mu)$ be a standard probability space whose measure is atomless.

1. Let $L$ be a countable amenable group, and let $(A,\mu_A)$ be a standard probability space. There is a homeomorphism $\Xi$ from
   $\operatorname{Act}_L(A,\mu_A)$ onto a closed subset of $\operatorname{Act}_G(X,\mu)$ with values in $\mathrm{FM}^0_G(X,\mu)$, that is,
   all actions $\Xi(\alpha)$ are free, mixing of every order, and of Rokhlin entropy $0$, such that for all
   $\alpha,\alpha'\in\operatorname{Act}_L(A,\mu_A)$ the following are equivalent:

   - (a) $\alpha$ and $\alpha'$ are isomorphic modulo null sets;
   - (b) $\Xi(\alpha)$ and $\Xi(\alpha')$ are conjugate;
   - (c) $\Xi(\alpha)$ and $\Xi(\alpha')$ are isomorphic up to an automorphism of $G$;
   - (d) $\Xi(\alpha)$ and $\Xi(\alpha')$ are virtually conjugate.
1. In (1) let $G=\mathbb{Z}$, and let $T_\alpha=\Xi(\alpha)(1)\in\operatorname{Aut}(X,\mu)$. If $T_\alpha^a$ and $T_{\alpha'}^b$ are
   isomorphic modulo null sets for some nonzero integers $a$ and $b$, then $\alpha$ and $\alpha'$ are isomorphic modulo null sets, and so
   are $T_\alpha$ and $T_{\alpha'}$.
1. Let $\mathrm{FM}^0_G(X,\mu)\subseteq M\subseteq\operatorname{Act}_G(X,\mu)$, and let $\mathcal{R}\subseteq M\times M$ be a set that
   contains all pairs of conjugate elements of $M$ and such that the two members of every pair in $\mathcal{R}$ are virtually conjugate.
   Then $\mathcal{R}$ is a $\boldsymbol{\Sigma}^1_1$-hard subset of $\operatorname{Act}_G(X,\mu)\times\operatorname{Act}_G(X,\mu)$, and it
   is not a Borel set. If $\mathcal{R}$ is analytic, then it is $\boldsymbol{\Sigma}^1_1$-complete. In particular, if $M$ is a Borel set,
   then virtual conjugacy on $M$ and isomorphism up to an automorphism of $G$ on $M$ are complete analytic equivalence relations.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-existence-of-coding-data` there are coding data for $L$ and $G$ that have entropy zero. The measure $m_A$ on $Z_A$ is
atomless ({prf:ref}`prop-properties-of-coded-actions`(4)), and so there is $J\in\operatorname{Iso}(Z_A,X)$
({prf:ref}`thm-atomless-measures-on-standard-borel-spaces`). We put

$$
\Xi(\alpha)(g)=J\,W(\alpha)(g)\,J^{-1}\qquad(\alpha\in\operatorname{Act}_L(A,\mu_A),\ g\in G).
$$ (eq-vcc-reduction)

By {prf:ref}`prop-properties-of-coded-actions`(2) the map $\alpha\mapsto W(\alpha)$ is a homeomorphism onto a closed subset of the space
$\operatorname{Act}_G(Z_A,m_A)$, and $\theta\mapsto J\theta J^{-1}$ is an isomorphism of topological groups from
$\operatorname{Aut}(Z_A,m_A)$ onto $\operatorname{Aut}(X,\mu)$ ({prf:ref}`prop-conjugation-of-automorphisms`(1)), which induces a
homeomorphism from $\operatorname{Act}_G(Z_A,m_A)$ onto $\operatorname{Act}_G(X,\mu)$. So $\Xi$ is a homeomorphism onto a closed set. The
actions $\Xi(\alpha)$ and $W(\alpha)$ are isomorphic. The action $W(\alpha)$ is free, mixing of every order, and of Rokhlin entropy $0$
({prf:ref}`prop-properties-of-coded-actions`(1)), and these properties do not change under isomorphisms modulo null sets; for the Rokhlin
entropy this is {prf:ref}`prop-zero-rokhlin-entropy`(1). Hence $\Xi(\alpha)\in\mathrm{FM}^0_G(X,\mu)$.

If (a) holds, then $W(\alpha)$ and $W(\alpha')$ are isomorphic ({prf:ref}`prop-properties-of-coded-actions`(3)), and so are $\Xi(\alpha)$
and $\Xi(\alpha')$. As $\mu$ is atomless, they are conjugate ({prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`). By
{prf:ref}`prop-rules-for-virtual-conjugacy`(2), (b) implies (c), and (c) implies (d). Let (d) hold. By
{prf:ref}`prop-rules-for-virtual-conjugacy`(1) and (2) the actions $W(\alpha)$ and $W(\alpha')$ are virtually conjugate. Actions on spaces
with one point form a pair of auxiliary factors, and the products of $W(\alpha)$ and of $W(\alpha')$ with them are $W(\alpha)$ and
$W(\alpha')$. So {prf:ref}`prop-coded-actions-with-auxiliary-factors`(1) gives (a).

(2) By {prf:ref}`prop-rules-for-virtual-conjugacy`(4) the actions $\Xi(\alpha)$ and $\Xi(\alpha')$ are virtually conjugate. So $\alpha$ and
$\alpha'$ are isomorphic, and $\Xi(\alpha)$ and $\Xi(\alpha')$ are conjugate, by (1).

(3) The group $\mathbb{Z}$ is amenable ({prf:ref}`thm-amenable-permanence`(1)). Let $\Xi$ be the map in (1) for $L=\mathbb{Z}$ and
$(A,\mu_A)=(X,\mu)$. Its values belong to $M$. If $\alpha$ and $\alpha'$ are isomorphic, then $\Xi(\alpha)$ and $\Xi(\alpha')$ are conjugate
elements of $M$, and so $(\Xi(\alpha),\Xi(\alpha'))\in\mathcal{R}$. If $(\Xi(\alpha),\Xi(\alpha'))\in\mathcal{R}$, then $\Xi(\alpha)$ and
$\Xi(\alpha')$ are virtually conjugate, and so $\alpha$ and $\alpha'$ are isomorphic. Hence the claims on $\mathcal{R}$ are
{prf:ref}`lem-sets-of-pairs-to-which-isomorphism-reduces` with $Y=\operatorname{Act}_G(X,\mu)$ and $\Phi=\Xi$. Let $M$ be a Borel set. The
pairs of elements of $M$ that are virtually conjugate, and those that are isomorphic up to an automorphism of $G$, form analytic sets
({prf:ref}`prop-virtual-conjugacy-is-analytic` and {prf:ref}`prop-analytic-closure`). Both sets contain the pairs of conjugate elements and
consist of pairs of virtually conjugate elements, by {prf:ref}`prop-rules-for-virtual-conjugacy`(2).
:::

Item (3) applies to all the Borel sets $M$ in {prf:ref}`cor-conjugacy-of-mixing-actions-complete-analytic`(3), for example to the set of the
free ergodic actions and to the set of the free mixing actions. A similar statement holds for the closed image $N$ of the map $\Xi$, if
$L=\mathbb{Z}$ and if the measure $\mu_A$ is atomless. By item (1) conjugacy and virtual conjugacy are the same relation on $N$. The set of
the pairs of conjugate elements of $N$ is analytic, because $N$ is closed and conjugacy is an analytic relation
({prf:ref}`prop-conjugacy-is-analytic`(1)). So it is a complete analytic set by {prf:ref}`lem-sets-of-pairs-to-which-isomorphism-reduces`.

(sec-vcc-products)=
## Products with compact and Bernoulli actions

:::{prf:theorem} A common Koopman representation, and cancellation of factors
:label: thm-common-koopman-representation-and-cancellation

Let $L$ be a countable amenable group, let $G$ be a countably infinite group with the regular representation $\lambda$, let $(A,\mu_A)$ be a
standard probability space, and let $(X,\mu)$ be a standard probability space whose measure is atomless. The map
$\Xi\colon\operatorname{Act}_L(A,\mu_A)\to\operatorname{Act}_G(X,\mu)$ in {prf:ref}`thm-virtual-conjugacy-of-mixing-actions`(1) can be
chosen such that it has the following further properties.

1. There is a unitary representation $\kappa$ of $G$ on a separable Hilbert space such that, for every
   $\alpha\in\operatorname{Act}_L(A,\mu_A)$, the restriction of the Koopman representation of $\Xi(\alpha)$ to $L^2_0(\mu)$ is equivalent to
   $\kappa\oplus\lambda^{(\mathbb{N})}$. In particular the Koopman representations of all actions $\Xi(\alpha)$ are equivalent to each
   other. The representation $\kappa$ has a subrepresentation on a nonzero space that is disjoint from every representation that embeds in a
   multiple of $\lambda$, and $\kappa$ does not embed in a multiple of $\lambda$.
1. Let $\alpha,\alpha'\in\operatorname{Act}_L(A,\mu_A)$, and let $(C,Z)$ and $(C',Z')$ be pairs of auxiliary factors for $G$, that is, $G$
   acts on $C$ and $C'$ by compact actions, and the restrictions of the Koopman representations of the actions on $Z$ and $Z'$ to the
   orthogonal complements of the constants embed in multiples of $\lambda$. If

   $$
     \Xi(\alpha)\times C\times Z\qquad\text{and}\qquad\Xi(\alpha')\times C'\times Z'
   $$

   are virtually conjugate, then $\alpha$ and $\alpha'$ are isomorphic modulo null sets, and $\Xi(\alpha)$ and $\Xi(\alpha')$ are conjugate.
1. Let $\alpha_n\to\alpha$ in $\operatorname{Act}_L(A,\mu_A)$, let $k\in\mathbb{N}$, and let $M_0,\dots,M_k\subseteq X$ be Borel sets. Then

   $$
     \begin{aligned}
     \sup_{g_0,\dots,g_k\in G}\Big|&\mu\Big(\bigcap_{i=0}^k\Xi(\alpha_n)(g_i)^{-1}(M_i)\Big)\\
     &-\mu\Big(\bigcap_{i=0}^k\Xi(\alpha)(g_i)^{-1}(M_i)\Big)\Big|\longrightarrow0\qquad(n\to\infty).
     \end{aligned}
   $$ (eq-vcc-uniform)

Moreover let $\mathrm{FM}^0_G(X,\mu)\subseteq M\subseteq\operatorname{Act}_G(X,\mu)$, and let $\mathcal{R}\subseteq M\times M$ be a set that
contains all pairs of conjugate elements of $M$ and such that for every pair $(\xi,\xi')\in\mathcal{R}$ there are pairs $(C,Z)$ and
$(C',Z')$ of auxiliary factors for $G$ for which $\xi\times C\times Z$ and $\xi'\times C'\times Z'$ are virtually conjugate. Then
$\mathcal{R}$ is a $\boldsymbol{\Sigma}^1_1$-hard subset of $\operatorname{Act}_G(X,\mu)\times\operatorname{Act}_G(X,\mu)$ and not a Borel
set, and if $\mathcal{R}$ is analytic, then it is $\boldsymbol{\Sigma}^1_1$-complete.
:::

:::{prf:proof}
Let $\Xi$ be the map {eq}`eq-vcc-reduction` in the proof of {prf:ref}`thm-virtual-conjugacy-of-mixing-actions`, which is formed with coding
data of entropy zero and with an isomorphism $J\in\operatorname{Iso}(Z_A,X)$. It has been shown there that $\Xi$ has the properties in that
theorem.

(1) The operator $f\mapsto f\circ J^{-1}$ from $L^2(m_A)$ to $L^2(\mu)$ is unitary, it maps $L^2_0(m_A)$ onto $L^2_0(\mu)$, and it is an
equivalence between the Koopman representations of $W(\alpha)$ and of $\Xi(\alpha)$. So the first claim and the claim on the
subrepresentation are {prf:ref}`prop-coded-actions-with-auxiliary-factors`(2), where $\kappa=\pi_B$ depends only on the coding data. The
Koopman representation on $L^2(\mu)$ is the sum of the trivial representation on the constants and of the representation on $L^2_0(\mu)$,
and so all these representations are equivalent. If $\kappa$ embedded in a multiple of $\lambda$, then so would its subrepresentation on a
nonzero space, and this subrepresentation would be disjoint from itself, which is impossible.

(2) The map $J\times\mathrm{id}$ is an isomorphism from $W(\alpha)\times C\times Z$ to $\Xi(\alpha)\times C\times Z$, and the same holds for
$\alpha'$. By {prf:ref}`prop-rules-for-virtual-conjugacy`(1) and (2) the actions $W(\alpha)\times C\times Z$ and $W(\alpha')\times C'\times
Z'$ are virtually conjugate. So $\alpha$ and $\alpha'$ are isomorphic ({prf:ref}`prop-coded-actions-with-auxiliary-factors`(1)), and
$\Xi(\alpha)$ and $\Xi(\alpha')$ are conjugate by {prf:ref}`thm-virtual-conjugacy-of-mixing-actions`(1).

(3) The map $J$ preserves the measures and conjugates $W(\alpha_n)(g)$ to $\Xi(\alpha_n)(g)$ and $W(\alpha)(g)$ to $\Xi(\alpha)(g)$. So the
claim is {prf:ref}`prop-coded-actions-with-auxiliary-factors`(3) for the sets $J^{-1}(M_i)$.

For the last claim we take $L=\mathbb{Z}$, which is amenable ({prf:ref}`thm-amenable-permanence`(1)), and $(A,\mu_A)=(X,\mu)$. The values of
$\Xi$ belong to $M$. If $\alpha,\alpha'\in\operatorname{Act}_{\mathbb{Z}}(X,\mu)$ are isomorphic, then $\Xi(\alpha)$ and $\Xi(\alpha')$ are
conjugate, and so $(\Xi(\alpha),\Xi(\alpha'))\in\mathcal{R}$. If $(\Xi(\alpha),\Xi(\alpha'))\in\mathcal{R}$, then $\alpha$ and $\alpha'$ are
isomorphic by (2). So the claim follows from {prf:ref}`lem-sets-of-pairs-to-which-isomorphism-reduces`.
:::

By item (1) no property of an action that depends only on its Koopman representation distinguishes two of the actions $\Xi(\alpha)$. Item
(3) is stronger than the continuity of $\Xi$, which gives the convergence only for each single tuple $(g_0,\dots,g_k)$. In item (2) nothing
relates $C$ to $C'$ or $Z$ to $Z'$. The statement is about products. It says nothing about an action that has $\Xi(\alpha)$ and $C$ as
factors without being their product.

For products with Bernoulli actions one fixed action suffices, and it leads to a relation that is defined for all actions of $G$.

:::{prf:corollary} Conjugacy after products with Bernoulli actions
:label: cor-conjugacy-after-bernoulli-stabilisation

Let $G$ be a countably infinite group, let $(X,\mu)$ be a standard probability space whose measure is atomless, and let $\upsilon$ be the
Bernoulli action of $G$ on $U=[0,1]^G$ whose base is $[0,1]$ with Lebesgue measure.

1. Let $\xi$ and $\xi'$ be actions of $G$ on standard probability spaces by Borel maps that preserve the measures. The actions
   $\xi\times\upsilon$ and $\xi'\times\upsilon$ are virtually conjugate if and only if there are Bernoulli actions $\beta$ and $\beta'$ of
   $G$, whose bases are standard probability spaces, such that $\xi\times\beta$ and $\xi'\times\beta'$ are virtually conjugate. The same is
   true with “isomorphic modulo null sets” in place of “virtually conjugate” in both conditions.
1. Let $\mathcal{S}$ be the set of the pairs $(\xi,\xi')$ in $\operatorname{Act}_G(X,\mu)\times\operatorname{Act}_G(X,\mu)$ for which
   $\xi\times\upsilon$ and $\xi'\times\upsilon$ are virtually conjugate, and let $\mathcal{S}_0$ be the set of the pairs for which
   $\xi\times\upsilon$ and $\xi'\times\upsilon$ are isomorphic modulo null sets. Both sets are analytic equivalence relations on
   $\operatorname{Act}_G(X,\mu)$. Conjugate actions form a pair in $\mathcal{S}_0$, virtually conjugate actions form a pair in
   $\mathcal{S}$, and $\mathcal{S}_0\subseteq\mathcal{S}$.
1. If $G$ is amenable, then there are $\xi,\xi'\in\mathrm{FM}_G(X,\mu)$ with $(\xi,\xi')\in\mathcal{S}_0$ that are not virtually conjugate.
   For $G=\mathbb{Z}$ one can take actions that are isomorphic to those given by the two-sided Bernoulli shifts with two and with three
   letters of equal measure.
1. Let $L$ be a countable amenable group, let $(A,\mu_A)$ be a standard probability space, and let
   $\Xi\colon\operatorname{Act}_L(A,\mu_A)\to\operatorname{Act}_G(X,\mu)$ be a map as in
   {prf:ref}`thm-common-koopman-representation-and-cancellation`. For all $\alpha,\alpha'\in\operatorname{Act}_L(A,\mu_A)$ the following are
   equivalent: $\alpha$ and $\alpha'$ are isomorphic modulo null sets; $(\Xi(\alpha),\Xi(\alpha'))\in\mathcal{S}_0$;
   $(\Xi(\alpha),\Xi(\alpha'))\in\mathcal{S}$. So on the image of $\Xi$ conjugacy, virtual conjugacy, $\mathcal{S}_0$, and $\mathcal{S}$ are
   the same relation. If $M$ is a Borel set with $\mathrm{FM}^0_G(X,\mu)\subseteq M\subseteq\operatorname{Act}_G(X,\mu)$, then
   $\mathcal{S}\cap(M\times M)$ and $\mathcal{S}_0\cap(M\times M)$ are complete analytic sets, and so they are not Borel sets.
:::

:::{prf:proof}
*An isomorphism of $\upsilon$ along $\theta$.* Let $\theta\colon H\to K$ be an isomorphism between subgroups of finite index in $G$. We show
that there is an isomorphism along $\theta$ from $\upsilon$ to $\upsilon$. Let $\upsilon_H$ and $\upsilon_K$ be the Bernoulli actions of $H$
and $K$ with the base $[0,1]$. As Lebesgue measure is atomless, the restriction of $\upsilon$ to $H$ is isomorphic to $\upsilon_H$ by some
$\Phi_H\in\operatorname{Iso}(U,[0,1]^H)$, and the restriction of $\upsilon$ to $K$ is isomorphic to $\upsilon_K$ by some
$\Phi_K\in\operatorname{Iso}(U,[0,1]^K)$ ({prf:ref}`prop-bernoulli-restriction-to-subgroups`(4)). The map $\tau(x)=x\circ\theta^{-1}$ from
$[0,1]^H$ to $[0,1]^K$ is an isomorphism of measure spaces with $\tau\,\upsilon_H(h)=\upsilon_K(\theta(h))\,\tau$ for $h\in H$
({prf:ref}`prop-bernoulli-restriction-to-subgroups`(2), for the isomorphism $\theta^{-1}\colon K\to H$). Hence $\Phi=\Phi_K^{-1}\tau\Phi_H$
satisfies $\Phi\,\upsilon(h)\,\Phi^{-1}=\upsilon(\theta(h))$ for $h\in H$. If $H=K=G$ and $\theta$ is the identity, one can take the
identity for $\Phi$.

(1) One direction holds with $\beta=\beta'=\upsilon$. For the other direction let $\Psi$ be an isomorphism along $\theta\colon H\to K$ from
$\xi\times\beta$ to $\xi'\times\beta'$, and let $\Phi$ be an isomorphism along $\theta$ from $\upsilon$ to $\upsilon$. Then $\Psi\times\Phi$
is an isomorphism along $\theta$ from $\xi\times\beta\times\upsilon$ to $\xi'\times\beta'\times\upsilon$
({prf:ref}`prop-rules-for-virtual-conjugacy`(3)). The action $\beta\times\upsilon$ is isomorphic to $\upsilon$, and so is
$\beta'\times\upsilon$ ({prf:ref}`prop-bernoulli-restriction-to-subgroups`(5)). So $\xi\times\upsilon$ and $\xi'\times\upsilon$ are
virtually conjugate ({prf:ref}`prop-rules-for-virtual-conjugacy`(1) and (2)). If $\xi\times\beta$ and $\xi'\times\beta'$ are isomorphic,
then the same argument with $H=K=G$ and with the identity for $\theta$ shows that $\xi\times\upsilon$ and $\xi'\times\upsilon$ are
isomorphic.

(2) Both relations are the preimages of equivalence relations under the map $\xi\mapsto\xi\times\upsilon$ from $\operatorname{Act}_G(X,\mu)$
to $\operatorname{Act}_G(X\times U,\mu\otimes m^G)$, where $m$ is Lebesgue measure on $[0,1]$
({prf:ref}`prop-rules-for-virtual-conjugacy`(1)). So they are equivalence relations. This map is continuous, because
$\eta\mapsto\eta\times\upsilon(g)$ is continuous from $\operatorname{Aut}(X,\mu)$ to $\operatorname{Aut}(X\times U,\mu\otimes m^G)$ for
every $g\in G$ ({prf:ref}`prop-automorphisms-of-a-product-with-a-fixed-factor`(1)). As virtual conjugacy and isomorphism are analytic
relations on $\operatorname{Act}_G(X\times U,\mu\otimes m^G)$ ({prf:ref}`prop-virtual-conjugacy-is-analytic` and
{prf:ref}`prop-conjugacy-is-analytic`(1)), $\mathcal{S}$ and $\mathcal{S}_0$ are analytic ({prf:ref}`prop-analytic-closure`). A conjugacy of
$\xi$ and $\xi'$ gives, by the product with the identity of $U$, an isomorphism of $\xi\times\upsilon$ and $\xi'\times\upsilon$. For
virtually conjugate $\xi$ and $\xi'$ item (1) applies, where $\beta$ and $\beta'$ are the actions on the space with one point, which is the
Bernoulli action whose base has one point. The inclusion $\mathcal{S}_0\subseteq\mathcal{S}$ is
{prf:ref}`prop-rules-for-virtual-conjugacy`(2).

(3) For $r\in\{2,3\}$ let $\beta_r$ be the Bernoulli action of $G$ whose base has $r$ points of the measure $\frac1r$. Since $G$ is
infinite, the points of $\{1,\dots,r\}^G$ have the measure $0$, and so the measure is atomless ({prf:ref}`prop-atoms-of-measures`(3)). By
{prf:ref}`thm-atomless-measures-on-standard-borel-spaces` there is $\xi_r\in\operatorname{Act}_G(X,\mu)$ that is isomorphic to $\beta_r$. It
is free ({prf:ref}`prop-bernoulli-actions-are-free`(1)) and mixing of every order ({prf:ref}`ex-mixing-of-group-actions`(1)). The actions
$\xi_2\times\upsilon$ and $\xi_3\times\upsilon$ are both isomorphic to $\upsilon$ ({prf:ref}`prop-bernoulli-restriction-to-subgroups`(5)),
and so $(\xi_2,\xi_3)\in\mathcal{S}_0$. The entropy of $\xi_r$ is $\log r$
({prf:ref}`prop-entropy-of-bernoulli-actions-of-amenable-groups`(2)). If $\xi_2$ and $\xi_3$ were virtually conjugate, then
{prf:ref}`prop-invariants-of-virtual-conjugacy`(3) would give integers $a,b\geq1$ with $a\log2=b\log3$, that is, $2^a=3^b$, which is
impossible. For $G=\mathbb{Z}$ the action $\beta_r$ is isomorphic to the action that is given by the shift
({prf:ref}`ex-binary-shift-and-its-square`).

(4) If $\alpha$ and $\alpha'$ are isomorphic, then $\Xi(\alpha)$ and $\Xi(\alpha')$ are conjugate, and by (2) they form a pair in
$\mathcal{S}_0$, which is contained in $\mathcal{S}$. The restriction of the Koopman representation of $\upsilon$ to $L^2_0(m^G)$ embeds in
a multiple of $\lambda$ ({prf:ref}`prop-bernoulli-koopman-representation`(1)). So the action on a space with one point and $\upsilon$ form a
pair of auxiliary factors, and $(\Xi(\alpha),\Xi(\alpha'))\in\mathcal{S}$ implies that $\alpha$ and $\alpha'$ are isomorphic
({prf:ref}`thm-common-koopman-representation-and-cancellation`(2)). Together with {prf:ref}`thm-virtual-conjugacy-of-mixing-actions`(1) this
gives the claim on the image of $\Xi$. Let $M$ be a Borel set as stated. The sets $\mathcal{S}\cap(M\times M)$ and
$\mathcal{S}_0\cap(M\times M)$ are analytic, they contain all pairs of conjugate elements of $M$, and for each of their pairs $(\xi,\xi')$
the actions $\xi\times\upsilon$ and $\xi'\times\upsilon$ are virtually conjugate. So they are $\boldsymbol{\Sigma}^1_1$-complete and not
Borel by the last claim of {prf:ref}`thm-common-koopman-representation-and-cancellation`.
:::

For amenable groups the actions in the two theorems have the entropy $0$. Products with a fixed Bernoulli action give the same results for
every other value of the entropy.

:::{prf:corollary} Virtual conjugacy at a given entropy
:label: cor-virtual-conjugacy-at-prescribed-entropy

Let $G$ be a countably infinite amenable group with the regular representation $\lambda$, let $L$ be a countable amenable group, let
$(A,\mu_A)$ be a standard probability space, and let $(X,\mu)$ be a standard probability space whose measure is atomless. For
$h\in[0,\infty]$ let $\mathcal{E}_h$ be the set of the elements of $\mathrm{FM}_G(X,\mu)$ that have the entropy $h$. There are a unitary
representation $\kappa$ of $G$ and, for every $h\in[0,\infty]$, a homeomorphism $\Xi_h$ from $\operatorname{Act}_L(A,\mu_A)$ onto a closed
subset of $\operatorname{Act}_G(X,\mu)$ with values in $\mathcal{E}_h$ such that the following hold for all
$\alpha,\alpha'\in\operatorname{Act}_L(A,\mu_A)$ and all $h,h'\in[0,\infty]$.

1. If $\alpha$ and $\alpha'$ are isomorphic modulo null sets, then $\Xi_h(\alpha)$ and $\Xi_h(\alpha')$ are conjugate. Conversely, if there
   are pairs $(C,Z)$ and $(C',Z')$ of auxiliary factors for $G$ such that $\Xi_h(\alpha)\times C\times Z$ and $\Xi_{h'}(\alpha')\times
   C'\times Z'$ are virtually conjugate, then $\alpha$ and $\alpha'$ are isomorphic modulo null sets. In particular $\alpha$ and $\alpha'$
   are isomorphic modulo null sets if and only if $\Xi_h(\alpha)$ and $\Xi_h(\alpha')$ are virtually conjugate.
1. The restriction of the Koopman representation of $\Xi_h(\alpha)$ to $L^2_0(\mu)$ is equivalent to $\kappa\oplus\lambda^{(\mathbb{N})}$.
   So the Koopman representations of all actions $\Xi_h(\alpha)$, for all $h$ and all $\alpha$, are equivalent to each other.
1. If $\alpha_n\to\alpha$ in $\operatorname{Act}_L(A,\mu_A)$, then the uniform convergence {eq}`eq-vcc-uniform` holds with $\Xi_h$ in place
   of $\Xi$, for every $k\in\mathbb{N}$ and all Borel sets $M_0,\dots,M_k\subseteq X$.

Moreover, if $M$ is a Borel set with $\mathcal{E}_h\subseteq M\subseteq\operatorname{Act}_G(X,\mu)$, for example $M=\mathcal{E}_h$, then the
pairs of virtually conjugate elements of $M$ form a complete analytic set, which is not a Borel set. The same is true of the pairs of
elements of $M$ that are isomorphic up to an automorphism of $G$, and of $\mathcal{S}\cap(M\times M)$ and $\mathcal{S}_0\cap(M\times M)$ for
the relations $\mathcal{S}$ and $\mathcal{S}_0$ in {prf:ref}`cor-conjugacy-after-bernoulli-stabilisation`.
:::

:::{prf:proof}
*The map $\Xi_h$.* Let $\Xi$ and $\kappa$ be as in {prf:ref}`thm-common-koopman-representation-and-cancellation`. For $h\in[0,\infty]$ there
is a standard probability space $(D_h,\nu_h)$ such that the Bernoulli action $\beta_h$ of $G$ with this base, on $V_h=D_h^G$ with the
measure $\nu_h^G$, has the entropy $h$ ({prf:ref}`prop-entropy-of-bernoulli-actions-of-amenable-groups`(3)). The measure $\mu\otimes\nu_h^G$
is atomless, because its points have the measure $0$ ({prf:ref}`prop-atoms-of-measures`(3)), and so there is
$J_h\in\operatorname{Iso}(X\times V_h,X)$ ({prf:ref}`thm-atomless-measures-on-standard-borel-spaces`). Let

$$
\Xi_h(\alpha)(g)=J_h\big(\Xi(\alpha)(g)\times\beta_h(g)\big)J_h^{-1}\qquad(\alpha\in\operatorname{Act}_L(A,\mu_A),\ g\in G).
$$

For every $g\in G$ the map $\eta\mapsto\eta\times\beta_h(g)$ is a homeomorphism from $\operatorname{Aut}(X,\mu)$ onto a closed subset of
$\operatorname{Aut}(X\times V_h,\mu\otimes\nu_h^G)$ ({prf:ref}`prop-automorphisms-of-a-product-with-a-fixed-factor`(1)). The spaces of
actions are closed subspaces of products of copies of the automorphism groups. So $\xi\mapsto\xi\times\beta_h$ is a homeomorphism from
$\operatorname{Act}_G(X,\mu)$ onto a closed subset of $\operatorname{Act}_G(X\times V_h,\mu\otimes\nu_h^G)$. Together with
{prf:ref}`prop-conjugation-of-automorphisms`(1) this shows that $\Xi_h$ is a homeomorphism onto a closed set.

The action $\Xi(\alpha)$ belongs to $\mathrm{FM}^0_G(X,\mu)$ ({prf:ref}`thm-virtual-conjugacy-of-mixing-actions`(1)). So
$\Xi(\alpha)\times\beta_h$ is free, because its first factor is free. Both factors are mixing of every order
({prf:ref}`ex-mixing-of-group-actions`(1) for $\beta_h$), and so is the product ({prf:ref}`prop-mixing-of-factors-and-products`(1)). The
entropy of $\Xi(\alpha)$ is $0$, because its Rokhlin entropy is $0$ ({prf:ref}`prop-zero-rokhlin-entropy`(2)), and the entropy of the
product is $0+h$ ({prf:ref}`prop-properties-of-the-entropy-of-an-amenable-group-action`(4)). The isomorphic action $\Xi_h(\alpha)$ has the
same properties, and so it belongs to $\mathcal{E}_h$.

(1) If $\alpha$ and $\alpha'$ are isomorphic, then so are $\Xi(\alpha)$ and $\Xi(\alpha')$, hence also $\Xi(\alpha)\times\beta_h$ and
$\Xi(\alpha')\times\beta_h$, and $\Xi_h(\alpha)$ and $\Xi_h(\alpha')$ are conjugate
({prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`). For the converse let $(C,Z)$ be a pair of auxiliary factors, and let $\zeta$ be
the measure on $Z$. The action $\Xi_h(\alpha)\times C\times Z$ is isomorphic to $\Xi(\alpha)\times C\times(V_h\times Z)$. We show that
$(C,V_h\times Z)$ is a pair of auxiliary factors. The functions in $L^2_0(\nu_h^G\otimes\zeta)$ that depend only on the coordinate in $V_h$
form an invariant subspace, on which the representation is equivalent to the one on $L^2_0(\nu_h^G)$ and embeds in $\lambda^{(\mathbb{N})}$
({prf:ref}`prop-bernoulli-koopman-representation`(1)). The representation on its orthogonal complement in $L^2_0(\nu_h^G\otimes\zeta)$
embeds in a multiple of $\lambda$ by {prf:ref}`prop-products-and-the-regular-representation`, because the representation on $L^2_0(\zeta)$
does. So the sum of the two embeds in a multiple of $\lambda$. The same holds for $h'$ and $(C',Z')$. If $\Xi_h(\alpha)\times C\times Z$ and
$\Xi_{h'}(\alpha')\times C'\times Z'$ are virtually conjugate, then so are $\Xi(\alpha)\times C\times(V_h\times Z)$ and $\Xi(\alpha')\times
C'\times(V_{h'}\times Z')$ ({prf:ref}`prop-rules-for-virtual-conjugacy`(1) and (2)), and $\alpha$ and $\alpha'$ are isomorphic by
{prf:ref}`thm-common-koopman-representation-and-cancellation`(2). For the last claim one takes spaces with one point for $C$, $Z$, $C'$, and
$Z'$.

(2) The functions in $L^2_0(\mu\otimes\nu_h^G)$ that depend only on the coordinate in $X$ form an invariant subspace, on which the
representation is equivalent to the one of $\Xi(\alpha)$ on $L^2_0(\mu)$, and so to $\kappa\oplus\lambda^{(\mathbb{N})}$. The representation
$\tau$ on the orthogonal complement of this subspace in $L^2_0(\mu\otimes\nu_h^G)$ embeds in $\lambda^{(\mathbb{N})}$
({prf:ref}`prop-products-and-the-regular-representation` and {prf:ref}`prop-bernoulli-koopman-representation`(1)). Hence
$\lambda^{(\mathbb{N})}\oplus\tau$ is equivalent to $\lambda^{(\mathbb{N})}$ ({prf:ref}`prop-square-summable-coefficients`(2)), and
$\kappa\oplus\lambda^{(\mathbb{N})}\oplus\tau$ is equivalent to $\kappa\oplus\lambda^{(\mathbb{N})}$. The isomorphism $J_h$ carries this
over to $\Xi_h(\alpha)$. On $L^2(\mu)$ one adds the trivial representation on the constants.

(3) Let $\alpha_n\to\alpha$, let $m_h=\mu\otimes\nu_h^G$, and let $\gamma_n=\Xi(\alpha_n)\times\beta_h$ and
$\gamma=\Xi(\alpha)\times\beta_h$. For Borel sets $M_0,\dots,M_k\subseteq X\times V_h$ let $s_n(M_0,\dots,M_k)$ be the supremum over all
$g_0,\dots,g_k\in G$ of the numbers

$$
\Big|m_h\Big(\bigcap_{i=0}^k\gamma_n(g_i)^{-1}(M_i)\Big)-m_h\Big(\bigcap_{i=0}^k\gamma(g_i)^{-1}(M_i)\Big)\Big| .
$$

We have to show that $s_n(M_0,\dots,M_k)\to0$. First let $M_i=P_i\times Q_i$ be rectangles. The measure of
$\bigcap_i\gamma_n(g_i)^{-1}(M_i)$ is the product of $\mu(\bigcap_i\Xi(\alpha_n)(g_i)^{-1}(P_i))$ and of
$\nu_h^G(\bigcap_i\beta_h(g_i)^{-1}(Q_i))$, and the second number does not depend on $n$ and is at most $1$. So the claim follows from
{eq}`eq-vcc-uniform` for the sets $P_i$. If every $M_i$ is a finite disjoint union of rectangles, then the measure of
$\bigcap_i\gamma_n(g_i)^{-1}(M_i)$ is the sum of the measures for the finitely many choices of one rectangle from each $M_i$, and the claim
follows. In general let $\varepsilon>0$. By {prf:ref}`thm-approximation-by-generators` there are finite disjoint unions $M_i'$ of rectangles
with $m_h(M_i\mathbin{\triangle}M_i')<\varepsilon$. Since the maps $\gamma_n(g_i)$ and $\gamma(g_i)$ preserve $m_h$, the replacement of the
sets $M_i$ by $M_i'$ changes each of the two measures in the display by at most $(k+1)\varepsilon$. Hence $s_n(M_0,\dots,M_k)\leq
s_n(M_0',\dots,M_k')+2(k+1)\varepsilon$, and $\limsup_ns_n(M_0,\dots,M_k)\leq2(k+1)\varepsilon$. As $\varepsilon$ was arbitrary, the claim
holds for $\gamma_n$ and $\gamma$, and $J_h$ carries it over to $\Xi_h$.

*The complete analytic sets.* The set $\mathcal{E}_h$ is a Borel set ({prf:ref}`prop-mixing-actions-of-prescribed-entropy`(2)). Let $M$ be a
Borel set with $\mathcal{E}_h\subseteq M$, and let $\mathcal{R}$ be one of the four sets of pairs. It is analytic by
{prf:ref}`prop-virtual-conjugacy-is-analytic` and {prf:ref}`prop-analytic-closure` and by
{prf:ref}`cor-conjugacy-after-bernoulli-stabilisation`(2). We apply {prf:ref}`lem-sets-of-pairs-to-which-isomorphism-reduces` to the map
$\Xi_h$ for $L=\mathbb{Z}$, which is amenable ({prf:ref}`thm-amenable-permanence`(1)), and for $(A,\mu_A)=(X,\mu)$. If $\alpha$ and
$\alpha'$ are isomorphic, then $\Xi_h(\alpha)$ and $\Xi_h(\alpha')$ are conjugate elements of $M$, and
$(\Xi_h(\alpha),\Xi_h(\alpha'))\in\mathcal{R}$. If $(\Xi_h(\alpha),\Xi_h(\alpha'))\in\mathcal{R}$, then $\Xi_h(\alpha)\times C\times Z$ and
$\Xi_h(\alpha')\times C\times Z$ are virtually conjugate, where $C$ has one point, and where $Z$ is a space with one point or the space of
$\upsilon$. So $\alpha$ and $\alpha'$ are isomorphic by (1).
:::

:::{prf:example} Factors that cannot be cancelled
:label: ex-limits-of-cancellation

Let $G$ be a countably infinite group, and let $(X,\mu)$ be a standard probability space whose measure is atomless.

1. *Mixing factors.* In {prf:ref}`thm-common-koopman-representation-and-cancellation`(2) the condition on $Z$ and $Z'$ cannot be replaced by
   the condition that the actions on $Z$ and $Z'$ are mixing of every order and have the Rokhlin entropy $0$. To see this, let $\Xi$ be the
   map in the theorem for $L=\mathbb{Z}$ and $(A,\mu_A)=(X,\mu)$. The tree that consists of the empty sequence and of the finite sequences
   $(n_0,\dots,n_{l-1})$ in $\mathbb{N}$ with $1\leq l\leq n_0$ has unbounded height and no infinite branch. So by
   {prf:ref}`thm-tree-of-ergodic-automorphisms` there is an ergodic automorphism $T$ of $(X,\mu)$ that is not isomorphic to $T^{-1}$. So the
   actions $\alpha_T(n)=T^n$ and $\alpha_{T^{-1}}(n)=T^{-n}$ of $\mathbb{Z}$ are not isomorphic
   ({prf:ref}`prop-conjugation-of-automorphisms`(2)). Let $\xi=\Xi(\alpha_T)$ and $\xi'=\Xi(\alpha_{T^{-1}})$. These two actions belong to
   $\mathrm{FM}^0_G(X,\mu)$, and they are not virtually conjugate ({prf:ref}`thm-virtual-conjugacy-of-mixing-actions`(1)). But the map
   $(x,x')\mapsto(x',x)$ is an isomorphism from $\xi\times\xi'$ to $\xi'\times\xi$, which are the products of $\xi$ and of $\xi'$ with one
   more mixing factor. One can even take the same factor on both sides. Let $\eta$ be the product of countably infinitely many copies of
   $\xi$ and of countably infinitely many copies of $\xi'$. It is mixing of every order ({prf:ref}`prop-mixing-of-factors-and-products`(1))
   and has the Rokhlin entropy $0$ ({prf:ref}`prop-zero-rokhlin-entropy`(4)). By a permutation of the coordinates $\xi\times\eta$ and
   $\xi'\times\eta$ are both isomorphic to $\eta$.
1. *Other actions in place of $\Xi(\alpha)$.* Bernoulli factors cannot be cancelled in general. For amenable $G$ the actions $\xi$ and
   $\xi'$ in {prf:ref}`cor-conjugacy-after-bernoulli-stabilisation`(3) are free and mixing of every order, they are not virtually conjugate,
   and $\xi\times\upsilon$ and $\xi'\times\upsilon$ are isomorphic. These two actions have positive entropy. Two actions of an amenable
   group that both have the entropy $0$ are isomorphic if their products with Bernoulli actions are isomorphic
   ({prf:ref}`cor-cancellation-of-bernoulli-factors`). Compact factors cannot be cancelled in general either. Let $G$ act by the identity on
   a set with two points, on a set with three points, both with the uniform measure, and on $[0,1]$. The first two actions are not virtually
   conjugate, because the spaces are not isomorphic. Their products with the action on $[0,1]$ are actions by the identity on atomless
   spaces, and so they are isomorphic to each other ({prf:ref}`thm-atomless-measures-on-standard-borel-spaces`).
1. *Irrational rotations.* Let $G=\mathbb{Z}$, let $R$ and $R'$ be rotations of the circle $\mathbb{R}/\mathbb{Z}$, with Lebesgue measure,
   by irrational angles $\vartheta$ and $\vartheta'$, and let $T_\alpha=\Xi(\alpha)(1)$ for a map $\Xi$ as in
   {prf:ref}`thm-common-koopman-representation-and-cancellation`. The action of $\mathbb{Z}$ by the powers of $R$ is compact, by condition
   (d) in {prf:ref}`prop-characterisations-of-compact-actions` for the compact group $\mathbb{R}/\mathbb{Z}$, for the homomorphism $n\mapsto
   n\vartheta$ with a dense image, and for the action of the circle on itself by translations. If $(T_\alpha\times R)^a$ and
   $(T_{\alpha'}\times R')^b$ are isomorphic modulo null sets for some nonzero integers $a$ and $b$, then the products of $\Xi(\alpha)$ and
   $\Xi(\alpha')$ with these two compact actions are virtually conjugate ({prf:ref}`prop-rules-for-virtual-conjugacy`(4)), and so $\alpha$
   and $\alpha'$ are isomorphic modulo null sets.
:::

% history

In the theory of orbit equivalence, actions of two different groups are compared in a similar way. A survey of Furman, which appeared in
2011, describes a virtual isomorphism of ergodic actions of two groups. It allows a change to subgroups of finite index, and also quotients
by finite normal subgroups and actions that are induced from subgroups (Lemma 4.18, pp. 39–40 of {cite}`Furman2011`). The relation on this
page is a different one, since it compares the restrictions of the actions to subgroups on the whole spaces. For example, the actions of
$\mathbb{Z}$ by the binary shift and by its square are virtually conjugate ({prf:ref}`ex-binary-shift-and-its-square`(1)). They do not
satisfy the second condition of that lemma, because a mixing action is not induced from a proper subgroup of finite index, and because the
two actions are not isomorphic up to an automorphism of $\mathbb{Z}$.

That isomorphism of ergodic automorphisms is a complete analytic relation was proved by Foreman, Rudolph, and Weiss in a paper that appeared
in 2011. All statements on this page that a set of pairs is complete analytic or not Borel rest on their continuous map from trees to
ergodic automorphisms, for which a tree has an infinite branch if and only if the automorphism is isomorphic to its inverse (Theorem 7, pp.
1538–1539 of {cite}`ForemanRudolphWeiss2011`).

The question which factors can be cancelled from isomorphic products of automorphisms is discussed in a preprint of Gerber and Kunde of
2025, which has not been refereed. They ask how generally cancellation holds, and they prove a case of it, for the automorphisms in their
own reductions and their inverses and for certain uniquely ergodic homeomorphisms as the common factor, on which the reductions may depend
(Question 1, p. 4, and Proposition 17, p. 17 of {cite}`GerberKunde2025Mixing`). They recall that, by work of Thouvenot and Austin, a
Bernoulli shift can be cancelled from isomorphic products with ergodic automorphisms of finite entropy, and that Rudolph found an
automorphism with two square roots that are not isomorphic (pp. 4 and 23 of {cite}`GerberKunde2025Mixing`). Such square roots are virtually
conjugate and have the same entropy. For a shift of infinite entropy the cancellation fails, as
{prf:ref}`cor-conjugacy-after-bernoulli-stabilisation`(3) shows. They also report an example of Lemańczyk of two weakly mixing automorphisms
of entropy zero that are not isomorphic but whose products with the same irrational rotation are isomorphic (Section 5, pp. 23–26 of
{cite}`GerberKunde2025Mixing`). So the cancellation of an irrational rotation in {prf:ref}`ex-limits-of-cancellation`(3) is a property of
the special family of actions.

The other results of this page come from a preprint of Lupini of 2026, which has not been refereed. It contains the definition of virtual
conjugacy that is used here, the reduction to it, and the complete analyticity of the relations between conjugacy and virtual conjugacy
(Section 9 and Theorem 13, pp. 22–24 of {cite}`LupiniMixingActions2026`), the common Koopman representation, the cancellation of compact and
Bernoulli factors, and the uniform continuity of the correlations (Theorem 14, pp. 24–27 of {cite}`LupiniMixingActions2026`), and the
remarks on products with Bernoulli actions, on a prescribed entropy, and on the interchange of two factors (Section 10, pp. 27–28 of
{cite}`LupiniMixingActions2026`). The proofs on this page refer for the main steps to the pages on extensions over sparse subrelations and
on conjugacy of mixing actions, where the construction is carried out once for all these purposes. The statements also admit finite groups
$L$, and {prf:ref}`lem-sets-of-pairs-to-which-isomorphism-reduces` and the last claim of
{prf:ref}`thm-common-koopman-representation-and-cancellation` give the complete analyticity of all the relations at once. The properties in
{prf:ref}`prop-invariants-of-virtual-conjugacy` and the examples on ergodicity and freeness are not in the preprint.

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). The file
`TauCeti/Dynamics/Ergodic/Action/IsomorphicModNull.lean` defines isomorphism modulo null sets for actions and proves that it is reflexive,
symmetric, and transitive. The files `Bernoulli.lean`, `Iterate.lean`, and `Factor.lean` in the folder
`TauCeti/Dynamics/Ergodic/MeasureEntropy` contain the entropy of the Bernoulli shifts and of the powers of a map, and its invariance under
isomorphisms, from which it follows that the binary shift and its square are not isomorphic. Virtual conjugacy, its complexity, and the
cancellation of factors are not in these files.
