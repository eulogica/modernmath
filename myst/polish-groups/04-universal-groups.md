(sec-universal)=
# Universal Polish groups

The class of Polish groups has largest elements: Uspenskij showed that every
Polish group is a closed subgroup of the isometry group of the Urysohn space
and of the homeomorphism group of the Hilbert cube. The dual question, whether
some Polish group maps onto every Polish group, was answered positively by
Ding. For the classes of the later entries the answers differ from class to
class.

:::{prf:definition} Universal groups
:label: def-universal

Let $\mathcal{C}$ be a class of Polish groups and $G\in\mathcal{C}$. Then $G$ is
*universal* for $\mathcal{C}$ if every group in $\mathcal{C}$ is
isomorphic to a closed subgroup of $G$; *surjectively universal* if every
group in $\mathcal{C}$ is isomorphic to a quotient of $G$ by a closed normal
subgroup, equivalently, is the image of a continuous homomorphism from $G$;
and *weakly universal* if every group in $\mathcal{C}$ is isomorphic to a
closed subgroup of a quotient of $G$ (Section 2.5 and Definitions 2.5.4 and 2.5.5 of {cite}`Gao2009`; Section 2 of {cite}`Malicki2011`).
:::

:::{prf:lemma}
:label: lem-isometry-embedding

Every Polish group $G$ is isomorphic to a closed subgroup of $\mathrm{Iso}(X,d)$
for some complete separable metric space $(X,d)$
(Lemma 2.5.1 of {cite}`Gao2009`).
:::

:::{prf:proof}
Let $(X,d)$ be the completion of $(G,d_G)$ for a compatible left-invariant
metric $d_G$. Each $g\in G$ acts on $G$ by left translation, an isometry, which
extends to an isometry $\varphi_g$ of $X$. The map $g\mapsto\varphi_g$ is a
continuous injective homomorphism with closed range, by
{prf:ref}`cor-complete-metric`, and it is an isomorphism onto its range by
{prf:ref}`thm-automatic-continuity` (Lemma 2.5.1 of {cite}`Gao2009`).
:::

:::{prf:theorem} Uspenskij
:label: thm-uspenskij-urysohn

The isometry group $\mathrm{Iso}(\mathbb{U})$ of the Urysohn universal metric
space $\mathbb{U}$ is a universal Polish group (Theorem 2.5.2 of {cite}`Gao2009`).
:::

:::{prf:theorem} Uspenskij
:label: thm-uspenskij-hilbert-cube

Every Polish group is isomorphic to a closed subgroup of the homeomorphism
group $H([0,1]^{\mathbb{N}})$ of the Hilbert cube
(Theorem 9.18 of {cite}`Kechris1995`; Theorem 2.5.3 of {cite}`Gao2009`; Theorem 1.4.1 of {cite}`BeckerKechris1996`).
:::

:::{prf:proof}
Let $d$ be a bounded compatible left-invariant metric on $G$, and $X$ the closed
linear span, in the Banach space of bounded continuous functions on $G$, of the
functions $h\mapsto d(g,h)$. Then $X$ is separable, and $g\mapsto T_g$, with
$T_g(f)(h)=f(g^{-1}h)$, is an isomorphism of $G$ with a closed subgroup of the
group of linear isometries of $X$. Taking adjoints, this group is in turn
isomorphic to a closed subgroup of the homeomorphism group of the unit ball of
the dual $X^*$ with the weak$^*$ topology, and Keller's theorem identifies that
ball with the Hilbert cube (Theorem 9.18 of {cite}`Kechris1995`).
:::

:::{prf:theorem} Ding
:label: thm-ding

There exist surjectively universal Polish groups
(Theorem 3.4 of {cite}`Ding2012`). This answers a question of Kechris, also asked by
Becker and Kechris (Open problem 1.4.2 of {cite}`BeckerKechris1996`).
:::

:::{prf:remark}
:label: rem-universal-classes

For several classes of Polish groups the existence of universal objects has
been settled. The symmetric group $S_\infty$ is universal for the
non-Archimedean Polish groups, and there is a surjectively universal one
({prf:ref}`thm-non-archimedean-universal`). There is a surjectively
universal group for the Polish groups with a two-sided invariant metric
({prf:ref}`thm-graev`). There is no weakly universal group, so no universal
and no surjectively universal group, for the Polish groups with a complete
left-invariant metric ({prf:ref}`thm-malicki`). Gao records that universal
abelian Polish groups exist, and, as folklore, that there is no universal
locally compact Polish group (Section 2.5 of {cite}`Gao2009`)
([](#sec-abelian)).
:::
