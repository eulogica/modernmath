(sec-measure-preserving-classification)=
# Classification of measure-preserving actions

Ergodic theory classifies the maps that preserve a probability measure, and the measure-preserving actions of groups, up to isomorphism,
which is also called conjugacy, and up to coarser relations such as orbit equivalence. For some classes there are concrete invariants. For
example, the rotations of the circle by two irrational angles $\alpha$ and $\beta$, measured in full turns, are isomorphic if and only if
$\alpha+\beta$ or $\alpha-\beta$ is an integer, since the eigenvalues decide this for all ergodic maps with discrete spectrum. In the same
way the entropy decides whether two Bernoulli shifts are isomorphic. For all ergodic maps together no invariants of this kind exist:
isomorphism is not a Borel relation, and it admits no classification by countable structures.

This page contains, as its main results, the Halmos–von Neumann theorem that an ergodic automorphism with discrete spectrum is determined up
to isomorphism by its eigenvalues and is isomorphic to a rotation of a compact abelian group ({prf:ref}`thm-halmos-von-neumann`); the
theorem that isomorphism of these automorphisms is Borel bireducible with the relation $=^+$ of equality of countable sets of points of
$2^{\mathbb{N}}$ ({prf:ref}`thm-jump-and-discrete-spectrum`); the theorem that isomorphism of all ergodic automorphisms does not admit
classification by countable structures ({prf:ref}`thm-conjugacy-of-ergodic-automorphisms-not-classifiable`); and the theorem that conjugacy
of the free ergodic actions is not a Borel relation for the group of the integers and for all nonamenable countable groups
({prf:ref}`thm-conjugacy-not-borel`).

It also contains the definition of the spaces of actions, of conjugacy, and of orbit equivalence ({prf:ref}`def-pmp-actions`), with a lemma
on ergodic actions on atomless spaces ({prf:ref}`lem-ergodic-actions-on-atomless-spaces`); the isomorphism theorem for Bernoulli shifts
({prf:ref}`thm-ornstein`); the definition of discrete spectrum ({prf:ref}`def-discrete-spectrum`), a lemma on rotations of compact abelian
groups ({prf:ref}`lem-rotations-of-compact-abelian-groups`), and a comparison with Riemann surfaces ({prf:ref}`rem-halmos-von-neumann`);
weak isomorphism ({prf:ref}`def-weak-isomorphism`), its first properties ({prf:ref}`prop-properties-of-weak-isomorphism`), and the statement
that it does not imply isomorphism ({prf:ref}`thm-weakly-isomorphic-and-not-isomorphic`); the turbulence of the conjugation action on the
ergodic automorphisms ({prf:ref}`thm-conjugacy-of-ergodic-automorphisms-is-turbulent`); the coding of trees by ergodic automorphisms
({prf:ref}`thm-tree-of-ergodic-automorphisms`) and its consequence for the automorphisms that are isomorphic to their inverses
({prf:ref}`cor-automorphisms-isomorphic-to-their-inverses`); the theorem that orbit equivalence is not a Borel relation for nonamenable
groups ({prf:ref}`thm-orbit-equivalence-not-borel`), with a remark on the number of the classes ({prf:ref}`rem-orbit-equivalence-history`);
and a remark on Kakutani equivalence ({prf:ref}`rem-kakutani`).

**Conventions.** A standard probability space $(X,\mu)$ and the group $\operatorname{Aut}(X,\mu)$ of its automorphisms, with the weak
topology, are defined as in {prf:ref}`def-automorphism-group-of-a-probability-space`. Points of positive measure are allowed, unless the
measure is said to be atomless. An element of $\operatorname{Aut}(X,\mu)$ is a class of maps that are equal almost everywhere, and we say
that it is ergodic, or has another property of measure-preserving maps, if the maps that represent it have the property. Two automorphisms
$T$ and $S$, possibly of different spaces, are called *isomorphic* if maps that represent them are isomorphic modulo null sets
({prf:ref}`def-isomorphism-modulo-null-sets`). By {prf:ref}`prop-conjugation-of-automorphisms`(2) this does not depend on the maps, and two
elements of $\operatorname{Aut}(X,\mu)$ are isomorphic if and only if they are conjugate in this group. The set of the ergodic automorphisms
is $\operatorname{Erg}(X,\mu)$. It is a $G_\delta$ subset of $\operatorname{Aut}(X,\mu)$, and so a Polish space
({prf:ref}`prop-ergodic-automorphisms-form-a-gdelta-set`).

The space $L^2(\mu)$ is complex. The eigenvalues of a measure-preserving map $T$ of a probability space are its eigenvalues on $L^2(\mu)$,
that is, the numbers $\lambda\in\mathbb{C}$ with $f\circ T=\lambda f$ for some $f\neq0$ in $L^2(\mu)$. They belong to the multiplicative
group $\mathbb{S}=\{z\in\mathbb{C}:|z|=1\}$ ({prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`(1)). A *complete analytic* set is a
$\boldsymbol{\Sigma}^1_1$-complete set in the sense of {prf:ref}`def-complete-set`. An equivalence relation is called Borel, analytic, or
complete analytic if the set of the pairs of equivalent points is.

(sec-mpc-spaces-of-actions)=
## Spaces of actions

:::{prf:definition} Spaces of measure-preserving actions
:label: def-pmp-actions

Let $(X,\mu)$ be a standard probability space whose measure is atomless, and let $\Gamma$ and $\Lambda$ be countable groups.

1. A *measure-preserving action* of $\Gamma$ on $(X,\mu)$, or *pmp action*, is an action by Borel maps that preserve $\mu$. Two actions are
   identified if every element of $\Gamma$ acts by the same map almost everywhere. So the pmp actions of $\Gamma$ are the elements of the
   Polish space $\operatorname{Act}_\Gamma(X,\mu)$ of the homomorphisms $\Gamma\to\operatorname{Aut}(X,\mu)$
   ({prf:ref}`prop-space-of-actions-of-a-countable-group`(1) and (2)).
1. A pmp action is *ergodic* if every invariant measurable set is null or conull, and *free* if for every $g\in\Gamma$ with $g\neq1$ the set
   of the points fixed by $g$ is null. The set of the free ergodic pmp actions, with the subspace topology, is denoted by
   $\mathrm{FE}_\Gamma(X,\mu)\subseteq\operatorname{Act}_\Gamma(X,\mu)$.
1. Two pmp actions of $\Gamma$ on $(X,\mu)$ are *conjugate* if there is a Borel isomorphism $\theta\colon X\to X$ that preserves $\mu$ and
   satisfies $\theta(gx)=g\theta(x)$ for every $g\in\Gamma$ and almost every $x\in X$, where the first action is used on the left side and
   the second one on the right side.
1. A pmp action of $\Gamma$ and a pmp action of $\Lambda$ on $(X,\mu)$ are *orbit equivalent* if there is a Borel isomorphism $\theta\colon
   X\to X$ that preserves $\mu$ and satisfies $\theta(\Gamma x)=\Lambda\theta(x)$ for almost every $x\in X$.
:::

The interval $[0,1]$ with Lebesgue measure is an example of such a space, and every other one is isomorphic to it
({prf:ref}`thm-atomless-measures-on-standard-borel-spaces`). {prf:ref}`def-ergodic-action` of ergodic actions uses sets that are invariant
up to null sets. Since $\Gamma$ is countable, every such set is equal almost everywhere to an invariant one
({prf:ref}`cor-ergodicity-and-invariant-sets-for-actions`), and so (2) agrees with it. The set $\mathrm{FE}_\Gamma(X,\mu)$ is a $G_\delta$
subset of $\operatorname{Act}_\Gamma(X,\mu)$, and so it is a Polish space ({prf:ref}`prop-free-and-ergodic-actions-g-delta`). Two pmp
actions are conjugate if and only if they are isomorphic modulo null sets in the sense of {prf:ref}`def-isomorphism-of-actions`, by
{prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms` for the identity maps. So the conjugacy classes in
$\operatorname{Act}_\Gamma(X,\mu)$ and in $\mathrm{FE}_\Gamma(X,\mu)$ are the orbits of the Polish group $\operatorname{Aut}(X,\mu)$, which
acts by conjugation ({prf:ref}`prop-space-of-actions-of-a-countable-group`(3)), and conjugacy is an analytic relation
({prf:ref}`prop-conjugacy-is-analytic`). Conjugate actions are orbit equivalent.

:::{prf:lemma} Ergodic actions on atomless spaces
:label: lem-ergodic-actions-on-atomless-spaces

Let $(X,\mu)$ be a standard probability space whose measure is atomless.

1. A finite group has no ergodic pmp action on $(X,\mu)$.
1. The map $\alpha\mapsto\alpha(1)$ is a homeomorphism of the space $\mathrm{FE}_{\mathbb{Z}}(X,\mu)$ onto the space
   $\operatorname{Erg}(X,\mu)$, and two elements $\alpha$ and $\beta$ of $\mathrm{FE}_{\mathbb{Z}}(X,\mu)$ are conjugate if and only if the
   automorphisms $\alpha(1)$ and $\beta(1)$ are isomorphic modulo null sets.
:::

:::{prf:proof}
(1) Let a group with $n$ elements act on $(X,\mu)$. By {prf:ref}`cor-atomless-partitions`(1) there is a measurable set $A$ with
$\mu(A)=\frac1{2n}$. The union $B$ of the sets $gA$ is invariant, and $\frac1{2n}\leq\mu(B)\leq\frac12$. So the action is not ergodic.

(2) An element $\alpha$ of $\operatorname{Act}_{\mathbb{Z}}(X,\mu)$ satisfies $\alpha(n)=\alpha(1)^n$ for every $n\in\mathbb{Z}$. So the map
$\alpha\mapsto\alpha(1)$ is a continuous bijection from $\operatorname{Act}_{\mathbb{Z}}(X,\mu)$ onto $\operatorname{Aut}(X,\mu)$, and its
inverse $T\mapsto(T^n)_{n\in\mathbb{Z}}$ is continuous, since $\operatorname{Aut}(X,\mu)$ is a topological group. A measurable set that is
almost invariant under $\alpha(1)$ is almost invariant under all its powers, and so $\alpha$ is ergodic if and only if $\alpha(1)$ is. If
$S\in\operatorname{Aut}(X,\mu)$ satisfies $S\alpha(1)S^{-1}=\beta(1)$, then $S\alpha(n)S^{-1}=\beta(n)$ for every $n$. So the statement on
conjugacy follows from {prf:ref}`prop-conjugation-of-automorphisms`(2) and {prf:ref}`prop-space-of-actions-of-a-countable-group`(3), and
from {prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`.

It remains to show that every ergodic $\alpha$ is free. Let $\mathbb{Z}$ act on $X$ by Borel maps that represent the automorphisms
$\alpha(n)$. Let $n\geq1$, and let $F$ be the set of the points of $X$ that are fixed by $n$. It is also the set of the points fixed by
$-n$, and it is invariant, because $\mathbb{Z}$ is abelian. Suppose that $F$ is not null. Then it is conull, since $\alpha$ is ergodic. So
$\alpha(n)$ is the identity, and $\alpha$ defines a homomorphism $\mathbb{Z}/n\mathbb{Z}\to\operatorname{Aut}(X,\mu)$ with the same almost
invariant sets. This is an ergodic pmp action of a finite group, which contradicts (1).
:::

In particular $\mathrm{FE}_\Gamma(X,\mu)$ is empty for every finite group $\Gamma$. If $\Gamma$ is countably infinite, then
$\mathrm{FE}_\Gamma(X,\mu)$ is not empty. For the Bernoulli action of $\Gamma$ on $[0,1]^\Gamma$ is ergodic
({prf:ref}`thm-bernoulli-actions-are-mixing`), and it is free, because for $g\neq1$ almost every $x\in[0,1]^\Gamma$ satisfies $x_1\neq
x_{g^{-1}}$.

(sec-mpc-bernoulli-shifts)=
## Bernoulli shifts

Let $(A,\nu)$ be a probability space. The number

$$
H(A,\nu)=\sup_\eta H_\nu(\eta)\in[0,\infty] ,
$$

where $\eta$ runs through the finite partitions of $A$ into measurable sets and $H_\nu(\eta)$ is the entropy of $\eta$
({prf:ref}`def-entropy-of-a-partition`), is called the *Shannon entropy* of $(A,\nu)$. It is the entropy of the Bernoulli shifts of
$A^{\mathbb{N}}$ and $A^{\mathbb{Z}}$ ({prf:ref}`thm-entropy-of-bernoulli-shifts-with-arbitrary-base`). If $A$ is countable and
$p_a=\nu(\{a\})$, then it is $-\sum_ap_a\log p_a$ ({prf:ref}`thm-entropy-of-bernoulli-shifts`). If $A$ is a standard Borel space and $\nu$
is not concentrated on a countable set, then it is $\infty$: the points of measure $0$ form a set of some measure $c>0$, on which $\nu$ is
atomless, and which is the union of $n$ disjoint sets of measure $c/n$ for every $n\geq1$ ({prf:ref}`cor-atomless-partitions`), so that
$H(A,\nu)\geq c\log(n/c)$.

:::{prf:theorem} Ornstein isomorphism theorem
:label: thm-ornstein

Let $(A,\nu)$ and $(B,\kappa)$ be standard probability spaces, and let

$$
H(A,\nu)=\sup_\eta H_\nu(\eta)\qquad\text{and}\qquad H(B,\kappa)=\sup_\eta H_\kappa(\eta) ,
$$

where $\eta$ runs through the finite partitions of $A$, respectively of $B$, into measurable sets.

1. The two-sided Bernoulli shifts with the bases $(A,\nu)$ and $(B,\kappa)$ are isomorphic modulo null sets if and only if
   $H(A,\nu)=H(B,\kappa)$.
1. Let $\Gamma$ be a countably infinite group. If $H(A,\nu)=H(B,\kappa)$, then the Bernoulli actions of $\Gamma$ with the bases $(A,\nu)$
   and $(B,\kappa)$ are isomorphic modulo null sets.
1. Let $\Gamma$ be a countably infinite group that is sofic. This means that there are integers $d_i\geq1$ and maps
   $\sigma_i\colon\Gamma\to\operatorname{Sym}(d_i)$ into the symmetric groups, for $i\in\mathbb{N}$, such that for all $s,t\in\Gamma$ the
   proportion of the points $v\in\{1,\dots,d_i\}$ with $\sigma_i(st)v=\sigma_i(s)\sigma_i(t)v$ converges to $1$ as $i\to\infty$, and for all
   $s\neq t$ the proportion of the points $v$ with $\sigma_i(s)v\neq\sigma_i(t)v$ converges to $1$ as well. If the Bernoulli actions of
   $\Gamma$ with the bases $(A,\nu)$ and $(B,\kappa)$ are isomorphic modulo null sets, then $H(A,\nu)=H(B,\kappa)$.
:::

The theorem is stated here without proof, except that one half of (1) is contained in other pages: the entropy of a measure-preserving map
({prf:ref}`def-kolmogorov-sinai-entropy`) is the same for isomorphic maps ({prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`). In
(3) this invariant is replaced by an entropy that is defined for actions of sofic groups. So the Bernoulli actions of a countably infinite
sofic group are classified up to isomorphism by the Shannon entropy of the base. For other groups the theorem gives only one direction.

The group $\mathbb{Z}$ is sofic, as the maps $\sigma_i(s)v=v+s$ modulo $i+1$ show. For every countably infinite sofic group $\Gamma$,
isomorphism of the Bernoulli actions of $\Gamma$ with standard Borel bases is smooth ({prf:ref}`def-smooth`). Every standard Borel space is
isomorphic to a Borel subset of $[0,1]$, and so it is enough to consider the bases $([0,1],\nu)$, where $\nu$ runs through the standard
Borel space of the probability measures on $[0,1]$. By {prf:ref}`prop-partitions-in-an-algebra` it is enough to take the supremum of the
numbers $H_\nu(\eta)$ over the countably many partitions $\eta$ into finite unions of intervals with rational end points, open, closed, or
half-open, where a point counts as a closed interval. Each number $H_\nu(\eta)$ is a Borel function of $\nu$. So $H([0,1],\nu)$ is a Borel
function of $\nu$ with values in $[0,\infty]$, and two of these actions are isomorphic if and only if it has the same value for both.

(sec-mpc-discrete-spectrum)=
## Discrete spectrum

:::{prf:definition} Discrete spectrum
:label: def-discrete-spectrum

Let $T\colon X\to X$ be a measurable map that preserves a probability measure $\mu$ on $X$. It has *discrete spectrum* if the linear span of
the eigenfunctions of $T$ in $L^2(\mu)$ is dense in $L^2(\mu)$.
:::

An irrational rotation of the circle has discrete spectrum, because the functions $x\mapsto e^{2\pi inx}$ with $n\in\mathbb{Z}$ are
eigenfunctions and form an orthonormal basis ({prf:ref}`ex-eigenvalues-on-the-circle`(1)). A weakly mixing map $T$ does not have discrete
spectrum, unless $\mu$ takes only the values $0$ and $1$, since only the constant functions are eigenfunctions
({prf:ref}`cor-eigenvalues-of-weakly-mixing-maps`). The next lemma generalises the example of the circle.

:::{prf:lemma} Rotations of compact abelian groups
:label: lem-rotations-of-compact-abelian-groups

Let $K$ be a compact metrizable abelian group, written multiplicatively, let $m$ be the Haar measure on $K$ with $m(K)=1$, and let $D$ be a
countable group, under pointwise multiplication, of continuous homomorphisms $K\to\mathbb{S}=\{z\in\mathbb{C}:|z|=1\}$. Suppose that $D$
separates the points of $K$. Let $a\in K$, and let $R\colon K\to K$ be the rotation $R(x)=ax$.

1. The pair $(K,m)$ is a standard probability space, and $m$ is atomless if $K$ is infinite. The linear span of $D$ is dense in
   $C(K,\mathbb{C})$ for the supremum norm, and $D$ is an orthonormal basis of $L^2(m)$.
1. The map $R$ represents an automorphism of $(K,m)$ with discrete spectrum. Its eigenvalues are the numbers $\chi(a)$ with $\chi\in D$.
1. The map $R$ is ergodic if and only if $\chi(a)\neq1$ for every $\chi\in D$ other than the constant function $1$.
:::

:::{prf:proof}
(1) A compact metrizable space is Polish ({prf:ref}`thm-compact-metric-spaces`). If $K$ is infinite, then it is not discrete, because a
compact discrete space is finite. So $m(\{e\})=0$ by {prf:ref}`prop-haar-measure-properties`(3), all points have measure $0$ by invariance,
and $m$ is atomless by {prf:ref}`prop-atoms-of-measures`(3).

Let $\chi\in D$ be different from the constant function $1$, and let $b\in K$ with $\chi(b)\neq1$. Since $m$ is invariant,

$$
\int\chi\,dm=\int\chi(bx)\,dm(x)=\chi(b)\int\chi\,dm ,
$$

and so $\int\chi\,dm=0$. If $\chi$ and $\psi$ are different elements of $D$, then $\chi\overline\psi=\chi\psi^{-1}$ is an element of $D$
other than $1$, and $\langle\chi,\psi\rangle=\int\chi\overline\psi\,dm=0$. Moreover $\|\chi\|_2=1$. So $D$ is an orthonormal family. The
linear span of $D$ is a subalgebra of $C(K,\mathbb{C})$, since $D$ is closed under products. It is self-adjoint, since
$\overline\chi=\chi^{-1}$, it contains the constant functions, and it separates the points of $K$. By the Stone–Weierstrass theorem
({prf:ref}`thm-stone-weierstrass-complex`) it is dense in $C(K,\mathbb{C})$ for the supremum norm, and hence also for the norm of $L^2(m)$.
As $C(K,\mathbb{C})$ is dense in $L^2(m)$ ({prf:ref}`thm-density-continuous-functions`(1) and (3)), $D$ is an orthonormal basis.

(2) The map $R$ is a homeomorphism that preserves $m$. We have $\chi\circ R=\chi(a)\chi$ for every $\chi\in D$. So the elements of $D$ are
eigenfunctions of $R$, and $R$ has discrete spectrum by (1). Let $f$ be an eigenfunction of $R$ in $L^2(m)$ for $c$. Since $D$ is an
orthonormal basis and $f\neq0$, there is $\chi\in D$ with $\langle f,\chi\rangle\neq0$ ({prf:ref}`thm-orthonormal-basis-characterisation`).
Eigenfunctions for different eigenvalues are orthogonal ({prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`(3)), and so $c=\chi(a)$.

(3) Suppose that $\chi(a)\neq1$ for every $\chi\neq1$ in $D$, and let $f\in L^2(m)$ with $f\circ R=f$. Then $\langle f,\chi\rangle=0$ for
every $\chi\neq1$ in $D$ by the same proposition, and so $f=\langle f,1\rangle1$ is constant. Hence $R$ is ergodic
({prf:ref}`thm-ergodicity-and-invariant-functions`(3) for $p=2$). Conversely, let $\chi\neq1$ be an element of $D$ with $\chi(a)=1$. Then
$\chi\circ R=\chi$. The function $\chi$ is orthogonal to the constant functions and has norm $1$, and so it is not constant almost
everywhere. Hence $R$ is not ergodic ({prf:ref}`thm-ergodicity-and-invariant-functions`(1) for $Z=\mathbb{C}$).
:::

The following theorem says that all ergodic automorphisms with discrete spectrum arise in this way. The compact group can be read off from
the eigenvalues.

:::{prf:theorem} Halmos–von Neumann theorem
:label: thm-halmos-von-neumann

Let $\mathbb{S}=\{z\in\mathbb{C}:|z|=1\}$. For a countable subgroup $\Lambda$ of $\mathbb{S}$ let $K_\Lambda$ be the group of the
homomorphisms $\chi\colon\Lambda\to\mathbb{S}$, with pointwise multiplication and the topology of pointwise convergence, and let
$R_\Lambda\colon K_\Lambda\to K_\Lambda$ be the map with $(R_\Lambda\chi)(\lambda)=\lambda\chi(\lambda)$ for $\chi\in K_\Lambda$ and
$\lambda\in\Lambda$.

1. The group $K_\Lambda$ is a compact metrizable abelian group. Let $m_\Lambda$ be its Haar measure with $m_\Lambda(K_\Lambda)=1$. The map
   $R_\Lambda$ represents an ergodic automorphism of $(K_\Lambda,m_\Lambda)$ with discrete spectrum, and $\Lambda$ is the set of its
   eigenvalues.
1. Let $T$ be an ergodic automorphism with discrete spectrum of a standard probability space. The eigenvalues of $T$ form a countable
   subgroup $\Lambda$ of $\mathbb{S}$, and $T$ is isomorphic modulo null sets to $R_\Lambda$.
1. Two ergodic automorphisms with discrete spectrum of standard probability spaces are isomorphic modulo null sets if and only if they have
   the same eigenvalues.
:::

:::{prf:proof}
(1) The product $\mathbb{S}^\Lambda$ is compact ({prf:ref}`thm-tychonoff`) and metrizable ({prf:ref}`prop-countable-product-metric`(2)), and
$K_\Lambda$ is the closed subset that is defined by the equations $\chi(\lambda\kappa)=\chi(\lambda)\chi(\kappa)$. So $K_\Lambda$ is compact
and metrizable, and it is a topological group, since the operations are continuous in every coordinate. For $\lambda\in\Lambda$ let
$\varepsilon_\lambda\colon K_\Lambda\to\mathbb{S}$, $\varepsilon_\lambda(\chi)=\chi(\lambda)$. These functions are continuous homomorphisms
with $\varepsilon_\lambda\varepsilon_\kappa=\varepsilon_{\lambda\kappa}$, and so they form a countable group $D$. It separates the points of
$K_\Lambda$. Let $\iota\in K_\Lambda$ be the inclusion of $\Lambda$ into $\mathbb{S}$. Then $R_\Lambda(\chi)=\iota\chi$ and
$\varepsilon_\lambda(\iota)=\lambda$. By {prf:ref}`lem-rotations-of-compact-abelian-groups`(2) the map $R_\Lambda$ represents an
automorphism with discrete spectrum, and its set of eigenvalues is $\Lambda$. If $\varepsilon_\lambda$ is not the constant function $1$,
then $\lambda\neq1$, and so $\varepsilon_\lambda(\iota)\neq1$. By {prf:ref}`lem-rotations-of-compact-abelian-groups`(3) the map $R_\Lambda$
is ergodic.

(2) Let $T\colon X\to X$ represent the automorphism, let $\mu$ be the measure on $X$, and let $\Lambda$ be the set of the eigenvalues. It is
a subgroup of $\mathbb{S}$ by {prf:ref}`thm-group-of-eigenvalues`. The space $L^2(\mu)$ is separable, because the Borel sets of $X$ are
countably generated ({prf:ref}`prop-countably-generated` and {prf:ref}`prop-separability-lebesgue-spaces`(1)). So $\Lambda$ is countable
({prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`(3)).

*Multiplicative eigenfunctions.* Let $E$ be the set of the classes, modulo equality almost everywhere, of the measurable functions $f\colon
X\to\mathbb{S}$ for which there is $\lambda\in\Lambda$ with $f\circ T=\lambda f$ almost everywhere. It is an abelian group under
multiplication, and $f\mapsto\lambda$ is a homomorphism from $E$ to $\Lambda$. It is surjective: the absolute value of an eigenfunction $h$
for $\lambda$ is equal almost everywhere to a number $r>0$ ({prf:ref}`thm-eigenfunctions-of-ergodic-maps`(1)), and $h/r$ is equal almost
everywhere to a function that belongs to $E$. Its kernel is the group $\mathbb{S}$ of the constant functions with values in $\mathbb{S}$,
because $T$ is ergodic ({prf:ref}`thm-ergodicity-and-invariant-functions`(1)).

We claim that there is a homomorphism $r\colon E\to\mathbb{S}$ with $r(c)=c$ for all constants $c\in\mathbb{S}$. Let $g_1,g_2,\dots$ be
elements of $E$ whose images are all the elements of $\Lambda$, let $E_0=\mathbb{S}$, and let $E_n$ be the subgroup of $E$ that is generated
by $E_{n-1}$ and $g_n$. Every element of $E$ is a constant multiple of some $g_n$, and so $E$ is the union of the groups $E_n$. Let $r$ be
the identity on $E_0$, and suppose that $r$ is defined on $E_{n-1}$. If no power $g_n^k$ with $k\geq1$ belongs to $E_{n-1}$, let $z=1$.
Otherwise let $k\geq1$ be the smallest number with $g_n^k\in E_{n-1}$, and let $z\in\mathbb{S}$ with $z^k=r(g_n^k)$. We put
$r(ug_n^j)=r(u)z^j$ for $u\in E_{n-1}$ and $j\in\mathbb{Z}$. This is well defined: if $ug_n^j=u'g_n^{j'}$ with $j\neq j'$, then
$g_n^{j-j'}=u'u^{-1}\in E_{n-1}$, so that we are in the second case, $k$ divides $j-j'$, and $r(u')r(u)^{-1}=r(g_n^k)^{(j-j')/k}=z^{j-j'}$.
It is a homomorphism on $E_n$ that extends the given one. This proves the claim.

For $\lambda\in\Lambda$ let $g\in E$ be an element with the image $\lambda$, and let $f_\lambda=r(g)^{-1}g$. This is the only element of $E$
with the image $\lambda$ and $r(f_\lambda)=1$, because two elements with the same image differ by a constant factor. Therefore $f_\lambda
f_\kappa=f_{\lambda\kappa}$ for all $\lambda,\kappa\in\Lambda$, and $f_1=1$.

*The factor map.* We choose Borel functions $f_\lambda\colon X\to\mathbb{S}$ that represent these classes. Let $N$ be the set of the points
$x$ with $f_\lambda(x)f_\kappa(x)\neq f_{\lambda\kappa}(x)$ for some $\lambda,\kappa\in\Lambda$. It is a null set, as $\Lambda$ is
countable. Let $\varphi\colon X\to K_\Lambda$ be the map with $\varphi(x)(\lambda)=f_\lambda(x)$ for $x\notin N$, and let $\varphi(x)$ be
the constant homomorphism $1$ for $x\in N$. It is a Borel map, since all its coordinates are Borel functions. For almost every $x$ we have
$x\notin N$, $T(x)\notin N$, and $f_\lambda(T(x))=\lambda f_\lambda(x)$ for every $\lambda\in\Lambda$, and hence
$\varphi(T(x))=R_\Lambda(\varphi(x))$.

We show that $\varphi_*\mu=m_\Lambda$. Let $\lambda\in\Lambda$ with $\lambda\neq1$. Then $\int\varepsilon_\lambda\,d\varphi_*\mu=\int
f_\lambda\,d\mu=\langle f_\lambda,f_1\rangle=0$, because eigenfunctions for different eigenvalues are orthogonal. For the same reason
$\int\varepsilon_\lambda\,dm_\Lambda=0$, since $\varepsilon_\lambda$ is an eigenfunction of $R_\Lambda$ for $\lambda$. For $\lambda=1$ both
integrals are $1$. So the two measures give the same integral to every function in the linear span of the functions $\varepsilon_\lambda$.
This span is dense in $C(K_\Lambda,\mathbb{C})$ for the supremum norm ({prf:ref}`lem-rotations-of-compact-abelian-groups`(1)), and so they
give the same integral to every continuous function. They are equal by {prf:ref}`thm-measures-determined-by-continuous-functions`(1). Hence
$\varphi$ is a factor map from $T$ to $R_\Lambda$.

*The factor map is an isomorphism.* The map $J\colon L^2(m_\Lambda)\to L^2(\mu)$, $Jg=g\circ\varphi$, is a linear isometry
({prf:ref}`thm-koopman-operators-of-factors`(1)), and so its range is a closed subspace. The range contains $f_\lambda=J\varepsilon_\lambda$
for every $\lambda\in\Lambda$. By {prf:ref}`thm-eigenfunctions-of-ergodic-maps`(2) every eigenfunction of $T$ in $L^2(\mu)$ is a multiple of
some $f_\lambda$. Since $T$ has discrete spectrum, $J$ is surjective. Let $A\subseteq X$ be a measurable set. There is a Borel function $g$
on $K_\Lambda$ with $g\circ\varphi=1_A$ almost everywhere, and for the Borel set $B=\{y\in K_\Lambda:g(y)=1\}$ we have $\varphi^{-1}(B)=A$
almost everywhere. By {prf:ref}`thm-factor-maps-that-are-isomorphisms` the maps $T$ and $R_\Lambda$ are isomorphic modulo null sets.

(3) Isomorphic maps have the same eigenvalues ({prf:ref}`thm-koopman-operators-of-isomorphic-maps`(1)). Conversely, if two automorphisms as
in (3) have the same set $\Lambda$ of eigenvalues, then both of them are isomorphic to $R_\Lambda$ by (2), and hence they are isomorphic to
each other ({prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`).
:::

For example, the eigenvalues of the rotation of the circle by an irrational angle $\alpha$ are the numbers $e^{2\pi in\alpha}$ with
$n\in\mathbb{Z}$. They form an infinite cyclic group, whose only generators are $e^{2\pi i\alpha}$ and $e^{-2\pi i\alpha}$. So the rotations
by two irrational angles $\alpha$ and $\beta$ are isomorphic modulo null sets if and only if $\alpha-\beta$ or $\alpha+\beta$ is an integer.
The inverse of an automorphism $T$ has the same eigenfunctions as $T$, and its eigenvalues are the inverses of those of $T$. Hence every
ergodic automorphism with discrete spectrum of a standard probability space is isomorphic to its inverse. For ergodic automorphisms in
general this is false, and it is not even a Borel property of the automorphism ({prf:ref}`cor-automorphisms-isomorphic-to-their-inverses`).

:::{prf:remark} Countable sets as invariants
:label: rem-halmos-von-neumann

By {prf:ref}`thm-halmos-von-neumann`(3) the ergodic automorphisms with discrete spectrum of standard probability spaces are classified up to
isomorphism by the countable subsets of $\mathbb{C}$ that are formed by their eigenvalues. Compare the classification of Riemann surfaces by
countable subsets of $\mathbb{C}$ ({prf:ref}`thm-riemann-countable-invariants`): in both cases the invariant is a countable set of points
rather than a single point.
:::

A countable set can be given by a sequence that enumerates it, but it has many enumerations. The relation $=^+$ of {prf:ref}`def-jump` takes
this into account: two sequences of points of $2^{\mathbb{N}}$ are equivalent if they enumerate the same set.

:::{prf:theorem} Complexity of isomorphism for discrete spectrum
:label: thm-jump-and-discrete-spectrum

Let $(X,\mu)$ be a standard probability space whose measure is atomless, and let
$\operatorname{DS}(X,\mu)\subseteq\operatorname{Aut}(X,\mu)$ be the set of the ergodic automorphisms with discrete spectrum.

1. There are Borel maps $h_n\colon\operatorname{Aut}(X,\mu)\to\mathbb{C}$, for $n\in\mathbb{N}$, such that $\{h_n(T):n\in\mathbb{N}\}$ is
   the set of the eigenvalues of $T$ for every $T\in\operatorname{Aut}(X,\mu)$. The set $\operatorname{DS}(X,\mu)$ is a Borel subset of
   $\operatorname{Aut}(X,\mu)$.
1. Isomorphism modulo null sets on $\operatorname{DS}(X,\mu)$ is Borel bireducible with $=^+$. In particular it is a Borel equivalence
   relation, it admits classification by countable structures, and it is not smooth.
:::

:::{prf:proof}
Let $\mathbb{S}=\{z\in\mathbb{C}:|z|=1\}$.

(1) The space $L^2(\mu)$ is separable ({prf:ref}`prop-countably-generated` and {prf:ref}`prop-separability-lebesgue-spaces`(1)). Let
$(f_j)_{j\in\mathbb{N}}$ be a dense sequence in it. For $T\in\operatorname{Aut}(X,\mu)$ and $\lambda\in\mathbb{S}$ let $P^T_\lambda$ be the
orthogonal projection of $L^2(\mu)$ onto the closed subspace of the functions $g$ with $g\circ T=\lambda g$. By
{prf:ref}`prop-averages-with-a-factor`

$$
\Phi_j(T,\lambda)=\|P^T_\lambda f_j\|_2^2=\langle P^T_\lambda f_j,f_j\rangle
=\lim_{n\to\infty}\frac1n\sum_{k=0}^{n-1}\lambda^{-k}\langle f_j\circ T^k,f_j\rangle .
$$

The map $T\mapsto f_j\circ T^k$ from $\operatorname{Aut}(X,\mu)$ to $L^2(\mu)$ is continuous ({prf:ref}`thm-automorphism-group-is-polish`(2)
and {prf:ref}`prop-weak-topology-on-automorphisms`(3)). So $\Phi_j$ is the limit of a sequence of continuous functions on
$\operatorname{Aut}(X,\mu)\times\mathbb{S}$, and it is a Borel function ({prf:ref}`lem-limits-of-measurable-maps`).

A number $\lambda\in\mathbb{S}$ is an eigenvalue of $T$ if and only if $P^T_\lambda\neq0$, that is, if and only if $\Phi_j(T,\lambda)>0$ for
some $j$. Hence the set

$$
\mathcal{E}=\{(T,\lambda)\in\operatorname{Aut}(X,\mu)\times\mathbb{S}:\lambda\text{ is an eigenvalue of }T\}
$$

is Borel. Its sections $\mathcal{E}_T$ are countable ({prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`(3)), and all of them contain
$1$. By the Lusin–Novikov theorem ({prf:ref}`thm-lusin-novikov`) $\mathcal{E}$ is the union of the graphs of Borel functions $g_n$ that are
defined on Borel sets $\mathcal{A}_n\subseteq\operatorname{Aut}(X,\mu)$, for $n\in\mathbb{N}$. Let $h_n(T)=g_n(T)$ for $T\in\mathcal{A}_n$
and $h_n(T)=1$ for the other $T$. These maps have the required property.

The closed subspaces on which the operators $P^T_\lambda$ project are orthogonal to each other for different $\lambda$. So the orthogonal
projection $P^T$ onto the closed linear span of all eigenfunctions of $T$ satisfies $\|P^Tf_j\|_2^2=\sum_\lambda\|P^T_\lambda f_j\|_2^2$,
where $\lambda$ runs through the eigenvalues of $T$ ({prf:ref}`prop-orthogonal-family`). The set $\mathcal{B}_n$ of the $T$ with $h_i(T)\neq
h_n(T)$ for all $i<n$ is Borel, and so

$$
\|P^Tf_j\|_2^2=\sum_{n\in\mathbb{N}}1_{\mathcal{B}_n}(T)\,\Phi_j(T,h_n(T))
$$

is a Borel function of $T$. The map $T$ has discrete spectrum if and only if $P^T$ is the identity, and this holds if and only if
$\|P^Tf_j\|_2=\|f_j\|_2$ for every $j$ ({prf:ref}`prop-orthogonal-projection`(1)). Since the ergodic automorphisms form a $G_\delta$ set
({prf:ref}`prop-ergodic-automorphisms-form-a-gdelta-set`(2)), $\operatorname{DS}(X,\mu)$ is a Borel set.

(2) *The reduction to $=^+$.* The set $\operatorname{DS}(X,\mu)$ is a standard Borel space by (1) and
{prf:ref}`cor-borel-subspace-standard`. We regard the maps $h_n$ as maps into $\mathbb{S}$. Let $\kappa\colon\mathbb{S}\to2^{\mathbb{N}}$ be
a Borel isomorphism ({prf:ref}`thm-isomorphism-theorem`). The map $T\mapsto(\kappa(h_n(T)))_{n\in\mathbb{N}}$ from
$\operatorname{DS}(X,\mu)$ to $(2^{\mathbb{N}})^{\mathbb{N}}$ is Borel. By (1) the images of $T$ and $S$ are equivalent for $=^+$ if and
only if $T$ and $S$ have the same eigenvalues, and by {prf:ref}`thm-halmos-von-neumann`(3) this means that $T$ and $S$ are isomorphic.

*Independent numbers.* For $n\geq1$ let $\mathcal{R}_n\subseteq\mathbb{R}^n$ be the set of the points $(t_1,\dots,t_n)$ for which there are
integers $k_1,\dots,k_n$, not all of them $0$, with $k_1t_1+\dots+k_nt_n\in\mathbb{Z}$. It is the union of countably many affine
hyperplanes. Each of these is closed and has empty interior, and so $\mathcal{R}_n$ is meagre in $\mathbb{R}^n$. By
{prf:ref}`thm-mycielski`, for the space $\mathbb{R}$, there is a homeomorphism $\theta$ from $2^{\mathbb{N}}$ onto a subset of $\mathbb{R}$
with the following property: if $x_1,\dots,x_n$ are pairwise different points of $2^{\mathbb{N}}$ and $k_1,\dots,k_n$ are integers with
$k_1\theta(x_1)+\dots+k_n\theta(x_n)\in\mathbb{Z}$, then $k_1=\dots=k_n=0$.

*The reduction from $=^+$.* Let $K$ be the group $\mathbb{S}^{\mathbb{N}}$. It is compact ({prf:ref}`thm-tychonoff`), metrizable
({prf:ref}`prop-countable-product-metric`(2)), abelian, and infinite. Let $m$ be its Haar measure with $m(K)=1$. For a family
$k=(k_n)_{n\in\mathbb{N}}$ of integers, only finitely many of which are different from $0$, let $\chi_k(u)=\prod_nu_n^{k_n}$ for $u=(u_n)\in
K$. These functions form a countable group $D$ of continuous homomorphisms $K\to\mathbb{S}$, and $D$ separates the points of $K$. Let
$I\subseteq(2^{\mathbb{N}})^{\mathbb{N}}$ be the set of the injective sequences. It is a $G_\delta$ set, and so it is a standard Borel
space. For $x=(x_n)\in I$ let

$$
a(x)=\big(e^{2\pi i\theta(x_n)}\big)_{n\in\mathbb{N}}\in K ,\qquad R_x\colon K\to K,\quad R_x(u)=a(x)u .
$$

We have $\chi_k(a(x))=\exp\big(2\pi i\sum_nk_n\theta(x_n)\big)$. By the choice of $\theta$ this is different from $1$ if $k\neq0$, because
the points $x_n$ are pairwise different. By {prf:ref}`lem-rotations-of-compact-abelian-groups` the map $R_x$ represents an ergodic
automorphism of $(K,m)$ with discrete spectrum, and its eigenvalues are the numbers $\chi_k(a(x))$, that is, the elements of the subgroup
$G_x$ of $\mathbb{S}$ that is generated by the numbers $e^{2\pi i\theta(x_n)}$ with $n\in\mathbb{N}$.

Let $x,y\in I$. We claim that $G_x=G_y$ if and only if $x$ and $y$ enumerate the same set. If they do, then $G_x=G_y$. Conversely, let
$G_x=G_y$, and let $n\in\mathbb{N}$. Since $e^{2\pi i\theta(y_n)}\in G_x$, there is a finite family $k$ of integers with
$\theta(y_n)-\sum_ik_i\theta(x_i)\in\mathbb{Z}$. If $y_n$ were different from all $x_i$, then $y_n$ and the points $x_i$ with $k_i\neq0$
would be pairwise different, and this would contradict the choice of $\theta$, since the coefficient of $\theta(y_n)$ is $1$. So $y_n$
belongs to the set $\{x_i:i\in\mathbb{N}\}$. By symmetry the two sets are equal. Together with {prf:ref}`thm-halmos-von-neumann`(3) the
claim shows that $R_x$ and $R_y$ are isomorphic if and only if $x=^+y$.

The measure $m$ is atomless by {prf:ref}`lem-rotations-of-compact-abelian-groups`(1). By
{prf:ref}`thm-atomless-measures-on-standard-borel-spaces` and {prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`, for the identity
maps, there is a Borel isomorphism $S\colon K\to X$ with $S_*m=\mu$. For $a\in K$ let $\varrho_a\in\operatorname{Aut}(K,m)$ be the class of
the map $u\mapsto au$. The map $a\mapsto\varrho_a$ is continuous ({prf:ref}`prop-homeomorphisms-as-automorphisms`(1)), and so is the map

$$
F\colon I\to\operatorname{Aut}(X,\mu),\qquad F(x)=S\varrho_{a(x)}S^{-1}
$$

({prf:ref}`prop-conjugation-of-automorphisms`(1)). The automorphism $F(x)$ is isomorphic to $R_x$. Hence it is ergodic
({prf:ref}`prop-ergodicity-under-isomorphism`), and it has discrete spectrum, because the unitary operator $V$ of
{prf:ref}`thm-koopman-operators-of-isomorphic-maps` maps the eigenfunctions of one map to those of the other one. So $F$ has values in
$\operatorname{DS}(X,\mu)$, and it reduces the restriction of $=^+$ to $I$ to isomorphism on $\operatorname{DS}(X,\mu)$. Since $=^+$ is
Borel reducible to its restriction to $I$ ({prf:ref}`rem-jump-orbit`), it is Borel reducible to isomorphism on $\operatorname{DS}(X,\mu)$.

*The consequences.* The relation $=^+$ is Borel ({prf:ref}`def-jump`) and admits classification by countable structures
({prf:ref}`rem-jump-orbit`). Both properties pass to every relation that is Borel reducible to it. Moreover
$\mathrm{id}(2^{\mathbb{N}})<_B{=^+}$ by {prf:ref}`thm-jump-increases`. So $=^+$ is not smooth, and no relation to which it is Borel
reducible is smooth.
:::

(sec-mpc-weak-isomorphism)=
## Weak isomorphism

:::{prf:definition} Weak isomorphism
:label: def-weak-isomorphism

Let $T\colon X\to X$ and $S\colon Y\to Y$ be measurable maps that preserve the probability measures $\mu$ on $X$ and $\nu$ on $Y$. They are
*weakly isomorphic* if $S$ is a factor of $T$ and $T$ is a factor of $S$.
:::

For automorphisms of standard probability spaces the pairs of weakly isomorphic automorphisms form an analytic set
({prf:ref}`prop-isomorphism-of-automorphisms-is-analytic`(2)).

:::{prf:proposition} Properties of weak isomorphism
:label: prop-properties-of-weak-isomorphism

The following hold for measurable maps that preserve probability measures.

1. Weak isomorphism is an equivalence relation between these maps, and maps that are isomorphic modulo null sets are weakly isomorphic.
1. Let $T$ and $S$ be weakly isomorphic, for the probability measures $\mu$ and $\nu$. Then $T$ is ergodic if and only if $S$ is ergodic,
   $T$ and $S$ have the same eigenvalues on $L^2(\mu)$ and $L^2(\nu)$, and their entropies $h_\mu(T)$ and $h_\nu(S)$ are equal.
1. Every factor of a map with discrete spectrum has discrete spectrum. If two automorphisms of standard probability spaces are weakly
   isomorphic, and one of them is ergodic and has discrete spectrum, then they are isomorphic modulo null sets.
:::

:::{prf:proof}
(1) The relation is symmetric by definition, and it is reflexive and transitive by {prf:ref}`prop-rules-for-factor-maps`(1). Let $T$ and $S$
be isomorphic modulo null sets. By {prf:ref}`thm-isomorphism-by-almost-inverse-maps` there is a factor map from $T$ to $S$. Since
isomorphism is a symmetric relation ({prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`), there is also a factor map
from $S$ to $T$.

(2) Factors of ergodic maps are ergodic ({prf:ref}`prop-factors-of-ergodic-maps`(1)), the eigenvalues of a factor are eigenvalues of the map
({prf:ref}`thm-koopman-operators-of-factors`(2)), and the entropy of a factor is not greater than that of the map
({prf:ref}`thm-measure-entropy-of-factors`(2)). We use this for the factor $S$ of $T$ and for the factor $T$ of $S$.

(3) Let $\varphi$ be a factor map from $T$ to $S$, let $T$ have discrete spectrum, and let $J\colon L^2(\nu)\to L^2(\mu)$ be the linear
isometry $Jg=g\circ\varphi$. We have $(Jg)\circ T=J(g\circ S)$ for every $g$ ({prf:ref}`thm-koopman-operators-of-factors`(1)). For
$\lambda\in\mathbb{C}$ with $|\lambda|=1$ let $P_\lambda$ and $Q_\lambda$ be the orthogonal projections of $L^2(\mu)$ and $L^2(\nu)$ onto
the closed subspaces of the functions $f$ with $f\circ T=\lambda f$ and of the functions $g$ with $g\circ S=\lambda g$. Let $g\in L^2(\nu)$
be orthogonal to all eigenfunctions of $S$. By {prf:ref}`prop-averages-with-a-factor`, applied to $T$ and to $S$,

$$
P_\lambda Jg=\lim_{n\to\infty}\frac1n\sum_{k=0}^{n-1}\lambda^{-k}(Jg)\circ T^k=J\Big(\lim_{n\to\infty}\frac1n\sum_{k=0}^{n-1}\lambda^{-k}g\circ S^k\Big)
=JQ_\lambda g=0 .
$$

So $Jg$ is orthogonal to all eigenfunctions of $T$, whose eigenvalues have absolute value $1$
({prf:ref}`prop-eigenfunctions-of-measure-preserving-maps`(1)). Since $T$ has discrete spectrum, $Jg=0$, and hence $g=0$. By
{prf:ref}`prop-orthogonal-complement`(4) the linear span of the eigenfunctions of $S$ is dense, that is, $S$ has discrete spectrum.

Let two automorphisms be weakly isomorphic, and let one of them be ergodic with discrete spectrum. By (2) and by what we have proved, the
other one is ergodic and has discrete spectrum as well, and both have the same eigenvalues. So they are isomorphic by
{prf:ref}`thm-halmos-von-neumann`(3).
:::

In the same way, two weakly isomorphic two-sided Bernoulli shifts whose bases are standard probability spaces are isomorphic, since they
have the same entropy ({prf:ref}`thm-ornstein`(1)). In general weak isomorphism does not imply isomorphism.

:::{prf:theorem} Weakly isomorphic automorphisms that are not isomorphic
:label: thm-weakly-isomorphic-and-not-isomorphic

There are a standard probability space $(X,\mu)$ with an atomless measure and two weakly mixing automorphisms of $(X,\mu)$ that are weakly
isomorphic and not isomorphic modulo null sets.
:::

The theorem is stated here without proof. The examples arise from an automorphism $T$ of a standard probability space $(Y,\nu)$ all of whose
joinings with itself are of a trivial form. One of the two automorphisms is the product of infinitely many copies of $T$, which acts on
$Y^{\mathbb{N}}$. The other one is its factor that consists of the measurable sets which are invariant under the exchange of the coordinates
$0$ and $1$. The second automorphism has the first one as a factor: the coordinates with index at least $2$ give a product of infinitely
many copies of $T$.

(sec-mpc-ergodic-automorphisms)=
## Isomorphism of ergodic automorphisms

{prf:ref}`thm-jump-and-discrete-spectrum` says that isomorphism is not very complicated on the ergodic automorphisms with discrete spectrum.
On the set of all ergodic automorphisms it is much more complicated, for two different reasons. The first one is that the orbits of the
conjugation action are spread over the whole space.

:::{prf:theorem} Turbulence of the conjugation action
:label: thm-conjugacy-of-ergodic-automorphisms-is-turbulent

Let $(X,\mu)$ be a standard probability space whose measure is atomless. The action $S\cdot T=STS^{-1}$ of the Polish group
$\operatorname{Aut}(X,\mu)$ on the Polish space $\operatorname{Erg}(X,\mu)$ of the ergodic automorphisms of $(X,\mu)$ is turbulent.
:::

The theorem is stated here without proof. It says in particular that the automorphisms that are isomorphic to a given ergodic automorphism
form a dense and meagre subset of $\operatorname{Erg}(X,\mu)$ ({prf:ref}`def-turbulent`).

:::{prf:theorem} Ergodic automorphisms are not classifiable by countable structures
:label: thm-conjugacy-of-ergodic-automorphisms-not-classifiable

Let $(X,\mu)$ be a standard probability space whose measure is atomless, and let $\mathcal{C}$ be one of the sets
$\operatorname{Erg}(X,\mu)$ and $\operatorname{Aut}(X,\mu)$. Isomorphism modulo null sets on $\mathcal{C}$ is not Borel reducible to the
orbit equivalence relation of a Polish $S_\infty$-space. In particular it does not admit classification by countable structures.
:::

:::{prf:proof}
The isomorphism relation on $\operatorname{Erg}(X,\mu)$ is the orbit equivalence relation of the conjugation action of
$\operatorname{Aut}(X,\mu)$ ({prf:ref}`prop-conjugation-of-automorphisms`(3)). This action is turbulent by
{prf:ref}`thm-conjugacy-of-ergodic-automorphisms-is-turbulent`, and so both claims for $\mathcal{C}=\operatorname{Erg}(X,\mu)$ follow from
{prf:ref}`thm-hjorth-turbulence`. The set $\operatorname{Erg}(X,\mu)$ is a Borel subset of $\operatorname{Aut}(X,\mu)$. A Borel reduction of
isomorphism on $\operatorname{Aut}(X,\mu)$ to some relation restricts to a Borel reduction of isomorphism on $\operatorname{Erg}(X,\mu)$ to
the same relation. So the claims for $\mathcal{C}=\operatorname{Aut}(X,\mu)$ follow from the first case.
:::

In particular isomorphism of ergodic automorphisms is not Borel reducible to $=^+$, since $=^+$ admits classification by countable
structures ({prf:ref}`rem-jump-orbit`). So by {prf:ref}`thm-jump-and-discrete-spectrum`(2) it is not Borel reducible to isomorphism of the
ergodic automorphisms with discrete spectrum.

The second reason is that one can code a tree on $\mathbb{N}$ in an ergodic automorphism in such a way that every infinite branch of the
tree gives an isomorphism of the automorphism with its inverse. Recall that $\mathrm{Tr}_\infty$ is the Polish space of the trees on
$\mathbb{N}$ of unbounded height ({prf:ref}`def-space-of-trees` and {prf:ref}`prop-properties-of-the-space-of-trees`(3)).

:::{prf:theorem} Trees coded by ergodic automorphisms
:label: thm-tree-of-ergodic-automorphisms

Let $(X,\mu)$ be a standard probability space whose measure is atomless. There is an injective and continuous map
$\mathrm{Tr}_\infty\to\operatorname{Erg}(X,\mu)$, $t\mapsto T_t$, such that the following hold for every tree $t\in\mathrm{Tr}_\infty$:

1. the automorphism $T_t$ is isomorphic modulo null sets to its inverse $T_t^{-1}$ if and only if $t$ has an infinite branch;
1. there is an element of $\operatorname{Aut}(X,\mu)$ that commutes with $T_t$ and is not a power of $T_t$ if and only if $t$ has at least
   two infinite branches.
:::

The theorem is stated here without proof.

:::{prf:corollary} Automorphisms that are isomorphic to their inverses
:label: cor-automorphisms-isomorphic-to-their-inverses

Let $(X,\mu)$ be a standard probability space whose measure is atomless. The set of the ergodic automorphisms $T$ of $(X,\mu)$ that are
isomorphic modulo null sets to $T^{-1}$ is a complete analytic subset of the Polish space $\operatorname{Erg}(X,\mu)$. In particular it is
not a Borel set.
:::

:::{prf:proof}
Let $\mathcal{I}$ be this set. It is the preimage of the analytic set of the pairs of isomorphic automorphisms
({prf:ref}`prop-isomorphism-of-automorphisms-is-analytic`(1)) under the map $T\mapsto(T,T^{-1})$ on $\operatorname{Erg}(X,\mu)$, which is
continuous ({prf:ref}`thm-automorphism-group-is-polish`(2)). So $\mathcal{I}$ is analytic ({prf:ref}`prop-analytic-closure`). By
{prf:ref}`thm-tree-of-ergodic-automorphisms`(1) a tree $t\in\mathrm{Tr}_\infty$ has an infinite branch if and only if $T_t\in\mathcal{I}$,
and $t\mapsto T_t$ is continuous. So the claims follow from {prf:ref}`cor-sets-to-which-ill-founded-trees-reduce`.
:::

(sec-mpc-conjugacy)=
## Conjugacy of free ergodic actions

A countable group is amenable if it carries a finitely additive probability measure, defined on all its subsets, that is invariant under
left translations ({prf:ref}`def-amenable-group`). The group $\mathbb{Z}$ is amenable, and every group that contains the free group $F_2$
with two generators is not. In item (3) of the next theorem a group with domain $\mathbb{N}$ is regarded as the set of the triples
$(a,b,c)\in\mathbb{N}^3$ with $ab=c$, that is, as a point of $2^{\mathbb{N}^3}$.

:::{prf:theorem} Conjugacy is not Borel
:label: thm-conjugacy-not-borel

Let $(X,\mu)$ be a standard probability space whose measure is atomless, and let $\Gamma$ be a countable group. Let
$\mathrm{FWM}_\Gamma(X,\mu)$ be the set of the pmp actions of $\Gamma$ on $(X,\mu)$ that are free and weakly mixing. The spaces
$\mathrm{FWM}_\Gamma(X,\mu)\subseteq\mathrm{FE}_\Gamma(X,\mu)$ are $G_\delta$ subsets of $\operatorname{Act}_\Gamma(X,\mu)$, and so they are
Polish spaces.

1. The pairs of ergodic automorphisms of $(X,\mu)$ that are isomorphic modulo null sets form a complete analytic subset of
   $\operatorname{Erg}(X,\mu)\times\operatorname{Erg}(X,\mu)$. So conjugacy on $\mathrm{FE}_{\mathbb{Z}}(X,\mu)$ is a complete analytic
   relation, and it is not Borel.
1. If $\Gamma$ is not amenable, then conjugacy is not a Borel relation, neither on $\mathrm{FE}_\Gamma(X,\mu)$ nor on
   $\mathrm{FWM}_\Gamma(X,\mu)$.
1. Suppose that $\Gamma$ has a subgroup that is isomorphic to the free group $F_2$. Let $\mathrm{AG}\subseteq2^{\mathbb{N}^3}$ be the Borel
   set of the abelian groups with domain $\mathbb{N}$, given by the graphs of their operations. There is a Borel map from $\mathrm{AG}$ to
   $\mathrm{FWM}_\Gamma(X,\mu)$ that reduces isomorphism of groups to conjugacy of actions. Conjugacy on $\mathrm{FE}_\Gamma(X,\mu)$ and
   conjugacy on $\mathrm{FWM}_\Gamma(X,\mu)$ are complete analytic relations.
:::

Item (2) and the existence of the Borel map in item (3) are given here without proof. In item (1) and in the last sentence of item (3) the
following proof starts from {prf:ref}`thm-tree-of-ergodic-automorphisms` and from this map.

:::{prf:proof}
The free actions, the ergodic actions, and the weakly mixing actions form $G_\delta$ subsets of $\operatorname{Act}_\Gamma(X,\mu)$
({prf:ref}`prop-free-and-ergodic-actions-g-delta` and {prf:ref}`prop-mixing-classes-are-borel`(1)), and weakly mixing actions are ergodic
({prf:ref}`thm-weak-mixing-implies-ergodicity`).

(1) The set $\mathcal{R}$ of the pairs of isomorphic ergodic automorphisms is an analytic subset of
$\operatorname{Erg}(X,\mu)\times\operatorname{Erg}(X,\mu)$ ({prf:ref}`prop-isomorphism-of-automorphisms-is-analytic`(4)). Let $t\mapsto T_t$
be the map of {prf:ref}`thm-tree-of-ergodic-automorphisms`. The inverse of an ergodic automorphism is ergodic, because both have the same
almost invariant sets. So $t\mapsto(T_t,T_t^{-1})$ is a map from $\mathrm{Tr}_\infty$ to
$\operatorname{Erg}(X,\mu)\times\operatorname{Erg}(X,\mu)$, and it is continuous ({prf:ref}`thm-automorphism-group-is-polish`(2)). A tree
$t\in\mathrm{Tr}_\infty$ is ill-founded if and only if $(T_t,T_t^{-1})\in\mathcal{R}$. By
{prf:ref}`cor-sets-to-which-ill-founded-trees-reduce` the set $\mathcal{R}$ is complete analytic and not Borel. By
{prf:ref}`lem-ergodic-actions-on-atomless-spaces`(2) the space $\mathrm{FE}_{\mathbb{Z}}(X,\mu)$ with conjugacy is homeomorphic to
$\operatorname{Erg}(X,\mu)$ with isomorphism.

(3) Let $f\colon\mathrm{AG}\to\mathrm{FWM}_\Gamma(X,\mu)$ be a Borel map as in the statement, let $\mathrm{TFA}\subseteq\mathrm{AG}$ be the
Borel set of the torsion-free groups, and let $M$ be one of the spaces $\mathrm{FWM}_\Gamma(X,\mu)$ and $\mathrm{FE}_\Gamma(X,\mu)$. The set
$\mathcal{K}_M$ of the pairs of conjugate elements of $M$ is analytic in $M\times M$ ({prf:ref}`prop-conjugacy-is-analytic`(1) and
{prf:ref}`prop-analytic-closure`). Let $\mathcal{G}\subseteq\mathrm{TFA}\times\mathrm{TFA}$ be the set of the pairs of isomorphic groups. It
is complete analytic ({prf:ref}`thm-paolini-shelah`). Let $Z$ be a zero-dimensional Polish space, and let $B\subseteq Z$ be analytic. There
is a Borel map $h\colon Z\to2^{\mathbb{N}^3}\times2^{\mathbb{N}^3}$ with $h^{-1}(\mathcal{G})=B$. Let $G_1$ and $G_2$ be elements of
$\mathrm{TFA}$ that are isomorphic to $\mathbb{Z}$ and to $\mathbb{Z}^2$. We define a map $F\colon Z\to M\times M$ by $F(z)=(f(G),f(G'))$ if
$h(z)=(G,G')$ with $G,G'\in\mathrm{TFA}$, and by $F(z)=(f(G_1),f(G_2))$ if $h(z)\notin\mathrm{TFA}\times\mathrm{TFA}$. This is a Borel map.
In the second case $z\notin B$, and $F(z)\notin\mathcal{K}_M$ because $G_1$ and $G_2$ are not isomorphic. In the first case $z\in B$ if and
only if $G$ and $G'$ are isomorphic, that is, if and only if $F(z)\in\mathcal{K}_M$. So $F^{-1}(\mathcal{K}_M)=B$. By
{prf:ref}`thm-borel-maps-and-complete-analytic-sets` the set $\mathcal{K}_M$ is $\boldsymbol{\Sigma}^1_1$-complete.
:::

The theorem does not decide for which infinite amenable groups, other than $\mathbb{Z}$, conjugacy of the free ergodic actions is a Borel
relation, nor whether it is complete analytic for every nonamenable group. [](#sec-conjugacy-of-mixing-actions) treats conjugacy of the free
ergodic actions, and of the free actions that are mixing of every order, for an arbitrary countably infinite group. For the Kolmogorov
automorphisms see [](#sec-conjugacy-of-kolmogorov-automorphisms). On smaller classes isomorphism can be a Borel relation.
{prf:ref}`thm-ornstein` and {prf:ref}`thm-jump-and-discrete-spectrum` give the examples of the Bernoulli shifts and of the ergodic
automorphisms with discrete spectrum.

(sec-mpc-orbit-equivalence)=
## Orbit equivalence and Kakutani equivalence

Let $\Gamma$ be a countable group, and let $\alpha$ and $\beta$ be free ergodic pmp actions of $\Gamma$ on $(X,\mu)$. They are *stably orbit
equivalent* if there are measurable sets $Y,Y'\subseteq X$ of positive measure and an isomorphism from $Y$ to $Y'$, for the measures
$\mu(Y)^{-1}\mu$ and $\mu(Y')^{-1}\mu$, that maps the intersection of almost every orbit of $\alpha$ with $Y$ onto the intersection of an
orbit of $\beta$ with $Y'$. They are *von Neumann equivalent* if their crossed products $L^\infty(X,\mu)\rtimes\Gamma$, which are von
Neumann algebras, are isomorphic, and *stably von Neumann equivalent* if there are nonzero projections $p$ and $q$ in the two crossed
products $M$ and $N$ for which $pMp$ and $qNq$ are isomorphic. For a free ergodic pmp action of a unimodular, locally compact, and second
countable group $G$ the crossed product is defined in the same way. In the definition of stable orbit equivalence the space $X$ is replaced
by a cross section, and the orbits are replaced by their intersections with it. A cross section is a Borel set $C\subseteq X$ such that
almost every orbit meets $C$ and such that, for some open neighbourhood $U$ of the identity of $G$, the map $U\times C\to X$, $(g,y)\mapsto
gy$, is injective. It can be a null set for $\mu$. The measure used on it is the probability measure $\nu$ for which the map sends the
product of the Haar measure on $U$ and $\nu$ to a multiple of the restriction of $\mu$ to $UC$.

:::{prf:theorem} Orbit equivalence is not Borel
:label: thm-orbit-equivalence-not-borel

Let $(X,\mu)$ be a standard probability space whose measure is atomless, let $\Gamma$ be a countably infinite group, and let ${\sim_{OE}}$
be orbit equivalence on $\mathrm{FE}_\Gamma(X,\mu)$.

1. The group $\Gamma$ is amenable if and only if ${\sim_{OE}}$ has exactly one class, and $\Gamma$ is nonamenable if and only if
   ${\sim_{OE}}$ is not Borel.
1. If $\Gamma$ is nonamenable, then ${\sim_{OE}}$ and conjugacy have uncountably many classes on $\mathrm{FE}_\Gamma(X,\mu)$. All these
   classes are Borel sets, but for neither of the two relations is there a countable ordinal $\xi$ such that all classes belong to
   $\boldsymbol{\Sigma}^0_\xi$.
1. Let $G$ be a nonamenable, unimodular, locally compact, and second countable group. A pmp action of $G$ is given here by a continuous
   homomorphism $G\to\operatorname{Aut}(X,\mu)$, and these homomorphisms form a standard Borel space. The action is free if it is induced by
   a Borel action of $G$ on $X$ for which the stabiliser of almost every point is trivial. Ergodicity, conjugacy, and orbit equivalence of
   the actions of $G$ are defined as in {prf:ref}`def-pmp-actions`. The relations of conjugacy, orbit equivalence, stable orbit equivalence,
   von Neumann equivalence, and stable von Neumann equivalence of the free ergodic pmp actions of $G$ on $(X,\mu)$ are not Borel.
:::

The theorem is stated here without proof. The first item combines two facts: any two free ergodic pmp actions of countably infinite amenable
groups on $(X,\mu)$ are orbit equivalent, and ${\sim_{OE}}$ is not Borel if $\Gamma$ is nonamenable. A relation with exactly one class is
Borel, and there is at least one class because $\mathrm{FE}_\Gamma(X,\mu)$ is not empty. For a finite group $\Gamma$ there are no free
ergodic actions on $(X,\mu)$ at all ({prf:ref}`lem-ergodic-actions-on-atomless-spaces`(1)).

A countable group $\Gamma$ has the *relative property (T)* over a subgroup $\Lambda$ if every unitary representation $\pi$ of $\Gamma$ has a
unit vector that is invariant under $\Lambda$, provided that for every finite set $F\subseteq\Gamma$ and every $\varepsilon>0$ there is a
unit vector $\xi$ with $\|\pi(g)\xi-\xi\|<\varepsilon$ for all $g\in F$. For $\Lambda=\Gamma$ this is *property (T)*
({prf:ref}`def-property-t`).

:::{prf:remark} The number of classes of orbit equivalence
:label: rem-orbit-equivalence-history

All actions in this remark are pmp actions on a standard probability space $(X,\mu)$ with an atomless measure. The following facts are given
without proof. They concern special classes of groups, and some of them are stronger there than {prf:ref}`thm-orbit-equivalence-not-borel`.

1. A countable nonamenable group without property (T) has two free ergodic actions that are not orbit equivalent, and a countably infinite
   group with property (T) has $2^{\aleph_0}$ free ergodic actions that are pairwise not orbit equivalent. Every countable nonamenable
   group, for example the free group $F_n$ with $n\geq2$ generators, has uncountably many free ergodic actions that are pairwise not orbit
   equivalent.
1. If a countable group has the relative property (T) over an infinite subgroup, then conjugacy and orbit equivalence of its free and weakly
   mixing actions are complete analytic relations.
1. If a countable group contains a free group $F_n$, $2\leq n\leq\infty$, as a normal subgroup, then orbit equivalence of its free and
   weakly mixing actions is not Borel, and their conjugacy is a complete analytic relation.
:::

:::{prf:remark} Kakutani equivalence
:label: rem-kakutani

Two ergodic automorphisms of probability spaces are Kakutani equivalent if they induce isomorphic automorphisms on two sets of positive
measure, for the normalised measures ({prf:ref}`def-kakutani-equivalence`). Let $(X,\mu)$ be a standard probability space whose measure is
atomless. The pairs of Kakutani equivalent ergodic automorphisms of $(X,\mu)$ form a complete analytic subset of
$\operatorname{Erg}(X,\mu)\times\operatorname{Erg}(X,\mu)$, which is not Borel. This fact is given here without proof. For the relation of
isomorphism compare {prf:ref}`thm-conjugacy-not-borel`(1).
:::

% history

The question when two measure-preserving systems are isomorphic goes back to a paper of von Neumann of 1932, as Foreman, Rudolph, and Weiss
recall (p. 1529 of {cite}`ForemanRudolphWeiss2011`). For the measure-preserving flows, which are the actions of the real line, the theorem
that the eigenvalues form a complete invariant in the case of discrete spectrum is in the same paper
{cite:p}`vonNeumann1932Operatorenmethode`, as is said in the paper of Halmos and von Neumann of 1942 (p. 346 of
{cite}`HalmosVonNeumann1942`). The paper of 1942 treats single transformations and adds the representation by rotations of compact abelian
groups (Theorem 4, p. 347 of {cite}`HalmosVonNeumann1942`). The proof given here avoids the duality theory of these groups. The two authors
also observed that the transformations of this class are isomorphic to their inverses, and they gave a reason to conjecture the same for all
measure-preserving transformations (p. 348 of {cite}`HalmosVonNeumann1942`). In 1951 Anzai refuted the conjecture by an ergodic skew product
over a rotation of the circle (Theorems 2 and 3, pp. 520–521 of {cite}`Anzai1951Inverse`). Hjorth and
Kechris compared the theorem of Halmos and von Neumann with a classification of Riemann surfaces (Section 1 of {cite}`HjorthKechris2000`).

In the 1940s von Neumann also asked whether the Bernoulli shifts of $\mathbb{Z}$ over two and over three equally likely points are
conjugate, as Gardella and Lupini recall (Section 1.1 of {cite}`GardellaLupini2026`). Kolmogorov {cite:p}`Kolmogorov1958` and Sinai answered
no at the end of the 1950s by means of a new invariant, the entropy. Ornstein proved in 1970 that Bernoulli shifts of $\mathbb{Z}$ with the
same entropy are isomorphic {cite:p}`Ornstein1970`, and extended the theorem with Weiss to a large class of amenable groups
{cite:p}`OrnsteinWeiss1987`. Walters's book states the theorem of 1970 for all bases that are Lebesgue spaces, with finite or infinite
entropy (Theorem 4.28, p. 105 of {cite}`Walters1982`). Bowen {cite:p}`Bowen2010` and then Kerr and Li {cite:p}`KerrLi2011` defined an
entropy for actions of sofic groups, by which conjugate Bernoulli actions of such a group have bases of the same Shannon entropy; Kerr and
Li treated the bases of infinite entropy in a separate paper (Theorem 2.4 of {cite}`KerrLi2011Bernoulli`). The converse, that Bernoulli
actions over bases of equal entropy are isomorphic for every countably infinite group, was completed by Seward {cite:p}`Seward2022`. The
remark that Ornstein's theorem makes isomorphism of Bernoulli shifts with finitely many letters smooth is in Gao's book (Section 15.1 of
{cite}`Gao2009`). Weakly isomorphic transformations that are not isomorphic were first found by Polit in a dissertation of 1974, according
to Rudolph, whose paper of 1979 contains the examples of {prf:ref}`thm-weakly-isomorphic-and-not-isomorphic` (p. 121 of
{cite}`Rudolph1979`).

In lectures of 1956 Halmos asked when two measure-preserving transformations are conjugate {cite:p}`Halmos1956`.
{prf:ref}`thm-jump-and-discrete-spectrum` is due to Foreman and Louveau, who proved it in 1995; Foreman's lectures contain the proof
(Theorem 65, pp. 125–126 of {cite}`Foreman2000`). Hjorth showed in 2001 that isomorphism of all transformations, ergodic or not, is not
Borel, and that isomorphism of the ergodic ones does not admit classification by countable structures (Theorems 1.1 and 1.4 of
{cite}`Hjorth2001`). Foreman and Weiss proved in 2004 that the conjugation action on the ergodic transformations is turbulent
{cite:p}`ForemanWeiss2004`. Foreman, Rudolph, and Weiss proved by the coding of trees that isomorphism of the ergodic transformations is not
Borel, in a paper that appeared in 2011 {cite:p}`ForemanRudolphWeiss2011`. The same paper shows that isomorphism is a Borel relation on the
transformations of rank one (Theorem 51, p. 1584 of {cite}`ForemanRudolphWeiss2011`). Kechris's book of 2010 on the space of actions of a
countable group already mentions the result, and it asks whether conjugacy of the free ergodic actions is not Borel for the other groups
either (Section 18, pp. 122–123 of {cite}`Kechris2010`). A survey of the subject is due to Foreman {cite:p}`Foreman2023`. Kakutani
equivalence goes back to a paper of Kakutani on induced transformations {cite:p}`Kakutani1943`. {prf:ref}`rem-kakutani` is a theorem in a
preprint of Gerber and Kunde of 2021 (Theorem 20 of {cite}`GerberKunde2021`), which was published in 2025 under a different title
{cite:p}`GerberKunde2025`. A list of problems compiled by Buzzi and others asks where Kakutani equivalence lies among the analytic
equivalence relations, and whether it is Borel reducible to an orbit equivalence relation of $S_\infty$ (Question 1.18 of
{cite}`BuzziEtAl2023`).

Orbit equivalence was introduced by Dye in 1959, with the theorem that any two ergodic
transformations are orbit equivalent {cite:p}`Dye1959`. In 1980 Ornstein and Weiss extended this
to actions of all countably infinite amenable groups {cite:p}`OrnsteinWeiss1980`, while Connes
and Weiss {cite:p}`ConnesWeiss1980` and Schmidt {cite:p}`Schmidt1980` found two actions that are
not orbit equivalent for every nonamenable group without property (T). Hjorth supplied the
groups with property (T) (Theorems 1.3 and 1.4 of {cite}`Hjorth2005Dye`), so that amenability is
characterised by orbit equivalence. Uncountably many actions, pairwise not orbit equivalent,
were found by Gaboriau and Popa for the free groups {cite:p}`GaboriauPopa2005`, by Ioana for the
groups that contain $F_2$ {cite:p}`Ioana2011`, and by Epstein, who later published as Moroz, for
all nonamenable groups, in a preprint of 2007 {cite:p}`Epstein2007`.

Törnquist showed in 2009 that orbit equivalence of the free ergodic actions does not admit classification by countable structures for a
class of countable groups that is defined by the relative property (T) {cite:p}`Tornquist2009`, and in 2011 that conjugacy and orbit
equivalence are complete analytic for the groups with the relative property (T) over an infinite subgroup {cite:p}`Tornquist2011`; the
formulation for the weakly mixing actions is taken from the account in (p. 3 of {cite}`MorozTornquist2021`). Moroz and Törnquist treated the
groups that contain a nonabelian free group as a normal subgroup (Theorems 1.2 and 1.3 of {cite}`MorozTornquist2021`). Gardella and Lupini
proved that conjugacy and orbit equivalence are not Borel for all nonamenable groups, that is, part (2) of
{prf:ref}`thm-conjugacy-not-borel` and {prf:ref}`thm-orbit-equivalence-not-borel` (Theorems A, B, and G of {cite}`GardellaLupini2026`). For
the groups that contain $F_2$ they reduce the isomorphism of countable abelian groups to conjugacy (Theorem 2.22, p. 26 of
{cite}`GardellaLupini2026`). Isomorphism of the torsion-free ones is complete analytic by a theorem of Downey and Montalbán
{cite:p}`DowneyMontalban2008`, and Paolini and Shelah proved a stronger theorem {cite:p}`PaoliniShelah2024`. Gardella and Lupini conjectured
that conjugacy of the free ergodic actions is not Borel for any infinite amenable group (Conjecture 1.2, p. 4 of
{cite}`GardellaLupini2026`). A preprint of Foreman and Weiss of 2025, which is not refereed, states that this relation is complete analytic
for every countable group that has a homomorphism onto $\mathbb{Z}$ (Theorem 1 of {cite}`ForemanWeiss2025`). A preprint of Lupini of 2026,
which is not refereed either, states more than the conjecture: for every countably infinite group, conjugacy of the free ergodic actions,
and also of the free actions that are mixing of every order, is complete analytic (Theorem 1 of {cite}`LupiniMixingActions2026`). Another
preprint of Lupini of 2026, also not refereed, compares isomorphism of the Kolmogorov automorphisms with isomorphism of all ergodic
automorphisms {cite:p}`LupiniKolmogorov2026`.

% formalisation-note

The file `TauCeti/Dynamics/Ergodic/Action/IsomorphicModNull.lean` of the Lean library Tau Ceti contains the notion of two actions that are
isomorphic modulo null sets. This is the relation that is called conjugacy in {prf:ref}`def-pmp-actions`, stated there for actions on two
arbitrary spaces with measures. The spaces of actions, orbit equivalence, weak isomorphism, discrete spectrum, and the theorems of this page
are not covered by this code.
