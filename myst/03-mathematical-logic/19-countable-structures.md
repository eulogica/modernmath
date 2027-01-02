(sec-countable-structures)=
# Classification by countable structures

Isomorphism of countable structures is the orbit equivalence relation of the
logic action of $S_\infty$ on $\mathrm{Mod}(L)$ ({prf:ref}`def-logic-action`),
a universal Borel $S_\infty$-space when $L$ has relation symbols of unbounded
arity ({prf:ref}`thm-logic-action-universal`). Classifying a problem by countable structures,
considered up to isomorphism, is a natural generalisation of concrete
classification. Isomorphism of countable graphs, trees, linear orders, groups,
and fields is the most complicated problem of this kind, and it is not Borel.
Above every Borel equivalence relation sits its Friedman–Stanley jump.

:::{prf:definition} Classification by countable structures
:label: def-classifiable

An equivalence relation $E$ *admits classification by countable
structures* if $E\leq_B{\cong_L}$ for some countable language $L$.
:::

:::{prf:theorem} Actions of closed subgroups of $S_\infty$
:label: thm-non-archimedean-classifiable

Let $G$ be a closed subgroup of $S_\infty$ and $X$ a Polish $G$-space. Then
$E^X_G$ admits classification by countable structures.
:::

:::{prf:definition} Borel complete classes
:label: def-borel-complete

A class $\mathcal{C}$ of countable structures that is an invariant Borel subset
of $\mathrm{Mod}(L)$ is *Borel complete* if isomorphism on $\mathcal{C}$
is Borel bireducible with the universal orbit equivalence relation of Borel
$S_\infty$-spaces. Elsewhere $\mathcal{C}$ is called Borel complete if every invariant Borel class of countable
structures is Borel reducible to it.
:::

:::{prf:theorem}
:label: thm-graphs-complete

The class of countable graphs is Borel complete.
:::

:::{prf:theorem} Trees, linear orders, groups, and fields
:label: thm-friedman-stanley-complete

The classes of countable trees and of countable linear orders are Borel
complete. So are the class of countable
groups and the class of countable fields of
characteristic $0$.
:::

:::{prf:theorem} Complexity of isomorphism
:label: thm-complete-analytic

The isomorphism relation of a Borel complete class is a complete analytic set. In particular, isomorphism of countable
graphs is analytic but not Borel.
:::

:::{prf:definition} The Friedman–Stanley jump
:label: def-jump

Let $E$ be a Borel equivalence relation on a standard Borel space $X$. Its
*jump* $E^+$ is the equivalence relation on $X^{\mathbb{N}}$ given by
$(x_n)\mathrel{E^+}(y_n)$ if and only if
$\{[x_n]_E : n\in\mathbb{N}\}=\{[y_n]_E : n\in\mathbb{N}\}$. It is Borel, and $E\leq_BE^+$. We write
${=^+}$ for $\mathrm{id}(2^{\mathbb{N}})^+$, which identifies two sequences of
points of $2^{\mathbb{N}}$ when they enumerate the same set.
:::

:::{prf:theorem} Jumps are strictly more complicated
:label: thm-jump-increases

If $E$ is a Borel equivalence relation with more than one class, then
$E<_BE^+$. The proof, by Borel diagonalisation, uses Borel determinacy
({prf:ref}`thm-borel-determinacy`).
:::

:::{prf:proposition}
:label: prop-countable-below-jump

Every countable Borel equivalence relation is Borel reducible to ${=^+}$; in
particular $E_\infty\leq_B{=^+}$.
:::

:::{prf:proof}
Let $E$ be a countable Borel equivalence relation on $X$. By
{prf:ref}`thm-feldman-moore`, $E=E^X_G$ for a Borel action of a countable
group $G=\{g_0,g_1,\dots\}$. By {prf:ref}`thm-isomorphism-theorem` there is
a Borel injection $i\colon X\to2^{\mathbb{N}}$. The map
$f(x)=(i(g_n\cdot x))_n$ is Borel, and $f(x)$ enumerates the set $i([x]_E)$.
Since $i$ is injective, $x\mathrel{E}y$ if and only if $i([x]_E)=i([y]_E)$, if
and only if $f(x)\mathrel{=^+}f(y)$.
:::

:::{prf:remark}
:label: rem-jump-orbit

On the set of injective sequences in $(2^{\mathbb{N}})^{\mathbb{N}}$, ${=^+}$
is the orbit equivalence relation of $S_\infty$ permuting the coordinates, and
${=^+}$ is Borel bireducible with its restriction to that set. So ${=^+}$ admits classification by countable
structures.
:::

% history

In 1974 Vaught studied the Borel sets of countable structures that are invariant under isomorphism
as a case of the invariant sets of a group action {cite:p}`Vaught1974`. The comparison of classes
of countable structures by Borel maps begins with the paper of Friedman and Stanley of 1989
{cite:p}`FriedmanStanley1989`, one of the two papers from which the theory of Borel reducibility
started, independently of each other; the other is that of Harrington, Kechris, and Louveau
({cite}`HKL1990`; p. 61 of {cite}`Friedman2000`). Friedman and Stanley wished to measure how
complicated a class of structures is, and called an invariant Borel class complete when every
other such class has a Borel map into it that is well defined and injective on isomorphism types.
They used without proof that the class of binary relations is complete. That graphs can code other
structures was known in model theory: Hodges proves it for finite signatures, and notes that a
paper of Lavrov of 1963 has essentially the same version (Theorem 5.5.1 and p. 261 of
{cite}`Hodges1993`). Friedman and Stanley showed that trees and linear orders are complete
(Theorems 1 and 3 of {cite}`FriedmanStanley1989`), and that isomorphism on a complete class is a
complete analytic set (Theorem 4 of {cite}`FriedmanStanley1989`). For groups they refer to Mekler,
who had coded graphs into nilpotent groups of class $2$ and prime exponent in 1981, for the
purposes of stability theory {cite:p}`Mekler1981`. They stated the completeness of the class of
fields for every characteristic (Theorem 10 of {cite}`FriedmanStanley1989`), with a proof in
characteristic $0$; a note added in proof records that the case of prime characteristic needs
further arguments, and refers to Shapiro (p. 913 of {cite}`FriedmanStanley1989`). Shapiro's paper
of 1990 proves the theorem on composites of algebraically closed fields that is used, in every
characteristic, and indicates how the construction is changed in characteristic $2$ (Theorem 1.5,
p. 178, and p. 179 of {cite}`Shapiro1990`). Friedman and Stanley conjectured that the torsion-free
abelian groups are Borel complete too, which Paolini and Shelah proved in 2024
{cite:p}`PaoliniShelah2024`.

The jump also goes back to Friedman and Stanley. They compared the classes of well-founded trees
of bounded rank by a theorem that they called Cantor's theorem for Borel equivalence relations
(Section 1.2 of {cite}`FriedmanStanley1989`). Their relation on $X^{\mathbb{N}}$ also compares how
often each class occurs. The jump of {prf:ref}`def-jump`, which does not count, is in a paper of
Louveau of 1994, with the statement of {prf:ref}`thm-jump-increases` and with another jump
operator, for which he proves the analogous theorem in a simpler way (pp. 151 and 154 of
{cite}`Louveau1994`). The theorem of Friedman and Stanley rests on Friedman's results on Borel
diagonalisation (p. 901 of {cite}`FriedmanStanley1989`). Let $E$ be a Borel equivalence relation
on $\mathbb{R}$, and let a Borel function map sequences of reals to reals, in such a way that the
class of the value depends only on the set of the classes of the terms. Friedman proved in 1981,
by Borel determinacy, that for some sequence the value is equivalent to one of the terms
(Proposition D and Theorem 3.2, p. 235, and Corollary 3.3, p. 239 of {cite}`Friedman1981`). The
same paper shows that every proof needs uncountably many iterations of the power set operation
(Corollary 3.4, p. 239 of {cite}`Friedman1981`). According to Gao, the original proof uses forcing
and Borel determinacy; Gao gives a proof due to Harrington, by Borel determinacy and effective
descriptive set theory (Section 8.3 of {cite}`Gao2009`).

Becker and Kechris proved in their book of 1996 that the logic action of a language with relation
symbols of unbounded arity is a universal Borel $S_\infty$-space (Theorem 2.7.3 of
{cite}`BeckerKechris1996`). {prf:ref}`thm-non-archimedean-classifiable` is derived from it. In the
same year Hjorth and Kechris studied the countable models of a sentence whose isomorphism relation
is Borel reducible to a countable Borel equivalence relation {cite:p}`HjorthKechris1996`. Hjorth
then asked of arbitrary equivalence relations whether they admit classification by countable
structures (Question 3.4 of {cite}`Hjorth1998ICM`). His book of 2000 gives the definition used
here (Definition 2.38 of {cite}`Hjorth2000`), and a criterion for an orbit equivalence relation to
have no such classification, which is the subject of [](#sec-turbulence).

The text follows the books of Hjorth {cite:p}`Hjorth2000` and Gao (Chapters 8, 10, and 13 of
{cite}`Gao2009`). {prf:ref}`def-borel-complete` is that of Gao; the other definition mentioned
there is that of Friedman and Stanley (Definition 3 of {cite}`FriedmanStanley1989`).
