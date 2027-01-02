(sec-groups-and-actions)=
# Polish groups and their actions

Most equivalence relations that arise in classification problems are orbit
equivalence relations of actions of Polish groups. Such an equivalence relation
is analytic and its classes are Borel. For the descriptive theory it makes no
difference whether the action is continuous or merely Borel. Polish groups are
the subject of pages of the area
[Topological groups, Lie groups](#sec-about-topological-groups), from
[](#sec-polish-groups) on, and their actions that of [](#sec-actions); this
page lists the results of those pages on which the pages on Borel
complexity rely.

**Polish groups.** A Polish group is a topological group whose
topology is Polish ({prf:ref}`def-polish-group`). Countable discrete
groups, separable Banach spaces, the unitary group of a separable Hilbert
space, the symmetric group $S_\infty$, the isometry group of a complete
separable metric space, and the homeomorphism group of a compact metrizable
space are Polish groups
({prf:ref}`ex-polish-groups`). A subgroup of a Polish group is Polish in
the relative topology exactly when it is closed
({prf:ref}`prop-closed-subgroups`), and the quotient by a closed
subgroup is a Polish space ({prf:ref}`thm-quotients`). By Pettis's theorem
({prf:ref}`thm-pettis`), every Borel homomorphism between Polish groups is
continuous ({prf:ref}`thm-automatic-continuity`). The closed subgroups of
$S_\infty$ are the non-Archimedean Polish groups
({prf:ref}`thm-non-archimedean`) and, up to isomorphism, the automorphism
groups of countable structures ({prf:ref}`thm-automorphism-groups`); every
Polish group is isomorphic to a closed subgroup of the isometry group of the
Urysohn space ({prf:ref}`thm-uspenskij-urysohn`). Subgroups that carry a
Polish group topology of their own, possibly finer than the relative
topology, are the Polish subgroups of [](#sec-polish-subgroups).

**Polish group actions.** Polish and Borel $G$-spaces are defined in
{prf:ref}`def-g-space`, and orbits, stabilisers, and the orbit
equivalence relation $E^X_G$ in {prf:ref}`def-orbits`. For a Borel
$G$-space, stabilisers are closed and orbits are Borel
({prf:ref}`thm-miller`), and $E^X_G$ is analytic, and Borel if the action is
free ({prf:ref}`prop-orbit-er-analytic`). Every Borel $G$-space is Borel
isomorphic to a Polish $G$-space ({prf:ref}`thm-topological-realisation`),
and every Polish group has a universal Borel $G$-space
({prf:ref}`thm-universal-g-space`). For $S_\infty$ one can take the logic
action on the space of countable structures in a language with relation
symbols of unbounded arity ({prf:ref}`def-logic-action` and
{prf:ref}`thm-logic-action-universal`), whose orbit equivalence relation is
isomorphism. In a Polish $G$-space, Effros's theorem
({prf:ref}`thm-effros`) characterises the $G_\delta$ orbits, and $E^X_G$ is
$G_\delta$ exactly when every orbit is. If $G$ is a closed subgroup of a Polish
group $H$, every Polish $G$-space is a closed subset of a Polish $H$-space in
which every $H$-orbit contains exactly one of its $G$-orbits
({prf:ref}`thm-mackey-hjorth`).

:::{prf:remark}
:label: rem-orbit-er-not-borel

By {prf:ref}`thm-miller` and {prf:ref}`prop-orbit-er-analytic`, the
orbit equivalence relation of a Borel action of a Polish group is analytic and
all its classes are Borel. It need not be Borel itself: isomorphism of
countable graphs is an example ({prf:ref}`thm-complete-analytic`).
:::

% history

Borel actions of groups were first studied for second countable locally compact groups, in ergodic
theory, in operator algebras, and in the theory of unitary representations. Becker and Kechris
name works of Mackey {cite:p}`Mackey1962`, Varadarajan {cite:p}`Varadarajan1963`, and Glimm
{cite:p}`Glimm1961Transformation` among others (p. viii of {cite}`BeckerKechris1996`). Their own
theorem on universal actions of Polish groups extends one of Mackey and Varadarajan (p. ix of
{cite}`BeckerKechris1996`), and Effros set out from the theorem of Glimm on the equivalence of
several conditions on the orbits and the orbit space (Theorem 1, p. 124 of
{cite}`Glimm1961Transformation`; p. 38 of {cite}`Effros1965`). Such groups have a Haar measure,
which other Polish groups lack; Baire category takes its place there. Ryll-Nardzewski proved in
1964 that the orbits of a continuous action of a Polish group are Borel (Theorem 1, p. 129 of
{cite}`RyllNardzewski1964`). Effros used category in 1965 for actions of Polish groups on Polish
spaces, with applications to C*-algebras (Theorem 2.1, p. 39 of {cite}`Effros1965`), and Miller
extended the theorem of Ryll-Nardzewski to Borel actions in 1977 (p. 165 and Theorem 2$'$, p. 167
of {cite}`Miller1977`).

A second source was logic. Scott proved, in a paper that appeared in 1965, that a countable
structure is determined among the countable structures by one sentence of the infinitary logic
$L_{\omega_1\omega}$ {cite:p}`Scott1965` (Corollary 16.10, p. 98 of {cite}`Kechris1995`); hence
its isomorphism class is a Borel set. Vaught treated the isomorphism relation in 1974 as the orbit
equivalence relation of an action of $S_\infty$, and with this paper invariant descriptive set
theory began {cite:p}`Vaught1974`. Vaught's conjecture on the number of countable models goes back
to a question that Vaught asked in 1961: can one prove, without the continuum hypothesis, that
some complete theory has exactly $\aleph_1$ countable models up to isomorphism (p. 320 of
{cite}`Vaught1961`)? It was carried over to orbits of Polish groups by Miller, and motivated much
of the later work (p. x of {cite}`BeckerKechris1996`). The example in
{prf:ref}`rem-orbit-er-not-borel` is from a paper of Friedman and Stanley of 1989 on the
isomorphism relations of classes of countable structures (Theorem 4, p. 898 of
{cite}`FriedmanStanley1989`).

Becker and Kechris brought the two lines together. In the introduction to their book they
describe the actions of general Polish groups as a subject of its own, and show that the
continuous and the Borel theory agree {cite:p}`BeckerKechris1996`. Hjorth's book
{cite:p}`Hjorth2000` and Gao's textbook {cite:p}`Gao2009` continue this work.
