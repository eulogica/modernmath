(sec-groups-and-actions)=
# Polish groups and their actions

Most equivalence relations that arise in classification problems are orbit
equivalence relations of actions of Polish groups. Such an equivalence relation
is analytic and its classes are Borel. For the descriptive theory it makes no
difference whether the action is continuous or merely Borel. Polish groups are
the subject of entries of the area
[Topological groups, Lie groups](#sec-about-topological-groups), from
[](#sec-polish-groups) on, and their actions that of [](#sec-actions); this
entry lists the results of those entries on which the entries on Borel
complexity rely.

**Polish groups.** A Polish group is a topological group whose
topology is Polish ({prf:ref}`def-polish-group`). Countable discrete
groups, separable Banach spaces, the unitary group of a separable Hilbert
space, the symmetric group $S_\infty$, the isometry group of a complete
separable metric space and the homeomorphism group of a compact metrizable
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
{prf:ref}`def-g-space`, and orbits, stabilisers and the orbit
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
