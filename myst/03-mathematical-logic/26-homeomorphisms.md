(sec-homeomorphisms)=
# Classification of homeomorphisms up to conjugacy

The homeomorphisms of a compact metric space form a Polish group, which acts on itself by
conjugation. For the unit interval, conjugacy can be classified by countable structures, and is
in fact as complicated as isomorphism of countable linear orders. For the unit square it cannot:
a turbulent coset equivalence relation is reducible to it.

:::{prf:definition} Homeomorphism groups
:label: def-homeomorphism-group

For a compact metric space $(K,d)$, $\mathrm{Hom}(K)$ is the group of
homeomorphisms of $K$ with the metric
$\hat d(\pi_1,\pi_2)=\sup_{x\in K}\max\{d(\pi_1(x),\pi_2(x)),d(\pi_1^{-1}(x),\pi_2^{-1}(x))\}$,
whose topology does not depend on the choice of $d$; $\mathrm{Hom}^+([0,1])$ is
the subgroup of orientation preserving homeomorphisms of $[0,1]$, those fixing
$0$ and $1$. With this metric $\mathrm{Hom}(K)$
is a Polish group. Conjugacy on $\mathrm{Hom}(K)$ is
the orbit equivalence relation of the action of $\mathrm{Hom}(K)$ on itself by
conjugation, $\sigma\cdot\pi=\sigma\circ\pi\circ\sigma^{-1}$.
:::

:::{prf:lemma}
:label: lem-clopen-subgroup-classification

Let $G$ be a Polish group, $H$ a clopen subgroup of $G$, and $X$ a Polish
$G$-space. If $E^X_H$ admits classification by countable structures, so does
$E^X_G$.
:::

:::{prf:theorem} Homeomorphisms of the interval
:label: thm-interval-homeomorphisms

Let $\approx$ be conjugacy on $\mathrm{Hom}^+([0,1])$ by elements of
$\mathrm{Hom}^+([0,1])$.

1.  There is a countable language $L$ with ${\approx}\leq_B{\cong_L}$, and conversely ${\cong_L}\leq_B{\approx}$ for every
   countable language $L$. Thus $\approx$ is
   Borel bireducible with isomorphism of countable linear orders.
1. Conjugacy on $\mathrm{Hom}([0,1])$ admits classification by countable
   structures.
:::

:::{prf:remark}
:label: rem-interval-invariants

The countable structure assigned to $\pi\in\mathrm{Hom}^+([0,1])$ in the proof of
{prf:ref}`thm-interval-homeomorphisms` is built from the maximal open intervals
on which $\pi$ lies above, or below, the identity, and the fixed points of $\pi$,
ordered as in $[0,1]$. The reduction of
isomorphism of countable structures to $\approx$ goes through the theorem that countable linear orders are Borel complete
({prf:ref}`thm-friedman-stanley-complete`).
:::

:::{prf:lemma}
:label: lem-sublinear-sequences

Let $G=\mathbb{Z}^{\mathbb{N}}$ and $\hat G=\{x\in G : x_n/n\to0\}$. Then $\hat G$
is a Polishable subgroup of $G$, with the complete metric
$d(x,y)=\sup_n|x_n-y_n|/n$, and its coset equivalence relation on $G$ does not
admit classification by countable structures: the translation action of $\hat G$
on $G$ is turbulent.
:::

:::{prf:theorem} Homeomorphisms of the square
:label: thm-square-homeomorphisms

Conjugacy on $\mathrm{Hom}([0,1]^2)$ does not admit classification by countable
structures. Moreover ${\cong_L}$ is Borel reducible
to it for every countable language $L$.
:::

:::{prf:remark}
:label: rem-cantor-homeomorphisms

The homeomorphism group of the Cantor space is isomorphic to a closed subgroup
of $S_\infty$, so all its orbit equivalence relations admit classification by
countable structures ({prf:ref}`thm-non-archimedean-classifiable`). For conjugacy there
is a converse: ${\cong_L}$ is
Borel reducible to conjugacy on $\mathrm{Hom}(2^{\mathbb{N}})$ for every countable
language $L$. It is obtained from the
theorem that isomorphism of countable Boolean algebras is Borel complete, which
by Stone duality is homeomorphism of zero-dimensional compact metrizable spaces.
:::

% history

The results on the interval and on the square are in the fourth chapter of Hjorth's book of 2000
{cite:p}`Hjorth2000`. Hjorth describes the classification of the homeomorphisms of the interval
by countable structures as essentially folklore, and names no earlier source. The lower bound in
{prf:ref}`thm-interval-homeomorphisms` rests on the theorem of Friedman and Stanley of 1989 that
isomorphism of countable linear orders is Borel complete {cite:p}`FriedmanStanley1989`.

Hjorth believed the non-classification theorem for the square to be new (Theorem 4.17 of
{cite}`Hjorth2000`). It is one of the applications of turbulence, a notion introduced by Hjorth;
the turbulent action used in the proof is the translation action of
{prf:ref}`lem-sublinear-sequences`. The second part of {prf:ref}`thm-square-homeomorphisms`
shows that conjugacy on the square is strictly more complicated than isomorphism of countable
structures.

Camerlo and Gao proved in 2001 that isomorphism of countable Boolean algebras is Borel complete,
and derived from it the same for conjugacy of the homeomorphisms of the Cantor space
{cite:p}`CamerloGao2001`. Hjorth's book already mentions the result (Section 4.4 of
{cite}`Hjorth2000`).

Bruin and Vejnar took up the subject for maps that need not be invertible. They proved in 2023
that conjugacy of continuous maps of the interval into itself is Borel bireducible with the
universal orbit equivalence relation of actions of $S_\infty$, and that conjugacy of the
homeomorphisms of the Hilbert cube is Borel bireducible with the universal orbit equivalence
relation of all Polish groups {cite:p}`BruinVejnar2023`.

The text follows Hjorth's book.
