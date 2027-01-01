(sec-reducibility-map)=
# A map of Borel reducibility

The page on [benchmark equivalence relations](#sec-benchmarks) places a dozen relations in
the order $\leq_B$. This page draws a larger part of the same order. To the benchmarks it adds
the identity relations and $E_{\omega_1}$, the isomorphism relations of torsion-free abelian
groups of rank two and three, Turing equivalence, conjugacy of minimal subshifts, virtual
isomorphism and quasi-isometry of finitely generated groups, the countable powers
$E_0^{\mathbb{N}}$ and $E_\infty^{\mathbb{N}}$, the Friedman–Stanley jumps, measure equivalence,
conjugacy of Cantor minimal systems, and isometry of zero-dimensional Polish metric spaces. Each
arrow of the map is a statement of {prf:ref}`thm-map-reductions`, or, for three of the arrows,
of {prf:ref}`thm-map-preprints` and {prf:ref}`thm-map-vi-qi`. Almost all of them follow by
combining results of earlier pages; the new input is the upper bound for the relations on the
space of marked groups and the reductions of $E_\infty$, $E_1$, and virtual isomorphism to
quasi-isometry, which are proved on the page about the
[classification of finitely generated groups](#sec-fg-groups-classification).

:::{prf:definition} Relations of the map
:label: def-map-relations

Besides the relations named on earlier pages, the map uses the following ones.

1. $E_{\Sigma^1_1}$ is an analytic equivalence relation to which every
   analytic equivalence relation is Borel reducible
   ({prf:ref}`prop-universal-analytic`); it is unique up to $\sim_B$.
1. ${\cong_{\mathrm{min}}}$ is topological conjugacy of minimal subshifts of
   $k^{\mathbb{Z}}$ ({prf:ref}`rem-minimal-subshifts`).
1. A homeomorphism $\varphi$ of the Cantor space $2^{\mathbb{N}}$ is
   *minimal* if $2^{\mathbb{N}}$ has no closed $\varphi$-invariant subset
   other than $\emptyset$ and $2^{\mathbb{N}}$; $(2^{\mathbb{N}},\varphi)$ is then
   a *Cantor minimal system*. ${\cong_{\mathrm{CMS}}}$ is conjugacy of minimal
   homeomorphisms in $\mathrm{Hom}(2^{\mathbb{N}})$
   ({prf:ref}`def-homeomorphism-group`), that is, topological conjugacy of
   Cantor minimal systems ({prf:ref}`rem-cantor-minimal`).
1. ${\cong_{\mathrm{LO}}}$ is isomorphism of countable linear orders, on the
   set $\mathrm{LO}$ of linear orders of $\mathbb{N}$ ({prf:ref}`def-lo-wo`).
1. A *marked group* $(G,(s_1,\dots,s_m))$ is a finitely generated group
   with a finite sequence of generators, and two marked groups with $m$
   generators are identified when $s_i\mapsto t_i$ extends to an isomorphism. The
   marked groups with $m$ generators correspond to the normal subgroups of the
   free group $F_m$, a closed subset of $2^{F_m}$; adding the identity as an
   $(m+1)$-st generator makes this compact space a clopen subset of the next one,
   and their union is the locally compact Polish space $\mathcal{G}_{\mathrm{m}}$
   of marked groups. On $\mathcal{G}_{\mathrm{m}}$,
   two marked groups are isomorphic, virtually isomorphic, or quasi-isometric if their
   underlying groups are; we write ${\cong}$ and ${\sim_{\mathrm{QI}}}$ for the first
   and the last of these relations. On the space $\mathcal{G}$ of
   infinite finitely generated groups with universe $\mathbb{N}$
   ({prf:ref}`def-fg-groups-space`), ${\approx}$ is virtual isomorphism
   ({prf:ref}`thm-virtual-isomorphism`).
1. ${\cong^0_i}$ is isometry of zero-dimensional Polish metric spaces
   ({prf:ref}`rem-metric-subclasses`).
:::

:::{figure} ../../figures/reducibility-map.svg
:name: fig-reducibility-map
:figclass: enc-figure
:alt: A map of Borel reducibility: 32 equivalence relations, from id(1) at the bottom to the complete analytic equivalence relation at the top, with an arrow from a relation to each relation above it to which it is Borel reducible, solid when the reduction is strict, dashed when strictness is not asserted, and orange when it rests on a preprint
:width: 100%

The relations of {prf:ref}`def-map-relations` and of earlier pages, with an arrow from a relation to a relation above it whenever {prf:ref}`thm-map-reductions`, {prf:ref}`thm-map-preprints`, or {prf:ref}`thm-map-vi-qi` gives a Borel reduction from the first to the second; reductions obtained by composing arrows of {prf:ref}`thm-map-reductions` are not drawn. An arrow is solid when the theorem states that the reduction is strict, and dashed when it does not. The three orange arrows are the following: those from $E_\infty$ and $E_1$ come from {prf:ref}`thm-map-preprints`, and the one from ${\approx}$ from {prf:ref}`thm-map-vi-qi`, by which ${\sim_{\mathrm{QI}}}$ is also Borel bireducible with $E_{\ell^\infty}$. The relations in blue boxes are Borel and those in grey boxes are not; the theorem says nothing about the Borelness of ${\cong_{\mathrm{CMS}}}$. The relations ${\cong^2_2}$ and ${\cong^3_2}$, and the relations $E_{\omega_1}$ and $\mathrm{id}(2^{\mathbb{N}})$, are incomparable.
:::

:::{prf:theorem}
:label: thm-map-reductions

1. $\mathrm{id}(1)<_B\mathrm{id}(2)<_B\mathrm{id}(3)<_B\mathrm{id}(\mathbb{N})<_B\mathrm{id}(2^{\mathbb{N}})<_BE_0$,
   and $\mathrm{id}(\mathbb{N})<_BE_{\omega_1}<_BE_{\Sigma^1_1}$; neither of
   $E_{\omega_1}$ and $\mathrm{id}(2^{\mathbb{N}})$ is Borel reducible to the
   other.
1. For $p=2,3$, $E_0<_B{\cong^p_2}<_B{\cong_2}<_B{\cong_3}<_BE_\infty$, and
   neither of ${\cong^2_2}$ and ${\cong^3_2}$ is Borel reducible to the other.
   Moreover $E_0<_B{\equiv_T}\leq_BE_\infty$ and
   $E_0\leq_B{\cong_{\mathrm{min}}}\leq_BE_\infty$.
1. $E_0<_BE_1$, $E_\infty<_B{\approx}$, and $E_1<_B{\approx}<_BE_{\ell^\infty}$. On the
   space of marked groups, $E_0\leq_B{\sim_{\mathrm{QI}}}\leq_BE_{\ell^\infty}$.
1. $E_0<_BE_0^{\mathbb{N}}<_BE_{c_0}$ and
   $E_0^{\mathbb{N}}\leq_BE_\infty^{\mathbb{N}}$;
   $E_\infty<_BE_\infty^{\mathbb{N}}\leq_B{=^+}<_B{=^{2+}}<_B{=^{3+}}<_B{\cong_{\mathrm{graphs}}}$;
   ${=^+}\leq_B{\equiv_m}$; and
   ${=^+}\leq_B{\cong_{\mathrm{CMS}}}\leq_B{\cong_{\mathrm{graphs}}}$.
1. $E_0<_BE_{\ell^1}<_BE_{\ell^2}<_BE_{\mathrm{orb}}$, $E_{\ell^2}<_BE_{\ell^\infty}$, and
   $E_{c_0}<_BE_{\mathrm{orb}}$;
   ${\cong_{\mathrm{graphs}}}\sim_B{\cong_{\mathrm{LO}}}\sim_B{\cong_{\mathrm{TFA}}}$;
   and ${\cong_{\mathrm{graphs}}}<_B{\cong^0_i}\leq_BE_{\mathrm{orb}}$.
1. $E_{\ell^\infty}<_BE_{\Sigma^1_1}$, ${\equiv_m}<_BE_{\Sigma^1_1}$, and
   $E_{\mathrm{orb}}<_BE_{\Sigma^1_1}$.
:::

:::{prf:proof}
We use two facts throughout. If $E\leq_BF$ and $F$ is Borel, then $E$ is
Borel, being the preimage of $F$ under the product of a Borel map with itself;
and if $f$ is a Borel reduction of $E$ to $F$, then every $E$-class is the
preimage under $f$ of an $F$-class.

(1) The first chain is part of {prf:ref}`cor-e0-successor`. The relation
$E_{\omega_1}$ has $\aleph_1$ classes and does not have perfectly many classes
({prf:ref}`prop-lo-wo`). Sending $n$ to a well-order of $\mathbb{N}$ of
order type $\omega+n$ reduces $\mathrm{id}(\mathbb{N})$ to $E_{\omega_1}$, and
$E_{\omega_1}\not\leq_B\mathrm{id}(\mathbb{N})$ since $E_{\omega_1}$ has
uncountably many classes. By {prf:ref}`prop-perfectly-many-classes`,
$\mathrm{id}(2^{\mathbb{N}})\not\leq_BE_{\omega_1}$. Conversely,
$E_{\omega_1}\not\leq_B\mathrm{id}(2^{\mathbb{N}})$, since its class
$\mathrm{LO}\setminus\mathrm{WO}$ is not Borel while the points of
$2^{\mathbb{N}}$ are closed. By {prf:ref}`prop-universal-analytic`,
$E_{\omega_1}\leq_BE_{\Sigma^1_1}$ and $\mathrm{id}(2^{\mathbb{N}})\leq_BE_{\Sigma^1_1}$,
so $E_{\Sigma^1_1}\not\leq_BE_{\omega_1}$.

(2) {prf:ref}`thm-local-tfa` gives $E_0<_B{\cong^p_2}$, the incomparability
of ${\cong^2_2}$ and ${\cong^3_2}$, and ${\cong^p_2}<_B{\cong_2}\restriction R(\mathbb{Q}^2)$.
Since $R(\mathbb{Q}^2)$ is an invariant Borel subset of $S(\mathbb{Q}^2)$
({prf:ref}`def-tfa-finite-rank`), the inclusion reduces
${\cong_2}\restriction R(\mathbb{Q}^2)$ to ${\cong_2}$; hence
${\cong^p_2}\leq_B{\cong_2}$, and ${\cong_2}\not\leq_B{\cong^p_2}$ since
otherwise ${\cong_2}\restriction R(\mathbb{Q}^2)\leq_B{\cong^p_2}$. By
{prf:ref}`thm-thomas-rank`, ${\cong_2}<_B{\cong_3}<_B{\cong_4}$. The relation
${\cong_3}$ is a countable Borel equivalence relation, so ${\cong_3}\leq_BE_\infty$
({prf:ref}`thm-e-infinity-universal`); and $E_\infty\not\leq_B{\cong_3}$,
since ${\cong_4}\leq_BE_\infty$ and ${\cong_4}\not\leq_B{\cong_3}$. Turing
equivalence is a countable Borel equivalence relation
({prf:ref}`def-turing-equivalence`), so ${\equiv_T}\leq_BE_\infty$. It is not
hyperfinite ({prf:ref}`thm-turing-not-hyperfinite`), so it is not Borel reducible
to $E_0$ ({prf:ref}`thm-djk`), and in particular it is none of the relations of
{prf:ref}`cor-e0-successor`; by that corollary, $E_0\leq_B{\equiv_T}$, and the
reduction is strict. {prf:ref}`rem-minimal-subshifts` records that
${\cong_{\mathrm{min}}}$ lies between $E_0$ and $E_\infty$.

(3) $E_0<_BE_1$ is part of {prf:ref}`thm-benchmark-reductions`. Isomorphism
${\cong}$ on $\mathcal{G}$ is Borel bireducible with $E_\infty$
({prf:ref}`thm-thomas-velickovic`), and ${\cong}<_B{\approx}$ and
$E_1\leq_B{\approx}$ ({prf:ref}`thm-virtual-isomorphism`). Hence
$E_\infty<_B{\approx}$; and ${\approx}\not\leq_BE_1$, since
$E_\infty\leq_B{\approx}$ while $E_\infty\not\leq_BE_1$
({prf:ref}`prop-benchmark-nonreductions`), so $E_1<_B{\approx}$. For
$G\in\mathcal{G}$, let $n(G)$ be the least $n$ such that $0,1,\dots,n$ generate
$G$; the sets $\{G : n(G)=n\}$ are Borel, since “$0,\dots,n$ generate $G$” says
that each element of $\mathbb{N}$ is the value of one of countably many words in
$0,\dots,n$. So the map sending $G$ to the marked group $(G,(0,1,\dots,n(G)))$,
that is, to the kernel of the homomorphism from $F_{n(G)+1}$ onto $G$, is Borel.
It does not change the underlying group, so it reduces ${\approx}$ to virtual
isomorphism on $\mathcal{G}_{\mathrm{m}}$. We use without proof that isomorphism, virtual
isomorphism, and quasi-isometry are $K_\sigma$ equivalence relations on
$\mathcal{G}_{\mathrm{m}}$; so by
{prf:ref}`thm-rosendal` virtual isomorphism on $\mathcal{G}_{\mathrm{m}}$, and
hence ${\approx}$, is Borel reducible to $E_{\ell^\infty}$. If $E_{\ell^\infty}$ were
Borel reducible to ${\approx}$, then every $K_\sigma$ equivalence relation would be
Borel reducible to virtual isomorphism on $\mathcal{G}_{\mathrm{m}}$, which is not
the case (a fact used here without proof); so ${\approx}<_BE_{\ell^\infty}$. Likewise
{prf:ref}`thm-rosendal` gives ${\sim_{\mathrm{QI}}}\leq_BE_{\ell^\infty}$. Being $K_\sigma$,
${\sim_{\mathrm{QI}}}$ is Borel, and it is not smooth, which we also use without proof; so $E_0\leq_B{\sim_{\mathrm{QI}}}$ by
{prf:ref}`thm-hkl`.

(4) By {prf:ref}`def-power`, $E_0\leq_BE_0^{\mathbb{N}}$ and, as
$E_0\leq_BE_\infty$, $E_0^{\mathbb{N}}\leq_BE_\infty^{\mathbb{N}}$. The relations
$E_0$ and $E_\infty$ are $K_\sigma$ ({prf:ref}`def-ell-infinity`), hence
$\boldsymbol{\Sigma}^0_2$, so by {prf:ref}`thm-e0-power-not-sigma3`
$E_0^{\mathbb{N}}$ is Borel reducible to neither of them; thus
$E_0<_BE_0^{\mathbb{N}}$, and $E_\infty<_BE_\infty^{\mathbb{N}}$, the reduction
$E_\infty\leq_BE_\infty^{\mathbb{N}}$ coming again from
{prf:ref}`def-power`. {prf:ref}`prop-pi03-reductions` gives
$E_0^{\mathbb{N}}\leq_BE_{c_0}$, $E_0^{\mathbb{N}}\leq_B{=^+}$, and
${=^+}\leq_B{\equiv_m}$. The relation $=^+$ admits classification by countable
structures ({prf:ref}`rem-jump-orbit`) and $E_{c_0}$ does not
({prf:ref}`cor-ellp-not-classifiable`), so $E_{c_0}\not\leq_BE_0^{\mathbb{N}}$.
Since $E_\infty\leq_B{=^+}$ ({prf:ref}`prop-countable-below-jump`),
{prf:ref}`def-power` and {prf:ref}`prop-pi03-reductions` give
$E_\infty^{\mathbb{N}}\leq_B({=^+})^{\mathbb{N}}\sim_B{=^+}$. A Borel isomorphism
of $\mathcal{N}$ with $2^{\mathbb{N}}$ shows that ${=^{1+}}\sim_B{=^+}$, so
{prf:ref}`thm-jump-increases` gives ${=^+}<_B{=^{2+}}<_B{=^{3+}}$
({prf:ref}`def-iterated-jumps`). The relation ${=^{3+}}$ is Borel bireducible
with an orbit equivalence relation of a Borel action of $S_\infty$
({prf:ref}`def-iterated-jumps`), which by
{prf:ref}`thm-topological-realisation` and {prf:ref}`thm-non-archimedean-classifiable`
admits classification by countable structures, hence is Borel reducible to
${\cong_{\mathrm{graphs}}}$ ({prf:ref}`def-classifiable` and
{prf:ref}`thm-graphs-complete`). The reduction is strict, since ${=^{3+}}$ is Borel
and ${\cong_{\mathrm{graphs}}}$ is not ({prf:ref}`thm-complete-analytic`). The
reduction ${=^+}\leq_B{\cong_{\mathrm{CMS}}}$ is in {prf:ref}`rem-cantor-minimal`. For the
last reduction, a homeomorphism $\varphi$ of $2^{\mathbb{N}}$ is minimal if and only
if for every non-empty clopen set $U$ there is $n$ with
$\bigcup_{|k|\leq n}\varphi^k(U)=2^{\mathbb{N}}$: if $\varphi$ is minimal, the union
of all $\varphi^k(U)$ is a non-empty open invariant set, hence $2^{\mathbb{N}}$, and
compactness gives $n$; conversely, the condition says that every orbit meets every
non-empty clopen set, so every orbit is dense, and a non-empty closed invariant set,
which contains an orbit, is all of $2^{\mathbb{N}}$. For fixed $U$ and $n$, the set of
$\varphi$ with $\bigcup_{|k|\leq n}\varphi^k(U)=2^{\mathbb{N}}$ is open in
$\mathrm{Hom}(2^{\mathbb{N}})$, since for each $k$ the map $\varphi\mapsto\varphi^k(U)$
is locally constant; so the minimal homeomorphisms form a $G_\delta$ subset of
$\mathrm{Hom}(2^{\mathbb{N}})$, invariant under conjugation and Polish. The group
$\mathrm{Hom}(2^{\mathbb{N}})$ is isomorphic to a closed subgroup of $S_\infty$
({prf:ref}`rem-cantor-homeomorphisms`) and acts continuously by conjugation on
this Polish space ({prf:ref}`def-homeomorphism-group`), so by
{prf:ref}`thm-non-archimedean-classifiable` ${\cong_{\mathrm{CMS}}}$ admits
classification by countable structures and is Borel reducible to
${\cong_{\mathrm{graphs}}}$.

(5) By {prf:ref}`thm-benchmark-reductions`,
$E_0<_BE_{\ell^1}<_BE_{\ell^2}<_BE_{\ell^3}<_BE_{\mathrm{orb}}$ and
${\cong_{\mathrm{graphs}}}<_BE_{\mathrm{orb}}$; in particular $E_{\mathrm{orb}}$ is not
Borel. The relation $E_{c_0}$ is the orbit equivalence relation of the translation
action of $c_0$ ({prf:ref}`def-ellp`), hence Borel reducible to
$E_{\mathrm{orb}}$ ({prf:ref}`thm-universal-orbit-er`); it is Borel, since
$c_0=\{x : \forall k\,\exists m\,\forall n\geq m\ |x_n|\leq 2^{-k}\}$ is a
$\boldsymbol{\Pi}^0_3$ subset of $\mathbb{R}^{\mathbb{N}}$, so the reduction is strict.
By {prf:ref}`prop-ellp-below-ell-infinity`, $E_{\ell^2}<_BE_{\ell^\infty}$.
The classes of countable graphs and of countable linear orders are Borel complete
({prf:ref}`thm-graphs-complete` and {prf:ref}`thm-friedman-stanley-complete`), so
${\cong_{\mathrm{graphs}}}\sim_B{\cong_{\mathrm{LO}}}$. By
{prf:ref}`thm-paolini-shelah`, ${\cong_{\mathrm{graphs}}}\leq_B{\cong_{\mathrm{TFA}}}$,
and ${\cong_{\mathrm{TFA}}}\leq_B{\cong_{\mathrm{graphs}}}$ because isomorphism on an
invariant Borel class of countable structures is an orbit equivalence relation of the
logic action, Borel reducible to ${\cong_{\mathrm{graphs}}}$ by
{prf:ref}`thm-graphs-complete`. Isometry of ultrametric Polish spaces is Borel
bireducible with ${\cong_{\mathrm{graphs}}}$ ({prf:ref}`rem-metric-subclasses`), and
ultrametric spaces are zero-dimensional, so ${\cong_{\mathrm{graphs}}}\leq_B{\cong^0_i}$;
the reduction is strict by the same remark. Finally
${\cong^0_i}$ is a restriction of isometry of Polish metric spaces, which is Borel
bireducible with $E_{\mathrm{orb}}$ ({prf:ref}`thm-clemens-gao-kechris`).

(6) The relations $E_{\ell^\infty}$ and ${\equiv_m}$ are Borel
({prf:ref}`def-ell-infinity` and {prf:ref}`def-measure-equivalence`), and $E_{\mathrm{orb}}$
is analytic ({prf:ref}`prop-orbit-er-analytic`), so all three are Borel reducible to $E_{\Sigma^1_1}$. Since
${\cong_{\mathrm{graphs}}}\leq_BE_{\Sigma^1_1}$, the relation $E_{\Sigma^1_1}$ is not
Borel, so it is not Borel reducible to $E_{\ell^\infty}$ or to ${\equiv_m}$. It is not
Borel reducible to $E_{\mathrm{orb}}$ either: otherwise
$E_{\omega_1}\leq_BE_{\mathrm{orb}}$, and the class $\mathrm{LO}\setminus\mathrm{WO}$
of $E_{\omega_1}$ would be the preimage of an orbit of a Borel action of a Polish
group, which is Borel ({prf:ref}`thm-miller`).
:::

:::{prf:theorem}
:label: thm-map-preprints

On the space $\mathcal{G}_{\mathrm{m}}$ of marked groups, there are continuous maps
that reduce $E_\infty$ to isomorphism and to quasi-isometry at once, and $E_1$ to
quasi-isometry. Hence
${\cong}<_B{\sim_{\mathrm{QI}}}$, and ${\sim_{\mathrm{QI}}}$ is not Borel reducible to
the orbit equivalence relation of any Borel action of a Polish group, in particular not
to any countable Borel equivalence relation. Thus
isomorphism is strictly Borel reducible to quasi-isometry, and quasi-isometry is not essentially countable. In particular
$E_\infty<_B{\sim_{\mathrm{QI}}}$ and $E_1<_B{\sim_{\mathrm{QI}}}$.
:::

:::{prf:proof}

The first assertion is {prf:ref}`thm-qo-continuous`, and the second is
{prf:ref}`thm-qo-main`, on the disjoint union of the compact spaces of normal subgroups
of the free groups $F_d$, $d\geq1$, on which marked groups are compared
through their underlying groups ([](#sec-qo-background)). Sending a normal subgroup
of $F_d$ to the marked group it represents in $\mathcal{G}_{\mathrm{m}}$ is continuous on each
of these spaces. Conversely, each space of marked groups with $m$ generators is compact and
open in the next one, and hence in $\mathcal{G}_{\mathrm{m}}$; so sending a point of
$\mathcal{G}_{\mathrm{m}}$ to the normal subgroup that represents it with the least possible
number of generators is continuous. Neither map changes the underlying group, so each is a
Borel reduction of isomorphism, and of quasi-isometry, to the same relation on the other space.
Composing the maps of {prf:ref}`thm-qo-continuous`, whose values lie in one of these spaces,
with the first map gives the continuous maps of the statement, and the reducibilities of
{prf:ref}`thm-qo-main` hold on $\mathcal{G}_{\mathrm{m}}$.

The relation $E_\infty$ is an orbit equivalence relation, so the second statement
gives ${\sim_{\mathrm{QI}}}\not\leq_BE_\infty$. And ${\sim_{\mathrm{QI}}}\not\leq_BE_1$,
since $E_\infty\leq_B{\sim_{\mathrm{QI}}}$ and $E_\infty\not\leq_BE_1$
({prf:ref}`prop-benchmark-nonreductions`).
:::

:::{prf:theorem}
:label: thm-map-vi-qi

On the space $\mathcal{G}_{\mathrm{m}}$ of marked groups, there is a continuous map
that reduces virtual isomorphism to quasi-isometry. There is also a continuous map from the compact
space $\prod_{n\geq1}\{0,\dots,n-1\}$ to $\mathcal{G}_{\mathrm{m}}$ that reduces
$E_{K_\sigma}$ ({prf:ref}`thm-rosendal`) to ${\sim_{\mathrm{QI}}}$. Hence virtual isomorphism is strictly Borel
reducible to quasi-isometry on $\mathcal{G}_{\mathrm{m}}$, and
${\approx}<_B{\sim_{\mathrm{QI}}}$; and ${\sim_{\mathrm{QI}}}$ is a universal
$K_\sigma$ equivalence relation, Borel bireducible with $E_{\ell^\infty}$.
:::

:::{prf:proof}

The two continuous maps come from {prf:ref}`thm-qk-vi` and {prf:ref}`thm-qk-universal`.
There the relations are considered on the disjoint union of the compact spaces of normal
subgroups of the free groups $F_d$, $d\geq1$, comparing marked groups through their
underlying groups ([](#sec-qk-marked)). Sending a normal subgroup of
$F_d$ to the marked group it represents in $\mathcal{G}_{\mathrm{m}}$ is continuous on
each of these spaces. Conversely, each space of marked groups with $m$ generators is
compact and open in the next one, and hence in $\mathcal{G}_{\mathrm{m}}$; so
sending a point of $\mathcal{G}_{\mathrm{m}}$ to the normal subgroup that represents it
with the least possible number of generators is continuous. Neither map changes the
underlying group. Composing the continuous reduction of
{prf:ref}`thm-qk-vi`, whose values lie in one of these spaces, with
these two maps gives the first map of the statement; composing the map of
{prf:ref}`thm-qk-universal`, defined on $\prod_{i\geq1}\{0,\dots,i\}$ with
values in one of these spaces, with the first of them and with the homeomorphism
$(x_n)_{n\geq1}\mapsto(x_{n+1})_{n\geq1}$ of $\prod_{n\geq1}\{0,\dots,n-1\}$ onto
$\prod_{i\geq1}\{0,\dots,i\}$, which drops the coordinate with one value and carries
$E_{K_\sigma}$ onto the relation $\sup_i|x_i-y_i|<\infty$ of that theorem, gives the
second.

In the proof of {prf:ref}`thm-map-reductions`(3), a Borel map from $\mathcal{G}$ to
$\mathcal{G}_{\mathrm{m}}$ that does not change the underlying group reduces ${\approx}$ to
virtual isomorphism on $\mathcal{G}_{\mathrm{m}}$; composing it with the first map gives
${\approx}\leq_B{\sim_{\mathrm{QI}}}$. We use without proof that virtual isomorphism on
$\mathcal{G}_{\mathrm{m}}$ is strictly Borel reducible to $E_{K_\sigma}$, so that $E_{K_\sigma}$
is not Borel reducible to virtual isomorphism on $\mathcal{G}_{\mathrm{m}}$; if $E_{K_\sigma}$
is defined on $\prod_{n\geq1}\{1,\dots,n\}$ instead, the homeomorphism $(x_n)\mapsto(x_n-1)$
carries this space onto $\prod_{n\geq1}\{0,\dots,n-1\}$ together with the relation. If
${\sim_{\mathrm{QI}}}$ were Borel reducible to virtual isomorphism on
$\mathcal{G}_{\mathrm{m}}$, then so would be $E_{K_\sigma}$, by the second map. Hence virtual
isomorphism is strictly Borel reducible to quasi-isometry on $\mathcal{G}_{\mathrm{m}}$.
Likewise ${\sim_{\mathrm{QI}}}\not\leq_B{\approx}$, since otherwise ${\sim_{\mathrm{QI}}}$ would
be Borel reducible to virtual isomorphism on $\mathcal{G}_{\mathrm{m}}$ through the Borel map
above; so ${\approx}<_B{\sim_{\mathrm{QI}}}$.

The relation ${\sim_{\mathrm{QI}}}$ is a $K_\sigma$ equivalence relation in the sense of
{prf:ref}`def-ell-infinity`. By {prf:ref}`thm-rosendal`, every $K_\sigma$
equivalence relation is Borel reducible to $E_{\ell^\infty}$, which is Borel
bireducible with $E_{K_\sigma}$, and hence to ${\sim_{\mathrm{QI}}}$; so
${\sim_{\mathrm{QI}}}$ is a universal $K_\sigma$ equivalence relation. In particular
$E_{\ell^\infty}\leq_B{\sim_{\mathrm{QI}}}$, and
${\sim_{\mathrm{QI}}}\leq_BE_{\ell^\infty}$ by {prf:ref}`thm-map-reductions`(3).
:::

:::{prf:remark}
:label: rem-map-thomas-conjectures

By {prf:ref}`thm-map-vi-qi`, virtual isomorphism is strictly Borel reducible to
quasi-isometry on the space of marked groups, and quasi-isometry is a universal
$K_\sigma$ equivalence relation. The same holds for graphs: quasi-isometry of connected $4$-regular graphs is a universal $K_\sigma$
equivalence relation, and, since virtual isomorphism
is not, virtual isomorphism of finitely generated
groups is strictly Borel reducible to quasi-isometry of connected $4$-regular graphs.
:::

% history

Friedman and Stanley compared classes of countable structures by Borel reductions in 1989, and
showed that isomorphism of countable linear orders is as complicated as isomorphism of any class
of countable structures {cite:p}`FriedmanStanley1989`. Harrington, Kechris, and Louveau placed
$E_0$ directly above equality of real numbers among the Borel equivalence relations in 1990
{cite:p}`HKL1990`. Most arrows of the map come from the papers that followed, and are credited
on the pages to which the proof of {prf:ref}`thm-map-reductions` refers. The arrow to
conjugacy of Cantor minimal systems is due to Kaya (Theorems 1 and 2 of
{cite}`Kaya2017Pointed`), and the strictness of the arrow to isometry of zero-dimensional Polish
metric spaces to Clemens, whose result was announced in 2001 (Theorem 3.2 of
{cite}`ClemensGaoKechris2001`) and published with a proof in 2012 (Corollary 19 of
{cite}`Clemens2012`). The chain of the isomorphism relations of torsion-free abelian groups of
rank two and three in item (2) is due to Thomas (Theorem 1.4 and Corollary 1.5 of
{cite}`Thomas2002RankTwo`, and Theorems 1.2 and 1.3 and Corollary 5.3 of {cite}`Thomas2003JAMS`)
and to Hjorth and Thomas (Theorem 1.1 and Corollary 1.2 of {cite}`HjorthThomas2006`).

The space of marked groups was introduced by Grigorchuk in 1984 {cite:p}`Grigorchuk1984`, and
studied by Champetier in 2000 {cite:p}`Champetier2000`. Isomorphism of finitely generated groups
is a universal countable Borel equivalence relation by a theorem of Thomas and Veličković of
1999 {cite:p}`ThomasVelickovic1999`. In 2003 Thomas proved that virtual isomorphism is strictly
more complicated, by reducing $E_1$ to it (Theorems 1.4 and 1.5 of {cite}`Thomas2003BLMS`). The
same paper conjectures that isomorphism is strictly Borel reducible to quasi-isometry, and asks
the same for virtual isomorphism (Conjecture 1.6 and Question 1.7 of {cite}`Thomas2003BLMS`). In
a second paper, of 2008, Thomas showed that the three relations are $K_\sigma$ equivalence
relations on the space of marked groups (Theorems 3.1, 3.2, and 6.4 of
{cite}`Thomas2008`), and that virtual isomorphism is not a universal one (Theorems 1.11 and 6.11
of {cite}`Thomas2008`). It follows there from results of Rosendal {cite:p}`Rosendal2005` that
quasi-isometry of connected $4$-regular graphs is universal (Theorems 1.10 and 1.12, and
Definition 4.1 of {cite}`Thomas2008`). Thomas conjectured that quasi-isometry of finitely
generated groups is universal too, and that virtual isomorphism is strictly Borel reducible to
it (Conjectures 1.6 and 1.9 of {cite}`Thomas2008`), and left open whether quasi-isometry is
essentially countable (Section 3 of {cite}`Thomas2008`). Thomas had proved in 2006 that it is not
smooth (Theorem 3.6 of {cite}`Thomas2006Cayley`, and Theorem 1.13 of {cite}`Thomas2008`).

The three orange arrows of {numref}`fig-reducibility-map` are theorems of LogicArtificialis from
two preprints on Zenodo of 2026, which have not been refereed. The first preprint reduces
$E_\infty$ and $E_1$ to quasi-isometry. It confirms the conjecture on isomorphism, and shows that
quasi-isometry is not essentially countable (Theorems 1.1 and 1.2 of
{cite}`LupiniQuasiIsometry2026`). The second reduces virtual isomorphism to quasi-isometry
(Theorem C of {cite}`LupiniQIKsigma2026`) and shows that quasi-isometry is a universal $K_\sigma$
equivalence relation (Theorem A and Corollary B of {cite}`LupiniQIKsigma2026`); this proves the
two conjectures of 2008. The proofs are in [](#sec-fg-groups-classification). The relation
$E_{K_\sigma}$ is defined by Thomas on the product of the sets $\{1,\dots,n\}$, and in the text on
that of the sets $\{0,\dots,n-1\}$.