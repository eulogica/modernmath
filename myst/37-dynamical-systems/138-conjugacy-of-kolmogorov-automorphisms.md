(sec-conjugacy-of-kolmogorov-automorphisms)=
# Conjugacy of Kolmogorov automorphisms

A Kolmogorov automorphism, or K-automorphism, is an invertible map that preserves a probability measure and whose distant future is almost
independent of its past. To decide which K-automorphisms are isomorphic is exactly as hard as to decide this for all ergodic automorphisms,
even if the entropy of the K-automorphisms is prescribed.

For example, the shift of the two-sided sequences of tosses of a fair coin is a K-automorphism with the entropy $\log2$. Every two-sided
Bernoulli shift with the entropy $\log2$ is isomorphic to it, and in general the entropy alone decides whether two such shifts are
isomorphic. For the K-automorphisms with the entropy $\log2$ no number and no sequence of numbers that depends on the automorphism in a
Borel way does the same. For every ergodic automorphism $T$ of a standard probability space without points of positive measure, for example
for every rotation of the circle by an irrational angle, there is a K-automorphism $\Phi(T)$ with this entropy, it depends continuously on
$T$, and $\Phi(T)$ and $\Phi(U)$ are isomorphic if and only if $T$ and $U$ are. A rule that decides whether two K-automorphisms with the
entropy $\log2$ are isomorphic would therefore decide the same question for any two such ergodic automorphisms.

This page contains, as its main results, the theorem that isomorphism of the K-automorphisms, or of those of a given positive entropy, and
isomorphism of the ergodic automorphisms can be reduced to each other by continuous maps, with the consequence that the pairs of isomorphic
K-automorphisms do not form a Borel set ({prf:ref}`thm-conjugacy-of-kolmogorov-automorphisms`); the same for every set of ergodic
automorphisms that contains all K-automorphisms of some positive entropy, with the consequence that isomorphism on a Borel set of this kind
does not admit classification by countable structures ({prf:ref}`thm-conjugacy-on-borel-classes-of-ergodic-automorphisms`); and the
reduction of conjugacy of the actions of a countable amenable group to isomorphism of K-automorphisms
({prf:ref}`cor-amenable-group-actions-and-kolmogorov-automorphisms`).

It also contains the notation for the sets of K-automorphisms ({prf:ref}`def-sets-of-kolmogorov-automorphisms`); the notion of a continuous
reduction between relations on subsets of Polish spaces ({prf:ref}`def-continuous-reducibility-on-subsets`); a general statement on the sets
that contain the image of a reduction ({prf:ref}`prop-sets-that-contain-the-image-of-a-reduction`); the main examples of such sets, among
them the mixing and the weakly mixing automorphisms ({prf:ref}`ex-classes-that-contain-kolmogorov-automorphisms`); the corresponding results
for weak isomorphism ({prf:ref}`cor-weak-isomorphism-on-borel-classes-of-ergodic-automorphisms`); the statement that nothing changes if
countably many isomorphism classes, such as the class of the Bernoulli shifts of a given entropy, are left out
({prf:ref}`cor-kolmogorov-automorphisms-outside-countably-many-classes`); and a remark on the place of these relations among the orbit
equivalence relations of Polish groups ({prf:ref}`rem-complexity-of-kolmogorov-automorphisms`).

**Conventions.** The conventions are those of [](#sec-borel-and-analytic-classes-of-automorphisms). A *standard probability space* is a
standard Borel space with a probability measure on its Borel sets. The elements of the Polish group $\operatorname{Aut}(X,\mu)$, with the
weak topology, are the classes of the automorphisms of $(X,\mu)$ for equality almost everywhere. An element of this group is called ergodic,
weakly mixing, mixing, or a K-automorphism if an automorphism that represents it has this property, and $h_\mu(T)$ is the entropy of $T$.
The Polish space of the ergodic automorphisms is $\operatorname{Erg}(X,\mu)$ ({prf:ref}`prop-ergodic-automorphisms-form-a-gdelta-set`). Two
automorphisms are called *isomorphic* if they are isomorphic modulo null sets ({prf:ref}`def-isomorphism-modulo-null-sets`). Two elements
$T$ and $U$ of $\operatorname{Aut}(X,\mu)$ are isomorphic if and only if $U=STS^{-1}$ for some $S\in\operatorname{Aut}(X,\mu)$
({prf:ref}`prop-conjugation-of-automorphisms`(2)), that is, if and only if they are conjugate in this group. The isomorphism class of $T$ is
the set of the elements of $\operatorname{Aut}(X,\mu)$ that are isomorphic to $T$. For a set
$\mathcal{C}\subseteq\operatorname{Aut}(X,\mu)$, *isomorphism on* $\mathcal{C}$ is the equivalence relation that consists of the pairs of
isomorphic elements of $\mathcal{C}$.

A relation on a set $M$ is regarded as a subset of $M\times M$. A Borel subset of a Polish space is a standard Borel space
({prf:ref}`cor-borel-subspace-standard`), and Borel reducibility $\leq_B$ is used for equivalence relations on such sets
({prf:ref}`def-borel-reduction`). The relation $=^+$ identifies two sequences in $2^{\mathbb{N}}$ if they enumerate the same set
({prf:ref}`def-jump`). For $T\in\operatorname{Aut}(X,\mu)$ let $\alpha_T$ be the action $\alpha_T(n)=T^n$ of $\mathbb{Z}$, which is an
element of $\operatorname{Act}_{\mathbb{Z}}(X,\mu)$.

All standard probability spaces with atomless measures are isomorphic modulo null sets
({prf:ref}`thm-atomless-measures-on-standard-borel-spaces`), and an isomorphism from $(X,\mu)$ to $(X',\mu')$ induces an isomorphism of
topological groups from $\operatorname{Aut}(X,\mu)$ to $\operatorname{Aut}(X',\mu')$ which maps every automorphism to an isomorphic one
({prf:ref}`prop-conjugation-of-automorphisms`). So the results below do not depend on the choice of the space.

(sec-cka-reductions)=
## Sets of K-automorphisms and continuous reductions

:::{prf:definition} Sets of K-automorphisms
:label: def-sets-of-kolmogorov-automorphisms

Let $(X,\mu)$ be a standard probability space whose measure is atomless. We denote by $\mathcal{K}(X,\mu)\subseteq\operatorname{Aut}(X,\mu)$
the set of the K-automorphisms, and for $a\in(0,\infty]$ by $\mathcal{K}_a(X,\mu)$ the set of the K-automorphisms $T$ with $h_\mu(T)=a$.
:::

A K-automorphism of a space with an atomless measure has positive entropy ({prf:ref}`cor-factors-of-kolmogorov-automorphisms`(1), applied to
the factor $S=T$ of $T$), and so $\mathcal{K}(X,\mu)$ is the disjoint union of the sets $\mathcal{K}_a(X,\mu)$ with $a\in(0,\infty]$. All
these sets are $F_{\sigma\delta}$ subsets of $\operatorname{Aut}(X,\mu)$, and with an automorphism they contain its isomorphism class
({prf:ref}`thm-kolmogorov-automorphisms-form-a-borel-set`). A K-automorphism is mixing of every order, and in particular it is ergodic
({prf:ref}`thm-kolmogorov-automorphisms-are-mixing`). So $\mathcal{K}(X,\mu)\subseteq\operatorname{Erg}(X,\mu)$.

:::{prf:definition} Continuous reducibility on subsets
:label: def-continuous-reducibility-on-subsets

Let $M$ and $M'$ be subsets of Polish spaces, with the subspace topologies, and let $R\subseteq M\times M$ and $R'\subseteq M'\times M'$ be
relations on these sets. The relation $R$ is *continuously reducible* to $R'$ if there is a continuous map $f\colon M\to M'$ such that, for
all $x,y\in M$,

$$
(x,y)\in R\quad\text{if and only if}\quad(f(x),f(y))\in R' .
$$

The relations $R$ and $R'$ are *continuously bireducible* if each of them is continuously reducible to the other.
:::

The sets $M$ and $M'$ need not be Borel sets, and the relations need not be equivalence relations. Compositions of continuous reductions are
continuous reductions, so continuous bireducibility is an equivalence relation between such relations. If $M\subseteq M'$ and
$R=R'\cap(M\times M)$, then the inclusion of $M$ in $M'$ is a continuous reduction of $R$ to $R'$. If $M$ and $M'$ are Borel sets and $R$
and $R'$ are equivalence relations, then a continuous reduction is a Borel reduction in the sense of {prf:ref}`def-borel-reduction`.

The following proposition collects what a reduction of isomorphism of all ergodic automorphisms implies for the sets that contain its image.
Its proof rests on the coding of trees by ergodic automorphisms and on the turbulence of the conjugation action, through
{prf:ref}`lem-relations-to-which-isomorphism-reduces`, and on the classification of the ergodic automorphisms with discrete spectrum.

:::{prf:proposition} Sets that contain the image of a reduction
:label: prop-sets-that-contain-the-image-of-a-reduction

Let $(X,\mu)$ be a standard probability space whose measure is atomless, let $\mathcal{C}\subseteq\operatorname{Erg}(X,\mu)$, and let
$\Psi\colon\operatorname{Erg}(X,\mu)\to\operatorname{Erg}(X,\mu)$ be a continuous map with values in $\mathcal{C}$ such that, for all
$T,U\in\operatorname{Erg}(X,\mu)$, the automorphisms $T$ and $U$ are isomorphic if and only if $\Psi(T)$ and $\Psi(U)$ are isomorphic.

1. Isomorphism on $\mathcal{C}$ and isomorphism on $\operatorname{Erg}(X,\mu)$ are continuously bireducible.
1. If $\mathcal{C}$ is a Borel set, then isomorphism on $\mathcal{C}$ is a $\boldsymbol{\Sigma}^1_1$-complete subset of
   $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)$. In particular it is not a Borel set. Nevertheless all its equivalence classes
   are Borel sets.
1. If $\mathcal{C}$ is a Borel set, then isomorphism on $\mathcal{C}$ is not Borel reducible to the orbit equivalence relation of a Polish
   $S_\infty$-space. In particular it does not admit classification by countable structures.
1. If $\mathcal{C}$ is a Borel set, then $=^+$ is Borel reducible to isomorphism on $\mathcal{C}$, and isomorphism on $\mathcal{C}$ is not
   Borel reducible to $=^+$.
1. Suppose in addition that, for all $T,U\in\operatorname{Erg}(X,\mu)$, the automorphism $U$ is a factor of $T$ if and only if $\Psi(U)$ is
   a factor of $\Psi(T)$. Then weak isomorphism on $\mathcal{C}$ and weak isomorphism on $\operatorname{Erg}(X,\mu)$ are continuously
   bireducible, and so are the relations on these two sets that consist of the pairs $(T,U)$ for which $U$ is a factor of $T$. If moreover
   $\mathcal{C}$ is a Borel set, then weak isomorphism on $\mathcal{C}$ is an analytic subset of
   $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)$, and $=^+$ is Borel reducible to it.
:::

:::{prf:proof}
(1) The inclusion of $\mathcal{C}$ in $\operatorname{Erg}(X,\mu)$ is a continuous reduction of isomorphism on $\mathcal{C}$ to isomorphism
on $\operatorname{Erg}(X,\mu)$. As a map into $\mathcal{C}$, the map $\Psi$ is a continuous reduction in the other direction.

(2) Isomorphism on $\mathcal{C}$ is an analytic set ({prf:ref}`prop-isomorphism-of-automorphisms-is-analytic`(4)). We apply
{prf:ref}`lem-relations-to-which-isomorphism-reduces`(1) to the Polish space $Z=\operatorname{Aut}(X,\mu)$, the set $M=\mathcal{C}$,
isomorphism on $\mathcal{C}$, and the map $\Psi$, which is continuous as a map into $\operatorname{Aut}(X,\mu)$. So this relation is
$\boldsymbol{\Sigma}^1_1$-complete, and it is not a Borel set. The class of $T\in\mathcal{C}$ is the intersection of $\mathcal{C}$ with the
isomorphism class of $T$ in $\operatorname{Aut}(X,\mu)$, which is a Borel set ({prf:ref}`prop-isomorphism-of-automorphisms-is-analytic`(3)).

(3) This is {prf:ref}`lem-relations-to-which-isomorphism-reduces`(2), applied in the same way.

(4) By {prf:ref}`thm-jump-and-discrete-spectrum` the ergodic automorphisms with discrete spectrum form a Borel set
$\operatorname{DS}(X,\mu)\subseteq\operatorname{Erg}(X,\mu)$, and there is a Borel map
$g\colon(2^{\mathbb{N}})^{\mathbb{N}}\to\operatorname{DS}(X,\mu)$ that is a reduction of $=^+$ to isomorphism on $\operatorname{DS}(X,\mu)$.
The map $\Psi\circ g$ is a Borel map with values in $\mathcal{C}$, and it is a reduction of $=^+$ to isomorphism on $\mathcal{C}$. The
relation $=^+$ admits classification by countable structures ({prf:ref}`rem-jump-orbit`). If isomorphism on $\mathcal{C}$ were Borel
reducible to $=^+$, then it would admit classification by countable structures too, in contradiction to (3).

(5) Let $\mathcal{F}$ be the set of the pairs $(T,U)$ of ergodic automorphisms for which $U$ is a factor of $T$. The inclusion of
$\mathcal{C}$ in $\operatorname{Erg}(X,\mu)$ is a continuous reduction of $\mathcal{F}\cap(\mathcal{C}\times\mathcal{C})$ to $\mathcal{F}$,
and by the additional assumption $\Psi$ is a continuous reduction in the other direction. Two automorphisms $T$ and $U$ in
$\operatorname{Erg}(X,\mu)$ are weakly isomorphic if and only if $(T,U)\in\mathcal{F}$ and $(U,T)\in\mathcal{F}$. So the same two maps are
reductions for weak isomorphism.

Let $\mathcal{C}$ be a Borel set. Then weak isomorphism on $\mathcal{C}$ is analytic
({prf:ref}`prop-isomorphism-of-automorphisms-is-analytic`(4)). Let $g$ be the map in the proof of (4). Two elements of
$\operatorname{DS}(X,\mu)$ are isomorphic if and only if they are weakly isomorphic ({prf:ref}`prop-properties-of-weak-isomorphism`(1) and
(3)). So $x=^+y$ holds if and only if $g(x)$ and $g(y)$ are weakly isomorphic, and, as we have just seen, if and only if $\Psi(g(x))$ and
$\Psi(g(y))$ are. Hence $\Psi\circ g$ is a Borel reduction of $=^+$ to weak isomorphism on $\mathcal{C}$.
:::

Item (3) is not a consequence of item (2), because there are complete analytic equivalence relations that admit classification by countable
structures. The isomorphism of the countable torsion-free abelian groups is an example ({prf:ref}`thm-paolini-shelah`).

(sec-cka-isomorphism)=
## Isomorphism of K-automorphisms

:::{prf:theorem} Isomorphism of K-automorphisms
:label: thm-conjugacy-of-kolmogorov-automorphisms

Let $(X,\mu)$ be a standard probability space whose measure is atomless, and let $a\in(0,\infty]$.

1. Isomorphism on $\mathcal{K}_a(X,\mu)$, isomorphism on $\mathcal{K}(X,\mu)$, and isomorphism on $\operatorname{Erg}(X,\mu)$ are pairwise
   continuously bireducible. In particular, for all $a,b\in(0,\infty]$, isomorphism on $\mathcal{K}_a(X,\mu)$ and isomorphism on
   $\mathcal{K}_b(X,\mu)$ are continuously bireducible.
1. The pairs of isomorphic elements of $\mathcal{K}(X,\mu)$ form a $\boldsymbol{\Sigma}^1_1$-complete subset of
   $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)$, and so do the pairs of isomorphic elements of $\mathcal{K}_a(X,\mu)$. In
   particular they do not form Borel sets, while every isomorphism class is a Borel set.
1. There is a homeomorphism $\Phi$ from $\operatorname{Erg}(X,\mu)$ onto a closed subset $\mathcal{P}$ of $\operatorname{Erg}(X,\mu)$ such
   that $\mathcal{P}\subseteq\mathcal{K}_a(X,\mu)$ and such that $T$ and $U$ are isomorphic if and only if $\Phi(T)$ and $\Phi(U)$ are, for
   all $T,U\in\operatorname{Erg}(X,\mu)$. The pairs of isomorphic elements of $\mathcal{P}$ form a $\boldsymbol{\Sigma}^1_1$-complete subset
   of the Polish space $\mathcal{P}\times\mathcal{P}$.
:::

:::{prf:proof}
Let $\Phi$ be the restriction to $\operatorname{Erg}(X,\mu)$ of the map of {prf:ref}`thm-kolmogorov-reduction-of-ergodic-automorphisms` for
the space $(X,\mu)$ and the entropy $a$. By items (1)–(3) of that theorem, $\Phi$ is a homeomorphism onto a closed subset $\mathcal{P}$ of
$\operatorname{Erg}(X,\mu)$, its values belong to $\mathcal{K}_a(X,\mu)$, and $T$ and $U$ are isomorphic if and only if $\Phi(T)$ and
$\Phi(U)$ are. This is the first part of (3).

(1) We have $\mathcal{K}_a(X,\mu)\subseteq\mathcal{K}(X,\mu)\subseteq\operatorname{Erg}(X,\mu)$, since K-automorphisms are ergodic
({prf:ref}`thm-kolmogorov-automorphisms-are-mixing`). {prf:ref}`prop-sets-that-contain-the-image-of-a-reduction`(1), for the map $\Psi=\Phi$
and for the sets $\mathcal{C}=\mathcal{K}_a(X,\mu)$ and $\mathcal{C}=\mathcal{K}(X,\mu)$, shows that isomorphism on each of them and
isomorphism on $\operatorname{Erg}(X,\mu)$ are continuously bireducible. Since continuous reductions can be composed, this gives all claims
in (1).

(2) Both sets are Borel sets ({prf:ref}`thm-kolmogorov-automorphisms-form-a-borel-set`(2) and (3)). So the claim is
{prf:ref}`prop-sets-that-contain-the-image-of-a-reduction`(2). The class of an element in $\mathcal{K}(X,\mu)$ or $\mathcal{K}_a(X,\mu)$ is
the whole isomorphism class, because these sets are invariant under conjugation.

(3) A closed subset of a Polish space is Polish with the subspace topology ({prf:ref}`prop-polish-operations`(2)), and so $\mathcal{P}$ and
$\mathcal{P}\times\mathcal{P}$ are Polish spaces. The pairs of isomorphic automorphisms form an analytic subset of
$\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)$ ({prf:ref}`prop-isomorphism-of-automorphisms-is-analytic`(1)), and the preimage
of this set under the continuous inclusion of $\mathcal{P}\times\mathcal{P}$ is analytic ({prf:ref}`prop-analytic-closure`).
{prf:ref}`lem-relations-to-which-isomorphism-reduces`(1), with $Z=M=\mathcal{P}$ and the map $\Phi$, shows that it is
$\boldsymbol{\Sigma}^1_1$-complete.
:::

The proof of item (2) compares $\Phi(T)$ with $\Phi(T^{-1})$, where $T$ is an automorphism that codes a tree. It does not compare $\Phi(T)$
with its own inverse $\Phi(T)^{-1}$, and the theorem says nothing about the set of the K-automorphisms that are isomorphic to their
inverses. For this set see {prf:ref}`rem-complexity-of-kolmogorov-automorphisms`(4).

(sec-cka-classes)=
## Classes of ergodic automorphisms

:::{prf:theorem} Isomorphism on classes that contain K-automorphisms
:label: thm-conjugacy-on-borel-classes-of-ergodic-automorphisms

Let $(X,\mu)$ be a standard probability space whose measure is atomless, let $a\in(0,\infty]$, and let $\mathcal{C}$ be a set with
$\mathcal{K}_a(X,\mu)\subseteq\mathcal{C}\subseteq\operatorname{Erg}(X,\mu)$.

1. Isomorphism on $\mathcal{C}$ and isomorphism on $\operatorname{Erg}(X,\mu)$ are continuously bireducible.
1. If $\mathcal{C}$ is a Borel set, then isomorphism on $\mathcal{C}$ is a $\boldsymbol{\Sigma}^1_1$-complete subset of
   $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)$, and it is not a Borel set.
1. If $\mathcal{C}$ is a Borel set, then isomorphism on $\mathcal{C}$ is not Borel reducible to the orbit equivalence relation of a Polish
   $S_\infty$-space. In particular it does not admit classification by countable structures.
1. If $\mathcal{C}$ is a Borel set, then $=^+$ is Borel reducible to isomorphism on $\mathcal{C}$, and isomorphism on $\mathcal{C}$ is not
   Borel reducible to $=^+$.
:::

:::{prf:proof}
Let $\Psi$ be the restriction to $\operatorname{Erg}(X,\mu)$ of the map of {prf:ref}`thm-kolmogorov-reduction-of-ergodic-automorphisms` for
the space $(X,\mu)$ and the entropy $a$. It is continuous, its values belong to $\mathcal{K}_a(X,\mu)\subseteq\mathcal{C}$, and $T$ and $U$
are isomorphic if and only if $\Psi(T)$ and $\Psi(U)$ are. So the claims are items (1)–(4) of
{prf:ref}`prop-sets-that-contain-the-image-of-a-reduction`.
:::

Every countable Borel equivalence relation, and in particular the relation $E_0$ of eventual agreement of two sequences in $2^{\mathbb{N}}$,
is Borel reducible to $=^+$ ({prf:ref}`prop-countable-below-jump`). By item (4) it is Borel reducible to isomorphism of the K-automorphisms
of the entropy $a$ as well. Since $E_0$ is not smooth ({prf:ref}`prop-e0-not-smooth`), isomorphism of these K-automorphisms is not smooth
either, that is, there are no complete invariants in a Polish space that depend on the automorphism in a Borel way. This contrasts with the
Bernoulli shifts, for which the entropy is such an invariant ({prf:ref}`thm-ornstein`(1)). Item (4) says that countable sets of numbers,
such as the sets of eigenvalues that classify the ergodic automorphisms with discrete spectrum ({prf:ref}`thm-jump-and-discrete-spectrum`),
are not sufficient either, if a sequence that enumerates the set is to depend on the automorphism in a Borel way.

:::{prf:example} Classes that contain K-automorphisms
:label: ex-classes-that-contain-kolmogorov-automorphisms

Let $(X,\mu)$ be a standard probability space whose measure is atomless, and let $a\in(0,\infty]$.

1. The following subsets of $\operatorname{Erg}(X,\mu)$ are Borel sets that contain $\mathcal{K}_a(X,\mu)$: the sets $\mathcal{K}_a(X,\mu)$
   and $\mathcal{K}(X,\mu)$; the set of the automorphisms that are mixing of every order; for every $k\geq1$ the set of the automorphisms
   that are mixing of order $k$, which for $k=1$ are the mixing automorphisms; the set of the weakly mixing automorphisms; the set of the
   ergodic automorphisms of the entropy $a$; the set of the ergodic automorphisms of positive entropy; and $\operatorname{Erg}(X,\mu)$
   itself. So all statements of {prf:ref}`thm-conjugacy-on-borel-classes-of-ergodic-automorphisms` hold for these sets, and any two of the
   relations of isomorphism on them are continuously bireducible.
1. Let $\mathcal{M}$ be the set of the mildly mixing automorphisms, that is, of the $T\in\operatorname{Aut}(X,\mu)$ for which the action
   $\alpha_T$ of $\mathbb{Z}$ is mildly mixing. It is a coanalytic subset of $\operatorname{Aut}(X,\mu)$ with
   $\mathcal{K}_a(X,\mu)\subseteq\mathcal{M}\subseteq\operatorname{Erg}(X,\mu)$. Isomorphism on $\mathcal{M}$ and isomorphism on
   $\operatorname{Erg}(X,\mu)$ are continuously bireducible, and isomorphism on $\mathcal{M}$ is not a Borel subset of
   $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)$.
:::

:::{prf:proof}
(1) The sets are Borel sets by {prf:ref}`thm-kolmogorov-automorphisms-form-a-borel-set`,
{prf:ref}`prop-mixing-automorphisms-form-a-borel-set`, {prf:ref}`prop-entropy-is-a-borel-function`(3), and
{prf:ref}`prop-ergodic-automorphisms-form-a-gdelta-set`(2). A K-automorphism is mixing of every order and ergodic
({prf:ref}`thm-kolmogorov-automorphisms-are-mixing`). An automorphism that is mixing of order $k\geq1$ is mixing: in the definition of
mixing of order $k$ take $A_i=X$ for all $i\geq2$. A mixing automorphism is weakly mixing, since it satisfies the condition of
{prf:ref}`prop-mixing-automorphisms-form-a-borel-set`(1), and a weakly mixing automorphism is ergodic
({prf:ref}`thm-weak-mixing-implies-ergodicity`). So every set in the list contains $\mathcal{K}_a(X,\mu)$ and is contained in
$\operatorname{Erg}(X,\mu)$.

(2) The map $T\mapsto\alpha_T$ from $\operatorname{Aut}(X,\mu)$ to $\operatorname{Act}_{\mathbb{Z}}(X,\mu)$ is continuous, because
$\operatorname{Aut}(X,\mu)$ is a topological group ({prf:ref}`thm-automorphism-group-is-polish`(2)). The mildly mixing actions form a
coanalytic set ({prf:ref}`prop-mildly-mixing-actions-are-coanalytic`). So the complement of $\mathcal{M}$ is the preimage of an analytic set
under a continuous map, and it is analytic ({prf:ref}`prop-analytic-closure`). Let $T\in\mathcal{K}_a(X,\mu)$. Then $T$ is mixing. For
measurable sets $A$ and $B$ and $n\geq1$ we have $\mu(A\cap T^n(B))=\mu(B\cap T^{-n}(A))$, and so the numbers $\mu(A\cap T^{-n}(B))$
converge to $\mu(A)\mu(B)$ for $n\to\infty$ and for $n\to-\infty$. This means that the action $\alpha_T$ is mixing, and hence it is mildly
mixing ({prf:ref}`prop-mixing-actions-have-no-rigid-vectors`(1)). If $T\in\mathcal{M}$, then $\alpha_T$ is weakly mixing (item (2) of the
same proposition), and so it is ergodic ({prf:ref}`thm-weak-mixing-implies-ergodicity`). A set that is almost invariant under $T$ is almost
invariant under all powers of $T$, and so $T$ is ergodic. This proves that
$\mathcal{K}_a(X,\mu)\subseteq\mathcal{M}\subseteq\operatorname{Erg}(X,\mu)$. The bireducibility is
{prf:ref}`thm-conjugacy-on-borel-classes-of-ergodic-automorphisms`(1). The last claim is
{prf:ref}`lem-relations-to-which-isomorphism-reduces`(1) for $Z=\operatorname{Aut}(X,\mu)$, the set $M=\mathcal{M}$, and the restriction to
$\operatorname{Erg}(X,\mu)$ of the map of {prf:ref}`thm-kolmogorov-reduction-of-ergodic-automorphisms`; this part of the lemma does not
require that $M$ is a Borel set.
:::

The theorem does not apply to the Bernoulli shifts, to the ergodic automorphisms with discrete spectrum, or to the ergodic automorphisms of
entropy zero, because these classes do not contain all K-automorphisms of any entropy. On the Bernoulli shifts the entropy decides about
isomorphism ({prf:ref}`thm-ornstein`(1)), and on the ergodic automorphisms with discrete spectrum isomorphism is a Borel relation
({prf:ref}`thm-jump-and-discrete-spectrum`). The mixing automorphisms of entropy zero have, for a different reason, the same complexity as
all ergodic automorphisms ({prf:ref}`cor-conjugacy-for-amenable-groups-bireducible`(3)).

:::{prf:corollary} Weak isomorphism
:label: cor-weak-isomorphism-on-borel-classes-of-ergodic-automorphisms

Let $(X,\mu)$ be a standard probability space whose measure is atomless, let $a\in(0,\infty]$, and let $\mathcal{C}$ be a set with
$\mathcal{K}_a(X,\mu)\subseteq\mathcal{C}\subseteq\operatorname{Erg}(X,\mu)$.

1. Weak isomorphism on $\mathcal{C}$ and weak isomorphism on $\operatorname{Erg}(X,\mu)$ are continuously bireducible. The same holds for
   the relations on these two sets that consist of the pairs $(T,U)$ for which $U$ is a factor of $T$.
1. If $\mathcal{C}$ is a Borel set, then weak isomorphism on $\mathcal{C}$ is an analytic subset of
   $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)$, and $=^+$ is Borel reducible to it.
1. There are two elements of $\mathcal{K}_a(X,\mu)$ that are weakly isomorphic and not isomorphic.
:::

:::{prf:proof}
Let $\Psi$ be the restriction to $\operatorname{Erg}(X,\mu)$ of the map of {prf:ref}`thm-kolmogorov-reduction-of-ergodic-automorphisms` for
the space $(X,\mu)$ and the entropy $a$. Its values belong to $\mathcal{K}_a(X,\mu)$, and by item (3) of that theorem $\Psi$ satisfies the
assumptions of {prf:ref}`prop-sets-that-contain-the-image-of-a-reduction`, including the one in item (5). This proves (1) and (2).

(3) By {prf:ref}`thm-weakly-isomorphic-and-not-isomorphic` there are weakly mixing automorphisms $T_0$ and $U_0$ of a standard probability
space $(X_0,\mu_0)$ with an atomless measure that are weakly isomorphic and not isomorphic. They are ergodic
({prf:ref}`thm-weak-mixing-implies-ergodicity`). Let $J$ be an isomorphism modulo null sets from $(X_0,\mu_0)$ to $(X,\mu)$
({prf:ref}`thm-atomless-measures-on-standard-borel-spaces`). The automorphisms $T=JT_0J^{-1}$ and $U=JU_0J^{-1}$ of $(X,\mu)$ are isomorphic
to $T_0$ and to $U_0$ ({prf:ref}`prop-conjugation-of-automorphisms`(2)). So they are ergodic ({prf:ref}`prop-ergodicity-under-isomorphism`),
they are not isomorphic ({prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`), and they are weakly isomorphic, because
isomorphic maps are weakly isomorphic and weak isomorphism is an equivalence relation ({prf:ref}`prop-properties-of-weak-isomorphism`(1)).
By the two equivalences for $\Psi$ the elements $\Psi(T)$ and $\Psi(U)$ of $\mathcal{K}_a(X,\mu)$ are weakly isomorphic and not isomorphic.
:::

So on the K-automorphisms of a given entropy isomorphism is a strictly smaller relation than weak isomorphism. For two Bernoulli shifts the
two relations agree, since weakly isomorphic maps have the same entropy ({prf:ref}`prop-properties-of-weak-isomorphism`(2) and
{prf:ref}`thm-ornstein`(1)). The corollary does not say whether weak isomorphism on these sets is a Borel relation.

Isomorphism of the K-automorphisms of a given entropy does not become simpler if countably many isomorphism classes, for example the class
of the Bernoulli shifts of this entropy, are left out.

:::{prf:corollary} Omission of countably many classes
:label: cor-kolmogorov-automorphisms-outside-countably-many-classes

Let $(X,\mu)$ be a standard probability space whose measure is atomless, let $a\in(0,\infty]$, and let
$\mathcal{N}\subseteq\operatorname{Aut}(X,\mu)$ be the union of countably many isomorphism classes, possibly of none. An element of
$\operatorname{Aut}(X,\mu)$ is called a *Bernoulli automorphism* if it is isomorphic to a two-sided Bernoulli shift whose base is a standard
probability space.

1. There is a homeomorphism $\Psi$ from $\operatorname{Erg}(X,\mu)$ onto a closed subset of $\operatorname{Erg}(X,\mu)$ with values in
   $\mathcal{K}_a(X,\mu)\setminus\mathcal{N}$ such that, for all $T,U\in\operatorname{Erg}(X,\mu)$, the automorphisms $T$ and $U$ are
   isomorphic if and only if $\Psi(T)$ and $\Psi(U)$ are, and $U$ is a factor of $T$ if and only if $\Psi(U)$ is a factor of $\Psi(T)$.
1. All statements of {prf:ref}`thm-conjugacy-on-borel-classes-of-ergodic-automorphisms` and the statements (1) and (2) of
   {prf:ref}`cor-weak-isomorphism-on-borel-classes-of-ergodic-automorphisms` hold for every set $\mathcal{C}$ with
   $\mathcal{K}_a(X,\mu)\setminus\mathcal{N}\subseteq\mathcal{C}\subseteq\operatorname{Erg}(X,\mu)$. The set
   $\mathcal{K}_a(X,\mu)\setminus\mathcal{N}$ is a Borel set.
1. The Bernoulli automorphisms in $\mathcal{K}_a(X,\mu)$ form at most one isomorphism class. So (2) holds for the set of the K-automorphisms
   of $(X,\mu)$ that have the entropy $a$ and are not Bernoulli automorphisms.
:::

:::{prf:proof}
(1) For $c\in(0,\infty]$ let $\Phi_c$ be the map of {prf:ref}`thm-kolmogorov-reduction-of-ergodic-automorphisms` for the space $(X,\mu)$ and
the entropy $c$. Let $\mathcal{N}_i$, for $i$ in a countable set $N$, be isomorphism classes whose union is $\mathcal{N}$. Let $i\in N$. If
$T$ and $U$ are ergodic automorphisms with $\Phi_a(T)\in\mathcal{N}_i$ and $\Phi_a(U)\in\mathcal{N}_i$, then $\Phi_a(T)$ and $\Phi_a(U)$ are
isomorphic. So $T$ and $U$ are isomorphic, and they have the same entropy ({prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`).
Hence for every $i\in N$ there is at most one number that is the entropy of an ergodic automorphism $T$ with $\Phi_a(T)\in\mathcal{N}_i$.
Since $(0,\infty]$ is uncountable, there is $b\in(0,\infty]$ that is different from all these numbers.

For $T\in\operatorname{Erg}(X,\mu)$ let $\Psi(T)=\Phi_a(\Phi_b(T))$. The automorphism $\Phi_b(T)$ is ergodic and has the entropy $b$. So
$\Psi(T)\notin\mathcal{N}_i$ for all $i\in N$, and $\Psi(T)\in\mathcal{K}_a(X,\mu)\setminus\mathcal{N}$. Both maps $\Phi_a$ and $\Phi_b$
restrict to homeomorphisms from $\operatorname{Erg}(X,\mu)$ onto closed subsets of $\operatorname{Erg}(X,\mu)$, and so does their
composition. The two equivalences hold for $\Phi_b$ on ergodic automorphisms and for $\Phi_a$ on the ergodic automorphisms $\Phi_b(T)$, and
so they hold for $\Psi$.

(2) By (1), {prf:ref}`prop-sets-that-contain-the-image-of-a-reduction` can be applied to the set $\mathcal{C}$ and the map $\Psi$. It gives
all the statements. The set $\mathcal{N}$ is a countable union of Borel sets ({prf:ref}`prop-isomorphism-of-automorphisms-is-analytic`(3)),
and $\mathcal{K}_a(X,\mu)$ is a Borel set ({prf:ref}`thm-kolmogorov-automorphisms-form-a-borel-set`(3)).

(3) Let $T$ and $U$ be Bernoulli automorphisms of the entropy $a$. They are isomorphic to the two-sided Bernoulli shifts with bases
$(A,\nu)$ and $(B,\kappa)$. These shifts have the entropy $a$ too ({prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`). By
{prf:ref}`thm-entropy-of-bernoulli-shifts-with-arbitrary-base` both numbers $H(A,\nu)$ and $H(B,\kappa)$ of {prf:ref}`thm-ornstein` are
equal to $a$. So the two shifts are isomorphic ({prf:ref}`thm-ornstein`(1)), and $T$ and $U$ are isomorphic
({prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`). If the set $\mathcal{N}$ of the Bernoulli automorphisms in
$\mathcal{K}_a(X,\mu)$ is empty, then (2) is applied to the empty family of classes. Otherwise $\mathcal{N}$ is one isomorphism class,
because $\mathcal{K}_a(X,\mu)$ is invariant under conjugation.
:::

So the complexity of isomorphism of the K-automorphisms does not come from a few exceptional classes, and it is not caused by the Bernoulli
shifts among them. The set of all K-automorphisms that are not Bernoulli automorphisms, without a condition on the entropy, contains the set
in item (3). So isomorphism on it is also continuously bireducible with isomorphism on $\operatorname{Erg}(X,\mu)$.

(sec-cka-amenable)=
## Actions of amenable groups

An action of a countable amenable group can be coded by a mixing automorphism
({prf:ref}`thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions`), and this automorphism can be coded by a K-automorphism. The
composition gives the following result. The set $\mathrm{FM}^0_L(X,\mu)$ consists of the free actions of $L$ that are mixing of every order
and have the Rokhlin entropy zero ({prf:ref}`def-sets-of-free-mixing-actions`).

:::{prf:corollary} Actions of amenable groups and K-automorphisms
:label: cor-amenable-group-actions-and-kolmogorov-automorphisms

Let $(X,\mu)$ be a standard probability space whose measure is atomless, let $a\in(0,\infty]$, and let $L$ be a countable amenable group.

1. Let $(A,\mu_A)$ be a standard probability space. There is a homeomorphism $\Theta$ from $\operatorname{Act}_L(A,\mu_A)$ onto a closed
   subset of $\operatorname{Aut}(X,\mu)$ with values in $\mathcal{K}_a(X,\mu)$ such that two elements $\alpha$ and $\alpha'$ of
   $\operatorname{Act}_L(A,\mu_A)$ are isomorphic modulo null sets if and only if $\Theta(\alpha)$ and $\Theta(\alpha')$ are isomorphic.
1. Let $L$ be infinite, let $\mathrm{FM}^0_L(X,\mu)\subseteq M\subseteq\operatorname{Act}_L(X,\mu)$, and let
   $\mathcal{K}_a(X,\mu)\subseteq\mathcal{C}\subseteq\operatorname{Aut}(X,\mu)$. Then conjugacy on $M$ and isomorphism on $\mathcal{C}$ are
   continuously bireducible.
1. Isomorphism on $\operatorname{Aut}(X,\mu)$ and isomorphism on $\mathcal{K}_a(X,\mu)$ are continuously bireducible. If $L$ is infinite,
   then conjugacy on $\operatorname{Act}_L(X,\mu)$ and isomorphism on $\mathcal{K}_a(X,\mu)$ are continuously bireducible too.
:::

:::{prf:proof}
Since $\operatorname{Aut}(X,\mu)$ is a topological group ({prf:ref}`thm-automorphism-group-is-polish`(2)), the map $T\mapsto\alpha_T$ is a
homeomorphism from $\operatorname{Aut}(X,\mu)$ onto $\operatorname{Act}_{\mathbb{Z}}(X,\mu)$, with the inverse $\beta\mapsto\beta(1)$. Two
automorphisms $T$ and $U$ in $\operatorname{Aut}(X,\mu)$ are isomorphic if and only if $\alpha_T$ and $\alpha_U$ are isomorphic modulo null
sets ({prf:ref}`prop-conjugation-of-automorphisms`(2) and {prf:ref}`prop-space-of-actions-of-a-countable-group`(3)). For the actions on
$(X,\mu)$ of a countable group this relation is the same as conjugacy ({prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`).

(1) Let $\Xi\colon\operatorname{Act}_L(A,\mu_A)\to\operatorname{Act}_{\mathbb{Z}}(X,\mu)$ be the map of
{prf:ref}`thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions` for the group $G=\mathbb{Z}$, let $\Phi$ be the map of
{prf:ref}`thm-kolmogorov-reduction-of-ergodic-automorphisms` for the space $(X,\mu)$ and the entropy $a$, and let
$\Theta(\alpha)=\Phi(\Xi(\alpha)(1))$. The maps $\Xi$ and $\Phi$ are homeomorphisms onto closed subsets of
$\operatorname{Act}_{\mathbb{Z}}(X,\mu)$ and of $\operatorname{Aut}(X,\mu)$. So $\Theta$ is a homeomorphism onto a closed subset of
$\operatorname{Aut}(X,\mu)$. The action $\Xi(\alpha)$ of $\mathbb{Z}$ is mixing of every order. So it is mixing
({prf:ref}`prop-order-one-for-actions`) and ergodic ({prf:ref}`prop-mixing-of-infinite-subgroups`(3)), and $\Xi(\alpha)(1)$ is an ergodic
automorphism. By {prf:ref}`thm-kolmogorov-reduction-of-ergodic-automorphisms`(1) and (2) its image $\Theta(\alpha)$ belongs to
$\mathcal{K}_a(X,\mu)$. The actions $\alpha$ and $\alpha'$ are isomorphic modulo null sets if and only if $\Xi(\alpha)$ and $\Xi(\alpha')$
are conjugate, hence if and only if $\Xi(\alpha)(1)$ and $\Xi(\alpha')(1)$ are isomorphic, and hence if and only if $\Theta(\alpha)$ and
$\Theta(\alpha')$ are isomorphic ({prf:ref}`thm-kolmogorov-reduction-of-ergodic-automorphisms`(3)).

(2) The map $\Theta$ of (1) for the space $(A,\mu_A)=(X,\mu)$ is continuous on $M$ and has values in
$\mathcal{K}_a(X,\mu)\subseteq\mathcal{C}$. So it is a continuous reduction of conjugacy on $M$ to isomorphism on $\mathcal{C}$. For the
other direction we use that $\mathbb{Z}$ is amenable ({prf:ref}`thm-amenable-permanence`(1)). Let
$\Xi'\colon\operatorname{Act}_{\mathbb{Z}}(X,\mu)\to\operatorname{Act}_L(X,\mu)$ be the map of
{prf:ref}`thm-conjugacy-of-amenable-actions-reduces-to-mixing-actions` with $\mathbb{Z}$ in place of $L$, with $(X,\mu)$ in place of
$(A,\mu_A)$, and with the countably infinite group $G=L$. Its values belong to $\mathrm{FM}^0_L(X,\mu)\subseteq M$. The map
$T\mapsto\Xi'(\alpha_T)$ is continuous on $\mathcal{C}$, and $T$ and $U$ are isomorphic if and only if $\Xi'(\alpha_T)$ and $\Xi'(\alpha_U)$
are conjugate. So it is a continuous reduction of isomorphism on $\mathcal{C}$ to conjugacy on $M$.

(3) If $L$ is infinite, then by (2), with $M=\operatorname{Act}_L(X,\mu)$, conjugacy on $\operatorname{Act}_L(X,\mu)$ is continuously
bireducible with isomorphism on $\mathcal{K}_a(X,\mu)$ and with isomorphism on $\operatorname{Aut}(X,\mu)$. For the group $L=\mathbb{Z}$,
which is amenable, this gives the first claim, because continuous reductions can be composed.
:::

By item (2) the set $\mathcal{C}$ in {prf:ref}`thm-conjugacy-on-borel-classes-of-ergodic-automorphisms` may contain automorphisms that are
not ergodic. Item (1) of the theorem holds for every set $\mathcal{C}$ between $\mathcal{K}_a(X,\mu)$ and $\operatorname{Aut}(X,\mu)$, and
the proof of the other items does not use that the elements of $\mathcal{C}$ are ergodic.

Item (1) of the corollary concerns all actions of $L$, ergodic or not, also on spaces with points of positive measure. For a countable group
$G$ that is not amenable only one direction is known from these results: isomorphism of the K-automorphisms of the entropy $a$ is
continuously reducible to conjugacy of the free actions of $G$ that are mixing of every order
({prf:ref}`cor-conjugacy-for-amenable-groups-bireducible`(1) for the group $\mathbb{Z}$, applied to the actions $\alpha_T$ with
$T\in\mathcal{K}_a(X,\mu)$). The corollary says nothing about factors of actions.

(sec-cka-orbit-relations)=
## The place among orbit equivalence relations

:::{prf:remark} Upper and lower bounds
:label: rem-complexity-of-kolmogorov-automorphisms

Let $(X,\mu)$ be a standard probability space whose measure is atomless, let $a\in(0,\infty]$, and let $\mathcal{C}$ be a Borel set with
$\mathcal{K}_a(X,\mu)\subseteq\mathcal{C}\subseteq\operatorname{Aut}(X,\mu)$.

1. Isomorphism on $\operatorname{Aut}(X,\mu)$ is the orbit equivalence relation of the Polish group $\operatorname{Aut}(X,\mu)$ that acts on
   itself by conjugation ({prf:ref}`prop-conjugation-of-automorphisms`(3)). So isomorphism on $\mathcal{C}$ is Borel reducible to the orbit
   equivalence relation $E_{\mathrm{orb}}$, to which all orbit equivalence relations of Borel actions of Polish groups are Borel reducible
   ({prf:ref}`thm-universal-orbit-er`), and the relation $E_1$ of {prf:ref}`def-e1` is not Borel reducible to isomorphism on $\mathcal{C}$
   ({prf:ref}`thm-e1-orbit`). The relation $=^+$ is Borel reducible to isomorphism on $\mathcal{K}_a(X,\mu)$
   ({prf:ref}`thm-conjugacy-on-borel-classes-of-ergodic-automorphisms`(4)), and so to isomorphism on $\mathcal{C}$.
1. By {prf:ref}`cor-amenable-group-actions-and-kolmogorov-automorphisms`(2) all the relations of isomorphism on these sets $\mathcal{C}$,
   for all $a$, are continuously bireducible. So if $E_{\mathrm{orb}}$ is Borel reducible to one of them, then it is Borel reducible to all
   of them. For example this happens for the K-automorphisms of the entropy $a$ if and only if it happens for all ergodic automorphisms, and
   if and only if it happens for all automorphisms. Whether it happens is not decided here.
1. Isomorphism on $\operatorname{Erg}(X,\mu)$ is not Borel reducible to the orbit equivalence relation of a Borel action of a TSI Polish
   group on a standard Borel space ({prf:ref}`def-tsi`). This fact is given here without proof. By (2) the same holds for isomorphism on
   $\mathcal{C}$, and in particular for the K-automorphisms of the entropy $a$.
1. The K-automorphisms $T\in\mathcal{K}(X,\mu)$ that are isomorphic to $T^{-1}$ form a $\boldsymbol{\Sigma}^1_1$-complete subset of
   $\operatorname{Aut}(X,\mu)$, and the pairs of Kakutani equivalent K-automorphisms ({prf:ref}`def-kakutani-equivalence`) form a
   $\boldsymbol{\Sigma}^1_1$-complete subset of $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)$. In particular they do not form
   Borel sets. These facts are also given without proof. The results of this page do not contain them, because the map $\Phi$ in
   {prf:ref}`thm-conjugacy-of-kolmogorov-automorphisms`(3) is not shown to respect inverses or Kakutani equivalence.
:::

% history

Whether every K-automorphism is isomorphic to a Bernoulli shift was not known until Ornstein found a counterexample, as Gerber and Kunde
recall (p. 3 of {cite}`GerberKunde2023`). Ornstein and Shields constructed in 1973 a family of K-automorphisms of the same entropy that are
indexed by the sequences of zeros and ones (Theorems 1 and 2, p. 75, and Theorem 3, p. 82 of {cite}`OrnsteinShields1973`). Two of them are
isomorphic if and only if the sequences differ in at most finitely many places (p. 3 of {cite}`GerberKunde2023`). Feldman concluded in 1974
that no sequence of Borel functions with real values is a complete set of invariants for the isomorphism of the K-automorphisms of a given
positive and finite entropy (Theorem 5.1, p. 391 of {cite}`Feldman1974`). So this relation is not smooth. Foreman's surveys state the result
in the form that $E_0$ is reducible to isomorphism of K-automorphisms (Theorem 57, p. 120 of {cite}`Foreman2000`), (Theorem 49, p. 560 of
{cite}`Foreman2023`). The first of these surveys, written in 1999, asks whether isomorphism of the K-automorphisms is a Borel relation, and
whether it is reducible to $=^+$ or even to $E_0$ (p. 120 and p. 168 of {cite}`Foreman2000`). The survey of 2023 repeats the question on
Borel relations and asks whether isomorphism of the K-automorphisms is reducible to an action of $S_\infty$. It also asks how isomorphism on
the weakly mixing automorphisms, the mixing ones, the K-automorphisms, and those of entropy zero compare with each other and with
isomorphism of all ergodic automorphisms (Open Problems 4 and 5, pp. 572–573 of {cite}`Foreman2023`). A list of open problems compiled by
Buzzi and others attributes the two questions on the K-automorphisms to Newberger (Question 1.16, p. 6 of {cite}`BuzziEtAl2023`).

For all ergodic automorphisms the corresponding facts were known. Foreman and Louveau proved in 1995 that isomorphism of those with discrete
spectrum is bireducible with $=^+$ (Theorem 65, pp. 125–126 of {cite}`Foreman2000`). Hjorth proved in 2001 that isomorphism of the ergodic
automorphisms does not admit classification by countable structures (Theorem 1.4 and the sentence after it, p. 54 of {cite}`Hjorth2001`).
Foreman, Rudolph, and Weiss proved in 2011 that it is complete analytic (Corollary 8, p. 1539 of {cite}`ForemanRudolphWeiss2011`). By
products with Bernoulli shifts they obtained the same for the ergodic automorphisms of any given entropy (Section 9.1.1, p. 1578 of
{cite}`ForemanRudolphWeiss2011`). These products are not K-automorphisms, since the automorphism that codes the tree is a factor of entropy
zero.

Gerber and Kunde treated the K-automorphisms in an arXiv preprint of 2023. They code trees by K-automorphisms in such a way that a tree has
an infinite branch if and only if the K-automorphism is isomorphic to its inverse, and also if and only if it is Kakutani equivalent to its
inverse (Theorem A, p. 6 of {cite}`GerberKunde2023`). So the pairs of isomorphic K-automorphisms, and those of Kakutani equivalent ones,
form complete analytic sets (Corollary A, p. 6 of {cite}`GerberKunde2023`), and the same holds for the K-automorphisms that are smooth
diffeomorphisms of the torus of dimension five (Corollary C, p. 7 of {cite}`GerberKunde2023`). This answers the questions of 1999 in the
negative (p. 3 of {cite}`GerberKunde2023`). It leaves open whether isomorphism of the K-automorphisms is reducible to an action of
$S_\infty$, because some orbit equivalence relations of such actions are complete analytic (Fact 41, p. 554 of {cite}`Foreman2023`).

The reduction of all ergodic automorphisms to K-automorphisms is due to Lupini, in a preprint of 2026 that has not been refereed (Theorem 1
of {cite}`LupiniKolmogorov2026`). The preprint contains {prf:ref}`thm-conjugacy-of-kolmogorov-automorphisms` (Corollary 11 of
{cite}`LupiniKolmogorov2026`), the statements on Borel classes, including the one on weak isomorphism (Corollary 12 of
{cite}`LupiniKolmogorov2026`), and the application to amenable groups (Section 8 of {cite}`LupiniKolmogorov2026`). The last one combines the
reduction with another preprint of Lupini of 2026, which has not been refereed either (Theorem 1, p. 2, and Theorem 14(3), pp. 24 and 27 of
{cite}`LupiniMixingActions2026`). According to the preprint on K-automorphisms this answers the question on actions of $S_\infty$ in the
negative. For the K-automorphisms, the mixing automorphisms, and the weakly mixing ones it also answers the question of the survey of 2023
on the comparison of the classes, and the other preprint does so for the automorphisms of entropy zero (Section 1 of
{cite}`LupiniKolmogorov2026`). Weakly isomorphic K-automorphisms that are not isomorphic were constructed by Hoffman in 1999 (Example 6.4,
p. 4278 of {cite}`Hoffman1999`), also with finite entropy (Theorem 7.1, p. 4279 of {cite}`Hoffman1999`). The examples in Rudolph's paper of
1979, from which those of {prf:ref}`cor-weak-isomorphism-on-borel-classes-of-ergodic-automorphisms`(3) are obtained here, are older (Example
8, p. 121 of {cite}`Rudolph1979`).

Sabok conjectured that every orbit equivalence relation is Borel reducible to the relation of conjugacy in the group of the automorphisms of
a standard probability space (Conjecture 4.1, p. 8 of {cite}`BuzziEtAl2023`). For the ergodic automorphisms the survey of 2023 states this
as a question (Open Problem 12, p. 573 of {cite}`Foreman2023`). That the conjecture is equivalent to the same statement on the
K-automorphisms of any given entropy is noted in the preprint of Lupini (Section 1 of {cite}`LupiniKolmogorov2026`). Peng proved that
isomorphism of the ergodic automorphisms is not Borel reducible to an action of a TSI Polish group, in a preprint with a first version of
2025 (Theorem 3.4, p. 9 of {cite}`Peng2025`). The two proofs given there show this for the relation $=^+$, by the method of unbalanced
actions and by the theory of pinned equivalence relations.

This page differs from the preprint in some points. The statements on continuous reductions do not require that the classes are Borel sets.
The image of the space of actions of an amenable group is shown to be closed in the group of all automorphisms and not only among the
ergodic ones, and finite groups and spaces with points of positive measure are admitted.
{prf:ref}`cor-kolmogorov-automorphisms-outside-countably-many-classes` on the omission of countably many classes is not in the preprint. It
follows from two applications of the reduction. The statements on the mildly mixing automorphisms and on weakly isomorphic K-automorphisms
of any given entropy are not there either.
