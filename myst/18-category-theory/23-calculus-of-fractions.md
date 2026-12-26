(sec-calculus-of-fractions)=
# Calculus of fractions

A calculus of fractions reduces paths in a localisation to fractions with a single denominator.
For a localisation $L$, the left calculus writes an arrow from $LX$ to $LY$ as
$L(s)^{-1}L(f)$, and the right calculus writes it as $L(f)L(s)^{-1}$.
The two calculi have separate hypotheses.

Consider a commutative monoid as a one-object category ({prf:ref}`ex-categories`),
with a submonoid of denominators. Thus the unit is a denominator, and the product
of two denominators is a denominator. The equation $gs=sg$ lets one move a denominator
past a numerator. If $fs=gs$, then $sf=sg$, so the same denominator also works
on the other side of an equality. Thus both calculi apply. For instance, in the
positive integers under multiplication with all powers of $2$ as denominators,
multiplying both terms of $3/2$ by $2$ gives $6/4$. The two fractions therefore have a common refinement.

This page contains the following statements.

* {prf:ref}`def-categorical-left-and-right-fractions` and {prf:ref}`def-calculus-of-fractions` give the two kinds of fractions and their axioms.
* {prf:ref}`def-common-refinement-of-fractions` and {prf:ref}`lem-equivalence-of-fractions` show how common refinement defines an equivalence relation.
* {prf:ref}`prop-localisation-by-fractions` constructs a localisation by composing fractions.
* {prf:ref}`thm-normal-forms-in-categorical-localisation` gives a fraction for each arrow between images and tests when two fractions agree.
* {prf:ref}`cor-categorical-localisation-equality` tests equality of images of parallel arrows.

As on [](#sec-localisation-of-categories), we take a universe in which the categories
in question are small. We write $gf$ for $g\circ f$.

:::{prf:definition} Left and right fractions
:label: def-categorical-left-and-right-fractions

Let $W$ be a class of arrows of a category $\mathcal C$, called *denominators*.
A *left fraction* $(f,s)$ and a *right fraction* $(f,s)$ from $X$ to $Y$
are respectively diagrams of the forms

$$
 X\xrightarrow{f} A\xleftarrow{s}Y,\qquad
 X\xleftarrow{s} A\xrightarrow{f}Y,\qquad s\in W.
$$

A functor $L$ inverting $W$ ({prf:ref}`def-categorical-localisation`)
sends them to $L(s)^{-1}L(f)$ and $L(f)L(s)^{-1}$, respectively.
:::

:::{prf:definition} Calculus of fractions
:label: def-calculus-of-fractions

A class $W$ of arrows of a category $\mathcal C$ admits a *left calculus of fractions*
if it contains all identities, is closed under composition, and satisfies the following conditions.

1. For every right fraction $A\xleftarrow{s}Y\xrightarrow{g}B$ there is a left
   fraction $A\xrightarrow{a}P\xleftarrow{b}B$ with $as=bg$. Here $b\in W$ and $a$ is unrestricted.
1. If $u,v\colon A\to B$ satisfy $us=vs$ for some $s\colon Y\to A$ in $W$,
   there is a $t\colon B\to P$ in $W$ with $tu=tv$.

We call these the square and cancellation axioms. A *right calculus of fractions*
means a left calculus for the reversed arrows $W^{\mathrm{op}}$ in
$\mathcal C^{\mathrm{op}}$ ({prf:ref}`def-opposite-category`).
Thus one completes a left fraction $A\xrightarrow{g}Y\xleftarrow{s}B$
to a square $ga=sb$ with $a\in W$, and from $su=sv$ with $s\in W$ one obtains
$ut=vt$ with $t\in W$.
:::

:::{prf:definition} Common refinement
:label: def-common-refinement-of-fractions

For a class $W$ of arrows of a category $\mathcal C$, a *refinement* of a left
fraction $(f,s)$ with common target $A$ is $(uf,us)$ for an arrow $u\colon A\to B$
with $us\in W$. For a right fraction with common source $A$ it is $(fu,su)$ for
$u\colon B\to A$ with $su\in W$. In either case $u$ itself need not belong to $W$.
Write $(f,s)\sim(f',s')$ for fractions of the same kind from $X$ to $Y$ if
some fraction refines both.
:::

:::{prf:lemma} Equivalence of fractions
:label: lem-equivalence-of-fractions

If $W$ admits a left calculus of fractions in a category $\mathcal C$, common refinement
is an equivalence relation on the left fractions from $X$ to $Y$ for any objects $X,Y$.
The same holds for right fractions under a right calculus.
:::

:::{prf:proof}
For left fractions the identity gives reflexivity, and the definition is symmetric.
We show that any two refinements $(uf,us)$ and $(vf,vs)$ of $(f,s)$ have a common
refinement. Apply the square axiom to $us$ and $vs$ to get
$aus=bvs$ with $b\in W$. Cancellation at $s$ gives $c\in W$ with $cau=cbv$.
Now $ca$ and $cb$ give the required refinement, since $cbvs\in W$.

If $p\sim q$ and $q\sim r$, the two common refinements are refinements of $q$.
Their common refinement also refines $p$ and $r$, by composition of the refining arrows.
This proves transitivity. Reversing arrows takes right fractions and their refinements to
left fractions and their refinements in the opposite category, giving the other assertion.
:::

:::{prf:proposition} Localisation by fractions
:label: prop-localisation-by-fractions

Let $W$ admit a left calculus of fractions in a category $\mathcal C$.
There is a category $\mathcal F$ with the objects of $\mathcal C$ and as arrows
$X\to Y$ the common-refinement classes $[f,s]$ of left fractions from $X$ to $Y$.
The identity of $X$ is $[1_X,1_X]$. For fractions

$$
 X\xrightarrow{f} A\xleftarrow{s}Y,\qquad Y\xrightarrow{g} B\xleftarrow{t}Z
$$

choose $a\colon A\to P$ and $b\colon B\to P$ with $as=bg$ and $b\in W$.
Composition is given by

$$
 [g,t][f,s]=[af,bt].
$$

The functor $J\colon\mathcal C\to\mathcal F$ given by $JX=X$ and
$J(f)=[f,1_Y]$ for $f\colon X\to Y$ is a localisation at $W$.
Every functor $F\colon\mathcal C\to\mathcal E$ inverting $W$ factors uniquely
as $F=\widehat F J$ for a functor $\widehat F\colon\mathcal F\to\mathcal E$.
:::

:::{prf:proof}
The fractions form a set in the chosen universe, since their auxiliary object and both
arrows range over sets there. The quotient is defined by {prf:ref}`lem-equivalence-of-fractions`.
The square axiom supplies $a,b$, and $bt\in W$ by closure under composition.

*Choice of square.* Refining the second fraction can change $b$ to a composite
that need not lie in $W$. We therefore show that the product is independent of the square
even if we require only $bt\in W$. For two such squares $(a,b)$ and $(a',b')$,
apply the square axiom to the denominators $bt$ and $b't$. We obtain
$ubt=vb't$ with $v\in W$, so this common composite belongs to $W$.
Apply the cancellation axiom at $t$ to obtain $c\in W$ with $cub=cvb'$. Then

$$
 cuas=cubg=cvb'g=cva's.
$$

Apply the same axiom at $s$ to obtain $d\in W$ with $dcua=dcva'$.
The arrows $dcu$ and $dcv$ give a common refinement of the two products,
with denominator $dcvb't\in W$.

*Choice of representatives.* It suffices to replace one fraction at a time
by a refinement, since equivalent fractions have a common refinement.
For $(uf,us)$ in place of $(f,s)$, choose a square $a'us=bg$ with $b\in W$.
The square $(a'u,b)$ for the original pair gives exactly the same product.
For $(vg,vt)$ in place of $(g,t)$, choose $as=b'vg$ with $b'\in W$.
The square $(a,b'v)$ for the original pair gives the same product since
$b'vt\in W$, even if $b'v$ does not lie in $W$.

*Category laws.* For $[f,s][1_X,1_X]$ use the square $f1_X=1_Af$,
and for $[1_Y,1_Y][f,s]$ use $1_As=s1_Y$. Both give $[f,s]$.
For a third fraction $Z\xrightarrow{h}D\xleftarrow{r}T$ choose, successively,

$$
 as=bg,\qquad ct=dh,\qquad eb=kc,\qquad b,d,k\in W.
$$

The last square exists because $b\in W$. To compose $[h,r]$ with $[af,bt]$,
use $e(bt)=kdh$. To compose $[cg,dr]$ with $[f,s]$, use $(ea)s=kcg$.
Both products are $[eaf,kdr]$, proving associativity.

*The functor.* With identity denominators the square $g1=1g$ gives
$J(g)J(f)=J(gf)$ for composable arrows, and $J$ preserves identities.
For $s\colon Y\to A$ in $W$, put $i_s=[1_A,s]$. The square $1_A1_A=1_A1_A$
gives $i_sJ(s)=[s,s]=[1_Y,1_Y]$, the first pair being a refinement of the second.
Using $1_As=1_As$ gives $J(s)i_s=[1_A,1_A]$.
Also $[f,s]=i_sJ(f)$ by the identity square.

*Factorisation.* A functor extending $F$ along $J$ must take $X$ to $FX$
and $[f,s]$ to $F(s)^{-1}F(f)$, since functors preserve inverses
({prf:ref}`prop-functors-preserve-isomorphisms`). For a refinement $(uf,us)$
the arrow $F(u)=F(us)F(s)^{-1}$ is invertible, so the formula gives the same
value. It therefore defines a map on classes. It preserves identities, and for a
square $as=bg$ with $b\in W$ we have

$$
 F(bt)^{-1}F(af)=F(t)^{-1}F(b)^{-1}F(a)F(f)
 =F(t)^{-1}F(g)F(s)^{-1}F(f).
$$

Thus the formula gives the required functor $\widehat F$.

Finally let $Q$ be the path localisation of {prf:ref}`thm-existence-of-categorical-localisation`.
Its factorisation property gives $\overline J Q=J$, and the one just proved gives
$\widehat Q J=Q$. Now $\widehat Q\overline J Q=Q$ and $\overline J\widehat Q J=J$.
Uniqueness in each factorisation makes $\widehat Q\overline J$ and
$\overline J\widehat Q$ the respective identity functors. In particular $\overline J$
is an equivalence, as required by {prf:ref}`def-categorical-localisation`.
:::

:::{prf:theorem} Normal forms in a localisation
:label: thm-normal-forms-in-categorical-localisation

Let $L\colon\mathcal C\to\mathcal D$ be a localisation at $W$, and let $X,Y$ be
objects of $\mathcal C$.

1. If $W$ admits a left calculus of fractions, every arrow $LX\to LY$ is
   $L(s)^{-1}L(f)$ for a left fraction $(f,s)$ from $X$ to $Y$. Two such fractions
   give the same arrow if and only if they have a common refinement.
1. If $W$ admits a right calculus of fractions, every arrow $LX\to LY$ is
   $L(f)L(s)^{-1}$ for a right fraction $(f,s)$ from $X$ to $Y$. Two such fractions
   give the same arrow if and only if they have a common refinement.

:::

:::{prf:proof}
For (1) take $J\colon\mathcal C\to\mathcal F$ from {prf:ref}`prop-localisation-by-fractions`.
By {prf:ref}`prop-equivalence-of-categorical-localisations` there are an equivalence
$E\colon\mathcal F\to\mathcal D$ and a natural isomorphism $\alpha\colon EJ\Rightarrow L$.
Each component $\alpha_X\colon E(JX)\to LX$ is invertible
({prf:ref}`def-natural-transformation`).
Since $E$ is fully faithful ({prf:ref}`thm-equivalence-criterion`), the map

$$
 \mathcal F(X,Y)\longrightarrow\mathcal D(LX,LY),
 \qquad p\longmapsto \alpha_Y E(p)\alpha_X^{-1}
$$

is bijective. For $p=[f,s]=J(s)^{-1}J(f)$, naturality at $f$ and $s$ gives

$$
 \alpha_Y E(p)\alpha_X^{-1}
 =\alpha_Y E(J(s))^{-1}\alpha_A^{-1}\alpha_A E(J(f))\alpha_X^{-1}
 =L(s)^{-1}L(f),
$$

where $A$ is the common target. Surjectivity gives the representation and injectivity
gives the equality criterion.

For (2), reversing the order of a path and taking each step in the opposite category
identifies $\mathcal C[W^{-1}]^{\mathrm{op}}$ with
$\mathcal C^{\mathrm{op}}[(W^{\mathrm{op}})^{-1}]$. The moves correspond in both
directions, and concatenation reverses order. Under this identification the evaluation
for $L^{\mathrm{op}}$ is the opposite of that for $L$, hence an equivalence by taking
opposites of a quasi-inverse and the comparison isomorphisms.
Thus $L^{\mathrm{op}}$ is a localisation. Apply (1) from $Y$ to $X$ in
$\mathcal C^{\mathrm{op}}$, where the left fractions and refinements are precisely
the reversals of the right ones in $\mathcal C$.
:::

:::{prf:corollary} Equality after localisation
:label: cor-categorical-localisation-equality

Let $L\colon\mathcal C\to\mathcal D$ be a localisation at $W$ and
$f,g\colon X\to Y$ parallel arrows of $\mathcal C$.

1. Under a left calculus for $W$, $L(f)=L(g)$ if and only if $sf=sg$
   for some $s\colon Y\to Z$ in $W$.
1. Under a right calculus for $W$, $L(f)=L(g)$ if and only if $fs=gs$
   for some $s\colon Z\to X$ in $W$.

:::

:::{prf:proof}
Apply {prf:ref}`thm-normal-forms-in-categorical-localisation` to $(f,1_Y)$ and
$(g,1_Y)$ in (1). For a common refinement the refining arrows coincide since
$u1_Y=v1_Y$. Their common value $s$ must belong to $W$ and satisfy $sf=sg$.
Conversely, such an $s$ gives the common refinement $(sf,s)$.
In (2) use $(f,1_X)$ and $(g,1_X)$. Now $1_Xu=1_Xv$ forces the same arrow
$s\in W$ on both sides, and the common refinement is exactly $(fs,s)=(gs,s)$.
:::

% history

Gabriel and Zisman developed calculi of fractions to compute the categories obtained by
formally inverting arrows in their 1967 work on homotopy theory
(Sections 2.1 and 2.2, pp. 5 and 8 of {cite}`Riehl2022Homotopical`).
Verdier treats multiplicative systems that satisfy both sets of axioms
(Chapter II, 2.1.1, pp. 111–112 of {cite}`Verdier1996`). He constructs the hom-sets by
filtered colimits and states that every arrow has both a left and a right fraction
representation (Chapter II, 2.2.1 and Theorem 2.2.2, pp. 117–119 of {cite}`Verdier1996`).
His comparison with the opposite category exchanges the two descriptions
(Chapter II, Corollary 2.2.4(a) of {cite}`Verdier1996`).

This page follows the Stacks Project in treating left and right multiplicative systems
separately (Definition 4.27.1 and Lemmas 4.27.2 and 4.27.11 of {cite}`StacksProject`).
There the fraction categories have the same objects as the original category, and
factorisation through the localisation functor is unique
(Lemmas 4.27.8 and 4.27.16 of {cite}`StacksProject`).
{prf:ref}`thm-normal-forms-in-categorical-localisation` transfers the description
by fractions to any equivalent localisation. For identity denominators this gives the
equality tests of {prf:ref}`cor-categorical-localisation-equality`
(Lemmas 4.27.6 and 4.27.14 of {cite}`StacksProject`).

% formalisation-note

In Mathlib, Joël Riou formalises both calculi in
`Mathlib/CategoryTheory/Localization/CalculusOfFractions.lean`.
He constructs the category of left fractions and proves the normal forms and
equality tests for any localisation. The proof for right fractions uses his result
in `Opposite.lean` in the same directory that the opposite of a localisation
is a localisation at the reversed arrows. The links do not cover the opening
example of a commutative monoid.
