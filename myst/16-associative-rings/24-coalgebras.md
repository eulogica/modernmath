(sec-coalgebras)=
# Coalgebras

A coalgebra is a module with a coassociative comultiplication and a counit.
The comultiplication sends an element of the module to a sum of tensors. Applying the counit
to either factor and multiplying out the scalars recovers the original element.

For example, take the free module on a set $X$ with basis $(e_x)_{x\in X}$. Put

$$
\Delta(e_x)=e_x\otimes e_x,\qquad \varepsilon(e_x)=1,
$$

and extend both maps linearly. Applying $\Delta$ to either factor of $\Delta(e_x)$ gives
$e_x\otimes e_x\otimes e_x$, and applying $\varepsilon$ to either factor recovers $e_x$.
These identities hold on the whole module by linearity. When $X$ is a group, this is the
coalgebra of its group ring ({prf:ref}`prop-monoid-algebra-bialgebra`).

This page contains the following statements.

* {prf:ref}`def-coalgebra` and {prf:ref}`def-cocommutative-coalgebra` give the coalgebra axioms
and the extra symmetry of cocommutativity.
* {prf:ref}`def-coalgebra-homomorphism` and {prf:ref}`def-coalgebra-isomorphism` describe maps
that preserve both operations and when they are invertible.
* {prf:ref}`prop-base-ring-coalgebra` identifies the counit as the unique coalgebra
homomorphism to the base ring.
* {prf:ref}`prop-tensor-product-coalgebra` and {prf:ref}`prop-tensor-product-of-coalgebra-maps`
construct tensor products of coalgebras and of their homomorphisms.
* {prf:ref}`prop-cocommutative-comultiplication-homomorphism` shows that in a cocommutative
coalgebra the comultiplication is itself a coalgebra homomorphism.
* {prf:ref}`def-coalgebra-coideal` and {prf:ref}`prop-quotient-coalgebra`
give the conditions on a submodule that allow both operations to descend to the quotient.

**Conventions.** Throughout, $R$ is a commutative ring with identity, possibly the zero ring.
Modules, linear maps, and tensor products are over $R$ ([](#sec-tensor-products-of-modules)).
We write maps on the left, with $gf=g\circ f$, and use the unit and associativity isomorphisms of
{prf:ref}`prop-tensor-product-isomorphisms` to identify $R\otimes C$ and $C\otimes R$ with $C$
and to omit parentheses in iterated tensor products.

:::{prf:definition} Coalgebra
:label: def-coalgebra

An *$R$-coalgebra* is an $R$-module $C$ with two linear maps, the *comultiplication*
$\Delta\colon C\to C\otimes C$ and the *counit* $\varepsilon\colon C\to R$, satisfying

$$
(\Delta\otimes\mathrm{id})\Delta=(\mathrm{id}\otimes\Delta)\Delta,\qquad
(\varepsilon\otimes\mathrm{id})\Delta=\mathrm{id}_C=(\mathrm{id}\otimes\varepsilon)\Delta.
$$

The first identity is *coassociativity*. In the counit identities we use the unit isomorphisms
of {prf:ref}`prop-tensor-product-isomorphisms`.

In *Sweedler notation* we write $\Delta(c)=\sum c_1\otimes c_2$ for a finite sum of pure tensors.
For a bilinear map $b$ on $C\times C$, the expression $\sum b(c_1,c_2)$ is independent of the sum chosen,
since it is the value at $\Delta(c)$ of the linear map induced by $b$
({prf:ref}`thm-tensor-product-universal-property`). The counit identities read

$$
\sum\varepsilon(c_1)c_2=c=\sum c_1\varepsilon(c_2).
$$

We write $\sum c_1\otimes c_2\otimes c_3$ for the common value at $c$ in the coassociativity identity.
:::

:::{prf:definition} Cocommutative coalgebra
:label: def-cocommutative-coalgebra

An $R$-coalgebra $C$ is *cocommutative* if $\tau\Delta=\Delta$, where
$\tau\colon C\otimes C\to C\otimes C$ interchanges the factors, $\tau(x\otimes y)=y\otimes x$.
:::

:::{prf:definition} Coalgebra homomorphism
:label: def-coalgebra-homomorphism

A *coalgebra homomorphism* between $R$-coalgebras $C$ and $D$ is an $R$-linear map
$f\colon C\to D$ such that

$$
\Delta_D f=(f\otimes f)\Delta_C,\qquad \varepsilon_D f=\varepsilon_C.
$$

:::

:::{prf:definition} Coalgebra isomorphism
:label: def-coalgebra-isomorphism

A *coalgebra isomorphism* is a coalgebra homomorphism with a two-sided inverse that is a
coalgebra homomorphism. Every bijective coalgebra homomorphism $f\colon C\to D$ is an isomorphism.
Indeed, its inverse $h$ is linear. Composing the identities for $f$ on the right with $h$ gives
$\Delta_D=(f\otimes f)\Delta_C h$ and $\varepsilon_D=\varepsilon_C h$. Applying $h\otimes h$ to
the first equality gives $(h\otimes h)\Delta_D=\Delta_C h$ by {prf:ref}`prop-tensor-product-of-maps`(2).
:::

:::{prf:proposition} The base ring and the counit
:label: prop-base-ring-coalgebra

Every commutative ring $R$ is an $R$-coalgebra with $\Delta_R(r)=1\otimes r=r\otimes1$ and
$\varepsilon_R(r)=r$. For every $R$-coalgebra $C$, its counit $\varepsilon_C$ is the unique
coalgebra homomorphism $C\to R$.
:::

:::{prf:proof}
Both iterates of $\Delta_R$ send $r$ to $1\otimes1\otimes r$, and both counit composites send $r$ to $r$.
Write $\varepsilon=\varepsilon_C$. Applying $\mathrm{id}_R\otimes\varepsilon$ to
$\sum\varepsilon(c_1)\otimes c_2=1\otimes c$ gives

$$
(\varepsilon\otimes\varepsilon)\Delta_C(c)=1\otimes\varepsilon(c)=\Delta_R(\varepsilon(c)).
$$

Also $\varepsilon_R\varepsilon=\varepsilon$. Conversely, any coalgebra homomorphism $f\colon C\to R$
satisfies $f=\varepsilon_R f=\varepsilon$.
:::

:::{prf:proposition} Tensor product of coalgebras
:label: prop-tensor-product-coalgebra

Let $C$ and $D$ be $R$-coalgebras. Their tensor product $C\otimes D$ is an $R$-coalgebra with

$$
\begin{aligned}
\Delta(c\otimes d)&=\sum(c_1\otimes d_1)\otimes(c_2\otimes d_2),\\
\varepsilon(c\otimes d)&=\varepsilon_C(c)\varepsilon_D(d).
\end{aligned}
$$

The sum runs independently over the terms of $\Delta_C(c)$ and $\Delta_D(d)$.
:::

:::{prf:proof}
The comultiplication is $\Delta_C\otimes\Delta_D$ followed by interchange of the middle factors.
The counit is $\varepsilon_C\otimes\varepsilon_D$ followed by $R\otimes R\cong R$. Thus both are
well-defined linear maps. By {prf:ref}`thm-tensor-product-universal-property`(1) it suffices to
check the identities on $c\otimes d$. Applying $\Delta$ to the first factor of $\Delta(c\otimes d)$
uses the first iterates $(\Delta_C\otimes\mathrm{id})\Delta_C$ and
$(\Delta_D\otimes\mathrm{id})\Delta_D$. Applying it to the second uses the other two iterates.
By coassociativity in each coalgebra both give

$$
\sum(c_1\otimes d_1)\otimes(c_2\otimes d_2)\otimes(c_3\otimes d_3).
$$

The left counit composite gives
$\bigl(\sum\varepsilon_C(c_1)c_2\bigr)\otimes\bigl(\sum\varepsilon_D(d_1)d_2\bigr)=c\otimes d$.
The right composite gives
$\bigl(\sum c_1\varepsilon_C(c_2)\bigr)\otimes\bigl(\sum d_1\varepsilon_D(d_2)\bigr)=c\otimes d$.
:::

:::{prf:proposition} Tensor product of coalgebra homomorphisms
:label: prop-tensor-product-of-coalgebra-maps

If $f\colon C\to C'$ and $g\colon D\to D'$ are homomorphisms of $R$-coalgebras, then
$f\otimes g\colon C\otimes D\to C'\otimes D'$ is a coalgebra homomorphism.
:::

:::{prf:proof}
Put $h=f\otimes g$. Since $\Delta_{C'}(f(c))=\sum f(c_1)\otimes f(c_2)$ and likewise for $g$,
{prf:ref}`prop-tensor-product-coalgebra` gives

$$
\Delta_{C'\otimes D'}h(c\otimes d)
=\sum h(c_1\otimes d_1)\otimes h(c_2\otimes d_2)
=(h\otimes h)\Delta_{C\otimes D}(c\otimes d).
$$

Also $\varepsilon_{C'}(f(c))\varepsilon_{D'}(g(d))=\varepsilon_C(c)\varepsilon_D(d)$.
Pure tensors generate $C\otimes D$, so these two checks suffice.
:::

:::{prf:proposition} Comultiplication as a coalgebra homomorphism
:label: prop-cocommutative-comultiplication-homomorphism

If $C$ is a cocommutative $R$-coalgebra, its comultiplication $\Delta\colon C\to C\otimes C$
is a coalgebra homomorphism.
:::

:::{prf:proof}
Write $\varepsilon=\varepsilon_C$. Applying $\varepsilon$ to $\sum\varepsilon(c_1)c_2=c$ gives
$\varepsilon_{C\otimes C}\Delta(c)=\sum\varepsilon(c_1)\varepsilon(c_2)=\varepsilon(c)$.
By {prf:ref}`prop-tensor-product-coalgebra`, $\Delta_{C\otimes C}\Delta$ is
$(\Delta\otimes\Delta)\Delta$ followed by interchange of the middle factors. Coassociativity gives

$$
\begin{aligned}
(\Delta\otimes\Delta)\Delta
&=(\mathrm{id}\otimes\mathrm{id}\otimes\Delta)(\Delta\otimes\mathrm{id})\Delta\\
&=(\mathrm{id}\otimes\mathrm{id}\otimes\Delta)(\mathrm{id}\otimes\Delta)\Delta\\
&=(\mathrm{id}\otimes\Delta\otimes\mathrm{id})(\mathrm{id}\otimes\Delta)\Delta.
\end{aligned}
$$

The last equality uses coassociativity on the second factor of $\Delta$. In the last expression
the middle factors come from one application of $\Delta$.
Interchanging them therefore leaves the map unchanged by cocommutativity.
:::

:::{prf:definition} Coideal
:label: def-coalgebra-coideal

A *coideal* of an $R$-coalgebra $C$ is a submodule $I$ such that, for the inclusion $i\colon I\to C$,

$$
\varepsilon_C(I)=0,\qquad
\Delta_C(I)\subseteq
\operatorname{im}(i\otimes\mathrm{id}_C)+\operatorname{im}(\mathrm{id}_C\otimes i).
$$

The sum is taken in $C\otimes C$. Neither tensor map is required to be injective
(compare {prf:ref}`ex-tensor-products-of-cyclic-groups`(3)).
:::

:::{prf:proposition} Quotient coalgebra
:label: prop-quotient-coalgebra

Let $I$ be a coideal of an $R$-coalgebra $C$, and let $q\colon C\to C/I$ be the quotient map.
There is a unique $R$-coalgebra structure on $C/I$ for which $q$ is a coalgebra homomorphism.
Its maps satisfy

$$
\overline{\Delta}(q(c))=(q\otimes q)\Delta_C(c),\qquad
\overline{\varepsilon}(q(c))=\varepsilon_C(c).
$$

:::

:::{prf:proof}
{prf:ref}`thm-tensor-product-right-exact`(2) identifies $\ker(q\otimes q)$ with the submodule
generated by $x\otimes y$ with $x\in I$ or $y\in I$. This is precisely the sum of the two images in
{prf:ref}`def-coalgebra-coideal`, since pure tensors generate $I\otimes C$ and $C\otimes I$.
Thus $(q\otimes q)\Delta_C$ and $\varepsilon_C$ vanish on $I$, so the formulas define linear maps on
$C/I$. They are forced by the homomorphism identities and the surjectivity of $q$.

At $q(c)$ the two coassociativity composites both give
$\sum q(c_1)\otimes q(c_2)\otimes q(c_3)$ by coassociativity in $C$. The two counit composites give
$q(\sum\varepsilon_C(c_1)c_2)$ and $q(\sum c_1\varepsilon_C(c_2))$, both equal to $q(c)$.
Every element of the quotient has this form.
:::

% history

Cartier recalls that in 1955, prompted by Dieudonné's work on formal Lie groups,
he dropped the grading and graded commutativity assumptions that had arisen in the study
of the cohomology of compact Lie groups. He traces the introduction of coalgebras and
comodules to his seminar on hyperalgebras and formal Lie groups, which he lists under 1957
(Sections 1.1–1.2, p. 2, footnote 2, and reference 16, p. 75 of {cite}`Cartier2006Primer`).

For coalgebras over a commutative ring this page follows the lecture notes of Grinberg and
Reiner (Sections 1.2, 1.3, and 1.5 of {cite}`GrinbergReiner2020`). They give the tensor product
construction and ask when the comultiplication is a coalgebra homomorphism
(Definition 1.3.3 and Exercise 1.5.6(a) of {cite}`GrinbergReiner2020`).
{prf:ref}`prop-cocommutative-comultiplication-homomorphism` proves the implication
from cocommutativity. Their two-sided coideals give quotient coalgebras
(Definition 1.3.12 and footnote 17 of {cite}`GrinbergReiner2020`). {prf:ref}`def-coalgebra-coideal`
writes the two tensor products in that condition as images to avoid any assumption of flatness.
Positselski uses the same condition and notes that the coalgebra structure on the quotient is unique
(proof of Lemma 3.1 of {cite}`Positselski2025Corings`).
The version of the notes cited here is an unrefereed preprint.

% formalisation-note

Mathlib formalises coalgebras in `Mathlib/RingTheory/Coalgebra`. Ali Ramsey and Eric Wieser
give the axioms in `Basic.lean`. Kenny Lau, Yury Kudryashov, and Amelia Livingston define
homomorphisms in `Hom.lean` and prove uniqueness of the map to the base ring.
Amelia Livingston treats isomorphisms in `Equiv.lean` and, with Andrew Yang, tensor products
and the comultiplication of a cocommutative coalgebra in `TensorProduct.lean`.
These files allow a commutative base semiring.

In `Quotient.lean`, Robert Hawkins treats coideals over a commutative ring and constructs
the quotient coalgebra. The linked declarations give the formulas for its two maps.
The proof that these formulas determine the structure uniquely is given on this page.
