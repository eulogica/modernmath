(sec-hopf-algebras)=
# Hopf algebras

A Hopf algebra is a bialgebra in which the identity map has an inverse for convolution.
This inverse is called the *antipode*. In the group algebra $R[G]$ it sends the basis element
$[g]$ to $[g^{-1}]$. Indeed, comultiplication sends $[g]$ to $[g]\otimes[g]$
({prf:ref}`prop-monoid-algebra-bialgebra`). Applying the antipode to either factor and
then multiplying gives $[1_G]$, the value of the convolution unit on $[g]$.

Inversion in a group reverses the order of factors. The antipode does the same in every
Hopf algebra. To see why, one uses convolution a second time, now on maps from the tensor
square of the algebra to the algebra itself.

This page contains the following statements.

* {prf:ref}`def-coalgebra-convolution` and {prf:ref}`prop-coalgebra-convolution-algebra`
give the product and unit of the convolution algebra.
* {prf:ref}`prop-coalgebra-convolution-functoriality` describes how composition acts on convolution algebras.
* {prf:ref}`def-hopf-algebra` gives the antipode identities, and
{prf:ref}`prop-hopf-antipode-unique` proves uniqueness of the antipode.
* {prf:ref}`thm-hopf-antipode-reverses-multiplication` shows that the antipode reverses products
and preserves the unit and counit.
* {prf:ref}`prop-group-algebra-hopf-algebra` gives the antipode of a group algebra.
* {prf:ref}`prop-transport-of-antipode` transports an antipode along a bialgebra isomorphism.
* {prf:ref}`prop-tensor-product-hopf-algebra` constructs tensor products of Hopf algebras.
* {prf:ref}`def-hopf-ideal` and {prf:ref}`prop-quotient-hopf-algebra` describe how an
antipode descends to a quotient.

**Conventions.** The base ring $R$ is a commutative ring with identity, possibly the zero ring.
Algebras are associative and unital, with the image of $R$ in the centre. Algebra homomorphisms
are $R$-linear and preserve the identity.
All structures and tensor products are over $R$. We write maps on the left, with $gf=g\circ f$.
For an algebra $A$ write $m_A\colon A\otimes A\to A$ for multiplication and $\eta_A\colon R\to A$
for $r\mapsto r1_A$. For a coalgebra $C$ we use Sweedler notation
$\Delta_C(c)=\sum c_1\otimes c_2$ ({prf:ref}`def-coalgebra`).

:::{prf:definition} Convolution of linear maps
:label: def-coalgebra-convolution

Let $C$ be an $R$-coalgebra and $A$ an $R$-algebra. The *convolution* of two $R$-linear maps
$f,g\colon C\to A$ is the linear map

$$
f*g=m_A(f\otimes g)\Delta_C,\qquad
(f*g)(c)=\sum f(c_1)g(c_2).
$$

:::

:::{prf:proposition} Convolution algebra
:label: prop-coalgebra-convolution-algebra

For an $R$-coalgebra $C$ and an $R$-algebra $A$, the module $\operatorname{Hom}_R(C,A)$
with convolution as multiplication is an associative unital $R$-algebra. Its unit is
$\eta_A\varepsilon_C$, the map $c\mapsto\varepsilon_C(c)1_A$.
:::

:::{prf:proof}
Convolution is bilinear because $f\otimes g$ is linear in each map. For $f,g,h\colon C\to A$
linear, coassociativity in $C$ and associativity in $A$ give

$$
((f*g)*h)(c)=\sum f(c_1)g(c_2)h(c_3)=(f*(g*h))(c).
$$

Indeed, the two expansions use $(\Delta_C\otimes\mathrm{id})\Delta_C(c)$ and
$(\mathrm{id}\otimes\Delta_C)\Delta_C(c)$, respectively. With $u=\eta_A\varepsilon_C$ we have

$$
(u*f)(c)=f\Bigl(\sum\varepsilon_C(c_1)c_2\Bigr)=f(c),\qquad
(f*u)(c)=f\Bigl(\sum c_1\varepsilon_C(c_2)\Bigr)=f(c).
$$

Thus $u$ is a unit, and $(ru)*f=rf=f*(ru)$ for every $r\in R$.
:::

:::{prf:proposition} Composition and convolution
:label: prop-coalgebra-convolution-functoriality

Let $p\colon D\to C$ be an $R$-coalgebra homomorphism and $q\colon A\to B$ an $R$-algebra
homomorphism. The maps

$$
\begin{aligned}
\operatorname{Hom}_R(C,A)&\to\operatorname{Hom}_R(D,A),& f&\mapsto fp,\\
\operatorname{Hom}_R(C,A)&\to\operatorname{Hom}_R(C,B),& f&\mapsto qf
\end{aligned}
$$

are unital homomorphisms of convolution algebras.
:::

:::{prf:proof}
Both maps are linear. For $d\in D$ and $c\in C$ we have

$$
\begin{aligned}
((f*g)p)(d)&=\sum f(p(d_1))g(p(d_2))=((fp)*(gp))(d),\\
(q(f*g))(c)&=\sum q(f(c_1))q(g(c_2))=((qf)*(qg))(c).
\end{aligned}
$$

The first line uses $\Delta_C p=(p\otimes p)\Delta_D$ and the second uses multiplicativity
of $q$. The units are preserved since $\varepsilon_C p=\varepsilon_D$ and $q\eta_A=\eta_B$.
:::

:::{prf:definition} Hopf algebra and antipode
:label: def-hopf-algebra

A *Hopf algebra* over $R$ is an $R$-bialgebra $H$ with an $R$-linear map $S\colon H\to H$,
the *antipode*, such that

$$
S*\mathrm{id}_H=\eta_H\varepsilon_H=\mathrm{id}_H*S.
$$

Equivalently, for every $a\in H$,

$$
\sum S(a_1)a_2=\varepsilon_H(a)1_H=\sum a_1S(a_2).
$$

:::

:::{prf:proposition} Uniqueness of the antipode
:label: prop-hopf-antipode-unique

Let $H$ be an $R$-Hopf algebra with antipode $S$. If an $R$-linear map $T\colon H\to H$ is a left
or a right convolution inverse of $\mathrm{id}_H$, then $T=S$.
:::

:::{prf:proof}
Write $u=\eta_H\varepsilon_H$ and $i=\mathrm{id}_H$. If $T*i=u$, then
$T=T*(i*S)=(T*i)*S=S$. If $i*T=u$, then $T=(S*i)*T=S*(i*T)=S$.
:::

:::{prf:theorem} The antipode reverses multiplication
:label: thm-hopf-antipode-reverses-multiplication

Let $H$ be an $R$-Hopf algebra with antipode $S$ and counit $\varepsilon$. For all $a,b\in H$,

$$
S(1)=1,\qquad S(ab)=S(b)S(a),\qquad \varepsilon(S(a))=\varepsilon(a).
$$

:::

:::{prf:proof}
The antipode identity at $1$ gives $S(1)1=1$ since $\Delta(1)=1\otimes1$ and $\varepsilon(1)=1$.
To prove the product formula we exhibit $Sm$ and the map $a\otimes b\mapsto S(b)S(a)$ as
a left and a right inverse, respectively, of multiplication $m$. Work in the convolution algebra $\operatorname{Hom}_R(H\otimes H,H)$, with unit
$u$. Multiplication $m\colon H\otimes H\to H$ is a coalgebra homomorphism by
{prf:ref}`prop-bialgebra-coalgebra-compatibility`. Precomposition by $m$ therefore sends
$S*\mathrm{id}_H=\eta_H\varepsilon$ to $(Sm)*m=u$ by
{prf:ref}`prop-coalgebra-convolution-functoriality`.

The bilinear map $(a,b)\mapsto S(b)S(a)$ induces a linear map $T\colon H\otimes H\to H$.
By {prf:ref}`prop-tensor-product-coalgebra`,

$$
\begin{aligned}
(m*T)(a\otimes b)
&=\sum a_1b_1S(b_2)S(a_2)\\
&=\varepsilon(b)\sum a_1S(a_2)\\
&=\varepsilon(a)\varepsilon(b)1_H=u(a\otimes b).
\end{aligned}
$$

Here the sums over $a$ and $b$ are independent, and scalars are central. Thus $m*T=u$ since pure
tensors generate. Associativity gives $Sm=(Sm)*(m*T)=((Sm)*m)*T=T$, as required.

Finally the counit law, linearity of $S$, and multiplicativity of $\varepsilon$ give

$$
\varepsilon(S(a))
=\sum\varepsilon(S(a_1))\varepsilon(a_2)
=\varepsilon\Bigl(\sum S(a_1)a_2\Bigr)
=\varepsilon(\varepsilon(a)1_H)=\varepsilon(a).
$$

:::

:::{prf:proposition} Group algebra as a Hopf algebra
:label: prop-group-algebra-hopf-algebra

For a group $G$ and a commutative ring $R$, the group algebra $R[G]$ with the bialgebra structure of
{prf:ref}`prop-monoid-algebra-bialgebra` is a Hopf algebra with $S([g])=[g^{-1}]$ for $g\in G$.
:::

:::{prf:proof}
Extend the formula linearly on the group basis. Since $\Delta([g])=[g]\otimes[g]$, the two antipode
identities on $[g]$ are

$$
[g^{-1}][g]=[1_G]=[g][g^{-1}],
$$

where $[1_G]=\varepsilon([g])1_{R[G]}$. They hold everywhere by linearity.
:::

:::{prf:proposition} Transport of the antipode
:label: prop-transport-of-antipode

Let $B$ be an $R$-bialgebra, $H$ an $R$-Hopf algebra with antipode $S$, and
$e\colon B\to H$ a bialgebra isomorphism. Then $B$ is a Hopf algebra with antipode $e^{-1}Se$.
:::

:::{prf:proof}
Precomposition by $e$ and postcomposition by $e^{-1}$ give a unital algebra homomorphism
$\operatorname{Hom}_R(H,H)\to\operatorname{Hom}_R(B,B)$ for convolution by
{prf:ref}`prop-coalgebra-convolution-functoriality`. It takes $\mathrm{id}_H$ to $\mathrm{id}_B$,
so it takes its two-sided inverse $S$ to a two-sided inverse of $\mathrm{id}_B$.
:::

:::{prf:proposition} Tensor product of Hopf algebras
:label: prop-tensor-product-hopf-algebra

Let $H$ and $K$ be $R$-Hopf algebras with antipodes $S_H$ and $S_K$. The bialgebra $H\otimes K$
of {prf:ref}`prop-tensor-product-bialgebra` is a Hopf algebra with antipode $S_H\otimes S_K$.
:::

:::{prf:proof}
Put $T=S_H\otimes S_K$. The coalgebra of {prf:ref}`prop-tensor-product-coalgebra`
and the multiplication of {prf:ref}`def-tensor-product-of-algebras` give

$$
\begin{aligned}
(T*\mathrm{id})(a\otimes b)
 &=\Bigl(\sum S_H(a_1)a_2\Bigr)\otimes\Bigl(\sum S_K(b_1)b_2\Bigr),\\
(\mathrm{id}*T)(a\otimes b)
 &=\Bigl(\sum a_1S_H(a_2)\Bigr)\otimes\Bigl(\sum b_1S_K(b_2)\Bigr).
\end{aligned}
$$

Both are $\varepsilon_H(a)\varepsilon_K(b)(1_H\otimes1_K)$, the value of the convolution unit.
Pure tensors generate $H\otimes K$, which proves the two identities.
:::

:::{prf:definition} Hopf ideal
:label: def-hopf-ideal

A *Hopf ideal* in an $R$-Hopf algebra $H$ with antipode $S$ is a two-sided ideal $I$ of $H$
which is a coideal ({prf:ref}`def-coalgebra-coideal`) and satisfies $S(I)\subseteq I$.
:::

:::{prf:proposition} Quotient Hopf algebra
:label: prop-quotient-hopf-algebra

Let $I$ be a Hopf ideal of an $R$-Hopf algebra $H$ with antipode $S$. For the quotient map
$q\colon H\to H/I$, the bialgebra of {prf:ref}`prop-quotient-bialgebra` is a Hopf algebra
with antipode $\overline S$ given by $\overline S(q(a))=q(S(a))$.
:::

:::{prf:proof}
Since $S(I)\subseteq I$, the formula defines a linear map on the quotient. The map $q$ is a
bialgebra homomorphism, so $\Delta_{H/I}(q(a))=\sum q(a_1)\otimes q(a_2)$ and
$\varepsilon_{H/I}(q(a))=\varepsilon_H(a)$. Applying $q$ to the two antipode identities in $H$ gives

$$
\sum\overline S(q(a_1))q(a_2)
=\varepsilon_{H/I}(q(a))1_{H/I}
=\sum q(a_1)\overline S(q(a_2)).
$$

Every element of $H/I$ is some $q(a)$, so $\overline S$ is an antipode.
:::

% history

In his 2006 preprint Cartier describes the comultiplication arising in Hopf's 1941 work on spaces with
a continuous multiplication. On a compact manifold the multiplication induces a map from
cohomology over a field to its tensor square (Section 2.3, p. 15 of {cite}`Cartier2006Primer`).
To illustrate the additional role of the antipode, Cartier takes the algebra of a finite group
over a field. Inversion in the group gives what he calls the *antipodism*
(Section 3.5(A), pp. 31–32, especially (54) of {cite}`Cartier2006Primer`).

Manchon's lectures appeared in 2003 in the proceedings of the 2001 Glanon meeting.
In the 2006 arXiv version he gives the group algebra example for arbitrary groups over a field
and discusses Hopf quotients in the construction of universal enveloping algebras
(arXiv v2, Proposition I.6.1 and Section I.6.3, pp. 22–23 of {cite}`Manchon2006`).
In that version of Lemma I.6.2 the printed inclusion $S(H)\subset H$ concerns the whole algebra.
The condition used for descent in {prf:ref}`prop-quotient-hopf-algebra` is
$S(I)\subseteq I$ for the ideal.

Over a commutative ring, this page follows Grinberg and Reiner's treatment of convolution,
the antipode, and tensor products (Section 1.4, pp. 15–20 of {cite}`GrinbergReiner2020`).
They trace the convolution proof of the reversed product formula to Sweedler
(proof of Proposition 1.4.10 and reference 213 of {cite}`GrinbergReiner2020`).
They give the counit identity as part of Exercise 1.4.28 (p. 23 of {cite}`GrinbergReiner2020`).
The version of Grinberg and Reiner's notes cited here is an unrefereed preprint.

% formalisation-note

In `Mathlib/RingTheory`, Yaël Dillies, Michał Mrugała, and Yunzhou Xie develop
convolution in `Coalgebra/Convolution.lean`. In `HopfAlgebra/Convolution.lean`
they prove uniqueness of the antipode on either side and the reversed product
formula. Ali Ramsey gives the axioms in `HopfAlgebra/Basic.lean`, proves the
unit and counit identities, and transports the antipode along a bialgebra
isomorphism.

In the same Hopf algebra directory, Amelia Livingston treats group algebras
in `MonoidAlgebra.lean` and, with Andrew Yang, tensor products in
`TensorProduct.lean`. These results allow a commutative base semiring.
Robert Hawkins constructs the quotient over a commutative ring in
`Quotient.lean`, using the result on surjective bialgebra homomorphisms
from `HopfAlgebra/Convolution.lean`.
