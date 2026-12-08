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
meagre (Definition 3.1 of {cite}`Hjorth2000`). More generally, an equivalence
relation $E$ on a Polish space is *properly generically ergodic* if it is
generically ergodic ({prf:ref}`def-generically-ergodic`) and every
$E$-class is meagre (Definition 10.1.6 of {cite}`Gao2009`).
:::

:::{prf:theorem}
:label: thm-invariant-maps-constant

Let $G$ be a Polish group and $X$ a Polish $G$-space such that $E^X_G$ is
generically ergodic, and let $f$ be a Baire measurable map from a comeagre
subset of $X$ to $2^{\mathbb{N}}$ that is $G$-invariant, that is,
$f(x)=f(y)$ whenever $x\mathrel{E^X_G}y$. Then $f$ is constant on a comeagre
subset of $X$ (Propositions 10.1.1 and 10.1.2 of {cite}`Gao2009`). Hjorth proves
the same for Baire measurable invariant maps into $\mathbb{R}$ when every orbit
is dense (Theorem 3.2 of {cite}`Hjorth2000`).
:::

:::{prf:proof}

*Proof of Hjorth's version.* If $X$ is empty there is nothing to prove. Otherwise let $C$ be a comeagre set
on which $f$ is continuous (Lemma 2.49 of {cite}`Hjorth2000`). By
{prf:ref}`cor-comeagre-translates` the points $x$ with $g\cdot x\in C$ for
comeagre many $g\in G$ form a comeagre set, which is nonempty
({prf:ref}`thm-baire-category`); fix such an $x$. The orbit of $x$
is dense, and the points $g\cdot x$ with $g\cdot x\in C$ are dense in it, so
$[x]_G\cap C$ is dense in $C$. As $f$ is constant on $[x]_G$ and continuous on
$C$, it is constant on $C$ (Theorem 3.2 of {cite}`Hjorth2000`).
:::

:::{prf:lemma}
:label: lem-dense-orbits-gdelta

Let $G$ be a Polish group and $X$ a Polish $G$-space with a dense orbit. Then the
union of the dense orbits is an invariant dense $G_\delta$ subset of $X$
(Lemma 3.4 of {cite}`Hjorth2000`). If moreover every orbit is meagre, this set is a
properly generically ergodic Polish $G$-space, and $E^X_G\not\leq_B\mathrm{id}(Y)$
for every Polish space $Y$ (Corollaries 3.3 and 3.5 of {cite}`Hjorth2000`).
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
$E$-class is meagre (Definitions 10.1.3, 10.1.4 and 10.1.6 of {cite}`Gao2009`; Definition 3.6 of {cite}`Hjorth2000`).
:::

:::{prf:proposition}
:label: prop-generic-ergodicity-identity

Let $G$ be a Polish group and $X$ a Polish $G$-space. Then $E^X_G$ is generically
ergodic if and only if it is generically $\mathrm{id}(2^{\mathbb{N}})$-ergodic
(Lemma 10.1.5 of {cite}`Gao2009`).
:::

:::{prf:lemma}
:label: lem-generic-ergodicity-nonreduction

Let $E$ and $F$ be equivalence relations on Polish spaces $X$ and $Y$, with $X$
nonempty. If $E$ is
properly generically $F$-ergodic, there is no Baire measurable reduction of $E$
to $F$, nor of the restriction of $E$ to any comeagre subset of $X$; in
particular $E\not\leq_BF$ (Lemma 10.1.7 of {cite}`Gao2009`).
:::

:::{prf:proof}
If $f$ were a Baire measurable reduction of $E$ to $F$, it would be a
homomorphism, so $f(x_1)\mathrel{F}f(x_2)$ for all $x_1,x_2$ in some comeagre set
$C$. Since $X$ is a nonempty Polish space, $C$ is not meagre, and in particular
not empty ({prf:ref}`thm-baire-category`). As $f$ is a reduction, $C$ would
lie in the $E$-class of any of its points, which is meagre, a contradiction.
The same argument applies on a comeagre subset of $X$.
:::

:::{prf:remark}
:label: rem-generic-ergodicity-uses

In this terminology, {prf:ref}`thm-dense-orbit-e0` says that a properly
generically ergodic orbit equivalence relation on a nonempty Polish space
continuously embeds $E_0$
(Section 10.1 of {cite}`Gao2009`). Hjorth's turbulence theorem
({prf:ref}`thm-hjorth-turbulence`) is proved by showing that a turbulent
orbit equivalence relation is generically $E^Y_{S_\infty}$-ergodic for every
Polish $S_\infty$-space $Y$ (Theorem 3.18 of {cite}`Hjorth2000`), and the theorem of
Kechris and Louveau that $E_1$ is not reducible to an orbit equivalence relation
({prf:ref}`thm-e1-orbit`) by a similar analysis of generic homomorphisms
(Section 10.6 of {cite}`Gao2009`).
:::
