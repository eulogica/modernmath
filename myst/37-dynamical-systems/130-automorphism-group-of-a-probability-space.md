(sec-automorphism-group-of-a-probability-space)=
# The group of automorphisms of a standard probability space

An automorphism of a probability space is an invertible map of the space onto itself that preserves the measure, and two automorphisms are
regarded as equal if they agree almost everywhere. The automorphisms form a group, and this group has a natural topology, the weak topology,
in which two automorphisms are close to each other if they move each of finitely many given sets to almost the same place. For example, the
rotations of the circle are automorphisms of the circle with its normalised length. The rotation by a small nonzero angle has no fixed
point, but it moves every arc only a little, and so it is close to the identity. If the space is a standard Borel space, then the group is a
Polish group, and the methods of descriptive set theory apply to it. The group acts by conjugation on itself and on the spaces of the
measure-preserving actions of countable groups, and two actions are in the same orbit if and only if they are isomorphic.

This page contains, as its main results, the theorem that the automorphisms of a standard probability space are the same as the
automorphisms of its algebra of measurable sets modulo null sets that preserve the measure, and the same as the isometries of this algebra
that fix the empty set ({prf:ref}`thm-automorphisms-and-the-measure-algebra`); the theorem that the automorphism group is a Polish group for
the weak topology, with an explicit complete metric ({prf:ref}`thm-automorphism-group-is-polish`); and the theorem that the maps which are
invertible almost everywhere and preserve only the null sets form a Polish group as well, which contains the automorphism group as a closed
subgroup ({prf:ref}`thm-nonsingular-automorphism-group-is-polish`).

It also contains the definition of the measure algebra ({prf:ref}`def-measure-algebra-of-a-probability-space`) with its properties
({prf:ref}`prop-properties-of-the-measure-algebra`); the point realisation of homomorphisms between measure algebras
({prf:ref}`prop-point-realisation-of-measure-algebra-maps`); the definition of automorphisms and of the weak topology
({prf:ref}`def-automorphism-group-of-a-probability-space`); the choice of bijective representatives
({prf:ref}`prop-automorphisms-are-given-by-borel-isomorphisms`); the description of the weak topology by unitary operators
({prf:ref}`prop-weak-topology-on-automorphisms`) and by the convergence of sets and of maps ({prf:ref}`prop-convergence-of-automorphisms`),
with a criterion for the existence of a limit ({prf:ref}`prop-cauchy-criterion-for-automorphisms`); homeomorphisms as automorphisms
({prf:ref}`prop-homeomorphisms-as-automorphisms`); examples ({prf:ref}`ex-automorphism-groups-of-probability-spaces` and
{prf:ref}`ex-nonsingular-automorphisms-and-derivatives`); the topology of the group of nonsingular automorphisms
({prf:ref}`def-nonsingular-automorphism-group`) and its unitary operators ({prf:ref}`prop-operators-of-nonsingular-automorphisms`);
conjugation ({prf:ref}`prop-conjugation-of-automorphisms`), centralisers, and other closed subgroups
({prf:ref}`prop-centralisers-are-closed`); a Borel choice of representatives for all automorphisms at once
({prf:ref}`lem-evaluation-has-a-borel-version`); the form of an isomorphism of two products that carries the first factor to the first
factor ({prf:ref}`prop-conjugacy-over-a-factor`); the automorphisms of a product that preserve the factors or fix one of them
({prf:ref}`prop-automorphisms-of-a-product-with-a-fixed-factor`); the Polish space of the actions of a countable group
({prf:ref}`prop-space-of-actions-of-a-countable-group`), in which the free actions and the ergodic actions form $G_\delta$ sets
({prf:ref}`prop-free-and-ergodic-actions-g-delta`); the Polish space of all measure-preserving maps
({prf:ref}`prop-space-of-measure-preserving-maps`); the statement that the isomorphism of actions is an analytic relation
({prf:ref}`prop-conjugacy-is-analytic`); and compact actions ({prf:ref}`def-compact-action`) with their characterisations
({prf:ref}`prop-characterisations-of-compact-actions`), the largest compact factor of an action ({prf:ref}`prop-compact-vectors`), and the
compact vectors of the product with a weakly mixing action ({prf:ref}`prop-compact-vectors-of-a-product`).

**Conventions.** A *standard probability space* is a standard Borel space $X$ with a probability measure $\mu$ on its Borel sets, which are
called the measurable sets of $X$. Points of positive measure are allowed. A set is conull if its complement is a null set. The image of a
measure $\mu$ under a measurable map $\varphi$ is $\varphi_{*}\mu$, and $\nu\ll\mu$ means that every null set of $\mu$ is a null set of
$\nu$. The indicator function of a set $A$ is $1_A$. The Hilbert space $L^2(\mu)$ is complex, with $\langle f,g\rangle=\int
f\overline{g}\,d\mu$. We have $\mathbb{N}=\{0,1,2,\dots\}$, and $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ is the circle group. If a semigroup acts
on $X$, then $s^{-1}(A)=\{x\in X:sx\in A\}$. The product of two standard probability spaces $(X,\mu)$ and $(Y,\nu)$ is $X\times Y$ with the
measure $\mu\otimes\nu$, and it is a standard probability space ({prf:ref}`def-standard-borel`).

(sec-aut-measure-algebra)=
## The measure algebra

:::{prf:definition} The measure algebra
:label: def-measure-algebra-of-a-probability-space

Let $(X,\mathcal{A},\mu)$ be a probability space.

1. The *measure algebra* $\mathrm{MALG}_\mu$ of $\mu$ is the set of the classes of the measurable sets for equality almost everywhere. It
   carries the union, the intersection, the difference, and the complement that these operations induce on the classes, the order in which
   the class of $A$ is at most the class of $B$ if $A\subseteq B$ almost everywhere, the measure $\mu$, and the metric
   $d_\mu(A,B)=\mu(A\mathbin{\triangle}B)$ of {prf:ref}`thm-metric-of-measurable-sets`.
1. Let $(Y,\mathcal{B},\nu)$ be a probability space. A map $\Phi\colon\mathrm{MALG}_\nu\to\mathrm{MALG}_\mu$ is a *Boolean homomorphism* if
   $\Phi(B\cup C)=\Phi(B)\cup\Phi(C)$ and $\Phi(Y\setminus B)=X\setminus\Phi(B)$ for all $B$ and $C$. It *respects countable unions* if
   $\Phi(\bigcup_nB_n)=\bigcup_n\Phi(B_n)$ for every sequence $(B_n)$, and it *preserves the measure* if $\mu(\Phi(B))=\nu(B)$ for every
   $B$. A bijective Boolean homomorphism is a *Boolean isomorphism*, and a Boolean isomorphism of $\mathrm{MALG}_\mu$ onto itself is a
   *Boolean automorphism*.
1. A family $\mathcal{G}$ of measurable subsets of $X$ *generates* $\mathrm{MALG}_\mu$ if every measurable set is equal almost everywhere to
   a set in the $\sigma$-algebra that $\mathcal{G}$ generates.
:::

The operations, also the unions of sequences, are well defined on the classes by {prf:ref}`prop-negligible-sets`(4). We write the same
letter for a set and for its class. A Boolean homomorphism $\Phi$ satisfies
$\Phi(Y)=\Phi(\emptyset)\cup\Phi(Y\setminus\emptyset)=\Phi(\emptyset)\cup(X\setminus\Phi(\emptyset))=X$, hence $\Phi(\emptyset)=\emptyset$.
It also respects the intersection $B\cap C=Y\setminus((Y\setminus B)\cup(Y\setminus C))$, the differences, the symmetric differences, and
the order, since $B\subseteq C$ if and only if $B\cup C=C$.

Let $\varphi\colon X\to Y$ be a measurable map with $\varphi_{*}\mu\ll\nu$. If $B=C$ almost everywhere, then $\varphi^{-1}(B)$ and
$\varphi^{-1}(C)$ differ by the null set $\varphi^{-1}(B\mathbin{\triangle}C)$. So $B\mapsto\varphi^{-1}(B)$ defines a map
$\mathrm{MALG}_\nu\to\mathrm{MALG}_\mu$, which is a Boolean homomorphism and respects countable unions. It preserves the measure if and only
if $\varphi$ does.

:::{prf:proposition} Properties of the measure algebra
:label: prop-properties-of-the-measure-algebra

Let $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$ be probability spaces.

1. The metric space $\mathrm{MALG}_\mu$ is complete, and the union, the intersection, the difference, the complement, and the measure are
   continuous on it. If $\mathcal{A}$ is countably generated, for example if $X$ is a standard Borel space, then $\mathrm{MALG}_\mu$ is
   separable, and so it is a Polish space.
1. For every sequence $(A_n)$ in $\mathrm{MALG}_\mu$ the union $\bigcup_nA_n$ is the least upper bound of the sets $A_n$, and the finite
   unions $A_1\cup\dots\cup A_n$ converge to it.
1. Let $\mathcal{K}$ be a nonempty closed subset of $\mathrm{MALG}_\mu$ that contains the union of any two of its members and the complement
   of each of them. Then the sets $A\in\mathcal{A}$ whose class is in $\mathcal{K}$ form a $\sigma$-algebra. If $\mathcal{K}$ contains the
   classes of a family that generates $\mathrm{MALG}_\mu$, then $\mathcal{K}=\mathrm{MALG}_\mu$.
1. Every Boolean isomorphism $\mathrm{MALG}_\nu\to\mathrm{MALG}_\mu$ respects countable unions.
1. Every Boolean homomorphism $\mathrm{MALG}_\nu\to\mathrm{MALG}_\mu$ that preserves the measure is isometric, respects countable unions,
   and has a closed image.
1. Let $\mathcal{R}$ be an algebra of subsets of $Y$ that generates the $\sigma$-algebra $\mathcal{B}$, and let
   $\Psi\colon\mathcal{R}\to\mathrm{MALG}_\mu$ be a map with $\Psi(R\cup S)=\Psi(R)\cup\Psi(S)$, $\Psi(Y\setminus R)=X\setminus\Psi(R)$, and
   $\mu(\Psi(R))=\nu(R)$ for all $R,S\in\mathcal{R}$. Then there is exactly one Boolean homomorphism
   $\Phi\colon\mathrm{MALG}_\nu\to\mathrm{MALG}_\mu$ that preserves the measure and satisfies $\Phi(R)=\Psi(R)$ for every $R\in\mathcal{R}$.
:::

:::{prf:proof}
(1) The completeness is {prf:ref}`thm-metric-of-measurable-sets`(3), and the continuity follows from the inequalities in
{prf:ref}`thm-metric-of-measurable-sets`(2), where the complement is the difference $X\setminus A$. If $\mathcal{A}$ is countably generated,
then $\mu$ is separable by {prf:ref}`prop-separable-measure-criterion`(1). This applies to standard Borel spaces by
{prf:ref}`prop-countably-generated`(3).

(2) If $A_n\subseteq B$ almost everywhere for every $n$, then $\bigcup_nA_n\subseteq B$ almost everywhere, since a union of a sequence of
null sets is a null set. The sets $\bigcup_nA_n\setminus(A_1\cup\dots\cup A_n)$ decrease to $\emptyset$, and so their measures tend to $0$.

(3) The set $\mathcal{K}$ contains a class $A$ and its complement, hence $X$. If the classes of $A_1,A_2,\dots$ are in $\mathcal{K}$, then
so are those of the finite unions, and by (2) that of $\bigcup_nA_n$, because $\mathcal{K}$ is closed. So the sets with a class in
$\mathcal{K}$ form a $\sigma$-algebra. If it contains a family $\mathcal{G}$ that generates $\mathrm{MALG}_\mu$, then it contains the
$\sigma$-algebra generated by $\mathcal{G}$, and hence $\mathcal{K}$ contains every class.

(4) A Boolean isomorphism $\Phi$ and its inverse respect the order. So $\Phi$ maps the least upper bound of a sequence to the least upper
bound of the images, and (2) applies.

(5) Let $\Phi$ be such a homomorphism. Then
$\mu(\Phi(B)\mathbin{\triangle}\Phi(C))=\mu(\Phi(B\mathbin{\triangle}C))=\nu(B\mathbin{\triangle}C)$, and so $\Phi$ is isometric. As
$\mathrm{MALG}_\nu$ is complete, the image is complete, and hence closed. If $B=\bigcup_nB_n$, then $\Phi(B_1)\cup\dots\cup\Phi(B_n)$ is the
image of $B_1\cup\dots\cup B_n$, so it converges to $\Phi(B)$ by (2) and the continuity of $\Phi$, and it converges to $\bigcup_n\Phi(B_n)$
by (2).

(6) The assumptions imply that $\Psi$ respects symmetric differences, and so
$\mu(\Psi(R)\mathbin{\triangle}\Psi(S))=\nu(R\mathbin{\triangle}S)$ for $R,S\in\mathcal{R}$. Hence $\Psi(R)$ depends only on the class of
$R$. Let $B\in\mathcal{B}$. By {prf:ref}`thm-approximation-by-generators` there are $R_n\in\mathcal{R}$ with
$\nu(R_n\mathbin{\triangle}B)\to0$. The sequence $(\Psi(R_n))$ is a Cauchy sequence, and by (1) it has a limit $\Phi(B)$. The limit does not
depend on the choice of the sequence, because two such sequences can be combined into one. So $\Phi$ is defined on $\mathrm{MALG}_\nu$ and
extends $\Psi$, and by the continuity in (1) it respects unions and complements and preserves the measure. It is the only such map, since a
Boolean homomorphism that preserves the measure is continuous by (5), and the classes of the members of $\mathcal{R}$ are dense.
:::

The next proposition turns homomorphisms between measure algebras into maps between the spaces. The idea is to describe a point $y$ of $Y$
by the sequence that says in which of countably many sets $y$ lies. A homomorphism carries these sets to sets in $X$, and so it assigns a
sequence of this kind to almost every point of $X$.

:::{prf:proposition} Point realisation of maps between measure algebras
:label: prop-point-realisation-of-measure-algebra-maps

Let $(X,\mathcal{A},\mu)$ be a probability space, and let $\nu$ be a probability measure on a standard Borel space $Y$. Let
$\Phi\colon\mathrm{MALG}_\nu\to\mathrm{MALG}_\mu$ be a Boolean homomorphism that respects countable unions.

1. There is a measurable map $\varphi\colon X\to Y$ such that $\varphi^{-1}(B)=\Phi(B)$ almost everywhere for every measurable set
   $B\subseteq Y$. Any two maps with this property are equal almost everywhere.
1. We have $\varphi_{*}\mu\ll\nu$. The measures $\varphi_{*}\mu$ and $\nu$ have the same null sets if and only if $\Phi$ is injective, and
   they are equal if and only if $\Phi$ preserves the measure.
1. Suppose that $X$ is a standard Borel space and that $\Phi$ is bijective, and let $\psi\colon Y\to X$ be the map that (1) gives for
   $\Phi^{-1}$. Then $\psi(\varphi(x))=x$ for almost every $x\in X$ and $\varphi(\psi(y))=y$ for almost every $y\in Y$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-countably-generated`(3) and (1) there is a sequence $(B_n)_{n\in\mathbb{N}}$ of Borel subsets of $Y$ that separates
the points of $Y$. Let $j\colon Y\to\{0,1\}^{\mathbb{N}}$ be the map with $j(y)(n)=1$ if and only if $y\in B_n$. It is an injective Borel
map, and by {prf:ref}`thm-lusin-souslin` it is a Borel isomorphism from $Y$ onto a Borel set $j(Y)$. Choose measurable sets $A_n\subseteq X$
in the classes $\Phi(B_n)$, and let $f\colon X\to\{0,1\}^{\mathbb{N}}$ be the measurable map with $f(x)(n)=1$ if and only if $x\in A_n$.

Let $\mathcal{D}$ be the set of the Borel sets $C\subseteq\{0,1\}^{\mathbb{N}}$ for which the class of $f^{-1}(C)$ is $\Phi(j^{-1}(C))$. It
contains the sets $\{z:z(n)=1\}$, since $j^{-1}$ and $f^{-1}$ take them to $B_n$ and $A_n$. It contains the complement of each of its
members and the union of every sequence of its members, because $\Phi$ respects these operations. The sets $\{z:z(n)=1\}$ generate the Borel
$\sigma$-algebra of $\{0,1\}^{\mathbb{N}}$, and so $\mathcal{D}$ contains all Borel sets. For the complement $C$ of $j(Y)$ we have
$j^{-1}(C)=\emptyset$, and so $f^{-1}(C)$ is a null set. Fix $y_0\in Y$, and put $\varphi(x)=j^{-1}(f(x))$ if $f(x)\in j(Y)$ and
$\varphi(x)=y_0$ otherwise. This map is measurable. If $B\subseteq Y$ is a Borel set, then $j(B)$ is a Borel set, and almost everywhere
$\varphi^{-1}(B)=f^{-1}(j(B))$, whose class is $\Phi(j^{-1}(j(B)))=\Phi(B)$.

Let $\varphi'$ be a second map with this property. For every $n$ the sets $\varphi^{-1}(B_n)$ and $\varphi'^{-1}(B_n)$ are equal almost
everywhere. Hence almost every $x$ has the property that, for all $n$, $\varphi(x)\in B_n$ if and only if $\varphi'(x)\in B_n$, and then
$\varphi(x)=\varphi'(x)$.

(2) If $\nu(B)=0$, then $\Phi(B)=\Phi(\emptyset)=\emptyset$, and so $\mu(\varphi^{-1}(B))=0$. The measures have the same null sets if and
only if $\Phi(B)=\emptyset$ implies $B=\emptyset$ in $\mathrm{MALG}_\nu$. This holds if and only if $\Phi$ is injective, since
$\Phi(B)=\Phi(C)$ means that $\Phi(B\mathbin{\triangle}C)=\emptyset$. The last statement holds because $\varphi_{*}\mu(B)=\mu(\Phi(B))$.

(3) By {prf:ref}`prop-properties-of-the-measure-algebra`(4) the Boolean isomorphism $\Phi^{-1}$ respects countable unions, and so (1)
applies to it. For a Borel set $A\subseteq X$ we have $(\psi\circ\varphi)^{-1}(A)=\varphi^{-1}(\psi^{-1}(A))$. Here $\psi^{-1}(A)$ is in the
class $\Phi^{-1}(A)$, and $\varphi^{-1}$ takes sets that are equal almost everywhere to such sets by (2). So the class of
$(\psi\circ\varphi)^{-1}(A)$ is $\Phi(\Phi^{-1}(A))=A$. Hence $\psi\circ\varphi$ and the identity map of $X$ both realise the identity map
of $\mathrm{MALG}_\mu$, and by the uniqueness in (1) they are equal almost everywhere. The other equation is proved in the same way.
:::

In particular every Boolean homomorphism that preserves the measure is realised by a measure-preserving map, by
{prf:ref}`prop-properties-of-the-measure-algebra`(5). Such a homomorphism need not be surjective. For example, let $\lambda$ be the Haar
measure of $\mathbb{T}$ with $\lambda(\mathbb{T})=1$, and let $\varphi(u)=2u$ ({prf:ref}`ex-measure-preserving-maps`(2)). All sets
$\varphi^{-1}(B)$ are invariant under the rotation $u\mapsto u+\frac12$, and so a half circle is not among them, not even up to a null set.

(sec-aut-automorphisms)=
## Automorphisms

:::{prf:definition} Automorphisms of a probability space
:label: def-automorphism-group-of-a-probability-space

Let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces.

1. A *nonsingular isomorphism* from $(X,\mu)$ to $(Y,\nu)$ is a measurable map $\theta\colon X\to Y$ such that $\theta_{*}\mu$ and $\nu$
   have the same null sets and such that there is a measurable map $\zeta\colon Y\to X$ with $\zeta(\theta(x))=x$ for almost every $x\in X$
   and $\theta(\zeta(y))=y$ for almost every $y\in Y$. It is an *isomorphism* if $\theta_{*}\mu=\nu$. Nonsingular isomorphisms that are
   equal almost everywhere are identified. The class of $\zeta$ depends only on the class of $\theta$, and it is denoted by $\theta^{-1}$.
1. For a measurable set $A\subseteq X$ let $\theta(A)\in\mathrm{MALG}_\nu$ be the class of the preimage of $A$ under the map $\theta^{-1}$.
   If $\theta$ is given by a bijective map with a measurable inverse, this is the class of the image of $A$.
1. The set of the isomorphisms from $(X,\mu)$ to $(Y,\nu)$ is denoted by $\operatorname{Iso}(X,Y)$, or by
   $\operatorname{Iso}((X,\mu),(Y,\nu))$. The *weak topology* on it is the coarsest topology for which the maps

   $$
     \operatorname{Iso}(X,Y)\to\mathrm{MALG}_\nu,\qquad\theta\mapsto\theta(A),
   $$

   are continuous for all measurable sets $A\subseteq X$.
1. The *automorphism group* $\operatorname{Aut}(X,\mu)$ of $(X,\mu)$ is $\operatorname{Iso}(X,X)$ with the composition of maps and the weak
   topology. The group of all nonsingular isomorphisms from $(X,\mu)$ to itself, which are called the *nonsingular automorphisms*, is
   denoted by $\operatorname{Aut}^{*}(X,\mu)$.
:::

The definition makes sense for the following reasons. Let $\zeta$ and $\zeta'$ have the property in (1). By
{prf:ref}`prop-absolute-continuity`(3) the measure $\zeta'_{*}\nu$ has the same null sets as
$\zeta'_{*}(\theta_{*}\mu)=(\zeta'\circ\theta)_{*}\mu=\mu$. So for almost every $y\in Y$ we have $\zeta(\theta(\zeta'(y)))=\zeta'(y)$, and
for almost every $y$ also $\theta(\zeta'(y))=y$. Hence $\zeta=\zeta'$ almost everywhere. This also shows that $\theta^{-1}$ is a nonsingular
isomorphism from $(Y,\nu)$ to $(X,\mu)$, and that it is an isomorphism if $\theta$ is. If $\theta$ and $\theta'$ are equal almost
everywhere, then so are $\eta\circ\theta$ and $\eta\circ\theta'$, and also $\theta\circ\zeta$ and $\theta'\circ\zeta$, for all nonsingular
isomorphisms $\eta$ and $\zeta$ for which the compositions are defined, since the preimage of a null set under $\zeta$ is a null set. So the
composition is defined on the classes, compositions of nonsingular isomorphisms are nonsingular isomorphisms, and
$\operatorname{Aut}(X,\mu)$ and $\operatorname{Aut}^{*}(X,\mu)$ are groups. By definition

$$
(\eta\circ\theta)(A)=\eta(\theta(A)),\qquad\theta^{-1}(\theta(A))=A,
$$

and $\theta^{-1}(B)$ is the class of the preimage of $B$ under the map $\theta$, as usual. For isomorphisms $\nu(\theta(A))=\mu(A)$.

By {prf:ref}`thm-isomorphism-by-almost-inverse-maps`, applied to the identity maps, $\operatorname{Iso}(X,Y)$ is nonempty if and only if the
measure spaces are isomorphic modulo null sets in the sense of {prf:ref}`def-isomorphism-modulo-null-sets`. If $\mu$ and $\nu$ are atomless,
this is always the case ({prf:ref}`thm-atomless-measures-on-standard-borel-spaces`).

:::{prf:proposition} Automorphisms are given by Borel isomorphisms
:label: prop-automorphisms-are-given-by-borel-isomorphisms

Let $(X,\mu)$ be a standard probability space. Every nonsingular automorphism of $(X,\mu)$, and in particular every automorphism, is equal
almost everywhere to a bijective map $X\to X$ that is measurable together with its inverse.
:::

:::{prf:proof}
Let $\varphi$ and $\psi$ be measurable maps $X\to X$ that represent $\theta\in\operatorname{Aut}^{*}(X,\mu)$ and $\theta^{-1}$. Let

$$
E=\{x\in X:\psi(\varphi(x))=x\}\qquad\text{and}\qquad F=\{y\in X:\varphi(\psi(y))=y\}.
$$

If $(B_n)$ is a sequence of Borel sets that separates the points of $X$ ({prf:ref}`prop-countably-generated`), then $x\in E$ if and only if,
for every $n$, $x\in B_n$ is equivalent to $\psi(\varphi(x))\in B_n$. So $E$ is a Borel set, and in the same way $F$ is one. Both are
conull. For $x\in E$ we have $\varphi(\psi(\varphi(x)))=\varphi(x)$, that is, $\varphi(x)\in F$, and for $y\in F$ similarly $\psi(y)\in E$.
So $\varphi$ restricts to a bijection $E\to F$ whose inverse is the restriction of $\psi$, and both are Borel maps.

Let $P=\{x\in X:\mu(\{x\})>0\}$. This set is countable. Suppose first that $\mu(P)=1$. Conull sets contain $P$, and so $P\subseteq E\cap F$.
If $x\in P$, then $\varphi_{*}\mu(\{\varphi(x)\})\geq\mu(\{x\})>0$, hence $\mu(\{\varphi(x)\})>0$, that is, $\varphi(x)\in P$. In the same
way $\psi(P)\subseteq P$. So $\varphi$ permutes $P$, and the map that is $\varphi$ on $P$ and the identity on $X\setminus P$ has the
required properties.

Now suppose that $\mu(P)<1$. The Borel set $D=E\setminus P$ has positive measure, and each of its points has measure $0$, so $D$ is
uncountable. By {prf:ref}`cor-borel-subspace-standard` and {prf:ref}`thm-isomorphism-theorem` there is a Borel isomorphism from
$\{0,1\}^{\mathbb{N}}\times\{0,1\}^{\mathbb{N}}$ onto $D$. The images of the sets $\{z\}\times\{0,1\}^{\mathbb{N}}$ are uncountably many
pairwise disjoint uncountable Borel sets. At most countably many of them have positive measure, and so one of them, say $N$, is a null set.
The set $N'=\varphi(N)=F\cap\psi^{-1}(N)$ is an uncountable Borel subset of $F$, and it is a null set since $\psi$ is nonsingular. By the
same two theorems there is a Borel isomorphism $\chi$ from the uncountable Borel set $(X\setminus E)\cup N$ onto the uncountable Borel set
$(X\setminus F)\cup N'$. The map that is $\varphi$ on $E\setminus N$ and $\chi$ on $(X\setminus E)\cup N$ is a Borel isomorphism from $X$
onto $X$, and it is equal to $\varphi$ almost everywhere.
:::

For isomorphisms between two different atomless spaces the corresponding statement is contained in
{prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`. It can fail if there are atoms: the interval $[0,1]$ with a point mass and a space
with one point are isomorphic, but there is no bijection between them.

:::{prf:theorem} Automorphisms and the measure algebra
:label: thm-automorphisms-and-the-measure-algebra

Let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces. For a nonsingular isomorphism $\theta$ from $(X,\mu)$ to $(Y,\nu)$ let
$\Phi_\theta\colon\mathrm{MALG}_\mu\to\mathrm{MALG}_\nu$ be the map $\Phi_\theta(A)=\theta(A)$.

1. The map $\theta\mapsto\Phi_\theta$ is a bijection from the set of the nonsingular isomorphisms from $(X,\mu)$ to $(Y,\nu)$ onto the set
   of the Boolean isomorphisms $\mathrm{MALG}_\mu\to\mathrm{MALG}_\nu$. We have $\Phi_{\eta\circ\theta}=\Phi_\eta\circ\Phi_\theta$ if $\eta$
   is a nonsingular isomorphism from $(Y,\nu)$ to a standard probability space. In particular $\operatorname{Aut}^{*}(X,\mu)$ is isomorphic
   to the group of the Boolean automorphisms of $\mathrm{MALG}_\mu$.
1. The nonsingular isomorphism $\theta$ is an isomorphism if and only if $\Phi_\theta$ preserves the measure. In particular
   $\operatorname{Aut}(X,\mu)$ is isomorphic to the group of the Boolean automorphisms of $\mathrm{MALG}_\mu$ that preserve the measure.
1. A map $\Phi\colon\mathrm{MALG}_\mu\to\mathrm{MALG}_\nu$ is $\Phi_\theta$ for some $\theta\in\operatorname{Iso}(X,Y)$ if and only if it is
   isometric and surjective and $\Phi(\emptyset)=\emptyset$. In particular $\operatorname{Aut}(X,\mu)$ is isomorphic to the group of the
   isometries of $\mathrm{MALG}_\mu$ onto itself that fix $\emptyset$.
:::

:::{prf:proof}
(1) The map $\Phi_\theta$ is the Boolean homomorphism that is given by the preimages under $\theta^{-1}$, and
$\Phi_{\eta\circ\theta}=\Phi_\eta\circ\Phi_\theta$ by the remarks after the definition. So $\Phi_\theta$ is bijective with the inverse
$\Phi_{\theta^{-1}}$. If $\Phi_\theta=\Phi_{\theta'}$, then the maps $\theta^{-1}$ and $\theta'^{-1}$ realise the same homomorphism, and by
{prf:ref}`prop-point-realisation-of-measure-algebra-maps`(1) they are equal almost everywhere, whence $\theta=\theta'$. Now let
$\Phi\colon\mathrm{MALG}_\mu\to\mathrm{MALG}_\nu$ be a Boolean isomorphism. By {prf:ref}`prop-properties-of-the-measure-algebra`(4) it
respects countable unions, and so does $\Phi^{-1}$. By {prf:ref}`prop-point-realisation-of-measure-algebra-maps` there are measurable maps
$\varphi\colon Y\to X$ and $\psi\colon X\to Y$ that realise $\Phi$ and $\Phi^{-1}$, they are inverse to each other almost everywhere, and
$\psi_{*}\mu$ has the same null sets as $\nu$, since $\Phi^{-1}$ is injective. So $\psi$ is a nonsingular isomorphism with
$\psi^{-1}=\varphi$, and $\Phi_\psi(A)=\varphi^{-1}(A)=\Phi(A)$ for every $A$.

(2) We have $\theta_{*}\mu(B)=\mu(\theta^{-1}(B))$ for every measurable $B\subseteq Y$. Since $B=\theta(\theta^{-1}(B))$, and since every
$A\in\mathrm{MALG}_\mu$ is of the form $\theta^{-1}(B)$, the equation $\theta_{*}\mu=\nu$ holds if and only if $\mu(A)=\nu(\theta(A))$ for
every $A$.

(3) If $\theta$ is an isomorphism, then $\Phi_\theta$ is isometric by {prf:ref}`prop-properties-of-the-measure-algebra`(5), and it is
surjective with $\Phi_\theta(\emptyset)=\emptyset$. Conversely let $\Phi$ be isometric and surjective with $\Phi(\emptyset)=\emptyset$. Then
$\nu(\Phi(A))=d_\nu(\Phi(A),\emptyset)=d_\mu(A,\emptyset)=\mu(A)$. As $d_\mu(A,B)=\mu(A)+\mu(B)-2\mu(A\cap B)$, and similarly for $\nu$, it
follows that

$$
\nu(\Phi(A)\cap\Phi(B))=\mu(A\cap B)
$$

for all $A$ and $B$. We have $A\subseteq B$ if and only if $\mu(A\cap B)=\mu(A)$, and the same holds for $\nu$. So $\Phi$ is an isomorphism
of ordered sets, and hence it respects the union $A\cup B$, which is the least upper bound of $A$ and $B$. The sets $C=\Phi(A)$ and
$C'=\Phi(X\setminus A)$ satisfy $\nu(C\cap C')=0$ and $\nu(C)+\nu(C')=1$. So $C'$ is contained in $Y\setminus C$ almost everywhere and has
the same measure, that is, $C'=Y\setminus C$. Hence $\Phi$ is a Boolean isomorphism that preserves the measure, and (1) and (2) apply.
:::

(sec-aut-weak-topology)=
## The weak topology

:::{prf:proposition} The weak topology and unitary operators
:label: prop-weak-topology-on-automorphisms

Let $(X,\mu)$ be a standard probability space. For $\theta\in\operatorname{Aut}(X,\mu)$ let $U_\theta f=f\circ\theta^{-1}$ for $f\in
L^p(\mu)$, where $1\leq p<\infty$.

1. The operators $U_\theta$ are isometric on $L^p(\mu)$, and they are unitary on $L^2(\mu)$. We have $U_{\theta\eta}=U_\theta U_\eta$ and
   $U_\theta1_A=1_{\theta(A)}$ for all $\theta,\eta\in\operatorname{Aut}(X,\mu)$ and all measurable sets $A$. If $U_\theta=U_\eta$ on
   $L^2(\mu)$, then $\theta=\eta$.
1. The weak topology of $\operatorname{Aut}(X,\mu)$ is the topology that it receives through $\theta\mapsto U_\theta$ from the strong
   operator topology on $B(L^2(\mu))$. It is also the topology that it receives from the weak operator topology.
1. The map $\operatorname{Aut}(X,\mu)\times L^p(\mu)\to L^p(\mu)$, $(\theta,f)\mapsto f\circ\theta^{-1}$, is continuous for $1\leq
   p<\infty$.
:::

:::{prf:proof}
(1) As $\theta^{-1}$ preserves $\mu$, we have $\int|f\circ\theta^{-1}|^p\,d\mu=\int|f|^p\,d\mu$ by
{prf:ref}`prop-integrals-for-derived-measures`. The equation $U_{\theta\eta}=U_\theta U_\eta$ holds since
$(\theta\eta)^{-1}=\eta^{-1}\theta^{-1}$. So $U_\theta$ has the inverse $U_{\theta^{-1}}$, and it is unitary on $L^2(\mu)$. The function
$1_A\circ\theta^{-1}$ is the indicator function of the preimage of $A$ under $\theta^{-1}$, that is, of $\theta(A)$. If $U_\theta=U_\eta$,
then $\theta(A)=\eta(A)$ for every $A$, and $\theta=\eta$ by {prf:ref}`thm-automorphisms-and-the-measure-algebra`(1).

(2) For $\theta,\eta\in\operatorname{Aut}(X,\mu)$ and $1\leq p<\infty$ we have

$$
\|U_\theta1_A-U_\eta1_A\|_p^p=\int|1_{\theta(A)}-1_{\eta(A)}|\,d\mu=\mu\big(\theta(A)\mathbin{\triangle}\eta(A)\big).
$$ (eq-aut-norm-of-indicators)

Let $(\theta_i)$ be a net in $\operatorname{Aut}(X,\mu)$. If $U_{\theta_i}f\to U_\theta f$ for every $f\in L^2(\mu)$, then
{eq}`eq-aut-norm-of-indicators` shows that $\theta_i(A)\to\theta(A)$ for every $A$, that is, $\theta_i\to\theta$ for the weak topology.
Conversely let $\theta_i\to\theta$ for the weak topology, and let $1\leq p<\infty$. The set of the $f\in L^p(\mu)$ with $U_{\theta_i}f\to
U_\theta f$ is a linear subspace, it is closed since the operators are isometric, and by {eq}`eq-aut-norm-of-indicators` it contains the
functions $1_A$. So it is $L^p(\mu)$ by {prf:ref}`thm-density-simple-functions`(1). This proves the first statement for $p=2$. If
$U_{\theta_i}\to U_\theta$ for the weak operator topology, then for $f\in L^2(\mu)$

$$
\|U_{\theta_i}f-U_\theta f\|_2^2=2\|f\|_2^2-2\operatorname{Re}\langle U_{\theta_i}f,U_\theta f\rangle\to
2\|f\|_2^2-2\|U_\theta f\|_2^2=0 .
$$

So $U_{\theta_i}\to U_\theta$ for the strong operator topology as well, and the converse is clear.

(3) If $\theta_i\to\theta$ and $f_i\to f$ in $L^p(\mu)$, then $\|U_{\theta_i}f_i-U_\theta f\|_p\leq\|f_i-f\|_p+\|U_{\theta_i}f-U_\theta
f\|_p\to0$ by the proof of (2).
:::

For a group that acts on $X$ by measurable maps that preserve $\mu$, the operators $U_\theta$ of the maps $x\mapsto gx$ form the Koopman
representation ({prf:ref}`def-koopman-representation`).

:::{prf:proposition} Convergence of automorphisms
:label: prop-convergence-of-automorphisms

Let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces, let $\mathcal{G}$ be a family of measurable sets that generates
$\mathrm{MALG}_\mu$, and let $\mathcal{H}$ be a family of measurable sets that generates $\mathrm{MALG}_\nu$. Let
$\theta\in\operatorname{Iso}(X,Y)$, and let $(\theta_i)$ be a net in $\operatorname{Iso}(X,Y)$. The following are equivalent:

- (a) $\theta_i\to\theta$ for the weak topology;
- (b) $\theta_i(A)\to\theta(A)$ in $\mathrm{MALG}_\nu$ for every $A\in\mathcal{G}$;
- (c) $\theta_i^{-1}(B)\to\theta^{-1}(B)$ in $\mathrm{MALG}_\mu$ for every $B\in\mathcal{H}$;
- (d) $\nu(\theta_i(A)\cap B)\to\nu(\theta(A)\cap B)$ for all measurable sets $A\subseteq X$ and $B\subseteq Y$.

In (d) it is enough to take the sets $A$ and $B$ in two families whose classes are dense in $\mathrm{MALG}_\mu$ and in $\mathrm{MALG}_\nu$.
If $Y$ is a separable metrizable space with its Borel sets, and $\rho$ is a metric that defines its topology, then these conditions are also
equivalent to the following one:

- (e) $\mu(\{x\in X:\rho(\theta_i(x),\theta(x))\geq\varepsilon\})\to0$ for every $\varepsilon>0$.
:::

:::{prf:proof}
(a) implies (b) by definition. Let (b) hold, and let $\mathcal{K}$ be the set of the $A\in\mathrm{MALG}_\mu$ with $\theta_i(A)\to\theta(A)$.
By the continuity of the operations it contains the complements and the finite unions of its members. As the maps $A\mapsto\theta_i(A)$ and
$A\mapsto\theta(A)$ are isometric, we have

$$
d_\nu(\theta_i(A),\theta(A))\leq2d_\mu(A,A')+d_\nu(\theta_i(A'),\theta(A'))
$$

for all $A$ and $A'$, and so $\mathcal{K}$ is closed. By {prf:ref}`prop-properties-of-the-measure-algebra`(3) it is $\mathrm{MALG}_\mu$,
which is (a).

Let $B\in\mathrm{MALG}_\nu$ and $A=\theta^{-1}(B)$. As $\theta_i^{-1}$ preserves the measure, and $B=\theta(A)$, we have

$$
\mu\big(\theta_i^{-1}(B)\mathbin{\triangle}\theta^{-1}(B)\big)=\nu\big(B\mathbin{\triangle}\theta_i(A)\big)
=\nu\big(\theta(A)\mathbin{\triangle}\theta_i(A)\big).
$$ (eq-aut-convergence-of-inverses)

So (a) implies that $\theta_i^{-1}(B)\to\theta^{-1}(B)$ for every $B\in\mathrm{MALG}_\nu$, and in particular (c). If (c) holds, then we
apply what has been proved to the net $(\theta_i^{-1})$ in $\operatorname{Iso}(Y,X)$. We see that $\theta_i^{-1}\to\theta^{-1}$, and then
that $\theta_i(A)\to\theta(A)$ for every $A\in\mathrm{MALG}_\mu$.

(a) implies (d) by the continuity of the operations. Suppose that (d) holds for $A$ in a family $\mathcal{D}$ and for $B$ in a family
$\mathcal{E}$ whose classes are dense. The number $\nu(\theta_i(A)\cap B)$ changes by at most $d_\mu(A,A')+d_\nu(B,B')$ if $A$ and $B$ are
replaced by $A'$ and $B'$, by {prf:ref}`thm-metric-of-measurable-sets`(2), and so does $\nu(\theta(A)\cap B)$. So (d) holds for all
measurable sets $A$ and $B$. For $B=\theta(A)$ it gives

$$
\nu\big(\theta_i(A)\mathbin{\triangle}\theta(A)\big)=2\mu(A)-2\nu\big(\theta_i(A)\cap\theta(A)\big)\to2\mu(A)-2\nu(\theta(A))=0 .
$$

Let $Y$ and $\rho$ be as in the last statement. Suppose that (c) holds with the family of all Borel sets, and let $\varepsilon>0$ and
$\delta>0$. As $Y$ is separable, it is the union of a sequence $B_1,B_2,\dots$ of pairwise disjoint Borel sets of diameter less than
$\varepsilon$. Choose $N$ such that the union $R$ of the sets $B_k$ with $k>N$ satisfies $\nu(R)<\delta$. If
$\rho(\theta_i(x),\theta(x))\geq\varepsilon$, then either $\theta(x)\in R$, or $\theta(x)\in B_k$ and $\theta_i(x)\notin B_k$ for some
$k\leq N$. So the measure in (e) is at most

$$
\delta+\sum_{k=1}^{N}\mu\big(\theta^{-1}(B_k)\setminus\theta_i^{-1}(B_k)\big),
$$

and the sum tends to $0$. Hence (e) holds. Conversely let (e) hold. We prove (c) for the family of the Borel sets $B$ with $\nu(\partial
B)=0$. It generates $\mathrm{MALG}_\nu$: every point $y\in Y$ has arbitrarily small balls whose boundary is a null set, because the
boundaries of the balls $\{\rho(y,\cdot)<r\}$ with $r>0$ are pairwise disjoint, so at most countably many of them have positive measure. So
every open set is a union of such balls, and countably many of them are enough, since $Y$ is separable. For such a set $B$ and for
$\delta>0$ let

$$
B_\delta=\{y\in B:\rho(y,z)<\delta\text{ for some }z\in Y\setminus B\}.
$$

This is a Borel set, since it is the intersection of $B$ and an open set. As $\delta$ decreases to $0$, the sets $B_\delta$ decrease to a
set of points of $B$ that are not in the interior of $B$, and so $\nu(B_\delta)\to0$. If $x\in\theta^{-1}(B)\setminus\theta_i^{-1}(B)$, then
either $\rho(\theta_i(x),\theta(x))\geq\delta$, or $\theta(x)\in B_\delta$. The set $B'=Y\setminus B$ has the same boundary, and
$x\in\theta_i^{-1}(B)\setminus\theta^{-1}(B)$ implies in the same way that $\rho(\theta_i(x),\theta(x))\geq\delta$ or $\theta(x)\in
B'_\delta$. Hence

$$
\mu\big(\theta_i^{-1}(B)\mathbin{\triangle}\theta^{-1}(B)\big)\leq\mu(\{\rho(\theta_i,\theta)\geq\delta\})+\nu(B_\delta)+\nu(B'_\delta).
$$

The first summand tends to $0$ for every $\delta$, and the other two are arbitrarily small for small $\delta$.
:::

The proof shows that (c) needs to be tested only on the Borel sets whose boundary is a null set, if $Y$ is a separable metrizable space, for
these sets generate $\mathrm{MALG}_\nu$. In terms of {prf:ref}`def-convergence-in-measure`, condition (e) says for sequences that
$\theta_n\to\theta$ in measure.

:::{prf:proposition} A criterion for the existence of a limit
:label: prop-cauchy-criterion-for-automorphisms

Let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces, let $\mathcal{G}$ and $\mathcal{H}$ be families of measurable sets that generate
$\mathrm{MALG}_\mu$ and $\mathrm{MALG}_\nu$, and let $(\theta_n)$ be a sequence in $\operatorname{Iso}(X,Y)$. If $(\theta_n(A))$ is a Cauchy
sequence in $\mathrm{MALG}_\nu$ for every $A\in\mathcal{G}$, and $(\theta_n^{-1}(B))$ is a Cauchy sequence in $\mathrm{MALG}_\mu$ for every
$B\in\mathcal{H}$, then $(\theta_n)$ converges in $\operatorname{Iso}(X,Y)$.
:::

:::{prf:proof}
Let $\mathcal{K}$ be the set of the $A\in\mathrm{MALG}_\mu$ for which $(\theta_n(A))$ is a Cauchy sequence. By
{prf:ref}`thm-metric-of-measurable-sets`(2) it contains the complements and the finite unions of its members, and it is closed since
$d_\nu(\theta_n(A),\theta_m(A))\leq2d_\mu(A,A')+d_\nu(\theta_n(A'),\theta_m(A'))$. By {prf:ref}`prop-properties-of-the-measure-algebra`(3)
it is $\mathrm{MALG}_\mu$. As $\mathrm{MALG}_\nu$ is complete, the limit $\Phi(A)=\lim_n\theta_n(A)$ exists for every $A$, and by the
continuity of the operations and of the measure $\Phi\colon\mathrm{MALG}_\mu\to\mathrm{MALG}_\nu$ is a Boolean homomorphism that preserves
the measure. In the same way $\Psi(B)=\lim_n\theta_n^{-1}(B)$ defines such a homomorphism $\Psi\colon\mathrm{MALG}_\nu\to\mathrm{MALG}_\mu$.
For $B\in\mathrm{MALG}_\nu$ we have

$$
d_\nu\big(\theta_n(\Psi(B)),B\big)=d_\mu\big(\Psi(B),\theta_n^{-1}(B)\big)\to0,
$$

and so $\Phi(\Psi(B))=B$. In the same way $\Psi(\Phi(A))=A$ for every $A\in\mathrm{MALG}_\mu$. So $\Phi$ is a Boolean isomorphism that
preserves the measure, and by {prf:ref}`thm-automorphisms-and-the-measure-algebra` there is $\theta\in\operatorname{Iso}(X,Y)$ with
$\Phi(A)=\theta(A)$ for every $A$. Hence $\theta_n(A)\to\theta(A)$ for every $A$, that is, $\theta_n\to\theta$.
:::

Neither of the two conditions can be omitted, see {prf:ref}`ex-automorphism-groups-of-probability-spaces`(3).

:::{prf:theorem} The automorphism group is a Polish group
:label: thm-automorphism-group-is-polish

Let $(X,\mu)$, $(Y,\nu)$, and $(Z,\sigma)$ be standard probability spaces, and let $(A_k)_{k\geq1}$ and $(B_k)_{k\geq1}$ be sequences of
measurable sets that generate $\mathrm{MALG}_\mu$ and $\mathrm{MALG}_\nu$.

1. The space $\operatorname{Iso}(X,Y)$ is Polish for the weak topology, and

   $$
     D(\theta,\eta)=\sum_{k=1}^{\infty}2^{-k}\Big(\nu\big(\theta(A_k)\mathbin{\triangle}\eta(A_k)\big)
     +\mu\big(\theta^{-1}(B_k)\mathbin{\triangle}\eta^{-1}(B_k)\big)\Big)
   $$

   is a complete metric that defines its topology.
1. The composition, as a map $\operatorname{Iso}(Y,Z)\times\operatorname{Iso}(X,Y)\to\operatorname{Iso}(X,Z)$ with
   $(\eta,\theta)\mapsto\eta\theta$, and the inversion, as a map $\operatorname{Iso}(X,Y)\to\operatorname{Iso}(Y,X)$ with
   $\theta\mapsto\theta^{-1}$, are continuous. In particular $\operatorname{Aut}(X,\mu)$ is a Polish group.
1. The formula $\delta(\theta,\eta)=\sum_{k=1}^{\infty}2^{-k}\mu(\theta(A_k)\mathbin{\triangle}\eta(A_k))$ defines a metric on
   $\operatorname{Aut}(X,\mu)$ that defines the weak topology and is invariant under left translations.
:::

:::{prf:proof}
(1) Let $\delta(\theta,\eta)=\sum_k2^{-k}\nu(\theta(A_k)\mathbin{\triangle}\eta(A_k))$ for $\theta,\eta\in\operatorname{Iso}(X,Y)$. It is
symmetric and satisfies the triangle inequality. If $\delta(\theta,\eta)=0$, then the set of the $A\in\mathrm{MALG}_\mu$ with
$\theta(A)=\eta(A)$ is closed, it contains the finite unions and the complements of its members, and it contains the sets $A_k$. So it is
$\mathrm{MALG}_\mu$ by {prf:ref}`prop-properties-of-the-measure-algebra`(3), and $\theta=\eta$ by
{prf:ref}`thm-automorphisms-and-the-measure-algebra`(1). Hence $\delta$ and $D$ are metrics. The summands with the index $k$ are at most
$2^{-k}$ and $2^{1-k}$. So for a net $(\theta_i)$ we have $\delta(\theta_i,\theta)\to0$ if and only if $\theta_i(A_k)\to\theta(A_k)$ for
every $k$, and by {prf:ref}`prop-convergence-of-automorphisms` this means that $\theta_i\to\theta$ for the weak topology. The same
proposition shows that then $\theta_i^{-1}(B_k)\to\theta^{-1}(B_k)$ for every $k$, and so also $D(\theta_i,\theta)\to0$. Therefore $\delta$
and $D$ define the weak topology. A Cauchy sequence for $D$ satisfies the assumptions of {prf:ref}`prop-cauchy-criterion-for-automorphisms`,
and so it converges. Finally, $\theta\mapsto(\theta(A_k))_k$ is by the same argument a homeomorphism from $\operatorname{Iso}(X,Y)$ onto a
subspace of the product $\mathrm{MALG}_\nu^{\mathbb{N}}$, which is separable and metrizable by
{prf:ref}`prop-properties-of-the-measure-algebra`(1) and {prf:ref}`prop-polish-operations`(3). Subspaces of separable metrizable spaces are
separable ({prf:ref}`thm-separable-metric-spaces`).

(2) Let $\theta_i\to\theta$ in $\operatorname{Iso}(X,Y)$ and $\eta_i\to\eta$ in $\operatorname{Iso}(Y,Z)$, and let $A\in\mathrm{MALG}_\mu$.
As the maps $B\mapsto\eta_i(B)$ are isometric, we have

$$
d_\sigma\big(\eta_i\theta_i(A),\eta\theta(A)\big)\leq d_\nu\big(\theta_i(A),\theta(A)\big)+d_\sigma\big(\eta_i(\theta(A)),\eta(\theta(A))\big)
\to0 .
$$

So the composition is continuous. The continuity of $\theta\mapsto\theta^{-1}$ is the implication from (a) to (c) in
{prf:ref}`prop-convergence-of-automorphisms`. With (1) it follows that $\operatorname{Aut}(X,\mu)$ is a Polish group.

(3) The metric $\delta$ defines the weak topology by the proof of (1). It is invariant under left translations, because
$\mu(\zeta\theta(A)\mathbin{\triangle}\zeta\eta(A))=\mu(\theta(A)\mathbin{\triangle}\eta(A))$ for $\zeta\in\operatorname{Aut}(X,\mu)$.
:::

:::{prf:proposition} Homeomorphisms as automorphisms
:label: prop-homeomorphisms-as-automorphisms

Let $\mu$ be a Borel probability measure on a Polish space $X$.

1. Let $P$ be a topological space, and let $P\times X\to X$, $(a,x)\mapsto ax$, be a continuous map such that, for every $a\in P$, the map
   $x\mapsto ax$ represents an element $\theta_a$ of $\operatorname{Aut}(X,\mu)$. Then the map $P\to\operatorname{Aut}(X,\mu)$,
   $a\mapsto\theta_a$, is continuous for the weak topology.
1. Let $X$ be compact, and let $H(X)$ be the group of the homeomorphisms of $X$ with the topology of uniform convergence. The homeomorphisms
   that preserve $\mu$ form a closed subgroup $H(X,\mu)$ of $H(X)$, and the map that assigns to $h\in H(X,\mu)$ its class is a continuous
   homomorphism $H(X,\mu)\to\operatorname{Aut}(X,\mu)$. It is injective if $\mu$ is strictly positive.
:::

:::{prf:proof}
(1) The measure $\mu$ is finite, and it is inner regular by {prf:ref}`thm-tightness-polish`(1). For a Borel set $A\subseteq X$ the function
$x\mapsto1_A(ax)$ is the indicator function of $\theta_a^{-1}(A)$. By {prf:ref}`thm-koopman-operators-of-continuous-actions` with $p=1$ it
depends continuously on $a$ as an element of $L^1(\mu)$, and so $a\mapsto\theta_a^{-1}(A)$ is a continuous map to $\mathrm{MALG}_\mu$. By
{prf:ref}`prop-convergence-of-automorphisms` this means that $a\mapsto\theta_a$ is continuous.

(2) If $h_n\to h$ in $H(X)$ and all $h_n$ preserve $\mu$, then for every continuous function $f\colon X\to\mathbb{R}$ the functions $f\circ
h_n$ converge uniformly to $f\circ h$, and hence $\int f\circ h\,d\mu=\int f\,d\mu$. So $h_{*}\mu=\mu$ by
{prf:ref}`thm-measures-determined-by-continuous-functions`(1). Therefore $H(X,\mu)$ is closed. The map $H(X)\times X\to X$, $(h,x)\mapsto
h(x)$, is continuous, and so (1) applies to $P=H(X,\mu)$. If $h$ and $h'$ are equal almost everywhere, then $\{x:h(x)\neq h'(x)\}$ is an
open null set, and it is empty if $\mu$ is strictly positive.
:::

For example, let $h_n$ and $h$ be diffeomorphisms of a compact manifold that preserve a volume. If $h_n\to h$ uniformly, then $h_n\to h$ in
the automorphism group for the normalised volume. The converse fails in general. On the torus $\mathbb{T}^2$ with its normalised area let
$h_n(u,v)=(u,v+g_n(u))$, where $g_n\colon\mathbb{T}\to\mathbb{R}$ is smooth, is $0$ outside an arc of length $1/n$, and takes the value
$\frac12$ at some point. The maps $h_n$ are diffeomorphisms that preserve the area, and $h_n$ is the identity outside a set of area $1/n$.
So the maps $h_n$ converge to the identity in the weak topology, but not uniformly. By {prf:ref}`prop-convergence-of-automorphisms` the
convergence in the weak topology is convergence in measure.

:::{prf:example} Finite spaces, rotations, shifts, and powers
:label: ex-automorphism-groups-of-probability-spaces

1. Let $X$ be a finite set, and let every point of $X$ have positive measure. Then $\operatorname{Aut}(X,\mu)$ is the finite group of the
   permutations of $X$ that map every point to a point of the same measure, with the discrete topology.
1. Let $\lambda$ be the Haar measure of the circle group $\mathbb{T}$ with $\lambda(\mathbb{T})=1$, and let $R_a(u)=u+a$ for
   $a,u\in\mathbb{T}$. The map $a\mapsto R_a$ is an isomorphism of topological groups from $\mathbb{T}$ onto a compact subgroup of
   $\operatorname{Aut}(\mathbb{T},\lambda)$.
1. Let $\mu$ be the product measure on $X=\{0,1\}^{\mathbb{N}}$ for which the coordinates are uniformly distributed, and let
   $\sigma(x)(k)=x(k+1)$. For $n\geq1$ let $\sigma_n\in\operatorname{Aut}(X,\mu)$ be the cyclic permutation of the first $n$ coordinates
   with

   $$
     \sigma_n(x)(k)=
     \begin{cases}
     x(k+1)&\text{if }k<n-1,\\
     x(0)&\text{if }k=n-1,\\
     x(k)&\text{if }k\geq n.
     \end{cases}
   $$

   Then $\sigma_n^{-1}(A)\to\sigma^{-1}(A)$ in $\mathrm{MALG}_\mu$ for every measurable set $A$, but no subsequence of $(\sigma_n)$
   converges in $\operatorname{Aut}(X,\mu)$. The metric $\delta$ of {prf:ref}`thm-automorphism-group-is-polish`(3) is not complete for this
   space, and so $\operatorname{Aut}(X,\mu)$ is not a CLI group ({prf:ref}`def-cli`).
1. Let $T\in\operatorname{Aut}(X,\mu)$ be mixing ({prf:ref}`def-mixing-action`(2)), and suppose that there is a measurable set $A$ with
   $0<\mu(A)<1$. Then $\{T^n:n\in\mathbb{Z}\}$ is an infinite, closed, and discrete subgroup of $\operatorname{Aut}(X,\mu)$.
:::

:::{prf:proof}
(1) No nonempty subset of $X$ is a null set, and so $\mathrm{MALG}_\mu$ is the set of the subsets of $X$, and the elements of
$\operatorname{Aut}(X,\mu)$ are permutations of $X$ that preserve $\mu$. A finite Hausdorff space is discrete.

(2) The rotations preserve $\lambda$ ({prf:ref}`ex-measure-preserving-maps`(1)). The map is continuous by
{prf:ref}`prop-homeomorphisms-as-automorphisms`(1), and it is an injective homomorphism. As $\mathbb{T}$ is compact and
$\operatorname{Aut}(\mathbb{T},\lambda)$ is a Hausdorff space, it is a homeomorphism onto its image, which is compact.

(3) The maps $\sigma_n$ and $\sigma$ preserve $\mu$ by {prf:ref}`prop-reindexing-and-product-measures`, and $\sigma_n$ is a homeomorphism.
If the set $C$ depends only on the coordinates $0,\dots,m-1$, then $\sigma_n^{-1}(C)=\sigma^{-1}(C)$ for all $n>m$, since then
$\sigma_n(x)(k)=\sigma(x)(k)$ for $k<m$. These sets $C$ generate the Borel sets. The set of the $A\in\mathrm{MALG}_\mu$ with
$\sigma_n^{-1}(A)\to\sigma^{-1}(A)$ is closed, because all these maps are isometric, and it contains the finite unions and the complements
of its members. So it is $\mathrm{MALG}_\mu$ by {prf:ref}`prop-properties-of-the-measure-algebra`(3).

Suppose that a subsequence of $(\sigma_n)$ converges to $\theta\in\operatorname{Aut}(X,\mu)$. By
{prf:ref}`prop-convergence-of-automorphisms` we have $\theta^{-1}(A)=\sigma^{-1}(A)$ in $\mathrm{MALG}_\mu$ for every $A$. So every class in
$\mathrm{MALG}_\mu$ is of the form $\sigma^{-1}(A)$. But let $C=\{x:x(0)=1\}$. The set $\sigma^{-1}(A)$ depends only on the coordinates
$x(k)$ with $k\geq1$, and so $\mu(C\cap\sigma^{-1}(A))=\frac12\mu(A)$. Hence
$\mu(C\mathbin{\triangle}\sigma^{-1}(A))=\frac12+\mu(A)-\mu(A)=\frac12$ for every $A$. This is a contradiction.

The sequence of the automorphisms $\tau_n=\sigma_n^{-1}$ is a Cauchy sequence for $\delta$, because the sequences
$\tau_n(A_k)=\sigma_n^{-1}(A_k)$ converge for all $k$. It has no limit, for otherwise $\sigma_n=\tau_n^{-1}$ would converge as well. So
$\delta$ is not complete, and the group is not CLI by {prf:ref}`prop-cli-every-metric`.

(4) Let $(n_j)$ be a sequence of integers with $|n_j|\to\infty$, and suppose that $T^{n_j}$ converges to some $\theta$. After passing to a
subsequence we may assume that $m_j=|n_{j+1}-n_j|\to\infty$. Then $T^{n_{j+1}-n_j}=T^{n_{j+1}}(T^{n_j})^{-1}$ converges to
$\theta\theta^{-1}$, the identity, and so do the inverses of these elements. So $T^{m_j}$ converges to the identity, and hence $\mu(A\cap
T^{-m_j}(A))\to\mu(A)$. But this sequence tends to $\mu(A)^2\neq\mu(A)$, because $T$ is mixing. So there is no such sequence. In particular
$T^k$ is not the identity for $k\neq0$, for otherwise the sequence $T^{jk}$ with $j\to\infty$ would be constant. Hence the powers $T^n$ are
pairwise different, and a sequence of powers of $T$ that converges in $\operatorname{Aut}(X,\mu)$ has only finitely many different members,
so it is constant from some index on. As $\operatorname{Aut}(X,\mu)$ is metrizable, the set of the powers is closed and discrete.
:::

An example for (4) is the two-sided Bernoulli shift with the base $\{0,1\}$ ({prf:ref}`thm-bernoulli-shifts-are-mixing`). By
{prf:ref}`prop-conjugation-of-automorphisms`(1) and {prf:ref}`thm-atomless-measures-on-standard-borel-spaces` the automorphism groups of all
atomless standard probability spaces are isomorphic as topological groups, and so by (3) none of them is CLI.

(sec-aut-nonsingular)=
## Nonsingular automorphisms

:::{prf:definition} The topology of the group of nonsingular automorphisms
:label: def-nonsingular-automorphism-group

Let $(X,\mu)$ be a standard probability space. For $\theta\in\operatorname{Aut}^{*}(X,\mu)$ let

$$
r_\theta=\frac{d(\theta_{*}\mu)}{d\mu}\qquad\text{and}\qquad U_\theta f=r_\theta^{1/2}\cdot(f\circ\theta^{-1})\quad(f\in L^2(\mu)).
$$

The *weak topology* on $\operatorname{Aut}^{*}(X,\mu)$ is the coarsest topology for which the map $\operatorname{Aut}^{*}(X,\mu)\to
L^2(\mu)$, $\theta\mapsto U_\theta f$, is continuous for every $f\in L^2(\mu)$.
:::

The measure $\theta_{*}\mu$ depends only on the class of $\theta$ ({prf:ref}`prop-image-measures`(1)). That $U_\theta f$ is in $L^2(\mu)$ is
part of the next proposition. For $\theta\in\operatorname{Aut}(X,\mu)$ we have $r_\theta=1$, and $U_\theta$ is the operator of
{prf:ref}`prop-weak-topology-on-automorphisms`.

:::{prf:proposition} Unitary operators of nonsingular automorphisms
:label: prop-operators-of-nonsingular-automorphisms

Let $(X,\mu)$ be a standard probability space, and let $\theta,\eta\in\operatorname{Aut}^{*}(X,\mu)$.

1. We have $0<r_\theta<\infty$ almost everywhere, and $\int(g\circ\theta)\,d\mu=\int g\,r_\theta\,d\mu$ for every measurable function
   $g\colon X\to[0,\infty]$. In particular $\int r_\theta1_{\theta(A)}\,d\mu=\mu(A)$ for every measurable set $A$, and $\int
   r_\theta\,d\mu=1$. Moreover $r_{\theta\eta}=r_\theta\cdot(r_\eta\circ\theta^{-1})$ almost everywhere.
1. The operator $U_\theta$ is unitary on $L^2(\mu)$, and $U_{\theta\eta}=U_\theta U_\eta$. We have $U_\theta1_A=r_\theta^{1/2}1_{\theta(A)}$
   for every measurable set $A$. If $U_\theta=U_\eta$, then $\theta=\eta$.
:::

:::{prf:proof}
(1) The measures $\theta_{*}\mu$ and $\mu$ are finite and have the same null sets, so $r_\theta$ is finite almost everywhere
({prf:ref}`prop-rules-for-radon-nikodym-derivatives`(4)), and $\theta_{*}\mu(\{r_\theta=0\})=0$ implies $\mu(\{r_\theta=0\})=0$. By
{prf:ref}`prop-integrals-for-derived-measures` and {prf:ref}`prop-rules-for-radon-nikodym-derivatives`(6) we have
$\int(g\circ\theta)\,d\mu=\int g\,d(\theta_{*}\mu)=\int g\,r_\theta\,d\mu$. For $g=1_{\theta(A)}$ we have $g\circ\theta=1_A$ almost
everywhere. For a measurable set $B$ let $A=\theta^{-1}(B)$. Then

$$
\begin{aligned}
(\theta\eta)_{*}\mu(B)=\eta_{*}\mu(A)=\int1_A\,r_\eta\,d\mu&=\int\big(1_B\cdot(r_\eta\circ\theta^{-1})\big)\circ\theta\,d\mu\\
&=\int1_B\cdot(r_\eta\circ\theta^{-1})\cdot r_\theta\,d\mu,
\end{aligned}
$$

which is the last equation.

(2) By (1) we have $\int r_\theta|f\circ\theta^{-1}|^2\,d\mu=\int|f\circ\theta^{-1}\circ\theta|^2\,d\mu=\int|f|^2\,d\mu$, and so $U_\theta$
is an isometric linear operator on $L^2(\mu)$. The formula for $r_{\theta\eta}$ gives

$$
U_\theta U_\eta f=r_\theta^{1/2}\cdot\big(r_\eta^{1/2}\cdot(f\circ\eta^{-1})\big)\circ\theta^{-1}
=\big(r_\theta\cdot(r_\eta\circ\theta^{-1})\big)^{1/2}\cdot(f\circ(\theta\eta)^{-1})=U_{\theta\eta}f .
$$

So $U_\theta$ has the inverse $U_{\theta^{-1}}$, and it is unitary. As $1_A\circ\theta^{-1}=1_{\theta(A)}$, the formula for $U_\theta1_A$
holds. If $U_\theta=U_\eta$, then the functions $U_\theta1_A$ and $U_\eta1_A$ are positive on the same set up to a null set, that is,
$\theta(A)=\eta(A)$ for every $A$. Hence $\theta=\eta$ by {prf:ref}`thm-automorphisms-and-the-measure-algebra`(1).
:::

:::{prf:theorem} The group of nonsingular automorphisms is a Polish group
:label: thm-nonsingular-automorphism-group-is-polish

Let $(X,\mu)$ be a standard probability space.

1. The map $\theta\mapsto U_\theta$ is an isomorphism of topological groups from $\operatorname{Aut}^{*}(X,\mu)$ onto a closed subgroup of
   the unitary group of $L^2(\mu)$ with the strong operator topology. This subgroup consists of the unitary operators $V$ such that
   $Vf\geq0$ almost everywhere for every $f\in L^2(\mu)$ with $f\geq0$ almost everywhere. In particular $\operatorname{Aut}^{*}(X,\mu)$ is a
   Polish group.
1. Let $\mathcal{G}$ be a family that generates $\mathrm{MALG}_\mu$. A net $(\theta_i)$ in $\operatorname{Aut}^{*}(X,\mu)$ converges to
   $\theta\in\operatorname{Aut}^{*}(X,\mu)$ if and only if $r_{\theta_i}\to r_\theta$ in $L^1(\mu)$ and $\theta_i(A)\to\theta(A)$ in
   $\mathrm{MALG}_\mu$ for every $A\in\mathcal{G}$. The map $(\theta,A)\mapsto\theta(A)$ from
   $\operatorname{Aut}^{*}(X,\mu)\times\mathrm{MALG}_\mu$ to $\mathrm{MALG}_\mu$ is continuous, and so are the maps $\theta\mapsto r_\theta$
   from $\operatorname{Aut}^{*}(X,\mu)$ to $L^1(\mu)$ and $\theta\mapsto\theta^{-1}(A)$ from $\operatorname{Aut}^{*}(X,\mu)$ to
   $\mathrm{MALG}_\mu$, for every $A\in\mathrm{MALG}_\mu$.
1. The group $\operatorname{Aut}(X,\mu)$ is a closed subgroup of $\operatorname{Aut}^{*}(X,\mu)$, and its weak topology is the topology of
   this subspace. It corresponds in (1) to the operators $V$ with $V1=1$.
1. Let $\mu'$ be a probability measure on $X$ with the same null sets as $\mu$. Then
   $\operatorname{Aut}^{*}(X,\mu')=\operatorname{Aut}^{*}(X,\mu)$ as topological groups.
:::

:::{prf:proof}
(1) The space $L^2(\mu)$ is a Hilbert space that is not $\{0\}$, and it is separable by {prf:ref}`prop-countably-generated`(3) and
{prf:ref}`prop-separability-lebesgue-spaces`(1). So its unitary group with the strong operator topology is a Polish group: if the dimension
is infinite, this is {prf:ref}`ex-polish-groups`(4), and if it is a finite number $n$, this is the group $U(n)$ of
{prf:ref}`ex-polish-groups`(3). By {prf:ref}`prop-operators-of-nonsingular-automorphisms`(2) the map $\theta\mapsto U_\theta$ is an
injective homomorphism, and by the definition of the weak topology it is a homeomorphism onto its image. In particular
$\operatorname{Aut}^{*}(X,\mu)$ is a topological group. Let $\mathcal{P}$ be the set of the unitary operators $V$ on $L^2(\mu)$ with
$Vf\geq0$ for all $f\geq0$. An operator $V$ is in $\mathcal{P}$ if and only if $\langle Vf,g\rangle\geq0$ for all $f,g\in L^2(\mu)$ with
$f\geq0$ and $g\geq0$. So $\mathcal{P}$ is closed for the strong operator topology. It contains the operators $U_\theta$. We show that every
$V\in\mathcal{P}$ is of this form. Then the image is the closed subgroup $\mathcal{P}$, and $\operatorname{Aut}^{*}(X,\mu)$ is a Polish
group by {prf:ref}`prop-closed-subgroups`.

Let $V\in\mathcal{P}$. The operator $V$ takes real functions to real functions. If $f,g\in L^2(\mu)$ are nonnegative and orthogonal, then so
are $Vf$ and $Vg$, and so $Vf\cdot Vg=0$ almost everywhere. Let $h=V1\geq0$. The set $N=\{h=0\}$ is a null set: if $f$ is a measurable
function with $0\leq f\leq c$ for a number $c$, then $0\leq Vf\leq ch$, and so $Vf=0$ almost everywhere on $N$. The linear combinations of
such functions are dense in $L^2(\mu)$, and so $Vf=0$ almost everywhere on $N$ for every $f\in L^2(\mu)$. As $V$ is surjective, $\mu(N)=0$.

For a measurable set $A$ let $\Phi(A)$ be the class of $\{V1_A>0\}$. The functions $V1_A$ and $V1_{X\setminus A}$ are nonnegative with sum
$h$, and their product is $0$ almost everywhere. Hence

$$
V1_A=h\,1_{\Phi(A)}\qquad\text{and}\qquad\Phi(X\setminus A)=X\setminus\Phi(A).
$$

If $A\cap B=\emptyset$, then $h\,1_{\Phi(A\cup B)}=V1_A+V1_B=h\,(1_{\Phi(A)}+1_{\Phi(B)})$, and so $\Phi(A\cup B)=\Phi(A)\cup\Phi(B)$. It
follows that $\Phi(A)\subseteq\Phi(B)$ if $A\subseteq B$. For arbitrary $A$ and $B$ we obtain

$$
\Phi(A)\cup\Phi(B)\subseteq\Phi(A\cup B)=\Phi(A)\cup\Phi(B\setminus A)\subseteq\Phi(A)\cup\Phi(B).
$$

So $\Phi$ is a Boolean homomorphism $\mathrm{MALG}_\mu\to\mathrm{MALG}_\mu$. If $\Phi(A)=\emptyset$, then $V1_A=0$, hence $1_A=0$. So $\Phi$
is injective. To see that it is surjective, let $C$ be a measurable set, and let $g\in L^2(\mu)$ with $Vg=h\,1_C$. Write $g=g_1+ig_2$ with
real functions $g_1$ and $g_2$. Then $Vg_1$ and $Vg_2$ are real and $Vg_1+iVg_2=h\,1_C$ is real, so $Vg_2=0$ and $g_2=0$. The functions
$g^{+}=\max(g,0)$ and $g^{-}=\max(-g,0)$ are orthogonal, and so $Vg^{+}\cdot Vg^{-}=0$. As $Vg^{+}-Vg^{-}=h\,1_C\geq0$, this implies
$Vg^{-}=0$, and so $g^{-}=0$, that is, $g\geq0$. The function $1-g$ has the image $h-h\,1_C=h\,1_{X\setminus C}$, and in the same way
$1-g\geq0$. Finally $\langle g,1-g\rangle=\langle h\,1_C,h\,1_{X\setminus C}\rangle=0$. So $g(1-g)=0$ almost everywhere, that is, $g=1_A$
for a measurable set $A$, and $h\,1_{\Phi(A)}=V1_A=h\,1_C$ gives $\Phi(A)=C$.

By {prf:ref}`thm-automorphisms-and-the-measure-algebra`(1) there is $\theta\in\operatorname{Aut}^{*}(X,\mu)$ with $\Phi(A)=\theta(A)$ for
every $A$. For every $A$ we have

$$
\int h^2\,1_{\theta(A)}\,d\mu=\|V1_A\|_2^2=\mu(A)=\int r_\theta\,1_{\theta(A)}\,d\mu
$$

by {prf:ref}`prop-operators-of-nonsingular-automorphisms`(1). As every class in $\mathrm{MALG}_\mu$ is of the form $\theta(A)$, it follows
that $h^2=r_\theta$ almost everywhere. So $V1_A=r_\theta^{1/2}1_{\theta(A)}=U_\theta1_A$ for every $A$, and $V=U_\theta$ by
{prf:ref}`thm-density-simple-functions`(1).

(2) We first show the following: if $(\theta_i)$ is a net in $\operatorname{Aut}^{*}(X,\mu)$, if $(A_i)$ is a net in $\mathrm{MALG}_\mu$
with the same index set, and if $U_{\theta_i}1\to U_\theta1$ and $U_{\theta_i}1_{A_i}\to U_\theta1_A$ in $L^2(\mu)$, then $r_{\theta_i}\to
r_\theta$ in $L^1(\mu)$ and $\theta_i(A_i)\to\theta(A)$ in $\mathrm{MALG}_\mu$. If $u,v\in L^2(\mu)$ are nonnegative with $\|u\|_2\leq1$ and
$\|v\|_2\leq1$, then by the Cauchy–Schwarz inequality

$$
\int|u^2-v^2|\,d\mu=\int|u-v|\,(u+v)\,d\mu\leq2\|u-v\|_2 .
$$

For $u=U_{\theta_i}1$ and $v=U_\theta1$ this gives $r_{\theta_i}\to r_\theta$ in $L^1(\mu)$, and for $u=U_{\theta_i}1_{A_i}$ and
$v=U_\theta1_A$ it gives $r_{\theta_i}1_{\theta_i(A_i)}\to r_\theta1_{\theta(A)}$ in $L^1(\mu)$. Therefore

$$
\int r_\theta\,|1_{\theta_i(A_i)}-1_{\theta(A)}|\,d\mu\leq\int|r_\theta-r_{\theta_i}|\,d\mu
+\int|r_{\theta_i}1_{\theta_i(A_i)}-r_\theta1_{\theta(A)}|\,d\mu\to0 ,
$$

that is, $\theta_{*}\mu(\theta_i(A_i)\mathbin{\triangle}\theta(A))\to0$. As $\mu\ll\theta_{*}\mu$, {prf:ref}`prop-absolute-continuity`(4)
gives $\mu(\theta_i(A_i)\mathbin{\triangle}\theta(A))\to0$.

If $\theta_i\to\theta$ in $\operatorname{Aut}^{*}(X,\mu)$ and $A_i\to A$ in $\mathrm{MALG}_\mu$, then
$\|U_{\theta_i}1_{A_i}-U_\theta1_A\|_2\leq\|1_{A_i}-1_A\|_2+\|U_{\theta_i}1_A-U_\theta1_A\|_2\to0$, and the assumptions of the first step
hold. So the maps $(\theta,A)\mapsto\theta(A)$ and $\theta\mapsto r_\theta$ are continuous, and one direction of the first statement is
proved. The map $\theta\mapsto\theta^{-1}(A)$ is continuous, because $\theta\mapsto\theta^{-1}$ is continuous by (1).

Conversely, let $r_{\theta_i}\to r_\theta$ in $L^1(\mu)$ and $\theta_i(A)\to\theta(A)$ for every $A\in\mathcal{G}$. Let $\mathcal{K}$ be the
set of the $A\in\mathrm{MALG}_\mu$ with $\theta_i(A)\to\theta(A)$. It contains the complements and the finite unions of its members. We show
that it is closed. Let $A$ be in its closure, and let $\varepsilon>0$. As $r_\theta>0$ almost everywhere, there is $\delta>0$ with
$\mu(\{r_\theta<2\delta\})<\varepsilon$. As $\mu(\{|r_{\theta_i}-r_\theta|\geq\delta\})\leq\delta^{-1}\|r_{\theta_i}-r_\theta\|_1$, there is
an index $i_0$ with $\mu(\{r_{\theta_i}<\delta\})<2\varepsilon$ for all $i\geq i_0$. For these $i$ and for every measurable set $C$ we have

$$
\mu(\theta_i(C))\leq\mu(\{r_{\theta_i}<\delta\})+\delta^{-1}\int r_{\theta_i}1_{\theta_i(C)}\,d\mu\leq2\varepsilon+\delta^{-1}\mu(C).
$$

Moreover $\mu(\theta(C))\leq\varepsilon+\delta^{-1}\mu(C)$ by the same argument for $\theta$. Choose $A'\in\mathcal{K}$ with
$\mu(A\mathbin{\triangle}A')\leq\delta\varepsilon$, and let $C=A\mathbin{\triangle}A'$. Then for $i\geq i_0$

$$
\begin{aligned}
d_\mu(\theta_i(A),\theta(A))&\leq\mu(\theta_i(C))+d_\mu(\theta_i(A'),\theta(A'))+\mu(\theta(C))\\
&\leq5\varepsilon+d_\mu(\theta_i(A'),\theta(A')),
\end{aligned}
$$

and the last summand tends to $0$. As $\varepsilon$ was arbitrary, $A\in\mathcal{K}$. So $\mathcal{K}=\mathrm{MALG}_\mu$ by
{prf:ref}`prop-properties-of-the-measure-algebra`(3). For every $A$ we now have, since $(\sqrt a-\sqrt b)^2\leq|a-b|$ for $a,b\geq0$,

$$
\begin{aligned}
\|U_{\theta_i}1_A-U_\theta1_A\|_2&\leq\|r_{\theta_i}^{1/2}-r_\theta^{1/2}\|_2+\big\|r_\theta^{1/2}(1_{\theta_i(A)}-1_{\theta(A)})\big\|_2\\
&\leq\|r_{\theta_i}-r_\theta\|_1^{1/2}+\big(\theta_{*}\mu(\theta_i(A)\mathbin{\triangle}\theta(A))\big)^{1/2} .
\end{aligned}
$$

This tends to $0$ by {prf:ref}`prop-absolute-continuity`(4), because $\theta_{*}\mu\ll\mu$. The operators $U_{\theta_i}$ are isometric, and
the linear combinations of the functions $1_A$ are dense in $L^2(\mu)$. So $U_{\theta_i}f\to U_\theta f$ for every $f\in L^2(\mu)$, that is,
$\theta_i\to\theta$.

(3) A nonsingular automorphism $\theta$ is an automorphism if and only if $r_\theta=1$, that is, if and only if $U_\theta1=1$. So
$\operatorname{Aut}(X,\mu)$ is closed. On $\operatorname{Aut}(X,\mu)$ the operators $U_\theta$ are those of
{prf:ref}`prop-weak-topology-on-automorphisms`, and by its item (2) the topologies agree.

(4) The definition of nonsingular automorphisms and of equality almost everywhere depends only on the null sets. Let $k=\frac{d\mu'}{d\mu}$,
which is positive and finite almost everywhere. Then $W\colon L^2(\mu')\to L^2(\mu)$, $Wf=k^{1/2}f$, is unitary. Let
$\theta\in\operatorname{Aut}^{*}(X,\mu)$. For every measurable set $B$ we have

$$
\theta_{*}\mu'(B)=\int(1_B\circ\theta)\,k\,d\mu=\int1_B\cdot(k\circ\theta^{-1})\cdot r_\theta\,d\mu
=\int1_B\cdot(k\circ\theta^{-1})\cdot r_\theta\,k^{-1}\,d\mu'
$$

by {prf:ref}`prop-operators-of-nonsingular-automorphisms`(1). So the derivative of $\theta_{*}\mu'$ with respect to $\mu'$ is
$r_\theta'=(k\circ\theta^{-1})\,r_\theta\,k^{-1}$. If $U_\theta'$ is the operator on $L^2(\mu')$ that belongs to $\theta$, then for $f\in
L^2(\mu')$

$$
WU_\theta'f=k^{1/2}\big((k\circ\theta^{-1})\,r_\theta\,k^{-1}\big)^{1/2}\cdot(f\circ\theta^{-1})
=r_\theta^{1/2}\cdot\big((k^{1/2}f)\circ\theta^{-1}\big)=U_\theta Wf .
$$

So $U_{\theta_i}'f\to U_\theta'f$ for all $f\in L^2(\mu')$ if and only if $U_{\theta_i}g\to U_\theta g$ for all $g\in L^2(\mu)$, and the two
topologies agree.
:::

By {prf:ref}`thm-nonsingular-automorphism-group-is-polish`(4) the group $\operatorname{Aut}^{*}(X,\mu)$ and its topology belong to the space
$X$ with its null sets. The weak topology of $\operatorname{Aut}(X,\mu)$ is the topology of pointwise convergence on the measure algebra.
For nonsingular automorphisms one also needs the convergence of the derivatives.

:::{prf:example} Convergence of sets without convergence of derivatives
:label: ex-nonsingular-automorphisms-and-derivatives

Let $\lambda$ be Lebesgue measure on $X=[0,1)$. For $n\geq1$ let $\theta_n\colon X\to X$ be the map with

$$
\theta_n\Big(\frac kn+t\Big)=\begin{cases}\frac kn+\frac t2&\text{if }0\leq t<\frac1{2n},\\[2pt]
\frac kn+\frac1{4n}+\frac32\big(t-\frac1{2n}\big)&\text{if }\frac1{2n}\leq t<\frac1n,\end{cases}
\qquad k=0,\dots,n-1 .
$$

It is a nonsingular automorphism that maps every interval $[\frac kn,\frac{k+1}n)$ onto itself. We have $\theta_n(A)\to A$ in
$\mathrm{MALG}_\lambda$ for every measurable set $A$, but $(\theta_n)$ does not converge to the identity in
$\operatorname{Aut}^{*}(X,\lambda)$.
:::

:::{prf:proof}
The map $\theta_n$ is bijective, and it is affine with the slopes $\frac12$ and $\frac32$ on $2n$ intervals. So it and its inverse are Borel
maps, both are nonsingular, and $\lambda(\theta_n(C))\leq\frac32\lambda(C)$ for every measurable set $C$. If $A$ is an interval, then
$\theta_n(A)$ and $A$ differ only in those intervals $[\frac kn,\frac{k+1}n)$ that contain a boundary point of $A$, and so
$\lambda(\theta_n(A)\mathbin{\triangle}A)\leq\frac2n$. The set of the classes $A$ with $\theta_n(A)\to A$ contains the finite unions and the
complements of its members, and it is closed, since

$$
\lambda(\theta_n(A)\mathbin{\triangle}A)\leq\tfrac32\lambda(A\mathbin{\triangle}A')+\lambda(\theta_n(A')\mathbin{\triangle}A')
+\lambda(A'\mathbin{\triangle}A).
$$

So it contains all classes by {prf:ref}`prop-properties-of-the-measure-algebra`(3). The derivative $r_{\theta_n}$ is $2$ on the intervals
$[\frac kn,\frac kn+\frac1{4n})$ and $\frac23$ on the rest of $X$. The first set has measure $\frac14$, and so
$\|r_{\theta_n}-1\|_1=\frac14+\frac34\cdot\frac13=\frac12$ for every $n$. By {prf:ref}`thm-nonsingular-automorphism-group-is-polish`(2) the
sequence does not converge to the identity.
:::

(sec-aut-conjugation)=
## Conjugation and centralisers

:::{prf:proposition} Conjugation of automorphisms
:label: prop-conjugation-of-automorphisms

Let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces.

1. For every $S\in\operatorname{Iso}(X,Y)$ the map $\theta\mapsto S\theta S^{-1}$ is an isomorphism of topological groups from
   $\operatorname{Aut}(X,\mu)$ onto $\operatorname{Aut}(Y,\nu)$, and the maps $\operatorname{Aut}(X,\mu)\to\operatorname{Iso}(X,Y)$,
   $\theta\mapsto S\theta$, and $\operatorname{Aut}(Y,\nu)\to\operatorname{Iso}(X,Y)$, $\eta\mapsto\eta S$, are homeomorphisms.
1. Let $T$ and $R$ be measurable maps that represent $\theta\in\operatorname{Aut}(X,\mu)$ and $\eta\in\operatorname{Aut}(Y,\nu)$. Then $T$
   and $R$ are isomorphic modulo null sets if and only if $\eta=S\theta S^{-1}$ for some $S\in\operatorname{Iso}(X,Y)$.
1. With the action $S\cdot\theta=S\theta S^{-1}$ of $\operatorname{Aut}(X,\mu)$ on itself, $\operatorname{Aut}(X,\mu)$ is a Polish
   $\operatorname{Aut}(X,\mu)$-space, and its orbits are the classes of automorphisms that are isomorphic modulo null sets.
:::

:::{prf:proof}
(1) The maps in question have the inverses $\eta\mapsto S^{-1}\eta S$, $\zeta\mapsto S^{-1}\zeta$, and $\zeta\mapsto\zeta S^{-1}$. All these
maps are continuous by {prf:ref}`thm-automorphism-group-is-polish`(2), and the first one is a homomorphism.

(2) By {prf:ref}`thm-isomorphism-by-almost-inverse-maps` the maps $T$ and $R$ are isomorphic modulo null sets if and only if there are
measure-preserving maps $\varphi\colon X\to Y$ and $\psi\colon Y\to X$ which are almost everywhere inverse to each other and for which
$\varphi\circ T=R\circ\varphi$ almost everywhere. Such a map $\varphi$ is the same as an element $S$ of $\operatorname{Iso}(X,Y)$ with
$S\theta=\eta S$.

(3) The action is continuous by {prf:ref}`thm-automorphism-group-is-polish`(2), and the orbits are described by (2).
:::

:::{prf:proposition} Closed conditions on automorphisms
:label: prop-centralisers-are-closed

Let $(X,\mu)$ be a standard probability space, and let $G$ be one of the Polish groups $\operatorname{Aut}(X,\mu)$ and
$\operatorname{Aut}^{*}(X,\mu)$.

1. The set of the triples $(\alpha,\beta,\eta)\in G^3$ with $\eta\alpha=\beta\eta$ is closed. For arbitrary families $(\alpha_j)_{j\in J}$
   and $(\beta_j)_{j\in J}$ in $G$ the set $\{\eta\in G:\eta\alpha_j=\beta_j\eta\text{ for all }j\in J\}$ is closed. In particular the
   centraliser $\{\eta\in G:\eta\alpha=\alpha\eta\text{ for all }\alpha\in M\}$ of every subset $M$ of $G$ is a closed subgroup of $G$, and
   so it is a Polish group.
1. Let $\mathcal{K}$ be a closed subset of $\mathrm{MALG}_\mu$. The set $\{\eta\in G:\eta(A)\in\mathcal{K}\text{ for all }A\in\mathcal{K}\}$
   is closed, and

   $$
     \{\eta\in G:\eta(\mathcal{K})=\mathcal{K}\}\qquad\text{and}\qquad\{\eta\in G:\eta(A)=A\text{ for all }A\in\mathcal{K}\}
   $$

   are closed subgroups of $G$.
:::

:::{prf:proof}
The groups are Polish by {prf:ref}`thm-automorphism-group-is-polish`(2) and {prf:ref}`thm-nonsingular-automorphism-group-is-polish`(1). (1)
The maps $(\alpha,\beta,\eta)\mapsto\eta\alpha$ and $(\alpha,\beta,\eta)\mapsto\beta\eta$ are continuous, and $G$ is a Hausdorff space. So
the first set is closed, and the second one is an intersection of closed sets. The centraliser is a subgroup, and it is a Polish group by
{prf:ref}`prop-closed-subgroups`. (2) For every $A$ the map $\eta\mapsto\eta(A)$ is continuous on $G$, by the definition of the weak
topology of $\operatorname{Aut}(X,\mu)$ and by {prf:ref}`thm-nonsingular-automorphism-group-is-polish`(2). So the set
$\{\eta:\eta(A)\in\mathcal{K}\}$ is closed for every $A$, and the first and the third set are intersections of closed sets. The second set
consists of the $\eta$ for which both $\eta$ and $\eta^{-1}$ belong to the first set, and the inversion is continuous.
:::

For instance, let $\mathcal{K}$ be the set of the classes of the members of a $\sigma$-algebra $\mathcal{C}$ of measurable sets. It is
closed in $\mathrm{MALG}_\mu$, because it is the image of the complete space $\mathrm{MALG}_{\mu|_{\mathcal{C}}}$ under an isometric map. So
the automorphisms that map a given factor to itself form a closed subgroup, and so do those that act trivially on it.

(sec-aut-measurable-families)=
## Measurable families of automorphisms and products

An element of $\operatorname{Aut}(X,\mu)$ is a class of maps, and it has no value at a single point. Nevertheless representatives can be
chosen for all elements at once in such a way that the value is a Borel function of the automorphism and the point.

:::{prf:lemma} Borel choice of representatives
:label: lem-evaluation-has-a-borel-version

Let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces.

1. There is a Borel map $e\colon\operatorname{Aut}^{*}(X,\mu)\times X\to X$ such that, for every $\theta\in\operatorname{Aut}^{*}(X,\mu)$,
   the map $x\mapsto e(\theta,x)$ represents $\theta$. If $\operatorname{Iso}(X,Y)\neq\emptyset$, then there is also a Borel map
   $e\colon\operatorname{Iso}(X,Y)\times X\to Y$ such that $x\mapsto e(\theta,x)$ represents $\theta$ for every
   $\theta\in\operatorname{Iso}(X,Y)$.
1. Let $Z$ be a measurable space, and let $F\colon Z\times X\to X$ be a measurable map such that, for every $z\in Z$, the map $x\mapsto
   F(z,x)$ represents an element $F_z$ of $\operatorname{Aut}^{*}(X,\mu)$. Then the map $z\mapsto F_z$ from $Z$ to
   $\operatorname{Aut}^{*}(X,\mu)$ is measurable for the Borel sets of $\operatorname{Aut}^{*}(X,\mu)$. The corresponding statement holds
   for measurable maps $F\colon Z\times X\to Y$ and elements $F_z$ of $\operatorname{Iso}(X,Y)$.
:::

:::{prf:proof}
(1) We first construct a Borel set $E\subseteq\mathrm{MALG}_\mu\times X$ such that, for every $a\in\mathrm{MALG}_\mu$, the section
$E_a=\{x:(a,x)\in E\}$ belongs to the class $a$. Let $D_1,D_2,\dots$ be Borel subsets of $X$ whose classes are dense in $\mathrm{MALG}_\mu$
({prf:ref}`prop-properties-of-the-measure-algebra`(1)). For $a\in\mathrm{MALG}_\mu$ and $n\geq1$ let $k_n(a)$ be the least $k$ with
$d_\mu(a,D_k)<2^{-n}$. The sets $\{a:k_n(a)=k\}$ are Borel sets, as differences of open sets. Hence

$$
E=\bigcup_{m\geq1}\,\bigcap_{n\geq m}\,\bigcup_{k\geq1}\{a:k_n(a)=k\}\times D_k
$$

is a Borel set. The section $E_a$ is the set of the $x$ that belong to $D_{k_n(a)}$ for all but finitely many $n$. Let the Borel set $A$
represent $a$. As $\sum_n\mu(A\mathbin{\triangle}D_{k_n(a)})\leq\sum_n2^{-n}<\infty$, {prf:ref}`lem-finite-membership` shows that almost
every $x$ belongs to $A\mathbin{\triangle}D_{k_n(a)}$ for only finitely many $n$. For such an $x$ we have $x\in E_a$ if and only if $x\in
A$. So $E_a=A$ almost everywhere.

As in the proof of {prf:ref}`prop-point-realisation-of-measure-algebra-maps`, let $(B_n)_{n\in\mathbb{N}}$ be a sequence of Borel sets that
separates the points of $X$ and generates its Borel sets, and let $j\colon X\to\{0,1\}^{\mathbb{N}}$ be the map with $j(x)(n)=1$ if and only
if $x\in B_n$, which is a Borel isomorphism onto a Borel set $j(X)$. The maps $\theta\mapsto\theta^{-1}(B_n)$ from
$\operatorname{Aut}^{*}(X,\mu)$ to $\mathrm{MALG}_\mu$ are continuous by {prf:ref}`thm-nonsingular-automorphism-group-is-polish`(2). So the
map $f\colon\operatorname{Aut}^{*}(X,\mu)\times X\to\{0,1\}^{\mathbb{N}}$ with $f(\theta,x)(n)=1$ if and only if $(\theta^{-1}(B_n),x)\in E$
is a Borel map. Let $x_0\in X$, and put $e(\theta,x)=j^{-1}(f(\theta,x))$ if $f(\theta,x)\in j(X)$ and $e(\theta,x)=x_0$ otherwise. This is
a Borel map. Let the map $T$ represent $\theta$. For almost every $x$ and all $n$ we have $f(\theta,x)(n)=1$ if and only if $x\in
T^{-1}(B_n)$, that is, $f(\theta,x)=j(T(x))$, and so $e(\theta,x)=T(x)$.

For the second statement fix a Borel map $T_0$ that represents some $\theta_0\in\operatorname{Iso}(X,Y)$. The map
$\theta\mapsto\theta_0^{-1}\theta$ is a homeomorphism from $\operatorname{Iso}(X,Y)$ onto $\operatorname{Aut}(X,\mu)$ by
{prf:ref}`prop-conjugation-of-automorphisms`(1), and $\operatorname{Aut}(X,\mu)$ is a subspace of $\operatorname{Aut}^{*}(X,\mu)$ by
{prf:ref}`thm-nonsingular-automorphism-group-is-polish`(3). So $(\theta,x)\mapsto T_0(e(\theta_0^{-1}\theta,x))$ has the required
properties.

(2) The map $\kappa\colon\operatorname{Aut}^{*}(X,\mu)\to\mathrm{MALG}_\mu^{\mathbb{N}}$, $\kappa(\theta)=(\theta^{-1}(B_n))_n$, is
continuous. It is injective, because $\{x:T(x)\in B_n\}$ for all $n$ determines $T(x)$ for almost every $x$. By {prf:ref}`thm-lusin-souslin`
it is a Borel isomorphism onto a Borel set. So it is enough to show that, for every $n$, the map $z\mapsto F_z^{-1}(B_n)$ from $Z$ to
$\mathrm{MALG}_\mu$ is measurable. The space $\mathrm{MALG}_\mu$ is separable, and so every open set in it is the union of a sequence of
balls whose centres are among the sets $D_k$. Hence it is enough that the functions $z\mapsto d_\mu(F_z^{-1}(B_n),D_k)$ are measurable. The
set $W$ of the $(z,x)\in Z\times X$ for which exactly one of the statements $F(z,x)\in B_n$ and $x\in D_k$ is true is measurable, and

$$
d_\mu(F_z^{-1}(B_n),D_k)=\mu(\{x:(z,x)\in W\}) ,
$$

which is a measurable function of $z$ by {prf:ref}`lem-measures-of-sections`. In the second case let $T_0'$ be a Borel map that represents
$\theta_0^{-1}$. The map $(z,x)\mapsto T_0'(F(z,x))$ is measurable, and its sections represent the elements $\theta_0^{-1}F_z$ of
$\operatorname{Aut}(X,\mu)$. So $z\mapsto\theta_0^{-1}F_z$ is measurable by the first case, and by
{prf:ref}`prop-conjugation-of-automorphisms`(1) so is $z\mapsto F_z$.
:::

So a measurable map $\Phi$ from a measurable space $Z$ to $\operatorname{Aut}(X,\mu)$ is the same as a measurable family of automorphisms:
the map $(z,x)\mapsto e(\Phi(z),x)$ is measurable, and its sections represent the automorphisms $\Phi(z)$. We write $\Phi(z)x$ for
$e(\Phi(z),x)$. If $F\colon Z\times X\to X$ is another measurable map whose sections represent the automorphisms $\Phi(z)$, then for every
$z$ we have $F(z,x)=\Phi(z)x$ for almost every $x$. So for every probability measure $\varrho$ on $Z$ the two maps are equal almost
everywhere for $\varrho\otimes\mu$ ({prf:ref}`prop-null-sets-in-products`(1)). The same applies to maps with values in
$\operatorname{Iso}(X,Y)$.

:::{prf:proposition} Isomorphisms that carry a factor to a factor
:label: prop-conjugacy-over-a-factor

Let $(X,\mu)$, $(X',\mu')$, $(Y,\nu)$, and $(Y',\nu')$ be standard probability spaces. Let $p\colon X\times Y\to X$ and $p'\colon X'\times
Y'\to X'$ be the projections, let $\mathcal{C}\subseteq\mathrm{MALG}_{\mu\otimes\nu}$ be the set of the classes of the sets $A\times Y$ with
measurable $A\subseteq X$, and let $\mathcal{C}'\subseteq\mathrm{MALG}_{\mu'\otimes\nu'}$ be the set of the classes of the sets $A'\times
Y'$ with measurable $A'\subseteq X'$.

1. Let $R\in\operatorname{Iso}(X,X')$, and let $\Phi\colon X\to\operatorname{Iso}(Y,Y')$ be measurable. Then there is exactly one
   $S\in\operatorname{Iso}(X\times Y,X'\times Y')$ with

   $$
     S(x,y)=(R(x),\Phi(x)y)\qquad\text{for almost every }(x,y)\in X\times Y,
   $$ (eq-aut-skew-form)

   and $S(\mathcal{C})=\mathcal{C}'$.
1. Every $S\in\operatorname{Iso}(X\times Y,X'\times Y')$ with $S(\mathcal{C})=\mathcal{C}'$ is of the form {eq}`eq-aut-skew-form`, where
   $R\in\operatorname{Iso}(X,X')$ is determined by $S$, and where $\Phi$ is determined by $S$ up to equality almost everywhere.
1. Let a semigroup $\Gamma$ act by measurable maps on $X$, $X'$, $X\times Y$, and $X'\times Y'$ such that the actions preserve the
   probability measures and $p$ and $p'$ are factor maps of actions. If $S$ is as in (2), and if $S(\gamma w)=\gamma S(w)$ for every
   $\gamma\in\Gamma$ and almost every $w\in X\times Y$, then $R(\gamma x)=\gamma R(x)$ for every $\gamma\in\Gamma$ and almost every $x\in
   X$.
:::

:::{prf:proof}
(1) The formula {eq}`eq-aut-skew-form` defines a measurable map $S$. For measurable sets $A'\subseteq X'$ and $B'\subseteq Y'$ we have

$$
(\mu\otimes\nu)(S^{-1}(A'\times B'))=\int_{R^{-1}(A')}\nu\big(\Phi(x)^{-1}(B')\big)\,d\mu(x)=\mu'(A')\,\nu'(B').
$$

By {prf:ref}`prop-measure-preserving-on-generators` the map $S$ is measure-preserving. By {prf:ref}`thm-automorphism-group-is-polish`(2) the
map $x'\mapsto\Phi(R^{-1}(x'))^{-1}$ from $X'$ to $\operatorname{Iso}(Y',Y)$ is measurable, and so
$S'(x',y')=(R^{-1}(x'),\Phi(R^{-1}(x'))^{-1}y')$ defines a measurable map $S'\colon X'\times Y'\to X\times Y$, which is measure-preserving
by the same computation. For almost every $x$ we have $R^{-1}(R(x))=x$, and for each of these $x$ we have $\Phi(x)^{-1}(\Phi(x)y)=y$ for
almost every $y$. So $S'\circ S$ is the identity almost everywhere ({prf:ref}`prop-null-sets-in-products`(1)), and in the same way so is
$S\circ S'$. Hence $S\in\operatorname{Iso}(X\times Y,X'\times Y')$, and $S^{-1}(A'\times Y')=R^{-1}(A')\times Y$ shows that
$S^{-1}(\mathcal{C}')=\mathcal{C}$. The class of $S$ depends only on $R$ and $\Phi$ by the remarks after
{prf:ref}`lem-evaluation-has-a-borel-version`.

(2) The maps $p$ and $p'\circ S$ are measure-preserving maps from $X\times Y$ to $X$ and to $X'$. The sets $(p'\circ S)^{-1}(A')$ are the
sets $S^{-1}(A'\times Y')$, and up to null sets they are the sets $A\times Y=p^{-1}(A)$. So {prf:ref}`thm-comparison-of-factors`, applied to
the identity maps of the spaces, gives measure-preserving maps $R\colon X\to X'$ and $R'\colon X'\to X$ with

$$
R\circ p=p'\circ S\qquad\text{and}\qquad R'\circ p'\circ S=p
$$

almost everywhere. Then $R'\circ R\circ p=p$ and $R\circ R'\circ p'\circ S=p'\circ S$ almost everywhere, and by the uniqueness in
{prf:ref}`thm-comparison-of-factors`(2) both $R'\circ R$ and $R\circ R'$ are the identity almost everywhere. So
$R\in\operatorname{Iso}(X,X')$, and $R$ is determined by $S$. Let $s\colon X\times Y\to Y'$ be the second component of $S$. Then
$S(x,y)=(R(x),s(x,y))$ almost everywhere. In the same way $S^{-1}(x',y')=(R^{-1}(x'),t(x',y'))$ almost everywhere with a measurable map
$t\colon X'\times Y'\to Y$.

We write $s_x=s(x,\cdot)$ and $t_{x'}=t(x',\cdot)$. Let $B'\subseteq Y'$ be measurable. For every measurable set $A\subseteq X$, with
$A'=(R^{-1})^{-1}(A)$, the set $S^{-1}(A'\times B')$ is equal almost everywhere to $\{(x,y):x\in A,\ s(x,y)\in B'\}$, and so

$$
\int_A\nu(s_x^{-1}(B'))\,d\mu(x)=(\mu'\otimes\nu')(A'\times B')=\mu(A)\,\nu'(B').
$$

Hence $\nu(s_x^{-1}(B'))=\nu'(B')$ for almost every $x$. We apply this to the members $B'$ of a countable algebra that generates the Borel
sets of $Y'$. For almost every $x$ the equation holds for all of them, and then $s_x$ is measure-preserving by
{prf:ref}`prop-measure-preserving-on-generators`. In the same way $t_{x'}$ is measure-preserving for almost every $x'$, and since $R$
preserves the measure, $t_{R(x)}$ is measure-preserving for almost every $x$. The equation $S^{-1}(S(x,y))=(x,y)$ gives $t(R(x),s(x,y))=y$
for almost every $(x,y)$, and so for almost every $x$ we have $t_{R(x)}(s_x(y))=y$ for almost every $y$
({prf:ref}`prop-null-sets-in-products`(2)). The equation $S(S^{-1}(x',y'))=(x',y')$ gives $s_{R^{-1}(x')}(t_{x'}(y'))=y'$ for almost every
$x'$ and almost every $y'$, and with $x'=R(x)$ we obtain $s_x(t_{R(x)}(y'))=y'$ for almost every $x$ and almost every $y'$. Therefore there
is a conull measurable set $X_0\subseteq X$ such that $s_x$ represents an element of $\operatorname{Iso}(Y,Y')$ for every $x\in X_0$. Let
$\Phi(x)$ be this element for $x\in X_0$, and let $\Phi(x)$ be a fixed element $\eta$ of $\operatorname{Iso}(Y,Y')$ for $x\notin X_0$. By
{prf:ref}`lem-evaluation-has-a-borel-version`(2), applied to the measurable map that is $s$ on $X_0\times Y$ and $(x,y)\mapsto\eta(y)$ on
the rest, $\Phi$ is measurable. It satisfies {eq}`eq-aut-skew-form`. If $\Phi'$ is a second such map, then for almost every $x$ we have
$\Phi(x)y=\Phi'(x)y$ for almost every $y$, that is, $\Phi(x)=\Phi'(x)$.

(3) Let $\gamma\in\Gamma$. For almost every $w\in X\times Y$ we have

$$
R(\gamma p(w))=R(p(\gamma w))=p'(S(\gamma w))=p'(\gamma S(w))=\gamma p'(S(w))=\gamma R(p(w)).
$$

Here each equation holds almost everywhere because $p$, $p'$, $R$, $S$, and the maps $w\mapsto\gamma w$ preserve the measures. As $p$ is
measure-preserving, $R(\gamma x)=\gamma R(x)$ for almost every $x\in X$ by {prf:ref}`prop-image-measures`(3).
:::

In (3) one can say more about $\Phi$ if the actions on the products are given by cocycles of the actions on $X$ and $X'$ with values in
$\operatorname{Aut}(Y,\nu)$ and $\operatorname{Aut}(Y',\nu')$. The equation $S(\gamma w)=\gamma S(w)$ is then an equation between $\Phi$ and
the two cocycles.

:::{prf:proposition} Automorphisms of a product
:label: prop-automorphisms-of-a-product-with-a-fixed-factor

Let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces.

1. The map $(\theta,\eta)\mapsto\theta\times\eta$, where $(\theta\times\eta)(x,y)=(\theta(x),\eta(y))$, is an isomorphism of topological
   groups from $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(Y,\nu)$ onto a closed subgroup of $\operatorname{Aut}(X\times
   Y,\mu\otimes\nu)$. In particular $\eta\mapsto\mathrm{id}_X\times\eta$ is an isomorphism of topological groups from
   $\operatorname{Aut}(Y,\nu)$ onto a closed subgroup.
1. The same map is an isomorphism of topological groups from $\operatorname{Aut}^{*}(X,\mu)\times\operatorname{Aut}^{*}(Y,\nu)$ onto a
   closed subgroup of $\operatorname{Aut}^{*}(X\times Y,\mu\otimes\nu)$.
1. The set $\operatorname{Aut}_X(X\times Y)$ of the $S\in\operatorname{Aut}(X\times Y,\mu\otimes\nu)$ with $S(A\times Y)=A\times Y$ for
   every measurable set $A\subseteq X$ is a closed subgroup. For a measurable map $\Phi\colon X\to\operatorname{Aut}(Y,\nu)$ let
   $S_\Phi(x,y)=(x,\Phi(x)y)$. The map $\Phi\mapsto S_\Phi$ is a homeomorphism from $L^0(\mu;\operatorname{Aut}(Y,\nu))$, with the topology
   of the convergence in measure for any metric that defines the weak topology of $\operatorname{Aut}(Y,\nu)$, onto
   $\operatorname{Aut}_X(X\times Y)$, and $S_\Phi S_\Psi=S_{\Phi\Psi}$, where $\Phi\Psi$ is the pointwise product.
:::

:::{prf:proof}
(1) The class of $\theta\times\eta$ depends only on the classes of $\theta$ and $\eta$, and $\theta\times\eta$ is an automorphism with the
inverse $\theta^{-1}\times\eta^{-1}$. So the map $(\theta,\eta)\mapsto\theta\times\eta$ is a homomorphism. We have
$(\theta\times\eta)(A\times B)=\theta(A)\times\eta(B)$. Let $\theta_i\to\theta$ and $\eta_i\to\eta$. As

$$
(\mu\otimes\nu)\big((\theta_i(A)\times\eta_i(B))\mathbin{\triangle}(\theta(A)\times\eta(B))\big)\leq
\mu(\theta_i(A)\mathbin{\triangle}\theta(A))+\nu(\eta_i(B)\mathbin{\triangle}\eta(B)),
$$

and as the sets $A\times B$ generate the $\sigma$-algebra of $X\times Y$, {prf:ref}`prop-convergence-of-automorphisms` shows that
$\theta_i\times\eta_i\to\theta\times\eta$. Conversely, if $\theta_i\times\eta_i\to\theta\times\eta$, then the images of $A\times Y$ and of
$X\times B$ show that $\theta_i(A)\to\theta(A)$ and $\eta_i(B)\to\eta(B)$ for all $A$ and $B$. In the same way the map is injective. So it
is a homeomorphism onto its image. The image is a Polish group by {prf:ref}`prop-products` and {prf:ref}`thm-automorphism-group-is-polish`,
and so it is closed by {prf:ref}`prop-closed-subgroups`. The second statement follows, since $\operatorname{Aut}(Y,\nu)$ is isomorphic to
the closed subgroup $\{\mathrm{id}_X\}\times\operatorname{Aut}(Y,\nu)$ of the product.

(2) The image of $\mu\otimes\nu$ under $\theta\times\eta$ is $\theta_{*}\mu\otimes\eta_{*}\nu$, and its derivative with respect to
$\mu\otimes\nu$ is the function $(x,y)\mapsto r_\theta(x)r_\eta(y)$, which is positive almost everywhere. So $\theta\times\eta$ is a
nonsingular automorphism, and for $f\in L^2(\mu)$ and $g\in L^2(\nu)$ we have

$$
U_{\theta\times\eta}(f\otimes g)=U_\theta f\otimes U_\eta g,\qquad\text{where }(f\otimes g)(x,y)=f(x)g(y).
$$ (eq-aut-tensor)

The linear combinations of the functions $1_A\otimes1_B=1_{A\times B}$ are dense in $L^2(\mu\otimes\nu)$: the finite unions of sets $A\times
B$ form an algebra that generates the product $\sigma$-algebra, each of them is a finite disjoint union of such sets, and so
{prf:ref}`thm-approximation-by-generators` and {prf:ref}`thm-density-simple-functions`(3) apply. As $\|f\otimes g\|_2=\|f\|_2\|g\|_2$,
equation {eq}`eq-aut-tensor` shows that $\theta_i\to\theta$ and $\eta_i\to\eta$ imply $U_{\theta_i\times\eta_i}h\to U_{\theta\times\eta}h$
for all $h$ in a dense subspace, and hence for all $h\in L^2(\mu\otimes\nu)$. Conversely let $\theta_i\times\eta_i\to\theta\times\eta$. By
{prf:ref}`thm-nonsingular-automorphism-group-is-polish`(2) the derivatives converge in $L^1(\mu\otimes\nu)$. We integrate over $y$. Since
$\int r_{\eta_i}\,d\nu=1$ and $\int r_\eta\,d\nu=1$, this gives

$$
\int|r_{\theta_i}-r_\theta|\,d\mu\leq\int\int|r_{\theta_i}(x)r_{\eta_i}(y)-r_\theta(x)r_\eta(y)|\,d\nu(y)\,d\mu(x)\to0 .
$$

The images of the sets $A\times Y$ show that $\theta_i(A)\to\theta(A)$ for every $A$. So $\theta_i\to\theta$ by
{prf:ref}`thm-nonsingular-automorphism-group-is-polish`(2), and in the same way $\eta_i\to\eta$. The rest is proved as in (1).

(3) The set of the classes of the sets $A\times Y$ is closed in $\mathrm{MALG}_{\mu\otimes\nu}$, as the image of $\mathrm{MALG}_\mu$ under
an isometric map. So $\operatorname{Aut}_X(X\times Y)$ is a closed subgroup by {prf:ref}`prop-centralisers-are-closed`(2). By
{prf:ref}`prop-conjugacy-over-a-factor` its elements are the automorphisms $S(x,y)=(R(x),\Phi(x)y)$ for which $R^{-1}(A)=A$ for every $A$,
that is, for which $R$ is the identity. So $\Phi\mapsto S_\Phi$ is a bijection from the set of the classes of measurable maps
$X\to\operatorname{Aut}(Y,\nu)$ onto $\operatorname{Aut}_X(X\times Y)$. By {prf:ref}`thm-strongly-measurable-separable-range` this set of
classes is $L^0(\mu;\operatorname{Aut}(Y,\nu))$. For almost every $x$ we have $\Phi(x)(\Psi(x)y)=(\Phi(x)\Psi(x))y$ for almost every $y$,
and so $S_\Phi S_\Psi=S_{\Phi\Psi}$.

Let $(B_k)_{k\geq1}$ be a sequence of measurable sets that generates $\mathrm{MALG}_\nu$, and let
$\delta(\eta,\eta')=\sum_k2^{-k}\nu(\eta(B_k)\mathbin{\triangle}\eta'(B_k))$, which is a metric on $\operatorname{Aut}(Y,\nu)$ that defines
the weak topology and satisfies $\delta\leq1$ ({prf:ref}`thm-automorphism-group-is-polish`(3)). By
{prf:ref}`thm-metric-of-convergence-in-measure` the topology of the space $L^0(\mu;\operatorname{Aut}(Y,\nu))$ is defined by the metric

$$
(\Phi,\Psi)\mapsto\int\delta(\Phi(x),\Psi(x))\,d\mu(x) .
$$

As $S_\Phi^{-1}=S_{\Phi^{-1}}$ with $\Phi^{-1}(x)=\Phi(x)^{-1}$, the section of $S_\Phi(X\times B_k)$ over almost every $x$ is
$\Phi(x)(B_k)$. Therefore

$$
\int\delta(\Phi(x),\Psi(x))\,d\mu(x)=\sum_{k=1}^{\infty}2^{-k}(\mu\otimes\nu)\big(S_\Phi(X\times B_k)\mathbin{\triangle}S_\Psi(X\times B_k)\big).
$$

So $\Phi_i\to\Phi$ if and only if $S_{\Phi_i}(X\times B_k)\to S_\Phi(X\times B_k)$ for every $k$. The sets $A\times Y$ are fixed by all
these automorphisms, and together with the sets $X\times B_k$ they generate $\mathrm{MALG}_{\mu\otimes\nu}$. So by
{prf:ref}`prop-convergence-of-automorphisms` the condition means that $S_{\Phi_i}\to S_\Phi$. Another metric that defines the weak topology
of $\operatorname{Aut}(Y,\nu)$ gives the same topology on the set of classes, because by {prf:ref}`thm-subsequences-in-measure`(3) the
convergence in measure of a sequence depends only on the convergent sequences of $\operatorname{Aut}(Y,\nu)$.
:::

(sec-aut-spaces-of-actions)=
## Spaces of actions

A homomorphism from a countable group to $\operatorname{Aut}(X,\mu)$ assigns to each group element only a class of maps. The next
proposition says that it nevertheless comes from an action of the group on the points of $X$.

:::{prf:proposition} The space of actions of a countable group
:label: prop-space-of-actions-of-a-countable-group

Let $\Gamma$ be a countable group, and let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces.

1. Let $\alpha\colon\Gamma\to\operatorname{Aut}^{*}(X,\mu)$ be a homomorphism. Then there is an action of $\Gamma$ on $X$ by Borel maps such
   that, for every $\gamma\in\Gamma$, the map $x\mapsto\gamma x$ represents $\alpha(\gamma)$. If two actions of $\Gamma$ on $X$ by Borel
   maps have this property, then there is a conull Borel set that is invariant under both actions and on which they are equal.
1. The set $\operatorname{Act}_\Gamma(X,\mu)$ of the homomorphisms $\Gamma\to\operatorname{Aut}(X,\mu)$ is closed in the product
   $\operatorname{Aut}(X,\mu)^\Gamma$, and so it is a Polish space. With the action

   $$
     (S\cdot\alpha)(\gamma)=S\,\alpha(\gamma)\,S^{-1}\qquad(S\in\operatorname{Aut}(X,\mu),\ \alpha\in\operatorname{Act}_\Gamma(X,\mu),\ \gamma\in\Gamma)
   $$

   it is a Polish $\operatorname{Aut}(X,\mu)$-space.
1. Let $\alpha\in\operatorname{Act}_\Gamma(X,\mu)$ and $\beta\in\operatorname{Act}_\Gamma(Y,\nu)$. The actions of $\Gamma$ on $X$ and on $Y$
   that belong to $\alpha$ and $\beta$ by (1) are isomorphic modulo null sets if and only if there is $S\in\operatorname{Iso}(X,Y)$ with
   $\beta(\gamma)=S\alpha(\gamma)S^{-1}$ for every $\gamma\in\Gamma$. In particular two elements of $\operatorname{Act}_\Gamma(X,\mu)$ are
   in the same orbit of $\operatorname{Aut}(X,\mu)$ if and only if their actions are isomorphic modulo null sets.
:::

:::{prf:proof}
(1) Let $e$ be the identity element of $\Gamma$. For $\gamma\in\Gamma$ let $\theta_\gamma\colon X\to X$ be a Borel map that represents
$\alpha(\gamma)$, where $\theta_e$ is the identity map. The set

$$
X_1=\{x\in X:\theta_\gamma(\theta_\delta(x))=\theta_{\gamma\delta}(x)\text{ for all }\gamma,\delta\in\Gamma\}
$$

is a conull Borel set, since $\Gamma$ is countable and $X$ is countably separated. So is
$X_0=\bigcap_{\gamma\in\Gamma}\theta_\gamma^{-1}(X_1)$, and $X_0\subseteq X_1$ because $\theta_e$ is the identity. Let $x\in X_0$ and
$\delta\in\Gamma$. For every $\gamma\in\Gamma$ we have $\theta_\gamma(\theta_\delta(x))=\theta_{\gamma\delta}(x)\in X_1$, and so
$\theta_\delta(x)\in X_0$. Hence $\gamma x=\theta_\gamma(x)$ for $x\in X_0$ and $\gamma x=x$ for $x\in X\setminus X_0$ defines an action of
$\Gamma$ on $X$ by Borel maps, and $x\mapsto\gamma x$ represents $\alpha(\gamma)$ for every $\gamma$.

Let $(\gamma,x)\mapsto\gamma x$ and $(\gamma,x)\mapsto\gamma*x$ be two such actions, and let $X_2$ be the set of the $x$ with $\gamma
x=\gamma*x$ for all $\gamma\in\Gamma$. This is a conull Borel set. For $x\in X_2$ and $\gamma,\delta\in\Gamma$ we have $\gamma(\delta
x)=(\gamma\delta)x=(\gamma\delta)*x=\gamma*(\delta*x)=\gamma*(\delta x)$, and so $\delta x\in X_2$. So $X_2$ is invariant under both
actions.

(2) For $\gamma,\delta\in\Gamma$ the maps $\alpha\mapsto\alpha(\gamma)\alpha(\delta)$ and $\alpha\mapsto\alpha(\gamma\delta)$ from
$\operatorname{Aut}(X,\mu)^\Gamma$ to $\operatorname{Aut}(X,\mu)$ are continuous. So $\operatorname{Act}_\Gamma(X,\mu)$ is closed, and it is
a Polish space by {prf:ref}`thm-automorphism-group-is-polish` and {prf:ref}`prop-polish-operations`. The action is continuous, because
composition and inversion are continuous.

(3) An isomorphism modulo null sets between the two actions consists of measure-preserving maps $\varphi\colon X\to Y$ and $\psi\colon Y\to
X$ that are inverse to each other almost everywhere, such that $\varphi(\gamma x)=\gamma\varphi(x)$ almost everywhere, and similarly for
$\psi$. So $\varphi$ represents an element $S$ of $\operatorname{Iso}(X,Y)$ with $S\alpha(\gamma)=\beta(\gamma)S$. Conversely, if
$S\in\operatorname{Iso}(X,Y)$ satisfies these equations, then $S^{-1}\beta(\gamma)=\alpha(\gamma)S^{-1}$, and maps that represent $S$ and
$S^{-1}$ form an isomorphism modulo null sets.
:::

By (1) the elements of $\operatorname{Act}_\Gamma(X,\mu)$ are the same as the actions of $\Gamma$ on $X$ by Borel maps that preserve $\mu$,
where two actions are identified if every $\gamma\in\Gamma$ acts by the same map almost everywhere. So for an atomless space
$\operatorname{Act}_\Gamma(X,\mu)$ is the space of actions of {prf:ref}`def-pmp-actions`, and the isomorphism modulo null sets is the
relation that is called conjugacy there. For $\Gamma=\mathbb{Z}$ the map $\alpha\mapsto\alpha(1)$ is a homeomorphism from
$\operatorname{Act}_{\mathbb{Z}}(X,\mu)$ onto $\operatorname{Aut}(X,\mu)$, since $\alpha(n)=\alpha(1)^n$. An action is *free* if, for every
$\gamma\in\Gamma$ with $\gamma\neq e$, the set of the points $x$ with $\gamma x=x$ is a null set. This property and the ergodicity of the
action depend only on $\alpha$.

:::{prf:proposition} Free actions and ergodic actions
:label: prop-free-and-ergodic-actions-g-delta

Let $(X,\mu)$ be a standard probability space, and let $\Gamma$ be a countable group with the identity element $e$.

1. The function $\operatorname{Aut}(X,\mu)\to[0,1]$, $\theta\mapsto\mu(\{x:\theta(x)=x\})$, is upper semicontinuous.
1. The free actions, that is, the $\alpha$ with $\mu(\{x:\alpha(\gamma)(x)=x\})=0$ for every $\gamma\in\Gamma$ with $\gamma\neq e$, form a
   $G_\delta$ subset of $\operatorname{Act}_\Gamma(X,\mu)$.
1. The ergodic actions form a $G_\delta$ subset of $\operatorname{Act}_\Gamma(X,\mu)$.

In particular the set of the free actions, the set of the ergodic actions, and the set of the free ergodic actions are Polish spaces.
:::

:::{prf:proof}
(1) Let $(B_n)_{n\geq1}$ be a sequence of Borel sets that separates the points of $X$ ({prf:ref}`prop-countably-generated`). For $n\geq1$
let $\mathcal{P}_n$ be the finite partition of $X$ into the classes of points that belong to the same sets among $B_1,\dots,B_n$. For
$\theta\in\operatorname{Aut}(X,\mu)$ let

$$
s_n(\theta)=\sum_{P\in\mathcal{P}_n}\mu\big(P\cap\theta^{-1}(P)\big).
$$

This is the measure of the set of the $x$ for which $x$ and $\theta(x)$ are in the same member of $\mathcal{P}_n$. These sets decrease with
$n$, and their intersection is the set of the $x$ with $\theta(x)=x$, since the sets $B_n$ separate the points. So
$\mu(\{x:\theta(x)=x\})=\inf_ns_n(\theta)$. The functions $s_n$ are continuous, and hence for every $c$ the set
$\{\theta:\inf_ns_n(\theta)<c\}=\bigcup_n\{\theta:s_n(\theta)<c\}$ is open.

(2) By (1) the set $M=\{\theta:\mu(\{x:\theta(x)=x\})=0\}$ is the intersection of the open sets $\{\theta:\mu(\{x:\theta(x)=x\})<\frac1k\}$
with $k\geq1$, and so it is a $G_\delta$ set. The set of the free actions is the intersection of the preimages of $M$ under the continuous
maps $\alpha\mapsto\alpha(\gamma)$ with $\gamma\neq e$. So it is a $G_\delta$ set by {prf:ref}`prop-gdelta-operations`.

(3) Let $L$ be a countable dense subset of $L^2(\mu)$ ({prf:ref}`prop-separability-lebesgue-spaces`). For $f\in L^2(\mu)$ we denote the
constant function with the value $\int f\,d\mu$ by $Ef$. Let $\alpha\in\operatorname{Act}_\Gamma(X,\mu)$, and let $f\circ\alpha(\gamma)$ be
the composition of $f$ with a map that represents $\alpha(\gamma)$. By {prf:ref}`cor-ergodicity-and-convex-hulls` the action is ergodic if
and only if, for every $f\in L^2(\mu)$ and every $\varepsilon>0$, there are finitely many elements $\gamma_1,\dots,\gamma_m\in\Gamma$ and
numbers $c_1,\dots,c_m\geq0$ with $c_1+\dots+c_m=1$ and

$$
\Big\|\sum_{l=1}^{m}c_l\,f\circ\alpha(\gamma_l)-Ef\Big\|_2<\varepsilon .
$$ (eq-aut-convex-combination)

The left side changes by at most $2\|f-f'\|_2$ if $f$ is replaced by $f'$, because the maps $f\mapsto f\circ\alpha(\gamma)$ are isometric
and $\|Ef-Ef'\|_2\leq\|f-f'\|_2$ by the Cauchy–Schwarz inequality. So it is enough to consider $f\in L$. It is also enough to consider
rational numbers $\varepsilon$ and $c_l$, because the left side depends continuously on the numbers $c_l$. For fixed $f$, $\varepsilon$,
$\gamma_l$, and $c_l$ the set of the $\alpha$ with {eq}`eq-aut-convex-combination` is open, because $\alpha\mapsto
f\circ\alpha(\gamma_l)=U_{\alpha(\gamma_l)^{-1}}f$ is continuous by {prf:ref}`prop-weak-topology-on-automorphisms`. The set of the ergodic
actions is the intersection, over the countably many pairs $(f,\varepsilon)$, of the unions of these open sets over the choices of $m$,
$\gamma_l$, and $c_l$. So it is a $G_\delta$ set.

The last statement follows from {prf:ref}`prop-gdelta-operations`(2) and {prf:ref}`thm-gdelta-polish`, as $\operatorname{Act}_\Gamma(X,\mu)$
is Polish.
:::

For the study of factors one needs the maps that preserve the measure and need not be invertible.

:::{prf:proposition} The space of measure-preserving maps
:label: prop-space-of-measure-preserving-maps

Let $(X,\mu)$, $(Y,\nu)$, and $(Z,\sigma)$ be standard probability spaces, and let $M(X,Y)$ be the set of the classes, for equality almost
everywhere, of the measure-preserving maps $\varphi\colon X\to Y$. We give it the coarsest topology for which the maps
$M(X,Y)\to\mathrm{MALG}_\mu$, $\varphi\mapsto\varphi^{-1}(B)$, are continuous for all measurable sets $B\subseteq Y$.

1. The space $M(X,Y)$ is Polish. If $\mathcal{R}$ is a countable algebra of subsets of $Y$ that generates its Borel sets, then
   $\varphi\mapsto(\varphi^{-1}(B))_{B\in\mathcal{R}}$ is a homeomorphism from $M(X,Y)$ onto a closed subset of
   $\mathrm{MALG}_\mu^{\mathcal{R}}$.
1. The map $M(Y,Z)\times M(X,Y)\to M(X,Z)$, $(\psi,\varphi)\mapsto\psi\circ\varphi$, is continuous.
1. The set $\operatorname{Iso}(X,Y)$ is a $G_\delta$ subset of $M(X,Y)$, and its weak topology is the topology of this subspace.
:::

:::{prf:proof}
(1) Let $J$ be the map $\varphi\mapsto(\varphi^{-1}(B))_{B\in\mathcal{R}}$. It is continuous. It is injective by the uniqueness in
{prf:ref}`prop-properties-of-the-measure-algebra`(6) and {prf:ref}`prop-point-realisation-of-measure-algebra-maps`(1). If $J(\varphi_i)\to
J(\varphi)$ for a net $(\varphi_i)$, then the set of the $B\in\mathrm{MALG}_\nu$ with $\varphi_i^{-1}(B)\to\varphi^{-1}(B)$ is closed, since
the maps are isometric, and it contains $\mathcal{R}$ and the finite unions and the complements of its members. So it is $\mathrm{MALG}_\nu$
by {prf:ref}`prop-properties-of-the-measure-algebra`(3), and $\varphi_i\to\varphi$. Hence $J$ is a homeomorphism onto its image. Let
$(a_B)_{B\in\mathcal{R}}$ be in the closure of the image. By the continuity of the operations and of the measure, the map $B\mapsto a_B$
satisfies the assumptions of {prf:ref}`prop-properties-of-the-measure-algebra`(6). So it extends to a Boolean homomorphism
$\mathrm{MALG}_\nu\to\mathrm{MALG}_\mu$ that preserves the measure, and by {prf:ref}`prop-point-realisation-of-measure-algebra-maps` this
homomorphism is realised by some $\varphi\in M(X,Y)$. Then $J(\varphi)=(a_B)_B$. So the image is closed, and it is a Polish space by
{prf:ref}`prop-properties-of-the-measure-algebra`(1) and {prf:ref}`prop-polish-operations`. There is a countable algebra $\mathcal{R}$ as in
the statement, namely the algebra that is generated by a sequence of sets that generates the Borel sets of $Y$.

(2) Let $\varphi_i\to\varphi$ and $\psi_i\to\psi$, let $C\subseteq Z$ be measurable, and let $B=\psi^{-1}(C)$. As $\varphi_i$ preserves the
measure,

$$
d_\mu\big((\psi_i\circ\varphi_i)^{-1}(C),(\psi\circ\varphi)^{-1}(C)\big)
\leq d_\nu\big(\psi_i^{-1}(C),B\big)+d_\mu\big(\varphi_i^{-1}(B),\varphi^{-1}(B)\big)\to0 .
$$

(3) The topologies agree by the equivalence of (a) and (c) in {prf:ref}`prop-convergence-of-automorphisms`. So $\operatorname{Iso}(X,Y)$ is
a Polish subspace by {prf:ref}`thm-automorphism-group-is-polish`(1), and hence a $G_\delta$ set by {prf:ref}`thm-gdelta-polish`.
:::

By {prf:ref}`ex-automorphism-groups-of-probability-spaces`(3) the set $\operatorname{Iso}(X,Y)$ is in general not closed in $M(X,Y)$: the
noninvertible shift $\sigma$ is the limit of the automorphisms $\sigma_n$.

:::{prf:proposition} Isomorphism of actions is an analytic relation
:label: prop-conjugacy-is-analytic

Let $\Gamma$ be a countable group, and let $(X,\mu)$ and $(Y,\nu)$ be standard probability spaces. In the Polish space
$\operatorname{Act}_\Gamma(X,\mu)\times\operatorname{Act}_\Gamma(Y,\nu)$ the following sets are analytic:

1. the set of the pairs $(\alpha,\beta)$ for which the actions $\alpha$ and $\beta$ are isomorphic modulo null sets;
1. the set of the pairs $(\alpha,\beta)$ for which the action $\beta$ is a factor of the action $\alpha$.
:::

:::{prf:proof}
(2) By {prf:ref}`prop-space-of-measure-preserving-maps` the maps $(\alpha,\beta,\varphi)\mapsto\varphi\circ\alpha(\gamma)$ and
$(\alpha,\beta,\varphi)\mapsto\beta(\gamma)\circ\varphi$ from $\operatorname{Act}_\Gamma(X,\mu)\times\operatorname{Act}_\Gamma(Y,\nu)\times
M(X,Y)$ to $M(X,Y)$ are continuous for every $\gamma\in\Gamma$. So the set of the triples $(\alpha,\beta,\varphi)$ with
$\varphi\circ\alpha(\gamma)=\beta(\gamma)\circ\varphi$ for all $\gamma\in\Gamma$ is closed. The set in (2) is its image under the projection
to the first two coordinates, and it is analytic by {prf:ref}`prop-analytic-projections`, as $M(X,Y)$ is a Polish space.

(1) By {prf:ref}`prop-space-of-actions-of-a-countable-group`(3) the set in (1) is the projection of the set of the triples
$(\alpha,\beta,S)$ with $S\in\operatorname{Iso}(X,Y)$ and $S\alpha(\gamma)=\beta(\gamma)S$ for all $\gamma\in\Gamma$. This set is closed by
{prf:ref}`thm-automorphism-group-is-polish`(2), and $\operatorname{Iso}(X,Y)$ is a Polish space.
:::

The same holds for the restrictions of the two relations to Borel sets of actions, for example to the free ergodic actions
({prf:ref}`prop-free-and-ergodic-actions-g-delta`). For $(X,\mu)=(Y,\nu)$ the relation in (1) is the orbit equivalence relation of a
continuous action of the Polish group $\operatorname{Aut}(X,\mu)$. In general it is not a Borel set, see {prf:ref}`thm-conjugacy-not-borel`.

(sec-aut-compact-actions)=
## Compact actions and compact vectors

A subset of a complete metric space has a compact closure if and only if it is totally bounded, and if and only if each of its sequences has
a convergent subsequence. This follows from {prf:ref}`thm-compact-metric-spaces` and {prf:ref}`thm-totally-bounded-criteria`, since the
closure of a totally bounded set is totally bounded ({prf:ref}`prop-totally-bounded-sets`(2)). We call such sets relatively compact. The
spaces $\operatorname{Aut}(X,\mu)$ with the metric $D$ of {prf:ref}`thm-automorphism-group-is-polish`(1), $\mathrm{MALG}_\mu$, and
$L^2(\mu)$ are complete.

:::{prf:definition} Compact actions and compact vectors
:label: def-compact-action

Let $\Gamma$ be a group, let $(X,\mu)$ be a standard probability space, and let $\alpha\colon\Gamma\to\operatorname{Aut}(X,\mu)$ be a
homomorphism, for example the one that is given by an action of $\Gamma$ on $X$ by measurable maps that preserve $\mu$, where
$\alpha(\gamma)$ is the class of $x\mapsto\gamma x$.

1. The homomorphism $\alpha$, or the action that defines it, is *compact* if the closure of $\alpha(\Gamma)$ in $\operatorname{Aut}(X,\mu)$
   is compact.
1. A function $f\in L^2(\mu)$ is a *compact vector* of $\alpha$ if its orbit $\{f\circ\alpha(\gamma)^{-1}:\gamma\in\Gamma\}$ is relatively
   compact in $L^2(\mu)$. The set of the measurable sets $A\subseteq X$ whose orbit $\{\alpha(\gamma)(A):\gamma\in\Gamma\}$ is relatively
   compact in $\mathrm{MALG}_\mu$ is denoted by $\mathcal{C}_\alpha$.
:::

As $\|1_A-1_B\|_2^2=d_\mu(A,B)$, a measurable set $A$ belongs to $\mathcal{C}_\alpha$ if and only if $1_A$ is a compact vector of $\alpha$.

:::{prf:proposition} Characterisations of compact actions
:label: prop-characterisations-of-compact-actions

Let $\Gamma$ be a group, let $(X,\mu)$ be a standard probability space, and let $\alpha\colon\Gamma\to\operatorname{Aut}(X,\mu)$ be a
homomorphism. The following are equivalent:

- (a) $\alpha$ is compact;
- (b) every measurable subset of $X$ belongs to $\mathcal{C}_\alpha$;
- (c) every $f\in L^2(\mu)$ is a compact vector of $\alpha$;
- (d) there are a compact metrizable group $K$, a homomorphism $\kappa\colon\Gamma\to K$ with a dense image, and an injective and continuous
  homomorphism $\iota\colon K\to\operatorname{Aut}(X,\mu)$ with $\alpha=\iota\circ\kappa$.
:::

:::{prf:proof}
(a) implies (d): the closure $K$ of the subgroup $\alpha(\Gamma)$ is a subgroup of $\operatorname{Aut}(X,\mu)$, and it is a compact
metrizable group. Let $\iota$ be the inclusion. (d) implies (a), because $\iota(K)$ is compact, hence closed, and contains $\alpha(\Gamma)$.

(a) implies (c): the map $\theta\mapsto f\circ\theta^{-1}$ is continuous by {prf:ref}`prop-weak-topology-on-automorphisms`, and so it maps
the closure of $\alpha(\Gamma)$ to a compact set that contains the orbit of $f$. (c) implies (b) by the remark after the definition.

(b) implies (a): let $(\gamma_n)$ be a sequence in $\Gamma$, and let $\theta_n=\alpha(\gamma_n)$. Let $A_1,A_2,\dots$ be measurable sets
that generate the Borel sets of $X$. For every $k$ the sets $\theta_n(A_k)$ and $\theta_n^{-1}(A_k)=\alpha(\gamma_n^{-1})(A_k)$ belong to
the orbit of $A_k$. So every subsequence of $(\theta_n)$ has a further subsequence along which both sequences converge in
$\mathrm{MALG}_\mu$ for a given $k$. By the diagonal method there is one subsequence of $(\theta_n)$ along which they converge for all $k$.
By {prf:ref}`prop-cauchy-criterion-for-automorphisms` this subsequence converges in $\operatorname{Aut}(X,\mu)$. Hence every sequence in
$\alpha(\Gamma)$ has a convergent subsequence, and the closure of $\alpha(\Gamma)$ is compact.
:::

For example, the action of $\mathbb{T}$ on itself by rotations is compact by {prf:ref}`ex-automorphism-groups-of-probability-spaces`(2), and
so is its restriction to every subgroup of $\mathbb{T}$. The action of $\mathbb{Z}$ by the powers of a mixing automorphism as in
{prf:ref}`ex-automorphism-groups-of-probability-spaces`(4) is not compact, because an infinite discrete space is not compact.

:::{prf:proposition} Compact vectors and the largest compact factor
:label: prop-compact-vectors

Let $\Gamma$ be a group, let $(X,\mu)$ be a standard probability space, and let $\alpha\colon\Gamma\to\operatorname{Aut}(X,\mu)$ be a
homomorphism.

1. The set $\mathcal{C}_\alpha$ of the measurable sets with a relatively compact orbit is a $\sigma$-algebra that contains all measurable
   null sets, and $\alpha(\gamma)(A)\in\mathcal{C}_\alpha$ for all $A\in\mathcal{C}_\alpha$ and $\gamma\in\Gamma$. A function $f\in
   L^2(\mu)$ is a compact vector of $\alpha$ if and only if it is measurable for $\mathcal{C}_\alpha$. So the compact vectors form the
   closed linear subspace of $L^2(\mu)$ that is spanned by the functions $1_A$ with $A\in\mathcal{C}_\alpha$.
1. Let $\Gamma$ be countable, and let $\Gamma$ act on $X$ by Borel maps such that $x\mapsto\gamma x$ represents $\alpha(\gamma)$ for every
   $\gamma\in\Gamma$. There are a compact action of $\Gamma$ on a standard probability space $(Y,\nu)$ by Borel maps and a factor map
   $\pi\colon X\to Y$ of actions such that $\mathcal{C}_\alpha$ consists of the measurable sets that are equal almost everywhere to a set
   $\pi^{-1}(B)$ with a Borel set $B\subseteq Y$. If $\psi$ is a factor map from the action on $X$ to a compact action of $\Gamma$ on a
   standard probability space $Z$ by Borel maps, then there is a factor map $\omega\colon Y\to Z$ with $\omega\circ\pi=\psi$ almost
   everywhere. These properties determine the action on $Y$ up to an isomorphism modulo null sets.
1. Let $\alpha$ be given by an action of $\Gamma$ on $X$ by measurable maps that preserve $\mu$. The action is weakly mixing if and only if
   every compact vector of $\alpha$ is equal almost everywhere to a constant function.
:::

:::{prf:proof}
We write $U_\gamma f=f\circ\alpha(\gamma)^{-1}$.

(1) The complement $A\mapsto X\setminus A$ is an isometric map that commutes with the automorphisms $\alpha(\gamma)$. So it maps the orbit
of $A$ onto the orbit of $X\setminus A$, and $\mathcal{C}_\alpha$ contains the complements of its members. The orbit of $A\cup B$ is
contained in the image of the product of the closures of the orbits of $A$ and of $B$ under the continuous map $(A',B')\mapsto A'\cup B'$.
So $\mathcal{C}_\alpha$ contains the unions of two of its members. The set of the classes of the members of $\mathcal{C}_\alpha$ is closed:
if for every $\varepsilon>0$ there is $A'\in\mathcal{C}_\alpha$ with $d_\mu(A,A')<\varepsilon$, then every point of the orbit of $A$ has a
distance less than $\varepsilon$ from the orbit of $A'$, and so the orbit of $A$ is covered by finitely many balls of radius $2\varepsilon$.
It is nonempty, since it contains $\emptyset$. By {prf:ref}`prop-properties-of-the-measure-algebra`(3) $\mathcal{C}_\alpha$ is a
$\sigma$-algebra. The sets $A$ and $\alpha(\gamma)(A)$ have the same orbit.

The compact vectors form a linear subspace, because sums and multiples are continuous, and this subspace is closed by the argument that was
used for sets, since the operators $U_\gamma$ are isometric. It contains $1_A$ for $A\in\mathcal{C}_\alpha$. By
{prf:ref}`thm-density-simple-functions`(1) for the restriction of $\mu$ to $\mathcal{C}_\alpha$, every $f\in L^2(\mu)$ that is measurable
for $\mathcal{C}_\alpha$ is in the closed linear span of these functions, and so it is a compact vector.

Conversely let $f$ be a compact vector. The real and the imaginary part of $f$ are compact vectors, because taking them is continuous and
commutes with the operators $U_\gamma$. So we may assume that $f$ is real. Let $u\colon\mathbb{R}\to\mathbb{R}$ satisfy $|u(s)-u(t)|\leq
L|s-t|$ for all $s,t$ and a number $L$. Then $u\circ g\in L^2(\mu)$ and $\|u\circ g-u\circ h\|_2\leq L\|g-h\|_2$ for all real $g,h\in
L^2(\mu)$, and $u\circ(U_\gamma f)=U_\gamma(u\circ f)$. So the orbit of $u\circ f$ is the image of the orbit of $f$ under a uniformly
continuous map, and it is totally bounded. For $c\in\mathbb{R}$ and $n\geq1$ let $u_n(t)=\min(1,n\max(t-c,0))$. These functions satisfy the
condition, and $u_n(t)$ increases to $1_{(c,\infty)}(t)$. By {prf:ref}`thm-dominated-convergence` the functions $u_n\circ f$ converge in
$L^2(\mu)$ to the indicator function of $\{f>c\}$. So this function is a compact vector, that is, $\{f>c\}\in\mathcal{C}_\alpha$. As this
holds for every $c$, $f$ is measurable for $\mathcal{C}_\alpha$.

(2) For $C\in\mathcal{C}_\alpha$ and $\gamma\in\Gamma$ the set $\gamma^{-1}(C)=\{x:\gamma x\in C\}$ is in the class
$\alpha(\gamma)^{-1}(C)=\alpha(\gamma^{-1})(C)$, and so it is in $\mathcal{C}_\alpha$. By
{prf:ref}`thm-factors-of-actions-given-by-sigma-algebras` there are an action of $\Gamma$ on a standard Borel space $Y$ by Borel maps and a
Borel map $\pi\colon X\to Y$ with $\pi(\gamma x)=\gamma\pi(x)$ such that all sets $\pi^{-1}(B)$ are equal almost everywhere to members of
$\mathcal{C}_\alpha$, and conversely. Let $\nu=\pi_{*}\mu$. This measure is invariant ({prf:ref}`prop-factors-of-ergodic-actions`(1)). As
$\mathcal{C}_\alpha$ contains the null sets, it consists of the measurable sets that are equal almost everywhere to some $\pi^{-1}(B)$. Let
$B\subseteq Y$ be a Borel set. The map $B'\mapsto\pi^{-1}(B')$ is an isometric map $\mathrm{MALG}_\nu\to\mathrm{MALG}_\mu$ that commutes
with the actions of $\Gamma$ on the classes. So it maps the orbit of $B$ onto the orbit of $\pi^{-1}(B)$, which is totally bounded. Hence
the orbit of $B$ is totally bounded, and the action on $Y$ is compact by {prf:ref}`prop-characterisations-of-compact-actions`.

Let $\psi\colon X\to Z$ be as in the statement. By the same argument the orbit of $\psi^{-1}(B)$ is totally bounded for every Borel set
$B\subseteq Z$, and so $\psi^{-1}(B)\in\mathcal{C}_\alpha$ is equal almost everywhere to a set $\pi^{-1}(B')$.
{prf:ref}`cor-comparison-of-factors-of-actions`(1) gives the factor map $\omega$. If $\pi'\colon X\to Y'$ is a second factor map to a
compact action with the last property in place of $\pi$, then there are factor maps $\omega\colon Y\to Y'$ and $\omega'\colon Y'\to Y$ with
$\omega\circ\pi=\pi'$ and $\omega'\circ\pi'=\pi$. So the sets $\pi^{-1}(B)$ and the sets $\pi'^{-1}(B')$ are the same up to null sets, and
{prf:ref}`cor-comparison-of-factors-of-actions`(2) shows that the actions on $Y$ and $Y'$ are isomorphic modulo null sets.

(3) Let the action be weakly mixing, let $A\in\mathcal{C}_\alpha$, and let $\varepsilon>0$. The orbit of $A$ is totally bounded, and so
there are finitely many sets $A_1,\dots,A_n$ in it such that every set in the orbit has a distance less than $\varepsilon$ from one of them.
By {prf:ref}`thm-characterisations-of-weak-mixing`(b), applied to $A,A_1,\dots,A_n$, there is $\gamma\in\Gamma$ with
$|\mu(A_i\cap\gamma^{-1}(A))-\mu(A)^2|<\varepsilon$ for every $i$, since $\mu(A_i)=\mu(A)$. The set $\gamma^{-1}(A)$ belongs to the orbit of
$A$. If $A_i$ has a distance less than $\varepsilon$ from it, then

$$
\mu(A)=\mu(\gamma^{-1}(A))\leq\mu(A_i\cap\gamma^{-1}(A))+\varepsilon\leq\mu(A)^2+2\varepsilon .
$$

As $\varepsilon$ was arbitrary, $\mu(A)\leq\mu(A)^2$, and so $\mu(A)\in\{0,1\}$. By (1) every compact vector $f$ has the property that
$\{f_1>c\}$ has measure $0$ or $1$ for every $c\in\mathbb{R}$, if $f_1$ is the real or the imaginary part of $f$. So $f$ is equal almost
everywhere to a constant.

Conversely suppose that all compact vectors are constant almost everywhere. Let $E\subseteq L^2(\mu)$ be a finite-dimensional linear
subspace that is mapped into itself by all operators $f\mapsto f\circ\alpha(\gamma)$. Then the orbit of every $f\in E$ is a bounded subset
of $E$, and so it is relatively compact. Hence all members of $E$ are constant, and the action is weakly mixing by
{prf:ref}`thm-weak-mixing-and-finite-dimensional-subspaces`.
:::

The factor in (2) is often called the Kronecker factor. For the powers of a rotation of $\mathbb{T}$ it is the whole action, and for a
weakly mixing action it is, up to null sets, an action on a space with one point. In a product of a weakly mixing action and another action
the first one contributes nothing to the compact vectors.

:::{prf:proposition} Compact vectors of a product
:label: prop-compact-vectors-of-a-product

Let a group $\Gamma$ act on the standard probability spaces $(X,\mu)$ and $(Y,\nu)$ by measurable maps that preserve the measures, and let
the action on $X$ be weakly mixing. A function $f\in L^2(\mu\otimes\nu)$ is a compact vector of the action $\gamma(x,y)=(\gamma x,\gamma y)$
on $X\times Y$ if and only if there is a compact vector $g\in L^2(\nu)$ of the action on $Y$ with $f(x,y)=g(y)$ for almost every $(x,y)$. In
particular, if the action on $Y$ is compact, then the compact vectors of the action on $X\times Y$ are the functions in $L^2(\mu\otimes\nu)$
that depend only on $y$, up to equality almost everywhere.
:::

:::{prf:proof}
We write $U_\gamma$ for the operators $h\mapsto h(\gamma^{-1}\,\cdot\,)$ on the three spaces $L^2(\mu)$, $L^2(\nu)$, and
$L^2(\mu\otimes\nu)$, and $(a\otimes b)(x,y)=a(x)b(y)$. The map $g\mapsto1\otimes g$ is isometric from $L^2(\nu)$ to $L^2(\mu\otimes\nu)$
and commutes with the operators $U_\gamma$. So $1\otimes g$ is a compact vector if and only if $g$ is.

Let $f$ be a compact vector of the action on $X\times Y$. For $h\in L^2(\mu\otimes\nu)$ let $(Ph)(y)=\int h(x,y)\,d\mu(x)$. By the
Cauchy–Schwarz inequality and {prf:ref}`thm-tonelli` this defines a linear map $P\colon L^2(\mu\otimes\nu)\to L^2(\nu)$ with
$\|Ph\|_2\leq\|h\|_2$. As the action preserves $\mu$, we have $PU_\gamma=U_\gamma P$. So $1\otimes Pf$ and $f_0=f-1\otimes Pf$ are compact
vectors, and $Pf_0=0$. We show that $f_0=0$. Let $0<\varepsilon<1$. There are $\gamma_1,\dots,\gamma_n\in\Gamma$ such that for every
$\gamma\in\Gamma$ there is $i$ with $\|U_\gamma f_0-U_{\gamma_i}f_0\|_2\leq\varepsilon$. The linear combinations of the functions
$1_A\otimes1_B$ are dense in $L^2(\mu\otimes\nu)$ by {prf:ref}`thm-density-simple-functions`(3), because the finite unions of the sets
$A\times B$ form an algebra that generates the product $\sigma$-algebra, and each of them is a finite disjoint union of such sets
({prf:ref}`thm-approximation-by-generators`). So there is a linear combination $F_0$ of functions $a\otimes b$ with simple functions $a$ and
$b$ and $\|f_0-F_0\|_2\leq\frac\varepsilon2$. Let $F=F_0-1\otimes PF_0$. Since $Pf_0=0$, we have
$\|f_0-F\|_2\leq\|f_0-F_0\|_2+\|P(F_0-f_0)\|_2\leq\varepsilon$, and $F$ is of the form

$$
F=\sum_{j=1}^{m}a_j\otimes b_j\qquad\text{with simple functions }a_j,b_j\text{ and }\int a_j\,d\mu=0,
$$

because $a\otimes b-1\otimes P(a\otimes b)=(a-\int a\,d\mu)\otimes b$.

The functions $a_j$ and $U_{\gamma_i}a_k$ are linear combinations of finitely many indicator functions of measurable sets. By
{prf:ref}`thm-characterisations-of-weak-mixing`(b), applied to these sets, there is for every $\delta>0$ an element $\gamma\in\Gamma$ with

$$
|\langle U_\gamma a_j,U_{\gamma_i}a_k\rangle|=\Big|\langle U_\gamma a_j,U_{\gamma_i}a_k\rangle-\int a_j\,d\mu\,\overline{\int a_k\,d\mu}\Big|<\delta
$$

for all $i,j,k$. Here we use that $\langle U_\gamma1_A,1_B\rangle=\mu(B\cap s^{-1}(A))$ for $s=\gamma^{-1}$. So we can choose $\gamma$ such
that, for every $i$,

$$
|\langle U_\gamma F,U_{\gamma_i}F\rangle|\leq\sum_{j,k}|\langle U_\gamma a_j,U_{\gamma_i}a_k\rangle|\,\|b_j\|_2\|b_k\|_2\leq\varepsilon .
$$

Choose $i$ with $\|U_\gamma f_0-U_{\gamma_i}f_0\|_2\leq\varepsilon$. As the operators are isometric and $\|F\|_2\leq\|f_0\|_2+\varepsilon$,
we obtain

$$
\begin{aligned}
\|f_0\|_2^2=\langle U_\gamma f_0,U_\gamma f_0\rangle&\leq|\langle U_\gamma f_0,U_{\gamma_i}f_0\rangle|+\varepsilon\|f_0\|_2\\
&\leq|\langle U_\gamma F,U_{\gamma_i}F\rangle|+\varepsilon\|f_0\|_2+\varepsilon(\|f_0\|_2+\varepsilon)+\varepsilon\|f_0\|_2\\
&\leq\varepsilon+3\varepsilon\|f_0\|_2+\varepsilon^2 .
\end{aligned}
$$

For $\varepsilon\to0$ this gives $f_0=0$. So $f=1\otimes Pf$ almost everywhere, and $g=Pf$ is a compact vector of the action on $Y$. The
last statement follows from {prf:ref}`prop-characterisations-of-compact-actions`.
:::

% history

Von Neumann proved in 1932 that a bijection between the classes of the measurable subsets of two sets that preserves the measure, unions,
and intersections comes from an invertible measure-preserving map between the points {cite:p}`vonNeumann1932Abbildungen`. Halmos and von
Neumann recalled the theorem in 1942 and extended it to a larger class of measure spaces, which they characterise, and they added that the
map is unique up to null sets (pp. 339–340 of {cite}`HalmosVonNeumann1942`). Walters's textbook has the result for complete separable metric
spaces with probability measures (Theorem 2.2, p. 55 of {cite}`Walters1982`), and Fremlin's treatise studies in general which homomorphisms
between measure algebras are represented by maps of points (343B, p. 183 of {cite}`Fremlin2002`). That a countable group of automorphisms of
a measure algebra comes from an action on the points was regarded by Mackey in 1962 as an easy consequence of the results of Halmos and von
Neumann, and his theorem extends it to locally compact groups with a countable base (p. 327 and Theorem 1, p. 330 of {cite}`Mackey1962`).
Fremlin proves the corresponding statement for countable semigroups of homomorphisms (344B, pp. 191–192 of {cite}`Fremlin2002`).

Halmos's lectures on ergodic theory of 1956 describe the weak topology on the group of the automorphisms of the measure algebra of the unit
interval. They prove that it is a group topology, that it agrees with the strong and with the weak topology of the unitary operators, that
cyclic permutations of the first $n$ coordinates of a sequence space converge to the shift, which is not invertible, and that the group is
complete for the two-sided uniform structure, for which they give the metric of {prf:ref}`thm-automorphism-group-is-polish`(1) (pp. 61–64 of
{cite}`Halmos1956`). For the metric they refer to Halmos's paper of 1944 on approximation theories for measure-preserving transformations
{cite:p}`Halmos1944Approximation`. Foreman's survey of 2000 calls the metric the Halmos metric, and derives from the description by unitary
operators that the group is Polish (pp. 102–103 of {cite}`Foreman2000`). Kechris's monograph of 2010 identifies the group with the
isometries of the measure algebra that fix the empty set, and with the unitary operators that preserve positivity and fix the constant
function $1$ (pp. 1–2 of {cite}`Kechris2010`).

For nonsingular automorphisms the weak topology was introduced by Ionescu Tulcea in 1965, according to the survey by Danilenko and Silva
{cite:p}`IonescuTulcea1965` (Section 4.1, p. 15 of {cite}`DanilenkoSilva2022`). The survey states that the group is Polish, that the
topology does not change if the measure is replaced by an equivalent one, that the automorphisms that preserve the measure form a closed
subgroup, and that the convergence is characterised by the convergence of the sets $\theta_n^{-1}(A)$ and of the derivatives. Choksi,
Hawkins, and Prasad define the topology in 1987 by isometries of $L^1$, and they report that the group is completely metrisable and that the
automorphisms that preserve the measure form a closed subgroup (p. 189 of {cite}`ChoksiHawkinsPrasad1987`).

Kechris studies the space of the measure-preserving actions of a countable group on an atomless standard probability space as a closed
subspace of a product of copies of the automorphism group, on which the automorphism group acts by conjugation (pp. 61–62 of
{cite}`Kechris2010`). He proves that the free actions form a dense $G_\delta$ set, a theorem that he credits to Glasner and King, and that
the ergodic actions form a $G_\delta$ set (Theorem 10.8, p. 68, and Proposition 12.1, p. 84 of {cite}`Kechris2010`). He also reports the
theorem of Foreman, Rudolph, and Weiss that the isomorphism of ergodic automorphisms is not a Borel relation, and remarks that it is clearly
analytic {cite:p}`ForemanRudolphWeiss2011` (p. 122 of {cite}`Kechris2010`).

Functions with a relatively compact orbit appear in Furstenberg's book of 1981, which proves that the orbits of all functions in $L^2$ are
relatively compact for an action by rotations of a compact metrizable commutative group (Proposition 6.5, p. 122 of
{cite}`Furstenberg1981`). Eisner, Farkas, Haase, and Nagel define the Kronecker factor of a semigroup of Markov operators by the splitting
theory for compact semigroups of operators, and they show that for the operators of measure-preserving systems it consists of the integrable
functions with a relatively compact orbit (pp. 345–346 of {cite}`EisnerFarkasHaaseNagel2015`). {prf:ref}`prop-compact-vectors` gives a
direct proof for groups that works with the sets of the measure algebra.

% formalisation-note

In Mathlib the measurable sets with the pseudometric $\mu(A\mathbin{\triangle}B)$, the continuity of the measure, and the density of a
generating ring of sets are in `Mathlib/MeasureTheory/Measure/MeasuredSets.lean`. In Tau Ceti the maps between measurable sets of finite
measure that preserve the measures of the intersections are in `TauCeti/MeasureTheory/Measure/MeasureAlgebraHom.lean`, and the operators of
a measure-preserving action of a group on the spaces $L^p$, with their continuity for a continuous action, are in
`TauCeti/RepresentationTheory/Continuous/LpKoopman.lean`. These files work with measurable sets and with actions on points. The point
realisation, the group of the automorphisms modulo null sets with its weak topology, the theorems that the groups are Polish, the spaces of
actions, and compact vectors have no links here.
