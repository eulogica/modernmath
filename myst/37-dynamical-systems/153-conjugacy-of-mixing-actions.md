(sec-conjugacy-of-mixing-actions)=
# Conjugacy of mixing actions

Two actions of a group by measure-preserving maps of a probability space are conjugate if an isomorphism of the space carries one to the
other. For every infinite countable group the set of the pairs of conjugate actions is as complicated as an analytic set can be, even among
the actions that are mixing of every order. The first step towards this is to compare the group with the group of the integers. For example,
let $T$ be an ergodic automorphism of a probability space $A$, and let $\mathbb{Z}^2$ act on the product of $A$ with the space of a
Bernoulli action of $\mathbb{Z}^2$, where $(m,n)$ acts on $A$ by $T^m$. This action of $\mathbb{Z}^2$ is ergodic, and it determines $T$ up
to isomorphism, because the sets that are invariant under all elements $(0,n)$ are, up to null sets, those that depend only on the point of
$A$. So to classify the ergodic actions of $\mathbb{Z}^2$ is at least as hard as to classify the ergodic automorphisms.

The action in this example is not mixing unless the measure of $A$ is concentrated at one point, because the elements $(0,n)$ do not move
the points of $A$. Moreover the example needs a homomorphism onto $\mathbb{Z}$ with an infinite kernel. This page describes a construction
that works for every countably infinite group in place of $\mathbb{Z}^2$ and for every countable amenable group in place of $\mathbb{Z}$,
and that gives actions that are mixing of every order.

This page contains, as its main results, the theorem that conjugacy of the actions of a countable amenable group reduces, by a continuous
map, to conjugacy of free actions of an arbitrary countably infinite group that are mixing of every order and have the Rokhlin entropy zero
({prf:ref}`thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions`); its consequence that conjugacy of the free ergodic actions, of the
free mixing actions, and of the free actions that are mixing of every order is a complete analytic relation for every countably infinite
group, and in particular not a Borel relation ({prf:ref}`cor-conjugacy-of-mixing-actions-complete-analytic`); and the comparison of the
infinite amenable groups with each other, for all of which conjugacy has the same complexity as isomorphism of ergodic automorphisms
({prf:ref}`cor-conjugacy-for-amenable-groups-bireducible`).

It also contains the reduction by a product with a Bernoulli action, as in the example
({prf:ref}`prop-reduction-by-products-with-a-bernoulli-action`); a criterion for relations that are at least as complicated as isomorphism
of ergodic automorphisms ({prf:ref}`lem-relations-to-which-isomorphism-reduces`); an extension of a given amenable group for which all
automorphisms induce inner automorphisms of the given group ({prf:ref}`lem-amenable-extension-with-inner-quotient-automorphisms`), with a
simple example for the integers ({prf:ref}`ex-coding-group-for-the-integers`); the definition of the data of the construction and of the
coded action ({prf:ref}`def-coding-of-actions-by-mixing-actions`), the existence of the data ({prf:ref}`prop-existence-of-coding-data`), and
the properties of the coded action ({prf:ref}`prop-properties-of-coded-actions`); the notation for the sets of free mixing actions
({prf:ref}`def-sets-of-free-mixing-actions`); a simpler reduction by skew products for ergodic actions
({prf:ref}`prop-reduction-from-ergodic-transformations-by-skew-products`); and the reduction to mixing actions of a given entropy
({prf:ref}`prop-mixing-actions-of-prescribed-entropy`).

**Conventions.** We write $\mathbb{N}=\{0,1,2,\dots\}$. Groups are countable and discrete, a countable set may be finite, $e$ is the
identity element, and groups act from the left. A *standard probability space* is a standard Borel space with a probability measure on its
Borel sets. It may have points of positive measure, unless the measure is said to be atomless. All actions on such spaces are actions by
Borel maps that preserve the measure. The elements of the Polish space $\operatorname{Act}_G(X,\mu)$ are the homomorphisms from $G$ to
$\operatorname{Aut}(X,\mu)$, and every one of them is given by an action of $G$ on $X$, which is unique up to a null set
({prf:ref}`prop-space-of-actions-of-a-countable-group`). We denote an action and the homomorphism by the same letter $\alpha$, and we write
$\alpha(g)x$ for the image of $x$ under $g$.

Actions are called *isomorphic* if they are isomorphic modulo null sets ({prf:ref}`def-isomorphism-of-actions`). Actions $\alpha$ and
$\beta$ of $G$ on standard probability spaces $X$ and $Y$ are isomorphic if and only if $\beta(g)=S\alpha(g)S^{-1}$ for some
$S\in\operatorname{Iso}(X,Y)$ and all $g\in G$ ({prf:ref}`prop-space-of-actions-of-a-countable-group`(3)). If the measure on $X$ is
atomless, then every element of $\operatorname{Aut}(X,\mu)$ is represented by a Borel isomorphism
({prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`), and so two elements of $\operatorname{Act}_G(X,\mu)$ are isomorphic if and only
if they are *conjugate* in the sense of {prf:ref}`def-pmp-actions`. An action is *free* if, for every $g\neq e$, the set of the fixed points
of $g$ is a null set, and it is *strictly free* if this set is empty for every $g\neq e$. Mixing of order $k$ is about $k+1$ sets
({prf:ref}`def-mixing-of-higher-order-for-actions`), so that mixing of order $1$ is mixing ({prf:ref}`prop-order-one-for-actions`). A mixing
action of an infinite group is weakly mixing and ergodic ({prf:ref}`prop-mixing-of-infinite-subgroups`(3)).

For $T\in\operatorname{Aut}(X,\mu)$ let $\alpha_T$ be the action $\alpha_T(n)=T^n$ of $\mathbb{Z}$. Since $\operatorname{Aut}(X,\mu)$ is a
topological group, the map $T\mapsto\alpha_T$ is a homeomorphism from $\operatorname{Aut}(X,\mu)$ onto
$\operatorname{Act}_{\mathbb{Z}}(X,\mu)$, with the inverse $\alpha\mapsto\alpha(1)$. The automorphisms $T$ and $T'$ are isomorphic if and
only if $\alpha_T$ and $\alpha_{T'}$ are isomorphic ({prf:ref}`prop-conjugation-of-automorphisms`(2)), and $T$ is ergodic if and only if
$\alpha_T$ is. The Polish space of the ergodic automorphisms is $\operatorname{Erg}(X,\mu)$
({prf:ref}`prop-ergodic-automorphisms-form-a-gdelta-set`). An equivalence relation on a subset $M$ of a Polish space $Z$ is regarded as a
subset of $Z\times Z$, and a *complete analytic* set is a $\boldsymbol{\Sigma}^1_1$-complete set ({prf:ref}`def-complete-set`).

(sec-cma-reductions)=
## Reductions of isomorphism

The first proposition is the example at the beginning of the page in general form. It is a model for the later constructions: the given
action is recovered from the sets that are invariant under a subgroup.

:::{prf:proposition} Products with a Bernoulli action
:label: prop-reduction-by-products-with-a-bernoulli-action

Let $G$ be a countable group with an infinite normal subgroup $H$, let $L=G/H$, and let $q\colon G\to L$ be the quotient homomorphism. Let
$S=\{0,1\}^G$ with the product $\omega$ of the uniform measures on $\{0,1\}$ and with the Bernoulli action of $G$. For an action $\alpha$ of
$L$ on a standard probability space $(A,\mu_A)$ let $\beta_\alpha$ be the action

$$
\beta_\alpha(g)(a,s)=(\alpha(q(g))a,gs)\qquad(g\in G,\ a\in A,\ s\in S)
$$

of $G$ on $(A\times S,\mu_A\otimes\omega)$.

1. The action $\beta_\alpha$ is free, and it is ergodic if and only if $\alpha$ is ergodic.
1. Let $\alpha$ and $\alpha'$ be actions of $L$ on standard probability spaces $(A,\mu_A)$ and $(A',\mu_{A'})$. Then $\alpha$ and $\alpha'$
   are isomorphic if and only if $\beta_\alpha$ and $\beta_{\alpha'}$ are isomorphic.
1. If there is a Borel set $M\subseteq A$ with $0<\mu_A(M)<1$, then $\beta_\alpha$ is not mixing.
:::

:::{prf:proof}
(1) The group $G$ is infinite. For $g\neq e$ the fixed points of $g$ in $S$ form a null set ({prf:ref}`prop-bernoulli-actions-are-free`(1)),
and so do its fixed points in $A\times S$. The action of $G$ on $S$ is mixing ({prf:ref}`thm-bernoulli-actions-are-mixing`). So
{prf:ref}`prop-mixing-and-products-with-arbitrary-actions`(3), applied to the subgroup $G$ of $G$, shows that $\beta_\alpha$ is ergodic if
and only if the action $g\mapsto\alpha(q(g))$ of $G$ on $A$ is ergodic. Since $q$ is surjective, this action has the same almost invariant
sets as $\alpha$.

(2) If $R\in\operatorname{Iso}(A,A')$ satisfies $R\alpha(l)=\alpha'(l)R$ for all $l\in L$, then $(a,s)\mapsto(Ra,s)$ is an isomorphism from
$\beta_\alpha$ to $\beta_{\alpha'}$. Conversely let $\Psi\in\operatorname{Iso}(A\times S,A'\times S)$ satisfy
$\Psi\beta_\alpha(g)=\beta_{\alpha'}(g)\Psi$ for all $g\in G$. A Borel set in $A\times S$ is almost invariant under $H$ if and only if it is
equal almost everywhere to a set $M\times S$ with a Borel set $M\subseteq A$: the elements of $H$ act by $(a,s)\mapsto(a,hs)$, which leaves
$M\times S$ invariant, and the other direction is {prf:ref}`prop-mixing-and-products-with-arbitrary-actions`(2), because $H$ is infinite.
The same holds for $\alpha'$, and so $\Psi$ maps the classes of the sets $M\times S$ onto the classes of the sets $M'\times S$ with Borel
sets $M'\subseteq A'$. By {prf:ref}`prop-conjugacy-over-a-factor`(2) and (3) there is $R\in\operatorname{Iso}(A,A')$ with
$R\alpha(q(g))=\alpha'(q(g))R$ for all $g\in G$, and $q$ is surjective.

(3) Suppose that $\beta_\alpha$ is mixing, that is, mixing of order $1$. Then the action $g\mapsto\alpha(q(g))$ of $G$ on $A$ is mixing of
order $1$ ({prf:ref}`prop-mixing-of-factors-and-products`(1)). By {prf:ref}`prop-mixing-of-infinite-subgroups`(4), applied to the
homomorphism $q$ and to the action $\alpha$ of $L$, the kernel $H$ of $q$ is finite. This is a contradiction.
:::

The next lemma collects two facts about isomorphism of ergodic automorphisms. The first one goes back to a coding of trees by ergodic
automorphisms, and the second one to the turbulence of the conjugation action. Both facts rest on theorems that ModernMath states without
proof ({prf:ref}`thm-tree-of-ergodic-automorphisms` and {prf:ref}`thm-conjugacy-of-ergodic-automorphisms-is-turbulent`).

:::{prf:lemma} Relations to which isomorphism reduces
:label: lem-relations-to-which-isomorphism-reduces

Let $(X,\mu)$ be a standard probability space whose measure is atomless, let $Z$ be a Polish space, and let $R$ be an equivalence relation
on a set $M\subseteq Z$. Let $\Phi\colon\operatorname{Erg}(X,\mu)\to Z$ be a Borel map with values in $M$ such that, for all
$T,T'\in\operatorname{Erg}(X,\mu)$, the automorphisms $T$ and $T'$ are isomorphic modulo null sets if and only if $\Phi(T)\mathrel
R\Phi(T')$.

1. The set $R$ is a $\boldsymbol{\Sigma}^1_1$-hard subset of $Z\times Z$, and it is not a Borel set. If $R$ is analytic, then it is
   $\boldsymbol{\Sigma}^1_1$-complete.
1. If $M$ is a Borel set, then the equivalence relation $R$ on the standard Borel space $M$ is not Borel reducible to the orbit equivalence
   relation of a Polish $S_\infty$-space. In particular it does not admit classification by countable structures.
:::

:::{prf:proof}
(1) Let $t\mapsto T_t$ be the continuous map $\mathrm{Tr}_\infty\to\operatorname{Erg}(X,\mu)$ of
{prf:ref}`thm-tree-of-ergodic-automorphisms`. The inverse of an ergodic automorphism is ergodic, because both have the same almost invariant
sets, and the inversion is continuous ({prf:ref}`thm-automorphism-group-is-polish`(2)). So $f(t)=(\Phi(T_t),\Phi(T_t^{-1}))$ defines a Borel
map from $\mathrm{Tr}_\infty$ to $Z\times Z$. We have $f(t)\in R$ if and only if $T_t$ and $T_t^{-1}$ are isomorphic, and this is so if and
only if $t$ has an infinite branch. Hence the claims follow from {prf:ref}`cor-sets-to-which-ill-founded-trees-reduce`.

(2) If $h\colon M\to Y$ were a Borel reduction of $R$ to the orbit equivalence relation of a Polish $S_\infty$-space $Y$, then $h\circ\Phi$
would be a Borel reduction of isomorphism on $\operatorname{Erg}(X,\mu)$ to the same relation. This contradicts
{prf:ref}`thm-conjugacy-of-ergodic-automorphisms-not-classifiable`, which also gives the last claim in the same way.
:::

(sec-cma-auxiliary-group)=
## An auxiliary group

An extension over a sparse subrelation determines the action on its fibre, but only up to an automorphism of the group of labels
({prf:ref}`cor-recovery-of-an-action-of-a-quotient-group`). If one started with an action $\alpha$ of a group $L$ on the fibre, with $L$
itself as the group of labels, one could in this way recover $\alpha$ at best up to the replacement of $\alpha(l)$ by $\alpha(\vartheta(l))$
with some automorphism $\vartheta$ of $L$. For $L=\mathbb{Z}$, for example, the argument would not distinguish an automorphism from its
inverse. The remedy is to replace $L$ by a larger group $\Gamma$ that maps onto $L$ and whose automorphisms all induce inner automorphisms
of $L$. An inner automorphism does no harm, since $\alpha(ulu^{-1})=\alpha(u)\alpha(l)\alpha(u)^{-1}$.

:::{prf:lemma} Extensions with inner quotient automorphisms
:label: lem-amenable-extension-with-inner-quotient-automorphisms

Let $L$ be a countable amenable group. There are a countable amenable group $\Gamma$ and a surjective homomorphism $q\colon\Gamma\to L$ with
an infinite kernel $\Delta$ such that $\vartheta(\Delta)=\Delta$ for every automorphism $\vartheta$ of $\Gamma$, and such that for every
automorphism $\vartheta$ of $\Gamma$ there is $u\in L$ with

$$
q(\vartheta(k))=u\,q(k)\,u^{-1}\qquad(k\in\Gamma).
$$
:::

:::{prf:proof}
*The group $Q$.* Let $P$ and $R$ be the alternating groups on five and on six letters. They are simple
({prf:ref}`thm-alternating-group-simple`(1)), and they have the orders $60$ and $360$. So they are not isomorphic, and they are not abelian,
because a simple abelian group has prime order. In particular their centres are trivial. Let $M$ be the group of the maps $m\colon L\to
P\times R$ with $m(y)=e$ for all but finitely many $y\in L$, with pointwise multiplication, and write $m(y)=(m_P(y),m_R(y))$. For $x\in L$
let $P_x\subseteq M$ be the subgroup of the maps $m$ with $m(y)=e$ for $y\neq x$ and $m_R(x)=e$, and let $R_x$ be the subgroup of the maps
with $m(y)=e$ for $y\neq x$ and $m_P(x)=e$. The groups $P_x\cong P$ and $R_x\cong R$ are the *simple factors* of $M$. They are normal in
$M$. The group $L$ acts on $M$ by $(lm)(y)=m(l^{-1}y)$. Let $Q=M\rtimes L$. In $Q$ we have

$$
lP_xl^{-1}=P_{lx},\qquad lR_xl^{-1}=R_{lx}\qquad(l,x\in L).
$$ (eq-cma-permutation-of-factors)

*Normal subgroups.* We say that a normal subgroup $K\neq1$ of a group is *minimal* if it contains no normal subgroup of this group other
than $1$ and $K$.

(i) *Every normal subgroup $K\neq1$ of $M$ contains a simple factor of $M$.* Let $m\in K$ with $m\neq e$. There is a simple factor $S$ in
which the component $m_S$ of $m$ is not the identity. As the centre of $S$ is trivial, there is $s\in S$ with
$msm^{-1}s^{-1}=m_Ssm_S^{-1}s^{-1}\neq e$. This element belongs to $S$, and it belongs to $K$ because $K$ is normal. So $K\cap S$ is a
normal subgroup of $S$ other than $1$, and it is equal to $S$. In particular the minimal normal subgroups of $M$ are the simple factors.

(ii) *Only the identity of $Q$ commutes with all elements of $M$.* Let $g=ml$ be such an element, with $m\in M$ and $l\in L$. For $x\in L$
we have $P_x=gP_xg^{-1}=mP_{lx}m^{-1}=P_{lx}$. So $l=e$, and $g=m$ belongs to the centre of $M$, which is trivial.

(iii) *The minimal normal subgroups of $Q$ are the subgroups $P_{*}$ and $R_{*}$ of $M$ that are generated by all $P_x$ and by all $R_x$.*
Both are normal by {eq}`eq-cma-permutation-of-factors`, and neither contains the other. Let $K\neq1$ be a normal subgroup of $Q$. If $K\cap
M=1$, then the elements of $K$ commute with those of $M$, because $kmk^{-1}m^{-1}\in K\cap M$ for $k\in K$ and $m\in M$, and $K=1$ by (ii).
So $K\cap M\neq1$, and $K$ contains a simple factor by (i). By {eq}`eq-cma-permutation-of-factors` it contains $P_{*}$ or $R_{*}$. This
proves the claim. We also see that $Q$ has no abelian normal subgroup other than $1$.

Let $\varphi$ be an automorphism of $Q$. It permutes the minimal normal subgroups of $Q$, and so it maps the subgroup $M$ that they generate
onto itself. Then it permutes the minimal normal subgroups of $M$. Since $P$ and $R$ are not isomorphic, there are bijections $f,h\colon
L\to L$ with

$$
\varphi(P_x)=P_{f(x)},\qquad\varphi(R_x)=R_{h(x)}\qquad(x\in L).
$$ (eq-cma-index-permutations)

*The group $\Gamma$.* Let $p_{s,n}$ with $s\in L$ and $n\in\mathbb{N}$ be pairwise different prime numbers. For $x,s\in L$ and
$n\in\mathbb{N}$ let $V_{x,s,n}$ be a vector space over the field with $p_{s,n}$ elements with a basis $(\beta^{x,s,n}_w)_{w\in P\times R}$,
and let $V$ be the direct sum of all these spaces, as an abelian group. Let $m\in M$ and $l\in L$ act on $V$ by the linear maps with

$$
m\,\beta^{x,s,n}_w=\beta^{x,s,n}_{(m_P(x),\,m_R(xs))w},\qquad l\,\beta^{x,s,n}_w=\beta^{lx,s,n}_w .
$$ (eq-cma-module)

These formulas define an action of $M$ and an action of $L$, since the map $m\mapsto(m_P(x),m_R(xs))$ is a homomorphism. The element
$lml^{-1}$ of $Q$ is the map $y\mapsto m(l^{-1}y)$, and so

$$
(lml^{-1})\,\beta^{lx,s,n}_w=\beta^{lx,s,n}_{(m_P(x),\,m_R(xs))w}=l\,m\,l^{-1}\,\beta^{lx,s,n}_w ,
$$

because $l^{-1}(lxs)=xs$. Hence {eq}`eq-cma-module` defines an action of $Q$ on $V$ by automorphisms of the abelian group. Let

$$
\Gamma=V\rtimes Q,\qquad q(v,ml)=l,\qquad\Delta=\ker q=V\rtimes M .
$$

The groups $V$, $M$, $Q$, and $\Gamma$ are countable, and $\Delta$ is infinite, since $V$ is infinite. The abelian group $V$ is amenable,
and $M$ is amenable as the union of the finite groups of the maps in $M$ that are trivial outside a given finite subset of $L$. Extensions
of amenable groups by amenable groups are amenable. So $Q$ and $\Gamma$ are amenable ({prf:ref}`thm-amenable-permanence`).

If $K$ is an abelian normal subgroup of $\Gamma$, then its image in $\Gamma/V=Q$ is an abelian normal subgroup, and it is trivial by (iii).
So $K\subseteq V$. Hence $V$ is the largest abelian normal subgroup of $\Gamma$, and $\vartheta(V)=V$ for every automorphism $\vartheta$ of
$\Gamma$. So $\vartheta$ induces an automorphism $\varphi$ of $Q$. We have $\varphi(M)=M$, and $\Delta$ is the preimage of $M$ in $\Gamma$.
This gives $\vartheta(\Delta)=\Delta$.

*The induced automorphism of $L$.* Let $\vartheta$ and $\varphi$ be as in the last paragraph, let $f$ and $h$ be the bijections in
{eq}`eq-cma-index-permutations`, and let $\overline\vartheta$ be the automorphism of $L=Q/M$ induced by $\varphi$, so that
$q\circ\vartheta=\overline\vartheta\circ q$. For $g\in Q$ and $v\in V$ the element $gv$ is the conjugate $gvg^{-1}$ in $\Gamma$. Since
$\vartheta(g)\in V\varphi(g)$ and $V$ is abelian, we have $\vartheta(gv)=\varphi(g)\vartheta(v)$.

For $s\in L$ let $V_s=\{v\in V:p_{s,0}v=0\}$. This is the sum of the spaces $V_{x,s,0}$ with $x\in L$, because the multiplication by
$p_{s,0}$ is injective on the other summands. Since $\vartheta$ restricts to an automorphism of the group $V$, we have $\vartheta(V_s)=V_s$.
We claim that for $x,y\in L$

$$
abv-av-bv+v\neq0\ \text{ for some }a\in P_x,\ b\in R_y,\ v\in V_s\quad\Longleftrightarrow\quad y=xs .
$$ (eq-cma-common-summand)

By {eq}`eq-cma-module` the group $P_x$ acts trivially on $V_{z,s,0}$ for $z\neq x$, and $R_y$ acts trivially on $V_{z,s,0}$ for $zs\neq y$.
Let $y\neq xs$. Then on every summand $V_{z,s,0}$ at least one of the two groups acts trivially, and both map the summand into itself, so
that $abv-av-bv+v=0$ for all $v\in V_{z,s,0}$, and hence for all $v\in V_s$. Let $y=xs$, let $a\neq e$ and $b\neq e$ be given by $a_0\in P$
and $b_0\in R$, and let $v=\beta^{x,s,0}_w$ with $w=(e,e)$. Then $abv$, $av$, $bv$, and $v$ are the basis vectors with the indices
$(a_0,b_0)$, $(a_0,e)$, $(e,b_0)$, and $(e,e)$. They are four different basis vectors, and $abv-av-bv+v\neq0$. This proves
{eq}`eq-cma-common-summand`.

The automorphism $\vartheta$ maps $abv-av-bv+v$ to the same expression in $\varphi(a)$, $\varphi(b)$, and $\vartheta(v)$. So by
{eq}`eq-cma-index-permutations` the left side of {eq}`eq-cma-common-summand` holds for $x$, $y$, and $s$ if and only if it holds for $f(x)$,
$h(y)$, and $s$. For $y=xs$ we get

$$
h(xs)=f(x)s\qquad(x,s\in L).
$$

For $s=e$ this gives $h=f$. For $x=e$ it gives then $f(s)=us$ for all $s\in L$, where $u=f(e)$. For $l,x\in L$ we have $\varphi(l)\in
M\,\overline\vartheta(l)$, and the simple factors are normal in $M$. So {eq}`eq-cma-permutation-of-factors` gives

$$
P_{f(lx)}=\varphi(lP_xl^{-1})=\varphi(l)P_{f(x)}\varphi(l)^{-1}=P_{\overline\vartheta(l)f(x)} .
$$

Hence $ulx=\overline\vartheta(l)ux$, and $\overline\vartheta(l)=ulu^{-1}$ for all $l\in L$.
:::

The proof uses that $L$ is amenable only for the amenability of $\Gamma$. For the group of the integers there is a much simpler extension,
which is a solvable group with two generators.

:::{prf:example} The integers
:label: ex-coding-group-for-the-integers

Let $\mathbb{Z}[\frac12]$ be the additive group of the rational numbers whose denominator is a power of $2$, and let
$\Gamma=\mathbb{Z}[\frac12]\times\mathbb{Z}$ with the multiplication $(r,n)(r',n')=(r+2^nr',n+n')$. This is a countable amenable group, and
the homomorphism $q(r,n)=n$ onto $\mathbb{Z}$ and its kernel $\Delta=\mathbb{Z}[\frac12]\times\{0\}$ have the properties in
{prf:ref}`lem-amenable-extension-with-inner-quotient-automorphisms` for $L=\mathbb{Z}$. Moreover $q\circ\vartheta=q$ for every automorphism
$\vartheta$ of $\Gamma$.
:::

:::{prf:proof}
The groups $\Delta$ and $\Gamma/\Delta\cong\mathbb{Z}$ are abelian, and so $\Gamma$ is amenable ({prf:ref}`thm-amenable-permanence`(1) and
(3)). The group $\Delta$ is infinite. Let $t=(0,1)$. For $r\in\mathbb{Z}[\frac12]$ we have $t(r,0)t^{-1}=(2r,0)$, and so
$(r,0)=t(r,0)t^{-1}(r,0)^{-1}$ is a commutator. As $\Gamma/\Delta$ is abelian, $\Delta$ is the commutator subgroup of $\Gamma$. Hence
$\vartheta(\Delta)=\Delta$ for every automorphism $\vartheta$ of $\Gamma$, and $\vartheta$ induces an automorphism of $\mathbb{Z}$, which is
the multiplication by some $\varepsilon\in\{1,-1\}$. Let $\vartheta(1,0)=(r,0)$. Then $r\neq0$, and $\vartheta(t)=(r_0,\varepsilon)$ for
some $r_0$. The image of $(2,0)=t(1,0)t^{-1}$ is $(2r,0)$ on the one hand and $(r_0,\varepsilon)(r,0)(r_0,\varepsilon)^{-1}=(2^\varepsilon
r,0)$ on the other. So $\varepsilon=1$, that is, $q\circ\vartheta=q$.
:::

(sec-cma-coded-action)=
## The coded action

The construction has four ingredients that do not depend on the action that is coded: a group of labels, a mixing base, a thin equivalence
relation on the base, and an enumeration of the group. We put them together in a definition.

:::{prf:definition} Coding data and coded actions
:label: def-coding-of-actions-by-mixing-actions

Let $L$ be a countable group, and let $G$ be a countably infinite group.

1. A *coding group* for $L$ is a pair $(\Gamma,q)$ of a countable group $\Gamma$ and a surjective homomorphism $q\colon\Gamma\to L$ such
   that the kernel $\Delta$ of $q$ is infinite, such that $\vartheta(\Delta)=\Delta$ for every automorphism $\vartheta$ of $\Gamma$, and
   such that for every automorphism $\vartheta$ of $\Gamma$ there is $u\in L$ with $q(\vartheta(k))=u\,q(k)\,u^{-1}$ for all $k\in\Gamma$.
1. *Coding data* for $L$ and $G$ consist of a coding group $(\Gamma,q)$ for $L$; of a singular base for $G$, that is, a strictly free action
   of $G$ on a standard Borel space $B$ by Borel maps that preserve an atomless probability measure $\mu$ and that satisfies the conditions
   in {prf:ref}`def-auxiliary-factors`(1); of a labelled subrelation $(F,\widetilde c)$, with labels in $\Gamma$, of the orbit equivalence
   relation $E$ of this action, which is sparse and has controlled returns ({prf:ref}`def-labelled-subrelation`); and of a sequence
   $g_0,g_1,g_2,\dots$ with $g_0=e$ and $\{g_n:n\in\mathbb{N}\}=G$. The coding data have *entropy zero* if the action of $G$ on $(B,\mu)$
   has the Rokhlin entropy $0$.
1. Let coding data for $L$ and $G$ be given. Let $\Omega=\{0,1\}^\Gamma$ with the product $\omega$ of the uniform measures on $\{0,1\}$ and
   with the Bernoulli action $(ks)_j=s_{k^{-1}j}$ of $\Gamma$. Let $\alpha$ be an action of $L$ on a standard probability space $(A,\mu_A)$
   by Borel maps that preserve $\mu_A$, and let $\rho_\alpha$ be the action $\rho_\alpha(k)(a,s)=(\alpha(q(k))a,ks)$ of $\Gamma$ on
   $(A\times\Omega,\mu_A\otimes\omega)$. The *coded action* $W(\alpha)$ is the extension $X(\rho_\alpha)$ of the action on $B$ by
   $\rho_\alpha$ over $(F,\widetilde c)$ ({prf:ref}`def-extension-over-a-subrelation`). It is an action of $G$ on the standard probability
   space

   $$
     (Z_A,m_A)=\big(B\times(A\times\Omega)^{\mathbb{N}},\ \mu\otimes(\mu_A\otimes\omega)^{\mathbb{N}}\big).
   $$
:::

The index set of the extension is $\mathbb{N}$, because every class of $E$ contains infinitely many classes of $F$. In the notation of
{prf:ref}`def-extension-over-a-subrelation` the permutations $\sigma(g,x)$ of $\mathbb{N}$ and the labels $\gamma_i(g,x)\in\Gamma$ are given
by the coding data and do not depend on $\alpha$, and

$$
W(\alpha)(g)\big(x,(a_i,s_i)_{i\in\mathbb{N}}\big)=\big(gx,(a_i',s_i')_{i\in\mathbb{N}}\big)
$$

with

$$
a'_{\sigma(g,x)(i)}=\alpha\big(q(\gamma_i(g,x))\big)a_i,\qquad s'_{\sigma(g,x)(i)}=\gamma_i(g,x)s_i\qquad(i\in\mathbb{N}).
$$

Each ingredient has its task. The base makes the coded action free and mixing, and it can be recognised in the coded action. The sparseness
of $F$ keeps the extension mixing. The returns of $F$ with all labels make it possible to recover the action $\rho_\alpha$ of $\Gamma$ up to
an automorphism of $\Gamma$. The Bernoulli action on $\Omega$ marks the sets that depend only on the point of $A$ as the sets that are
invariant under $\Delta$, and the coding group turns the automorphism of $\Gamma$ into an inner automorphism of $L$.

:::{prf:proposition} Existence of coding data
:label: prop-existence-of-coding-data

1. Every countable amenable group $L$ has a coding group $(\Gamma,q)$ with an amenable group $\Gamma$.
1. Let $L$ be a countable group with a coding group $(\Gamma,q)$ such that $\Gamma$ is amenable, and let $G$ be a countably infinite group.
   There are coding data for $L$ and $G$ with this coding group that have entropy zero and for which the relation $F$ is hyperfinite and its
   weight satisfies $\sum_{g\in G}w_F(g)^2\leq2$.

In particular there are coding data of entropy zero for every countable amenable group $L$ and every countably infinite group $G$.
:::

:::{prf:proof}
(1) This is {prf:ref}`lem-amenable-extension-with-inner-quotient-automorphisms`.

(2) {prf:ref}`cor-mixing-gaussian-action-disjoint-from-the-regular-representation` gives an action of $G$ on a standard Borel space $B_1$
with an atomless measure $\mu$ that has the properties (1) to (4) stated there and that is a Gaussian action as described at its end. By
{prf:ref}`cor-mixing-gaussian-action-of-rokhlin-entropy-zero` it has the Rokhlin entropy $0$. The set $B_2$ of the points $x\in B_1$ with
$gx\neq x$ for all $g\neq e$ is an invariant Borel set of measure $1$, and the action on $B_2$ is strictly free and mixing. By
{prf:ref}`lem-sparse-hyperfinite-subrelation` there are an invariant Borel set $B\subseteq B_2$ of measure $1$ and a labelled subrelation
$(F,\widetilde c)$ of the orbit equivalence relation of the action on $B$, with labels in $\Gamma$, that is sparse and has controlled
returns, such that $F$ is hyperfinite and $\sum_gw_F(g)^2\leq2$. The restriction of the action to $B$ is isomorphic modulo null sets to the
action on $B_1$. The properties (1) to (4) are about classes of functions and of sets modulo null sets, and so the action on $B$ has them.
Hence $B$ is a singular base for $G$. The Rokhlin entropy of the action on $B$ is $0$ ({prf:ref}`prop-zero-rokhlin-entropy`(1)). The group
$G$ is countable and infinite, and so there is a sequence $(g_n)$ as in the definition.
:::

That the base has the Rokhlin entropy $0$ rests on a theorem on Gaussian actions that ModernMath states without proof
({prf:ref}`thm-rokhlin-entropy-of-gaussian-actions`). The other properties of the coding data do not depend on it. This concerns all
statements on entropy zero below.

:::{prf:proposition} Properties of the coded actions
:label: prop-properties-of-coded-actions

Let coding data for a countable group $L$ and a countably infinite group $G$ be given, and let $(A,\mu_A)$ and $(A',\mu_{A'})$ be standard
probability spaces.

1. For every action $\alpha$ of $L$ on $(A,\mu_A)$ the action $W(\alpha)$ is strictly free and mixing of order $k$ for every
   $k\in\mathbb{N}$. If the coding data have entropy zero, then $W(\alpha)$ has the Rokhlin entropy $0$, and if moreover $G$ is amenable,
   then $W(\alpha)$ has the entropy $0$.
1. The class of $W(\alpha)$ in $\operatorname{Act}_G(Z_A,m_A)$ depends only on the class of $\alpha$ in $\operatorname{Act}_L(A,\mu_A)$, and
   $\alpha\mapsto W(\alpha)$ is a homeomorphism from $\operatorname{Act}_L(A,\mu_A)$ onto a closed subset of
   $\operatorname{Act}_G(Z_A,m_A)$.
1. Let $\alpha$ and $\alpha'$ be actions of $L$ on $(A,\mu_A)$ and on $(A',\mu_{A'})$. Then $\alpha$ and $\alpha'$ are isomorphic modulo
   null sets if and only if $W(\alpha)$ and $W(\alpha')$ are isomorphic modulo null sets.
1. The measure $m_A$ is atomless.
:::

:::{prf:proof}
(1) The action $W(\alpha)=X(\rho_\alpha)$ is strictly free by {prf:ref}`prop-extension-free-and-continuous`(1). The singular base is mixing
of every order ({prf:ref}`cor-mixing-gaussian-action-disjoint-from-the-regular-representation`(1)). As $(F,\widetilde c)$ is sparse,
$\sum_gw_F(g)^2<\infty$, and so $w_F$ vanishes at infinity. Hence {prf:ref}`prop-extension-mixing-of-every-order`(1) shows that $W(\alpha)$
is mixing of every order. If the base has the Rokhlin entropy $0$, then so has $W(\alpha)$, because $(F,\widetilde c)$ has controlled
returns ({prf:ref}`prop-rokhlin-entropy-of-the-extension`). For amenable $G$ the entropy is at most the Rokhlin entropy
({prf:ref}`prop-zero-rokhlin-entropy`(2)).

(2) If two actions $\alpha$ and $\alpha_1$ on $A$ have the same class, then so have $\rho_\alpha$ and $\rho_{\alpha_1}$, and the first claim
follows from {prf:ref}`prop-extension-free-and-continuous`(4). Every class of $E$ contains infinitely many classes of $F$. So the second
claim is {prf:ref}`cor-recovery-of-an-action-of-a-quotient-group`(2), with the group $\Gamma$ and its normal subgroup $\Delta$, where
$\Gamma/\Delta$ is identified with $L$ by means of $q$.

(3) If $\alpha$ and $\alpha'$ are isomorphic, then $W(\alpha)$ and $W(\alpha')$ are isomorphic by the same corollary. For the converse we
apply its item (3). For both pairs of auxiliary factors we take actions of $G$ on spaces with one point, so that $W(\alpha)\times C\times Z$
and $W(\alpha')\times C'\times Z'$ are $W(\alpha)$ and $W(\alpha')$, and we take $H=K=G$ and the identity for $\theta$. An isomorphism
modulo null sets is an isomorphism along the identity. The base is singular, and $(F,\widetilde c)$ is sparse and has controlled returns.
Since every automorphism of $\Gamma$ induces an inner automorphism of $L$, the actions $\alpha$ and $\alpha'$ are isomorphic.

(4) A point of $Z_A$ has at most the measure of its first coordinate in $B$, which is $0$. So $m_A$ is atomless
({prf:ref}`prop-atoms-of-measures`(3)).
:::

(sec-cma-conjugacy)=
## Conjugacy of mixing actions

:::{prf:definition} Sets of free mixing actions
:label: def-sets-of-free-mixing-actions

Let $G$ be a countably infinite group, and let $(X,\mu)$ be a standard probability space whose measure is atomless. We denote by
$\mathrm{FM}_G(X,\mu)\subseteq\operatorname{Act}_G(X,\mu)$ the set of the free actions that are mixing of order $k$ for every
$k\in\mathbb{N}$, and by $\mathrm{FM}^0_G(X,\mu)$ the set of the elements of $\mathrm{FM}_G(X,\mu)$ that have the Rokhlin entropy $0$.
:::

Both sets are Borel sets ({prf:ref}`prop-mixing-classes-are-borel`(3) and {prf:ref}`prop-borel-entropy-classes`(1)), and they contain with
an action all actions that are conjugate to it. Since $G$ is infinite, the elements of $\mathrm{FM}_G(X,\mu)$ are weakly mixing and ergodic.

:::{prf:theorem} Reduction to conjugacy of mixing actions
:label: thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions

Let $L$ be a countable amenable group, let $G$ be a countably infinite group, let $(A,\mu_A)$ be a standard probability space, and let
$(X,\mu)$ be a standard probability space whose measure is atomless. There is a map

$$
\Xi\colon\operatorname{Act}_L(A,\mu_A)\to\operatorname{Act}_G(X,\mu)
$$

with the following properties.

1. The map $\Xi$ is a homeomorphism onto a closed subset of $\operatorname{Act}_G(X,\mu)$.
1. Two elements $\alpha$ and $\alpha'$ of $\operatorname{Act}_L(A,\mu_A)$ are isomorphic modulo null sets if and only if $\Xi(\alpha)$ and
   $\Xi(\alpha')$ are conjugate.
1. For every $\alpha\in\operatorname{Act}_L(A,\mu_A)$ the action $\Xi(\alpha)$ belongs to $\mathrm{FM}^0_G(X,\mu)$: it is free, it is mixing
   of every order, and it has the Rokhlin entropy $0$. If $G$ is amenable, then $\Xi(\alpha)$ has the entropy $0$.
:::

:::{prf:proof}
By {prf:ref}`prop-existence-of-coding-data` there are coding data for $L$ and $G$ that have entropy zero. The measure $m_A$ on $Z_A$ is
atomless ({prf:ref}`prop-properties-of-coded-actions`(4)). So there is $J\in\operatorname{Iso}(Z_A,X)$
({prf:ref}`thm-atomless-measures-on-standard-borel-spaces`). Let $\Xi(\alpha)(g)=J\,W(\alpha)(g)\,J^{-1}$ for $g\in G$. The map
$\theta\mapsto J\theta J^{-1}$ is an isomorphism of topological groups from $\operatorname{Aut}(Z_A,m_A)$ onto $\operatorname{Aut}(X,\mu)$
({prf:ref}`prop-conjugation-of-automorphisms`(1)). Hence it induces a homeomorphism from $\operatorname{Act}_G(Z_A,m_A)$ onto
$\operatorname{Act}_G(X,\mu)$, and (1) follows from {prf:ref}`prop-properties-of-coded-actions`(2). The actions $W(\alpha)$ and
$\Xi(\alpha)$ are isomorphic modulo null sets. So (2) follows from item (3) of the same proposition, because isomorphic elements of
$\operatorname{Act}_G(X,\mu)$ are conjugate ({prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`). Freeness, mixing of every order, the
Rokhlin entropy ({prf:ref}`prop-zero-rokhlin-entropy`(1)), and for amenable $G$ the entropy
({prf:ref}`prop-properties-of-the-entropy-of-an-amenable-group-action`(3)) do not change under isomorphisms modulo null sets. So (3) follows
from item (1) of the same proposition.
:::

The map $\Xi$ is defined on all actions of $L$, ergodic or not. For example, the trivial action of $L$ on $A$ is mapped to a mixing action
too. The space $(A,\mu_A)$ may have points of positive measure. If $L$ is the trivial group and $(A,\mu_A)$ varies, item (3) of
{prf:ref}`prop-properties-of-coded-actions` says that the coded actions distinguish the spaces $(A,\mu_A)$ up to isomorphism.

:::{prf:corollary} Conjugacy of mixing actions is complete analytic
:label: cor-conjugacy-of-mixing-actions-complete-analytic

Let $G$ be a countably infinite group, let $(X,\mu)$ be a standard probability space whose measure is atomless, let
$\mathrm{FM}^0_G(X,\mu)\subseteq M\subseteq\operatorname{Act}_G(X,\mu)$, and let $\mathcal{K}_M$ be the set of the pairs of conjugate
elements of $M$.

1. The set $\mathcal{K}_M$ is a $\boldsymbol{\Sigma}^1_1$-hard subset of $\operatorname{Act}_G(X,\mu)\times\operatorname{Act}_G(X,\mu)$, and
   it is not a Borel set.
1. If $M$ is a Borel set, then $\mathcal{K}_M$ is $\boldsymbol{\Sigma}^1_1$-complete. In this case conjugacy on $M$ is not Borel reducible
   to the orbit equivalence relation of a Polish $S_\infty$-space, and in particular it does not admit classification by countable
   structures.
1. The following sets $M$ are Borel sets that contain $\mathrm{FM}^0_G(X,\mu)$: the set $\operatorname{Act}_G(X,\mu)$ of all actions; the
   set $\mathrm{FE}_G(X,\mu)$ of the free ergodic actions; the set of the free and weakly mixing actions; for every $k\geq1$, the set of the
   free actions that are mixing of order $k$, which for $k=1$ are the free mixing actions; the set $\mathrm{FM}_G(X,\mu)$; the set
   $\mathrm{FM}^0_G(X,\mu)$ itself; and, if $G$ is amenable, the set of the elements of $\mathrm{FM}_G(X,\mu)$ that have the entropy $0$.
   For all of them conjugacy is a complete analytic relation, and it is not a Borel relation.
:::

:::{prf:proof}
(1) The group $\mathbb{Z}$ is amenable. Let $\Xi\colon\operatorname{Act}_{\mathbb{Z}}(X,\mu)\to\operatorname{Act}_G(X,\mu)$ be a map as in
{prf:ref}`thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions`, for $L=\mathbb{Z}$ and $(A,\mu_A)=(X,\mu)$. For
$T\in\operatorname{Erg}(X,\mu)$ let $\alpha_T(n)=T^n$ and $\Phi(T)=\Xi(\alpha_T)$. The map $T\mapsto\alpha_T$ is continuous, because
$\operatorname{Aut}(X,\mu)$ is a topological group ({prf:ref}`thm-automorphism-group-is-polish`(2)). So $\Phi$ is continuous, and its values
belong to $M$. Two elements $T$ and $T'$ of $\operatorname{Erg}(X,\mu)$ are isomorphic modulo null sets if and only if $\alpha_T$ and
$\alpha_{T'}$ are ({prf:ref}`prop-conjugation-of-automorphisms`(2)), and so if and only if $\Phi(T)$ and $\Phi(T')$ are conjugate. Now (1)
is {prf:ref}`lem-relations-to-which-isomorphism-reduces`(1) for the Polish space $\operatorname{Act}_G(X,\mu)$.

(2) The set of all pairs of conjugate elements of $\operatorname{Act}_G(X,\mu)$ is analytic ({prf:ref}`prop-conjugacy-is-analytic`(1) and
{prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`). If $M$ is a Borel set, then so is $M\times M$, and $\mathcal{K}_M$ is analytic
({prf:ref}`prop-analytic-closure`). So both claims follow from {prf:ref}`lem-relations-to-which-isomorphism-reduces`.

(3) An action that is mixing of every order is mixing of order $1$, that is, mixing, and so it is weakly mixing and ergodic
({prf:ref}`prop-order-one-for-actions` and {prf:ref}`prop-mixing-of-infinite-subgroups`(3)). For amenable $G$ the entropy is $0$ if the
Rokhlin entropy is $0$ ({prf:ref}`prop-zero-rokhlin-entropy`(2)). So all these sets contain $\mathrm{FM}^0_G(X,\mu)$. They are Borel sets by
{prf:ref}`prop-free-and-ergodic-actions-g-delta`, {prf:ref}`prop-mixing-classes-are-borel`(3), and {prf:ref}`prop-borel-entropy-classes`(1)
and (3).
:::

If $M$ is a Polish space with the subspace topology, for example the set of the free ergodic or of the free weakly mixing actions, then
$\mathcal{K}_M$ is also a $\boldsymbol{\Sigma}^1_1$-complete subset of the Polish space $M\times M$, by the same proof with $Z=M$. Item (1)
does not need that $M$ is a Borel set. The set of the free and mildly mixing actions contains $\mathrm{FM}^0_G(X,\mu)$
({prf:ref}`prop-mixing-actions-have-no-rigid-vectors`(1)), and {prf:ref}`prop-mildly-mixing-actions-are-coanalytic` says that the mildly
mixing actions form a coanalytic set. So conjugacy of the free mildly mixing actions is not a Borel relation, but the corollary does not say
that it is analytic. For the group of the integers and for nonamenable groups compare {prf:ref}`thm-conjugacy-not-borel`.

Although conjugacy on the sets in item (3) is not a Borel relation, all its classes are Borel sets, since they are orbits of the action of
the Polish group $\operatorname{Aut}(X,\mu)$ on $\operatorname{Act}_G(X,\mu)$ ({prf:ref}`thm-miller`).

:::{prf:corollary} Conjugacy for different groups
:label: cor-conjugacy-for-amenable-groups-bireducible

Let $(X,\mu)$ and $(X',\mu')$ be standard probability spaces whose measures are atomless. Let $R$ and $R'$ be equivalence relations on
subsets $M$ and $M'$ of Polish spaces. In this corollary $R$ is *continuously reducible* to $R'$ if there is a map $f\colon M\to M'$ that is
continuous for the subspace topologies and that satisfies $x\mathrel Ry$ if and only if $f(x)\mathrel{R'}f(y)$, for all $x,y\in M$.

1. Let $L$ be a countable amenable group, and let $G$ be a countably infinite group. Let $M\subseteq\operatorname{Act}_L(X,\mu)$ be any set,
   and let $\mathrm{FM}^0_G(X',\mu')\subseteq M'\subseteq\operatorname{Act}_G(X',\mu')$. Then conjugacy on $M$ is continuously reducible to
   conjugacy on $M'$.
1. Let $G$ and $G'$ be countably infinite amenable groups, and let $\mathrm{FM}^0_G(X,\mu)\subseteq M\subseteq\operatorname{Act}_G(X,\mu)$
   and $\mathrm{FM}^0_{G'}(X',\mu')\subseteq M'\subseteq\operatorname{Act}_{G'}(X',\mu')$. Then conjugacy on $M$ and conjugacy on $M'$ are
   continuously reducible to each other.
1. Let $G$ be a countably infinite amenable group, and let $\mathrm{FM}^0_G(X,\mu)\subseteq M\subseteq\operatorname{Act}_G(X,\mu)$. Then
   conjugacy on $M$, the relation of isomorphism modulo null sets on $\operatorname{Erg}(X,\mu)$, and the relation of isomorphism modulo
   null sets on $\operatorname{Aut}(X,\mu)$ are continuously reducible to each other.
:::

:::{prf:proof}
(1) Let $\Xi\colon\operatorname{Act}_L(X,\mu)\to\operatorname{Act}_G(X',\mu')$ be as in
{prf:ref}`thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions`. Its restriction to $M$ is continuous, its values belong to
$\mathrm{FM}^0_G(X',\mu')\subseteq M'$, and it is a reduction, because isomorphic elements of $\operatorname{Act}_L(X,\mu)$ are conjugate
({prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`).

(2) This follows by two applications of (1).

(3) For $T\in\operatorname{Aut}(X,\mu)$ let $\alpha_T(n)=T^n$. Since $\operatorname{Aut}(X,\mu)$ is a topological group
({prf:ref}`thm-automorphism-group-is-polish`(2)), $T\mapsto\alpha_T$ is a homeomorphism from $\operatorname{Aut}(X,\mu)$ onto
$\operatorname{Act}_{\mathbb{Z}}(X,\mu)$. It maps $\operatorname{Erg}(X,\mu)$ onto the set of the ergodic actions of $\mathbb{Z}$. This set
contains $\mathrm{FM}^0_{\mathbb{Z}}(X,\mu)$ ({prf:ref}`prop-order-one-for-actions` and {prf:ref}`prop-mixing-of-infinite-subgroups`(3)).
Moreover $T$ and $T'$ are isomorphic if and only if $\alpha_T$ and $\alpha_{T'}$ are conjugate
({prf:ref}`prop-conjugation-of-automorphisms`(2) and {prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`). The group $\mathbb{Z}$ is
amenable ({prf:ref}`thm-amenable-permanence`(1)). So (3) follows from (2).
:::

In the language of Borel reductions, item (3) says that for a countably infinite amenable group $G$ and a Borel set $M$ as in the corollary
conjugacy on $M$ is Borel bireducible with isomorphism of ergodic automorphisms. So all countably infinite amenable groups, and all the
classes in {prf:ref}`cor-conjugacy-of-mixing-actions-complete-analytic`(3), have the same complexity. For a nonamenable group $G$ item (1)
gives only one direction: isomorphism of ergodic automorphisms is continuously reducible to conjugacy of the mixing actions of $G$. The
corollary does not say anything about the converse.

(sec-cma-skew-products)=
## Reduction by skew products

If the acting group $G$ is amenable and only ergodic actions of $L$ are coded, then one copy of the fibre is enough: an ordinary skew
product over the same base takes the place of the extension over a subrelation. The next proposition gives such reductions, for generic
cocycles with weakly mixing values, and for a special cocycle with mixing values.

:::{prf:proposition} Reduction by skew products
:label: prop-reduction-from-ergodic-transformations-by-skew-products

Let $G$ be a countably infinite amenable group with a singular base, that is, a strictly free action of $G$ on $(B,\mu)$ as in
{prf:ref}`def-auxiliary-factors`(1), which has the Rokhlin entropy $0$. Let $H_1$ be a subspace of $L^2_0(\mu)$ as in that definition, and
let $a_j$ and $p_j=a_j^{*}*a_j$ be elements of $\mathbb{C}[G]$ as in
{prf:ref}`cor-mixing-gaussian-action-disjoint-from-the-regular-representation`(4) for this subspace. The elements $p_j$ occur in the
condition {eq}`eq-condition-for-the-recovery-of-the-base` in {prf:ref}`thm-recovery-of-the-base-of-a-skew-product`, which is a condition on
cocycles over the action on $B$. Let $L$ be a countable group with a coding group $(\Gamma,q)$ such that $\Gamma$ is amenable, and let
$\Omega=\{0,1\}^\Gamma$ with the product $\omega$ of the uniform measures on $\{0,1\}$ and with the Bernoulli action of $\Gamma$. For a
strict cocycle $c$ of the action on $B$ with values in $\Gamma$ and for an action $\alpha$ of $L$ on a standard probability space
$(A,\mu_A)$ let $S_c(\alpha)$ be the action

$$
S_c(\alpha)(g)(x,a,s)=\big(gx,\alpha(q(c(g,x)))a,c(g,x)s\big)\qquad(g\in G)
$$

of $G$ on $(B\times A\times\Omega,\mu\otimes\mu_A\otimes\omega)$.

1. Let $c$ have the return property and satisfy {eq}`eq-condition-for-the-recovery-of-the-base`. For every action $\alpha$ of $L$ the action
   $S_c(\alpha)$ has the Rokhlin entropy $0$ and the entropy $0$. The map $\alpha\mapsto S_c(\alpha)$ from $\operatorname{Act}_L(A,\mu_A)$
   to $\operatorname{Act}_G(B\times A\times\Omega,\mu\otimes\mu_A\otimes\omega)$ is continuous. If $\alpha$ and $\alpha'$ are ergodic
   actions of $L$ on standard probability spaces $(A,\mu_A)$ and $(A',\mu_{A'})$, then $\alpha$ and $\alpha'$ are isomorphic modulo null
   sets if and only if $S_c(\alpha)$ and $S_c(\alpha')$ are.
1. The cocycles $c\in Z^1(G,B;\Gamma)$ with the following properties form a comeagre set: a strict cocycle identified with $c$ has the
   properties required in (1), and $S_c(\alpha)$ is free and weakly mixing for every ergodic action $\alpha$ of $L$ on a standard
   probability space.
1. There is a strict cocycle $c$ that has the properties required in (1) and asymptotically invariant label distributions and for which
   $S_c(\alpha)$ is free and mixing for every ergodic action $\alpha$ of $L$ on a standard probability space.
:::

:::{prf:proof}
For an action $\alpha$ of $L$ on $(A,\mu_A)$ let $\rho_\alpha$ be the action $\rho_\alpha(k)(a,s)=(\alpha(q(k))a,ks)$ of $\Gamma$ on
$A\times\Omega$. Then $S_c(\alpha)$ is the skew product by $c$ of the action on $B$ and of $\rho_\alpha$.

*Properties of $\rho_\alpha$.* The kernel $\Delta$ of $q$ is infinite, and so $\Gamma$ is infinite. The action of $\Gamma$ on $\Omega$ is
mixing ({prf:ref}`thm-bernoulli-actions-are-mixing`). If $\alpha$ is ergodic, then the action $k\mapsto\alpha(q(k))$ of $\Gamma$ on $A$ is
ergodic, because $q$ is surjective, and so $\rho_\alpha$ is ergodic ({prf:ref}`prop-mixing-and-products-with-arbitrary-actions`(3), with the
subgroup $\Gamma$ of $\Gamma$). For every $\alpha$ the homomorphism
$\rho_\alpha\colon\Gamma\to\operatorname{Aut}(A\times\Omega,\mu_A\otimes\omega)$ is injective and has a closed image
({prf:ref}`prop-bernoulli-translates-are-discrete`(3) and (2)).

(1) The action on $B$ is strictly free, and $c$ has the return property. So the set $\{gx:g\in G,\ c(g,x)=e\}$ is infinite for almost every
$x\in B$ ({prf:ref}`lem-infinite-kernel-classes`(2)), and {prf:ref}`prop-small-generators-for-skew-products` says that $S_c(\alpha)$ has the
Rokhlin entropy $0$ and the entropy $0$. The map $\alpha\mapsto\rho_\alpha$ is continuous
({prf:ref}`cor-recovery-of-an-action-of-a-quotient-group`(2)), and so is the map that assigns to an action of $\Gamma$ on $A\times\Omega$
the skew product by $c$ ({prf:ref}`cor-skew-products-determine-the-fibre-action`(3)). So $\alpha\mapsto S_c(\alpha)$ is continuous.

Let $\alpha$ and $\alpha'$ be ergodic. If $R\in\operatorname{Iso}(A,A')$ conjugates $\alpha$ to $\alpha'$, then $(x,a,s)\mapsto(x,Ra,s)$ is
an isomorphism modulo null sets from $S_c(\alpha)$ to $S_c(\alpha')$. Conversely let $S_c(\alpha)$ and $S_c(\alpha')$ be isomorphic modulo
null sets. By {prf:ref}`cor-skew-products-determine-the-fibre-action`(1) there are an automorphism $\vartheta$ of $\Gamma$ and
$\psi\in\operatorname{Iso}(A\times\Omega,A'\times\Omega)$ with $\psi\rho_\alpha(k)=\rho_{\alpha'}(\vartheta(k))\psi$ for all $k\in\Gamma$.
By {prf:ref}`cor-recovery-of-an-action-of-a-quotient-group`(1) the Borel sets in $A\times\Omega$ that are almost invariant under
$\rho_\alpha(\Delta)$ are those that are equal almost everywhere to a set $N\times\Omega$ with a Borel set $N\subseteq A$, and the same
holds for $\alpha'$. Since $\vartheta(\Delta)=\Delta$, the map $\psi$ carries the classes of the sets $N\times\Omega$ onto the classes of
the sets $N'\times\Omega$ with Borel sets $N'\subseteq A'$. By {prf:ref}`prop-conjugacy-over-a-factor`(2) there is
$R\in\operatorname{Iso}(A,A')$ such that the first coordinate of $\psi(a,s)$ is $Ra$ for almost every $(a,s)$. For $k\in\Gamma$ we compare
the first coordinates in $\psi\rho_\alpha(k)=\rho_{\alpha'}(\vartheta(k))\psi$ and get $R\alpha(q(k))=\alpha'(q(\vartheta(k)))R$. There is
$u\in L$ with $q(\vartheta(k))=u\,q(k)\,u^{-1}$ for all $k\in\Gamma$. So $R\alpha(l)=\alpha'(ulu^{-1})R$ for all $l\in L$, and
$R_1=\alpha'(u)^{-1}R$ satisfies

$$
R_1\alpha(l)=\alpha'(u)^{-1}\alpha'(ulu^{-1})R=\alpha'(l)\alpha'(u)^{-1}R=\alpha'(l)R_1\qquad(l\in L).
$$

(2) and (3) If $\alpha$ is ergodic, then $\rho_\alpha$ is an ergodic action of $\Gamma$. So these claims are
{prf:ref}`thm-recovery-of-the-base-of-a-skew-product`(3) and (4).
:::

A singular base with the Rokhlin entropy $0$ exists for every countably infinite group by {prf:ref}`prop-existence-of-coding-data`. For
$L=\mathbb{Z}$ one can take the group $\Gamma=\mathbb{Z}[\frac12]\times\mathbb{Z}$ of {prf:ref}`ex-coding-group-for-the-integers`. With the
notation $\alpha_T$ for the action $n\mapsto T^n$ of $\mathbb{Z}$ and with a cocycle $c$ as in (3), the map $T\mapsto S_c(\alpha_T)$ is then
a continuous reduction of isomorphism of the ergodic automorphisms of $(A,\mu_A)$ to conjugacy of free and mixing actions of $G$ of entropy
zero.

The skew products are simpler than the coded actions $W(\alpha)$, but the proposition gives less. If there is a Borel set $N\subseteq A$
with $0<\mu_A(N)<1$ that is invariant under $\alpha$, then $B\times N\times\Omega$ is invariant under $S_c(\alpha)$, and so $S_c(\alpha)$ is
not ergodic. Hence ergodicity of $\alpha$ is needed in (2) and (3), while the actions $W(\alpha)$ are mixing for all $\alpha$. The
proposition also says nothing on mixing of higher order, and it is restricted to amenable groups $G$.

(sec-cma-entropy)=
## Mixing actions of a given entropy

The coded actions have entropy zero. A product with a Bernoulli action gives every other value of the entropy, and the coded action can
still be recovered, as the factor that belongs to the sets of entropy zero.

:::{prf:proposition} Reduction to mixing actions of a given entropy
:label: prop-mixing-actions-of-prescribed-entropy

Let $G$ be a countably infinite amenable group, let $(X,\mu)$ be a standard probability space whose measure is atomless, let
$h\in[0,\infty]$, and let $\mathcal{E}_h$ be the set of the elements of $\mathrm{FM}_G(X,\mu)$ that have the entropy $h$.

1. Let $L$ be a countable amenable group, and let $(A,\mu_A)$ be a standard probability space. There is a homeomorphism $\Xi_h$ from
   $\operatorname{Act}_L(A,\mu_A)$ onto a closed subset of $\operatorname{Act}_G(X,\mu)$ with values in $\mathcal{E}_h$ such that two
   elements $\alpha$ and $\alpha'$ of $\operatorname{Act}_L(A,\mu_A)$ are isomorphic modulo null sets if and only if $\Xi_h(\alpha)$ and
   $\Xi_h(\alpha')$ are conjugate. None of the actions $\Xi_h(\alpha)$ has completely positive entropy.
1. The set $\mathcal{E}_h$ is a Borel set. If $M$ is a Borel set with $\mathcal{E}_h\subseteq M\subseteq\operatorname{Act}_G(X,\mu)$, then
   the pairs of conjugate elements of $M$ form a $\boldsymbol{\Sigma}^1_1$-complete subset of
   $\operatorname{Act}_G(X,\mu)\times\operatorname{Act}_G(X,\mu)$, which is not a Borel set, and conjugacy on $M$ does not admit
   classification by countable structures.
:::

:::{prf:proof}
(1) Let $\Xi\colon\operatorname{Act}_L(A,\mu_A)\to\operatorname{Act}_G(X,\mu)$ be as in
{prf:ref}`thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions`. By
{prf:ref}`prop-entropy-of-bernoulli-actions-of-amenable-groups`(3) there is a probability measure $\kappa$ on a standard Borel space $D$
such that the Bernoulli action $\beta$ of $G$ on $(D^G,\kappa^G)$ has the entropy $h$. For $\xi\in\operatorname{Act}_G(X,\mu)$ let
$\xi\times\beta$ be the action $(\xi\times\beta)(g)=\xi(g)\times\beta(g)$ of $G$ on $(X\times D^G,\mu\otimes\kappa^G)$. By
{prf:ref}`prop-automorphisms-of-a-product-with-a-fixed-factor`(1) the map $\theta\mapsto\theta\times\beta(g)$ is, for every $g\in G$, a
homeomorphism from $\operatorname{Aut}(X,\mu)$ onto a closed subset of $\operatorname{Aut}(X\times D^G,\mu\otimes\kappa^G)$. Hence
$\xi\mapsto\xi\times\beta$ is a homeomorphism from $\operatorname{Act}_G(X,\mu)$ onto a closed subset of $\operatorname{Act}_G(X\times
D^G,\mu\otimes\kappa^G)$, because the topologies are those of subspaces of the products of copies of the two automorphism groups, and
$\operatorname{Act}_G(X,\mu)$ is closed in its product. The measure $\mu\otimes\kappa^G$ is atomless, since its points have measure $0$
({prf:ref}`prop-atoms-of-measures`(3)). Let $J\in\operatorname{Iso}(X\times D^G,X)$
({prf:ref}`thm-atomless-measures-on-standard-borel-spaces`), and let

$$
\Xi_h(\alpha)(g)=J\big(\Xi(\alpha)(g)\times\beta(g)\big)J^{-1}\qquad(\alpha\in\operatorname{Act}_L(A,\mu_A),\ g\in G).
$$

By {prf:ref}`prop-conjugation-of-automorphisms`(1) and {prf:ref}`thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions`(1) the map
$\Xi_h$ is a homeomorphism onto a closed subset of $\operatorname{Act}_G(X,\mu)$.

The action $\Xi(\alpha)$ is free, and so is $\Xi(\alpha)\times\beta$. Both factors are mixing of every order
({prf:ref}`thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions`(3) and {prf:ref}`ex-mixing-of-group-actions`(1)), and so is the
product ({prf:ref}`prop-mixing-of-factors-and-products`(1)). Its entropy is $0+h=h$
({prf:ref}`prop-properties-of-the-entropy-of-an-amenable-group-action`(4)). These properties do not change under isomorphisms modulo null
sets, and so $\Xi_h(\alpha)\in\mathcal{E}_h$.

If $\alpha$ and $\alpha'$ are isomorphic, then so are $\Xi(\alpha)$ and $\Xi(\alpha')$, and hence $\Xi(\alpha)\times\beta$ and
$\Xi(\alpha')\times\beta$. Conversely, if $\Xi_h(\alpha)$ and $\Xi_h(\alpha')$ are conjugate, then $\Xi(\alpha)\times\beta$ and
$\Xi(\alpha')\times\beta$ are isomorphic modulo null sets. As $\Xi(\alpha)$ and $\Xi(\alpha')$ have the entropy $0$,
{prf:ref}`cor-cancellation-of-bernoulli-factors` shows that they are isomorphic modulo null sets, and then $\alpha$ and $\alpha'$ are
isomorphic modulo null sets by {prf:ref}`thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions`(2). Isomorphic elements of
$\operatorname{Act}_G(X,\mu)$ are conjugate ({prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`).

Since $\mu$ is atomless, there is a Borel set $N\subseteq X$ with $\mu(N)=\frac12$. The entropy of $\Xi(\alpha)\times\beta$ with respect to
the partition into $N\times D^G$ and its complement is the entropy of $\Xi(\alpha)$ with respect to the partition into $N$ and $X\setminus
N$, which is $0$. So $\Xi(\alpha)\times\beta$ does not have completely positive entropy, and neither has the isomorphic action
$\Xi_h(\alpha)$.

(2) The set $\mathcal{E}_h$ is a Borel set by {prf:ref}`prop-mixing-classes-are-borel`(3) and {prf:ref}`prop-borel-entropy-classes`(3). The
pairs of conjugate elements of the Borel set $M$ form an analytic set ({prf:ref}`prop-conjugacy-is-analytic`(1),
{prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`, and {prf:ref}`prop-analytic-closure`). The group $\mathbb{Z}$ is amenable
({prf:ref}`thm-amenable-permanence`(1)). Let $\Xi_h$ be the map in (1) for $L=\mathbb{Z}$ and $(A,\mu_A)=(X,\mu)$. For
$T\in\operatorname{Erg}(X,\mu)$ let $\alpha_T(n)=T^n$ and $\Phi(T)=\Xi_h(\alpha_T)$. The map $\Phi$ is continuous, since
$\operatorname{Aut}(X,\mu)$ is a topological group ({prf:ref}`thm-automorphism-group-is-polish`(2)), and its values belong to $M$. Elements
$T$ and $T'$ of $\operatorname{Erg}(X,\mu)$ are isomorphic modulo null sets if and only if $\Phi(T)$ and $\Phi(T')$ are conjugate
({prf:ref}`prop-conjugation-of-automorphisms`(2)). So the claims follow from {prf:ref}`lem-relations-to-which-isomorphism-reduces`.
:::

For $h=0$ the measure $\kappa$ in the proof is a point mass, and $\Xi_0$ is another map as in
{prf:ref}`thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions`. For $h>0$ the actions in the image of $\Xi_h$ have a factor of
entropy zero, and the proposition says nothing on the actions with completely positive entropy. For the group of the integers the actions
with completely positive entropy are given by the Kolmogorov automorphisms
({prf:ref}`thm-kolmogorov-automorphisms-and-the-pinsker-sigma-algebra`(2)), whose isomorphism is the topic of
[](#sec-conjugacy-of-kolmogorov-automorphisms).

% history

Foreman, Rudolph, and Weiss proved in a paper that appeared in 2011 that isomorphism of ergodic automorphisms is a complete analytic
relation. They code trees by ergodic automorphisms, in such a way that a tree has an infinite branch if and only if the automorphism is
isomorphic to its inverse (Theorem 7, pp. 1538–1539, and Corollary 8, p. 1539 of {cite}`ForemanRudolphWeiss2011`). Kechris asked in his book
of 2010, which already mentions their result, whether conjugacy of the free ergodic actions is not Borel for the other groups either
(Section 18, pp. 122–123 of {cite}`Kechris2010`). For every countably infinite group the book contains the theorem that conjugacy of the
free ergodic actions does not admit classification by countable structures, which it attributes to Foreman and Weiss and to Hjorth. It
remarks that this holds for the free and weakly mixing actions too, and for the free and mixing actions if the group is not amenable, and it
leaves open whether it holds for the mixing actions of all infinite groups (Theorem 13.7 and the second remark after it, p. 96 of
{cite}`Kechris2010`). Moroz and Törnquist state the question of Kechris in the form whether conjugacy of these actions is a Borel relation,
and whether it is complete analytic, for a given countable group (Problem 1.1, p. 2 of {cite}`MorozTornquist2021`). By rigidity techniques
they answered it for the groups that contain a nonabelian free group as a normal subgroup (Theorem 1.2, p. 2 of {cite}`MorozTornquist2021`),
and Törnquist had done so in 2011 for the groups with the relative property (T) over an infinite subgroup (p. 328 of {cite}`Tornquist2011`).
In both cases the relation is complete analytic even on the free and weakly mixing actions (pp. 2–3 of {cite}`MorozTornquist2021`). Gardella
and Lupini proved that conjugacy of the free ergodic actions is not Borel for any nonamenable countable group (Theorem A, p. 4 of
{cite}`GardellaLupini2026`), and they conjectured the same for all infinite amenable groups (Conjecture 1.2, p. 4 of
{cite}`GardellaLupini2026`).

For the group of the integers the theorem of Foreman, Rudolph, and Weiss has been sharpened. Kunde proved in 2024 that isomorphism is
complete analytic on the weakly mixing automorphisms, also on weakly mixing diffeomorphisms of the disk, the annulus, and the torus, and
that his automorphisms have entropy zero (Theorems A and B, pp. 5609–5610 of {cite}`Kunde2024`). Gerber and Kunde proved it for mixing
automorphisms of entropy zero, in a preprint of 2025 that has not been refereed (Theorem 1, p. 5 of {cite}`GerberKunde2025Mixing`). Both use
reductions of trees.

A preprint of Foreman and Weiss of 2025, which has not been refereed, states that conjugacy of the free ergodic actions is complete analytic
for every countable group with a homomorphism onto $\mathbb{Z}$. From an ergodic automorphism they form the product of the action that it
defines and of a Bernoulli action, as in {prf:ref}`prop-reduction-by-products-with-a-bernoulli-action`, and they recover the automorphism
from the sets that are invariant under the kernel of the homomorphism (Theorem 1 and its proof, p. 3 of {cite}`ForemanWeiss2025`). This step
needs an infinite kernel, since a finite subgroup has further invariant sets in a Bernoulli action.

The other results of this page come from a preprint of Lupini of 2026, which has not been refereed. It contains the reduction of
{prf:ref}`thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions`, the complete analyticity in
{prf:ref}`cor-conjugacy-of-mixing-actions-complete-analytic`, and the comparison of the amenable groups (Theorem 1, p. 2 of
{cite}`LupiniMixingActions2026`), the auxiliary group (Lemma 10, pp. 18–19 of {cite}`LupiniMixingActions2026`), and the prescription of the
entropy (Proposition 12, p. 21 of {cite}`LupiniMixingActions2026`). The complete analyticity is more than the conjecture on amenable groups
asks for. That the reduction is a homeomorphism onto a closed set is a part of a later theorem there (Theorem 14(3), pp. 24 and 27 of
{cite}`LupiniMixingActions2026`). That the actions have Rokhlin entropy zero depends on a theorem of Seward on Gaussian actions (Corollary
1.3, p. 352, and Corollary 4.7, pp. 366–367 of {cite}`Seward2023`).

The statements on this page differ from those of the preprint in some points. Finite groups are admitted as the source of the reduction, for
which the auxiliary group has infinitely many primes for each element of the given group instead of one. The preprint counts the orders of
mixing by the number of the sets, so that its order $r$ is the order $r-1$ of this page. The data of the construction are collected in
{prf:ref}`def-coding-of-actions-by-mixing-actions`, and {prf:ref}`lem-relations-to-which-isomorphism-reduces` is used in place of a separate
argument for each class of actions. It also gives the statements on classification by countable structures. They are not in the preprint,
and for the free ergodic and for the free and weakly mixing actions they were known before, as is said above.
