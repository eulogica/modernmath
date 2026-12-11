(sec-vaught-transforms)=
# Baire category and the Vaught transforms

Baire category is the main tool for the study of orbits of Polish group
actions. The Kuratowski–Ulam theorem lets the quantifiers “for comeagre many
$x$” and “for comeagre many $y$” commute, and the Vaught transforms of a set
$A$, the points $x$ such that $g\cdot x\in A$ for many $g$, turn sets into
invariant sets of the same Borel class.

:::{prf:definition} Meagre sets and the Baire property
:label: def-baire-property

A subset of a topological space $X$ is *meagre* if it is contained in a
countable union of nowhere dense sets ({prf:ref}`def-nowhere-dense`),
*non-meagre* if it is not meagre, and *comeagre* if its complement is
meagre. A set $A\subseteq X$ has the *Baire property* if there is an open
set $U\subseteq X$ such that the symmetric difference
$(A\setminus U)\cup(U\setminus A)$ is meagre. Every analytic or coanalytic set
has the Baire property (Section 2.3 of {cite}`Gao2009`; Theorem 2.53 of {cite}`Hjorth2000`). For $A\subseteq X$
one writes $\forall^*x\,A(x)$, or $\forall^*x\in X\,A(x)$, if $A$ is comeagre in
$X$, and $\exists^*x\,A(x)$ if $A$ is non-meagre in $X$
(Section 3.2 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-baire-property

Let $X$ be a topological space.

1. The sets with the Baire property form a $\sigma$-algebra on $X$, the smallest
   $\sigma$-algebra that contains the open sets and the meagre sets; in particular
   every Borel set has the Baire property (Proposition 8.22 of {cite}`Kechris1995`).
1. A set $A\subseteq X$ has the Baire property if and only if there is a Borel
   set $B\subseteq X$ such that the symmetric difference of $A$ and $B$ is meagre.
1. If $Y$ is a topological space, $f\colon X\to Y$ is continuous and open (it
   maps open sets to open sets) and $B\subseteq Y$ has the Baire property, then
   $f^{-1}(B)$ has the Baire property.
:::

:::{prf:proof}
Write $A=^*B$ if the symmetric difference $A\triangle B$ is meagre. Since the
meagre sets form a $\sigma$-ideal ({prf:ref}`prop-meagre` (1)) and
$A\triangle C\subseteq(A\triangle B)\cup(B\triangle C)$,
$(X\setminus A)\triangle(X\setminus B)=A\triangle B$ and
$(\bigcup_nA_n)\triangle(\bigcup_nB_n)\subseteq\bigcup_n(A_n\triangle B_n)$, this
is an equivalence relation that respects complements and countable unions.
(1) Open sets have the Baire property, and so do meagre sets $M$, as $M=^*\emptyset$.
If $A=^*U$ with $U$ open, then $X\setminus A=^*X\setminus U=^*X\setminus\overline{U}$,
since $\overline{U}\setminus U$ is meagre by {prf:ref}`lem-locally-closed-boundary`,
and $X\setminus\overline{U}$ is open. If $A_n=^*U_n$ with $U_n$ open, then
$\bigcup_nA_n=^*\bigcup_nU_n$. So the sets with the Baire property form a
$\sigma$-algebra containing the open sets and the meagre sets; it contains the
Borel sets, which form the smallest $\sigma$-algebra containing the open sets. If
$A=^*U$ with $U$ open, then $A=U\triangle M$ with $M=A\triangle U$ meagre, so $A$
lies in every $\sigma$-algebra that contains the open and the meagre sets
(proof of Proposition 8.22 of {cite}`Kechris1995`).
(2) Open sets are Borel; conversely, if $A=^*B$ with $B$ Borel, then $B=^*U$ for an
open set $U$ by (1), and $A=^*U$.
(3) If $B=^*V$ with $V\subseteq Y$ open, then $f^{-1}(V)$ is open and
$f^{-1}(B)\triangle f^{-1}(V)=f^{-1}(B\triangle V)$ is meagre by
{prf:ref}`prop-meagre` (5).
:::

:::{prf:theorem} Kuratowski–Ulam
:label: thm-kuratowski-ulam

Let $X$ and $Y$ be second countable topological spaces and $A\subseteq X\times Y$
a set with the Baire property. Then
$$
\forall^*(x,y)\,A(x,y)\iff\forall^*x\,\forall^*y\,A(x,y)\iff\forall^*y\,\forall^*x\,A(x,y)
$$
(Theorem 3.2.1 of {cite}`Gao2009`; Theorem 2.46 of {cite}`Hjorth2000`).
:::

:::{prf:corollary}
:label: cor-comeagre-translates

Let $G$ be a Polish group, $X$ a Polish $G$-space and $A\subseteq X$ a comeagre
set. Then $\forall^*x\in X\,\forall^*g\in G\,(g\cdot x\in A)$
(Corollary 2.47 of {cite}`Hjorth2000`).
:::

:::{prf:proof}
Shrinking $A$, we may assume that it is a dense $G_\delta$ set. Every translate
$g^{-1}\cdot A$ is comeagre, so $\forall g\,\forall^*x\,(g\cdot x\in A)$. The set
$\{(g,x) : g\cdot x\in A\}$ is $G_\delta$ in $G\times X$, so
{prf:ref}`thm-kuratowski-ulam` shows that it is comeagre and then that
$\forall^*x\,\forall^*g\,(g\cdot x\in A)$.
:::

:::{prf:definition} Vaught transforms
:label: def-vaught-transform

Let $G$ be a topological group, $X$ a $G$-space, $A\subseteq X$ and
$V\subseteq G$ a nonempty open set. The *Vaught transforms* of $A$ are
$$
A^{\triangle V}=\{x\in X : \exists^*g\in V\ g\cdot x\in A\},\qquad
A^{*V}=\{x\in X : \forall^*g\in V\ g\cdot x\in A\}
$$
(Definition 3.2.2 of {cite}`Gao2009`). They were introduced by Vaught
(Definition 1.1 of {cite}`Vaught1974`; Section 3.2 of {cite}`Gao2009`), and Hjorth
calls them by the same name and notation (Notation 2.51 of {cite}`Hjorth2000`).
:::

:::{prf:proposition}
:label: prop-vaught-invariant

Let $G$ be a topological group and $X$ a $G$-space. For every $A\subseteq X$,
the sets $A^{\triangle G}$ and $A^{*G}$ are $G$-invariant. If $G$ is a Baire
group and $A$ is $G$-invariant, then $A=A^{\triangle G}=A^{*G}$
(Proposition 3.2.3 of {cite}`Gao2009`).
:::

:::{prf:proof}
For $x\in X$ and $g\in G$,
$\{h\in G : h\cdot(g\cdot x)\in A\}=\{h\in G : h\cdot x\in A\}g^{-1}$, and right
translation by $g^{-1}$ is a homeomorphism of $G$, which preserves meagre and
comeagre sets. Hence $g\cdot x\in A^{\triangle G}$ if and only if
$x\in A^{\triangle G}$, and likewise for $A^{*G}$. If $A$ is invariant, then
$\{h : h\cdot x\in A\}$ is $G$ when $x\in A$ and empty otherwise; in a Baire
group, $G$ is comeagre and non-meagre and $\emptyset$ is neither non-meagre nor
comeagre, so $A=A^{\triangle G}=A^{*G}$.
:::

:::{prf:proposition}
:label: prop-vaught-algebra

Let $G$ be a Polish group and $X$ a $G$-space, and let $A,B\subseteq X$ and
$V,U\subseteq G$ be nonempty open sets (Proposition 3.2.5 of {cite}`Gao2009`).

1. (Monotonicity) If $A\subseteq B$ and $V\subseteq U$, then
   $A^{*V}\subseteq A^{\triangle V}$, $A^{\triangle V}\subseteq A^{\triangle U}$,
   $A^{*U}\subseteq A^{*V}$, $A^{\triangle V}\subseteq B^{\triangle V}$ and
   $A^{*V}\subseteq B^{*V}$.
1. (De Morgan's laws) $X\setminus A^{\triangle V}=(X\setminus A)^{*V}$ and
   $X\setminus A^{*V}=(X\setminus A)^{\triangle V}$.
1. (Countable unions) If $A=\bigcup_nA_n$ and $V=\bigcup_mV_m$ with each
   $V_m$ nonempty open, then
   $A^{\triangle V}=\bigcup_nA_n^{\triangle V}=\bigcup_mA^{\triangle V_m}=\bigcup_{n,m}A_n^{\triangle V_m}$.
1. (Countable intersections) If $A=\bigcap_nA_n$ and $V=\bigcup_mV_m$ with
   each $V_m$ nonempty open, then
   $A^{*V}=\bigcap_nA_n^{*V}=\bigcap_mA^{*V_m}=\bigcap_{n,m}A_n^{*V_m}$.
1. (Translation) $g\cdot A^{\triangle V}=A^{\triangle(Vg^{-1})}$ and
   $g\cdot A^{*V}=A^{*(Vg^{-1})}$ for $g\in G$.

In (4) Gao prints $V=\bigcap_mV_m$, a misprint for $V=\bigcup_mV_m$: by (2),
(4) is the dual of (3).
:::

:::{prf:proposition}
:label: prop-vaught-duality

Let $G$ be a Polish group, $X$ a Polish $G$-space, $A\subseteq X$ a Borel set
and $V\subseteq G$ a nonempty open set. Then
$$
A^{\triangle V}=\bigcup\{A^{*U} : U\subseteq V\text{ nonempty open}\},\qquad
A^{*V}=\bigcap\{A^{\triangle U} : U\subseteq V\text{ nonempty open}\}
$$
(Proposition 3.2.6 of {cite}`Gao2009`), and $U$ may range over the members of a
fixed countable base of $G$ contained in $V$ (Exercise 3.2.2 of {cite}`Gao2009`).
:::

:::{prf:proof}
If $x\in A^{\triangle V}$, the set $C=\{g\in V : g\cdot x\in A\}$ is Borel and
non-meagre, so it has the Baire property and is comeagre in some nonempty open
$U\subseteq V$; then $x\in A^{*U}$. Conversely $A^{*U}\subseteq A^{\triangle U}\subseteq A^{\triangle V}$
by {prf:ref}`prop-vaught-algebra`. The second equality follows from the
first by De Morgan's laws.
:::

:::{prf:theorem} Vaught
:label: thm-vaught

Let $G$ be a Polish group, $X$ a Polish $G$-space, $A\subseteq X$ and
$V\subseteq G$ a nonempty open set.

1. For $1\leq\alpha<\omega_1$, if $A$ is $\boldsymbol{\Sigma}^0_\alpha$
   then $A^{\triangle V}$ is $\boldsymbol{\Sigma}^0_\alpha$, and if $A$ is
   $\boldsymbol{\Pi}^0_\alpha$ then $A^{*V}$ is $\boldsymbol{\Pi}^0_\alpha$
   (Theorem 3.2.7 of {cite}`Gao2009`). In particular the Vaught transforms of Borel
   sets are Borel (Lemma 2.50 of {cite}`Hjorth2000`). Vaught proved both statements
   (Corollary 1.8 and the remark after Definition 1.1 of {cite}`Vaught1974`), and
   credits the second, and in essence the first, to Novikov in a special case
   (Section 1 of {cite}`Vaught1974`).
1. If $A$ is analytic, then $A^{\triangle V}$ and $A^{*V}$ are analytic
   (Theorem 3.2.9 of {cite}`Gao2009`).
:::

:::{prf:proof}

*Proof of (1).* If $A$ is open and $x\in A^{\triangle V}$, pick $g\in V$ with $g\cdot x\in A$; by
continuity of the action there are open $U\ni g$ and $W\ni x$ with
$U\subseteq V$ and $U\cdot W\subseteq A$, so $W\subseteq A^{\triangle V}$. Thus
$A^{\triangle V}$ is open. The general case follows by induction on $\alpha$
from {prf:ref}`prop-vaught-algebra`, with the countable version of
{prf:ref}`prop-vaught-duality` for the step from $\boldsymbol{\Pi}^0$
to $\boldsymbol{\Sigma}^0$ (Theorem 3.2.7 of {cite}`Gao2009`).
:::

:::{prf:remark}
:label: rem-invariant-borel-class

Since a Polish group is a Baire group ({prf:ref}`prop-baire-groups`),
{prf:ref}`prop-vaught-invariant` and {prf:ref}`thm-vaught` together
show that, for $1\leq\alpha<\omega_1$, the invariant
$\boldsymbol{\Sigma}^0_\alpha$ subsets of a Polish $G$-space are exactly the
sets $B^{\triangle G}$ with $B$ a $\boldsymbol{\Sigma}^0_\alpha$ set, and the
invariant $\boldsymbol{\Pi}^0_\alpha$ subsets exactly the sets $B^{*G}$ with
$B$ a $\boldsymbol{\Pi}^0_\alpha$ set: an invariant set $A$ satisfies
$A=A^{\triangle G}=A^{*G}$.
:::

:::{prf:remark}
:label: rem-vaught-applications

The Vaught transforms and {prf:ref}`thm-kuratowski-ulam` enter the proof of
Effros's theorem ({prf:ref}`thm-effros`) (Theorem 3.2.4 of {cite}`Gao2009`),
the construction of finer Polish topologies on Polish $G$-spaces
([](#sec-finer-topologies)), Hjorth's analysis of the orbits of
$S_\infty$ (Section 6.1 of {cite}`Hjorth2000`) and his changes of topology
(Section 7.3 of {cite}`Hjorth2000`).
:::
