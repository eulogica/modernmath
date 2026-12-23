(sec-veech)=
# Veech's theorem

For locally compact groups the universal minimal flow is as large as it can
be: the group acts on it freely.

:::{prf:theorem} Veech's theorem
:label: thm-veech

Every locally compact group $G$ acts freely on its greatest ambit $S(G)$
({prf:ref}`prop-greatest-ambit`): $gx\neq x$ for all $x\in S(G)$ and all
$g\neq 1$. In particular, $G$ acts freely on $M(G)$
({prf:ref}`cor-umf-in-ambit`).
:::

:::{prf:remark}
:label: rem-veech-history

{prf:ref}`thm-veech` shows in particular that every locally compact group admits a
free action on a nonempty compact space.
:::

This does not extend to all increasing unions of compact groups, nor to all abelian groups with a
topology determined by a sequence of compact sets, as is shown in [](#sec-torsion-fixed-points).

:::{prf:corollary}
:label: cor-lc-not-ea

A nontrivial locally compact group is not extremely amenable.
:::

:::{prf:proof}
If $M(G)$ is a single point and $G$ acts freely on it, then $G$ is trivial
({prf:ref}`prop-ea-trivial-umf`).
:::

:::{prf:remark}
:label: rem-lc-metrizable

A locally compact Polish group
with metrizable universal minimal flow is compact. Compare [](#sec-metrizable), where metrizable universal
minimal flows of Polish groups are described.
:::

% history

Ellis proved in 1960 that a discrete group acts freely on its universal minimal flow (Theorem 3
of {cite}`Ellis1960`). For locally compact groups Granirer and Lau obtained in 1971 an effective
minimal action on a compact space, one in which only the identity fixes every point
{cite:p}`GranirerLau1971`; this already excludes extreme amenability. Veech proved
{prf:ref}`thm-veech` in a survey of topological dynamics published in 1977 (Theorem 2.2.1 of
{cite}`Veech1977`).

Several other proofs are known. Adams and Stuck treated second countable groups in 1993, in a
paper on foliations {cite:p}`AdamsStuck1993`, and Pym gave a shorter proof for all locally
compact groups in 1999 {cite:p}`Pym1999`. Kechris, Pestov, and Todorcevic give one more in the
first appendix of their paper of 2005 {cite:p}`KPT2005`. Their second appendix shows that the
universal minimal flow of a locally compact group that is not compact is never metrizable, which
is the statement of {prf:ref}`rem-lc-metrizable`. Metrizable universal minimal flows of Polish
groups were described afterwards by Ben Yaacov, Melleray, and Tsankov {cite:p}`BYMT2017`.

Little was known about free actions of groups that are not locally compact when Pestov took up
the question. The paper, published in 1998, shows that some of these groups have no free action
on a compact space because all their flows have fixed points {cite:p}`Pestov1998`.
{prf:ref}`cor-lc-not-ea` is stated in this form by Kechris, Pestov, and Todorcevic (Section 1(D)
of {cite}`KPT2005`).
