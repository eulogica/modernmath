(sec-matrix-bundles)=
# Matrix bundles, nonabelian cohomology and descent

By Fell's theorem ({prf:ref}`thm-fell-homogeneous`) an $n$-homogeneous C*-algebra
is the algebra of sections of a locally trivial bundle of $n\times n$ matrix algebras
over its spectrum. Such bundles are classified by their transition functions, that
is, by a nonabelian Čech cohomology set with coefficients in the projective unitary
group. This section recalls that classification, the stable invariant of Dixmier and
Douady, the language of prestacks and stacks in which local objects are glued, the
recursive subhomogeneous algebras of Phillips, and Busby's description of the
primitive ideal space of an extension. These are the tools behind the recursive
classification of preliminary algebras in [](#sec-recursive-classification).

:::{prf:definition} Nonabelian Čech cohomology
:label: def-nonabelian-cech

Let $X$ be a topological space and $\mathcal G$ a sheaf of groups on $X$. For an
open cover $\mathcal U=(U_i)_{i\in I}$ of $X$, write $U_{ij}=U_i\cap U_j$ and
$U_{ijk}=U_i\cap U_j\cap U_k$. A *$1$-cocycle* on $\mathcal U$ is a family
$g_{ij}\in\mathcal G(U_{ij})$ with $g_{ij}g_{jk}=g_{ik}$ on $U_{ijk}$ for all $i,j,k$
(so $g_{ii}=1$ and $g_{ji}=g_{ij}^{-1}$). Two cocycles are *cohomologous* if
there are $h_i\in\mathcal G(U_i)$ with $g'_{ij}=h_ig_{ij}h_j^{-1}$ on every $U_{ij}$.
The cohomology classes on $\mathcal U$ form a pointed set
$\check H^1(\mathcal U,\mathcal G)$, based at the class of the cocycle $g_{ij}=1$;
a refinement of covers induces a map of pointed sets that does not depend on the
choice of refining map, and

$$
\check H^1(X,\mathcal G)=\varinjlim_{\mathcal U}\check H^1(\mathcal U,\mathcal G).
$$

When $\mathcal G$ is the sheaf of continuous maps into a topological group $K$,
$1$-cocycles are systems of transition functions with values in $K$, and
cohomologous cocycles are equivalent systems of transition functions
(Chapter 5, Definition 2.6 of {cite}`Husemoller1994`). In general
$\check H^1(X,\mathcal G)$ is identified with the pointed set $H^1(X,\mathcal G)$ of
isomorphism classes of $\mathcal G$-torsors, based at the trivial torsor
(III.2.4.2, p. 148 of {cite}`Giraud1971`): a torsor trivialised on the members of
$\mathcal U$ by sections $p_i$ gives the cocycle comparing $p_i$ and $p_j$
(III.3.6.3, p. 172 of {cite}`Giraud1971`).
:::

:::{prf:theorem} Classification of matrix bundles
:label: thm-matrix-bundles-cech

Let $X$ be a locally compact Hausdorff space and $n\geq1$. Every automorphism of
$M_n$ is inner, so $\operatorname{Aut}(M_n)=\operatorname{PU}(n)=U(n)/\mathbb T$; let
$\mathcal{PU}(n)$ be the sheaf of continuous $\operatorname{PU}(n)$-valued functions on
$X$.

1. A locally trivial bundle over $X$ with fibre $M_n$ and structure group
   $\operatorname{PU}(n)$, trivialised over an open cover, has transition functions
   forming a $1$-cocycle with values in $\mathcal{PU}(n)$. Two such bundles are
   isomorphic over the identity of $X$ if and only if their cocycles define the same
   class in $\check H^1(X,\mathcal{PU}(n))$, and every class arises from a bundle
   (Chapter 5, Theorems 2.7 and 3.2 of {cite}`Husemoller1994`).
2. Consequently the $n$-homogeneous C*-algebras $A$ with a homeomorphism
   $\operatorname{Prim}(A)\cong X$, up to $*$-isomorphisms that induce the identity of
   $X$, correspond bijectively to $\check H^1(X,\mathcal{PU}(n))$: to $A$ corresponds
   the class of the matrix bundle of {prf:ref}`thm-fell-homogeneous`, whose algebra
   of sections vanishing at infinity is $A$ (Section 3.2, pp. 249–250 of {cite}`Fell1961`).
   Tomiyama and Takesaki construct this structure bundle, identify its section
   algebra with $A$, and show that two $n$-homogeneous algebras are isomorphic if and
   only if their structure bundles are equivalent by a bundle map covering a
   homeomorphism of the bases (Theorems 3 and 5 and the Corollary to
   Theorem 6, pp. 509–511 of {cite}`TomiyamaTakesaki1961`); over a compact base every such
   bundle comes from an $n$-homogeneous algebra (Theorem 8,
   p. 514 of {cite}`TomiyamaTakesaki1961`).

:::

*Proof summary.* A local trivialisation over $U_i$ is an isomorphism of the
restricted bundle with $U_i\times M_n$, and two of them differ over $U_{ij}$ by a
continuous map into $\operatorname{PU}(n)$; changing the trivialisations multiplies
these maps on both sides, and an isomorphism of bundles is given locally by maps into
$\operatorname{PU}(n)$ intertwining the cocycles. Conversely a cocycle glues the
trivial bundles $U_i\times M_n$ along the transition functions. For (2), an
isomorphism of section algebras inducing the identity of $X$ induces a bundle
isomorphism over the identity, fibre by fibre on the quotients $A/t\cong M_n$.

:::{prf:remark} The Dixmier–Douady class
:label: rem-dixmier-douady

Dixmier and Douady attach to a locally trivial continuous field of elementary
C*-algebras over a paracompact space $B$ a class $\delta$ in $H^3(B,\mathbb Z)$
(Définition 9, p. 276 of {cite}`DixmierDouady1963`). For fields of infinite rank $\alpha$,
$\delta$ is a bijection from the classes of such fields onto $H^3(B,\mathbb Z)$
(Théorème 11, p. 280 of {cite}`DixmierDouady1963`); if $B$ is locally compact, second
countable and finite-dimensional, $A\mapsto\delta(A)$ is a bijection from the classes
of separable continuous-trace algebras, homogeneous of degree $\aleph_0$ with spectrum
$B$, onto $H^3(B,\mathbb Z)$ (Théorème 14(ii), p. 282 of {cite}`DixmierDouady1963`). The
class is a stable invariant: it classifies algebras of compact operators of infinite
rank, whereas the finite-rank classification of
{prf:ref}`thm-matrix-bundles-cech` remembers the matrix size. The approach was
extended to Fell algebras, up to Morita equivalence, by twisted groupoid and sheaf
cohomology (Theorem 7.13 of {cite}`anHuefKumjianSims2011`).
:::

:::{prf:definition} Prestacks, stacks and stackification
:label: def-stack

Let $X$ be a topological space, viewed as the site of its open sets. A
*category fibred in groupoids* over $X$ assigns to every open set $U$ a groupoid
$\mathcal F(U)$ of objects over $U$, with restriction functors $x\mapsto x|_V$ for
$V\subseteq U$ that are compatible up to coherent isomorphisms
(Tag 003S of {cite}`StacksProject`); a presheaf of groupoids gives one by the construction
of Tag 0049 of {cite}`StacksProject`.
A *descent datum* for an open cover $(U_i)$ of $U$ consists of objects
$x_i\in\mathcal F(U_i)$ and isomorphisms $\varphi_{ij}\colon x_j|_{U_{ij}}\to
x_i|_{U_{ij}}$ with $\varphi_{ij}\varphi_{jk}=\varphi_{ik}$ on $U_{ijk}$; it is
*effective* if it is isomorphic to the datum of restrictions of a single object
$x\in\mathcal F(U)$ (Tag 02ZC of {cite}`StacksProject`). The fibred category is a
*prestack* if, for all objects $x,y$ over $U$, the presheaf
$V\mapsto\operatorname{Isom}(x|_V,y|_V)$ is a sheaf on $U$, and a *stack* if
moreover every descent datum is effective (Tag 02ZI of {cite}`StacksProject`); these are
Giraud's precomplete and complete fibred categories (II.1.2.1 and II.1.2.3,
pp. 67–68 of {cite}`Giraud1971`). Every category fibred in groupoids $\mathcal F$ has a
*stackification*: a stack in groupoids $\mathcal F'$ with a morphism
$\mathcal F\to\mathcal F'$ that identifies the sheaves of morphisms of $\mathcal F'$
with the sheafifications of those of $\mathcal F$ and such that every object of
$\mathcal F'$ is locally isomorphic to the image of an object of $\mathcal F$; it is
unique up to unique $2$-isomorphism (Tags 02ZM, 02ZN and 02ZO of {cite}`StacksProject`).
If $\mathcal F$ is a prestack, $\mathcal F\to\mathcal F'$ is therefore fully
faithful.
:::

:::{prf:example} Torsors and forms
:label: ex-torsors-forms

Let $\mathcal G$ be a sheaf of groups on $X$. The trivial $\mathcal G$-torsors, with
their automorphisms given by $\mathcal G$, form a prestack; its stackification is
the stack of $\mathcal G$-torsors (III.2.3.1.1, pp. 140–141 of {cite}`Giraud1971`), whose
global objects up to isomorphism form $H^1(X,\mathcal G)\cong\check H^1(X,\mathcal G)$.
More generally, if $x$ is a global object of a stack, the objects locally isomorphic
to $x$ correspond, by $y\mapsto\underline{\operatorname{Isom}}(x,y)$, to the torsors
under the sheaf of automorphisms of $x$ (III.2.5.1, p. 151 of {cite}`Giraud1971`): the
*forms* of $x$ are classified by $\check H^1(X,\underline{\operatorname{Aut}}(x))$.
For the stack of locally trivial $M_n$-bundles and $x=X\times M_n$, compare
{prf:ref}`thm-matrix-bundles-cech`(1).
:::

:::{prf:definition} Recursive subhomogeneous algebras
:label: def-rsh-algebra

The class of *recursive subhomogeneous algebras* is the smallest class
$\mathcal R$ of C*-algebras that is closed under isomorphism, contains $C(X,M_n)$ for
every compact Hausdorff space $X$ and $n\geq1$, and contains the pullback

$$
A\oplus_{C(X^{(0)},M_n)}C(X,M_n)=\{(a,f)\in A\oplus C(X,M_n):\varphi(a)=f|_{X^{(0)}}\}
$$

whenever $A\in\mathcal R$, $X$ is compact Hausdorff, $X^{(0)}\subseteq X$ is closed and
$\varphi\colon A\to C(X^{(0)},M_n)$ is a unital homomorphism (the case
$X^{(0)}=\varnothing$ is allowed) (Definition 1.1 of {cite}`Phillips2007`). They are
subhomogeneous.
:::

:::{prf:example} Dimension drop intervals
:label: ex-dimension-drop-intervals

The dimension drop intervals
$\{f\in C([0,1],M_n):f(0),f(1)\in\mathbb C1\}$ are recursive subhomogeneous
algebras (Example 1.5 of {cite}`Phillips2007`).
:::

:::{prf:theorem} Busby
:label: thm-busby-closure

Let $0\to A\to B\to C\to0$ be an extension with Busby invariant
$\tau\colon C\to M(A)/A$, and identify $\operatorname{Prim}(B)$ with the disjoint union
of the open set $\operatorname{Prim}(A)$ and the closed set $\operatorname{Prim}(C)$
({prf:ref}`thm-prim-ideals-quotients`). The closure of $\operatorname{Prim}(A)$ in
$\operatorname{Prim}(B)$ is

$$
\operatorname{Prim}(A)\cup\{t\in\operatorname{Prim}(C):t\supseteq\ker\tau\}
$$

(Theorem 6.3, p. 94 of {cite}`Busby1968`).
:::

*Proof summary.* A primitive ideal $t$ of $C$, viewed in $\operatorname{Prim}(B)$,
lies in the closure of $\operatorname{Prim}(A)$ exactly when it contains the
intersection of the primitive ideals of $B$ that do not contain $A$, which is the
annihilator of $A$ in $B$. In the pullback picture of {prf:ref}`thm-busby`, an
element $(m,c)$ annihilates $A$ exactly when $m=0$, that is, when $c\in\ker\tau$;
so the image of the annihilator in $C$ is $\ker\tau$.
