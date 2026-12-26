(sec-localisation-of-categories)=
# Localisation of categories

Localising a category at a class of arrows makes those arrows invertible in a universal way.
For example, take the category with two objects $X$ and $Y$ and just one nonidentity arrow $s\colon X\to Y$.
Adjoining an inverse to $s$ gives exactly one arrow between each ordered pair of objects,
since after removing identities any path of length at least two contains a pair of inverse arrows that cancel.
A functor $F$ preserves composition and identities ({prf:ref}`def-functor`).
Thus to extend $F$ from the original category we must send the new arrow to a two-sided
inverse of $F(s)$. This is possible precisely when $F(s)$ is an isomorphism
({prf:ref}`def-special-morphisms`).

In general, a path may alternate many times between original arrows and formal inverses.
Under the hypotheses of [](#sec-calculus-of-fractions), one inverse suffices.

This page contains the following statements.

* {prf:ref}`def-categorical-localisation` describes localisation by paths.
* {prf:ref}`thm-existence-of-categorical-localisation` gives a model with unique factorisation of functors.
* {prf:ref}`thm-categorical-localisation-universal-property` describes the equivalence induced by precomposition on functor categories.
* {prf:ref}`prop-equivalence-of-categorical-localisations` shows that two localisations at the same arrows are equivalent.
* {prf:ref}`prop-groupoid-completion` shows that inverting all arrows gives a groupoid.

We work in a universe in which the categories under consideration are small
({prf:ref}`rem-foundations`), enlarging it as needed to include a target category.
Even for fixed endpoints, the intermediate objects of a path can range over the whole category.
Thus the size of a hom-set in the localisation can depend on the size of the collection of objects.

:::{prf:definition} Localisation of a category
:label: def-categorical-localisation

Let $W$ be a class of arrows of a category $\mathcal C$. A functor
$L\colon\mathcal C\to\mathcal D$ *inverts* $W$ if $L(s)$ is an isomorphism for every $s\in W$.

Write $\mathcal C[W^{-1}]$ for the category with the objects of $\mathcal C$ and with arrows
represented by finite paths. A step is an arrow of $\mathcal C$ or a formal reverse
$s^*\colon Y\to X$ of an arrow $s\colon X\to Y$ in $W$. Two paths with the same endpoints
represent the same arrow if one can pass between them by finitely many of the following moves,
in either direction, anywhere in a path.

* Delete an identity of $\mathcal C$.
* Replace two consecutive forward steps by their composite in $\mathcal C$.
* Delete $s$ followed by $s^*$, or $s^*$ followed by $s$.

Composition is concatenation and the empty path represents the identity.

For $L$ inverting $W$, evaluate paths by applying $L$ to forward steps and using
$L(s)^{-1}$ for $s^*$. We call $L$ a *localisation of $\mathcal C$ at $W$* if
this evaluation $\overline L\colon\mathcal C[W^{-1}]\to\mathcal D$ is an equivalence of
categories ({prf:ref}`def-equivalence-of-categories`).
:::

:::{prf:theorem} Existence of a localisation
:label: thm-existence-of-categorical-localisation

Let $\mathcal C$ be a category and $W$ any class of its arrows. The path construction
of {prf:ref}`def-categorical-localisation` gives a localisation
$Q\colon\mathcal C\to\mathcal C[W^{-1}]$, the identity on objects, sending each arrow
to its one-step path. For every category $\mathcal E$ and every functor
$F\colon\mathcal C\to\mathcal E$ inverting $W$ there is a unique functor
$\overline F\colon\mathcal C[W^{-1}]\to\mathcal E$ with $\overline F Q=F$.
:::

:::{prf:proof}
In the chosen universe the set of steps is the disjoint union of the arrows of $\mathcal C$
and a copy of $W$. Paths between two objects form a subset of the set of finite strings
of steps, so their equivalence classes form a set too. The moves generate an equivalence
relation preserved by concatenation on either side. Thus concatenation descends to
the classes, retaining associativity and the empty paths as units. The first two moves make
$Q$ a functor, and the third makes the class of $s^*$ inverse to $Q(s)$.

For $F$ as in the statement, evaluate a path by composing the images of its steps,
using the identity for the empty path. Functoriality and the inverse laws preserve the value
under each move. Evaluation therefore defines a functor $\overline F$ and $\overline F Q=F$.
This equality fixes its values on objects and forward steps. It fixes the other steps too,
since functors preserve inverses ({prf:ref}`prop-functors-preserve-isomorphisms`).
This proves uniqueness. In particular $\overline Q$ is the identity, so $Q$ is a localisation.
:::

:::{prf:theorem} Universal property of localisation
:label: thm-categorical-localisation-universal-property

Let $L\colon\mathcal C\to\mathcal D$ be a localisation at a class $W$ of arrows of $\mathcal C$.
For any category $\mathcal E$, let $(\mathcal E^{\mathcal C})_W$ be the full subcategory of the
functor category ({prf:ref}`def-functor-category`) on the functors inverting $W$.
Being full ({prf:ref}`def-category`), it retains all natural transformations
({prf:ref}`def-natural-transformation`) between these functors.
Precomposition with $L$ gives an equivalence

$$
 L^*\colon\mathcal E^{\mathcal D}\longrightarrow(\mathcal E^{\mathcal C})_W,
 \qquad H\longmapsto HL.
$$

In particular, for $H,K\colon\mathcal D\to\mathcal E$ every natural transformation
$HL\Rightarrow KL$ comes from a unique natural transformation $H\Rightarrow K$.
:::

:::{prf:proof}
Functors preserve isomorphisms ({prf:ref}`prop-functors-preserve-isomorphisms`),
so $HL$ inverts $W$. Precomposition sends a transformation $\alpha$ to the family with
components $\alpha_{LX}$, preserving identities and composition.

First take $L=Q$ from {prf:ref}`thm-existence-of-categorical-localisation`.
Then $Q^*$ is bijective on objects. Given $\beta\colon HQ\Rightarrow KQ$, the components
of an extension to the path category must be the same $\beta_X$. For $s\colon X\to Y$
in $W$, naturality gives

$$
 \beta_Y H(Q(s))=K(Q(s))\beta_X.
$$

Multiplying on the left by $K(Q(s))^{-1}$ and on the right by $H(Q(s))^{-1}$ gives
$K(Q(s))^{-1}\beta_Y=\beta_X H(Q(s))^{-1}$, naturality for the reverse step.
The naturality squares for successive steps compose, proving naturality for every path.
Since extension leaves components unchanged, it preserves identities and composition. Thus $Q^*$ is an
isomorphism of categories onto the indicated full subcategory.

In general $L=\overline L Q$, so $L^*=Q^*\overline L^*$. If $R$ is a quasi-inverse of
$\overline L$, precomposition with $R$ is quasi-inverse to $\overline L^*$.
Indeed, the isomorphisms $R\overline L\cong 1$ and $\overline L R\cong 1$ give
$HR\overline L\cong H$ and $K\overline L R\cong K$ for functors $H$ out of the path category
and $K$ out of $\mathcal D$. These are natural in the functors by naturality of
transformations between them at the components of the two isomorphisms.
The composite is thus an equivalence, hence fully faithful by {prf:ref}`thm-equivalence-criterion`.
:::

:::{prf:proposition} Equivalence of localisations
:label: prop-equivalence-of-categorical-localisations

Let $L_i\colon\mathcal C\to\mathcal D_i$ for $i=1,2$ be localisations at the same
class $W$. There is an equivalence $E\colon\mathcal D_1\to\mathcal D_2$ with
$EL_1\cong L_2$. Every functor $F\colon\mathcal D_1\to\mathcal D_2$ with
$FL_1\cong L_2$ is naturally isomorphic to $E$.
:::

:::{prf:proof}
Apply {prf:ref}`thm-categorical-localisation-universal-property` with targets
$\mathcal D_2$ and $\mathcal D_1$. Essential surjectivity
({prf:ref}`thm-equivalence-criterion`) gives functors $E$ and $R$ in opposite directions
with $EL_1\cong L_2$ and $RL_2\cong L_1$. Thus

$$
 REL_1\cong RL_2\cong L_1,\qquad ERL_2\cong EL_1\cong L_2.
$$

By full faithfulness, each composite isomorphism and its inverse lift to transformations
before precomposition, and their composites lift identities, hence are identities.
This gives $RE\cong 1_{\mathcal D_1}$ and $ER\cong 1_{\mathcal D_2}$.
The same argument applied to $FL_1\cong L_2\cong EL_1$ gives $F\cong E$.
:::

:::{prf:proposition} Groupoid completion
:label: prop-groupoid-completion

If $L\colon\mathcal C\to\mathcal D$ is a localisation at all the arrows of $\mathcal C$,
then every arrow of $\mathcal D$ is invertible. Thus $\mathcal D$ is a groupoid
({prf:ref}`def-groupoid`) in any universe in which it is small.
:::

:::{prf:proof}
Every step in the path model is invertible, so reversing the order of the steps and
inverting each gives an inverse for the path. By {prf:ref}`thm-equivalence-criterion`,
$\overline L$ is full and essentially surjective. Given $u\colon A\to B$ in $\mathcal D$,
choose isomorphisms $a\colon LX\to A$ and $b\colon LY\to B$.
Then $b^{-1}ua=\overline L(p)$ for some path class $p\colon X\to Y$.
Consequently $a\overline L(p^{-1})b^{-1}$ is inverse to $u$.
:::

% history

In 1967 Gabriel and Zisman constructed the category of fractions to invert a class of
arrows in the study of homotopy theory. As Riehl explains, their construction gives a
universal functor even when the arrows to be inverted satisfy no closure conditions
(Sections 2.1 and 2.2, pp. 5 and 8 of {cite}`Riehl2022Homotopical`).
The path construction in {prf:ref}`def-categorical-localisation` follows Riehl
(Definition 2.2.1 and Proposition 2.2.2 of {cite}`Riehl2022Homotopical`).
For inversion of all arrows she calls the construction groupoid reflection
(Example 2.2.3 and footnote 2 of {cite}`Riehl2022Homotopical`).

For the path construction, restriction gives an isomorphism onto the full subcategory of
functors that invert the chosen arrows. For an arbitrary localisation in the sense of
{prf:ref}`def-categorical-localisation`, {prf:ref}`thm-categorical-localisation-universal-property`
gives an equivalence. Govzmann, Pištalo, and Poncin call a localisation with factorisation
up to natural isomorphism and fully faithful restriction a *weak localisation*.
They show that any two such localisations at the same arrows are equivalent
(Definition 2 and Propositions 2, 3(1), and 4, pp. 399–402 of {cite}`GovzmannPistaloPoncin2022`).

% formalisation-note

In Mathlib, Joël Riou formalises the path construction and strict factorisation in
`Mathlib/CategoryTheory/Localization/Construction.lean`.
In `Predicate.lean` in the same directory he defines localisation by equivalence
with the path model and proves the universal property, the comparison of localisations,
and the result on groupoid completion. For an arbitrary localisation the universal
property gives factorisation up to natural isomorphism. The links do not cover the
opening example.
