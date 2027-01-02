(sec-orbit-classes)=
# Orbit equivalence relations and classes of groups

The classes of Polish groups studied on the pages about Polish groups, such as the
TSI, the CLI, and the locally compact groups ([](#sec-tsi),
[](#sec-cli), and [](#sec-locally-compact)), are reflected in the orbit
equivalence relations of their actions. Actions of locally compact groups
are essentially countable, those of CLI groups satisfy the Glimm–Effros
dichotomy and the topological Vaught conjecture, and it is known exactly which
products of countable abelian groups have only Borel orbit equivalence
relations.

:::{prf:theorem} Actions of locally compact groups
:label: thm-kechris

Let $G$ be a locally compact Polish group and $X$ a Borel $G$-space. Then there
is a Borel set that meets every orbit in a non-empty countable set, and $E^X_G$ is
essentially countable.
:::

:::{prf:remark}
:label: rem-thompson

There is a partial converse: every Polish group that is
not CLI has an action whose orbit equivalence relation is not essentially
countable. The full converse of {prf:ref}`thm-kechris` would say that a Polish group
is locally compact if all orbit equivalence relations of its actions are essentially countable.
:::

:::{prf:proposition}
:label: prop-lc-orbits

If a locally compact Polish group acts continuously on a Polish space, every
orbit is $F_\sigma$ and the orbit equivalence relation is Borel, indeed
$F_\sigma$. If a compact Polish group acts
continuously on a Polish space, the orbit equivalence relation is smooth; conversely, a Polish group all of whose Polish $G$-spaces have smooth orbit
equivalence relations is compact.
:::

:::{prf:theorem} Glimm–Effros dichotomy for CLI groups
:label: thm-becker

Let $G$ be a CLI Polish group and $X$ a Borel $G$-space. There is a Polish
topology on $X$ that makes the action continuous and in which every
$G_\delta$ orbit is closed. Consequently either
$E^X_G$ is smooth or $E_0\sqsubseteq_BE^X_G$: the Glimm–Effros dichotomy holds
for CLI groups.
:::

:::{prf:remark}
:label: rem-glimm-effros-history

{prf:ref}`thm-becker` contains the cases of abelian
Polish groups, of nilpotent Polish groups, and of TSI Polish groups. The TSI and nilpotent cases, and the case of countable products of locally compact
Polish groups, can also be proved through the class of GE groups below.
:::

:::{prf:definition} GE group
:label: def-ge-group

A Polish group $H$ is a *GE group* if, whenever $Y$ is a Polish $H$-space and
$y\in Y$ has a $G_\delta$ orbit, every $z\in Y$ whose orbit has the same closure
as that of $y$ lies in the orbit of $y$.
:::

:::{prf:theorem}
:label: thm-ge-groups

Locally compact Polish groups, TSI Polish groups, nilpotent Polish
groups, and countable products of locally compact Polish groups are GE groups. If $G$ is a GE group
and $X$ a Polish $G$-space, then exactly one of the following holds: $E^X_G$ is
smooth, or $E_0$ embeds continuously into $E^X_G$.
:::

:::{prf:definition} Tame and wild groups
:label: def-tame

A Polish group $G$ is *tame* if the orbit equivalence relation of every
Borel $G$-space is Borel, and *wild* otherwise.
:::

:::{prf:theorem} Tame products of countable abelian groups
:label: thm-solecki

Let $(H_n)$ be a sequence of countable abelian groups. Then
$\prod_nH_n$ is tame if and only if $H_n$ is torsion for all but finitely many
$n$ and, for every prime $p$ and all but finitely many $n$, the $p$-component of
$H_n$ is of the form $F\times\mathbb{Z}(p^\infty)^k$ with $F$ a finite $p$-group
and $k\in\mathbb{N}$. In particular, for a
countable abelian group $H$ the group $H^{\mathbb{N}}$ is tame if and only if
$H\cong\bigoplus_p\bigl(F_p\times\mathbb{Z}(p^\infty)^{n_p}\bigr)$, with $F_p$ a
finite abelian $p$-group and $n_p\in\mathbb{N}$. Thus $\mathbb{Z}^{\mathbb{N}}$ is wild, while
$\mathbb{Z}(2^\infty)^{\mathbb{N}}$ is a tame abelian Polish group that is not
locally compact.
:::

:::{prf:definition} Topological Vaught conjecture
:label: def-tvc

A Polish group $G$ satisfies the *topological Vaught conjecture* if every
Polish $G$-space has either countably many orbits or perfectly many orbits;
equivalently, the same holds for every Borel $G$-space. The statement that every Polish
group satisfies it is also called the topological Vaught conjecture.
:::

:::{prf:theorem} Topological Vaught conjecture for CLI groups
:label: thm-tvc-cli

Every CLI Polish group satisfies the topological Vaught conjecture. This includes the abelian
Polish groups, the nilpotent Polish groups, and the TSI
Polish groups. Tame, in
particular locally compact, Polish groups satisfy it as well, by Silver's theorem.
:::

% history

The topological Vaught conjecture is due to Miller, who stated it for continuous actions, after
the conjecture of Vaught on the number of countable models of a first-order theory (Section 6.2,
p. 88 of {cite}`BeckerKechris1996`). Becker and Kechris showed that the form for Borel actions
is equivalent (Corollary 1.3, p. 336 of {cite}`BeckerKechris1993`). For tame groups the
conjecture is a consequence of Silver's theorem of 1980 {cite:p}`Silver1980`. Sami proved it for
abelian Polish groups in 1994 (Corollary 2.2, p. 338 of {cite}`Sami1994`). A joint paper of Hjorth
and Solecki of 1999 proves it for the nilpotent Polish groups (Corollary 2.6, p. 2630 of
{cite}`HjorthSolecki1999`). The paper also proves the Glimm–Effros dichotomy for the groups $G$
that have a term $Z_k$ of the upper central series for which $G/Z_k$ is TSI or locally compact,
and notes that this implies the conjecture for these groups (Theorem 3.1, p. 2632 of
{cite}`HjorthSolecki1999`). Becker and Gao report that the case of the TSI groups is due to
Solecki (pp. 436–437 of {cite}`Becker1998`; pp. 155 and 220 of {cite}`Gao2009`). Becker's theorem,
published in 1998, covers all CLI groups and contains these cases (Corollaries 5.B.3 and 5.C.6
of {cite}`Becker1998`). The attributions follow Gao (Sections 6.5 and 9.5 of {cite}`Gao2009`).
For the locally compact groups the dichotomy goes back to Glimm, and Effros extended it to all
Polish groups whose orbit equivalence relation is $F_\sigma$, as Becker reports (pp. 398 and 431
of {cite}`Becker1998`). The class of GE groups was isolated by Hjorth in the book of 2000
(Definition 6.36, p. 107 of {cite}`Hjorth2000`), which is followed here in
{prf:ref}`def-ge-group` and {prf:ref}`thm-ge-groups`.

Around 1980 Sami asked whether the orbit equivalence relations of abelian Polish groups are
always Borel. The answer is negative, by {prf:ref}`thm-solecki`, which Solecki published in 1995
{cite:p}`Solecki1995`. The word tame for such groups was introduced by Becker and Kechris
(Section 7.4 of {cite}`BeckerKechris1996`).

Feldman, Hahn, and Moore showed in 1978 that an action of a locally compact group with a
quasi-invariant measure has a countable section that meets almost every orbit (Theorem 2.8, p.
192 of {cite}`FeldmanHahnMoore1978`). Kechris removed the measure in 1992 and obtained
{prf:ref}`thm-kechris` (Theorem 1.1, p. 283 of {cite}`Kechris1992`). Kechris also conjectured
the converse, as Hjorth reports (p. 126 of {cite}`Hjorth2000`). Thompson proved in 2006 the
partial converse in {prf:ref}`rem-thompson` (Corollary 1.3, p. 1109 of {cite}`Thompson2006`),
for which the text follows the introduction of a paper by Malicki (Section 1 of
{cite}`Malicki2011`). The converse was proved for the closed subgroups of isometry groups of
locally compact metric spaces, among them all non-archimedean Polish groups, by Kechris,
Malicki, Panagiotopoulos, and Zielinski {cite:p}`KechrisMalickiPanagiotopoulosZielinski2022`.
That a compact group acts smoothly is in Zimmer's book of 1984 (Corollary 2.1.13, p. 12 of
{cite}`Zimmer1984`), and Solecki calls it folklore (p. 1882 of {cite}`Solecki2000Actions`). The
characterisation of compact groups in {prf:ref}`prop-lc-orbits` is due to Solecki, and answered
a question of Kechris (Theorem 1.1, p. 1882 of {cite}`Solecki2000Actions`).
