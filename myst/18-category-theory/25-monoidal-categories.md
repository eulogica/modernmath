(sec-monoidal-categories)=
# Monoidal categories

A monoidal category has a tensor product and a unit object, with coherent isomorphisms for reassociating products and removing units.

For example, take the Cartesian product of sets as tensor product and a singleton $I=\{*\}$ as unit.
One can send $((x,*),y)$ in $(X\times I)\times Y$ to $(x,y)$ directly by removing the
singleton on the right of $X$. Reassociating first gives $(x,(*,y))$, and removing the
singleton on the left of $Y$ gives the same pair. This equality is the triangle axiom.
Together with the pentagon axiom on four factors it ensures that any two ways
of rebracketing and removing units agree when they have the same formal source and target.

This page contains the following statements.

* {prf:ref}`def-monoidal-category` gives the pentagon and triangle axioms.
* {prf:ref}`prop-cartesian-tensor-products` constructs a tensor product from finite products.
* {prf:ref}`prop-endofunctor-monoidal-category` uses composition to tensor endofunctors.
* {prf:ref}`def-lax-monoidal-functor` and {prf:ref}`def-strong-monoidal-functor` give two ways for functors to respect tensor products.
* {prf:ref}`prop-composition-monoidal-functors` gives the comparison maps for identities and composites.
* {prf:ref}`def-free-monoidal-category-on-a-set` describes formal tensor expressions and their structural maps.
* {prf:ref}`thm-monoidal-coherence` shows that parallel structural maps agree.

Composition of endofunctors gives an example in which the structural isomorphisms
are identities. We take $F\otimes G=G\circ F$, the order used for integer shifts
in {prf:ref}`def-integer-shift-of-category`. We write $gf$ for $g\circ f$ and $1_X$ for the identity of $X$.

:::{prf:definition} Monoidal category
:label: def-monoidal-category

A *monoidal category* is a category $\mathcal C$ with a bifunctor
$\otimes\colon\mathcal C\times\mathcal C\to\mathcal C$
({prf:ref}`def-hom-functors`), called the *tensor product*,
a *unit object* $I$, and natural isomorphisms
({prf:ref}`def-natural-transformation`)

$$
\begin{aligned}
\alpha_{X,Y,Z}&\colon (X\otimes Y)\otimes Z\longrightarrow X\otimes(Y\otimes Z),\\
\lambda_X&\colon I\otimes X\longrightarrow X,\qquad
\rho_X\colon X\otimes I\longrightarrow X.
\end{aligned}
$$

These are the *associator* and the *left and right unitors*.
They satisfy the *pentagon* and *triangle* identities

$$
\begin{aligned}
&\alpha_{W,X,Y\otimes Z}\,\alpha_{W\otimes X,Y,Z}\\
&\qquad=(1_W\otimes\alpha_{X,Y,Z})\,\alpha_{W,X\otimes Y,Z}
  (\alpha_{W,X,Y}\otimes1_Z),\\
&(1_X\otimes\lambda_Y)\,\alpha_{X,I,Y}=\rho_X\otimes1_Y
\end{aligned}
$$

for all objects in the indicated positions.
:::

:::{prf:proposition} Cartesian tensor products
:label: prop-cartesian-tensor-products

In a category with finite products, any choice of binary products $X\times Y$
({prf:ref}`def-special-limits`) and terminal object $I$
({prf:ref}`def-initial-terminal`) gives a monoidal structure with these
products as tensor and $I$ as unit. The associator and unitors are the
canonical product isomorphisms.
:::

:::{prf:proof}
A map into an iterated product is determined by its components at the individual
factors, and every family of components occurs, by successive applications of the
binary product property. Components at designated unit factors are unique.
Define $f\times g$ by composing the two projections with $f$ and $g$, respectively.
Its components give the identity and composition laws for the bifunctor.

Between two bracketings of a list, allowing insertion and deletion of designated
units, take the map whose components at the listed factors are the corresponding
projections. Such maps compose to the map of the same kind, so reversing the
change gives an inverse. They are natural since either order of changing the
bracketing and applying maps at the listed factors has components given by the
same projections followed by those maps. The two paths in each axiom of
{prf:ref}`def-monoidal-category` have identical components.
:::

:::{prf:proposition} Tensor product of endofunctors
:label: prop-endofunctor-monoidal-category

For any category $\mathcal C$, working in a sufficiently large universe, the category
of its endofunctors ({prf:ref}`def-functor-category`) is monoidal with
$F\otimes G=G\circ F$ and unit the identity functor. The associator and unitors
are identities. For transformations
$u\colon F\to F'$ and $v\colon G\to G'$, the tensor is their horizontal composite

$$
(u\otimes v)_X=G'(u_X)v_{FX}=v_{F'X}G(u_X).
$$

:::

:::{prf:proof}
The two expressions agree by naturality of $v$. Each factor of the first is
natural in $X$, by functoriality of $G'$ and naturality of $u$, or by naturality
of $v$ on arrows in the image of $F$. Identities give identities. For further
transformations $u'\colon F'\to F''$ and $v'\colon G'\to G''$ we get

$$
\begin{aligned}
(u'\otimes v')_X(u\otimes v)_X
 &=G''(u'_X)v'_{F'X}G'(u_X)v_{FX}\\
 &=G''(u'_Xu_X)v'_{FX}v_{FX}
 =((u'u)\otimes(v'v))_X
\end{aligned}
$$

by naturality of $v'$. For $w\colon H\to H'$, both bracketings have component
$H'G'(u_X)H'(v_{FX})w_{GFX}$. Tensoring on either side by the identity
transformation of the identity functor leaves a transformation unchanged.
Thus the identity constraints are natural, and both axioms hold.
:::

:::{prf:definition} Lax monoidal functor
:label: def-lax-monoidal-functor

A *lax monoidal functor* between monoidal categories is a functor
$F\colon\mathcal C\to\mathcal D$ with comparison maps

$$
e^F\colon I_{\mathcal D}\to F(I_{\mathcal C}),\qquad
\mu^F_{X,Y}\colon FX\otimes FY\to F(X\otimes Y),
$$

the latter natural in $X,Y$. Omitting the superscript $F$ and letting the
objects determine which constraints to use, we require

$$
\begin{aligned}
&F(\alpha_{X,Y,Z})\mu_{X\otimes Y,Z}(\mu_{X,Y}\otimes1_{FZ})\\
&\qquad=\mu_{X,Y\otimes Z}(1_{FX}\otimes\mu_{Y,Z})\alpha_{FX,FY,FZ},\\
&F(\lambda_X)\mu_{I,X}(e\otimes1_{FX})=\lambda_{FX},\\
&F(\rho_X)\mu_{X,I}(1_{FX}\otimes e)=\rho_{FX}.
\end{aligned}
$$

:::

:::{prf:definition} Strong monoidal functor
:label: def-strong-monoidal-functor

A *strong monoidal functor* is a lax monoidal functor $F$ for which $e^F$
and all the maps $\mu^F_{X,Y}$ are isomorphisms.
:::

:::{prf:proposition} Composition of monoidal functors
:label: prop-composition-monoidal-functors

Identity functors are strong monoidal with identity comparisons.
For lax monoidal functors $F\colon\mathcal C\to\mathcal D$ and
$G\colon\mathcal D\to\mathcal E$, the composite $GF$ is lax monoidal with

$$
e^{GF}=G(e^F)e^G,\qquad
\mu^{GF}_{X,Y}=G(\mu^F_{X,Y})\mu^G_{FX,FY}.
$$

If $F$ and $G$ are strong monoidal, so is $GF$.
:::

:::{prf:proof}
Identity comparisons give the same constraint on each side of every axiom.
The composite tensor comparison is natural as a composite of natural maps.
Write $L^F,R^F$ for the left and right sides of the associativity equation
in {prf:ref}`def-lax-monoidal-functor` at $X,Y,Z$. Put

$$
\begin{aligned}
P&=\mu^G_{FX\otimes FY,FZ}(\mu^G_{FX,FY}\otimes1_{GFZ}),\\
Q&=\mu^G_{FX,FY\otimes FZ}(1_{GFX}\otimes\mu^G_{FY,FZ}).
\end{aligned}
$$

Naturality of $\mu^G$ in $\mu^F_{X,Y}$ gives $L^{GF}=G(L^F)P$.
Using first the equation for $F$ and then the one for $G$ gives

$$
\begin{aligned}
G(L^F)P&=G\bigl(\mu^F_{X,Y\otimes Z}(1_{FX}\otimes\mu^F_{Y,Z})\bigr)
           G(\alpha_{FX,FY,FZ})P\\
 &=G\bigl(\mu^F_{X,Y\otimes Z}(1_{FX}\otimes\mu^F_{Y,Z})\bigr)
           Q\alpha_{GFX,GFY,GFZ}=R^{GF},
\end{aligned}
$$

where the last equality uses naturality of $\mu^G$ in $\mu^F_{Y,Z}$.
For the left unit, naturality in $e^F$ gives

$$
\begin{aligned}
&GF(\lambda_X)\mu^{GF}_{I,X}(e^{GF}\otimes1_{GFX})\\
&\qquad=G\bigl(F(\lambda_X)\mu^F_{I,X}(e^F\otimes1_{FX})\bigr)
       \mu^G_{I,FX}(e^G\otimes1_{GFX})=\lambda_{GFX}
\end{aligned}
$$

by the two left unit equations. Naturality in the second argument likewise gives

$$
\begin{aligned}
&GF(\rho_X)\mu^{GF}_{X,I}(1_{GFX}\otimes e^{GF})\\
&\qquad=G\bigl(F(\rho_X)\mu^F_{X,I}(1_{FX}\otimes e^F)\bigr)
       \mu^G_{FX,I}(1_{GFX}\otimes e^G)=\rho_{GFX}.
\end{aligned}
$$

If $F$ and $G$ are strong monoidal, $G$ sends the comparison maps of $F$
to isomorphisms by {prf:ref}`prop-functors-preserve-isomorphisms`.
Composing with the comparison isomorphisms of $G$ gives the strong case.
:::

:::{prf:definition} Free monoidal category on a set
:label: def-free-monoidal-category-on-a-set

The *free monoidal category* on a set $E$ has as objects the formal
expressions built from the letters $x\in E$, a separate symbol $I$, and
a binary operation $\otimes$, with all parentheses retained.
Generate arrows by identities, associators, unitors, and their inverses,
using composition and tensor product. Identify arrows by the least equivalence
relation on each collection of parallel arrows compatible with both operations
and imposing the category laws, bifunctoriality, inverse laws, naturality of the
constraints, and the pentagon and triangle identities.
:::

:::{prf:theorem} Monoidal coherence
:label: thm-monoidal-coherence

Between any two objects of the free monoidal category on a set there is at most
one arrow. Hence in any monoidal category all composites and tensors of
identities, associators, unitors, and their inverses with the same formal
source and target agree under any assignment of objects to the letters.
:::

:::{prf:proof}
We shall map each expression isomorphically to a fixed right-associated expression
in its letters. If every structural arrow commutes with these maps, its source
and target determine it. To handle the removal of a unit on the left we first derive
the identity

$$
\lambda_{B\otimes C}\alpha_{I,B,C}=\lambda_B\otimes1_C.
$$

Tensor both sides on the left by $1_X$ and precompose with the isomorphism

$$
P=\alpha_{X,I\otimes B,C}(\alpha_{X,I,B}\otimes1_C).
$$

By the pentagon and the triangle the left side becomes
$(\rho_X\otimes1_{B\otimes C})\alpha_{X\otimes I,B,C}$.
By naturality of the associator in $\lambda_B$ and the triangle the right
side becomes $\alpha_{X,B,C}((\rho_X\otimes1_B)\otimes1_C)$.
These two expressions agree by naturality in $\rho_X$. Cancel $P$ and take $X=I$.
Equality after tensoring on the left by $1_I$ implies equality by naturality
and invertibility of $\lambda$.

For an expression $A$ and a final factor $T$, put

$$
N(I,T)=T,\quad N(x,T)=x\otimes T,\quad
N(A\otimes B,T)=N(A,N(B,T)).
$$

Thus $N(A,T)$ places the letters of $A$ in order before $T$, omitting all unit
symbols of $A$ and associating to the right. Define isomorphisms
$n_{A,T}\colon A\otimes T\to N(A,T)$ recursively by

$$
\begin{aligned}
n_{I,T}&=\lambda_T,\qquad n_{x,T}=1_{x\otimes T},\\
n_{A\otimes B,T}&=n_{A,N(B,T)}(1_A\otimes n_{B,T})\alpha_{A,B,T}.
\end{aligned}
$$

Every arrow $f\colon A\to A'$ preserves the ordered list of letters, since
this holds for the generators and is preserved by composition and tensor.
In particular $N(A,T)=N(A',T)$ as formal expressions. We prove

$$
n_{A',T}(f\otimes1_T)=n_{A,T}
$$

for all $T$ by induction on the construction of a representative of $f$.
This is an equality in the quotient, and bifunctoriality makes its left side
independent of the representative.

For $f=\lambda_B$, the recursion, naturality of $\lambda$, and the identity
proved above give

$$
n_{I\otimes B,T}
 =\lambda_{N(B,T)}(1_I\otimes n_{B,T})\alpha_{I,B,T}
 =n_{B,T}(\lambda_B\otimes1_T).
$$

For $\rho_A$ we have
$n_{A\otimes I,T}=n_{A,T}(1_A\otimes\lambda_T)\alpha_{A,I,T}
=n_{A,T}(\rho_A\otimes1_T)$ by the triangle.

For the associator, put $U=N(C,T)$, $V=N(B,U)$, and

$$
M=n_{A,V}(1_A\otimes n_{B,U})(1_A\otimes(1_B\otimes n_{C,T})).
$$

Expanding the recursion and using naturality of $\alpha_{A,B,-}$ in $n_{C,T}$
in the first line gives

$$
\begin{aligned}
n_{(A\otimes B)\otimes C,T}
 &=M\alpha_{A,B,C\otimes T}\alpha_{A\otimes B,C,T},\\
n_{A\otimes(B\otimes C),T}(\alpha_{A,B,C}\otimes1_T)
 &=M(1_A\otimes\alpha_{B,C,T})\\
 &\quad{}\cdot\alpha_{A,B\otimes C,T}(\alpha_{A,B,C}\otimes1_T).
\end{aligned}
$$

The two expressions agree by the pentagon identity.

Identities satisfy the assertion, composites satisfy it by substitution,
and the cases of inverse generators follow by composing with the inverse
tensored with $1_T$. For $f\colon A\to A'$ and $g\colon B\to B'$ put
$U=N(B,T)=N(B',T)$. Naturality of the associator gives

$$
\begin{aligned}
&n_{A'\otimes B',T}((f\otimes g)\otimes1_T)\\
&\quad=n_{A',U}\bigl(f\otimes(n_{B',T}(g\otimes1_T))\bigr)\alpha_{A,B,T}\\
&\quad=n_{A',U}(f\otimes1_U)(1_A\otimes n_{B,T})\alpha_{A,B,T}
 =n_{A\otimes B,T}
\end{aligned}
$$

by the induction hypotheses for $g$ at $T$ and $f$ at $U$.

Now $\nu_A=n_{A,I}\rho_A^{-1}\colon A\to N(A,I)$ satisfies
$\nu_{A'}f=\nu_A$ by naturality of $\rho$ and the assertion at $I$.
Thus every such arrow equals $\nu_{A'}^{-1}\nu_A$.
Finally, an assignment of objects to the letters evaluates expressions
and structural arrows in the given category. Evaluation respects every
defining relation by the monoidal axioms, so it takes equal classes to
equal arrows. The formal endpoints matter even when different expressions
evaluate to the same object.
:::

% history

In 1963 Mac Lane proved that the pentagon identity suffices for coherence of the
associativity isomorphism (Theorem 3.1, p. 33 of {cite}`MacLane1963`). For coherence
including both unit isomorphisms he gave five conditions
(Theorem 5.2, p. 43 of {cite}`MacLane1963`). His associator points in the direction
opposite to that of {prf:ref}`def-monoidal-category` (formula (3.1) of {cite}`MacLane1963`).
In his introduction Mac Lane credits Stasheff with an earlier treatment of the
associativity question for homotopy associative $H$-spaces and reports that
Epstein independently answered the coherence questions
(Section 1, p. 28 of {cite}`MacLane1963`).

Beylin and Dybjer obtained a proof of coherence from the normalisation of words
in a monoid. The proof of {prf:ref}`thm-monoidal-coherence` follows their
construction of a natural isomorphism from each formal expression to its normal form
(author version, Section 3.2, Theorem 2 of {cite}`BeylinDybjer1996`).
They credit Kelly with showing that the extra unit equation
$\lambda_I=\rho_I$ follows from the other axioms
(author version, end of Section 3.1 of {cite}`BeylinDybjer1996`).

Aguiar and Mahajan describe the monoidal structure given by finite products and
the comparison maps for lax monoidal functors and their composites
(Example 1.4, Definitions 3.1 and 3.20, and Theorem 3.21 of {cite}`AguiarMahajan2010`).
For the pentagon and triangle formulation and the statement of coherence with
units we follow Etingof, Gelaki, Nikshych, and Ostrik
(Definition 2.2.8 and Theorem 2.9.2 of {cite}`EtingofEtAl2015`).
They give sets and endofunctors as examples
(Examples 2.3.1, 2.3.12, and 2.8.2 of {cite}`EtingofEtAl2015`)
and call the strong monoidal functors of {prf:ref}`def-strong-monoidal-functor`
monoidal functors (Proposition 2.4.3, Definition 2.4.5, and Remark 2.4.7 of {cite}`EtingofEtAl2015`).

% formalisation-note

In Mathlib, the directory `Mathlib/CategoryTheory/Monoidal` contains
`Category.lean` by Michael Jendrusch, Kim Morrison, Bhavik Mehta, and
Jakob von Raumer, and `Functor.lean` by Jendrusch, Morrison, and Mehta.
These files give the monoidal axioms and the theory of lax and strong monoidal
functors. Morrison, Simon Hudon, Adam Topaz, and Robin Carlier give the construction
from chosen products in `Cartesian/Basic.lean`. Morrison and Andrew Yang
treat the tensor product of endofunctors in `End.lean`.

Markus Himmel constructs the free monoidal category in `Free/Basic.lean`
and proves coherence in `Free/Coherence.lean`. His normal forms associate
to the left with an initial unit, while those on this page associate to the right
with a final unit. The links do not cover the calculation with sets in the opening
example.
