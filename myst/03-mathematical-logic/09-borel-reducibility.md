---
description: "Borel reducibility compares classification problems by maps between equivalence relations. Learn the definitions of reductions and embeddings."
---

(sec-borel-reducibility)=
# Borel reducibility

A classification problem asks for invariants that determine the objects of
some kind up to some notion of equivalence. When the objects form a standard
Borel space and the equivalence is a definable equivalence relation, Borel
reductions compare the difficulty of such problems: a Borel reduction of $E$ to
$F$ turns any complete invariants for $F$ into complete invariants for $E$. The
quotient $X/E$ is then said to have Borel cardinality at most that of $Y/F$.

:::{prf:definition} Reductions and embeddings
:label: def-borel-reduction

Let $E$ and $F$ be equivalence relations on standard Borel spaces $X$ and $Y$.
A *reduction* of $E$ to $F$ is a map $f\colon X\to Y$ such that
$x_1\mathrel{E}x_2\iff f(x_1)\mathrel{F}f(x_2)$ for all $x_1,x_2\in X$; it is
an *embedding* if it is injective. Write $E\leq_BF$ if there is a Borel
reduction of $E$ to $F$, and $E\sqsubseteq_BF$ if there is a Borel embedding.
For Polish spaces, $E\leq_cF$ and $E\sqsubseteq_cF$ denote the existence of a
continuous reduction and a continuous embedding. Write $E\sim_BF$ if
$E\leq_BF$ and $F\leq_BE$, and $E<_BF$ if $E\leq_BF$ and $F\not\leq_BE$.
:::

:::{prf:remark}
:label: rem-borel-cardinality

A reduction of $E$ to $F$ induces an injection of $X/E$ into $Y/F$, so
$E\leq_BF$ means that there is such an injection with a Borel lifting. This is
why $\leq_B$ is read as a comparison of the Borel cardinalities of the
quotients.
:::

:::{prf:definition} Identity relations
:label: def-identity-relation

For a set $X$, $\mathrm{id}(X)=\{(x,y)\in X\times X : x=y\}$ is the identity
relation on $X$. For $1\leq n\leq\omega$,
$\mathrm{id}(n)$ denotes the identity relation on a set with $n$ elements.
:::

:::{prf:proposition}
:label: prop-perfectly-many-classes

Let $E$ be an equivalence relation on a Polish space $X$. The following are
equivalent.

1. There is a nonempty perfect set $A\subseteq X$ such that distinct points
   of $A$ are not $E$-equivalent (*$E$ has perfectly many classes*).
1. $\mathrm{id}(Y)\leq_BE$ for some uncountable Polish space $Y$.
1. $\mathrm{id}(Y)\leq_BE$ for every Polish space $Y$.
1. $\mathrm{id}(2^{\mathbb{N}})\leq_BE$.
:::

:::{prf:proof}
(1)$\Rightarrow$(4): a nonempty perfect set $A$ as in (1), closed in $X$ and
without isolated points, is a nonempty perfect Polish space
({prf:ref}`prop-polish-operations`), so it contains a homeomorphic copy
of $2^{\mathbb{N}}$ ({prf:ref}`thm-perfect-cantor`). The inclusion of this
copy in $X$ is a continuous injection of $2^{\mathbb{N}}$ with pairwise
$E$-inequivalent values, that is, a reduction of $\mathrm{id}(2^{\mathbb{N}})$
to $E$.
(4)$\Rightarrow$(3): a Polish space $Y$ is Borel isomorphic to a countable
discrete space or to $2^{\mathbb{N}}$ ({prf:ref}`thm-isomorphism-theorem`),
so there is a Borel injection of $Y$ into $2^{\mathbb{N}}$, which reduces
$\mathrm{id}(Y)$ to $\mathrm{id}(2^{\mathbb{N}})$; compose it with a Borel
reduction of $\mathrm{id}(2^{\mathbb{N}})$ to $E$.
(3)$\Rightarrow$(2): take $Y=2^{\mathbb{N}}$.
(2)$\Rightarrow$(1): a Borel reduction $f\colon Y\to X$ of $\mathrm{id}(Y)$ to
$E$ is injective, with pairwise $E$-inequivalent values, so $f(Y)$ is an
uncountable analytic subset of $X$ ({prf:ref}`prop-analytic-closure`).
By {prf:ref}`thm-perfect-set-analytic` it contains a homeomorphic copy $A$
of $2^{\mathbb{N}}$, which is compact, hence closed in $X$, nonempty, and
without isolated points: a nonempty perfect set as in (1).
:::

:::{prf:definition} Smooth equivalence relations
:label: def-smooth

An equivalence relation $E$ on a standard Borel space is *smooth*, or
*concretely classifiable*, if $E\leq_B\mathrm{id}(2^{\mathbb{N}})$. By {prf:ref}`thm-isomorphism-theorem`
this is the same as $E\leq_B\mathrm{id}(Y)$ for any uncountable Polish space
$Y$: the classes of $E$ have complete invariants in a Polish space. Smooth
equivalence relations are Borel.
:::

:::{prf:proposition}
:label: prop-smooth-separating

An equivalence relation $E$ on a standard Borel space $X$ is smooth if and
only if it has a countable Borel *separating family*: Borel sets
$S_0,S_1,\dots\subseteq X$ such that $x\mathrel{E}y$ if and only if, for every
$n$, $x\in S_n\iff y\in S_n$.
:::

:::{prf:proof}
Given such sets, $\theta(x)(n)=1\iff x\in S_n$ defines a Borel reduction
$\theta\colon X\to2^{\mathbb{N}}$ of $E$ to $\mathrm{id}(2^{\mathbb{N}})$.
Conversely, if $\theta$ is such a reduction, the sets
$S_n=\{x : \theta(x)(n)=1\}$ form a countable Borel separating family.
:::

:::{prf:definition} The equivalence relation $E_0$
:label: def-e0

$E_0$ is the relation of eventual agreement on $2^{\mathbb{N}}$:
$x\mathrel{E_0}y$ if and only if there is $m$ with $x(n)=y(n)$ for all $n\geq m$. It is Borel bireducible with eventual
agreement on $\mathcal{N}$ and with the
Vitali equivalence relation on $\mathbb{R}$, given by
$x\mathrel{E_v}y\iff x-y\in\mathbb{Q}$.
:::

:::{prf:definition} Invariant sets and ergodic measures
:label: def-ergodic

Let $E$ be an equivalence relation on a standard Borel space $X$. A set
$A\subseteq X$ is *$E$-invariant* if it is a union of $E$-classes. A Borel
probability measure $\mu$ on $X$ is *$E$-ergodic* if every $E$-invariant
Borel set has measure $0$ or $1$, and *$E$-nonatomic* if every $E$-class
has measure $0$.
:::

:::{prf:proposition}
:label: prop-ergodic-not-smooth

If an equivalence relation $E$ on a standard Borel space has an
$E$-nonatomic, $E$-ergodic Borel probability measure, then $E$ is not smooth.
:::

:::{prf:proof}
Let $\mu$ be such a measure and suppose that $E$ has a countable Borel
separating family $\{S_n\}$ ({prf:ref}`prop-smooth-separating`). Each
$S_n$ is $E$-invariant, so $\mu(S_n)=0$ or $\mu(X\setminus S_n)=0$. The set
$$
C=\bigcap\{X\setminus S_n : \mu(S_n)=0\}\cap\bigcap\{S_n : \mu(X\setminus S_n)=0\}
$$
has measure $1$. But $C$ is a single $E$-class, so it has measure $0$, a
contradiction.
:::

:::{prf:proposition}
:label: prop-e0-not-smooth

The product measure on $2^{\mathbb{N}}$, giving each digit the values $0$ and
$1$ with probability $1/2$, is $E_0$-nonatomic and $E_0$-ergodic. Hence $E_0$
is not smooth.
:::

:::{prf:proof}
The measure $\mu$ has no atoms and every $E_0$-class is countable, so $\mu$ is
$E_0$-nonatomic. Let $A$ be an $E_0$-invariant Borel set with $\mu(A)>0$, and
let $\varepsilon>0$. There is a basic open set $N_s$, of the sequences
extending a finite sequence $s$, with $\mu(A\cap N_s)>(1-\varepsilon)\mu(N_s)$.
For $t$ of the same length as $s$, the map that replaces the initial segment
$s$ by $t$ and $t$ by $s$, and fixes all other points, preserves $\mu$ and maps
$A\cap N_s$ onto $A\cap N_t$, because $A$ is $E_0$-invariant. So
$\mu(A\cap N_t)>(1-\varepsilon)\mu(N_t)$ for all such $t$, and
$\mu(A)>1-\varepsilon$. Hence $\mu(A)=1$.
:::

:::{prf:definition} Generic ergodicity
:label: def-generically-ergodic

An equivalence relation $E$ on a Polish space is *generically ergodic* if
every $E$-invariant Borel set is meagre or comeagre.
:::

:::{prf:proposition} Generically ergodic relations are not smooth
:label: prop-generically-ergodic-not-smooth

Let $E$ be an equivalence relation on a nonempty Polish space $X$. If $E$ is
generically ergodic and has no comeagre class, then $E$ is not smooth.
:::

:::{prf:proof}
Suppose that $E$ has a countable Borel separating family $\{S_n\}$
({prf:ref}`prop-smooth-separating`). Each $S_n$ is an $E$-invariant
Borel set, hence meagre or comeagre. Let $C$ be the intersection of the sets
$S_n$ that are comeagre and of the complements of the others. This set is
comeagre and $E$-invariant, and any two of its points are $E$-equivalent.
Since $X$ is a nonempty Polish space, $C$ is nonempty
({prf:ref}`thm-baire-category`), so $C$ is an $E$-class, and a comeagre one,
a contradiction.
:::

:::{prf:theorem}
:label: thm-universal-orbit-er

There is an orbit equivalence relation of a Borel action of a Polish group to
which every orbit equivalence relation of a Borel action of a Polish group on a
standard Borel space is Borel reducible. It is
unique up to $\sim_B$; we denote it by $E_{\mathrm{orb}}$.
:::

% history

Classification by points of a standard Borel space is an idea from the theory of unitary
representations. In 1957 Mackey put a Borel structure on the set of the classes of irreducible
representations of a separable Banach $*$-algebra, and of a separable locally compact group (pp.
149 and 154 of {cite}`Mackey1957`). An algebra has a smooth dual if this structure is countably
separated, that is, if countably many Borel invariants describe the classes (p. 151 of
{cite}`Mackey1957`). The paper notes for equivalence relations in general that the quotient is
countably separated if and only if the relation has a countable complete set of real invariants
(p. 141 of {cite}`Mackey1957`). Glimm repeats the definitions in a paper of 1961 (pp. 591–592 of
{cite}`Glimm1961`), and proves there that a separable C*-algebra has a smooth dual exactly when it
is of type I (Theorem 2, p. 592 of {cite}`Glimm1961`). Mackey had conjectured this, in the paper
of 1957 with a slightly weaker condition, which is called metric smoothness (p. 163 of
{cite}`Mackey1957`). The word smooth of {prf:ref}`def-smooth` comes from there; tame and
concretely classifiable mean the same.

The two standard relations that are not smooth are older. Vitali used the cosets of the rational
numbers in 1905 to give a set of real numbers that is not Lebesgue measurable
{cite:p}`Vitali1905`, as Kanamori reports (pp. 7 and 71 of {cite}`Kanamori2010`), and the relation
is named after Vitali for this reason (p. 134 of {cite}`Gao2009`). Mackey gives the same relation
as a simple example of a quotient that is not countably separated (p. 141 of {cite}`Mackey1957`).
The relation $E_0$ is the prototype of the behaviour that is not smooth already in the opening
paragraph of Glimm's paper of 1961 on transformation groups (p. 124 of
{cite}`Glimm1961Transformation`), as Harrington, Kechris, and Louveau note (p. 906 of
{cite}`HKL1990`). It is also in Glimm's paper on C*-algebras of the same year, as the cosets of
the sequences with finitely many nonzero terms in the compact group of all sequences of zeros and
ones, and a theorem of Mackey shows there that the quotient is not countably separated (pp. 588
and 596 of {cite}`Glimm1961`). The paper on transformation groups shows that, for the actions of
second countable locally compact groups on second countable locally compact Hausdorff spaces, a
nonatomic ergodic measure exists exactly when the orbit equivalence relation is not smooth
(Theorem 1, pp. 124–133 of {cite}`Glimm1961Transformation`). Effros proved the same in 1965 for
the continuous actions of Polish groups that satisfy a condition on the closures of small pieces
of the orbits (Theorem 2.6, p. 42 of {cite}`Effros1965`). So {prf:ref}`prop-ergodic-not-smooth`
has a converse there (p. 906 of {cite}`HKL1990`).

Borel reductions between equivalence relations were introduced at the end of the 1980s, from two
sides. Friedman and Stanley compared in 1989 the isomorphism relations of classes of countable
structures, by maps that they call Borel embeddings (p. 895 of {cite}`FriedmanStanley1989`).
In the same paper they use the notion for arbitrary equivalence relations, in a form of Cantor's
theorem for Borel equivalence relations (p. 902 of {cite}`FriedmanStanley1989`).
Harrington, Kechris, and Louveau defined reductions and embeddings of arbitrary Borel
equivalence relations in 1990, and showed that $E_0$ embeds into every one of them that is not
smooth {cite:p}`HKL1990`. The reading of the order as a comparison of Borel cardinalities is
explained by Adams and Kechris {cite:p}`AdamsKechris2000`. {prf:ref}`thm-universal-orbit-er` is
due to Becker and Kechris, who deduce it from a universal action of the homeomorphism group of
the Hilbert cube, by the extension of actions from closed subgroups (Section 3.5 of
{cite}`BeckerKechris1996`).

The text follows Sections 5.1, 5.4, and 6.1 of Gao's book {cite:p}`Gao2009`. Some authors write
$\leq$ for $\leq_B$ and $\sqsubseteq$ for $\sqsubseteq_B$, and Becker and Kechris speak of
embeddings of equivalence relations.