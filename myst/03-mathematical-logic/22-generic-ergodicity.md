(sec-generic-ergodicity)=
# Generic ergodicity

Non-reducibility results in invariant descriptive set theory are mostly proved
by Baire category. If every invariant Borel set of a Polish $G$-space is meagre
or comeagre, every Baire measurable invariant map into a Polish space is
constant on a comeagre set; when moreover the orbits are meagre, no such map
can be a reduction. Replacing the identity of a Polish space by another
equivalence relation $F$ gives the notion of generic $F$-ergodicity, the form in
which Hjorth's turbulence theorem is proved.

:::{prf:definition} Properly generically ergodic actions
:label: def-properly-generically-ergodic

Let $G$ be a Polish group and $X$ a Polish $G$-space. The action is
*properly generically ergodic* if every orbit is dense and every orbit is
meagre. More generally, an equivalence
relation $E$ on a Polish space is *properly generically ergodic* if it is
generically ergodic ({prf:ref}`def-generically-ergodic`) and every
$E$-class is meagre.
:::

:::{prf:theorem}
:label: thm-invariant-maps-constant

Let $G$ be a Polish group and $X$ a Polish $G$-space such that $E^X_G$ is
generically ergodic, and let $f$ be a Baire measurable map
({prf:ref}`def-baire-property`) from a comeagre
subset of $X$ to $2^{\mathbb{N}}$ that is $G$-invariant, that is,
$f(x)=f(y)$ whenever $x\mathrel{E^X_G}y$. Then $f$ is constant on a comeagre
subset of $X$. The same holds for Baire measurable invariant maps into $\mathbb{R}$ when every orbit
is dense.
:::

:::{prf:proof}

*Proof of the last statement.* If $X$ is empty there is nothing to prove. Otherwise let $C$ be a comeagre set
on which $f$ is continuous. By
{prf:ref}`cor-comeagre-translates` the points $x$ with $g\cdot x\in C$ for
comeagre many $g\in G$ form a comeagre set, which is nonempty
({prf:ref}`thm-baire-category`); fix such an $x$. The orbit of $x$
is dense, and the points $g\cdot x$ with $g\cdot x\in C$ are dense in it, so
$[x]_G\cap C$ is dense in $C$. As $f$ is constant on $[x]_G$ and continuous on
$C$, it is constant on $C$.
:::

:::{prf:lemma}
:label: lem-dense-orbits-gdelta

Let $G$ be a Polish group and $X$ a Polish $G$-space with a dense orbit. Then the
union of the dense orbits is an invariant dense $G_\delta$ subset of $X$. If moreover every orbit is meagre, this set is a
properly generically ergodic Polish $G$-space, and $E^X_G\not\leq_B\mathrm{id}(Y)$
for every Polish space $Y$.
:::

:::{prf:proof}

*Proof of the first statement.* Let $(U_n)$ enumerate the nonempty basic open subsets of $X$. For each $n$, the
set of $x$ whose orbit meets $U_n$ is $\bigcup_{g\in G}g^{-1}\cdot U_n$, an
invariant open set; it is dense, since it contains the dense orbit. The union of
the dense orbits is the intersection of these sets.
:::

:::{prf:definition} Generic $F$-ergodicity
:label: def-generically-f-ergodic

Let $E$ and $F$ be equivalence relations on Polish spaces $X$ and $Y$. A map
$f\colon X\to Y$ is a *homomorphism* of $E$ to $F$ if $x_1\mathrel{E}x_2$
implies $f(x_1)\mathrel{F}f(x_2)$, and a *generic homomorphism* if it is
defined on a comeagre set $C_0$ and is a homomorphism of the restriction of $E$
to some comeagre $C_1\subseteq C_0$. The relation $E$ is *generically
$F$-ergodic* if for every Baire measurable generic homomorphism $f$ of $E$ to $F$
there is a comeagre set $C\subseteq X$ such that $f(x_1)\mathrel{F}f(x_2)$ for all
$x_1,x_2\in C$, and *properly generically $F$-ergodic* if moreover every
$E$-class is meagre.
:::

:::{prf:proposition}
:label: prop-generic-ergodicity-identity

Let $G$ be a Polish group and $X$ a Polish $G$-space. Then $E^X_G$ is generically
ergodic if and only if it is generically $\mathrm{id}(2^{\mathbb{N}})$-ergodic.
:::

:::{prf:lemma}
:label: lem-generic-ergodicity-nonreduction

Let $E$ and $F$ be equivalence relations on Polish spaces $X$ and $Y$, with $X$
nonempty. If $E$ is
properly generically $F$-ergodic, there is no Baire measurable reduction of $E$
to $F$, nor of the restriction of $E$ to any comeagre subset of $X$; in
particular $E\not\leq_BF$.
:::

:::{prf:proof}
If $f$ were a Baire measurable reduction of $E$ to $F$, it would be a
homomorphism, so $f(x_1)\mathrel{F}f(x_2)$ for all $x_1,x_2$ in some comeagre set
$C$. Since $X$ is a nonempty Polish space, $C$ is not meagre, and in particular
not empty ({prf:ref}`thm-baire-category`). As $f$ is a reduction, $C$ would
lie in the $E$-class of any of its points, which is meagre, a contradiction.
The same argument applies on a comeagre subset of $X$. A Borel reduction is Baire
measurable ({prf:ref}`prop-baire-property` (1)), so $E\not\leq_BF$.
:::

:::{prf:remark}
:label: rem-generic-ergodicity-uses

In this terminology, {prf:ref}`thm-dense-orbit-e0` says that a properly
generically ergodic orbit equivalence relation on a nonempty Polish space
continuously embeds $E_0$. Hjorth's turbulence theorem
({prf:ref}`thm-hjorth-turbulence`) is proved by showing that a turbulent
orbit equivalence relation is generically $E^Y_{S_\infty}$-ergodic for every
Polish $S_\infty$-space $Y$, and the theorem that $E_1$ is not reducible to an orbit equivalence relation
({prf:ref}`thm-e1-orbit`) by a similar analysis of generic homomorphisms.
:::

% history

Glimm in 1961, for locally compact groups (Theorem 1, p. 124 of {cite}`Glimm1961Transformation`),
and Effros in 1965, for Polish groups (Theorem 2.6, p. 42 of {cite}`Effros1965`), determined when
countably many Borel sets separate the points of the orbit space of an action. Harrington,
Kechris, and Louveau extended their dichotomy to all Borel equivalence relations in 1990 (p. 906
of {cite}`HKL1990`). Hjorth remarks that the results on invariant maps in
{prf:ref}`thm-invariant-maps-constant` and {prf:ref}`lem-dense-orbits-gdelta` are implicit in
classical papers, such as that of Glimm, and appeared independently in several places (Section
3.4.1 of {cite}`Hjorth2000`).

Generic $F$-ergodicity was defined by Hjorth, as a tool for the theory of turbulence. The aim was
to find, for classification by countable structures, a parallel to the classical results on
classification by points of a Polish space (Definition 3.6 and Section 3.4.1 of
{cite}`Hjorth2000`). The theory dates from the middle of the 1990s. A survey of Hjorth and
Kechris of 1997 states the theorem on turbulent actions (Theorem 8.1, p. 337 of
{cite}`HjorthKechris1997`), and the proofs are in Hjorth's book of 2000. For one example, the
density ideal, Friedman and Stanley had announced in 1989 that the equivalence relation of its
cosets does not admit classification by countable structures (p. 896 of
{cite}`FriedmanStanley1989`), as Hjorth records (Section 3.4.2 of {cite}`Hjorth2000`); Friedman
published a proof in 2000 (Section 2 of {cite}`Friedman2000`). Kechris and Sofronidis established
generic ergodicity with respect to the actions of $S_\infty$ for the unitary and the self-adjoint
operators up to unitary equivalence {cite:p}`KechrisSofronidis2001`.

Kechris and Louveau proved in 1997 that $E_1$ is not Borel reducible to an orbit equivalence
relation of a Polish group (Theorem 4.2 of {cite}`KechrisLouveau1997`). The proof by generic
homomorphisms, to which {prf:ref}`rem-generic-ergodicity-uses` refers, is due to Hjorth (Theorem
8.2, pp. 149–151 of {cite}`Hjorth2000`), and is given by Gao too (Section 10.6 of
{cite}`Gao2009`).

The text follows Section 3.1 of Hjorth's book {cite:p}`Hjorth2000` and Section 10.1 of Gao's book
{cite:p}`Gao2009`. Hjorth calls an action properly generically ergodic when every orbit is dense
and meagre; Gao asks that the orbit equivalence relation be generically ergodic with meagre
classes. The definition of generic $F$-ergodicity with homomorphisms that are defined on a
comeagre set is Gao's; in the definitions of Hjorth and of Kechris (Definition 12.1 of
{cite}`Kechris2002`) they are defined everywhere.