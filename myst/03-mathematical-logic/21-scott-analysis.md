(sec-scott-analysis)=
# The Scott analysis

Scott's isomorphism theorem says that a countable structure is determined up to isomorphism by a
single $L_{\omega_1\omega}$ sentence. The ranks of these sentences measure the
complexity of isomorphism: on an invariant Borel class, isomorphism is Borel
exactly when the Scott ranks of its members are bounded below $\omega_1$, and
then it is reducible to an iterated Friedman–Stanley jump. A
topological version of the analysis applies to every Polish $S_\infty$-space,
and leads to a description of the orbit equivalence relations of $S_\infty$ in low potential Borel
classes.

:::{prf:definition} Quantifier rank and $\alpha$-equivalence
:label: def-alpha-equivalence

The *quantifier rank* $\mathrm{qr}(\varphi)$ of an $L_{\omega_1\omega}$
formula is $0$ for atomic formulas, unchanged by negation, the supremum of the
ranks of the members for countable conjunctions and disjunctions, and increased
by $1$ by a quantifier. For
$M,N\in\mathrm{Mod}(L)$, tuples $a,b$ of the same length, and $\alpha<\omega_1$,
$(M,a)\equiv_\alpha(N,b)$ if $M\models\varphi[a]\iff N\models\varphi[b]$ for every
formula $\varphi$ with $\mathrm{qr}(\varphi)\leq\alpha$; $M\equiv_\alpha N$ is the
case of empty tuples, and $(M,a)\equiv_\infty(N,b)$ means
$(M,a)\equiv_\alpha(N,b)$ for all $\alpha<\omega_1$. For each $M$, $a$, and $\alpha$
there is a *canonical Scott formula* $\varphi^{M,a}_\alpha$ of rank $\alpha$
such that $(M,a)\equiv_\alpha(N,b)$ if and only if $N\models\varphi^{M,a}_\alpha[b]$.
:::

:::{prf:lemma} Equivalence in all ranks
:label: lem-karp

For countable structures $M,N$ and tuples $a,b$, $(M,a)\equiv_\infty(N,b)$ if and
only if there is an isomorphism of $M$ onto $N$ that maps $a$ to $b$. In
particular, $M\equiv_\infty N$ if and only if $M\cong N$.
:::

:::{prf:definition} Scott rank and Scott sentence
:label: def-scott-rank

The *Scott rank* $\mathrm{sr}(M)$ of $M\in\mathrm{Mod}(L)$ is the least
ordinal $\alpha$ such that, for all tuples $a,b$ of the same length,
$\varphi^{M,a}_\alpha=\varphi^{M,b}_\alpha$ implies
$\varphi^{M,a}_{\alpha+1}=\varphi^{M,b}_{\alpha+1}$. The *canonical Scott
sentence* $\varphi_M$ of $M$ is the conjunction of $\varphi^{M,\emptyset}_{\mathrm{sr}(M)}$
with, for every $n$ and every $a\in\mathbb{N}^n$, the sentence
$\forall v_0\dots\forall v_{n-1}\bigl(\varphi^{M,a}_{\mathrm{sr}(M)}\to\varphi^{M,a}_{\mathrm{sr}(M)+1}\bigr)$.
:::

:::{prf:theorem} Scott's isomorphism theorem
:label: thm-scott

For $M,N\in\mathrm{Mod}(L)$ the following are equivalent.

1. $M\cong N$.
1. $N\models\varphi_M$.
1. $\varphi_M=\varphi_N$.
:::

:::{prf:definition} Iterated jumps
:label: def-iterated-jumps

Define equivalence relations ${=^{\alpha+}}$, for $\alpha<\omega_1$, on
products of copies of $\mathcal{N}$ by ${=^{0+}}=\mathrm{id}(\mathcal{N})$,
${=^{(\alpha+1)+}}=({=^{\alpha+}})^+$ ({prf:ref}`def-jump`), and, for a
limit $\lambda$, ${=^{\lambda+}}$ the product of the relations ${=^{\alpha+}}$,
$\alpha<\lambda$. Each ${=^{\alpha+}}$ is a $\boldsymbol{\Pi}^0_{1+2\alpha}$
equivalence relation, Borel bireducible with an orbit equivalence relation of
$S_\infty$.
:::

:::{prf:theorem}
:label: thm-borel-isomorphism-scott

Let $\varphi$ be an $L_{\omega_1\omega}$ sentence. The following are equivalent.

1. $\cong_\varphi$ is Borel.
1. There is $\alpha<\omega_1$ such that $\cong_\varphi$ coincides with
   $\equiv_\alpha$ on $\mathrm{Mod}(\varphi)$.
1. There is $\alpha<\omega_1$ such that $\mathrm{sr}(M)<\alpha$ for every
   $M\in\mathrm{Mod}(\varphi)$.
1. There is $\alpha<\omega_1$ such that ${\cong_\varphi}\leq_B{=^{\alpha+}}$.

Each $\equiv_\alpha$ is a Borel equivalence relation whose classes are
$\boldsymbol{\Pi}^0_{1+2\alpha}$, and it is Borel reducible to ${=^{\alpha+}}$.
:::

:::{prf:corollary}
:label: cor-borel-s-infinity-orbits

Let $G$ be a closed subgroup of $S_\infty$ and $X$ a standard Borel $G$-space.
Then $E^X_G$ is Borel if and only if $E^X_G\leq_B{=^{\alpha+}}$ for some
$\alpha<\omega_1$.
:::

:::{prf:remark}
:label: rem-scott-rank-bounds

The Scott rank $\mathrm{sr}(M)$ is at most the least ordinal not computable
relative to $M$. The quantifier rank of the
canonical Scott sentence of $M$ is at most $o(M)+\omega$, where $o(M)$ is the least
ordinal of an admissible set on which $M$ lives. Moreover, $\cong_\varphi$ is Borel if and only if,
for some $\alpha<\omega_1$, every model $M$ of $\varphi$ with
$\mathrm{sr}(M)>\alpha$ has Scott rank below the least ordinal not computable
relative to $M$.
:::

:::{prf:theorem} Topological Scott analysis
:label: thm-hjorth-scott

Let $X$ be a Polish $S_\infty$-space. A
transfinite recursion on the basic open sets of $X$ and of $S_\infty$ assigns to each $x\in X$ a
countable ordinal $\gamma(x)$ and an invariant $\varphi(x)$, a hereditarily
countable set, such that $x\mathrel{E^X_{S_\infty}}y$ if and only if
$\varphi(x)=\varphi(y)$. The same argument
applies to every Polish group with a neighbourhood base at the identity of
clopen subgroups, that is, to every closed subgroup of $S_\infty$.
:::

:::{prf:definition} Potential Borel classes
:label: def-potential-class

An equivalence relation $E$ on a Polish space $X$ is *potentially
$\boldsymbol{\Pi}^0_\alpha$*, or *potentially
$\boldsymbol{\Sigma}^0_\alpha$*, if there is a Polish topology on $X$, finer
than the given one, in which $E$ is a $\boldsymbol{\Pi}^0_\alpha$, or
$\boldsymbol{\Sigma}^0_\alpha$, subset of $X\times X$. Such an equivalence relation is Borel. For
an orbit equivalence relation $E^X_G$ of a Polish $G$-space, being potentially
$\boldsymbol{\Pi}^0_\alpha$ is the same as being Borel reducible to a
$\boldsymbol{\Pi}^0_\alpha$ equivalence relation on a Polish space, and likewise
for $\boldsymbol{\Sigma}^0_\alpha$.
:::

:::{prf:proposition}
:label: prop-low-potential-classes

Let $E$ be an equivalence relation on a Polish space.

1. $E$ is potentially $\boldsymbol{\Sigma}^0_1$ if and only if
   $E\leq_B\mathrm{id}(\mathbb{N})$, if and only if $E$ is Borel with countably
   many classes.
1. $E$ is potentially $\boldsymbol{\Pi}^0_1$ if and only if it is potentially
   $\boldsymbol{\Pi}^0_2$, if and only if it is smooth.
:::

:::{prf:theorem} Orbit equivalence relations of $S_\infty$ in low potential classes
:label: thm-hkl-potential

Let $X$ be a Polish $S_\infty$-space and $E=E^X_{S_\infty}$.

1. $E$ is potentially $\boldsymbol{\Pi}^0_3$ if and only if $E\leq_B{=^+}$.
1. The following are equivalent: $E$ is potentially
   $\boldsymbol{\Sigma}^0_2$; $E$ is potentially $\boldsymbol{\Sigma}^0_3$; $E$
   is essentially countable.
:::

% history

The theorem that a countable structure is determined up to isomorphism by one sentence of
$L_{\omega_1\omega}$ is in a paper of Scott for a symposium of 1963, printed in 1965
{cite:p}`Scott1965`, to which Nadel and Hodges credit it (p. 275 of {cite}`Nadel1974`, p. 129 of
{cite}`Hodges1993`). Another paper of Scott, of 1964, refers to this result and proves a more
general one without logic: for every closed group of permutations of the natural numbers, the
orbits of its action on the sets of natural numbers are Borel sets (pp. 117–122 of
{cite}`Scott1964`). Barwise takes the canonical Scott sentences from a proof of Chang of 1968
(Notes 6.15, p. 303 of {cite}`Barwise1975`). In the volume of Scott's paper of 1965 Karp
characterised the structures that satisfy the same infinitary sentences by systems of partial
isomorphisms ({cite}`Karp1965`, p. 293 of {cite}`Barwise1975`), whence {prf:ref}`lem-karp`;
Barwise and Eklof spelled out the case of countable structures in 1970, for formulas of bounded
quantifier rank (Corollary 1.4, p. 33 of {cite}`BarwiseEklof1970`). In 1974 Nadel bounded the
ranks by means of admissible sets: the Scott rank of a structure is at most $o(A)$ for every
admissible set $A$ on which the structure lives, whence the bound $o(M)+\omega$ on the quantifier
rank of the canonical Scott sentence (Theorem 3.3 and the argument before it, p. 278 of
{cite}`Nadel1974`). Barwise and Sacks found this independently (p. 279 of {cite}`Nadel1974`). Gao
proves the bound on the Scott rank by means of computable well-orders (Theorem 12.3.3 of
{cite}`Gao2009`). Gao credits the criterion at the end of {prf:ref}`rem-scott-rank-bounds` to
Sacks (Theorem 12.3.4 of {cite}`Gao2009`).

In 1989 Friedman and Stanley compared the classes of well-founded trees of bounded countable rank,
up to isomorphism (Section 1.2 of {cite}`FriedmanStanley1989`); Gao explains that these are, in
essence, the iterated jumps (Section 13.2 of {cite}`Gao2009`). Becker and Kechris proved in 1996
that isomorphism on an invariant Borel class is Borel exactly when the Scott ranks are bounded
below $\omega_1$, and that every Borel orbit equivalence relation of $S_\infty$ is reducible to
isomorphism of well-founded extensional relations of bounded countable rank (Sections 7.1 and 7.3
of {cite}`BeckerKechris1996`); this is {prf:ref}`cor-borel-s-infinity-orbits` in another form.
Friedman extended this in 2000 to all Borel equivalence relations that admit classification by
countable structures (Theorem 1.5, pp. 64–65 of {cite}`Friedman2000`).

Potential Borel classes appear in a paper of Louveau of 1994. Harrington had shown with the
iterated jumps of equality that for every Borel class there is a Borel equivalence relation that
is not Borel reducible to one in that class, by a delicate forcing argument, and Louveau gives a
different and much simpler proof (pp. 151–152 of {cite}`Louveau1994`). Item (2) of
{prf:ref}`prop-low-potential-classes` is in essence a corollary of the Glimm–Effros dichotomy of
Harrington, Kechris, and Louveau of 1990 (Corollary 1.2 of {cite}`HKL1990`). Hjorth, Kechris, and
Louveau determined the potential classes of the Borel orbit equivalence relations of closed
subgroups of $S_\infty$ in 1998, together with the invariants that classify them
{cite:p}`HKL1998`. {prf:ref}`thm-hkl-potential` gives the lowest cases. The case of
$\boldsymbol{\Sigma}^0_2$ was known from the work of Hjorth and Kechris on countable models
(Theorem 3.8 of {cite}`HjorthKechris1996`). Hjorth's book of 2000 recasts the Scott analysis for
arbitrary Polish $S_\infty$-spaces, as in {prf:ref}`thm-hjorth-scott` (Section 6.1 of
{cite}`Hjorth2000`), and then extends it to actions of all Polish groups (Section 6.2 of
{cite}`Hjorth2000`).

The text follows Chapter 12 of Gao's book {cite:p}`Gao2009`, with the bound of Nadel from the
original paper. Other definitions of the Scott rank are in use; Montalbán proposed one in 2015
that is tied to the complexity of the Scott sentences of the structure (Theorem 1.1 and Definition
1.2 of {cite}`Montalban2015`), and uses it in a book of 2026 (Definition 2.3.4, p. 23, and Theorem
2.4.3, p. 27 of {cite}`Montalban2026`).