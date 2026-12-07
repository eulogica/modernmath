(sec-homeomorphisms)=
# Classification of homeomorphisms up to conjugacy

The homeomorphisms of a compact metric space form a Polish group, which acts on
itself by conjugation. For the unit interval, conjugacy can be classified by
countable structures, and is in fact as complicated as isomorphism of countable
linear orders. For the unit square it cannot: Hjorth reduces to it a turbulent
coset equivalence relation.

:::{prf:definition} Homeomorphism groups
:label: def-homeomorphism-group

For a compact metric space $(K,d)$, $\mathrm{Hom}(K)$ is the group of
homeomorphisms of $K$ with the metric
$\hat d(\pi_1,\pi_2)=\sup_{x\in K}\max\{d(\pi_1(x),\pi_2(x)),d(\pi_1^{-1}(x),\pi_2^{-1}(x))\}$,
whose topology does not depend on the choice of $d$; $\mathrm{Hom}^+([0,1])$ is
the subgroup of orientation preserving homeomorphisms of $[0,1]$, those fixing
$0$ and $1$ (Definition 4.1 of {cite}`Hjorth2000`). With this metric $\mathrm{Hom}(K)$
is a Polish group (Lemma 4.2 of {cite}`Hjorth2000`). Conjugacy on $\mathrm{Hom}(K)$ is
the orbit equivalence relation of the action of $\mathrm{Hom}(K)$ on itself by
conjugation, $\sigma\cdot\pi=\sigma\circ\pi\circ\sigma^{-1}$.
:::

:::{prf:lemma}
:label: lem-clopen-subgroup-classification

Let $G$ be a Polish group, $H$ a clopen subgroup of $G$ and $X$ a Polish
$G$-space. If $E^X_H$ admits classification by countable structures, so does
$E^X_G$ (Lemma 4.7 of {cite}`Hjorth2000`).
:::

:::{prf:theorem}
:label: thm-interval-homeomorphisms

Let $\approx$ be conjugacy on $\mathrm{Hom}^+([0,1])$ by elements of
$\mathrm{Hom}^+([0,1])$.

1. (Folklore) There is a countable language $L$ with ${\approx}\leq_B{\cong_L}$
   (Theorem 4.6 of {cite}`Hjorth2000`), and conversely ${\cong_L}\leq_B{\approx}$ for every
   countable language $L$ (Corollary 4.11 of {cite}`Hjorth2000`). Thus $\approx$ is
   Borel bireducible with isomorphism of countable linear orders.
1. Conjugacy on $\mathrm{Hom}([0,1])$ admits classification by countable
   structures (Theorem 4.9 of {cite}`Hjorth2000`).
:::

:::{prf:remark}
:label: rem-interval-invariants

The countable structure assigned to $\pi\in\mathrm{Hom}^+([0,1])$ in the proof of
{prf:ref}`thm-interval-homeomorphisms` is built from the maximal open intervals
on which $\pi$ lies above, or below, the identity, and the fixed points of $\pi$,
ordered as in $[0,1]$ (proof of Theorem 4.6 of {cite}`Hjorth2000`). The reduction of
isomorphism of countable structures to $\approx$ goes through the theorem of
Friedman and Stanley that countable linear orders are Borel complete
({prf:ref}`thm-friedman-stanley-complete`) (Theorem 4.10 of {cite}`Hjorth2000`).
:::

:::{prf:lemma}
:label: lem-sublinear-sequences

Let $G=\mathbb{Z}^{\mathbb{N}}$ and $\hat G=\{x\in G : x_n/n\to0\}$. Then $\hat G$
is a Polishable subgroup of $G$, with the complete metric
$d(x,y)=\sup_n|x_n-y_n|/n$, and its coset equivalence relation on $G$ does not
admit classification by countable structures: the translation action of $\hat G$
on $G$ is turbulent (Notation 4.15 and Lemma 4.16 of {cite}`Hjorth2000`).
:::

:::{prf:theorem} Hjorth
:label: thm-square-homeomorphisms

Conjugacy on $\mathrm{Hom}([0,1]^2)$ does not admit classification by countable
structures (Theorem 4.17 of {cite}`Hjorth2000`). Moreover ${\cong_L}$ is Borel reducible
to it for every countable language $L$ (Theorem 4.18 of {cite}`Hjorth2000`).
:::

:::{prf:remark}
:label: rem-cantor-homeomorphisms

The homeomorphism group of the Cantor space is isomorphic to a closed subgroup
of $S_\infty$, so all its orbit equivalence relations admit classification by
countable structures ({prf:ref}`thm-non-archimedean-classifiable`). Hjorth
records that Camerlo and Gao proved the converse for conjugacy: ${\cong_L}$ is
Borel reducible to conjugacy on $\mathrm{Hom}(2^{\mathbb{N}})$ for every countable
language $L$ (Section 4.4 of {cite}`Hjorth2000`). Camerlo and Gao obtain it from their
theorem that isomorphism of countable Boolean algebras is Borel complete, which
by Stone duality is homeomorphism of zero-dimensional compact metrizable spaces
{cite}`CamerloGao2001`.
:::
