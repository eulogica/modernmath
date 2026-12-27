(sec-pullback-squares)=
# Pullback squares

A pullback square is a commutative square whose upper left corner is the universal object with
compatible morphisms to the two adjacent corners.
For example, let $f\colon B\to A$ be a map of sets and $C$ a subset of $A$. The square with corners
$f^{-1}(C)$, $B$, $C$, and $A$, formed by $f$, its restriction $f^{-1}(C)\to C$, and the two
inclusions, is a pullback square: a map into $B$ whose composite with $f$ takes its values in $C$
is the same thing as a map into $f^{-1}(C)$.

Pullbacks are limits ({prf:ref}`def-special-limits`). This page treats them as a property of
squares, which can be placed side by side and compared.

This page contains the following statements.

* {prf:ref}`def-cartesian-square` describes pullback squares and pushout squares.
* {prf:ref}`thm-pullback-pasting` describes when two adjacent squares form a pullback rectangle.
* {prf:ref}`prop-pullback-stability` shows that pullbacks preserve monomorphisms and isomorphisms.
* {prf:ref}`prop-mono-kernel-pair` characterises monomorphisms by their kernel pairs.
* {prf:ref}`ex-pullback-squares` describes pullback squares of sets and two counterexamples.

Each statement has a dual, obtained in the opposite category ({prf:ref}`def-opposite-category`),
in which pushout squares, epimorphisms, and cokernel pairs replace pullback squares, monomorphisms,
and kernel pairs.

:::{prf:definition} Pullback squares and pushout squares
:label: def-cartesian-square

A commutative square

$$
\begin{array}{ccc}
P & \xrightarrow{\;p\;} & B\\
{\scriptstyle q}\downarrow & & \downarrow{\scriptstyle f}\\
C & \xrightarrow{\;g\;} & A
\end{array}
$$

in a category $\mathcal C$, so that $fp=gq$, is a *pullback square*, or a *cartesian square*, if for every
object $T$ and all morphisms $b\colon T\to B$ and $c\colon T\to C$ with $fb=gc$ there is a unique
morphism $t\colon T\to P$ with $pt=b$ and $qt=c$. Equivalently, $P$ with the morphisms $p$ and $q$ is a
pullback of $f$ and $g$ ({prf:ref}`def-special-limits`). Then $p$ is called the *pullback
of $g$ along $f$*, and $q$ the *pullback of $f$ along $g$*.

Dually, the square is a *pushout square*, or a *cocartesian square*, if it is a pullback square in the
opposite category. This means that for all morphisms $b\colon B\to T$ and $c\colon C\to T$ with
$bp=cq$ there is a unique morphism $t\colon A\to T$ with $tf=b$ and $tg=c$.
:::

:::{prf:theorem} Pasting of pullback squares
:label: thm-pullback-pasting

Consider a commutative diagram

$$
\begin{array}{ccccc}
X_1 & \xrightarrow{\;u\;} & X_2 & \xrightarrow{\;v\;} & X_3\\
{\scriptstyle a}\downarrow & & \downarrow{\scriptstyle b} & & \downarrow{\scriptstyle c}\\
Y_1 & \xrightarrow{\;s\;} & Y_2 & \xrightarrow{\;t\;} & Y_3
\end{array}
$$

in a category.

1. Suppose that the right square is a pullback square. Then the left square is a pullback square if and only
   if the outer rectangle, with horizontal sides $vu$ and $ts$, is a pullback square.
1. Suppose that the left square is a pushout square. Then the right square is a pushout square if and only
   if the outer rectangle is a pushout square.
:::

:::{prf:proof}
The second part is the first one in the opposite category. For the first, suppose that the right
square is a pullback square.

Let the left square be a pullback square as well, and let $x\colon T\to X_3$ and $y\colon T\to Y_1$
satisfy $cx=tsy$. Since the right square is a pullback square, there is a unique $x'\colon T\to X_2$ with $vx'=x$ and
$bx'=sy$. Since the left square is a pullback square, there is a unique $w\colon T\to X_1$ with $uw=x'$ and $aw=y$.
Then $vuw=x$ and $aw=y$. If $w'$ also satisfies $vuw'=x$ and $aw'=y$, then $v(uw')=x$ and
$b(uw')=saw'=sy$, so $uw'=x'$ and hence $w'=w$.

Conversely, let the outer rectangle be a pullback square, and let $x'\colon T\to X_2$ and
$y\colon T\to Y_1$ satisfy $bx'=sy$. Then $cvx'=tbx'=tsy$, so there is a unique $w\colon T\to X_1$
with $vuw=vx'$ and $aw=y$. Moreover $b(uw)=saw=sy=bx'$. Thus $uw$ and $x'$ have the same
composites with $v$ and with $b$, and the uniqueness in the right square gives $uw=x'$. A morphism
$w'$ with $uw'=x'$ and $aw'=y$ satisfies $vuw'=vx'$ too, so $w'=w$.
:::

:::{prf:proposition} Pullbacks of monomorphisms and isomorphisms
:label: prop-pullback-stability

Consider a commutative square with morphisms $p\colon P\to B$, $q\colon P\to C$, $f\colon B\to A$, and
$g\colon C\to A$, where $fp=gq$.

1. If the square is a pullback square and $g$ is a monomorphism, then $p$ is a monomorphism.
1. If the square is a pullback square and $g$ is an isomorphism, then $p$ is an isomorphism.
1. If $g$ and $p$ are isomorphisms, then the square is a pullback square.

Dually, in a pushout square $g$ is an epimorphism if $p$ is one, and $g$ is an isomorphism if $p$ is one. A
commutative square in which $g$ and $p$ are isomorphisms is a pushout square too.
:::

:::{prf:proof}
Suppose that the square is a pullback square and that $g$ is a monomorphism. If $ph=pk$, then
$gqh=fph=fpk=gqk$, so $qh=qk$. As $h$ and $k$ have the same composites with $p$ and with $q$, they
are equal.

Suppose now that $g$ is an isomorphism. The morphisms $1_B$ and $g^{-1}f\colon B\to C$ satisfy
$f1_B=g(g^{-1}f)$, so there is $s\colon B\to P$ with $ps=1_B$. Then $p(sp)=p1_P$. By the first part $p$ is a
monomorphism, hence $sp=1_P$.

Finally, let $g$ and $p$ be isomorphisms, and let $b\colon T\to B$ and $c\colon T\to C$ satisfy $fb=gc$. The
only morphism $t$ with $pt=b$ is $t=p^{-1}b$. It satisfies $gqt=fpt=fb=gc$, hence $qt=c$.

The remaining statements are these three in the opposite category.
:::

:::{prf:proposition} Monomorphisms and kernel pairs
:label: prop-mono-kernel-pair

For a morphism $f\colon B\to A$ the following conditions are equivalent.

1. The morphism $f$ is a monomorphism.
1. The square with $p=q=1_B$ and $f=g$ is a pullback square, so that the object $B$ with the pair $(1_B,1_B)$ is a
   kernel pair of $f$.
1. The morphism $f$ has a kernel pair $(p,q)$ with $p=q$.
1. The morphism $f$ has a kernel pair $(p,q)$ in which $p$ is an isomorphism.
:::

:::{prf:proof}
Let $f$ be a monomorphism. If $fb=fc$ then $b=c$, and $t=b$ is the only morphism with $1_Bt=b$ and
$1_Bt=c$. So the first condition implies the second, which clearly implies the other two.

Let $(p,q)$ be a kernel pair of $f$ with $p\colon P\to B$ an isomorphism. Since $f1_B=f1_B$, there is
$d\colon B\to P$ with $pd=qd=1_B$. Then $d=p^{-1}$, and $q=qdp=p$. So the fourth condition implies
the third.

Finally, let $(p,p)$ be a kernel pair of $f$. If $fb=fc$, there is $t$ with $b=pt=c$, so $f$ is a
monomorphism.
:::

:::{prf:example} Pullback squares of sets, and two counterexamples
:label: ex-pullback-squares

1. In the category of sets, the pullback of $f\colon B\to A$ and $g\colon C\to A$ is the set of the
   pairs $(b,c)$ with $f(b)=g(c)$, with the two projections. If $g$ is the inclusion of a subset $C$, this
   set is identified by the first projection with $f^{-1}(C)$. If $f$ and $g$ are both inclusions, it is the intersection $B\cap C$.
1. In {prf:ref}`thm-pullback-pasting`, if the left square and the outer rectangle are
   pullback squares, the right square need not be one. Let $X_1$, $X_2$, and $Y_1$ be empty sets, and let
   $X_3$, $Y_2$, and $Y_3$ be sets with one element. The pullback of $Y_1\to Y_2\leftarrow X_2$ and that of
   $Y_1\to Y_3\leftarrow X_3$ are empty, but the pullback of $Y_2\to Y_3\leftarrow X_3$ has one element.
1. Pullbacks do not preserve epimorphisms in general. In the category of Hausdorff topological
   spaces and continuous maps the inclusion $\mathbb Q\to\mathbb R$ is an epimorphism, because
   two continuous maps into a Hausdorff space that agree on a dense subset are equal. Its pullback along the
   inclusion of the subspace $\{\sqrt2\}$ is the map from the empty space to $\{\sqrt2\}$. This is not an
   epimorphism: a point has two different maps to a discrete space with two points.
:::

% history

Mac Lane treats pullbacks among the first examples of limits, and records the names “cartesian square”
and “fibered product” (Section III.4, p. 71 of {cite}`MacLane1998`). According to his notes,
limits had long been used only for diagrams indexed by ordered sets, until Kan considered them for all functors
(Notes to Chapter III, p. 78 of {cite}`MacLane1998`). Kan's definition is in his paper on adjoint functors
(Chapter II of {cite}`Kan1958`).

{prf:ref}`thm-pullback-pasting` is an exercise in the books of Mac Lane
(Section III.4, Exercise 8 of {cite}`MacLane1998`) and Riehl (Exercise 3.1.viii of {cite}`Riehl2016`), and Borceux proves
it, where one implication assumes that the category has pullbacks (Proposition 2.5.9 of {cite}`Borceux1994Vol1`). The page follows Borceux for
{prf:ref}`prop-pullback-stability` and {prf:ref}`prop-mono-kernel-pair`
(Propositions 2.5.3 and 2.5.6 of {cite}`Borceux1994Vol1`) and for the squares of sets
(Example 2.5.10 of {cite}`Borceux1994Vol1`). He does not state the third part of {prf:ref}`prop-pullback-stability` and the fourth condition of
{prf:ref}`prop-mono-kernel-pair`, which are proved here directly. That a pullback of a monomorphism is a monomorphism is also an exercise in the other two books
(Section III.4, Exercise 5 of {cite}`MacLane1998`), (Exercise 3.1.vii of {cite}`Riehl2016`). The definition of a pullback used here agrees with theirs
(Section III.4, p. 71 of {cite}`MacLane1998`), (Definition 3.1.15 of {cite}`Riehl2016`).

% formalisation-note

In Mathlib, Kim Morrison, Joël Riou, and Calle Sönne define pullback squares and pushout squares as properties of commutative squares
in `Mathlib/CategoryTheory/Limits/Shapes/Pullback/IsPullback/Defs.lean`, and
`Basic.lean` in the same directory contains the pasting theorem and the results on isomorphisms. The characterisation of
monomorphisms by kernel pairs is in `Mathlib/CategoryTheory/Limits/EpiMono.lean`, by Joël Riou. The links do not cover
{prf:ref}`ex-pullback-squares`.
